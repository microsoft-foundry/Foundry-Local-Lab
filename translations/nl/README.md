<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local-workshop - AI-apps op het apparaat bouwen

Een praktische workshop over het uitvoeren van taalmodellen op je eigen computer en het bouwen van intelligente toepassingen met [Foundry Local](https://foundrylocal.ai) en het [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Wat is Foundry Local?** Foundry Local is een lichtgewicht runtime waarmee je taalmodellen volledig op je eigen hardware kunt downloaden, beheren en beschikbaar stellen. Het biedt een **OpenAI-compatibele API** zodat elke tool of SDK die met OpenAI overweg kan, verbinding kan maken - er is geen cloudaccount nodig.

### 🌐 Meertalige ondersteuning

#### Ondersteund via GitHub Action (Geautomatiseerd en altijd up-to-date)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabisch](../ar/README.md) | [Bengaals](../bn/README.md) | [Bulgaars](../bg/README.md) | [Birmaans (Myanmar)](../my/README.md) | [Chinees (Vereenvoudigd)](../zh-CN/README.md) | [Chinees (Traditioneel, Hongkong)](../zh-HK/README.md) | [Chinees (Traditioneel, Macau)](../zh-MO/README.md) | [Chinees (Traditioneel, Taiwan)](../zh-TW/README.md) | [Kroatisch](../hr/README.md) | [Tsjechisch](../cs/README.md) | [Deens](../da/README.md) | [Nederlands](./README.md) | [Ests](../et/README.md) | [Fins](../fi/README.md) | [Frans](../fr/README.md) | [Duits](../de/README.md) | [Grieks](../el/README.md) | [Hebreeuws](../he/README.md) | [Hindi](../hi/README.md) | [Hongaars](../hu/README.md) | [Indonesisch](../id/README.md) | [Italiaans](../it/README.md) | [Japans](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreaans](../ko/README.md) | [Litouws](../lt/README.md) | [Maleis](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepalees](../ne/README.md) | [Nigeriaans Pidgin](../pcm/README.md) | [Noors](../no/README.md) | [Perzisch (Farsi)](../fa/README.md) | [Pools](../pl/README.md) | [Portugees (Brazilië)](../pt-BR/README.md) | [Portugees (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Roemeens](../ro/README.md) | [Russisch](../ru/README.md) | [Servisch (Cyrillisch)](../sr/README.md) | [Slowaaks](../sk/README.md) | [Sloveens](../sl/README.md) | [Spaans](../es/README.md) | [Swahili](../sw/README.md) | [Zweeds](../sv/README.md) | [Tagalog (Filipijns)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turks](../tr/README.md) | [Oekraïens](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamees](../vi/README.md)

> **Liever lokaal klonen?**
>
> Deze repository bevat vertalingen in meer dan 50 talen, waardoor de download aanzienlijk groter wordt. Gebruik sparse checkout om zonder vertalingen te klonen:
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
> Zo krijg je alles wat je nodig hebt om de cursus te volgen, met een veel snellere download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Leerdoelen

Na deze workshop kun je:

| # | Doelstelling |
|---|-----------|
| 1 | Foundry Local installeren en modellen beheren met de CLI |
| 2 | De Foundry Local SDK-API beheersen voor programmatisch modelbeheer |
| 3 | Verbinding maken met de lokale inferentieserver via de Python-, JavaScript- en C# SDK's |
| 4 | Een Retrieval-Augmented Generation (RAG) pipeline bouwen die antwoorden baseert op je eigen gegevens |
| 5 | AI-agents maken met blijvende instructies en persona's |
| 6 | Workflows met meerdere agents orkestreren met feedbacklussen |
| 7 | Een productieklare eindopdracht verkennen - de Zava Creative Writer |
| 8 | Evaluatieframeworks bouwen met gouden datasets en LLM-as-judge-beoordeling |
| 9 | Audio transcriberen met Whisper - spraak-naar-tekst op het apparaat met de Foundry Local SDK |
| 10 | Aangepaste modellen of modellen van Hugging Face compileren en uitvoeren met ONNX Runtime GenAI en Foundry Local |
| 11 | Lokale modellen externe functies laten aanroepen met het patroon voor toolaanroepen |
| 12 | Een browserinterface bouwen voor de Zava Creative Writer met realtime streaming |

---

## Vereisten

| Vereiste | Details |
|-------------|---------|
| **Hardware** | De vereisten verschillen per model en uitvoeringsprovider; zorg voor voldoende geheugen en schijfruimte voor de geselecteerde variant. |
| **Besturingssysteem** | Windows, macOS op Apple silicon of een ondersteunde Linux-distributie. Zie [ondersteunde platforms](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Installeren via `winget install Microsoft.FoundryLocal` (Windows) of `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Zie de [CLI-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) en [releases](https://github.com/microsoft/Foundry-Local/releases) voor installatie-instructies. |
| **Programmeertaalruntime** | **Python 3.11–3.14**, **.NET 10 SDK**, of **Node.js 22+**, afhankelijk van het gekozen leertraject |
| **Git** | Om deze repository te klonen |

---

## Aan de slag

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Taal | Snel aan de slag |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Workshoponderdelen

### Deel 1: Aan de slag met Foundry Local

**Practicumhandleiding:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Wat Foundry Local is en hoe het werkt
- De CLI installeren op Windows en macOS
- Modellen verkennen - weergeven, downloaden en uitvoeren
- Modelaliassen en dynamische poorten begrijpen

---

### Deel 2: Een diepgaande verkenning van de Foundry Local SDK

**Practicumhandleiding:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Waarom je voor applicatieontwikkeling de SDK gebruikt in plaats van de CLI
- Huidige SDK-patronen voor Python, JavaScript en C#
- Servicebeheer, catalogus doorbladeren, levenscyclus van modellen (downloaden, laden, ontladen)
- Snelstartpatronen: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Modelmetagegevens, aliassen en selectie van hardwareafhankelijke varianten

---

### Deel 3: SDK's en API's

**Practicumhandleiding:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Verbinding maken met Foundry Local vanuit Python, JavaScript en C#
- De Foundry Local SDK gebruiken om de service programmatisch te beheren
- Chatvoltooiingen streamen via de OpenAI-compatibele API
- Naslaginformatie over SDK-methoden voor elke taal

**Codevoorbeelden:**

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Eenvoudige streamingchat |
| C# | `csharp/BasicChat.cs` | Streamingchat met .NET |
| JavaScript | `javascript/foundry-local.mjs` | Streamingchat met Node.js |

---

### Deel 4: Retrieval-Augmented Generation (RAG)

**Practicumhandleiding:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Wat RAG is en waarom het belangrijk is
- Een kennisbank in het geheugen bouwen
- Ophalen op basis van overlappende trefwoorden met scores
- Gegronde systeemprompts samenstellen
- Een volledige RAG-pipeline op het apparaat uitvoeren

**Codevoorbeelden:**

| Taal | Bestand |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Deel 5: AI-agents bouwen

**Practicumhandleiding:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Wat een AI-agent is (ten opzichte van een onbewerkte LLM-aanroep)
- Het `ChatAgent` -patroon en het Microsoft Agent Framework
- Systeeminstructies, persona's en gesprekken met meerdere beurten
- Gestructureerde uitvoer (JSON) van agents

**Codevoorbeelden:**

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Eén agent met Agent Framework |
| C# | `csharp/SingleAgent.cs` | Eén agent (ChatAgent-patroon) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Eén agent (ChatAgent-patroon) |

---

### Deel 6: Workflows met meerdere agents

**Practicumhandleiding:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipelines met meerdere agents: onderzoeker → schrijver → redacteur
- Sequentiële orkestratie en feedbacklussen
- Gedeelde configuratie en gestructureerde overdrachten
- Je eigen workflow met meerdere agents ontwerpen

**Codevoorbeelden:**

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline met drie agents |
| C# | `csharp/MultiAgent.cs` | Pipeline met drie agents |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline met drie agents |

---

### Deel 7: Zava Creative Writer - Eindproject

**Practicumhandleiding:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Een productieachtige app met meerdere agents en 4 gespecialiseerde agents
- Sequentiële pipeline met door evaluatoren gestuurde feedbacklussen
- Streaminguitvoer, zoeken in de productcatalogus, gestructureerde JSON-overdrachten
- Volledige implementatie in Python (FastAPI), JavaScript (Node.js CLI)en C# (.NET-console)

**Codevoorbeelden:**

| Taal | Map | Beschrijving |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI-webservice met orchestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI-toepassing |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10-consoletoepassing |

---

### Deel 8: Ontwikkeling op basis van evaluatie

**Practicumhandleiding:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Een systematisch evaluatieframework voor AI-agents bouwen met gouden datasets
- Op regels gebaseerde controles (lengte, dekking van trefwoorden, verboden termen) + LLM-as-judge-beoordeling
- Prompts naast elkaar vergelijken met geaggregeerde scorekaarten
- Breidt het patroon van de Zava Editor-agent uit deel 7 uit tot een offline testsuite
- Python-, JavaScript- en C# leertrajecten

**Codevoorbeelden:**

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Evaluatieframework |
| C# | `csharp/AgentEvaluation.cs` | Evaluatieframework |
| JavaScript | `javascript/foundry-local-eval.mjs` | Evaluatieframework |

---

### Deel 9: Spraaktranscriptie met Whisper

**Practicumhandleiding:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Spraak-naar-teksttranscriptie met OpenAI Whisper, lokaal uitgevoerd
- Privacygerichte audioverwerking - audio verlaat nooit je apparaat
- Python-, JavaScript- en C# leertrajecten; het JavaScript-voorbeeld gebruikt een native `AudioSession`
- Bevat voorbeeld-audiobestanden met Zava-thema om zelf mee te oefenen

**Codevoorbeelden:**

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper-spraaktranscriptie |
| C# | `csharp/WhisperTranscription.cs` | Whisper-spraaktranscriptie |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper-spraaktranscriptie |

> **Opmerking:** De voorbeelden gebruiken de Foundry Local SDK om een Whisper-model te downloaden en te laden, en transcriberen vervolgens met native audiosessies of clients. Raadpleeg de catalogus voor beschikbare Whisper-aliassen. Voor het downloaden van modellen is internettoegang vereist; inferentie wordt lokaal uitgevoerd.

---

### Deel 10: Aangepaste of Hugging Face-modellen gebruiken

**Labhandleiding:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Hugging Face-modellen compileren naar geoptimaliseerde ONNX-indeling met de ONNX Runtime GenAI-modelbuilder
- Compilatie voor specifieke hardware (CPU, NVIDIA GPU, DirectML, WebGPU) en kwantisering (int4, fp16, bf16)
- Configuratiebestanden voor chatsjablonen maken voor Foundry Local
- Gecompileerde modellen toevoegen aan de Foundry Local-cache
- Aangepaste modellen uitvoeren via de CLI, REST API en OpenAI SDK
- Referentievoorbeeld: Qwen compileren/Qwen3-0.6B van begin tot eind

---

### Deel 11: Toolaanroepen met lokale modellen

**Labhandleiding:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Lokale modellen externe functies laten aanroepen (tool/functieaanroepen)
- Toolschema's definiëren met de OpenAI-indeling voor functieaanroepen
- De gespreksstroom met meerdere beurten voor toolaanroepen afhandelen
- Toolaanroepen lokaal uitvoeren en resultaten teruggeven aan het model
- De mogelijkheden van het model controleren voordat je toolaanroepen gebruikt
- OpenAI-compatibele clients gebruiken voor toolaanroepen

**Codevoorbeelden:**

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Toolaanroepen met weer- en/bevolkingstools |
| C# | `csharp/ToolCalling.cs` | Toolaanroepen met .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Toolaanroepen met de OpenAI-client |

---

### Deel 12: Een webinterface bouwen voor de Zava Creative Writer

**Labhandleiding:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Een browsergebaseerde frontend toevoegen aan de Zava Creative Writer
- De gedeelde gebruikersinterface aanbieden met Python (FastAPI), JavaScript (Node.js HTTP), en C# (ASP.NET Core)
- Streaming-NDJSON in de browser verwerken met de Fetch API en ReadableStream
- Live statusbadges voor agents en realtime streaming van artikeltekst

**Code (gedeelde gebruikersinterface):**

| Bestand | Beschrijving |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Paginalay-out |
| `zava-creative-writer-local/ui/style.css` | Stijlen |
| `zava-creative-writer-local/ui/app.js` | Logica voor streamverwerking en DOM-updates |

**Backend-uitbreidingen:**

| Taal | Bestand | Beschrijving |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Bijgewerkt om de statische gebruikersinterface aan te bieden |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Nieuwe HTTP-server als wrapper voor de orkestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nieuw ASP.NET Core-project met minimale API |

---

### Deel 13: Workshop afgerond

**Labhandleiding:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Samenvatting van alles wat je in de 12 delen hebt gebouwd
- Verdere ideeën om je toepassingen uit te breiden
- Links naar bronnen en documentatie

---

## Projectstructuur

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

## Bronnen

| Bron | Link |
|----------|------|
| Foundry Local-website | [foundrylocal.ai](https://foundrylocal.ai) |
| Modelcatalogus | [foundrylocal.ai/modellen](https://www.foundrylocal.ai/models) |
| Foundry Local op GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Aan de slag-gids | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Naslaginformatie over de Foundry Local SDK | [Microsoft Learn - SDK-naslaginformatie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licentie

Dit project is gelicentieerd onder de [MIT-licentie](../../LICENSE).

---

**Veel bouwplezier! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->