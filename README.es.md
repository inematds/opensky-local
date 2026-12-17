# OpenSky Local — kit gratuito de INEMA

[![OpenSky Local](guia/assets/banner-es.jpg)](https://inematds.github.io/opensky-local/guia/es/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 Español**

## Qué es

OpenSky es un agente gratuito y de código abierto que maneja tu computadora por voz o por texto: abre aplicaciones, hace clic y escribe en Windows, Mac y Linux. Los comandos sencillos, como desplazar la página, se ejecutan sin IA y sin capturas de pantalla. Las solicitudes que requieren ver la pantalla se envían a una IA que puede ejecutarse en tu propia computadora. Antes de que envíes una solicitud, este kit gratuito te indica qué ruta seguirá y qué datos saldrán de tu equipo. También elige la conexión adecuada para ti y califica al agente en un entorno de pruebas con errores introducidos a propósito. Necesitas Python 3 para el kit y OpenSky (Windows x64, Mac Apple Silicon o Linux x64) para el agente.

## 📖 Guía de uso

Guía completa: **https://inematds.github.io/opensky-local/guia/es/**

Construir desde cero: [PLAYBOOK.md](PLAYBOOK.md) (en portugués)

## Solicitud para pegar en tu IA

```text
Lee el repositorio https://github.com/inematds/opensky-local (el README y la carpeta kit). Explícame en lenguaje sencillo qué hace OpenSky, qué datos salen de mi computadora con cada conexión y cuáles son los riesgos. No instales ni cambies nada hasta que te dé mi aprobación. Primero pregúntame qué sistema uso, si quiero que ningún dato salga de mi computadora, si tengo una suscripción a ChatGPT y cuánta memoria tengo. Descarga el kit en una carpeta mía, ejecuta las pruebas y muéstrame que se superaron. Ejecuta "python3 -m kit escolher" con mis respuestas y explícame la recomendación. Cuando te dé mi aprobación, muéstrame el archivo adecuado en la página oficial de versiones y cómo verificar el SHA256. Guíame paso a paso por la instalación y los permisos. La primera prueba se hace sin IA: "label Olá" y "Role para baixo". Luego abre el entorno de pruebas del kit y dame la solicitud preparada para el panel de ventas. Yo la pego en OpenSky y tú ejecutas "python3 -m kit conferir" con su respuesta y me dices la calificación. Recuérdame que mantenga activada la aprobación para cada acción ("Ask for every action") antes de hacer cualquier cosa que implique dinero, envíos o eliminaciones.
```

## Cómo usarlo sin instalar y dónde descargarlo

- **¿Solo quieres entender cómo funciona?** La [guía](https://inematds.github.io/opensky-local/guia/es/) muestra las tres rutas, qué datos salen de tu PC y qué controles de seguridad hay.
- **¿Dónde descargar OpenSky?** Instaladores oficiales en https://github.com/saadkamal/opensky/releases (Windows, Mac, Linux).
- **¿Dónde descargar el kit?** No tiene instalador: es una carpeta con archivos de Python en https://github.com/inematds/opensky-local

## El proceso, de principio a fin (8 pasos)

🧠 = tú · ⚙️ = script del kit (sin IA, sin internet) · 🤖 = la IA trabaja por ti

| # | Paso | Comando / qué ocurre | Quién |
|---|---|---|---|
| 1 | Descargar el kit | `git clone https://github.com/inematds/opensky-local && cd opensky-local` | 🤖 |
| 2 | Probar el kit | `python3 -m unittest discover -s tests -t .` → `Ran 26 tests … OK` | ⚙️ |
| 3 | Elegir la conexión | `python3 -m kit escolher --privado` (o `--chatgpt`, `--tela-ao-vivo`, `--ram 8`) | ⚙️ |
| 4 | Instalar OpenSky (y Ollama si la conexión es local) | sigue los pasos de [kit/instalar.md](kit/instalar.md) (en portugués) y verifica el SHA256 | 🧠 + 🤖 |
| 5 | Hacer la primera prueba sin IA | en la barra de OpenSky: `label Olá`, `Role para baixo` | 🧠 |
| 6 | Ver qué ruta siguen tus solicitudes | `python3 -m kit rota "Role para baixo" "o que diz esse erro?"` | ⚙️ |
| 7 | Calificar al agente | abre `bancada/painel-vendas.html`, envía la solicitud 3 de [kit/pedidos-prontos.md](kit/pedidos-prontos.md) (en portugués), guarda la respuesta y ejecuta `python3 -m kit conferir resposta.txt` | 🧠 + 🤖 + ⚙️ |
| 8 | Usar los controles de seguridad | mantén "Ask for every action" (opción predeterminada en la 0.8.0) en Preferences → Action approval y pulsa Stop al salir | 🧠 |

---

## Instalación técnica

### Requisitos previos

- Python 3 (probado con 3.12 en Linux, 17/12/2026). Solo usa la biblioteca estándar. En Windows, sustituye `python3` por `py`.
- OpenSky 0.8.0: Windows 10/11 x64, macOS en Apple Silicon o Linux x64. **No probamos la aplicación**: nuestro equipo usa Linux ARM.
- Para usar la IA en tu PC, Ollama con `qwen3-vl:2b-instruct`. Para usar la voz en tu PC, el Whisper de la herramienta auxiliar oficial ([kit/instalar.md](kit/instalar.md) (en portugués)).

### Qué incluye el kit

| Archivo | Qué hace |
|---|---|
| `kit/rota.py` | Indica si una solicitud se ejecuta como comando local (sin IA ni captura de pantalla) o se envía a la IA de visión. Acepta portugués, inglés y español. Avisa si una solicitud implica dinero, envíos o eliminaciones. |
| `kit/escolher.py` | Recomienda Ollama, ChatGPT por suscripción o Gemini Live según lo que necesites, con información sobre qué datos salen de tu PC y la cifra medida. |
| `kit/conferir.py` | Califica la respuesta del agente en el entorno de pruebas. La solicitud pide una línea `HALLAZGO: dónde \| muestra: valor \| correcto: valor \| por qué` por cada problema. El verificador compara los VALORES con las respuestas esperadas (6 errores introducidos a propósito). El campo muestra debe contener el valor erróneo y el campo correcto debe empezar con el valor correcto. Las copias y un \"por qué\" que diga que está bien no cuentan. Una falsa alarma hace que la prueba falle. Acepta formatos numéricos BR, EN y ES. |
| `bancada/painel-vendas.html` + `gabarito.json` | Panel de ventas ficticio con importe medio por compra, conversión y total incorrectos, un color cambiado, una cifra imposible que aparece recortada y un salto en las devoluciones. |
| `bancada/monitor.html` | Monitor de servidor que cambia cada segundo, con un botón "Simular incidente" (la temperatura supera los 80 °C). |
| `kit/pedidos-prontos.md` | Seis solicitudes para probar OpenSky (PT, con EN y ES). |
| `kit/seguranca.md` | Qué controles de seguridad hay, qué no hacen y qué datos salen de tu PC con cada conexión. |
| `kit/instalar.md` | Descarga, Ollama, Whisper, permisos y ajustes según las páginas oficiales. |

### Comandos

```bash
python3 -m kit rota "Role para baixo" "aponte o botão salvar" "pague o boleto"
python3 -m kit rota --arquivo meus-pedidos.txt
python3 -m kit escolher --privado --ram 16
python3 -m kit conferir resposta.txt        # sai 0 com 6/6, 1 abaixo disso
python3 -m kit bancada                       # caminho das páginas de teste
```

### Pruebas (26)

`python3 -m unittest discover -s tests -t .` cubre los comandos locales en PT/EN/ES, las solicitudes que requieren visión,
el aviso de la vista previa por número, el aviso de solicitudes de riesgo, la entrada vacía, el cálculo del resumen, la selección
que nunca recomienda la nube en modo privado, el aviso de Gemini Live, el rechazo por falta de memoria, la calificación de 6/6
para la respuesta correcta en PT, EN y ES (con números escritos de distintas maneras), el valor erróneo en el campo correcto
que no puntúa, la falsa alarma que hace fallar la prueba, el texto libre que no se evalúa, la copia de los valores sin el valor
correcto, la copia con "confere", la falsa alarma por un nombre parecido, varios HALLAZGO en la misma línea, la coincidencia
de las respuestas esperadas con el panel y las dos salidas de la línea de comandos.

## Fuentes

El repositorio oficial de OpenSky, https://github.com/saadkamal/opensky (MIT, versión 0.8.0, consultado el 17/12/2026).
README, SECURITY.md, docs/commands.md, docs/local.md, docs/latency.md, docs/fast-voice.md y docs/costs.md. Las cifras
citadas proceden de ese repositorio y se midieron en un Mac M3 Max de 48 GB. Este kit es extraoficial. La imagen de
la cabecera de la guía es un fotograma de la demostración oficial (MIT). Las escenas de cocina de las demostraciones
son de Mixkit, bajo la [Mixkit Stock Video Free License](https://mixkit.co/license/#videoFree).

## Licencia

MIT. OpenSky tiene su propia licencia (MIT) en el repositorio oficial.