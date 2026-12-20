![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 7: كاتب Zava الإبداعي - التطبيق الختامي

> **الهدف:** استكشاف تطبيق متعدد الوكلاء يتعاون فيه أربعة وكلاء لصياغة مقالات لـ Zava Retail DIY باستخدام نموذج محلي.

هذا هو **المختبر الختامي** في ورشة العمل. يجمع كل ما تعلمته - تكامل SDK (الجزء 3)واسترجاع البيانات المحلية (الجزء 4)وشخصيات الوكلاء (الجزء 5)وتنسيق عمل الوكلاء المتعددين (الجزء 6) - في تطبيق متكامل متاح باستخدام **Python**, **JavaScript**, و **C#**.

---

## ما ستستكشفه

| المفهوم | موضعه في كاتب Zava |
|---------|----------------------------|
| إعداد النموذج | يختار التكوين المشترك نموذجًا محليًا وينزّله ويحمّله |
| الاسترجاع بأسلوب RAG | يبحث وكيل المنتجات في كتالوج محلي |
| تخصص الوكلاء | 4 وكلاء بمطالبات نظام مميزة |
| بث المخرجات | يعرض الكاتب الرموز في الوقت الفعلي |
| عمليات التسليم المنظّمة | الباحث → JSON، والمحرر → قرار JSON |
| حلقات التغذية الراجعة | يمكن للمحرر طلب مراجعتين كحد أقصى |

---

## البنية

يستخدم كاتب Zava الإبداعي **مسارًا متسلسلًا مع تغذية راجعة يقودها المُقيِّم**. تتبع تطبيقات اللغات الثلاث البنية نفسها:

![بنية كاتب Zava الإبداعي](../../../translated_images/ar/part7-zava-architecture.6abd0d700b667bf6.webp)

### الوكلاء الأربعة

| الوكيل | المدخلات | المخرجات | الغرض |
|-------|-------|--------|---------|
| **الباحث** | الموضوع + ملاحظات اختيارية | `{"web": [{url, name, description}, ...]}` | يجمع معلومات أساسية عبر LLM |
| **البحث عن المنتجات** | سياق المنتج | قائمة بالمنتجات المطابقة | استعلامات منشأة بواسطة LLM + بحث بالكلمات المفتاحية في كتالوج محلي |
| **الكاتب** | البحث + المنتجات + التكليف + الملاحظات | نص المقال المتدفق (مقسومًا عند `---`) | يصوغ مقالًا بجودة المجلات في الوقت الفعلي |
| **المحرر** | المقال + الملاحظات الذاتية للكاتب | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | يراجع الجودة ويبدأ إعادة المحاولة عند الحاجة |

### تدفق المسار

1. **الباحث** يتلقى الموضوع وينتج ملاحظات بحثية منظّمة (JSON)
2. **البحث عن المنتجات** يستعلم عن كتالوج المنتجات المحلي باستخدام مصطلحات بحث ينشئها LLM
3. **الكاتب** يجمع البحث + المنتجات + التكليف في مقال متدفق، ويضيف الملاحظات الذاتية بعد `---` فاصل
4. **المحرر** يراجع المقال ويعيد حكمًا بصيغة JSON:
   - `"accept"` → يكتمل المسار
   - `"revise"` → تُرسل الملاحظات إلى الباحث والكاتب (بحد أقصى محاولتا إعادة)

> **مهم:** ينشئ الباحث الملاحظات باستخدام النموذج؛ ولا يبحث في الويب أو يتحقق من المصادر. تحقّق من جميع الحقائق والاستشهادات قبل استخدام المقال. كما أن حكم المحرر منشأ بواسطة النموذج ولا يضمن الجودة.

إذا أعاد المحرر JSON غير صالح أو قرارًا غير معروف، يُبلغ المسار عن خطأ بدلًا من اعتبار المقال مقبولًا.

---

## المتطلبات المسبقة

- أكمل [الجزء 6: سير عمل متعدد الوكلاء](part6-multi-agent-workflows.md)
- جهازًا مدعومًا ومساحة قرص كافية للنموذج `phi-3.5-mini` الذي تنزّله النماذج عند الحاجة
- Python 3.11–3.14 لخدمة Python؛ أو Node.js 22 أو أحدث لـ JavaScript؛ أو .NET 10 SDK لـ C#

---

## التمارين

### التمرين 1 - تشغيل كاتب Zava الإبداعي

اختر لغتك وشغّل التطبيق:

<details>
<summary><strong>🐍 Python - خدمة ويب FastAPI</strong></summary>

يعمل إصدار Python كـ **خدمة ويب** محلية بواجهة REST API. وهو مثال لورشة عمل، وليس خلفية محصّنة للاستخدام الإنتاجي.

**الإعداد (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**الإعداد (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**التشغيل:**
```bash
uvicorn main:app --reload
```

**اختبره من طرفية أخرى (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**اختبره من طرفية أخرى (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

تُعرّف نقطة النهاية `text/event-stream` لكنها تصدر JSON مفصولًا بأسطر بدلًا من Server-Sent Events. قد يخزّن PowerShell الاستجابة مؤقتًا. وتظهر مراجعات المحرر وسجلات التقييم النهائي، كلٌّ منها في سطر JSON مستقل.

</details>

<details>
<summary><strong>📦 JavaScript - واجهة سطر أوامر Node.js</strong></summary>

يعمل إصدار JavaScript كتطبيق **CLI**, يطبع تقدم الوكلاء والمقال مباشرةً في وحدة التحكم.

**الإعداد:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**التشغيل:**
```bash
node main.mjs
```

سترى ما يلي:
1. حالة تنزيل نموذج Foundry Local وتحميله
2. تنفيذ كل وكيل بالتتابع مع رسائل الحالة
3. تدفق المقال إلى وحدة التحكم في الوقت الفعلي
4. قرار القبول/أو المراجعة من المحرر

</details>

<details>
<summary><strong>💜 C# - تطبيق وحدة تحكم .NET</strong></summary>

يعمل إصدار C# كتطبيق وحدة تحكم **.NET** مع المسار نفسه ومخرجات متدفقة.

**الإعداد:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**التشغيل:**
```bash
dotnet run
```

نمط المخرجات نفسه مثل إصدار JavaScript - رسائل حالة الوكلاء، والمقال المتدفق، وحكم المحرر.

</details>

---

### التمرين 2 - دراسة بنية التعليمات البرمجية

يحتوي تطبيق كل لغة على المكونات المنطقية نفسها. قارن البنى:

**Python** (`src/api/`):
| الملف | الغرض |
|------|---------|
| `foundry_config.py` | مدير Foundry Local المشترك والنموذج والعميل |
| `orchestrator.py` | تنسيق المسار مع حلقة تغذية راجعة |
| `main.py` | نقاط نهاية FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | بحث قائم على LLM مع مخرجات JSON |
| `agents/product/product.py` | استعلامات منشأة بواسطة LLM + بحث بالكلمات المفتاحية |
| `agents/writer/writer.py` | إنشاء مقال متدفق |
| `agents/editor/editor.py` | قرار قبول/أو مراجعة قائم على JSON |

**JavaScript** (`src/javascript/`):
| الملف | الغرض |
|------|---------|
| `foundryConfig.mjs` | تكوين Foundry Local المشترك وحالة التنزيل |
| `main.mjs` | المنسّق + نقطة دخول CLI |
| `researcher.mjs` | وكيل بحث قائم على LLM |
| `product.mjs` | إنشاء استعلامات LLM + بحث بالكلمات المفتاحية |
| `writer.mjs` | إنشاء مقال متدفق (مولّد غير متزامن) |
| `editor.mjs` | قبول JSON/أو قرار المراجعة |
| `products.mjs` | بيانات كتالوج المنتجات |

**C#** (`src/csharp/`):
| الملف | الغرض |
|------|---------|
| `Program.cs` | المسار الكامل: تحميل النموذج والوكلاء والمنسّق وحلقة التغذية الراجعة |
| `ZavaCreativeWriter.csproj` | مشروع .NET 10 مع حزمتَي Foundry Local وOpenAI |

> **ملاحظة تصميمية:** يفصل Python كل وكيل في ملفه الخاص/دليل (مناسب للفرق الأكبر). يستخدم JavaScript وحدةً واحدة لكل وكيل (مناسب للمشاريع متوسطة الحجم). أما C# فيضع كل شيء في ملف واحد باستخدام دوال محلية (مناسب للأمثلة المكتفية ذاتيًا). في بيئة الإنتاج، اختر النمط الملائم لأعراف فريقك.

---

### التمرين 3 - تتبّع التكوين المشترك

يستخدم كل وكيل في المسار عميل نموذج Foundry Local واحدًا مشتركًا. ادرس كيفية إعداده في كل لغة:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

يوضح هذا المقتطف كيف يصبح الاسم المستعار نموذجًا محمّلًا وعميل HTTP محليًا. تستورد جميع الوكلاء `client` و `model_id`؛ كما يتولى الملف الكامل معالجة إخفاق الإعداد وإغلاق العميل والخدمة والنموذج والمدير عند إيقاف التشغيل.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

يبدأ هذا المقتطف الخدمة ويجهّز نموذجًا قبل إنشاء العميل. تستورد جميع الوكلاء `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - أعلى Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

تستخدم دوال الوكلاء `chatClient` المشترك في الملف نفسه. كما يكتشف المثال الكامل موفّري التنفيذ، وهي مكونات وقت التشغيل التي يمكنها تمكين تسريع الأجهزة.

</details>

> **النمط الأساسي:** اختر نموذجًا، ونزّله إذا لزم الأمر، وحمّله قبل إرسال الطلبات. يبدأ مثال Python خدمة الويب بعد التحميل؛ أما JavaScript وC# فيبدآن خدمتيهما أولًا. ويستخدم كل منهما عنوان URL للخدمة الذي يُعيّن ديناميكيًا.

---

### التمرين 4 - فهم حلقة التغذية الراجعة

حلقة التغذية الراجعة هي ما يجعل هذا المسار «ذكيًا» - إذ يمكن للمحرر إعادة العمل للمراجعة. تتبّع المنطق:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**أسئلة للتفكير:**
- لماذا حُدّد عدد المحاولات باثنتين؟ ماذا يحدث إذا زدت العدد؟
- لماذا يتلقى الباحث `researchFeedback` بينما يتلقى الكاتب `editorFeedback`?
- ماذا سيحدث إذا قال المحرر دائمًا «راجع»؟

---

### التمرين 5 - تعديل وكيل

جرّب تغيير سلوك أحد الوكلاء ولاحظ أثر ذلك في المسار:

| التعديل | ما الذي يجب تغييره |
|-------------|----------------|
| **محرر أكثر صرامة** | غيّر مطالبة نظام المحرر ليطلب دائمًا مراجعة واحدة على الأقل |
| **مقالات أطول** | غيّر مطالبة الكاتب من «800-1000 كلمة» إلى «1500-2000 كلمة» |
| **منتجات مختلفة** | أضف منتجات إلى كتالوج المنتجات أو عدّلها |
| **موضوع بحث جديد** | غيّر القيمة الافتراضية لـ `researchContext` إلى موضوع مختلف |
| **باحث يقتصر على JSON** | اجعل الباحث يعيد 10 عناصر بدلًا من 3-5 |

> **نصيحة:** بما أن اللغات الثلاث تنفذ البنية نفسها، يمكنك إجراء التعديل نفسه باللغة التي تفضلها.

---

### التمرين 6 - إضافة وكيل خامس

وسّع المسار بإضافة وكيل جديد. إليك بعض الأفكار:

| الوكيل | موضعه في المسار | الغرض |
|-------|-------------------|---------|
| **مدقّق الحقائق** | بعد الكاتب وقبل المحرر | التحقق من الادعاءات بالاستناد إلى بيانات البحث |
| **محسّن SEO** | بعد موافقة المحرر | إضافة وصف تعريفي وكلمات مفتاحية ومعرّف رابط |
| **رسّام** | بعد موافقة المحرر | إنشاء مطالبات صور للمقال |
| **مترجم** | بعد موافقة المحرر | ترجمة المقال إلى لغة أخرى |

**الخطوات:**
1. اكتب مطالبة نظام الوكيل
2. أنشئ دالة الوكيل (وفق النمط الموجود في لغتك)
3. أدرجه في المنسّق في الموضع المناسب
4. حدّث/سجل المخرجات لإظهار مساهمة الوكيل الجديد

---

## كيف يعمل Foundry Local والوكلاء معًا

يستخدم هذا التطبيق استدعاءات محادثة عادية ومطالبات مركزة لإنشاء وكلاء متخصصين. كُتب التنسيق داخل التطبيق، ولم يوفره إطار عمل للوكلاء:

| الطبقة | المكوّن | الدور |
|-------|-----------|------|
| **بيئة التشغيل** | Foundry Local | ينزّل النموذج ويديره ويقدمه محليًا |
| **العميل** | OpenAI SDK | يرسل إكمالات المحادثة إلى نقطة النهاية المحلية |
| **الوكيل** | مطالبة النظام + استدعاء محادثة | سلوك متخصص عبر تعليمات مركزة |
| **المنسّق** | منسّق المسار | يدير تدفق البيانات وتسلسل الخطوات وحلقات التغذية الراجعة |

الفكرة الأساسية: يمكن استخدام أفكار التنسيق العامة نفسها مع نقطة نهاية محلية. قد تختلف إمكانات النموذج وجودة المخرجات وواجهات API المدعومة عن خدمة سحابية. وللاطلاع على نهج منفصل قائم على إطار عمل، راجع [Foundry Local مع Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## أهم النقاط

| المفهوم | ما تعلمته |
|---------|-----------------|
| بنية التطبيق | كيفية تنظيم مثال متعدد الوكلاء بإعداد مشترك ووكلاء منفصلين |
| إعداد النموذج | كيفية اختيار نموذج وتخزينه مؤقتًا وتحميله والاتصال به |
| تخصص الوكلاء | لكل واحد من الوكلاء الأربعة تعليمات مركزة وتنسيق مخرجات محدد |
| الإنشاء المتدفق | يعرض الكاتب الرموز في الوقت الفعلي، ما يتيح واجهات مستخدم سريعة الاستجابة |
| حلقات التغذية الراجعة | يمكن لإعادة المحاولة التي يطلبها المحرر أن تطلب مراجعات، لكن المخرجات تظل بحاجة إلى مراجعة |
| أنماط متعددة اللغات | تعمل البنية نفسها في Python وJavaScript وC# |
| واجهة API محلية | يوفر Foundry Local نقطة نهاية متوافقة مع OpenAI للاستدلال المحلي |

---

## الخطوة التالية

تابع إلى [الجزء 8: التطوير القائم على التقييم](part8-evaluation-led-development.md) لبناء إطار تقييم منهجي لوكلائك، باستخدام مجموعات بيانات مرجعية وفحوصات قائمة على القواعد وتقييم التحكيم بواسطة LLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->