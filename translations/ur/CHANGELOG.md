# تبدیلیوں کا ریکارڈ — Foundry Local Workshop

اس ورکشاپ کی تمام قابلِ ذکر تبدیلیاں ذیل میں درج ہیں۔

---

## غیر جاری — SDK اور ورکشاپ کی تجدید

### تبدیلیاں
- Python، JavaScript اور C# کے نمونوں اور Zava بیک اینڈز کو موجودہ Foundry Local SDK APIs پر منتقل کیا، جن میں Python Agent Framework کنیکٹر اور مقامی آڈیو سیشنز شامل ہیں۔
- ورکشاپ کے تقاضوں کو Python 3.11–3.14، Node.js 22+ اور .NET 10 کے مطابق اپ ڈیٹ کیا، اور JavaScript پیکیج کے انجن کے تقاضوں کو بھی ہم آہنگ کیا۔
- انگریزی لیب گائیڈز اور README کو موجودہ CLI کمانڈز، ماڈل کی صلاحیتوں کی دریافت، SDK لائف سائیکل اور کسٹم ماڈل کی رجسٹریشن کے لیے تازہ کیا۔
- واضح کیا کہ سابقہ معلوم مسائل میں سے کن کی موجودہ SDK ورژنز اور ہارڈویئر کے ساتھ اب بھی توثیق درکار ہے۔
- توثیقی رپورٹ شامل کی اور رہنمائی کے ساتھ SDK اور ایجنٹ کی مشقیں بحال کیں۔
- NPU توثیقی اسکرپٹ کو کسی مخصوص چیک آؤٹ یا ہارڈویئر کی تفصیل سے آزاد بنایا۔
- مرکزی C# پروجیکٹ کے لیے Agent Framework 1.28.0 منتخب کیا اور واحد ایجنٹ والی لیب میں اس ورژن کا ذکر کیا۔
- JavaScript SDK کو 2.5.0 پر اپ ڈیٹ کیا اور چیٹ اور نقلِ گفتار کے لیے مقامی سیشنز استعمال کیے۔

### درست کیا
- تشخیصی نمونوں میں جج کے غیر متوقع جوابات کو یکساں طور پر سنبھالا، اور طے شدہ اسکور خود سے نہیں بنائے۔
- دستیاب نہ ہونے والے Olive recipes لنک کی جگہ قابلِ رسائی Olive دستاویزات کا لنک دیا۔
- JavaScript ویب سرور کا مشترکہ Zava UI تک راستہ درست کیا۔
- اپ اسٹریم اینکر تبدیل ہونے کے بعد پلیٹ فارم کی معلومات کا لنک اپ ڈیٹ کیا۔
- نئی تخلیق شدہ نمونہ WAV فائلوں اور مقامی ماحول کی فائلوں کی مختلف صورتوں کو نظر انداز کیا۔
- تخلیق شدہ آڈیو فائلوں کے غائب یا خالی ہونے کی اطلاع بطور خرابی دی اور موجود فائلوں کی الگ گنتی کی۔
- Python نمونوں اور کیپسٹون میں lint کی خامیوں کو دور کیا۔
- Python کیپسٹون کی ترمیم اور حتمی جانچ کے ایونٹس کو درست طور پر NDJSON کی شکل میں رکھا۔
- کیپسٹون ایڈیٹر کے غلط فیصلوں کو قبولیت سمجھنے کے بجائے مسترد کیا۔
- JavaScript اور C# کے نقلِ گفتار کے نمونوں میں اضافی یا توسیع شدہ RIFF حصوں والی WAV فائلوں کا PCM آڈیو محفوظ رکھا۔
- نمونہ آڈیو گائیڈ کا حصہ نمبر، دورانیے اور تخلیق کی ہدایات درست کیں۔

---

## 2026-03-11 — حصہ 12 اور 13، ویب UI، Whisper کی نئی تحریر، WinML/QNN کی اصلاح، اور توثیق

### شامل کیا
- **حصہ 12: Zava Creative Writer کے لیے ویب UI بنانا** — نئی لیب گائیڈ (`labs/part12-zava-ui.md`) جس میں NDJSON کی اسٹریمنگ، براؤزر `ReadableStream`، براہِ راست ایجنٹ اسٹیٹس بیجز، اور مضمون کے متن کی حقیقی وقت میں اسٹریمنگ کی مشقیں شامل ہیں
- **حصہ 13: ورکشاپ مکمل** — نئی خلاصہ لیب (`labs/part13-workshop-complete.md`) جس میں تمام 12 حصوں کا اعادہ، مزید تجاویز اور وسائل کے لنکس شامل ہیں
- **Zava UI فرنٹ اینڈ:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — مشترکہ سادہ HTML/CSS/JS براؤزر انٹرفیس، جسے تینوں بیک اینڈ استعمال کرتے ہیں
- **JavaScript HTTP سرور:** `zava-creative-writer-local/src/javascript/server.mjs` — نیا Express طرز کا HTTP سرور، جو براؤزر کے ذریعے رسائی کے لیے آرکیسٹریٹر کو لپیٹتا ہے
- **C# ASP.NET Core بیک اینڈ:** `zava-creative-writer-local/src/csharp-web/Program.cs` اور `ZavaCreativeWriterWeb.csproj` — نیا کم سے کم API پروجیکٹ، جو UI فراہم کرتا اور NDJSON کی اسٹریمنگ کرتا ہے
- **آڈیو نمونہ جنریٹر:** `samples/audio/generate_samples.py` — آف لائن TTS اسکرپٹ، جو `pyttsx3` استعمال کرکے حصہ 9 کے لیے Zava تھیم والی WAV فائلیں بناتا ہے
- **آڈیو نمونہ:** `samples/audio/zava-full-project-walkthrough.wav` — نقلِ گفتار کی جانچ کے لیے نیا طویل آڈیو نمونہ
- **توثیقی اسکرپٹ:** `validate-npu-workaround.ps1` — NPU/QNN حل کی تمام C# نمونوں میں توثیق کے لیے خودکار PowerShell اسکرپٹ
- **Mermaid ڈایاگرام SVGs:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML کی کراس پلیٹ فارم معاونت:** تمام 3 C# `.csproj` فائلیں (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) اب کراس پلیٹ فارم معاونت کے لیے مشروط TFM اور باہم غیر موافق پیکیج حوالہ جات استعمال کرتی ہیں۔ Windows پر: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (ایسا سپر سیٹ جس میں QNN EP پلگ اِن شامل ہے). غیر Windows پر: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (بنیادی SDK). Zava پروجیکٹس میں ہارڈ کوڈ کیا گیا `win-arm64` RID خودکار شناخت سے بدل دیا گیا۔ ایک بالواسطہ انحصار کے حل میں `Microsoft.ML.OnnxRuntime.Gpu.Linux` سے مقامی اثاثے خارج کیے گئے، جس میں win-arm64 کا ٹوٹا ہوا حوالہ موجود ہے۔ سابقہ try/catch NPU حل تمام 7 C# فائلوں سے ہٹا دیا گیا ہے۔

### تبدیلیاں
- **حصہ 9 (Whisper):** بڑی نئی تحریر — JavaScript اب دستی ONNX Runtime inference کے بجائے SDK کا اندرونی `AudioClient` (`model.createAudioClient()`) استعمال کرتا ہے؛ JS/C# `AudioClient` کے طریقۂ کار اور Python ONNX Runtime کے طریقۂ کار کے مطابق فنِ تعمیر کی وضاحتیں، تقابلی جدول اور پائپ لائن ڈایاگرام اپ ڈیٹ کیے گئے
- **حصہ 11:** نیویگیشن لنکس اپ ڈیٹ کیے (اب حصہ 12 کی طرف اشارہ کرتے ہیں)؛ ٹول کالنگ کے بہاؤ اور سلسلے کے لیے رینڈر کردہ SVG ڈایاگرام شامل کیے
- **حصہ 10:** نیویگیشن اپ ڈیٹ کرکے ورکشاپ کے اختتام کے بجائے حصہ 12 کی طرف لے جایا
- **Python Whisper (`foundry-local-whisper.py`):** مزید آڈیو نمونوں اور بہتر خرابی سنبھالنے کے ساتھ توسیع دی گئی
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** دوبارہ لکھا گیا تاکہ یہ `model.createAudioClient()` کو `audioClient.transcribe()` دستی ONNX Runtime سیشنز کے بجائے استعمال کرے
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** API کے ساتھ جامد UI فائلیں بھی فراہم کرنے کے لیے اپ ڈیٹ کیا
- **Zava C# کنسول (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU حل ہٹا دیا گیا (اب WinML پیکیج اس کا انتظام کرتا ہے)
- **README.md:** کوڈ کے نمونوں کے جدولوں اور بیک اینڈ اضافوں کے ساتھ حصہ 12 کا سیکشن شامل کیا؛ حصہ 13 کا سیکشن شامل کیا؛ سیکھنے کے مقاصد اور پروجیکٹ کی ساخت اپ ڈیٹ کی
- **KNOWN-ISSUES.md:** حل شدہ مسئلہ ہٹا دیا #7 (C# SDK NPU ماڈل کی قسم — اب WinML پیکیج اس کا انتظام کرتا ہے). باقی مسائل کو دوبارہ نمبر دیا گیا #1–#6۔ ماحول کی تفصیلات کو .NET SDK 10.0.104 کے ساتھ اپ ڈیٹ کیا
- **AGENTS.md:** نئی `zava-creative-writer-local` اندراجات کے ساتھ پروجیکٹ کی ساخت کا درخت اپ ڈیٹ کیا (`ui/`, `csharp-web/`, `server.mjs`)؛ C# کے اہم پیکیجز اور مشروط TFM کی تفصیلات اپ ڈیٹ کیں
- **لیبز/part2-foundry-local-sdk.md:** اپ ڈیٹ شدہ `.csproj` مثال میں مشروط TFM، باہم غیر موافق پیکیج حوالہ جات اور وضاحتی نوٹ کے ساتھ مکمل کراس پلیٹ فارم طریقۂ کار دکھایا گیا ہے

### توثیق کی
- تمام 3 C# پروجیکٹس (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Windows ARM64 پر کامیابی سے بن جاتے ہیں
- چیٹ نمونہ (`dotnet run chat`): ماڈل بطور `phi-3.5-mini-instruct-qnn-npu:1` WinML کے ذریعے لوڈ ہوتا ہے/QNN — NPU کی قسم براہِ راست لوڈ ہوتی ہے، CPU پر واپس جانے کے بغیر
- ایجنٹ نمونہ (`dotnet run agent`): متعدد ادوار کی گفتگو کے ساتھ ابتدا سے آخر تک چلتا ہے، ایگزٹ کوڈ 0
- .NET SDK 9.0.312 پر Foundry Local CLI v0.8.117 اور SDK v0.9.0

---

## 2026-03-11 — کوڈ کی اصلاحات، ماڈل کی صفائی، Mermaid ڈایاگرام اور توثیق

### درست کیا
- **تمام 21 کوڈ نمونے (7 Python، 7 JavaScript، 7 C#):** بند ہوتے وقت صفائی شامل کی `model.unload()` / `unload_model()` / `model.UnloadAsync()` تاکہ OGA میموری لیک کی تنبیہی پیغامات دور ہوں (معلوم مسئلہ #4)
- **csharp/WhisperTranscription.cs:** غیر مستحکم `AppContext.BaseDirectory` نسبتی راستے کی جگہ `FindSamplesDirectory()` ایسا طریقہ استعمال کیا جو تلاش کرنے کے لیے ڈائریکٹریوں میں اوپر جاتا ہے `samples/audio` تاکہ اسے قابلِ اعتماد طور پر تلاش کیا جا سکے (معلوم مسئلہ #7)
- **csharp/csharp.csproj:** ہارڈ کوڈ شدہ `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` کی جگہ auto-detect فال بیک استعمال کیا، جو `$(NETCoreSdkRuntimeIdentifier)` استعمال کرتا ہے تاکہ `dotnet run` کسی بھی پلیٹ فارم پر `-r` فلیگ کے بغیر کام کرے ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### تبدیلیاں
- **حصہ 8:** ASCII باکس ڈایاگرام کو رینڈر کردہ SVG تصویر میں تبدیل کرکے تشخیصی عمل سے چلنے والے تکراری چکر کو دکھایا
- **حصہ 10:** ASCII تیروں والے کمپائلیشن پائپ لائن ڈایاگرام کو رینڈر کردہ SVG تصویر میں تبدیل کیا
- **حصہ 11:** ٹول کالنگ کے بہاؤ اور سلسلے کے ڈایاگرام رینڈر کردہ SVG تصاویر میں تبدیل کیے
- **حصہ 10:** "ورکشاپ مکمل!" سیکشن کو حصہ 11 میں منتقل کیا (آخری لیب میں)؛ اس کی جگہ "اگلے مراحل" کا لنک شامل کیا
- **KNOWN-ISSUES.md:** CLI v0.8.117 کے مطابق تمام مسائل کی مکمل دوبارہ توثیق۔ حل شدہ مسائل ہٹائے: OGA میموری لیک (صفائی شامل کی گئی), Whisper کا راستہ (FindSamplesDirectory), مسلسل HTTP 500 inference (دوبارہ پیش نہیں کیا جا سکا، [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice حدود (اب `"required"` اور qwen2.5-0.5b پر مخصوص فنکشن کو ہدف بنانے کے ساتھ کام کرتا ہے). JavaScript Whisper کا مسئلہ اپ ڈیٹ کیا — اب تمام فائلیں خالی/بائنری آؤٹ پٹ دیتی ہیں (v0.9.x سے سامنے آنے والی خرابی، شدت Major کر دی گئی). اپ ڈیٹ کیا گیا #4 C# RID، جس میں auto-detect حل اور [#497](https://github.com/microsoft/Foundry-Local/issues/497) لنک شامل ہے۔ 7 کھلے مسائل باقی ہیں۔
- **javascript/foundry-local-whisper.mjs:** صفائی کے متغیر کا نام درست کیا (`whisperModel` → `model`)

### توثیق کی
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — صفائی کے ساتھ کامیابی سے چلایا
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — صفائی کے ساتھ کامیابی سے چلایا
- C#: `dotnet build` 0 تنبیہات اور 0 خرابیوں کے ساتھ کامیاب ہوتا ہے (net9.0 ہدف)
- تمام 7 Python فائلیں `py_compile` نحوی جانچ میں کامیاب ہوتی ہیں
- تمام 7 JavaScript فائلیں `node --check` نحوی توثیق میں کامیاب ہوتی ہیں

---

## 2026-03-10 — حصہ 11: ٹول کالنگ، SDK API کی توسیع، اور ماڈلز کی کوریج

### شامل کیا
- **حصہ 11: مقامی ماڈلز کے ساتھ ٹول کالنگ** — نئی لیب گائیڈ (`labs/part11-tool-calling.md`) جس میں ٹول اسکیماؤں، متعدد ادوار کے بہاؤ، متعدد ٹول کالز، کسٹم ٹولز، ChatClient ٹول کالنگ اور `tool_choice`
- **Python نمونہ:** `python/foundry-local-tool-calling.py` — ٹول کالنگ، `get_weather`/`get_population` ٹولز اور OpenAI SDK کے ذریعے
- **JavaScript نمونہ:** `javascript/foundry-local-tool-calling.mjs` — SDK کے اندرونی `ChatClient` (`model.createChatClient()`)
- **C# نمونہ:** `csharp/ToolCalling.cs` — ٹول کالنگ، `ChatTool.CreateFunctionTool()` اور OpenAI C# SDK کے ذریعے
- **حصہ 2، مشق 7:** مقامی `ChatClient` — `model.createChatClient()` (JS) اور `model.GetChatClientAsync()` (C#) کو OpenAI SDK کے متبادل کے طور پر
- **حصہ 2، مشق 8:** ماڈل کی اقسام اور ہارڈویئر کا انتخاب — `selectVariant()`, `variants`، NPU ماڈل کی اقسام کا جدول (7 ماڈلز)
- **حصہ 2، مشق 9:** ماڈلز کی اپ گریڈنگ اور کیٹلاگ کی تجدید — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **حصہ 2، مشق 10:** استدلالی ماڈلز — `phi-4-mini-reasoning` کے ساتھ `<think>` ٹیگ پارسنگ کی مثالیں
- **حصہ 3، مشق 4:** `createChatClient` OpenAI SDK کے متبادل کے طور پر، اسٹریمنگ کال بیک پیٹرن کی دستاویزات کے ساتھ
- **AGENTS.md:** ٹول کالنگ، ChatClient اور استدلالی ماڈلز کے لیے کوڈنگ کے ضوابط شامل کیے

### تبدیلیاں
- **حصہ 1:** ماڈل کیٹلاگ میں توسیع — phi-4-mini-reasoning، gpt-oss-20b، phi-4، qwen2.5-7b، qwen2.5-coder-7b، whisper-large-v3-turbo شامل کیے
- **حصہ 2:** API حوالہ جاتی جدولوں میں توسیع — شامل کیے `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **حصہ 2:** نئی مشقوں کے لیے جگہ بنانے کی خاطر مشقوں 7-9 کو 10-13 کے طور پر دوبارہ نمبر دیا
- **حصہ 3:** اہم نکات کے جدول کو مقامی ChatClient شامل کرنے کے لیے اپ ڈیٹ کیا
- **README.md:** کوڈ کے نمونوں کے جدول کے ساتھ حصہ 11 کا سیکشن شامل کیا؛ سیکھنے کا مقصد شامل کیا #11؛ پروجیکٹ کی ساخت کا درخت اپ ڈیٹ کیا
- **csharp/Program.cs:** شامل کیا `toolcall` CLI راؤٹر میں case شامل کیا اور مدد کا متن اپ ڈیٹ کیا

---

## 2026-03-09 — SDK v0.9.0 اپ ڈیٹ، برطانوی انگریزی، اور توثیقی جائزہ

### تبدیلیاں
- **تمام کوڈ نمونے (Python، JavaScript، C#):** Foundry Local SDK v0.9.0 API کے مطابق اپ ڈیٹ کیے — درست کیا `await catalog.getModel()` (غائب تھا `await`)، اپ ڈیٹ کیا `FoundryLocalManager` init کے طریقے، اینڈ پوائنٹ کی دریافت درست کی
- **تمام لیب گائیڈز (حصے 1-10):** برطانوی انگریزی میں تبدیل کیے (colour، catalogue، optimised وغیرہ۔)
- **تمام لیب گائیڈز:** SDK v0.9.0 کے API انٹرفیس سے مطابقت کے لیے کوڈ کی مثالیں اپ ڈیٹ کیں
- **تمام لیب گائیڈز:** API حوالہ جاتی جدولیں اور مشقوں کے کوڈ بلاکس اپ ڈیٹ کیے
- **JavaScript کی اہم اصلاح:** غائب `await` پر `catalog.getModel()` — ایک واپس کرتا تھا `Promise` نہ کہ ایک `Model` آبجیکٹ، جس سے بعد کے مراحل میں خاموش ناکامیاں پیدا ہوئیں

### توثیق شدہ
- تمام Python نمونے Foundry Local سروس کے ساتھ کامیابی سے چلتے ہیں
- تمام JavaScript نمونے کامیابی سے چلتے ہیں (Node.js 18+)
- C# پروجیکٹ .NET 9.0 پر بنتا اور چلتا ہے (net8.0 SDK اسمبلی کے ساتھ آگے کی مطابقت)
- ورکشاپ میں 29 فائلوں میں ترمیم کی گئی اور ان کی توثیق کی گئی

---

## فائلوں کی فہرست

| فائل | آخری اپ ڈیٹ | تفصیل |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | ماڈلز کا کیٹلاگ وسیع کیا |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | نئی مشقیں 7–10، API جدولوں میں توسیع |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | نئی مشق 4 (ChatClient)، اہم نکات اپ ڈیٹ کیے |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + برطانوی انگریزی |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + برطانوی انگریزی |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + برطانوی انگریزی |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + برطانوی انگریزی |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid ڈایاگرام |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + برطانوی انگریزی |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid ڈایاگرام، Workshop Complete کو حصہ 11 میں منتقل کیا |
| `labs/part11-tool-calling.md` | 2026-03-11 | نئی لیب، Mermaid ڈایاگرام، Workshop Complete کا حصہ |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | نیا: ٹول کالنگ کا نمونہ |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | نیا: ٹول کالنگ کا نمونہ |
| `csharp/ToolCalling.cs` | 2026-03-10 | نیا: ٹول کالنگ کا نمونہ |
| `csharp/Program.cs` | 2026-03-10 | شامل کیا `toolcall` CLI کمانڈ |
| `README.md` | 2026-03-10 | حصہ 11، پروجیکٹ کی ساخت |
| `AGENTS.md` | 2026-03-10 | ٹول کالنگ + ChatClient کے طریقۂ کار |
| `KNOWN-ISSUES.md` | 2026-03-11 | حل شدہ Issue ہٹایا #7، 6 کھلے مسائل باقی ہیں |
| `csharp/csharp.csproj` | 2026-03-11 | کراس پلیٹ فارم TFM، WinML/بنیادی SDK کے مشروط حوالہ جات |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | کراس پلیٹ فارم TFM، RID کی خودکار شناخت |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | کراس پلیٹ فارم TFM، RID کی خودکار شناخت |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU کا try ہٹایا/catch کا عارضی حل |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU کا try ہٹایا/catch کا عارضی حل |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU کا try ہٹایا/catch کا عارضی حل |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU کا try ہٹایا/catch کا عارضی حل |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU کا try ہٹایا/catch کا عارضی حل |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | کراس پلیٹ فارم .csproj کی مثال |
| `AGENTS.md` | 2026-03-11 | اپ ڈیٹ کیے گئے C# پیکیجز اور TFM کی تفصیلات |
| `CHANGELOG.md` | 2026-03-11 | یہ فائل |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->