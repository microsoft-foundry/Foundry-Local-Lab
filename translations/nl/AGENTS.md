# Instructies voor codeeragents

Dit bestand biedt context voor AI-codeeragents (GitHub Copilot, Copilot Workspace, Codex, enz.) die in deze repository werken.

## Projectoverzicht

Dit is een **praktische workshop** voor het bouwen van AI-toepassingen met [Foundry Local](https://foundrylocal.ai) — een lichtgewicht runtime die taalmodellen volledig op het apparaat downloadt, beheert en beschikbaar stelt via een OpenAI-compatibele API. De workshop bevat stapsgewijze labhandleidingen en uitvoerbare codevoorbeelden in Python, JavaScript en C#.

## Structuur van de repository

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

## Taal- en frameworkdetails

### Python
- **Locatie:** `python/`, `zava-creative-writer-local/src/api/`
- **Afhankelijkheden:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Belangrijke pakketten:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Ondersteund workshopbereik:** Python 3.11–3.14 (Vereiste voor de Agent Framework-connector)
- **Uitvoeren:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Locatie:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Afhankelijkheden:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Belangrijke pakketten:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Beide JavaScript-manifesten leggen `foundry-local-sdk` 2.5.0.
- **Modulesysteem:** ES-modules (`.mjs` bestanden vast, `"type": "module"`)
- **Minimale versie:** Node.js 22+
- **Uitvoeren:** `cd javascript && npm install && node foundry-local.mjs`

### C##
- **Locatie:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projectbestanden:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Belangrijke pakketten:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Doel:** .NET 10.0 (voorwaardelijke TFM: `net10.0-windows10.0.26100` op Windows, `net10.0` elders)
- **Uitvoeren:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Codeerconventies

### Algemeen
- Alle codevoorbeelden zijn **zelfstandige voorbeelden in één bestand** — zonder gedeelde hulpprogrammabibliotheken of abstracties.
- Elk voorbeeld kan onafhankelijk worden uitgevoerd nadat de eigen afhankelijkheden zijn geïnstalleerd.
- API-sleutels zijn duidelijk neppe tijdelijke aanduidingen, zoals `"foundry-local"` of `"not-required"`.
- Ontdek de dynamische URL van de lokale service tijdens runtime (`manager.urls[0]` in Python en JavaScript), en voeg vervolgens `/v1` toe voor de OpenAI-client.
- De Foundry Local SDK verzorgt het starten van de service en het ontdekken van het eindpunt; geef de voorkeur aan SDK-patronen boven hardgecodeerde poorten.

### Python
- Gebruik `openai` SDK met `OpenAI(base_url=..., api_key="not-required")`.
- Initialiseer `FoundryLocalManager` met `Configuration` van `foundry_local_sdk`, en gebruik vervolgens `FoundryLocalManager.instance` voor de door de SDK beheerde levenscyclus.
- Streaming: itereer over het `stream` object met `for chunk in stream:`.
- Geen typeannotaties in voorbeeldbestanden (houd voorbeelden beknopt voor workshopdeelnemers).

### JavaScript
- ES-modulesyntaxis: `import ... from "..."`.
- Maak de manager aan met `FoundryLocalManager.create({ appName })`, en haal vervolgens een model op en laad het via `manager.catalog`.
- Gebruik voor native chat `ChatSession`, `Request` en `Item`; verwerk `processStreamingRequest()` met `for await` en verwijder de sessie en manager.
- Het Whisper-voorbeeld gebruikt `AudioSession` en `Item.audioFromUri()`; controleer de geretourneerde `speechResult` tekst.
- Start voor OpenAI-compatibele HTTP-voorbeelden de webservice en gebruik `OpenAI` van `"openai"` met de gevonden URL.
- Top-level `await` wordt overal gebruikt.

### C##
- Nullable ingeschakeld, impliciete using-instructies, .NET 10.
- Gebruik `FoundryLocalManager.CreateAsync()` en `manager.StartWebServiceAsync()` voor de door de SDK beheerde levenscyclus.
- Streaming: `CompleteChatStreaming()` met `foreach (var update in completionUpdates)`.
- De hoofd- `csharp/Program.cs` is een CLI-router die doorstuurt naar statische `RunAsync()` methoden.

### Toolaanroepen
- Ondersteuning voor toolaanroepen verschilt per model en variant; controleer de actuele catalogusmetadata.
- Toolschema's volgen de JSON-indeling voor functieaanroepen van OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Het gesprek volgt een patroon met meerdere beurten: gebruiker → assistant (tool_calls) → tool (resultaten) → assistant (eindantwoord).
- De `tool_call_id` in toolresultaatberichten moeten overeenkomen met de `id` uit de toolaanroep van het model.
- De voorbeelden gebruiken OpenAI-compatibele clients; C## definieert tools met `ChatTool.CreateFunctionTool()`.

### Native SDK-clients
- JavaScript SDK 2.5.0 ondersteunt native `ChatSession` en `AudioSession`. De verouderde directe `ChatClient` en `AudioClient` zijn afgeschaft; `completeStreamingChat()` retourneert een asynchrone iterable.
- Het JavaScript-voorbeeld voor toolaanroepen behoudt OpenAI-compatibel HTTP omdat directe `ChatClient` berichtvalidatie toolaanroepen van assistant met null-inhoud afwijst.
- Native API's verschillen per SDK-versie; gebruik voorbeelden uit de [actuele SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) voor het geïnstalleerde pakket.

### Redeneermodellen
- Redeneermarkeringen zijn modelspecifiek. Raadpleeg de documentatie van het geselecteerde model voordat je ze parseert.

## Labhandleidingen

Labbestanden staan in `labs/` als Markdown. Ze volgen een consistente structuur:
- Afbeelding met logo als kop
- Titel en doelkader
- Overzicht, leerdoelen, vereisten
- Uitleg van concepten met diagrammen
- Genummerde oefeningen met codeblokken en verwachte uitvoer
- Samenvattingstabel, belangrijkste punten, verdere lectuur
- Navigatielink naar het volgende deel

Bij het bewerken van labinhoud:
- Behoud de bestaande Markdown-opmaak en de hiërarchie van secties.
- Geef bij codeblokken de programmeertaal op (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Geef voor shellopdrachten zowel bash- als PowerShell-varianten wanneer het besturingssysteem van belang is.
- Gebruik `> **Note:**`, `> **Tip:**`, en `> **Troubleshooting:**` kaderstijlen.
- Tabellen gebruiken de `| Header | Header |` pipe-indeling.

## Build- en testopdrachten

| Actie | Opdracht |
|--------|---------|
| **Python-voorbeelden** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS-voorbeelden** | `cd javascript && npm install && node <script>.mjs` |
| **C#-# voorbeelden** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C##** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C## (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Diagrammen genereren** | `npx mmdc -i <input>.mmd -o <output>.svg` (vereist root `npm install`) |

## Externe afhankelijkheden

- **Foundry Local CLI** wordt gebruikt voor de CLI-oefeningen (`winget install Microsoft.FoundryLocal` of `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- De optionele **Foundry Local-webservice** stelt een OpenAI-compatibele REST-API beschikbaar op een dynamische poort.
- Er zijn geen cloudservices, API-sleutels of Azure-abonnementen nodig om voorbeelden uit te voeren.
- Deel 10 (aangepaste modellen) vereist daarnaast `onnxruntime-genai` en downloadt modelgewichten van Hugging Face.

## Bestanden die niet moeten worden vastgelegd

De `.gitignore` moet uitsluiten (en doet dat voor de meeste):
- `.venv/` — Python-virtuele omgevingen
- `node_modules/` — npm-afhankelijkheden
- `models/` — gecompileerde ONNX-modeluitvoer (grote binaire bestanden, gegenereerd door Deel 10)
- `cache_dir/` — downloadcache van Hugging Face-modellen
- `.olive-cache/` — werkmap van Microsoft Olive
- `samples/audio/*.wav` — gegenereerde audiovoorbeelden (opnieuw gegenereerd via `python samples/audio/generate_samples.py`)
- Standaard Python-buildartefacten (`__pycache__/`, `*.egg-info/`, `dist/`, enz.)

## Licentie

MIT — zie `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->