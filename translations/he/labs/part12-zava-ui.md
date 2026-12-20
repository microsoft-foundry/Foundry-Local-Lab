![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 12: בניית ממשק משתמש באינטרנט לכותב היצירתי Zava

> **מטרה:** הוסיפו ממשק קדמי מבוסס דפדפן לכותב היצירתי Zava, כדי שתוכלו לצפות בצינור הרב־סוכני פועל בזמן אמת, עם תגי מצב חיים של הסוכנים וטקסט מאמר מוזרם, והכול מוגש משרת אינטרנט מקומי יחיד.

ב [חלק 7](part7-zava-creative-writer.md) בחנתם את הכותב היצירתי Zava כיישום **שורת פקודה** (JavaScript, C#) וכ **ממשק API ללא ממשק משתמש** (Python). במעבדה זו תחברו ממשק קדמי משותף של **HTML רגיל/CSS/JavaScript** לכל אחד מממשקי הקצה האחוריים, כך שמשתמשים יוכלו לקיים אינטראקציה עם הצינור דרך דפדפן במקום דרך מסוף.

---

## מה תלמדו

| מטרה | תיאור |
|-----------|-------------|
| הגשת קבצים סטטיים מממשק קצה אחורי | חיבור תיקיית HTML/CSS/ו-JS לצד נתיב ה-API |
| צריכת NDJSON מוזרם בדפדפן | שימוש ב-Fetch API עם `ReadableStream` לקריאת JSON המופרד בשורות חדשות |
| הודעות מוזרמות | השוואת הודעות ההתקדמות של ממשקי הקצה האחוריים וההבדלים הידועים ביניהם |
| עדכוני ממשק הדרגתיים | עדכון תגי מצב הסוכנים והזרמת טקסט המאמר אסימון אחר אסימון |
| הוספת שכבת HTTP ליישום שורת פקודה | עטיפת לוגיקת המתזמר הקיימת בשרת בסגנון Express (JS) או API מינימלי של ASP.NET Core (C#) |

---

## ארכיטקטורה

ממשק המשתמש הוא קבוצה יחידה של קבצים סטטיים (`index.html`, `style.css`, `app.js`) המשותפת לכל שלושת ממשקי הקצה האחוריים. כל ממשק קצה אחורי חושף את אותם שני נתיבים:

![ארכיטקטורת ממשק המשתמש של Zava — ממשק קדמי משותף עם שלושה ממשקי קצה אחוריים](../../../images/part12-architecture.svg)

| נתיב | שיטה | מטרה |
|-------|--------|---------|
| `/` | GET | מגיש את ממשק המשתמש הסטטי |
| `/api/article` | POST | מפעיל את הצינור הרב־סוכני ומזרים הודעות התקדמות |

הממשק הקדמי שולח גוף JSON וקורא את התגובה כ-JSON המופרד בשורות חדשות (NDJSON). הוא מעבד שורות של אובייקטים עם שדה `type` כדי לעדכן את הלוח המתאים ומתעלם משורות JSON אחרות:

גוף הבקשה מכיל `research`, `products`, ושדות מחרוזת `assignment` . אף שממשקי הקצה האחוריים מגדירים את סוג המדיה של התגובה ל- `text/event-stream`, הם אינם משתמשים במסגור של Server-Sent Events (`data:` שורות ומפרידים של שורה ריקה).

ממשק הקצה האחורי של Python פולט כל הודעת התקדמות ואת מערך ההערכה הסופי בשורת JSON נפרדת. לא אומת ששלושת ממשקי הקצה האחוריים פועלים באופן זהה.

| סוג הודעה | משמעות |
|-------------|---------|
| `message` | עדכון מצב (לדוגמה, "מתחיל משימת סוכן המחקר...") |
| `researcher` | תוצאות המחקר מוכנות |
| `marketing` | תוצאות חיפוש המוצרים מוכנות |
| `writer` | הכותב התחיל או סיים (מכיל `{ start: true }` או `{ complete: true }`) |
| `partial` | אסימון יחיד שמוזרם מהכותב (מכיל `{ text: "..." }`) |
| `editor` | הכרעת העורך מוכנה |
| `error` | משהו השתבש |

![ניתוב סוגי הודעות בדפדפן](../../../images/part12-message-types.svg)

![רצף הזרמה — תקשורת בין הדפדפן לממשק הקצה האחורי](../../../images/part12-streaming-sequence.svg)

---

## דרישות מוקדמות

- השלימו את [חלק 7: הכותב היצירתי Zava](part7-zava-creative-writer.md)
- פלטפורמת Foundry Local נתמכת: Windows 11, גרסה 24H2 (בנייה 26100) ואילך, או macOS/ו-Linux בארכיטקטורה נתמכת. פרטים נוספים מופיעים ב [עיון ב-SDK של Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) לקבלת פרטי הפלטפורמות.
- סביבת זמן הריצה של ממשק הקצה האחורי שבכוונתכם להפעיל: **Python 3.11–3.14**, **Node.js 22 ואילך**, או **.ערכת SDK של NET 10**.
- גישה לאינטרנט ומספיק שטח דיסק להרצה הראשונה. כל ממשק קצה אחורי משתמש ב-SDK כדי להוריד `phi-3.5-mini` אם הוא עדיין לא נמצא במטמון; אין צורך להתקין את CLI של Foundry Local או להוריד מראש את המודל.
- דפדפן אינטרנט מודרני (Chrome, Edge, Firefox או Safari)

---

## ממשק המשתמש המשותף

לפני שתגעו בקוד של אחד מממשקי הקצה האחוריים, הקדישו רגע לעיון בממשק הקדמי שישמש את כל שלושת מסלולי השפות. הקבצים נמצאים ב `zava-creative-writer-local/ui/`:

| קובץ | מטרה |
|------|---------|
| `index.html` | פריסת הדף: טופס קלט, תגי מצב של הסוכנים, אזור פלט המאמר ולוחות פרטים שניתנים לכיווץ |
| `style.css` | עיצוב מינימלי עם צבעי מצבי תגי מצב (ממתין, פועל, הושלם, שגיאה) |
| `app.js` | קריאת Fetch, `ReadableStream` קורא שורות ולוגיקת עדכון DOM |

> **טיפ:** פתחו את `index.html` ישירות בדפדפן כדי להציג תצוגה מקדימה של הפריסה. שום דבר עדיין לא יעבוד כי אין ממשק קצה אחורי, אבל תוכלו לראות את המבנה.

### איך קורא הזרם פועל

הקטע הבא מתוך `app.js` קורא את גוף התגובה מקטע אחר מקטע ומפצל אותו בגבולות של שורות חדשות:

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

כל הודעה שנותחה נשלחת אל `handleMessage()`, שמעדכן את רכיב ה-DOM המתאים בהתאם ל- `msg.type`. קראו את הפונקציה המלאה ב- `app.js` כדי לראות כיצד היא מטפלת במאגר שנותר לאחר סיום הזרם.

---

## תרגילים

### תרגיל 1: הפעלת ממשק הקצה האחורי של Python עם ממשק המשתמש

גרסת Python מסוג (FastAPI) כבר כוללת נקודת קצה של API להזרמה. השינוי היחיד הוא חיבור התיקייה `ui/` כקובצי קבצים סטטיים.

**1.1** עברו לספריית ה-API של Python והתקינו את התלויות:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** הפעילו את השרת:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** פתחו בדפדפן את `http://localhost:8000`. אמור להופיע ממשק המשתמש של הכותב היצירתי Zava, עם שלושה שדות טקסט ולחצן "יצירת מאמר".

**1.4** לחצו על **יצירת מאמר** באמצעות ערכי ברירת המחדל. צפו בשינויים במצב הסוכנים ובטקסט המאמר בחלונית הפלט. אם העורך מבקש תיקון, הכותב והעורך פועלים שוב.

אם העורך מחזיר JSON לא תקין או החלטה לא מוכרת, ממשק הקצה האחורי שולח שגיאה במקום להניח שהמאמר אושר.

> **פתרון בעיות:** אם הדף מציג תגובת JSON במקום את ממשק המשתמש, ודאו שאתם מפעילים את הגרסה המעודכנת של `main.py` שמחברת את הקבצים הסטטיים. נקודת הקצה `/api/article` עדיין פועלת בנתיב המקורי שלה; חיבור הקבצים הסטטיים מגיש את ממשק המשתמש בכל נתיב אחר.

**איך זה עובד:** הגרסה המעודכנת של `main.py` מוסיפה שורה אחת בתחתית:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

היא מגישה כל קובץ מתוך `zava-creative-writer-local/ui/` כנכס סטטי, כאשר `index.html` משמש כמסמך ברירת המחדל. נתיב ה- `/api/article` POST נרשם לפני חיבור הקבצים הסטטיים, ולכן הוא מקבל עדיפות.

---

### תרגיל 2: הוספת שרת אינטרנט לגרסת JavaScript

גרסת JavaScript היא כרגע יישום שורת פקודה (`main.mjs`). קובץ חדש, `server.mjs`, עוטף את אותם מודולי סוכנים מאחורי שרת HTTP ומגיש את ממשק המשתמש המשותף.

**2.1** עברו לספריית JavaScript והתקינו את התלויות:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** הפעילו את שרת האינטרנט:

```bash
node server.mjs
```

```powershell
node server.mjs
```

אמורה להופיע ההודעה:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** פתחו את `http://localhost:3000` בדפדפן ולחצו על **יצירת מאמר**. ממשק הקצה האחורי של JavaScript מגיש את אותו ממשק משתמש; השוו את הודעות המצב שלו לאלה של ממשק הקצה האחורי של Python.

**עיינו בקוד:** פתחו את `server.mjs` ושימו לב לתבניות המרכזיות:

- **הגשת קבצים סטטיים** משתמשת ב- `http`, `fs`המובנה של Node.js, ובמודולי `path` ללא צורך במסגרת חיצונית.
- **הגנה מפני מעבר נתיבים** מנרמלת את הנתיב המבוקש ומוודאת שהוא נשאר בתוך ספריית `ui/` .
- **הזרמת NDJSON** משתמשת בפונקציית עזר של `sendLine()` שממירה כל אובייקט לסדרה, מסירה שורות חדשות פנימיות ומוסיפה שורה חדשה בסוף.
- **תזמור סוכנים** משתמש מחדש במודולים הקיימים של `researcher.mjs`, `product.mjs`, `writer.mjs`, ושל `editor.mjs` ללא שינוי.

<details>
<summary>קטע מפתח מתוך server.mjs</summary>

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

### תרגיל 3: הוספת API מינימלי לגרסת C# גרסה

של C# היא כרגע יישום למסוף. פרויקט חדש, `csharp-web`, משתמש ב-API-ים מינימליים של ASP.NET Core כדי לחשוף את אותו צינור כשירות אינטרנט.

**3.1** עברו לפרויקט האינטרנט של C# ושחזרו את החבילות:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** הפעילו את שרת האינטרנט:

```bash
dotnet run
```

```powershell
dotnet run
```

אמורה להופיע ההודעה:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** פתחו את `http://localhost:5000` בדפדפן ולחצו על **יצירת מאמר**.

**עיינו בקוד:** פתחו את `Program.cs` שבספריית `csharp-web` ושימו לב לנקודות הבאות:

- קובץ הפרויקט משתמש ב- `Microsoft.NET.Sdk.Web` במקום ב- `Microsoft.NET.Sdk`, שמוסיף תמיכה ב-ASP.NET Core.
- קבצים סטטיים מוגשים באמצעות `UseDefaultFiles` ו- `UseStaticFiles` מצביעים לספריית `ui/` המשותפת.
- נקודת הקצה של `/api/article` כותבת שורות NDJSON ישירות אל `HttpContext.Response` ומבצעת flush אחרי כל שורה, כדי לאפשר הזרמה בזמן אמת.
- כל לוגיקת הסוכנים (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) זהה לזו של גרסת המסוף.

<details>
<summary>קטע מפתח מתוך csharp-web/Program.cs</summary>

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

### תרגיל 4: עיון בתגי מצב הסוכנים

כעת, לאחר שעיינתם בממשק המשתמש, בדקו כיצד הממשק הקדמי מעדכן את תגי המצב. ההתקדמות בפועל תלויה בכך שממשק הקצה האחורי, המודל והזרם יסתיימו בהצלחה.

**4.1** פתחו את `zava-creative-writer-local/ui/app.js` בעורך שלכם.

**4.2** מצאו את הפונקציה `handleMessage()` . שימו לב כיצד היא ממפה סוגי הודעות לעדכוני DOM:

| סוג הודעה | פעולה בממשק המשתמש |
|-------------|-----------|
| `message` שמכילה "researcher" | מגדירה את התג של החוקר ל-"פועל" |
| `researcher` | מגדירה את התג של החוקר ל-"הושלם" וממלאת את חלונית תוצאות המחקר |
| `marketing` | מגדירה את תג חיפוש המוצרים ל-"הושלם" וממלאת את חלונית ההתאמות למוצרים |
| `writer` עם `data.start` | מגדירה את התג של הכותב ל-"פועל" ומנקה את פלט המאמר |
| `partial` | מוסיפה את טקסט האסימון לפלט המאמר |
| `writer` עם `data.complete` | מגדירה את התג של הכותב ל-"הושלם" |
| `editor` | מגדירה את תג העורך ל-"הושלם" וממלאת את חלונית משוב העורך |

**4.3** פתחו מתחת למאמר את הלוחות המתקפלים "תוצאות המחקר", "התאמות למוצרים" ו"משוב העורך", כדי לבדוק את ה-JSON הגולמי שכל סוכן הפיק.

---

### תרגיל 5: התאמת ממשק המשתמש (אתגר נוסף)

נסו אחד או יותר מהשיפורים הבאים:

**5.1 הוספת ספירת מילים.** לאחר שהכותב מסיים, הציגו מתחת לחלונית הפלט את מספר המילים במאמר. אפשר לחשב זאת ב- `handleMessage` כאשר `type === "writer"` וגם `data.complete` הוא true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 הוספת חיווי לניסיון חוזר.** כשהעורך מבקש תיקון, הצינור פועל מחדש. הציגו כרזה "תיקון 1" או "תיקון 2" בחלונית המצב. האזינו לאירוע מסוג `message` שמכיל "Revision" ועדכנו רכיב DOM חדש.

**5.3 מצב כהה.** הוסיפו לחצן החלפה ומחלקת `.dark` ל- `<body>`. שנו את צבעי הרקע, הטקסט והחלוניות ב- `style.css` באמצעות בורר `body.dark` .

---

## סיכום

| מה עשיתם | איך |
|-------------|-----|
| הגשתם את ממשק המשתמש מממשק הקצה האחורי של Python | חיברתם את התיקייה `ui/` באמצעות `StaticFiles` ב-FastAPI |
| הוספתם שרת HTTP לגרסת JavaScript | יצרתם את `server.mjs` באמצעות `http` המובנה של Node.js |
| נוסף ממשק API אינטרנטי ל־C# וריאנט | נוצר פרויקט חדש מסוג `csharp-web` פרויקט עם ממשקי API מינימליים של ASP.NET Core |
| צריכת NDJSON זורם בדפדפן | נעשה שימוש ב־ `fetch()` עם `ReadableStream` ובניתוח JSON שורה אחר שורה |
| עודכן ממשק המשתמש בזמן אמת | מופו סוגי הודעות לעדכוני DOM (תגים, טקסט, לוחות מתקפלים) |

---

## מסקנות עיקריות

1. ממשק **קדמי סטטי משותף** יכול לעבוד עם כל שרת עורפי שתומך באותו פרוטוקול הזרמה, ובכך להדגיש את הערך שבדפוס API התואם ל־OpenAI.
2. **JSON מופרד בשורות חדשות (NDJSON)** הוא פורמט הזרמה פשוט שעובד באופן טבעי עם ממשק ה־ `ReadableStream` API של הדפדפן.
3. ה **ווריאנט Python** דרש את מספר השינויים הקטן ביותר, כי כבר הייתה לו נקודת קצה של FastAPI; וריאנטי JavaScript ו־C# וריאנטים
4. השארת ממשק המשתמש כ־ **HTML פשוט/CSS/JS** מונעת את הצורך בכלי בנייה, בתלות במסגרות עבודה ובמורכבות נוספת עבור משתתפי הסדנה.
5. אותם מודולי סוכן (חוקר, מנהל מוצר, כותב, עורך) נעשה שימוש חוזר ללא שינויים; רק שכבת התעבורה משתנה.

---

## קריאה נוספת

| משאב | קישור |
|----------|------|
| MDN: שימוש בזרמים לקריאה | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| קובצי Static של FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| קובצי Static של ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| מפרט NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

המשיכו אל [חלק 13: הסדנה הושלמה](part13-workshop-complete.md) לקבלת סיכום של כל מה שבניתם במהלך הסדנה הזו.

---

[← חלק 11: קריאה לכלים](part11-tool-calling.md) | [חלק 13: הסדנה הושלמה →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->