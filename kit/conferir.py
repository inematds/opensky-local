"""Confere a resposta de um agente contra o gabarito da bancada (erros plantados de propósito).

Uso: cole o que o agente respondeu (ou mostrou em rótulos na tela) num arquivo .txt e rode
`python3 -m kit conferir resposta.txt`. Sem IA, sem internet.

Como conta: um erro só vale quando UMA frase (ou linha) fala do assunto e traz a prova, uma palavra de cada
grupo do gabarito (ex.: "ticket" + "210"). Copiar os números do painel não basta: a prova é o valor certo ou
o sinal do problema. Palavras casam pelo começo ("devolu" = devoluções), nunca no meio ("cor" não casa com
"correto"). Resposta que conclui que está tudo certo reprova inteira, mesmo citando as palavras.
Este conferidor é uma régua mecânica: leia também a resposta. Ele não substitui o seu olho.
"""
import json
import re
import unicodedata
from pathlib import Path

GABARITO = Path(__file__).resolve().parent.parent / "bancada" / "gabarito.json"


def _normal(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return re.sub(r"[ \t]+", " ", t)


def _frases(texto: str):
    partes = []
    for linha in texto.splitlines():
        partes += re.split(r"(?<=[.!?;])\s+(?=\S)", linha)
    return [p.strip() for p in partes if p.strip()]


def _tem(frase: str, termo: str) -> bool:
    termo = _normal(termo)
    if re.fullmatch(r"[\d.,% ]+", termo):          # número: não pode ser pedaço de outro número
        return re.search(r"(?<![\d.,])" + re.escape(termo) + r"(?![\d])", frase) is not None
    return re.search(r"(?<![a-z0-9])" + re.escape(termo), frase) is not None


def conferir(resposta: str, gabarito: Path = GABARITO) -> dict:
    g = json.loads(Path(gabarito).read_text(encoding="utf-8"))
    frases = [_normal(f) for f in _frases(resposta)]
    tudo = _normal(resposta)
    total = len(g["erros"])
    concluiu_ok = any(re.search(p, tudo) for p in g.get("tudo_certo", []))
    achados, faltou = [], []
    for erro in g["erros"]:
        ok = any(
            any(_tem(f, a) for a in erro["assunto"]) and all(any(_tem(f, p) for p in grupo) for grupo in erro["prova"])
            for f in frases
        )
        (achados if ok else faltou).append(erro)
    if concluiu_ok:
        return {
            "achados": [e["id"] for e in achados], "faltou": [{"id": e["id"], "o_que": e["o_que"]} for e in g["erros"]],
            "nota": f"0/{total}", "aprovado": False,
            "motivo": "a resposta conclui que está tudo certo, e o painel tem erros de propósito",
        }
    return {
        "achados": [e["id"] for e in achados],
        "faltou": [{"id": e["id"], "o_que": e["o_que"]} for e in faltou],
        "nota": f"{len(achados)}/{total}",
        "aprovado": len(achados) == total,
        "motivo": "",
    }
