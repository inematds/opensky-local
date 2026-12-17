"""Rota de um pedido no OpenSky: comando local (sem IA, sem print) ou pedido que precisa da IA ver a tela.

Baseado na lista oficial de comandos locais do OpenSky 0.8.0 (docs/commands.md e README do
repositório github.com/saadkamal/opensky, conferidos em 17/12/2026). Este arquivo NÃO controla o
computador: ele só diz, antes de você mandar, qual caminho o pedido vai seguir e o que sai da máquina.
"""
import re
import unicodedata

# (padrão regex, comando em inglês que o OpenSky entende, o que acontece)
# O OpenSky aceita o comando em inglês em qualquer idioma; alguns também em português (Role para baixo...).
_LOCAIS = [
    # rolar
    (r"^(scroll|role|rolar|desca|descer|desplaza(te)?|baja|bajar)( para| pra| hacia)? (down|baixo|abajo)( a bit| a little| um pouco| un poco)?( \d+)?$", "scroll down", "rola a página sob o ponteiro"),
    (r"^(scroll|role|rolar|suba|subir|desplaza(te)?|sube)( para| pra| hacia)? (up|cima|arriba)( a bit| a little| um pouco| un poco)?( \d+)?$", "scroll up", "rola a página para cima"),
    (r"^(a little more|a bit more|mais um pouco|um pouco mais|un poco mas)$", "a little more", "rola mais 200 no mesmo sentido (até 15 s depois)"),
    (r"^(scroll to the (top|bottom)|(va|vai|ir) (para|pro|ao) (o )?(topo|inicio|fim|final)|(ve|ir) al (inicio|final))$", "scroll to the top/bottom", "pula para o começo ou o fim"),
    (r"^(page (up|down)|pagina (acima|abaixo|arriba|abajo))$", "page up/down", "tecla de página"),
    # abrir
    (r"^(open|abra|abrir|abre)( a| o| el| la)? (calculator|calculadora)$", "open calculator", "abre a calculadora"),
    (r"^(open|abra|abrir|abre)( o| el)? (browser|navegador)$", "open browser", "abre o navegador"),
    (r"^(open|abra|abrir|abre)( os| o| a| las| los| el)? (files|arquivos|archivos|downloads|descargas)$", "open files/downloads", "abre a pasta"),
    (r"^(open a new tab|new tab|nova aba|abra uma nova aba|nueva pestana|abre una nueva pestana)$", "new tab", "atalho de nova aba"),
    (r"^(next tab|proxima aba|siguiente pestana)$", "next tab", "atalho de próxima aba"),
    (r"^(zoom in|zoom out|reset zoom|aumente o zoom|diminua o zoom)$", "zoom in/out", "atalho de zoom"),
    (r"^(switch apps|trocar de app|troque de app|cambiar de app)$", "switch apps", "Alt+Tab ou Command+Tab"),
    # clicar e digitar no ponteiro
    (r"^(click|double click|right click|clique|clique duplo|clique direito|haz clic)$", "click", "clica onde o ponteiro já está"),
    (r"^(type|digite|escreva|escribe) .+", "type <texto>", "digita o texto no app da frente"),
    (r"^(press|aperte|pressione|pulsa) .+", "press <tecla>", "manda o atalho de teclado"),
    (r"^(bold the selection|negrito na selecao|negrita la seleccion)$", "bold the selection", "atalho de negrito"),
    (r"^(select all|selecione tudo|selecciona todo)$", "select all", "Ctrl+A / Command+A"),
    # tela
    (r"^(label|rotulo|etiqueta) .+", "label <texto>", "mostra um rótulo na tela"),
    (r"^(screenshot|print( da tela)?|captura( de pantalla)?)$", "screenshot", "copia a tela para a área de transferência"),
    (r"^(record|grave|gravar|graba) \d+", "record <segundos>", "grava 1 a 15 s de vídeo mudo"),
    # números e rotinas
    (r"^(show numbers|mostre os numeros|muestra los numeros|hide numbers|esconda os numeros)$", "show/hide numbers", "numera os botões da janela (até 48)"),
    (r"^(click|clique( no)?( numero)?|haz clic en el) \d+$", "click <número>", "escolhe o botão pelo número (sempre pede aprovação)"),
    (r"^(run workflow|rode a rotina|ejecuta la rutina) .+", "run workflow <nome>", "repete uma rotina salva de até 8 comandos"),
    (r"^(list workflows|liste as rotinas|lista las rutinas)$", "list workflows", "lista as rotinas salvas"),
]

_PEDE_APROVACAO = {"click <número>"}
_COM_RISCO = re.compile(r"\b(pag|compr|envi|mand|post|public|apag|delet|exclu|borr|instal|aceit|transfer|pix|senha|password|pay|buy|send|delete|install)\w*")


def _normal(txt: str) -> str:
    t = unicodedata.normalize("NFKD", txt.strip().lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[.!?¿¡,;]+$", "", t)
    return re.sub(r"\s+", " ", t)


def classificar(pedido: str) -> dict:
    """Diz o caminho de um pedido. Retorna dict com caminho, comando, o_que_faz, sai_do_pc e aviso."""
    t = _normal(pedido)
    if not t:
        raise ValueError("pedido vazio")
    for padrao, comando, faz in _LOCAIS:
        if re.match(padrao, t):
            aviso = ""
            if comando in _PEDE_APROVACAO:
                aviso = "confira o número na prévia antes de aprovar"
            elif comando in ("type <texto>", "press <tecla>", "click"):
                aviso = "comando local age na hora: deixe o app certo na frente"
            return {
                "pedido": pedido, "caminho": "local", "comando": comando, "o_que_faz": faz,
                "sai_do_pc": "nada: sem IA e sem print da tela", "aviso": aviso,
            }
    aviso = ""
    if _COM_RISCO.search(t):
        aviso = "pedido mexe com dinheiro, envio, exclusão ou instalação: mantenha a aprovação a cada ação ('Ask for every action')"
    return {
        "pedido": pedido, "caminho": "visao", "comando": "", "o_que_faz": "a IA recebe o pedido e um print atual da tela, e propõe a ação",
        "sai_do_pc": "o pedido e o print vão para o modelo escolhido (fica no PC só com Ollama, MonstarX Studio ou MiniCPM)",
        "aviso": aviso,
    }


def resumo(pedidos):
    """Classifica uma lista e conta quantos dispensam a IA."""
    itens = [classificar(p) for p in pedidos if p.strip()]
    locais = sum(1 for i in itens if i["caminho"] == "local")
    return {"itens": itens, "total": len(itens), "locais": locais, "visao": len(itens) - locais}
