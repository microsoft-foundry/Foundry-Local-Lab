<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Workshop ng Foundry Local - Bumuo ng mga AI App sa Device

Isang praktikal na workshop tungkol sa pagpapatakbo ng mga language model sa sarili mong computer at pagbuo ng mga matalinong application gamit ang [Foundry Local](https://foundrylocal.ai) at ang [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Ano ang Foundry Local?** Ang Foundry Local ay isang magaan na runtime na nagbibigay-daan sa iyong mag-download, mamahala, at maghatid ng mga language model nang buo sa sarili mong hardware. Nagbibigay ito ng **API na tugma sa OpenAI** kaya makakakonekta rito ang anumang tool o SDK na gumagamit ng OpenAI - hindi kailangan ng cloud account.

### 🌐 Suporta sa Maraming Wika

#### Sinusuportahan sa pamamagitan ng GitHub Action (Awtomatiko at Palaging Napapanahon)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Pinasimple)](../zh-CN/README.md) | [Chinese (Tradisyonal, Hong Kong)](../zh-HK/README.md) | [Chinese (Tradisyonal, Macau)](../zh-MO/README.md) | [Chinese (Tradisyonal, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](../pcm/README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](./README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **Mas gustong mag-clone nang lokal?**
>
> May mga pagsasalin sa mahigit 50 wika ang repositoryong ito kaya mas malaki ang ida-download. Para mag-clone nang walang mga pagsasalin, gamitin ang sparse checkout:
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
> Makukuha mo rito ang lahat ng kailangan para matapos ang kurso, at mas mabilis ang pag-download.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng workshop na ito, magagawa mong:

| # | Layunin |
|---|-----------|
| 1 | I-install ang Foundry Local at pamahalaan ang mga modelo gamit ang CLI |
| 2 | Maging bihasa sa Foundry Local SDK API para sa pamamahala ng mga modelo sa pamamagitan ng code |
| 3 | Kumonekta sa lokal na inference server gamit ang Python, JavaScript, at C# SDK |
| 4 | Bumuo ng pipeline para sa Retrieval-Augmented Generation (RAG) na sumasandig sa sarili mong data ang mga sagot |
| 5 | Gumawa ng mga AI agent na may nananatiling mga tagubilin at persona |
| 6 | I-orchestrate ang mga workflow ng maraming agent na may mga feedback loop |
| 7 | Siyasatin ang isang capstone app na pang-produksyon - ang Zava Creative Writer |
| 8 | Bumuo ng mga framework sa pagsusuri gamit ang mga golden dataset at pagmamarka ng LLM-as-judge |
| 9 | Mag-transcribe ng audio gamit ang Whisper - speech-to-text sa device gamit ang Foundry Local SDK |
| 10 | Mag-compile at magpatakbo ng mga custom o Hugging Face na modelo gamit ang ONNX Runtime GenAI at Foundry Local |
| 11 | Paganahin ang mga lokal na modelo na tumawag sa mga panlabas na function gamit ang pattern ng tool-calling |
| 12 | Bumuo ng UI na nakabatay sa browser para sa Zava Creative Writer na may real-time na streaming |

---

## Mga Kinakailangan

| Kinakailangan | Mga Detalye |
|-------------|---------|
| **Hardware** | Nag-iiba ang mga kinakailangan depende sa modelo at execution provider; tiyaking may sapat na memorya at espasyo sa disk para sa napiling variant. |
| **OS** | Windows, macOS sa Apple silicon, o suportadong Linux. Tingnan ang [mga suportadong platform](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | I-install sa pamamagitan ng `winget install Microsoft.FoundryLocal` (Windows) o `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Tingnan ang [sanggunian ng CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) at [mga release](https://github.com/microsoft/Foundry-Local/releases) para sa mga detalye ng pag-install. |
| **Language runtime** | **Python 3.11–3.14**, **.SDK ng .NET 10**, o **Node.js 22+**, depende sa track na pipiliin mo |
| **Git** | Para sa pag-clone ng repositoryong ito |

---

## Pagsisimula

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Wika | Mabilisang Pagsisimula |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Mga Bahagi ng Workshop

### Bahagi 1: Pagsisimula sa Foundry Local

**Gabay sa lab:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Ano ang Foundry Local at paano ito gumagana
- Pag-install ng CLI sa Windows at macOS
- Pagsisiyasat sa mga modelo - paglista, pag-download, at pagpapatakbo
- Pag-unawa sa mga alias ng modelo at dynamic na port

---

### Bahagi 2: Masusing Pagsisiyasat sa Foundry Local SDK

**Gabay sa lab:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Bakit gagamitin ang SDK sa halip na CLI sa pagbuo ng application
- Mga kasalukuyang pattern ng SDK para sa Python, JavaScript, at C#
- Pamamahala ng serbisyo, pag-browse sa catalog, lifecycle ng modelo (pag-download, pag-load, pag-unload)
- Mga pattern para sa mabilisang pagsisimula: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadata ng modelo, mga alias, at pagpili ng variant batay sa hardware

---

### Bahagi 3: Mga SDK at API

**Gabay sa lab:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Pagkonekta sa Foundry Local mula sa Python, JavaScript, at C#
- Paggamit sa Foundry Local SDK para pamahalaan ang serbisyo sa pamamagitan ng code
- Pag-stream ng mga chat completion sa pamamagitan ng API na tugma sa OpenAI
- Sanggunian sa mga pamamaraan ng SDK para sa bawat wika

**Mga halimbawa ng code:**

| Wika | File | Paglalarawan |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Pangunahing streaming chat |
| C# | `csharp/BasicChat.cs` | Streaming chat gamit ang .NET |
| JavaScript | `javascript/foundry-local.mjs` | Streaming chat gamit ang Node.js |

---

### Bahagi 4: Retrieval-Augmented Generation (RAG)

**Gabay sa lab:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Ano ang RAG at bakit ito mahalaga
- Pagbuo ng knowledge base na nasa memorya
- Pagkuha batay sa pagtutugma ng mga keyword at pagmamarka
- Pagbuo ng mga system prompt na nakabatay sa ebidensiya
- Pagpapatakbo ng kumpletong RAG pipeline sa device

**Mga halimbawa ng code:**

| Wika | File |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Bahagi 5: Pagbuo ng mga AI Agent

**Gabay sa lab:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Ano ang isang AI agent (kumpara sa isang payak na pagtawag sa LLM)
- Ang pattern na `ChatAgent` at ang Microsoft Agent Framework
- Mga system instruction, persona, at pag-uusap na maraming palitan
- Istrakturadong output (JSON) mula sa mga agent

**Mga halimbawa ng code:**

| Wika | File | Paglalarawan |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Iisang agent gamit ang Agent Framework |
| C# | `csharp/SingleAgent.cs` | Iisang agent (pattern ng ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Iisang agent (pattern ng ChatAgent) |

---

### Bahagi 6: Mga Workflow ng Maraming Agent

**Gabay sa lab:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Mga pipeline na maraming agent: Mananaliksik → Manunulat → Patnugot
- Sunod-sunod na orchestration at mga feedback loop
- Pinagsasaluhang configuration at istrakturadong pagpapasa ng gawain
- Pagdidisenyo ng sarili mong workflow na maraming agent

**Mga halimbawa ng code:**

| Wika | File | Paglalarawan |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline na may tatlong agent |
| C# | `csharp/MultiAgent.cs` | Pipeline na may tatlong agent |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline na may tatlong agent |

---

### Bahagi 7: Zava Creative Writer - Capstone Application

**Gabay sa lab:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- App na pang-produksyon na may 4 na espesyalisadong agent
- Sunod-sunod na pipeline na may mga feedback loop na pinapatakbo ng evaluator
- Streaming na output, paghahanap sa catalog ng produkto, at istrakturadong pagpapasa ng JSON
- Kumpletong implementasyon sa Python (FastAPI), JavaScript (CLI ng Node.js), at C# (console app ng .NET)

**Mga halimbawa ng code:**

| Wika | Direktoryo | Paglalarawan |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Web service ng FastAPI na may orchestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | CLI application ng Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Console application ng .NET 10 |

---

### Bahagi 8: Pagbuo na Pinangungunahan ng Pagsusuri

**Gabay sa lab:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Bumuo ng sistematikong framework sa pagsusuri ng mga AI agent gamit ang mga golden dataset
- Mga pagsusuring batay sa panuntunan (haba, saklaw ng mga keyword, at mga ipinagbabawal na termino) + pagmamarka ng LLM-as-judge
- Paghahambing ng mga variant ng prompt nang magkatabi gamit ang pinagsama-samang scorecard
- Pinalalawak ang pattern ng Zava Editor agent mula sa Bahagi 7 upang maging offline na test suite
- Mga track ng Python, JavaScript, at C# track

**Mga halimbawa ng code:**

| Wika | File | Paglalarawan |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Framework ng pagsusuri |
| C# | `csharp/AgentEvaluation.cs` | Framework ng pagsusuri |
| JavaScript | `javascript/foundry-local-eval.mjs` | Framework ng pagsusuri |

---

### Bahagi 9: Transkripsiyon ng Boses gamit ang Whisper

**Gabay sa lab:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transkripsiyong speech-to-text gamit ang OpenAI Whisper na lokal na tumatakbo
- Pagproseso ng audio na inuuna ang privacy - hindi umaalis sa device mo ang audio
- Mga track ng Python, JavaScript, at C# mga track; gumagamit ang halimbawa ng JavaScript ng katutubong `AudioSession`
- May kasamang mga halimbawang audio file na may temang Zava para sa praktikal na pagsasanay

**Mga halimbawa ng code:**

| Wika | File | Paglalarawan |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transkripsiyon ng boses gamit ang Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transkripsiyon ng boses gamit ang Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transkripsiyon ng boses gamit ang Whisper |

> **Tandaan:** Ginagamit ng mga halimbawa ang Foundry Local SDK upang mag-download at mag-load ng modelong Whisper, at pagkatapos ay magsagawa ng transkripsiyon gamit ang mga native na audio session o client. Tingnan ang catalog para sa mga available na alias ng Whisper. Nangangailangan ng internet access ang pag-download ng mga modelo; lokal na isinasagawa ang inference.

---

### Bahagi 10: Paggamit ng Mga Custom o Hugging Face na Modelo

**Gabay sa lab:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Pagko-compile ng mga Hugging Face na modelo sa naka-optimize na ONNX na format gamit ang ONNX Runtime GenAI model builder
- Pagko-compile na partikular sa hardware (CPU, NVIDIA GPU, DirectML, WebGPU) at quantization (int4, fp16, bf16)
- Paglikha ng mga configuration file ng chat template para sa Foundry Local
- Pagdaragdag ng mga na-compile na modelo sa cache ng Foundry Local
- Pagpapatakbo ng mga custom na modelo gamit ang CLI, REST API, at OpenAI SDK
- Halimbawa bilang sanggunian: pagko-compile ng Qwen/Qwen3-0.6B mula simula hanggang dulo

---

### Bahagi 11: Pagtawag ng Tool gamit ang Mga Lokal na Modelo

**Gabay sa lab:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Paganahin ang mga lokal na modelo na tumawag sa mga panlabas na function (tool/pagtawag ng function)
- Itakda ang mga schema ng tool gamit ang format ng pagtawag ng function ng OpenAI
- Pangasiwaan ang daloy ng pag-uusap na may maraming pagliko para sa pagtawag ng tool
- Isagawa nang lokal ang mga pagtawag sa tool at ibalik ang mga resulta sa modelo
- Suriin ang mga kakayahan ng modelo bago gamitin ang pagtawag ng tool
- Gumamit ng mga client na tugma sa OpenAI para sa pagtawag ng tool

**Mga halimbawa ng code:**

| Wika | File | Paglalarawan |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Pagtawag ng tool gamit ang mga tool para sa lagay ng panahon/at populasyon |
| C# | `csharp/ToolCalling.cs` | Pagtawag ng tool gamit ang .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Pagtawag ng tool gamit ang OpenAI client |

---

### Bahagi 12: Pagbuo ng Web UI para sa Zava Creative Writer

**Gabay sa lab:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Magdagdag ng front end na nakabatay sa browser sa Zava Creative Writer
- Ihatid ang pinagsasaluhang UI mula sa Python (FastAPI), JavaScript (Node.js HTTP), at C# (ASP.NET Core)
- Gamitin sa browser ang streaming NDJSON sa pamamagitan ng Fetch API at ReadableStream
- Mga live na badge ng status ng agent at real-time na streaming ng teksto ng artikulo

**Code (pinagsasaluhang UI):**

| File | Paglalarawan |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Layout ng pahina |
| `zava-creative-writer-local/ui/style.css` | Pag-istilo |
| `zava-creative-writer-local/ui/app.js` | Lohika ng stream reader at pag-update ng DOM |

**Mga karagdagan sa backend:**

| Wika | File | Paglalarawan |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Binago upang makapaghain ng static na UI |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Bagong HTTP server na bumabalot sa orchestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Bagong minimal API project ng ASP.NET Core |

---

### Bahagi 13: Tapos na ang Workshop

**Gabay sa lab:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Buod ng lahat ng binuo mo sa 12 bahagi
- Mga karagdagang ideya para sa pagpapalawak ng iyong mga application
- Mga link sa mga mapagkukunan at dokumentasyon

---

## Istruktura ng Proyekto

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

## Mga Mapagkukunan

| Mapagkukunan | Link |
|----------|------|
| Website ng Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Catalog ng mga modelo | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub ng Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Gabay sa pagsisimula | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Sanggunian ng Foundry Local SDK | [Microsoft Learn - Sanggunian ng SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Lisensiya

Lisensiyado ang proyektong ito sa ilalim ng [lisensiyang MIT](../../LICENSE).

---

**Maligayang pagbuo! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->