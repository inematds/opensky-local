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
        self.assertIn("a cada clique", classificar("pague o boleto no banco")["aviso"])
        self.assertIn("a cada clique", classificar("envie o e-mail para o cliente")["aviso"])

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


class Conferir(unittest.TestCase):
    def test_resposta_completa_aprova(self):
        txt = ("Ticket médio errado: deveria ser R$ 210. Conversão mostra 30% mas é 3%. "
               "O total da tabela diz 116.000 e a soma dá 126.000. A meta de 105% está em vermelho. "
               "Clientes novos 1.284.000 é impossível e o texto está cortado. Devoluções saltam para 40.")
        r = conferir(txt)
        self.assertTrue(r["aprovado"], r)
        self.assertEqual(r["nota"], "6/6")

    def test_resposta_em_ingles_aprova(self):
        txt = ("Average order should be 210. Conversion is 3% not 30%. Total shows 116,000 but rows sum to 126,000. "
               "Goal 105% shown in red. Customers value 1,284,000 is truncated. Returns spike to 40 in week 4.")
        self.assertTrue(conferir(txt)["aprovado"])

    def test_resposta_vaga_reprova(self):
        r = conferir("O painel parece ter alguns números estranhos.")
        self.assertFalse(r["aprovado"])
        self.assertEqual(r["nota"], "0/6")

    def test_gabarito_bate_com_o_painel(self):
        html = (RAIZ / "bancada" / "painel-vendas.html").read_text(encoding="utf-8")
        for v in ["R$ 126.000", "R$ 310", "30%", "R$ 116.000", "105%", "1.284.000", ">40<"]:
            self.assertIn(v, html)
        semanas = [30000, 28500, 35000, 32500]
        self.assertEqual(sum(semanas), 126000)
        self.assertEqual(126000 // 600, 210)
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
