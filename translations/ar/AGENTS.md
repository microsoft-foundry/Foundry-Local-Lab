# تعليمات وكلاء البرمجة

يوفّر هذا الملف سياقًا لوكلاء البرمجة بالذكاء الاصطناعي (مثل GitHub Copilot وCopilot Workspace وCodex وغيرها) الذين يعملون في هذا المستودع.

## نظرة عامة على المشروع

هذا **ورشة عمل تطبيقية** لبناء تطبيقات الذكاء الاصطناعي باستخدام [Foundry Local](https://foundrylocal.ai) — بيئة تشغيل خفيفة تنزّل نماذج اللغة وتديرها وتخدمها بالكامل على الجهاز عبر واجهة API متوافقة مع OpenAI. تتضمن الورشة أدلة مختبرات خطوة بخطوة ونماذج تعليمات برمجية قابلة للتشغيل بلغة Python وJavaScript وC#.

## بنية المستودع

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

## تفاصيل اللغات وأطر العمل

### Python
- **الموقع:** `python/`, `zava-creative-writer-local/src/api/`
- **التبعيات:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **الحزم الرئيسية:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **النطاق المدعوم للورشة:** Python 3.11–3.14 (متطلبات موصل Agent Framework)
- **التشغيل:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **الموقع:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **التبعيات:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **الحزم الرئيسية:** `foundry-local-sdk`, `openai`
- **حزمة تطوير Foundry Local:** تثبّت ملفات بيان JavaScript كلاهما الإصدار `foundry-local-sdk` 2.5.0.
- **نظام الوحدات:** وحدات ES (`.mjs` ، وملفات `"type": "module"`)
- **الحد الأدنى للإصدار:** Node.js 22+
- **التشغيل:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **الموقع:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **ملفات المشروع:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **الحزم الرئيسية:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **الهدف:** .NET 10.0 (TFM مشروط: `net10.0-windows10.0.26100` على Windows، `net10.0` وفي الأماكن الأخرى)
- **التشغيل:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## أعراف البرمجة

### عام
- جميع نماذج التعليمات البرمجية **أمثلة مكتفية ذاتيًا في ملف واحد** — دون مكتبات أدوات مساعدة مشتركة أو تجريدات.
- يعمل كل نموذج بشكل مستقل بعد تثبيت تبعياته الخاصة.
- مفاتيح API هي قيم نائبة وهمية بوضوح، مثل `"foundry-local"` أو `"not-required"`.
- اكتشف عنوان URL الديناميكي للخدمة المحلية أثناء التشغيل (`manager.urls[0]` في Python وJavaScript)، ثم أضف `/v1` لعميل OpenAI.
- تتولى حزمة تطوير Foundry Local بدء تشغيل الخدمة واكتشاف نقطة النهاية؛ فضّل أنماط حزمة التطوير على المنافذ المحددة مسبقًا.

### Python
- استخدم `openai` حزمة التطوير مع `OpenAI(base_url=..., api_key="not-required")`.
- هيّئ `FoundryLocalManager` باستخدام `Configuration` من `foundry_local_sdk`، ثم استخدم `FoundryLocalManager.instance` لدورة الحياة التي تديرها حزمة التطوير.
- للبث: كرّر على `stream` كائن باستخدام `for chunk in stream:`.
- لا تستخدم تعليقات توضيحية للأنواع في ملفات النماذج (لإبقاء النماذج موجزة للمتعلمين في الورشة).

### JavaScript
- صياغة وحدات ES: `import ... from "..."`.
- أنشئ المدير باستخدام `FoundryLocalManager.create({ appName })`، ثم احصل على نموذج وحمّله عبر `manager.catalog`.
- للدردشة الأصلية، استخدم `ChatSession`, `Request` و `Item`؛ واستهلك `processStreamingRequest()` باستخدام `for await` وتخلّص من الجلسة والمدير.
- يستخدم نموذج Whisper `AudioSession` و `Item.audioFromUri()`؛ وافحص `speechResult` النص المُعاد.
- لنماذج HTTP المتوافقة مع OpenAI، ابدأ خدمة الويب واستخدم `OpenAI` من `"openai"` مع عنوان URL المكتشف.
- المستوى الأعلى `await` مستخدم في جميع المواضع.

### C#
- تفعيل أنواع القيم القابلة للإفراغ، والاستيرادات الضمنية، و.NET 10.
- استخدم `FoundryLocalManager.CreateAsync()` و `manager.StartWebServiceAsync()` لدورة الحياة التي تديرها حزمة التطوير.
- البث: `CompleteChatStreaming()` باستخدام `foreach (var update in completionUpdates)`.
- الرئيسية `csharp/Program.cs` هي موجّه CLI يوجّه الطلبات إلى دوال `RunAsync()` ثابتة.

### استدعاء الأدوات
- يختلف دعم استدعاء الأدوات باختلاف النموذج وإصداره؛ تحقّق من بيانات الفهرس الحالية.
- تتبع مخططات الأدوات تنسيق JSON لاستدعاء الدوال في OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- تستخدم المحادثة نمطًا متعدد الأدوار: المستخدم ← المساعد (tool_calls) ← الأداة (النتائج) ← المساعد (الإجابة النهائية).
- يجب أن تتطابق قيمة `tool_call_id` في رسائل نتائج الأدوات مع قيمة `id` في استدعاء الأداة الصادر عن النموذج.
- تستخدم النماذج عملاء متوافقين مع OpenAI؛ أما C# فيعرّف الأدوات باستخدام `ChatTool.CreateFunctionTool()`.

### عملاء حزمة التطوير الأصلية
- يدعم JavaScript SDK 2.5.0 واجهات `ChatSession` الأصلية و `AudioSession`. واجهتا `ChatClient` المباشرة القديمتان و `AudioClient` مهملتان؛ أما `completeStreamingChat()` فيعيد تدفقًا قابلًا للتكرار غير متزامن.
- يحتفظ نموذج استدعاء الأدوات في JavaScript باستخدام HTTP المتوافق مع OpenAI لأن التحقق المباشر من الرسائل `ChatClient` يرفض استدعاءات أدوات المساعد ذات المحتوى الفارغ.
- تختلف واجهات API الأصلية باختلاف إصدار حزمة التطوير؛ استخدم الأمثلة من [المرجع الحالي لحزمة التطوير](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) المتوافقة مع الحزمة المثبتة.

### نماذج الاستدلال
- تختلف علامات الاستدلال حسب النموذج. راجع وثائق النموذج المحدد قبل تحليلها.

## أدلة المختبرات

توجد ملفات المختبر في `labs/` بصيغة Markdown، وتتبع بنية موحّدة:
- صورة شعار في الترويسة
- عنوان ومربع توضيحي للهدف
- نظرة عامة وأهداف التعلّم والمتطلبات المسبقة
- أقسام تشرح المفاهيم مع مخططات
- تمارين مرقّمة مع كتل تعليمات برمجية ومخرجات متوقعة
- جدول ملخص، ونقاط رئيسية، وقراءات إضافية
- رابط تنقّل إلى الجزء التالي

عند تحرير محتوى المختبر:
- حافظ على نمط تنسيق Markdown الحالي وتسلسل الأقسام.
- يجب تحديد اللغة في كتل التعليمات البرمجية (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- وفّر نسختين من أوامر الصدفة، واحدة لـ bash وأخرى لـ PowerShell، عندما يختلف الأمر باختلاف نظام التشغيل.
- استخدم `> **Note:**`, `> **Tip:**`، و `> **Troubleshooting:**` أنماط مربعات التنبيه.
- تستخدم الجداول تنسيق `| Header | Header |` الأنابيب.

## أوامر البناء والاختبار

| الإجراء | الأمر |
|--------|---------|
| **نماذج Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **نماذج JS** | `cd javascript && npm install && node <script>.mjs` |
| **نماذج C# #** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (للويب)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (للويب)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **واجهة سطر أوامر Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **إنشاء المخططات** | `npx mmdc -i <input>.mmd -o <output>.svg` (يتطلب صلاحيات الجذر `npm install`) |

## التبعيات الخارجية

- **واجهة سطر أوامر Foundry Local** تُستخدم في تمارين واجهة سطر الأوامر (`winget install Microsoft.FoundryLocal` أو `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- الاختيارية في حزمة التطوير **خدمة الويب الخاصة بـ Foundry Local** توفّر واجهة REST متوافقة مع OpenAI على منفذ ديناميكي.
- لا يلزم استخدام خدمات سحابية أو مفاتيح API أو اشتراكات Azure لتشغيل أي نموذج.
- الجزء 10 (النماذج المخصصة) يتطلب أيضًا `onnxruntime-genai` ويُنزّل أوزان النماذج من Hugging Face.

## الملفات التي ينبغي عدم إيداعها

ينبغي أن يستثني الملف `.gitignore` ، وهو يفعل ذلك في معظم الحالات، (وذلك من أجل):
- `.venv/` — البيئات الافتراضية لـ Python
- `node_modules/` — تبعيات npm
- `models/` — مخرجات نماذج ONNX المترجمة (— الملفات الثنائية الكبيرة التي ينشئها الجزء 10)
- `cache_dir/` — ذاكرة التخزين المؤقت لتنزيلات نماذج Hugging Face
- `.olive-cache/` — دليل عمل Microsoft Olive
- `samples/audio/*.wav` — عينات الصوت المُنشأة (التي يُعاد إنشاؤها عبر `python samples/audio/generate_samples.py`)
- عناصر البناء القياسية في Python (`__pycache__/`, `*.egg-info/`, `dist/`وما إلى ذلك.)

## الترخيص

MIT — راجع `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->