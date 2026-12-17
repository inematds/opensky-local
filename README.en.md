# OpenSky Local — free kit from INEMA

[![OpenSky Local](guia/assets/banner-en.jpg)](https://inematds.github.io/opensky-local/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 English · 🇪🇸 [Español](README.es.md)**

## What it is

OpenSky is a free, open-source agent that controls your computer through voice or text. It opens apps, clicks, and types on Windows, Mac, and Linux. Simple commands like scrolling the page run without AI or screenshots. Requests that need to see your screen go to an AI model that can run on your own computer. Before you send a request, this free kit tells you how it will be handled and what leaves your machine. It also recommends a connection and scores the agent on a test bench with deliberately planted errors. You need Python 3 to run the kit and OpenSky (Windows x64, Mac Apple Silicon, or Linux x64) to run the agent.

## 📖 User guide

Full guide: **https://inematds.github.io/opensky-local/guia/en/**

Build from scratch: [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese)

## Prompt to paste into your AI

```text
Read the repository at https://github.com/inematds/opensky-local (the README and the kit folder). Explain in plain language what OpenSky does, what leaves my computer with each connection, and what the risks are. Get my approval before installing or changing anything. First, ask me which operating system I use, whether I want all data to stay on my computer, whether I have a ChatGPT subscription, and how much memory I have. Download the kit into a folder of mine, run the tests, and show me that they passed. Run "python3 -m kit escolher" with my answers and explain the recommendation. Once I approve, show me the right file on the official releases page and how to verify its SHA256 checksum, then walk me through installation and permissions one step at a time. The first test uses no AI: "label Olá" and "Role para baixo". Then open the kit's test bench and give me the ready-to-use prompt for the sales dashboard. I'll paste it into OpenSky, and you'll run "python3 -m kit conferir" with its response and tell me the score. Remind me to turn on "Every click and keystroke" approval before doing anything involving money, sending, or deletion.
```

## Use without installing and where to download

- **Just want to understand how it works?** The [guide](https://inematds.github.io/opensky-local/guia/en/) shows the three options, what data leaves your computer, and what safeguards are available.
- **Where can I download OpenSky?** Official installers are available at https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **Where can I download the kit?** The kit comes as a folder of Python files at https://github.com/inematds/opensky-local and needs no installer.

## The process from start to finish (8 steps)

🧠 = you · ⚙️ = kit script (no AI, no internet) · 🤖 = AI working for you

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Test the kit | `python3 -m unittest discover -s tests -t .` → `Ran 21 tests … OK` | ⚙️ |
| 3 | Choose a connection | `python3 -m kit escolher --privado` (or `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Install OpenSky (and Ollama for local use) | Follow the steps in [kit/instalar.md](kit/instalar.md) (in Portuguese) and verify the SHA256 checksum | 🧠 + 🤖 |
| 5 | Run the first test without AI | In the OpenSky bar, enter `label Olá`, then `Role para baixo` | 🧠 |
| 6 | See how your requests are handled | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Score the agent | Open `bancada/painel-vendas.html`, send prompt 3 from [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (in Portuguese), save the response, and run `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Use approval controls | For sensitive actions, select "Every click and keystroke" under Preferences → Action approval. Click Stop when you finish. | 🧠 |

---

## Technical setup

### Prerequisites

- Python 3 (tested with 3.12 on Linux, 17/12/2026). Uses only the standard library. On Windows, replace `python3` with `py`.
- OpenSky 0.8.0 (Windows 10/11 x64, macOS on Apple Silicon, or Linux x64). **We haven't tested the app** because our machine runs Linux on ARM.
- For local AI, use Ollama with `qwen3-vl:2b-instruct`. For local voice input, use Whisper from the official helper ([kit/instalar.md](kit/instalar.md) (in Portuguese)).

### What's in the kit

| File | What it does |
|---|---|
| `kit/rota.py` | Tells you whether a request runs as a local command (no AI, no screenshot) or goes to the vision model. Supports Portuguese, English, and Spanish and flags requests involving money, sending, or deletion. |
| `kit/escolher.py` | Recommends Ollama, ChatGPT through your subscription, or Gemini Live based on your needs, and shows what data leaves your computer and the measured figure. |
| `kit/conferir.py` | Scores an agent response against the test bench answer key (6 planted errors). To get credit for spotting an error, the same sentence must mention the relevant item and give the correct value or identify a sign of the problem. Copying dashboard values earns no credit, and a response that concludes "everything is fine" fails. The score is automatic, so read the response too. |
| `bancada/painel-vendas.html` + `gabarito.json` | A fictional sales dashboard with incorrect figures for average order value, conversion, and total sales, a swapped color, an impossible number that's clipped, and a spike in returns. |
| `bancada/monitor.html` | A server monitor that updates every second, with a "Simular incidente" (Simulate incident) button that raises the temperature above 80 °C. |
| `kit/pedidos-prontos.md` | Six prompts for testing OpenSky (PT, with EN and ES). |
| `kit/seguranca.md` | The available safeguards, their limits, and what data leaves your computer with each connection. |
| `kit/instalar.md` | Download, Ollama, Whisper, permissions, and settings, based on the official pages. |

### Commands

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Tests (21)

`python3 -m unittest discover -s tests -t .` covers local commands in PT/EN/ES, requests that need vision,
the warning for a numeric preview, warnings for risky requests, empty input, the summary calculation, ensuring that
private mode never recommends a cloud connection, the Gemini Live warning, rejection when memory is low, a score of 6/6 in PT and EN, a score of 0/6 for a
vague response, failure when a response concludes "everything is fine", giving no credit for copied values, ensuring that the word "correto" doesn't count as a mention of "cor", accepting correct answers with different wording, checking that the answer key matches the dashboard, and both command-line outputs.

## Based on

The official OpenSky repository, https://github.com/saadkamal/opensky (MIT, version 0.8.0, accessed on 17/12/2026),
including README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md, and docs/costs.md. The
figures cited here come from that repository and were measured on a Mac M3 Max with 48 GB of memory. This is an unofficial kit.

## License

MIT. OpenSky has its own MIT license in the official repository.