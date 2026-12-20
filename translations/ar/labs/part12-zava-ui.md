![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 12: إنشاء واجهة ويب لبرنامج Zava Creative Writer

> **الهدف:** إضافة واجهة أمامية تعمل في المتصفح إلى Zava Creative Writer، تتيح لك متابعة سير عمل الوكلاء المتعددين في الوقت الفعلي، مع شارات حالة مباشرة للوكلاء ونص المقالة المتدفق، وكل ذلك عبر خادم ويب محلي واحد.

في [الجزء 7](part7-zava-creative-writer.md) استكشفت Zava Creative Writer بوصفه **تطبيقًا لسطر الأوامر** (JavaScript وC#) وواجهة **API بلا واجهة** (Python). في هذا التدريب العملي، ستربط واجهة أمامية مشتركة **HTML عادي/وCSS/وJavaScript** بكل خلفية، ليتفاعل المستخدمون مع سير العمل عبر المتصفح بدلًا من الطرفية.

---

## ما ستتعلمه

| الهدف | الوصف |
|-----------|-------------|
| تقديم الملفات الثابتة من خلفية | إرفاق مجلد HTML/وCSS/وJS إلى جانب مسار API |
| استهلاك NDJSON المتدفق في المتصفح | استخدام Fetch API مع `ReadableStream` لقراءة JSON المحدد بفواصل أسطر |
| رسائل متدفقة | مقارنة رسائل التقدم في الخلفيات والاختلافات المعروفة بينها |
| تحديثات تدريجية للواجهة | تحديث شارات حالة الوكلاء وبث نص المقالة رمزًا تلو الآخر |
| إضافة طبقة HTTP إلى تطبيق سطر أوامر | تغليف منطق المنسّق الحالي في خادم بأسلوب Express (JS) أو واجهة API مصغّرة في ASP.NET Core (C#) |

---

## البنية

تتألف واجهة المستخدم من مجموعة واحدة من الملفات الثابتة (`index.html`, `style.css`, `app.js`) تتشاركها الخلفيات الثلاث. وتوفّر كل خلفية المسارين نفسيهما:

![بنية واجهة Zava — واجهة أمامية مشتركة مع ثلاث خلفيات](../../../images/part12-architecture.svg)

| المسار | الطريقة | الغرض |
|-------|--------|---------|
| `/` | GET | يقدّم واجهة المستخدم الثابتة |
| `/api/article` | POST | يشغّل سير عمل الوكلاء المتعددين ويبث رسائل التقدم |

ترسل الواجهة الأمامية نصًا بتنسيق JSON وتقرأ الاستجابة على هيئة JSON محدد بفواصل أسطر (NDJSON). وتعالج الأسطر التي تتضمن كائنات بحقل `type` لتحديث اللوحة المناسبة، وتتجاهل أسطر JSON الأخرى:

يحتوي نص الطلب على `research`, `products`وحقول نصية `assignment` . ورغم أن الخلفيات تضبط نوع وسائط الاستجابة على `text/event-stream`فإنها لا تستخدم تأطير Server-Sent Events (`data:` الأسطر والفواصل التي تتكون من أسطر فارغة).

تصدر خلفية Python كل رسالة تقدم ومصفوفة التقييم النهائية في سطر JSON مستقل. ولم يُتحقق من تطابق سلوك الخلفيات الثلاث.

| نوع الرسالة | المعنى |
|-------------|---------|
| `message` | تحديث الحالة (مثلًا: «جارٍ بدء مهمة وكيل الباحث...») |
| `researcher` | نتائج البحث جاهزة |
| `marketing` | نتائج البحث عن المنتجات جاهزة |
| `writer` | بدأ الكاتب أو انتهى (يتضمن `{ start: true }` أو `{ complete: true }`) |
| `partial` | رمزًا واحدًا متدفقًا من الكاتب (يتضمن `{ text: "..." }`) |
| `editor` | حكم المحرر جاهز |
| `error` | حدث خطأ ما |

![توجيه أنواع الرسائل في المتصفح](../../../images/part12-message-types.svg)

![تسلسل التدفق — الاتصال بين المتصفح والخلفية](../../../images/part12-streaming-sequence.svg)

---

## المتطلبات الأساسية

- إكمال [الجزء 7: Zava Creative Writer](part7-zava-creative-writer.md)
- منصة مدعومة من Foundry Local: Windows 11، الإصدار 24H2 (بنية الإصدار 26100) أو أحدث، أو macOS/أو Linux على بنية مدعومة. راجع [مرجع Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) للاطلاع على تفاصيل المنصات.
- بيئة التشغيل للخلفية التي تنوي تشغيلها: **Python 3.11–3.14**, **Node.js 22 أو أحدث**, أو **.مجموعة تطوير البرامج .NET 10**.
- اتصال بالإنترنت ومساحة قرص كافية للتشغيل الأول. تستخدم كل خلفية SDK لتنزيل `phi-3.5-mini` إذا لم يكن مخزنًا مؤقتًا بالفعل؛ ولا يلزم تثبيت Foundry Local CLI أو تنزيل النموذج مسبقًا.
- متصفح ويب حديث (Chrome أو Edge أو Firefox أو Safari)

---

## واجهة المستخدم المشتركة

قبل تعديل أي شيفرة خلفية، خصّص لحظة لاستكشاف الواجهة الأمامية التي ستستخدمها مسارات اللغات الثلاثة. توجد الملفات في `zava-creative-writer-local/ui/`:

| الملف | الغرض |
|------|---------|
| `index.html` | تخطيط الصفحة: نموذج الإدخال، وشارات حالة الوكلاء، ومنطقة إخراج المقالة، ولوحات التفاصيل القابلة للطي |
| `style.css` | تنسيق بسيط مع حالات ألوان لشارات الحالة (انتظار، تشغيل، اكتمل، خطأ) |
| `app.js` | استدعاء Fetch و `ReadableStream` قارئ الأسطر ومنطق تحديث DOM |

> **تلميح:** افتح `index.html` مباشرةً في متصفحك لمعاينة التخطيط. لن يعمل شيء بعد لعدم وجود خلفية، لكن يمكنك رؤية البنية.

### آلية عمل قارئ التدفق

المقتطف التالي من `app.js` يقرأ نص الاستجابة جزءًا تلو الآخر ويقسّمه عند فواصل الأسطر:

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

تُمرّر كل رسالة محلّلة إلى `handleMessage()`الذي يحدّث عنصر DOM المناسب استنادًا إلى `msg.type`. اقرأ الدالة كاملة في `app.js` لمعرفة كيفية التعامل مع الجزء المتبقي من المخزن المؤقت بعد انتهاء التدفق.

---

## التمارين

### التمرين 1: تشغيل خلفية Python مع واجهة المستخدم

يتضمن إصدار Python (FastAPI) نقطة نهاية API متدفقة بالفعل. والتغيير الوحيد هو إرفاق المجلد `ui/` بوصفه ملفات ثابتة.

**1.1** انتقل إلى دليل Python API وثبّت التبعيات:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** شغّل الخادم:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** افتح متصفحك على العنوان `http://localhost:8000`. ينبغي أن تظهر واجهة Zava Creative Writer، وبها ثلاثة حقول نصية وزر «إنشاء المقالة».

**1.4** انقر على **إنشاء المقالة** باستخدام القيم الافتراضية. راقب تغيّر حالات الوكلاء ونص المقالة في لوحة الإخراج. إذا طلب المحرر مراجعة، فسيُشغّل الكاتب والمحرر مرة أخرى.

إذا أعاد المحرر JSON غير صالح أو قرارًا غير معروف، فسترسل الخلفية خطأً بدلًا من افتراض الموافقة على المقالة.

> **استكشاف الأخطاء وإصلاحها:** إذا عرضت الصفحة استجابة JSON بدلًا من الواجهة، فتأكد من تشغيل `main.py` المحدّث الذي يرفق الملفات الثابتة. وتظل نقطة النهاية `/api/article` متاحة في مسارها الأصلي؛ إذ يقدّم إرفاق الملفات الثابتة واجهة المستخدم عبر جميع المسارات الأخرى.

**آلية العمل:** يضيف `main.py` المحدّث سطرًا واحدًا في الأسفل:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

يقدّم هذا جميع الملفات من `zava-creative-writer-local/ui/` بوصفها أصولًا ثابتة، مع `index.html` كمستند افتراضي. ويُسجّل مسار `/api/article` POST قبل إرفاق الملفات الثابتة، لذلك تكون له الأولوية.

---

### التمرين 2: إضافة خادم ويب إلى إصدار JavaScript

إصدار JavaScript حاليًا تطبيق لسطر الأوامر (`main.mjs`). يغلّف ملف جديد، `server.mjs`وحدات الوكلاء نفسها خلف خادم HTTP ويقدّم واجهة المستخدم المشتركة.

**2.1** انتقل إلى دليل JavaScript وثبّت التبعيات:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** شغّل خادم الويب:

```bash
node server.mjs
```

```powershell
node server.mjs
```

ينبغي أن تظهر الرسالة:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** افتح `http://localhost:3000` في متصفحك وانقر على **إنشاء المقالة**. تقدّم خلفية JavaScript واجهة المستخدم نفسها؛ قارن رسائل الحالة لديها برسائل خلفية Python.

**ادرس الشيفرة:** افتح `server.mjs` ولاحظ الأنماط الأساسية:

- **تقديم الملفات الثابتة** يستخدم وحدات Node.js المضمّنة `http`, `fs`و `path` من دون الحاجة إلى إطار عمل خارجي.
- **الحماية من اجتياز المسارات** تطبّع المسار المطلوب وتتحقق من بقائه داخل دليل `ui/` .
- **تدفق NDJSON** يستخدم مساعدًا `sendLine()` يحوّل كل كائن إلى سلسلة، ويحذف الأسطر الجديدة الداخلية، ويضيف سطرًا جديدًا في النهاية.
- **تنسيق عمل الوكلاء** يعيد استخدام الوحدات الحالية `researcher.mjs`, `product.mjs`, `writer.mjs`و `editor.mjs` من دون تغيير.

<details>
<summary>مقتطف أساسي من server.mjs</summary>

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

### التمرين 3: إضافة واجهة API مصغّرة إلى إصدار C# ‎

C# إصدار C حاليًا تطبيق لوحدة التحكم. ويستخدم مشروع جديد، `csharp-web`واجهات API المصغّرة في ASP.NET Core لإتاحة سير العمل نفسه كخدمة ويب.

**3.1** انتقل إلى مشروع ويب C# واستعد الحزم:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** شغّل خادم الويب:

```bash
dotnet run
```

```powershell
dotnet run
```

ينبغي أن تظهر الرسالة:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** افتح `http://localhost:5000` في متصفحك وانقر على **إنشاء المقالة**.

**ادرس الشيفرة:** افتح `Program.cs` في الدليل `csharp-web` ولاحظ ما يلي:

- يستخدم ملف المشروع `Microsoft.NET.Sdk.Web` بدلًا من `Microsoft.NET.Sdk`ما يضيف دعم ASP.NET Core.
- تُقدّم الملفات الثابتة عبر `UseDefaultFiles` و `UseStaticFiles` الموجّهين إلى الدليل المشترك `ui/` .
- نقطة النهاية `/api/article` تكتب أسطر NDJSON مباشرةً إلى `HttpContext.Response` وتفرغ المخزن المؤقت بعد كل سطر لتحقيق تدفق فوري.
- كل منطق الوكلاء (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) مطابق لإصدار وحدة التحكم.

<details>
<summary>مقتطف أساسي من csharp-web/Program.cs</summary>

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

### التمرين 4: استكشاف شارات حالة الوكلاء

بعد أن استكشفت واجهة المستخدم، ألقِ نظرة على كيفية تحديث الواجهة الأمامية لشارات الحالة. يعتمد التقدم الفعلي على نجاح الخلفية والنموذج واكتمال التدفق.

**4.1** افتح `zava-creative-writer-local/ui/app.js` في محررك.

**4.2** اعثر على الدالة `handleMessage()` . لاحظ كيفية ربطها أنواع الرسائل بتحديثات DOM:

| نوع الرسالة | إجراء الواجهة |
|-------------|-----------|
| `message` التي تحتوي على «researcher» | تضبط شارة الباحث على «قيد التشغيل» |
| `researcher` | تضبط شارة الباحث على «اكتمل» وتملأ لوحة نتائج البحث |
| `marketing` | تضبط شارة البحث عن المنتجات على «اكتمل» وتملأ لوحة المنتجات المطابقة |
| `writer` مع `data.start` | تضبط شارة الكاتب على «قيد التشغيل» وتمسح مخرجات المقالة |
| `partial` | تضيف نص الرمز إلى مخرجات المقالة |
| `writer` مع `data.complete` | تضبط شارة الكاتب على «اكتمل» |
| `editor` | تضبط شارة المحرر على «اكتمل» وتملأ لوحة ملاحظات المحرر |

**4.3** افتح لوحات «نتائج البحث» و«المنتجات المطابقة» و«ملاحظات المحرر» القابلة للطي أسفل المقالة، لتفحّص JSON الخام الذي أنتجه كل وكيل.

---

### التمرين 5: تخصيص واجهة المستخدم (تحدٍ إضافي)

جرّب تحسينًا واحدًا أو أكثر من التحسينات التالية:

**5.1 إضافة عدد الكلمات.** بعد انتهاء الكاتب، اعرض عدد كلمات المقالة أسفل لوحة الإخراج. يمكنك حساب ذلك في `handleMessage` عندما تكون `type === "writer"` و `data.complete` قيمتهما true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 إضافة مؤشر للمراجعة.** عندما يطلب المحرر مراجعة، يُعاد تشغيل سير العمل. اعرض شريطًا بعنوان «المراجعة 1» أو «المراجعة 2» في لوحة الحالة. استمع إلى نوع `message` يتضمن «Revision» وحدّث عنصر DOM جديدًا.

**5.3 الوضع الداكن.** أضف زر تبديل وفئة `.dark` إلى `<body>`. غيّر ألوان الخلفية والنص واللوحات في `style.css` باستخدام محدِّد `body.dark` .

---

## الملخص

| ما أنجزته | الطريقة |
|-------------|-----|
| قدّمت واجهة المستخدم من خلفية Python | أرفقت المجلد `ui/` باستخدام `StaticFiles` في FastAPI |
| أضفت خادم HTTP إلى إصدار JavaScript | أنشأت `server.mjs` باستخدام وحدة Node.js المضمّنة `http` . |
| أُضيفت واجهة API للويب إلى C# المتغير | أُنشئ مشروع جديد `csharp-web` باستخدام واجهات API المصغّرة في ASP.NET Core |
| استهلاك NDJSON المتدفق في المتصفح | استخدمنا `fetch()` مع `ReadableStream` وتحليل JSON سطرًا بسطر |
| تحديث واجهة المستخدم في الوقت الفعلي | ربط أنواع الرسائل بتحديثات DOM (الشارات والنصوص واللوحات القابلة للطي) |

---

## أهم النقاط

1. يمكن لواجهة أمامية **ثابتة مشتركة** العمل مع أي خلفية تستخدم بروتوكول البث نفسه، مما يؤكد قيمة نمط واجهة API المتوافقة مع OpenAI.
2. **JSON المحدد بفواصل الأسطر (NDJSON)** تنسيق بث مباشر بسيط يعمل في المتصفح بشكل أصيل عبر واجهة API `ReadableStream` .
3. احتاج **متغير Python** إلى أقل قدر من التغيير لأنه كان يضم بالفعل نقطة نهاية FastAPI؛ أما متغيرا JavaScript وC# فاحتاجا إلى غلاف HTTP بسيط.
4. إن إبقاء واجهة المستخدم باستخدام **HTML عادي/وCSS/وJS** يجنّب متعلمي الورشة أدوات البناء وتبعيات أُطر العمل والتعقيد الإضافي.
5. تُعاد الاستفادة من وحدات الوكلاء نفسها (الباحث، ومدير المنتجات، والكاتب، والمحرر) من دون تعديل؛ إذ تتغير طبقة النقل وحدها.

---

## قراءات إضافية

| المصدر | الرابط |
|----------|------|
| MDN: استخدام التدفقات القابلة للقراءة | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| الملفات الثابتة في FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| الملفات الثابتة في ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| مواصفات NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

تابع إلى [الجزء 13: اكتملت الورشة](part13-workshop-complete.md) للاطلاع على ملخص لكل ما أنجزته خلال هذه الورشة.

---

[← الجزء 11: استدعاء الأدوات](part11-tool-calling.md) | [الجزء 13: اكتملت الورشة →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->