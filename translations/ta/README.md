<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local பணிமனை - சாதனத்திலேயே AI செயலிகளை உருவாக்குதல்

உங்கள் சொந்தக் கணினியில் மொழி மாதிரிகளை இயக்குவதற்கும், இதைப் பயன்படுத்தி அறிவார்ந்த செயலிகளை உருவாக்குவதற்குமான நேரடிப் பயிற்சிப் பட்டறை [Foundry Local](https://foundrylocal.ai) மற்றும் [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local என்றால் என்ன?** Foundry Local என்பது உங்கள் வன்பொருளிலேயே மொழி மாதிரிகளைப் பதிவிறக்கவும், நிர்வகிக்கவும், வழங்கவும் உதவும் இலகுவான இயக்கச் சூழலாகும். இது **OpenAI-உடன் இணக்கமான API** ஐ வழங்குகிறது; எனவே OpenAI-ஐப் பயன்படுத்தும் எந்தக் கருவியும் அல்லது SDK-யும் இணைக்க முடியும் — கிளவுட் கணக்கு தேவையில்லை.

### 🌐 பல மொழி ஆதரவு

#### GitHub Action மூலம் ஆதரிக்கப்படுகிறது (தானியக்கம் மற்றும் எப்போதும் புதுப்பித்த நிலையில்)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[அரபி](../ar/README.md) | [வங்காளம்](../bn/README.md) | [பல்கேரியம்](../bg/README.md) | [பர்மியம் (மியான்மர்)](../my/README.md) | [சீனம் (எளிமைப்படுத்தப்பட்டது)](../zh-CN/README.md) | [சீனம் (பாரம்பரியம், ஹாங்காங்)](../zh-HK/README.md) | [சீனம் (பாரம்பரியம், மக்காவ்)](../zh-MO/README.md) | [சீனம் (பாரம்பரியம், தைவான்)](../zh-TW/README.md) | [குரோஷியம்](../hr/README.md) | [செக்](../cs/README.md) | [டேனிஷ்](../da/README.md) | [டச்சு](../nl/README.md) | [எஸ்டோனியம்](../et/README.md) | [ஃபின்னிஷ்](../fi/README.md) | [பிரெஞ்சு](../fr/README.md) | [ஜெர்மன்](../de/README.md) | [கிரேக்கம்](../el/README.md) | [ஹீப்ரு](../he/README.md) | [இந்தி](../hi/README.md) | [ஹங்கேரியன்](../hu/README.md) | [இந்தோனேசியம்](../id/README.md) | [இத்தாலியம்](../it/README.md) | [ஜப்பானியம்](../ja/README.md) | [கன்னடம்](../kn/README.md) | [கெமர்](../km/README.md) | [கொரியன்](../ko/README.md) | [லிதுவேனியம்](../lt/README.md) | [மலாய்](../ms/README.md) | [மலையாளம்](../ml/README.md) | [மராத்தி](../mr/README.md) | [நேபாளி](../ne/README.md) | [நைஜீரியன் பிட்ஜின்](../pcm/README.md) | [நார்வேஜியன்](../no/README.md) | [பாரசீகம் (ஃபார்சி)](../fa/README.md) | [போலிஷ்](../pl/README.md) | [போர்த்துகீசியம் (பிரேசில்)](../pt-BR/README.md) | [போர்த்துகீசியம் (போர்ச்சுகல்)](../pt-PT/README.md) | [பஞ்சாபி (குர்முகி)](../pa/README.md) | [ரோமானியன்](../ro/README.md) | [ரஷ்யன்](../ru/README.md) | [செர்பியன் (சிரிலிக்)](../sr/README.md) | [ஸ்லோவாக்](../sk/README.md) | [ஸ்லோவேனியன்](../sl/README.md) | [ஸ்பானிஷ்](../es/README.md) | [சுவாஹிலி](../sw/README.md) | [ஸ்வீடிஷ்](../sv/README.md) | [டகாலோக் (ஃபிலிப்பினோ)](../tl/README.md) | [தமிழ்](./README.md) | [தெலுங்கு](../te/README.md) | [தாய்](../th/README.md) | [துருக்கியம்](../tr/README.md) | [உக்ரைனியம்](../uk/README.md) | [உருது](../ur/README.md) | [வியட்நாமியம்](../vi/README.md)

> **உள்ளூரில் குளோன் செய்ய விரும்புகிறீர்களா?**
>
> இந்தக் களஞ்சியத்தில் 50-க்கும் மேற்பட்ட மொழிபெயர்ப்புகள் உள்ளன; இதனால் பதிவிறக்க அளவு கணிசமாக அதிகரிக்கிறது. மொழிபெயர்ப்புகள் இல்லாமல் குளோன் செய்ய, sparse checkout-ஐப் பயன்படுத்தவும்:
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
> இதன் மூலம், மிக வேகமாகப் பதிவிறக்கி, பாடநெறியை முடிக்கத் தேவையான அனைத்தையும் பெறுவீர்கள்.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## கற்றல் நோக்கங்கள்

இந்தப் பட்டறையின் முடிவில், உங்களால் பின்வருவனவற்றைச் செய்ய முடியும்:

| # | நோக்கம் |
|---|-----------|
| 1 | Foundry Local-ஐ நிறுவி, CLI மூலம் மாதிரிகளை நிர்வகித்தல் |
| 2 | நிரல்முறை மாதிரி நிர்வாகத்திற்கான Foundry Local SDK API-யில் தேர்ச்சி பெறுதல் |
| 3 | Python, JavaScript மற்றும் C SDK-களைப் பயன்படுத்தி உள்ளூர் inference சேவையகத்துடன் இணைதல்# SDK-கள் |
| 4 | Retrieval-Augmented Generation (RAG) பைப்லைனை உருவாக்கி, உங்கள் சொந்தத் தரவின் அடிப்படையில் பதில்களை உருவாக்குதல் |
| 5 | நிரந்தர வழிமுறைகளும் தனித்துவங்களும் கொண்ட AI முகவர்களை உருவாக்குதல் |
| 6 | கருத்தளிப்பு சுழற்சிகளுடன் பல-முகவர் பணிச்சூழல்களை ஒருங்கிணைத்தல் |
| 7 | உற்பத்தித் தரத்திலான இறுதிச் செயலியை ஆராய்தல் - Zava Creative Writer |
| 8 | கோல்டன் தரவுத்தொகுப்புகள் மற்றும் LLM-as-judge மதிப்பீட்டைப் பயன்படுத்தி மதிப்பீட்டுக் கட்டமைப்புகளை உருவாக்குதல் |
| 9 | Whisper மூலம் ஒலியை உரையாக மாற்றுதல் - Foundry Local SDK-ஐப் பயன்படுத்தி சாதனத்திலேயே பேச்சை உரையாக மாற்றுதல் |
| 10 | ONNX Runtime GenAI மற்றும் Foundry Local மூலம் தனிப்பயன் அல்லது Hugging Face மாதிரிகளைத் தொகுத்து இயக்குதல் |
| 11 | கருவி-அழைப்பு முறையைப் பயன்படுத்தி உள்ளூர் மாதிரிகள் வெளிப்புறச் செயல்பாடுகளை அழைக்கச் செய்தல் |
| 12 | நிகழ்நேர ஸ்ட்ரீமிங்குடன் Zava Creative Writer-க்கான உலாவி அடிப்படையிலான UI-ஐ உருவாக்குதல் |

---

## முன்தேவைகள்

| தேவை | விவரங்கள் |
|-------------|---------|
| **வன்பொருள்** | தேவைகள் மாதிரி மற்றும் செயலாக்க வழங்குநரைப் பொறுத்து மாறுபடும்; தேர்ந்தெடுத்த மாறுபாட்டிற்குப் போதிய நினைவகமும் வட்டு இடமும் இருப்பதை உறுதிசெய்யவும். |
| **இயங்குதளம்** | Windows, Apple silicon கொண்ட macOS அல்லது ஆதரிக்கப்படும் Linux. பார்க்கவும்: [ஆதரிக்கப்படும் தளங்கள்](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | இதன் மூலம் நிறுவவும்: `winget install Microsoft.FoundryLocal` (Windows) அல்லது `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). நிறுவல் விவரங்களுக்கு [CLI குறிப்பு](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) மற்றும் [வெளியீடுகள்](https://github.com/microsoft/Foundry-Local/releases) ஆகியவற்றைப் பார்க்கவும். |
| **நிரலாக்க மொழிச் சூழல்** | **Python 3.11–3.14**, **.NET 10 SDK**, அல்லது **Node.js 22+**, நீங்கள் தேர்ந்தெடுக்கும் பயிற்சிப் பாதையைப் பொறுத்து |
| **Git** | இந்தக் களஞ்சியத்தை குளோன் செய்வதற்கு |

---

## தொடங்குதல்

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| மொழி | விரைவு தொடக்கம் |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## பட்டறைப் பகுதிகள்

### பகுதி 1: Foundry Local மூலம் தொடங்குதல்

**பயிற்சிக் கையேடு:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local என்றால் என்ன, அது எவ்வாறு செயல்படுகிறது
- Windows மற்றும் macOS-இல் CLI-ஐ நிறுவுதல்
- மாதிரிகளை ஆராய்தல் - பட்டியலிடுதல், பதிவிறக்குதல், இயக்குதல்
- மாதிரி மாற்றுப்பெயர்களையும் மாறும் துறைமுகங்களையும் புரிந்துகொள்ளுதல்

---

### பகுதி 2: Foundry Local SDK-ஐ ஆழமாகப் புரிந்துகொள்ளுதல்

**பயிற்சிக் கையேடு:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- செயலி உருவாக்கத்தில் CLI-க்குப் பதிலாக SDK-ஐ ஏன் பயன்படுத்த வேண்டும்
- Python, JavaScript மற்றும் C-க்கான தற்போதைய SDK முறைகள்#
- சேவை நிர்வாகம், பட்டியலை உலாவுதல், மாதிரி வாழ்க்கைச் சுழற்சி (பதிவிறக்குதல், ஏற்றுதல், இறக்குதல்)
- விரைவு தொடக்க முறைகள்: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- மாதிரித் தகவல்கள், மாற்றுப்பெயர்கள் மற்றும் வன்பொருளைச் சார்ந்த மாறுபாட்டுத் தேர்வு

---

### பகுதி 3: SDK-களும் API-களும்

**பயிற்சிக் கையேடு:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Python, JavaScript மற்றும் C-இலிருந்து Foundry Local-உடன் இணைதல்#
- சேவையை நிரல்முறையில் நிர்வகிக்க Foundry Local SDK-ஐப் பயன்படுத்துதல்
- OpenAI-உடன் இணக்கமான API வழியாக அரட்டை நிறைவுகளை ஸ்ட்ரீம் செய்தல்
- ஒவ்வொரு மொழிக்குமான SDK முறைக் குறிப்பு

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| Python | `python/foundry-local.py` | அடிப்படை ஸ்ட்ரீமிங் அரட்டை |
| C# | `csharp/BasicChat.cs` | .NET மூலம் ஸ்ட்ரீமிங் அரட்டை |
| JavaScript | `javascript/foundry-local.mjs` | Node.js மூலம் ஸ்ட்ரீமிங் அரட்டை |

---

### பகுதி 4: Retrieval-Augmented Generation (RAG)

**பயிற்சிக் கையேடு:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG என்றால் என்ன, அது ஏன் முக்கியம்
- நினைவகத்தில் அறிவுத் தளத்தை உருவாக்குதல்
- மதிப்பெண் கணக்கீட்டுடன் முக்கியச்சொல் ஒற்றுமை மீட்டெடுப்பு
- தரவு அடிப்படையிலான system prompt-களை உருவாக்குதல்
- சாதனத்திலேயே முழுமையான RAG பைப்லைனை இயக்குதல்

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | கோப்பு |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### பகுதி 5: AI முகவர்களை உருவாக்குதல்

**பயிற்சிக் கையேடு:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- AI முகவர் என்றால் என்ன (சாதாரண LLM அழைப்புடன் ஒப்பிடுகையில்)
- இந்த `ChatAgent` முறை மற்றும் Microsoft Agent Framework
- கணினி வழிமுறைகள், தனித்துவங்கள் மற்றும் பல-சுற்று உரையாடல்கள்
- கட்டமைக்கப்பட்ட வெளியீடு (JSON) முகவர்களிடமிருந்து

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agent Framework உடனான ஒற்றை முகவர் |
| C# | `csharp/SingleAgent.cs` | ஒற்றை முகவர் (ChatAgent முறை) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | ஒற்றை முகவர் (ChatAgent முறை) |

---

### பகுதி 6: பல-முகவர் பணிச்சூழல்கள்

**பயிற்சிக் கையேடு:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- பல-முகவர் பைப்லைன்கள்: ஆய்வாளர் → எழுத்தாளர் → ஆசிரியர்
- வரிசைமுறை ஒருங்கிணைப்பும் கருத்தளிப்பு சுழற்சிகளும்
- பகிரப்பட்ட உள்ளமைவும் கட்டமைக்கப்பட்ட ஒப்படைப்புகளும்
- உங்கள் சொந்த பல-முகவர் பணிச்சூழலை வடிவமைத்தல்

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | மூன்று முகவர் பைப்லைன் |
| C# | `csharp/MultiAgent.cs` | மூன்று முகவர் பைப்லைன் |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | மூன்று முகவர் பைப்லைன் |

---

### பகுதி 7: Zava Creative Writer - இறுதிச் செயலி

**பயிற்சிக் கையேடு:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 4 சிறப்பு முகவர்களைக் கொண்ட, உற்பத்தித் தரத்திலான பல-முகவர் செயலி
- மதிப்பீட்டாளரால் இயக்கப்படும் கருத்தளிப்பு சுழற்சிகளுடன் கூடிய வரிசைமுறை பைப்லைன்
- ஸ்ட்ரீமிங் வெளியீடு, தயாரிப்புப் பட்டியல் தேடல், கட்டமைக்கப்பட்ட JSON ஒப்படைப்புகள்
- Python-இல் முழுமையான செயலாக்கம் (FastAPI), JavaScript (Node.js CLI), மற்றும் C# (.NET கன்சோல்)

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | அடைவு | விளக்கம் |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | ஒருங்கிணைப்பாளருடன் கூடிய FastAPI வலைச் சேவை |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI செயலி |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 கன்சோல் செயலி |

---

### பகுதி 8: மதிப்பீடு வழிநடத்தும் மேம்பாடு

**பயிற்சிக் கையேடு:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- கோல்டன் தரவுத்தொகுப்புகளைப் பயன்படுத்தி AI முகவர்களுக்கான முறையான மதிப்பீட்டுக் கட்டமைப்பை உருவாக்குதல்
- விதி அடிப்படையிலான சரிபார்ப்புகள் (நீளம், முக்கியச்சொல் உள்ளடக்கம், தடைசெய்யப்பட்ட சொற்கள்) + LLM-as-judge மதிப்பீடு
- ஒட்டுமொத்த மதிப்பெண் அட்டவணைகளுடன் prompt மாறுபாடுகளை அருகருகே ஒப்பிடுதல்
- பகுதி 7-இல் உள்ள Zava Editor முகவர் முறையை விரிவாக்கி, இணையமற்ற சோதனைத் தொகுப்பை உருவாக்குதல்
- Python, JavaScript மற்றும் C# பயிற்சிப் பாதைகள்

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | மதிப்பீட்டுக் கட்டமைப்பு |
| C# | `csharp/AgentEvaluation.cs` | மதிப்பீட்டுக் கட்டமைப்பு |
| JavaScript | `javascript/foundry-local-eval.mjs` | மதிப்பீட்டுக் கட்டமைப்பு |

---

### பகுதி 9: Whisper மூலம் குரல் உரைமாற்றம்

**பயிற்சிக் கையேடு:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- உள்ளூரில் இயங்கும் OpenAI Whisper-ஐப் பயன்படுத்தி பேச்சை உரையாக மாற்றுதல்
- தனியுரிமைக்கு முன்னுரிமை அளிக்கும் ஒலி செயலாக்கம் - ஒலி உங்கள் சாதனத்தை விட்டு வெளியேறாது
- Python, JavaScript மற்றும் C# பயிற்சிப் பாதைகள்; JavaScript எடுத்துக்காட்டு நேட்டிவ் ஒன்றைப் பயன்படுத்துகிறது `AudioSession`
- நேரடிப் பயிற்சிக்காக Zava கருப்பொருளிலான மாதிரி ஒலிக் கோப்புகள் சேர்க்கப்பட்டுள்ளன

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper குரல் உரைமாற்றம் |
| C# | `csharp/WhisperTranscription.cs` | Whisper குரல் படியெடுத்தல் |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper குரல் படியெடுத்தல் |

> **குறிப்பு:** இந்த எடுத்துக்காட்டுகள் Foundry Local SDK-ஐப் பயன்படுத்தி Whisper மாதிரியைப் பதிவிறக்கி ஏற்றுகின்றன; பின்னர் நேட்டிவ் ஆடியோ அமர்வுகள் அல்லது கிளையண்டுகளைப் பயன்படுத்திப் பேச்சைப் படியெடுக்கின்றன. கிடைக்கக்கூடிய Whisper மாற்றுப்பெயர்களுக்குப் பட்டியலைப் பார்க்கவும். மாதிரிகளைப் பதிவிறக்க இணைய அணுகல் தேவை; ஊகச் செயலாக்கம் உள்ளூரிலேயே நடைபெறும்.

---

### பகுதி 10: தனிப்பயன் அல்லது Hugging Face மாதிரிகளைப் பயன்படுத்துதல்

**பயிற்சிக் கையேடு:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ONNX Runtime GenAI மாதிரி உருவாக்கியைப் பயன்படுத்தி Hugging Face மாதிரிகளை உகந்த ONNX வடிவத்திற்குத் தொகுத்தல்
- வன்பொருள் சார்ந்த தொகுப்பு (CPU, NVIDIA GPU, DirectML, WebGPU) மற்றும் அளவுக்குறைப்பு (int4, fp16, bf16)
- Foundry Local-க்கான அரட்டை-வார்ப்புரு உள்ளமைவுக் கோப்புகளை உருவாக்குதல்
- தொகுக்கப்பட்ட மாதிரிகளை Foundry Local தற்காலிகச் சேமிப்பில் சேர்த்தல்
- CLI, REST API, மற்றும் OpenAI SDK வழியாகத் தனிப்பயன் மாதிரிகளை இயக்குதல்
- குறிப்பு எடுத்துக்காட்டு: Qwen-ஐத் தொகுத்தல்/Qwen3-0.6B தொடக்கம் முதல் முடிவு வரை

---

### பகுதி 11: உள்ளூர் மாதிரிகளுடன் கருவி அழைப்பு

**பயிற்சிக் கையேடு:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- வெளிப்புற செயல்பாடுகளை அழைக்க உள்ளூர் மாதிரிகளுக்கு இயலுமை அளித்தல் (கருவி/செயல்பாட்டு அழைப்பு)
- OpenAI செயல்பாட்டு அழைப்பு வடிவத்தைப் பயன்படுத்திக் கருவி ஸ்கீமாக்களை வரையறுத்தல்
- பல-சுற்று கருவி அழைப்பு உரையாடல் ஓட்டத்தைக் கையாளுதல்
- கருவி அழைப்புகளை உள்ளூரில் செயல்படுத்தி, முடிவுகளை மாதிரிக்குத் திருப்பி அனுப்புதல்
- கருவி அழைப்பைப் பயன்படுத்துவதற்கு முன் மாதிரியின் திறன்களைச் சரிபார்த்தல்
- கருவி அழைப்புக்கு OpenAI-உடன் இணக்கமான கிளையண்டுகளைப் பயன்படுத்துதல்

**குறியீட்டு எடுத்துக்காட்டுகள்:**

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | வானிலை மற்றும் மக்கள் தொகைக் கருவிகளுடன் கருவி அழைப்பு/மக்கள் தொகைக் கருவிகள் |
| C# | `csharp/ToolCalling.cs` | .NET உடன் கருவி அழைப்பு |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | OpenAI கிளையண்டுடன் கருவி அழைப்பு |

---

### பகுதி 12: Zava Creative Writer-க்கான வலைப் பயனர் இடைமுகத்தை உருவாக்குதல்

**பயிற்சிக் கையேடு:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Zava Creative Writer-க்கு உலாவி அடிப்படையிலான முன்பக்கத்தைச் சேர்த்தல்
- பகிரப்பட்ட பயனர் இடைமுகத்தை Python வழியாக வழங்குதல் (FastAPI), JavaScript (Node.js HTTP), மற்றும் C# (ASP.NET Core)
- Fetch API மற்றும் ReadableStream மூலம் உலாவியில் ஸ்ட்ரீமிங் NDJSON-ஐப் பயன்படுத்துதல்
- நேரலை முகவர் நிலைக் குறிச்சொற்களும் கட்டுரை உரையை நிகழ்நேரத்தில் ஸ்ட்ரீமிங் செய்வதும்

**குறியீடு (பகிரப்பட்ட பயனர் இடைமுகம்):**

| கோப்பு | விளக்கம் |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | பக்க அமைப்பு |
| `zava-creative-writer-local/ui/style.css` | பாணியமைப்பு |
| `zava-creative-writer-local/ui/app.js` | ஸ்ட்ரீம் வாசிப்பும் DOM புதுப்பிப்பு தர்க்கமும் |

**பின்புறச் சேர்க்கைகள்:**

| மொழி | கோப்பு | விளக்கம் |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | நிலையான பயனர் இடைமுகத்தை வழங்கும் வகையில் புதுப்பிக்கப்பட்டது |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | ஆர்கெஸ்ட்ரேட்டரைச் சுற்றி அமைக்கப்பட்ட புதிய HTTP சேவையகம் |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | புதிய ASP.NET Core குறைந்தபட்ச API திட்டம் |

---

### பகுதி 13: பயிற்சிப்பட்டறை நிறைவு

**பயிற்சிக் கையேடு:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- 12 பகுதிகளிலும் நீங்கள் உருவாக்கிய அனைத்தின் சுருக்கம்
- உங்கள் பயன்பாடுகளை விரிவாக்குவதற்கான கூடுதல் யோசனைகள்
- வளங்கள் மற்றும் ஆவணங்களுக்கான இணைப்புகள்

---

## திட்டக் கட்டமைப்பு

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

## வளங்கள்

| வளம் | இணைப்பு |
|----------|------|
| Foundry Local இணையதளம் | [foundrylocal.ai](https://foundrylocal.ai) |
| மாதிரிப் பட்டியல் | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| தொடங்குவதற்கான வழிகாட்டி | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK குறிப்புகள் | [Microsoft Learn - SDK குறிப்புகள்](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## உரிமம்

இந்தத் திட்டம் பின்வரும் உரிமத்தின் கீழ் உரிமம் பெற்றுள்ளது: [MIT உரிமம்](../../LICENSE).

---

**மகிழ்ச்சியுடன் உருவாக்குங்கள்! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->