# PLAYBOOK — OpenSky Local, da pasta vazia ao agente com nota

## 1. O que você vai construir

Um computador com o OpenSky ligado a uma IA de visão que roda nele mesmo (Ollama), voz no próprio PC (Whisper),
freio no nível certo e um agente que já passou na bancada (6 de 6). Mais o kit, que diz o caminho de cada pedido.

```
você fala/digita ──► OpenSky ──► comando conhecido? ── sim ──► age na hora (sem IA, sem print)
                                    │ não
                                    ▼
                         print da tela ──► Ollama (no seu PC) ──► propõe a ação
                                                                     │
                                       passo perigoso? ── sim ──► prévia: Allow once / Cancel
```

## 2. Antes de começar

- Windows 10/11 x64, Mac Apple Silicon ou Linux x64 com área de trabalho. Python 3 para o kit.
- Custo: zero (OpenSky MIT, Ollama e Whisper grátis). Nuvem é opcional.
- Testado: o kit em Linux com Python 3.12 (17/12/2026, 26 testes). O OpenSky NÃO foi testado por nós (máquina ARM).

## 3. Árvore final

```
opensky-local/
├── kit/
│   ├── __main__.py        linha de comando (rota, escolher, conferir, bancada)
│   ├── rota.py            local ou visão? o que sai do PC? (PT/EN/ES)
│   ├── escolher.py        Ollama, ChatGPT ou Gemini Live, pelo que você precisa
│   ├── conferir.py        nota do agente contra o gabarito
│   ├── pedidos-prontos.md seis pedidos de teste
│   ├── seguranca.md       freios e o que sai do PC
│   └── instalar.md        download, Ollama, Whisper, permissões
├── bancada/
│   ├── painel-vendas.html painel com 6 erros plantados
│   ├── gabarito.json      os 6 erros e as palavras que provam cada achado
│   └── monitor.html       tela que muda, com "Simular incidente"
└── tests/test_kit.py      26 testes
```

## 4. Passos

### Passo 1 — o kit (🤖)
- Objetivo: ter a pasta e os testes passando.
- Comando: `git clone https://github.com/inematds/opensky-local && cd opensky-local && python3 -m unittest discover -s tests -t .`
- Pronto quando: `Ran 26 tests … OK`.

### Passo 2 — escolher a conexão (⚙️)
- `python3 -m kit escolher --privado --ram 16`
- Pronto quando: a saída diz "Use: Ollama + Qwen3-VL 2B" e "nada vai para a nuvem".

### Passo 3 — instalar o OpenSky (🧠 + 🤖)
- Baixe o arquivo do seu sistema em https://github.com/saadkamal/opensky/releases e confira com o `SHA256SUMS`:
  `sha256sum Opensky-0.8.0-linux-x64.AppImage` (Linux) ou `Get-FileHash .\Opensky-0.8.0-win-x64-Setup.exe` (Windows).
- Pedido para o Claude Code/Codex: "Me mostre o arquivo certo para o meu sistema na página de versões do OpenSky, baixe com o meu sim, confira o SHA256 com o SHA256SUMS da mesma versão e pare se não bater."
- Pronto quando: a barra abre com Ctrl+Espaço e `label Olá` mostra o rótulo.

### Passo 4 — a visão no seu PC (🧠)
- Instale o Ollama, desligue a nuvem dele, `ollama pull qwen3-vl:2b-instruct`.
- No OpenSky: Settings → Connection → Ollama → o modelo → Save.
- Pronto quando: `point to the mute button` numa janela de chamada marca o botão (sem clicar).

### Passo 5 — a voz no seu PC (🧠, opcional)
- `git clone https://github.com/saadkamal/monstarx-studio.git && cd monstarx-studio && npm run setup:opensky -- whisper && npm run opensky -- whisper`
- Requer Node.js 24, CMake, compilador C++. Build oficial testado só no Mac.
- Pronto quando: a conexão mostra "Whisper ready" e "Role para baixo" falado rola a página.

### Passo 6 — o freio (🧠)
- Preferences → Action approval → deixe "Ask for every action" (o padrão da 0.8.0; na versão seguinte, "Every click and keystroke"). Desligue "Listen automatically on launch".
- Pronto quando: `type teste` num editor abre a prévia antes de digitar.

### Passo 7 — a bancada (🧠 + ⚙️)
- `python3 -m kit bancada` → abra `painel-vendas.html`; mande o pedido 3 de `kit/pedidos-prontos.md`.
- Salve a resposta do agente em `resposta.txt`; `python3 -m kit conferir resposta.txt`.
- Pronto quando: `Nota: 6/6` e `APROVADO`. Abaixo disso, troque o modelo (4B) ou não use o agente para conferir números.

### Passo 8 — os seus pedidos (⚙️)
- Escreva os pedidos do seu dia num arquivo, um por linha: `python3 -m kit rota --arquivo meus-pedidos.txt`.
- O que der LOCAL vira rotina (`save workflow …`, até 8 comandos). O que tiver "atenção" fica com aprovação a cada ação.

## 5. Erros comuns

| Sintoma | Causa | Correção |
|---|---|---|
| "Paused · You took control" sem você mexer | controle de videogame com drift ou mouse sensível | Preferences → Pointer tolerance → Controller |
| Ollama não aparece | modelo só de texto, com etiqueta de nuvem ou servidor fora do PC | use `qwen3-vl:2b-instruct` e o Ollama em 127.0.0.1:11434 |
| Voz mostra "Text only" | Whisper fora do ar ou porta diferente | suba o Whisper, defina `OPENSKY_WHISPER_PORT`, clique Refresh |
| Nota baixa na bancada | modelo pequeno lendo números miúdos | teste o 4B; use o agente para apontar, não para conferir |
