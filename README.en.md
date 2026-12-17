# OpenSky Local — free kit from INEMA

[![OpenSky Local](guia/assets/banner-en.jpg)](https://inematds.github.io/opensky-local/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 English · 🇪🇸 [Español](README.es.md)**

## What it is

OpenSky is a free, open-source agent that controls your computer by voice or text. It opens apps, clicks, and types on Windows, Mac, and Linux. Simple commands, such as scrolling the page, run without AI or screenshots. Requests that need to see your screen go to an AI model that can run on your own computer. Before you send a request, this free kit shows how it will be handled and what leaves your machine. It picks the right connection for you and scores the agent on a test bench with deliberately planted errors. You need Python 3 to use the kit and OpenSky (Windows x64, Mac with Apple Silicon, or Linux x64) to run the agent.

## 📖 User guide

Full guide at **https://inematds.github.io/opensky-local/guia/en/**

Build from scratch with [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese).

## Prompt to paste into your AI assistant

```text
Read the repository at https://github.com/inematds/opensky-local, including the README and the kit folder. Explain in plain language what OpenSky does, what leaves my computer with each connection option, and what the risks are. Do not install or change anything until I say yes. First ask me what operating system I use, whether I want everything to stay on my computer, whether I have a ChatGPT subscription, and how much memory I have. Download the kit into a folder of mine, run the tests, and show me that they passed. Run "python3 -m kit escolher" with my answers and explain the recommendation. Once I say yes, show me the right file on the official releases page and how to verify its SHA256 checksum, then walk me through installation and permissions one step at a time. The first test runs without AI. Use "label Olá" and "Role para baixo". Then open the kit's test bench and give me the ready-to-use sales dashboard prompt. I'll paste it into OpenSky. Run "python3 -m kit conferir" with its response and tell me the score. Remind me to turn on "Every click and keystroke" approval before doing anything involving money, sending, or deletion.
```

## Try it without installing and find the downloads

- **Just want to see how it works?** The [guide](https://inematds.github.io/opensky-local/guia/en/) shows the three ways to connect, what leaves your PC, and the available safety controls.
- **Where can I download OpenSky?** Get the official installers at https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **Where can I download the kit?** The kit comes as a folder of Python files at https://github.com/inematds/opensky-local

## The process from start to finish (8 steps)

🧠 = you · ⚙️ = kit script (no AI or internet access) · 🤖 = AI working on your behalf

| # | Step | Command / what happens | Who |
|---|---|---|---|
| 1 | Download the kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Test the kit | `python3 -m unittest discover -s tests -t .` → `Ran 17 tests … OK` | ⚙️ |
| 3 | Choose a connection | `python3 -m kit escolher --privado` (or `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Install OpenSky (and Ollama for local use) | Follow the steps in [kit/instalar.md](kit/instalar.md) (in Portuguese) and verify the SHA256 checksum | 🧠 + 🤖 |
| 5 | Run the first test without AI | Enter `label Olá` and `Role para baixo` in the OpenSky bar | 🧠 |
| 6 | See how your requests are routed | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Score the agent | Open `bancada/painel-vendas.html`, send prompt 3 from [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (in Portuguese), save the response, and run `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Use the safety controls | Choose "Every click and keystroke" under Preferences → Action approval for sensitive tasks. Click Stop when you leave | 🧠 |

---

## Technical setup

### Prerequisites

- Python 3 (tested with 3.12 on Linux, 17/12/2026). Uses only the standard library. On Windows, replace `python3` with `py`.
- OpenSky 0.8.0 runs on Windows 10/11 x64, macOS on Apple Silicon, or Linux x64. **We did not test the app** because our machine runs Linux on ARM.
- For AI on your PC, use Ollama with `qwen3-vl:2b-instruct`. For voice on your PC, use Whisper from the official helper ([kit/instalar.md](kit/instalar.md) (in Portuguese)).

### What's in the kit

| File | What it does |
|---|---|
| `kit/rota.py` | Shows whether a request runs as a local command (no AI or screenshot) or goes to a vision model. Accepts Portuguese, English, and Spanish and flags requests involving money, sending, or deletion. |
| `kit/escolher.py` | Recommends Ollama, ChatGPT via your subscription, or Gemini Live based on your needs. Shows what leaves your PC and the measured figure. |
| `kit/conferir.py` | Scores an agent's response against the test bench answer key (6 planted errors). |
| `bancada/painel-vendas.html` + `gabarito.json` | Fictional sales dashboard with an incorrect average order value, conversion rate, and total, plus a changed color, a cropped impossible number, and a spike in returns. |
| `bancada/monitor.html` | Server monitor that updates every second, with a "Simulate incident" button (the temperature rises above 80 °C). |
| `kit/pedidos-prontos.md` | Six prompts for testing OpenSky (PT, with EN and ES). |
| `kit/seguranca.md` | Available safety controls, their limitations, and what leaves your PC with each connection option. |
| `kit/instalar.md` | Download instructions, Ollama, Whisper, permissions, and settings, based on the official pages. |

### Commands

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Tests (17)

`python3 -m unittest discover -s tests -t .` covers local commands in PT/EN/ES, requests that require vision,
the numeric preview warning, warnings for risky requests, empty input, summary calculations, exclusion of cloud
options in private mode, the Gemini Live warning, refusal when memory is too low, a score of 6/6 in PT and EN,
a score of 0/6 for a vague response, agreement between the answer key and the dashboard, and both command-line outputs.

## Based on

The official OpenSky repository at https://github.com/saadkamal/opensky (MIT, version 0.8.0, accessed on 17/12/2026).
The sources are README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md, and docs/costs.md.
The figures come from those sources and were measured on a Mac M3 Max with 48 GB of memory. This kit is unofficial.

## License

MIT. OpenSky has its own license (MIT) in the official repository.