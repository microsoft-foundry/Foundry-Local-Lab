<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local-workshop – bygg AI-appar på enheten

En praktisk workshop om att köra språkmodeller på din egen dator och bygga intelligenta appar med [Foundry Local](https://foundrylocal.ai) och [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Vad är Foundry Local?** Foundry Local är en lättviktig körningsmiljö som låter dig ladda ned, hantera och köra språkmodeller helt på din egen hårdvara. Den tillhandahåller ett **OpenAI-kompatibelt API** så att alla verktyg eller SDK:er som stöder OpenAI kan ansluta – utan att ett molnkonto krävs.

### 🌐 Stöd för flera språk

#### Stöds via GitHub Action (Automatiserat och alltid uppdaterat)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabiska](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgariska](../bg/README.md) | [Burmesiska (Myanmar)](../my/README.md) | [Kinesiska (Förenklad)](../zh-CN/README.md) | [Kinesiska (Traditionell, Hongkong)](../zh-HK/README.md) | [Kinesiska (Traditionell, Macao)](../zh-MO/README.md) | [Kinesiska (Traditionell, Taiwan)](../zh-TW/README.md) | [Kroatiska](../hr/README.md) | [Tjeckiska](../cs/README.md) | [Danska](../da/README.md) | [Nederländska](../nl/README.md) | [Estniska](../et/README.md) | [Finska](../fi/README.md) | [Franska](../fr/README.md) | [Tyska](../de/README.md) | [Grekiska](../el/README.md) | [Hebreiska](../he/README.md) | [Hindi](../hi/README.md) | [Ungerska](../hu/README.md) | [Indonesiska](../id/README.md) | [Italienska](../it/README.md) | [Japanska](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Koreanska](../ko/README.md) | [Litauiska](../lt/README.md) | [Malajiska](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigeriansk pidgin](../pcm/README.md) | [Norska](../no/README.md) | [Persiska (Farsi)](../fa/README.md) | [Polska](../pl/README.md) | [Portugisiska (Brasilien)](../pt-BR/README.md) | [Portugisiska (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumänska](../ro/README.md) | [Ryska](../ru/README.md) | [Serbiska (Kyrilliska)](../sr/README.md) | [Slovakiska](../sk/README.md) | [Slovenska](../sl/README.md) | [Spanska](../es/README.md) | [Swahili](../sw/README.md) | [Svenska](./README.md) | [Tagalog (Filippinska)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thailändska](../th/README.md) | [Turkiska](../tr/README.md) | [Ukrainska](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamesiska](../vi/README.md)

> **Föredrar du att klona lokalt??**
>
> Det här kodförrådet innehåller översättningar till över 50 språk, vilket ökar nedladdningsstorleken avsevärt. Om du vill klona utan översättningarna använder du en sparse checkout:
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
> Då får du allt du behöver för att genomföra kursen, med en betydligt snabbare nedladdning.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Lärandemål

När workshopen är slut kommer du att kunna:

| # | Mål |
|---|-----------|
| 1 | Installera Foundry Local och hantera modeller med CLI |
| 2 | Bemästra Foundry Local SDK API för programmatisk modellhantering |
| 3 | Ansluta till den lokala inferensservern med Python, JavaScript och C# SDK:er |
| 4 | Bygga en Retrieval-Augmented Generation- (RAG) pipeline som grundar svaren i dina egna data |
| 5 | Skapa AI-agenter med beständiga instruktioner och personligheter |
| 6 | Orkestrera arbetsflöden med flera agenter och återkopplingsloopar |
| 7 | Utforska en produktionsfärdig slutapp – Zava Creative Writer |
| 8 | Bygga utvärderingsramverk med gulddataset och poängsättning med LLM-som-domare |
| 9 | Transkribera ljud med Whisper – tal-till-text på enheten med Foundry Local SDK |
| 10 | Kompilera och köra anpassade modeller eller Hugging Face-modeller med ONNX Runtime GenAI och Foundry Local |
| 11 | Låta lokala modeller anropa externa funktioner med mönstret för verktygsanrop |
| 12 | Bygga ett webbläsarbaserat gränssnitt för Zava Creative Writer med strömning i realtid |

---

## Förutsättningar

| Krav | Information |
|-------------|---------|
| **Hårdvara** | Kraven varierar beroende på modell och körningsleverantör. Se till att det finns tillräckligt med minne och diskutrymme för den valda varianten. |
| **Operativsystem** | Windows, macOS på Apple silicon eller Linux som stöds. Se [plattformar som stöds](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Installera via `winget install Microsoft.FoundryLocal` (Windows) eller `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Se [CLI-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) och [versionerna](https://github.com/microsoft/Foundry-Local/releases) för installationsinformation. |
| **Språkkörmiljö** | **Python 3.11–3.14**, **.NET 10 SDK**, eller **Node.js 22+**, beroende på vilket spår du väljer |
| **Git** | För att klona det här kodförrådet |

---

## Kom igång

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Språk | Snabbstart |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Workshopens delar

### Del 1: Kom igång med Foundry Local

**Laborationsguide:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Vad Foundry Local är och hur det fungerar
- Installera CLI på Windows och macOS
- Utforska modeller – visa, ladda ned och köra
- Förstå modellalias och dynamiska portar

---

### Del 2: Fördjupning i Foundry Local SDK

**Laborationsguide:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Varför använda SDK i stället för CLI vid apputveckling
- Aktuella SDK-mönster för Python, JavaScript och C#
- Tjänstehantering, katalogbläddring och modellens livscykel (ladda ned, läsa in, avlasta)
- Snabbstartsmönster: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Modellmetadata, alias och maskinvaruberoende variantval

---

### Del 3: SDK:er och API:er

**Laborationsguide:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Ansluta till Foundry Local från Python, JavaScript och C#
- Använda Foundry Local SDK för att hantera tjänsten programmatiskt
- Strömma chattkompletteringar via det OpenAI-kompatibla API:et
- Referens för SDK-metoder för varje språk

**Kodexempel:**

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Grundläggande strömmande chatt |
| C# | `csharp/BasicChat.cs` | Strömmande chatt med .NET |
| JavaScript | `javascript/foundry-local.mjs` | Strömmande chatt med Node.js |

---

### Del 4: Retrieval-Augmented Generation (RAG)

**Laborationsguide:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Vad RAG är och varför det är viktigt
- Bygga en kunskapsbas i minnet
- Hämtning baserad på nyckelordsöverlappning med poängsättning
- Skapa grundade systemprompter
- Köra en komplett RAG-pipeline på enheten

**Kodexempel:**

| Språk | Fil |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Del 5: Bygga AI-agenter

**Laborationsguide:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Vad en AI-agent är (jämfört med ett direkt LLM-anrop)
- Mönstret `ChatAgent` och Microsoft Agent Framework
- Systeminstruktioner, personligheter och konversationer med flera turer
- Strukturerad utdata (JSON) från agenter

**Kodexempel:**

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Enskild agent med Agent Framework |
| C# | `csharp/SingleAgent.cs` | Enskild agent (ChatAgent-mönster) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Enskild agent (ChatAgent-mönster) |

---

### Del 6: Arbetsflöden med flera agenter

**Laborationsguide:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipelines med flera agenter: forskare → skribent → redaktör
- Sekventiell orkestrering och återkopplingsloopar
- Delad konfiguration och strukturerade överlämningar
- Utforma ett eget arbetsflöde med flera agenter

**Kodexempel:**

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline med tre agenter |
| C# | `csharp/MultiAgent.cs` | Pipeline med tre agenter |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline med tre agenter |

---

### Del 7: Zava Creative Writer – slutprojekt

**Laborationsguide:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- En app med fyra specialiserade agenter, utformad för produktionsmiljö
- Sekventiell pipeline med utvärderarstyrda återkopplingsloopar
- Strömmad utdata, produktsökning i katalog och strukturerade JSON-överlämningar
- Fullständig implementation i Python (FastAPI), JavaScript (Node.js CLI), och C# (.NET-konsol)

**Kodexempel:**

| Språk | Katalog | Beskrivning |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI-webbtjänst med orkestrerare |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI-app |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10-konsolapp |

---

### Del 8: Utveckling med utvärdering i fokus

**Laborationsguide:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Bygga ett systematiskt utvärderingsramverk för AI-agenter med gulddataset
- Regelbaserade kontroller (längd, nyckelordstäckning, förbjudna termer) + poängsättning med LLM-som-domare
- Jämförelse sida vid sida av promptvarianter med sammanställda resultatkort
- Utökar Zava Editor-agentmönstret från del 7 till en offline-testsvit
- Python-, JavaScript- och C# spår

**Kodexempel:**

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Utvärderingsramverk |
| C# | `csharp/AgentEvaluation.cs` | Utvärderingsramverk |
| JavaScript | `javascript/foundry-local-eval.mjs` | Utvärderingsramverk |

---

### Del 9: Rösttranskribering med Whisper

**Laborationsguide:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Tal-till-text-transkribering med OpenAI Whisper som körs lokalt
- Integritetsskyddad ljudbehandling – ljudet lämnar aldrig din enhet
- Python-, JavaScript- och C# spår; JavaScript-exemplet använder en inbyggd `AudioSession`
- Innehåller exempel på ljudfiler med Zava-tema för praktiska övningar

**Kodexempel:**

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper-rösttranskribering |
| C# | `csharp/WhisperTranscription.cs` | Whisper-rösttranskribering |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper-rösttranskribering |

> **Obs:** Exemplen använder Foundry Local SDK för att ladda ned och läsa in en Whisper-modell och sedan transkribera med inbyggda ljudsessioner eller klienter. Se katalogen för tillgängliga Whisper-alias. Nedladdning av modeller kräver internetåtkomst; inferensen körs lokalt.

---

### Del 10: Använda anpassade modeller eller Hugging Face-modeller

**Laborationsguide:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Kompilera Hugging Face-modeller till optimerat ONNX-format med ONNX Runtime GenAI-modellbyggaren
- Hårdvaruspecifik kompilering (CPU, NVIDIA GPU, DirectML, WebGPU) och kvantisering (int4, fp16, bf16)
- Skapa konfigurationsfiler för chattmallar i Foundry Local
- Lägga till kompilerade modeller i Foundry Local-cachen
- Köra anpassade modeller via CLI, REST API och OpenAI SDK
- Referensexempel: kompilera Qwen/Qwen3-0.6B från början till slut

---

### Del 11: Verktygsanrop med lokala modeller

**Laborationsguide:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Aktivera lokala modeller så att de kan anropa externa funktioner (verktygs/funktionsanrop)
- Definiera verktygsscheman med OpenAI-formatet för funktionsanrop
- Hantera konversationsflödet för verktygsanrop med flera turer
- Utföra verktygsanrop lokalt och returnera resultat till modellen
- Kontrollera modellernas funktioner innan du använder verktygsanrop
- Använd OpenAI-kompatibla klienter för verktygsanrop

**Kodexempel:**

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Verktygsanrop med väder-/och befolkningsverktyg |
| C# | `csharp/ToolCalling.cs` | Verktygsanrop med .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Verktygsanrop med OpenAI-klienten |

---

### Del 12: Skapa ett webbgränssnitt för Zava Creative Writer

**Laborationsguide:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Lägga till ett webbläsarbaserat gränssnitt till Zava Creative Writer
- Servera det delade gränssnittet från Python (FastAPI), JavaScript (Node.js HTTP), och C# (ASP.NET Core)
- Använda Fetch API och ReadableStream för att läsa strömmande NDJSON i webbläsaren
- Statusbrickor för agenter i realtid och strömmande artikeltext

**Kod (delat gränssnitt):**

| Fil | Beskrivning |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Sidlayout |
| `zava-creative-writer-local/ui/style.css` | Stilformatering |
| `zava-creative-writer-local/ui/app.js` | Logik för strömläsning och DOM-uppdatering |

**Tillägg i backend:**

| Språk | Fil | Beskrivning |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Uppdaterad för att servera statiskt gränssnitt |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Ny HTTP-server som omsluter orkestreraren |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Nytt ASP.NET Core-projekt med minimalt API |

---

### Del 13: Workshoppen är klar

**Laborationsguide:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Sammanfattning av allt du har byggt under de 12 delarna
- Fler idéer för att utöka dina program
- Länkar till resurser och dokumentation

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

## Resurser

| Resurs | Länk |
|----------|------|
| Foundry Local-webbplats | [foundrylocal.ai](https://foundrylocal.ai) |
| Modellkatalog | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local på GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Kom igång-guide | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referens för Foundry Local SDK | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licens

Det här projektet licensieras under [MIT-licensen](../../LICENSE).

---

**Lycka till med byggandet! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->