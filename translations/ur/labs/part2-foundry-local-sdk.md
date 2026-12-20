![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# حصہ 2: Foundry Local SDK کا تفصیلی جائزہ

> **مقصد:** Foundry Local SDK کے ذریعے مقامی ماڈلز دریافت کریں اور ان کا نظم کریں، اور سمجھیں کہ مقامی ویب سروس کب استعمال کرنی چاہیے۔

## جائزہ

حصہ 1 میں آپ نے ماڈلز کا جائزہ لینے کے لیے Foundry Local کمانڈ لائن انٹرفیس استعمال کیا تھا (CLI) ماڈلز کا جائزہ لینے کے لیے۔ اب آپ سافٹ ویئر ڈیولپمنٹ کٹ استعمال کرتے ہوئے کسی ایپلیکیشن سے یہی کام کر سکتے ہیں (SDK)۔ SDK کو اپنی ایپلیکیشن کا وہ حصہ سمجھیں جو ماڈل تیار کرتا ہے؛ اس کے بعد آپ کا چیٹ کوڈ سوالات کے جوابات دینے کے لیے اسے استعمال کر سکتا ہے۔

آپ Python، JavaScript یا C#میں ماڈل کے لائف سائیکل کا جائزہ لیں گے۔ ایک زبان منتخب کریں اور اپنی رفتار سے مشقیں کریں۔ [موجودہ SDK حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) مکمل API کے لیے مستند حوالہ ہے۔

## سیکھنے کے مقاصد

اس لیب کے اختتام تک آپ یہ کام کر سکیں گے:

- CLI اور SDK کے فرق کی وضاحت کریں۔
- ایک مینیجر شروع کریں اور اس کے کیٹلاگ میں ماڈلز تلاش کریں۔
- ماڈل ڈاؤن لوڈ کرنے، لوڈ کرنے اور اَن لوڈ کرنے کے فرق کی وضاحت کریں۔
- عرفات، ہارڈویئر کی مختلف اقسام اور ایگزیکیوشن پرووائیڈرز کی وضاحت کریں۔
- نیٹو انفرنس اور اختیاری مقامی ویب سروس میں سے انتخاب کریں۔

---

## پیشگی تقاضے

مکمل کریں [حصہ 1](part1-getting-started.md)۔ ورکشاپ کی مثالوں کے لیے Python 3.11–3.14، Node.js 22 یا بعد کا ورژن، یا .NET 10 SDK استعمال کریں۔ Python کی یہ حد بعد کی مشقوں میں استعمال ہونے والی Agent Framework انحصار کو بھی ملحوظ رکھتی ہے۔

کیٹلاگ کا جائزہ لینے کے لیے CLI مفید ہے، لیکن موجودہ SDK کے لیے ایپلیکیشن کے آخری صارف کے آلے پر CLI کی ضرورت نہیں۔ ابتدائی پیکیج، ماڈل اور ممکنہ طور پر ایگزیکیوشن پرووائیڈر ڈاؤن لوڈ کرنے کے لیے انٹرنیٹ درکار ہے۔

> **نوٹ:** ورکشاپ کا C# پروجیکٹ .NET 10 کو ہدف بناتا ہے، جو طویل مدتی معاونت والا ریلیز ہے۔ .NET 9 کی معاونت 10 نومبر 2026 کو ختم ہو گئی؛ دیکھیے [.NET لائف سائیکل](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## تصور: SDK اور CLI

دونوں ٹولز مقامی ماڈلز کا نظم کرتے ہیں، لیکن مختلف ضروریات پوری کرتے ہیں۔ CLI کو تعامل کے لیے استعمال کریں؛ جب آپ کے پروگرام کو خود ماڈلز کا نظم کرنا ہو تو SDK استعمال کریں۔

| کام | CLI | SDK |
|------|-----|-----|
| ماڈلز دریافت کریں | `foundry model list` | مینیجر کا کیٹلاگ دیکھیں |
| ماڈل ڈاؤن لوڈ کریں | `foundry model download <alias>` | ماڈل آبجیکٹ کے ذریعے ڈاؤن لوڈ کریں |
| سرور کا معائنہ کریں | `foundry server status` | اختیاری ویب سروس شروع کریں اور اس کے URLs پڑھیں |
| انفرنس چلائیں | CLI کمانڈز | نیٹو اِن پروسیس انفرنس یا OpenAI سے مطابقت رکھنے والا مقامی اینڈپوائنٹ |

تدبیری سطح **کنٹرول پلین** ماڈل تیار کرتا ہے: اسے دریافت، ڈاؤن لوڈ، لوڈ اور اَن لوڈ کرتا ہے۔ **ڈیٹا پلین** انفرنس سنبھالتا ہے: پرامپٹ بھیجنا اور تیار کردہ جواب وصول کرنا۔ نیٹو انفرنس کے لیے HTTP سرور درکار نہیں؛ بیرونی انفرنس SDK اختیاری مقامی ویب سروس استعمال کرتا ہے۔

---

## لیب کی مشقیں

### مشق 1: SDK انسٹال کریں

مختلف SDK نسلوں کے کوڈ کو یکجا کرنے کے بجائے ورکشاپ پروجیکٹ کی انحصارات والی فائل استعمال کریں۔ اپنے چیک آؤٹ میں فائلیں دیکھ کر معلوم کریں کہ اصل میں کون سے ورژن انسٹال ہیں۔

<details>
<summary><h3>🐍 Python</h3></summary>

ریپوزٹری کی جڑ سے ورچوئل ماحول بنائیں اور اسے فعال کریں:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS یا Linux پر یہ استعمال کریں:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

موجودہ پیکیج `foundry-local-sdk`کے طور پر امپورٹ ہوتا ہے `foundry_local_sdk`۔ پرانا `foundry_local` امپورٹ اور کنسٹرکٹر کے ذریعے بوٹسٹریپ، پرانے SDK سے تعلق رکھتے ہیں؛ دیکھیے [منتقلی کی گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

ورکشاپ کا `package.json` متعین کرتا ہے `foundry-local-sdk` 2.5.0۔ v2 JavaScript کا سورس یہاں ہے [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)؛ پرانی `sdk/js` ڈائریکٹری پرانی امپلیمینٹیشن کی وضاحت کرتی ہے۔ مختلف بڑے پیکیج ورژنز کی مثالیں آپس میں نہ ملائیں۔

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

نئے پروجیکٹ کے لیے [موجودہ SDK حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) استعمال کرتا ہے `Microsoft.AI.Foundry.Local`۔ اس کی پلیٹ فارم کے لحاظ سے مخصوص پروجیکٹ ترتیبات، رن ٹائم شناخت کنندہ اور اختیاری Linux GPU انحصارات اہم ہیں: اس حوالے اور [سرکاری ویب سرور پروجیکٹ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)کی پیروی کریں، نہ کہ پرانی WinML پیکیج رینج نقل کریں۔ [NuGet پیکیج کا صفحہ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) شائع شدہ ورژنز کی فہرست دیتا ہے۔

> **نوٹ:** سرکاری مثال کی پروجیکٹ ترتیب خود .NET 9 کو ہدف بنا سکتی ہے۔ اسے نئے پروجیکٹ کے طور پر استعمال کرنے سے پہلے اس کا ہدف دیکھیں اور کسی معاونت یافتہ فریم ورک کے مطابق ڈھالیں؛ اپنے پلیٹ فارم پر نتیجے کی تصدیق کریں۔

</details>

### مشق 2: کیٹلاگ کا جائزہ لیں

ایک **کیٹلاگ** SDK کے لیے دستیاب ماڈلز کی فہرست دیتا ہے؛ اس کا مطلب یہ نہیں کہ ہر ماڈل ڈاؤن لوڈ ہو چکا ہے۔ اپنی زبان کے لیے مختصر کوئیک اسٹارٹ یہاں سے شروع کریں [موجودہ SDK حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)۔ یہ مینیجر بناتا اور ماڈلز کی فہرست دکھاتا ہے، مگر کسی ماڈل کو لوڈ نہیں کرتا۔

| زبان | ابتدائی کاری اور کیٹلاگ |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`، پھر `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`، پھر `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`، پھر `FoundryLocalManager.Instance.GetCatalogAsync()` اور `ListModelsAsync()` |

Python میں سنگلٹن تک رسائی موجودہ Python API کا حصہ ہے۔ JavaScript 2.5.0 میں، واپس کیے گئے مینیجر کو استعمال کریں `create()` اور کام مکمل ہونے پر اسے ڈسپوز کریں۔

<details>
<summary><h3>🐍 Python</h3></summary>

اس مثال کو یہاں محفوظ کریں `inspect_catalog.py` میں `python`، پھر اسے اس ڈائریکٹری سے چلائیں `python inspect_catalog.py` :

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

**متوقع نتیجہ:** تعداد اور زیادہ سے زیادہ دس عرفات دکھائی دیں گے۔ اس فہرست سے کوئی ماڈل ڈاؤن لوڈ نہیں ہوتا۔ فہرست سازی ناکام ہونے پر بھی مینیجر بند ہو جاتا ہے۔

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

ورکشاپ کے انحصارات انسٹال کرنے کے بعد JavaScript 2.5.0 کی یہ مکمل مثال آزمائیں۔ اسے یہاں محفوظ کریں `inspect-catalog.mjs` میں `javascript`، پھر چلائیں `node inspect-catalog.mjs`:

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

**متوقع نتیجہ:** آپ کو عرفات کی تعداد، منتخب کردہ ID، اور اس عرف کے مختلف ماڈلز کی IDs اور دستیاب میٹاڈیٹا نظر آئے گا۔ تعداد اور خانے آلے اور کیٹلاگ کے لحاظ سے مختلف ہوتے ہیں۔ اگر یہ عرف موجود نہ ہو تو یہاں سے کوئی دوسرا منتخب کریں `foundry model list`۔ کیٹلاگ کا معائنہ کرنے سے ماڈل ڈاؤن لوڈ نہیں ہوتا۔ یہ مثال [ورژن کے مطابق JavaScript ماڈل API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) اور [میٹاڈیٹا کی اقسام](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

میں [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)، درج ذیل کو فوراً بعد شامل کریں `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

چلائیں `dotnet run chat` سے `csharp`. **متوقع نتیجہ:** نمونہ منتخب کردہ ماڈل ڈاؤن لوڈ اور لوڈ کرنے سے پہلے تعداد اور زیادہ سے زیادہ دس عرفات دکھاتا ہے۔ یہ ٹکڑا موجودہ طریقے میں اضافہ ہے، الگ سے چلنے والا پروگرام نہیں۔

</details>

مختلف ٹریکس کے میٹاڈیٹا کا معائنہ کرنے کے لیے، استعمال کریں `foundry model info phi-3.5-mini` اور `foundry model list --variants` پرانے کے فیلڈز پر انحصار کیے بغیر `FoundryModelInfo` API۔

### مشق 3: ڈاؤن لوڈ، لوڈ اور اَن لوڈ کریں

اب ماڈل کا سفر دیکھیں۔ **کیش** ڈسک پر موجود ذخیرہ ہے؛ لوڈ کرنے سے منتخب ماڈل انفرنس کے لیے رن ٹائم میں منتقل ہوتا ہے۔ اَن لوڈ کرنے سے ماڈل میموری سے خارج ہوتا ہے، مگر کیش میں موجود ڈاؤن لوڈ حذف نہیں ہوتا۔

1. یہاں سے ایک عرف منتخب کریں `foundry model list` یا SDK کیٹلاگ سے۔ ایک **عرف** مختصر نام ہوتا ہے، مثلاً `phi-4-mini`, `phi-3.5-mini`، یا `qwen2.5-0.5b`.
2. ماڈل آبجیکٹ اس ذریعے سے حاصل کریں `manager.catalog.get_model(alias)` Python میں، `await manager.catalog.getModel(alias)` JavaScript میں، یا `await catalog.GetModelAsync(alias)` C میں#.
3. تصدیق کریں کہ تلاش کامیاب ہوئی۔ اگر ضرورت ہو تو ڈاؤن لوڈ کریں، پھر لوڈ کریں۔ استعمال کے بعد اسے اَن لوڈ کریں اور وسائل صاف کریں۔

چیٹ کی مکمل مثال کے لیے، ورکشاپ کا متعلقہ نمونہ پڑھیں: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)، یا [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)۔ حصہ 3 میں اسے چلانے کا طریقہ بتایا گیا ہے۔ Python اور JavaScript کے نمونے صفائی کے لیے استعمال کرتے ہیں `finally` ؛ C# کا نمونہ معمول کے راستے پر اَن لوڈ کرتا ہے، اس لیے اسے ڈھالتے وقت غلطیوں سے محفوظ صفائی شامل کریں۔

| مرحلہ | Python | JavaScript | C# |
|------|--------|------------|----|
| ڈاؤن لوڈ | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| لوڈ | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| اَن لوڈ | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

یہ مرحلہ 2 میں حاصل کردہ ماڈل پر کیے جانے والے انفرادی آپریشنز ہیں، الگ سے چلنے والے پروگرام نہیں۔ اَن لوڈ کرنے کے بعد ڈاؤن لوڈ شدہ نقل کیش میں رہتی ہے، اس لیے اگلی بار اسے دوبارہ استعمال کیا جا سکتا ہے۔

پہلے CLI سے مکمل لائف سائیکل آزمائیں؛ اگر عرف دستیاب نہ ہو تو اسے تبدیل کریں:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**متوقع نتیجہ:** ماڈل اَن لوڈ ہونے کے بعد بھی کیش شدہ ماڈلز کی فہرست میں رہتا ہے۔ پہلی بار ڈاؤن لوڈ میں وقت لگ سکتا ہے۔ یہ کمانڈز CLI کے ڈیمون کا نظم کرتی ہیں؛ SDK ایپلیکیشنز اپنے اِن پروسیس رن ٹائم کا نظم کرتی ہیں اور ان کی ترتیب یا کیش کے مقامات مختلف ہو سکتے ہیں۔ یہ فرض نہ کریں کہ ڈیمون میں لوڈ ماڈلز کی فہرست، SDK ایپلیکیشن میں لوڈ ماڈلز کی فہرست جیسی ہے۔ دیکھیے [CLI حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

SDK میں یہی لائف سائیکل دیکھنے کے لیے، نیچے مشق 5 میں دی گئی مکمل JavaScript مثال استعمال کریں۔ یہ آپریشن سے پہلے اور بعد میں اپنے مینیجر کے ذریعے کیش شدہ اور لوڈ کیے گئے ماڈلز کی جانچ کرتی ہے۔

> **ترکیب:** پہلی بار ڈاؤن لوڈ میں کئی منٹ اور ڈسک کی کافی جگہ لگ سکتی ہے۔ دستیابی، ماڈل کا سائز اور موافق ہارڈویئر تبدیل ہو سکتے ہیں، اس لیے کسی مقررہ فہرست پر انحصار کرنے کے بجائے تازہ کیٹلاگ دیکھیں۔ [اصل پروجیکٹ](https://github.com/microsoft/Foundry-Local) میں GPT-OSS، Qwen، DeepSeek، Mistral اور Phi جیسے ماڈل خاندانوں کی وضاحت ہے؛ ہر ماڈل یا اس کی ہر قسم ہر آلے پر دستیاب نہیں۔

### مشق 4: مختلف اقسام اور ہارڈویئر سمجھیں

ایک **ویریئنٹ** کسی مخصوص رن ٹائم یا آلے کے لیے تیار کردہ ماڈل ہوتا ہے۔ **ایگزیکیوشن پرووائیڈر** (EP) انفرنس کو CPU، GPU یا NPU جیسے ہارڈویئر سے جوڑتا ہے۔ ایک عرف SDK کو دستیاب مناسب ویریئنٹ منتخب کرنے دیتا ہے؛ یہ ہر ترتیب میں کسی خاص آلے یا بہترین کارکردگی کی ضمانت نہیں دیتا۔

چلائیں `foundry model list --variants` اور `foundry model info <alias>` دستیاب انتخاب دیکھنے کے لیے۔ SDK سے متعلق میٹاڈیٹا اور انتخاب کے طریقوں کے لیے، انسٹال شدہ ورژن کا حوالہ دیکھیں۔

ڈاؤن لوڈ کرنے سے پہلے میٹاڈیٹا ماڈل کے کام، سائز، لائسنس اور دستیاب ویریئنٹس کا موازنہ کرنے میں مدد دے سکتا ہے۔ تازہ کیٹلاگ میں ان تفصیلات کی جانچ کریں؛ چیٹ کے لیے موزوں ماڈل ضروری نہیں کہ تقریر کی نقل یا ٹول کالنگ کے لیے بھی موزوں ہو۔

موجودہ [انفرنس انٹیگریشن گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) اپنی مثالوں میں ایگزیکیوشن پرووائیڈر کی رجسٹریشن شامل کرتی ہے۔ ہارڈویئر کی معاونت اور سیٹ اپ پلیٹ فارم اور پیکیج ورژن کے لحاظ سے مختلف ہوتے ہیں۔ الگ WinML پیکیج یا کسی مخصوص NPU پرووائیڈر کی موجودگی فرض نہ کریں: سرکاری پروجیکٹ کی ترتیب اور اپنے آلے پر دستیاب پرووائیڈرز دیکھیں۔

### مشق 5: نیٹو انفرنس یا مقامی HTTP؟

نیٹو انفرنس ایپلیکیشن کے عمل میں چلتی ہے۔ جب صرف اسی ایپلیکیشن کو ماڈل درکار ہو تو یہ ایک مفید نقطۂ آغاز ہے۔ [نیٹو چیٹ گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ہر زبان کے لیے موجودہ مکمل مثالیں فراہم کرتی ہے۔

مقامی ویب سروس OpenAI سے مطابقت رکھنے والا REST اینڈپوائنٹ فراہم کرتی ہے۔ جب OpenAI SDK یا کسی دوسرے HTTP کلائنٹ کو ماڈل سے رابطہ کرنا ہو تو اسے استعمال کریں۔ تفویض کردہ URL پڑھنے سے پہلے سروس شروع کریں، پھر حصہ 3 میں دکھائے گئے OpenAI کلائنٹ کے لیے `/v1` شامل کریں۔ متحرک طور پر تفویض کردہ پورٹ اس مفروضے سے بچاتا ہے کہ کوئی مقررہ پورٹ خالی ہوگا۔

> **نوٹ:** JavaScript SDK 2.5.0 نیٹو مثال کے لیے `ChatSession` استعمال کرتا ہے۔ اس کا پرانا براہ راست `ChatClient` متروک ہے اور اس کا جوابی فارمیٹ مختلف ہے۔ دیکھیے [نیٹو چیٹ گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

نیٹو اسٹریمنگ اور SDK لائف سائیکل کا معائنہ ایک ساتھ آزمائیں۔ JavaScript 2.5.0 کی یہ مکمل مثال یہاں محفوظ کریں `native-lifecycle.mjs` میں `javascript` اور چلائیں `node native-lifecycle.mjs`:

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

**متوقع نتیجہ:** متن ٹکڑوں کی صورت میں موصول ہوتا ہے۔ اَن لوڈ کرنے کے بعد یہ ماڈل اس مینیجر کے لوڈ ماڈلز میں نظر نہیں آتا، لیکن کیش میں موجود رہتا ہے۔ فہرستوں میں دوسرے ماڈلز بھی آ سکتے ہیں۔ یہ مثال ویب سروس شروع نہیں کرتی۔ اگر آپ کے آلے کو ایگزیکیوشن پرووائیڈر کے اضافی سیٹ اپ کی ضرورت ہو تو دیکھیے [سرکاری انٹیگریشن گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **مسائل کا حل:** مقامی طور پر جنریشن کے لیے ماڈل کے کانٹیکسٹ کیش کو کافی زیادہ میموری درکار ہو سکتی ہے۔ اگر میموری مختص نہ ہو سکے، تو میموری زیادہ استعمال کرنے والی دوسری ایپس بند کریں یا کوئی چھوٹا ماڈل آزمائیں، مثلاً `qwen2.5-0.5b`، عرف بدل کر۔ نتائج اور میموری کی ضروریات ماڈل اور ڈیوائس کے لحاظ سے مختلف ہوتی ہیں۔

Python اور C# کے سیکھنے والے مکمل مثالوں پر عمل کر سکتے ہیں [مقامی چیٹ گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)میں، پھر نتائج کا اپنے حصہ 3 کے HTTP نمونے سے موازنہ کر سکتے ہیں۔

### مشق 6: ماڈل کے ورژنز اور کیٹلاگ کی تازہ کاریوں کی جانچ کریں

دستیاب ماڈلز کا کیٹلاگ وقت کے ساتھ بدلتا رہتا ہے۔ JavaScript 2.5.0 کے کیٹلاگ کی مشق میں، `model` حاصل کرنے کے بعد منتخب کردہ قسم کا کیٹلاگ کے تازہ ترین مماثل ورژن سے موازنہ کرنے کے لیے درج ذیل شامل کریں:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**متوقع نتیجہ:** آئی ڈیز ایک جیسی یا مختلف ہو سکتی ہیں۔ اس سے SDK کے کیٹلاگ میٹاڈیٹا کی جانچ ہوتی ہے؛ یہ ماڈل کو زبردستی تازہ کرنے، ڈاؤن لوڈ کرنے، لوڈ کرنے یا اپ گریڈ کرنے کا عمل نہیں ہے۔ کوئی مختلف ورژن منتخب کرنے سے پہلے اس کی قسم، سائز، لائسنس اور ہارڈویئر سے مطابقت دیکھیں۔ اس طریقے کی دستاویز [ورژن شدہ کیٹلاگ ماخذ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

پرانے Python `refresh_catalog()`, `is_model_upgradeable()`اور `upgrade_model()` مثالیں ایک پرانے API سے تعلق رکھتی ہیں۔ واضح طور پر تازہ کاری یا اپ گریڈ کرنے کی کوشش سے پہلے انسٹال شدہ ورژن کا [موجودہ حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) اور منتقلی کی گائیڈ دیکھیں؛ تصدیق شدہ API کے بغیر یہ مشق کسی مساوی عوامی عمل کا دعویٰ نہیں کرتی۔

### مشق 7: استدلالی ماڈل کا موازنہ کریں

اپنی ڈیوائس پر دستیاب چیٹ ماڈل کا دوسرا عرف آزمائیں۔ اگر کیٹلاگ میں آپ کے ہارڈویئر کے لیے `phi-4-mini-reasoning` موجود ہو، تو اسی ریاضی کے سوال کے ذریعے اس کا کسی دوسرے دستیاب چیٹ ماڈل سے موازنہ کریں۔ مائیکروسافٹ کا [ماڈل کارڈ](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ریاضیاتی استدلال پر اس کی توجہ بیان کرتا ہے۔

مثال کے طور پر، `foundry model list`میں عرف دیکھنے کے بعد، درج ذیل کو الگ سے چلائیں:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**متوقع نتیجہ:** جوابات کا 391 سے موازنہ کریں اور جواب دینے کے وقت اور آؤٹ پٹ کی طوالت کا مشاہدہ کریں۔ ماڈلز مختلف یا غلط جوابات دے سکتے ہیں۔ استدلالی ماڈل میں اس ماڈل کے مخصوص مارکر شامل ہو سکتے ہیں؛ یہ نہ سمجھیں کہ تمام ماڈلز استدلال ظاہر کرتے ہیں یا ایک جیسے ٹیگز استعمال کرتے ہیں۔ اگر استدلالی عرف دستیاب نہ ہو، تو اس کے بجائے دو دستیاب چیٹ ماڈلز کا موازنہ کریں۔

اگر کوئی ماڈل نہ ملے یا لوڈ نہ ہو، تو کیٹلاگ دوبارہ دیکھیں اور ہارڈویئر سے مطابقت رکھنے والی قسم آزمائیں۔ ہارڈویئر کی ترتیبات بدلنے سے پہلے [CLI حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) اور اپنے انسٹال شدہ ورژن کے SDK حوالہ کو دیکھیں۔

---

## اہم نکات

| تصور | آپ نے کیا سیکھا |
|---------|------------------|
| کیٹلاگ اور کیش | دستیاب ماڈلز اور ڈاؤن لوڈ کیے گئے ماڈلز کی فہرستیں الگ ہوتی ہیں۔ |
| لائف سائیکل | دریافت کریں → ڈاؤن لوڈ کریں → لوڈ کریں → استعمال کریں → اَن لوڈ کریں۔ |
| عرف | مختصر نام، ہارڈویئر کے لیے موزوں دستیاب قسم منتخب کرنے میں مدد دیتے ہیں۔ |
| مقامی اور REST | عمل کے اندر انفرنس کے لیے ویب سروس درکار نہیں؛ OpenAI سے مطابقت رکھنے والے کلائنٹس اختیاری مقامی اینڈپوائنٹ استعمال کرتے ہیں۔ |
| ورژنز | SDK کی مختلف نسلوں میں مختلف APIs ہوتے ہیں؛ اپنے انسٹال کردہ پیکیج کے مطابق مثالیں استعمال کریں۔ |

## وسائل

- [موجودہ SDK حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK منتقلی کی گائیڈ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [انفرنس SDK انضمام](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [مقامی چیٹ تکمیلات](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## اگلے اقدامات

جاری رکھیں: [حصہ 3: OpenAI کے ساتھ SDK استعمال کرنا](part3-sdk-and-apis.md) مقامی ماڈل سے OpenAI کلائنٹ منسلک کرنے کے لیے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->