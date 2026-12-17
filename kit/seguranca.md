# Antes de deixar o OpenSky mexer no seu computador

Resumo do SECURITY.md e do docs/commands.md oficiais (github.com/saadkamal/opensky, versão 0.8.0 e o código seguinte, lidos em 17/12/2026),
com o que isso quer dizer na prática.

## O que ele faz de fato

- Clica e digita nos apps **com as suas permissões**. Uma IA pode entender errado, escolher a janela errada ou
  obedecer a um texto malicioso que está na página.
- **Não tem modo ensaio.** O clique aprovado vai direto para o seu sistema.
- **Stop** (na barra ou na bandeja) cancela o que falta, mas **não desfaz** clique ou tecla que já chegou no app.

## Os freios que existem

| Freio | Como funciona |
|---|---|
| Pergunta antes de cada ação | Na versão 0.8.0 (a lançada), o padrão é **"Ask for every action"**: antes de cada clique, texto, atalho ou gravação proposto pela IA, aparece a prévia. Há dois níveis mais frouxos: "Ask for clicks only" (a IA digita, usa atalhos e grava a tela sem perguntar) e "Never ask" (nem clique pergunta). **Fique no padrão.** Trocar de conexão volta para o padrão. |
| O que vem na próxima versão | O código depois da 0.8.0 (ainda não lançado em 17/12/2026) traz um padrão novo, "Only when it matters": o programa decide no seu PC, pelo nome do botão, pelo app da frente e pela tecla, e pergunta só antes de pagar, enviar, apagar, instalar ou aceitar termos. Nesse modo, escolha "Every click and keystroke" para tudo que for sensível. |
| A pergunta mostra o real | Mostra a ação, o app e o texto exato, com caracteres escondidos à vista. Nunca mostra a descrição que a IA faz do próprio plano. Texto longo só libera depois de rolar até o fim. |
| Você mexeu, ele para | Mover o mouse ou focar a barra pausa o trabalho ("You took control"). A tolerância fica em Preferences → Pointer tolerance. |
| Escolha por número | `show numbers` + `click 2` sempre abre a prévia para aprovar. |
| Esc | Uma vez para parar; de novo em até um segundo para esconder a barra. |

**Pode falhar:** uma página pode dar nome inocente a um botão perigoso, ou desenhar um botão que o OpenSky não
consegue ler (isso vale para o modo "Only when it matters" da próxima versão). Por isso, para o que é sensível, pergunte a cada ação. **Never ask** desliga as perguntas: não use.

## O que sai do seu computador

| Conexão | O que vai e para onde |
|---|---|
| Comando local (rolar, abrir app, nova aba…) | Nada. Sem IA, sem print. |
| Ollama ou MonstarX Studio | Texto e prints vão para o servidor de visão **no seu PC**. A voz vai para o Whisper no seu PC. |
| ChatGPT pela assinatura | Pedido e print vão para o ChatGPT. Com o Whisper local, o áudio fica no PC. |
| Gemini Live | **Microfone e tela principal o tempo todo enquanto escuta, inclusive no silêncio** (até um quadro por segundo). Uma notificação privada ou alguém falando perto entra na sessão. |
| Google AI Studio sem Live | Texto, conversa recente e print atual. **No plano grátis, o Google pode usar o que você manda** para melhorar os produtos dele. |

## Regras do kit

1. Primeiro teste com a bancada (`bancada/`), dados de mentira, outra área de trabalho se puder.
2. Feche janelas privadas (banco, e-mail, conversas) antes de ligar a escuta.
3. Planilha de salário, contrato, dados de cliente: só conexão local (`python3 -m kit escolher --privado`).
4. Pedido que mexe com dinheiro, envio ou exclusão: aprovação a cada ação ("Ask for every action" na 0.8.0; "Every click and keystroke" na versão seguinte). `python3 -m kit rota` avisa.
5. Aperte Stop quando sair de perto. Desligue "Listen automatically on launch" se não quiser que a escuta comece sozinha.
6. Nunca rode o OpenSky como administrador/root.
7. Projeto novo (criado em 14/12/2026; 0.8.0 em 16/12): atualizações frequentes mudam padrões. Releia as permissões a cada versão.
