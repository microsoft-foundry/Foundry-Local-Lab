<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local-workshop – bygg AI-apper på enheten

En praktisk workshop om å kjøre språkmodeller på din egen maskin og bygge intelligente applikasjoner med [Foundry Local](https://foundrylocal.ai) og [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Hva er Foundry Local?** Foundry Local er en lettvektskjøretid som lar deg laste ned, administrere og levere språkmodeller direkte på maskinvaren din. Den tilbyr et **OpenAI-kompatibelt API** slik at alle verktøy eller SDK-er som støtter OpenAI kan koble seg til – ingen skykonto kreves.

### 🌐 Støtte for flere språk

#### Støttes via GitHub Action (Automatisert og alltid oppdatert)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Tradisjonell, Hongkong)](../zh-HK/README.md) | [Kinesisk (Tradisjonell, Macao)](../zh-MO/README.md) | [Kinesisk (Tradisjonell, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tsjekkisk](../cs/README.md) | [Dansk](../da/README.md) | [Nederlandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Gresk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malayisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](./README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasil)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumensk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filippinsk)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrekker du å klone lokalt??**
>
> Dette repositoriet inneholder oversettelser til mer enn 50 språk, noe som øker nedlastingsstørrelsen betydelig. Hvis du vil klone uten oversettelsene, kan du bruke sparse checkout:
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
> Da får du alt du trenger for å gjennomføre kurset, med en mye raskere nedlasting.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Læringsmål

Når du er ferdig med denne workshopen, skal du kunne:

| # | Mål |
|---|-----------|
| 1 | Installere Foundry Local og administrere modeller med CLI |
| 2 | Mestre Foundry Local SDK-API-et for programmatisk modelladministrasjon |
| 3 | Koble til den lokale inferensserveren med# SDK-er |
| 4 | Bygge en løsning for generering med utvidet gjenfinning (RAG) som forankrer svarene i dine egne data |
| 5 | Opprette AI-agenter med vedvarende instruksjoner og personligheter |
| 6 | Orkestrere arbeidsflyter med flere agenter og tilbakemeldingssløyfer |
| 7 | Utforske en produksjonsklar avslutningsapp – Zava Creative Writer |
| 8 | Bygge evalueringsrammeverk med gullstandard-datasett og LLM-som-dommer-poengsetting |
| 9 | Transkribere lyd med Whisper – tale-til-tekst lokalt på enheten med Foundry Local SDK |
| 10 | Kompilere og kjøre egendefinerte modeller eller Hugging Face-modeller med ONNX Runtime GenAI og Foundry Local |
| 11 | La lokale modeller kalle eksterne funksjoner med mønsteret for verktøykall |
| 12 | Bygge et nettleserbasert brukergrensesnitt for Zava Creative Writer med strømming i sanntid |

---

## Forutsetninger

| Krav | Detaljer |
|-------------|---------|
| **Maskinvare** | Kravene varierer etter modell og kjøringsleverandør; sørg for nok minne og diskplass for den valgte varianten. |
| **Operativsystem** | Windows, macOS på Apple Silicon eller støttet Linux. Se [støttede plattformer](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Installer via `winget install Microsoft.FoundryLocal` (Windows) eller `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Se [CLI-referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) og [utgivelser](https://github.com/microsoft/Foundry-Local/releases) for informasjon om installasjonen. |
| **Språkkjøretid** | **Python 3.11–3.14**, **.NET 10 SDK**, eller **Node.js 22+**, avhengig av hvilket spor du velger |
| **Git** | For å klone dette repositoriet |

---

## Kom i gang

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Språk | Hurtigstart |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Workshopdeler

### Del 1: Kom i gang med Foundry Local

**Labveiledning:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Hva Foundry Local er, og hvordan det fungerer
- Installere CLI på Windows og macOS
- Utforske modeller – vise, laste ned og kjøre
- Forstå modellaliaser og dynamiske porter

---

### Del 2: Grundig gjennomgang av Foundry Local SDK

**Labveiledning:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Hvorfor bruke SDK-et i stedet for CLI til applikasjonsutvikling
- Gjeldende SDK-mønstre for Python, JavaScript og C#
- Tjenesteadministrasjon, katalogutforsking og modellens livssyklus (nedlasting, innlasting og lossing)
- Hurtigstartmønstre: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Modellmetadata, aliaser og valg av variant basert på maskinvaren

---

### Del 3: SDK-er og API-er

**Labveiledning:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Koble til Foundry Local fra Python, JavaScript og C#
- Bruke Foundry Local SDK til å administrere tjenesten programmatisk
- Strømming av chatfullføringer via det OpenAI-kompatible API-et
- Referanse over SDK-metoder for hvert språk

**Kodeeksempler:**

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Enkel chatstrømming |
| C# | `csharp/BasicChat.cs` | Chatstrømming med .NET |
| JavaScript | `javascript/foundry-local.mjs` | Chatstrømming med Node.js |

---

### Del 4: Generering med utvidet gjenfinning (RAG)

**Labveiledning:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Hva RAG er, og hvorfor det er viktig
- Bygge en kunnskapsbase i minnet
- Gjenfinning basert på nøkkelordsoverlapp med poengsetting
- Sette sammen forankrede systemmeldinger
- Kjøre en komplett RAG-løsning lokalt på enheten

**Kodeeksempler:**

| Språk | Fil |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Del 5: Bygge AI-agenter

**Labveiledning:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Hva en AI-agent er (sammenlignet med et rått LLM-kall)
- Mønsteret `ChatAgent` og Microsoft Agent Framework
- Systeminstruksjoner, personligheter og samtaler med flere turer
- Strukturert utdata (JSON) fra agenter

**Kodeeksempler:**

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Enkeltagent med Agent Framework |
| C# | `csharp/SingleAgent.cs` | Enkeltagent (ChatAgent-mønster) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Enkeltagent (ChatAgent-mønster) |

---

### Del 6: Arbeidsflyter med flere agenter

**Labveiledning:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Arbeidsflyter med flere agenter: forsker → skribent → redaktør
- Sekvensiell orkestrering og tilbakemeldingssløyfer
- Delt konfigurasjon og strukturerte overleveringer
- Utforme din egen arbeidsflyt med flere agenter

**Kodeeksempler:**

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Arbeidsflyt med tre agenter |
| C# | `csharp/MultiAgent.cs` | Arbeidsflyt med tre agenter |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Arbeidsflyt med tre agenter |

---

### Del 7: Zava Creative Writer – avsluttende applikasjon

**Labveiledning:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- En produksjonslignende app med flere agenter og fire spesialiserte agenter
- Sekvensiell arbeidsflyt med evalueringsstyrte tilbakemeldingssløyfer
- Strømmende utdata, produktsøk i katalogen og strukturerte JSON-overleveringer
- Full implementering i Python (FastAPI), JavaScript (Node.js CLI)og C# (.NET-konsoll)

**Kodeeksempler:**

| Språk | Katalog | Beskrivelse |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI-nettjeneste med orkestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI-applikasjon |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10-konsollapplikasjon |

---

### Del 8: Evalueringsstyrt utvikling

**Labveiledning:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Bygge et systematisk evalueringsrammeverk for AI-agenter ved hjelp av gullstandard-datasett
- Regelbaserte kontroller (lengde, nøkkelorddekning, forbudte uttrykk) + poengsetting med LLM-som-dommer
- Sammenligne instruksjonsvarianter side om side med samlede poengoversikter
- Utvider mønsteret for Zava Editor-agenten fra del 7 til en frakoblet testpakke
- Python, JavaScript og C# spor

**Kodeeksempler:**

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Evalueringsrammeverk |
| C# | `csharp/AgentEvaluation.cs` | Evalueringsrammeverk |
| JavaScript | `javascript/foundry-local-eval.mjs` | Evalueringsrammeverk |

---

### Del 9: Taletranskripsjon med Whisper

**Labveiledning:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Tale-til-tekst-transkripsjon med OpenAI Whisper kjørt lokalt
- Personvern først i lydbehandlingen – lyden forlater aldri enheten din
- Python, JavaScript og C# spor; JavaScript-eksemplet bruker en innebygd `AudioSession`
- Inkluderer eksempel-lydfiler med Zava-tema for praktisk øving

**Kodeeksempler:**

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper-tale-til-tekst |
| C# | `csharp/WhisperTranscription.cs` | Whisper-talegjenkjenning |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper-talegjenkjenning |

> **Merk:** Eksemplene bruker Foundry Local SDK til å laste ned og laste inn en Whisper-modell, og transkriberer deretter ved hjelp av opprinnelige lydøkter eller klienter. Se katalogen for tilgjengelige Whisper-aliaser. Nedlasting av modeller krever internettilgang; inferens kjøres lokalt.

---

### Del 10: Bruk av tilpassede modeller eller Hugging Face-modeller

**Labveiledning:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Kompilering av Hugging Face-modeller til optimalisert ONNX-format med ONNX Runtime GenAI Model Builder
- Maskinvarespesifikk kompilering (CPU, NVIDIA GPU, DirectML, WebGPU) og kvantisering (int4, fp16, bf16)
- Opprette konfigurasjonsfiler for chatmaler i Foundry Local
- Legge kompilerte modeller til i Foundry Local-bufferen
- Kjøre tilpassede modeller via CLI, REST API og OpenAI SDK
- Referanseeksempel: kompilering av Qwen/Qwen3-0.6B fra start til slutt

---

### Del 11: Verktøykall med lokale modeller

**Labveiledning:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Aktivere lokale modeller for å kalle eksterne funksjoner (verktøy/funksjonskall)
- Definere verktøyskjemaer med OpenAI-formatet for funksjonskall
- Håndtere samtaleflyten med flere runder for verktøykall
- Utføre verktøykall lokalt og returnere resultatene til modellen
- Kontrollere modellens funksjoner før du bruker verktøykall
- Bruke OpenAI-kompatible klienter for verktøykall

**Kodeeksempler:**

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Verktøykall med vær/befolkningsverktøy |
| C# | `csharp/ToolCalling.cs` | Verktøykall med .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Verktøykall med OpenAI-klienten |

---

### Del 12: Bygging av et nettgrensesnitt for Zava Creative Writer

**Labveiledning:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Legge til et nettleserbasert grensesnitt for Zava Creative Writer
- Servere det delte grensesnittet fra Python (FastAPI), JavaScript (Node.js HTTP), og C# (ASP.NET Core)
- Lese strømmende NDJSON i nettleseren med Fetch API og ReadableStream
- Direkte statusmerker for agenter og strømming av artikkeltekst i sanntid

**Kode (delt grensesnitt):**

| Fil | Beskrivelse |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Sideoppsett |
| `zava-creative-writer-local/ui/style.css` | Stilsetting |
| `zava-creative-writer-local/ui/app.js` | Logikk for strømmelesing og DOM-oppdatering |

**Tillegg i backend:**

| Språk | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Oppdatert for å servere statisk brukergrensesnitt |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Ny HTTP-server som omslutter orkestratoren |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nytt minimalt API-prosjekt for ASP.NET Core |

---

### Del 13: Workshop fullført

**Labveiledning:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Oppsummering av alt du har bygget gjennom alle de 12 delene
- Flere ideer til hvordan du kan utvide applikasjonene dine
- Lenker til ressurser og dokumentasjon

---

## Prosjektstruktur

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

## Ressurser

| Ressurs | Lenke |
|----------|------|
| Foundry Local-nettstedet | [foundrylocal.ai](https://foundrylocal.ai) |
| Modellkatalog | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local på GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Kom i gang-veiledning | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referanse for Foundry Local SDK | [Microsoft Learn – SDK-referanse](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Lisens

Dette prosjektet er lisensiert under [MIT-lisensen](../../LICENSE).

---

**God bygging! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->