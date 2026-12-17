# OpenSky Local — kit gratuito de INEMA

[![OpenSky Local](guia/assets/banner-es.jpg)](https://inematds.github.io/opensky-local/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 Español**

## Qué es

OpenSky es un agente gratuito y de código abierto que controla tu computadora por voz o por texto: abre aplicaciones, hace clic y escribe en Windows, Mac y Linux. Los comandos sencillos, como desplazar la página, se ejecutan sin IA y sin capturas de pantalla. Las tareas que requieren ver la pantalla se envían a una IA que puede ejecutarse en tu propia computadora. Este kit gratuito te dice, antes de que envíes una solicitud, qué ruta seguirá y qué datos saldrán de tu equipo. También elige la conexión adecuada para ti y califica al agente en un banco de pruebas con errores introducidos a propósito. Necesitas Python 3 para el kit y OpenSky (Windows x64, Mac Apple Silicon o Linux x64) para el agente.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/opensky-local/guia/es/**

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Solicitud para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/opensky-local (el README y la carpeta kit). Explícame en lenguaje sencillo qué hace OpenSky, qué datos salen de mi computadora con cada conexión y qué riesgos hay. No instales ni cambies nada antes de que te dé permiso. Primero pregúntame qué sistema uso, si quiero que ningún dato salga de mi computadora, si tengo una suscripción a ChatGPT y cuánta memoria tengo. Descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que pasaron. Ejecuta "python3 -m kit escolher" con mis respuestas y explícame la recomendación. Cuando te dé permiso, muéstrame el archivo correcto en la página oficial de versiones y cómo verificar el SHA256, y guíame paso a paso durante la instalación y la configuración de permisos. La primera prueba es sin IA: "label Olá" y "Role para baixo". Después abre el banco de pruebas del kit y dame la solicitud lista para usar con el panel de ventas. Yo la pego en OpenSky y tú ejecutas "python3 -m kit conferir" con su respuesta y me dices la nota. Recuérdame que active la aprobación «de cada clic y pulsación de tecla» antes de cualquier acción que implique dinero, un envío o una eliminación.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entender cómo funciona?** La [guía](https://inematds.github.io/opensky-local/guia/es/) muestra las tres rutas, qué datos salen de la computadora y qué controles hay.
- **¿Dónde descargar OpenSky?** Instaladores oficiales en https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **¿Dónde descargar el kit?** No hay instalador: es una carpeta con archivos Python en https://github.com/inematds/opensky-local

## El proceso de principio a fin (8 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabaja por ti

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Probar el kit | `python3 -m unittest discover -s tests -t .` → `Ran 21 tests … OK` | ⚙️ |
| 3 | Elegir la conexión | `python3 -m kit escolher --privado` (o `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Instalar OpenSky (y Ollama si vas a usar la IA local) | Sigue los pasos de [kit/instalar.md](kit/instalar.md) (en portugués) y verifica el SHA256. | 🧠 + 🤖 |
| 5 | Hacer la primera prueba sin IA | En la barra de OpenSky: `label Olá`, `Role para baixo` | 🧠 |
| 6 | Ver la ruta de tus solicitudes | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Calificar al agente | Abre `bancada/painel-vendas.html`, envía la solicitud 3 de [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (en portugués), guarda la respuesta y ejecuta `python3 -m kit conferir resposta.txt`. | 🧠 + 🤖 + ⚙️ |
| 8 | Usar los controles de seguridad | Para acciones sensibles, elige el nivel "Every click and keystroke" (cada clic y pulsación de tecla) en Preferences → Action approval. Pulsa Stop al salir. | 🧠 |

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con 3.12 en Linux, 17/12/2026). Solo usa la biblioteca estándar. En Windows, sustituye `python3` por `py`.
- OpenSky 0.8.0: Windows 10/11 x64, macOS en Apple Silicon o Linux x64. **No probamos la aplicación** porque nuestro equipo usa Linux ARM.
- Para ejecutar la IA en tu PC, usa Ollama con `qwen3-vl:2b-instruct`. Para usar la voz en tu PC, usa Whisper con el asistente oficial ([kit/instalar.md](kit/instalar.md) (en portugués)).

### Qué incluye el kit

| Archivo | Qué hace |
|---|---|
| `kit/rota.py` | Indica si una solicitud se ejecuta como comando local (sin IA y sin captura de pantalla) o si se envía a la IA con visión. Acepta portugués, inglés y español y avisa si la solicitud implica dinero, un envío o una eliminación. |
| `kit/escolher.py` | Recomienda Ollama, ChatGPT mediante suscripción o Gemini Live según tus necesidades. Indica qué datos salen de la computadora y muestra el valor medido. |
| `kit/conferir.py` | Califica la respuesta del agente en el banco de pruebas. La solicitud pide una línea `HALLAZGO: dónde \| muestra: valor \| correcto: valor \| por qué` por problema. El verificador compara los VALORES con las respuestas esperadas (6 errores introducidos a propósito) y cuenta las falsas alarmas. Acepta formatos numéricos BR, EN y ES. |
| `bancada/painel-vendas.html` + `gabarito.json` | Panel de ventas ficticio con un importe medio por compra, una tasa de conversión y un total incorrectos, un color cambiado, un número imposible que aparece recortado y un aumento brusco de las devoluciones. |
| `bancada/monitor.html` | Monitor de servidor que cambia cada segundo, con un botón «Simular incidente» (la temperatura supera los 80 °C). |
| `kit/pedidos-prontos.md` | Seis solicitudes para probar OpenSky (PT, con EN y ES). |
| `kit/seguranca.md` | Qué controles hay, cuáles son sus límites y qué datos salen de la computadora con cada conexión. |
| `kit/instalar.md` | Descarga, Ollama, Whisper, permisos y ajustes, según las páginas oficiales. |

### Comandos

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Pruebas (21)

`python3 -m unittest discover -s tests -t .` cubre los comandos locales en PT/EN/ES, las solicitudes que requieren visión,
el aviso de vista previa según el número de solicitudes, el aviso ante solicitudes de riesgo, la entrada vacía, el cálculo
del resumen, la exclusión de opciones en la nube en modo privado, el aviso de Gemini Live, el rechazo por falta de memoria,
la nota de 6/6 para la respuesta correcta en PT, EN y ES (con números escritos de varias maneras), los valores erróneos en
el campo «correcto» que no puntúan, la falsa alarma que hace fallar la evaluación, el texto libre que queda sin evaluar,
la copia de los valores sin indicar el correcto, la concordancia de las respuestas esperadas con el panel y las dos salidas
de la línea de comandos.

## Basado en

El repositorio oficial de OpenSky, https://github.com/saadkamal/opensky (MIT, versión 0.8.0, consultado el 17/12/2026):
README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md y docs/costs.md. Las
cifras citadas proceden de ese repositorio y se midieron en un Mac M3 Max de 48 GB. Este kit es independiente.

## Licencia

MIT. La licencia MIT de OpenSky está en su repositorio oficial.