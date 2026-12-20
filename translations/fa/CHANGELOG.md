# گزارش تغییرات — کارگاه Foundry Local

تمام تغییرات مهم این کارگاه در ادامه مستند شده‌اند.

---

## عرضه‌نشده — به‌روزرسانی SDK و کارگاه

### تغییرات
- نمونه‌های Python، JavaScript و C# و بک‌اندهای Zava را به APIهای فعلی Foundry Local SDK منتقل کردیم؛ از جمله رابط Python Agent Framework و نشست‌های صوتی بومی.
- پیش‌نیازهای کارگاه را به Python 3.11–3.14،‏ Node.js 22+ و .NET 10 به‌روزرسانی کردیم و الزامات موتور بسته JavaScript را هم‌راستا ساختیم.
- راهنماهای آزمایشگاه انگلیسی و README را برای فرمان‌های فعلی CLI، شناسایی قابلیت‌های مدل، چرخهٔ عمر SDK و ثبت مدل سفارشی به‌روزرسانی کردیم.
- مشخص کردیم کدام مشکلات شناخته‌شدهٔ تاریخی هنوز باید با نسخه‌های فعلی SDK و سخت‌افزار اعتبارسنجی شوند.
- گزارش اعتبارسنجی را افزودیم و تمرین‌های هدایت‌شدهٔ SDK و عامل را بازگرداندیم.
- اسکریپت اعتبارسنجی NPU را مستقل از یک checkout خاص و توصیف سخت‌افزار کردیم.
- Agent Framework 1.28.0 را برای پروژهٔ اصلی C# انتخاب کردیم و نسخه را در آزمایشگاه تک‌عاملی ذکر کردیم.
- JavaScript SDK را به نسخهٔ 2.5.0 به‌روزرسانی کردیم و برای گفتگو و رونویسی از نشست‌های بومی استفاده کردیم.

### رفع‌شده
- پاسخ‌های غیرمنتظرهٔ داور را در همهٔ نمونه‌های ارزیابی به‌صورت یکسان مدیریت کردیم، بدون آنکه امتیازهای پیش‌فرض بسازیم.
- پیوند ناموجود دستورالعمل‌های Olive را با پیوند قابل‌دسترسی مستندات Olive جایگزین کردیم.
- مسیر سرور وب JavaScript به رابط کاربری مشترک Zava را اصلاح کردیم.
- پس از تغییر لنگر بالادستی، پیوند اطلاعات پلتفرم را به‌روزرسانی کردیم.
- فایل‌های WAV نمونهٔ تازه‌تولیدشده و گونه‌های فایل محیطی محلی را نادیده گرفتیم.
- فایل‌های صوتی تولیدشدهٔ مفقود یا خالی را به‌عنوان خطا گزارش می‌کنیم و فایل‌های موجود را جداگانه می‌شماریم.
- یافته‌های lint نمونه‌های Python و capstone را رفع کردیم.
- رویدادهای بازبینی و ارزیابی نهایی capstone در Python را به‌درستی در قالب NDJSON نگه داشتیم.
- تصمیم‌های نامعتبر ویرایشگر capstone را رد می‌کنیم، به‌جای آنکه آن‌ها را پذیرش تلقی کنیم.
- صدای PCM فایل‌های WAV را که دارای قطعه‌های RIFF گسترش‌یافته یا اضافی هستند، در نمونه‌های JavaScript و C# رونویسی حفظ کردیم.
- شمارهٔ بخش، مدت‌زمان‌ها و دستورالعمل‌های تولید را در راهنمای صدای نمونه اصلاح کردیم.

---

## ۲۰۲۶-۰۳-۱۱ — بخش‌های ۱۲ و ۱۳، رابط وب، بازنویسی Whisper، اصلاح WinML/QNN و اعتبارسنجی

### افزوده‌شده
- **بخش ۱۲: ساخت رابط وب برای نویسندهٔ خلاق Zava** — راهنمای آزمایشگاه جدید (`labs/part12-zava-ui.md`) با تمرین‌هایی دربارهٔ NDJSON جریانی، مرورگر، `ReadableStream`نشان‌های وضعیت زندهٔ عامل و پخش جریانی بلادرنگ متن مقاله
- **بخش ۱۳: پایان کارگاه** — آزمایشگاه جمع‌بندی جدید (`labs/part13-workshop-complete.md`) با مرور هر ۱۲ بخش، ایده‌های بیشتر و پیوند به منابع
- **رابط کاربری Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — رابط مرورگری مشترک مبتنی بر HTML ساده،/CSS/و JS که هر سه بک‌اند از آن استفاده می‌کنند
- **سرور HTTP جاوااسکریپت:** `zava-creative-writer-local/src/javascript/server.mjs` — سرور HTTP جدید با سبک Express که هماهنگ‌کننده را برای دسترسی مرورگری پوشش می‌دهد
- **C# بک‌اند ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` و `ZavaCreativeWriterWeb.csproj` — پروژهٔ حداقلی API برای ارائهٔ رابط کاربری و پخش جریانی NDJSON
- **تولیدکنندهٔ نمونهٔ صوتی:** `samples/audio/generate_samples.py` — اسکریپت آفلاین TTS با استفاده از `pyttsx3` برای تولید فایل‌های WAV با حال‌وهوای Zava در بخش ۹
- **نمونهٔ صوتی:** `samples/audio/zava-full-project-walkthrough.wav` — نمونهٔ صوتی طولانی‌تر جدید برای آزمایش رونویسی
- **اسکریپت اعتبارسنجی:** `validate-npu-workaround.ps1` — اسکریپت خودکار PowerShell برای اعتبارسنجی راهکار موقت NPU/QNN در همهٔ نمونه‌های C# نمونه‌ها
- **فایل‌های SVG نمودار Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **پشتیبانی چندسکویی WinML:** هر سه فایل C# `.csproj` اکنون برای پشتیبانی چندسکویی از TFM شرطی و ارجاع‌های بستهٔ ناسازگار با یکدیگر استفاده می‌کنند. در Windows: (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) اکنون برای پشتیبانی چندسکویی از TFM شرطی و ارجاع‌های بستهٔ ناسازگار با یکدیگر استفاده می‌کنند. در Windows: `net9.0-windows10.0.26100` TFM به‌علاوهٔ `Microsoft.AI.Foundry.Local.WinML` (مجموعه‌ای فراگیر که افزونهٔ QNN EP را شامل می‌شود)در سیستم‌های غیر Windows: `net9.0` TFM به‌علاوهٔ `Microsoft.AI.Foundry.Local` (SDK پایه)شناسهٔ `win-arm64` RID سخت‌کدنویسی‌شده در پروژه‌های Zava با شناسایی خودکار جایگزین شد. یک راهکار موقت برای وابستگی انتقالی، دارایی‌های بومی را از `Microsoft.ML.OnnxRuntime.Gpu.Linux` حذف می‌کند؛ این بسته ارجاعی خراب به win-arm64 دارد. راهکار موقت قبلی try/catch برای NPU از هر ۷ فایل C# حذف شده است.

### تغییرات
- **بخش ۹ (Whisper):** بازنویسی اساسی — اکنون JavaScript به‌جای استنتاج دستی ONNX Runtime از `AudioClient` (`model.createAudioClient()`) تعبیه‌شده در SDK استفاده می‌کند؛ شرح معماری، جدول‌های مقایسه و نمودارهای خط لوله به‌روزرسانی شدند تا رویکرد JS/در برابر# `AudioClient` رویکرد Python مبتنی بر ONNX Runtime را نشان دهند
- **بخش ۱۱:** پیوندهای پیمایش به‌روزرسانی شدند (اکنون به بخش ۱۲ اشاره می‌کند)؛ نمودارهای SVG رندرشده برای جریان فراخوانی ابزار و توالی افزوده شدند
- **بخش ۱۰:** پیمایش به‌روزرسانی شد تا به‌جای پایان‌دادن به کارگاه، از بخش ۱۲ عبور کند
- **Whisper در Python (`foundry-local-whisper.py`):** با نمونه‌های صوتی بیشتر و مدیریت خطای بهبودیافته گسترش یافت
- **Whisper در JavaScript (`foundry-local-whisper.mjs`):** بازنویسی شد تا از `model.createAudioClient()` استفاده کند، `audioClient.transcribe()` به‌جای نشست‌های دستی ONNX Runtime
- **FastAPI در Python (`zava-creative-writer-local/src/api/main.py`):** به‌روزرسانی شد تا فایل‌های رابط کاربری ایستا را در کنار API ارائه کند
- **کنسول Zava در C# # (`zava-creative-writer-local/src/csharp/Program.cs`):** راهکار موقت NPU حذف شد (اکنون بستهٔ WinML آن را مدیریت می‌کند)
- **README.md:** بخش بخش ۱۲ را همراه با جدول‌های نمونهٔ کد و افزودنی‌های بک‌اند اضافه کردیم؛ بخش ۱۳ افزوده شد؛ اهداف یادگیری و ساختار پروژه به‌روزرسانی شدند
- **KNOWN-ISSUES.md:** مشکل رفع‌شدهٔ #7 (C# گونهٔ مدل NPU در SDK — اکنون بستهٔ WinML آن را مدیریت می‌کند). شمارهٔ مشکلات باقی‌مانده به #1–#۶ تغییر یافت. جزئیات محیط با .NET SDK 10.0.104 به‌روزرسانی شد
- **AGENTS.md:** درخت ساختار پروژه با `zava-creative-writer-local` موارد جدید به‌روزرسانی شد (`ui/`, `csharp-web/`, `server.mjs`)؛ بسته‌های کلیدی C# # و جزئیات TFM شرطی به‌روزرسانی شدند
- **آزمایشگاه‌ها/part2-foundry-local-sdk.md:** نمونهٔ `.csproj` به‌روزرسانی شد تا الگوی کامل چندسکویی با TFM شرطی، ارجاع‌های بستهٔ ناسازگار با یکدیگر و یادداشت توضیحی را نشان دهد

### اعتبارسنجی‌شده
- هر سه پروژهٔ C# با موفقیت (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) روی Windows ARM64 ساخته می‌شوند
- نمونهٔ گفتگو (`dotnet run chat`): مدل از طریق WinML به‌صورت `phi-3.5-mini-instruct-qnn-npu:1` بارگذاری می‌شود/QNN — گونهٔ NPU مستقیماً و بدون بازگشت به CPU بارگذاری می‌شود
- نمونهٔ عامل (`dotnet run agent`): از ابتدا تا انتها با گفتگوی چندنوبتی اجرا می‌شود؛ کد خروج 0
- Foundry Local CLI v0.8.117 و SDK v0.9.0 روی .NET SDK 9.0.312

---

## ۲۰۲۶-۰۳-۱۱ — اصلاح کد، پاک‌سازی مدل، نمودارهای Mermaid و اعتبارسنجی

### رفع‌شده
- **هر ۲۱ نمونهٔ کد (۷ نمونهٔ Python،‏ ۷ نمونهٔ JavaScript و ۷ نمونهٔ C#):** افزوده شد `model.unload()` / `unload_model()` / `model.UnloadAsync()` پاک‌سازی هنگام خروج برای رفع هشدارهای نشت حافظهٔ OGA (مشکل شناخته‌شده #4)
- **csharp/WhisperTranscription.cs:** مسیر نسبی شکنندهٔ `AppContext.BaseDirectory` با مسیری جایگزین شد که `FindSamplesDirectory()` از پوشه‌ها به سمت بالا می‌رود تا `samples/audio` را به‌طور قابل‌اعتماد پیدا کند (مشکل شناخته‌شده #7)
- **csharp/csharp.csproj:** مقدار سخت‌کدنویسی‌شدهٔ `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` با بازگشت جایگزین به شناسایی خودکار با استفاده از `$(NETCoreSdkRuntimeIdentifier)` جایگزین شد تا `dotnet run` روی هر پلتفرمی و بدون پرچم `-r` کار کند ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### تغییرات
- **بخش ۸:** حلقهٔ تکرار مبتنی بر ارزیابی از نمودار ASCII به تصویر SVG رندرشده تبدیل شد
- **بخش ۱۰:** نمودار خط لولهٔ کامپایل از پیکان‌های ASCII به تصویر SVG رندرشده تبدیل شد
- **بخش ۱۱:** نمودارهای جریان و توالی فراخوانی ابزار به تصویرهای SVG رندرشده تبدیل شدند
- **بخش ۱۰:** بخش «پایان کارگاه»!به بخش ۱۱ منتقل شد (آزمایشگاه پایانی)؛ با پیوند «گام‌های بعدی» جایگزین شد
- **KNOWN-ISSUES.md:** اعتبارسنجی مجدد کامل همهٔ مشکلات در برابر CLI v0.8.117. موارد رفع‌شده حذف شدند: نشت حافظهٔ OGA (پاک‌سازی افزوده شد)، مسیر Whisper (FindSamplesDirectory)، استنتاج پیوسته با HTTP 500 (قابل‌بازتولید نبود؛ [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice محدودیت‌ها (اکنون با `"required"` و هدف‌گیری تابع مشخص در qwen2.5-0.5b کار می‌کنند). مشکل JS Whisper به‌روزرسانی شد — اکنون همهٔ فایل‌ها خروجی/باینری خالی برمی‌گردانند (پسرفت نسبت به v0.9.x؛ شدت به Major افزایش یافت). به‌روزرسانی شد: #۴ مورد C# RID با راهکار موقت شناسایی خودکار و [#497](https://github.com/microsoft/Foundry-Local/issues/497) پیوند. ۷ مشکل باز باقی مانده است.
- **javascript/foundry-local-whisper.mjs:** نام متغیر پاک‌سازی اصلاح شد (`whisperModel` → `model`)

### اعتبارسنجی‌شده
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — با پاک‌سازی با موفقیت اجرا شد
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — با پاک‌سازی با موفقیت اجرا شد
- C#: `dotnet build` # با ۰ هشدار و ۰ خطا با موفقیت اجرا می‌شود (هدف net9.0)
- هر ۷ فایل Python از بررسی `py_compile` نحو عبور می‌کنند
- هر ۷ فایل JavaScript از اعتبارسنجی `node --check` نحو عبور می‌کنند

---

## ۲۰۲۶-۰۳-۱۰ — بخش ۱۱: فراخوانی ابزار، گسترش API در SDK و پوشش مدل‌ها

### افزوده‌شده
- **بخش ۱۱: فراخوانی ابزار با مدل‌های محلی** — راهنمای آزمایشگاه جدید (`labs/part11-tool-calling.md`) با ۸ تمرین دربارهٔ طرح‌واره‌های ابزار، جریان چندنوبتی، چند فراخوانی ابزار، ابزارهای سفارشی، فراخوانی ابزار ChatClient و `tool_choice`
- **نمونهٔ Python:** `python/foundry-local-tool-calling.py` — فراخوانی ابزار با ابزارهای `get_weather`/`get_population` با استفاده از OpenAI SDK
- **نمونهٔ JavaScript:** `javascript/foundry-local-tool-calling.mjs` — فراخوانی ابزار با `ChatClient` (`model.createChatClient()`)
- **نمونهٔ C# #:** `csharp/ToolCalling.cs` — فراخوانی ابزار با `ChatTool.CreateFunctionTool()` C# # SDK
- **بخش ۲، تمرین ۷:** بومی `ChatClient` — `model.createChatClient()` (JS) و `model.GetChatClientAsync()` (C#) # به‌عنوان جایگزین‌هایی برای OpenAI SDK
- **بخش ۲، تمرین ۸:** گونه‌های مدل و انتخاب سخت‌افزار — `selectVariant()`, `variants`، جدول گونه‌های NPU (۷ مدل)
- **بخش ۲، تمرین ۹:** ارتقای مدل‌ها و به‌روزرسانی فهرست — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **بخش ۲، تمرین ۱۰:** مدل‌های استدلالی — `phi-4-mini-reasoning` با `<think>` نمونه‌های تجزیهٔ تگ
- **بخش ۳، تمرین ۴:** `createChatClient` به‌عنوان جایگزینی برای OpenAI SDK، همراه با مستندات الگوی فراخوانی بازخورد جریانی
- **AGENTS.md:** قراردادهای کدنویسی برای فراخوانی ابزار، ChatClient و مدل‌های استدلالی افزوده شدند

### تغییرات
- **بخش ۱:** فهرست مدل‌ها گسترش یافت — phi-4-mini-reasoning،‏ gpt-oss-20b،‏ phi-4،‏ qwen2.5-7b،‏ qwen2.5-coder-7b و whisper-large-v3-turbo افزوده شدند
- **بخش ۲:** جدول‌های مرجع API گسترش یافتند — موارد زیر افزوده شدند: `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **بخش ۲:** تمرین‌های ۷ تا ۹ به ۱۰ تا ۱۳ شماره‌گذاری مجدد شدند تا جا برای تمرین‌های جدید باز شود
- **بخش ۳:** جدول نکته‌های کلیدی به‌روزرسانی شد تا ChatClient بومی را نیز دربرگیرد
- **README.md:** بخش ۱۱ همراه با جدول نمونهٔ کد افزوده شد؛ هدف یادگیری #۱۱ افزوده شد؛ درخت ساختار پروژه به‌روزرسانی شد
- **csharp/Program.cs:** مورد `toolcall` به مسیریاب CLI افزوده شد و متن راهنما به‌روزرسانی شد

---

## ۲۰۲۶-۰۳-۰۹ — به‌روزرسانی SDK v0.9.0، انگلیسی بریتانیایی و دور اعتبارسنجی

### تغییرات
- **همهٔ نمونه‌های کد (Python، JavaScript، C#):** # به API ‏Foundry Local SDK v0.9.0 به‌روزرسانی شدند — `await catalog.getModel()` (که وجود نداشت اصلاح شد `await`)، `FoundryLocalManager` الگوهای init به‌روزرسانی شدند و شناسایی endpoint اصلاح شد
- **همهٔ راهنماهای آزمایشگاه (بخش‌های ۱ تا ۱۰):** به انگلیسی بریتانیایی تبدیل شدند (مانند colour، catalogue، optimised و غیره.)
- **همهٔ راهنماهای آزمایشگاه:** نمونه‌کدهای SDK به‌روزرسانی شدند تا با سطح API نسخهٔ 0.9.0 مطابقت داشته باشند
- **همهٔ راهنماهای آزمایشگاه:** جدول‌های مرجع API و بلوک‌های کد تمرین به‌روزرسانی شدند
- **رفع اشکال حیاتی JavaScript:** افزودنِ `await` در `catalog.getModel()` — یک `Promise` نه یک `Model` شیء، که باعث شکست‌های خاموش در ادامه می‌شد

### اعتبارسنجی‌شده
- همهٔ نمونه‌های Python با موفقیت در برابر سرویس Foundry Local اجرا می‌شوند
- همهٔ نمونه‌های JavaScript با موفقیت اجرا می‌شوند (Node.js نسخهٔ ۱۸ یا بالاتر)
- C# پروژه روی .NET 9.0 ساخته و اجرا می‌شود (سازگاری پیشرو با اسمبلی SDK مربوط به net8.0)
- ۲۹ پرونده در سراسر کارگاه تغییر و اعتبارسنجی شدند

---

## نمایهٔ پرونده‌ها

| پرونده | آخرین به‌روزرسانی | توضیحات |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | فهرست مدل‌ها گسترش یافت |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | تمرین‌های ۷ تا ۱۰ جدید، جدول‌های API گسترش‌یافته |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | تمرین ۴ جدید (ChatClient)، نکته‌های پایانی به‌روزرسانی‌شده |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK نسخهٔ 0.9.0 + انگلیسی بریتانیایی |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK نسخهٔ 0.9.0 + انگلیسی بریتانیایی |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK نسخهٔ 0.9.0 + انگلیسی بریتانیایی |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK نسخهٔ 0.9.0 + انگلیسی بریتانیایی |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | نمودار Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK نسخهٔ 0.9.0 + انگلیسی بریتانیایی |
| `labs/part10-custom-models.md` | 2026-03-11 | نمودار Mermaid، انتقال «پایان کارگاه» به بخش ۱۱ |
| `labs/part11-tool-calling.md` | 2026-03-11 | آزمایشگاه جدید، نمودارهای Mermaid، بخش «پایان کارگاه» |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | جدید: نمونهٔ فراخوانی ابزار |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | جدید: نمونهٔ فراخوانی ابزار |
| `csharp/ToolCalling.cs` | 2026-03-10 | جدید: نمونهٔ فراخوانی ابزار |
| `csharp/Program.cs` | 2026-03-10 | افزوده شد `toolcall` دستور CLI |
| `README.md` | 2026-03-10 | بخش ۱۱، ساختار پروژه |
| `AGENTS.md` | 2026-03-10 | فراخوانی ابزار + قراردادهای ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | موردِ حل‌شده حذف شد #۷؛ ۶ موردِ باز باقی مانده‌اند |
| `csharp/csharp.csproj` | 2026-03-11 | TFM چندسکویی، WinML/ارجاع‌های شرطی به SDK پایه |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM چندسکویی، تشخیص خودکار RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM چندسکویی، تشخیص خودکار RID |
| `csharp/BasicChat.cs` | 2026-03-11 | تلاش NPU حذف شد/راهکار موقت catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | تلاش NPU حذف شد/راهکار موقت catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | تلاش NPU حذف شد/راهکار موقت catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | تلاش NPU حذف شد/راهکار موقت catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | تلاش NPU حذف شد/راهکار موقت catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | نمونهٔ چندسکویی .csproj |
| `AGENTS.md` | 2026-03-11 | C به‌روزرسانی شد# جزئیات بسته‌ها و TFM |
| `CHANGELOG.md` | 2026-03-11 | این پرونده |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->