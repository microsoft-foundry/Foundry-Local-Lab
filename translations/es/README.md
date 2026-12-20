<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Taller de Foundry Local: crear aplicaciones de IA en el dispositivo

Un taller práctico para ejecutar modelos de lenguaje en tu propio equipo y crear aplicaciones inteligentes con [Foundry Local](https://foundrylocal.ai) y [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **¿Qué es Foundry Local?** Foundry Local es un entorno de ejecución ligero que te permite descargar, administrar y servir modelos de lenguaje íntegramente en tu hardware. Expone una **API compatible con OpenAI** para que cualquier herramienta o SDK compatible con OpenAI pueda conectarse, sin necesidad de una cuenta en la nube.

### 🌐 Compatibilidad con varios idiomas

#### Compatible mediante GitHub Action (Automatizado y siempre actualizado)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Árabe](../ar/README.md) | [Bengalí](../bn/README.md) | [Búlgaro](../bg/README.md) | [Birmano (Myanmar)](../my/README.md) | [Chino (Simplificado)](../zh-CN/README.md) | [Chino (Tradicional, Hong Kong)](../zh-HK/README.md) | [Chino (Tradicional, Macao)](../zh-MO/README.md) | [Chino (Tradicional, Taiwán)](../zh-TW/README.md) | [Croata](../hr/README.md) | [Checo](../cs/README.md) | [Danés](../da/README.md) | [Neerlandés](../nl/README.md) | [Estonio](../et/README.md) | [Finés](../fi/README.md) | [Francés](../fr/README.md) | [Alemán](../de/README.md) | [Griego](../el/README.md) | [Hebreo](../he/README.md) | [Hindi](../hi/README.md) | [Húngaro](../hu/README.md) | [Indonesio](../id/README.md) | [Italiano](../it/README.md) | [Japonés](../ja/README.md) | [Canarés](../kn/README.md) | [Jemer](../km/README.md) | [Coreano](../ko/README.md) | [Lituano](../lt/README.md) | [Malayo](../ms/README.md) | [Malayalam](../ml/README.md) | [Maratí](../mr/README.md) | [Nepalí](../ne/README.md) | [Pidgin nigeriano](../pcm/README.md) | [Noruego](../no/README.md) | [Persa (Farsi)](../fa/README.md) | [Polaco](../pl/README.md) | [Portugués (Brasil)](../pt-BR/README.md) | [Portugués (Portugal)](../pt-PT/README.md) | [Punyabí (Gurmují)](../pa/README.md) | [Rumano](../ro/README.md) | [Ruso](../ru/README.md) | [Serbio (Cirílico)](../sr/README.md) | [Eslovaco](../sk/README.md) | [Esloveno](../sl/README.md) | [Español](./README.md) | [Suajili](../sw/README.md) | [Sueco](../sv/README.md) | [Tagalo (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Tailandés](../th/README.md) | [Turco](../tr/README.md) | [Ucraniano](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamita](../vi/README.md)

> **¿Prefieres clonar el repositorio localmente?**
>
> Este repositorio incluye traducciones a más de 50 idiomas, lo que aumenta considerablemente el tamaño de la descarga. Para clonarlo sin las traducciones, usa la extracción dispersa (sparse checkout):
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Así obtendrás todo lo que necesitas para completar el curso, con una descarga mucho más rápida.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Objetivos de aprendizaje

Al finalizar este taller, podrás:

| # | Objetivo |
|---|-----------|
| 1 | Instalar Foundry Local y administrar modelos con la CLI |
| 2 | Dominar la API del SDK de Foundry Local para administrar modelos mediante programación |
| 3 | Conectarte al servidor de inferencia local mediante los SDK de Python, JavaScript y C# SDK |
| 4 | Crear una canalización de generación aumentada por recuperación (RAG) que fundamenta las respuestas en tus propios datos |
| 5 | Crear agentes de IA con instrucciones y personalidades persistentes |
| 6 | Orquestar flujos de trabajo multiagente con ciclos de retroalimentación |
| 7 | Explorar una aplicación final de producción: Zava Creative Writer |
| 8 | Crear marcos de evaluación con conjuntos de datos de referencia y puntuación mediante LLM como juez |
| 9 | Transcribir audio con Whisper: convertir voz a texto en el dispositivo usando el SDK de Foundry Local |
| 10 | Compilar y ejecutar modelos personalizados o de Hugging Face con ONNX Runtime GenAI y Foundry Local |
| 11 | Permitir que los modelos locales llamen a funciones externas mediante el patrón de llamada a herramientas |
| 12 | Crear una interfaz de usuario basada en navegador para Zava Creative Writer con transmisión en tiempo real |

---

## Requisitos previos

| Requisito | Detalles |
|-------------|---------|
| **Hardware** | Los requisitos varían según el modelo y el proveedor de ejecución; asegúrate de disponer de suficiente memoria y espacio en disco para la variante seleccionada. |
| **Sistema operativo** | Windows, macOS en Apple silicon o Linux compatible. Consulta [las plataformas compatibles](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI de Foundry Local** | Instálala mediante `winget install Microsoft.FoundryLocal` (Windows) o `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Consulta la [referencia de la CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) y las [versiones](https://github.com/microsoft/Foundry-Local/releases) para obtener información sobre la instalación. |
| **Entorno de ejecución del lenguaje** | **Python 3.11–3.14**, **.SDK de .NET 10**, o **Node.js 22+**, según la ruta que elijas |
| **Git** | Para clonar este repositorio |

---

## Primeros pasos

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Lenguaje | Inicio rápido |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Secciones del taller

### Parte 1: Primeros pasos con Foundry Local

**Guía del laboratorio:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Qué es Foundry Local y cómo funciona
- Instalar la CLI en Windows y macOS
- Explorar modelos: enumerarlos, descargarlos y ejecutarlos
- Comprender los alias de modelos y los puertos dinámicos

---

### Parte 2: Profundización en el SDK de Foundry Local

**Guía del laboratorio:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Por qué usar el SDK en lugar de la CLI para desarrollar aplicaciones
- Patrones actuales del SDK para Python, JavaScript y C#
- Administración del servicio, exploración del catálogo y ciclo de vida de los modelos (descargar, cargar y descargar de memoria)
- Patrones de inicio rápido: Python `initialize()`, JavaScript `create()`y C# `CreateAsync()`
- Metadatos de modelos, alias y selección de variantes según el hardware

---

### Parte 3: SDK y API

**Guía del laboratorio:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Conectarse a Foundry Local desde Python, JavaScript y C#
- Usar el SDK de Foundry Local para administrar el servicio mediante programación
- Transmitir completados de chat mediante la API compatible con OpenAI
- Referencia de los métodos del SDK para cada lenguaje

**Ejemplos de código:**

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Chat básico con transmisión |
| C# | `csharp/BasicChat.cs` | Chat con transmisión mediante .NET |
| JavaScript | `javascript/foundry-local.mjs` | Chat con transmisión mediante Node.js |

---

### Parte 4: Generación aumentada por recuperación (RAG)

**Guía del laboratorio:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Qué es RAG y por qué es importante
- Crear una base de conocimientos en memoria
- Recuperación por coincidencia de palabras clave con puntuación
- Crear indicaciones de sistema fundamentadas
- Ejecutar una canalización RAG completa en el dispositivo

**Ejemplos de código:**

| Lenguaje | Archivo |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Parte 5: Crear agentes de IA

**Guía del laboratorio:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Qué es un agente de IA (frente a una llamada directa a un LLM)
- El patrón `ChatAgent` y Microsoft Agent Framework
- Instrucciones de sistema, personalidades y conversaciones de varios turnos
- Salida estructurada (JSON) de agentes

**Ejemplos de código:**

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agente único con Agent Framework |
| C# | `csharp/SingleAgent.cs` | Agente único (patrón ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Agente único (patrón ChatAgent) |

---

### Parte 6: Flujos de trabajo multiagente

**Guía del laboratorio:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Canalizaciones multiagente: investigador → escritor → editor
- Orquestación secuencial y ciclos de retroalimentación
- Configuración compartida y transferencias estructuradas
- Diseñar tu propio flujo de trabajo multiagente

**Ejemplos de código:**

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Canalización de tres agentes |
| C# | `csharp/MultiAgent.cs` | Canalización de tres agentes |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Canalización de tres agentes |

---

### Parte 7: Zava Creative Writer: aplicación final

**Guía del laboratorio:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Una aplicación multiagente de nivel de producción con 4 agentes especializados
- Canalización secuencial con ciclos de retroalimentación impulsados por un evaluador
- Salida en streaming, búsqueda en el catálogo de productos y transferencias estructuradas en JSON
- Implementación completa en Python (FastAPI), JavaScript (CLI de Node.js)y C# (consola de .NET)

**Ejemplos de código:**

| Lenguaje | Directorio | Descripción |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Servicio web FastAPI con orquestador |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplicación CLI de Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Aplicación de consola de .NET 10 |

---

### Parte 8: Desarrollo guiado por la evaluación

**Guía del laboratorio:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Crear un marco de evaluación sistemática para agentes de IA mediante conjuntos de datos de referencia
- Comprobaciones basadas en reglas (longitud, cobertura de palabras clave y términos prohibidos) + puntuación mediante LLM como juez
- Comparar variantes de indicaciones en paralelo con hojas de puntuación agregadas
- Amplía el patrón del agente Editor de Zava de la Parte 7 y lo convierte en un conjunto de pruebas sin conexión
- Python, JavaScript y C# rutas

**Ejemplos de código:**

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Marco de evaluación |
| C# | `csharp/AgentEvaluation.cs` | Marco de evaluación |
| JavaScript | `javascript/foundry-local-eval.mjs` | Marco de evaluación |

---

### Parte 9: Transcripción de voz con Whisper

**Guía del laboratorio:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transcripción de voz a texto mediante OpenAI Whisper ejecutado localmente
- Procesamiento de audio centrado en la privacidad: el audio nunca sale de tu dispositivo
- Python, JavaScript y C# rutas; el ejemplo de JavaScript usa un `AudioSession`
- Incluye archivos de audio de muestra con temática de Zava para practicar

**Ejemplos de código:**

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transcripción de voz con Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transcripción de voz con Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transcripción de voz con Whisper |

> **Nota:** Los ejemplos usan Foundry Local SDK para descargar y cargar un modelo Whisper, y luego transcribir mediante sesiones de audio nativas o clientes. Consulta el catálogo para ver los alias de Whisper disponibles. Las descargas de modelos requieren acceso a Internet; la inferencia se ejecuta localmente.

---

### Parte 10: Uso de modelos personalizados o de Hugging Face

**Guía del laboratorio:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Compilación de modelos de Hugging Face al formato ONNX optimizado con el generador de modelos ONNX Runtime GenAI
- Compilación específica para el hardware (CPU, GPU NVIDIA, DirectML, WebGPU) y cuantización (int4, fp16, bf16)
- Creación de archivos de configuración de plantillas de chat para Foundry Local
- Adición de modelos compilados a la caché de Foundry Local
- Ejecución de modelos personalizados mediante la CLI, la API REST y el SDK de OpenAI
- Ejemplo de referencia: compilación de Qwen/Qwen3-0.6B de principio a fin

---

### Parte 11: Llamada a herramientas con modelos locales

**Guía del laboratorio:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Permitir que los modelos locales llamen a funciones externas (herramientas/llamada a funciones)
- Definir esquemas de herramientas mediante el formato de llamada a funciones de OpenAI
- Gestionar el flujo de conversación de varios turnos con llamadas a herramientas
- Ejecutar llamadas a herramientas localmente y devolver los resultados al modelo
- Comprobar las capacidades del modelo antes de usar llamadas a herramientas
- Usar clientes compatibles con OpenAI para llamar a herramientas

**Ejemplos de código:**

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Llamada a herramientas con herramientas meteorológicas/de población |
| C# | `csharp/ToolCalling.cs` | Llamada a herramientas con .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Llamada a herramientas con el cliente de OpenAI |

---

### Parte 12: Creación de una interfaz web para Zava Creative Writer

**Guía del laboratorio:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Añadir una interfaz de usuario basada en navegador a Zava Creative Writer
- Servir la interfaz de usuario compartida desde Python (FastAPI), JavaScript (Node.js HTTP), y C# (ASP.NET Core)
- Consumir NDJSON en streaming en el navegador con la API Fetch y ReadableStream
- Insignias de estado del agente en directo y transmisión en tiempo real del texto del artículo

**Código (interfaz de usuario compartida):**

| Archivo | Descripción |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Diseño de página |
| `zava-creative-writer-local/ui/style.css` | Estilos |
| `zava-creative-writer-local/ui/app.js` | Lógica del lector de flujos y de actualización del DOM |

**Cambios en el backend:**

| Lenguaje | Archivo | Descripción |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Actualizado para servir la interfaz de usuario estática |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nuevo servidor HTTP que envuelve el orquestador |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nuevo proyecto de API mínima de ASP.NET Core |

---

### Parte 13: Taller completado

**Guía del laboratorio:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Resumen de todo lo que has creado a lo largo de las 12 partes
- Más ideas para ampliar tus aplicaciones
- Enlaces a recursos y documentación

---

## Estructura del proyecto

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Recursos

| Recurso | Enlace |
|----------|------|
| Sitio web de Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Catálogo de modelos | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub de Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Guía de inicio | [Microsoft Learn: Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referencia del SDK de Foundry Local | [Microsoft Learn: referencia del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn: Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licencia

Este proyecto está sujeto a la [licencia MIT](../../LICENSE).

---

**¡A crear! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->