![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 2: نظرة متعمقة على SDK الخاص بـ Foundry Local

> **الهدف:** استخدام SDK الخاص بـ Foundry Local لاكتشاف النماذج المحلية وإدارتها، وفهم متى ينبغي استخدام خدمة ويب محلية.

## نظرة عامة

في الجزء 1 استخدمت واجهة سطر الأوامر الخاصة بـ Foundry Local (CLI) لاستكشاف النماذج. يمكنك الآن تنفيذ العمل نفسه من داخل تطبيق باستخدام مجموعة أدوات تطوير البرمجيات (SDK). اعتبر SDK الجزء من تطبيقك الذي يجهّز النموذج؛ ويمكن لشفرتك الخاصة بالمحادثة بعد ذلك استخدامه للإجابة عن الأسئلة.

ستستكشف دورة حياة النموذج باستخدام Python أو JavaScript أو C#. اختر لغة واحدة ونفّذ التمارين بالوتيرة التي تناسبك. وتُعدّ [المرجعية الحالية لـ SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) المرجع المعتمد لواجهة API الكاملة.

## أهداف التعلّم

بنهاية هذا المختبر، ستتمكن من:

- شرح الفرق بين CLI وSDK.
- تهيئة مدير والعثور على النماذج في كتالوجه.
- وصف الفرق بين تنزيل النموذج وتحميله وإلغاء تحميله.
- شرح الأسماء المستعارة ومتغيرات الأجهزة وموفّرات التنفيذ.
- الاختيار بين الاستدلال الأصلي وخدمة الويب المحلية الاختيارية.

---

## المتطلبات الأساسية

أكمل [الجزء 1](part1-getting-started.md). استخدم أمثلة ورشة العمل مع Python 3.11–3.14 أو Node.js 22 أو إصدار أحدث، أو .NET 10 SDK. ويأخذ نطاق إصدارات Python أيضًا في الحسبان تبعية Agent Framework المستخدمة في التمارين اللاحقة.

تفيد CLI في استكشاف الكتالوج، لكن SDK الحالية لا تتطلب وجود CLI على جهاز المستخدم النهائي للتطبيق. ستحتاج إلى اتصال بالإنترنت لتنزيل الحزم والنماذج وموفّرات التنفيذ المحتملة للمرة الأولى.

> **ملاحظة:** يستهدف مشروع ورشة العمل بلغة C# إصدار .NET 10، وهو إصدار بدعم طويل الأمد. انتهى الدعم لـ .NET 9 في 10 نوفمبر 2026؛ راجع [دورة حياة .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## المفهوم: SDK وCLI

تدير الأداتان النماذج المحلية، لكن لكل منهما استخدام مختلف. استخدم CLI تفاعليًا؛ واستخدم SDK عندما يحتاج برنامجك إلى إدارة النماذج بنفسه.

| المهمة | CLI | SDK |
|------|-----|-----|
| استكشاف النماذج | `foundry model list` | استعراض كتالوج المدير |
| تنزيل نموذج | `foundry model download <alias>` | التنزيل من خلال كائن نموذج |
| فحص الخادم | `foundry server status` | بدء خدمة الويب الاختيارية وقراءة عناوين URL الخاصة بها |
| تنفيذ الاستدلال | أوامر CLI | استدلال أصلي داخل العملية أو نقطة نهاية محلية متوافقة مع OpenAI |

يُعدّ **مستوى التحكم** مسؤولًا عن تجهيز النموذج: اكتشافه وتنزيله وتحميله وإلغاء تحميله. أما **مستوى البيانات** فيتولى الاستدلال: إرسال مطالبة وتلقي الاستجابة المُنشأة. لا يحتاج الاستدلال الأصلي إلى خادم HTTP؛ بينما تستخدم SDK خارجية للاستدلال خدمة الويب المحلية الاختيارية.

---

## تمارين المختبر

### التمرين 1: تثبيت SDK

استخدم ملف تبعيات مشروع ورشة العمل بدلًا من دمج شفرات من أجيال مختلفة من SDK. تحقق من الملفات في نسخة المشروع لديك لمعرفة الإصدارات المثبّتة فعليًا.

<details>
<summary><h3>🐍 Python</h3></summary>

من جذر المستودع، أنشئ بيئة افتراضية وفعّلها:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS أو Linux، استخدم:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

الحزمة الحالية هي `foundry-local-sdk`، ويُستورد اسمها على النحو التالي `foundry_local_sdk`. أما `foundry_local` الاستيراد وتهيئة المُنشئ فهما خاصان بـ SDK القديمة؛ راجع [دليل الترحيل](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

ملف `package.json` ورشة العمل يثبّت الإصدار `foundry-local-sdk` 2.5.0. توجد شيفرة JavaScript v2 في [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)؛ أما المجلد الأقدم `sdk/js` فيصف التطبيق القديم. لا تخلط الأمثلة من إصدارات رئيسية مختلفة للحزمة.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

بالنسبة إلى مشروع جديد، تستخدم [المرجعية الحالية لـ SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) الاسم `Microsoft.AI.Foundry.Local`. وتُعدّ إعدادات المشروع الخاصة بالنظام الأساسي ومعرّف وقت التشغيل وتبعيات GPU الاختيارية على Linux أمورًا مهمة: اتبع تلك المرجعية و [مشروع خادم الويب الرسمي](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)بدلًا من نسخ نطاق إصدار قديم لحزمة WinML. وتعرض [صفحة حزمة NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) الإصدارات المنشورة.

> **ملاحظة:** قد يستهدف إعداد مشروع العينة الرسمي نفسه .NET 9. تحقق من إطار العمل المستهدف وعدّله إلى إطار عمل مدعوم قبل استخدامه كمشروع جديد؛ وتحقق من النتيجة على نظامك الأساسي.

</details>

### التمرين 2: استكشاف الكتالوج

يعرض **الكتالوج** النماذج المتاحة لـ SDK؛ ولا يعني ذلك أن كل نموذج قد نُزّل. ابدأ بالدليل السريع الموجز للغتك في [المرجعية الحالية لـ SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). ينشئ هذا الدليل مديرًا ويسرد النماذج من دون تحميل أي منها.

| اللغة | التهيئة والكتالوج |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`، ثم `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`، ثم `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`، ثم `FoundryLocalManager.Instance.GetCatalogAsync()` و `ListModelsAsync()` |

إن الوصول إلى المفرد في Python جزء من واجهة Python API الحالية. في JavaScript 2.5.0، استخدم المدير الذي يعيده `create()` وتخلّص منه عند الانتهاء.

<details>
<summary><h3>🐍 Python</h3></summary>

احفظ هذا المثال باسم `inspect_catalog.py` في `python`، ثم شغّل `python inspect_catalog.py` من ذلك المجلد:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**النتيجة المتوقعة:** سيظهر العدد وما يصل إلى عشرة أسماء مستعارة. لا يؤدي هذا السرد إلى تنزيل أي نموذج. ويُغلق المدير حتى إذا فشل السرد.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

جرّب مثال JavaScript 2.5.0 الكامل هذا بعد تثبيت تبعيات ورشة العمل. احفظه باسم `inspect-catalog.mjs` في `javascript`، ثم شغّل `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**النتيجة المتوقعة:** سترى عدد الأسماء المستعارة والمعرّف المحدد والمعرّفات والبيانات الوصفية المتاحة لمتغيرات ذلك الاسم المستعار. يختلف العدد والحقول باختلاف الجهاز والكتالوج. إذا لم يظهر هذا الاسم المستعار، فاختر واحدًا من `foundry model list`. لا يؤدي فحص الكتالوج إلى تنزيل النموذج. يتبع هذا المثال [واجهة نماذج JavaScript ذات الإصدار المحدد](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) و [أنواع البيانات الوصفية](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

في [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)، أدرج ما يلي مباشرة بعد `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

شغّل `dotnet run chat` من `csharp`. **النتيجة المتوقعة:** سيظهر العدد وما يصل إلى عشرة أسماء مستعارة قبل أن يتابع المثال تنزيل النموذج الذي اختاره وتحميله. هذا المقتطف إضافة إلى الطريقة الحالية، وليس برنامجًا مستقلًا.

</details>

لفحص البيانات الوصفية عبر المسارات، استخدم `foundry model info phi-3.5-mini` و `foundry model list --variants` من دون الاعتماد على حقول من `FoundryModelInfo` واجهة API القديمة.

### التمرين 3: التنزيل والتحميل وإلغاء التحميل

اتبع الآن رحلة النموذج. يُعدّ **التخزين المؤقت** مساحة تخزين على القرص؛ أما التحميل فينقل النموذج المحدد إلى بيئة التشغيل للاستدلال. ويؤدي إلغاء تحميله إلى تحرير الذاكرة التي يشغلها، لكنه لا يحذف النسخة المنزّلة من ذاكرة التخزين المؤقت.

1. اختر اسمًا مستعارًا من `foundry model list` أو من كتالوج SDK. إن **الاسم المستعار** اسم موجز مثل `phi-4-mini`, `phi-3.5-mini`أو `qwen2.5-0.5b`.
2. احصل على كائن النموذج باستخدام `manager.catalog.get_model(alias)` في Python، أو `await manager.catalog.getModel(alias)` في JavaScript، أو `await catalog.GetModelAsync(alias)` في C#.
3. تحقق من نجاح البحث. نزّل النموذج إذا لزم الأمر، ثم حمّله. وبعد استخدامه، ألغِ تحميله ونظّف الموارد.

للاطلاع على مثال محادثة كامل، اقرأ عينة ورشة العمل المطابقة: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)، أو [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). يرشدك الجزء 3 إلى كيفية تشغيلها. تستخدم عينتا Python وJavaScript `finally` للتنظيف؛ أما عينة C# فتلغي تحميل النموذج في المسار المعتاد، لذا أضف تنظيفًا آمنًا عند حدوث الأخطاء إذا كنت تعدّلها.

| الخطوة | Python | JavaScript | C# |
|------|--------|------------|----|
| التنزيل | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| التحميل | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| إلغاء التحميل | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

هذه عمليات منفردة على النموذج الذي حصلت عليه في الخطوة 2، وليست برامج مستقلة. تبقى النسخة المنزّلة في ذاكرة التخزين المؤقت بعد إلغاء تحميلها، لذا يمكن إعادة استخدامها عند التشغيل لاحقًا.

جرّب دورة الحياة الكاملة باستخدام CLI أولًا؛ واستبدل الاسم المستعار إذا لم يكن متاحًا:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**النتيجة المتوقعة:** يبقى النموذج المخزّن مؤقتًا مدرجًا بعد إلغاء تحميله. قد يستغرق التنزيل الأول بعض الوقت. تدير هذه الأوامر البرنامج الخفي الخاص بـ CLI؛ أما تطبيقات SDK فتدير بيئة التشغيل الخاصة بها داخل العملية، وقد تختلف إعداداتها أو مواقع ذاكرة التخزين المؤقت فيها. لا تفترض أن قائمة النماذج المحمّلة لدى البرنامج الخفي هي نفسها قائمة النماذج المحمّلة لدى تطبيق SDK. راجع [مرجع CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

لمعاينة دورة الحياة نفسها باستخدام SDK، استخدم مثال JavaScript الكامل في التمرين 5 أدناه. يفحص المثال النماذج المخزّنة مؤقتًا والمحملة من خلال مديره الخاص قبل العملية وبعدها.

> **نصيحة:** قد يستغرق التنزيل الأول عدة دقائق ويتطلب مساحة كبيرة على القرص. وقد يتغير التوفر وحجم النموذج والأجهزة المتوافقة، لذا تحقّق من الكتالوج المباشر بدلًا من الاعتماد على قائمة ثابتة. يصف [المشروع الأصلي](https://github.com/microsoft/Foundry-Local) عائلات النماذج، ومنها GPT-OSS وQwen وDeepSeek وMistral وPhi؛ لكن لا يتوفر كل نموذج أو متغير على كل جهاز.

### التمرين 4: فهم المتغيرات والأجهزة

إن **المتغير** نموذج مُعدّ لبيئة تشغيل أو جهاز معين. أما **موفّر التنفيذ** ((EP)) فيربط الاستدلال بأجهزة مثل CPU أو GPU أو NPU. ويتيح الاسم المستعار لـ SDK اختيار متغير مناسب ومتاح؛ لكنه لا يضمن استخدام جهاز معين أو تحقيق أفضل أداء في كل إعداد.

شغّل `foundry model list --variants` و `foundry model info <alias>` لفحص الخيارات المتاحة. وللاطلاع على البيانات الوصفية الخاصة بـ SDK وطرق الاختيار، راجع مرجع الإصدار المثبّت لديك.

يمكن أن تساعدك البيانات الوصفية على مقارنة مهمة النموذج وحجمه وترخيصه ومتغيراته المتاحة قبل التنزيل. تحقق من هذه التفاصيل في الكتالوج المباشر؛ فالنموذج المناسب للمحادثة ليس بالضرورة مناسبًا للتعرّف على الكلام أو استدعاء الأدوات.

يتضمن [دليل تكامل الاستدلال](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) الحالي تسجيل موفّرات التنفيذ في أمثلته. يختلف دعم الأجهزة وإعدادها بحسب النظام الأساسي وإصدار الحزمة. لا تفترض الحاجة إلى حزمة WinML منفصلة أو توفر موفّر NPU معين؛ بل تحقق من إعداد المشروع الرسمي وموفّرات التنفيذ المتاحة على جهازك.

### التمرين 5: الاستدلال الأصلي أم HTTP محلي؟

يعمل الاستدلال الأصلي داخل عملية التطبيق. وهو نقطة بداية مفيدة عندما يكون التطبيق وحده هو الذي يحتاج إلى النموذج. يقدم [دليل المحادثة الأصلية](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) أمثلة كاملة وحديثة لكل لغة.

تتيح خدمة الويب المحلية نقطة نهاية REST متوافقة مع OpenAI. استخدمها عندما تحتاج SDK خاصة بـ OpenAI أو عميل HTTP آخر إلى استدعاء النموذج. ابدأ الخدمة قبل قراءة عنوان URL المخصص لها، وأضف `/v1` لعميل OpenAI كما هو موضح في الجزء 3. ويجنبك المنفذ المعين ديناميكيًا افتراض أن منفذًا ثابتًا متاح.

> **ملاحظة:** يستخدم JavaScript SDK 2.5.0 `ChatSession` للمثال الأصلي أدناه. أما `ChatClient` المباشر الأقدم فيها فهو مهمل وله تنسيق استجابة مختلف. راجع [دليل المحادثة الأصلية](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

جرّب البث الأصلي وفحص دورة حياة SDK معًا. احفظ مثال JavaScript 2.5.0 الكامل هذا باسم `native-lifecycle.mjs` في `javascript` وشغّل `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**النتيجة المتوقعة:** يصل النص على دفعات. بعد إلغاء التحميل، لن يظهر النموذج على أنه محمّل لدى هذا المدير، لكنه سيظل مخزّنًا مؤقتًا. وقد تظهر نماذج أخرى أيضًا في القوائم. لا يبدأ هذا المثال خدمة الويب. إذا احتاج جهازك إلى إعداد إضافي لموفّر التنفيذ، فراجع [دليل التكامل الرسمي](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **استكشاف الأخطاء وإصلاحها:** قد يتطلب التوليد الأصلي ذاكرة كبيرة لذاكرة التخزين المؤقت لسياق النموذج. إذا تعذّر التخصيص، فأغلق التطبيقات الأخرى كثيفة استهلاك الذاكرة أو جرّب نموذجًا أصغر، مثل `qwen2.5-0.5b`، وذلك بتغيير الاسم المستعار. تختلف النتائج ومتطلبات الذاكرة باختلاف النموذج والجهاز.

متعلمو Python وC# يمكنهم اتباع الأمثلة الكاملة في [دليل الدردشة الأصلي](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)، ثم مقارنة النتائج بعينة HTTP في الجزء 3.

### التمرين 6: التحقق من إصدارات النماذج وتحديثات الفهرس

يتغير فهرس النماذج المتاحة بمرور الوقت. في تمرين فهرس JavaScript 2.5.0، أضف ما يلي بعد الحصول على `model` لمقارنة الإصدار المحدد بأحدث إصدار مطابق في الفهرس:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**النتيجة المتوقعة:** قد تتطابق المعرّفات أو تختلف. يتحقق هذا من بيانات الفهرس الوصفية في SDK؛ ولا يفرض تحديثًا أو تنزيلًا أو تحميلًا أو ترقيةً للنموذج. راجع الإصدار وحجمه وترخيصه وتوافقه مع الأجهزة قبل اختيار إصدار مختلف. توثّق الطريقة في [مصدر الفهرس ذي الإصدارات](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

أما Python القديمة `refresh_catalog()`, `is_model_upgradeable()`، و `upgrade_model()` تنتمي الأمثلة إلى واجهة API قديمة. راجع [المرجع الحالي](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ودليل الترحيل للإصدار المثبّت لديك قبل محاولة إجراء تحديث أو ترقية صريحة؛ فهذا التدريب لا يزعم وجود عملية عامة مكافئة دون API تم التحقق منها.

### التمرين 7: مقارنة نموذج استدلال

جرّب اسمًا مستعارًا ثانيًا لنموذج دردشة متاحًا على جهازك. إذا كان الفهرس يوفر `phi-4-mini-reasoning` لأجهزتك، فقارنه بنموذج دردشة آخر متاح باستخدام السؤال الرياضي نفسه. وتوضح [بطاقة النموذج](https://huggingface.co/microsoft/Phi-4-mini-reasoning) تركيزه على الاستدلال الرياضي.

على سبيل المثال، بعد التحقق من الأسماء المستعارة في `foundry model list`، شغّل ما يلي كلًّا على حدة:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**النتيجة المتوقعة:** قارن الإجابات بالعدد 391 ولاحظ زمن الاستجابة وطول المخرجات. قد تقدم النماذج إجابات مختلفة أو غير صحيحة. وقد يتضمن نموذج الاستدلال علامات خاصة بالنموذج؛ فلا تفترض أن جميع النماذج تعرض الاستدلال أو تستخدم العلامات نفسها. إذا لم يكن الاسم المستعار لنموذج الاستدلال متاحًا، فقارن بدلًا من ذلك بين نموذجي دردشة متاحين.

إذا لم يُعثر على نموذج أو تعذّر تحميله، فاعرض الفهرس مجددًا وجرّب إصدارًا متوافقًا. راجع [مرجع CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ومرجع SDK للإصدار المثبّت لديك قبل تغيير إعدادات الأجهزة.

---

## أهم النقاط

| المفهوم | ما تعلمته |
|---------|------------------|
| الفهرس وذاكرة التخزين المؤقت | النماذج المتاحة والنماذج التي تم تنزيلها قائمتان مختلفتان. |
| دورة الحياة | اكتشاف ← تنزيل ← تحميل ← استخدام ← إلغاء التحميل. |
| الأسماء المستعارة | تساعد الأسماء المختصرة في اختيار إصدار ملائم متاح للأجهزة. |
| الأصلي وREST | لا يتطلب الاستدلال داخل العملية خدمة ويب؛ أما العملاء المتوافقون مع OpenAI فيستخدمون نقطة النهاية المحلية الاختيارية. |
| الإصدارات | تختلف واجهات API بين أجيال SDK؛ استخدم أمثلة تتوافق مع الحزمة المثبّتة لديك. |

## الموارد

- [مرجع SDK الحالي](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [دليل ترحيل SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [تكامل Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [إكمالات الدردشة الأصلية](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## الخطوات التالية

تابع إلى [الجزء 3: استخدام SDK مع OpenAI](part3-sdk-and-apis.md) لربط عميل OpenAI بنموذج محلي.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->