# OpenSky Local — kit grátis do INEMA

[![OpenSky Local](guia/assets/banner.jpg)](https://inematds.github.io/opensky-local/guia/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## O que é

O OpenSky é um agente grátis e aberto que mexe no seu computador por voz ou texto: abre apps, clica e digita, no Windows, no Mac e no Linux. Comando simples, como rolar a página, roda sem IA e sem print da tela; o que precisa ver vai para uma IA que pode rodar no seu próprio computador. Este kit gratuito diz, antes de você mandar, o caminho de cada pedido e o que sai da sua máquina, escolhe a conexão certa para você e dá nota ao agente numa bancada com erros plantados. Você precisa de Python 3 para o kit e do OpenSky (Windows x64, Mac Apple Silicon ou Linux x64) para o agente.

## 📖 Guia de uso

Guia completo: **https://inematds.github.io/opensky-local/guia/**

Construir do zero: [PLAYBOOK.md](PLAYBOOK.md)

## Pedido para colar na sua IA

```text
Leia o repositório https://github.com/inematds/opensky-local (o README e a pasta kit). Me explique em linguagem simples o que o OpenSky faz, o que sai do meu computador em cada conexão e os riscos. Não instale nem mude nada antes do meu sim. Primeiro me pergunte: qual é o meu sistema, se eu quero que nada saia do computador, se eu tenho assinatura do ChatGPT e quanta memória eu tenho. Baixe o kit numa pasta minha, rode os testes e me mostre que passaram. Rode "python3 -m kit escolher" com as minhas respostas e me explique a recomendação. Com o meu sim, me mostre o arquivo certo na página oficial de versões e como conferir o SHA256, e me guie na instalação e nas permissões, um passo por vez. O primeiro teste é sem IA: "label Olá" e "Role para baixo". Depois abra a bancada do kit, me dê o pedido pronto do painel de vendas, eu colo no OpenSky, e você roda "python3 -m kit conferir" com a resposta dele e me diz a nota. Lembre-me de manter a aprovação a cada ação ("Ask for every action") antes de qualquer coisa com dinheiro, envio ou exclusão.
```

## Usar sem instalar e onde baixar

- **Quer só entender?** O [guia](https://inematds.github.io/opensky-local/guia/) mostra os três caminhos, o que sai do PC e os freios.
- **Onde baixar o OpenSky?** Instaladores oficiais em https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **Onde baixar o kit?** Não há instalador: é uma pasta de arquivos Python em https://github.com/inematds/opensky-local

## O processo, do início ao fim (8 passos)

🧠 = você · ⚙️ = script do kit (sem IA, sem internet) · 🤖 = a IA trabalhando por você

| # | Passo | Comando / o que acontece | Quem |
|---|---|---|---|
| 1 | Baixar o kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Testar o kit | `python3 -m unittest discover -s tests -t .` → `Ran 26 tests … OK` | ⚙️ |
| 3 | Escolher a conexão | `python3 -m kit escolher --privado` (ou `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Instalar o OpenSky (e o Ollama, se local) | passo a passo em [kit/instalar.md](kit/instalar.md); conferir o SHA256 | 🧠 + 🤖 |
| 5 | Primeiro teste sem IA | na barra do OpenSky: `label Olá`, `Role para baixo` | 🧠 |
| 6 | Ver o caminho dos seus pedidos | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Dar nota ao agente | abrir `bancada/painel-vendas.html`, mandar o pedido 3 de [kit/pedidos-prontos.md](kit/pedidos-prontos.md), salvar a resposta e rodar `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Usar com freio | manter "Ask for every action" (padrão da 0.8.0) em Preferences → Action approval; Stop ao sair | 🧠 |

---

## Instalação técnica

### Pré-requisitos

- Python 3 (testado com 3.12 em Linux, 17/12/2026). Só biblioteca padrão. No Windows, troque `python3` por `py`.
- OpenSky 0.8.0: Windows 10/11 x64, macOS em Apple Silicon ou Linux x64. **Não testamos o app**: nossa máquina é Linux ARM.
- Para a IA no seu PC: Ollama com `qwen3-vl:2b-instruct`; para voz no PC: o Whisper do ajudante oficial ([kit/instalar.md](kit/instalar.md)).

### O que tem no kit

| Arquivo | O que faz |
|---|---|
| `kit/rota.py` | Diz se um pedido roda como comando local (sem IA, sem print) ou vai para a IA de visão; aceita português, inglês e espanhol; avisa pedido com dinheiro, envio ou exclusão. |
| `kit/escolher.py` | Recomenda Ollama, ChatGPT pela assinatura ou Gemini Live pelo que você precisa, com o que sai do PC e o número medido. |
| `kit/conferir.py` | Dá a nota da resposta do agente na bancada. O pedido pede uma linha `ACHADO: onde \| mostra: valor \| certo: valor \| por quê` por problema; o conferidor compara os VALORES com o gabarito (6 erros plantados): o campo mostra tem de trazer o valor errado e o campo certo começar pelo valor certo; cópia e \"por quê\" dizendo que está certo não contam; alarme falso reprova. Aceita formato de número BR, EN e ES. |
| `bancada/painel-vendas.html` + `gabarito.json` | Painel de vendas fictício com ticket médio, conversão e total errados, cor trocada, número impossível cortado e salto de devoluções. |
| `bancada/monitor.html` | Monitor de servidor que muda a cada segundo, com botão "Simular incidente" (temperatura passa de 80 °C). |
| `kit/pedidos-prontos.md` | Seis pedidos para testar o OpenSky (PT, com EN e ES). |
| `kit/seguranca.md` | Os freios que existem, o que não fazem e o que sai do PC em cada conexão. |
| `kit/instalar.md` | Download, Ollama, Whisper, permissões e ajustes, das páginas oficiais. |

### Comandos

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Testes (26)

`python3 -m unittest discover -s tests -t .` cobre: comandos locais em PT/EN/ES, pedidos que precisam de visão,
aviso da prévia por número, aviso de pedido de risco, entrada vazia, a conta do resumo, a escolha que nunca devolve
nuvem no modo privado, o aviso do Gemini Live, a recusa com pouca memória, a nota 6/6 da resposta certa em PT, EN e ES
(com números escritos de vários jeitos), o valor certo errado que não conta, o alarme falso que reprova, o texto livre
que não é avaliado, a cópia dos valores sem o certo, a cópia com "confere", o alarme falso de nome parecido, vários ACHADO na mesma linha, o gabarito batendo com o painel e as duas saídas da linha de comando.

## Baseado em

O repositório oficial do OpenSky, https://github.com/saadkamal/opensky (MIT, versão 0.8.0, lido em 17/12/2026):
README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md e docs/costs.md. Os
números citados são de lá, medidos num Mac M3 Max de 48 GB. Este kit não é oficial. A foto do topo do guia é um quadro da demonstração oficial (MIT); as cenas de cozinha das demonstrações são da Mixkit, sob a [Mixkit Stock Video Free License](https://mixkit.co/license/#videoFree).

## Licença

MIT. O OpenSky tem a licença dele (MIT) no repositório oficial.
