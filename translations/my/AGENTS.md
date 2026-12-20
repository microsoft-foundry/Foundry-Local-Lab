# ကုဒ်ရေးသားရေး Agent များအတွက် ညွှန်ကြားချက်များ

ဤဖိုင်တွင် AI ကုဒ်ရေးသားရေး Agent များအတွက် အကြောင်းအရာများ ပါဝင်သည် (GitHub Copilot၊ Copilot Workspace၊ Codex စသည်တို့) ဤ repository တွင် အလုပ်လုပ်နေစဉ်။

## ပရောဂျက်အကျဉ်းချုပ်

ဤသည်မှာ **လက်တွေ့လုပ်ဆောင်ရသော အလုပ်ရုံဆွေးနွေးပွဲ** အောက်ပါတို့ဖြင့် AI အက်ပ်လီကေးရှင်းများ တည်ဆောက်ရန်ဖြစ်သည် [Foundry Local](https://foundrylocal.ai) — OpenAI နှင့် ကိုက်ညီသော API မှတစ်ဆင့် ဘာသာစကားမော်ဒယ်များကို စက်ပေါ်တွင်သာ ဒေါင်းလုဒ်လုပ်၊ စီမံခန့်ခွဲ၊ ဝန်ဆောင်မှုပေးသည့် ပေါ့ပါးသော runtime တစ်ခုဖြစ်သည်။ အလုပ်ရုံဆွေးနွေးပွဲတွင် အဆင့်ဆင့် lab လမ်းညွှန်များနှင့် Python၊ JavaScript၊ C တို့ဖြင့် ရေးသားထားသော လက်တွေ့လုပ်ဆောင်နိုင်သည့် ကုဒ်နမူနာများ ပါဝင်သည်။#.

## Repository ဖွဲ့စည်းပုံ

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

## ဘာသာစကားနှင့် Framework အသေးစိတ်

### Python
- **တည်နေရာ:** `python/`, `zava-creative-writer-local/src/api/`
- **မှီခိုမှုများ:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **အဓိက package များ:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **အလုပ်ရုံဆွေးနွေးပွဲတွင် ပံ့ပိုးထားသော ဗားရှင်းအပိုင်းအခြား:** Python 3.11–3.14 (Agent Framework connector အတွက် လိုအပ်ချက်)
- **လုပ်ဆောင်ရန်:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **တည်နေရာ:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **မှီခိုမှုများ:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **အဓိက package များ:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** JavaScript manifest နှစ်ခုလုံးတွင် သတ်မှတ်ထားသည် `foundry-local-sdk` 2.5.0.
- **Module စနစ်:** ES modules (`.mjs` ဖိုင်များ၊ `"type": "module"`)
- **အနည်းဆုံးဗားရှင်း:** Node.js 22+
- **လုပ်ဆောင်ရန်:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **တည်နေရာ:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **ပရောဂျက်ဖိုင်များ:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **အဓိက package များ:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **ပစ်မှတ်:** .NET 10.0 (သတ်မှတ်ချက်အလိုက် TFM: `net10.0-windows10.0.26100` Windows တွင်၊ `net10.0` အခြားနေရာများတွင်)
- **လုပ်ဆောင်ရန်:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## ကုဒ်ရေးသားမှု စည်းမျဉ်းများ

### အထွေထွေ
- ကုဒ်နမူနာအားလုံးသည် **ဖိုင်တစ်ဖိုင်တည်းဖြင့် ကိုယ်တိုင်ပြည့်စုံသော နမူနာများဖြစ်ပြီး** — မျှဝေသုံးစွဲသည့် utility library သို့မဟုတ် abstraction များ မပါဝင်ပါ။
- နမူနာတစ်ခုစီသည် ၎င်း၏ မှီခိုမှုများကို ထည့်သွင်းပြီးနောက် သီးခြားလုပ်ဆောင်နိုင်သည်။
- API key များသည် အောက်ပါကဲ့သို့ ထင်ရှားစွာ အတုဖြစ်သော နေရာဖြည့်တန်ဖိုးများဖြစ်သည် `"foundry-local"` သို့မဟုတ် `"not-required"`.
- လုပ်ဆောင်နေစဉ် dynamic local service URL ကို ရှာဖွေပါ (`manager.urls[0]` Python နှင့် JavaScript တွင်)ပြီးနောက် ထည့်ပေါင်းပါ `/v1` OpenAI client အတွက်။
- Foundry Local SDK သည် service စတင်ခြင်းနှင့် endpoint ရှာဖွေခြင်းကို ကိုင်တွယ်ပေးသည်။ သတ်မှတ်ထားသည့် port များကို တိုက်ရိုက်ရေးသားခြင်းထက် SDK ပုံစံများကို ဦးစားပေးပါ။

### Python
- အသုံးပြုပါ `openai` ပါဝင်သော SDK ကို `OpenAI(base_url=..., api_key="not-required")`.
- အစပြုပါ `FoundryLocalManager` ဖြင့် `Configuration` မှ `foundry_local_sdk`ထို့နောက် အသုံးပြုပါ `FoundryLocalManager.instance` SDK က စီမံခန့်ခွဲသော lifecycle အတွက်။
- Streaming အတွက် အောက်ပါတို့ကို အစဉ်လိုက် လှည့်ပတ်ပါ `stream` အရာဝတ္ထုကို `for chunk in stream:`.
- နမူနာဖိုင်များတွင် type annotation များ မပါဝင်ပါ (အလုပ်ရုံဆွေးနွေးပွဲ တက်ရောက်သူများအတွက် နမူနာများကို ရိုးရှင်းစွာ ထားပါ).

### JavaScript
- ES module syntax: `import ... from "..."`.
- အောက်ပါတို့ဖြင့် manager ကို ဖန်တီးပါ `FoundryLocalManager.create({ appName })`ထို့နောက် `manager.catalog`.
- Native chat အတွက် အသုံးပြုပါ `ChatSession`, `Request` နှင့် `Item`; အောက်ပါတို့ကို အသုံးပြုပါ `processStreamingRequest()` နှင့် `for await` session နှင့် manager ကို ဖယ်ရှားပါ။
- Whisper နမူနာတွင် အသုံးပြုထားသည် `AudioSession` နှင့် `Item.audioFromUri()`ပြန်ပေးလာသော အောက်ပါတို့ကို စစ်ဆေးပါ `speechResult` စာသား။
- OpenAI နှင့် ကိုက်ညီသော HTTP နမူနာများအတွက် web service ကို စတင်ပြီး အသုံးပြုပါ `OpenAI` မှ `"openai"` ရှာဖွေတွေ့ရှိထားသော URL ဖြင့်။
- အပေါ်ဆုံးအဆင့်ရှိ `await` ကို နေရာတိုင်းတွင် အသုံးပြုထားသည်။

### C#
- Nullable ကို ဖွင့်ထားပြီး implicit using များ၊ .NET 10 ပါဝင်သည်။
- အသုံးပြုပါ `FoundryLocalManager.CreateAsync()` နှင့် `manager.StartWebServiceAsync()` SDK က စီမံခန့်ခွဲသော lifecycle အတွက်။
- Streaming: `CompleteChatStreaming()` ဖြင့် `foreach (var update in completionUpdates)`.
- အဓိက `csharp/Program.cs` သည် static `RunAsync()` method များသို့ လမ်းကြောင်းခွဲပေးသည့် CLI router ဖြစ်သည်။

### Tool ခေါ်ယူခြင်း
- Tool ခေါ်ယူမှု ပံ့ပိုးမှုသည် မော်ဒယ်နှင့် ဗားရှင်းအလိုက် ကွဲပြားသည်။ လက်ရှိ catalogue metadata ကို စစ်ဆေးပါ။
- Tool schema များသည် OpenAI function-calling JSON ဖော်မတ်ကို လိုက်နာသည် (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- စကားဝိုင်းတွင် အလှည့်များစွာပါဝင်သည့် ပုံစံကို အသုံးပြုသည်- user → assistant (tool_calls) → tool (ရလဒ်များ) → assistant (နောက်ဆုံးအဖြေ).
- tool ရလဒ် message များရှိ `tool_call_id` သည် မော်ဒယ်၏ tool ခေါ်ဆိုမှုမှ ရရှိသော `id` နှင့် ကိုက်ညီရမည်။
- နမူနာများသည် OpenAI နှင့် ကိုက်ညီသော client များကို အသုံးပြုသည်။ C# သည် tool များကို အောက်ပါတို့ဖြင့် သတ်မှတ်သည် `ChatTool.CreateFunctionTool()`.

### Native SDK Client များ
- JavaScript SDK 2.5.0 သည် native `ChatSession` နှင့် `AudioSession`တို့ကို ပံ့ပိုးသည်။ ၎င်း၏ ယခင်က အသုံးပြုခဲ့သော တိုက်ရိုက် `ChatClient` နှင့် `AudioClient` တို့ကို မသုံးရန် အကြံပြုထားသည်။ `completeStreamingChat()` သည် async iterable တစ်ခုကို ပြန်ပေးသည်။
- JavaScript tool-calling နမူနာတွင် OpenAI နှင့် ကိုက်ညီသော HTTP ကို ဆက်လက်အသုံးပြုထားသည်၊ အကြောင်းမှာ တိုက်ရိုက် `ChatClient` message အတည်ပြုခြင်းက null-content ပါသော assistant tool call များကို ပယ်ချသောကြောင့်ဖြစ်သည်။
- Native API များသည် SDK ဗားရှင်းအလိုက် ကွဲပြားသည်။ ထည့်သွင်းထားသော package အတွက် [လက်ရှိ SDK ကိုးကားစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ရှိ နမူနာများကို အသုံးပြုပါ။

### Reasoning မော်ဒယ်များ
- Reasoning marker များသည် မော်ဒယ်အလိုက် ကွဲပြားသည်။ ၎င်းတို့ကို parse မလုပ်မီ ရွေးချယ်ထားသော မော်ဒယ်၏ စာရွက်စာတမ်းကို စစ်ဆေးပါ။

## Lab လမ်းညွှန်များ

Lab ဖိုင်များသည် `labs/` ထဲတွင် Markdown ဖော်မတ်ဖြင့် ရှိသည်။ ၎င်းတို့သည် တသမတ်တည်းရှိသော ဖွဲ့စည်းပုံကို လိုက်နာသည်-
- လိုဂိုပါသော ခေါင်းစီးပုံ
- ခေါင်းစဉ်နှင့် ရည်မှန်းချက် ဖော်ပြချက်
- အကျဉ်းချုပ်၊ သင်ယူမှု ရည်မှန်းချက်များ၊ ကြိုတင်လိုအပ်ချက်များ
- ပုံကြမ်းများပါဝင်သော အယူအဆရှင်းလင်းချက် အပိုင်းများ
- ကုဒ်ပိတ်ဆို့မှုများနှင့် မျှော်မှန်းရလဒ်များပါဝင်သည့် နံပါတ်တပ် လေ့ကျင့်ခန်းများ
- အကျဉ်းချုပ်ဇယား၊ အဓိက မှတ်သားစရာများ၊ ထပ်မံဖတ်ရှုရန်
- နောက်အပိုင်းသို့ သွားရန် လမ်းညွှန်လင့်ခ်

Lab အကြောင်းအရာကို ပြင်ဆင်သည့်အခါ-
- ရှိပြီးသား Markdown ဖော်မတ်စတိုင်နှင့် အပိုင်းအဆင့်ဆင့် ဖွဲ့စည်းပုံကို ထိန်းသိမ်းပါ။
- ကုဒ်ပိတ်ဆို့မှုများတွင် ဘာသာစကားကို သတ်မှတ်ပေးရမည် (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- OS အလိုက် ကွဲပြားနိုင်သည့် shell command များအတွက် bash နှင့် PowerShell ဗားရှင်း နှစ်မျိုးစလုံးကို ပေးပါ။
- အသုံးပြုပါ `> **Note:**`, `> **Tip:**`နှင့် `> **Troubleshooting:**` ဖော်ပြမှုပုံစံများ။
- ဇယားများသည် `| Header | Header |` pipe ဖော်မတ်ကို အသုံးပြုသည်။

## Build နှင့် စမ်းသပ်မှု Command များ

| လုပ်ဆောင်ချက် | Command |
|--------|---------|
| **Python နမူနာများ** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS နမူနာများ** | `cd javascript && npm install && node <script>.mjs` |
| **C# နမူနာများ** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **ပုံကြမ်းများ ဖန်တီးရန်** | `npx mmdc -i <input>.mmd -o <output>.svg` (root လိုအပ်သည် `npm install`) |

## ပြင်ပ မှီခိုမှုများ

- **Foundry Local CLI** CLI လေ့ကျင့်ခန်းများအတွက် အသုံးပြုသည် (`winget install Microsoft.FoundryLocal` သို့မဟုတ် `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK ၏ ရွေးချယ်နိုင်သော **Foundry Local web service** သည် dynamic port တစ်ခုတွင် OpenAI နှင့် ကိုက်ညီသော REST API ကို ပံ့ပိုးပေးသည်။
- နမူနာတစ်ခုခုကို လုပ်ဆောင်ရန် cloud service၊ API key သို့မဟုတ် Azure subscription မလိုအပ်ပါ။
- အပိုင်း 10 (စိတ်ကြိုက် မော်ဒယ်များ) ထို့အပြင် လိုအပ်သည် `onnxruntime-genai` နှင့် Hugging Face မှ မော်ဒယ်အလေးချိန်များကို ဒေါင်းလုဒ်လုပ်သည်။

## Commit မလုပ်သင့်သော ဖိုင်များ

သည် `.gitignore` ဖယ်ထုတ်ထားသင့်ပြီး (အများစုအတွက် ဖယ်ထုတ်ထားသည်):
- `.venv/` — Python virtual environment များ
- `node_modules/` — npm မှီခိုမှုများ
- `models/` — compile လုပ်ထားသော ONNX မော်ဒယ်ရလဒ် (— အပိုင်း 10 က ထုတ်လုပ်သော အရွယ်အစားကြီးမားသည့် binary ဖိုင်များ)
- `cache_dir/` — Hugging Face မော်ဒယ် ဒေါင်းလုဒ် cache
- `.olive-cache/` — Microsoft Olive အလုပ်လုပ်သည့် လမ်းညွှန်
- `samples/audio/*.wav` — ထုတ်လုပ်ထားသော အသံနမူနာများ (မှတစ်ဆင့် ပြန်လည်ထုတ်လုပ်နိုင်သည် `python samples/audio/generate_samples.py`)
- ပုံမှန် Python build artifact များ (`__pycache__/`, `*.egg-info/`, `dist/`, စသည်တို့။)

## လိုင်စင်

MIT — ကြည့်ပါ `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->