# OpenSky Local — free kit from INEMA

[![OpenSky Local](guia/assets/banner-en.jpg)](https://inematds.github.io/opensky-local/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 English · 🇪🇸 [Español](README.es.md)**

## What it is

OpenSky is a free, open-source agent that controls your computer through voice or text. It opens apps, clicks, and types on Windows, Mac, and Linux. Simple commands like scrolling run locally without AI or screenshots. Requests that need to see the screen go to an AI model that can run on your own computer. This free kit tells you how each request will be handled and what will leave your machine before you send it. It also recommends a connection and scores the agent on a test bench with deliberate errors. You need Python 3 for the kit and OpenSky (Windows x64, Mac Apple Silicon, or Linux x64) for the agent.

## 📖 User guide

Full guide: **https://inematds.github.io/opensky-local/guia/en/**

Build from scratch: [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)

## Prompt to paste into your AI assistant

```text
Read the repository at https://github.com/inematds/opensky-local (the README and the kit folder). Explain in plain language what OpenSky does, what leaves my computer with each connection, and what the risks are. Wait for my approval before installing or changing anything. First, ask me what operating system I use, whether I want to keep all data on my computer, whether I have a ChatGPT subscription, and how much memory I have. Download the kit to a folder of mine, run the tests, and show me that they passed. Run "python3 -m kit escolher" with my answers and explain the recommendation. Once I approve, show me the right file on the official releases page and how to verify its SHA256, then walk me through installation and permissions one step at a time. The first test runs without AI: "label Olá" and "Role para baixo". Then open the kit's test bench and give me the ready-to-use sales dashboard prompt. I'll paste it into OpenSky. Run "python3 -m kit conferir" with its response and tell me the score. Remind me to keep "Ask for every action" enabled before doing anything involving money, sending something, or deleting anything.
```

## Try it without installing and find downloads

- **Just want to see how it works?** The [guide](https://inematds.github.io/opensky-local/guia/en/) explains the three ways to run OpenSky, what leaves your computer, and what safeguards are available.
- **Where can I download OpenSky?** Official installers are at https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **Where can I download the kit?** Get the folder of Python files at https://github.com/inematds/opensky-local. The kit runs without an installer.

## The process from start to finish (8 steps)

🧠 = you · ⚙️ = kit script (no AI, no internet) · 🤖 = the AI working for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Test the kit | `python3 -m unittest discover -s tests -t .` → `Ran 23 tests … OK` | ⚙️ |
| 3 | Choose a connection | `python3 -m kit escolher --privado` (or `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Install OpenSky (and Ollama for local AI) | Follow the steps in [kit/instalar.md](kit/instalar.md) (in Portuguese) and verify the SHA256 | 🧠 + 🤖 |
| 5 | Run the first test without AI | In the OpenSky bar, enter `label Olá`, then `Role para baixo` | 🧠 |
| 6 | See how your requests are handled | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Score the agent | Open `bancada/painel-vendas.html`, submit prompt 3 from [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (in Portuguese), save the response, and run `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Keep action approval on | Keep "Ask for every action" (the default in 0.8.0) under Preferences → Action approval. Click Stop when you leave | 🧠 |

---

## Technical setup

### Prerequisites

- Python 3 (tested with 3.12 on Linux, 17/12/2026). Uses only the standard library. On Windows, replace `python3` with `py`.
- OpenSky 0.8.0 on Windows 10/11 x64, macOS on Apple Silicon, or Linux x64. **We did not test the app** because our machine runs Linux on ARM.
- For local AI, use Ollama with `qwen3-vl:2b-instruct`. For local voice processing, use Whisper from the official helper ([kit/instalar.md](kit/instalar.md) (in Portuguese)).

### What's in the kit

| File | What it does |
|---|---|
| `kit/rota.py` | Tells you whether a request runs as a local command (no AI, no screenshot) or goes to the vision model. Accepts Portuguese, English, and Spanish and flags requests involving money, sending something, or deleting anything. |
| `kit/escolher.py` | Recommends Ollama, ChatGPT through your subscription, or Gemini Live based on your needs. It tells you what leaves your computer and gives the measured figure. |
| `kit/conferir.py` | Scores the agent's response on the test bench. The prompt asks for one `FINDING: where \| shows: value \| correct: value \| why` line per issue. The checker compares the VALUES with the answer key (6 deliberate errors) and counts false alarms. It accepts BR, EN, and ES number formats. |
| `bancada/painel-vendas.html` + `gabarito.json` | A fictional sales dashboard with incorrect average order value, conversion rate, and total, a swapped color, a clipped impossible number, and a spike in returns. |
| `bancada/monitor.html` | A server monitor that updates every second, with a "Simulate incident" button that pushes the temperature above 80 °C. |
| `kit/pedidos-prontos.md` | Six prompts for testing OpenSky (PT, with EN and ES versions). |
| `kit/seguranca.md` | What safeguards are available, where their limits are, and what leaves your computer with each connection. |
| `kit/instalar.md` | Downloads, Ollama, Whisper, permissions, and settings, based on the official pages. |

### Commands

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Tests (23)

`python3 -m unittest discover -s tests -t .` covers local commands in PT/EN/ES, requests that need vision,
the warning about numbered previews, warnings for risky requests, empty input, summary calculations, private mode
excluding cloud connections, the Gemini Live warning, rejection when memory is too low, the 6/6 score for the correct
response in PT, EN, and ES (with numbers written in different formats), no credit for an incorrect value in the `correct`
field, failure on a false alarm, free text being skipped during scoring, copied values with the `correct` field missing,
the answer key matching the dashboard, and both command-line exit codes.

## Based on

The official OpenSky repository, https://github.com/saadkamal/opensky (MIT, version 0.8.0, reviewed on 17/12/2026),
including README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md, and docs/costs.md.
The figures come from that repository and were measured on a Mac M3 Max with 48 GB. This is an unofficial kit. The image at the top of the guide is a frame from the official demo (MIT). The kitchen scenes in the demos come from Mixkit under the [Mixkit Stock Video Free License](https://mixkit.co/license/#videoFree).

## License

MIT. OpenSky's MIT license is in its official repository.