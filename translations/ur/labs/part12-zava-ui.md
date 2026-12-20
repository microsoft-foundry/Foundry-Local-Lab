![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# حصہ 12: Zava Creative Writer کے لیے ویب UI بنانا

> **مقصد:** Zava Creative Writer میں براؤزر پر مبنی فرنٹ اینڈ شامل کریں تاکہ آپ کثیر ایجنٹ پائپ لائن کو حقیقی وقت میں چلتے ہوئے دیکھ سکیں، ایجنٹ کی حالت کے لائیو بیجز اور مضمون کے مسلسل موصول ہونے والے متن کے ساتھ؛ یہ سب ایک ہی مقامی ویب سرور سے پیش کیا جائے گا۔

میں [حصہ 7](part7-zava-creative-writer.md) آپ نے Zava Creative Writer کو بطور **CLI ایپلیکیشن** (JavaScript، C#) اور ایک **ہیڈ لیس API** (Python)کے طور پر دریافت کیا۔ اس لیب میں آپ ہر بیک اینڈ کے ساتھ ایک مشترک **سادہ HTML/CSS/JavaScript** فرنٹ اینڈ جوڑیں گے، تاکہ صارفین ٹرمینل کے بجائے براؤزر کے ذریعے پائپ لائن سے تعامل کر سکیں۔

---

## آپ کیا سیکھیں گے

| مقصد | تفصیل |
|-----------|-------------|
| بیک اینڈ سے جامد فائلیں پیش کریں | اپنے API روٹ کے ساتھ ایک HTML/CSS/اور JS ڈائریکٹری منسلک کریں |
| براؤزر میں اسٹریم ہونے والا NDJSON استعمال کریں | Fetch API کو استعمال کریں `ReadableStream` تاکہ نئی سطر سے جدا JSON پڑھ سکیں |
| اسٹریم ہونے والے پیغامات | بیک اینڈز کے پیش رفت کے پیغامات اور ان کے معلوم فرق کا موازنہ کریں |
| بتدریج UI اپ ڈیٹس | ایجنٹ کی حالت کے بیجز اپ ڈیٹ کریں اور مضمون کا متن ٹوکن بہ ٹوکن اسٹریم کریں |
| CLI ایپ میں HTTP کی تہہ شامل کریں | موجودہ orchestrator منطق کو Express طرز کے سرور میں لپیٹیں (JS) یا ASP.NET Core minimal API (C#) |

---

## آرکیٹیکچر

UI جامد فائلوں کا ایک مجموعہ ہے (`index.html`, `style.css`, `app.js`) جو تینوں بیک اینڈز میں مشترک ہے۔ ہر بیک اینڈ ایک جیسے دو روٹس فراہم کرتا ہے:

![Zava UI آرکیٹیکچر — تین بیک اینڈز کے ساتھ مشترک فرنٹ اینڈ](../../../images/part12-architecture.svg)

| روٹ | طریقہ | مقصد |
|-------|--------|---------|
| `/` | GET | جامد UI پیش کرتا ہے |
| `/api/article` | POST | کثیر ایجنٹ پائپ لائن چلاتا ہے اور پیش رفت کے پیغامات اسٹریم کرتا ہے |

فرنٹ اینڈ JSON باڈی بھیجتا ہے اور جواب کو نئی سطر سے جدا JSON کے طور پر پڑھتا ہے (NDJSON)۔ یہ آبجیکٹ والی سطریں پراسیس کرتا ہے جن میں ایک `type` فیلڈ ہوتی ہے، تاکہ درست پینل اپ ڈیٹ کیا جا سکے، اور JSON کی دیگر سطروں کو نظر انداز کرتا ہے:

درخواست کی باڈی میں یہ شامل ہیں `research`, `products`، اور `assignment` اسٹرنگ فیلڈز۔ اگرچہ بیک اینڈز جواب کی میڈیا قسم کو `text/event-stream`پر سیٹ کرتے ہیں، لیکن وہ Server-Sent Events کی فریمنگ استعمال نہیں کرتے (`data:` سطریں اور خالی سطر کے جداکار).

Python بیک اینڈ ہر پیش رفت کا پیغام اور حتمی تشخیصی ارے اپنی الگ JSON سطر میں بھیجتا ہے۔ یہ تصدیق نہیں کی گئی کہ تینوں بیک اینڈز ایک جیسا برتاؤ کرتے ہیں۔

| پیغام کی قسم | مطلب |
|-------------|---------|
| `message` | حالت کی تازہ کاری (مثلاً "محقق ایجنٹ کا کام شروع ہو رہا ہے...") |
| `researcher` | تحقیق کے نتائج تیار ہیں |
| `marketing` | مصنوعات کی تلاش کے نتائج تیار ہیں |
| `writer` | رائٹر شروع ہوا یا مکمل ہوا (اس میں شامل ہے `{ start: true }` یا `{ complete: true }`) |
| `partial` | رائٹر کی طرف سے اسٹریم ہونے والا ایک ٹوکن (اس میں شامل ہے `{ text: "..." }`) |
| `editor` | ایڈیٹر کا فیصلہ تیار ہے |
| `error` | کچھ غلط ہو گیا |

![براؤزر میں پیغام کی قسم کے مطابق روٹنگ](../../../images/part12-message-types.svg)

![اسٹریم کی ترتیب — براؤزر اور بیک اینڈ کے درمیان مواصلت](../../../images/part12-streaming-sequence.svg)

---

## ضروریات

- مکمل کریں [حصہ 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Foundry Local کا معاون پلیٹ فارم: Windows 11، ورژن 24H2 (بلڈ 26100) یا بعد کا، یا macOS/معاون آرکیٹیکچر پر Linux۔ پلیٹ فارم کی تفصیلات کے لیے دیکھیں [Foundry Local SDK کا حوالہ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ۔
- اس بیک اینڈ کے لیے رن ٹائم جسے آپ چلانے کا ارادہ رکھتے ہیں: **Python 3.11–3.14**, **Node.js 22 یا بعد کا**, یا **.NET 10 SDK**.
- انٹرنیٹ تک رسائی اور پہلی بار چلانے کے لیے کافی ڈسک جگہ۔ ہر بیک اینڈ SDK کے ذریعے `phi-3.5-mini` ڈاؤن لوڈ کرتا ہے، اگر وہ پہلے سے کیش میں موجود نہ ہو؛ Foundry Local CLI انسٹال کرنا یا ماڈل پہلے سے ڈاؤن لوڈ کرنا ضروری نہیں۔
- ایک جدید ویب براؤزر (Chrome، Edge، Firefox، یا Safari)

---

## مشترک UI

کسی بھی بیک اینڈ کے کوڈ میں تبدیلی کرنے سے پہلے، مشترک فرنٹ اینڈ کو دیکھنے کے لیے کچھ وقت نکالیں جسے تینوں زبانوں کے ٹریک استعمال کریں گے۔ فائلیں یہاں موجود ہیں `zava-creative-writer-local/ui/`:

| فائل | مقصد |
|------|---------|
| `index.html` | صفحے کی ترتیب: ان پٹ فارم، ایجنٹ کی حالت کے بیجز، مضمون کے آؤٹ پٹ کا علاقہ، اور کھلنے بند ہونے والے تفصیلی پینل |
| `style.css` | حالت کے بیجز کے رنگوں کی حالتوں کے ساتھ کم سے کم اسٹائلنگ (منتظر، جاری، مکمل، خرابی) |
| `app.js` | Fetch کال، `ReadableStream` لائن ریڈر، اور DOM اپ ڈیٹ کی منطق |

> **مشورہ:** کھولیں `index.html` لے آؤٹ کا پیش منظر دیکھنے کے لیے اسے براہ راست اپنے براؤزر میں کھولیں۔ ابھی کچھ کام نہیں کرے گا کیونکہ بیک اینڈ موجود نہیں، لیکن آپ ساخت دیکھ سکتے ہیں۔

### اسٹریم ریڈر کیسے کام کرتا ہے

درج ذیل اقتباس `app.js` جواب کی باڈی کو حصوں میں پڑھتا ہے اور نئی سطر کی حدوں پر تقسیم کرتا ہے:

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

ہر پارس شدہ پیغام بھیجا جاتا ہے `handleMessage()`کو، جو اس کے مطابق متعلقہ DOM عنصر کو اپ ڈیٹ کرتا ہے `msg.type`۔ مکمل فنکشن یہاں پڑھیں `app.js` تاکہ دیکھ سکیں کہ اسٹریم ختم ہونے کے بعد یہ باقی بفر کو کیسے سنبھالتا ہے۔

---

## مشقیں

### مشق 1: Python بیک اینڈ کو UI کے ساتھ چلائیں

Python (FastAPI) ویریئنٹ میں پہلے سے ایک اسٹریم ہونے والا API اینڈ پوائنٹ موجود ہے۔ صرف `ui/` فولڈر کو جامد فائلوں کے طور پر منسلک کرنا ہے۔

**1.1** Python API ڈائریکٹری میں جائیں اور انحصارات انسٹال کریں:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** سرور شروع کریں:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** اپنے براؤزر میں یہ پتہ کھولیں `http://localhost:8000`۔ آپ کو Zava Creative Writer کا UI تین متنی فیلڈز اور "مضمون تیار کریں" بٹن کے ساتھ نظر آنا چاہیے۔

**1.4** کلک کریں **مضمون تیار کریں** طے شدہ قدروں کے ساتھ۔ آؤٹ پٹ پینل میں ایجنٹ کی حالتوں کی تبدیلی اور مضمون کا متن دیکھیں۔ اگر ایڈیٹر نظرثانی کی درخواست کرے تو رائٹر اور ایڈیٹر دوبارہ چلیں گے۔

اگر ایڈیٹر غلط JSON یا ناقابلِ شناخت فیصلہ واپس کرے تو بیک اینڈ مضمون کو منظور شدہ تصور کرنے کے بجائے ایک خرابی بھیجتا ہے۔

> **مسائل کا ازالہ:** اگر صفحہ UI کے بجائے JSON جواب دکھاتا ہے تو یقینی بنائیں کہ آپ اپ ڈیٹ شدہ `main.py` چلا رہے ہیں جو جامد فائلیں منسلک کرتا ہے۔ `/api/article` اینڈ پوائنٹ اپنے اصل راستے پر اب بھی کام کرتا ہے؛ جامد فائل کا ماؤنٹ ہر دوسرے روٹ پر UI پیش کرتا ہے۔

**یہ کیسے کام کرتا ہے:** اپ ڈیٹ شدہ `main.py` آخر میں ایک سطر شامل کرتا ہے:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

یہ ہر فائل کو یہاں سے `zava-creative-writer-local/ui/` جامد اثاثے کے طور پر پیش کرتا ہے، اور `index.html` کو طے شدہ دستاویز کے طور پر استعمال کرتا ہے۔ `/api/article` POST روٹ جامد ماؤنٹ سے پہلے رجسٹر ہوتا ہے، اس لیے اسے ترجیح حاصل ہے۔

---

### مشق 2: JavaScript ویریئنٹ میں ویب سرور شامل کریں

JavaScript ویریئنٹ فی الحال ایک CLI ایپلیکیشن ہے (`main.mjs`)۔ ایک نئی فائل، `server.mjs`، انہی ایجنٹ ماڈیولز کو HTTP سرور کے پیچھے رکھتی ہے اور مشترک UI پیش کرتی ہے۔

**2.1** JavaScript ڈائریکٹری میں جائیں اور انحصارات انسٹال کریں:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** ویب سرور شروع کریں:

```bash
node server.mjs
```

```powershell
node server.mjs
```

آپ کو یہ نظر آنا چاہیے:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** کھولیں `http://localhost:3000` اپنے براؤزر میں اور کلک کریں **مضمون تیار کریں**. JavaScript بیک اینڈ بھی وہی UI پیش کرتا ہے؛ اس کے حالت کے پیغامات کا Python بیک اینڈ سے موازنہ کریں۔

**کوڈ کا مطالعہ کریں:** کھولیں `server.mjs` اور اہم طریقوں پر غور کریں:

- **جامد فائلوں کی فراہمی** Node.js کے اندرونی `http`, `fs`اور `path` ماڈیولز استعمال کرتی ہے، اس کے لیے کسی بیرونی فریم ورک کی ضرورت نہیں۔
- **پاتھ ٹریورسل سے تحفظ** درخواست کردہ پاتھ کو معمول پر لاتا ہے اور تصدیق کرتا ہے کہ یہ `ui/` ڈائریکٹری کے اندر ہی رہتا ہے۔
- **NDJSON اسٹریم کرنا** ایک `sendLine()` مددگار فنکشن استعمال کرتا ہے جو ہر آبجیکٹ کو سیریلائز کرتا ہے، اندرونی نئی سطریں ہٹاتا ہے، اور آخر میں نئی سطر شامل کرتا ہے۔
- **ایجنٹ آرکیسٹریشن** موجودہ `researcher.mjs`, `product.mjs`, `writer.mjs`، اور `editor.mjs` ماڈیولز کو بغیر تبدیلی کے دوبارہ استعمال کرتی ہے۔

<details>
<summary>server.mjs سے اہم اقتباس</summary>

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

### مشق 3: C# کے لیے Minimal API شامل کریں# ویریئنٹ

C# ویریئنٹ فی الحال کنسول ایپلیکیشن ہے۔ ایک نیا پروجیکٹ، `csharp-web`، اسی پائپ لائن کو ویب سروس کے طور پر فراہم کرنے کے لیے ASP.NET Core minimal APIs استعمال کرتا ہے۔

**3.1** C# ویب پروجیکٹ کی ڈائریکٹری میں جائیں اور پیکجز بحال کریں:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** ویب سرور چلائیں:

```bash
dotnet run
```

```powershell
dotnet run
```

آپ کو یہ نظر آنا چاہیے:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** کھولیں `http://localhost:5000` اپنے براؤزر میں اور کلک کریں **مضمون تیار کریں**.

**کوڈ کا مطالعہ کریں:** کھولیں `Program.cs` ڈائریکٹری میں `csharp-web` اور درج ذیل پر غور کریں:

- پروجیکٹ فائل میں استعمال ہوتا ہے `Microsoft.NET.Sdk.Web` کے بجائے `Microsoft.NET.Sdk`، جو ASP.NET Core کی معاونت شامل کرتا ہے۔
- جامد فائلیں ان کے ذریعے پیش کی جاتی ہیں `UseDefaultFiles` اور `UseStaticFiles` کو مشترک `ui/` ڈائریکٹری کی طرف ہدایت کیا جاتا ہے۔
- اینڈ پوائنٹ `/api/article` NDJSON سطریں براہ راست یہاں لکھتا ہے `HttpContext.Response` اور ہر سطر کے بعد حقیقی وقت کی اسٹریم کے لیے flush کرتا ہے۔
- تمام ایجنٹ کی منطق (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) کنسول ورژن جیسی ہی ہے۔

<details>
<summary>csharp-web سے اہم اقتباس/Program.cs</summary>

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

### مشق 4: ایجنٹ کی حالت کے بیجز دیکھیں

اب جب آپ UI دیکھ چکے ہیں، تو ملاحظہ کریں کہ فرنٹ اینڈ حالت کے بیجز کو کیسے اپ ڈیٹ کرتا ہے۔ اصل پیش رفت کا انحصار بیک اینڈ، ماڈل اور اسٹریم کے کامیابی سے مکمل ہونے پر ہے۔

**4.1** کھولیں `zava-creative-writer-local/ui/app.js` اپنے ایڈیٹر میں۔

**4.2** تلاش کریں `handleMessage()` فنکشن۔ دیکھیں کہ یہ پیغام کی اقسام کو DOM اپ ڈیٹس سے کیسے منسلک کرتا ہے:

| پیغام کی قسم | UI کارروائی |
|-------------|-----------|
| `message` جس میں "researcher" شامل ہو | Researcher بیج کو "جاری" پر سیٹ کرتا ہے |
| `researcher` | Researcher بیج کو "مکمل" پر سیٹ کرتا ہے اور Research Results پینل کو بھرتا ہے |
| `marketing` | Product Search بیج کو "مکمل" پر سیٹ کرتا ہے اور Product Matches پینل کو بھرتا ہے |
| `writer` کے ساتھ `data.start` | Writer بیج کو "جاری" پر سیٹ کرتا ہے اور مضمون کا آؤٹ پٹ صاف کرتا ہے |
| `partial` | مضمون کے آؤٹ پٹ میں ٹوکن کا متن شامل کرتا ہے |
| `writer` کے ساتھ `data.complete` | Writer بیج کو "مکمل" پر سیٹ کرتا ہے |
| `editor` | Editor بیج کو "مکمل" پر سیٹ کرتا ہے اور Editor Feedback پینل کو بھرتا ہے |

**4.3** خام JSON دیکھنے کے لیے مضمون کے نیچے موجود کھلنے بند ہونے والے "Research Results"، "Product Matches"، اور "Editor Feedback" پینل کھولیں جو ہر ایجنٹ نے تیار کیا ہے۔

---

### مشق 5: UI کو حسبِ ضرورت بنائیں (اضافی مشق)

ان میں سے ایک یا زیادہ بہتریاں آزما کر دیکھیں:

**5.1 الفاظ کی تعداد شامل کریں.** رائٹر کے مکمل ہونے کے بعد آؤٹ پٹ پینل کے نیچے مضمون کے الفاظ کی تعداد دکھائیں۔ اس کا حساب آپ `handleMessage` میں اس وقت لگا سکتے ہیں جب `type === "writer"` اور `data.complete` درست ہو:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 دوبارہ کوشش کا اشارہ شامل کریں.** جب ایڈیٹر نظرثانی کی درخواست کرتا ہے تو پائپ لائن دوبارہ چلتی ہے۔ حالت کے پینل میں "نظرثانی 1" یا "نظرثانی 2" کا بینر دکھائیں۔ ایسی `message` قسم سنیں جس میں "Revision" شامل ہو، اور ایک نیا DOM عنصر اپ ڈیٹ کریں۔

**5.3 ڈارک موڈ.** ایک ٹوگل بٹن اور ایک `.dark` کلاس شامل کریں `<body>`۔ پس منظر، متن اور پینل کے رنگوں کو یہاں اوور رائڈ کریں `style.css` میں، ایک `body.dark` سلیکٹر کے ساتھ۔

---

## خلاصہ

| آپ نے کیا کیا | کیسے |
|-------------|-----|
| Python بیک اینڈ سے UI پیش کیا | کو `ui/` فولڈر کے ساتھ منسلک کیا `StaticFiles` FastAPI میں |
| JavaScript ویریئنٹ میں HTTP سرور شامل کیا | بنایا `server.mjs` Node.js کے اندرونی `http` ماڈیول کا استعمال کرتے ہوئے |
| C میں ایک ویب API شامل کی# ورژن | ایک نیا `csharp-web` پروجیکٹ بنایا جس میں ASP.NET Core کی minimal APIs استعمال کی گئیں |
| براؤزر میں اسٹریمنگ NDJSON استعمال کیا | استعمال کیا `fetch()` کے ساتھ `ReadableStream` اور سطر بہ سطر JSON کی parsing |
| UI کو حقیقی وقت میں اپ ڈیٹ کیا | پیغام کی اقسام کو DOM اپ ڈیٹس سے منسلک کیا (بیجز، متن، قابلِ توسیع پینلز) |

---

## اہم نکات

1. ایک **مشترکہ جامد فرنٹ اینڈ** کسی بھی ایسے بیک اینڈ کے ساتھ کام کر سکتا ہے جو اسی اسٹریمنگ پروٹوکول کو استعمال کرے، اور OpenAI سے مطابقت رکھنے والے API پیٹرن کی افادیت کو مزید نمایاں کرتا ہے۔
2. **نئی سطر سے جدا کردہ JSON (NDJSON)** ایک سادہ اسٹریمنگ فارمیٹ ہے جو براؤزر کے ساتھ فطری طور پر کام کرتا ہے `ReadableStream` API۔
3. یہ **Python ورژن** میں سب سے کم تبدیلی درکار تھی کیونکہ اس میں پہلے سے FastAPI اینڈپوائنٹ موجود تھا؛ JavaScript اور C# ورژنز کے لیے ایک ہلکے HTTP ریپر کی ضرورت تھی۔
4. UI کو **سادہ HTML/CSS/JS** کی صورت میں رکھنے سے ورکشاپ کے شرکا کے لیے بلڈ ٹولز، فریم ورک پر انحصار اور اضافی پیچیدگی سے بچا جا سکتا ہے۔
5. وہی ایجنٹ ماڈیولز (Researcher، Product، Writer، Editor) بغیر کسی ترمیم کے دوبارہ استعمال ہوتے ہیں؛ صرف ٹرانسپورٹ کی تہہ تبدیل ہوتی ہے۔

---

## مزید مطالعہ

| وسیلہ | لنک |
|----------|------|
| MDN: قابلِ مطالعہ اسٹریمز کا استعمال | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI جامد فائلیں | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core جامد فائلیں | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON کی وضاحت | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

جاری رکھیں: [حصہ 13: ورکشاپ مکمل](part13-workshop-complete.md) اس ورکشاپ کے دوران آپ نے جو کچھ بنایا ہے، اس کا خلاصہ دیکھنے کے لیے۔

---

[← حصہ 11: ٹول کالنگ](part11-tool-calling.md) | [حصہ 13: ورکشاپ مکمل →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->