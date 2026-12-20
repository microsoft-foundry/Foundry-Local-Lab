<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Warsha ya Foundry Local - Tengeneza Programu za AI kwenye Kifaa Chako

Warsha ya vitendo ya kutumia miundo ya lugha kwenye kompyuta yako na kutengeneza programu mahiri kwa kutumia [Foundry Local](https://foundrylocal.ai) na [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local ni nini?** Foundry Local ni mfumo mwepesi wa uendeshaji unaokuwezesha kupakua, kudhibiti na kutoa miundo ya lugha kwenye maunzi yako yote. Hutoa **API inayooana na OpenAI** ili zana au SDK yoyote inayotumia OpenAI iweze kuunganishwa - bila kuhitaji akaunti ya wingu.

### 🌐 Usaidizi wa Lugha Nyingi

#### Inatumika kupitia GitHub Action (Kiotomatiki na Husasishwa Kila Wakati)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Kiarabu](../ar/README.md) | [Kibengali](../bn/README.md) | [Kibulgaria](../bg/README.md) | [Kiburma (Myanmar)](../my/README.md) | [Kichina (Kilichorahisishwa)](../zh-CN/README.md) | [Kichina (Cha Jadi, Hong Kong)](../zh-HK/README.md) | [Kichina (Cha Jadi, Macau)](../zh-MO/README.md) | [Kichina (Cha Jadi, Taiwan)](../zh-TW/README.md) | [Kikroeshia](../hr/README.md) | [Kicheki](../cs/README.md) | [Kidenmaki](../da/README.md) | [Kiholanzi](../nl/README.md) | [Kiestonia](../et/README.md) | [Kifini](../fi/README.md) | [Kifaransa](../fr/README.md) | [Kijerumani](../de/README.md) | [Kigiriki](../el/README.md) | [Kiebrania](../he/README.md) | [Kihindi](../hi/README.md) | [Kihungaria](../hu/README.md) | [Kiindonesia](../id/README.md) | [Kiitaliano](../it/README.md) | [Kijapani](../ja/README.md) | [Kikannada](../kn/README.md) | [Kikambodia](../km/README.md) | [Kikorea](../ko/README.md) | [Kilithuania](../lt/README.md) | [Kimalei](../ms/README.md) | [Kimalayalam](../ml/README.md) | [Kimarathi](../mr/README.md) | [Kinepali](../ne/README.md) | [Pidgin ya Nigeria](../pcm/README.md) | [Kinorwe](../no/README.md) | [Kiajemi (Kiajemi)](../fa/README.md) | [Kipolandi](../pl/README.md) | [Kireno (Brazili)](../pt-BR/README.md) | [Kireno (Ureno)](../pt-PT/README.md) | [Kipunjabi (Gurmukhi)](../pa/README.md) | [Kiromania](../ro/README.md) | [Kirusi](../ru/README.md) | [Kiserbia (Kisiriliki)](../sr/README.md) | [Kislovakia](../sk/README.md) | [Kislovenia](../sl/README.md) | [Kihispania](../es/README.md) | [Kiswahili](./README.md) | [Kiswidi](../sv/README.md) | [Kitagalogi (Kifilipino)](../tl/README.md) | [Kitamili](../ta/README.md) | [Kitelugu](../te/README.md) | [Kithai](../th/README.md) | [Kituruki](../tr/README.md) | [Kiukraini](../uk/README.md) | [Kiurdu](../ur/README.md) | [Kivietinamu](../vi/README.md)

> **Ungependa Kuiga Hifadhi Kwenye Kompyuta Yako?**
>
> Hifadhi hii ina tafsiri za lugha zaidi ya 50, jambo linaloongeza sana ukubwa wa upakuaji. Ili kuiga bila tafsiri, tumia sparse checkout:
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
> Hii inakupa kila kitu kinachohitajika kukamilisha kozi kwa upakuaji wa haraka zaidi.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Malengo ya Kujifunza

Mwisho wa warsha hii utaweza:

| # | Lengo |
|---|-----------|
| 1 | Kusakinisha Foundry Local na kudhibiti miundo kwa kutumia CLI |
| 2 | Kumudu API ya Foundry Local SDK kwa ajili ya usimamizi wa miundo kupitia programu |
| 3 | Kuunganisha kwenye seva ya uelekezaji hitimisho ya ndani kwa kutumia Python, JavaScript na C# SDK |
| 4 | Kutengeneza mfumo wa Uzalishaji Ulioongezewa kwa Urejeshaji (RAG) unaoweka majibu kwenye muktadha wa data yako mwenyewe |
| 5 | Kutengeneza mawakala wa AI wenye maagizo na haiba zinazodumu |
| 6 | Kupanga mtiririko wa kazi wa mawakala wengi wenye mizunguko ya mrejesho |
| 7 | Kuchunguza programu ya mwisho ya matumizi halisi - Zava Creative Writer |
| 8 | Kutengeneza mifumo ya tathmini kwa kutumia seti za data za marejeo na ukadiriaji wa LLM-as-judge |
| 9 | Kunakili sauti kwa Whisper - kubadilisha matamshi kuwa maandishi kwenye kifaa kwa kutumia Foundry Local SDK |
| 10 | Kukompaili na kuendesha miundo maalum au ya Hugging Face kwa kutumia ONNX Runtime GenAI na Foundry Local |
| 11 | Kuwezesha miundo ya ndani kuita vitendaji vya nje kwa kutumia muundo wa kuita zana |
| 12 | Kutengeneza kiolesura cha mtumiaji cha kivinjari kwa Zava Creative Writer chenye utiririshaji wa wakati halisi |

---

## Masharti ya Awali

| Sharti | Maelezo |
|-------------|---------|
| **Maunzi** | Mahitaji hutofautiana kulingana na modeli na mtoa huduma wa utekelezaji; hakikisha kuna kumbukumbu na nafasi ya diski ya kutosha kwa lahaja iliyochaguliwa. |
| **Mfumo wa uendeshaji** | Windows, macOS kwenye Apple silicon, au Linux inayotumika. Tazama [majukwaa yanayotumika](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Sakinisha kupitia `winget install Microsoft.FoundryLocal` (Windows) au `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Tazama [marejeleo ya CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) na [matoleo](https://github.com/microsoft/Foundry-Local/releases) kwa maelezo ya usakinishaji. |
| **Mazingira ya lugha** | **Python 3.11–3.14**, **.NET 10 SDK**, au **Node.js 22+**, kulingana na mkondo uliochagua |
| **Git** | Kwa ajili ya kuiga hifadhi hii |

---

## Kuanza

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Lugha | Mwanzo wa Haraka |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Sehemu za Warsha

### Sehemu ya 1: Kuanza na Foundry Local

**Mwongozo wa maabara:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local ni nini na inavyofanya kazi
- Kusakinisha CLI kwenye Windows na macOS
- Kuchunguza miundo - kuorodhesha, kupakua, kuendesha
- Kuelewa lakabu za modeli na milango inayobadilika

---

### Sehemu ya 2: Uchambuzi wa Kina wa Foundry Local SDK

**Mwongozo wa maabara:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Kwa nini utumie SDK badala ya CLI unapotengeneza programu
- Miundo ya sasa ya SDK kwa Python, JavaScript na C#
- Usimamizi wa huduma, kuvinjari katalogi, mzunguko wa maisha wa modeli (kupakua, kupakia, kuondoa)
- Miundo ya kuanza haraka: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadata ya modeli, lakabu na uteuzi wa lahaja kulingana na maunzi

---

### Sehemu ya 3: SDK na API

**Mwongozo wa maabara:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Kuunganisha na Foundry Local kutoka Python, JavaScript na C#
- Kutumia Foundry Local SDK kudhibiti huduma kupitia programu
- Kutiririsha ukamilishaji wa gumzo kupitia API inayooana na OpenAI
- Marejeleo ya mbinu za SDK kwa kila lugha

**Mifano ya msimbo:**

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Gumzo la msingi linalotiririshwa |
| C# | `csharp/BasicChat.cs` | Gumzo linalotiririshwa kwa kutumia .NET |
| JavaScript | `javascript/foundry-local.mjs` | Gumzo linalotiririshwa kwa Node.js |

---

### Sehemu ya 4: Uzalishaji Ulioongezewa kwa Urejeshaji (RAG)

**Mwongozo wa maabara:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG ni nini na kwa nini ni muhimu
- Kutengeneza hifadhi ya maarifa kwenye kumbukumbu
- Urejeshaji kwa kulinganisha maneno muhimu na ukadiriaji
- Kutunga vidokezo vya mfumo vilivyowekwa kwenye muktadha
- Kuendesha mfumo kamili wa RAG kwenye kifaa

**Mifano ya msimbo:**

| Lugha | Faili |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Sehemu ya 5: Kutengeneza Mawakala wa AI

**Mwongozo wa maabara:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Wakala wa AI ni nini (ikilinganishwa na wito ghafi wa LLM)
- Muundo wa `ChatAgent` na Microsoft Agent Framework
- Maagizo ya mfumo, haiba na mazungumzo ya zamu nyingi
- Matokeo yaliyopangwa (JSON) kutoka kwa mawakala

**Mifano ya msimbo:**

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Wakala mmoja kwa kutumia Agent Framework |
| C# | `csharp/SingleAgent.cs` | Wakala mmoja (muundo wa ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Wakala mmoja (muundo wa ChatAgent) |

---

### Sehemu ya 6: Mitiririko ya Kazi ya Mawakala Wengi

**Mwongozo wa maabara:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Mifumo ya mawakala wengi: Mtafiti → Mwandishi → Mhariri
- Upangaji mfuatano na mizunguko ya mrejesho
- Usanidi wa pamoja na makabidhiano yaliyopangwa
- Kubuni mtiririko wako wa kazi wa mawakala wengi

**Mifano ya msimbo:**

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Mfumo wa mawakala watatu |
| C# | `csharp/MultiAgent.cs` | Mfumo wa mawakala watatu |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Mfumo wa mawakala watatu |

---

### Sehemu ya 7: Zava Creative Writer - Programu ya Mwisho ya Matumizi

**Mwongozo wa maabara:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Programu ya mawakala wengi ya kiwango cha uzalishaji yenye mawakala 4 waliobobea
- Mfumo mfuatano wenye mizunguko ya mrejesho inayoongozwa na mtathmini
- Matokeo yanayotiririshwa, utafutaji wa katalogi ya bidhaa, makabidhiano ya JSON yaliyopangwa
- Utekelezaji kamili katika Python (FastAPI), JavaScript (CLI ya Node.js), na C# (konsoli ya .NET)

**Mifano ya msimbo:**

| Lugha | Saraka | Maelezo |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Huduma ya wavuti ya FastAPI yenye kipangaji |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Programu ya CLI ya Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Programu ya konsoli ya .NET 10 |

---

### Sehemu ya 8: Uendelezaji Unaoongozwa na Tathmini

**Mwongozo wa maabara:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Tengeneza mfumo wa tathmini wa kimfumo kwa mawakala wa AI kwa kutumia seti za data za marejeo
- Ukaguzi unaotegemea kanuni (urefu, ufunikaji wa maneno muhimu, istilahi zilizopigwa marufuku) + ukadiriaji wa LLM-as-judge
- Ulinganisho wa lahaja za vidokezo kando kwa kando kwa kutumia kadi za alama za jumla
- Hupanua muundo wa wakala wa Zava Editor kutoka Sehemu ya 7 na kuugeuza kuwa seti ya majaribio ya nje ya mtandao
- Mikondo ya Python, JavaScript na C# tracks

**Mifano ya msimbo:**

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Mfumo wa tathmini |
| C# | `csharp/AgentEvaluation.cs` | Mfumo wa tathmini |
| JavaScript | `javascript/foundry-local-eval.mjs` | Mfumo wa tathmini |

---

### Sehemu ya 9: Unukuzi wa Sauti kwa Whisper

**Mwongozo wa maabara:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Unukuzi wa matamshi kuwa maandishi kwa kutumia OpenAI Whisper inayoendeshwa ndani ya kifaa
- Uchakataji wa sauti unaotanguliza faragha - sauti haitoki kamwe kwenye kifaa chako
- Mikondo ya Python, JavaScript na C# tracks; sampuli ya JavaScript hutumia `AudioSession`
- Inajumuisha faili za sauti za mfano zenye mandhari ya Zava kwa mazoezi ya vitendo

**Mifano ya msimbo:**

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Unukuzi wa sauti kwa Whisper |
| C# | `csharp/WhisperTranscription.cs` | Unukuzi wa sauti ya Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Unukuzi wa sauti ya Whisper |

> **Kumbuka:** Mifano hutumia Foundry Local SDK kupakua na kupakia modeli ya Whisper, kisha kufanya unukuzi kwa kutumia vipindi asilia vya sauti au wateja. Angalia katalogi ili kuona lakabu za Whisper zinazopatikana. Upakuaji wa modeli unahitaji ufikiaji wa intaneti; ukisiaji hufanyika ndani ya kifaa.

---

### Sehemu ya 10: Kutumia Modeli Maalum au za Hugging Face

**Mwongozo wa maabara:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Kukompaila modeli za Hugging Face katika umbizo la ONNX lililoboreshwa kwa kutumia kiunda modeli cha ONNX Runtime GenAI
- Kukompaila mahususi kwa maunzi (CPU, NVIDIA GPU, DirectML, WebGPU) na upimaji wa kiasi (int4, fp16, bf16)
- Kuunda faili za usanidi wa violezo vya mazungumzo kwa Foundry Local
- Kuongeza modeli zilizokompailiwa kwenye akiba ya Foundry Local
- Kuendesha modeli maalum kupitia CLI, REST API na OpenAI SDK
- Mfano wa rejea: kukompaila/Qwen3-0.6B kuanzia mwanzo hadi mwisho

---

### Sehemu ya 11: Kuita Zana kwa Modeli za Ndani

**Mwongozo wa maabara:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Wezesha modeli za ndani kuita vitendaji vya nje (zana/kuita vitendaji)
- Fafanua michoro ya zana kwa kutumia umbizo la OpenAI la kuita vitendaji
- Shughulikia mtiririko wa mazungumzo ya hatua nyingi wa kuita zana
- Tekeleza miito ya zana ndani ya kifaa na urudishe matokeo kwa modeli
- Kagua uwezo wa modeli kabla ya kutumia uitiwaji wa zana
- Tumia wateja wanaooana na OpenAI kwa ajili ya kuita zana

**Mifano ya msimbo:**

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Kuita zana za hali ya hewa na/zana za idadi ya watu |
| C# | `csharp/ToolCalling.cs` | Kuita zana kwa .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Kuita zana kwa mteja wa OpenAI |

---

### Sehemu ya 12: Kuunda Kiolesura cha Wavuti cha Zava Creative Writer

**Mwongozo wa maabara:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Ongeza kiolesura cha mbele kinachotegemea kivinjari kwenye Zava Creative Writer
- Toa kiolesura cha pamoja kutoka Python (FastAPI), JavaScript (Node.js HTTP), na C# (ASP.NET Core)
- Tumia NDJSON ya mtiririko kwenye kivinjari kwa Fetch API na ReadableStream
- Beji za hali ya wakala za moja kwa moja na utiririshaji wa maandishi ya makala kwa wakati halisi

**Msimbo (kiolesura cha pamoja):**

| Faili | Maelezo |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Muundo wa ukurasa |
| `zava-creative-writer-local/ui/style.css` | Mitindo |
| `zava-creative-writer-local/ui/app.js` | Mantiki ya kusoma mtiririko na kusasisha DOM |

**Nyongeza za upande wa nyuma:**

| Lugha | Faili | Maelezo |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Imesasishwa ili kutoa kiolesura tuli |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Seva mpya ya HTTP inayofunga orchestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Mradi mpya wa API ndogo ya ASP.NET Core |

---

### Sehemu ya 13: Warsha Imekamilika

**Mwongozo wa maabara:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Muhtasari wa kila kitu ulichojenga katika sehemu zote 12
- Mawazo zaidi ya kupanua programu zako
- Viungo vya nyenzo na nyaraka

---

## Muundo wa Mradi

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

## Nyenzo

| Nyenzo | Kiungo |
|----------|------|
| Tovuti ya Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalogi ya modeli | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub ya Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Mwongozo wa kuanza | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Marejeo ya Foundry Local SDK | [Microsoft Learn - Marejeo ya SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Leseni

Mradi huu umepewa leseni chini ya [leseni ya MIT](../../LICENSE).

---

**Furahia kujenga! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->