![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# بخش ۷: نویسنده خلاق Zava - برنامهٔ کاربردی نهایی

> **هدف:** یک برنامهٔ چندعاملی را بررسی کنید که در آن چهار عامل تخصصی برای نگارش مقاله‌هایی دربارهٔ لوازم DIY فروشگاه Zava با استفاده از یک مدل محلی همکاری می‌کنند.

این **آزمایشگاه نهایی** کارگاه است. در آن همهٔ چیزهایی را که آموخته‌اید کنار هم به کار می‌گیرید: یکپارچه‌سازی SDK (بخش ۳)، بازیابی از داده‌های محلی (بخش ۴)، شخصیت‌پردازی عامل‌ها (بخش ۵)، و هماهنگ‌سازی چندعاملی (بخش ۶) — در قالب برنامه‌ای کامل که در **Python**, **JavaScript**, و **C#**.

---

## آنچه بررسی خواهید کرد

| مفهوم | محل آن در Zava Writer |
|---------|----------------------------|
| آماده‌سازی مدل | پیکربندی مشترک یک مدل محلی را انتخاب، دریافت و بارگذاری می‌کند |
| بازیابی به سبک RAG | عامل محصولات در کاتالوگ محلی جست‌وجو می‌کند |
| تخصصی‌سازی عامل‌ها | ۴ عامل با پیام‌های سیستمی متمایز |
| خروجی جریانی | نویسنده توکن‌ها را به‌صورت لحظه‌ای تولید می‌کند |
| تحویل‌های ساختاریافته | پژوهشگر → JSON، ویرایشگر → تصمیم JSON |
| حلقه‌های بازخورد | ویرایشگر می‌تواند حداکثر دو بار درخواست بازبینی کند |

---

## معماری

نویسندهٔ خلاق Zava از یک **خط لولهٔ ترتیبی با بازخورد هدایت‌شده توسط ارزیاب**. استفاده می‌کند. هر سه پیاده‌سازی زبانی از معماری یکسانی پیروی می‌کنند:

![معماری نویسندهٔ خلاق Zava](../../../translated_images/fa/part7-zava-architecture.6abd0d700b667bf6.webp)

### چهار عامل

| عامل | ورودی | خروجی | کارکرد |
|-------|-------|--------|---------|
| **پژوهشگر** | موضوع + بازخورد اختیاری | `{"web": [{url, name, description}, ...]}` | با کمک LLM اطلاعات زمینه‌ای گردآوری می‌کند |
| **جست‌وجوی محصولات** | رشتهٔ متنی زمینهٔ محصولات | فهرست محصولات منطبق | پرس‌وجوهای تولیدشده با LLM + جست‌وجوی کلیدواژه‌ای در کاتالوگ محلی |
| **نویسنده** | پژوهش + محصولات + تکلیف + بازخورد | متن مقالهٔ جریانی (که در `---`) | مقاله‌ای در سطح مجله را به‌صورت لحظه‌ای می‌نویسد |
| **ویرایشگر** | مقاله + بازخورد خودارزیابی نویسنده | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | کیفیت را بررسی و در صورت نیاز تلاش دوباره را آغاز می‌کند |

### جریان خط لوله

1. **پژوهشگر** موضوع را دریافت می‌کند و یادداشت‌های پژوهشی ساختاریافته تولید می‌کند (JSON)
2. **جست‌وجوی محصولات** با استفاده از عبارت‌های جست‌وجویی تولیدشده با LLM در کاتالوگ محلی محصولات جست‌وجو می‌کند
3. **نویسنده** پژوهش + محصولات + تکلیف را در مقاله‌ای جریانی ترکیب می‌کند و پس از یک `---` جداکننده
4. **ویرایشگر** مقاله را بررسی می‌کند و نتیجه‌ای به‌شکل JSON برمی‌گرداند:
   - `"accept"` → خط لوله کامل می‌شود
   - `"revise"` → بازخورد به پژوهشگر و نویسنده بازگردانده می‌شود (حداکثر ۲ تلاش مجدد)

> **مهم:** پژوهشگر با استفاده از مدل یادداشت تولید می‌کند؛ در وب جست‌وجو یا منابع را تأیید نمی‌کند. پیش از استفاده از مقاله، همهٔ واقعیت‌ها و ارجاع‌ها را بررسی کنید. نتیجهٔ ویرایشگر نیز توسط مدل تولید می‌شود و کیفیت را تضمین نمی‌کند.

اگر ویرایشگر JSON نامعتبر یا تصمیمی ناشناخته برگرداند، خط لوله به‌جای پذیرفته‌شده تلقی‌کردن مقاله، خطا گزارش می‌کند.

---

## پیش‌نیازها

- تکمیل [بخش ۶: گردش‌کارهای چندعاملی](part6-multi-agent-workflows.md)
- یک دستگاه پشتیبانی‌شده و فضای دیسک کافی برای `phi-3.5-mini` مدلی که نمونه‌ها در صورت نیاز دریافت می‌کنند
- Python 3.11–3.14 برای سرویس Python؛ Node.js 22 یا بالاتر برای JavaScript؛ یا SDK ‏.NET 10 برای C#

---

## تمرین‌ها

### تمرین ۱ - اجرای نویسندهٔ خلاق Zava

زبان خود را انتخاب کنید و برنامه را اجرا کنید:

<details>
<summary><strong>🐍 Python - سرویس وب FastAPI</strong></summary>

نسخهٔ Python به‌صورت یک **سرویس وب** با API مبتنی بر REST اجرا می‌شود. این نمونه‌ای آموزشی است، نه یک backend ایمن‌سازی‌شده برای محیط عملیاتی.

**راه‌اندازی (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**راه‌اندازی (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**اجرا:**
```bash
uvicorn main:app --reload
```

**آزمایش از یک ترمینال دیگر (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**آزمایش از یک ترمینال دیگر (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

نقطهٔ پایانی، `text/event-stream` را تعریف می‌کند اما به‌جای Server-Sent Events، JSON جداشده با سطر جدید می‌فرستد. PowerShell ممکن است پاسخ را بافر کند. هر بازبینی ویرایشگر و رکورد ارزیابی نهایی در یک سطر JSON جداگانه ظاهر می‌شود.

</details>

<details>
<summary><strong>📦 JavaScript - رابط خط فرمان Node.js</strong></summary>

نسخهٔ JavaScript به‌صورت یک **برنامهٔ CLI**, اجرا می‌شود و پیشرفت عامل‌ها و مقاله را مستقیماً در کنسول چاپ می‌کند.

**راه‌اندازی:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**اجرا:**
```bash
node main.mjs
```

خواهید دید:
1. وضعیت دریافت و بارگذاری مدل Foundry Local
2. اجرای پی‌درپی هر عامل همراه با پیام‌های وضعیت
3. مقاله به‌صورت لحظه‌ای در کنسول جریان می‌یابد
4. پذیرش/یا بازبینی توسط ویرایشگر

</details>

<details>
<summary><strong>💜 C# - برنامهٔ کنسولی .NET</strong></summary>

نسخهٔ C# به‌صورت یک برنامهٔ کنسولی **.NET** با همان خط لوله و خروجی جریانی اجرا می‌شود.

**راه‌اندازی:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**اجرا:**
```bash
dotnet run
```

الگوی خروجی مانند نسخهٔ JavaScript است: پیام‌های وضعیت عامل‌ها، مقالهٔ جریانی و نتیجهٔ ویرایشگر.

</details>

---

### تمرین ۲ - بررسی ساختار کد

پیاده‌سازی هر زبان از مؤلفه‌های منطقی یکسانی برخوردار است. ساختارها را مقایسه کنید:

**Python** (`src/api/`):
| فایل | کارکرد |
|------|---------|
| `foundry_config.py` | مدیر مشترک Foundry Local، مدل و کارخواه |
| `orchestrator.py` | هماهنگ‌سازی خط لوله با حلقهٔ بازخورد |
| `main.py` | نقاط پایانی FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | پژوهش مبتنی بر LLM با خروجی JSON |
| `agents/product/product.py` | پرس‌وجوهای تولیدشده با LLM + جست‌وجوی کلیدواژه‌ای |
| `agents/writer/writer.py` | تولید جریانی مقاله |
| `agents/editor/editor.py` | تصمیم پذیرش/یا بازبینی مبتنی بر JSON |

**JavaScript** (`src/javascript/`):
| فایل | کارکرد |
|------|---------|
| `foundryConfig.mjs` | پیکربندی مشترک Foundry Local و وضعیت دریافت |
| `main.mjs` | هماهنگ‌کننده + نقطهٔ ورود CLI |
| `researcher.mjs` | عامل پژوهش مبتنی بر LLM |
| `product.mjs` | تولید پرس‌وجو با LLM + جست‌وجوی کلیدواژه‌ای |
| `writer.mjs` | تولید جریانی مقاله (مولد ناهمگام) |
| `editor.mjs` | پذیرش مبتنی بر JSON/یا تصمیم بازبینی |
| `products.mjs` | داده‌های کاتالوگ محصولات |

**C#** (`src/csharp/`):
| فایل | کارکرد |
|------|---------|
| `Program.cs` | خط لولهٔ کامل: بارگذاری مدل، عامل‌ها، هماهنگ‌کننده و حلقهٔ بازخورد |
| `ZavaCreativeWriter.csproj` | پروژهٔ .NET 10 با بسته‌های Foundry Local و OpenAI |

> **یادداشت طراحی:** در Python هر عامل در فایل جداگانه‌ای قرار دارد/پوشه (مناسب برای تیم‌های بزرگ‌تر)؛ در JavaScript برای هر عامل یک ماژول وجود دارد (مناسب برای پروژه‌های متوسط)؛ در C# همه‌چیز در یک فایل و با توابع محلی نگه داشته می‌شود (مناسب برای نمونه‌های مستقل)است. در محیط عملیاتی، الگویی را انتخاب کنید که با رویه‌های تیم شما سازگار باشد.

---

### تمرین ۳ - دنبال‌کردن پیکربندی مشترک

همهٔ عامل‌های خط لوله از یک کارخواه مدل Foundry Local مشترک استفاده می‌کنند. نحوهٔ راه‌اندازی آن را در هر زبان بررسی کنید:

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

این بخش نشان می‌دهد که نام مستعار چگونه به یک مدل بارگذاری‌شده و یک کارخواه HTTP محلی تبدیل می‌شود. همهٔ عامل‌ها `client` و `model_id`را وارد می‌کنند؛ فایل کامل همچنین با شکست در راه‌اندازی برخورد می‌کند و هنگام خاموشی، کارخواه، سرویس، مدل و مدیر را می‌بندد.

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

این بخش سرویس را راه‌اندازی می‌کند و پیش از ساخت کارخواه، یک مدل آماده می‌کند. همهٔ عامل‌ها وارد می‌کنند `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - ابتدای Program.cs</strong></summary>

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

توابع عامل از `chatClient` مشترک در همان فایل استفاده می‌کنند. نمونهٔ کامل همچنین ارائه‌دهنده‌های اجرا را پیدا می‌کند؛ این‌ها مؤلفه‌های زمان اجرا هستند که می‌توانند شتاب‌دهی سخت‌افزاری را فعال کنند.

</details>

> **الگوی کلیدی:** یک مدل انتخاب کنید، در صورت نیاز آن را دریافت کنید و پیش از فرستادن درخواست‌ها بارگذاری‌اش کنید. نمونهٔ Python پس از بارگذاری، سرویس وب خود را آغاز می‌کند؛ نمونه‌های JavaScript و C# ابتدا سرویس خود را آغاز می‌کنند. هرکدام از نشانی URL سرویس که به‌صورت پویا اختصاص داده می‌شود استفاده می‌کنند.

---

### تمرین ۴ - درک حلقهٔ بازخورد

حلقهٔ بازخورد چیزی است که این خط لوله را «هوشمند» می‌کند؛ ویرایشگر می‌تواند کار را برای بازبینی بازگرداند. منطق را دنبال کنید:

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

**پرسش‌هایی برای بررسی:**
- چرا محدودیت تلاش مجدد روی ۲ تنظیم شده است؟ اگر آن را افزایش دهید چه اتفاقی می‌افتد؟
- چرا پژوهشگر `researchFeedback` دریافت می‌کند، اما نویسنده `editorFeedback`?
- اگر ویرایشگر همیشه بگوید «بازبینی کن»، چه اتفاقی می‌افتد؟

---

### تمرین ۵ - تغییر یک عامل

رفتار یکی از عامل‌ها را تغییر دهید و تأثیر آن را بر خط لوله مشاهده کنید:

| تغییر | چه چیزی را تغییر دهید |
|-------------|----------------|
| **ویرایشگر سخت‌گیرتر** | پیام سیستمی ویرایشگر را طوری تغییر دهید که همیشه دست‌کم یک بار درخواست بازبینی کند |
| **مقاله‌های بلندتر** | درخواست نویسنده را از «۸۰۰ تا ۱۰۰۰ کلمه» به «۱۵۰۰ تا ۲۰۰۰ کلمه» تغییر دهید |
| **محصولات متفاوت** | محصولاتی به کاتالوگ اضافه کنید یا محصولات موجود را تغییر دهید |
| **موضوع پژوهشی جدید** | پیش‌فرض را `researchContext` به موضوعی دیگر تغییر دهید |
| **پژوهشگرِ صرفاً JSON** | کاری کنید پژوهشگر به‌جای ۳ تا ۵ مورد، ۱۰ مورد برگرداند |

> **نکته:** از آنجا که هر سه زبان معماری یکسانی را پیاده‌سازی می‌کنند، می‌توانید تغییر یکسانی را در زبانی انجام دهید که با آن راحت‌تر هستید.

---

### تمرین ۶ - افزودن عامل پنجم

خط لوله را با یک عامل جدید گسترش دهید. چند پیشنهاد:

| عامل | محل در خط لوله | کارکرد |
|-------|-------------------|---------|
| **بررسی‌کنندهٔ واقعیت‌ها** | پس از نویسنده و پیش از ویرایشگر | ادعاها را با داده‌های پژوهشی تطبیق می‌دهد |
| **بهینه‌ساز SEO** | پس از پذیرش ویرایشگر | توضیحات متا، کلیدواژه‌ها و نامک اضافه می‌کند |
| **تصویرگر** | پس از پذیرش ویرایشگر | برای مقاله دستورهای تولید تصویر می‌سازد |
| **مترجم** | پس از پذیرش ویرایشگر | مقاله را به زبان دیگری ترجمه می‌کند |

**مراحل:**
1. پیام سیستمی عامل را بنویسید
2. تابع عامل را ایجاد کنید (و الگوی موجود در زبان خود را دنبال کنید)
3. آن را در نقطهٔ مناسب به هماهنگ‌کننده اضافه کنید
4. گزارش خروجی/را به‌روزرسانی کنید تا مشارکت عامل جدید را نشان دهد

---

## نحوهٔ همکاری Foundry Local و عامل‌ها

این برنامه با استفاده از فراخوانی‌های معمول چت و پیام‌های متمرکز، عامل‌های تخصصی می‌سازد. هماهنگ‌سازی در خود برنامه نوشته شده و چارچوب عامل‌ها آن را فراهم نمی‌کند:

| لایه | مؤلفه | نقش |
|-------|-----------|------|
| **زمان اجرا** | Foundry Local | مدل را به‌صورت محلی دریافت، مدیریت و ارائه می‌کند |
| **کارخواه** | OpenAI SDK | تکمیل‌های چت را به نقطهٔ پایانی محلی می‌فرستد |
| **عامل** | پیام سیستمی + فراخوانی چت | رفتار تخصصی از طریق دستورالعمل‌های متمرکز |
| **هماهنگ‌کننده** | هماهنگ‌کنندهٔ خط لوله | جریان داده، ترتیب اجرا و حلقه‌های بازخورد را مدیریت می‌کند |

نکتهٔ اصلی: می‌توان همان ایده‌های کلی هماهنگ‌سازی را با یک نقطهٔ پایانی محلی نیز به کار گرفت. قابلیت‌های مدل، کیفیت خروجی و APIهای پشتیبانی‌شده ممکن است با یک سرویس ابری تفاوت داشته باشند. برای رویکردی جداگانه مبتنی بر چارچوب، ببینید: [Foundry Local با Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## نکته‌های کلیدی

| مفهوم | آنچه آموختید |
|---------|-----------------|
| معماری برنامه | نحوهٔ ساختاربندی یک نمونهٔ چندعاملی با پیکربندی مشترک و عامل‌های جداگانه |
| آماده‌سازی مدل | نحوهٔ انتخاب، ذخیره‌سازی موقت، بارگذاری و اتصال به یک مدل |
| تخصصی‌سازی عامل‌ها | هر یک از ۴ عامل دستورالعمل‌های متمرکز و قالب خروجی مشخصی دارد |
| تولید جریانی | نویسنده توکن‌ها را در لحظه تولید می‌کند و رابط‌های کاربری پاسخ‌گو را ممکن می‌سازد |
| حلقه‌های بازخورد | تلاش دوباره به درخواست ویرایشگر می‌تواند بازبینی بخواهد، اما خروجی همچنان باید بررسی شود |
| الگوهای چندزبانه | معماری یکسان در Python، JavaScript و C کار می‌کند# |
| API محلی | Foundry Local برای استنتاج محلی، نقطهٔ پایانی سازگار با OpenAI فراهم می‌کند |

---

## گام بعدی

ادامه دهید به [بخش ۸: توسعهٔ مبتنی بر ارزیابی](part8-evaluation-led-development.md) تا چارچوبی نظام‌مند برای ارزیابی عامل‌هایتان بسازید؛ با استفاده از مجموعه‌داده‌های مرجع، بررسی‌های مبتنی بر قواعد و امتیازدهی به روش داوری LLM.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->