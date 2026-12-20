# Instrucciones para agentes de programación

Este archivo proporciona contexto para agentes de programación con IA (GitHub Copilot, Copilot Workspace, Codex, etc.) que trabajen en este repositorio.

## Descripción general del proyecto

Este es un **taller práctico** para crear aplicaciones de IA con [Foundry Local](https://foundrylocal.ai) — un entorno de ejecución ligero que descarga, administra y sirve modelos de lenguaje íntegramente en el dispositivo mediante una API compatible con OpenAI. El taller incluye guías de laboratorio paso a paso y ejemplos de código ejecutables en Python, JavaScript y C#.#.

## Estructura del repositorio

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Detalles de lenguajes y frameworks

### Python
- **Ubicación:** `python/`, `zava-creative-writer-local/src/api/`
- **Dependencias:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Paquetes clave:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Rango de versiones de Python admitidas en el taller:** Python 3.11–3.14 (Requisito del conector de Agent Framework)
- **Ejecución:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Ubicación:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dependencias:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Paquetes clave:** `foundry-local-sdk`, `openai`
- **SDK de Foundry Local:** Ambos manifiestos de JavaScript fijan `foundry-local-sdk` 2.5.0.
- **Sistema de módulos:** módulos ES (`.mjs` archivos, `"type": "module"`)
- **Versión mínima:** Node.js 22+
- **Ejecución:** `cd javascript && npm install && node foundry-local.mjs`

### C##
- **Ubicación:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Archivos del proyecto:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Paquetes clave:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Destino:** .NET 10.0 (TFM condicional: `net10.0-windows10.0.26100` en Windows, `net10.0` en otros sistemas)
- **Ejecución:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Convenciones de programación

### General
- Todos los ejemplos de código son **ejemplos autónomos de un solo archivo** — no usan bibliotecas de utilidades compartidas ni abstracciones.
- Cada ejemplo se ejecuta de forma independiente después de instalar sus propias dependencias.
- Las claves de API son marcadores de posición claramente ficticios, como `"foundry-local"` o `"not-required"`.
- Descubre la URL dinámica del servicio local durante la ejecución (`manager.urls[0]` en Python y JavaScript), y luego añade `/v1` para el cliente de OpenAI.
- El SDK de Foundry Local se encarga del inicio del servicio y de descubrir el endpoint; prefiere los patrones del SDK en lugar de puertos codificados de forma fija.

### Python
- Usa `openai` SDK con `OpenAI(base_url=..., api_key="not-required")`.
- Inicializa `FoundryLocalManager` con `Configuration` desde `foundry_local_sdk`, y luego usa `FoundryLocalManager.instance` para el ciclo de vida administrado por el SDK.
- Para la transmisión, itera sobre el `stream` objeto con `for chunk in stream:`.
- Los archivos de ejemplo no incluyen anotaciones de tipos (para que sean concisos y fáciles de seguir para los participantes del taller).

### JavaScript
- Sintaxis de módulos ES: `import ... from "..."`.
- Crea el administrador con `FoundryLocalManager.create({ appName })`, y luego obtén y carga un modelo mediante `manager.catalog`.
- Para el chat nativo, usa `ChatSession`, `Request` y `Item`; consume `processStreamingRequest()` con `for await` y libera la sesión y el administrador.
- El ejemplo de Whisper usa `AudioSession` y `Item.audioFromUri()`; inspecciona el texto `speechResult` devuelto.
- Para los ejemplos HTTP compatibles con OpenAI, inicia el servicio web y usa `OpenAI` de `"openai"` con la URL detectada.
- Las construcciones de nivel superior `await` se usan en todo el código.

### C##
- Nullable habilitado, usings implícitos, .NET 10.
- Usa `FoundryLocalManager.CreateAsync()` y `manager.StartWebServiceAsync()` para el ciclo de vida administrado por el SDK.
- Para la transmisión: `CompleteChatStreaming()` con `foreach (var update in completionUpdates)`.
- El método principal `csharp/Program.cs` es un enrutador CLI que distribuye las llamadas a métodos `RunAsync()` estáticos.

### Llamadas a herramientas
- La compatibilidad con llamadas a herramientas varía según el modelo y la variante; consulta los metadatos actuales del catálogo.
- Los esquemas de herramientas siguen el formato JSON de llamadas a funciones de OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- La conversación usa un patrón de varios turnos: usuario → asistente (tool_calls) → herramienta (resultados) → asistente (respuesta final).
- El `tool_call_id` en los mensajes de resultado de la herramienta debe coincidir con el `id` de la llamada a la herramienta del modelo.
- Los ejemplos usan clientes compatibles con OpenAI; C## define herramientas con `ChatTool.CreateFunctionTool()`.

### Clientes del SDK nativo
- La versión 2.5.0 del SDK de JavaScript admite de forma nativa `ChatSession` y `AudioSession`. Sus métodos directos heredados `ChatClient` y `AudioClient` están obsoletos; `completeStreamingChat()` devuelve un iterable asíncrono.
- El ejemplo de llamadas a herramientas de JavaScript conserva HTTP compatible con OpenAI porque la validación directa de `ChatClient` mensajes rechaza las llamadas a herramientas del asistente con contenido nulo.
- Las API nativas varían según la versión del SDK; usa ejemplos de la [referencia actual del SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) para el paquete instalado.

### Modelos de razonamiento
- Los marcadores de razonamiento dependen del modelo. Consulta la documentación del modelo seleccionado antes de analizarlos.

## Guías de laboratorio

Los archivos de laboratorio están en `labs/` en formato Markdown. Siguen una estructura uniforme:
- Imagen del logotipo en el encabezado
- Llamada de atención con el título y el objetivo
- Descripción general, objetivos de aprendizaje y requisitos previos
- Secciones de explicación de conceptos con diagramas
- Ejercicios numerados con bloques de código y resultados esperados
- Tabla de resumen, puntos clave y lecturas adicionales
- Enlace de navegación a la siguiente parte

Al editar el contenido del laboratorio:
- Mantén el estilo de formato Markdown y la jerarquía de secciones existentes.
- Los bloques de código deben especificar el lenguaje (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Cuando el sistema operativo sea relevante, proporciona variantes de los comandos de shell para bash y PowerShell.
- Usa los estilos de llamada de atención `> **Note:**`, `> **Tip:**`y `> **Troubleshooting:**` .
- Las tablas usan el formato `| Header | Header |` con barras verticales.

## Comandos de compilación y pruebas

| Acción | Comando |
|--------|---------|
| **Ejemplos de Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Ejemplos de JS** | `cd javascript && npm install && node <script>.mjs` |
| **Ejemplos de C# #** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI de Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generar diagramas** | `npx mmdc -i <input>.mmd -o <output>.svg` (requiere permisos de root `npm install`) |

## Dependencias externas

- **CLI de Foundry Local** se usa para los ejercicios de CLI (`winget install Microsoft.FoundryLocal` o `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- El servicio opcional del SDK de **Foundry Local** expone una API REST compatible con OpenAI en un puerto dinámico.
- No se necesitan servicios en la nube, claves de API ni suscripciones de Azure para ejecutar ninguno de los ejemplos.
- La parte 10 (modelos personalizados) también requiere `onnxruntime-genai` y descarga los pesos del modelo de Hugging Face.

## Archivos que no deben incluirse en el commit

El archivo `.gitignore` debe excluir (y lo hace en la mayoría de los casos):
- `.venv/` — entornos virtuales de Python
- `node_modules/` — dependencias de npm
- `models/` — salida compilada del modelo ONNX (archivos binarios grandes generados por la parte 10)
- `cache_dir/` — caché de descargas de modelos de Hugging Face
- `.olive-cache/` — directorio de trabajo de Microsoft Olive
- `samples/audio/*.wav` — muestras de audio generadas (que se vuelven a generar mediante `python samples/audio/generate_samples.py`)
- Artefactos estándar de compilación de Python (`__pycache__/`, `*.egg-info/`, `dist/`, etc.)

## Licencia

MIT — consulta `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->