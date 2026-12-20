<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local-Workshop – KI-Apps auf dem Gerät entwickeln

Ein praxisorientierter Workshop zum Ausführen von Sprachmodellen auf dem eigenen Rechner und zum Entwickeln intelligenter Anwendungen mit [Foundry Local](https://foundrylocal.ai) und dem [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Was ist Foundry Local?** Foundry Local ist eine schlanke Laufzeitumgebung, mit der du Sprachmodelle vollständig auf deiner Hardware herunterladen, verwalten und bereitstellen kannst. Sie stellt eine **OpenAI-kompatible API** bereit, sodass sich jedes Tool und SDK, das OpenAI unterstützt, verbinden kann – ganz ohne Cloud-Konto.

### 🌐 Mehrsprachige Unterstützung

#### Unterstützt durch GitHub Action (Automatisiert und immer auf dem neuesten Stand)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengalisch](../bn/README.md) | [Bulgarisch](../bg/README.md) | [Birmanisch (Myanmar)](../my/README.md) | [Chinesisch (Vereinfacht)](../zh-CN/README.md) | [Chinesisch (Traditionell, Hongkong)](../zh-HK/README.md) | [Chinesisch (Traditionell, Macau)](../zh-MO/README.md) | [Chinesisch (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tschechisch](../cs/README.md) | [Dänisch](../da/README.md) | [Niederländisch](../nl/README.md) | [Estnisch](../et/README.md) | [Finnisch](../fi/README.md) | [Französisch](../fr/README.md) | [Deutsch](./README.md) | [Griechisch](../el/README.md) | [Hebräisch](../he/README.md) | [Hindi](../hi/README.md) | [Ungarisch](../hu/README.md) | [Indonesisch](../id/README.md) | [Italienisch](../it/README.md) | [Japanisch](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanisch](../ko/README.md) | [Litauisch](../lt/README.md) | [Malaiisch](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisch](../ne/README.md) | [Nigerianisches Pidgin](../pcm/README.md) | [Norwegisch](../no/README.md) | [Persisch (Farsi)](../fa/README.md) | [Polnisch](../pl/README.md) | [Portugiesisch (Brasilien)](../pt-BR/README.md) | [Portugiesisch (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumänisch](../ro/README.md) | [Russisch](../ru/README.md) | [Serbisch (Kyrillisch)](../sr/README.md) | [Slowakisch](../sk/README.md) | [Slowenisch](../sl/README.md) | [Spanisch](../es/README.md) | [Suaheli](../sw/README.md) | [Schwedisch](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Türkisch](../tr/README.md) | [Ukrainisch](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisch](../vi/README.md)

> **Lieber lokal klonen?**
>
> Dieses Repository enthält Übersetzungen in mehr als 50 Sprachen, wodurch sich die Downloadgröße deutlich erhöht. Um das Repository ohne Übersetzungen zu klonen, verwende Sparse Checkout:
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
> Damit erhältst du alles, was du für den Kurs benötigst, und der Download ist wesentlich schneller.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Lernziele

Am Ende dieses Workshops kannst du:

| # | Lernziel |
|---|-----------|
| 1 | Foundry Local installieren und Modelle mit der CLI verwalten |
| 2 | Die Foundry Local SDK-API zur programmgesteuerten Modellverwaltung beherrschen |
| 3 | Mit dem lokalen Inferenzserver über die Python-, JavaScript- und C# SDKs verbinden |
| 4 | Eine Pipeline für Retrieval-Augmented Generation ((RAG)) erstellen, die Antworten auf deine eigenen Daten stützt |
| 5 | KI-Agenten mit dauerhaften Anweisungen und Personas erstellen |
| 6 | Multi-Agenten-Workflows mit Feedbackschleifen orchestrieren |
| 7 | Eine produktionsreife Beispiel-App erkunden – den Zava Creative Writer |
| 8 | Evaluierungsframeworks mit Golden-Datasets und Bewertungen nach dem LLM-as-a-Judge-Prinzip erstellen |
| 9 | Audio mit Whisper transkribieren – Sprache-zu-Text direkt auf dem Gerät mit dem Foundry Local SDK |
| 10 | Benutzerdefinierte oder Hugging-Face-Modelle mit ONNX Runtime GenAI und Foundry Local kompilieren und ausführen |
| 11 | Lokale Modelle mit dem Tool-Calling-Muster externe Funktionen aufrufen lassen |
| 12 | Eine browserbasierte Benutzeroberfläche für den Zava Creative Writer mit Echtzeit-Streaming erstellen |

---

## Voraussetzungen

| Anforderung | Details |
|-------------|---------|
| **Hardware** | Die Anforderungen unterscheiden sich je nach Modell und Ausführungsanbieter. Stelle genügend Speicher und Festplattenspeicher für die ausgewählte Variante bereit. |
| **Betriebssystem** | Windows, macOS auf Apple Silicon oder eine unterstützte Linux-Version. Siehe [unterstützte Plattformen](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Installation über `winget install Microsoft.FoundryLocal` (Windows) oder `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Installationsdetails findest du in der [CLI-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) und unter [Releases](https://github.com/microsoft/Foundry-Local/releases) . |
| **Sprachlaufzeit** | **Python 3.11–3.14**, **.NET 10 SDK**, oder **Node.js 22+**, je nach gewähltem Lernpfad |
| **Git** | Zum Klonen dieses Repositorys |

---

## Erste Schritte

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Sprache | Schnellstart |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Workshop-Teile

### Teil 1: Erste Schritte mit Foundry Local

**Laboranleitung:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Was Foundry Local ist und wie es funktioniert
- Installation der CLI unter Windows und macOS
- Modelle erkunden – auflisten, herunterladen und ausführen
- Modellaliase und dynamische Ports verstehen

---

### Teil 2: Foundry Local SDK – ausführlicher Einblick

**Laboranleitung:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Warum das SDK für die Anwendungsentwicklung der CLI vorzuziehen ist
- Aktuelle SDK-Muster für Python, JavaScript und C#
- Dienstverwaltung, Katalog durchsuchen, Modelllebenszyklus (herunterladen, laden, entladen)
- Schnellstartmuster: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Modellmetadaten, Aliase und Auswahl hardwareabhängiger Varianten

---

### Teil 3: SDKs und APIs

**Laboranleitung:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Von Python, JavaScript und C aus eine Verbindung zu Foundry Local herstellen#
- Das Foundry Local SDK zur programmgesteuerten Verwaltung des Dienstes verwenden
- Chat-Vervollständigungen über die OpenAI-kompatible API streamen
- Referenz zu SDK-Methoden für jede Sprache

**Codebeispiele:**

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Einfaches Streaming-Chatten |
| C# | `csharp/BasicChat.cs` | Streaming-Chat mit .NET |
| JavaScript | `javascript/foundry-local.mjs` | Streaming-Chat mit Node.js |

---

### Teil 4: Retrieval-Augmented Generation (RAG)

**Laboranleitung:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Was RAG ist und warum es wichtig ist
- Eine In-Memory-Wissensdatenbank erstellen
- Abruf anhand von Keyword-Überschneidungen mit Bewertung
- Fundierte System-Prompts zusammenstellen
- Eine vollständige RAG-Pipeline auf dem Gerät ausführen

**Codebeispiele:**

| Sprache | Datei |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Teil 5: KI-Agenten entwickeln

**Laboranleitung:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Was ein KI-Agent ist (im Vergleich zu einem direkten LLM-Aufruf)
- Das `ChatAgent` -Muster und das Microsoft Agent Framework
- Systemanweisungen, Personas und mehrstufige Gespräche
- Strukturierte Ausgabe (JSON) von Agenten

**Codebeispiele:**

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Einzelner Agent mit Agent Framework |
| C# | `csharp/SingleAgent.cs` | Einzelner Agent (ChatAgent-Muster) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Einzelner Agent (ChatAgent-Muster) |

---

### Teil 6: Multi-Agenten-Workflows

**Laboranleitung:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Multi-Agenten-Pipelines: Recherche → Schreiben → Bearbeiten
- Sequenzielle Orchestrierung und Feedbackschleifen
- Gemeinsame Konfiguration und strukturierte Übergaben
- Einen eigenen Multi-Agenten-Workflow entwerfen

**Codebeispiele:**

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline mit drei Agenten |
| C# | `csharp/MultiAgent.cs` | Pipeline mit drei Agenten |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline mit drei Agenten |

---

### Teil 7: Zava Creative Writer – Abschlussprojekt

**Laboranleitung:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Eine Multi-Agenten-App im Produktionsstil mit 4 spezialisierten Agenten
- Sequenzielle Pipeline mit vom Evaluator gesteuerten Feedbackschleifen
- Streaming-Ausgabe, Produktsuche im Katalog, strukturierte JSON-Übergaben
- Vollständige Implementierung in Python (FastAPI), JavaScript (Node.js-CLI)und C# (.NET-Konsolenanwendung)

**Codebeispiele:**

| Sprache | Verzeichnis | Beschreibung |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI-Webdienst mit Orchestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js-CLI-Anwendung |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10-Konsolenanwendung |

---

### Teil 8: Evaluierungsorientierte Entwicklung

**Laboranleitung:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Ein systematisches Evaluierungsframework für KI-Agenten mit Golden-Datasets erstellen
- Regelbasierte Prüfungen (Länge, Keyword-Abdeckung, unzulässige Begriffe) + Bewertung nach dem LLM-as-a-Judge-Prinzip
- Prompt-Varianten direkt vergleichen und zusammengefasste Scorecards erstellen
- Erweitert das Muster des Zava-Editor-Agenten aus Teil 7 zu einer Offline-Testsuite
- Python-, JavaScript- und C# Lernpfade

**Codebeispiele:**

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Evaluierungsframework |
| C# | `csharp/AgentEvaluation.cs` | Evaluierungsframework |
| JavaScript | `javascript/foundry-local-eval.mjs` | Evaluierungsframework |

---

### Teil 9: Sprachtranskription mit Whisper

**Laboranleitung:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Sprache-zu-Text-Transkription mit lokal ausgeführtem OpenAI Whisper
- Datenschutzorientierte Audioverarbeitung – Audiodaten verlassen niemals dein Gerät
- Python-, JavaScript- und C# Lernpfade; das JavaScript-Beispiel verwendet ein natives `AudioSession`
- Enthält Beispielaudiodateien im Zava-Stil zum praktischen Üben

**Codebeispiele:**

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper-Sprachtranskription |
| C# | `csharp/WhisperTranscription.cs` | Whisper-Sprachtranskription |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper-Sprachtranskription |

> **Hinweis:** Die Beispiele verwenden das Foundry Local SDK, um ein Whisper-Modell herunterzuladen und zu laden. Anschließend erfolgt die Transkription mithilfe nativer Audiositzungen oder Clients. Im Katalog finden Sie verfügbare Whisper-Aliase. Für den Modelldownload ist eine Internetverbindung erforderlich; die Inferenz wird lokal ausgeführt.

---

### Teil 10: Benutzerdefinierte Modelle oder Hugging-Face-Modelle verwenden

**Laboranleitung:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Hugging-Face-Modelle mit dem ONNX Runtime GenAI Model Builder in ein optimiertes ONNX-Format kompilieren
- Hardwarespezifische Kompilierung (CPU, NVIDIA-GPU, DirectML, WebGPU) und Quantisierung (int4, fp16, bf16)
- Chat-Template-Konfigurationsdateien für Foundry Local erstellen
- Kompilierte Modelle zum Foundry Local-Cache hinzufügen
- Benutzerdefinierte Modelle über die CLI, REST-API und das OpenAI SDK ausführen
- Referenzbeispiel: Qwen kompilieren/Qwen3-0.6B von Anfang bis Ende

---

### Teil 11: Tool-Aufrufe mit lokalen Modellen

**Laboranleitung:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Lokale Modelle zum Aufrufen externer Funktionen befähigen (Tool-/Funktionsaufrufe)
- Tool-Schemas im OpenAI-Format für Funktionsaufrufe definieren
- Den Gesprächsablauf mit mehreren Tool-Aufrufen verwalten
- Tool-Aufrufe lokal ausführen und die Ergebnisse an das Modell zurückgeben
- Vor der Verwendung von Tool-Aufrufen die Modellfunktionen überprüfen
- OpenAI-kompatible Clients für Tool-Aufrufe verwenden

**Codebeispiele:**

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Tool-Aufrufe mit Wetter-/und Bevölkerungs-Tools |
| C# | `csharp/ToolCalling.cs` | Tool-Aufrufe mit .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Tool-Aufrufe mit dem OpenAI-Client |

---

### Teil 12: Eine Web-Benutzeroberfläche für den Zava Creative Writer erstellen

**Laboranleitung:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Dem Zava Creative Writer ein browserbasiertes Frontend hinzufügen
- Die gemeinsame Benutzeroberfläche mit Python bereitstellen (FastAPI), JavaScript (Node.js HTTP)und C# (ASP.NET Core)
- Gestreamtes NDJSON im Browser mit der Fetch API und ReadableStream verarbeiten
- Live-Statusanzeigen für Agents und Echtzeit-Streaming von Artikeltext

**Code (gemeinsame Benutzeroberfläche):**

| Datei | Beschreibung |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Seitenlayout |
| `zava-creative-writer-local/ui/style.css` | Formatierung |
| `zava-creative-writer-local/ui/app.js` | Logik zum Lesen des Datenstroms und Aktualisieren des DOM |

**Ergänzungen am Backend:**

| Sprache | Datei | Beschreibung |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Aktualisiert, um die statische Benutzeroberfläche bereitzustellen |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Neuer HTTP-Server als Wrapper für den Orchestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Neues ASP.NET Core-Minimal-API-Projekt |

---

### Teil 13: Workshop abgeschlossen

**Laboranleitung:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Zusammenfassung aller Inhalte, die Sie in den 12 Teilen erstellt haben
- Weitere Ideen zur Erweiterung Ihrer Anwendungen
- Links zu Ressourcen und Dokumentation

---

## Projektstruktur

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

## Ressourcen

| Ressource | Link |
|----------|------|
| Foundry Local-Website | [foundrylocal.ai](https://foundrylocal.ai) |
| Modellkatalog | [foundrylocal.ai/Modelle](https://www.foundrylocal.ai/models) |
| Foundry Local auf GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Einstiegsleitfaden | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK-Referenz | [Microsoft Learn – SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Lizenz

Dieses Projekt ist lizenziert unter der [MIT-Lizenz](../../LICENSE).

---

**Viel Erfolg beim Entwickeln! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->