# Instruktioner för kodningsagenter

Den här filen ger kontext för AI-kodningsagenter (GitHub Copilot, Copilot Workspace, Codex, etc.) som arbetar i det här arkivet.

## Projektöversikt

Det här är en **praktisk workshop** för att bygga AI-applikationer med [Foundry Local](https://foundrylocal.ai) — en lättviktskörmiljö som laddar ned, hanterar och kör språkmodeller helt på enheten via ett OpenAI-kompatibelt API. Workshopen innehåller stegvisa labbguider och körbara kodexempel i Python, JavaScript och C#.

## Arkivstruktur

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

## Språk- och ramverksdetaljer

### Python
- **Plats:** `python/`, `zava-creative-writer-local/src/api/`
- **Beroenden:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Viktiga paket:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Workshopens versioner som stöds:** Python 3.11–3.14 (Krav för Agent Framework-anslutningen)
- **Kör:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Plats:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Beroenden:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Viktiga paket:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Båda JavaScript-manifesten låser versionen till `foundry-local-sdk` 2.5.0.
- **Modulsystem:** ES-moduler (`.mjs` filer, `"type": "module"`)
- **Minsta version:** Node.js 22+
- **Kör:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Plats:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projektfiler:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Viktiga paket:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Mål:** .NET 10.0 (villkorligt TFM: `net10.0-windows10.0.26100` i Windows, `net10.0` annars)
- **Kör:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Kodningskonventioner

### Allmänt
- Alla kodexempel är **fristående exempel i en enda fil** — inga gemensamma hjälpbibliotek eller abstraktioner.
- Varje exempel körs fristående efter att dess egna beroenden har installerats.
- API-nycklar är tydligt angivna som falska platshållare, till exempel `"foundry-local"` eller `"not-required"`.
- Hitta den dynamiska URL:en för den lokala tjänsten vid körning (`manager.urls[0]` i Python och JavaScript), och lägg sedan till `/v1` för OpenAI-klienten.
- Foundry Local SDK hanterar tjänstens start och identifiering av slutpunkten; föredra SDK-mönster framför hårdkodade portar.

### Python
- Använd `openai` SDK med `OpenAI(base_url=..., api_key="not-required")`.
- Initiera `FoundryLocalManager` med `Configuration` från `foundry_local_sdk`, använd sedan `FoundryLocalManager.instance` för den SDK-hanterade livscykeln.
- Strömning: iterera över `stream` objekt med `for chunk in stream:`.
- Inga typannoteringar i exempelfilerna (håller exemplen koncisa för deltagarna i workshopen).

### JavaScript
- ES-modulsyntax: `import ... from "..."`.
- Skapa hanteraren med `FoundryLocalManager.create({ appName })`, hämta och läs sedan in en modell via `manager.catalog`.
- För inbyggd chatt använder du `ChatSession`, `Request` och `Item`; använd `processStreamingRequest()` med `for await` och stäng sessionen och hanteraren.
- Whisper-exemplet använder `AudioSession` och `Item.audioFromUri()`; granska det returnerade `speechResult` texten.
- För OpenAI-kompatibla HTTP-exempel startar du webbtjänsten och använder `OpenAI` från `"openai"` med den upptäckta URL:en.
- Toppnivå- `await` används genomgående.

### C#
- Nullable är aktiverat, implicit usings och .NET 10.
- Använd `FoundryLocalManager.CreateAsync()` och `manager.StartWebServiceAsync()` för SDK-hanterad livscykel.
- Strömning: `CompleteChatStreaming()` med `foreach (var update in completionUpdates)`.
- Huvud- `csharp/Program.cs` är en CLI-router som skickar anrop vidare till statiska `RunAsync()` metoder.

### Verktygsanrop
- Stödet för verktygsanrop varierar mellan modeller och varianter; kontrollera aktuell katalogmetadata.
- Verktygsscheman följer JSON-formatet för OpenAI-funktionsanrop (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Konversationen följer ett flerstegsmönster: användare → assistent (tool_calls) → verktyg (resultat) → assistentens (slutliga svar).
- Det `tool_call_id` i verktygsresultatmeddelanden måste överensstämma med `id` från modellens verktygsanrop.
- Exemplen använder OpenAI-kompatibla klienter; C# definierar verktyg med `ChatTool.CreateFunctionTool()`.

### Inbyggda SDK-klienter
- JavaScript SDK 2.5.0 stöder inbyggda `ChatSession` och `AudioSession`. Dess äldre direkta `ChatClient` och `AudioClient` är föråldrade; `completeStreamingChat()` returnerar en asynkron itererbar sekvens.
- JavaScript-exemplet med verktygsanrop använder fortfarande OpenAI-kompatibel HTTP eftersom direkt `ChatClient` meddelandevalidering avvisar assistentens verktygsanrop med null-innehåll.
- Inbyggda API:er varierar mellan SDK-versioner; använd exempel från [den aktuella SDK-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) för det installerade paketet.

### Resonerande modeller
- Resoneringsmarkörer är modellspecifika. Kontrollera dokumentationen för den valda modellen innan du tolkar dem.

## Labbguider

Labbfilerna finns i `labs/` som Markdown. De följer en enhetlig struktur:
- Logotypbild i sidhuvudet
- Titel och målbeskrivning
- Översikt, lärandemål, förkunskaper
- Avsnitt med konceptförklaringar och diagram
- Numrerade övningar med kodblock och förväntade utdata
- Sammanfattningstabell, viktiga slutsatser, vidare läsning
- Navigeringslänk till nästa del

När du redigerar labbinnehåll:
- Behåll den befintliga Markdown-formateringen och avsnittshierarkin.
- Kodblock måste ange språk (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Tillhandahåll varianter för både bash och PowerShell för skalkommandon när operativsystemet spelar roll.
- Använd `> **Note:**`, `> **Tip:**`, samt `> **Troubleshooting:**` format för informationsrutor.
- Tabeller använder `| Header | Header |` rörformatet.

## Kommando för bygge och test

| Åtgärd | Kommando |
|--------|---------|
| **Python-exempel** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS-exempel** | `cd javascript && npm install && node <script>.mjs` |
| **C# -exempel** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (webb)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (webb)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generera diagram** | `npx mmdc -i <input>.mmd -o <output>.svg` (kräver root `npm install`) |

## Externa beroenden

- **Foundry Local CLI** används för CLI-övningarna (`winget install Microsoft.FoundryLocal` eller `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK:ts valfria **Foundry Local-webbtjänst** tillhandahåller ett OpenAI-kompatibelt REST API på en dynamisk port.
- Inga molntjänster, API-nycklar eller Azure-prenumerationer krävs för att köra något av exemplen.
- Del 10 (anpassade modeller) kräver dessutom `onnxruntime-genai` och laddar ned modellvikter från Hugging Face.

## Filer som inte bör checkas in

Filen `.gitignore` bör utesluta (och gör det för det mesta):
- `.venv/` — virtuella Python-miljöer
- `node_modules/` — npm-beroenden
- `models/` — kompilerade ONNX-modellutdata (stora binärfiler som genereras av del 10)
- `cache_dir/` — nedladdningscache för Hugging Face-modeller
- `.olive-cache/` — Microsoft Olive-arbetskatalog
- `samples/audio/*.wav` — genererade ljudexempel (återskapas via `python samples/audio/generate_samples.py`)
- Vanliga Python-byggartefakter (`__pycache__/`, `*.egg-info/`, `dist/`, osv.)

## Licens

MIT — se `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->