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


def _normal(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def _numero(txt: str):
    """Primeiro número do campo, em reais/porcentagem/milhar, em formato BR, EN ou ES. None se não houver."""
    t = _normal(txt)
    m = re.search(r"\d[\d.,]*", t)
    if not m:
        return None
    bruto = m.group(0).rstrip(".,")
    resto = t[m.end():m.end() + 8]
    if "." in bruto and "," in bruto:
        dec = "." if bruto.rfind(".") > bruto.rfind(",") else ","
        mil = "," if dec == "." else "."
        v = float(bruto.replace(mil, "").replace(dec, "."))
    elif bruto.count(".") > 1 or bruto.count(",") > 1:
        v = float(re.sub(r"[.,]", "", bruto))
    elif re.fullmatch(r"\d{1,3}[.,]\d{3}", bruto):
        v = float(re.sub(r"[.,]", "", bruto))
    else:
        v = float(bruto.replace(",", "."))
    if re.match(r"\s*(mil|k)\b", resto):
        v *= 1000
    elif re.match(r"\s*(milh|million|millon)", resto):
        v *= 1_000_000
    return v


def _campo(linha: str, nome: str) -> str:
    m = re.search(nome + r"\s*[:=]\s*([^|]*)", linha)
    return m.group(1).strip() if m else ""


def linhas_achado(resposta: str):
    """As linhas ACHADO da resposta, com os campos mostra e certo."""
    saida = []
    for linha in _normal(resposta).splitlines():
        if re.search(r"(?<![a-z])" + _ROTULO + r"\s*[:\-]", linha):
            saida.append({"linha": linha.strip(), "mostra": _campo(linha, _MOSTRA), "certo": _campo(linha, _CERTO)})
    return saida


def _bate_mostra(erro: dict, mostra: str) -> bool:
    if "mostra_digitos" in erro:
        return re.sub(r"\D", "", mostra).startswith(erro["mostra_digitos"])
    v = _numero(mostra)
    return v is not None and any(abs(v - x) < 1e-6 for x in erro["mostra"])


def _bate_certo(erro: dict, certo: str) -> bool:
    if "certo" in erro:
        v = _numero(certo)
        return v is not None and any(abs(v - x) < 1e-6 for x in erro["certo"])
    if "certo_cor" in erro:
        return any(c in certo for c in erro["certo_cor"])
    return True


def conferir(resposta: str, gabarito: Path = GABARITO) -> dict:
    g = json.loads(Path(gabarito).read_text(encoding="utf-8"))
    total = len(g["erros"])
    linhas = linhas_achado(resposta)
    if not linhas:
        return {"achados": [], "faltou": [{"id": e["id"], "o_que": e["o_que"]} for e in g["erros"]],
                "alarmes_falsos": [], "nota": f"0/{total}", "aprovado": False,
                "motivo": "nenhuma linha 'ACHADO: … | mostra: … | certo: …'; use o pedido 3 de kit/pedidos-prontos.md"}
    achados, falsos, usadas = set(), [], set()
    for i, l in enumerate(linhas):
        for erro in g["erros"]:
            if _bate_mostra(erro, l["mostra"]):
                usadas.add(i)
                if _bate_certo(erro, l["certo"]):
                    achados.add(erro["id"])
        if i not in usadas:
            falsos.append(l["linha"])
    faltou = [{"id": e["id"], "o_que": e["o_que"]} for e in g["erros"] if e["id"] not in achados]
    ordem = [e["id"] for e in g["erros"] if e["id"] in achados]
    return {
        "achados": ordem, "faltou": faltou, "alarmes_falsos": falsos,
        "nota": f"{len(ordem)}/{total}",
        "aprovado": len(ordem) == total and not falsos,
        "motivo": f"{len(falsos)} alarme(s) falso(s): o agente apontou como erro um valor que está certo" if falsos else "",
    }
