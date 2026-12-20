# Registro de cambios — Foundry Local Workshop

A continuación se documentan todos los cambios importantes de este taller.

---

## Sin publicar — actualización del SDK y del taller

### Cambiado
- Se migraron los ejemplos de Python, JavaScript y C# y los backends de Zava a las API actuales de Foundry Local SDK, incluido el conector de Python Agent Framework y las sesiones de audio nativas.
- Se actualizaron los requisitos previos del taller a Python 3.11–3.14, Node.js 22+ y .NET 10, y se alinearon los requisitos del motor del paquete de JavaScript.
- Se actualizaron las guías de laboratorio en inglés y el README para reflejar los comandos actuales de la CLI, la detección de capacidades de modelos, el ciclo de vida del SDK y el registro de modelos personalizados.
- Se aclaró cuáles de los problemas conocidos históricos aún requieren validación con las versiones actuales del SDK y el hardware.
- Se añadió un informe de validación y se restauraron los ejercicios guiados del SDK y de agentes.
- Se hizo que el script de validación de NPU fuera independiente de una copia de trabajo y de una descripción de hardware concretas.
- Se seleccionó Agent Framework 1.28.0 para el proyecto principal de C# y se indicó la versión en el laboratorio de agente único.
- Se actualizó JavaScript SDK a la versión 2.5.0 y se usaron sesiones nativas para el chat y la transcripción.

### Corregido
- Se gestionan de forma coherente las respuestas inesperadas del juez en todos los ejemplos de evaluación, sin inventar puntuaciones predeterminadas.
- Se sustituyó un enlace no disponible a recetas de Olive por la documentación accesible de Olive.
- Se corrigió la ruta del servidor web de JavaScript a la interfaz de usuario compartida de Zava.
- Se actualizó el enlace a la información de la plataforma tras cambiar el ancla de origen.
- Se ignoran los nuevos archivos WAV de ejemplo generados y las variantes locales de archivos de entorno.
- Los archivos de audio generados que faltan o están vacíos ahora se notifican como errores, y los archivos existentes se contabilizan por separado.
- Se resolvieron los avisos de lint de los ejemplos de Python y del proyecto final.
- Se garantiza que los eventos de revisión y evaluación final del proyecto final de Python estén correctamente delimitados como NDJSON.
- Se rechazan las decisiones no válidas del editor del proyecto final en lugar de tratarlas como aceptaciones.
- Se conserva el audio PCM de archivos WAV con fragmentos RIFF extendidos o adicionales en los ejemplos de JavaScript y C# de transcripción.
- Se corrigieron el número de parte, las duraciones y las instrucciones de generación de la guía de audio de ejemplo.

---

## 2026-03-11 — Partes 12 y 13, interfaz web, reescritura de Whisper, corrección de WinML/QNN y validación

### Añadido
- **Parte 12: creación de una interfaz web para Zava Creative Writer** — nueva guía de laboratorio (`labs/part12-zava-ui.md`) con ejercicios sobre NDJSON en streaming, navegador `ReadableStream`, insignias de estado del agente en tiempo real y transmisión en directo del texto de artículos
- **Parte 13: taller completo** — nuevo laboratorio de resumen (`labs/part13-workshop-complete.md`) con un repaso de las 12 partes, ideas adicionales y enlaces a recursos
- **Interfaz de usuario de Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — interfaz compartida en HTML/CSS/JS puro, utilizada por los tres backends
- **Servidor HTTP de JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — nuevo servidor HTTP de estilo Express que envuelve el orquestador para permitir el acceso desde el navegador
- **Backend ASP.NET Core de C# #:** `zava-creative-writer-local/src/csharp-web/Program.cs` y `ZavaCreativeWriterWeb.csproj` — nuevo proyecto de API mínima que sirve la interfaz de usuario y transmite NDJSON
- **Generador de ejemplos de audio:** `samples/audio/generate_samples.py` — script TTS sin conexión que utiliza `pyttsx3` para generar archivos WAV temáticos de Zava para la Parte 9
- **Ejemplo de audio:** `samples/audio/zava-full-project-walkthrough.wav` — nuevo ejemplo de audio más largo para probar la transcripción
- **Script de validación:** `validate-npu-workaround.ps1` — script automatizado de PowerShell para validar la solución alternativa de NPU/QNN en todos los ejemplos de C# #
- **SVG de diagramas Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Compatibilidad multiplataforma de WinML:** Los 3 archivos de C# `.csproj` # (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) ahora usan TFM condicionales y referencias a paquetes mutuamente excluyentes para ofrecer compatibilidad multiplataforma. En Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superconjunto que incluye el complemento QNN EP). En sistemas que no son Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (SDK base). El `win-arm64` RID codificado de forma fija en los proyectos de Zava se sustituyó por la detección automática. Una solución alternativa para una dependencia transitiva excluye los recursos nativos de `Microsoft.ML.OnnxRuntime.Gpu.Linux` que tiene una referencia win-arm64 defectuosa. Se ha eliminado la solución alternativa anterior de try/catch para NPU de los 7 archivos de C# #.

### Cambiado
- **Parte 9 (Whisper):** Reescritura importante: JavaScript ahora usa la función `AudioClient` (`model.createAudioClient()`) integrada en el SDK en lugar de la inferencia manual de ONNX Runtime; se actualizaron las descripciones de la arquitectura, las tablas comparativas y los diagramas de flujo para reflejar el enfoque de JS/frente al enfoque de Python con ONNX Runtime# `AudioClient` C
- **Parte 11:** Se actualizaron los enlaces de navegación (ahora apunta a la Parte 12); se añadieron diagramas SVG renderizados para el flujo y la secuencia de llamadas a herramientas
- **Parte 10:** Se actualizó la navegación para pasar por la Parte 12 en lugar de terminar el taller
- **Whisper de Python (`foundry-local-whisper.py`):** Se amplió con muestras de audio adicionales y una gestión de errores mejorada
- **Whisper de JavaScript (`foundry-local-whisper.mjs`):** Se reescribió para usar `model.createAudioClient()` con `audioClient.transcribe()` en lugar de sesiones manuales de ONNX Runtime
- **FastAPI de Python (`zava-creative-writer-local/src/api/main.py`):** Se actualizó para servir archivos estáticos de la interfaz junto con la API
- **Consola de Zava C# # (`zava-creative-writer-local/src/csharp/Program.cs`):** Se eliminó la solución alternativa de NPU (ahora gestionada por el paquete WinML)
- **README.md:** Se añadió una sección de la Parte 12 con tablas de ejemplos de código y adiciones a los backends; se añadió una sección de la Parte 13; se actualizaron los objetivos de aprendizaje y la estructura del proyecto
- **KNOWN-ISSUES.md:** Se eliminó el problema resuelto #7 (de C# : variante de modelo del SDK para NPU, ahora gestionada por el paquete WinML). Se renumeraron los problemas restantes del #1–#6. Se actualizaron los detalles del entorno con .NET SDK 10.0.104
- **AGENTS.md:** Se actualizó el árbol de la estructura del proyecto con nuevas `zava-creative-writer-local` entradas (`ui/`, `csharp-web/`, `server.mjs`); se actualizaron los paquetes clave de C# # y los detalles del TFM condicional
- **Laboratorios/part2-foundry-local-sdk.md:** Se actualizó el `.csproj` ejemplo para mostrar el patrón multiplataforma completo con TFM condicional, referencias mutuamente excluyentes a paquetes y una nota explicativa

### Validado
- Los 3 proyectos de C# # (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) se compilan correctamente en Windows ARM64
- Ejemplo de chat (`dotnet run chat`): el modelo se carga como `phi-3.5-mini-instruct-qnn-npu:1` mediante WinML/QNN: la variante de NPU se carga directamente sin recurrir a la CPU
- Ejemplo de agente (`dotnet run agent`): se ejecuta de principio a fin con una conversación de varios turnos y código de salida 0
- Foundry Local CLI v0.8.117 y SDK v0.9.0 en .NET SDK 9.0.312

---

## 2026-03-11 — correcciones de código, limpieza de modelos, diagramas Mermaid y validación

### Corregido
- **Los 21 ejemplos de código (7 de Python, 7 de JavaScript y 7 de C#):** Se añadió `model.unload()` / `unload_model()` / `model.UnloadAsync()` la limpieza al salir para resolver los avisos de fugas de memoria de OGA (Problema conocido #4)
- **csharp/WhisperTranscription.cs:** Se sustituyó la frágil ruta `AppContext.BaseDirectory` relativa por `FindSamplesDirectory()` que recorre los directorios superiores para localizar `samples/audio` de forma fiable (Problema conocido #7)
- **csharp/csharp.csproj:** Se sustituyó `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` codificado de forma fija por una alternativa de detección automática mediante `$(NETCoreSdkRuntimeIdentifier)` para que `dotnet run` funcione en cualquier plataforma sin la marca `-r` «Foundry-Local» ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Cambiado
- **Parte 8:** Se convirtió el diagrama ASCII del ciclo de iteración basado en evaluaciones en una imagen SVG renderizada
- **Parte 10:** Se convirtió el diagrama ASCII con flechas del proceso de compilación en una imagen SVG renderizada
- **Parte 11:** Se convirtieron los diagramas de flujo y secuencia de llamadas a herramientas en imágenes SVG renderizadas
- **Parte 10:** Se movió la sección «Taller completo!» a la Parte 11 (el laboratorio final); se sustituyó por un enlace a «Próximos pasos»
- **KNOWN-ISSUES.md:** Se volvieron a validar por completo todos los problemas con CLI v0.8.117. Se eliminaron los resueltos: fuga de memoria de OGA (se añadió la limpieza), ruta de Whisper (FindSamplesDirectory), inferencia HTTP 500 sostenida (no se pudo reproducir, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice limitaciones (ahora funciona con `"required"` y selección de funciones específica en qwen2.5-0.5b). Se actualizó el problema de JS Whisper: ahora todos los archivos devuelven una salida binaria/vacía (regresión desde v0.9.x, gravedad elevada a Major). Se actualizó #el RID de los 4 proyectos de C# con la solución alternativa de detección automática y el [#497](https://github.com/microsoft/Foundry-Local/issues/497) enlace. Quedan 7 problemas abiertos.
- **javascript/foundry-local-whisper.mjs:** Se corrigió el nombre de la variable de limpieza (`whisperModel` → `model`)

### Validado
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — se ejecuta correctamente con limpieza
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — se ejecuta correctamente con limpieza
- C#: `dotnet build` se compila con 0 advertencias y 0 errores (destino net9.0)
- Los 7 archivos de Python superan la `py_compile` comprobación de sintaxis
- Los 7 archivos de JavaScript superan la `node --check` validación de sintaxis

---

## 2026-03-10 — Parte 11: llamadas a herramientas, ampliación de la API del SDK y cobertura de modelos

### Añadido
- **Parte 11: llamadas a herramientas con modelos locales** — nueva guía de laboratorio (`labs/part11-tool-calling.md`) con 8 ejercicios sobre esquemas de herramientas, flujo de varios turnos, llamadas a varias herramientas, herramientas personalizadas, llamadas a herramientas con ChatClient y `tool_choice`
- **Ejemplo de Python:** `python/foundry-local-tool-calling.py` — llamadas a herramientas con `get_weather`/`get_population` herramientas mediante OpenAI SDK
- **Ejemplo de JavaScript:** `javascript/foundry-local-tool-calling.mjs` — llamadas a herramientas mediante la función nativa del SDK `ChatClient` (`model.createChatClient()`)
- **Ejemplo de C# #:** `csharp/ToolCalling.cs` — llamadas a herramientas mediante `ChatTool.CreateFunctionTool()` con OpenAI C# SDK
- **Parte 2, ejercicio 7:** Nativo `ChatClient` — `model.createChatClient()` (de JS) y `model.GetChatClientAsync()` (de C#) como alternativas a OpenAI SDK
- **Parte 2, ejercicio 8:** Variantes de modelos y selección de hardware — `selectVariant()`, `variants`, tabla de variantes de NPU (7 modelos)
- **Parte 2, ejercicio 9:** Actualizaciones de modelos y renovación del catálogo — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Parte 2, ejercicio 10:** Modelos de razonamiento — `phi-4-mini-reasoning` con `<think>` ejemplos de análisis de etiquetas
- **Parte 3, ejercicio 4:** `createChatClient` como alternativa a OpenAI SDK, con documentación del patrón de devolución de llamada de streaming
- **AGENTS.md:** Se añadieron convenciones de codificación para llamadas a herramientas, ChatClient y modelos de razonamiento

### Cambiado
- **Parte 1:** Se amplió el catálogo de modelos: se añadieron phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b y whisper-large-v3-turbo
- **Parte 2:** Se ampliaron las tablas de referencia de API: se añadieron `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Parte 2:** Se renumeraron los ejercicios del 7 al 9 → del 10 al 13 para dar cabida a los ejercicios nuevos
- **Parte 3:** Se actualizó la tabla de conclusiones clave para incluir ChatClient nativo
- **README.md:** Se añadió una sección de la Parte 11 con una tabla de ejemplos de código; se añadió un objetivo de aprendizaje #11; se actualizó el árbol de la estructura del proyecto
- **csharp/Program.cs:** Se añadió un `toolcall` caso al enrutador de la CLI y se actualizó el texto de ayuda

---

## 2026-03-09 — actualización a SDK v0.9.0, inglés británico y ronda de validación

### Cambiado
- **Todos los ejemplos de código (Python, JavaScript y C#):** Se actualizaron a la API de Foundry Local SDK v0.9.0: se corrigió `await catalog.getModel()` (faltaba `await`), se actualizó `FoundryLocalManager` los patrones de init y se corrigió la detección del endpoint
- **Todas las guías de laboratorio (Partes 1 a 10):** Se convirtieron al inglés británico (colour, catalogue, optimised, etc.)
- **Todas las guías de laboratorio:** Se actualizaron los ejemplos de código del SDK para que coincidan con la superficie de la API v0.9.0
- **Todas las guías de laboratorio:** Se actualizaron las tablas de referencia de la API y los bloques de código de los ejercicios
- **Corrección crítica de JavaScript:** Se añadió el `await` en `catalog.getModel()` — devolvía un `Promise` no un `Model` objeto, lo que provocaba fallos silenciosos en etapas posteriores

### Validado
- Todos los ejemplos de Python se ejecutan correctamente con el servicio Foundry Local
- Todos los ejemplos de JavaScript se ejecutan correctamente (Node.js 18 o superior)
- C# el proyecto se compila y ejecuta en .NET 9.0 (compatibilidad futura con el ensamblado del SDK de net8.0)
- Se modificaron y validaron 29 archivos en todo el taller

---

## Índice de archivos

| Archivo | Última actualización | Descripción |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Catálogo de modelos ampliado |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nuevos ejercicios del 7 al 10, tablas de la API ampliadas |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nuevo ejercicio 4 (ChatClient), conclusiones actualizadas |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + inglés británico |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + inglés británico |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + inglés británico |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + inglés británico |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagrama de Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + inglés británico |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagrama de Mermaid, se movió Taller completado a la Parte 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nuevo laboratorio, diagramas de Mermaid, sección Taller completado |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nuevo: ejemplo de llamada a herramientas |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nuevo: ejemplo de llamada a herramientas |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nuevo: ejemplo de llamada a herramientas |
| `csharp/Program.cs` | 2026-03-10 | Se añadió `toolcall` comando CLI |
| `README.md` | 2026-03-10 | Parte 11, estructura del proyecto |
| `AGENTS.md` | 2026-03-10 | Llamada a herramientas + convenciones de ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Se eliminó la incidencia resuelta #7; quedan 6 incidencias abiertas |
| `csharp/csharp.csproj` | 2026-03-11 | TFM multiplataforma, WinML/referencias condicionales al SDK base |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM multiplataforma, detección automática de RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM multiplataforma, detección automática de RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Se eliminó el bloque try de NPU/solución alternativa con catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Se eliminó el bloque try de NPU/solución alternativa con catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Se eliminó el bloque try de NPU/solución alternativa con catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Se eliminó el bloque try de NPU/solución alternativa con catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Se eliminó el bloque try de NPU/solución alternativa con catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Ejemplo de .csproj multiplataforma |
| `AGENTS.md` | 2026-03-11 | Se actualizaron los paquetes de C# detalles de TFM |
| `CHANGELOG.md` | 2026-03-11 | Este archivo |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->