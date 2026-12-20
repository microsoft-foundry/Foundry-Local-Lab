# Instruksjoner for kodeagenter

Denne filen gir kontekst for AI-kodeagenter (GitHub Copilot, Copilot Workspace, Codex osv.) som arbeider i dette repositoriet.

## Prosjektoversikt

Dette er en **praktisk workshop** for å bygge AI-applikasjoner med [Foundry Local](https://foundrylocal.ai) — en lettvekts kjøretidsplattform som laster ned, administrerer og kjører språkmodeller helt lokalt på enheten via et OpenAI-kompatibelt API. Workshopen inneholder trinnvise laboratorieveiledninger og kjørbare kodeeksempler i Python, JavaScript og C#.

## Lagerstruktur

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

## Detaljer om språk og rammeverk

### Python
- **Plassering:** `python/`, `zava-creative-writer-local/src/api/`
- **Avhengigheter:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Viktige pakker:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Støttet versjonsområde for workshopen:** Python 3.11–3.14 (Krav til Agent Framework-kobling)
- **Kjør:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Plassering:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Avhengigheter:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Viktige pakker:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Begge JavaScript-manifestene låser `foundry-local-sdk` 2.5.0.
- **Modulsystem:** ES-moduler (`.mjs` -filer, `"type": "module"`)
- **Minsteversjon:** Node.js 22+
- **Kjør:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Plassering:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Prosjektfiler:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Viktige pakker:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Mål:** .NET 10.0 (betinget TFM: `net10.0-windows10.0.26100` på Windows, `net10.0` ellers)
- **Kjør:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Kodestandarder

### Generelt
- Alle kodeeksemplene er **selvstendige eksempler i én fil** — uten delte verktøybiblioteker eller abstraksjoner.
- Hvert eksempel kan kjøres uavhengig etter at de tilhørende avhengighetene er installert.
- API-nøkler er tydelig falske plassholdere, for eksempel `"foundry-local"` eller `"not-required"`.
- Finn den dynamiske URL-adressen til den lokale tjenesten ved kjøring (`manager.urls[0]` i Python og JavaScript), og legg deretter til `/v1` for OpenAI-klienten.
- Foundry Local SDK håndterer oppstart av tjenesten og oppdagelse av endepunktet; foretrekk SDK-mønstre fremfor hardkodede porter.

### Python
- Bruk `openai` SDK med `OpenAI(base_url=..., api_key="not-required")`.
- Initialiser `FoundryLocalManager` med `Configuration` fra `foundry_local_sdk`, og bruk deretter `FoundryLocalManager.instance` for livssyklusen som SDK-et administrerer.
- Strømming: iterer over `stream` objektet med `for chunk in stream:`.
- Ingen typeannotasjoner i eksempelfilene (hold eksemplene korte for deltakerne på workshopen).

### JavaScript
- ES-modulsyntaks: `import ... from "..."`.
- Opprett behandleren med `FoundryLocalManager.create({ appName })`, og hent og last deretter inn en modell via `manager.catalog`.
- For innebygd chat bruker du `ChatSession`, `Request` og `Item`; bruk `processStreamingRequest()` med `for await` og frigjør sesjonen og behandleren.
- Whisper-eksemplet bruker `AudioSession` og `Item.audioFromUri()`; undersøk den returnerte `speechResult` teksten.
- For OpenAI-kompatible HTTP-eksempler starter du nettjenesten og bruker `OpenAI` fra `"openai"` med den oppdagede URL-adressen.
- Toppnivå `await` brukes gjennomgående.

### C#
- Nullverdier aktivert, implisitte using-direktiver, .NET 10.
- Bruk `FoundryLocalManager.CreateAsync()` og `manager.StartWebServiceAsync()` for livssyklusen som SDK-et administrerer.
- Strømming: `CompleteChatStreaming()` med `foreach (var update in completionUpdates)`.
- Hoved- `csharp/Program.cs` er en CLI-ruter som sender forespørsler videre til statiske `RunAsync()` metoder.

### Verktøykall
- Støtte for verktøykall varierer mellom modeller og varianter; sjekk metadataene i den gjeldende katalogen.
- Verktøyskjemaer følger JSON-formatet for OpenAI-funksjonskall (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Samtalen følger et mønster med flere turer: bruker → assistent (tool_calls) → verktøy (resultater) → assistent (endelig svar).
- Den `tool_call_id` i verktøyresultatmeldingene må samsvare med `id` fra modellens verktøykall.
- Eksemplene bruker OpenAI-kompatible klienter; C# definerer verktøy med `ChatTool.CreateFunctionTool()`.

### Klienter for innebygd SDK
- JavaScript SDK 2.5.0 støtter innebygd `ChatSession` og `AudioSession`. Den eldre direkte `ChatClient` og `AudioClient` er foreldet; `completeStreamingChat()` returnerer en asynkron itererbar verdi.
- JavaScript-eksemplet på verktøykall beholder OpenAI-kompatibel HTTP fordi direkte `ChatClient` meldingsvalidering avviser assistentverktøykall med nullinnhold.
- Innebygde API-er varierer mellom SDK-versjoner; bruk eksempler fra [den gjeldende SDK-referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for den installerte pakken.

### Resonneringsmodeller
- Resonneringsmarkører er modellspesifikke. Se dokumentasjonen for den valgte modellen før du analyserer dem.

## Laboratorieveiledninger

Laboratoriefilene ligger i `labs/` som Markdown. De følger en konsekvent struktur:
- Logobilde i toppteksten
- Tittel og målbeskrivelse
- Oversikt, læringsmål, forutsetninger
- Konseptforklaringer med diagrammer
- Nummererte øvelser med kodeblokker og forventet utdata
- Sammendragstabell, viktigste punkter, videre lesning
- Navigasjonslenke til neste del

Når du redigerer laboratorieinnhold:
- Behold den eksisterende Markdown-formateringen og seksjonshierarkiet.
- Kodeblokker må angi språk (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Ta med både bash- og PowerShell-varianter for skallkommandoer når operativsystemet har betydning.
- Bruk `> **Note:**`, `> **Tip:**`, og `> **Troubleshooting:**` stiler for infobokser.
- Tabeller bruker `| Header | Header |` pipe-formatet.

## Kommandoer for bygging og testing

| Handling | Kommando |
|--------|---------|
| **Python-eksempler** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS-eksempler** | `cd javascript && npm install && node <script>.mjs` |
| **C# -eksempler** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (nett)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (nett)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generer diagrammer** | `npx mmdc -i <input>.mmd -o <output>.svg` (krever root `npm install`) |

## Eksterne avhengigheter

- **Foundry Local CLI** brukes til CLI-øvelsene (`winget install Microsoft.FoundryLocal` eller `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK-ets valgfrie **Foundry Local-nettjeneste** eksponerer et OpenAI-kompatibelt REST-API på en dynamisk port.
- Det kreves ingen skytjenester, API-nøkler eller Azure-abonnementer for å kjøre noen av eksemplene.
- Del 10 (egendefinerte modeller) krever i tillegg `onnxruntime-genai` og laster ned modellvekter fra Hugging Face.

## Filer som ikke skal sjekkes inn

Den `.gitignore` bør utelate (og gjør det for de fleste):
- `.venv/` — virtuelle Python-miljøer
- `node_modules/` — npm-avhengigheter
- `models/` — kompilert ONNX-modellutdata (store binærfiler, generert av del 10)
- `cache_dir/` — hurtigbuffer for nedlastinger fra Hugging Face
- `.olive-cache/` — arbeidskatalog for Microsoft Olive
- `samples/audio/*.wav` — genererte lydprøver (genereres på nytt via `python samples/audio/generate_samples.py`)
- Vanlige Python-byggartefakter (`__pycache__/`, `*.egg-info/`, `dist/`, osv.)

## Lisens

MIT — se `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->