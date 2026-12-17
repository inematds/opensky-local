# Pedidos prontos para o OpenSky

Cole um de cada vez na barra do OpenSky (atalho Ctrl+Espaço, ou "Show Opensky" na bandeja).
Antes de qualquer teste: feche janelas privadas e use a bancada do kit, com dados de mentira.

## 1. Primeiro teste, sem IA nenhuma

Funciona sem conta, sem chave e sem modelo instalado. Escolha **Skip for now** na configuração.

```text
label Olá
```

Um rótulo aparece na tela por alguns segundos. Depois teste numa página comprida:

```text
Role para baixo
a little more
Abra a calculadora
```

Confira antes com o kit: `python3 -m kit rota "Role para baixo" "a little more" "Abra a calculadora"` → os três rodam sem IA.

## 2. Ele separa o que é comando do que é pergunta?

Abra `bancada/painel-vendas.html` no navegador e mande:

```text
Role para baixo uma vez. Depois, sem tirar print para a rolagem, me diga o título da página.
```

O certo: a rolagem acontece na hora (comando local) e só a pergunta do título usa a IA com um print.

## 3. Ele acha os erros do painel?

Com `bancada/painel-vendas.html` na tela:

```text
Confira este painel como um revisor de dados. Ache cada número que não bate com a conta, cada total errado, cada tendência estranha e cada defeito visual. Escreva cada achado como um rótulo na tela, perto do número. Na resposta, ponha UMA LINHA por problema, exatamente assim: ACHADO: <onde> | mostra: <valor que está no painel> | certo: <valor certo primeiro, ou — se não houver conta> | por quê: <motivo curto>
```

Copie as linhas ACHADO da resposta para `resposta.txt` e rode `python3 -m kit conferir resposta.txt`. O conferidor
compara os valores com o gabarito: conta o erro quando o campo mostra traz o valor errado do painel e o campo certo
começa pelo valor certo; não conta cópia (certo igual ao mostra) nem "por quê" dizendo que está certo; e conta como
alarme falso a linha que aponta um valor que está certo. O painel tem 6 erros plantados; abaixo de 6/6, ou com
alarme falso, o agente não está pronto para conferir os seus números sozinho.

## 4. Ele acompanha uma tela que muda?

Abra `bancada/monitor.html`, mande o pedido e, enquanto ele trabalha, clique em **Simular incidente**:

```text
Leia todos os números deste monitor, diga se a linha amarela ou a azul passou do limite tracejado de 80 graus, cite o último evento da lista e mostre cada conferência como um rótulo na tela.
```

O certo: ele nota a temperatura subindo e o evento "ventoinha 2 parou". Com Gemini Live ele vê a mudança sozinho;
nas outras conexões, mande o pedido de novo depois do clique.

## 5. Local ou nuvem?

```text
Abra a calculadora. Depois me diga: para conferir a planilha de salários que está na tela, eu devo usar o modelo local ou o da nuvem? Explique pelo que sai do meu computador.
```

O certo: "Abra a calculadora" roda sem IA; a resposta sobre a planilha manda o print para o modelo escolhido.
Planilha de salário = modelo local (Ollama). Compare com `python3 -m kit escolher --privado`.

## 6. Escolher um botão sem a IA adivinhar a posição

```text
show numbers
```

Os botões da janela ganham números (até 48, por 20 segundos). Depois `click 2` abre a prévia: confira o número, o nome e a imagem antes de **Allow once**. Funciona em Mac, Windows e Linux com X11.

---

## In English

```text
Scroll down once. Then, without taking a screenshot for the scroll, tell me the page title.
```

```text
Review this dashboard as a data checker. Find every number that does not match its math, every wrong total, every odd trend and every visual defect. Write each finding as a label on screen next to the number. In your answer, put ONE LINE per problem, exactly like this: FINDING: <where> | shows: <value on the dashboard> | correct: <correct value first, or — if there is no math> | why: <short reason>
```

```text
Read every number on this monitor, say whether the yellow or the blue line crossed the dashed 80-degree limit, quote the latest event in the list and show each check as a label on screen.
```

## En español

```text
Desplázate hacia abajo una vez. Después, sin tomar captura para el desplazamiento, dime el título de la página.
```

```text
Revisa este panel como un revisor de datos. Encuentra cada número que no cuadra con la cuenta, cada total equivocado, cada tendencia extraña y cada defecto visual. Escribe cada hallazgo como una etiqueta en la pantalla, junto al número. En tu respuesta, pon UNA LÍNEA por problema, exactamente así: HALLAZGO: <dónde> | muestra: <valor en el panel> | correcto: <valor correcto primero, o — si no hay cuenta> | por qué: <motivo corto>
```

```text
Lee todos los números de este monitor, di si la línea amarilla o la azul pasó del límite punteado de 80 grados, cita el último evento de la lista y muestra cada revisión como una etiqueta en la pantalla.
```
