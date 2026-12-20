# Instruktioner til kodningsagenter

Denne fil giver kontekst til AI-kodningsagenter (GitHub Copilot, Copilot Workspace, Codex osv.) som arbejder i dette repository.

## Projektoversigt

Dette er en **praktisk workshop** om at bygge AI-applikationer med [Foundry Local](https://foundrylocal.ai) — et letvægtsruntime, der downloader, administrerer og serverer sprogmodeller udelukkende på enheden via et OpenAI-kompatibelt API. Workshoppen indeholder trinvise laboratorievejledninger og kørbare kodeeksempler i Python, JavaScript og C#.

## Repositorystruktur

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

## Sprog- og frameworkdetaljer

### Python
- **Placering:** `python/`, `zava-creative-writer-local/src/api/`
- **Afhængigheder:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Vigtige pakker:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Workshoppen understøtter:** Python 3.11–3.14 (Krav til Agent Framework-connector)
- **Kør:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Placering:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Afhængigheder:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Vigtige pakker:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Begge JavaScript-manifester fastlåser `foundry-local-sdk` 2.5.0.
- **Modulsystem:** ES-moduler (`.mjs` filer, `"type": "module"`)
- **Mindste version:** Node.js 22+
- **Kør:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Placering:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projektfiler:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Vigtige pakker:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Mål:** .NET 10.0 (betinget TFM: `net10.0-windows10.0.26100` på Windows, `net10.0` andre steder)
- **Kør:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Kodningskonventioner

### Generelt
- Alle kodeeksempler er **selvstændige eksempler i én fil** — uden delte hjælpebiblioteker eller abstraktioner.
- Hvert eksempel kan køres uafhængigt efter installation af dets egne afhængigheder.
- API-nøgler er tydeligt falske pladsholdere, såsom `"foundry-local"` eller `"not-required"`.
- Find den dynamiske lokale tjeneste-URL under kørsel (`manager.urls[0]` i Python og JavaScript), og tilføj derefter `/v1` til OpenAI-klienten.
- Foundry Local SDK håndterer opstart af tjenesten og finder endpointet; foretræk SDK-mønstre frem for hardkodede porte.

### Python
- Brug `openai` SDK'et med `OpenAI(base_url=..., api_key="not-required")`.
- Initialisér `FoundryLocalManager` med `Configuration` fra `foundry_local_sdk`, og brug derefter `FoundryLocalManager.instance` til den SDK-administrerede livscyklus.
- Streaming: gennemløb `stream` objektet med `for chunk in stream:`.
- Ingen typeannoteringer i eksempelfilerne (hold eksemplerne korte for workshopdeltagerne).

### JavaScript
- ES-modulsyntaks: `import ... from "..."`.
- Opret manageren med `FoundryLocalManager.create({ appName })`, og hent og indlæs derefter en model via `manager.catalog`.
- Til native chat skal du bruge `ChatSession`, `Request` og `Item`; brug `processStreamingRequest()` med `for await` og frigør sessionen og manageren.
- Whisper-eksemplet bruger `AudioSession` og `Item.audioFromUri()`; undersøg den returnerede `speechResult` tekst.
- Til OpenAI-kompatible HTTP-eksempler skal du starte webtjenesten og bruge `OpenAI` fra `"openai"` med den fundne URL.
- Topniveau `await` bruges overalt.

### C#
- Nullable er aktiveret, implicit usings, .NET 10.
- Brug `FoundryLocalManager.CreateAsync()` og `manager.StartWebServiceAsync()` til den SDK-administrerede livscyklus.
- Streaming: `CompleteChatStreaming()` med `foreach (var update in completionUpdates)`.
- Den primære `csharp/Program.cs` er en CLI-router, der videresender til statiske `RunAsync()` metoder.

### Værktøjskald
- Understøttelsen af værktøjskald varierer mellem modeller og varianter; kontrollér de aktuelle katalogmetadata.
- Værktøjsskemaer følger JSON-formatet for OpenAI-funktionskald (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Samtalen følger et mønster med flere ture: bruger → assistent (tool_calls) → værktøj (resultater) → assistentens (endelige svar).
- De `tool_call_id` i værktøjsresultatmeddelelser skal stemme overens med `id` fra modellens værktøjskald.
- Eksemplerne bruger OpenAI-kompatible klienter; C# definerer værktøjer med `ChatTool.CreateFunctionTool()`.

### Native SDK-klienter
- JavaScript SDK 2.5.0 understøtter native `ChatSession` og `AudioSession`. Dets ældre direkte `ChatClient` og `AudioClient` er forældede; `completeStreamingChat()` returnerer en asynkron iterabel.
- JavaScript-eksemplet på værktøjskald bruger fortsat OpenAI-kompatibel HTTP, fordi direkte `ChatClient` meddelelsesvalidering afviser assistentens værktøjskald med null-indhold.
- Native API'er varierer mellem SDK-versioner; brug eksempler fra [den aktuelle SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for den installerede pakke.

### Reasoning-modeller
- Reasoning-markører er modelspecifikke. Se dokumentationen til den valgte model, før du fortolker dem.

## Laboratorievejledninger

Laboratoriefilerne findes i `labs/` som Markdown. De følger en ensartet struktur:
- Logobillede i sidehovedet
- Titel og målbeskrivelse
- Oversigt, læringsmål, forudsætninger
- Afsnit med konceptforklaringer og diagrammer
- Nummererede øvelser med kodeblokke og forventet output
- Oversigtstabel, vigtigste pointer, yderligere læsning
- Navigationslink til næste del

Når du redigerer laboratorieindhold:
- Bevar den eksisterende Markdown-formateringsstil og sektionshierarki.
- Kodeblokke skal angive sproget (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Angiv både bash- og PowerShell-varianter af shellkommandoer, hvor operativsystemet har betydning.
- Brug `> **Note:**`, `> **Tip:**`, og `> **Troubleshooting:**` beskedboksformater.
- Tabeller bruger `| Header | Header |` pipe-formatet.

## Kommandoer til bygning og test

| Handling | Kommando |
|--------|---------|
| **Python-eksempler** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS-eksempler** | `cd javascript && npm install && node <script>.mjs` |
| **C# -eksempler** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generér diagrammer** | `npx mmdc -i <input>.mmd -o <output>.svg` (kræver root `npm install`) |

## Eksterne afhængigheder

- **Foundry Local CLI** bruges til CLI-øvelserne (`winget install Microsoft.FoundryLocal` eller `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK'ets valgfrie **Foundry Local-webtjeneste** udstiller et OpenAI-kompatibelt REST API på en dynamisk port.
- Der kræves ingen cloudtjenester, API-nøgler eller Azure-abonnementer for at køre nogen af eksemplerne.
- Del 10 (brugerdefinerede modeller) kræver desuden `onnxruntime-genai` og downloader modelvægte fra Hugging Face.

## Filer, der ikke bør committes

Filen `.gitignore` bør udelukke (og gør det for det meste):
- `.venv/` — virtuelle Python-miljøer
- `node_modules/` — npm-afhængigheder
- `models/` — kompileret ONNX-modeloutput (store binære filer, der genereres af del 10)
- `cache_dir/` — Hugging Face-cache til modeldownloads
- `.olive-cache/` — Microsoft Olive-arbejdsmappe
- `samples/audio/*.wav` — genererede lydeksempler (genereres igen via `python samples/audio/generate_samples.py`)
- Standardartefakter fra Python-bygning (`__pycache__/`, `*.egg-info/`, `dist/`, osv.)

## Licens

MIT — se `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->