<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local-workshop – byg AI-apps på enheden

En praktisk workshop i at køre sprogmodeller på din egen maskine og bygge intelligente applikationer med [Foundry Local](https://foundrylocal.ai) og [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Hvad er Foundry Local?** Foundry Local er en letvægtsruntime, der gør det muligt at downloade, administrere og betjene sprogmodeller udelukkende på din egen hardware. Den eksponerer et **OpenAI-kompatibelt API** så alle værktøjer eller SDK'er, der understøtter OpenAI, kan oprette forbindelse – uden at der kræves en cloudkonto.

### 🌐 Understøttelse af flere sprog

#### Understøttet via GitHub Action (Automatiseret og altid opdateret)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisk](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarsk](../bg/README.md) | [Burmesisk (Myanmar)](../my/README.md) | [Kinesisk (Forenklet)](../zh-CN/README.md) | [Kinesisk (Traditionelt, Hongkong)](../zh-HK/README.md) | [Kinesisk (Traditionelt, Macao)](../zh-MO/README.md) | [Kinesisk (Traditionelt, Taiwan)](../zh-TW/README.md) | [Kroatisk](../hr/README.md) | [Tjekkisk](../cs/README.md) | [Dansk](./README.md) | [Hollandsk](../nl/README.md) | [Estisk](../et/README.md) | [Finsk](../fi/README.md) | [Fransk](../fr/README.md) | [Tysk](../de/README.md) | [Græsk](../el/README.md) | [Hebraisk](../he/README.md) | [Hindi](../hi/README.md) | [Ungarsk](../hu/README.md) | [Indonesisk](../id/README.md) | [Italiensk](../it/README.md) | [Japansk](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreansk](../ko/README.md) | [Litauisk](../lt/README.md) | [Malajisk](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalesisk](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norsk](../no/README.md) | [Persisk (Farsi)](../fa/README.md) | [Polsk](../pl/README.md) | [Portugisisk (Brasilien)](../pt-BR/README.md) | [Portugisisk (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumænsk](../ro/README.md) | [Russisk](../ru/README.md) | [Serbisk (Kyrillisk)](../sr/README.md) | [Slovakisk](../sk/README.md) | [Slovensk](../sl/README.md) | [Spansk](../es/README.md) | [Swahili](../sw/README.md) | [Svensk](../sv/README.md) | [Tagalog (Filippinsk)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Tyrkisk](../tr/README.md) | [Ukrainsk](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesisk](../vi/README.md)

> **Foretrækker du at klone lokalt?**
>
> Dette repository indeholder oversættelser til mere end 50 sprog, hvilket øger downloadstørrelsen betydeligt. Hvis du vil klone uden oversættelser, skal du bruge sparse checkout:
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
> Så får du alt, hvad du skal bruge for at gennemføre kurset, med en meget hurtigere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Læringsmål

Når du er færdig med denne workshop, vil du kunne:

| # | Mål |
|---|-----------|
| 1 | Installere Foundry Local og administrere modeller med CLI'en |
| 2 | Mestre Foundry Local SDK API'et til programmatisk modeladministration |
| 3 | Oprette forbindelse til den lokale inferensserver ved hjælp af Python-, JavaScript- og C# SDK'er |
| 4 | Bygge en pipeline til Retrieval-Augmented Generation (RAG) der forankrer svar i dine egne data |
| 5 | Oprette AI-agenter med vedvarende instruktioner og personaer |
| 6 | Orkestrere workflows med flere agenter og feedbacksløjfer |
| 7 | Udforske en produktionsklar afsluttende app – Zava Creative Writer |
| 8 | Bygge evalueringsrammer med gulddatasæt og LLM-as-judge-scorer |
| 9 | Transskribere lyd med Whisper – tale-til-tekst på enheden ved hjælp af Foundry Local SDK |
| 10 | Kompilere og køre brugerdefinerede modeller eller Hugging Face-modeller med ONNX Runtime GenAI og Foundry Local |
| 11 | Gøre det muligt for lokale modeller at kalde eksterne funktioner med mønstret for værktøjskald |
| 12 | Bygge en browserbaseret brugergrænseflade til Zava Creative Writer med streaming i realtid |

---

## Forudsætninger

| Krav | Detaljer |
|-------------|---------|
| **Hardware** | Kravene varierer efter model og eksekveringsudbyder; sørg for tilstrækkelig hukommelse og diskplads til den valgte variant. |
| **Operativsystem** | Windows, macOS på Apple Silicon eller en understøttet Linux-distribution. Se [understøttede platforme](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Installer via `winget install Microsoft.FoundryLocal` (Windows) eller `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Se [CLI-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) og [udgivelser](https://github.com/microsoft/Foundry-Local/releases) for installationsoplysninger. |
| **Sprogruntime** | **Python 3.11–3.14**, **.NET 10 SDK**, eller **Node.js 22+**, afhængigt af det valgte forløb |
| **Git** | Til kloning af dette repository |

---

## Kom godt i gang

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Sprog | Hurtig start |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Workshopdele

### Del 1: Kom godt i gang med Foundry Local

**Labvejledning:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Hvad Foundry Local er, og hvordan det fungerer
- Installation af CLI på Windows og macOS
- Udforskning af modeller – visning, download og kørsel
- Forståelse af modelaliasser og dynamiske porte

---

### Del 2: Fordybelse i Foundry Local SDK

**Labvejledning:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Hvorfor bruge SDK'et frem for CLI'en til applikationsudvikling
- Aktuelle SDK-mønstre for Python, JavaScript og C#
- Administration af tjenesten, kataloggennemsyn og modellivscyklus (download, indlæsning, aflæsning)
- Hurtigstartmønstre: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Modelmetadata, aliasser og valg af hardwareafhængig variant

---

### Del 3: SDK'er og API'er

**Labvejledning:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Oprettelse af forbindelse til Foundry Local fra Python, JavaScript og C#
- Brug af Foundry Local SDK til programmatisk administration af tjenesten
- Streaming af chatfuldførelser via det OpenAI-kompatible API
- SDK-metodereference for hvert sprog

**Kodeeksempler:**

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Grundlæggende streamingchat |
| C# | `csharp/BasicChat.cs` | Streamingchat med .NET |
| JavaScript | `javascript/foundry-local.mjs` | Streamingchat med Node.js |

---

### Del 4: Retrieval-Augmented Generation (RAG)

**Labvejledning:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Hvad RAG er, og hvorfor det er vigtigt
- Opbygning af en vidensbase i hukommelsen
- Hentning baseret på nøgleordsoverlap med scoring
- Sammensætning af forankrede systemprompter
- Kørsel af en komplet RAG-pipeline på enheden

**Kodeeksempler:**

| Sprog | Fil |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Del 5: Opbygning af AI-agenter

**Labvejledning:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Hvad en AI-agent er (sammenlignet med et råt LLM-kald)
- Mønstret `ChatAgent` og Microsoft Agent Framework
- Systeminstruktioner, personaer og samtaler med flere ture
- Struktureret output (JSON) fra agenter

**Kodeeksempler:**

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Enkelt agent med Agent Framework |
| C# | `csharp/SingleAgent.cs` | Enkelt agent (ChatAgent-mønster) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Enkelt agent (ChatAgent-mønster) |

---

### Del 6: Workflows med flere agenter

**Labvejledning:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipelines med flere agenter: Researcher → Writer → Editor
- Sekventiel orkestrering og feedbacksløjfer
- Delt konfiguration og strukturerede overleveringer
- Design af dit eget workflow med flere agenter

**Kodeeksempler:**

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline med tre agenter |
| C# | `csharp/MultiAgent.cs` | Pipeline med tre agenter |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline med tre agenter |

---

### Del 7: Zava Creative Writer – afsluttende applikation

**Labvejledning:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- En app med fire specialiserede agenter, udviklet efter produktionsmæssige principper
- Sekventiel pipeline med feedbacksløjfer styret af evaluator
- Streamingoutput, søgning i produktkatalog og strukturerede JSON-overleveringer
- Komplet implementering i Python (FastAPI), JavaScript (Node.js CLI), og C# (.NET-konsol)

**Kodeeksempler:**

| Sprog | Mappe | Beskrivelse |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI-webtjeneste med orkestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI-applikation |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10-konsolapplikation |

---

### Del 8: Evalueringsdrevet udvikling

**Labvejledning:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Byg en systematisk evalueringsramme for AI-agenter ved hjælp af gulddatasæt
- Regelbaserede kontroller (længde, nøgleordsdækning, forbudte termer) + LLM-as-judge-scoring
- Sammenligning af promptvarianter side om side med samlede scorekort
- Udvider Zava Editor-agentmønstret fra del 7 til en offline-testpakke
- Python-, JavaScript- og C# forløb

**Kodeeksempler:**

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Evalueringsramme |
| C# | `csharp/AgentEvaluation.cs` | Evalueringsramme |
| JavaScript | `javascript/foundry-local-eval.mjs` | Evalueringsramme |

---

### Del 9: Taletransskription med Whisper

**Labvejledning:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Tale-til-tekst-transskription med OpenAI Whisper, der kører lokalt
- Privatlivsfokuseret lydbehandling – lyden forlader aldrig din enhed
- Python-, JavaScript- og C# forløb; JavaScript-eksemplet bruger en indbygget `AudioSession`
- Indeholder lydfiler med Zava-tema til praktiske øvelser

**Kodeeksempler:**

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper-taletransskription |
| C# | `csharp/WhisperTranscription.cs` | Whisper-stemmetransskription |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper-stemmetransskription |

> **Bemærk:** Eksemplerne bruger Foundry Local SDK til at downloade og indlæse en Whisper-model og derefter transskribere ved hjælp af indbyggede lydsessioner eller klienter. Se kataloget for tilgængelige Whisper-aliaser. Modeldownloads kræver internetadgang; inferens køres lokalt.

---

### Del 10: Brug af brugerdefinerede modeller eller Hugging Face-modeller

**Laboratorievejledning:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Kompilering af Hugging Face-modeller til optimeret ONNX-format ved hjælp af ONNX Runtime GenAI-modelbyggeren
- Hardwareafhængig kompilering (CPU, NVIDIA GPU, DirectML, WebGPU) og kvantisering (int4, fp16, bf16)
- Oprettelse af chat-skabelonkonfigurationsfiler til Foundry Local
- Tilføjelse af kompilerede modeller til Foundry Local-cachen
- Kørsel af brugerdefinerede modeller via CLI, REST API og OpenAI SDK
- Referenceeksempel: kompilering af/Qwen3-0.6B fra start til slut

---

### Del 11: Værktøjskald med lokale modeller

**Laboratorievejledning:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Gør det muligt for lokale modeller at kalde eksterne funktioner (værktøjs-/funktionskald)
- Definér værktøjsskemaer ved hjælp af OpenAI-formatet til funktionskald
- Håndter samtaleforløbet med værktøjskald over flere omgange
- Udfør værktøjskald lokalt, og returnér resultaterne til modellen
- Kontrollér modellens funktioner, før du bruger værktøjskald
- Brug OpenAI-kompatible klienter til værktøjskald

**Kodeeksempler:**

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Værktøjskald med vejr-/og befolkningstalværktøjer |
| C# | `csharp/ToolCalling.cs` | Værktøjskald med .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Værktøjskald med OpenAI-klienten |

---

### Del 12: Opbygning af en webbrugergrænseflade til Zava Creative Writer

**Laboratorievejledning:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Tilføj en browserbaseret grænseflade til Zava Creative Writer
- Servér den delte brugergrænseflade fra Python (FastAPI), JavaScript (Node.js HTTP), og C# (ASP.NET Core)
- Brug streaming af NDJSON i browseren med Fetch API og ReadableStream
- Live statusmærker for agenter og streaming af artikeltekst i realtid

**Kode (delt brugergrænseflade):**

| Fil | Beskrivelse |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Sidelayout |
| `zava-creative-writer-local/ui/style.css` | Typografi |
| `zava-creative-writer-local/ui/app.js` | Logik til læsning af stream og opdatering af DOM |

**Backend-tilføjelser:**

| Sprog | Fil | Beskrivelse |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Opdateret til at servere statisk brugergrænseflade |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Ny HTTP-server, der omslutter orkestratoren |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nyt ASP.NET Core-minimal API-projekt |

---

### Del 13: Workshoppen er fuldført

**Laboratorievejledning:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Opsummering af alt det, du har bygget i løbet af alle 12 dele
- Flere idéer til at udvide dine programmer
- Links til ressourcer og dokumentation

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

## Ressourcer

| Ressource | Link |
|----------|------|
| Foundry Local-websted | [foundrylocal.ai](https://foundrylocal.ai) |
| Modelkatalog | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local på GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Kom godt i gang-vejledning | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK-reference | [Microsoft Learn – SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licens

Dette projekt er licenseret under [MIT-licensen](../../LICENSE).

---

**God fornøjelse med udviklingen! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->