![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# بخش ۳: استفاده از SDK فاندری لوکال با OpenAI

> **هدف:** به یک مدل محلی متصل شوید و پاسخ جریانی را مشاهده کنید.

## مرور کلی

در بخش ۲ با نحوهٔ آماده‌سازی مدل توسط SDK فاندری لوکال آشنا شدید. در این آزمایشگاه، با استفاده از یک نشست بومی یا یک کلاینت سازگار با OpenAI، پرسشی از مدل خواهید پرسید.

SDK مدیریتِ **صفحهٔ کنترل**: را بر عهده دارد: یافتن، بارگیری و بارگذاری مدل. برای **صفحهٔ داده**, یک کلاینت OpenAI می‌تواند درخواست گفتگو را به سرویس وب محلیِ اختیاری ارسال کند، درحالی‌که نشست بومی درون فرایند اجرا می‌شود. Python، JavaScript یا C را انتخاب کنید#.

![معماری SDK](../../../translated_images/fa/part3-sdk-architecture.9925e51f20a277e5.webp)

## اهداف یادگیری

در پایان این آزمایشگاه می‌توانید:

- با SDK فاندری لوکال یک مدل آماده کنید.
- سرویس وب اختیاری و نشانی اینترنتی محلی آن را شرح دهید.
- با استفاده از نشست بومی یا کلاینت SDK مربوط به OpenAI، درخواست تکمیل گفتگو ارسال کنید.
- تفاوت جریان‌سازی با دریافت پاسخ کامل را توضیح دهید.
- گفتگوی بومیِ درون‌فرایندی را با HTTP سازگار با OpenAI مقایسه کنید.

---

## پیش‌نیازها

بخش [۱](part1-getting-started.md) و [بخش](part2-foundry-local-sdk.md)را کامل کنید. برای مسیر انتخابی خود Python نسخهٔ 3.11 تا 3.14، Node.js نسخهٔ 22 یا بالاتر، یا SDK مربوط به .NET 10 را نصب کنید. بازهٔ نسخه‌های Python همچنین وابستگی Agent Framework را در نیازمندی‌های کارگاه پوشش می‌دهد.

پروژهٔ C# را هدف می‌گیرد. به [چرخهٔ عمر .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

برای بارگیری اولیهٔ بسته‌ها و مدل‌ها به اینترنت نیاز دارید. دسترس‌پذیری مدل‌ها و پشتیبانی سخت‌افزاری متفاوت است؛ از `foundry model list` برای مشاهدهٔ نام‌های مستعار در دسترس دستگاهتان استفاده کنید.

---

## تمرین‌های آزمایشگاه

### تمرین ۱: راه‌اندازی محیط

از فایل مانیفست وابستگیِ همراه نمونهٔ انتخابی خود استفاده کنید. به این ترتیب نسخهٔ نصب‌شدهٔ API با نمونه هماهنگ می‌ماند و نسخه‌های متفاوت SDK با هم ترکیب نمی‌شوند.

<details>
<summary><b>🐍 Python</b></summary>

از ریشهٔ مخزن، یک محیط مجازی ایجاد و فعال کنید:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

در macOS یا Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

بستهٔ کنونی Foundry `foundry-local-sdk`است که با این نام درون‌ریزی می‌شود `foundry_local_sdk`; `openai` کلاینت را فراهم می‌کند. موارد قدیمیِ `foundry_local` و `FoundryLocalManager(alias)` APIهای قدیمی هستند. به [راهنمای مهاجرت](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

این پروژه بسته‌های `foundry-local-sdk` و `openai`را نصب می‌کند. موردِ `package.json` نسخهٔ SDK را تعیین می‌کند: پیش از استفاده از نمونه‌ای مربوط به نسخه‌ای دیگر، آن را بررسی کنید.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

این پروژه از بسته‌های NuGet مربوط به Foundry Local و OpenAI استفاده می‌کند. برای پروژه‌ای جدید، از [پیکربندی پروژهٔ SDK کنونی](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) و راهنمای مربوط به ارائه‌دهندهٔ اجرای مختص پلتفرم آن استفاده کنید. فایل‌های پروژهٔ قدیمی که به بستهٔ `0.9.x` WinML ارجاع می‌دهند، قدیمی هستند؛ بدون مهاجرت، تنظیمات آن‌ها را با دستورالعمل‌های SDK کنونی ترکیب نکنید.

</details>

### تمرین ۲: اجرای تکمیل گفتگوی جریانی

نمونهٔ کامل مسیر خود را باز کنید و پیش از اجرا، این مراحل را دنبال کنید:

1. **راه‌اندازی مدیر** و دریافت مدلی از فهرست آن با استفاده از نام مستعار.
2. **بارگیری و بارگذاری مدل** تا برای استنتاج آماده باشد.
3. **انتخاب مسیر درخواست:** در Python و C# از سرویس وب محلی و یک کلاینت OpenAI استفاده می‌کنند. JavaScript یک `ChatSession`ایجاد می‌کند، بنابراین سرویس وب را راه‌اندازی نمی‌کند.
4. **ارسال تکمیل گفتگو** با استفاده از مدل بارگذاری‌شده. هر قطعهٔ متنی را به‌محض رسیدن چاپ کنید و سپس پاک‌سازی را انجام دهید.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

مطالعه کنید [`foundry-local.py`](../../../python/foundry-local.py)و سپس آن را از پوشهٔ `python` اجرا کنید:

```bash
python foundry-local.py
```

به دنبال `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`و `model.download()` / `model.load()`بگردید. پس از `manager.start_web_service()`، نمونه نشانی پایهٔ OpenAI را از `manager.urls[0]`می‌سازد. کلید API برای این نقطهٔ پایانی محلی، یک مقدار جایگزین است.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

مطالعه کنید [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)و سپس آن را از پوشهٔ `javascript` اجرا کنید:

```bash
node foundry-local.mjs
```

مدیر، مقدار بازگشتیِ `FoundryLocalManager.create()`است. نمونه از طریق `manager.catalog`مدلی دریافت و بارگذاری می‌کند و سپس یک `ChatSession` و یک `Request`ایجاد می‌کند. حلقهٔ `for await` موردهای متنی را از `processStreamingRequest()`چاپ می‌کند. نشست، مدل و مدیر در `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

مطالعه کنید [`BasicChat.cs`](../../../csharp/BasicChat.cs)را اجرا می‌کند. مسیریاب مخزن این نمونه را از پوشهٔ `csharp` اجرا می‌کند:

```bash
dotnet run chat
```

را دنبال کنید؛ سپس جست‌وجو در فهرست، بارگیری و بارگذاری انجام می‌شود و در پایان فراخوانی OpenAI `CreateAsync`انجام می‌گیرد. برای نمونهٔ کنونی دیگری، به `ChatClient` مراجعه کنید: [C# نمونهٔ وب‌سرور](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

باید پاسخی به پرسشی دربارهٔ نسبت طلایی ببینید. عبارت‌بندی دقیق پاسخ متفاوت است. در اجرای نخست، بارگیری مدل یا ارائه‌دهندگان اجرا ممکن است زمان‌بر باشد؛ اگر نام مستعاری در دسترس نیست، مدل گفتگوی دیگری را از فهرست انتخاب کنید.

> **عیب‌یابی:** اگر کلاینت OpenAI نمی‌تواند متصل شود، بررسی کنید که سرویس وب پیش از خواندن نشانی آن راه‌اندازی شده باشد و کلاینت از همان نشانی به‌همراه `/v1`استفاده کند. درگاه را حدس نزنید. برای راه‌اندازی کنونی و ثبت ارائه‌دهنده، با [نمونه‌های رسمی یکپارچه‌سازی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

مقایسه کنید. در Windows، اگر خروجی هدایت‌شدهٔ Python باعث بروز `UnicodeEncodeError`می‌شود، پیش از اجرای نمونه در PowerShell، `$env:PYTHONIOENCODING = "utf-8"` را تنظیم کنید. پاسخ‌های مدل ممکن است نویسه‌هایی خارج از رمزگذاری پیش‌فرض پایانه داشته باشند.

### تمرین ۳: آزمایش با اعلان‌ها

پس از اجرای نمونه، هر بار فقط یک مورد را تغییر دهید و نتایج را مقایسه کنید:

1. پرسش کاربر را تغییر دهید. مدل برای پاسخ‌دادن به آن به چه اطلاعاتی نیاز دارد؟
2. برای توصیف نقش دستیار، یک پیام سیستمی اضافه کنید و سپس همان پرسش کاربر را نگه دارید.
3. تکمیل غیرجریانی را امتحان کنید: کلاینت پاسخ کامل را برمی‌گرداند، نه اینکه قطعه‌ها را هنگام رسیدن چاپ کند. برای زبان و SDK نصب‌شدهٔ خود، [راهنمای یکپارچه‌سازی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) را دنبال کنید.
4. نام مستعار را به مدل گفتگوی دیگری که در دسترس است تغییر دهید. زمان پاسخ و کیفیت را مقایسه کنید، نه فقط اندازهٔ بارگیری را.

نام مستعار، نام کوتاهی است که برای جست‌وجو در فهرست به کار می‌رود؛ `model.id` گونهٔ انتخاب‌شده را مشخص می‌کند. کلاینت‌های HTTP از آن شناسه در درخواست‌های خود استفاده می‌کنند، درحالی‌که نشست بومی JavaScript از شیء مدل ساخته می‌شود.

### تمرین ۴: امتحان گفتگوی بومی

نمونه‌های Python و C# در بالا از نقطهٔ پایانی HTTP محلی استفاده می‌کنند. نمونهٔ JavaScript از گفتگوی بومی بهره می‌گیرد که درون فرایند اجرا می‌شود و نیازی به راه‌اندازی آن نقطهٔ پایانی ندارد. این روش زمانی مفید است که برنامهٔ شما به کلاینت HTTP خارجی نیاز نداشته باشد.

APIها بسته به نسل SDK متفاوت‌اند. بستهٔ JavaScript نسخهٔ 2.5.0 از `ChatSession`پشتیبانی می‌کند؛ روش مستقیم قدیمی‌ترِ `ChatClient` منسوخ شده است. راهنمای [گفتگوی بومی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) نشست‌های بومی را نشان می‌دهد. از نمونهٔ کامل و نسخه‌های وابستگی مربوط به API انتخابی خود استفاده کنید.

---

## نکات کلیدی

| مفهوم | آنچه آموختید |
|---------|------------------|
| صفحهٔ کنترل | Foundry Local مدل را آماده و مدیریت می‌کند. |
| صفحهٔ داده | کلاینت استنتاج، اعلان را می‌فرستد و پاسخ را دریافت می‌کند. |
| نقطهٔ پایانی پویا | نشانی اینترنتی سرویس را پس از راه‌اندازی بخوانید و از آن به‌همراه `/v1`. |
| جریان‌سازی | پاسخ به‌جای یک پیام کامل، در قالب قطعه‌هایی دریافت می‌شود. |
| سازگاری | Foundry Local از رابط‌های سازگار با OpenAI پشتیبانی می‌کند؛ قابلیت‌ها و مدل‌های مشخص ممکن است متفاوت باشند. |
| گفتگوی بومی | استنتاج درون‌فرایندی جایگزینی برای کلاینت HTTP محلی است. |

## منابع

- [مرجع SDK کنونی](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [راهنمای مهاجرت SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [یکپارچه‌سازی استنتاج سازگار با OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [تکمیل‌های گفتگوی بومی](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## گام‌های بعدی

به [بخش ۴: ساخت برنامهٔ RAG](part4-rag-fundamentals.md) ادامه دهید تا یاد بگیرید چگونه پاسخ‌های یک مدل محلی را بر اساس اسناد خود مستند کنید.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->