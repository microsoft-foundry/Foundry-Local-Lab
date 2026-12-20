# Validierungsbericht: SDK- und Inhaltsaktualisierung

## Umfang und Zusammenfassung

Dieser Bericht behandelt den Foundry-Local-Workshop, die Beispiele und die Bereitstellungsressourcen der englischen Quelle. Er dokumentiert die abgeschlossenen Prüfungen und die Bereiche, die nicht validiert werden konnten. Generierte Übersetzungen sind ausgenommen.

- Die Python-, JavaScript- und C# SDK-Beispiele und englische Anleitungen wurden aktualisiert; generierte Übersetzungen wurden nicht bearbeitet.
- Unter Windows x64 wurden mehrere Python-Beispiele mit einem zwischengespeicherten kleinen Modell ausgeführt. Bei den Bewertungen mit dem Standardmodell wurden in allen drei Tracks beide Scorecards mit jeweils fünf Fällen abgeschlossen; die abschließenden Python- und JavaScript-Antworten zum Tool-Aufruf waren trotz erfolgreicher Tool-Aufrufe ungenau.
- Python-Regressionstests und JavaScript-Tests für Tool-Aufrufe mit Mock-Objekten bestanden. Alle drei C# Projekte bestanden nach Auswahl von Agent Framework 1.28.0 für das Hauptprojekt strenge Builds. Isolierte JavaScript-Läufe prüften das SDK, Tool-Aufrufe und eine begrenzte Zava-Pipeline mit einem zwischengespeicherten Modell.
- macOS, Windows ARM64/NPU, die Konvertierung benutzerdefinierter Modelle, eine vollständige Abdeckung des Standardmodells und die vollständige Zava-UI-Pipeline bleiben unüberprüft.

## Testumgebung

Die beobachteten Live-Läufe erfolgten unter Windows x64 auf einem Intel Core Ultra 9 285H mit Foundry Local CLI 0.14.0, Python 3.13.14 und dem Python-SDK 2.5.0. Python Agent Framework war `1.0.0b261106`, und das OpenAI Python SDK war 2.54.0. Das installierte Workshop-Manifest lässt einen Versionsbereich zu; dies sind die tatsächlich getesteten Versionen.

Das Python-SDK-Wheel 2.3.1, die Mindestversion des Manifests, deklariert die im Whisper-Beispiel verwendeten Audio-Imports. Diese statische Prüfung belegt nicht, dass das Beispiel mit dieser älteren Version ausgeführt werden kann.

Bei den JavaScript-Prüfungen kamen Node.js 24.24.0 und das OpenAI JavaScript SDK 4.104.0 zum Einsatz. Bei den ersten Läufen wurde Foundry Local JavaScript SDK 1.2.4 verwendet. Spätere Prüfungen ohne Downloads verwendeten SDK 2.5.0 mit ONNX Runtime 1.32.0 und ONNX Runtime GenAI 0.20.0, die separat in einem temporären Sitzungsverzeichnis wiederhergestellt wurden. C# Die Build-Prüfungen verwendeten .NET SDK 10.0.405.

Bei früheren Live-Tests mit Python Chat wurden der Modellalias und der Cache im Arbeitsspeicher überschrieben, um das zwischengespeicherte `qwen2.5-0.5b` CPU-Modell zu verwenden. In den Beispieldateien sind weiterhin die dokumentierten Aliase als Standard festgelegt. Erfolgreiche Whisper-Tests verwendeten `whisper-tiny`, nicht den Standardwert des Beispiels `whisper-medium`; spätere Versuche mit dem Standardmodell sind weiter unten aufgeführt.

Die Live-Läufe mit C# verwendeten eine sitzungsinterne Kopie des Hauptprojekts mit denselben Abhängigkeiten wie das Workshop-Projekt. Diese Kopie verwendete zwischengespeicherte `qwen2.5-0.5b` oder `whisper-tiny` CPU-Modelle, übersprang Downloads von Ausführungsanbietern und brach ab, statt ein fehlendes Modell herunterzuladen. Sie validieren weder die Standardaliase noch die unveränderte Startkonfiguration.

Auf dieser Kopie `dotnet run --no-build --project <copy> -- <command>` wurde erfolgreich ausgeführt für `chat`, `rag`, `agent`, `multi`, `toolcall` und `whisper` (mit `samples/audio/zava-customer-inquiry.wav` explizit übergeben). Der `eval` Befehl brach nach sechs Ergebnissen wegen ungültigem Judge-JSON ab. Erfolgreiche Prozessenden belegen nicht die Qualität der Antworten.

Die C# Capstone-Konsolenanwendung wurde ebenfalls in einer sitzungsinternen Kopie mit dem zwischengespeicherten kleinen Modell, deaktivierten Downloads und Wiederholungsversuchen sowie kürzeren Prompts und Tokenlimits ausgeführt. Die Pipeline wurde abgeschlossen, aber der Artikel war abgeschnitten und enthielt unzutreffende Aussagen. Die Kopie wurde ohne SourceLink-Metadaten erstellt, da sie sich außerhalb eines Git-Checkouts befand; das eigentliche Projekt hatte bereits einen strengen Build bestanden.

Bei den JavaScript-Live-Läufen kamen isolierte Kopien und eine lokale Kopie von `qwen2.5-0.5b`zum Einsatz. Für das Capstone ersetzten die Kopien den Standardalias durch dieses CPU-Modell, erforderten ein bereits zwischengespeichertes Modell, deaktivierten Downloads und Wiederholungsversuche und verkürzten Prompts und Tokenlimits. Die Web-Kopie verwendete außerdem einen temporären Loopback-Port. Die begrenzte CLI-Pipeline wurde mit SDK 2.5.0 erneut ausgeführt. Diese Läufe belegen weder das Verhalten mit dem Standardmodell noch die vollständige Feedback-Schleife oder die umfassende Antwortqualität.

## Bestandsaufnahme

Die Bestandsaufnahme umfasst nachverfolgte Dateien der englischen Quelle und nennt gezielte Tests, nicht eine umfassende Testabdeckung. Die Daten des letzten Commits beziehen sich auf diesen Branch. Generierte Übersetzungen und übersetzte Bilder sind ausgenommen.

| Pfad | Typ | Sprache/Laufzeit | Abhängigkeitsdatei | Tests | Letzter Commit |
|---|---|---|---|---|---|
| `.gitignore` | Konfiguration | Verschiedenes | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentation | Markdown/Text | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentation | Markdown/Text | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentation | Markdown/Text | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentation | Markdown/Text | — | N/A | 2026-03-06 |
| `README.md` | Dokumentation | Markdown/Text | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentation | Markdown/Text | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Nein | 2026-12-13 |
| `csharp/BasicChat.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Nein | 2026-12-13 |
| `csharp/MultiAgent.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Nein | 2026-12-13 |
| `csharp/Program.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Nein | 2026-03-11 |
| `csharp/RagPipeline.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Nein | 2026-12-13 |
| `csharp/SingleAgent.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Nein | 2026-12-13 |
| `csharp/ToolCalling.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Nein | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Beispiel | .NET | `csharp/csharp.csproj` | Gezielt | 2026-12-13 |
| `csharp/csharp.csproj` | Konfiguration | .NET | `csharp/csharp.csproj` | Nein | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Ressource | Bild | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Ressource | Bild | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Ressource | Bild | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Ressource | Bild | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Ressource | Bild | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Ressource | Bild | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Ressource | Bild | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Ressource | Bild | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Ressource | Bild | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Beispiel | Node.js | `javascript/package.json` | Gezielt | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Beispiel | Node.js | `javascript/package.json` | Nein | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Beispiel | Node.js | `javascript/package.json` | Nein | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Beispiel | Node.js | `javascript/package.json` | Gezielt | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Beispiel | Node.js | `javascript/package.json` | Gezielt | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Beispiel | Node.js | `javascript/package.json` | Nein | 2026-12-13 |
| `javascript/foundry-local.mjs` | Beispiel | Node.js | `javascript/package.json` | Nein | 2026-12-13 |
| `javascript/package.json` | Konfiguration | Node.js | `javascript/package.json` | Nein | 2026-12-13 |
| `labs/part1-getting-started.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Übung | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Übung | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Übung | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Konfiguration | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Beispiel | Python | `python/requirements.txt` | Gezielt | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Beispiel | Python | `python/requirements.txt` | Nein | 2026-12-13 |
| `python/foundry-local-rag.py` | Beispiel | Python | `python/requirements.txt` | Nein | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Beispiel | Python | `python/requirements.txt` | Gezielt | 2026-12-13 |
| `python/foundry-local-whisper.py` | Beispiel | Python | `python/requirements.txt` | Gezielt | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Beispiel | Python | `python/requirements.txt` | Nein | 2026-12-13 |
| `python/foundry-local.py` | Beispiel | Python | `python/requirements.txt` | Nein | 2026-12-13 |
| `python/requirements.txt` | Konfiguration | Python | `python/requirements.txt` | Nein | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Ressource | Audio/Dokumentation | Siehe Audio-README | Nein | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skript | Python | Siehe Audio-README | Fokussiert | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Ressource | Audio/Dokumentation | Siehe Audio-README | Nein | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Ressource | Audio/Dokumentation | Siehe Audio-README | Nein | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Ressource | Audio/Dokumentation | Siehe Audio-README | Nein | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Ressource | Audio/Dokumentation | Siehe Audio-README | Nein | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Ressource | Audio/Dokumentation | Siehe Audio-README | Nein | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Ressource | Audio/Dokumentation | Siehe Audio-README | Nein | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguration | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skript | PowerShell | — | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nein | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nein | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nein | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nein | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguration | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nein | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguration | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nein | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguration | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nein | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokussiert | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nein | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nein | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguration | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nein | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nein | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nein | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nein | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokussiert | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nein | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | Browser | — | Nein | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | Browser | — | Nein | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | Browser | — | Nein | 2026-03-11 |

Kein `.github/` Verzeichnis, Repository-CI-Workflow, Dependabot-Konfiguration, CodeQL-Workflow, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` oder `CONTRIBUTING.md` wurde im Checkout gefunden. Repository-Einstellungen und Sicherheitsfunktionen auf Organisationsebene wurden nicht überprüft.

## Zuordnung von Labs zu Code

| Teil | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-Übungen | CLI-Übungen | CLI-Übungen |
| 2–3: SDK und Chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Einzelner Agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Mehrere Agenten | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava-Abschlussprojekt | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluierung | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Benutzerdefinierte Modelle | Lab-Befehle und Inline-Beispiele | Lab-Befehle und Inline-Beispiele | Lab-Befehle und Inline-Beispiele |
| 11: Tool-Aufruf | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Web-UI | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Abschluss | Zusammenfassung | Zusammenfassung | Zusammenfassung |

Teil 12 verwendet die Dateien unter `zava-creative-writer-local/ui/`. Teil 9 verwendet `samples/audio/`. Für die Teile 1, 10 und 13 gibt es nicht in jeder Sprache eine eigene Beispieldatei. Die zugeordneten Dateien sind vorhanden; diese Prüfung bestätigt nicht, dass jedes Snippet ausgeführt wurde.

## Ergebnisse nach Teil und Track

| Teil | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-Versions-, Katalog- und Modellinformationsbefehle wurden unter Windows beobachtet. Die standardmäßige interaktive Modellausführung wurde nicht erneut überprüft. | Dieselbe CLI. | Dieselbe CLI. |
| 2–3: SDK und Chat | SDK-Manager, Modellladevorgang, dynamisch ermittelter Endpunkt und gestreamter Chat liefen mit dem zwischengespeicherten kleinen Modell. | Eine nur aus dem Cache kopierte native Chat-Beispieldatei des SDK 2.5.0 streamte eine Antwort. Der Standardalias wurde bei diesem Lauf nicht getestet, und die Antwort enthielt sachliche Fehler. | Das standardmäßige Chat-Beispiel lief nach der Einrichtung des Anbieters erfolgreich. |
| 4: RAG | Das Beispiel lief mit dem zwischengespeicherten kleinen Modell. Die Ausgabequalität wurde nicht systematisch bewertet. | Eine begrenzte Kopie des SDK 2.5.0 lief mit dem zwischengespeicherten Modell, enthielt jedoch Installationsdetails, die im abgerufenen Kontext nicht vorkamen. | Das standardmäßige RAG-Beispiel lief nach der Einrichtung des Anbieters; die Qualität der Fundierung wurde nicht systematisch bewertet. |
| 5–6: Agenten | Die Einzelagenten- und Multiagenten-Beispiele liefen mit dem zwischengespeicherten kleinen Modell. Es wurden vollständige und gestreamte Antworten des Agent Framework beobachtet; eine Sitzung mit zwei Gesprächsrunden erinnerte sich an den Namen, der in der ersten Runde angegeben worden war. | Begrenzte Kopien des SDK 2.5.0 führten Einzelagenten- und Multiagenten-Aufrufe mit dem zwischengespeicherten Modell aus; die Multiagenten-Ausgabe wurde abgeschnitten. | Die standardmäßigen Einzelagenten- und Multiagenten-Beispiele wurden nach der Einrichtung des Anbieters ausgeführt; die Ausgabequalität wurde nicht systematisch bewertet. |
| 7: Zava-Abschlussprojekt | Tests mit simulierten Agenten decken die Annahme und zwei Überarbeitungsdurchläufe ab. Die vollständige Live-API-Pipeline wurde nicht ausgeführt. | Eine begrenzte CLI-Kopie mit zwischengespeichertem Modell schloss Recherche, Produktsuche, Schreiben und Bearbeiten mit SDK 2.5.0 ab. Standardeinstellungen und Überarbeitungen wurden nicht getestet. | Eine begrenzte Konsolenkopie mit zwischengespeichertem Modell schloss die Pipeline ab. Der Artikel wurde abgeschnitten und enthielt Ungenauigkeiten; Standardeinstellungen und Überarbeitungen bleiben ungeprüft. |
| 8: Evaluierung | Das Standardmodell schloss beide Bewertungsraster mit fünf Fällen ab. Ein früherer Lauf mit einem kleinen Modell brach nach sieben Ergebnissen wegen einer ungültigen Richterausgabe ab. | Das Standardmodell schloss beide Bewertungsraster mit fünf Fällen ab. Ein früherer begrenzter Lauf mit einem kleinen Modell brach nach einem Ergebnis wegen einer ungültigen Richterausgabe ab. | Nachdem die Einrichtung des Anbieters erfolgreich war, schloss das Standardmodell beide Bewertungsraster mit fünf Fällen ab. Ein früherer Lauf mit einem zwischengespeicherten Modell brach nach sechs Ergebnissen wegen einer ungültigen Richterausgabe ab. |
| 9: Whisper | Das Standard- `whisper-medium` Beispiel lieferte für alle sechs WAV-Dateien Text mit Chunking, aber im langen Transkript fehlten Inhalte. Die Genauigkeit des vollständigen Transkripts wurde nicht bewertet. | Das Standard- `whisper-medium` Beispiel lieferte für alle sechs WAV-Dateien Text mit Chunking, aber im langen Transkript fehlten Inhalte. Die Genauigkeit des vollständigen Transkripts wurde nicht bewertet. | Eine für die CPU ausgewählte `whisper-medium` Validierungskopie transkribierte alle sechs Dateien im folgenden Vergleich. Die standardmäßige CUDA-Variante wurde geladen, aber die Transkription schlug bei der ersten Datei fehl, da Laufzeitabhängigkeiten nicht verfügbar waren. |
| 10: Benutzerdefinierte Modelle | Konvertierung, Registrierung und Inferenz von Qwen3 wurden nicht ausgeführt. | Inferenz mit benutzerdefiniertem Modell nicht ausgeführt. | Inferenz mit benutzerdefiniertem Modell nicht ausgeführt. |
| 11: Tool-Aufruf | Das zwischengespeicherte Modell forderte `get_weather`an; in der abschließenden Antwort wurde fälschlicherweise ein Fehler behauptet. | Tests mit simulierten Abläufen decken die Unterhaltung über das Tool-Ergebnis und eine direkte Antwort ab. Bei einem Lauf mit dem zwischengespeicherten Modell und SDK 2.5.0 wurde `get_weather`angefordert, aber in der abschließenden Antwort fälschlicherweise ein Fehler behauptet. | Die Validierungskopie forderte `get_weather`an, aber in der abschließenden Antwort fälschlicherweise ein Fehler behauptet. |
| 12: Web-UI | Ein standardmäßiger FastAPI-Lauf streamte in Edge gültiges NDJSON und Text des Schreibagenten, erreichte den Editor jedoch nicht innerhalb von zehn Minuten. | Ein standardmäßiger Weblauf streamte in Edge gültiges NDJSON und Text des Schreibagenten, erreichte den Editor jedoch nicht innerhalb von zehn Minuten. | Ein standardmäßiger Weblauf streamte in Edge gültiges NDJSON und erreichte eine vom Editor angeforderte Überarbeitung. Die nächste Antwort des Editors war ungültig und die UI zeigte einen Fehler an; alle Badges blieben dennoch `done`. Ein erfolgreicher Abschluss ist nicht verifiziert. |

Teil 13 und die übrigen unveränderten Workshop-Inhalte waren nicht Bestandteil dieser gezielten Aktualisierungsprüfung. Der Status „nicht ausgeführt“ ist kein bestandenes Ergebnis.

### Zusätzliche Prüfungen mit dem Standardmodell

Diese Prüfungen wurden unter Windows x64 mit aktivierten Downloads für Modelle und Ausführungsanbieter durchgeführt. Sie belegen keine Ergebnisse auf anderen Plattformen oder mit anderer Hardware.

| Bereich | Beobachtetes Ergebnis |
|---|---|
| Python-Chat und RAG | Die dokumentierten `phi-3.5-mini` Chat- und RAG-Beispiele lieferten Antworten. Die Umleitung der Chat-Ausgabe schlug anfangs mit der Windows-Konsolencodierung fehl; durch das Setzen von `PYTHONUTF8=1` konnte der Chat abgeschlossen werden. Die Qualität der RAG-Antworten wurde nicht systematisch bewertet. |
| Python-Tool-Aufruf | Das standardmäßige `qwen2.5-0.5b` Beispiel forderte das Wetter-Tool an, lieferte aber eine falsche abschließende Antwort. Eine sitzungsbezogene Kopie, bei der nur die Eingabeaufforderung geändert wurde, forderte das Bevölkerungstool an und gab 8,8 Millionen zurück. Für die umgeleitete Ausgabe war UTF-8 erforderlich. |
| Python-Tool-Aufruf / Qwen3 | In-Memory-Kopien mit `qwen3-0.6b` forderten für die jeweiligen Eingabeaufforderungen die Wetter- und Bevölkerungstools an. Beide lieferten zunächst leere abschließende Antworten. Ein späterer Wetterlauf mit dem aktualisierten Beispiel zeigte das Tool-Ergebnis an und endete mit einem ausdrücklichen Fehler wegen einer leeren Antwort. |
| Python-Toolaufrufe / Phi-4-mini | Eine speicherinterne Kopie mit `phi-4-mini` lud das Modell herunter und lud es, gab jedoch eine textuelle JSON-Funktionsanforderung als direkte Antwort statt eines strukturierten Toolaufrufs zurück. Das Tool wurde nicht ausgeführt. |
| Python-Agent und FastAPI | Die ersten Starts mit dem Standardmodell schlugen nach Transportfehlern im Modellkatalog fehl und meldeten, dass das ausgewählte Modell nicht gefunden wurde. Dies ist kein Beleg dafür, dass die Aliase nicht existieren. Bei einem späteren FastAPI-Versuch wurde das Standardmodell geladen und die gemeinsame Benutzeroberfläche in headless Edge bereitgestellt. Die Artikelanfrage lieferte HTTP 200 und 789 gültige NDJSON-Datensätze, einschließlich gestreamtem Writer-Text; die Badges für Researcher und Marketing erreichten `done`, während Writer bei `running` und Editor bei `waiting`blieb. Die Anfrage wurde innerhalb von zehn Minuten nicht abgeschlossen, daher wurde die Feedbackschleife des Evaluators nicht verifiziert. |
| Python Whisper | Der erste Standardlauf `whisper-medium` schlug nach Transportfehlern im Modellkatalog fehl. Bei einem späteren abgesicherten Wiederholungsversuch wurde das Modell heruntergeladen, Text für alle sechs WAV-Dateien zurückgegeben und der Vorgang erfolgreich beendet; die längste Datei wurde in neun Abschnitte unterteilt, doch in der Ausgabe fehlten wesentliche Passagen. Die Genauigkeit des vollständigen Transkripts wurde nicht bewertet. |
| Python-Evaluierung | Nachdem ein erster Lauf wegen Speicherdrucks abgebrochen worden war, wurden bei einem abgesicherten Lauf mit dem standardmäßigen `phi-3.5-mini` CPU-Modell beide Scorecards mit je fünf Fällen abgeschlossen. Die kombinierte Baseline-Punktzahl betrug 0.95 und die spezialisierte 0.97; der Modell-Judge bewertete alle zehn Antworten mit/5. Diese automatischen Punktzahlen belegen nicht die Qualität der Antworten. |
| JavaScript-Chat | Das standardmäßige `phi-3.5-mini` Modell wurde heruntergeladen und geladen, doch bei der nativen Generierung schlug die Zuweisung eines Key-Value-Caches für den 131,072-Token-Kontext des Modells fehl. Bei einem Wiederholungsversuch mit einem niedrigeren Ausgabelimit wurde eine Antwort ausgegeben, doch der Vorgang wurde abgebrochen, bevor sein Abschluss bestätigt werden konnte, als gleichzeitige Prüfungen den verfügbaren Speicher beinahe erschöpften. Ein weiterer abgesicherter Wiederholungsversuch wurde abgebrochen, als der freie Speicher unter den Sicherheitsgrenzwert fiel. Es ist nicht verifiziert, dass die Begrenzung das Problem behebt. |
| JavaScript-Evaluierung | Das standardmäßige `phi-3.5-mini` Modell schloss beide Scorecards mit je fünf Fällen ab. Die kombinierte Baseline-Punktzahl betrug 0.95 und die spezialisierte 0.97; der Modell-Judge bewertete alle zehn Antworten mit/5. Diese automatischen Punktzahlen belegen nicht die Qualität der Antworten. |
| JavaScript-Toolaufrufe | Das standardmäßige `qwen2.5-0.5b` Beispiel forderte das Wetter-Tool an und zeigte dessen simuliertes Ergebnis an, behauptete in der abschließenden Antwort jedoch fälschlicherweise, es sei ein Fehler aufgetreten. |
| JavaScript-Toolaufrufe / Qwen3 | Eine isolierte Kopie, in der nur der Alias zu `qwen3-0.6b` geändert wurde, forderte das Wetter-Tool an und zeigte das Ergebnis an, bevor sie mit dem neuen expliziten Fehler für eine leere Antwort beendet wurde. |
| JavaScript-Toolaufrufe / Phi-4-mini | Eine isolierte Kopie, in der nur der Alias zu `phi-4-mini` geändert wurde, wurde abgebrochen, nachdem der Modelldownload nicht innerhalb von acht Minuten abgeschlossen war. Toolaufrufe wurden nicht getestet. |
| JavaScript Whisper | Das Standardbeispiel verwendete `openai-whisper-medium-generic-cpu:4`, gab Text für alle sechs WAV-Dateien zurück und wurde erfolgreich beendet. Die längste Aufnahme wurde in neun Abschnitte unterteilt; die Ausgabe enthielt Auslassungen, und die Genauigkeit des vollständigen Transkripts wurde nicht bewertet. |
| JavaScript-Web | Das Standard-Backend schlug zunächst nach Transportfehlern im Modellkatalog fehl; bei einem Wiederholungsversuch wurde das standardmäßige CPU-Modell geladen und die gemeinsame Benutzeroberfläche in headless Edge bereitgestellt. Die Artikelanfrage lieferte HTTP 200 und 724 gültige NDJSON-Datensätze, einschließlich gestreamtem Writer-Text; die Badges für Researcher und Marketing erreichten `done`, während Writer bei `running` und Editor bei `waiting`blieb. Die Anfrage wurde innerhalb von zehn Minuten nicht abgeschlossen, daher wurde die Feedbackschleife des Evaluators nicht verifiziert. |
| C# Chat, RAG und Agents | Die anfängliche Chat-Einrichtung schlug fehl, als das SDK nach einem fehlgeschlagenen Download des CUDA-Providers ein TensorRT-RTX-Modell auswählte. Nach erfolgreicher Einrichtung des Providers wurden die unveränderten `chat`, `rag`, `agent` und `multi` Befehle mit `phi-3.5-mini-instruct-trtrtx-gpu:2`abgeschlossen. Die Ausgabequalität wurde nicht systematisch bewertet. |
| C# Web | Bei einem ersten Lauf wurde nach einem fehlgeschlagenen Download des CUDA-Providers eine TensorRT-RTX-Variante ausgewählt; das Laden des Modells schlug fehl, weil die CUDA-Bibliothek fehlte. Bei einem späteren Wiederholungsversuch wurde die Provider-Einrichtung abgeschlossen und die Benutzeroberfläche in headless Edge bereitgestellt. Die Artikelanfrage lieferte HTTP 200 und 3.016 gültige NDJSON-Datensätze. Der Editor forderte eine Überarbeitung an, woraufhin Recherche und Schreiben erneut ausgeführt wurden; die nächste Antwort des Editors war jedoch ungültig und die Benutzeroberfläche zeigte einen Fehler an, während alle vier Badges bei `done`. |
| blieben.# C-Toolaufrufe | Bei einem späteren Lauf wurde die Einrichtung des Ausführungsproviders als erfolgreich gemeldet und das Standardmodell `qwen2.5-0.5b` heruntergeladen, doch die ausgewählte OpenVINO-NPU-Variante konnte nicht geladen werden, weil eine experimentelle ONNX-Runtime-Funktion nicht verfügbar war. Der Toolaufruf und die abschließende Antwort wurden nicht erreicht. |
| C# Evaluierung | Nachdem die Einrichtung des Ausführungsproviders als erfolgreich gemeldet worden war, schloss das Standardmodell `phi-3.5-mini-instruct-trtrtx-gpu:2` beide Scorecards mit je fünf Fällen ab. Die kombinierte Baseline-Punktzahl betrug 0.93 und die spezialisierte 0.94; der Modell-Judge bewertete alle zehn Antworten mit/5. Diese automatischen Punktzahlen belegen nicht die Qualität der Antworten. |
| C# Whisper | Der Download und das `whisper-medium` Laden des Standardmodells waren nach der Provider-Einrichtung erfolgreich. Die Transkription schlug bei der ersten WAV-Datei fehl: Die Laufzeitumgebung meldete `openai-whisper-medium-cuda-gpu:3` fehlt und einen cuDNN-Flash-Attention-Graphfehler. `nvrtc64_120_0.dll` fehlend sowie einen cuDNN-Flash-Attention-Graphfehler. |
| Part-10-Builder | `onnxruntime-genai` 0.20.0 wurde installiert, aber die Builder-Hilfe schlug fehl, weil `onnx_ir` fehlte. Beim Installieren der Builder-Voraussetzungen aus der konfigurierten Paketquelle traten TLS-Zeitüberschreitungen und eine Abweichung bei der Paketintegrität auf. Ein weiterer Wiederholungsversuch scheiterte erneut an der Integritätsprüfung; diese wurde nicht umgangen. Die Hugging-Face-Modellkonfiguration war erreichbar, aber Konvertierung, Cache-Registrierung und Inferenz wurden nicht ausgeführt. |

### Nachprüfung zu langen Audiodateien – Teil 9

Bei den ursprünglichen Standardläufen mit Python und JavaScript fehlten in beiden wesentliche Passagen aus `zava-full-project-walkthrough.wav` , obwohl jeweils der letzte Satz ausgegeben wurde. Bei einer separaten, begrenzten Prüfung mit Python SDK 2.5.0 wurden für das 30–60-Sekunden-Segment der Aufnahme dieselbe `openai-whisper-medium-generic-cpu:4` Modellvariante und die englische Option verwendet. Es wurde nur `the`zurückgegeben. Die Aufteilung desselben Intervalls in zwei 15-Sekunden-Anfragen lieferte deutlich mehr Formulierungen aus dem Referenztext des Generators. Dieses einzelne Segment erlaubt keine verlässliche Bestimmung einer geeigneten Abschnittslänge.

Vor einem späteren A/B-Lauf definierte der Vergleich **geordnete Wortabdeckung** als Länge der längsten gemeinsamen Teilsequenz kleingeschriebener ASCII-alphanumerischer Wort-Token, geteilt durch die Anzahl der Referenz-Token in `samples/audio/generate_samples.py`. Groß- und Kleinschreibung sowie Satzzeichen werden dabei ignoriert, gesprochene Zahlen oder Produktnamen jedoch nicht normalisiert; gemessen wird die Wortüberschneidung, nicht die Bedeutung oder sachliche Richtigkeit. Eine Umstellung auf 15 Sekunden musste den ungewichteten Mittelwert über die sechs Dateien in jedem abgeschlossenen Track um mindestens 0.05 verbessern, ohne dass ein Datei-Ergebnis um mehr als 0.02 sank. Dies sind praktische Prüfungen, keine statistischen Garantien.

Sitzungslokale Kopien der Python-, JavaScript- und C# Beispiele verarbeiteten die sechs eingecheckten WAV-Dateien unter Windows x64 mit SDK 2.5.0, Englisch und `openai-whisper-medium-generic-cpu:4`, einmal mit 30-Sekunden-Abschnitten und einmal mit 15-Sekunden-Abschnitten. Die Kopien verwendeten einen sitzungslokalen Modellcache; C# wählte explizit die CPU-Variante aus und übersprang Provider-Downloads. Der 15-Sekunden-Batch erreichte die letzte Datei, bevor die Fünf-Minuten-Schutzgrenze ihn stoppte; diese Datei wurde in einer neuen Sitzung separat mit demselben Modell und derselben Abschnittslänge abgeschlossen. Die gerundeten Abdeckungswerte waren in allen drei Tracks identisch:

| Aufnahme | 30 Sekunden | 15 Sekunden |
|---|---:|---:|
| Kundenanfrage | 1.000 | 1.000 |
| Vollständige Projektbesprechung | 0.717 | 0.752 |
| Produktbewertung | 0.926 | 0.543 |
| Projektplanung | 0.876 | 0.570 |
| Supportanruf | 0.988 | 0.988 |
| Workshop-Einrichtung | 0.940 | 0.933 |
| **Ungewichteter Mittelwert** | **0.908** | **0.798** |

Die kürzeren Abschnitte verbesserten den Wert der langen Datei, verringerten ihn jedoch bei zwei anderen deutlich. Damit wurde die vorab festgelegte Prüfung nicht bestanden, und die Beispiele behalten 30-Sekunden-Abschnitte bei. Dies sind einzelne Läufe pro Einstellung auf einer CPU-Variante; der letzte C# Dateilauf wurde separat ausgeführt. Die Ergebnisse belegen weder allgemeine Parität noch Genauigkeit oder die Ursache der Auslassungen. Vergleichen Sie vollständige Transkripte mit den jeweiligen Aufnahmen.

### Wiederholungsvergleich aus Teil 8

In jedem Track wurde auf demselben Windows-x64-Rechner nacheinander eine zusätzliche Evaluierung mit dem unveränderten Standardmodell ausgeführt; Datensatz, Prompt-Varianten, SDK-Versionen und Modellvarianten entsprachen den oben abgeschlossenen Läufen. Python und JavaScript verwendeten `Phi-3.5-mini-instruct-generic-cpu:2`; C# verwendete `phi-3.5-mini-instruct-trtrtx-gpu:2`. Alle drei Wiederholungen wurden abgeschlossen.

Vor den Wiederholungen legte diese Prüfung praktische Toleranzen für die angezeigten, gerundeten Werte fest: eine absolute Abweichung von höchstens 0.05 bei kombinierten Punktzahlen, 0.10 bei jedem Regelwert und einem Punkt bei jedem Judge-Wert auf einer Skala von 1 bis 5. Der Grenzwert für die kombinierte Punktzahl ist eine Prüfung mit einer Toleranz von fünf Prozentpunkten; der Grenzwert für Regeln berücksichtigt kleine Änderungen bei der diskreten Keyword-Abdeckung, und der Judge-Grenzwert lässt einen ordinalen Schritt zu. Dies sind Vergleichsentscheidungen, keine statistisch belegten Grenzen oder Qualitätsgarantien.

| Track | Kombinierte Baseline: erster Lauf → Wiederholung | Kombinierte spezialisierte Punktzahl: erster Lauf → Wiederholung | Vergleich pro Fall |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Alle zehn Regelwerte, Judge-Werte, Keyword-Anteile und Längen-/Prüfungen auf verbotene Begriffe blieben unverändert. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Alle zehn Regelwerte, Judge-Werte, Keyword-Anteile und Längen-/Prüfungen auf verbotene Begriffe blieben unverändert. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sieben von zehn Regelwerten änderten sich; drei überschritten die Toleranz von 0.10 pro Fall. Alle zehn Judge-Werte blieben bei/5, und die Längenprüfungen blieben unverändert. Eine Prüfung auf verbotene Begriffe änderte sich von nicht bestanden zu bestanden. |

Für C#änderten sich die Regelwerte in folgenden Fällen: Baseline-Fälle 2: 0.87 → 1.00, 3: 0.93 → 0.87 und 4: 0.87 → 1.00; spezialisierte Fälle 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 und 4: 0.67 → 0.93. Die Änderung bei der Prüfung auf verbotene Begriffe trat in spezialisiertem Fall 4 auf. Alle Änderungen der kombinierten Punktzahlen lagen innerhalb der Toleranz von 0.05; die Fall-# Variation bei C überschritt trotz des aggregierten Ergebnisses die Toleranz für Regelwerte. Die Beispiele legen keinen allgemeinen Grenzwert für das Bestehen einzelner Fälle fest.

Dies sind Beobachtungen aus zwei Läufen pro Track, kein Beleg für allgemeine Reproduzierbarkeit oder sachliche Richtigkeit. Identische angezeigte Punktzahlen belegen keine identischen Modellantworten.

## Prüfungen und Einschränkungen

| Prüfung | Ergebnis |
|---|---|
| `python -m unittest discover -s python/tests -v` | Fünfzehn gezielte Python-Tests wurden bestanden, darunter Tests zur Ausgabe von Tool-Ergebnissen und zur Behandlung leerer Antworten, zur Fehlerbehandlung des Audio-Generators, zum Parsen des Judges, zur Abschnittsbildung bei langen WAV-Dateien, zur Bereinigung des Writer-Streams und zur Rahmung von Überarbeitungen durch den Orchestrator. |
| Regressionstests für den Capstone-Editor | Zwei Python-Tests, zwei JavaScript-Tests und ein C# -Harness decken akzeptierte, überarbeitete und fehlerhafte Editor-Entscheidungen ab. Die Python- und JavaScript-Tests prüfen außerdem Fehlerereignisse beim ersten Durchlauf und bei Überarbeitungen. Beide C# Capstone-Projekte wurden mit Warnungen als Fehlern erstellt. |
| Regressionstests zur WAV-Abschnittsbildung | Neun konfigurierte trackübergreifende Tests wurden bestanden, darunter Prüfungen der sechs eingecheckten WAV-Header, kanonischer und aufgefüllter Abschnitte, der bytegenauen PCM-Erhaltung und der Zurückweisung fehlerhafter Eingaben in JavaScript und C#. Der reine JavaScript-Lauf bestand vier Tests und übersprang fünf trackübergreifende Fälle, da keine entsprechenden Harnesses konfiguriert waren. |
| Python-Kompilierung | Alle 20 erfassten Python-Dateien des englischen Quellcodes wurden mit isolierten, kurzen Ausgabepfaden kompiliert. |
| Python-Web-Smoke-Test | Mit simulierten Agents gab ein FastAPI-Testclient die passenden Dateien der gemeinsamen Benutzeroberfläche und 30 gültige NDJSON-Datensätze für eine Artikelanfrage mit zwei Überarbeitungen zurück. Dabei wurden weder ein Live-Modell noch ein Browser getestet. |
| `node --test` bei den Tests zu Toolaufrufen und Evaluierung | Fünf Tests wurden mit einer isolierten SDK-2.5.0-Installation bestanden, darunter der hinzugefügte Regressionstest für leere Antworten; die API-Antworten waren simuliert. |
| JavaScript-Abhängigkeitsprüfungen | Testinstallationen beider JavaScript-Manifeste lösten SDK 2.5.0 und die deklarierten Abhängigkeitsanforderungen auf. Abfrageprüfungen für beide aufgelösten Abhängigkeitsbäume ergaben keine Funde; die Vollständigkeit der Quelle für Sicherheitshinweise ist unbekannt. Es wurden keine Lockfiles im Repository erzeugt. |
| `node --check` | Alle 18 JavaScript-Dateien bestanden die Syntaxprüfungen. Nachdem die passende native Nutzlast in der Testumgebung wiederhergestellt worden war, starteten eine isolierte SDK-Prüfung und ausgewählte Läufe mit zwischengespeicherten Modellen erfolgreich. |
| JavaScript-Web-Smoke-Test | Eine isolierte Kopie startete mit `node --no-warnings server.mjs` und einem zwischengespeicherten Modell. Eine begrenzte `POST /api/article` Anfrage lieferte 200 mit Pipeline- und partiellen Writer-Ereignissen. Nach der Pfadkorrektur lieferten `GET /` und `GET /app.js` jeweils 200 und stimmten mit den Dateien der gemeinsamen Benutzeroberfläche überein; der POST wurde nicht wiederholt. |
| `dotnet build -warnaserror` | Beide Capstone-Projekte wurden nach einer Aktualisierung der Build-Abhängigkeiten wiederhergestellt und erstellt. Das Hauptprojekt wurde mit Agent Framework 1.28.0 und OpenAI 2.15.0 wiederhergestellt und erstellt. Version 1.29.0 war als neueste stabile Version ausgewählt worden, war jedoch über die konfigurierte Quelle nicht verfügbar (`NU1102`); das Laufzeitverhalten wurde nicht verifiziert. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Der Befehl meldete anhand der aktuellen Quellen keine anfälligen Pakete. Damit ist nicht belegt, dass die Quellen eine vollständige Advisory-Datenbank enthalten. |
| Kompatibilitätsbuild des Hauptprojekts | Eine sitzungslokale Kopie wurde mit dem Katalog aus Teil 2, der Konversation aus Teil 5 und den Schlagzeilen-Snippets aus Teil 6 unter Verwendung von Agent Framework 1.28.0 erstellt. Ein separates Test-Harness bestand 12 Judge-Parser-Testfälle mit dieser Kopie. |
| C# Prüfung ohne RID | Unter Windows x64 wurde eine sitzungslokale Projektkopie ohne die `RuntimeIdentifier` -Eigenschaft mit Warnungen als Fehlern erstellt. Anschließend wurde damit ein Chat mit einem zwischengespeicherten Modell und SDK 2.5.0 ausgeführt; ARM64 und macOS bleiben ungeprüft. |
| Ruff | Die Python-Beispiele, Tests, der Audiogenerator und die Capstone-API bestanden `ruff check` nach Behebung von neun Findings. |
| Dokumentation | Bei einer Prüfung lokaler Markdown- und HTML-Links, Bildreferenzen und lokaler Anker gab es unter 136 Referenzen keine Fehler. Nach der Korrektur des Plattformlinks antworteten 58 öffentliche URLs und die zugehörigen Anker erfolgreich. Neun lokale Beispiele, drei XML-Namespace-Bezeichner und eine Paketdienst-URL wurden ausgeschlossen. Die Prüfung deckt nicht alle Markdown-Linkformate ab und führt nicht jedes Snippet aus. |
| Bild- und Audioressourcen | Alle 18 nachverfolgten Bilder ließen sich als SVG parsen oder bestanden die PNG-CRC- und Bilddatenstromprüfungen. Alle sechs nachverfolgten WAV-Dateien hatten lesbare Header. Ein temporärer Windows-Lauf erzeugte mit pyttsx3 2.99 sechs WAV-Dateien; das aktualisierte Skript erzeugte und prüfte separat eine kurze WAV-Datei und übersprang sie beim zweiten Lauf korrekt. |
| Mermaid CLI | Eine temporäre Installation des Root-Manifests mit deaktivierten Skripten renderte mithilfe eines bereits lokal vorhandenen Edge-Browsers ein kleines Testdiagramm als SVG. Das Repository enthält keine nachverfolgten `.mmd` Quelldateien. |
| Generierte Ressourcen | Bei den Aktualisierungs-Commits wurden keine übersetzten Dateien, Modellressourcen oder generierten Audiodateien aufgenommen. |
| NPU-Validierungsskript | `tests/validate-npu-workaround.tests.ps1` bestand mit simulierten Erfolgs- und Fehlerfällen in Windows PowerShell und PowerShell 7. Unter Windows x64 brach die tatsächliche Vorabprüfung bei `NU1102` ab, bevor Beispiele ausgeführt wurden; eine NPU-Ausführung wurde nicht nachgewiesen. |

Die erste ungechunkte Python-Whisper-Anfrage schnitt eine 34,9 Sekunden lange Aufnahme ab. Mit Chunking erreichte eine 251,8 Sekunden lange Aufnahme ihren letzten Satz. Alle drei Tracks lieferten für alle sechs enthaltenen Aufnahmen Text, und zwar mit Validierungskopien, die ausschließlich den Cache verwendeten. Dies ist ein Hinweis auf eine bessere Abdeckung, aber kein vollständiger Test der Transkriptionsqualität oder der sprachübergreifenden Parität. JavaScript und C `whisper-tiny` finden nun die RIFF-Format- und Daten-Chunks; Python verwendet den Standard# Parser. `wave` Für die Prüfungen mit den sechs Dateien lauteten die Befehle

und `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` . Die Kopien verwendeten das enthaltene WAV-Verzeichnis und das zwischengespeicherte CPU-Modell und verweigerten Modelldownloads; die Standard `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`Konfiguration wurde nicht getestet. Die vollständige JavaScript-Testsuche wurde durch fehlende Abhängigkeiten des Checkouts in zwei anderen Tests blockiert; die gezielten WAV- und Editor-Tests bestanden. `whisper-medium` Die Evaluierungsbeispiele akzeptieren nun eine einfache JSON-Bewertung oder eine eindeutig als solche erkennbare Bewertung in Nicht-JSON-Text und melden, wenn eine Begründung fehlt. Andere ungültige Judge-Antworten brechen den Lauf ab, statt eine Standardbewertung zu erzeugen. Die überprüften Labs nutzen die bestehende Workshop-Struktur und ergänzen gezielte Erläuterungen und Vorbehalte. Die vollständige Checkliste für anfängerfreundliches Schreiben – einschließlich schrittweise aufgebauter Codebeispiele und Abschnittseinführungen – wird jedoch nicht durchgehend erfüllt. Vor der Behauptung vollständiger Stileinhaltung ist eine zusätzliche didaktische Prüfung erforderlich.

Status von Issues und Pull Requests

## Die schreibgeschützte Abfrage vom 2026-12-13 ergab drei offene Issues, keine offenen Pull Requests und keine in den vorangegangenen 90 Tagen geschlossenen Issues. Keines der drei offenen Issues hatte Labels oder Zugewiesene;

7 war seit mehr als 60 Tagen ohne Aktivität. Die folgenden Empfehlungen sind keine GitHub-Aktionen. #Issue

| Teil | Sprache / Kategorie | Schweregrad | Status | Duplikat | Upstream / Empfohlene Maßnahme | Python SDK |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK | API-Änderung/Hoch | Bestätigt anhand von | : Die gemeldete 0.x-Abhängigkeit und die Importe sind weiterhin vorhanden. Der Aktualisierungs-Branch migriert die Beispiele. `origin/main`Migration überprüfen, bevor über das Schließen entschieden wird. | — | Installation |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Windows ARM64 / Hardware | Installer / Hoch | Der ursprüngliche Installationsfehler ließ sich auf ARM64 nicht reproduzieren. Die gemeldete Release-Datei gab bei einer HEAD-Anfrage HTTP 200 zurück. | Verwandt mit | 30; die zugrunde liegende Gleichwertigkeit ist nicht bestätigt. #Vor einer Entscheidung um ein aktuelles ARM64-Installationsergebnis bitten. | Installation |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Windows x64 / Installer | Hoch | Der ursprüngliche Screenshot zeigt einen 404-Fehler. Die gemeldete Release-Datei gab bei einer HEAD-Anfrage HTTP 200 zurück; eine neue Installation wurde nicht versucht. | Verwandt mit | 29; andere Architektur. #Vor einer Entscheidung um ein aktuelles x64-Installationsergebnis bitten. | PR |

| Titel | Typ | CI | Konflikte | Risiko | Empfohlene Maßnahme | Keine offenen Pull Requests gefunden |
|---|---|---|---|---|---|---|
| — | Keine Maßnahme. | — | — | — | — | Es wurden keine Labels, Kommentare, Schließungen oder Merges vorgenommen. Die oben aufgeführten Issue-Status sind eine Momentaufnahme und keine vollständige Reproduktion. |

Befunde zu Inhalt und Validierung

## ID

| Bereich | Befund | Kategorie | Schweregrad | Entscheidung | Nachweis / Verknüpftes Issue | C1 |
|---|---|---|---|---|---|---|
| Teil 8 | alle Tracks / Die Judge-Ausgabe konnte Python zum Absturz bringen oder stillschweigend eine Standardbewertung erzeugen. | Defektes Beispiel | Mittel | Parsing korrigiert und gezielte Python- und JavaScript-Tests hinzugefügt. Läufe mit dem Standardmodell und eine Wiederholung schlossen alle Scorecards in allen drei Tracks ab; frühere Läufe mit kleinen Modellen brachen wegen ungültiger Judge-Ausgaben ab. C | zeigte bei der Wiederholung Abweichungen auf Fallebene; eine umfassendere Reproduzierbarkeit ist weiterhin ungeprüft.# C2 | — |
| Teil 10 | Das verlinkte Olive-Rezept-Repository gab HTTP 404 zurück. | Defekter Link | Niedrig | Link durch erreichbare Olive-Dokumentation ersetzt; der aktuelle Microsoft-Learn-Leitfaden verweist weiterhin auf das nicht verfügbare Repository. Ein Upstream-Bericht wäre möglich, wurde aber nicht eingereicht. | C3 | — |
| NPU-Validierungsskript | Das Skript verwendete einen fest codierten lokalen Checkout-Pfad und bestätigte historische Geräte-, Versions- und Ausführungsergebnisse. | Skript | Mittel | Pfade und Berichterstattung korrigiert, eine Build-Vorabprüfung ergänzt und Protokollindikatoren als nicht schlüssig gekennzeichnet. Der tatsächliche NPU-Lauf ist weiterhin blockiert. | C4 | — |
| C | Hauptprojekt# / Agent Framework 1.29.0 war über die konfigurierte Paketquelle nicht verfügbar. | Verfügbarkeit der Abhängigkeit | Hoch | Stabile Version 1.28.0 ausgewählt; das tatsächliche Projekt wurde wiederhergestellt und erstellt, und eine Kopie mit zwischengespeichertem Modell führte die vollständigen und Streaming-Aufrufe von Agent Framework aus. Spätere Versionen und Läufe mit dem Standardmodell sind weiterhin ungeprüft. | C5 | — |
| JavaScript | alle Beispiele und Capstone / SDK-Installationen mit deaktivierten Skripten enthielten nicht ihre vollständigen nativen Laufzeitkomponenten. | Umgebung | SDK-Installation / Hoch | Passende native Laufzeitkomponenten separat in einer temporären Umgebung wiederhergestellt; der Start mit SDK 2.5.0 und ausgewählte Läufe mit zwischengespeicherten Modellen waren erfolgreich. Die Standardinstallation und die übrigen Beispiele sind weiterhin ungeprüft. | C6 | — |
| Installation | Windows / Für ARM64 und x64 wurden 404-Fehler bei Installationsdateien gemeldet. | Modell | Laufzeitinstallation / Hoch | Beide historischen Asset-URLs gaben bei HEAD-Anfragen HTTP 200 zurück; die Paketinstallation und die ARM64-Ausführung wurden nicht erneut getestet. | C7 | #29, #30 |
| Teil 12 | JavaScript / Der Webserver löste den gemeinsamen UI-Pfad relativ zu | statt zum Capstone-Stammverzeichnis auf, sodass statische Anfragen 404 zurückgaben. `src` Defekte App | Mittel | Relativen UI-Pfad korrigiert; ein isolierter Server lieferte die passenden HTML- und JavaScript-Dateien zurück. | C8 | — |
| Teil 9 | Audiogenerator / Das Skript meldete einen erfolgreichen Abschluss, auch wenn eine WAV-Datei fehlte oder leer war. | Defektes Skript | Mittel | Bei fehlender oder leerer Ausgabe wird nun ein Fehler ausgelöst, die Engine bei einem Fehler angehalten und gezielte Tests hinzugefügt. | C9 | — |
| Teil 9 | JavaScript / Eine kurze Transkription lieferte lesbaren Text, meldete mit SDK 1.2.4 und 2.5.0 jedoch keine Audiodauer. | SDK | API-Verhalten / Niedrig | Dauermetadaten mit dem aktuellen SDK-Vertrag vergleichen, bevor ein Upstream-Bericht erwogen wird. | C10 | — |
| Teile 7 und 12 | Python / Benachrichtigungen zu Überarbeitungen waren Tupel, und abschließenden Evaluierungsarrays fehlten Zeilenabschlüsse, wodurch das NDJSON-Framing beschädigt wurde; außerdem fehlten die Abschlussereignisse der letzten Überarbeitung. | Defekte App | Mittel | Framing und abschließende Statusereignisse korrigiert; gezielte Tests decken Akzeptanz, zwei Überarbeitungen und die simulierte HTTP-Antwort ab. Ein Live-Lauf streamte gültiges NDJSON, erreichte den Editor jedoch nicht innerhalb von zehn Minuten. | C11 | — |
| Teile 7 und 12 | alle Tracks / Ungültige Editor-Ausgaben wurden als Akzeptanz behandelt, wodurch ein nicht überprüfter Artikel als genehmigt erscheinen konnte. | Defekte App | Hoch | Ungültige oder nicht erkannte Entscheidungen in Python, JavaScript und beiden C | Anwendungen werden nun zurückgewiesen; die Web-Backends geben einen Fehler aus. Gezielte Offline-Tests decken jeden Track ab.# C12 | — |
| Teil 9 | JavaScript und C / Die Chunker gingen von einem 44 Byte langen WAV-Header aus, aber bei allen sechs enthaltenen Aufnahmen beginnen die Audiodaten bei Byte 46.# | Defektes Beispiel | Mittel | RIFF-Chunks werden geparst und PCM-Frames beibehalten; trackübergreifende Tests vergleichen die Chunk-Daten Byte für Byte, und Validierungskopien mit zwischengespeicherten Modellen transkribierten alle sechs Dateien. | C13 | — |
| Nativer JavaScript-Chat | Standardmäßige | Generierung konnte unter Windows x64 keinen Kontext-Cache zuweisen. `phi-3.5-mini` SDK | Modellverhalten / Hoch | Hinweise zur Fehlerbehebung hinzugefügt; durch eine niedrigere Ausgabelimitierung wurde kein sicherer, abgeschlossener Standardlauf nachgewiesen. Vor einem Upstream-Bericht sollten die Kontextzuweisung reproduziert und untersucht werden. | C14 | — |
| C | Ausführungsanbieter# / Die Auswahl von Anbieter und Modell führte zu Inferenzfehlern. | SDK | Anbieterauswahl / Hoch | Der Standard-Chat und der Webstart schlugen zunächst fehl, nachdem die Einrichtung des CUDA-Anbieters scheiterte und ein TensorRT-RTX-Modell ausgewählt wurde; ein späterer Evaluierungslauf war nach der Einrichtung des Anbieters erfolgreich. Die OpenVINO-NPU-Variante mit Tool-Aufruf scheiterte an einer nicht verfügbaren experimentellen Laufzeitfunktion. Die standardmäßige CUDA-Whisper-Ausführung scheiterte während der Inferenz mit fehlendem NVRTC und einem cuDNN-Fehler. Ein isolierter Download der CPU-Variante schlug in allen acht möglichen Regionen fehl, daher wurde kein Fallback hinzugefügt. | C15 | — |
| Teil 11 | alle Tracks / Das Lab wies Lernende an, die Antwort mit den Tool-Ergebnissen zu vergleichen, aber die Beispiele zeigten die zurückgegebenen Ergebnisse nicht an. | Beispielausgabe | Mittel | Vor der endgültigen Antwort jedes simulierte Tool-Ergebnis in allen drei Tracks ausgeben. Python- und JavaScript-Ausgaberegressionstests bestanden, der standardmäßige Python-Lauf zeigte das Ergebnis an und C | bestand einen strengen Build; die Live-Ausgabe von C# ist weiterhin ungeprüft.# C16 | — |
| Teil 11 | alle Tracks / Ein Modell kann nach einem Tool-Aufruf einen leeren Antworttext zurückgeben, während die Beispiele Erfolg des Prozesses meldeten oder keine brauchbare Antwort anzeigten. | Fehlerbehandlung im Beispiel | Mittel | Leere direkte Antworten oder leere Antworten nach Tool-Aufrufen nun als Fehler melden. Gezielte Python- und JavaScript-Tests decken beide Pfade ab, und Live-Prüfungen mit Qwen3 lösten den Fehler nach dem Tool-Aufruf in beiden Tracks aus. C | bestand einen strengen Build, aber sein Live-Antwortpfad ist weiterhin ungeprüft.# C17 | — |
| Teil 12 | Gemeinsame UI / Nach einem Editorfehler während einer C | Überarbeitung zeigte die UI den Fehler an, aber alle vier Agenten-Badges zeigten weiterhin# Statusmeldung `done`. | Mittel | Forscher-Start-Ereignisse bei Überarbeitungen in allen Tracks sowie Editor-Start-Ereignisse in den C | und JavaScript-Überarbeitungsabläufen hinzugefügt. Ein deterministischer JavaScript-Datenstrom mit Überarbeitung und anschließendem Fehler zeigte den Fehler in Edge an und ließ das Editor-Badge auf# statt auf `running`. Die Fehlerzustandsbehandlung der gemeinsamen UI und eine erfolgreiche Browser-Regression stehen noch aus. `error`C18 | — |
| Teil 9 | Lange Audiodateien / Die standardmäßigen Python- und JavaScript-Transkripte ließen wesentliche Passagen aus, obwohl sie den letzten Satz erreichten. | Modell | SDK-Verhalten / Hoch | Ein CPU-Vergleich mit sechs Dateien und drei Tracks ergab, dass 15-Sekunden-Chunks die Bewertung einer langen Datei verbesserten, zwei weitere jedoch deutlich verschlechterten. 30-Sekunden-Chunks wurden beibehalten und Hinweise für Lernende ergänzt; Ursache, zuverlässige Chunking-Strategie und umfassendere Parität sind weiterhin ungeprüft. | Die historischen bekannten Probleme 1–3 und 5 verweisen auf Upstream-Berichte, die als abgeschlossen geschlossen wurden; diese Schließungen belegen nicht, dass das aktuelle SDK auf Snapdragon-Hardware validiert wurde. Das aktuelle SDK-2.5.0-Paket enthält | — |

und `net8.0`, `net9.0` Assemblies. Das JavaScript-Whisper-Problem ist weiterhin ungeprüft und es gibt keinen bestätigten passenden Issue-Link. `netstandard2.0` Sicherheitsprüfung

## Bei einer privaten, gezielten Prüfung wurden die Aktualisierung und die relevanten Grenzen des Repositorys untersucht. Dabei wurde kein für die Aktualisierung spezifisches, ausnutzbares Problem festgestellt. Ein Regex-Scan der Commit-Patches des Branches ergab keine Treffer für die geprüften Muster privater Schlüssel, Tokens und Verbindungszeichenfolgen; Binärinhalte und nicht erkannte Geheimnisformate wurden nicht berücksichtigt. Bei einer früheren Prüfung der Historie wurden 1.654 Text-Blobs erfasst, aber 611 Binär-Blobs und zwei Blobs mit mehr als 2 MiB ausgelassen. Keine der beiden Prüfungen ersetzt einen dedizierten Scan des vollständigen Verlaufs nach Geheimnissen.

GitHub-Advisory-Database-Abfragen deckten 359 unterschiedliche Versionen aus der lokalen Python-Validierungsumgebung sowie den zwischengespeicherten npm- und NuGet-Abhängigkeitsgraphen ab. Die Ergebnisse werden für die private Prüfung durch Maintainer aufbewahrt. Es handelt sich um Momentaufnahmen aufgelöster Versionen, nicht um eine Prüfung jeder laut Manifest zulässigen Version oder sämtlicher plattformspezifischer Abhängigkeiten. Die Sicherheitseinstellungen des Repositorys konnten nicht ermittelt werden.

Referenzen

## Foundry Local SDK-Referenz

- [Migrationsleitfaden für das Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Migrationsleitfaden für das Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Native Audio-Leitfaden für Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Leitfaden zur Kompilierung benutzerdefinierter Modelle für Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI Model Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Empfohlene nächste Schritte

1. Validieren Sie die Standardmodelle des Haupt-C# Projekts und prüfen Sie nach Sichtung der Versionshinweise neuere Agent Framework-Versionen.
2. Führen Sie jedes Beispiel mit Standardmodellen und alle Zava-Backends unter Windows und macOS aus, einschließlich Streaming, Überarbeitungen, Auswertung, Transkription und Qualität der Tool-Aufrufergebnisse. Dokumentieren Sie die Modellvariante und die Hardware.
3. Validieren Sie den Qwen3-Konvertierungs- und Registrierungsprozess durchgängig oder ersetzen Sie ihn durch ein verifiziertes aktuelles Verfahren.
4. Überprüfen Sie historische bekannte Probleme erneut auf der jeweils relevanten Hardware. Schließen Sie die separaten Arbeitsstränge zu Issues, Pull Requests und privaten Sicherheitsbelangen ab, bevor Sie eine repositoryweite Validierung geltend machen.
5. Fügen Sie einen modellfreien Pull-Request-Workflow unter Windows und macOS hinzu, der Abhängigkeiten wiederherstellt, Python kompiliert und lintet, die gezielten Python- und JavaScript-Tests ausführt, die JavaScript-Syntax prüft und alle drei C# -Projekte erstellt. Ergänzen Sie einen C# Smoke-Test.

## Aktionsliste für Maintainer

- **Pull Requests:** Der vorherige Snapshot enthielt keine offenen Pull Requests. Die Aktualisierung ist jetzt als #31 geöffnet; prüfen Sie vor dem Merge die dort aufgeführten Validierungslücken.
- **Issues:** Bitten Sie die Meldenden von #29 und #30, ihre jeweiligen Installationen erneut zu versuchen. Prüfen Sie die #7-Migration, bevor Sie über deren Schließung entscheiden. Ohne Bestätigung durch einen Maintainer wird weder eine Schließung noch ein Merge vorgeschlagen.
- **Upstream:** Der Leitfaden für benutzerdefinierte Modelle in Microsoft Learn verweist auf ein nicht verfügbares Repository mit Olive-Rezepten. Melden Sie diesen Dokumentationslink nach Bestätigung des passenden Kanals upstream; es wurde kein Upstream-Issue eingereicht.
- **Community-Gesundheit und Sicherheit:** Ziehen Sie die üblichen Microsoft `SECURITY.md` - und Beitrags/richtlinien in Betracht. Die Sicherheitseinstellungen des Repositorys wurden nicht ermittelt. Ein Maintainer sollte Dependabot-Warnungen und Sicherheitsupdates, Secret Scanning mit Push Protection sowie CodeQL überprüfen und gegebenenfalls aktivieren.
- **Secrets:** Ein dedizierter Secret-Scan des vollständigen Verlaufs war nicht verfügbar; daher lässt sich keine Aussage zur Rotation treffen.
- **Laufzeitumgebungen und Modelle:** Schließen Sie die Ausführungen mit Standardmodellen ab, insbesondere die native JavaScript-Speicherzuweisung und die Fälle zur Providerauswahl für C# #; macOS- und NPU-Ausführungen sind weiterhin nicht verifiziert. Bewerten Sie neuere Agent Framework-Versionen separat.

### Entwürfe für Upstream-Meldungen

Diese möglichen Upstream-Meldungen sind lediglich Entwürfe. Bestätigen Sie vor dem Einreichen das richtige Repository und reproduzieren Sie das Verhalten.

**Kontextzuweisung in nativem JavaScript**

> **Titel:** Native Phi-3.5-Chats versuchen standardmäßig eine große Kontext-Cache-Zuweisung
>
> Unter Windows x64 lud das Foundry Local JavaScript SDK 2.5.0 `Phi-3.5-mini-instruct-generic-cpu:2`; konnte jedoch `ChatSession.processStreamingRequest()` den Key-Value-Cache für einen Kontext mit 131.072 Tokens nicht zuweisen. Mit einer Ausgabebegrenzung ließ sich kein erfolgreich abgeschlossener Lauf bestätigen. Bitte erläutern Sie, wie sich die native Kontextzuweisung begrenzen lässt und ob die gemeldete Kontextlänge des Modells erwartet wird.

**C# -bewusste Modellauswahl des Providers**

> **Titel:** TensorRT-RTX-Variante nach fehlgeschlagener CUDA-Providereinrichtung ausgewählt
>
> Unter Windows x64 schlug mit dem Foundry Local C# SDK 2.5.0 der Download des CUDA-Providers fehl, während andere Provider registriert wurden. Die Standardsuche `phi-3.5-mini` wählte eine TensorRT-RTX-Variante aus, deren Laden anschließend fehlschlug, weil `onnxruntime-genai-cuda.dll` fehlte. Bitte erläutern Sie, wie Anwendungen nach einer teilweise erfolgreichen Providereinrichtung eine verwendbare Variante auswählen sollten.

**Dokumentationslink zu benutzerdefinierten Modellen**

> **Titel:** Leitfaden zur Kompilierung benutzerdefinierter Modelle verweist auf nicht verfügbare Olive-Rezepte
>
> Der Leitfaden zur Kompilierung benutzerdefinierter Modelle für Foundry Local verweist auf ein Repository mit Olive-Rezepten, das bei der Überprüfung HTTP 404 zurückgab. Bitte bestätigen Sie den aktuellen Speicherort der Rezepte und aktualisieren Sie den Link. Der Workshop verweist vorübergehend auf die Olive-Dokumentation.

**Metadaten zur Audiodauer in JavaScript**

> **Titel:** Dauerangaben bei nativer Audiotranskription klären
>
> Bei einer Cache-only-Prüfung unter Windows x64 mit dem Foundry Local JavaScript SDK 2.5.0 und `whisper-tiny`lieferte eine kurze WAV-Datei Transkriptionstext, ohne dass eine Audiodauer festgestellt werden konnte. Bitte bestätigen Sie, ob Dauerangaben erwartet werden, und dokumentieren Sie gegebenenfalls, wie sie abgerufen werden können. Reproduzieren Sie das Problem vor dem Einreichen mit dem aktuellen SDK.

**Auslassungen bei langen Whisper-Audios**

> **Titel:** Whisper medium lässt möglicherweise den größten Teil einer 30-sekündigen Audioanfrage aus
>
> Unter Windows x64 mit Python SDK 2.5.0 und `openai-whisper-medium-generic-cpu:4`lieferte das 30–60-Sekunden-Intervall des Workshops `zava-full-project-walkthrough.wav` lediglich `the` mit der englischen Option zurück. Zwei separate Anfragen von jeweils 15 Sekunden für dasselbe Intervall lieferten deutlich mehr Sprache. Auch die unveränderten Python- und JavaScript-Beispiele ließen in ihren vollständigen Ausgaben Passagen aus. Bitte untersuchen Sie die erwartete Anfragelänge und ob dieses Verhalten spezifisch für die Modellvariante oder die Laufzeitumgebung ist. Dies ist ein Entwurf; es wurde kein Upstream-Issue eingereicht.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->