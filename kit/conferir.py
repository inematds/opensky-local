"""Confere a resposta de um agente contra o gabarito da bancada (6 erros plantados de propósito).

O pedido 3 de kit/pedidos-prontos.md pede ao agente UMA LINHA POR PROBLEMA, neste formato:

    ACHADO: <onde> | mostra: <valor no painel> | certo: <valor certo> | por quê: <texto>

(em inglês FINDING / shows / correct / why; em espanhol HALLAZGO / muestra / correcto / por qué).
O conferidor compara os VALORES, não as palavras: um erro conta quando alguma linha aponta o valor errado
que está no painel e, quando o erro é de conta, traz o valor certo. Uma linha que aponta um valor que está
certo é alarme falso. Texto livre sem linhas ACHADO não é avaliado. Sem IA, sem internet.
"""
import json
import re
import unicodedata
from pathlib import Path

GABARITO = Path(__file__).resolve().parent.parent / "bancada" / "gabarito.json"
_ROTULO = r"(?:achado|finding|hallazgo)"
_MOSTRA = r"(?:mostra|shows?|muestra)"
_CERTO = r"(?:certo|correto|correct|correcto)"


def _normal(t: str) -> str:  # minúsculas, sem acento
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def _um(bruto: str, resto: str) -> float:
    bruto = bruto.rstrip(".,")
    if "." in bruto and "," in bruto:
        dec = "." if bruto.rfind(".") > bruto.rfind(",") else ","
        v = float(bruto.replace("," if dec == "." else ".", "").replace(dec, "."))
    elif bruto.count(".") > 1 or bruto.count(",") > 1 or re.fullmatch(r"\d{1,3}[.,]\d{3}", bruto):
        v = float(re.sub(r"[.,]", "", bruto))
    else:
        v = float(bruto.replace(",", "."))
    if re.match(r"\s*(mil|k)\b", resto):
        v *= 1000
    elif re.match(r"\s*(milh|million|millon)", resto):
        v *= 1_000_000
    return v


def _numeros(txt: str):
    """Todos os números do campo (formato BR, EN ou ES; '126 mil', '1,28 milhão')."""
    t = _normal(txt)
    return [_um(m.group(0), t[m.end():m.end() + 8]) for m in re.finditer(r"\d[\d.,]*\d|\d", t)]


def _limpa(t: str) -> str:
    return re.sub(r"[*_`]", "", _normal(t))


def _campo(linha: str, nome: str) -> str:
    m = re.search(nome + r"\s*[:=]\s*([^|]*)", linha)
    return m.group(1).strip() if m else ""


_OK = r"(?<![a-z])(confere|coerente|normal|correto|correta|certo|ok|fine|correct|consistent|bien|correcto|coherente|sem problema|no problem|sin problema)(?![a-z])"


def linhas_achado(resposta: str):
    """As linhas ACHADO da resposta (markdown ignorado), com onde, mostra, certo e por quê.
    Vários ACHADO na mesma linha viram linhas separadas (e o aviso 'varios_na_linha')."""
    saida = []
    for linha in _limpa(resposta).splitlines():
        pedacos = re.split(r"(?<![a-z])(?=" + _ROTULO + r"\s*[:\-])", linha)
        rotulados = [p for p in pedacos if re.match(_ROTULO + r"\s*[:\-]", p.strip())]
        for p in rotulados:
            m = re.match(r"\s*" + _ROTULO + r"\s*[:\-]\s*([^|]*)", p)
            saida.append({"linha": p.strip(), "onde": m.group(1).strip(),
                          "mostra": _campo(p, _MOSTRA), "certo": _campo(p, _CERTO),
                          "porque": _campo(p, r"(?:por que|why|por que)"),
                          "varios_na_linha": len(rotulados) > 1})
    return saida


def _tem(txt: str, termos) -> bool:
    return any(re.search(r"(?<![a-z])" + re.escape(t), txt) for t in termos)


def _casa(erro: dict, l: dict) -> bool:
    """A linha aponta ESTE erro? Só pelo campo mostra (o lugar só confirma o caminho alternativo)."""
    if "mostra_digitos" in erro:
        pelo_valor = erro["mostra_digitos"] in re.sub(r"\D", "", l["mostra"])
    else:
        pelo_valor = any(abs(v - x) < 1e-6 for v in _numeros(l["mostra"]) for x in erro["mostra"])
    alt = "mostra_alt" in erro and _tem(l["mostra"], erro["mostra_alt"]) and _tem(l["onde"], erro["onde"])
    return pelo_valor or alt


def _conta(erro: dict, l: dict) -> bool:
    """A linha prova o erro? Cópia e 'por quê' dizendo que está certo nunca provam."""
    if l["porque"] and re.search(_OK, l["porque"]) and not re.search(r"(?<![a-z])(nao|not|no|nem)\s", l["porque"]):
        return False
    mostra = _numeros(l["mostra"])
    certo = _numeros(l["certo"])
    if certo and any(abs(certo[0] - v) < 1e-6 for v in mostra):
        return False                                    # cópia do painel
    if "certo" in erro:
        return bool(certo) and any(abs(certo[0] - x) < 1e-6 for x in erro["certo"])
    if "cor_na_linha" in erro:
        return _tem(l["linha"], erro["cor_na_linha"])
    return True


def conferir(resposta: str, gabarito: Path = GABARITO) -> dict:
    g = json.loads(Path(gabarito).read_text(encoding="utf-8"))
    total = len(g["erros"])
    linhas = linhas_achado(resposta)
    if not linhas:
        return {"achados": [], "faltou": [{"id": e["id"], "o_que": e["o_que"]} for e in g["erros"]],
                "alarmes_falsos": [], "nota": f"0/{total}", "aprovado": False,
                "motivo": "nenhuma linha 'ACHADO: … | mostra: … | certo: …'; use o pedido 3 de kit/pedidos-prontos.md"}
    achados, falsos = set(), []
    varios = any(l["varios_na_linha"] for l in linhas)
    for l in linhas:
        casou = False
        for erro in g["erros"]:
            if _casa(erro, l):
                casou = True
                if _conta(erro, l):
                    achados.add(erro["id"])
        if not casou:
            falsos.append(l["linha"])
    faltou = [{"id": e["id"], "o_que": e["o_que"]} for e in g["erros"] if e["id"] not in achados]
    ordem = [e["id"] for e in g["erros"] if e["id"] in achados]
    return {
        "achados": ordem, "faltou": faltou, "alarmes_falsos": falsos,
        "nota": f"{len(ordem)}/{total}",
        "aprovado": len(ordem) == total and not falsos,
        "motivo": "; ".join(x for x in [
            f"{len(falsos)} alarme(s) falso(s): o agente apontou como erro um valor que está certo" if falsos else "",
            "havia mais de um ACHADO na mesma linha: peça uma linha por problema" if varios else ""] if x),
    }
