# OpenSky Local — free kit from INEMA

[![OpenSky Local](guia/assets/banner-en.jpg)](https://inematds.github.io/opensky-local/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 English · 🇪🇸 [Español](README.es.md)**

## What it is

OpenSky is a free, open-source agent that operates your computer through voice or text. It opens apps, clicks, and types on Windows, Mac, and Linux. Simple commands, such as scrolling down a page, run without AI or screenshots. Requests that need to see the screen go to an AI model that can run on your own computer. Before you send a request, this free kit tells you how it will be handled and what leaves your machine. It also recommends a connection based on your needs and scores the agent on a benchmark with deliberately planted errors. You need Python 3 for the kit and OpenSky (Windows x64, Mac Apple Silicon, or Linux x64) for the agent.

## 📖 User guide

Full guide · **https://inematds.github.io/opensky-local/guia/en/**

Build from scratch · [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)

## Prompt to paste into your AI

```text
Read the repository at https://github.com/inematds/opensky-local (the README and the kit folder). Explain in plain language what OpenSky does, what leaves my computer with each connection, and what the risks are. Wait for my approval before installing or changing anything. First, ask me what operating system I use, whether I want everything to stay on my computer, whether I have a ChatGPT subscription, and how much memory I have. Download the kit into a folder of mine, run the tests, and show me that they passed. Run "python3 -m kit escolher" with my answers and explain the recommendation. Once I approve, show me which file to download from the official releases page and how to verify its SHA256 checksum. Then walk me through installation and permissions one step at a time. The first test runs without AI: "label Olá" and "Role para baixo". Then open the kit's benchmark and give me the ready-to-use prompt for the sales dashboard. I'll paste it into OpenSky, and you'll run "python3 -m kit conferir" with its response and tell me the score. Remind me to keep "Ask for every action" enabled before doing anything involving money, sending, or deletion.
```

## Try without installing and where to download

- **Just want to see how it works?** The [guide](https://inematds.github.io/opensky-local/guia/en/) covers the three ways requests are handled, what leaves your computer, and the available safeguards.
- **Where can I download OpenSky?** Official installers are at https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **Where can I download the kit?** The kit comes as a folder of Python files at https://github.com/inematds/opensky-local

## The process from start to finish (8 steps)

🧠 = you · ⚙️ = kit script (no AI, no internet) · 🤖 = the AI working on your behalf

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Test the kit | `python3 -m unittest discover -s tests -t .` → `Ran 26 tests … OK` | ⚙️ |
| 3 | Choose a connection | `python3 -m kit escolher --privado` (or `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Install OpenSky (and Ollama if running locally) | follow the steps in [kit/instalar.md](kit/instalar.md) (in Portuguese) and verify the SHA256 checksum | 🧠 + 🤖 |
| 5 | Run the first test without AI | in the OpenSky bar, enter `label Olá`, `Role para baixo` | 🧠 |
| 6 | See how your requests are handled | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Score the agent | open `bancada/painel-vendas.html`, send prompt 3 from [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (in Portuguese), save the response, and run `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Keep safeguards enabled | keep "Ask for every action" (the default in 0.8.0) under Preferences → Action approval. Select Stop when you step away | 🧠 |

---

## Technical installation

### Prerequisites

- Python 3 (tested with 3.12 on Linux, 17/12/2026). Uses only the standard library. On Windows, replace `python3` with `py`.
- OpenSky 0.8.0 on Windows 10/11 x64, macOS on Apple Silicon, or Linux x64. **We didn't test the app** because our machine runs Linux on ARM.
- For local AI, use Ollama with `qwen3-vl:2b-instruct`. For local voice, use Whisper from the official helper ([kit/instalar.md](kit/instalar.md) (in Portuguese)).

### What's in the kit

| File | What it does |
|---|---|
| `kit/rota.py` | Tells you whether a request runs as a local command (no AI, no screenshot) or goes to a vision model. Accepts Portuguese, English, and Spanish, and flags requests involving money, sending, or deletion. |
| `kit/escolher.py` | Recommends Ollama, ChatGPT via subscription, or Gemini Live based on your needs, and reports what leaves your computer and the measured figure. |
| `kit/conferir.py` | Scores the agent's response on the benchmark. The prompt asks for one line per issue in the format `FINDING: where \| shows: value \| correct: value \| why`. The checker compares the VALUES against the answer key (6 planted errors). The `shows` field must contain the incorrect value, and the `correct` field must start with the correct value. Copying values or using the `why` field to say the displayed value is correct earns no credit. A false alarm results in a failing score. Accepts BR, EN, and ES number formats. |
| `bancada/painel-vendas.html` + `gabarito.json` | Fictional sales dashboard with an incorrect average order value, conversion rate, and total, a switched color, a clipped impossible number, and a spike in returns. |
| `bancada/monitor.html` | Server monitor that updates every second, with a "Simulate incident" button that raises the temperature above 80 °C. |
| `kit/pedidos-prontos.md` | Six prompts for testing OpenSky (PT, with EN and ES). |
| `kit/seguranca.md` | Covers the available safeguards, their limits, and what leaves your computer with each connection. |
| `kit/instalar.md` | Covers downloads, Ollama, Whisper, permissions, and settings based on the official pages. |

### Commands

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Tests (26)

`python3 -m unittest discover -s tests -t .` covers local commands in PT/EN/ES, requests that need vision,
preview warnings triggered by a number, warnings for risky requests, empty input, summary calculations, the guarantee that private mode
never recommends a cloud connection, the Gemini Live warning, rejection when memory is low, a 6/6 score for the correct response in PT, EN, and ES
(with numbers written in different formats), no credit for a wrong value in the `correct` field, failure on a false alarm, free-form text
that is skipped during scoring, copied values with the `correct` field missing, copied values marked as correct, a false alarm
with a similar name, multiple FINDING entries on the same line, agreement between the answer key and the dashboard, and both command-line exit codes.

## Based on

The official OpenSky repository, https://github.com/saadkamal/opensky (MIT, version 0.8.0, reviewed on 17/12/2026),
including README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md, and docs/costs.md. The figures
come from measurements in that repository taken on a Mac M3 Max with 48 GB of memory. This is an unofficial kit. The image at the top of the guide is a frame from the official demo (MIT). The kitchen scenes in the demos come from Mixkit under the [Mixkit Stock Video Free License](https://mixkit.co/license/#videoFree).

## License

MIT. OpenSky's own license (MIT) is available in the official repository.