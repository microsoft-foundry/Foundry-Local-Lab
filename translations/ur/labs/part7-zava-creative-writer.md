![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# حصہ 7: زَوا تخلیقی مصنف - کیپ اسٹون ایپلیکیشن

> **مقصد:** ایک کثیر ایجنٹ ایپلیکیشن دریافت کریں جس میں چار خصوصی ایجنٹ مقامی ماڈل کا استعمال کرتے ہوئے زَوا ریٹیل DIY کے لیے مضامین کا مسودہ تیار کرنے میں تعاون کرتے ہیں۔

یہ **کیپ اسٹون لیب** ورکشاپ کا حصہ ہے۔ یہ آپ کی سیکھی ہوئی تمام باتوں کو یکجا کرتا ہے - SDK انضمام (حصہ 3)، مقامی ڈیٹا سے بازیافت (حصہ 4)، ایجنٹ کی شخصیات (حصہ 5)، اور کثیر ایجنٹ آرکیسٹریشن (حصہ 6) - ایک مکمل ایپلیکیشن میں جو دستیاب ہے **Python**, **JavaScript**, اور **C#**.

---

## آپ کیا دریافت کریں گے

| تصور | زَوا رائٹر میں مقام |
|---------|----------------------------|
| ماڈل کی تیاری | مشترکہ کنفیگریشن مقامی ماڈل منتخب کرتی، ڈاؤن لوڈ کرتی اور لوڈ کرتی ہے |
| RAG طرز کی بازیافت | پروڈکٹ ایجنٹ مقامی کیٹلاگ میں تلاش کرتا ہے |
| ایجنٹ کی تخصص | مختلف سسٹم پرامپٹس والے 4 ایجنٹ |
| اسٹریمنگ آؤٹ پٹ | رائٹر حقیقی وقت میں ٹوکن فراہم کرتا ہے |
| منظم حوالے | ریسرچر → JSON، ایڈیٹر → JSON فیصلہ |
| فیڈبیک لوپس | ایڈیٹر زیادہ سے زیادہ دو ترامیم کی درخواست کر سکتا ہے |

---

## آرکیٹیکچر

زَوا تخلیقی مصنف استعمال کرتا ہے **تجزیہ کار کے ذریعے چلنے والی فیڈبیک کے ساتھ ایک سلسلہ وار پائپ لائن**. تینوں زبانوں کے نفاذ میں ایک ہی آرکیٹیکچر کی پیروی کی گئی ہے:

![زَوا تخلیقی مصنف کا آرکیٹیکچر](../../../translated_images/ur/part7-zava-architecture.6abd0d700b667bf6.webp)

### چار ایجنٹ

| ایجنٹ | ان پٹ | آؤٹ پٹ | مقصد |
|-------|-------|--------|---------|
| **ریسرچر** | موضوع + اختیاری فیڈبیک | `{"web": [{url, name, description}, ...]}` | LLM کے ذریعے پس منظر کی تحقیق جمع کرتا ہے |
| **پروڈکٹ کی تلاش** | پروڈکٹ کا سیاقی متن | مماثل مصنوعات کی فہرست | LLM سے تیار کردہ سوالات + مقامی کیٹلاگ میں کلیدی لفظ کی تلاش |
| **رائٹر** | تحقیق + مصنوعات + اسائنمنٹ + فیڈبیک | اسٹریم کیا گیا مضمون کا متن (یہاں تقسیم کیا گیا `---`) | حقیقی وقت میں میگزین کے معیار کا مضمون تیار کرتا ہے |
| **ایڈیٹر** | مضمون + رائٹر کا خود احتسابی فیڈبیک | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | معیار کا جائزہ لیتا ہے، ضرورت پر دوبارہ کوشش شروع کرتا ہے |

### پائپ لائن کا بہاؤ

1. **ریسرچر** موضوع وصول کرتا ہے اور منظم تحقیقی نوٹس تیار کرتا ہے (JSON)
2. **پروڈکٹ کی تلاش** LLM سے تیار کردہ تلاش کی اصطلاحات استعمال کرکے مقامی پروڈکٹ کیٹلاگ سے استفسار کرتا ہے
3. **رائٹر** تحقیق + مصنوعات + اسائنمنٹ کو یکجا کرکے ایک اسٹریم ہونے والا مضمون تیار کرتا ہے، اور خود احتسابی فیڈبیک ایک `---` جداکار
4. **ایڈیٹر** مضمون کا جائزہ لیتا ہے اور JSON فیصلہ واپس کرتا ہے:
   - `"accept"` → پائپ لائن مکمل ہوتی ہے
   - `"revise"` → فیڈبیک واپس ریسرچر اور رائٹر کو بھیجا جاتا ہے (زیادہ سے زیادہ 2 دوبارہ کوششیں)

> **اہم:** ریسرچر ماڈل کے ذریعے نوٹس تیار کرتا ہے؛ یہ ویب پر تلاش یا ذرائع کی تصدیق نہیں کرتا۔ مضمون استعمال کرنے سے پہلے تمام حقائق اور حوالہ جات جانچیں۔ ایڈیٹر کا فیصلہ بھی ماڈل تیار کرتا ہے اور معیار کی ضمانت نہیں دیتا۔

اگر ایڈیٹر غلط JSON یا غیر شناخت شدہ فیصلہ واپس کرے، تو مضمون کو قبول شدہ سمجھنے کے بجائے پائپ لائن ایک خرابی کی اطلاع دیتی ہے۔

---

## پیشگی تقاضے

- مکمل کریں [حصہ 6: کثیر ایجنٹ ورک فلو](part6-multi-agent-workflows.md)
- ایک معاون آلہ اور اس کے لیے کافی ڈسک کی جگہ `phi-3.5-mini` ماڈل، جسے نمونے ضرورت پڑنے پر ڈاؤن لوڈ کرتے ہیں
- Python سروس کے لیے Python 3.11–3.14؛ JavaScript کے لیے Node.js 22 یا اس کے بعد کا ورژن؛ یا C کے لیے .NET 10 SDK#

---

## مشقیں

### مشق 1 - زَوا تخلیقی مصنف چلائیں

اپنی زبان منتخب کریں اور ایپلیکیشن چلائیں:

<details>
<summary><strong>🐍 Python - FastAPI ویب سروس</strong></summary>

Python ورژن ایک مقامی **ویب سروس** کے طور پر چلتا ہے، جس میں REST API ہے۔ یہ ورکشاپ کی مثال ہے، پروڈکشن کے لیے مضبوط بنایا گیا بیک اینڈ نہیں۔

**سیٹ اپ (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**سیٹ اپ (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**چلائیں:**
```bash
uvicorn main:app --reload
```

**کسی دوسرے ٹرمینل سے اس کی جانچ کریں (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**کسی دوسرے ٹرمینل سے اس کی جانچ کریں (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

اینڈ پوائنٹ اعلان کرتا ہے `text/event-stream` لیکن Server-Sent Events کے بجائے newline سے جدا JSON خارج کرتا ہے۔ PowerShell جواب کو بفر کر سکتا ہے۔ ایڈیٹر کی ترامیم اور آخری تشخیصی ریکارڈ ہر ایک اپنی JSON سطر پر ظاہر ہوتے ہیں۔

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript ورژن ایک **CLI ایپلیکیشن**, کے طور پر چلتا ہے اور ایجنٹ کی پیش رفت اور مضمون براہ راست کنسول پر دکھاتا ہے۔

**سیٹ اپ:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**چلائیں:**
```bash
node main.mjs
```

آپ کو یہ نظر آئے گا:
1. Foundry Local ماڈل ڈاؤن لوڈ اور لوڈ ہونے کی حالت
2. حیثیتی پیغامات کے ساتھ ہر ایجنٹ کی باری باری انجام دہی
3. مضمون حقیقی وقت میں کنسول پر اسٹریم ہوتا ہے
4. ایڈیٹر کا قبول/یا ترمیم کا فیصلہ

</details>

<details>
<summary><strong>💜 C# - .NET کنسول ایپ</strong></summary>

C# ورژن ایک **.NET کنسول ایپلیکیشن** کے طور پر چلتا ہے، جس میں وہی پائپ لائن اور اسٹریم ہونے والا آؤٹ پٹ ہے۔

**سیٹ اپ:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**چلائیں:**
```bash
dotnet run
```

JavaScript ورژن جیسا ہی آؤٹ پٹ پیٹرن - ایجنٹ کے حیثیتی پیغامات، اسٹریم ہونے والا مضمون، اور ایڈیٹر کا فیصلہ۔

</details>

---

### مشق 2 - کوڈ کی ساخت کا مطالعہ کریں

ہر زبان کے نفاذ میں وہی منطقی اجزا ہیں۔ ان کی ساخت کا موازنہ کریں:

**Python** (`src/api/`):
| فائل | مقصد |
|------|---------|
| `foundry_config.py` | مشترکہ Foundry Local مینیجر، ماڈل اور کلائنٹ |
| `orchestrator.py` | فیڈبیک لوپ کے ساتھ پائپ لائن کی ہم آہنگی |
| `main.py` | FastAPI اینڈ پوائنٹس (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON آؤٹ پٹ کے ساتھ LLM پر مبنی تحقیق |
| `agents/product/product.py` | LLM سے تیار کردہ سوالات + کلیدی لفظ کی تلاش |
| `agents/writer/writer.py` | اسٹریم ہونے والے مضمون کی تیاری |
| `agents/editor/editor.py` | JSON پر مبنی قبول/یا ترمیم کا فیصلہ |

**JavaScript** (`src/javascript/`):
| فائل | مقصد |
|------|---------|
| `foundryConfig.mjs` | مشترکہ Foundry Local کنفیگریشن اور ڈاؤن لوڈ کی حالت |
| `main.mjs` | آرکیسٹریٹر + CLI انٹری پوائنٹ |
| `researcher.mjs` | LLM پر مبنی تحقیقی ایجنٹ |
| `product.mjs` | LLM کے سوالات کی تیاری + کلیدی لفظ کی تلاش |
| `writer.mjs` | اسٹریم ہونے والے مضمون کی تیاری (async جنریٹر) |
| `editor.mjs` | JSON قبول/یا ترمیم کا فیصلہ |
| `products.mjs` | پروڈکٹ کیٹلاگ کا ڈیٹا |

**C#** (`src/csharp/`):
| فائل | مقصد |
|------|---------|
| `Program.cs` | مکمل پائپ لائن: ماڈل لوڈنگ، ایجنٹس، آرکیسٹریٹر، فیڈبیک لوپ |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI پیکیجز والا .NET 10 پروجیکٹ |

> **ڈیزائن نوٹ:** Python ہر ایجنٹ کو اپنی فائل میں الگ رکھتا ہے/ڈائریکٹری (بڑی ٹیموں کے لیے موزوں)۔ JavaScript ہر ایجنٹ کے لیے ایک ماڈیول استعمال کرتا ہے (درمیانے درجے کے پروجیکٹس کے لیے موزوں)۔ C# تمام چیزیں مقامی فنکشنز کے ساتھ ایک ہی فائل میں رکھتا ہے (خودکفیل مثالوں کے لیے موزوں)۔ پروڈکشن میں، وہ طریقہ منتخب کریں جو آپ کی ٹیم کے روایتی طریقوں سے مطابقت رکھتا ہو۔

---

### مشق 3 - مشترکہ کنفیگریشن کا سراغ لگائیں

پائپ لائن کا ہر ایجنٹ ایک ہی Foundry Local ماڈل کلائنٹ استعمال کرتا ہے۔ ہر زبان میں اس کے سیٹ اپ کا مطالعہ کریں:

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

یہ اقتباس دکھاتا ہے کہ عرف کیسے لوڈ کیے گئے ماڈل اور مقامی HTTP کلائنٹ میں تبدیل ہوتا ہے۔ تمام ایجنٹس درآمد کرتے ہیں `client` اور `model_id`؛ مکمل فائل میں ناکام سیٹ اپ کو سنبھالنا اور بندش کے وقت کلائنٹ، سروس، ماڈل اور مینیجر کو بند کرنا بھی شامل ہے۔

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

یہ اقتباس سروس شروع کرتا ہے اور کلائنٹ بنانے سے پہلے ماڈل تیار کرتا ہے۔ تمام ایجنٹس درآمد کرتے ہیں `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs کا ابتدائی حصہ</strong></summary>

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

ایجنٹ فنکشنز مشترکہ استعمال کرتے ہیں `chatClient` اسی فائل میں۔ مکمل نمونے میں عمل درآمد کے فراہم کنندگان بھی دریافت کیے جاتے ہیں، جو رن ٹائم کے اجزا ہیں اور ہارڈویئر ایکسیلیریشن فعال کر سکتے ہیں۔

</details>

> **اہم پیٹرن:** ماڈل منتخب کریں، ضرورت ہو تو اسے ڈاؤن لوڈ کریں، اور درخواستیں بھیجنے سے پہلے لوڈ کریں۔ Python نمونہ لوڈنگ کے بعد اپنی ویب سروس شروع کرتا ہے؛ JavaScript اور C# نمونے پہلے اپنی سروسز شروع کرتے ہیں۔ ہر ایک متحرک طور پر تفویض کردہ سروس URL استعمال کرتا ہے۔

---

### مشق 4 - فیڈبیک لوپ سمجھیں

فیڈبیک لوپ اس پائپ لائن کو "ذہین" بناتا ہے - ایڈیٹر کام کو ترمیم کے لیے واپس بھیج سکتا ہے۔ منطق کا سراغ لگائیں:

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

**غور کرنے کے سوالات:**
- دوبارہ کوششوں کی حد 2 کیوں مقرر ہے؟ اگر آپ اسے بڑھائیں تو کیا ہوگا؟
- ریسرچر کو کیوں ملتا ہے `researchFeedback` لیکن رائٹر کو ملتا ہے `editorFeedback`?
- اگر ایڈیٹر ہمیشہ "ترمیم کریں" کہے تو کیا ہوگا؟

---

### مشق 5 - ایک ایجنٹ میں ترمیم کریں

ایک ایجنٹ کا رویہ تبدیل کرکے دیکھیں کہ اس سے پائپ لائن پر کیا اثر پڑتا ہے:

| ترمیم | کیا تبدیل کریں |
|-------------|----------------|
| **زیادہ سخت ایڈیٹر** | ایڈیٹر کے سسٹم پرامپٹ کو اس طرح تبدیل کریں کہ وہ ہمیشہ کم از کم ایک ترمیم کی درخواست کرے |
| **طویل مضامین** | رائٹر کے پرامپٹ میں "800-1000 الفاظ" کو "1500-2000 الفاظ" سے تبدیل کریں |
| **مختلف مصنوعات** | پروڈکٹ کیٹلاگ میں مصنوعات شامل کریں یا ان میں ترمیم کریں |
| **نیا تحقیقی موضوع** | طے شدہ `researchContext` کو کسی دوسرے موضوع میں تبدیل کریں |
| **صرف JSON دینے والا ریسرچر** | ریسرچر سے کہیں کہ وہ 3-5 کے بجائے 10 آئٹمز واپس کرے |

> **مشورہ:** چونکہ تینوں زبانوں میں ایک ہی آرکیٹیکچر نافذ ہے، آپ اپنی سہولت کی زبان میں وہی ترمیم کر سکتے ہیں۔

---

### مشق 6 - پانچواں ایجنٹ شامل کریں

ایک نیا ایجنٹ شامل کرکے پائپ لائن کو وسعت دیں۔ چند تجاویز:

| ایجنٹ | پائپ لائن میں مقام | مقصد |
|-------|-------------------|---------|
| **حقائق کی جانچ کرنے والا** | رائٹر کے بعد، ایڈیٹر سے پہلے | تحقیقی ڈیٹا کے مقابل دعووں کی تصدیق کریں |
| **SEO بہتر بنانے والا** | ایڈیٹر کی منظوری کے بعد | میٹا تفصیل، کلیدی الفاظ اور سلگ شامل کریں |
| **مصوّر** | ایڈیٹر کی منظوری کے بعد | مضمون کے لیے تصویری پرامپٹس تیار کریں |
| **مترجم** | ایڈیٹر کی منظوری کے بعد | مضمون کو دوسری زبان میں ترجمہ کریں |

**اقدامات:**
1. ایجنٹ کا سسٹم پرامپٹ لکھیں
2. ایجنٹ فنکشن بنائیں (جو آپ کی زبان میں موجودہ پیٹرن سے مطابقت رکھتا ہو)
3. اسے آرکیسٹریٹر میں درست مقام پر شامل کریں
4. آؤٹ پٹ لاگنگ/کو اپ ڈیٹ کریں تاکہ نئے ایجنٹ کا کردار ظاہر ہو

---

## Foundry Local اور ایجنٹس مل کر کیسے کام کرتے ہیں

یہ ایپلیکیشن خصوصی ایجنٹس بنانے کے لیے عام چیٹ کالز اور مرکوز پرامپٹس استعمال کرتی ہے۔ آرکیسٹریشن ایپلیکیشن میں لکھی گئی ہے، کسی ایجنٹ فریم ورک کے ذریعے فراہم نہیں کی گئی:

| تہہ | جزو | کردار |
|-------|-----------|------|
| **رن ٹائم** | Foundry Local | ماڈل کو مقامی طور پر ڈاؤن لوڈ، منظم اور فراہم کرتا ہے |
| **کلائنٹ** | OpenAI SDK | مقامی اینڈ پوائنٹ کو چیٹ مکمل کرنے کی درخواستیں بھیجتا ہے |
| **ایجنٹ** | سسٹم پرامپٹ + چیٹ کال | مرکوز ہدایات کے ذریعے خصوصی رویہ |
| **آرکیسٹریٹر** | پائپ لائن کو مربوط کرنے والا | ڈیٹا کے بہاؤ، ترتیب اور فیڈبیک لوپس کا انتظام کرتا ہے |

اہم نکتہ: آرکیسٹریشن کے یہی عمومی تصورات مقامی اینڈ پوائنٹ کے ساتھ استعمال کیے جا سکتے ہیں۔ ماڈل کی صلاحیتیں، آؤٹ پٹ کا معیار اور معاون API کلاؤڈ سروس سے مختلف ہو سکتے ہیں۔ فریم ورک پر مبنی ایک الگ طریقے کے لیے دیکھیں [Microsoft Agent Framework کے ساتھ Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## اہم نکات

| تصور | آپ نے کیا سیکھا |
|---------|-----------------|
| ایپلیکیشن آرکیٹیکچر | مشترکہ کنفیگریشن اور الگ ایجنٹس کے ساتھ کثیر ایجنٹ مثال کی ساخت کیسے بنائیں |
| ماڈل کی تیاری | ماڈل منتخب، کیش، لوڈ اور اس سے منسلک ہونے کا طریقہ |
| ایجنٹ کی تخصص | 4 میں سے ہر ایجنٹ کے پاس مرکوز ہدایات اور مخصوص آؤٹ پٹ فارمیٹ ہے |
| اسٹریمنگ کی تیاری | رائٹر حقیقی وقت میں ٹوکن فراہم کرتا ہے، جس سے جواب دہ UI ممکن ہوتے ہیں |
| فیڈبیک لوپس | ایڈیٹر کی ہدایت پر دوبارہ کوشش ترمیم کی درخواست کر سکتی ہے، لیکن آؤٹ پٹ کا جائزہ پھر بھی ضروری ہے |
| کثیر لسانی پیٹرنز | ایک ہی آرکیٹیکچر Python، JavaScript اور C میں کام کرتا ہے# |
| مقامی API | Foundry Local مقامی انفرنس کے لیے OpenAI سے مطابقت رکھنے والا اینڈ پوائنٹ فراہم کرتا ہے |

---

## اگلا مرحلہ

آگے جاری رکھیں [حصہ 8: تشخیص پر مبنی ترقی](part8-evaluation-led-development.md) اپنے ایجنٹس کے لیے ایک منظم تشخیصی فریم ورک بنانے کے لیے، جس میں گولڈن ڈیٹاسیٹس، اصول پر مبنی جانچ، اور LLM بطور منصف اسکورنگ استعمال ہوتی ہے۔

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->