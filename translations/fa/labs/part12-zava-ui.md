![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# بخش ۱۲: ساخت رابط وب برای نویسنده خلاق زَوا

> **هدف:** یک رابط کاربری مبتنی بر مرورگر به نویسنده خلاق زَوا اضافه کنید تا بتوانید اجرای خط لولهٔ چندعاملی را در لحظه ببینید؛ همراه با نشان‌های وضعیت زندهٔ عامل‌ها و متن مقالهٔ جریانی، که همگی از یک وب‌سرور محلی ارائه می‌شوند.

در [بخش ۷](part7-zava-creative-writer.md) با نویسنده خلاق زَوا به‌عنوان یک برنامهٔ **خط فرمان** (JavaScript و C#) و یک **API بدون رابط کاربری** (Python)آشنا شدید. در این آزمایشگاه، یک رابط کاربری مشترک با **HTML ساده/CSS/JavaScript** را به هر بک‌اند متصل می‌کنید تا کاربران بتوانند به‌جای ترمینال، از طریق مرورگر با خط لوله تعامل داشته باشند.

---

## آنچه خواهید آموخت

| هدف | توضیحات |
|-----------|-------------|
| ارائهٔ فایل‌های ایستا از یک بک‌اند | یک پوشهٔ HTML،/CSS/و JS را در کنار مسیر API قرار دهید |
| مصرف NDJSON جریانی در مرورگر | استفاده از Fetch API همراه با `ReadableStream` برای خواندن JSON جداشده با خط جدید |
| پیام‌های جریانی | مقایسهٔ پیام‌های پیشرفت بک‌اندها و تفاوت‌های شناخته‌شدهٔ آن‌ها |
| به‌روزرسانی تدریجی رابط کاربری | به‌روزرسانی نشان‌های وضعیت عامل‌ها و پخش متن مقاله، توکن به توکن |
| افزودن لایهٔ HTTP به یک برنامهٔ خط فرمان | بسته‌بندی منطق هماهنگ‌ساز موجود در یک سرور به‌سبک Express (JS) یا API حداقلی ASP.NET Core (C#) |

---

## معماری

رابط کاربری مجموعه‌ای از فایل‌های ایستا است (`index.html`, `style.css`, `app.js`) که هر سه بک‌اند از آن استفاده می‌کنند. هر بک‌اند همان دو مسیر را ارائه می‌دهد:

![معماری رابط کاربری زَوا — رابط کاربری مشترک با سه بک‌اند](../../../images/part12-architecture.svg)

| مسیر | روش | کارکرد |
|-------|--------|---------|
| `/` | GET | فایل‌های ایستای رابط کاربری را ارائه می‌دهد |
| `/api/article` | POST | خط لولهٔ چندعاملی را اجرا می‌کند و پیام‌های پیشرفت را به‌صورت جریانی می‌فرستد |

رابط کاربری یک بدنهٔ JSON می‌فرستد و پاسخ را به‌صورت JSON جداشده با خط جدید می‌خواند (NDJSON). این رابط، خط‌های حاوی شیء را پردازش می‌کند و از یک فیلد `type` برای به‌روزرسانی پنل مربوطه استفاده می‌کند و سایر خط‌های JSON را نادیده می‌گیرد:

بدنهٔ درخواست شامل `research`, `products`و `assignment` فیلدهای رشته‌ای است. اگرچه بک‌اندها نوع رسانهٔ پاسخ را روی `text/event-stream`تنظیم می‌کنند، از قاب‌بندی Server-Sent Events استفاده نمی‌کنند (`data:` خط‌ها و جداکننده‌های خط خالی).

بک‌اند Python هر پیام پیشرفت و آرایهٔ ارزیابی نهایی را در یک خط JSON جداگانه می‌فرستد. رفتار یکسان سه بک‌اند تأیید نشده است.

| نوع پیام | معنا |
|-------------|---------|
| `message` | به‌روزرسانی وضعیت (برای نمونه: «در حال شروع وظیفهٔ عامل پژوهشگر...») |
| `researcher` | نتایج پژوهش آماده‌اند |
| `marketing` | نتایج جست‌وجوی محصول آماده‌اند |
| `writer` | نویسنده شروع به کار کرده یا کارش را تمام کرده است (حاوی `{ start: true }` یا `{ complete: true }`) |
| `partial` | یک توکن جریانی از نویسنده (حاوی `{ text: "..." }`) |
| `editor` | نظر ویراستار آماده است |
| `error` | مشکلی پیش آمد |

![مسیریابی نوع پیام در مرورگر](../../../images/part12-message-types.svg)

![ترتیب جریان — ارتباط مرورگر با بک‌اند](../../../images/part12-streaming-sequence.svg)

---

## پیش‌نیازها

- تکمیل [بخش ۷: نویسنده خلاق زَوا](part7-zava-creative-writer.md)
- یک پلتفرم پشتیبانی‌شدهٔ Foundry Local: Windows 11، نسخهٔ 24H2 (ساخت 26100) یا بالاتر، یا macOS/Linux روی معماری پشتیبانی‌شده. برای جزئیات پلتفرم، به [مرجع SDK مربوط به Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) مراجعه کنید.
- محیط اجرایی بک‌اندی که قصد اجرای آن را دارید: **Python 3.11–3.14**, **Node.js 22 یا بالاتر**, یا **.SDK ‏NET 10**.
- دسترسی به اینترنت و فضای دیسک کافی برای اجرای نخست. هر بک‌اند از SDK برای دانلود `phi-3.5-mini` استفاده می‌کند، مگر اینکه از قبل در حافظهٔ نهان باشد؛ نصب CLI مربوط به Foundry Local یا پیش‌دانلود مدل لازم نیست.
- یک مرورگر وب به‌روز (Chrome، Edge، Firefox یا Safari)

---

## رابط کاربری مشترک

پیش از دست‌کاری کد هر بک‌اند، کمی وقت بگذارید و رابط کاربری‌ای را که هر سه مسیر زبانی استفاده می‌کنند بررسی کنید. فایل‌ها در اینجا قرار دارند: `zava-creative-writer-local/ui/`:

| فایل | کارکرد |
|------|---------|
| `index.html` | چیدمان صفحه: فرم ورودی، نشان‌های وضعیت عامل‌ها، بخش خروجی مقاله و پنل‌های جزئیات جمع‌شونده |
| `style.css` | استایل‌دهی ساده با حالت‌های رنگی برای نشان وضعیت (در انتظار، در حال اجرا، انجام‌شده، خطا) |
| `app.js` | فراخوانی Fetch، `ReadableStream` خواندن خط‌ها و منطق به‌روزرسانی DOM |

> **نکته:** فایل `index.html` را مستقیماً در مرورگر باز کنید تا پیش‌نمایش چیدمان را ببینید. فعلاً چیزی کار نمی‌کند، چون بک‌اندی وجود ندارد؛ اما می‌توانید ساختار را ببینید.

### نحوهٔ کار خوانشگر جریان

قطعهٔ زیر از `app.js` بدنهٔ پاسخ را تکه‌تکه می‌خواند و آن را در مرز خط‌های جدید جدا می‌کند:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

هر پیام تجزیه‌شده به `handleMessage()`ارسال می‌شود؛ این تابع عنصر DOM مربوطه را بر اساس `msg.type`به‌روزرسانی می‌کند. برای دیدن نحوهٔ مدیریت بافر باقی‌مانده پس از پایان جریان، تابع کامل را در `app.js` ببینید.

---

## تمرین‌ها

### تمرین ۱: اجرای بک‌اند Python با رابط کاربری

گونهٔ Python (FastAPI) از پیش یک نقطهٔ پایانی API جریانی دارد. تنها تغییر، سوار کردن پوشهٔ `ui/` به‌عنوان فایل‌های ایستا است.

**1.1** به پوشهٔ API مربوط به Python بروید و وابستگی‌ها را نصب کنید:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** سرور را راه‌اندازی کنید:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** در مرورگرتان به `http://localhost:8000`بروید. باید رابط کاربری نویسنده خلاق زَوا را با سه فیلد متنی و دکمهٔ «تولید مقاله» ببینید.

**1.4** روی **تولید مقاله** کلیک کنید و از مقادیر پیش‌فرض استفاده کنید. تغییر وضعیت عامل‌ها و متن مقاله را در پنل خروجی مشاهده کنید. اگر ویراستار درخواست بازبینی کند، نویسنده و ویراستار دوباره اجرا می‌شوند.

اگر ویراستار JSON نامعتبر یا تصمیمی ناشناخته برگرداند، بک‌اند به‌جای فرض تأیید مقاله، خطا می‌فرستد.

> **عیب‌یابی:** اگر صفحه به‌جای رابط کاربری پاسخ JSON نشان می‌دهد، مطمئن شوید نسخهٔ به‌روزشدهٔ `main.py` را اجرا می‌کنید که فایل‌های ایستا را سوار می‌کند. نقطهٔ پایانی `/api/article` همچنان در مسیر اصلی خود کار می‌کند؛ سوارسازی فایل‌های ایستا، رابط کاربری را در همهٔ مسیرهای دیگر ارائه می‌دهد.

**نحوهٔ کار:** نسخهٔ به‌روزشدهٔ `main.py` یک خط در انتهای فایل اضافه می‌کند:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

این کار همهٔ فایل‌های `zava-creative-writer-local/ui/` را به‌عنوان دارایی‌های ایستا ارائه می‌دهد و `index.html` را به‌عنوان سند پیش‌فرض در نظر می‌گیرد. مسیر `/api/article` POST پیش از سوارسازی فایل‌های ایستا ثبت می‌شود، بنابراین اولویت دارد.

---

### تمرین ۲: افزودن وب‌سرور به گونهٔ JavaScript

گونهٔ JavaScript در حال حاضر یک برنامهٔ خط فرمان است (`main.mjs`). فایل جدید `server.mjs`ماژول‌های عامل موجود را پشت یک سرور HTTP قرار می‌دهد و رابط کاربری مشترک را ارائه می‌کند.

**2.1** به پوشهٔ JavaScript بروید و وابستگی‌ها را نصب کنید:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** وب‌سرور را راه‌اندازی کنید:

```bash
node server.mjs
```

```powershell
node server.mjs
```

باید این پیام را ببینید:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** فایل `http://localhost:3000` را در مرورگرتان باز کنید و روی **تولید مقاله**. بک‌اند JavaScript همان رابط کاربری را ارائه می‌دهد؛ پیام‌های وضعیت آن را با بک‌اند Python مقایسه کنید.

**کد را بررسی کنید:** فایل `server.mjs` را باز کنید و به الگوهای کلیدی توجه کنید:

- **ارائهٔ فایل‌های ایستا** از ماژول داخلی Node.js به نام `http`, `fs`و ماژول‌های `path` استفاده می‌کند و به چارچوب خارجی نیازی ندارد.
- **محافظت در برابر پیمایش مسیر** مسیر درخواستی را نرمال‌سازی می‌کند و مطمئن می‌شود که درون پوشهٔ `ui/` باقی می‌ماند.
- **جریان NDJSON** از یک تابع کمکی به نام `sendLine()` استفاده می‌کند که هر شیء را سریال‌سازی می‌کند، خط‌های جدید داخلی را حذف می‌کند و در پایان یک خط جدید می‌افزاید.
- **هماهنگ‌سازی عامل‌ها** از ماژول‌های موجود `researcher.mjs`, `product.mjs`, `writer.mjs`و `editor.mjs` بدون تغییر استفاده می‌کند.

<details>
<summary>قطعهٔ کلیدی از server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### تمرین ۳: افزودن یک API حداقلی به گونهٔ C# ‎#

گونهٔ C# در حال حاضر یک برنامهٔ کنسولی است. پروژهٔ جدید `csharp-web`از APIهای حداقلی ASP.NET Core استفاده می‌کند تا همان خط لوله را به‌صورت یک سرویس وب ارائه دهد.

**3.1** به پروژهٔ وب C# بروید و بسته‌ها را بازیابی کنید:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** وب‌سرور را اجرا کنید:

```bash
dotnet run
```

```powershell
dotnet run
```

باید این پیام را ببینید:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** فایل `http://localhost:5000` را در مرورگرتان باز کنید و روی **تولید مقاله**.

**کد را بررسی کنید:** فایل `Program.cs` را در پوشهٔ `csharp-web` باز کنید و به این موارد توجه کنید:

- فایل پروژه از `Microsoft.NET.Sdk.Web` به‌جای `Microsoft.NET.Sdk`استفاده می‌کند که پشتیبانی از ASP.NET Core را اضافه می‌کند.
- فایل‌های ایستا از طریق `UseDefaultFiles` ارائه می‌شوند و `UseStaticFiles` به پوشهٔ مشترک `ui/` اشاره می‌کند.
- نقطهٔ پایانی `/api/article` خطوط NDJSON را مستقیماً در `HttpContext.Response` می‌نویسد و پس از هر خط، برای پخش جریانی بلادرنگ، داده‌ها را تخلیه می‌کند.
- تمام منطق عامل‌ها (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) همان نسخهٔ کنسولی است.

<details>
<summary>قطعهٔ کلیدی از csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### تمرین ۴: بررسی نشان‌های وضعیت عامل‌ها

حالا که رابط کاربری را بررسی کرده‌اید، ببینید رابط کاربری چگونه نشان‌های وضعیت را به‌روزرسانی می‌کند. پیشرفت واقعی به موفقیت بک‌اند، مدل و تکمیل جریان بستگی دارد.

**4.1** فایل `zava-creative-writer-local/ui/app.js` را در ویرایشگرتان باز کنید.

**4.2** تابع `handleMessage()` را پیدا کنید. دقت کنید که چگونه نوع پیام‌ها را به به‌روزرسانی‌های DOM نگاشت می‌کند:

| نوع پیام | عمل رابط کاربری |
|-------------|-----------|
| `message` حاوی «researcher» | نشان پژوهشگر را روی «در حال اجرا» تنظیم می‌کند |
| `researcher` | نشان پژوهشگر را روی «انجام‌شده» تنظیم می‌کند و پنل نتایج پژوهش را پر می‌کند |
| `marketing` | نشان جست‌وجوی محصول را روی «انجام‌شده» تنظیم می‌کند و پنل محصولات منطبق را پر می‌کند |
| `writer` با `data.start` | نشان نویسنده را روی «در حال اجرا» تنظیم می‌کند و خروجی مقاله را پاک می‌کند |
| `partial` | متن توکن را به خروجی مقاله اضافه می‌کند |
| `writer` با `data.complete` | نشان نویسنده را روی «انجام‌شده» تنظیم می‌کند |
| `editor` | نشان ویراستار را روی «انجام‌شده» تنظیم می‌کند و پنل بازخورد ویراستار را پر می‌کند |

**4.3** پنل‌های جمع‌شوندهٔ «نتایج پژوهش»، «محصولات منطبق» و «بازخورد ویراستار» را که زیر مقاله قرار دارند باز کنید تا JSON خام تولیدشده توسط هر عامل را بررسی کنید.

---

### تمرین ۵: سفارشی‌سازی رابط کاربری (تکمیلی)

یک یا چند مورد از این بهبودها را امتحان کنید:

**۵.۱ افزودن شمارش واژه‌ها.** پس از پایان کار نویسنده، تعداد واژه‌های مقاله را زیر پنل خروجی نمایش دهید. این مقدار را می‌توانید در `handleMessage` محاسبه کنید، زمانی که `type === "writer"` و `data.complete` برابر true است:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**۵.۲ افزودن نشانگر بازبینی مجدد.** وقتی ویراستار درخواست بازبینی می‌کند، خط لوله دوباره اجرا می‌شود. یک نوار «بازبینی ۱» یا «بازبینی ۲» در پنل وضعیت نمایش دهید. به پیام از نوع `message` حاوی «Revision» گوش دهید و یک عنصر DOM جدید را به‌روزرسانی کنید.

**۵.۳ حالت تیره.** یک دکمهٔ تغییر حالت و یک کلاس `.dark` به `<body>`اضافه کنید. رنگ پس‌زمینه، متن و پنل‌ها را در `style.css` با یک انتخاب‌گر `body.dark` بازنویسی کنید.

---

## خلاصه

| کاری که انجام دادید | روش |
|-------------|-----|
| رابط کاربری را از بک‌اند Python ارائه کردید | پوشهٔ `ui/` را با `StaticFiles` در FastAPI سوار کردید |
| به گونهٔ JavaScript یک سرور HTTP افزودید | فایل `server.mjs` را با استفاده از ماژول داخلی Node.js به نام `http` ایجاد کردید |
| یک API وب به نسخهٔ C# # | یک `csharp-web` پروژهٔ جدید با APIهای مینیمال ASP.NET Core ایجاد کرد |
| داده‌های NDJSON جریانی را در مرورگر دریافت کرد | استفاده کرد `fetch()` با `ReadableStream` و تجزیهٔ JSON خط‌به‌خط |
| رابط کاربری را به‌صورت بلادرنگ به‌روزرسانی کرد | انواع پیام را به به‌روزرسانی‌های DOM نگاشت کرد (نشان‌ها، متن و پنل‌های جمع‌شونده) |

---

## نکات کلیدی

1. یک **فرانت‌اند ایستای مشترک** می‌تواند با هر بک‌اندی که از همان پروتکل جریانی پشتیبانی می‌کند کار کند و ارزش الگوی API سازگار با OpenAI را نشان می‌دهد.
2. **JSON جداشده با خط جدید (NDJSON)** قالب جریانی ساده‌ای است که به‌صورت بومی با API مرورگر کار می‌کند `ReadableStream` .
3. نسخهٔ **پایتون** به کمترین تغییر نیاز داشت، چون از قبل یک نقطهٔ پایانی FastAPI داشت؛ نسخه‌های جاوااسکریپت و C# # به یک لایهٔ پوششی HTTP نازک نیاز داشتند.
4. نگه‌داشتن رابط کاربری به‌صورت **HTML خام/CSS/JS** باعث می‌شود ابزارهای ساخت، وابستگی‌های چارچوب‌ها و پیچیدگی اضافی برای شرکت‌کنندگان کارگاه حذف شوند.
5. همان ماژول‌های عامل (پژوهشگر، محصول، نویسنده، ویراستار) بدون هیچ تغییری دوباره استفاده می‌شوند؛ فقط لایهٔ انتقال تغییر می‌کند.

---

## مطالعهٔ بیشتر

| منبع | پیوند |
|----------|------|
| MDN: استفاده از جریان‌های خواندنی | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| فایل‌های ایستای FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| فایل‌های ایستای ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| مشخصات NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

ادامه به [بخش ۱۳: پایان کارگاه](part13-workshop-complete.md) برای مرور خلاصه‌ای از همهٔ چیزهایی که در طول این کارگاه ساخته‌اید.

---

[← بخش ۱۱: فراخوانی ابزار](part11-tool-calling.md) | [بخش ۱۳: پایان کارگاه →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->