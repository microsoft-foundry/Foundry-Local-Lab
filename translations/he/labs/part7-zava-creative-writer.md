![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 7: Zava Creative Writer – יישום מסכם

> **מטרה:** להכיר יישום רב־סוכני שבו ארבעה סוכנים ייעודיים משתפים פעולה כדי לנסח מאמרים עבור Zava Retail DIY באמצעות מודל מקומי.

זהו **תרגיל הסיום** של הסדנה. הוא משלב את כל מה שלמדתם: שילוב SDK (חלק 3), אחזור מנתונים מקומיים (חלק 4), פרסונות של סוכנים (חלק 5), ותזמור של כמה סוכנים (חלק 6) — ליישום מלא הזמין ב־ **Python**, **JavaScript**, וב־ **C#**.

---

## מה תכירו

| מושג | היכן הוא מופיע ב־Zava Writer |
|---------|----------------------------|
| הכנת המודל | תצורה משותפת בוחרת, מורידה וטוענת מודל מקומי |
| אחזור בסגנון RAG | סוכן המוצרים מחפש בקטלוג מקומי |
| התמחות סוכנים | 4 סוכנים עם הנחיות מערכת ייחודיות |
| פלט בזרימה | הכותב מפיק אסימונים בזמן אמת |
| העברות מובנות | החוקר → JSON, העורך → החלטת JSON |
| לולאות משוב | העורך יכול לבקש עד שני סבבי תיקון |

---

## ארכיטקטורה

Zava Creative Writer משתמש ב־ **צינור עיבוד סדרתי עם משוב שמונע בידי מעריך**. כל שלוש המימושים בשפות השונות פועלים לפי אותה ארכיטקטורה:

![ארכיטקטורת Zava Creative Writer](../../../translated_images/he/part7-zava-architecture.6abd0d700b667bf6.webp)

### ארבעת הסוכנים

| סוכן | קלט | פלט | מטרה |
|-------|-------|--------|---------|
| **חוקר** | נושא + משוב אופציונלי | `{"web": [{url, name, description}, ...]}` | אוסף מידע רקע באמצעות LLM |
| **חיפוש מוצרים** | מחרוזת הקשר על המוצר | רשימת מוצרים תואמים | שאילתות שנוצרו באמצעות LLM + חיפוש לפי מילות מפתח בקטלוג המקומי |
| **כותב** | מחקר + מוצרים + מטלה + משוב | טקסט המאמר בזרימה (מפוצל ב־ `---`) | מנסח מאמר באיכות מגזינית בזמן אמת |
| **עורך** | המאמר + המשוב העצמי של הכותב | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | בוחן את האיכות ומפעיל ניסיון חוזר לפי הצורך |

### זרימת הצינור

1. **החוקר** מקבל את הנושא ומפיק הערות מחקר מובנות (JSON)
2. **חיפוש מוצרים** מחפש בקטלוג המוצרים המקומי באמצעות מונחי חיפוש שנוצרו על ידי LLM
3. **הכותב** משלב את המחקר + המוצרים + המטלה למאמר המופק בזרימה, ומוסיף משוב עצמי לאחר `---` מפריד
4. **העורך** בוחן את המאמר ומחזיר פסק דין בפורמט JSON:
   - `"accept"` → הצינור מסתיים
   - `"revise"` → המשוב נשלח בחזרה לחוקר ולכותב (עד 2 ניסיונות חוזרים)

> **חשוב:** החוקר יוצר הערות באמצעות המודל; הוא אינו מחפש באינטרנט או מאמת מקורות. בדקו את כל העובדות וההפניות לפני השימוש במאמר. גם פסק הדין של העורך נוצר על ידי המודל ואינו מבטיח איכות.

אם העורך מחזיר JSON לא תקין או החלטה לא מוכרת, הצינור מדווח על שגיאה במקום להתייחס למאמר כאל מאמר שאושר.

---

## דרישות קדם

- השלימו את [חלק 6: תהליכי עבודה רב־סוכניים](part6-multi-agent-workflows.md)
- מכשיר נתמך ומספיק מקום בדיסק עבור ה־ `phi-3.5-mini` מודל, שהדוגמאות מורידות אם הוא עדיין לא קיים
- Python 3.11–3.14 עבור שירות Python; ‏Node.js 22 ומעלה עבור JavaScript; או SDK של ‎.NET 10 עבור C#

---

## תרגילים

### תרגיל 1 - הפעלת Zava Creative Writer

בחרו את השפה שלכם והפעילו את היישום:

<details>
<summary><strong>🐍 Python - שירות אינטרנט של FastAPI</strong></summary>

גרסת Python פועלת כשירות אינטרנט מקומי **שירות אינטרנט** עם REST API. זוהי דוגמה לסדנה, ולא מערכת עורפית שהוקשחה לשימוש בייצור.

**הגדרה (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**הגדרה (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**הפעלה:**
```bash
uvicorn main:app --reload
```

**בדיקת השירות ממסוף אחר (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**בדיקת השירות ממסוף אחר (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

נקודת הקצה מוגדרת כ־ `text/event-stream` אך מפיקה JSON מופרד בשורות חדשות במקום Server-Sent Events. ‏PowerShell עשוי לאגור את התגובה. תיקוני העורך ורישומי ההערכה הסופית מופיעים כל אחד בשורת JSON נפרדת.

</details>

<details>
<summary><strong>📦 JavaScript - ממשק שורת הפקודה של Node.js</strong></summary>

גרסת JavaScript פועלת כיישום **CLI**, המדפיס ישירות למסוף את התקדמות הסוכנים ואת המאמר.

**הגדרה:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**הפעלה:**
```bash
node main.mjs
```

יוצגו לכם:
1. הסטטוס של הורדת מודל Foundry Local וטעינתו
2. הביצוע הרציף של כל סוכן, עם הודעות סטטוס
3. המאמר מוזרם למסוף בזמן אמת
4. החלטת האישור/או התיקון של העורך

</details>

<details>
<summary><strong>💜 C# - יישום מסוף של .NET</strong></summary>

גרסת C# פועלת כיישום מסוף של **.NET** עם אותו צינור עיבוד ואותו פלט בזרימה.

**הגדרה:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**הפעלה:**
```bash
dotnet run
```

דפוס הפלט זהה לזה של גרסת JavaScript: הודעות סטטוס של הסוכנים, מאמר המוזרם בזרימה ופסק הדין של העורך.

</details>

---

### תרגיל 2 - בחינת מבנה הקוד

למימוש בכל שפה יש אותם רכיבים לוגיים. השוו בין המבנים:

**Python** (`src/api/`):
| קובץ | מטרה |
|------|---------|
| `foundry_config.py` | מנהל משותף של Foundry Local, מודל ולקוח |
| `orchestrator.py` | תיאום הצינור עם לולאת משוב |
| `main.py` | נקודות קצה של FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | מחקר מבוסס LLM עם פלט JSON |
| `agents/product/product.py` | שאילתות שנוצרו באמצעות LLM + חיפוש לפי מילות מפתח |
| `agents/writer/writer.py` | יצירת מאמר בזרימה |
| `agents/editor/editor.py` | החלטת אישור מבוססת JSON/או תיקון |

**JavaScript** (`src/javascript/`):
| קובץ | מטרה |
|------|---------|
| `foundryConfig.mjs` | תצורת Foundry Local משותפת וסטטוס הורדה |
| `main.mjs` | מתזמר + נקודת כניסה ל־CLI |
| `researcher.mjs` | סוכן מחקר מבוסס LLM |
| `product.mjs` | יצירת שאילתות באמצעות LLM + חיפוש לפי מילות מפתח |
| `writer.mjs` | יצירת מאמר בזרימה (מחולל אסינכרוני) |
| `editor.mjs` | אישור JSON/או תיקון |
| `products.mjs` | נתוני קטלוג המוצרים |

**C#** (`src/csharp/`):
| קובץ | מטרה |
|------|---------|
| `Program.cs` | צינור עיבוד מלא: טעינת מודל, סוכנים, מתזמר ולולאת משוב |
| `ZavaCreativeWriter.csproj` | פרויקט ‎.NET 10 עם חבילות Foundry Local ו־OpenAI |

> **הערת תכנון:** ב־Python כל סוכן נמצא בקובץ נפרד/תיקייה (מתאים לצוותים גדולים). ב־JavaScript יש מודול אחד לכל סוכן (מתאים לפרויקטים בינוניים). ב־C# הכול נמצא בקובץ יחיד עם פונקציות מקומיות (מתאים לדוגמאות עצמאיות). בסביבת ייצור, בחרו בתבנית שמתאימה למוסכמות הצוות שלכם.

---

### תרגיל 3 - מעקב אחר התצורה המשותפת

כל סוכן בצינור משתמש באותו לקוח מודל של Foundry Local. בדקו כיצד ההגדרה מתבצעת בכל שפה:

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

קטע זה מראה כיצד הכינוי הופך למודל טעון וללקוח HTTP מקומי. כל הסוכנים מייבאים את `client` ואת `model_id`; הקובץ המלא מטפל גם בכשלים בהגדרה וסוגר את הלקוח, השירות, המודל והמנהל בעת הכיבוי.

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

קטע זה מפעיל את השירות ומכין מודל לפני יצירת הלקוח. כל הסוכנים מייבאים את `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - תחילת Program.cs</strong></summary>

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

פונקציות הסוכנים משתמשות ב־ `chatClient` המשותף באותו הקובץ. הדוגמה המלאה גם מאתרת ספקי ביצוע, שהם רכיבי זמן ריצה שיכולים לאפשר האצת חומרה.

</details>

> **תבנית מרכזית:** בחרו מודל, הורידו אותו אם צריך וטענו אותו לפני שליחת בקשות. דוגמת Python מפעילה את שירות האינטרנט לאחר הטעינה; דוגמאות JavaScript ו־C# מפעילות את השירותים שלהן תחילה. כל אחת משתמשת בכתובת השירות שהוקצתה באופן דינמי.

---

### תרגיל 4 - הבנת לולאת המשוב

לולאת המשוב היא שהופכת את הצינור הזה ל״חכם״ — העורך יכול להחזיר עבודה לתיקון. עקבו אחר הלוגיקה:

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

**שאלות למחשבה:**
- מדוע מגבלת הניסיונות החוזרים היא 2? מה יקרה אם תגדילו אותה?
- מדוע החוקר מקבל `researchFeedback` אבל הכותב מקבל `editorFeedback`?
- מה יקרה אם העורך תמיד יגיד ״לתקן״?

---

### תרגיל 5 - שינוי סוכן

נסו לשנות את ההתנהגות של אחד הסוכנים ובחנו כיצד הדבר משפיע על הצינור:

| שינוי | מה לשנות |
|-------------|----------------|
| **עורך מחמיר יותר** | שנו את הנחיית המערכת של העורך כך שתבקש תמיד לפחות סבב תיקון אחד |
| **מאמרים ארוכים יותר** | שנו את ההנחיה של הכותב מ־״800-1000 מילים״ ל־״1500-2000 מילים״ |
| **מוצרים אחרים** | הוסיפו או שנו מוצרים בקטלוג המוצרים |
| **נושא מחקר חדש** | שנו את ברירת המחדל של `researchContext` לנושא אחר |
| **חוקר שמחזיר JSON בלבד** | שנו את החוקר כך שיחזיר 10 פריטים במקום 3-5 |

> **טיפ:** מכיוון שכל שלוש השפות מממשות את אותה ארכיטקטורה, תוכלו לבצע את אותו שינוי בשפה שהכי נוח לכם לעבוד איתה.

---

### תרגיל 6 - הוספת סוכן חמישי

הרחיבו את הצינור באמצעות סוכן חדש. הנה כמה רעיונות:

| סוכן | מיקום בצינור | מטרה |
|-------|-------------------|---------|
| **בודק עובדות** | אחרי הכותב, לפני העורך | אימות טענות מול נתוני המחקר |
| **מייעל SEO** | לאחר שהעורך מאשר | הוספת תיאור מטא, מילות מפתח וכתובת slug |
| **מאייר** | לאחר שהעורך מאשר | יצירת הנחיות לתמונות עבור המאמר |
| **מתרגם** | לאחר שהעורך מאשר | תרגום המאמר לשפה אחרת |

**שלבים:**
1. כתבו את הנחיית המערכת של הסוכן
2. צרו את פונקציית הסוכן (בהתאם לתבנית הקיימת בשפה שלכם)
3. הוסיפו אותו למתזמר במקום המתאים
4. עדכנו את רישום/הפלט כדי להציג את תרומת הסוכן החדש

---

## כיצד Foundry Local והסוכנים פועלים יחד

היישום הזה משתמש בקריאות צ׳אט רגילות ובהנחיות ממוקדות כדי ליצור סוכנים ייעודיים. התזמור נכתב בתוך היישום ואינו מסופק על ידי מסגרת סוכנים:

| שכבה | רכיב | תפקיד |
|-------|-----------|------|
| **סביבת זמן ריצה** | Foundry Local | מוריד, מנהל ומגיש את המודל באופן מקומי |
| **לקוח** | OpenAI SDK | שולח בקשות להשלמת צ׳אט לנקודת הקצה המקומית |
| **סוכן** | הנחיית מערכת + קריאת צ׳אט | התנהגות ייעודית באמצעות הנחיות ממוקדות |
| **מתזמר** | מתאם הצינור | מנהל את זרימת הנתונים, את רצף הפעולות ואת לולאות המשוב |

התובנה המרכזית: אפשר להשתמש באותם רעיונות כלליים של תזמור גם עם נקודת קצה מקומית. יכולות המודל, איכות הפלט וממשקי ה־API הנתמכים עשויים להיות שונים מאלה של שירות ענן. לגישה נפרדת המבוססת על מסגרת, ראו [Foundry Local עם Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## נקודות עיקריות

| מושג | מה למדתם |
|---------|-----------------|
| ארכיטקטורת היישום | כיצד לבנות דוגמה רב־סוכנית עם תצורה משותפת וסוכנים נפרדים |
| הכנת המודל | כיצד לבחור מודל, לשמור אותו במטמון, לטעון אותו ולהתחבר אליו |
| התמחות סוכנים | לכל אחד מארבעת הסוכנים יש הנחיות ממוקדות ותבנית פלט מסוימת |
| יצירה בזרימה | הכותב מפיק אסימונים בזמן אמת, וכך מאפשר ממשקי משתמש תגובתיים |
| לולאות משוב | ניסיון חוזר ביוזמת העורך יכול לבקש תיקונים, אך עדיין צריך לבדוק את הפלט |
| דפוסים בין שפות | אותה ארכיטקטורה פועלת ב־Python, ב־JavaScript וב־C# |
| API מקומי | Foundry Local מספק נקודת קצה תואמת OpenAI להסקה מקומית |

---

## השלב הבא

המשיכו אל [חלק 8: פיתוח מונחה הערכה](part8-evaluation-led-development.md) כדי לבנות מסגרת הערכה שיטתית לסוכנים שלכם, באמצעות מערכי נתוני ייחוס, בדיקות מבוססות כללים וניקוד בשיטת LLM כשופט.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->