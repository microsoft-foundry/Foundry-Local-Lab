# Anweisungen für Coding-Agenten

Diese Datei bietet Kontext für KI-Coding-Agenten (GitHub Copilot, Copilot Workspace, Codex usw.) die in diesem Repository arbeiten.

## Projektübersicht

Dies ist ein **praxisorientierter Workshop** zum Erstellen von KI-Anwendungen mit [Foundry Local](https://foundrylocal.ai) – einer schlanken Laufzeitumgebung, die Sprachmodelle vollständig auf dem Gerät herunterlädt, verwaltet und über eine OpenAI-kompatible API bereitstellt. Der Workshop umfasst schrittweise Lab-Anleitungen und ausführbare Codebeispiele in Python, JavaScript und C#.

## Repository-Struktur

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

## Details zu Sprachen und Frameworks

### Python
- **Speicherort:** `python/`, `zava-creative-writer-local/src/api/`
- **Abhängigkeiten:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Wichtige Pakete:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Unterstützter Workshop-Bereich:** Python 3.11–3.14 (Anforderung des Agent Framework-Connectors)
- **Ausführen:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Speicherort:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Abhängigkeiten:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Wichtige Pakete:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** In beiden JavaScript-Manifesten ist `foundry-local-sdk` 2.5.0.
- **Modulsystem:** ES-Module (`.mjs` Dateien festgelegt, `"type": "module"`)
- **Mindestversion:** Node.js 22+
- **Ausführen:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Speicherort:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projektdateien:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Wichtige Pakete:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Ziel:** .NET 10.0 (bedingtes TFM: `net10.0-windows10.0.26100` unter Windows, `net10.0` ansonsten)
- **Ausführen:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Coding-Konventionen

### Allgemeines
- Alle Codebeispiele sind **eigenständige Beispiele in einer einzelnen Datei** – es gibt keine gemeinsam genutzten Hilfsbibliotheken oder Abstraktionen.
- Jedes Beispiel lässt sich nach der Installation seiner eigenen Abhängigkeiten unabhängig ausführen.
- API-Schlüssel sind eindeutig als Platzhalter gekennzeichnet, z. B. `"foundry-local"` oder `"not-required"`.
- Ermitteln Sie die dynamische URL des lokalen Dienstes zur Laufzeit (`manager.urls[0]` in Python und JavaScript), und hängen Sie anschließend `/v1` für den OpenAI-Client an.
- Das Foundry Local SDK übernimmt den Dienststart und die Ermittlung des Endpunkts; verwenden Sie nach Möglichkeit SDK-Muster statt fest codierter Ports.

### Python
- Verwenden Sie `openai` SDK mit `OpenAI(base_url=..., api_key="not-required")`.
- Initialisieren Sie `FoundryLocalManager` mit `Configuration` von `foundry_local_sdk`, und verwenden Sie dann `FoundryLocalManager.instance` für den vom SDK verwalteten Lebenszyklus.
- Streaming: Durchlaufen Sie das `stream` Objekt mit `for chunk in stream:`.
- Keine Typannotationen in den Beispieldateien (damit die Beispiele für Workshop-Teilnehmende übersichtlich bleiben).

### JavaScript
- ES-Modul-Syntax: `import ... from "..."`.
- Erstellen Sie den Manager mit `FoundryLocalManager.create({ appName })`, und rufen Sie anschließend über `manager.catalog`.
- Für natives Chatten verwenden Sie `ChatSession`, `Request` und `Item`; verarbeiten Sie `processStreamingRequest()` mit `for await` und geben Sie Sitzung und Manager frei.
- Das Whisper-Beispiel verwendet `AudioSession` und `Item.audioFromUri()`; untersuchen Sie den zurückgegebenen `speechResult` Text.
- Starten Sie für OpenAI-kompatible HTTP-Beispiele den Webdienst und verwenden Sie `OpenAI` von `"openai"` mit der ermittelten URL.
- Top-Level `await` wird durchgängig verwendet.

### C#
- Nullable aktiviert, implizite Usings, .NET 10.
- Verwenden Sie `FoundryLocalManager.CreateAsync()` und `manager.StartWebServiceAsync()` für den vom SDK verwalteten Lebenszyklus.
- Streaming: `CompleteChatStreaming()` mit `foreach (var update in completionUpdates)`.
- Die Hauptfunktion `csharp/Program.cs` ist ein CLI-Router, der an statische `RunAsync()` Methoden weiterleitet.

### Tool-Aufrufe
- Die Unterstützung von Tool-Aufrufen variiert je nach Modell und Variante; prüfen Sie die aktuellen Katalogmetadaten.
- Tool-Schemas entsprechen dem JSON-Format für OpenAI Function Calling (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Die Konversation folgt einem Muster mit mehreren Durchläufen: User → Assistant (tool_calls) → Tool (Ergebnisse) → Assistant (Endantwort).
- Das `tool_call_id` in Tool-Ergebnismeldungen muss mit dem `id` aus dem Tool-Aufruf des Modells übereinstimmen.
- Die Beispiele verwenden OpenAI-kompatible Clients; C# definiert Tools mit `ChatTool.CreateFunctionTool()`.

### Native SDK-Clients
- JavaScript SDK 2.5.0 unterstützt natives `ChatSession` und `AudioSession`. Die älteren direkten `ChatClient` und `AudioClient` sind veraltet; `completeStreamingChat()` gibt ein asynchrones Iterable zurück.
- Das JavaScript-Beispiel für Tool-Aufrufe verwendet weiterhin OpenAI-kompatibles HTTP, da direkte `ChatClient` Nachrichtenvalidierung Assistant-Tool-Aufrufe mit null-Inhalt zurückweist.
- Native APIs variieren je nach SDK-Version; verwenden Sie Beispiele aus der [aktuellen SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) für das installierte Paket.

### Reasoning-Modelle
- Reasoning-Marker sind modellspezifisch. Prüfen Sie die Dokumentation des ausgewählten Modells, bevor Sie sie parsen.

## Lab-Anleitungen

Die Lab-Dateien befinden sich in `labs/` als Markdown. Sie folgen einer einheitlichen Struktur:
- Logo-Kopfzeilenbild
- Titel und Ziel-Hinweisfeld
- Übersicht, Lernziele, Voraussetzungen
- Abschnitte mit Konzept-Erklärungen und Diagrammen
- Nummerierte Übungen mit Codeblöcken und erwarteter Ausgabe
- Zusammenfassungstabelle, wichtigste Erkenntnisse, weiterführende Lektüre
- Navigationslink zum nächsten Teil

Beim Bearbeiten von Lab-Inhalten:
- Behalten Sie den vorhandenen Markdown-Formatierungsstil und die Abschnittshierarchie bei.
- Codeblöcke müssen die Sprache angeben (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Geben Sie für Shell-Befehle sowohl Bash- als auch PowerShell-Varianten an, wenn das Betriebssystem relevant ist.
- Verwenden Sie `> **Note:**`, `> **Tip:**`, sowie `> **Troubleshooting:**` Hinweisfeld-Stile.
- Tabellen verwenden das `| Header | Header |` Pipe-Format.

## Build- und Testbefehle

| Aktion | Befehl |
|--------|---------|
| **Python-Beispiele** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS-Beispiele** | `cd javascript && npm install && node <script>.mjs` |
| **C# Beispiele** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (Web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (Web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Diagramme generieren** | `npx mmdc -i <input>.mmd -o <output>.svg` (erfordert Root-Rechte `npm install`) |

## Externe Abhängigkeiten

- **Foundry Local CLI** wird für die CLI-Übungen verwendet (`winget install Microsoft.FoundryLocal` oder `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Der optionale **Foundry Local-Webdienst** stellt eine OpenAI-kompatible REST-API an einem dynamischen Port bereit.
- Für die Ausführung der Beispiele sind keine Clouddienste, API-Schlüssel oder Azure-Abonnements erforderlich.
- Teil 10 (benutzerdefinierte Modelle) erfordert zusätzlich `onnxruntime-genai` und lädt Modellgewichte von Hugging Face herunter.

## Dateien, die nicht eingecheckt werden sollten

Die Datei `.gitignore` sollte ausschließen (und tut dies bei den meisten):
- `.venv/` – Python-Umgebungen
- `node_modules/` – npm-Abhängigkeiten
- `models/` – kompilierte ONNX-Modellausgabe (große Binärdateien, die von Teil 10 generiert werden)
- `cache_dir/` – Hugging-Face-Modell-Download-Cache
- `.olive-cache/` – Microsoft-Olive-Arbeitsverzeichnis
- `samples/audio/*.wav` – generierte Audiobeispiele (werden erneut generiert über `python samples/audio/generate_samples.py`)
- Standard-Buildartefakte von Python (`__pycache__/`, `*.egg-info/`, `dist/`, usw.)

## Lizenz

MIT – siehe `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->