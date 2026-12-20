![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# بخش ۲: بررسی عمیق SDK مربوط به Foundry Local

> **هدف:** استفاده از SDK مربوط به Foundry Local برای یافتن و مدیریت مدل‌های محلی و درک زمان استفاده از یک سرویس وب محلی.

## مرور کلی

در بخش ۱ از رابط خط فرمان Foundry Local (CLI) برای کاوش مدل‌ها استفاده کردید. اکنون می‌توانید همین کار را از داخل یک برنامه و با استفاده از کیت توسعه نرم‌افزار (SDK)انجام دهید. SDK را بخشی از برنامه‌تان در نظر بگیرید که مدل را آماده می‌کند؛ سپس کد گفت‌وگوی شما می‌تواند از آن برای پاسخ‌گویی به پرسش‌ها استفاده کند.

چرخهٔ عمر مدل را در Python، JavaScript یا C#. یکی از زبان‌ها را انتخاب کنید و تمرین‌ها را با سرعت دلخواه خود انجام دهید. مرجع [مرجع فعلی SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) مرجع معتبر برای API کامل است.

## اهداف یادگیری

در پایان این آزمایشگاه می‌توانید:

- تفاوت CLI و SDK را توضیح دهید.
- یک مدیر را راه‌اندازی کنید و مدل‌ها را در فهرست آن پیدا کنید.
- تفاوت دانلود، بارگذاری و تخلیهٔ یک مدل را شرح دهید.
- نام‌های مستعار، گونه‌های سخت‌افزاری و ارائه‌دهندگان اجرا را توضیح دهید.
- بین استنتاج بومی و سرویس وب محلی اختیاری انتخاب کنید.

---

## پیش‌نیازها

بخش [۱](part1-getting-started.md)را کامل کنید. برای نمونه‌های کارگاه، از Python 3.11–3.14، ‏Node.js 22 یا بالاتر، یا ‎.NET 10 SDK استفاده کنید. بازهٔ نسخه‌های Python همچنین وابستگی Agent Framework را که در تمرین‌های بعدی استفاده می‌شود در نظر می‌گیرد.

CLI برای کاوش فهرست مدل‌ها مفید است، اما SDK فعلی نیازی به نصب CLI روی دستگاه کاربر نهایی برنامه ندارد. برای دانلود اولیهٔ بسته، مدل و احتمالاً ارائه‌دهندهٔ اجرا به اینترنت نیاز دارید.

> **نکته:** پروژهٔ کارگاه C# ، ‎.NET 10 را هدف می‌گیرد که نسخه‌ای با پشتیبانی بلندمدت است. پشتیبانی از ‎.NET 9 در ۱۰ نوامبر ۲۰۲۶ پایان یافت؛ به [چرخهٔ عمر .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## مفهوم: SDK و CLI

هر دو ابزار مدل‌های محلی را مدیریت می‌کنند، اما نیازهای متفاوتی را برآورده می‌سازند. از CLI به‌صورت تعاملی استفاده کنید؛ وقتی برنامه‌تان باید خودش مدل‌ها را مدیریت کند، از SDK استفاده کنید.

| کار | CLI | SDK |
|------|-----|-----|
| یافتن مدل‌ها | `foundry model list` | مرور فهرست مدل‌های مدیر |
| دانلود مدل | `foundry model download <alias>` | دانلود از طریق یک شیء مدل |
| بررسی سرور | `foundry server status` | راه‌اندازی سرویس وب اختیاری و خواندن نشانی‌های اینترنتی آن |
| اجرای استنتاج | فرمان‌های CLI | استنتاج بومی درون‌پردازه‌ای یا یک نقطهٔ پایانی محلی سازگار با OpenAI |

« **صفحهٔ کنترل** مدل را آماده می‌کند: آن را پیدا، دانلود، بارگذاری و تخلیه می‌کند. « **صفحهٔ داده** استنتاج را انجام می‌دهد: ارسال یک ورودی و دریافت پاسخ تولیدشده. استنتاج بومی به سرور HTTP نیاز ندارد؛ یک SDK استنتاج خارجی از سرویس وب محلی اختیاری استفاده می‌کند.

---

## تمرین‌های آزمایشگاه

### تمرین ۱: نصب SDK

به‌جای ترکیب کدهای مربوط به نسل‌های مختلف SDK، از فایل وابستگی‌های پروژهٔ کارگاه استفاده کنید. فایل‌های موجود در نسخهٔ دریافت‌شده‌تان را بررسی کنید تا نسخه‌های نصب‌شده را ببینید.

<details>
<summary><h3>🐍 Python</h3></summary>

از ریشهٔ مخزن، یک محیط مجازی بسازید و آن را فعال کنید:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS یا Linux، از این فرمان استفاده کنید:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

بستهٔ فعلی `foundry-local-sdk`است و با نام `foundry_local_sdk`وارد می‌شود. روش قدیمی راه‌اندازی import و سازنده به SDK قدیمی تعلق دارد؛ به `foundry_local` مهاجرت [راهنما](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

بستهٔ کارگاه `package.json` از نسخهٔ `foundry-local-sdk` 2.5.0 استفاده می‌کند. کد منبع JavaScript نسخهٔ ۲ در مسیر [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)قرار دارد؛ پوشهٔ قدیمی‌تر `sdk/js` پیاده‌سازی قدیمی را شرح می‌دهد. نمونه‌های مربوط به نسخه‌های اصلی متفاوت بسته را با هم ترکیب نکنید.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

برای یک پروژهٔ جدید، [مرجع فعلی SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) از `Microsoft.AI.Foundry.Local`استفاده می‌کند. تنظیمات پروژهٔ ویژهٔ پلتفرم، شناسهٔ زمان اجرا و وابستگی‌های اختیاری GPU در Linux اهمیت دارند: از این مرجع و [پروژهٔ رسمی وب‌سرور](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)پیروی کنید، نه از محدودهٔ نسخه‌های قدیمی بستهٔ WinML. صفحهٔ [بسته در NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) نسخه‌های منتشرشده را فهرست می‌کند.

> **نکته:** پیکربندی پروژهٔ نمونهٔ رسمی ممکن است خودش ‎.NET 9 را هدف بگیرد. پیش از استفاده از آن به‌عنوان پروژه‌ای جدید، چارچوب هدف آن را بررسی کنید و آن را با چارچوبی پشتیبانی‌شده سازگار کنید؛ نتیجه را روی پلتفرم خود بیازمایید.

</details>

### تمرین ۲: کاوش فهرست مدل‌ها

یک **فهرست مدل‌ها** مدل‌های در دسترس SDK را فهرست می‌کند؛ این به معنای دانلودشدن همهٔ مدل‌ها نیست. با راهنمای شروع سریع کوتاه زبان خود در [مرجع فعلی SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)شروع کنید. این راهنما یک مدیر می‌سازد و مدل‌ها را بدون بارگذاری آن‌ها فهرست می‌کند.

| زبان | راه‌اندازی و فهرست مدل‌ها |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`، سپس `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`، سپس `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`، سپس `FoundryLocalManager.Instance.GetCatalogAsync()` و `ListModelsAsync()` |

دسترسی singleton در Python بخشی از API فعلی Python است. در JavaScript 2.5.0، از مدیری که از `create()` برگردانده می‌شود استفاده کنید و پس از پایان کار، آن را آزاد کنید.

<details>
<summary><h3>🐍 Python</h3></summary>

این نمونه را با نام `inspect_catalog.py` در `python`ذخیره کنید، سپس آن را از همان پوشه با فرمان `python inspect_catalog.py` اجرا کنید:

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

**نتیجهٔ مورد انتظار:** تعداد و حداکثر ده نام مستعار نمایش داده می‌شود. این فهرست‌کردن هیچ مدلی را دانلود نمی‌کند. مدیر حتی اگر فهرست‌کردن با شکست روبه‌رو شود، بسته می‌شود.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

پس از نصب وابستگی‌های کارگاه، این نمونهٔ کامل JavaScript 2.5.0 را امتحان کنید. آن را با نام `inspect-catalog.mjs` در `javascript`ذخیره کنید، سپس با فرمان `node inspect-catalog.mjs`:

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

**نتیجهٔ مورد انتظار:** تعداد نام‌های مستعار، شناسهٔ انتخاب‌شده و شناسه‌ها و فرادادهٔ موجود برای گونه‌های آن نام مستعار را می‌بینید. تعداد و فیلدها بسته به دستگاه و فهرست مدل‌ها تفاوت دارند. اگر آن نام مستعار در دسترس نیست، یکی را از `foundry model list`انتخاب کنید. بررسی فهرست مدل‌ها، مدل را دانلود نمی‌کند. این نمونه از [API نسخه‌بندی‌شدهٔ مدل JavaScript](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) و [انواع فراداده](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>استفاده می‌کند.#</h3></summary>

💜 C [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)در `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

، بلافاصله پس از `dotnet run chat` قرار دهید `csharp`. **نتیجهٔ مورد انتظار:** تعداد و حداکثر ده نام مستعار پیش از ادامهٔ نمونه و دانلود و بارگذاری مدل انتخاب‌شده نمایش داده می‌شود. این قطعه‌کد به متد موجود افزوده می‌شود و برنامه‌ای مستقل نیست.

</details>

برای بررسی فراداده در مسیرهای مختلف، از `foundry model info phi-3.5-mini` و `foundry model list --variants` استفاده کنید و به فیلدهای مربوط به `FoundryModelInfo` API قدیمی متکی نباشید.

### تمرین ۳: دانلود، بارگذاری و تخلیه

اکنون مسیر طی‌شدهٔ مدل را دنبال کنید. یک **حافظهٔ نهان** فضایی برای ذخیره‌سازی روی دیسک است؛ بارگذاری، مدل انتخاب‌شده را برای استنتاج به محیط اجرا منتقل می‌کند. تخلیه، آن را از حافظه آزاد می‌کند اما دانلود ذخیره‌شده در حافظهٔ نهان را حذف نمی‌کند.

1. یک نام مستعار را از `foundry model list` یا فهرست مدل‌های SDK انتخاب کنید. یک **نام مستعار** نام کوتاهی مانند `phi-4-mini`, `phi-3.5-mini`یا `qwen2.5-0.5b`.
2. با استفاده از `manager.catalog.get_model(alias)` در Python، `await manager.catalog.getModel(alias)` در JavaScript یا `await catalog.GetModelAsync(alias)` در C شیء مدل را دریافت کنید#.
3. بررسی کنید که جست‌وجو موفق بوده باشد. در صورت نیاز، مدل را دانلود و سپس بارگذاری کنید. پس از استفاده، آن را تخلیه و منابع را پاک‌سازی کنید.

برای نمونهٔ کامل گفت‌وگو، نمونهٔ کارگاه متناظر را بخوانید: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)، یا [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). بخش ۳ شما را در اجرای آن راهنمایی می‌کند. نمونه‌های Python و JavaScript برای پاک‌سازی از `finally` استفاده می‌کنند؛ نمونهٔ C# در مسیر عادی خود مدل را تخلیه می‌کند، بنابراین هنگام سازگارکردن آن، پاک‌سازی ایمن در برابر خطا را اضافه کنید.

| مرحله | Python | JavaScript | C# |
|------|--------|------------|----|
| دانلود | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| بارگذاری | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| تخلیه | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

این‌ها عملیات جداگانه‌ای روی مدلی هستند که در مرحلهٔ ۲ دریافت کردید، نه برنامه‌هایی مستقل. پس از تخلیه، نسخهٔ دانلودشده در حافظهٔ نهان باقی می‌ماند تا اجرای بعدی بتواند دوباره از آن استفاده کند.

ابتدا چرخهٔ عمر کامل را با CLI امتحان کنید؛ اگر نام مستعار در دسترس نیست، آن را جایگزین کنید:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**نتیجهٔ مورد انتظار:** مدل ذخیره‌شده در حافظهٔ نهان پس از تخلیه همچنان فهرست می‌شود. دانلود اول ممکن است زمان‌بر باشد. این فرمان‌ها سرویس پس‌زمینهٔ CLI را مدیریت می‌کنند؛ برنامه‌های SDK زمان اجرای درون‌پردازه‌ای خود را مدیریت می‌کنند و ممکن است پیکربندی یا مکان‌های حافظهٔ نهان متفاوتی داشته باشند. فرض نکنید فهرست مدل‌های بارگذاری‌شدهٔ سرویس پس‌زمینه همان فهرست مدل‌های بارگذاری‌شدهٔ برنامهٔ SDK است. به [مرجع CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

مراجعه کنید.

> **برای مشاهدهٔ همین چرخهٔ عمر از دیدگاه SDK، از نمونهٔ کامل JavaScript در تمرین ۵ در ادامه استفاده کنید. این نمونه مدل‌های ذخیره‌شده در حافظهٔ نهان و بارگذاری‌شده را از طریق مدیر خودش، پیش و پس از عملیات بررسی می‌کند.:** نکته [دانلود نخست ممکن است چند دقیقه طول بکشد و فضای دیسک زیادی بگیرد. دسترس‌پذیری، اندازهٔ مدل و سخت‌افزار سازگار ممکن است تغییر کنند؛ بنابراین به‌جای تکیه بر فهرستی ثابت، فهرست زنده را بررسی کنید. پروژهٔ](https://github.com/microsoft/Foundry-Local) بالادستی

### خانواده‌های مدل از جمله GPT-OSS، Qwen، DeepSeek، Mistral و Phi را شرح می‌دهد؛ همهٔ مدل‌ها یا گونه‌ها روی همهٔ دستگاه‌ها در دسترس نیستند.

تمرین ۴: درک گونه‌ها و سخت‌افزار **یک** گونه **مدلی است که برای زمان اجرا یا دستگاهی خاص آماده شده است. یک** (ارائه‌دهندهٔ اجرا) (EP) استنتاج را به سخت‌افزاری مانند CPU، GPU یا NPU وصل می‌کند. یک نام مستعار به SDK اجازه می‌دهد گونهٔ مناسبی را از میان گونه‌های در دسترس انتخاب کند؛ اما دستگاه مشخص یا بهترین کارایی را در همهٔ پیکربندی‌ها تضمین نمی‌کند.

اجرا کنید `foundry model list --variants` و `foundry model info <alias>` تا گزینه‌های موجود را بررسی کنید. برای فراداده و روش‌های انتخاب ویژهٔ SDK، به مرجع نسخهٔ نصب‌شده مراجعه کنید.

فراداده می‌تواند پیش از دانلود به شما کمک کند وظیفه، اندازه، مجوز و گونه‌های موجود مدل را مقایسه کنید. این جزئیات را در فهرست زنده بررسی کنید؛ مدلی که برای گفت‌وگو مناسب است لزوماً برای رونویسی گفتار یا فراخوانی ابزار مناسب نیست.

راهنمای فعلی [یکپارچه‌سازی استنتاج](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) ثبت ارائه‌دهندهٔ اجرا را در نمونه‌های خود دارد. پشتیبانی و راه‌اندازی سخت‌افزار بسته به پلتفرم و نسخهٔ بسته متفاوت است. فرض نکنید بستهٔ جداگانه‌ای از WinML لازم است یا ارائه‌دهندهٔ مشخصی برای NPU وجود دارد: پیکربندی رسمی پروژه و ارائه‌دهندگان موجود در دستگاهتان را بررسی کنید.

### تمرین ۵: استنتاج بومی یا HTTP محلی؟

استنتاج بومی در فرایند برنامه اجرا می‌شود. وقتی فقط همان برنامه به مدل نیاز دارد، نقطهٔ شروع خوبی است. راهنمای [گفت‌وگوی بومی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) نمونه‌های کامل و فعلی را برای هر زبان ارائه می‌دهد.

سرویس وب محلی یک نقطهٔ پایانی REST سازگار با OpenAI ارائه می‌کند. وقتی یک SDK مربوط به OpenAI یا کلاینت HTTP دیگری باید مدل را فراخوانی کند، از آن استفاده کنید. پیش از خواندن نشانی اختصاص‌یافته به سرویس، آن را راه‌اندازی کنید و همان‌طور که در بخش ۳ نشان داده شده، `/v1` را به کلاینت OpenAI اضافه کنید. پورتی که به‌صورت پویا اختصاص داده می‌شود، از این فرض که یک پورت ثابت آزاد است جلوگیری می‌کند.

> **نکته:** SDK JavaScript 2.5.0 برای نمونهٔ بومی زیر از `ChatSession` استفاده می‌کند. روش قدیمی‌ترِ مستقیمِ `ChatClient` منسوخ شده است و قالب پاسخ متفاوتی دارد. به [راهنمای گفت‌وگوی بومی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

مراجعه کنید. `native-lifecycle.mjs` استنتاج جریانی بومی و بررسی چرخهٔ عمر SDK را با هم امتحان کنید. این نمونهٔ کامل JavaScript 2.5.0 را با نام `javascript` در `node native-lifecycle.mjs`:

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

**ذخیره و با فرمان:** اجرا کنید [نتیجهٔ مورد انتظار](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **عیب‌یابی:** تولید بومی ممکن است برای حافظهٔ نهان زمینهٔ مدل به حافظهٔ قابل‌توجهی نیاز داشته باشد. اگر تخصیص حافظه ناموفق بود، برنامه‌های دیگری را که حافظهٔ زیادی مصرف می‌کنند ببندید یا مدل کوچک‌تری مانند `qwen2.5-0.5b`، با تغییر نام مستعار انتخاب کنید. نتایج و نیازمندی‌های حافظه بسته به مدل و دستگاه متفاوت است.

زبان‌آموزان Python و C# می‌توانند نمونه‌های کامل را در [راهنمای گفت‌وگوی بومی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)دنبال کنند و سپس نتایج را با نمونهٔ HTTP بخش 3 خود مقایسه کنند.

### تمرین 6: بررسی نسخه‌های مدل و به‌روزرسانی‌های فهرست

فهرست مدل‌های موجود با گذشت زمان تغییر می‌کند. در تمرین فهرست JavaScript 2.5.0، پس از دریافت `model` مورد زیر را اضافه کنید تا گونهٔ انتخاب‌شده را با جدیدترین نسخهٔ منطبق در فهرست مقایسه کنید:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**نتیجهٔ مورد انتظار:** شناسه‌ها ممکن است یکسان یا متفاوت باشند. این کار فرادادهٔ فهرست SDK را بررسی می‌کند؛ باعث تازه‌سازی، دانلود، بارگیری یا ارتقای مدل نمی‌شود. پیش از انتخاب نسخه‌ای دیگر، گونه، اندازه، مجوز و سازگاری با سخت‌افزار را بررسی کنید. این روش در [منبع فهرست نسخه‌بندی‌شده](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

نمونه‌های قدیمی Pythonِ `refresh_catalog()`, `is_model_upgradeable()`، و `upgrade_model()` نمونه‌ها به API قدیمی تعلق دارند. پیش از تلاش برای تازه‌سازی یا ارتقای صریح، مرجع [فعلی](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) نسخهٔ نصب‌شده و راهنمای مهاجرت را بررسی کنید؛ این آزمایشگاه بدون API تأییدشده، ادعایی دربارهٔ وجود عملیات عمومی معادل نمی‌کند.

### تمرین 7: مقایسهٔ یک مدل استدلالی

نام مستعار دومی برای مدل گفت‌وگو را که در دستگاه شما موجود است امتحان کنید. اگر فهرست مورد زیر را برای `phi-4-mini-reasoning` مایکروسافت [کارت مدل](https://huggingface.co/microsoft/Phi-4-mini-reasoning) تمرکز آن بر استدلال ریاضی را شرح می‌دهد.

برای نمونه، پس از بررسی نام‌های مستعار در `foundry model list`، موارد زیر را جداگانه اجرا کنید:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**نتیجهٔ مورد انتظار:** پاسخ‌ها را با 391 مقایسه کنید و زمان پاسخ و طول خروجی را مشاهده کنید. مدل‌ها ممکن است پاسخ‌های متفاوت یا نادرستی بدهند. یک مدل استدلالی ممکن است نشانگرهای ویژهٔ همان مدل را داشته باشد؛ فرض نکنید همهٔ مدل‌ها استدلال را آشکار می‌کنند یا از برچسب‌های یکسانی استفاده می‌کنند. اگر نام مستعار مدل استدلالی در دسترس نیست، دو مدل گفت‌وگوی موجود را مقایسه کنید.

اگر مدل پیدا نشد یا بارگیری نشد، دوباره فهرست را نمایش دهید و گونه‌ای سازگار را امتحان کنید. پیش از تغییر تنظیمات سخت‌افزار، مرجع [CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) و مرجع SDK مربوط به نسخهٔ نصب‌شدهٔ خود را بررسی کنید.

---

## نکات کلیدی

| مفهوم | آنچه آموختید |
|---------|------------------|
| فهرست و حافظهٔ نهان | مدل‌های موجود و مدل‌های دانلودشده فهرست‌های متفاوتی هستند. |
| چرخهٔ عمر | کشف ← دانلود ← بارگیری ← استفاده ← تخلیه. |
| نام‌های مستعار | نام‌های کوتاه به انتخاب گونهٔ مناسبِ موجود برای سخت‌افزار کمک می‌کنند. |
| بومی و REST | استنتاج درون‌فرایندی به سرویس وب نیاز ندارد؛ کلاینت‌های سازگار با OpenAI از نقطهٔ پایانی محلیِ اختیاری استفاده می‌کنند. |
| نسخه‌ها | نسل‌های SDK رابط‌های برنامه‌نویسی متفاوتی دارند؛ از نمونه‌هایی استفاده کنید که با بستهٔ نصب‌شدهٔ شما مطابقت دارند. |

## منابع

- [مرجع فعلی SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [راهنمای مهاجرت SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [یکپارچه‌سازی SDK استنتاج](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [تکمیل‌های گفت‌وگوی بومی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## گام‌های بعدی

ادامه دهید به [بخش 3: استفاده از SDK با OpenAI](part3-sdk-and-apis.md) تا یک کلاینت OpenAI را به یک مدل محلی متصل کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->