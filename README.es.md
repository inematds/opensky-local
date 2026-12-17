# OpenSky Local — kit gratuito de INEMA

[![OpenSky Local](guia/assets/banner-es.jpg)](https://inematds.github.io/opensky-local/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 Español**

## Qué es

OpenSky es un agente gratuito y abierto que maneja tu computadora por voz o texto: abre aplicaciones, hace clic y escribe en Windows, Mac y Linux. Los comandos simples, como desplazar la página, se ejecutan sin IA y sin capturas de pantalla. Los que requieren ver la pantalla se envían a una IA que puede ejecutarse en tu propia computadora. Este kit gratuito te dice, antes de enviar cada solicitud, cómo se procesará y qué datos saldrán de tu equipo. También elige la conexión adecuada para ti y califica al agente en un entorno de pruebas con errores introducidos a propósito. Necesitas Python 3 para el kit y OpenSky (Windows x64, Mac Apple Silicon o Linux x64) para el agente.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/opensky-local/guia/es/**

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Solicitud para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/opensky-local (el README y la carpeta kit). Explícame en lenguaje sencillo qué hace OpenSky, qué datos salen de mi computadora con cada conexión y qué riesgos hay. No instales ni cambies nada hasta que te dé permiso. Primero pregúntame qué sistema uso, si quiero que ningún dato salga de mi computadora, si tengo una suscripción a ChatGPT y cuánta memoria tengo. Descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que se completaron correctamente. Ejecuta "python3 -m kit escolher" con mis respuestas y explícame la recomendación. Cuando te dé permiso, muéstrame el archivo correcto en la página oficial de versiones y cómo comprobar el SHA256, y guíame con la instalación y los permisos, un paso a la vez. La primera prueba es sin IA: "label Olá" y "Role para baixo". Después abre el entorno de pruebas del kit y dame la solicitud lista para usar con el panel de ventas. Yo la pego en OpenSky y tú ejecutas "python3 -m kit conferir" con su respuesta y me dices la puntuación. Recuérdame que active la aprobación «de cada clic y pulsación de tecla» antes de cualquier acción que implique dinero, envíos o eliminaciones.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entender cómo funciona?** La [guía](https://inematds.github.io/opensky-local/guia/es/) muestra las tres opciones, qué datos salen de la computadora y qué controles hay.
- **¿Dónde descargar OpenSky?** Instaladores oficiales en https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **¿Dónde descargar el kit?** El kit viene como una carpeta de archivos Python en https://github.com/inematds/opensky-local

## El proceso, de principio a fin (8 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabajando por ti

| # | Paso | Comando / qué sucede | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Probar el kit | `python3 -m unittest discover -s tests -t .` → `Ran 17 tests … OK` | ⚙️ |
| 3 | Elegir la conexión | `python3 -m kit escolher --privado` (o `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Instalar OpenSky (y Ollama para usar IA local) | sigue los pasos de [kit/instalar.md](kit/instalar.md) (en portugués) y comprueba el SHA256 | 🧠 + 🤖 |
| 5 | Primera prueba sin IA | en la barra de OpenSky, escribe `label Olá` y `Role para baixo` | 🧠 |
| 6 | Ver cómo se procesan tus solicitudes | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Calificar al agente | abre `bancada/painel-vendas.html`, envía la solicitud 3 de [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (en portugués), guarda la respuesta y ejecuta `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Usar con controles de seguridad | selecciona "Every click and keystroke" (cada clic y pulsación de tecla) en Preferences → Action approval para las acciones delicadas. Pulsa Stop al salir | 🧠 |

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con 3.12 en Linux, el 17/12/2026). Solo requiere la biblioteca estándar. En Windows, sustituye `python3` por `py`.
- OpenSky 0.8.0: Windows 10/11 x64, macOS en Apple Silicon o Linux x64. **No hemos probado la aplicación** porque nuestro equipo usa Linux ARM.
- Para ejecutar la IA en tu computadora, usa Ollama con `qwen3-vl:2b-instruct`. Para procesar la voz en tu equipo, usa Whisper a través del asistente oficial ([kit/instalar.md](kit/instalar.md) (en portugués)).

### Qué incluye el kit

| Archivo | Qué hace |
|---|---|
| `kit/rota.py` | Indica si una solicitud se ejecuta como comando local (sin IA, sin capturas de pantalla) o se envía a la IA con visión. Acepta portugués, inglés y español. Avisa si la solicitud implica dinero, envíos o eliminaciones. |
| `kit/escolher.py` | Recomienda Ollama, ChatGPT mediante suscripción o Gemini Live según tus necesidades e indica qué datos salen de tu computadora y qué cifra se midió. |
| `kit/conferir.py` | Califica la respuesta del agente comparándola con las respuestas esperadas del entorno de pruebas (6 errores introducidos a propósito). |
| `bancada/painel-vendas.html` + `gabarito.json` | Panel de ventas ficticio con un ticket medio, una tasa de conversión y un total incorrectos, un color cambiado, un número imposible que aparece recortado y un salto en las devoluciones. |
| `bancada/monitor.html` | Monitor de servidor que cambia cada segundo, con el botón "Simular incidente" (la temperatura supera los 80 °C). |
| `kit/pedidos-prontos.md` | Seis solicitudes para probar OpenSky (PT, con EN y ES). |
| `kit/seguranca.md` | Controles de seguridad disponibles, sus límites y los datos que salen de la computadora con cada conexión. |
| `kit/instalar.md` | Descarga, Ollama, Whisper, permisos y ajustes según las páginas oficiales. |

### Comandos

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Pruebas (17)

`python3 -m unittest discover -s tests -t .` cubre los comandos locales en PT/EN/ES, las solicitudes que requieren visión,
el aviso previo por número, el aviso ante solicitudes de riesgo, la entrada vacía, el cálculo del resumen, la exclusión
de opciones en la nube en modo privado, el aviso de Gemini Live, el rechazo cuando hay poca memoria, la puntuación de 6/6
en PT y EN, la puntuación de 0/6 para una respuesta vaga, la coincidencia de las respuestas esperadas con el panel y las dos salidas de la línea de comandos.

## Basado en

El repositorio oficial de OpenSky, https://github.com/saadkamal/opensky (MIT, versión 0.8.0, consultado el 17/12/2026):
README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md y docs/costs.md. Las
cifras citadas proceden de ese repositorio y se midieron en un Mac M3 Max de 48 GB. Este kit es independiente.

## Licencia

MIT. La licencia de OpenSky (MIT) está en su repositorio oficial.