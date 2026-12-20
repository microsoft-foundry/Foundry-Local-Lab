<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local వర్క్‌షాప్ - పరికరంలోనే AI యాప్‌లను రూపొందించండి

మీ స్వంత కంప్యూటర్‌లో భాషా మోడళ్లను అమలు చేయడం, వీటితో తెలివైన అప్లికేషన్‌లను రూపొందించడం కోసం ప్రాయోగిక వర్క్‌షాప్ [Foundry Local](https://foundrylocal.ai) మరియు [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local అంటే ఏమిటి?** Foundry Local అనేది మీ హార్డ్‌వేర్‌పైనే భాషా మోడళ్లను డౌన్‌లోడ్ చేయడానికి, నిర్వహించడానికి, అందించడానికి ఉపయోగపడే తేలికపాటి రన్‌టైమ్. ఇది **OpenAI-కి అనుకూలమైన API** ను అందిస్తుంది; కాబట్టి OpenAIతో పనిచేసే ఏ సాధనం లేదా SDK అయినా క్లౌడ్ ఖాతా అవసరం లేకుండా దీనికి కనెక్ట్ కావచ్చు.

### 🌐 బహుభాషా మద్దతు

#### GitHub Action ద్వారా మద్దతు (ఆటోమేటెడ్ మరియు ఎల్లప్పుడూ తాజా)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[అరబిక్](../ar/README.md) | [బెంగాలీ](../bn/README.md) | [బల్గేరియన్](../bg/README.md) | [బర్మీస్ (మయన్మార్)](../my/README.md) | [చైనీస్ (సరళీకృత)](../zh-CN/README.md) | [చైనీస్ (సాంప్రదాయ, హాంకాంగ్)](../zh-HK/README.md) | [చైనీస్ (సాంప్రదాయ, మకావు)](../zh-MO/README.md) | [చైనీస్ (సాంప్రదాయ, తైవాన్)](../zh-TW/README.md) | [క్రొయేషియన్](../hr/README.md) | [చెక్](../cs/README.md) | [డానిష్](../da/README.md) | [డచ్](../nl/README.md) | [ఎస్టోనియన్](../et/README.md) | [ఫిన్నిష్](../fi/README.md) | [ఫ్రెంచ్](../fr/README.md) | [జర్మన్](../de/README.md) | [గ్రీక్](../el/README.md) | [హీబ్రూ](../he/README.md) | [హిందీ](../hi/README.md) | [హంగేరియన్](../hu/README.md) | [ఇండోనేషియన్](../id/README.md) | [ఇటాలియన్](../it/README.md) | [జపనీస్](../ja/README.md) | [కన్నడ](../kn/README.md) | [ఖ్మేర్](../km/README.md) | [కొరియన్](../ko/README.md) | [లిథువేనియన్](../lt/README.md) | [మలయ్](../ms/README.md) | [మలయాళం](../ml/README.md) | [మరాఠీ](../mr/README.md) | [నేపాలీ](../ne/README.md) | [నైజీరియన్ పిడ్జిన్](../pcm/README.md) | [నార్వేజియన్](../no/README.md) | [పర్షియన్ (ఫార్సీ)](../fa/README.md) | [పోలిష్](../pl/README.md) | [పోర్చుగీస్ (బ్రెజిల్)](../pt-BR/README.md) | [పోర్చుగీస్ (పోర్చుగల్)](../pt-PT/README.md) | [పంజాబీ (గుర్ముఖి)](../pa/README.md) | [రొమేనియన్](../ro/README.md) | [రష్యన్](../ru/README.md) | [సెర్బియన్ (సిరిలిక్)](../sr/README.md) | [స్లోవాక్](../sk/README.md) | [స్లోవేనియన్](../sl/README.md) | [స్పానిష్](../es/README.md) | [స్వాహిలి](../sw/README.md) | [స్వీడిష్](../sv/README.md) | [తగలోగ్ (ఫిలిపినో)](../tl/README.md) | [తమిళం](../ta/README.md) | [తెలుగు](./README.md) | [థాయ్](../th/README.md) | [టర్కిష్](../tr/README.md) | [ఉక్రేనియన్](../uk/README.md) | [ఉర్దూ](../ur/README.md) | [వియత్నామీస్](../vi/README.md)

> **స్థానికంగా క్లోన్ చేయాలనుకుంటున్నారా?**
>
> ఈ రిపాజిటరీలో 50కి పైగా భాషల అనువాదాలు ఉన్నాయి; దీనివల్ల డౌన్‌లోడ్ పరిమాణం గణనీయంగా పెరుగుతుంది. అనువాదాలు లేకుండా క్లోన్ చేయడానికి sparse checkout ఉపయోగించండి:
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
> దీనితో, చాలా వేగంగా డౌన్‌లోడ్ చేసుకుంటూ కోర్సును పూర్తి చేయడానికి అవసరమైనవన్నీ మీకు లభిస్తాయి.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## నేర్చుకునే లక్ష్యాలు

ఈ వర్క్‌షాప్ ముగిసే సమయానికి మీరు చేయగలిగేవి:

| # | లక్ష్యం |
|---|-----------|
| 1 | Foundry Local‌ను ఇన్‌స్టాల్ చేసి, CLIతో మోడళ్లను నిర్వహించడం |
| 2 | ప్రోగ్రామాటిక్ మోడల్ నిర్వహణ కోసం Foundry Local SDK APIలో ప్రావీణ్యం పొందడం |
| 3 | Python, JavaScript, మరియు C# SDKల |
| 4 | Retrieval-Augmented Generation (RAG) పైప్‌లైన్‌ను రూపొందించి, మీ స్వంత డేటా ఆధారంగా సమాధానాలు అందించడం |
| 5 | స్థిరమైన సూచనలు, వ్యక్తిత్వాలతో AI ఏజెంట్లను రూపొందించడం |
| 6 | ఫీడ్‌బ్యాక్ లూప్‌లతో బహుళ-ఏజెంట్ వర్క్‌ఫ్లోలను సమన్వయం చేయడం |
| 7 | ప్రొడక్షన్ క్యాప్‌స్టోన్ యాప్ అయిన Zava Creative Writer‌ను పరిశీలించడం |
| 8 | గోల్డెన్ డేటాసెట్‌లు, LLM-as-judge స్కోరింగ్‌తో మూల్యాంకన ఫ్రేమ్‌వర్క్‌లను రూపొందించడం |
| 9 | Whisperతో ఆడియోను లిప్యంతరీకరించడం - Foundry Local SDKని ఉపయోగించి పరికరంలోనే ప్రసంగాన్ని వచనంగా మార్చడం |
| 10 | ONNX Runtime GenAI, Foundry Localతో అనుకూల లేదా Hugging Face మోడళ్లను కంపైల్ చేసి అమలు చేయడం |
| 11 | టూల్-కాలింగ్ ప్యాటర్న్‌తో స్థానిక మోడళ్లకు బాహ్య ఫంక్షన్‌లను కాల్ చేసే సామర్థ్యాన్ని కల్పించడం |
| 12 | రియల్-టైమ్ స్ట్రీమింగ్‌తో Zava Creative Writer కోసం బ్రౌజర్ ఆధారిత UIని రూపొందించడం |

---

## ముందస్తు అవసరాలు

| అవసరం | వివరాలు |
|-------------|---------|
| **హార్డ్‌వేర్** | అవసరాలు మోడల్, అమలు ప్రొవైడర్‌ను బట్టి మారుతాయి; ఎంచుకున్న వేరియంట్‌కు సరిపడా మెమరీ, డిస్క్ స్థలం ఉండేలా చూసుకోండి. |
| **ఆపరేటింగ్ సిస్టమ్** | Windows, Apple siliconతో macOS, లేదా మద్దతు ఉన్న Linux. చూడండి: [మద్దతు ఉన్న ప్లాట్‌ఫారమ్‌లు](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | దీని ద్వారా ఇన్‌స్టాల్ చేయండి: `winget install Microsoft.FoundryLocal` (Windows) లేదా `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). చూడండి: [CLI రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) మరియు [విడుదలలు](https://github.com/microsoft/Foundry-Local/releases) ఇన్‌స్టాలేషన్ వివరాల కోసం. |
| **భాషా రన్‌టైమ్** | **Python 3.11–3.14**, **.NET 10 SDK**, లేదా **Node.js 22+**, మీరు ఎంచుకున్న ట్రాక్‌ను బట్టి |
| **Git** | ఈ రిపాజిటరీని క్లోన్ చేయడానికి |

---

## ప్రారంభించడం

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| భాష | త్వరిత ప్రారంభం |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## వర్క్‌షాప్ భాగాలు

### భాగం 1: Foundry Local‌తో ప్రారంభించడం

**ల్యాబ్ గైడ్:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local అంటే ఏమిటి, అది ఎలా పనిచేస్తుంది
- Windows, macOSలో CLIని ఇన్‌స్టాల్ చేయడం
- మోడళ్లను పరిశీలించడం - జాబితా చేయడం, డౌన్‌లోడ్ చేయడం, అమలు చేయడం
- మోడల్ అలియాస్‌లు, డైనమిక్ పోర్ట్‌లను అర్థం చేసుకోవడం

---

### భాగం 2: Foundry Local SDK లోతైన పరిచయం

**ల్యాబ్ గైడ్:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- అప్లికేషన్ అభివృద్ధి కోసం CLIకి బదులుగా SDKని ఎందుకు ఉపయోగించాలి
- Python, JavaScript, C కోసం ప్రస్తుత SDK ప్యాటర్న్‌లు#
- సర్వీస్ నిర్వహణ, కేటలాగ్ బ్రౌజింగ్, మోడల్ లైఫ్‌సైకిల్ (డౌన్‌లోడ్ చేయడం, లోడ్ చేయడం, అన్‌లోడ్ చేయడం)
- త్వరిత ప్రారంభ ప్యాటర్న్‌లు: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- మోడల్ మెటాడేటా, అలియాస్‌లు, హార్డ్‌వేర్‌పై ఆధారపడిన వేరియంట్ ఎంపిక

---

### భాగం 3: SDKలు, APIలు

**ల్యాబ్ గైడ్:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript, C నుంచి Foundry Local‌కు కనెక్ట్ చేయడం#
- సర్వీస్‌ను ప్రోగ్రామాటిక్‌గా నిర్వహించడానికి Foundry Local SDKని ఉపయోగించడం
- OpenAI-కి అనుకూలమైన API ద్వారా చాట్ పూర్తి సమాధానాలను స్ట్రీమ్ చేయడం
- ప్రతి భాషకు SDK మెథడ్ రిఫరెన్స్

**కోడ్ ఉదాహరణలు:**

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| Python | `python/foundry-local.py` | ప్రాథమిక స్ట్రీమింగ్ చాట్ |
| C# | `csharp/BasicChat.cs` | .NETతో స్ట్రీమింగ్ చాట్ |
| JavaScript | `javascript/foundry-local.mjs` | Node.jsతో స్ట్రీమింగ్ చాట్ |

---

### భాగం 4: Retrieval-Augmented Generation (RAG)

**ల్యాబ్ గైడ్:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG అంటే ఏమిటి, అది ఎందుకు ముఖ్యం
- మెమరీలోనే నాలెడ్జ్ బేస్‌ను రూపొందించడం
- స్కోరింగ్‌తో కీవర్డ్ అతివ్యాప్తి ఆధారిత రిట్రీవల్
- ఆధారాలతో కూడిన సిస్టమ్ ప్రాంప్ట్‌లను రూపొందించడం
- పరికరంలోనే పూర్తి RAG పైప్‌లైన్‌ను అమలు చేయడం

**కోడ్ ఉదాహరణలు:**

| భాష | ఫైల్ |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### భాగం 5: AI ఏజెంట్ల నిర్మాణం

**ల్యాబ్ గైడ్:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI ఏజెంట్ అంటే ఏమిటి (సాధారణ LLM కాల్‌తో పోలిస్తే)
- ఈ `ChatAgent` ప్యాటర్న్, Microsoft Agent Framework
- సిస్టమ్ సూచనలు, వ్యక్తిత్వాలు, బహుళ-దశల సంభాషణలు
- నిర్మిత అవుట్‌పుట్ (JSON) ఏజెంట్ల నుంచి

**కోడ్ ఉదాహరణలు:**

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Frameworkతో ఒకే ఏజెంట్ |
| C# | `csharp/SingleAgent.cs` | ఒకే ఏజెంట్ (ChatAgent ప్యాటర్న్) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | ఒకే ఏజెంట్ (ChatAgent ప్యాటర్న్) |

---

### భాగం 6: బహుళ-ఏజెంట్ వర్క్‌ఫ్లోలు

**ల్యాబ్ గైడ్:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- బహుళ-ఏజెంట్ పైప్‌లైన్‌లు: పరిశోధకుడు → రచయిత → సంపాదకుడు
- క్రమానుగత సమన్వయం, ఫీడ్‌బ్యాక్ లూప్‌లు
- భాగస్వామ్య కాన్ఫిగరేషన్, నిర్మిత హ్యాండ్‌ఆఫ్‌లు
- మీ స్వంత బహుళ-ఏజెంట్ వర్క్‌ఫ్లోను రూపొందించడం

**కోడ్ ఉదాహరణలు:**

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | మూడు-ఏజెంట్ పైప్‌లైన్ |
| C# | `csharp/MultiAgent.cs` | మూడు-ఏజెంట్ పైప్‌లైన్ |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | మూడు-ఏజెంట్ పైప్‌లైన్ |

---

### భాగం 7: Zava Creative Writer - క్యాప్‌స్టోన్ అప్లికేషన్

**ల్యాబ్ గైడ్:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 4 ప్రత్యేక ఏజెంట్‌లతో ప్రొడక్షన్ తరహా బహుళ-ఏజెంట్ యాప్
- మూల్యాంకనకర్త నడిపించే ఫీడ్‌బ్యాక్ లూప్‌లతో క్రమానుగత పైప్‌లైన్
- స్ట్రీమింగ్ అవుట్‌పుట్, ఉత్పత్తి కేటలాగ్ శోధన, నిర్మిత JSON హ్యాండ్‌ఆఫ్‌లు
- Pythonలో పూర్తి అమలు (FastAPI), JavaScript (Node.js CLI), మరియు C# (.NET కన్సోల్)

**కోడ్ ఉదాహరణలు:**

| భాష | డైరెక్టరీ | వివరణ |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | ఆర్కెస్ట్రేటర్‌తో FastAPI వెబ్ సర్వీస్ |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI అప్లికేషన్ |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 కన్సోల్ అప్లికేషన్ |

---

### భాగం 8: మూల్యాంకన-ఆధారిత అభివృద్ధి

**ల్యాబ్ గైడ్:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- గోల్డెన్ డేటాసెట్‌లను ఉపయోగించి AI ఏజెంట్ల కోసం క్రమబద్ధమైన మూల్యాంకన ఫ్రేమ్‌వర్క్‌ను రూపొందించడం
- నియమాల ఆధారిత తనిఖీలు (పొడవు, కీవర్డ్ కవరేజ్, నిషేధిత పదాలు) + LLM-as-judge స్కోరింగ్
- సమగ్ర స్కోర్‌కార్డ్‌లతో ప్రాంప్ట్ వేరియంట్‌లను పక్కపక్కన పోల్చడం
- భాగం 7లోని Zava Editor ఏజెంట్ ప్యాటర్న్‌ను ఆఫ్‌లైన్ టెస్ట్ సూట్‌గా విస్తరించడం
- Python, JavaScript, మరియు C# ట్రాక్‌లు

**కోడ్ ఉదాహరణలు:**

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | మూల్యాంకన ఫ్రేమ్‌వర్క్ |
| C# | `csharp/AgentEvaluation.cs` | మూల్యాంకన ఫ్రేమ్‌వర్క్ |
| JavaScript | `javascript/foundry-local-eval.mjs` | మూల్యాంకన ఫ్రేమ్‌వర్క్ |

---

### భాగం 9: Whisperతో వాయిస్ లిప్యంతరీకరణ

**ల్యాబ్ గైడ్:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- స్థానికంగా అమలయ్యే OpenAI Whisperను ఉపయోగించి ప్రసంగాన్ని వచనంగా లిప్యంతరీకరించడం
- గోప్యతకు ప్రాధాన్యమిచ్చే ఆడియో ప్రాసెసింగ్ - ఆడియో మీ పరికరాన్ని విడిచి బయటకు వెళ్లదు
- Python, JavaScript, మరియు C# ట్రాక్‌లు; JavaScript నమూనా స్థానిక `AudioSession`
- ప్రాయోగిక అభ్యాసం కోసం Zava థీమ్‌తో కూడిన నమూనా ఆడియో ఫైల్‌లు ఇందులో ఉన్నాయి

**కోడ్ ఉదాహరణలు:**

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper వాయిస్ లిప్యంతరీకరణ |
| C# | `csharp/WhisperTranscription.cs` | Whisper వాయిస్ ట్రాన్స్‌క్రిప్షన్ |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper వాయిస్ ట్రాన్స్‌క్రిప్షన్ |

> **గమనిక:** ఈ నమూనాలు Whisper మోడల్‌ను డౌన్‌లోడ్ చేసి లోడ్ చేయడానికి Foundry Local SDKను ఉపయోగిస్తాయి. ఆ తర్వాత స్థానిక ఆడియో సెషన్‌లు లేదా క్లయింట్‌లను ఉపయోగించి ట్రాన్స్‌క్రిప్షన్ చేస్తాయి. అందుబాటులో ఉన్న Whisper అలియాస్‌ల కోసం కేటలాగ్‌ను చూడండి. మోడల్‌లను డౌన్‌లోడ్ చేయడానికి ఇంటర్నెట్ కనెక్షన్ అవసరం; ఇన్‌ఫరెన్స్ స్థానికంగా జరుగుతుంది.

---

### భాగం 10: అనుకూల లేదా Hugging Face మోడల్‌లను ఉపయోగించడం

**ల్యాబ్ గైడ్:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI మోడల్ బిల్డర్‌ను ఉపయోగించి Hugging Face మోడల్‌లను ఆప్టిమైజ్ చేసిన ONNX ఫార్మాట్‌కు కంపైల్ చేయడం
- హార్డ్‌వేర్‌కు నిర్దిష్టమైన కంపైలేషన్ (CPU, NVIDIA GPU, DirectML, WebGPU) మరియు క్వాంటైజేషన్ (int4, fp16, bf16)
- Foundry Local కోసం చాట్-టెంప్లేట్ కాన్ఫిగరేషన్ ఫైల్‌లను సృష్టించడం
- కంపైల్ చేసిన మోడల్‌లను Foundry Local కాష్‌కు జోడించడం
- CLI, REST API, OpenAI SDK ద్వారా అనుకూల మోడల్‌లను అమలు చేయడం
- రిఫరెన్స్ ఉదాహరణ: Qwenను కంపైల్ చేయడం/Qwen3-0.6B ప్రారంభం నుంచి ముగింపు వరకు

---

### భాగం 11: స్థానిక మోడల్‌లతో టూల్ కాలింగ్

**ల్యాబ్ గైడ్:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- బాహ్య ఫంక్షన్‌లను కాల్ చేయడానికి స్థానిక మోడల్‌లను ప్రారంభించడం (టూల్/ఫంక్షన్ కాలింగ్)
- OpenAI ఫంక్షన్-కాలింగ్ ఫార్మాట్‌ను ఉపయోగించి టూల్ స్కీమాలను నిర్వచించడం
- బహుళ-దశల టూల్-కాలింగ్ సంభాషణ ప్రవాహాన్ని నిర్వహించడం
- టూల్ కాల్‌లను స్థానికంగా అమలు చేసి ఫలితాలను మోడల్‌కు తిరిగి అందించడం
- టూల్ కాలింగ్‌ను ఉపయోగించే ముందు మోడల్ సామర్థ్యాలను తనిఖీ చేయడం
- టూల్ కాలింగ్ కోసం OpenAI-అనుకూల క్లయింట్‌లను ఉపయోగించడం

**కోడ్ నమూనాలు:**

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | వాతావరణం మరియు జనాభా టూల్‌లతో టూల్ కాలింగ్/టూల్‌లు |
| C# | `csharp/ToolCalling.cs` | .NETతో టూల్ కాలింగ్ |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI క్లయింట్‌తో టూల్ కాలింగ్ |

---

### భాగం 12: Zava Creative Writer కోసం వెబ్ UIని రూపొందించడం

**ల్యాబ్ గైడ్:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writerకు బ్రౌజర్ ఆధారిత ఫ్రంట్ ఎండ్‌ను జోడించడం
- Python నుంచి భాగస్వామ్య UIని అందించడం (FastAPI), JavaScript (Node.js HTTP), మరియు C# (ASP.NET Core)
- Fetch API మరియు ReadableStreamతో బ్రౌజర్‌లో స్ట్రీమింగ్ NDJSONను వినియోగించడం
- లైవ్ ఏజెంట్ స్థితి బ్యాడ్జ్‌లు, నిజ-సమయ కథన టెక్స్ట్ స్ట్రీమింగ్

**కోడ్ (భాగస్వామ్య UI):**

| ఫైల్ | వివరణ |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | పేజీ లేఅవుట్ |
| `zava-creative-writer-local/ui/style.css` | స్టైలింగ్ |
| `zava-creative-writer-local/ui/app.js` | స్ట్రీమ్ రీడర్ మరియు DOM అప్‌డేట్ లాజిక్ |

**బ్యాకెండ్‌లో చేసిన మార్పులు:**

| భాష | ఫైల్ | వివరణ |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | స్టాటిక్ UIని అందించేందుకు నవీకరించబడింది |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | ఆర్కెస్ట్రేటర్‌ను చుట్టి ఉంచే కొత్త HTTP సర్వర్ |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | కొత్త ASP.NET Core మినిమల్ API ప్రాజెక్ట్ |

---

### భాగం 13: వర్క్‌షాప్ పూర్తయింది

**ల్యాబ్ గైడ్:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- మీరు మొత్తం 12 భాగాల్లో రూపొందించిన ప్రతిదాని సారాంశం
- మీ అప్లికేషన్‌లను విస్తరించడానికి మరిన్ని ఆలోచనలు
- వనరులు మరియు డాక్యుమెంటేషన్‌కు లింక్‌లు

---

## ప్రాజెక్ట్ నిర్మాణం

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

## వనరులు

| వనరు | లింక్ |
|----------|------|
| Foundry Local వెబ్‌సైట్ | [foundrylocal.ai](https://foundrylocal.ai) |
| మోడల్ కేటలాగ్ | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| ప్రారంభ మార్గదర్శి | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK రిఫరెన్స్ | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## లైసెన్స్

ఈ ప్రాజెక్ట్‌కు లైసెన్స్ [MIT లైసెన్స్](../../LICENSE).

---

**సంతోషంగా నిర్మించండి! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->