"""Confere a resposta de um agente contra o gabarito da bancada (erros plantados de propósito).

Uso: cole o que o agente respondeu (ou mostrou em faixas na tela) num arquivo .txt e rode
`python3 -m kit conferir resposta.txt`. Um erro conta como achado quando a resposta tem uma palavra
de CADA grupo do gabarito (ex.: "ticket" + "210"). Sem IA, sem internet.
"""
import json
import unicodedata
from pathlib import Path

GABARITO = Path(__file__).resolve().parent.parent / "bancada" / "gabarito.json"


def _normal(t: str) -> str:
    t = unicodedata.normalize("NFKD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def conferir(resposta: str, gabarito: Path = GABARITO) -> dict:
    g = json.loads(Path(gabarito).read_text(encoding="utf-8"))
    texto = _normal(resposta)
    achados, faltou = [], []
    for erro in g["erros"]:
        ok = all(any(_normal(p) in texto for p in grupo) for grupo in erro["acha_se"])
        (achados if ok else faltou).append(erro)
    total = len(g["erros"])
    return {
        "achados": [e["id"] for e in achados],
        "faltou": [{"id": e["id"], "o_que": e["o_que"]} for e in faltou],
        "nota": f"{len(achados)}/{total}",
        "aprovado": len(achados) == total,
    }
