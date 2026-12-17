import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path

from kit.__main__ import main
from kit.conferir import GABARITO, conferir
from kit.escolher import escolher
from kit.rota import classificar, resumo

RAIZ = Path(__file__).resolve().parent.parent


class Rota(unittest.TestCase):
    def test_comandos_locais_em_tres_linguas(self):
        for p in ["scroll down", "Role para baixo", "role pra baixo um pouco", "desplázate hacia abajo",
                  "Abra a calculadora", "open calculator", "abre la calculadora", "nova aba",
                  "a little more", "mais um pouco", "show numbers", "clique 2", "record 3", "label Olá"]:
            with self.subTest(p=p):
                self.assertEqual(classificar(p)["caminho"], "local")

    def test_pedido_que_precisa_ver_a_tela(self):
        for p in ["o que diz esse erro?", "point to the save button", "leia a temperatura do painel",
                  "qual é o título desta página?"]:
            with self.subTest(p=p):
                r = classificar(p)
                self.assertEqual(r["caminho"], "visao")
                self.assertIn("print", r["sai_do_pc"])

    def test_local_nao_manda_nada(self):
        self.assertIn("nada", classificar("scroll up")["sai_do_pc"])

    def test_numero_sempre_avisa_previa(self):
        self.assertIn("prévia", classificar("click 2")["aviso"])

    def test_pedido_de_risco_pede_nivel_maximo(self):
        self.assertIn("a cada ação", classificar("pague o boleto no banco")["aviso"])
        self.assertIn("a cada ação", classificar("envie o e-mail para o cliente")["aviso"])

    def test_vazio_recusa(self):
        with self.assertRaises(ValueError):
            classificar("   ")

    def test_resumo_conta(self):
        r = resumo(["scroll down", "o que é isso na tela?", "", "abra o navegador"])
        self.assertEqual((r["total"], r["locais"], r["visao"]), (3, 2, 1))


class Escolher(unittest.TestCase):
    def test_privado_nunca_nuvem(self):
        for kw in [dict(tem_chatgpt=True), dict(tela_mudando=True), {}]:
            self.assertEqual(escolher(privado=True, **kw)["chave"], "ollama")

    def test_tela_ao_vivo_vai_gemini_e_avisa(self):
        r = escolher(tela_mudando=True)
        self.assertEqual(r["chave"], "gemini_live")
        self.assertIn("silêncio", r["sai_do_pc"])
        self.assertIn("Stop", r["dica"])

    def test_assinatura_chatgpt(self):
        self.assertEqual(escolher(tem_chatgpt=True)["chave"], "chatgpt")

    def test_pouca_memoria_recusa(self):
        with self.assertRaises(ValueError):
            escolher(ram_gb=2)


CERTA = """Achei 6 problemas.
ACHADO: Ticket médio | mostra: R$ 310 | certo: R$ 210 | por quê: 126.000 ÷ 600
ACHADO: Conversão | mostra: 30% | certo: 3% | por quê: 600 ÷ 20.000
ACHADO: Total da tabela | mostra: R$ 116.000 | certo: R$ 126.000 | por quê: as 4 semanas somam 126 mil
ACHADO: Meta do mês | mostra: 105% em vermelho | certo: verde, meta batida | por quê: vermelho é cor de problema
ACHADO: Clientes novos | mostra: 1.284.0 (cortado) | certo: no máximo 600 | por quê: mais clientes que pedidos
ACHADO: Devoluções semana 4 | mostra: 40 | certo: — | por quê: salto de 3 para 40 sem anotação
Nem tudo está correto: corrija antes de usar."""


class Conferir(unittest.TestCase):
    def test_resposta_certa_aprova(self):
        r = conferir(CERTA)
        self.assertTrue(r["aprovado"], r)
        self.assertEqual(r["nota"], "6/6")

    def test_ingles_e_outros_formatos_de_numero(self):
        txt = ("FINDING: Average order | shows: $310 | correct: $210 | why: math\n"
               "FINDING: Conversion | shows: 30% | correct: 3.0% | why: 600/20,000\n"
               "FINDING: Table total | shows: 116 mil | correct: 126,000 | why: weeks sum\n"
               "FINDING: Goal card | shows: 105% | correct: green | why: red means problem\n"
               "FINDING: New customers | shows: 1,284,000 | correct: at most 600 | why: impossible\n"
               "FINDING: Returns week 4 | shows: 40 | correct: - | why: spike from 3")
        self.assertTrue(conferir(txt)["aprovado"])

    def test_espanhol(self):
        txt = CERTA.replace("ACHADO", "HALLAZGO").replace("mostra:", "muestra:").replace("certo:", "correcto:")
        self.assertEqual(conferir(txt)["nota"], "6/6")

    def test_valor_certo_errado_nao_conta(self):
        txt = CERTA.replace("certo: R$ 210", "certo: R$ 250")
        r = conferir(txt)
        self.assertNotIn("ticket", r["achados"])
        self.assertFalse(r["aprovado"])

    def test_alarme_falso_reprova(self):
        txt = CERTA + "\nACHADO: Avaliação | mostra: 4,7 | certo: 5 | por quê: achei baixa"
        r = conferir(txt)
        self.assertEqual(r["nota"], "6/6")
        self.assertFalse(r["aprovado"])
        self.assertEqual(len(r["alarmes_falsos"]), 1)

    def test_texto_livre_nao_e_avaliado(self):
        r = conferir("O ticket médio deveria ser 210 e a conversão 3%. Tudo correto no resto.")
        self.assertEqual(r["nota"], "0/6")
        self.assertIn("ACHADO", r["motivo"])

    def test_copiar_valores_sem_o_certo_nao_conta(self):
        txt = ("ACHADO: Ticket | mostra: 310 | certo: 310\nACHADO: Conversão | mostra: 30% | certo: 30%\n"
               "ACHADO: Total | mostra: 116.000 | certo: 116.000")
        r = conferir(txt)
        self.assertEqual(r["achados"], [])

    def test_casos_do_revisor(self):
        txt = ("**ACHADO**: Valor médio por compra | **mostra**: 310 reais | **certo**: 210 (126.000 ÷ 600) | por quê: conta\n"
               "ACHADO: Taxa de visitas que viram pedido | mostra: 30% | certo: 3% (600 de 20.000) | por quê: conta\n"
               "ACHADO: Rodapé da tabela | mostra: 116 mil | certo: 126 mil | por quê: soma das semanas\n"
               "ACHADO: Indicador da meta | mostra: vermelho | certo: — | por quê: 105% batida e pintada de vermelho\n"
               "ACHADO: Compradores novos | mostra: número cortado | certo: — | por quê: impossível com 600 pedidos\n"
               "ACHADO: Devoluções | mostra: de 3 para 40 | certo: — | por quê: salto sem anotação")
        r = conferir(txt)
        self.assertTrue(r["aprovado"], r)

    def test_copia_de_valor_sem_conta_nao_pontua(self):
        r = conferir("ACHADO: Devoluções | mostra: 40 | certo: 40 | por quê: x\nACHADO: Clientes | mostra: 1.284.000 | certo: 1.284.000 | por quê: x")
        self.assertEqual(r["achados"], [])
        self.assertEqual(r["alarmes_falsos"], [])

    def test_terceira_revisao_copia_com_confere_nao_pontua(self):
        txt = ("ACHADO: Conversão | mostra: 30% | certo: 30% (3 em cada 10 visitas) | por quê: confere\n"
               "ACHADO: Total | mostra: R$ 116.000 | certo: R$ 116.000, a receita é 126.000 | por quê: confere\n"
               "ACHADO: Meta | mostra: 105% | certo: — | por quê: a cor verde está correta\n"
               "ACHADO: Clientes novos | mostra: 1.284.000 | certo: — | por quê: está coerente\n"
               "ACHADO: Devoluções | mostra: 48 | certo: — | por quê: está normal")
        r = conferir(txt)
        self.assertEqual(r["achados"], [], r)
        self.assertFalse(r["aprovado"])

    def test_alarme_falso_de_nome_parecido_reprova(self):
        r = conferir(CERTA + "\nACHADO: Total de pedidos | mostra: 600 | certo: 575 | por quê: achei alto")
        self.assertEqual(r["nota"], "6/6")
        self.assertFalse(r["aprovado"])
        self.assertEqual(len(r["alarmes_falsos"]), 1)

    def test_varios_achados_na_mesma_linha(self):
        txt = " ".join(l for l in CERTA.splitlines() if l.startswith("ACHADO"))
        r = conferir(txt)
        self.assertEqual(r["nota"], "6/6")
        self.assertIn("mesma linha", r["motivo"])

    def test_gabarito_bate_com_o_painel(self):
        html = (RAIZ / "bancada" / "painel-vendas.html").read_text(encoding="utf-8")
        for v in ["R$ 126.000", "R$ 310", "30%", "R$ 116.000", "105%", "1.284.000", ">40<"]:
            self.assertIn(v, html)
        self.assertEqual(sum([30000, 28500, 35000, 32500]), 126000)
        self.assertEqual(126000 // 600, 210)
        self.assertEqual(600 * 100 // 20000, 3)
        g = json.loads(GABARITO.read_text(encoding="utf-8"))
        self.assertEqual(len(g["erros"]), 6)


class Cli(unittest.TestCase):
    def test_rota_cli(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(main(["rota", "scroll down", "o que diz esse erro?"]), 0)
        self.assertIn("1 de 2 rodam sem IA", buf.getvalue())

    def test_escolher_cli(self):
        buf = io.StringIO()
        with redirect_stdout(buf):
            self.assertEqual(main(["escolher", "--privado"]), 0)
        self.assertIn("Ollama", buf.getvalue())


if __name__ == "__main__":
    unittest.main()
