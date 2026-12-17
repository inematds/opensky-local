# OpenSky Local — kit gratuito de INEMA

[![OpenSky Local](guia/assets/banner-es.jpg)](https://inematds.github.io/opensky-local/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 Español (idioma actual)**

## Qué es

OpenSky es un agente gratuito y abierto que maneja tu computadora por voz o por texto: abre aplicaciones, hace clic y escribe en Windows, Mac y Linux. Un comando sencillo, como desplazar la página, se ejecuta sin IA y sin capturas de pantalla. Las solicitudes que requieren ver la pantalla se envían a una IA que puede ejecutarse en tu propia computadora. Este kit gratuito te dice, antes de que envíes una solicitud, qué ruta seguirá y qué datos saldrán de tu equipo, elige la conexión adecuada para ti y califica al agente en un banco de pruebas con errores introducidos a propósito. Necesitas Python 3 para el kit y OpenSky (Windows x64, Mac Apple Silicon o Linux x64) para el agente.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/opensky-local/guia/es/**

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Solicitud para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/opensky-local (el README y la carpeta kit). Explícame en lenguaje sencillo qué hace OpenSky, qué datos salen de mi computadora con cada conexión y qué riesgos hay. Espera mi aprobación antes de instalar o cambiar nada. Primero pregúntame qué sistema uso, si quiero que todos mis datos se queden en mi computadora, si tengo una suscripción a ChatGPT y cuánta memoria tengo. Descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que se superaron. Ejecuta "python3 -m kit escolher" con mis respuestas y explícame la recomendación. Cuando te dé mi aprobación, muéstrame el archivo correcto en la página oficial de versiones y cómo verificar el SHA256, y guíame en la instalación y la configuración de permisos, un paso a la vez. La primera prueba se hace sin IA: "label Olá" y "Role para baixo". Después abre el banco de pruebas del kit y dame la solicitud del panel de ventas lista para usar. Yo la pego en OpenSky y tú ejecutas "python3 -m kit conferir" con su respuesta y me dices la nota. Recuérdame que active la aprobación «para cada clic y pulsación de tecla» antes de cualquier acción que implique dinero, envíos o eliminaciones.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entender cómo funciona?** La [guía](https://inematds.github.io/opensky-local/guia/es/) muestra las tres rutas, qué datos salen de la computadora y qué controles hay.
- **¿Dónde descargar OpenSky?** Instaladores oficiales en https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **¿Dónde descargar el kit?** El kit viene como una carpeta de archivos Python en https://github.com/inematds/opensky-local

## El proceso, de principio a fin (8 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabajando por ti

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Probar el kit | `python3 -m unittest discover -s tests -t .` → `Ran 21 tests … OK` | ⚙️ |
| 3 | Elegir la conexión | `python3 -m kit escolher --privado` (o `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Instalar OpenSky (y Ollama para uso local) | sigue los pasos de [kit/instalar.md](kit/instalar.md) (en portugués) y verifica el SHA256 | 🧠 + 🤖 |
| 5 | Primera prueba sin IA | en la barra de OpenSky: `label Olá`, `Role para baixo` | 🧠 |
| 6 | Ver la ruta de tus solicitudes | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Calificar al agente | abrir `bancada/painel-vendas.html`, enviar la solicitud 3 de [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (en portugués), guardar la respuesta y ejecutar `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Aprobar las acciones sensibles | selecciona "Every click and keystroke" (cada clic y pulsación de tecla) en Preferences → Action approval para las acciones sensibles. Pulsa Stop al salir | 🧠 |

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con 3.12 en Linux, 17/12/2026). Solo usa la biblioteca estándar. En Windows, cambia `python3` por `py`.
- OpenSky 0.8.0: Windows 10/11 x64, macOS en Apple Silicon o Linux x64. **Nuestro equipo usa Linux ARM**, así que la aplicación queda pendiente de probar.
- Para usar la IA en tu computadora, usa Ollama con `qwen3-vl:2b-instruct`. Para usar la voz en tu computadora, usa el Whisper del asistente oficial ([kit/instalar.md](kit/instalar.md) (en portugués)).

### Qué incluye el kit

| Archivo | Qué hace |
|---|---|
| `kit/rota.py` | Indica si una solicitud se ejecuta como comando local (sin IA ni captura de pantalla) o se envía a la IA con visión. Acepta portugués, inglés y español y avisa si la solicitud implica dinero, envíos o eliminaciones. |
| `kit/escolher.py` | Recomienda Ollama, ChatGPT mediante la suscripción o Gemini Live según lo que necesites. Indica qué datos salen de la computadora y la cifra medida. |
| `kit/conferir.py` | Califica la respuesta del agente al compararla con la clave del banco de pruebas (6 errores introducidos a propósito). Un error cuenta solo si la misma frase menciona el tema e incluye el valor correcto o un indicio del problema. Copiar las cifras del panel no suma puntos y una respuesta que concluye «todo está bien» queda reprobada. La evaluación es mecánica, así que lee también la respuesta. |
| `bancada/painel-vendas.html` + `gabarito.json` | Panel de ventas ficticio con importe medio por compra, conversión y total incorrectos, un color cambiado, un número imposible que aparece cortado y un salto en las devoluciones. |
| `bancada/monitor.html` | Monitor de servidor que cambia cada segundo, con un botón «Simular incidente» (la temperatura supera los 80 °C). |
| `kit/pedidos-prontos.md` | Seis solicitudes para probar OpenSky (PT, con EN y ES). |
| `kit/seguranca.md` | Los controles disponibles, sus límites y qué datos salen de la computadora con cada conexión. |
| `kit/instalar.md` | Descarga, Ollama, Whisper, permisos y ajustes según las páginas oficiales. |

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
el aviso de vista previa según el número, el aviso de solicitudes de riesgo, la entrada vacía, el cálculo del resumen, la elección que descarta
la nube en modo privado, el aviso de Gemini Live, el rechazo cuando hay poca memoria, la nota 6/6 en PT y en EN, la nota 0/6 de una
respuesta vaga, la reprobación de una respuesta que concluye «todo está bien», la exclusión de los valores copiados, la distinción entre «correto» y «cor», la aceptación de una respuesta correcta redactada de otra forma, la concordancia de la clave con el panel y las dos salidas de la línea de comandos.

## Basado en

El repositorio oficial de OpenSky, https://github.com/saadkamal/opensky (MIT, versión 0.8.0, consultado el 17/12/2026):
README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md y docs/costs.md. Las
cifras citadas proceden de ese repositorio y se midieron en un Mac M3 Max de 48 GB. Este kit es independiente.

## Licencia

MIT. OpenSky tiene su propia licencia (MIT) en el repositorio oficial.