# Changelog — Foundry Local Workshop

ဤ workshop တွင် ပြုလုပ်ခဲ့သော မှတ်သားဖွယ်ပြောင်းလဲမှုအားလုံးကို အောက်တွင် မှတ်တမ်းတင်ထားသည်။

---

## မထုတ်ပြန်ရသေး — SDK နှင့် workshop ကို ပြန်လည်ပြင်ဆင်ခြင်း

### ပြောင်းလဲထားသည်
- Python၊ JavaScript နှင့် C# နမူနာများနှင့် Zava backend များကို Python Agent Framework connector နှင့် native audio session များအပါအဝင် လက်ရှိ Foundry Local SDK API များသို့ ပြောင်းရွှေ့ခဲ့သည်။
- Workshop ၏ ကြိုတင်လိုအပ်ချက်များကို Python 3.11–3.14၊ Node.js 22+ နှင့် .NET 10 သို့ အပ်ဒိတ်လုပ်ပြီး JavaScript package ၏ engine လိုအပ်ချက်များနှင့် ကိုက်ညီအောင် ပြင်ဆင်ခဲ့သည်။
- လက်ရှိ CLI command များ၊ model စွမ်းရည်ရှာဖွေမှု၊ SDK lifecycle နှင့် custom-model မှတ်ပုံတင်ခြင်းတို့အတွက် အင်္ဂလိပ် lab လမ်းညွှန်များနှင့် README ကို ပြန်လည်မွမ်းမံခဲ့သည်။
- လက်ရှိ SDK ဗားရှင်းများနှင့် ဟာ့ဒ်ဝဲများတွင် စစ်ဆေးအတည်ပြုရန် လိုအပ်နေဆဲဖြစ်သော သမိုင်းဝင် သိရှိပြီးပြဿနာများကို ရှင်းလင်းဖော်ပြခဲ့သည်။
- အတည်ပြုမှုအစီရင်ခံစာကို ထည့်သွင်းပြီး လမ်းညွှန်ပါ SDK နှင့် agent လေ့ကျင့်ခန်းများကို ပြန်လည်ထည့်သွင်းခဲ့သည်။
- NPU အတည်ပြုမှု script ကို သီးခြား checkout တစ်ခု သို့မဟုတ် ဟာ့ဒ်ဝဲဖော်ပြချက်တစ်ခုအပေါ် မမူတည်စေခဲ့သည်။
- ပင်မ C# ပရောဂျက်အတွက် Agent Framework 1.28.0 ကို ရွေးချယ်ပြီး single-agent lab တွင် ဗားရှင်းကို မှတ်သားဖော်ပြခဲ့သည်။
- JavaScript SDK ကို 2.5.0 သို့ အပ်ဒိတ်လုပ်ပြီး chat နှင့် transcription အတွက် native session များကို အသုံးပြုခဲ့သည်။

### ပြင်ဆင်ထားသည်
- အကဲဖြတ်မှုနမူနာများအားလုံးတွင် မမျှော်လင့်ထားသော judge တုံ့ပြန်မှုများကို မူလအမှတ်များ မဖန်တီးဘဲ တစ်သမတ်တည်း ကိုင်တွယ်ခဲ့သည်။
- လက်လှမ်းမမီတော့သော Olive recipes လင့်ခ်ကို ဝင်ရောက်ကြည့်ရှုနိုင်သည့် Olive documentation လင့်ခ်ဖြင့် အစားထိုးခဲ့သည်။
- JavaScript web server ၏ shared Zava UI သို့သွားသော လမ်းကြောင်းကို ပြင်ဆင်ခဲ့သည်။
- Upstream anchor ပြောင်းလဲသွားပြီးနောက် platform အချက်အလက်လင့်ခ်ကို အပ်ဒိတ်လုပ်ခဲ့သည်။
- အသစ်ထုတ်လုပ်ထားသော နမူနာ WAV ဖိုင်များနှင့် ဒေသတွင်း environment-file ပုံစံအမျိုးမျိုးကို လျစ်လျူရှုခဲ့သည်။
- ထုတ်လုပ်ထားသော audio ဖိုင်များ ပျောက်ဆုံးနေခြင်း သို့မဟုတ် ဗလာဖြစ်နေခြင်းကို အမှားအဖြစ် အစီရင်ခံပြီး ရှိပြီးသားဖိုင်များကို သီးခြားရေတွက်ခဲ့သည်။
- Python နမူနာနှင့် capstone ဆိုင်ရာ lint ပြဿနာများကို ဖြေရှင်းခဲ့သည်။
- Python capstone ၏ revision နှင့် နောက်ဆုံးအကဲဖြတ်မှု event များကို NDJSON အဖြစ် မှန်ကန်စွာ ဘောင်ခတ်ထားခဲ့သည်။
- Capstone editor ၏ မမှန်ကန်သော ဆုံးဖြတ်ချက်များကို လက်ခံခြင်းအဖြစ် မယူဆဘဲ ပယ်ချခဲ့သည်။
- JavaScript နှင့် C# transcription နမူနာများတွင် တိုးချဲ့ထားသော သို့မဟုတ် ထပ်ဆောင်း RIFF chunk များပါဝင်သည့် WAV ဖိုင်များမှ PCM audio ကို ထိန်းသိမ်းခဲ့သည်။
- နမူနာ audio လမ်းညွှန်၏ အပိုင်းနံပါတ်၊ ကြာချိန်များနှင့် ထုတ်လုပ်နည်းလမ်းညွှန်ချက်များကို ပြင်ဆင်ခဲ့သည်။

---

## 2026-03-11 — အပိုင်း 12 နှင့် 13၊ Web UI၊ Whisper ပြန်လည်ရေးသားမှု၊ WinML/QNN ပြင်ဆင်မှုနှင့် အတည်ပြုခြင်း

### ထည့်သွင်းခဲ့သည်
- **အပိုင်း 12: Zava Creative Writer အတွက် Web UI တည်ဆောက်ခြင်း** — lab လမ်းညွှန်အသစ် (`labs/part12-zava-ui.md`) NDJSON ကို အဆက်မပြတ်ထုတ်လွှင့်ခြင်း၊ browser `ReadableStream`၊ တိုက်ရိုက် agent အခြေအနေတံဆိပ်များနှင့် ဆောင်းပါးစာသားကို အချိန်နှင့်တစ်ပြေးညီ ထုတ်လွှင့်ခြင်းတို့ကို လေ့ကျင့်ခန်းများဖြင့် ဖော်ပြထားသည်
- **အပိုင်း 13: Workshop ပြီးဆုံးခြင်း** — အနှစ်ချုပ် lab အသစ် (`labs/part13-workshop-complete.md`) အပိုင်း 12 ပိုင်းလုံးကို ပြန်လည်သုံးသပ်ခြင်း၊ ထပ်မံစူးစမ်းရန် အကြံဉာဏ်များနှင့် အရင်းအမြစ်လင့်ခ်များ ပါဝင်သည်
- **Zava UI ရှေ့ပိုင်း:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — မျှဝေသုံးစွဲသော vanilla HTML/CSS/JS browser interface ကို backend သုံးခုလုံးက အသုံးပြုသည်
- **JavaScript HTTP server:** `zava-creative-writer-local/src/javascript/server.mjs` — browser မှ ဝင်ရောက်အသုံးပြုနိုင်ရန် orchestrator ကို ထုပ်ပိုးထားသော Express ပုံစံ HTTP server အသစ်
- **C# ASP.NET Core backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` နှင့် `ZavaCreativeWriterWeb.csproj` — UI ကို ပံ့ပိုးပြီး NDJSON ကို အဆက်မပြတ်ထုတ်လွှင့်သည့် minimal API ပရောဂျက်အသစ်
- **Audio နမူနာထုတ်လုပ်သူ:** `samples/audio/generate_samples.py` — အော့ဖ်လိုင်း TTS script ကို အသုံးပြု၍ `pyttsx3` အပိုင်း 9 အတွက် Zava အပြင်အဆင်ပါ WAV ဖိုင်များကို ထုတ်လုပ်သည်
- **Audio နမူနာ:** `samples/audio/zava-full-project-walkthrough.wav` — transcription စမ်းသပ်ရန် ပိုရှည်သော audio နမူနာအသစ်
- **အတည်ပြုမှု script:** `validate-npu-workaround.ps1` — NPU ကို အတည်ပြုရန် အလိုအလျောက် PowerShell script/QNN ယာယီဖြေရှင်းနည်းကို C# နမူနာအားလုံးတွင် စစ်ဆေးသည်
- **Mermaid ပုံကြမ်း SVG များ:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML ကို ပလက်ဖောင်းစုံ ပံ့ပိုးမှု:** C# `.csproj` ဖိုင် ၃ ခုလုံးသည် (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) ပလက်ဖောင်းစုံ ပံ့ပိုးမှုအတွက် conditional TFM နှင့် အပြန်အလှန်သီးခြားဖြစ်သော package reference များကို ယခုအသုံးပြုသည်။ Windows တွင်- `net9.0-windows10.0.26100` TFM နှင့် `Microsoft.AI.Foundry.Local.WinML` (QNN EP plugin ပါဝင်သော superset)။ Windows မဟုတ်သော ပလက်ဖောင်းများတွင်- `net9.0` TFM နှင့် `Microsoft.AI.Foundry.Local` (အခြေခံ SDK)။ Zava ပရောဂျက်များရှိ hardcoded `win-arm64` RID ကို အလိုအလျောက်ရှာဖွေခြင်းဖြင့် အစားထိုးခဲ့သည်။ ပျက်နေသော win-arm64 ရည်ညွှန်းချက်ပါရှိသည့် `Microsoft.ML.OnnxRuntime.Gpu.Linux` ထံမှ native asset များကို ဖယ်ထုတ်ရန် transitive dependency ယာယီဖြေရှင်းနည်းကို ထည့်သွင်းခဲ့သည်။ ယခင်က အသုံးပြုခဲ့သော try/catch NPU ယာယီဖြေရှင်းနည်းကို C# ဖိုင် ၇ ခုလုံးမှ ဖယ်ရှားခဲ့သည်။

### ပြောင်းလဲထားသည်
- **အပိုင်း 9 (Whisper):** အကြီးစားပြန်လည်ရေးသားမှု — JavaScript သည် ကိုယ်တိုင် ONNX Runtime inference ပြုလုပ်မည့်အစား SDK ၏ built-in `AudioClient` (`model.createAudioClient()`) ကို ယခုအသုံးပြုသည်။ JS ၏/C# `AudioClient` နည်းလမ်းနှင့် Python ONNX Runtime နည်းလမ်းတို့ကို ထင်ဟပ်စေရန် ဗိသုကာဖော်ပြချက်များ၊ နှိုင်းယှဉ်ဇယားများနှင့် pipeline ပုံကြမ်းများကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **အပိုင်း 11:** လမ်းညွှန်လင့်ခ်များကို အပ်ဒိတ်လုပ်ခဲ့သည် (ယခု အပိုင်း 12 သို့ ညွှန်ပြသည်); tool-calling လုပ်ဆောင်ပုံနှင့် အဆင့်လိုက်ပုံကြမ်းများအတွက် render လုပ်ထားသော SVG ပုံများကို ထည့်သွင်းခဲ့သည်
- **အပိုင်း 10:** Workshop သည် အဆုံးသတ်သွားမည့်အစား အပိုင်း 12 သို့ ညွှန်ပြရန် လမ်းညွှန်မှုကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **Python Whisper (`foundry-local-whisper.py`):** ထပ်ဆောင်း audio နမူနာများနှင့် ပိုမိုကောင်းမွန်သော အမှားကိုင်တွယ်မှုတို့ဖြင့် တိုးချဲ့ခဲ့သည်
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** အသုံးပြုရန် ပြန်လည်ရေးသားခဲ့သည် `model.createAudioClient()` ဖြင့် `audioClient.transcribe()` ကိုယ်တိုင် ONNX Runtime session များ အသုံးပြုခြင်းအစား
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API နှင့်အတူ static UI ဖိုင်များကိုပါ ပံ့ပိုးပေးရန် အပ်ဒိတ်လုပ်ခဲ့သည်
- **Zava C# console (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU ယာယီဖြေရှင်းနည်းကို ဖယ်ရှားခဲ့သည် (ယခု WinML package က ကိုင်တွယ်သည်)
- **README.md:** ကုဒ်နမူနာဇယားများနှင့် backend ထပ်တိုးမှုများပါသော အပိုင်း 12 ကဏ္ဍကို ထည့်သွင်းခဲ့သည်။ အပိုင်း 13 ကဏ္ဍကို ထည့်သွင်းခဲ့ပြီး သင်ယူမှုရည်မှန်းချက်များနှင့် ပရောဂျက်ဖွဲ့စည်းပုံကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **KNOWN-ISSUES.md:** ဖြေရှင်းပြီးသော Issue ကို ဖယ်ရှားခဲ့သည် #7 (C# SDK NPU Model Variant — ယခု WinML package က ကိုင်တွယ်သည်). ကျန်ရှိသော ပြဿနာများကို #1–#6 အထိ နံပါတ်ပြန်စဉ်ခဲ့သည်။ .NET SDK 10.0.104 ဖြင့် environment အသေးစိတ်များကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **AGENTS.md:** ပရောဂျက်ဖွဲ့စည်းပုံသစ်ပင်ကို အပ်ဒိတ်လုပ်ပြီး `zava-creative-writer-local` ထည့်သွင်းမှုများ (`ui/`, `csharp-web/`, `server.mjs`); C# အဓိက package များနှင့် conditional TFM အသေးစိတ်များကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **lab များ/part2-foundry-local-sdk.md:** အပ်ဒိတ်လုပ်ထားသော `.csproj` ဥပမာတွင် conditional TFM၊ အပြန်အလှန်သီးခြားဖြစ်သော package reference များနှင့် ရှင်းလင်းချက်မှတ်စုတို့ပါဝင်သည့် ပလက်ဖောင်းစုံပုံစံအပြည့်အစုံကို ပြသထားသည်

### အတည်ပြုခဲ့သည်
- C# ပရောဂျက် ၃ ခုလုံးသည် (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64 တွင် အောင်မြင်စွာ build လုပ်နိုင်သည်
- Chat နမူနာ (`dotnet run chat`): model ကို `phi-3.5-mini-instruct-qnn-npu:1` အဖြစ် WinML မှတစ်ဆင့် တင်သည်/QNN — NPU မူကွဲကို CPU သို့ ပြန်လည်အစားထိုးခြင်းမရှိဘဲ တိုက်ရိုက်တင်သည်
- Agent နမူနာ (`dotnet run agent`): အလှည့်များစွာပါ စကားပြောမှုဖြင့် အစမှအဆုံး အောင်မြင်စွာ လုပ်ဆောင်ပြီး exit code 0 ရရှိသည်
- .NET SDK 9.0.312 ပေါ်ရှိ Foundry Local CLI v0.8.117 နှင့် SDK v0.9.0

---

## 2026-03-11 — ကုဒ်ပြင်ဆင်မှုများ၊ Model ရှင်းလင်းမှု၊ Mermaid ပုံကြမ်းများနှင့် အတည်ပြုခြင်း

### ပြင်ဆင်ခဲ့သည်
- **ကုဒ်နမူနာ ၂၁ ခုလုံး (Python ၇ ခု၊ JavaScript ၇ ခု၊ C ၇ ခု#):** ထွက်ချိန်တွင် OGA memory leak သတိပေးချက်များကို ဖြေရှင်းရန် `model.unload()` / `unload_model()` / `model.UnloadAsync()` cleanup ကို ထည့်သွင်းခဲ့သည် (သိရှိထားသော ပြဿနာ #4)
- **csharp/WhisperTranscription.cs:** မတည်ငြိမ်သော `AppContext.BaseDirectory` relative path ကို `FindSamplesDirectory()` ရှာဖွေရန် directory များအပေါ်သို့ တက်သွားသည့် လမ်းကြောင်းဖြင့် အစားထိုးခဲ့သည် `samples/audio` ယုံကြည်စိတ်ချစွာ (သိရှိထားသော ပြဿနာ #7)
- **csharp/csharp.csproj:** hardcoded `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` ကို အလိုအလျောက်ရှာဖွေမှု fallback ဖြင့် အစားထိုးခဲ့ပြီး `$(NETCoreSdkRuntimeIdentifier)` ကြောင့် `dotnet run` သည် မည်သည့်ပလက်ဖောင်းတွင်မဆို အလုပ်လုပ်နိုင်သည် `-r` flag မပါဘဲ ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### ပြောင်းလဲထားသည်
- **အပိုင်း 8:** အကဲဖြတ်မှုအခြေပြု ထပ်ခါတလဲလဲလုပ်ဆောင်မှု loop ၏ ASCII ဘောင်ပုံကို render လုပ်ထားသော SVG ပုံဖြင့် အစားထိုးခဲ့သည်
- **အပိုင်း 10:** Compilation pipeline ပုံကြမ်း၏ ASCII မြှားများကို render လုပ်ထားသော SVG ပုံဖြင့် အစားထိုးခဲ့သည်
- **အပိုင်း 11:** Tool-calling လုပ်ဆောင်ပုံနှင့် အဆင့်လိုက်ပုံကြမ်းများကို render လုပ်ထားသော SVG ပုံများဖြင့် အစားထိုးခဲ့သည်
- **အပိုင်း 10:** "Workshop ပြီးဆုံးခြင်း!" ကဏ္ဍကို အပိုင်း 11 သို့ ရွှေ့ခဲ့သည် (နောက်ဆုံး lab ဖြစ်သော); ၎င်းကို "နောက်တစ်ဆင့်များ" လင့်ခ်ဖြင့် အစားထိုးခဲ့သည်
- **KNOWN-ISSUES.md:** CLI v0.8.117 နှင့် နှိုင်းယှဉ်၍ ပြဿနာအားလုံးကို အပြည့်အဝ ပြန်လည်အတည်ပြုခဲ့သည်။ ဖြေရှင်းပြီးသော ပြဿနာများကို ဖယ်ရှားခဲ့သည်- OGA Memory Leak (cleanup ထည့်သွင်းပြီး), Whisper လမ်းကြောင်း (FindSamplesDirectory), HTTP 500 ကြာရှည် inference (ပြန်လည်မဖြစ်ပေါ်နိုင်ခဲ့ပါ၊ [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice ကန့်သတ်ချက်များ (ယခု အလုပ်လုပ်သည် `"required"` နှင့် qwen2.5-0.5b တွင် သီးခြား function ပစ်မှတ်ထားမှုတို့ဖြင့်). JS Whisper ပြဿနာကို အပ်ဒိတ်လုပ်ခဲ့သည် — ယခု ဖိုင်အားလုံးသည် ဗလာ/binary output ကို ပြန်ပေးသည် (v0.9.x မှ regression ဖြစ်ပြီး ပြင်းထန်မှုကို Major သို့ မြှင့်တင်ခဲ့သည်). အပ်ဒိတ်လုပ်ခဲ့သည် #C ၄ ခု၏# RID ကို အလိုအလျောက်ရှာဖွေသည့် ယာယီဖြေရှင်းနည်းဖြင့် ပြင်ဆင်ပြီး [#497](https://github.com/microsoft/Foundry-Local/issues/497) လင့်ခ်ကို ထည့်သွင်းခဲ့သည်။ ဖွင့်ထားဆဲ ပြဿနာ ၇ ခု ကျန်ရှိသည်။
- **javascript/foundry-local-whisper.mjs:** cleanup variable အမည်ကို ပြင်ဆင်ခဲ့သည် (`whisperModel` → `model`)

### အတည်ပြုခဲ့သည်
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — cleanup ပါဝင်လျက် အောင်မြင်စွာ လုပ်ဆောင်သည်
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — cleanup ပါဝင်လျက် အောင်မြင်စွာ လုပ်ဆောင်သည်
- C#: `dotnet build` သည် သတိပေးချက် 0 ခု၊ အမှား 0 ခုဖြင့် အောင်မြင်သည် (net9.0 target)
- Python ဖိုင် ၇ ခုလုံးသည် `py_compile` syntax စစ်ဆေးမှုကို အောင်မြင်သည်
- JavaScript ဖိုင် ၇ ခုလုံးသည် `node --check` syntax အတည်ပြုမှုကို အောင်မြင်သည်

---

## 2026-03-10 — အပိုင်း 11: Tool Calling၊ SDK API တိုးချဲ့မှုနှင့် Model လွှမ်းခြုံမှု

### ထည့်သွင်းခဲ့သည်
- **အပိုင်း 11: Local Model များဖြင့် Tool Calling** — lab လမ်းညွှန်အသစ် (`labs/part11-tool-calling.md`) tool schema များ၊ အလှည့်များစွာပါ လုပ်ဆောင်မှု၊ tool ခေါ်ဆိုမှုများစွာ၊ custom tool များ၊ ChatClient tool calling နှင့် `tool_choice`
- **Python နမူနာ:** `python/foundry-local-tool-calling.py` — `get_weather`/`get_population` OpenAI SDK ကို အသုံးပြု၍ tool များဖြင့် tool calling
- **JavaScript နမူနာ:** `javascript/foundry-local-tool-calling.mjs` — SDK ၏ native ကို အသုံးပြု၍ tool calling `ChatClient` (`model.createChatClient()`)
- **C# နမူနာ:** `csharp/ToolCalling.cs` — `ChatTool.CreateFunctionTool()` OpenAI C# SDK ဖြင့် tool calling
- **အပိုင်း 2၊ လေ့ကျင့်ခန်း 7:** Native `ChatClient` — `model.createChatClient()` (JS) နှင့် `model.GetChatClientAsync()` (C#) တို့ကို OpenAI SDK ၏ အစားထိုးနည်းလမ်းများအဖြစ် အသုံးပြုနိုင်သည်
- **အပိုင်း 2၊ လေ့ကျင့်ခန်း 8:** Model မူကွဲများနှင့် ဟာ့ဒ်ဝဲရွေးချယ်မှု — `selectVariant()`, `variants`, NPU မူကွဲဇယား (model 7 ခု)
- **အပိုင်း 2၊ လေ့ကျင့်ခန်း 9:** Model အဆင့်မြှင့်တင်မှုများနှင့် စာရင်းအသစ်ပြင်ဆင်ခြင်း — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **အပိုင်း 2၊ လေ့ကျင့်ခန်း 10:** Reasoning model များ — `phi-4-mini-reasoning` နှင့် `<think>` tag ခွဲခြမ်းစိတ်ဖြာမှု ဥပမာများ
- **အပိုင်း 3၊ လေ့ကျင့်ခန်း 4:** `createChatClient` OpenAI SDK ၏ အစားထိုးနည်းလမ်းအဖြစ် အသုံးပြုနိုင်ပြီး streaming callback ပုံစံစာရွက်စာတမ်း ပါဝင်သည်
- **AGENTS.md:** Tool Calling၊ ChatClient နှင့် Reasoning Model များအတွက် coding စည်းမျဉ်းများကို ထည့်သွင်းခဲ့သည်

### ပြောင်းလဲထားသည်
- **အပိုင်း 1:** Model စာရင်းကို တိုးချဲ့ခဲ့သည် — phi-4-mini-reasoning၊ gpt-oss-20b၊ phi-4၊ qwen2.5-7b၊ qwen2.5-coder-7b၊ whisper-large-v3-turbo တို့ကို ထည့်သွင်းခဲ့သည်
- **အပိုင်း 2:** API ရည်ညွှန်းဇယားများကို တိုးချဲ့ခဲ့သည် — ထည့်သွင်းခဲ့သည် `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **အပိုင်း 2:** လေ့ကျင့်ခန်းအသစ်များအတွက် နေရာပေးရန် လေ့ကျင့်ခန်း 7-9 ကို 10-13 အဖြစ် နံပါတ်ပြန်စဉ်ခဲ့သည်
- **အပိုင်း 3:** Native ChatClient ပါဝင်စေရန် Key Takeaways ဇယားကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **README.md:** ကုဒ်နမူနာဇယားပါ အပိုင်း 11 ကဏ္ဍကို ထည့်သွင်းခဲ့သည်။ သင်ယူမှုရည်မှန်းချက်ကို ထည့်သွင်းခဲ့သည် #11; ပရောဂျက်ဖွဲ့စည်းပုံသစ်ပင်ကို အပ်ဒိတ်လုပ်ခဲ့သည်
- **csharp/Program.cs:** ထည့်သွင်းခဲ့သည် `toolcall` CLI router တွင် case ကို ထည့်သွင်းပြီး အကူအညီစာသားကို အပ်ဒိတ်လုပ်ခဲ့သည်

---

## 2026-03-09 — SDK v0.9.0 အပ်ဒိတ်၊ British English နှင့် အတည်ပြုစစ်ဆေးမှု

### ပြောင်းလဲထားသည်
- **ကုဒ်နမူနာအားလုံး (Python၊ JavaScript၊ C#):** Foundry Local SDK v0.9.0 API သို့ အပ်ဒိတ်လုပ်ခဲ့သည် — ပြင်ဆင်ခဲ့သည် `await catalog.getModel()` (ပျောက်နေခဲ့သည် `await`), အပ်ဒိတ်လုပ်ခဲ့သည် `FoundryLocalManager` init ပုံစံများ၊ endpoint ရှာဖွေမှုကို ပြင်ဆင်ခဲ့သည်
- **Lab လမ်းညွှန်အားလုံး (အပိုင်း 1-10):** British English သို့ ပြောင်းလဲခဲ့သည် (colour၊ catalogue၊ optimised စသည်တို့)
- **ဓာတ်ခွဲခန်းလမ်းညွှန်များအားလုံး:** v0.9.0 API မျက်နှာပြင်နှင့် ကိုက်ညီစေရန် SDK ကုဒ်နမူနာများကို အပ်ဒိတ်လုပ်ထားသည်
- **ဓာတ်ခွဲခန်းလမ်းညွှန်များအားလုံး:** API ကိုးကားဇယားများနှင့် လေ့ကျင့်ခန်းကုဒ်ဘလောက်များကို အပ်ဒိတ်လုပ်ထားသည်
- **JavaScript အရေးကြီးပြင်ဆင်ချက်:** ပျောက်နေသောအရာကို ထည့်သွင်းခဲ့သည် `await` တွင် `catalog.getModel()` — သည် တစ်ခုကို ပြန်ပေးခဲ့သည် `Promise` မဟုတ်သော `Model` အရာဝတ္ထု၊ ထို့ကြောင့် နောက်ဆက်တွဲလုပ်ဆောင်မှုများတွင် အမှားများကို တိတ်တဆိတ် ဖြစ်စေခဲ့သည်

### အတည်ပြုထားသည်
- Python နမူနာအားလုံးသည် Foundry Local ဝန်ဆောင်မှုနှင့် အောင်မြင်စွာ အလုပ်လုပ်သည်
- JavaScript နမူနာအားလုံး အောင်မြင်စွာ အလုပ်လုပ်သည် (Node.js 18 နှင့်အထက်)
- C# ပရောဂျက်ကို .NET 9.0 တွင် တည်ဆောက်ပြီး အလုပ်လုပ်စေနိုင်သည် (net8.0 SDK assembly နှင့် ရှေ့ပြန်လိုက်ဖက်မှုရှိသည်)
- အလုပ်ရုံတစ်လျှောက် ဖိုင် 29 ခုကို ပြင်ဆင်ပြီး အတည်ပြုထားသည်

---

## ဖိုင်အညွှန်း

| ဖိုင် | နောက်ဆုံးအပ်ဒိတ်လုပ်သည့်ရက် | ဖော်ပြချက် |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | မော်ဒယ်ကတ်တလောက်ကို တိုးချဲ့ထားသည် |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | လေ့ကျင့်ခန်း 7-10 အသစ်များ၊ API ဇယားများ တိုးချဲ့ထားသည် |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | လေ့ကျင့်ခန်း 4 အသစ် (ChatClient)၊ အနှစ်ချုပ်အချက်များကို အပ်ဒိတ်လုပ်ထားသည် |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + ဗြိတိသျှအင်္ဂလိပ် |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + ဗြိတိသျှအင်္ဂလိပ် |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + ဗြိတိသျှအင်္ဂလိပ် |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + ဗြိတိသျှအင်္ဂလိပ် |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid ပုံကြမ်း |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + ဗြိတိသျှအင်္ဂလိပ် |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid ပုံကြမ်း၊ Workshop Complete ကို အပိုင်း 11 သို့ ရွှေ့ထားသည် |
| `labs/part11-tool-calling.md` | 2026-03-11 | ဓာတ်ခွဲခန်းအသစ်၊ Mermaid ပုံကြမ်းများ၊ Workshop Complete အပိုင်း |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | အသစ်- tool calling နမူနာ |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | အသစ်- tool calling နမူနာ |
| `csharp/ToolCalling.cs` | 2026-03-10 | အသစ်- tool calling နမူနာ |
| `csharp/Program.cs` | 2026-03-10 | ထည့်သွင်းခဲ့သည် `toolcall` CLI အမိန့် |
| `README.md` | 2026-03-10 | အပိုင်း 11၊ ပရောဂျက်ဖွဲ့စည်းပုံ |
| `AGENTS.md` | 2026-03-10 | Tool calling + ChatClient သုံးစွဲပုံစံများ |
| `KNOWN-ISSUES.md` | 2026-03-11 | ဖြေရှင်းပြီးသော Issue ကို ဖယ်ရှားခဲ့သည် #7၊ ဖွင့်ထားဆဲ issue 6 ခု ကျန်ရှိသည် |
| `csharp/csharp.csproj` | 2026-03-11 | ပလက်ဖောင်းစုံ TFM၊ WinML/အခြေခံ SDK conditional refs |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | ပလက်ဖောင်းစုံ TFM၊ RID ကို အလိုအလျောက်ရှာဖွေသည် |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | ပလက်ဖောင်းစုံ TFM၊ RID ကို အလိုအလျောက်ရှာဖွေသည် |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try ကို ဖယ်ရှားခဲ့သည်/catch အစားထိုးဖြေရှင်းနည်း |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try ကို ဖယ်ရှားခဲ့သည်/catch အစားထိုးဖြေရှင်းနည်း |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try ကို ဖယ်ရှားခဲ့သည်/catch အစားထိုးဖြေရှင်းနည်း |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try ကို ဖယ်ရှားခဲ့သည်/catch အစားထိုးဖြေရှင်းနည်း |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try ကို ဖယ်ရှားခဲ့သည်/catch အစားထိုးဖြေရှင်းနည်း |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | ပလက်ဖောင်းစုံ .csproj နမူနာ |
| `AGENTS.md` | 2026-03-11 | အပ်ဒိတ်လုပ်ထားသော C# packages နှင့် TFM အသေးစိတ်များ |
| `CHANGELOG.md` | 2026-03-11 | ဤဖိုင် |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->