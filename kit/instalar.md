# Instalar o OpenSky com a IA no seu computador

Passos das páginas oficiais (README e docs/local.md de github.com/saadkamal/opensky, versão 0.8.0, 17/12/2026).
**Não testamos o app**: nossa máquina é Linux ARM e o OpenSky sai para Linux x64, Windows x64 e Mac Apple Silicon.
O que testamos é este kit (26 testes).

## 1. Baixar

Página de versões: https://github.com/saadkamal/opensky/releases

| Sistema | Arquivo |
|---|---|
| Windows 10/11 (x64) | `Opensky-0.8.0-win-x64-Setup.exe` (instalador) ou `…-win-x64.zip` (portátil) |
| Mac (Apple Silicon) | `Opensky-0.8.0-mac-arm64.dmg` |
| Linux (x64) | `Opensky-0.8.0-linux-x64.AppImage` ou `.tar.gz` |

Confira o arquivo com o `SHA256SUMS` da mesma página. No Linux, guarde o AppImage numa pasta sua (a atualização precisa escrever nela).

## 2. Primeiro teste sem nada

Abra, escolha **Skip for now** e digite `label Olá` na barra. Funciona sem conta, sem chave e sem modelo.

## 3. Visão no seu computador (Ollama)

1. Instale o Ollama (https://ollama.com/download), **desligue os recursos de nuvem dele** e deixe o servidor só no seu PC.
2. Baixe o modelo de visão que acertou 7 de 7 botões no teste oficial:
   ```bash
   ollama pull qwen3-vl:2b-instruct
   ```
3. No OpenSky: **Settings → Connection → Ollama**, escolha o modelo, salve. Teste com `point to the mute button` numa
   janela de chamada: ele só marca o botão, não clica.

O OpenSky confere se o modelo é local e enxerga imagem antes de mandar um print: modelo só de texto, com etiqueta de
nuvem ou apelido que aponta para fora não funciona.

## 4. Voz no seu computador (Whisper)

O ajudante oficial monta o whisper.cpp com o modelo `base` multilíngue (148 MB). Precisa de Node.js 24, CMake,
compilador C++, curl e tar. O autor testou no Mac; os builds de Windows e Linux "ainda precisam de teste".

```bash
git clone https://github.com/saadkamal/monstarx-studio.git
cd monstarx-studio
npm run setup:opensky -- whisper
npm run opensky -- whisper
```

O endereço padrão é `127.0.0.1:8178`. Se usar outra porta, defina `OPENSKY_WHISPER_PORT` também para o OpenSky.
Depois clique em **Refresh** na conexão.

## 5. Ou pela nuvem

- **ChatGPT pela assinatura:** entre pelo Codex (Settings → Connection → ChatGPT subscription · Codex → Sign in) e ligue o Whisper local.
- **Gemini Live:** crie uma chave em https://aistudio.google.com/apikey e cole em Settings → Connection → Gemini Live.
  Leia antes o que sai do PC em [seguranca.md](seguranca.md).

## 6. Permissões

Settings → Permissions: controle do computador, captura de tela e microfone. No Mac, autorize também nos Ajustes do
sistema. No Linux com GNOME Wayland, o sistema pergunta antes de compartilhar a tela.

## 7. Ajustes que importam

- **Preferences → Action approval:** deixe "Ask for every action", o padrão da 0.8.0 (na versão seguinte, "Every click and keystroke" para o que for sensível).
- **Preferences → Pointer tolerance:** "Controller" se você usa controle de videogame e o OpenSky pausa sozinho.
- **Listen automatically on launch:** desligado, se você não quer que a escuta comece ao abrir.
