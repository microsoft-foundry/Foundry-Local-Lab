# Änderungsprotokoll — Foundry Local Workshop

Alle nennenswerten Änderungen an diesem Workshop sind unten dokumentiert.

---

## Unveröffentlicht — SDK- und Workshop-Aktualisierung

### Geändert
- Python-, JavaScript- und C# Beispiele und Zava-Backends auf aktuelle Foundry Local SDK-APIs migriert, einschließlich des Python-Agent-Framework-Connectors und nativer Audiositzungen.
- Workshop-Voraussetzungen auf Python 3.11–3.14, Node.js 22+ und .NET 10 aktualisiert und die Engine-Anforderungen für JavaScript-Pakete angeglichen.
- Die englischen Lab-Leitfäden und die README für aktuelle CLI-Befehle, die Erkennung von Modellfunktionen, den SDK-Lebenszyklus und die Registrierung benutzerdefinierter Modelle überarbeitet.
- Klarer angegeben, welche historischen bekannten Probleme noch mit aktuellen SDK-Versionen und Hardware überprüft werden müssen.
- Einen Validierungsbericht hinzugefügt und angeleitete SDK- und Agent-Übungen wiederhergestellt.
- Das NPU-Validierungsskript unabhängig von einem bestimmten Checkout und einer bestimmten Hardwarebeschreibung gemacht.
- Agent Framework 1.28.0 für das Hauptprojekt in C# ausgewählt und die Version im Einzelagenten-Lab vermerkt.
- JavaScript SDK auf 2.5.0 aktualisiert und native Sitzungen für Chat und Transkription verwendet.

### Behoben
- Unerwartete Judge-Antworten in allen Evaluierungsbeispielen einheitlich behandeln, ohne Standardwerte zu erfinden.
- Einen nicht verfügbaren Link zu Olive-Rezepten durch den erreichbaren Olive-Dokumentationslink ersetzt.
- Den Pfad des JavaScript-Webservers zur gemeinsam genutzten Zava-Benutzeroberfläche korrigiert.
- Den Link zu den Plattforminformationen aktualisiert, nachdem sich der Upstream-Anker geändert hatte.
- Neu generierte WAV-Beispieldateien und Varianten lokaler Umgebungsdateien ignorieren.
- Fehlende oder leere generierte Audiodateien als Fehler melden und vorhandene Dateien separat zählen.
- Lint-Befunde in Python-Beispielen und im Capstone-Projekt behoben.
- Dafür sorgen, dass Überarbeitungs- und abschließende Evaluierungsereignisse im Python-Capstone-Projekt korrekt als NDJSON formatiert sind.
- Ungültige Entscheidungen des Capstone-Editors zurückweisen, anstatt sie als Annahme zu behandeln.
- PCM-Audio aus WAV-Dateien mit erweiterten oder zusätzlichen RIFF-Chunks in den JavaScript- und C# Transkriptionsbeispielen erhalten.
- Teilenummer, Dauer und Anweisungen zur Generierung im Audiobeispiel-Leitfaden korrigiert.

---

## 2026-03-11 — Teile 12 und 13, Web-UI, Whisper-Überarbeitung, WinML/QNN-Korrektur und Validierung

### Hinzugefügt
- **Teil 12: Erstellen einer Web-UI für den Zava Creative Writer** — neuer Lab-Leitfaden (`labs/part12-zava-ui.md`) mit Übungen zu Streaming-NDJSON, Browsern `ReadableStream`, Live-Agent-Statusanzeigen und dem Streaming von Artikeltext in Echtzeit
- **Teil 13: Workshop abgeschlossen** — neues zusammenfassendes Lab (`labs/part13-workshop-complete.md`) mit einer Zusammenfassung aller 12 Teile, weiteren Ideen und Links zu Ressourcen
- **Zava-UI-Frontend:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — gemeinsam genutzte Oberfläche aus reinem HTML/CSS/JS-Browseroberfläche, die von allen drei Backends verwendet wird
- **JavaScript-HTTP-Server:** `zava-creative-writer-local/src/javascript/server.mjs` — neuer Express-ähnlicher HTTP-Server, der den Orchestrator für den browserbasierten Zugriff umschließt
- **C# ASP.NET-Core-Backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` und `ZavaCreativeWriterWeb.csproj` — neues Minimal-API-Projekt, das die UI bereitstellt und NDJSON streamt
- **Audiobeispiel-Generator:** `samples/audio/generate_samples.py` — Offline-TTS-Skript mit `pyttsx3` zum Generieren von WAV-Dateien mit Zava-Thema für Teil 9
- **Audiobeispiel:** `samples/audio/zava-full-project-walkthrough.wav` — neues längeres Audiobeispiel für Transkriptionstests
- **Validierungsskript:** `validate-npu-workaround.ps1` — automatisiertes PowerShell-Skript zur Validierung der NPU/QNN-Problemumgehung in allen C# Beispielen
- **Mermaid-Diagramme als SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Plattformübergreifende WinML-Unterstützung:** Alle drei C# `.csproj` Dateien (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) verwenden jetzt ein bedingtes TFM und gegenseitig ausschließende Paketverweise für plattformübergreifende Unterstützung. Unter Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (Superset mit QNN-EP-Plugin). Auf Nicht-Windows-Systemen: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (Basis-SDK). Die fest codierte `win-arm64` RID in Zava-Projekten wurde durch automatische Erkennung ersetzt. Eine Problemumgehung für eine transitive Abhängigkeit schließt native Assets aus `Microsoft.ML.OnnxRuntime.Gpu.Linux` aus, das einen fehlerhaften win-arm64-Verweis enthält. Die bisherige Try/Catch-NPU-Problemumgehung wurde aus allen sieben C# Dateien entfernt.

### Geändert
- **Teil 9 (Whisper):** Grundlegend überarbeitet — JavaScript verwendet jetzt die integrierte Funktion des SDK `AudioClient` (`model.createAudioClient()`) anstelle der manuellen ONNX-Runtime-Inferenz; Architekturbeschreibungen, Vergleichstabellen und Pipeline-Diagramme wurden aktualisiert, um den JS/C# `AudioClient` Ansatz im Vergleich zum Python-ONNX-Runtime-Ansatz widerzuspiegeln
- **Teil 11:** Navigationslinks aktualisiert (verweist jetzt auf Teil 12); gerenderte SVG-Diagramme für den Tool-Aufruffluss und die Sequenz hinzugefügt
- **Teil 10:** Navigation so aktualisiert, dass sie über Teil 12 führt, anstatt den Workshop dort enden zu lassen
- **Python-Whisper (`foundry-local-whisper.py`):** Um zusätzliche Audiobeispiele erweitert und mit verbesserter Fehlerbehandlung versehen
- **JavaScript-Whisper (`foundry-local-whisper.mjs`):** Umgeschrieben, sodass es `model.createAudioClient()` mit `audioClient.transcribe()` anstelle manueller ONNX-Runtime-Sitzungen verwendet
- **Python-FastAPI (`zava-creative-writer-local/src/api/main.py`):** So aktualisiert, dass neben der API auch statische UI-Dateien bereitgestellt werden
- **Zava-C# Konsole (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU-Problemumgehung entfernt (wird jetzt vom WinML-Paket behandelt)
- **README.md:** Abschnitt zu Teil 12 mit Tabellen zu Codebeispielen und Backend-Ergänzungen hinzugefügt; Abschnitt zu Teil 13 hinzugefügt; Lernziele und Projektstruktur aktualisiert
- **KNOWN-ISSUES.md:** Behobenes Problem entfernt #7 (C# SDK-NPU-Modellvariante — wird jetzt vom WinML-Paket behandelt). Verbleibende Probleme neu nummeriert zu #1–#6. Umgebungsdetails mit .NET SDK 10.0.104 aktualisiert
- **AGENTS.md:** Projektstrukturbaum mit neuen `zava-creative-writer-local` Einträgen aktualisiert (`ui/`, `csharp-web/`, `server.mjs`); wichtige C# Pakete und Details zum bedingten TFM aktualisiert
- **Labs/part2-foundry-local-sdk.md:** Beispiel aktualisiert, `.csproj` um das vollständige plattformübergreifende Muster mit bedingtem TFM, gegenseitig ausschließenden Paketverweisen und erläuterndem Hinweis zu zeigen

### Validiert
- Alle drei C# Projekte (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) werden unter Windows ARM64 erfolgreich erstellt
- Chat-Beispiel (`dotnet run chat`): Modell wird geladen als `phi-3.5-mini-instruct-qnn-npu:1` über WinML/QNN — NPU-Variante wird direkt ohne CPU-Fallback geladen
- Agent-Beispiel (`dotnet run agent`): läuft mit mehrstufiger Unterhaltung vollständig durch, Exitcode 0
- Foundry Local CLI v0.8.117 und SDK v0.9.0 mit .NET SDK 9.0.312

---

## 2026-03-11 — Codekorrekturen, Modellbereinigung, Mermaid-Diagramme und Validierung

### Behoben
- **Alle 21 Codebeispiele (7 Python-, 7 JavaScript- und 7 C#):** Beim Beenden Bereinigung hinzugefügt, um OGA-Warnungen zu Speicherlecks zu beheben `model.unload()` / `unload_model()` / `model.UnloadAsync()` Bekanntes Problem (csharp #4)
- **WhisperTranscription.cs/Unzuverlässigen relativen Pfad ersetzt durch:** einen Pfad, der übergeordnete Verzeichnisse durchläuft, um `AppContext.BaseDirectory` zuverlässig zu finden `FindSamplesDirectory()` Bekanntes Problem `samples/audio` csharp (csharp.csproj #7)
- **Fest codierten Wert ersetzt durch/automatische Erkennung mit Fallback über:** sodass `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` auf jeder Plattform funktioniert, ohne `$(NETCoreSdkRuntimeIdentifier)` Flag `dotnet run` Foundry-Local `-r` Geändert ([Teil 8#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Die iterationsgesteuerte Evaluierungsschleife von einem ASCII-Boxdiagramm in ein gerendertes SVG-Bild umgewandelt
- **Teil 10:** Kompilierungspipeline-Diagramm von ASCII-Pfeilen in ein gerendertes SVG-Bild umgewandelt
- **Teil 11:** Tool-Aufruffluss- und Sequenzdiagramme in gerenderte SVG-Bilder umgewandelt
- **Teil 10:** Abschnitt „Workshop abgeschlossen“
- **nach Teil 11 verschoben:** dem abschließenden Lab!; durch einen Link zu „Nächste Schritte“ ersetzt (KNOWN-ISSUES.md)Alle Probleme vollständig anhand der CLI v0.8.117 erneut validiert. Behobene Probleme entfernt: OGA-Speicherleck
- **Bereinigung hinzugefügt:** , Whisper-Pfad (FindSamplesDirectory), HTTP 500 bei anhaltender Inferenz (nicht reproduzierbar,)Einschränkungen (funktioniert jetzt mit [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice und gezielter Auswahl bestimmter Funktionen auf qwen2.5-0.5b (. Problem mit JavaScript-Whisper aktualisiert — jetzt geben alle Dateien leere `"required"` Binärausgaben zurück)Regression seit v0.9.x, Schweregrad auf „Hoch“ angehoben/. Aktualisiert (4 C)RID mit Problemumgehung zur automatischen Erkennung und #Link. Es verbleiben sieben offene Probleme.# javascript [#497](https://github.com/microsoft/Foundry-Local/issues/497) foundry-local-whisper.mjs
- **Bereinigungsvariablenname korrigiert/Validiert:** Python: (`whisperModel` → `model`)

### — erfolgreich mit Bereinigung ausgeführt
- JavaScript: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — erfolgreich mit Bereinigung ausgeführt
- C `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` wird mit 0 Warnungen und 0 Fehlern erstellt
- net9.0-Ziel#: `dotnet build` Alle sieben Python-Dateien bestehen die (Syntaxprüfung)
- Alle sieben JavaScript-Dateien bestehen die `py_compile` Syntaxvalidierung
- 2026-03-10 — Teil 11: Tool-Aufrufe, Erweiterung der SDK-API und Modellabdeckung `node --check` Hinzugefügt

---

## Teil 11: Tool-Aufrufe mit lokalen Modellen

### — neuer Lab-Leitfaden
- **mit acht Übungen zu Tool-Schemas, mehrstufigen Abläufen, mehreren Tool-Aufrufen, benutzerdefinierten Tools, Tool-Aufrufen mit ChatClient und** Python-Beispiel (`labs/part11-tool-calling.md`) — Tool-Aufrufe mit `tool_choice`
- **Tools über das OpenAI SDK:** `python/foundry-local-tool-calling.py` JavaScript-Beispiel `get_weather`/`get_population` — Tool-Aufrufe mit dem nativen
- **C:** `javascript/foundry-local-tool-calling.mjs` Beispiel `ChatClient` (`model.createChatClient()`)
- **— Tool-Aufrufe mit# und dem OpenAI-C:** `csharp/ToolCalling.cs` SDK `ChatTool.CreateFunctionTool()` Teil 2, Übung 7# Natives
- **JS:** und `ChatClient` — `model.createChatClient()` (C) als Alternativen zum OpenAI SDK `model.GetChatClientAsync()` (Teil 2, Übung 8#) Modellvarianten und Hardwareauswahl —
- **, Tabelle der NPU-Varianten:** 7 Modelle `selectVariant()`, `variants`Teil 2, Übung 9 (Modell-Upgrades und Katalogaktualisierung —)
- **Teil 2, Übung 10:** Reasoning-Modelle — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **mit:** Beispielen zur Tag-Analyse `phi-4-mini-reasoning` Teil 3, Übung 4 `<think>` als Alternative zum OpenAI SDK, mit Dokumentation zum Streaming-Callback-Muster
- **AGENTS.md:** `createChatClient` Konventionen für die Entwicklung mit Tool-Aufrufen, ChatClient und Reasoning-Modellen hinzugefügt
- **Geändert:** Teil 1

### Modellkatalog erweitert — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b und whisper-large-v3-turbo hinzugefügt
- **Teil 2:** API-Referenztabellen erweitert — hinzugefügt
- **Teil 2:** Übungen 7–9 in 10–13 umnummeriert, um Platz für neue Übungen zu schaffen `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Teil 3:** Tabelle mit den wichtigsten Erkenntnissen um den nativen ChatClient ergänzt
- **README.md:** Abschnitt zu Teil 11 mit Tabelle der Codebeispiele hinzugefügt; Lernziel
- **11 hinzugefügt; Projektstrukturbaum aktualisiert:** csharp #Program.cs
- **CLI-Router um/Fall ergänzt und Hilfetext aktualisiert:** 2026-03-09 — Aktualisierung auf SDK v0.9.0, britisches Englisch und Validierungsdurchlauf `toolcall` Geändert

---

## Alle Codebeispiele

### Python, JavaScript, C
- **Auf die API von Foundry Local SDK v0.9.0 aktualisiert — (korrigiert, das gefehlt hatte#):** , aktualisiert `await catalog.getModel()` (Init-Muster, Endpunkterkennung korrigiert `await`)Alle Lab-Leitfäden `FoundryLocalManager` Teile 1–10
- **Auf britisches Englisch umgestellt (colour, catalogue, optimised usw.):** colour, catalogue, optimised usw. (colour, catalogue, optimised usw.)
- **Alle Laboranleitungen:** SDK-Codebeispiele an die API-Oberfläche von v0.9.0 angepasst
- **Alle Laboranleitungen:** API-Referenztabellen und Codeblöcke der Übungen aktualisiert
- **Kritischer JavaScript-Fix:** Fehlendes hinzugefügt `await` bei `catalog.getModel()` — gab ein `Promise` kein `Model` Objekt zurück, was nachgelagerte stille Fehler verursachte

### Validiert
- Alle Python-Beispiele laufen erfolgreich mit dem Foundry Local-Dienst
- Alle JavaScript-Beispiele laufen erfolgreich (Node.js 18+)
- Das C# Projekt wird mit .NET 9.0 erstellt und ausgeführt (Vorwärtskompatibilität mit der net8.0-SDK-Assembly)
- 29 Dateien im gesamten Workshop geändert und validiert

---

## Dateiindex

| Datei | Zuletzt aktualisiert | Beschreibung |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Modellkatalog erweitert |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Neue Übungen 7–10, API-Tabellen erweitert |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Neue Übung 4 (ChatClient), Erkenntnisse aktualisiert |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britisches Englisch |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britisches Englisch |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britisches Englisch |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britisches Englisch |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid-Diagramm |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britisches Englisch |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid-Diagramm, „Workshop abgeschlossen“ nach Teil 11 verschoben |
| `labs/part11-tool-calling.md` | 2026-03-11 | Neues Labor, Mermaid-Diagramme, Abschnitt „Workshop abgeschlossen“ |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Neu: Beispiel für Tool-Aufrufe |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Neu: Beispiel für Tool-Aufrufe |
| `csharp/ToolCalling.cs` | 2026-03-10 | Neu: Beispiel für Tool-Aufrufe |
| `csharp/Program.cs` | 2026-03-10 | Hinzugefügt `toolcall` CLI-Befehl |
| `README.md` | 2026-03-10 | Teil 11, Projektstruktur |
| `AGENTS.md` | 2026-03-10 | Konventionen für Tool-Aufrufe und ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Behobenes Issue entfernt #7, 6 offene Issues verbleiben |
| `csharp/csharp.csproj` | 2026-03-11 | Plattformübergreifendes TFM, WinML/Bedingte Verweise auf das Basis-SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Plattformübergreifendes TFM, RID automatisch erkennen |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Plattformübergreifendes TFM, RID automatisch erkennen |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU-Try/Catch-Workaround entfernt |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU-Try/Catch-Workaround entfernt |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU-Try/Catch-Workaround entfernt |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU-Try/Catch-Workaround entfernt |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU-Try/Catch-Workaround entfernt |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Plattformübergreifendes .csproj-Beispiel |
| `AGENTS.md` | 2026-03-11 | Aktualisierte C# -Pakete und TFM-Details |
| `CHANGELOG.md` | 2026-03-11 | Diese Datei |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->