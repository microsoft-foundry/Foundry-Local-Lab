<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# ورشة عمل Foundry Local - إنشاء تطبيقات ذكاء اصطناعي على الجهاز

ورشة عملية لتشغيل نماذج اللغة على جهازك وإنشاء تطبيقات ذكية باستخدام [Foundry Local](https://foundrylocal.ai) و [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **ما Foundry Local?** Foundry Local بيئة تشغيل خفيفة تتيح لك تنزيل نماذج اللغة وإدارتها وتقديمها بالكامل على أجهزتك. وهي توفر **واجهة API متوافقة مع OpenAI** لذا يمكن لأي أداة أو SDK يتوافق مع OpenAI الاتصال بها، دون الحاجة إلى حساب سحابي.

### 🌐 دعم لغات متعددة

#### مدعوم عبر إجراء GitHub (مؤتمت ومحدّث باستمرار)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[العربية](./README.md) | [البنغالية](../bn/README.md) | [البلغارية](../bg/README.md) | [البورمية (ميانمار)](../my/README.md) | [الصينية (المبسطة)](../zh-CN/README.md) | [الصينية (التقليدية، هونغ كونغ)](../zh-HK/README.md) | [الصينية (التقليدية، ماكاو)](../zh-MO/README.md) | [الصينية (التقليدية، تايوان)](../zh-TW/README.md) | [الكرواتية](../hr/README.md) | [التشيكية](../cs/README.md) | [الدنماركية](../da/README.md) | [الهولندية](../nl/README.md) | [الإستونية](../et/README.md) | [الفنلندية](../fi/README.md) | [الفرنسية](../fr/README.md) | [الألمانية](../de/README.md) | [اليونانية](../el/README.md) | [العبرية](../he/README.md) | [الهندية](../hi/README.md) | [المجرية](../hu/README.md) | [الإندونيسية](../id/README.md) | [الإيطالية](../it/README.md) | [اليابانية](../ja/README.md) | [الكانادية](../kn/README.md) | [الخميرية](../km/README.md) | [الكورية](../ko/README.md) | [الليتوانية](../lt/README.md) | [الملايوية](../ms/README.md) | [المالايالامية](../ml/README.md) | [الماراثية](../mr/README.md) | [النيبالية](../ne/README.md) | [الإنجليزية النيجيرية العامية](../pcm/README.md) | [النرويجية](../no/README.md) | [الفارسية (الفارسية)](../fa/README.md) | [البولندية](../pl/README.md) | [البرتغالية (البرازيل)](../pt-BR/README.md) | [البرتغالية (البرتغال)](../pt-PT/README.md) | [البنجابية (الغورموخية)](../pa/README.md) | [الرومانية](../ro/README.md) | [الروسية](../ru/README.md) | [الصربية (السيريلية)](../sr/README.md) | [السلوفاكية](../sk/README.md) | [السلوفينية](../sl/README.md) | [الإسبانية](../es/README.md) | [السواحيلية](../sw/README.md) | [السويدية](../sv/README.md) | [التاغالوغية (الفلبينية)](../tl/README.md) | [التاميلية](../ta/README.md) | [التيلوغوية](../te/README.md) | [التايلاندية](../th/README.md) | [التركية](../tr/README.md) | [الأوكرانية](../uk/README.md) | [الأردية](../ur/README.md) | [الفيتنامية](../vi/README.md)

> **تفضّل استنساخ المستودع محليًا?**
>
> يتضمن هذا المستودع ترجمات إلى أكثر من 50 لغة، ما يزيد حجم التنزيل بدرجة كبيرة. لاستنساخه دون الترجمات، استخدم السحب المتفرق:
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
> بهذا تحصل على كل ما تحتاج إليه لإكمال الدورة مع تنزيل أسرع بكثير.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## أهداف التعلّم

بنهاية هذه الورشة، ستتمكن من:

| # | الهدف |
|---|-----------|
| 1 | تثبيت Foundry Local وإدارة النماذج باستخدام CLI |
| 2 | إتقان واجهة API الخاصة بـ Foundry Local SDK لإدارة النماذج برمجيًا |
| 3 | الاتصال بخادم الاستدلال المحلي باستخدام Python وJavaScript وC# SDK |
| 4 | إنشاء مسار (RAG) للتوليد المعزز بالاسترجاع، يستند إلى بياناتك الخاصة |
| 5 | إنشاء وكلاء ذكاء اصطناعي بتعليمات وشخصيات ثابتة |
| 6 | تنسيق سير عمل متعدد الوكلاء مع حلقات تغذية راجعة |
| 7 | استكشاف تطبيق ختامي بمستوى الإنتاج - Zava Creative Writer |
| 8 | إنشاء أطر عمل للتقييم باستخدام مجموعات بيانات مرجعية وتقييم LLM بوصفه حكمًا |
| 9 | نسخ الصوت باستخدام Whisper - تحويل الكلام إلى نص على الجهاز باستخدام Foundry Local SDK |
| 10 | تجميع نماذج مخصصة أو نماذج من Hugging Face وتشغيلها باستخدام ONNX Runtime GenAI وFoundry Local |
| 11 | تمكين النماذج المحلية من استدعاء وظائف خارجية باستخدام نمط استدعاء الأدوات |
| 12 | إنشاء واجهة مستخدم قائمة على المتصفح لـ Zava Creative Writer مع بث فوري |

---

## المتطلبات الأساسية

| المتطلب | التفاصيل |
|-------------|---------|
| **الأجهزة** | تختلف المتطلبات بحسب النموذج وموفر التنفيذ؛ لذا تأكد من توفر ذاكرة ومساحة قرص كافيتين للنسخة المحددة. |
| **نظام التشغيل** | Windows أو macOS على أجهزة Apple silicon أو إصدار مدعوم من Linux. راجع [الأنظمة الأساسية المدعومة](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | التثبيت عبر `winget install Microsoft.FoundryLocal` (Windows) أو `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). راجع [مرجع CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) و [الإصدارات](https://github.com/microsoft/Foundry-Local/releases) للاطلاع على تفاصيل التثبيت. |
| **بيئة تشغيل اللغة** | **Python 3.11–3.14**, **.NET 10 SDK**, أو **Node.js 22+**, بحسب المسار الذي تختاره |
| **Git** | لاستنساخ هذا المستودع |

---

## البدء

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| اللغة | بدء سريع |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## أجزاء الورشة

### الجزء 1: البدء باستخدام Foundry Local

**دليل المختبر:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- ما Foundry Local وكيفية عمله
- تثبيت CLI على Windows وmacOS
- استكشاف النماذج - عرضها وتنزيلها وتشغيلها
- فهم الأسماء المستعارة للنماذج والمنافذ الديناميكية

---

### الجزء 2: التعمق في Foundry Local SDK

**دليل المختبر:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- لماذا نستخدم SDK بدلًا من CLI لتطوير التطبيقات
- أنماط SDK الحالية لـ Python وJavaScript وC#
- إدارة الخدمة واستعراض الكتالوج ودورة حياة النموذج (التنزيل والتحميل وإلغاء التحميل)
- أنماط البدء السريع: Python `initialize()`وJavaScript `create()`وC# `CreateAsync()`
- البيانات الوصفية للنموذج والأسماء المستعارة واختيار النسخة بحسب الأجهزة

---

### الجزء 3: SDKs وواجهات API

**دليل المختبر:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- الاتصال بـ Foundry Local من Python وJavaScript وC#
- استخدام Foundry Local SDK لإدارة الخدمة برمجيًا
- بث إكمالات المحادثة عبر واجهة API المتوافقة مع OpenAI
- مرجع طرق SDK لكل لغة

**أمثلة التعليمات البرمجية:**

| اللغة | الملف | الوصف |
|----------|------|-------------|
| Python | `python/foundry-local.py` | محادثة أساسية متدفقة |
| C# | `csharp/BasicChat.cs` | محادثة متدفقة باستخدام .NET |
| JavaScript | `javascript/foundry-local.mjs` | محادثة متدفقة باستخدام Node.js |

---

### الجزء 4: التوليد المعزز بالاسترجاع (RAG)

**دليل المختبر:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- ما RAG ولماذا هو مهم
- إنشاء قاعدة معرفية داخل الذاكرة
- الاسترجاع القائم على تداخل الكلمات المفتاحية مع التقييم
- صياغة مطالبات نظام تستند إلى مصادر
- تشغيل مسار RAG كامل على الجهاز

**أمثلة التعليمات البرمجية:**

| اللغة | الملف |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### الجزء 5: إنشاء وكلاء الذكاء الاصطناعي

**دليل المختبر:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- ما وكيل الذكاء الاصطناعي (مقارنةً باستدعاء LLM خام)
- نمط `ChatAgent` وMicrosoft Agent Framework
- تعليمات النظام والشخصيات والمحادثات متعددة الأدوار
- المخرجات المنظّمة (JSON) من الوكلاء

**أمثلة التعليمات البرمجية:**

| اللغة | الملف | الوصف |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | وكيل واحد باستخدام Agent Framework |
| C# | `csharp/SingleAgent.cs` | وكيل واحد (نمط ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | وكيل واحد (نمط ChatAgent) |

---

### الجزء 6: سير العمل متعدد الوكلاء

**دليل المختبر:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- مسارات متعددة الوكلاء: باحث ← كاتب ← محرر
- التنسيق التسلسلي وحلقات التغذية الراجعة
- الإعدادات المشتركة وعمليات التسليم المنظّمة
- تصميم سير العمل متعدد الوكلاء الخاص بك

**أمثلة التعليمات البرمجية:**

| اللغة | الملف | الوصف |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | مسار من ثلاثة وكلاء |
| C# | `csharp/MultiAgent.cs` | مسار من ثلاثة وكلاء |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | مسار من ثلاثة وكلاء |

---

### الجزء 7: Zava Creative Writer - التطبيق الختامي

**دليل المختبر:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- تطبيق متعدد الوكلاء بأسلوب الإنتاج، يضم 4 وكلاء متخصصين
- مسار تسلسلي مع حلقات تغذية راجعة يوجّهها المُقيِّم
- مخرجات متدفقة، والبحث في كتالوج المنتجات، وعمليات تسليم JSON منظّمة
- تنفيذ كامل بلغة Python (FastAPI)وJavaScript (واجهة سطر أوامر Node.js)وC# (وحدة تحكم .NET)

**أمثلة التعليمات البرمجية:**

| اللغة | الدليل | الوصف |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | خدمة ويب FastAPI مع منسّق |
| JavaScript | `zava-creative-writer-local/src/javascript/` | تطبيق واجهة سطر أوامر Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | تطبيق وحدة تحكم .NET 10 |

---

### الجزء 8: التطوير الموجّه بالتقييم

**دليل المختبر:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- إنشاء إطار عمل منهجي لتقييم وكلاء الذكاء الاصطناعي باستخدام مجموعات بيانات مرجعية
- فحوصات قائمة على القواعد (الطول وتغطية الكلمات المفتاحية والمصطلحات المحظورة) + التقييم باستخدام LLM بوصفه حكمًا
- مقارنة متغيرات المطالبات جنبًا إلى جنب باستخدام بطاقات نتائج إجمالية
- يوسّع نمط وكيل Zava Editor من الجزء 7 ليصبح مجموعة اختبارات تعمل دون اتصال
- مسارات Python وJavaScript وC# المسارات

**أمثلة التعليمات البرمجية:**

| اللغة | الملف | الوصف |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | إطار عمل التقييم |
| C# | `csharp/AgentEvaluation.cs` | إطار عمل التقييم |
| JavaScript | `javascript/foundry-local-eval.mjs` | إطار عمل التقييم |

---

### الجزء 9: نسخ الكلام باستخدام Whisper

**دليل المختبر:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- نسخ الكلام إلى نص باستخدام OpenAI Whisper الذي يعمل محليًا
- معالجة صوتية تضع الخصوصية أولًا - لا يغادر الصوت جهازك مطلقًا
- مسارات Python وJavaScript وC# المسارات؛ يستخدم مثال JavaScript واجهة أصلية `AudioSession`
- يتضمن ملفات صوتية نموذجية بطابع Zava للتدرب عمليًا

**أمثلة التعليمات البرمجية:**

| اللغة | الملف | الوصف |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | نسخ الكلام باستخدام Whisper |
| C# | `csharp/WhisperTranscription.cs` | النسخ الصوتي باستخدام Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | النسخ الصوتي باستخدام Whisper |

> **ملاحظة:** تستخدم الأمثلة Foundry Local SDK لتنزيل نموذج Whisper وتحميله، ثم إجراء النسخ باستخدام جلسات صوتية أو عملاء أصليين. راجع الفهرس للاطّلاع على أسماء Whisper المستعارة المتاحة. يتطلب تنزيل النماذج اتصالًا بالإنترنت؛ أما الاستدلال فيُجرى محليًا.

---

### الجزء 10: استخدام نماذج مخصصة أو نماذج Hugging Face

**دليل المختبر:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- تجميع نماذج Hugging Face إلى تنسيق ONNX محسّن باستخدام منشئ النماذج ONNX Runtime GenAI
- التجميع المخصص للأجهزة (وحدة المعالجة المركزية، ووحدة معالجة الرسومات NVIDIA، وDirectML، وWebGPU) والتكميم (int4 وfp16 وbf16)
- إنشاء ملفات إعدادات قوالب المحادثة لـ Foundry Local
- إضافة النماذج المجمّعة إلى ذاكرة التخزين المؤقت لـ Foundry Local
- تشغيل النماذج المخصصة عبر CLI وREST API وOpenAI SDK
- مثال مرجعي: تجميع Qwen/Qwen3-0.6B من البداية إلى النهاية

---

### الجزء 11: استدعاء الأدوات باستخدام النماذج المحلية

**دليل المختبر:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- تمكين النماذج المحلية من استدعاء دوال خارجية (الأدوات/استدعاء الدوال)
- تعريف مخططات الأدوات باستخدام تنسيق استدعاء الدوال في OpenAI
- معالجة تدفق المحادثة متعدد الأدوار لاستدعاء الأدوات
- تنفيذ استدعاءات الأدوات محليًا وإعادة النتائج إلى النموذج
- التحقق من إمكانات النموذج قبل استخدام استدعاء الأدوات
- استخدام عملاء متوافقين مع OpenAI لاستدعاء الأدوات

**أمثلة التعليمات البرمجية:**

| اللغة | الملف | الوصف |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | استدعاء الأدوات باستخدام أدوات الطقس/والتعداد السكاني |
| C# | `csharp/ToolCalling.cs` | استدعاء الأدوات باستخدام .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | استدعاء الأدوات باستخدام عميل OpenAI |

---

### الجزء 12: إنشاء واجهة ويب لمحرر Zava الإبداعي

**دليل المختبر:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- إضافة واجهة أمامية قائمة على المتصفح إلى محرر Zava الإبداعي
- تقديم واجهة المستخدم المشتركة من Python (FastAPI)، وJavaScript (خادم HTTP في Node.js)، وC# (ASP.NET Core)
- استهلاك NDJSON المتدفق في المتصفح باستخدام Fetch API وReadableStream
- شارات حالة الوكيل المباشرة وبث نص المقالة في الوقت الفعلي

**الشفرة البرمجية (واجهة المستخدم المشتركة):**

| الملف | الوصف |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | تخطيط الصفحة |
| `zava-creative-writer-local/ui/style.css` | التنسيق |
| `zava-creative-writer-local/ui/app.js` | قارئ التدفق ومنطق تحديث DOM |

**إضافات الواجهة الخلفية:**

| اللغة | الملف | الوصف |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | تم تحديثه لتقديم واجهة المستخدم الثابتة |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | خادم HTTP جديد يغلّف المنسّق |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | مشروع ASP.NET Core جديد لواجهة API مصغّرة |

---

### الجزء 13: إكمال ورشة العمل

**دليل المختبر:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- ملخص لكل ما أنشأته خلال الأجزاء الاثني عشر
- أفكار إضافية لتوسيع تطبيقاتك
- روابط إلى الموارد والوثائق

---

## بنية المشروع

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

## الموارد

| المورد | الرابط |
|----------|------|
| موقع Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| كتالوج النماذج | [foundrylocal.ai/النماذج](https://www.foundrylocal.ai/models) |
| مستودع Foundry Local على GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| دليل البدء | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| مرجع Foundry Local SDK | [Microsoft Learn - مرجع SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - إطار عمل الوكلاء](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## الترخيص

هذا المشروع مرخّص بموجب [ترخيص MIT](../../LICENSE).

---

**بالتوفيق في البناء! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->