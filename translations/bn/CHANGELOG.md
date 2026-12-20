# পরিবর্তন-তালিকা — Foundry Local Workshop

এই কর্মশালার উল্লেখযোগ্য সব পরিবর্তন নিচে নথিবদ্ধ করা হয়েছে।

---

## অপ্রকাশিত — SDK এবং কর্মশালার হালনাগাদ

### পরিবর্তিত
- Python, JavaScript এবং C# নমুনা ও Zava ব্যাকএন্ডগুলোকে বর্তমান Foundry Local SDK API-তে স্থানান্তর করা হয়েছে; এর মধ্যে Python Agent Framework সংযোগকারী এবং নেটিভ অডিও সেশনও রয়েছে।
- কর্মশালার পূর্বশর্তগুলো Python 3.11–3.14, Node.js 22+ এবং .NET 10-এ হালনাগাদ করা হয়েছে, এবং JavaScript প্যাকেজের ইঞ্জিনের প্রয়োজনীয়তাগুলো সামঞ্জস্য করা হয়েছে।
- বর্তমান CLI কমান্ড, মডেলের সক্ষমতা শনাক্তকরণ, SDK জীবনচক্র এবং কাস্টম মডেল নিবন্ধনের জন্য ইংরেজি ল্যাব নির্দেশিকা ও README হালনাগাদ করা হয়েছে।
- বর্তমান SDK সংস্করণ ও হার্ডওয়্যারের সঙ্গে কোন ঐতিহাসিক পরিচিত সমস্যাগুলো এখনও যাচাই করা দরকার, তা স্পষ্ট করা হয়েছে।
- যাচাইকরণ প্রতিবেদন যোগ করা হয়েছে এবং নির্দেশিত SDK ও এজেন্ট অনুশীলনগুলো পুনরুদ্ধার করা হয়েছে।
- NPU যাচাইকরণ স্ক্রিপ্টটিকে নির্দিষ্ট কোনো চেকআউট বা হার্ডওয়্যার বিবরণের ওপর নির্ভরশীল না করে তৈরি করা হয়েছে।
- মূল C# প্রকল্পের জন্য Agent Framework 1.28.0 নির্বাচন করা হয়েছে এবং একক-এজেন্ট ল্যাবে সংস্করণটি উল্লেখ করা হয়েছে।
- JavaScript SDK-কে 2.5.0-এ হালনাগাদ করা হয়েছে এবং চ্যাট ও ট্রান্সক্রিপশনের জন্য নেটিভ সেশন ব্যবহার করা হয়েছে।

### সংশোধিত
- মূল্যায়নের নমুনাগুলোতে বিচারকের অপ্রত্যাশিত প্রতিক্রিয়া একইভাবে সামলানো হয়েছে, কোনো ডিফল্ট স্কোর উদ্ভাবন না করে।
- অপ্রাপ্য Olive রেসিপির লিংকের বদলে সচল Olive ডকুমেন্টেশনের লিংক দেওয়া হয়েছে।
- JavaScript ওয়েব সার্ভারের শেয়ার করা Zava UI-এর পথ সংশোধন করা হয়েছে।
- আপস্ট্রিম অ্যাঙ্কর পরিবর্তিত হওয়ার পর প্ল্যাটফর্মের তথ্যের লিংক হালনাগাদ করা হয়েছে।
- নতুন তৈরি হওয়া নমুনা WAV ফাইল এবং স্থানীয় পরিবেশ-ফাইলের বিভিন্ন রূপ উপেক্ষা করা হয়েছে।
- তৈরি হওয়া অডিও ফাইল অনুপস্থিত বা খালি থাকলে ত্রুটি দেখানো হয় এবং বিদ্যমান ফাইলগুলো আলাদাভাবে গণনা করা হয়।
- Python নমুনা ও ক্যাপস্টোনের lint-সংক্রান্ত সমস্যাগুলো সমাধান করা হয়েছে।
- Python ক্যাপস্টোনের রিভিশন ও চূড়ান্ত মূল্যায়ন ইভেন্টগুলো যথাযথভাবে NDJSON হিসেবে ফ্রেমবদ্ধ রাখা হয়েছে।
- অবৈধ ক্যাপস্টোন এডিটরের সিদ্ধান্তকে গ্রহণযোগ্যতা হিসেবে না ধরে প্রত্যাখ্যান করা হয়েছে।
- JavaScript এবং C# ট্রান্সক্রিপশন নমুনায় বর্ধিত বা অতিরিক্ত RIFF chunk-যুক্ত WAV ফাইলের PCM অডিও অক্ষত রাখা হয়েছে।
- নমুনা অডিও নির্দেশিকার অংশ নম্বর, সময়কাল এবং তৈরির নির্দেশনা সংশোধন করা হয়েছে।

---

## 2026-03-11 — পার্ট 12 ও 13, ওয়েব UI, Whisper পুনর্লিখন, WinML/QNN সংশোধন এবং যাচাইকরণ

### যোগ করা হয়েছে
- **পার্ট 12: Zava Creative Writer-এর জন্য ওয়েব UI তৈরি** — নতুন ল্যাব নির্দেশিকা (`labs/part12-zava-ui.md`) যার অনুশীলনে রয়েছে streaming NDJSON, ব্রাউজার `ReadableStream`ভিত্তিক লাইভ এজেন্ট স্ট্যাটাস ব্যাজ এবং রিয়েল-টাইমে নিবন্ধের লেখা স্ট্রিম করা
- **পার্ট 13: কর্মশালা সম্পন্ন** — নতুন সারসংক্ষেপ ল্যাব (`labs/part13-workshop-complete.md`) যাতে রয়েছে ১২টি পার্টের পর্যালোচনা, আরও কিছু ধারণা এবং রিসোর্সের লিংক
- **Zava UI ফ্রন্টএন্ড:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — সব তিনটি ব্যাকএন্ডে ব্যবহৃত শেয়ার করা vanilla HTML/CSS/JS ব্রাউজার ইন্টারফেস
- **JavaScript HTTP সার্ভার:** `zava-creative-writer-local/src/javascript/server.mjs` — ব্রাউজার থেকে ব্যবহারের জন্য orchestrator-কে মোড়ানো নতুন Express-ধাঁচের HTTP সার্ভার
- **C# ASP.NET Core ব্যাকএন্ড:** `zava-creative-writer-local/src/csharp-web/Program.cs` এবং `ZavaCreativeWriterWeb.csproj` — UI পরিবেশন ও NDJSON স্ট্রিম করার নতুন minimal API প্রকল্প
- **অডিও নমুনা জেনারেটর:** `samples/audio/generate_samples.py` — অফলাইন TTS স্ক্রিপ্ট, যা ব্যবহার করে `pyttsx3` পার্ট 9-এর জন্য Zava-থিমযুক্ত WAV ফাইল তৈরি করে
- **অডিও নমুনা:** `samples/audio/zava-full-project-walkthrough.wav` — ট্রান্সক্রিপশন পরীক্ষার জন্য নতুন, দীর্ঘতর অডিও নমুনা
- **যাচাইকরণ স্ক্রিপ্ট:** `validate-npu-workaround.ps1` — NPU যাচাই করার স্বয়ংক্রিয় PowerShell স্ক্রিপ্ট/QNN-এর বিকল্প সমাধানটি সব C# নমুনায়
- **Mermaid ডায়াগ্রামের SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML-এর ক্রস-প্ল্যাটফর্ম সমর্থন:** তিনটি C# `.csproj` ফাইল (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) এখন ক্রস-প্ল্যাটফর্ম সমর্থনের জন্য conditional TFM এবং পরস্পর-বর্জনশীল প্যাকেজ রেফারেন্স ব্যবহার করে। Windows-এ: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (QNN EP প্লাগইনসহ superset)। Windows-বহির্ভূত সিস্টেমে: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (বেস SDK)। Zava প্রকল্পগুলোতে হার্ডকোড করা `win-arm64` RID-এর বদলে স্বয়ংক্রিয় শনাক্তকরণ ব্যবহার করা হয়েছে। একটি transitive dependency-র বিকল্প সমাধানে `Microsoft.ML.OnnxRuntime.Gpu.Linux` থেকে নেটিভ অ্যাসেট বাদ দেওয়া হয়েছে, কারণ এতে ত্রুটিপূর্ণ win-arm64 রেফারেন্স রয়েছে। আগের try/catch NPU বিকল্প সমাধানটি সব ৭টি C# ফাইল থেকে সরানো হয়েছে।

### পরিবর্তিত
- **পার্ট 9 (Whisper):** বড় ধরনের পুনর্লিখন — JavaScript এখন হাতে করা ONNX Runtime inference-এর বদলে SDK-র বিল্ট-ইন `AudioClient` (`model.createAudioClient()`) ব্যবহার করে; JS/ও# `AudioClient` Python ONNX Runtime পদ্ধতির সঙ্গে তুলনা প্রতিফলিত করতে স্থাপত্যের বর্ণনা, তুলনামূলক সারণি এবং পাইপলাইন ডায়াগ্রাম হালনাগাদ করা হয়েছে
- **পার্ট 11:** নেভিগেশন লিংক হালনাগাদ করা হয়েছে (এখন পার্ট 12-এ যায়); tool-calling flow ও sequence-এর rendered SVG ডায়াগ্রাম যোগ করা হয়েছে
- **পার্ট 10:** কর্মশালা শেষ হওয়ার বদলে পার্ট 12-এর মধ্য দিয়ে যাওয়ার জন্য নেভিগেশন হালনাগাদ করা হয়েছে
- **Python Whisper (`foundry-local-whisper.py`):** অতিরিক্ত অডিও নমুনা এবং উন্নত ত্রুটি সামলানোর ব্যবস্থা যোগ করে বিস্তৃত করা হয়েছে
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** ব্যবহারের জন্য পুনর্লিখন করা হয়েছে `model.createAudioClient()` এর সঙ্গে `audioClient.transcribe()` হাতে করা ONNX Runtime সেশনের বদলে
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API-এর পাশাপাশি static UI ফাইল পরিবেশনের জন্য হালনাগাদ করা হয়েছে
- **Zava C# কনসোল (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU বিকল্প সমাধান সরানো হয়েছে (এখন WinML প্যাকেজে সামলানো হয়)
- **README.md:** কোড নমুনার সারণি ও ব্যাকএন্ড সংযোজনসহ পার্ট 12-এর বিভাগ যোগ করা হয়েছে; পার্ট 13-এর বিভাগ যোগ করা হয়েছে; শেখার লক্ষ্য ও প্রকল্পের কাঠামো হালনাগাদ করা হয়েছে
- **KNOWN-ISSUES.md:** সমাধান হওয়া সমস্যা সরানো হয়েছে #7 (C# SDK NPU Model Variant — এখন WinML প্যাকেজে সামলানো হয়)। বাকি সমস্যাগুলোর নম্বর বদলে #1–#৬ করা হয়েছে। .NET SDK 10.0.104-সহ পরিবেশের বিবরণ হালনাগাদ করা হয়েছে
- **AGENTS.md:** নতুন `zava-creative-writer-local` এন্ট্রিসহ প্রকল্পের কাঠামোর ট্রি হালনাগাদ করা হয়েছে (`ui/`, `csharp-web/`, `server.mjs`); C# মূল প্যাকেজ এবং conditional TFM-এর বিবরণ হালনাগাদ করা হয়েছে
- **ল্যাব/part2-foundry-local-sdk.md:** হালনাগাদ করা হয়েছে `.csproj` conditional TFM, পরস্পর-বর্জনশীল প্যাকেজ রেফারেন্স এবং ব্যাখ্যামূলক নোটসহ সম্পূর্ণ ক্রস-প্ল্যাটফর্ম পদ্ধতি দেখানোর জন্য

### যাচাই করা হয়েছে
- সব ৩টি C# প্রকল্প (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64-এ সফলভাবে বিল্ড হয়
- চ্যাট নমুনা (`dotnet run chat`): মডেল লোড হয় `phi-3.5-mini-instruct-qnn-npu:1` WinML-এর মাধ্যমে/QNN — NPU ভ্যারিয়েন্ট CPU fallback ছাড়াই সরাসরি লোড হয়
- এজেন্ট নমুনা (`dotnet run agent`): বহু-টার্ন কথোপকথনসহ শুরু থেকে শেষ পর্যন্ত চলে, exit code 0
- Foundry Local CLI v0.8.117 এবং .NET SDK 9.0.312-এ SDK v0.9.0

---

## 2026-03-11 — কোড সংশোধন, মডেল পরিষ্কারকরণ, Mermaid ডায়াগ্রাম এবং যাচাইকরণ

### সংশোধিত
- **সব ২১টি কোড নমুনা (৭টি Python, ৭টি JavaScript, ৭টি C#):** OGA মেমরি লিকের সতর্কতা সমাধানে প্রস্থানকালে cleanup যোগ করা হয়েছে `model.unload()` / `unload_model()` / `model.UnloadAsync()` পরিচিত সমস্যা (csharp #4)
- **WhisperTranscription.cs/ভঙ্গুর:** আপেক্ষিক পথের বদলে `AppContext.BaseDirectory` ডিরেক্টরিগুলোর ওপরের দিকে খুঁজে `FindSamplesDirectory()` নির্ভরযোগ্যভাবে খুঁজে বের করার ব্যবস্থা করা হয়েছে `samples/audio` পরিচিত সমস্যা (csharp #7)
- **csharp.csproj/হার্ডকোড করা:** এর বদলে স্বয়ংক্রিয় শনাক্তকরণে fallback ব্যবহার করা হয়েছে `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` যাতে `$(NETCoreSdkRuntimeIdentifier)` সব প্ল্যাটফর্মে কাজ করে `dotnet run` ফ্ল্যাগ ছাড়াই `-r` Foundry-Local ([পরিবর্তিত#497](https://github.com/microsoft/Foundry-Local/issues/497))

### পার্ট 8
- **eval-নির্ভর iteration loop-এর ASCII বক্স ডায়াগ্রামের বদলে rendered SVG ছবি ব্যবহার করা হয়েছে:** পার্ট 10
- **কম্পাইলেশন পাইপলাইন ডায়াগ্রামের ASCII তীরের বদলে rendered SVG ছবি ব্যবহার করা হয়েছে:** পার্ট 11
- **tool-calling flow ও sequence ডায়াগ্রাম rendered SVG ছবিতে রূপান্তর করা হয়েছে:** পার্ট 10
- **"Workshop Complete:** " বিভাগটি পার্ট 11-এ সরানো হয়েছে!চূড়ান্ত ল্যাব (; এর বদলে "Next Steps" লিংক যোগ করা হয়েছে)KNOWN-ISSUES.md
- **CLI v0.8.117-এর সঙ্গে সব সমস্যার সম্পূর্ণ পুনরায় যাচাই। সমাধান হওয়াগুলো সরানো হয়েছে: OGA মেমরি লিক:** cleanup যোগ করা হয়েছে (, Whisper-এর পথ)FindSamplesDirectory (, HTTP 500-সহ দীর্ঘস্থায়ী inference)পুনরুৎপাদন করা যায়নি, (সীমাবদ্ধতা [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice এখন কাজ করে (এবং qwen2.5-0.5b-এ নির্দিষ্ট function লক্ষ্য নির্ধারণসহ `"required"` . JS Whisper সমস্যা হালনাগাদ করা হয়েছে — এখন সব ফাইলই খালি)বাইনারি আউটপুট ফেরত দেয়/v0.9.x থেকে regression, গুরুত্ব Major-এ উন্নীত (। হালনাগাদ করা হয়েছে)৪টি C #স্বয়ংক্রিয় শনাক্তকরণ-ভিত্তিক RID বিকল্প সমাধান এবং# লিংকসহ। ৭টি খোলা সমস্যা বাকি রয়েছে। [#497](https://github.com/microsoft/Foundry-Local/issues/497) javascript
- **foundry-local-whisper.mjs/cleanup ভেরিয়েবলের নাম সংশোধন করা হয়েছে:** যাচাই করা হয়েছে (`whisperModel` → `model`)

### Python:
- — cleanup-সহ সফলভাবে চালানো হয়েছে `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` JavaScript:
- — cleanup-সহ সফলভাবে চালানো হয়েছে `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` C
- ০টি সতর্কতা ও ০টি ত্রুটিসহ সফল হয়#: `dotnet build` net9.0 টার্গেট (সব ৭টি Python ফাইলের)
- syntax পরীক্ষা পাস হয়েছে `py_compile` সব ৭টি JavaScript ফাইল
- syntax যাচাই পাস করেছে `node --check` 2026-03-10 — পার্ট 11: Tool Calling, SDK API সম্প্রসারণ এবং মডেল কভারেজ

---

## যোগ করা হয়েছে

### পার্ট 11: লোকাল মডেল দিয়ে Tool Calling
- **— নতুন ল্যাব নির্দেশিকা** যাতে রয়েছে tool schema, বহু-টার্ন flow, একাধিক tool call, কাস্টম tool, ChatClient tool calling এবং (`labs/part11-tool-calling.md`) ৮টি অনুশীলন `tool_choice`
- **— ব্যবহার করে tool calling:** `python/foundry-local-tool-calling.py` OpenAI SDK-এর tool-গুলো `get_weather`/`get_population` JavaScript নমুনা
- **— SDK-র নেটিভ:** `javascript/foundry-local-tool-calling.mjs` ব্যবহার করে tool calling `ChatClient` (`model.createChatClient()`)
- **C# নমুনা:** `csharp/ToolCalling.cs` — ব্যবহার করে tool calling `ChatTool.CreateFunctionTool()` OpenAI C# SDK-এর সঙ্গে
- **পার্ট 2, অনুশীলন 7:** নেটিভ `ChatClient` — `model.createChatClient()` (JS) এবং `model.GetChatClientAsync()` (C#) OpenAI SDK-এর বিকল্প হিসেবে
- **পার্ট 2, অনুশীলন 8:** মডেলের ভ্যারিয়েন্ট ও হার্ডওয়্যার নির্বাচন — `selectVariant()`, `variants`, NPU ভ্যারিয়েন্টের সারণি (৭টি মডেল)
- **পার্ট 2, অনুশীলন 9:** মডেল আপগ্রেড ও ক্যাটালগ হালনাগাদ — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **পার্ট 2, অনুশীলন 10:** রিজনিং মডেল — `phi-4-mini-reasoning` সহ `<think>` tag parsing-এর উদাহরণ
- **পার্ট 3, অনুশীলন 4:** `createChatClient` OpenAI SDK-এর বিকল্প হিসেবে, streaming callback pattern-এর ডকুমেন্টেশনসহ
- **AGENTS.md:** Tool Calling, ChatClient এবং Reasoning Models-এর কোডিং নিয়ম যোগ করা হয়েছে

### পরিবর্তিত
- **পার্ট 1:** মডেলের ক্যাটালগ বিস্তৃত করা হয়েছে — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo যোগ করা হয়েছে
- **পার্ট 2:** API রেফারেন্সের সারণি বিস্তৃত করা হয়েছে — যোগ করা হয়েছে `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **পার্ট 2:** নতুন অনুশীলনের জন্য ৭–৯ নম্বর অনুশীলনকে ১০–১৩ করা হয়েছে
- **পার্ট 3:** নেটিভ ChatClient অন্তর্ভুক্ত করতে Key Takeaways সারণি হালনাগাদ করা হয়েছে
- **README.md:** কোড নমুনার সারণিসহ পার্ট 11-এর বিভাগ যোগ করা হয়েছে; শেখার লক্ষ্য যোগ করা হয়েছে #১১; প্রকল্পের কাঠামোর ট্রি হালনাগাদ করা হয়েছে
- **csharp/Program.cs:** CLI router-এ `toolcall` case যোগ করা হয়েছে এবং সহায়তা লেখা হালনাগাদ করা হয়েছে

---

## 2026-03-09 — SDK v0.9.0 হালনাগাদ, ব্রিটিশ ইংরেজি এবং যাচাইকরণ

### পরিবর্তিত
- **সব কোড নমুনা (Python, JavaScript, C#):** Foundry Local SDK v0.9.0 API-তে হালনাগাদ করা হয়েছে — সংশোধন করা হয়েছে `await catalog.getModel()` (অনুপস্থিত ছিল `await`), হালনাগাদ করা হয়েছে `FoundryLocalManager` init প্যাটার্ন, endpoint শনাক্তকরণ সংশোধন করা হয়েছে
- **সব ল্যাব নির্দেশিকা (পার্ট 1–10):** ব্রিটিশ ইংরেজিতে রূপান্তর করা হয়েছে (colour, catalogue, optimised ইত্যাদি।)
- **সব ল্যাব গাইড:** v0.9.0 API-র সঙ্গে মিলিয়ে SDK কোডের উদাহরণগুলো হালনাগাদ করা হয়েছে
- **সব ল্যাব গাইড:** API রেফারেন্স টেবিল এবং অনুশীলনের কোড ব্লকগুলো হালনাগাদ করা হয়েছে
- **JavaScript-এর গুরুত্বপূর্ণ সংশোধন:** অনুপস্থিত `await` -এ `catalog.getModel()` — একটি ফেরত দিত `Promise` নয় এমন একটি `Model` অবজেক্ট, যার ফলে পরবর্তী ধাপে নীরবে ত্রুটি ঘটত

### যাচাই করা হয়েছে
- সব Python নমুনা Foundry Local পরিষেবার সঙ্গে সফলভাবে চলে
- সব JavaScript নমুনা সফলভাবে চলে (Node.js 18+)
- C# প্রকল্পটি .NET 9.0-এ বিল্ড হয় এবং চলে (net8.0 SDK assembly থেকে ফরওয়ার্ড-কম্প্যাটিবল)
- ওয়ার্কশপজুড়ে ২৯টি ফাইল পরিবর্তন ও যাচাই করা হয়েছে

---

## ফাইল সূচি

| ফাইল | সর্বশেষ হালনাগাদ | বিবরণ |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | মডেলের তালিকা সম্প্রসারিত করা হয়েছে |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | নতুন অনুশীলন ৭–১০, API টেবিল সম্প্রসারিত |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | নতুন অনুশীলন ৪ (ChatClient), মূল শিক্ষণীয় বিষয়গুলো হালনাগাদ করা হয়েছে |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + ব্রিটিশ ইংরেজি |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + ব্রিটিশ ইংরেজি |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + ব্রিটিশ ইংরেজি |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + ব্রিটিশ ইংরেজি |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid ডায়াগ্রাম |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + ব্রিটিশ ইংরেজি |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid ডায়াগ্রাম, Workshop Complete-কে Part 11-এ সরানো হয়েছে |
| `labs/part11-tool-calling.md` | 2026-03-11 | নতুন ল্যাব, Mermaid ডায়াগ্রাম, Workshop Complete বিভাগ |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | নতুন: টুল কলিংয়ের নমুনা |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | নতুন: টুল কলিংয়ের নমুনা |
| `csharp/ToolCalling.cs` | 2026-03-10 | নতুন: টুল কলিংয়ের নমুনা |
| `csharp/Program.cs` | 2026-03-10 | যোগ করা হয়েছে `toolcall` CLI কমান্ড |
| `README.md` | 2026-03-10 | Part 11, প্রকল্পের কাঠামো |
| `AGENTS.md` | 2026-03-10 | টুল কলিং + ChatClient-এর রীতি |
| `KNOWN-ISSUES.md` | 2026-03-11 | সমাধান হওয়া ইস্যুটি সরানো হয়েছে #৭টি, ৬টি খোলা ইস্যু বাকি |
| `csharp/csharp.csproj` | 2026-03-11 | ক্রস-প্ল্যাটফর্ম TFM, WinML/বেস SDK-এর শর্তসাপেক্ষ রেফারেন্স |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | ক্রস-প্ল্যাটফর্ম TFM, স্বয়ংক্রিয়ভাবে RID শনাক্ত |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | ক্রস-প্ল্যাটফর্ম TFM, স্বয়ংক্রিয়ভাবে RID শনাক্ত |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try সরানো হয়েছে/catch-এর বিকল্প ব্যবস্থা |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try সরানো হয়েছে/catch-এর বিকল্প ব্যবস্থা |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try সরানো হয়েছে/catch-এর বিকল্প ব্যবস্থা |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try সরানো হয়েছে/catch-এর বিকল্প ব্যবস্থা |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try সরানো হয়েছে/catch-এর বিকল্প ব্যবস্থা |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | ক্রস-প্ল্যাটফর্ম .csproj উদাহরণ |
| `AGENTS.md` | 2026-03-11 | C প্যাকেজ# প্যাকেজ এবং TFM-এর বিবরণ |
| `CHANGELOG.md` | 2026-03-11 | এই ফাইল |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->