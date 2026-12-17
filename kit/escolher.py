"""Escolhe a conexão do OpenSky pelo que você precisa e diz o que sai do seu computador.

Fonte: README, SECURITY.md, docs/local.md e docs/costs.md do repositório oficial
github.com/saadkamal/opensky (versão 0.8.0, conferidos em 17/12/2026).
"""

CONEXOES = {
    "ollama": {
        "nome": "Ollama + Qwen3-VL 2B (tudo no seu computador)",
        "custo": "zero: roda na sua máquina",
        "sai_do_pc": "nada vai para a nuvem; só o download do modelo (uma vez)",
        "precisa": "Ollama instalado, `ollama pull qwen3-vl:2b-instruct`, nuvem do Ollama desligada; Whisper local para voz",
        "medido": "acertou 7 de 7 botões em 1,14 s (mediana) no teste oficial, num Mac M3 Max",
    },
    "chatgpt": {
        "nome": "ChatGPT pela sua assinatura (via Codex) + Whisper local",
        "custo": "o seu plano do ChatGPT, com os limites dele",
        "sai_do_pc": "pedidos que precisam ver a tela mandam o texto e um print para o ChatGPT; a voz fica no PC com o Whisper",
        "precisa": "login do ChatGPT pelo Codex e o Whisper local (padrão nos apps de Mac e Windows depois da 0.8.0)",
        "medido": "rolagem por voz em 266 ms do fim da fala, no teste oficial",
    },
    "gemini_live": {
        "nome": "Gemini Live (chave grátis do Google AI Studio)",
        "custo": "cota grátis do AI Studio; depois paga por uso",
        "sai_do_pc": "microfone e tela principal o tempo todo enquanto escuta, inclusive no silêncio; no plano grátis o Google pode usar o que você manda",
        "precisa": "chave do Google AI Studio colada em Settings → Connection → Gemini Live",
        "medido": "mais rápido para acompanhar a tela mudando enquanto você fala",
    },
}


def escolher(privado: bool = False, voz: bool = True, tem_chatgpt: bool = False,
             ram_gb: int = 16, tela_mudando: bool = False) -> dict:
    """Recomenda uma conexão. privado=True nunca devolve nuvem."""
    if ram_gb < 4:
        raise ValueError("ram_gb abaixo de 4: o modelo local de 2B não cabe; use só os comandos locais")
    if privado:
        chave = "ollama"
        porque = "você pediu que nada saia do computador"
    elif tela_mudando and voz:
        chave = "gemini_live"
        porque = "você quer que ele acompanhe a tela mudando enquanto fala"
    elif tem_chatgpt:
        chave = "chatgpt"
        porque = "você já paga o ChatGPT e a voz fica no PC com o Whisper"
    else:
        chave = "ollama"
        porque = "sem assinatura e sem pressa de tela ao vivo, o local é grátis e privado"
    rec = dict(CONEXOES[chave])
    rec["chave"] = chave
    rec["porque"] = porque
    rec["dica"] = "comandos simples (rolar, abrir app, nova aba) rodam sem IA em qualquer conexão"
    if chave == "gemini_live":
        rec["dica"] += "; aperte Stop quando sair de perto e feche janelas privadas"
    return rec
