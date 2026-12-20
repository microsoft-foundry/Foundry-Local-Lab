<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local Workshop - Build AI Apps On-Device

Workshop wey you go do by hand to run language models for your own machine and build smart apps wit [Foundry Local](https://foundrylocal.ai) and [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Wetin be Foundry Local?** Foundry Local na small runtime wey dey let you download, manage, and serve language models entirely for your own hardware. E dey provide an **OpenAI-compatible API** so any tool or SDK wey fit work wit OpenAI fit connect - you no need cloud account.

### 🌐 Support for Plenty Languages

#### GitHub Action dey support am (E dey automatic and always up to date)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabic](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgarian](../bg/README.md) | [Burmese (Myanmar)](../my/README.md) | [Chinese (Simplified)](../zh-CN/README.md) | [Chinese (Traditional, Hong Kong)](../zh-HK/README.md) | [Chinese (Traditional, Macau)](../zh-MO/README.md) | [Chinese (Traditional, Taiwan)](../zh-TW/README.md) | [Croatian](../hr/README.md) | [Czech](../cs/README.md) | [Danish](../da/README.md) | [Dutch](../nl/README.md) | [Estonian](../et/README.md) | [Finnish](../fi/README.md) | [French](../fr/README.md) | [German](../de/README.md) | [Greek](../el/README.md) | [Hebrew](../he/README.md) | [Hindi](../hi/README.md) | [Hungarian](../hu/README.md) | [Indonesian](../id/README.md) | [Italian](../it/README.md) | [Japanese](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korean](../ko/README.md) | [Lithuanian](../lt/README.md) | [Malay](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Nigerian Pidgin](./README.md) | [Norwegian](../no/README.md) | [Persian (Farsi)](../fa/README.md) | [Polish](../pl/README.md) | [Portuguese (Brazil)](../pt-BR/README.md) | [Portuguese (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romanian](../ro/README.md) | [Russian](../ru/README.md) | [Serbian (Cyrillic)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenian](../sl/README.md) | [Spanish](../es/README.md) | [Swahili](../sw/README.md) | [Swedish](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turkish](../tr/README.md) | [Ukrainian](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnamese](../vi/README.md)

> **You prefer clone am locally??**
>
> Dis repository get more than 50 language translations, wey dey make the download size much bigger. To clone am without translations, use sparse checkout:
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
> Dis go give you everything wey you need to complete the course, and the download go much faster.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Wetin You Go Learn

By the time you finish dis workshop, you go fit:

| # | Goal |
|---|-----------|
| 1 | Install Foundry Local and manage models wit CLI |
| 2 | Master Foundry Local SDK API to manage models through code |
| 3 | Connect to local inference server wit Python, JavaScript, and C# SDKs |
| 4 | Build Retrieval-Augmented Generation (RAG) pipeline wey go ground answers for your own data |
| 5 | Create AI agents wey get instructions and personas wey dey stay |
| 6 | Coordinate workflows wit plenty agents and feedback loops |
| 7 | Explore production capstone app - Zava Creative Writer |
| 8 | Build evaluation frameworks wit golden datasets and LLM-as-judge scoring |
| 9 | Transcribe audio wit Whisper - speech-to-text for your device wit Foundry Local SDK |
| 10 | Compile and run custom or Hugging Face models wit ONNX Runtime GenAI and Foundry Local |
| 11 | Make local models call outside functions wit tool-calling pattern |
| 12 | Build browser-based UI for Zava Creative Writer wit real-time streaming |

---

## Wetin You Need Before You Start

| Requirement | Details |
|-------------|---------|
| **Hardware** | Wetin you need dey depend on model and execution provider; make sure say you get enough memory and disk space for the variant wey you choose. |
| **OS** | Windows, macOS for Apple silicon, or supported Linux. See [supported platforms](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Install am through `winget install Microsoft.FoundryLocal` (Windows) or `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). See [CLI reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) and [releases](https://github.com/microsoft/Foundry-Local/releases) to see installation details. |
| **Language runtime** | **Python 3.11–3.14**, **.NET 10 SDK**, or **Node.js 22+**, e depend on the track wey you choose |
| **Git** | To clone dis repository |

---

## How to Start

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Language | Quick Start |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Workshop Parts

### Part 1: How to Start wit Foundry Local

**Lab guide:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Wetin be Foundry Local and how e dey work
- How to install CLI for Windows and macOS
- Explore models - list am, download am, run am
- Understand model aliases and dynamic ports

---

### Part 2: Deep Dive into Foundry Local SDK

**Lab guide:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Why use SDK instead of CLI to develop applications
- Current SDK patterns for Python, JavaScript, and C#
- Manage service, browse catalog, manage model lifecycle (download, load, unload)
- Quick-start patterns: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Model metadata, aliases, and variant selection wey depend on hardware

---

### Part 3: SDKs and APIs

**Lab guide:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Connect to Foundry Local from Python, JavaScript, and C#
- Use Foundry Local SDK to manage the service through code
- Stream chat completions through OpenAI-compatible API
- SDK method reference for each language

**Code samples:**

| Language | File | Description |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Basic streaming chat |
| C# | `csharp/BasicChat.cs` | Streaming chat wit .NET |
| JavaScript | `javascript/foundry-local.mjs` | Streaming chat wit Node.js |

---

### Part 4: Retrieval-Augmented Generation (RAG)

**Lab guide:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Wetin be RAG and why e matter
- Build knowledge base wey dey inside memory
- Retrieve by keyword overlap and give score
- Put together grounded system prompts
- Run complete RAG pipeline for your device

**Code samples:**

| Language | File |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Part 5: Build AI Agents

**Lab guide:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Wetin be AI agent (compared wit raw LLM call)
- The `ChatAgent` pattern and Microsoft Agent Framework
- System instructions, personas, and conversations wey get plenty turns
- Structured output (JSON) from agents

**Code samples:**

| Language | File | Description |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Single agent wit Agent Framework |
| C# | `csharp/SingleAgent.cs` | Single agent (ChatAgent pattern) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Single agent (ChatAgent pattern) |

---

### Part 6: Workflows wit Plenty Agents

**Lab guide:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Multi-agent pipelines: Researcher → Writer → Editor
- Sequential orchestration and feedback loops
- Shared configuration and structured hand-offs
- Design your own multi-agent workflow

**Code samples:**

| Language | File | Description |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline wit three agents |
| C# | `csharp/MultiAgent.cs` | Pipeline wit three agents |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline wit three agents |

---

### Part 7: Zava Creative Writer - Capstone Application

**Lab guide:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Multi-agent app wey get four specialised agents, like production app
- Sequential pipeline wit evaluator-driven feedback loops
- Streaming output, product catalog search, structured JSON hand-offs
- Full implementation for Python (FastAPI), JavaScript (Node.js CLI), and C# (.NET console)

**Code samples:**

| Language | Directory | Description |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI web service wit orchestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI application |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 console application |

---

### Part 8: Development Wey Evaluation Dey Lead

**Lab guide:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Build systematic evaluation framework for AI agents wit golden datasets
- Rule-based checks (length, keyword coverage, forbidden terms) + LLM-as-judge scoring
- Compare prompt variants side by side wit aggregate scorecards
- E dey extend Zava Editor agent pattern from Part 7 enter offline test suite
- Python, JavaScript, and C# tracks

**Code samples:**

| Language | File | Description |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Evaluation framework |
| C# | `csharp/AgentEvaluation.cs` | Evaluation framework |
| JavaScript | `javascript/foundry-local-eval.mjs` | Evaluation framework |

---

### Part 9: Voice Transcription wit Whisper

**Lab guide:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Speech-to-text transcription wit OpenAI Whisper wey dey run locally
- Privacy-first audio processing - audio no ever comot from your device
- Python, JavaScript, and C# tracks; the JavaScript sample dey use native `AudioSession`
- E include Zava-themed sample audio files to practise by hand

**Code samples:**

| Language | File | Description |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper voice transcription |
| C# | `csharp/WhisperTranscription.cs` | Whisper voice transcription |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper voice transcription |

> **Note:** These samples dey use Foundry Local SDK download and load one Whisper model, then transcribe audio with native audio sessions or clients. Check catalogue to see the Whisper aliases wey dey available. You need internet to download models; inference dey run locally.

---

### Part 10: How to Use Custom or Hugging Face Models

**Lab guide:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Compile Hugging Face models to optimised ONNX format with ONNX Runtime GenAI model builder
- Compile am for specific hardware (CPU, NVIDIA GPU, DirectML, WebGPU) and quantisation (int4, fp16, bf16)
- Create chat-template configuration files for Foundry Local
- Add compiled models to Foundry Local cache
- Run custom models with CLI, REST API, and OpenAI SDK
- Reference example: compile Qwen/Qwen3-0.6B from beginning to end

---

### Part 11: Tool Calling with Local Models

**Lab guide:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Make local models call external functions (tool/function calling)
- Define tool schemas with OpenAI function-calling format
- Handle the multi-turn tool-calling conversation flow
- Run tool calls locally and send results back to the model
- Check wetin the model fit do before you use tool calling
- Use OpenAI-compatible clients for tool calling

**Code samples:**

| Language | File | Description |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Tool calling with weather/and population tools |
| C# | `csharp/ToolCalling.cs` | Tool calling with .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Tool calling with OpenAI client |

---

### Part 12: Build Web UI for Zava Creative Writer

**Lab guide:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Add browser-based front end to Zava Creative Writer
- Make Python serve the shared UI (FastAPI), JavaScript (Node.js HTTP), and C# (ASP.NET Core)
- Use Fetch API and ReadableStream to handle streaming NDJSON for browser
- Live agent status badges and real-time article text streaming

**Code (shared UI):**

| File | Description |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Page layout |
| `zava-creative-writer-local/ui/style.css` | Styling |
| `zava-creative-writer-local/ui/app.js` | Stream reader and DOM update logic |

**Backend additions:**

| Language | File | Description |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Updated to serve static UI |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | New HTTP server wey dey wrap the orchestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | New ASP.NET Core minimal API project |

---

### Part 13: Workshop Don Finish

**Lab guide:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Summary of everything wey you don build across all 12 parts
- More ideas to extend your applications
- Links to resources and documentation

---

## Project Structure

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

## Resources

| Resource | Link |
|----------|------|
| Foundry Local website | [foundrylocal.ai](https://foundrylocal.ai) |
| Model catalogue | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Getting started guide | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK Reference | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Licence

This project dey licensed under the [MIT licence](../../LICENSE).

---

**Enjoy building!! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->