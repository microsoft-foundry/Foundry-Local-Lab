# குறியீட்டு முகவர் வழிமுறைகள்

இந்தக் கோப்பு செயற்கை நுண்ணறிவுக் குறியீட்டு முகவர்களுக்கான சூழல் தகவல்களை வழங்குகிறது (GitHub Copilot, Copilot Workspace, Codex போன்றவை) இந்தக் களஞ்சியத்தில் பணிபுரியும்.

## திட்ட மேலோட்டம்

இது ஒரு **செய்முறைப் பயிலரங்கம்** இதைக் கொண்டு AI பயன்பாடுகளை உருவாக்குவதற்கான [Foundry Local](https://foundrylocal.ai) — OpenAI-இணக்கமான API மூலம் மொழி மாதிரிகளை முழுவதுமாகச் சாதனத்திலேயே பதிவிறக்கி, நிர்வகித்து, சேவை வழங்கும் இலகுவான இயக்கநேரம். இந்தப் பயிலரங்கில் படிப்படியான ஆய்வக வழிகாட்டிகளும் Python, JavaScript, C# ஆகியவற்றுக்கான இயக்கக்கூடிய குறியீட்டு மாதிரிகளும் உள்ளன.#.

## களஞ்சிய அமைப்பு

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

## மொழி மற்றும் கட்டமைப்பு விவரங்கள்

### Python
- **இடம்:** `python/`, `zava-creative-writer-local/src/api/`
- **சார்புகள்:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **முக்கிய தொகுப்புகள்:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **ஆதரிக்கப்படும் பயிலரங்கப் பதிப்பு வரம்பு:** Python 3.11–3.14 (Agent Framework இணைப்பிக்குத் தேவையானது)
- **இயக்கு:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **இடம்:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **சார்புகள்:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **முக்கிய தொகுப்புகள்:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** JavaScript manifest கோப்புகள் இரண்டிலும் குறிப்பிடப்பட்டுள்ள `foundry-local-sdk` 2.5.0.
- **தொகுதி அமைப்பு:** ES modules (`.mjs` கோப்புகள், `"type": "module"`)
- **குறைந்தபட்சப் பதிப்பு:** Node.js 22+
- **இயக்கு:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **இடம்:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **திட்டக் கோப்புகள்:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **முக்கிய தொகுப்புகள்:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **இலக்கு:** .NET 10.0 (நிபந்தனை TFM: `net10.0-windows10.0.26100` Windows-இல், `net10.0` மற்ற இடங்களில்)
- **இயக்கு:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## குறியீட்டு மரபுகள்

### பொதுவானவை
- அனைத்துக் குறியீட்டு மாதிரிகளும் **தன்னிறைவான ஒற்றைக் கோப்புக் எடுத்துக்காட்டுகள்** — பகிரப்பட்ட பயன்பாட்டு நூலகங்களோ சுருக்கங்களோ இல்லை.
- ஒவ்வொரு மாதிரியும் அதன் சொந்தச் சார்புகளை நிறுவிய பிறகு தனித்தனியாக இயங்கும்.
- API விசைகள் தெளிவாகப் போலி ஒதுக்கிடங்களாக உள்ளன; எடுத்துக்காட்டாக `"foundry-local"` அல்லது `"not-required"`.
- இயக்கநேரத்தில் மாறும் உள்ளூர் சேவை URL-ஐக் கண்டறியவும் (`manager.urls[0]` Python மற்றும் JavaScript-இல்); பின்னர் இதைச் சேர்க்கவும் `/v1` OpenAI client-க்காக.
- Foundry Local SDK சேவைத் தொடக்கத்தையும் endpoint கண்டறிதலையும் கையாளுகிறது; நிரந்தரமாகக் குறிப்பிடப்பட்ட ports-ஐவிட SDK முறைகளுக்கு முன்னுரிமை அளிக்கவும்.

### Python
- பயன்படுத்தவும் `openai` உடன் உள்ள SDK-ஐ `OpenAI(base_url=..., api_key="not-required")`.
- தொடக்கவும் `FoundryLocalManager` உடன் `Configuration` இலிருந்து `foundry_local_sdk`, பின்னர் இதைப் பயன்படுத்தவும் `FoundryLocalManager.instance` SDK நிர்வகிக்கும் வாழ்க்கைச் சுழற்சிக்காக.
- ஸ்ட்ரீமிங்கிற்கு, இதன் வழியே மீள்சுழற்றவும் `stream` உடன் உள்ள object-ஐ `for chunk in stream:`.
- மாதிரிக் கோப்புகளில் வகைக் குறிப்புகள் இல்லை (பயிலரங்கப் பயில்வோருக்கு மாதிரிகள் சுருக்கமாக இருக்க).

### JavaScript
- ES module தொடரியல்: `import ... from "..."`.
- இதைக் கொண்டு manager-ஐ உருவாக்கவும் `FoundryLocalManager.create({ appName })`, பின்னர் இதன் வழியாக மாதிரியைப் பெற்று ஏற்றவும் `manager.catalog`.
- நேட்டிவ் அரட்டைக்கு, இதைப் பயன்படுத்தவும் `ChatSession`, `Request` மற்றும் `Item`; இதன் மூலம் உள்ளடக்கத்தைப் பயன்படுத்தவும் `processStreamingRequest()` உடன் `for await` அமர்வையும் manager-ஐயும் விடுவிக்கவும்.
- Whisper மாதிரி இதைப் பயன்படுத்துகிறது `AudioSession` மற்றும் `Item.audioFromUri()`; திருப்பி வழங்கப்படும் `speechResult` உரையை ஆய்வு செய்யவும்.
- OpenAI-இணக்கமான HTTP மாதிரிகளுக்கு, web சேவையைத் தொடங்கி இதைப் பயன்படுத்தவும் `OpenAI` இலிருந்து `"openai"` கண்டறியப்பட்ட URL உடன்.
- மேல்நிலை `await` எங்கும் பயன்படுத்தப்படுகிறது.

### C#
- Nullable இயக்கப்பட்டுள்ளது, implicit usings, .NET 10.
- பயன்படுத்தவும் `FoundryLocalManager.CreateAsync()` மற்றும் `manager.StartWebServiceAsync()` SDK நிர்வகிக்கும் வாழ்க்கைச் சுழற்சிக்காக.
- ஸ்ட்ரீமிங்: `CompleteChatStreaming()` உடன் `foreach (var update in completionUpdates)`.
- முக்கிய `csharp/Program.cs` என்பது static முறைகளுக்குப் பணிகளை அனுப்பும் CLI திசைவி `RunAsync()` முறைகள்.

### கருவி அழைப்பு
- கருவி அழைப்புக்கான ஆதரவு மாதிரி மற்றும் அதன் மாறுபாட்டைப் பொறுத்து மாறும்; தற்போதைய பட்டியல் metadata-ஐச் சரிபார்க்கவும்.
- கருவி schemas, OpenAI function-calling JSON வடிவத்தைப் பின்பற்றுகின்றன (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- உரையாடலில் பல-சுற்று முறை பயன்படுத்தப்படுகிறது: user → assistant (tool_calls) → tool (முடிவுகள்) → assistant (இறுதி பதில்).
- கருவி முடிவு செய்திகளில் உள்ள `tool_call_id` என்பது, மாதிரியின் கருவி அழைப்பில் உள்ள `id` உடன் பொருந்த வேண்டும்.
- மாதிரிகள் OpenAI-இணக்கமான clients-ஐப் பயன்படுத்துகின்றன; C## கருவிகளை இதைக் கொண்டு வரையறுக்கிறது `ChatTool.CreateFunctionTool()`.

### நேட்டிவ் SDK Clients
- JavaScript SDK 2.5.0 நேட்டிவ் `ChatSession` மற்றும் `AudioSession`ஆகியவற்றை ஆதரிக்கிறது. இதன் பழைய நேரடி `ChatClient` மற்றும் `AudioClient` பயன்பாடுகள் நிராகரிக்கப்பட்டுள்ளன; `completeStreamingChat()` ஒரு async iterable-ஐத் திருப்பி வழங்குகிறது.
- JavaScript கருவி அழைப்பு மாதிரி, நேரடி `ChatClient` null உள்ளடக்கமுள்ள assistant கருவி அழைப்புகளை நிராகரிப்பதால், OpenAI-இணக்கமான HTTP-ஐத் தொடர்ந்து பயன்படுத்துகிறது.
- நேட்டிவ் API-கள் SDK பதிப்பைப் பொறுத்து மாறும்; நிறுவப்பட்ட தொகுப்புக்கான [தற்போதைய SDK குறிப்புகளைப்](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) பயன்படுத்தவும்.

### பகுத்தறிதல் மாதிரிகள்
- பகுத்தறிதல் குறியீடுகள் மாதிரிக்கே உரியவை. அவற்றைப் பாகுபடுத்துவதற்கு முன் தேர்ந்தெடுக்கப்பட்ட மாதிரியின் ஆவணங்களைச் சரிபார்க்கவும்.

## ஆய்வக வழிகாட்டிகள்

ஆய்வகக் கோப்புகள் `labs/` இல் Markdown வடிவில் உள்ளன. அவை ஒரே மாதிரியான கட்டமைப்பைப் பின்பற்றுகின்றன:
- லோகோ தலைப்பு படம்
- தலைப்பும் இலக்கு விளக்கப் பெட்டியும்
- மேலோட்டம், கற்றல் நோக்கங்கள், முன்தேவைகள்
- வரைபடங்களுடன் கருத்து விளக்கப் பிரிவுகள்
- குறியிடப்பட்ட பயிற்சிகள், குறியீட்டுத் தொகுதிகள் மற்றும் எதிர்பார்க்கப்படும் வெளியீடு
- சுருக்க அட்டவணை, முக்கிய குறிப்புகள், மேலதிக வாசிப்பு
- அடுத்த பகுதிக்கான வழிசெலுத்தல் இணைப்பு

ஆய்வக உள்ளடக்கத்தைத் திருத்தும்போது:
- ஏற்கெனவே உள்ள Markdown வடிவமைப்பு முறையையும் பிரிவுகளின் படிநிலையையும் தக்கவைக்கவும்.
- குறியீட்டுத் தொகுதிகளில் மொழியைக் குறிப்பிட வேண்டும் (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- இயக்க முறைமைக்கேற்ப மாறும் shell கட்டளைகளுக்கு bash மற்றும் PowerShell இரு வடிவங்களையும் வழங்கவும்.
- பயன்படுத்தவும் `> **Note:**`, `> **Tip:**`, மேலும் `> **Troubleshooting:**` விளக்கப் பெட்டி பாணிகளைப் பயன்படுத்தவும்.
- அட்டவணைகள் `| Header | Header |` செங்குத்துக் கோடு வடிவத்தைப் பயன்படுத்துகின்றன.

## உருவாக்கம் மற்றும் சோதனைக் கட்டளைகள்

| செயல் | கட்டளை |
|--------|---------|
| **Python மாதிரிகள்** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS மாதிரிகள்** | `cd javascript && npm install && node <script>.mjs` |
| **C# மாதிரிகள்** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **வரைபடங்களை உருவாக்கு** | `npx mmdc -i <input>.mmd -o <output>.svg` (root தேவை `npm install`) |

## வெளிப்புறச் சார்புகள்

- **Foundry Local CLI** CLI பயிற்சிகளுக்குப் பயன்படுத்தப்படுகிறது (`winget install Microsoft.FoundryLocal` அல்லது `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK-இன் விருப்பத் தேர்வான **Foundry Local web service** மாறும் port-இல் OpenAI-இணக்கமான REST API-ஐ வழங்குகிறது.
- எந்த மாதிரியையும் இயக்க cloud சேவைகள், API விசைகள் அல்லது Azure சந்தாக்கள் தேவையில்லை.
- பகுதி 10-இல் (தனிப்பயன் மாதிரிகள்) கூடுதலாகத் தேவைப்படுகின்றன `onnxruntime-genai` மேலும் Hugging Face-இலிருந்து மாதிரி எடைகள் பதிவிறக்கப்படுகின்றன.

## சேமிக்கக் கூடாத கோப்புகள்

இந்த `.gitignore` விலக்க வேண்டும் (மேலும் பெரும்பாலானவற்றில் விலக்குகிறது):
- `.venv/` — Python மெய்நிகர் சூழல்கள்
- `node_modules/` — npm சார்புகள்
- `models/` — தொகுக்கப்பட்ட ONNX மாதிரி வெளியீடு (— பகுதி 10 உருவாக்கும் பெரிய இருமக் கோப்புகள்)
- `cache_dir/` — Hugging Face மாதிரிப் பதிவிறக்கத் தற்காலிகச் சேமிப்பு
- `.olive-cache/` — Microsoft Olive பணிக் கோப்பகம்
- `samples/audio/*.wav` — உருவாக்கப்பட்ட ஒலிமாதிரிகள் (இதன் மூலம் மீண்டும் உருவாக்கப்படுகின்றன `python samples/audio/generate_samples.py`)
- நிலையான Python உருவாக்கக் கலைப்பொருட்கள் (`__pycache__/`, `*.egg-info/`, `dist/`, போன்றவை.)

## உரிமம்

MIT — இதைப் பார்க்கவும் `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**மறுப்பு**:
இந்த ஆவணம் AI மொழிபெயர்ப்பு சேவை [Co-op Translator](https://github.com/Azure/co-op-translator) பயன்படுத்தி மொழிபெயர்க்கப்பட்டுள்ளது. நாங்கள் துல்லியத்திற்காக முயற்சி செய்துள்ளோம், ஆனால் தானாக செய்யப்படும் மொழிபெயர்ப்புகளில் பிழைகள் அல்லது தவறுகள் இருக்கலாம் என்பதை கவனத்தில் கொள்ளவும். அசல் ஆவணம் அதன் தாய்மொழியில் அதிகாரப்பூர்வ ஆதாரமாக கருதப்பட வேண்டும். முக்கியமான தகவல்களுக்கு, தொழில்நுட்பமான மனித மொழிபெயர்ப்பு பரிந்துரைக்கப்படுகிறது. இந்த மொழிபெயர்ப்பைப் பயன்படுத்துவதால் ஏற்படும் எந்த தவறான புரிதல்கள் அல்லது தவறான விளக்கத்திற்கும் நாங்கள் பொறுப்பில்வில்லை.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->