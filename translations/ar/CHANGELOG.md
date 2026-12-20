# سجل التغييرات — ورشة عمل Foundry Local

تُوثَّق أدناه جميع التغييرات المهمة في هذه الورشة.

---

## غير مُصدَر — تحديث SDK والورشة

### تم التغيير
- ترحيل عينات Python وJavaScript وC# والخلفيات البرمجية Zava إلى واجهات SDK الحالية لـ Foundry Local، بما في ذلك موصل Python Agent Framework وجلسات الصوت الأصلية.
- تحديث المتطلبات المسبقة للورشة إلى Python 3.11–3.14 وNode.js 22+ و.NET 10، ومواءمة متطلبات محرك حزم JavaScript.
- تحديث أدلة المختبرات الإنجليزية وREADME لتشمل أوامر CLI الحالية، واكتشاف إمكانات النماذج، ودورة حياة SDK، وتسجيل النماذج المخصصة.
- توضيح المشكلات المعروفة التاريخية التي ما زالت بحاجة إلى التحقق باستخدام إصدارات SDK والأجهزة الحالية.
- إضافة تقرير تحقق واستعادة تمارين SDK والوكلاء الموجّهة.
- جعل برنامج التحقق من NPU مستقلاً عن نسخة مستودع أو وصف أجهزة بعينها.
- اختيار Agent Framework 1.28.0 لمشروع C# الرئيسي، وتوثيق الإصدار في مختبر الوكيل الواحد.
- تحديث JavaScript SDK إلى 2.5.0 واستخدام الجلسات الأصلية للدردشة والتفريغ النصي.

### تم الإصلاح
- التعامل بشكل متسق مع استجابات المُقيِّم غير المتوقعة في عينات التقييم، من دون اختلاق درجات افتراضية.
- استبدال رابط وصفات Olive غير المتاح برابط وثائق Olive المتاح.
- تصحيح مسار خادم الويب JavaScript إلى واجهة Zava المشتركة.
- تحديث رابط معلومات المنصة بعد تغيير المعرّف في المصدر.
- تجاهل ملفات WAV النموذجية المُنشأة حديثاً وبدائل ملفات البيئة المحلية.
- الإبلاغ عن ملفات الصوت المُنشأة المفقودة أو الفارغة بوصفها أخطاء، وإحصاء الملفات الموجودة بشكل منفصل.
- معالجة نتائج lint لعينات Python والمشروع الختامي.
- الحفاظ على تنسيق أحداث المراجعة والتقييم النهائي للمشروع الختامي Python بشكل صحيح كـ NDJSON.
- رفض قرارات محرر المشروع الختامي غير الصالحة بدلاً من اعتبارها موافقة.
- الحفاظ على صوت PCM من ملفات WAV التي تتضمن أجزاء RIFF ممتدة أو إضافية في عينات JavaScript وC# للتفريغ النصي.
- تصحيح رقم الجزء ومدد المقاطع وتعليمات الإنشاء في دليل الصوت النموذجي.

---

## 2026-03-11 — الجزءان 12 و13، وواجهة الويب، وإعادة كتابة Whisper، وWinML/وإصلاح QNN والتحقق

### تمت الإضافة
- **الجزء 12: إنشاء واجهة ويب لبرنامج Zava Creative Writer** — دليل مختبر جديد (`labs/part12-zava-ui.md`) مع تمارين تشمل NDJSON المتدفق، والمتصفح، `ReadableStream`وشارات حالة الوكيل المباشرة، وتدفق نص المقال في الوقت الفعلي
- **الجزء 13: اكتمال الورشة** — مختبر تلخيصي جديد (`labs/part13-workshop-complete.md`) مع مراجعة للأجزاء الاثني عشر جميعها، وأفكار إضافية، وروابط موارد
- **واجهة Zava الأمامية:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — واجهة متصفح مشتركة باستخدام HTML/وCSS/وJS عادي، تستخدمها الخلفيات البرمجية الثلاث
- **خادم HTTP لـ JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — خادم HTTP جديد بأسلوب Express يغلّف المنسّق لإتاحة الوصول عبر المتصفح
- **واجهة C# الخلفية البرمجية ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` و `ZavaCreativeWriterWeb.csproj` — مشروع Minimal API جديد يخدم الواجهة ويوفر تدفق NDJSON
- **مولّد عينات الصوت:** `samples/audio/generate_samples.py` — برنامج TTS يعمل دون اتصال باستخدام `pyttsx3` لإنشاء ملفات WAV مستوحاة من Zava للجزء 9
- **عينة صوت:** `samples/audio/zava-full-project-walkthrough.wav` — عينة صوتية أطول جديدة لاختبار التفريغ النصي
- **برنامج التحقق:** `validate-npu-workaround.ps1` — برنامج PowerShell آلي للتحقق من حل NPU/لمشكلة QNN في جميع عينات C# المختلفة
- **رسومات Mermaid بصيغة SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **دعم WinML عبر الأنظمة الأساسية:** تستخدم جميع ملفات C# `.csproj` الثلاثة (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) الآن TFM مشروطاً ومراجع حزم متنافية لدعم الأنظمة الأساسية المختلفة. في Windows: `net9.0-windows10.0.26100` TFM و `Microsoft.AI.Foundry.Local.WinML` (مجموعة فائقة تتضمن مكوّن QNN EP الإضافي). وفي الأنظمة غير Windows: `net9.0` TFM و `Microsoft.AI.Foundry.Local` (SDK الأساسي). واستُبدل `win-arm64` RID المضمّن في مشاريع Zava بالاكتشاف التلقائي. ويستثني حل بديل لاعتمادية انتقالية الأصول الأصلية من `Microsoft.ML.OnnxRuntime.Gpu.Linux` الذي يحتوي على مرجع معطوب إلى win-arm64. وأُزيل حل NPU السابق القائم على try/catch من ملفات C السبعة# .

### تم التغيير
- **الجزء 9 (Whisper):** إعادة كتابة كبيرة — يستخدم JavaScript الآن `AudioClient` (`model.createAudioClient()`) المضمّن في SDK بدلاً من استدلال ONNX Runtime اليدوي؛ كما حُدّثت أوصاف البنية وجداول المقارنة ومخططات مسار المعالجة لتعكس نهج JS/وC# `AudioClient` مقابل نهج Python باستخدام ONNX Runtime
- **الجزء 11:** تحديث روابط التنقل (بحيث تشير الآن إلى الجزء 12)؛ وإضافة مخططات SVG معروضة لتدفق استدعاء الأدوات والتسلسل
- **الجزء 10:** تحديث التنقل ليمر عبر الجزء 12 بدلاً من إنهاء الورشة
- **Whisper لـ Python (`foundry-local-whisper.py`):** توسيعه بعينات صوت إضافية وتحسين معالجة الأخطاء
- **Whisper لـ JavaScript (`foundry-local-whisper.mjs`):** إعادة كتابته لاستخدام `model.createAudioClient()` مع `audioClient.transcribe()` بدلاً من جلسات ONNX Runtime اليدوية
- **FastAPI لـ Python (`zava-creative-writer-local/src/api/main.py`):** تحديثه لخدمة ملفات الواجهة الثابتة إلى جانب API
- **وحدة تحكم Zava بلغة C# # (`zava-creative-writer-local/src/csharp/Program.cs`):** إزالة حل NPU البديل (إذ يتولى ذلك الآن WinML package)
- **README.md:** إضافة قسم الجزء 12 مع جداول عينات التعليمات البرمجية وإضافات الخلفيات البرمجية؛ وإضافة قسم الجزء 13؛ وتحديث أهداف التعلم وبنية المشروع
- **KNOWN-ISSUES.md:** إزالة المشكلة المحلولة #7 (C# متغير نموذج NPU في SDK — يتولاه الآن WinML package). وإعادة ترقيم المشكلات المتبقية من #1–#6. وتحديث تفاصيل البيئة باستخدام .NET SDK 10.0.104
- **AGENTS.md:** تحديث شجرة بنية المشروع بإدخالات `zava-creative-writer-local` جديدة (`ui/`, `csharp-web/`, `server.mjs`)؛ وتحديث حزم C# الرئيسية وتفاصيل TFM المشروط
- **المختبرات/part2-foundry-local-sdk.md:** تحديث `.csproj` المثال ليوضح النمط الكامل متعدد الأنظمة الأساسية، باستخدام TFM مشروط ومراجع حزم متنافية وملاحظة توضيحية

### تم التحقق
- مشاريع C# الثلاثة (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) تُبنى بنجاح على Windows ARM64
- عينة الدردشة (`dotnet run chat`): يُحمَّل النموذج باعتباره `phi-3.5-mini-instruct-qnn-npu:1` عبر WinML/QNN — يُحمَّل متغير NPU مباشرةً دون الرجوع إلى CPU
- عينة الوكيل (`dotnet run agent`): تعمل من البداية إلى النهاية بمحادثة متعددة الأدوار ورمز خروج 0
- Foundry Local CLI v0.8.117 وSDK v0.9.0 على .NET SDK 9.0.312

---

## 2026-03-11 — إصلاحات التعليمات البرمجية، وتنظيف النماذج، ومخططات Mermaid، والتحقق

### تم الإصلاح
- **عينات التعليمات البرمجية الـ21 كلها (7 لـ Python و7 لـ JavaScript و7 لـ C#):** إضافة `model.unload()` / `unload_model()` / `model.UnloadAsync()` التنظيف عند الخروج لمعالجة تحذيرات تسرب الذاكرة في OGA (مشكلة معروفة #4)
- **csharp/WhisperTranscription.cs:** استبدال المسار `AppContext.BaseDirectory` النسبي الهش بـ `FindSamplesDirectory()` الذي يتنقل صعوداً عبر المجلدات للعثور على `samples/audio` بشكل موثوق (مشكلة معروفة #7)
- **csharp/csharp.csproj:** استبدال `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` المضمّن في الشيفرة بخيار احتياطي للاكتشاف التلقائي باستخدام `$(NETCoreSdkRuntimeIdentifier)` بحيث `dotnet run` يعمل على أي منصة دون `-r` المعلَمة ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### تم التغيير
- **الجزء 8:** تحويل مخطط حلقة التكرار المدفوعة بالتقييم من رسم ASCII داخل إطار إلى صورة SVG معروضة
- **الجزء 10:** تحويل مخطط مسار التجميع من أسهم ASCII إلى صورة SVG معروضة
- **الجزء 11:** تحويل مخططات تدفق استدعاء الأدوات والتسلسل إلى صور SVG معروضة
- **الجزء 10:** نقل قسم «اكتمال الورشة!» إلى الجزء 11 (المختبر الأخير)؛ واستبداله برابط «الخطوات التالية»
- **KNOWN-ISSUES.md:** إعادة التحقق الكامل من جميع المشكلات باستخدام CLI v0.8.117. وإزالة المشكلات المحلولة: تسرب ذاكرة OGA (أُضيف التنظيف)، ومسار Whisper (FindSamplesDirectory)، واستدلال HTTP 500 المستمر (لم يتسنَّ إعادة إنتاجه، [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice والقيود (تعمل الآن مع `"required"` واستهداف وظائف محددة على qwen2.5-0.5b). وتحديث مشكلة Whisper في JS — إذ تعيد جميع الملفات الآن مخرجات فارغة/ثنائية (انحدار عن v0.9.x، ورُفعت شدته إلى «كبرى»). وتحديث #ملفات C الأربعة# ذات RID باستخدام حل بديل للاكتشاف التلقائي ورابط [#497](https://github.com/microsoft/Foundry-Local/issues/497) . وما زالت 7 مشكلات مفتوحة.
- **javascript/foundry-local-whisper.mjs:** إصلاح اسم متغير التنظيف (`whisperModel` → `model`)

### تم التحقق
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — تعمل بنجاح مع التنظيف
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — يعمل بنجاح مع التنظيف
- C#: `dotnet build` ينجح مع 0 تحذيرات و0 أخطاء (هدف net9.0)
- تجتاز ملفات Python السبعة كلها `py_compile` فحص بناء الجملة
- تجتاز ملفات JavaScript السبعة كلها `node --check` التحقق من صحة البنية

---

## 2026-03-10 — الجزء 11: استدعاء الأدوات، وتوسيع API في SDK، وتغطية النماذج

### تمت الإضافة
- **الجزء 11: استدعاء الأدوات باستخدام النماذج المحلية** — دليل مختبر جديد (`labs/part11-tool-calling.md`) مع 8 تمارين تشمل مخططات الأدوات، وتدفق المحادثات متعددة الأدوار، واستدعاءات أدوات متعددة، وأدوات مخصصة، واستدعاء الأدوات عبر ChatClient، و `tool_choice`
- **عينة Python:** `python/foundry-local-tool-calling.py` — استدعاء الأدوات باستخدام `get_weather`/`get_population` الأدوات عبر OpenAI SDK
- **عينة JavaScript:** `javascript/foundry-local-tool-calling.mjs` — استدعاء الأدوات باستخدام `ChatClient` (`model.createChatClient()`)
- **عينة C# #:** `csharp/ToolCalling.cs` — استدعاء الأدوات باستخدام `ChatTool.CreateFunctionTool()` مع OpenAI C# SDK
- **الجزء 2، التمرين 7:** الأصلي `ChatClient` — `model.createChatClient()` (لـ JS) و `model.GetChatClientAsync()` (C#) كبدائل لـ OpenAI SDK
- **الجزء 2، التمرين 8:** متغيرات النماذج واختيار الأجهزة — `selectVariant()`, `variants`جدول متغيرات NPU، (7 نماذج)
- **الجزء 2، التمرين 9:** ترقيات النماذج وتحديث الفهرس — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **الجزء 2، التمرين 10:** نماذج الاستدلال — `phi-4-mini-reasoning` مع `<think>` أمثلة على تحليل الوسوم
- **الجزء 3، التمرين 4:** `createChatClient` كبديل لـ OpenAI SDK، مع توثيق نمط استدعاء الدوال للتدفق
- **AGENTS.md:** إضافة اصطلاحات الترميز الخاصة باستدعاء الأدوات وChatClient ونماذج الاستدلال

### تم التغيير
- **الجزء 1:** توسيع فهرس النماذج — إضافة phi-4-mini-reasoning وgpt-oss-20b وphi-4 وqwen2.5-7b وqwen2.5-coder-7b وwhisper-large-v3-turbo
- **الجزء 2:** توسيع جداول مراجع API — إضافة `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **الجزء 2:** إعادة ترقيم التمارين 7–9 إلى 10–13 لإتاحة المجال للتمارين الجديدة
- **الجزء 3:** تحديث جدول النقاط الرئيسية ليشمل ChatClient الأصلي
- **README.md:** إضافة قسم الجزء 11 مع جدول عينات التعليمات البرمجية؛ وإضافة هدف تعلّم #11؛ وتحديث شجرة بنية المشروع
- **csharp/Program.cs:** إضافة `toolcall` حالة إلى موجّه CLI وتحديث نص المساعدة

---

## 2026-03-09 — تحديث SDK v0.9.0، والإنجليزية البريطانية، وجولة التحقق

### تم التغيير
- **جميع عينات التعليمات البرمجية (Python وJavaScript وC#):** تحديثها إلى API ‏Foundry Local SDK v0.9.0 — وإصلاح `await catalog.getModel()` (الذي كان مفقوداً `await`)، وتحديث `FoundryLocalManager` أنماط init، وإصلاح اكتشاف نقطة النهاية
- **جميع أدلة المختبرات (الأجزاء 1–10):** تحويلها إلى الإنجليزية البريطانية (مثل colour وcatalogue وoptimised وغيرها.)
- **جميع أدلة المختبر:** تم تحديث أمثلة التعليمات البرمجية لـ SDK لتتوافق مع واجهة API في الإصدار v0.9.0
- **جميع أدلة المختبر:** تم تحديث جداول مرجع API وكتل التعليمات البرمجية للتمارين
- **إصلاح جوهري في JavaScript:** إضافة `await` في `catalog.getModel()` — أعاد `Promise` وليس `Model` كائنًا، مما تسبب في إخفاقات صامتة لاحقًا

### تم التحقق من صحتها
- تعمل جميع عينات Python بنجاح مع خدمة Foundry Local
- تعمل جميع عينات JavaScript بنجاح (Node.js 18 فأحدث)
- مشروع C# يُبنى ويعمل على .NET 9.0 (توافق استشرافي مع تجميعة SDK الخاصة بـ net8.0)
- تم تعديل 29 ملفًا والتحقق من صحتها في أنحاء ورشة العمل

---

## فهرس الملفات

| الملف | آخر تحديث | الوصف |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | كتالوج موسع للنماذج |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | تمارين جديدة من 7 إلى 10، وجداول API موسعة |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | التمرين 4 جديد (ChatClient)، مع تحديث الخلاصات |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 والإنجليزية البريطانية |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 والإنجليزية البريطانية |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 والإنجليزية البريطانية |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 والإنجليزية البريطانية |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | مخطط Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 والإنجليزية البريطانية |
| `labs/part10-custom-models.md` | 2026-03-11 | مخطط Mermaid، ونُقل قسم اكتمال ورشة العمل إلى الجزء 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | مختبر جديد، ومخططات Mermaid، وقسم اكتمال ورشة العمل |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | جديد: عينة لاستدعاء الأدوات |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | جديد: عينة لاستدعاء الأدوات |
| `csharp/ToolCalling.cs` | 2026-03-10 | جديد: عينة لاستدعاء الأدوات |
| `csharp/Program.cs` | 2026-03-10 | إضافة `toolcall` أمر CLI |
| `README.md` | 2026-03-10 | الجزء 11، وبنية المشروع |
| `AGENTS.md` | 2026-03-10 | استدعاء الأدوات واصطلاحات ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | أُزيلت المشكلة التي حُلّت #، وما تزال 6 مشكلات مفتوحة |
| `csharp/csharp.csproj` | 2026-03-11 | TFM متعدد المنصات، مراجع WinML/SDK الأساسي المشروطة |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM متعدد المنصات، واكتشاف RID تلقائيًا |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM متعدد المنصات، واكتشاف RID تلقائيًا |
| `csharp/BasicChat.cs` | 2026-03-11 | أُزيل الحل الالتفافي لـ NPU باستخدام try/catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | أُزيل الحل الالتفافي لـ NPU باستخدام try/catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | أُزيل الحل الالتفافي لـ NPU باستخدام try/catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | أُزيل الحل الالتفافي لـ NPU باستخدام try/catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | أُزيل الحل الالتفافي لـ NPU باستخدام try/catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | مثال .csproj متعدد المنصات |
| `AGENTS.md` | 2026-03-11 | تم تحديث C# الحزم وتفاصيل TFM |
| `CHANGELOG.md` | 2026-03-11 | هذا الملف |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->