"""Kit opensky-local — linha de comando.

  python3 -m kit rota "role para baixo" "o que diz esse erro?"   caminho de cada pedido (local ou visão)
  python3 -m kit rota --arquivo pedidos.txt                       um pedido por linha, com a conta no fim
  python3 -m kit escolher [--privado] [--sem-voz] [--chatgpt] [--tela-ao-vivo] [--ram 16]
  python3 -m kit conferir resposta.txt                            nota do agente na bancada (erros plantados)
  python3 -m kit bancada                                          caminho das páginas de teste
"""
import argparse
import sys
from pathlib import Path

from .conferir import conferir
from .escolher import escolher
from .rota import classificar, resumo

RAIZ = Path(__file__).resolve().parent.parent


def _rota(a):
    pedidos = list(a.pedidos)
    if a.arquivo:
        pedidos += Path(a.arquivo).read_text(encoding="utf-8").splitlines()
    if not pedidos:
        print("diga ao menos um pedido", file=sys.stderr)
        return 2
    r = resumo(pedidos)
    for i in r["itens"]:
        marca = "LOCAL " if i["caminho"] == "local" else "VISÃO "
        cmd = f" → {i['comando']}" if i["comando"] else ""
        print(f"{marca} {i['pedido']}{cmd}")
        print(f"        sai do PC: {i['sai_do_pc']}")
        if i["aviso"]:
            print(f"        atenção: {i['aviso']}")
    print(f"\n{r['locais']} de {r['total']} rodam sem IA e sem print; {r['visao']} precisam da IA ver a tela.")
    return 0


def _escolher(a):
    r = escolher(privado=a.privado, voz=not a.sem_voz, tem_chatgpt=a.chatgpt,
                 ram_gb=a.ram, tela_mudando=a.tela_ao_vivo)
    print(f"Use: {r['nome']}\nPor quê: {r['porque']}\nCusto: {r['custo']}\n"
          f"Sai do PC: {r['sai_do_pc']}\nPrecisa: {r['precisa']}\nMedido: {r['medido']}\nDica: {r['dica']}")
    return 0


def _conferir(a):
    r = conferir(Path(a.resposta).read_text(encoding="utf-8"))
    print(f"Nota: {r['nota']} erros plantados achados" + (f" ({', '.join(r['achados'])})" if r["achados"] else ""))
    if r.get("motivo"):
        print(f"  {r['motivo']}")
    for f in r.get("alarmes_falsos", []):
        print(f"  alarme falso: {f}")
    for f in r["faltou"]:
        print(f"  faltou: {f['o_que']}")
    print("APROVADO" if r["aprovado"] else "REPROVADO")
    return 0 if r["aprovado"] else 1


def main(argv=None):
    p = argparse.ArgumentParser(prog="python3 -m kit", description="Kit opensky-local (INEMA)")
    s = p.add_subparsers(dest="cmd", required=True)
    r = s.add_parser("rota", help="local ou visão?")
    r.add_argument("pedidos", nargs="*")
    r.add_argument("--arquivo")
    e = s.add_parser("escolher", help="qual conexão usar")
    e.add_argument("--privado", action="store_true")
    e.add_argument("--sem-voz", action="store_true")
    e.add_argument("--chatgpt", action="store_true")
    e.add_argument("--tela-ao-vivo", action="store_true")
    e.add_argument("--ram", type=int, default=16)
    c = s.add_parser("conferir", help="nota do agente na bancada")
    c.add_argument("resposta")
    s.add_parser("bancada", help="onde estão as páginas de teste")
    a = p.parse_args(argv)
    if a.cmd == "rota":
        return _rota(a)
    if a.cmd == "escolher":
        try:
            return _escolher(a)
        except ValueError as err:
            print(err, file=sys.stderr)
            return 2
    if a.cmd == "conferir":
        return _conferir(a)
    print(RAIZ / "bancada" / "painel-vendas.html")
    print(RAIZ / "bancada" / "monitor.html")
    return 0


if __name__ == "__main__":
    sys.exit(main())
