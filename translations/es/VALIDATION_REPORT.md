# Informe de validación: actualización del SDK y del contenido

## Alcance y resumen

Este informe abarca el taller Foundry Local en inglés, los ejemplos y los recursos de implementación. Registra las comprobaciones realizadas y las áreas que no se pudieron validar. Se excluyen las traducciones generadas.

- Se actualizaron los ejemplos de Python, JavaScript y C# SDK y la documentación en inglés; no se editaron las traducciones generadas.
- En Windows x64, se ejecutaron varios ejemplos de Python con un modelo pequeño almacenado en caché. Las evaluaciones con el modelo predeterminado completaron las dos evaluaciones de cinco casos en las tres líneas; las respuestas finales de Python y JavaScript para el uso de herramientas fueron inexactas, a pesar de que las llamadas a herramientas se realizaron correctamente.
- Las pruebas de regresión de Python y las pruebas de llamadas a herramientas basadas en simulaciones de JavaScript se superaron. Los tres proyectos de C# superaron las compilaciones estrictas tras seleccionar Agent Framework 1.28.0 para el proyecto principal. Las ejecuciones aisladas de JavaScript probaron el SDK, el uso de herramientas y una canalización Zava acotada con un modelo almacenado en caché.
- macOS, Windows ARM64/No se verificaron NPU, la conversión de modelos personalizados, la cobertura completa del modelo predeterminado ni la canalización completa de la interfaz de usuario de Zava.

## Entorno de prueba

Las ejecuciones en vivo observadas usaron Windows x64 en un Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 y el SDK de Python 2.5.0. Python Agent Framework era `1.0.0b261106`, y el SDK de Python de OpenAI era 2.54.0. El manifiesto del taller instalado permite un rango de versiones; estas son las versiones que se probaron realmente.

El paquete wheel del SDK de Python 2.3.1, la versión mínima indicada en el manifiesto, declara las importaciones de audio que usa el ejemplo de Whisper. Esta comprobación estática no demuestra que el ejemplo se ejecute con esta versión anterior.

Las comprobaciones de JavaScript usaron Node.js 24.24.0 y el SDK de JavaScript de OpenAI 4.104.0. Las ejecuciones iniciales usaron el SDK de JavaScript de Foundry Local 1.2.4. Las comprobaciones posteriores, solo con la caché, usaron el SDK 2.5.0, con ONNX Runtime 1.32.0 y ONNX Runtime GenAI 0.20.0 restaurados por separado en un directorio temporal de la sesión. Las comprobaciones de compilación de C# usaron .NET SDK 10.0.405.

Las pruebas anteriores de chat en vivo de Python anularon en memoria el alias del modelo y la caché para usar la variante de `qwen2.5-0.5b` CPU almacenada en caché. Los archivos de ejemplo siguen usando los alias documentados de forma predeterminada. Las pruebas satisfactorias de Whisper usaron `whisper-tiny`, no el valor predeterminado del ejemplo `whisper-medium`; los intentos posteriores con el modelo predeterminado se registran más adelante.

Las ejecuciones en vivo de C# usaron una copia local de la sesión del proyecto principal con las mismas dependencias que el proyecto del taller. Esa copia usó modelos `qwen2.5-0.5b` o `whisper-tiny` CPU almacenados en caché, omitió las descargas de proveedores de ejecución y falló en lugar de descargar un modelo que faltaba. No validan los alias predeterminados ni la configuración de inicio sin modificar.

En esa copia, `dotnet run --no-build --project <copy> -- <command>` finalizó correctamente para `chat`, `rag`, `agent`, `multi`, `toolcall` y `whisper` (con `samples/audio/zava-customer-inquiry.wav` aprobado explícitamente). El comando `eval` se detuvo ante JSON de evaluación no válido después de seis resultados. Que los procesos finalicen correctamente no demuestra la calidad de las respuestas.

La consola de la culminación de C# también se probó en una copia local de la sesión con el modelo pequeño almacenado en caché, las descargas y los reintentos desactivados, y las solicitudes y los límites de tokens acortados. La canalización se completó, pero el artículo se truncó e incluía afirmaciones inexactas. La copia se compiló sin metadatos de SourceLink porque no estaba dentro de una extracción de Git; el proyecto real ya había superado una compilación estricta.

Las ejecuciones en vivo de JavaScript usaron copias aisladas y una copia local de `qwen2.5-0.5b`. Para la culminación, las copias sustituyeron el alias predeterminado por ese modelo de CPU, exigieron que el modelo ya estuviera almacenado en caché, desactivaron las descargas y los reintentos, y acortaron las solicitudes y los límites de tokens. La copia web también usó un puerto efímero de loopback. La canalización CLI acotada se repitió con el SDK 2.5.0. Estas ejecuciones no demuestran el comportamiento con el modelo predeterminado, el ciclo completo de comentarios ni la calidad total de las respuestas.

## Inventario

El inventario abarca los archivos rastreados en inglés e identifica pruebas específicas, no una cobertura exhaustiva de pruebas. Las fechas del último commit corresponden a esta rama. Se excluyen las traducciones generadas y las imágenes traducidas.

| Ruta | Tipo | Lenguaje/entorno de ejecución | Archivo de dependencias | Pruebas | Último commit |
|---|---|---|---|---|---|
| `.gitignore` | Configuración | Varios | — | N/A | 2026-03-10 |
| `AGENTS.md` | Documentación | Markdown/texto | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Documentación | Markdown/texto | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Documentación | Markdown/texto | — | N/A | 2026-12-13 |
| `LICENSE` | Documentación | Markdown/texto | — | N/A | 2026-03-06 |
| `README.md` | Documentación | Markdown/texto | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Documentación | Markdown/texto | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/BasicChat.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/MultiAgent.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/Program.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | No | 2026-03-11 |
| `csharp/RagPipeline.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/SingleAgent.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/ToolCalling.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Ejemplo | .NET | `csharp/csharp.csproj` | Específicas | 2026-12-13 |
| `csharp/csharp.csproj` | Configuración | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Recurso | Imagen | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Recurso | Imagen | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Recurso | Imagen | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Recurso | Imagen | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Recurso | Imagen | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Recurso | Imagen | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Recurso | Imagen | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Recurso | Imagen | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Recurso | Imagen | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Ejemplo | Node.js | `javascript/package.json` | Específicas | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Prueba | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Ejemplo | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Ejemplo | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Ejemplo | Node.js | `javascript/package.json` | Específicas | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Prueba | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Ejemplo | Node.js | `javascript/package.json` | Específicas | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Prueba | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Ejemplo | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local.mjs` | Ejemplo | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/package.json` | Configuración | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratorio | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratorio | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratorio | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Configuración | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Ejemplo | Python | `python/requirements.txt` | Específicas | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Ejemplo | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-rag.py` | Ejemplo | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Ejemplo | Python | `python/requirements.txt` | Específicas | 2026-12-13 |
| `python/foundry-local-whisper.py` | Ejemplo | Python | `python/requirements.txt` | Específicas | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Ejemplo | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local.py` | Ejemplo | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/requirements.txt` | Configuración | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Prueba | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Prueba | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Prueba | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Prueba | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Prueba | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Prueba | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Recurso | Audio/documentación | Consulta el README de audio | No | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Consulta el README de audio | Enfocado | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Recurso | Audio/documentación | Consulta el README de audio | No | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Recurso | Audio/documentación | Consulta el README de audio | No | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Recurso | Audio/documentación | Consulta el README de audio | No | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Recurso | Audio/documentación | Consulta el README de audio | No | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Recurso | Audio/documentación | Consulta el README de audio | No | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Recurso | Audio/documentación | Consulta el README de audio | No | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Prueba | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Prueba | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configuración | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Prueba | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplicación | Python | `zava-creative-writer-local/src/api/requirements.txt` | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configuración | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplicación | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configuración | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | No | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplicación | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configuración | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Enfocado | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configuración | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Enfocado | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplicación | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Prueba | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Prueba | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Prueba | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Prueba | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Interfaz de usuario | Navegador | — | No | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Interfaz de usuario | Navegador | — | No | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Interfaz de usuario | Navegador | — | No | 2026-03-11 |

No `.github/` directorio, flujo de trabajo de CI del repositorio, configuración de Dependabot, flujo de trabajo de CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` ni `CONTRIBUTING.md` se encontraron en el checkout. No se verificaron la configuración del repositorio ni las funciones de seguridad a nivel de organización.

## Mapa de laboratorios a código

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Ejercicios de CLI | Ejercicios de CLI | Ejercicios de CLI |
| 2–3: SDK y chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Agente único | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Varios agentes | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Proyecto final Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluación | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Modelos personalizados | Comandos del laboratorio y ejemplos en línea | Comandos del laboratorio y ejemplos en línea | Comandos del laboratorio y ejemplos en línea |
| 11: Llamadas a herramientas | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Interfaz web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Cierre | Resumen | Resumen | Resumen |

La parte 12 comparte los archivos en `zava-creative-writer-local/ui/`. La parte 9 usa `samples/audio/`. Las partes 1, 10 y 13 no tienen un archivo de ejemplo dedicado en cada lenguaje. Los archivos indicados existen; esta comprobación no demuestra que se haya ejecutado cada fragmento.

## Resultados por parte y recorrido

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Se observaron en Windows la versión de CLI, el catálogo y los comandos de información del modelo. No se volvió a comprobar la ejecución del modelo interactivo predeterminado. | La misma CLI. | La misma CLI. |
| 2–3: SDK y chat | El administrador del SDK, la carga del modelo, el endpoint descubierto dinámicamente y el chat transmitido en flujo se ejecutaron con el modelo pequeño almacenado en caché. | Una copia del ejemplo nativo de chat del SDK 2.5.0, limitada a la caché, transmitió una respuesta. No se probó el alias predeterminado en esa ejecución y la respuesta contenía errores factuales. | El ejemplo de chat predeterminado se ejecutó correctamente tras configurar el proveedor. |
| 4: RAG | El ejemplo se ejecutó con el modelo pequeño almacenado en caché. La calidad de la salida no se evaluó sistemáticamente. | Se ejecutó una copia limitada del SDK 2.5.0 con el modelo almacenado en caché, pero incluyó detalles de instalación que no aparecían en el contexto recuperado. | El ejemplo de RAG predeterminado se ejecutó tras configurar el proveedor; la calidad de fundamentación no se evaluó sistemáticamente. |
| 5–6: Agentes | Los ejemplos de agente único y varios agentes se ejecutaron con el modelo pequeño almacenado en caché. Se observaron respuestas completas y transmitidas en flujo de Agent Framework; una sesión de dos turnos recordó el nombre proporcionado en el primer turno. | Las copias limitadas del SDK 2.5.0 completaron llamadas de agente único y de varios agentes con el modelo almacenado en caché; la salida de varios agentes quedó truncada. | Los ejemplos predeterminados de agente único y de varios agentes se completaron tras configurar el proveedor; la calidad de la salida no se evaluó sistemáticamente. |
| 7: Proyecto final Zava | Las pruebas de agentes simulados cubren la aceptación y dos rondas de revisión. No se ejecutó la canalización completa con API en vivo. | Una copia de CLI limitada que usaba el modelo almacenado en caché completó la investigación, la búsqueda de productos, la redacción y la edición con el SDK 2.5.0. No se probaron la configuración predeterminada ni las revisiones. | Una copia de consola limitada que usaba el modelo almacenado en caché completó la canalización. El artículo quedó truncado y contenía imprecisiones; la configuración predeterminada y las revisiones siguen sin verificarse. |
| 8: Evaluación | El modelo predeterminado completó ambas evaluaciones de cinco casos. Una ejecución anterior con el modelo pequeño se detuvo tras siete resultados debido a una salida no válida del evaluador. | El modelo predeterminado completó ambas evaluaciones de cinco casos. Una ejecución anterior y limitada con el modelo pequeño se detuvo tras un resultado debido a una salida no válida del evaluador. | Tras configurar correctamente el proveedor, el modelo predeterminado completó ambas evaluaciones de cinco casos. Una ejecución anterior con el modelo almacenado en caché se detuvo tras seis resultados debido a una salida no válida del evaluador. |
| 9: Whisper | El `whisper-medium` ejemplo devolvió texto para los seis archivos WAV usando fragmentación, pero la transcripción larga tenía omisiones. No se evaluó la precisión de la transcripción completa. | El `whisper-medium` ejemplo devolvió texto para los seis archivos WAV usando fragmentación, pero la transcripción larga tenía omisiones. No se evaluó la precisión de la transcripción completa. | Una copia de validación que seleccionaba la CPU `whisper-medium` transcribió los seis archivos en la comparación siguiente. La variante CUDA predeterminada se cargó, pero la transcripción falló en el primer archivo porque no estaban disponibles las dependencias de ejecución. |
| 10: Modelos personalizados | No se ejecutaron la conversión, el registro ni la inferencia de Qwen3. | No se ejecutó la inferencia con modelos personalizados. | No se ejecutó la inferencia con modelos personalizados. |
| 11: Llamadas a herramientas | El modelo almacenado en caché solicitó `get_weather`; su respuesta final afirmó incorrectamente que se había producido un error. | Las pruebas basadas en simulaciones cubren la conversación con el resultado de la herramienta y una respuesta directa. Una ejecución del SDK 2.5.0 con el modelo almacenado en caché solicitó `get_weather`, pero su respuesta final afirmó incorrectamente que se había producido un error. | La copia de validación solicitó `get_weather`, pero su respuesta final afirmó incorrectamente que se había producido un error. |
| 12: Interfaz web | Una ejecución predeterminada de FastAPI transmitió NDJSON válido y texto del redactor en Edge, pero no llegó al editor en diez minutos. | Una ejecución web predeterminada transmitió NDJSON válido y texto del redactor en Edge, pero no llegó al editor en diez minutos. | Una ejecución web predeterminada transmitió NDJSON válido en Edge y llegó a una revisión solicitada por el editor. La siguiente respuesta del editor no era válida y la interfaz mostró un error; aun así, todas las insignias seguían `done`. No se verificó que se completara correctamente. |

La parte 13 y el resto del contenido del taller sin modificar quedaron fuera de esta revisión específica de actualización. Un estado de «no ejecutado» no equivale a un resultado satisfactorio.

### Comprobaciones adicionales con el modelo predeterminado

Estas comprobaciones se ejecutaron en Windows x64 con las descargas del modelo y del proveedor de ejecución habilitadas. No permiten establecer los resultados en otras plataformas o hardware.

| Área | Resultado observado |
|---|---|
| Chat y RAG de Python | Los ejemplos documentados de `phi-3.5-mini` chat y RAG generaron respuestas. Al principio, la salida redirigida del chat falló debido a la codificación de la consola de Windows; establecer `PYTHONUTF8=1` permitió que el chat terminara. La calidad de la respuesta de RAG no se evaluó sistemáticamente. |
| Llamadas a herramientas en Python | El ejemplo predeterminado `qwen2.5-0.5b` solicitó la herramienta del tiempo, pero dio una respuesta final incorrecta. Una copia local de la sesión que solo cambiaba la instrucción solicitó la herramienta de población y devolvió 8,8 millones. La salida redirigida requirió UTF-8. |
| Llamadas a herramientas en Python / Qwen3 | Las copias en memoria que usaban `qwen3-0.6b` solicitaron las herramientas del tiempo y de población para sus respectivas instrucciones. Ambas dieron inicialmente respuestas finales vacías. Una ejecución posterior sobre el tiempo con el ejemplo actualizado mostró el resultado de la herramienta y terminó con un error explícito de respuesta vacía. |
| Llamada a herramientas de Python / Phi-4-mini | Una copia en memoria que usaba `phi-4-mini` descargó y cargó el modelo, pero devolvió una solicitud de función JSON textual como respuesta directa en lugar de una llamada estructurada a una herramienta. La herramienta no se ejecutó. |
| Agente de Python y FastAPI | Los primeros intentos con la configuración predeterminada fallaron tras errores de transporte del catálogo e indicaron que no se encontró el modelo seleccionado. Esto no demuestra que los alias no existan. Un intento posterior con FastAPI cargó el modelo predeterminado y sirvió la interfaz compartida en Edge sin interfaz gráfica. La solicitud del artículo devolvió HTTP 200 y 789 registros NDJSON válidos, incluido texto transmitido en flujo por el redactor; las insignias de investigador y marketing llegaron a `done`, mientras que la de redactor permaneció en `running` y la de editor en `waiting`. La solicitud no se completó en diez minutos, por lo que no se verificó el ciclo de retroalimentación del evaluador. |
| Whisper de Python | La primera ejecución con la configuración predeterminada `whisper-medium` falló tras errores de transporte del catálogo. Un reintento posterior con protecciones descargó el modelo, devolvió texto para los seis archivos WAV y finalizó correctamente; el archivo más largo se dividió en nueve fragmentos, pero su salida omitió pasajes sustanciales. No se evaluó la precisión completa de la transcripción. |
| Evaluación de Python | Tras detener una ejecución inicial por presión de memoria, una ejecución con protecciones del modelo `phi-3.5-mini` de CPU predeterminado completó ambos cuadros de puntuación de cinco casos. La puntuación combinada de referencia fue 0.95 y la especializada fue 0.97; el evaluador del modelo calificó las diez respuestas con/5. Estas puntuaciones automáticas no determinan la calidad de las respuestas. |
| Chat de JavaScript | El modelo `phi-3.5-mini` predeterminado se descargó y cargó, pero la generación nativa falló al asignar una caché de valores y claves para el contexto del modelo de 131,072 tokens. Un reintento con un límite de salida menor generó una respuesta, pero se detuvo antes de confirmar su finalización cuando las comprobaciones simultáneas casi agotaron la memoria disponible. Otro reintento con protecciones se detuvo cuando la memoria libre cayó por debajo del umbral de seguridad. No se ha verificado que el límite solucione el problema. |
| Evaluación de JavaScript | El modelo `phi-3.5-mini` predeterminado completó ambos cuadros de puntuación de cinco casos. La puntuación combinada de referencia fue 0.95 y la especializada fue 0.97; el evaluador del modelo calificó las diez respuestas con/5. Estas puntuaciones automáticas no determinan la calidad de las respuestas. |
| Llamada a herramientas de JavaScript | El `qwen2.5-0.5b` ejemplo predeterminado solicitó la herramienta meteorológica y mostró su resultado simulado, pero la respuesta final afirmó incorrectamente que se había producido un error. |
| Llamada a herramientas de JavaScript / Qwen3 | Una copia aislada que solo cambiaba el alias a `qwen3-0.6b` solicitó la herramienta meteorológica y mostró el resultado; después finalizó con el nuevo error explícito de respuesta vacía. |
| Llamada a herramientas de JavaScript / Phi-4-mini | Una copia aislada que solo cambiaba el alias a `phi-4-mini` se detuvo porque la descarga del modelo no finalizó en ocho minutos. No se probaron las llamadas a herramientas. |
| Whisper de JavaScript | El ejemplo predeterminado usó `openai-whisper-medium-generic-cpu:4`, devolvió texto para los seis archivos WAV y finalizó correctamente. La grabación más larga se dividió en nueve fragmentos; su salida contenía omisiones y no se evaluó la precisión completa de la transcripción. |
| Web de JavaScript | El backend predeterminado falló inicialmente tras errores de transporte del catálogo; un reintento cargó el modelo de CPU predeterminado y sirvió la interfaz compartida en Edge sin interfaz gráfica. La solicitud del artículo devolvió HTTP 200 y 724 registros NDJSON válidos, incluido texto transmitido en flujo por el redactor; las insignias de investigador y marketing llegaron a `done`, mientras que la de redactor permaneció en `running` y la de editor en `waiting`. La solicitud no se completó en diez minutos, por lo que no se verificó el ciclo de retroalimentación del evaluador. |
| C# chat, RAG y agentes | La configuración inicial del chat falló cuando el SDK seleccionó un modelo TensorRT RTX tras un fallo en la descarga del proveedor CUDA. Después de configurar correctamente el proveedor, los comandos `chat`, `rag`, `agent` y `multi` sin modificar se completaron con `phi-3.5-mini-instruct-trtrtx-gpu:2`. La calidad de la salida no se evaluó sistemáticamente. |
| C# web | Una ejecución inicial seleccionó una variante TensorRT RTX tras fallar la descarga del proveedor CUDA; la carga del modelo falló porque faltaba la biblioteca CUDA. Un reintento posterior completó la configuración del proveedor y sirvió la interfaz en Edge sin interfaz gráfica. La solicitud del artículo devolvió HTTP 200 y 3,016 registros NDJSON válidos. El editor solicitó una revisión, que volvió a ejecutar la investigación y la redacción, pero la siguiente respuesta del editor no era válida y la interfaz mostró un error, mientras las cuatro insignias permanecían en `done`. |
| C# llamada a herramientas | En una ejecución posterior, la configuración del proveedor de ejecución indicó que se había completado correctamente y el modelo `qwen2.5-0.5b` predeterminado se descargó, pero la variante OpenVINO NPU seleccionada no se pudo cargar porque una función experimental de ONNX Runtime no estaba disponible. No se llegó a la llamada a la herramienta ni a su respuesta final. |
| C# evaluación | Después de que la configuración del proveedor de ejecución indicara que se había completado correctamente, el modelo `phi-3.5-mini-instruct-trtrtx-gpu:2` predeterminado completó ambos cuadros de puntuación de cinco casos. La puntuación combinada de referencia fue 0.93 y la especializada fue 0.94; el evaluador del modelo calificó las diez respuestas con/5. Estas puntuaciones automáticas no determinan la calidad de las respuestas. |
| C# Whisper | La descarga y la `whisper-medium` carga del modelo `openai-whisper-medium-cuda-gpu:3` predeterminado se completaron correctamente tras configurar el proveedor. La transcripción falló con el primer archivo WAV: el entorno de ejecución indicó que faltaba `nvrtc64_120_0.dll` y que se había producido un error de gráfico de Flash Attention de cuDNN. |
| Generador de la parte 10 | `onnxruntime-genai` Se instaló 0.20.0, pero la ayuda del generador falló porque faltaba `onnx_ir` . Al instalar los requisitos previos del generador desde la fuente de paquetes configurada se produjeron tiempos de espera de TLS y una discrepancia de integridad del paquete. Un reintento posterior volvió a fallar la comprobación de integridad; no se omitió dicha comprobación. Se pudo acceder a la configuración del modelo de Hugging Face, pero no se ejecutaron la conversión, el registro de la caché ni la inferencia. |

### Seguimiento de audio largo de la parte 9

Las ejecuciones originales predeterminadas de Python y JavaScript omitieron ambas pasajes sustanciales de `zava-full-project-walkthrough.wav` a pesar de imprimir la frase final. Una comprobación independiente y acotada con el SDK de Python 2.5.0 usó la misma variante del modelo `openai-whisper-medium-generic-cpu:4` y la opción de inglés en el segmento de 30–60 segundos de la grabación. Solo devolvió `the`. Al dividir ese mismo intervalo en dos solicitudes de 15 segundos, se devolvió mucho más del texto de referencia del generador. Este único segmento no permitió establecer un tamaño de fragmento fiable.

Antes de una ejecución A/B posterior, la comparación definió la **recuperación ordenada de palabras** como la subsecuencia común más larga de tokens de palabras alfanuméricas ASCII en minúsculas dividida por el número de tokens de referencia en `samples/audio/generate_samples.py`. Esto ignora las mayúsculas y la puntuación, pero no normaliza los números hablados ni los nombres de productos; mide la coincidencia de palabras, no el significado ni la precisión factual. Para cambiar a 15 segundos se exigía una mejora de al menos 0.05 en la media no ponderada de los seis archivos en cada trayectoria completada, sin que ningún archivo disminuyera más de 0.02. Son criterios prácticos, no garantías estadísticas.

Copias locales de la sesión de los ejemplos de Python, JavaScript y C# procesaron los seis archivos WAV incluidos en el repositorio en Windows x64 con el SDK 2.5.0, en inglés y con `openai-whisper-medium-generic-cpu:4`, una vez con fragmentos de 30 segundos y otra con fragmentos de 15 segundos. Las copias usaron una caché de modelos local a la sesión; C# seleccionó explícitamente la variante de CPU y omitió las descargas de proveedores. El lote de 15 segundos de C llegó al último archivo antes de que el límite de cinco minutos lo detuviera; ese archivo se completó por separado en una sesión nueva con el mismo modelo y tamaño de fragmento. Las puntuaciones de recuperación redondeadas fueron idénticas en las tres trayectorias:

| Grabación | 30 segundos | 15 segundos |
|---|---:|---:|
| Consulta de cliente | 1.000 | 1.000 |
| Recorrido completo del proyecto | 0.717 | 0.752 |
| Reseña de producto | 0.926 | 0.543 |
| Planificación del proyecto | 0.876 | 0.570 |
| Llamada de soporte | 0.988 | 0.988 |
| Preparación del taller | 0.940 | 0.933 |
| **Media no ponderada** | **0.908** | **0.798** |

Los fragmentos más cortos mejoraron la puntuación del archivo largo, pero la redujeron sustancialmente en otros dos, por lo que no se cumplió el criterio predefinido y los ejemplos conservan los fragmentos de 30 segundos. Se trata de ejecuciones únicas por configuración en una variante de CPU, con el archivo# final de C ejecutado por separado; no demuestran paridad general, precisión ni la causa de las omisiones. Revise las transcripciones completas comparándolas con sus grabaciones.

### Comparación de repetición de la parte 8

Se ejecutó una evaluación adicional con el modelo predeterminado sin modificar, de forma secuencial en cada trayectoria, en la misma máquina Windows x64 y con el mismo conjunto de datos, variantes de instrucciones, versiones del SDK y variantes del modelo que en las ejecuciones completadas anteriores. Python y JavaScript usaron `Phi-3.5-mini-instruct-generic-cpu:2`; C# usó `phi-3.5-mini-instruct-trtrtx-gpu:2`. Las tres repeticiones se completaron.

Antes de las repeticiones, esta comprobación definió tolerancias prácticas de evaluación para las puntuaciones mostradas y redondeadas: una diferencia absoluta de como máximo 0.05 para las puntuaciones combinadas, 0.10 para cada puntuación de regla y un punto para cada puntuación del evaluador de 1 a 5. El umbral combinado es un criterio de cinco puntos porcentuales; el umbral de reglas admite un pequeño cambio en la cobertura discreta de palabras clave, y el umbral del evaluador permite un paso ordinal. Son criterios elegidos para la comparación, no límites establecidos estadísticamente ni garantías de calidad.

| Trayectoria | Puntuación combinada de referencia: primera → repetición | Puntuación combinada especializada: primera → repetición | Comparación por caso |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Las diez puntuaciones de reglas, las puntuaciones del evaluador, las fracciones de palabras clave y las comprobaciones de longitud/y de términos prohibidos no cambiaron. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Las diez puntuaciones de reglas, las puntuaciones del evaluador, las fracciones de palabras clave y las comprobaciones de longitud/y de términos prohibidos no cambiaron. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Cambió la puntuación de reglas en siete de diez casos; tres superaron la tolerancia de 0.10 por caso. Las diez puntuaciones del evaluador se mantuvieron en/5, y las comprobaciones de longitud no cambiaron. Una comprobación de términos prohibidos cambió de fallo a aprobado. |

Para C#, las puntuaciones de reglas que cambiaron fueron las de los casos de referencia 2: 0.87 → 1.00, 3: 0.93 → 0.87 y 4: 0.87 → 1.00; y las de los casos especializados 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 y 4: 0.67 → 0.93. El cambio en términos prohibidos se produjo en el caso especializado 4. Todos los cambios en las puntuaciones combinadas estuvieron dentro del criterio de 0.05; la variación por caso de C# superó su criterio para las puntuaciones de reglas a pesar del resultado agregado. Los ejemplos no definen un umbral general de aprobación por caso.

Son observaciones de dos ejecuciones por trayectoria, no una prueba de reproducibilidad general ni de precisión factual. La coincidencia de las puntuaciones mostradas no demuestra que las respuestas del modelo fueran idénticas.

## Comprobaciones y limitaciones

| Comprobación | Resultado |
|---|---|
| `python -m unittest discover -s python/tests -v` | Se aprobaron quince pruebas específicas de Python, incluidas las de salida del resultado de herramientas y gestión de respuestas vacías, gestión de errores del generador de audio, análisis de respuestas del evaluador, división en fragmentos de WAV largos, limpieza del flujo del redactor y delimitación de revisiones del orquestador. |
| Comprobaciones de regresión del editor de Capstone | Dos pruebas de Python, dos pruebas de JavaScript y un banco de pruebas de C# abarcan decisiones aceptadas, revisadas y malformadas del editor. Las pruebas de Python y JavaScript también abarcan eventos de error en las rutas iniciales y de revisión. Ambos proyectos Capstone de C# se compilaron tratando las advertencias como errores. |
| Comprobaciones de regresión de división de WAV en fragmentos | Se aprobaron nueve pruebas configuradas entre trayectorias, incluidas las de las cabeceras de los seis archivos WAV incluidos en el repositorio, fragmentos canónicos y con relleno, conservación de PCM byte por byte y rechazo de entradas malformadas en JavaScript y C#. La ejecución exclusiva de JavaScript aprobó cuatro pruebas y omitió cinco casos entre trayectorias cuando no se configuraron los bancos de pruebas. |
| Compilación de Python | Se compilaron los 20 archivos Python de código fuente en inglés incluidos en el seguimiento usando rutas de salida aisladas y cortas. |
| Prueba de humo de la web de Python | Con agentes simulados, un cliente de prueba de FastAPI devolvió los archivos correspondientes de la interfaz compartida y 30 registros NDJSON válidos para una solicitud de artículo con dos revisiones. Esto no ejercitó un modelo activo ni un navegador. |
| `node --test` en las pruebas de llamadas a herramientas y evaluación | Se aprobaron cinco pruebas con una instalación aislada del SDK 2.5.0, incluida la regresión añadida para respuestas vacías; las respuestas de la API se simularon. |
| Comprobaciones de dependencias de JavaScript | Las instalaciones temporales de ambos manifiestos de JavaScript resolvieron el SDK 2.5.0 y las restricciones de dependencias declaradas. Las consultas de avisos para ambos grafos de dependencias resueltos no dieron resultados; se desconoce si las fuentes de avisos son completas. No se generaron archivos de bloqueo del repositorio. |
| `node --check` | Los 18 archivos JavaScript superaron las comprobaciones de sintaxis. Tras restaurar la carga útil nativa correspondiente en un entorno temporal, una prueba aislada del SDK y ejecuciones seleccionadas con modelos almacenados en caché se iniciaron correctamente. |
| Prueba de humo de la web de JavaScript | Se inició una copia aislada con `node --no-warnings server.mjs` y un modelo almacenado en caché. Una solicitud acotada de `POST /api/article` devolvió 200 con eventos de canalización y del redactor parcial. Tras corregir la ruta, `GET /` y `GET /app.js` devolvieron 200 y coincidieron con los archivos de la interfaz compartida; no se repitió la solicitud POST. |
| `dotnet build -warnaserror` | Ambos proyectos Capstone restauraron dependencias y se compilaron tras actualizar una dependencia de compilación. El proyecto principal restauró dependencias y se compiló con Agent Framework 1.28.0 y OpenAI 2.15.0. Se había seleccionado la versión 1.29.0 como la última versión estable, pero no estaba disponible desde la fuente configurada (`NU1102`); no se verificó su comportamiento en tiempo de ejecución. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | El comando no informó de ningún paquete vulnerable con las fuentes actuales. Esto no demuestra que las fuentes contengan una base de datos de avisos completa. |
| Compilación de compatibilidad del proyecto principal | Una copia local de la sesión compilada con el catálogo de la Parte 2, la conversación de la Parte 5 y los fragmentos de titulares de la Parte 6 usando Agent Framework 1.28.0. Un arnés independiente superó 12 casos del analizador de jueces con esta copia. |
| Comprobación sin# RID | En Windows x64, se compiló una copia del proyecto local de la sesión con la propiedad `RuntimeIdentifier` eliminada y las advertencias tratadas como errores. Después ejecutó un chat con el modelo almacenado en caché mediante SDK 2.5.0; ARM64 y macOS siguen sin verificarse. |
| Ruff | Los ejemplos de Python, las pruebas, el generador de audio y la API del proyecto final superaron las pruebas `ruff check` tras resolver nueve hallazgos. |
| Documentación | Una comprobación de enlaces locales de Markdown y HTML, referencias a imágenes y anclas locales no encontró fallos entre 136 referencias. Tras corregir el enlace de la plataforma, 58 URL públicas y sus anclas referenciadas respondieron correctamente. Se excluyeron nueve ejemplos locales, tres identificadores de espacio de nombres XML y una URL de servicio de paquetes. La comprobación no abarca todos los formatos de enlace de Markdown ni ejecuta todos los fragmentos. |
| Recursos de imagen y audio | Las 18 imágenes versionadas se analizaron como SVG o superaron las comprobaciones de CRC de PNG y de flujo de imagen. Los seis archivos WAV versionados tenían encabezados legibles. Una ejecución temporal en Windows generó seis archivos WAV con pyttsx3 2.99; el script actualizado generó y comprobó por separado un WAV corto y lo omitió correctamente en una segunda ejecución. |
| CLI de Mermaid | Una instalación temporal del manifiesto raíz con los scripts desactivados representó un pequeño diagrama de prueba en SVG usando un navegador Edge local ya existente. El repositorio no tiene `.mmd` archivos de origen versionados. |
| Recursos generados | No se incluyeron archivos traducidos, recursos de modelos ni audio generado en las confirmaciones de actualización. |
| Script de validación de NPU | `tests/validate-npu-workaround.tests.ps1` superó los casos simulados de éxito y error en Windows PowerShell y PowerShell 7. En Windows x64, la comprobación previa real se detuvo en `NU1102` antes de ejecutar ejemplos; no se confirmó la ejecución de NPU. |

La primera solicitud de Whisper de Python sin fragmentación truncó una grabación de 34,9 segundos. Con fragmentación, una grabación de 251,8 segundos llegó a su frase final. Las tres pistas devolvieron texto para las seis grabaciones incluidas usando copias de validación solo de caché. Esto demuestra una cobertura mejorada, no una prueba completa de calidad de transcripción ni de paridad entre idiomas. JavaScript y C `whisper-tiny` ahora localizan los fragmentos de formato RIFF y de datos; Python usa el analizador estándar de# Python. `wave` Python.

Para las comprobaciones de los seis archivos, los comandos fueron `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` y `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Las copias usaron el directorio WAV incluido y el modelo de CPU almacenado en caché, y rechazaron las descargas de modelos; no probaron la configuración `whisper-medium` predeterminada. La ejecución completa de detección de pruebas de JavaScript quedó bloqueada por dependencias de checkout ausentes en otras dos pruebas; las pruebas específicas de WAV y del editor sí se superaron.

Ahora, los ejemplos de evaluación aceptan una puntuación JSON sin más o una puntuación identificable explícitamente en texto no JSON, e indican cuando falta el razonamiento. Las demás respuestas no válidas del juez detienen la ejecución en lugar de generar una puntuación predeterminada. Los laboratorios revisados usan la estructura de taller existente y añaden explicaciones y advertencias específicas, pero la lista completa para escribir para principiantes —incluidos ejemplos de código progresivos e introducciones a las secciones— no se cumple de manera uniforme. Hace falta una revisión pedagógica adicional antes de afirmar que se cumple plenamente el estilo.

## Estado de los problemas y las solicitudes de incorporación de cambios

La consulta de solo lectura del 2026-12-13 devolvió tres problemas abiertos, ninguna solicitud de incorporación de cambios abierta y ningún problema cerrado en los 90 días anteriores. Los tres problemas abiertos carecían de etiquetas y responsables; #el n.º 7 llevaba más de 60 días sin actividad. Las recomendaciones que siguen no son acciones de GitHub.

| Problema | Parte / lenguaje | Categoría | Gravedad | Estado | Duplicado / upstream | Acción recomendada |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK de Python | SDK/Cambio de API | Alta | Confirmado con `origin/main`: la dependencia y las importaciones indicadas de la versión 0.x siguen presentes. La rama de actualización migra los ejemplos. | — | Revisar la migración antes de decidir si se cierra. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalación / Windows ARM64 | Hardware / instalador | Alta | No se reprodujo en ARM64 el fallo de instalación original. El recurso de lanzamiento indicado devolvió HTTP 200 a una solicitud HEAD. | Relacionado con #el n.º 30; no se ha confirmado la equivalencia subyacente. | Solicitar un resultado de instalación ARM64 reciente antes de tomar una decisión. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalación / Windows x64 | Instalador | Alta | La captura de pantalla original muestra un 404. El recurso de lanzamiento indicado devolvió HTTP 200 a una solicitud HEAD; no se intentó una instalación nueva. | Relacionado con #el n.º 29; la arquitectura es distinta. | Solicitar un resultado de instalación x64 reciente antes de tomar una decisión. |

| Solicitud de incorporación de cambios | Título | Tipo | CI | Conflictos | Riesgo | Acción recomendada |
|---|---|---|---|---|---|---|
| — | No se devolvieron solicitudes de incorporación de cambios abiertas | — | — | — | — | Ninguna acción. |

No se añadieron etiquetas ni comentarios, y no se cerró ni fusionó nada. Los estados de los problemas anteriores son una instantánea, no una reproducción exhaustiva.

## Hallazgos de contenido y validación

| ID | Área | Hallazgo | Categoría | Gravedad | Decisión / evidencia | Problema relacionado |
|---|---|---|---|---|---|---|
| C1 | Parte 8 / todas las pistas | La salida del juez podía bloquear Python o generar silenciosamente una puntuación predeterminada. | Ejemplo defectuoso | Media | Se corrigió el análisis y se añadieron pruebas específicas de Python y JavaScript. Las ejecuciones con el modelo predeterminado y una repetición completaron ambas hojas de puntuación en las tres pistas; ejecuciones anteriores con un modelo pequeño se detuvieron ante una salida no válida del juez. C# mostró variaciones entre casos en la repetición; la reproducibilidad a mayor escala sigue sin verificarse. | — |
| C2 | Parte 10 | El repositorio de recetas de Olive enlazado devolvió HTTP 404. | Enlace roto | Baja | Se sustituyó el enlace por documentación accesible de Olive; la guía actual de Microsoft Learn aún enlaza al repositorio no disponible. Informar al proyecto upstream es una posibilidad, pero no se ha hecho. | — |
| C3 | Script de validación de NPU | El script usaba una ruta local de checkout codificada y afirmaba resultados históricos de dispositivo, versión y ejecución. | Script | Media | Se corrigieron las rutas y los informes, se añadió una comprobación previa de compilación y se etiquetaron los indicadores de registro como no concluyentes. La ejecución real de NPU sigue bloqueada. | — |
| C4 | Proyecto principal de# / C | Agent Framework 1.29.0 no estaba disponible en la fuente de paquetes configurada. | Disponibilidad de dependencias | Alta | Se seleccionó la versión estable 1.28.0; el proyecto real se restauró y compiló, y una copia con el modelo en caché probó las llamadas completa y de transmisión de Agent Framework. Las versiones posteriores y las ejecuciones con el modelo predeterminado siguen sin verificarse. | — |
| C5 | JavaScript / todos los ejemplos y el proyecto final | Las instalaciones del SDK con los scripts desactivados no incluían la carga útil completa del entorno de ejecución nativo. | Entorno / Instalación del SDK | Alta | Se restauraron por separado las cargas útiles nativas correspondientes en un entorno temporal; el inicio del SDK 2.5.0 y algunas ejecuciones seleccionadas con el modelo en caché fueron correctos. La instalación predeterminada y los demás ejemplos siguen sin verificarse. | — |
| C6 | Instalación / Windows | Se notificaron errores 404 del instalador para ARM64 y x64. | Instalación del entorno de / ejecución del modelo | Alta | Ambas URL históricas de recursos devolvieron HTTP 200 a solicitudes HEAD; no se volvieron a probar la instalación del paquete ni la ejecución en ARM64. | #29, #30 |
| C7 | Parte 12 / JavaScript | El servidor web resolvía la interfaz de usuario compartida dentro de `src` en lugar de la raíz del proyecto final, por lo que las solicitudes de archivos estáticos devolvían 404. | Aplicación defectuosa | Media | Se corrigió la ruta relativa de la interfaz; un servidor aislado devolvió los archivos HTML y JavaScript correspondientes. | — |
| C8 | Parte 9 / generador de audio | El script informaba de que la ejecución había terminado correctamente incluso si faltaba un archivo WAV o estaba vacío. | Script defectuoso | Media | Se añadió un error para las salidas ausentes o vacías, se detiene el motor en caso de fallo y se agregaron pruebas específicas. | — |
| C9 | Parte 9 / JavaScript | Una transcripción breve devolvía texto legible, pero no informaba de la duración del audio con SDK 1.2.4 y 2.5.0. | SDK / Comportamiento de la API | Baja | Comparar los metadatos de duración con el contrato del SDK actual antes de plantearse informar al proyecto upstream. | — |
| C10 | Partes 7 y 12 / Python | Las notificaciones de revisión eran tuplas y los arreglos de evaluación finales carecían de terminadores de línea, lo que rompía el encuadre NDJSON; también se omitían los eventos de finalización de la última revisión. | Aplicación defectuosa | Media | Se corrigieron el encuadre y los eventos de estado final; las pruebas específicas cubren la aceptación, dos revisiones y la respuesta HTTP simulada. Una ejecución en vivo transmitió NDJSON válido, pero no llegó al editor en diez minutos. | — |
| C11 | Partes 7 y 12 / todas las pistas | La salida no válida del editor se trataba como aceptación, lo que permitía que un artículo sin revisar apareciera como aprobado. | Aplicación defectuosa | Alta | Se rechazan las decisiones no válidas o no reconocidas en Python, JavaScript y ambas aplicaciones de# C; los backends web generan un error. Las pruebas específicas sin conexión cubren cada pista. | — |
| C12 | Parte 9 / JavaScript y C# | Los fragmentadores daban por supuesto que el encabezado WAV medía 44 bytes, pero las seis grabaciones incluidas comienzan los datos de audio en el byte 46. | Ejemplo defectuoso | Media | Se analizan los fragmentos RIFF y se conservan los fotogramas PCM; las pruebas entre pistas comparan los datos de los fragmentos byte a byte y las copias de validación con el modelo en caché transcribieron los seis archivos. | — |
| C13 | Chat nativo de JavaScript | La generación `phi-3.5-mini` predeterminada no pudo asignar la caché de contexto en Windows x64. | SDK / comportamiento del modelo | Alta | Se añadieron instrucciones para solucionar problemas; un límite de salida menor no permitió confirmar una ejecución predeterminada segura y completa. Reproducir e investigar la asignación de contexto antes de presentar un informe upstream. | — |
| C14 | Proveedores de ejecución de# / C | La selección de proveedor y modelo provocó fallos de inferencia. | SDK / selección de proveedor | Alta | El chat predeterminado y el inicio de la web fallaron inicialmente tras un fallo al configurar el proveedor CUDA y seleccionar un modelo TensorRT RTX; una ejecución de evaluación posterior tuvo éxito tras configurar el proveedor. La variante OpenVINO NPU de llamadas a herramientas falló por una función experimental no disponible del entorno de ejecución. Whisper CUDA predeterminado falló durante la inferencia debido a la ausencia de NVRTC y a un error de cuDNN. La descarga aislada de la variante para CPU falló en las ocho regiones candidatas, así que no se añadió ninguna alternativa. | — |
| C15 | Parte 11 / todas las pistas | El laboratorio indicaba a los alumnos que compararan la respuesta con los resultados de las herramientas, pero los ejemplos no mostraban los resultados devueltos. | Salida de ejemplo | Media | Se imprime cada resultado simulado de herramienta antes de la respuesta final en las tres pistas. Se superaron las pruebas de regresión de salida de Python y JavaScript, la ejecución predeterminada de Python mostró el resultado y C# superó una compilación estricta; la salida en vivo de C# sigue sin verificarse. | — |
| C16 | Parte 11 / todas las pistas | Un modelo puede devolver texto de respuesta vacío después de una llamada a una herramienta, mientras que los ejemplos indicaban que el proceso había tenido éxito o no mostraban ninguna respuesta útil. | Gestión de errores de los ejemplos | Media | Se notifican como errores las respuestas directas vacías o las respuestas vacías posteriores a una llamada a herramienta. Las pruebas específicas de Python y JavaScript cubren ambas rutas, y las comprobaciones en vivo con Qwen3 probaron el error posterior a la llamada a herramienta en ambas pistas. C# superó una compilación estricta, pero su ruta de respuesta en vivo sigue sin verificarse. | — |
| C17 | Parte 12 / interfaz de usuario compartida | Tras un fallo del editor durante una revisión de# C, la interfaz mostraba el error, pero las cuatro insignias de agentes seguían indicando `done`. | Informes de estado | Media | Se añadieron eventos de inicio del investigador al revisar en todas las pistas y eventos de inicio del editor en los flujos de revisión de# C y JavaScript. Un flujo determinista de JavaScript de revisión seguida de error, ejecutado en Edge, mostró el error y dejó la insignia del editor `running`en lugar de `error`. Siguen pendientes la gestión compartida del estado de error de la interfaz y una prueba de regresión del navegador satisfactoria. | — |
| C18 | Parte 9 / audio largo | Las transcripciones predeterminadas de Python y JavaScript omitían pasajes importantes pese a llegar a la frase final. | Modelo / comportamiento del SDK | Alta | Una comparación de seis archivos y tres pistas en CPU detectó que los fragmentos de 15 segundos mejoraban la puntuación de un archivo largo, pero reducían considerablemente las de otros dos. Se mantuvieron los fragmentos de 30 segundos y se añadieron orientaciones para los alumnos; la causa, una estrategia de fragmentación fiable y una paridad más amplia siguen sin verificarse. | — |

Los problemas históricos conocidos 1–3 y 5 enlazan a informes upstream cerrados como completados; esos cierres no demuestran que el SDK actual se haya validado en hardware Snapdragon. El paquete actual del SDK 2.5.0 incluye `net8.0`, `net9.0` y `netstandard2.0` ensamblados. El problema de Whisper en JavaScript sigue sin verificarse y no tiene un enlace confirmado a un problema coincidente.

## Revisión de seguridad

Una revisión privada y específica examinó la actualización y los límites pertinentes del repositorio. No identificó ningún problema explotable específico de la actualización. Un análisis con expresiones regulares de los parches de confirmación de la rama no encontró coincidencias con los patrones probados de claves privadas, tokens y cadenas de conexión; no se incluyeron contenidos binarios ni formatos de secretos no reconocidos. Una comprobación anterior del historial abarcó 1.654 blobs de texto, pero omitió 611 blobs binarios y dos blobs de más de 2 MiB. Ninguna de las comprobaciones sustituye a un análisis dedicado de secretos en todo el historial.

Las consultas a GitHub Advisory Database abarcaron 359 versiones distintas del entorno local de validación de Python y de los grafos de dependencias de npm y NuGet almacenados en caché. Los resultados se conservan de forma privada para que los revisen los responsables de mantenimiento. Son instantáneas de las versiones resueltas, no una auditoría de todas las versiones permitidas por los manifiestos ni de todas las dependencias específicas de cada plataforma. No se pudo determinar la configuración de seguridad del repositorio.

## Referencias

- [Referencia del SDK de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Guía de migración del SDK de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Guía de audio nativo de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guía de compilación de modelos personalizados de Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Generador de modelos ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Próximos pasos recomendados

1. Validar los modelos predeterminados del proyecto C# principal y considerar versiones más recientes de Agent Framework después de revisar sus notas de la versión.
2. Ejecutar cada ejemplo de modelo predeterminado y todos los backends de Zava en Windows y macOS, incluidos la transmisión, las revisiones, la evaluación, la transcripción y la calidad de los resultados de las llamadas a herramientas. Registrar la variante del modelo y el hardware.
3. Validar de principio a fin la ruta de conversión y registro de Qwen3, o sustituirla por una receta actual verificada.
4. Volver a comprobar los problemas conocidos históricos en el hardware correspondiente. Completar los flujos de trabajo independientes de problemas, solicitudes de incorporación de cambios y seguridad privada antes de afirmar que se ha validado todo el repositorio.
5. Añadir un flujo de trabajo de solicitud de incorporación de cambios que no dependa de modelos, en Windows y macOS, que restaure las dependencias, compile y analice Python, ejecute las pruebas específicas de Python y JavaScript, compruebe la sintaxis de JavaScript y compile los tres proyectos C# proyectos. Añadir una prueba rápida de C# #.

## Lista de acciones para los mantenedores

- **Solicitudes de incorporación de cambios:** La instantánea anterior no encontró solicitudes de incorporación de cambios abiertas. Ahora está abierta la actualización como #31; revisar las deficiencias de validación enumeradas antes de fusionarla.
- **Problemas:** Pedir a quienes informaron de los problemas #29 y #30 que vuelvan a intentar sus respectivas instalaciones. Revisar la migración #7 antes de decidir si se cierra. No se propone cerrar ni fusionar nada sin la confirmación de un mantenedor.
- **Upstream:** La guía de modelos personalizados de Microsoft Learn enlaza a un repositorio de recetas de Olive que no está disponible. Informar de ese enlace de documentación a upstream después de confirmar el canal adecuado; no se presentó ningún problema a upstream.
- **Salud y seguridad de la comunidad:** Considerar las pautas estándar de Microsoft `SECURITY.md` y las pautas de contribución/y soporte. No se determinaron los ajustes de seguridad del repositorio. Un mantenedor debe verificar y habilitar, según corresponda, las alertas y actualizaciones de seguridad de Dependabot, el análisis de secretos con protección de inserción y CodeQL.
- **Secretos:** No se disponía de un análisis dedicado de todo el historial de secretos, por lo que no se puede llegar a ninguna conclusión sobre su rotación.
- **Entornos de ejecución y modelos:** Completar las ejecuciones con los modelos predeterminados, especialmente los casos de asignación nativa de JavaScript y selección del proveedor de C# ; las ejecuciones en macOS y NPU siguen sin verificarse. Evaluar por separado las versiones más recientes de Agent Framework.

### Borradores de informes para upstream

Estos posibles informes para upstream son solo borradores. Confirmar el repositorio correcto y reproducir el comportamiento antes de presentarlos.

**Asignación de contexto en JavaScript nativo**

> **Título:** El chat nativo predeterminado de Phi-3.5 intenta asignar una caché de contexto de gran tamaño
>
> En Windows x64, el SDK de JavaScript de Foundry Local 2.5.0 se cargó `Phi-3.5-mini-instruct-generic-cpu:2`, pero `ChatSession.processStreamingRequest()` no pudo asignar una caché de valores y claves para un contexto de 131,072 tokens. El límite de salida no permitió verificar que la ejecución se completara. Indiquen cómo limitar la asignación de contexto nativo y si es de esperar la longitud de contexto informada por el modelo.

**Selección de modelos de C# según el proveedor**

> **Título:** Se seleccionó la variante TensorRT RTX después de que fallara la configuración del proveedor CUDA
>
> En Windows x64, con el SDK de C# de Foundry Local 2.5.0, la descarga del proveedor CUDA falló mientras se registraban otros proveedores. La búsqueda predeterminada `phi-3.5-mini` seleccionó una variante TensorRT RTX, cuya carga falló porque faltaba `onnxruntime-genai-cuda.dll` . Indiquen cómo deben elegir las aplicaciones una variante utilizable tras una configuración parcial de los proveedores.

**Enlace de documentación de modelos personalizados**

> **Título:** La guía de compilación de modelos personalizados enlaza a recetas de Olive no disponibles
>
> La guía de compilación de modelos personalizados de Foundry Local enlaza a un repositorio de recetas de Olive que devolvió un error HTTP 404 al comprobarlo. Confirmen la ubicación actual de las recetas y actualicen el enlace. El taller enlaza a la documentación de Olive como alternativa temporal.

**Metadatos de duración de audio en JavaScript**

> **Título:** Aclarar los metadatos de duración que devuelve la transcripción de audio nativa
>
> En una comprobación solo de caché en Windows x64 con el SDK de JavaScript de Foundry Local 2.5.0 y `whisper-tiny`, un archivo WAV breve devolvió el texto de la transcripción sin que se observara una duración del audio. Confirmen si se esperan metadatos de duración y, en tal caso, documenten cómo obtenerlos. Reproducirlo con el SDK actual antes de presentar el informe.

**Omisiones en audio largo de Whisper**

> **Título:** Whisper medium puede omitir la mayor parte de una solicitud de audio de 30 segundos
>
> En Windows x64, con el SDK de Python 2.5.0 y `openai-whisper-medium-generic-cpu:4`, el intervalo de 30 a 60 segundos del `zava-full-project-walkthrough.wav` del taller devolvió únicamente `the` con la opción de inglés. Dos solicitudes independientes de 15 segundos para el mismo intervalo devolvieron considerablemente más fragmentos de voz. Los ejemplos de Python y JavaScript sin modificar también omitieron pasajes en sus resultados completos. Investiguen la duración de solicitud esperada y si este comportamiento es específico de la variante del modelo o del entorno de ejecución. Este es un borrador; no se presentó ningún problema a upstream.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Descargo de responsabilidad**:
Este documento ha sido traducido utilizando el servicio de traducción automática [Co-op Translator](https://github.com/Azure/co-op-translator). Aunque nos esforzamos por la precisión, tenga en cuenta que las traducciones automatizadas pueden contener errores o inexactitudes. El documento original en su idioma nativo debe considerarse la fuente autorizada. Para información crítica, se recomienda una traducción profesional humana. No somos responsables de cualquier malentendido o interpretación errónea que surja del uso de esta traducción.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->