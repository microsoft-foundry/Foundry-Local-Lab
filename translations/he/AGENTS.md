# הוראות לסוכני קידוד

קובץ זה מספק הקשר לסוכני קידוד מבוססי בינה מלאכותית (GitHub Copilot, Copilot Workspace, Codex וכדומה) העובדים במאגר זה.

## סקירה כללית של הפרויקט

זוהי **סדנה מעשית** לבניית יישומי בינה מלאכותית באמצעות [Foundry Local](https://foundrylocal.ai) — סביבת ריצה קלת משקל שמורידה, מנהלת ומגישה מודלי שפה במלואם במכשיר עצמו, באמצעות API תואם OpenAI. הסדנה כוללת מדריכי מעבדה שלב אחר שלב ודוגמאות קוד שאפשר להריץ ב-Python, JavaScript וב-C#.

## מבנה המאגר

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## פרטי שפות ותשתיות

### Python
- **מיקום:** `python/`, `zava-creative-writer-local/src/api/`
- **תלויות:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **חבילות מרכזיות:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **טווח גרסאות Python הנתמך בסדנה:** Python 3.11–3.14 (דרישת המחבר של Agent Framework)
- **הפעלה:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **מיקום:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **תלויות:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **חבילות מרכזיות:** `foundry-local-sdk`, `openai`
- **ערכת הפיתוח של Foundry Local:** שני המניפסטים של JavaScript מקבעים את הגרסה של `foundry-local-sdk` 2.5.0.
- **מערכת מודולים:** מודולי ES (`.mjs` קבצים, `"type": "module"`)
- **גרסה מינימלית:** Node.js 22 ומעלה
- **הפעלה:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **מיקום:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **קובצי הפרויקט:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **חבילות מרכזיות:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **יעד:** .NET 10.0 (TFM מותנה: `net10.0-windows10.0.26100` ב-Windows, `net10.0` במקומות אחרים)
- **הפעלה:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## מוסכמות קידוד

### כללי
- כל דוגמאות הקוד הן **דוגמאות עצמאיות בקובץ יחיד** — ללא ספריות שירות או שכבות הפשטה משותפות.
- כל דוגמה פועלת באופן עצמאי לאחר התקנת התלויות שלה.
- מפתחות API הם מצייני מקום מזויפים בבירור, כגון `"foundry-local"` או `"not-required"`.
- גלו את כתובת ה-URL הדינמית של השירות המקומי בזמן הריצה (`manager.urls[0]` ב-Python וב-JavaScript), ואז הוסיפו `/v1` עבור לקוח OpenAI.
- ערכת הפיתוח של Foundry Local מטפלת בהפעלת השירות ובגילוי נקודת הקצה; העדיפו דפוסים המבוססים על ערכת הפיתוח על פני יציאות שמקודדות בקשיחות.

### Python
- השתמשו ב- `openai` SDK עם `OpenAI(base_url=..., api_key="not-required")`.
- אתחלו באמצעות `FoundryLocalManager` באמצעות `Configuration` מתוך `foundry_local_sdk`, ואז השתמשו ב- `FoundryLocalManager.instance` לניהול מחזור החיים באמצעות ה-SDK.
- הזרמה: עברו בלולאה על `stream` האובייקט עם `for chunk in stream:`.
- אין בדוגמאות קובצי קוד הערות טיפוסים (כדי לשמור על דוגמאות תמציתיות עבור משתתפי הסדנה).

### JavaScript
- תחביר של מודולי ES: `import ... from "..."`.
- צרו את המנהל באמצעות `FoundryLocalManager.create({ appName })`, ואז קבלו וטענו מודל דרך `manager.catalog`.
- לשיחה מקורית, השתמשו ב- `ChatSession`, `Request` וב- `Item`; צרכו את `processStreamingRequest()` באמצעות `for await` והשליכו את ההפעלה ואת המנהל.
- דוגמת Whisper משתמשת ב- `AudioSession` וב- `Item.audioFromUri()`; בדקו את ה- `speechResult` טקסט שהוחזר.
- בדוגמאות HTTP תואמות OpenAI, הפעילו את שירות האינטרנט והשתמשו ב- `OpenAI` מתוך `"openai"` עם כתובת ה-URL שהתגלתה.
- ברמה העליונה, `await` משמש לכל אורך הדרך.

### C#
- Nullable מופעל, ייבוא משתמע, ‎.NET 10.
- השתמשו ב- `FoundryLocalManager.CreateAsync()` וב- `manager.StartWebServiceAsync()` לניהול מחזור החיים באמצעות ה-SDK.
- הזרמה: `CompleteChatStreaming()` עם `foreach (var update in completionUpdates)`.
- ה- `csharp/Program.cs` הראשי הוא נתב CLI שמעביר את הביצוע לשיטות סטטיות `RunAsync()` .

### קריאה לכלים
- התמיכה בקריאה לכלים משתנה בין מודלים לגרסאות; בדקו את המטא-נתונים העדכניים בקטלוג.
- סכמות הכלים תואמות לפורמט JSON של קריאות פונקציה ב-OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- השיחה משתמשת בדפוס רב-תורי: משתמש ← עוזר (tool_calls) ← כלי (תוצאות) ← עוזר (תשובה סופית).
- ה- `tool_call_id` בהודעות תוצאות הכלי חייב להתאים ל- `id` מקריאת הכלי של המודל.
- הדוגמאות משתמשות בלקוחות תואמי OpenAI; ב-C# מגדירים כלים באמצעות `ChatTool.CreateFunctionTool()`.

### לקוחות SDK מקוריים
- JavaScript SDK 2.5.0 תומך באופן מקורי ב- `ChatSession` וב- `AudioSession`. ממשקי ה- `ChatClient` וה- `AudioClient` הישירים הישנים הוצאו משימוש; `completeStreamingChat()` מחזיר iterable אסינכרוני.
- דוגמת הקריאה לכלים ב-JavaScript ממשיכה להשתמש ב-HTTP תואם OpenAI, מפני שקריאה ישירה ל- `ChatClient` אימות ההודעות דוחה קריאות לכלים של עוזר שתוכן ההודעה שלהן הוא null.
- ממשקי API מקוריים משתנים בין גרסאות SDK; השתמשו בדוגמאות מתוך [תיעוד ה-SDK העדכני](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) עבור החבילה המותקנת.

### מודלי הנמקה
- סמני הנמקה ייחודיים לכל מודל. בדקו את התיעוד של המודל שנבחר לפני ניתוחם.

## מדריכי המעבדה

קובצי המעבדה נמצאים ב- `labs/` כקובצי Markdown. המבנה שלהם אחיד:
- תמונת כותרת עם לוגו
- כותרת ותיבה המציגה את המטרה
- סקירה כללית, מטרות למידה ודרישות קדם
- חלקים המסבירים מושגים באמצעות תרשימים
- תרגילים ממוספרים עם בלוקי קוד ופלט צפוי
- טבלת סיכום, נקודות מרכזיות וקריאה נוספת
- קישור ניווט לחלק הבא

בעת עריכת תוכן המעבדה:
- שמרו על סגנון העיצוב הקיים של Markdown ועל היררכיית הסעיפים.
- ציינו את השפה עבור בלוקי קוד (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- ספקו גרסאות bash ו-PowerShell לפקודות מעטפת במקרים שבהם מערכת ההפעלה רלוונטית.
- השתמשו ב- `> **Note:**`, `> **Tip:**`, וב- `> **Troubleshooting:**` סגנונות של תיבות קריאה.
- טבלאות משתמשות ב- `| Header | Header |` פורמט עם קווים אנכיים.

## פקודות בנייה ובדיקה

| פעולה | פקודה |
|--------|---------|
| **דוגמאות Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **דוגמאות JS** | `cd javascript && npm install && node <script>.mjs` |
| **דוגמאות# C** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (אינטרנט)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (אינטרנט)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI של Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **יצירת תרשימים** | `npx mmdc -i <input>.mmd -o <output>.svg` (דורש הרשאות root `npm install`) |

## תלויות חיצוניות

- **CLI של Foundry Local** משמש לתרגילי CLI (`winget install Microsoft.FoundryLocal` או `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- אופציונלי של ערכת הפיתוח **שירות האינטרנט של Foundry Local** חושף REST API תואם OpenAI ביציאה דינמית.
- אין צורך בשירותי ענן, במפתחות API או במינויים ל-Azure כדי להריץ אף אחת מהדוגמאות.
- חלק 10 (מודלים מותאמים אישית) דורש בנוסף `onnxruntime-genai` ומוריד משקולות מודל מ-Hugging Face.

## קבצים שאין לכלול בהתחייבויות למאגר

ה- `.gitignore` אמור להחריג (וכך הוא עושה ברוב המקרים):
- `.venv/` — סביבות וירטואליות של Python
- `node_modules/` — תלויות npm
- `models/` — פלט ONNX שעבר הידור (קבצים בינאריים גדולים שנוצרים בחלק 10)
- `cache_dir/` — מטמון הורדות המודלים של Hugging Face
- `.olive-cache/` — ספריית העבודה של Microsoft Olive
- `samples/audio/*.wav` — דוגמאות שמע שנוצרו (ניתנות ליצירה מחדש באמצעות `python samples/audio/generate_samples.py`)
- תוצרי בנייה סטנדרטיים של Python (`__pycache__/`, `*.egg-info/`, `dist/`, וכדומה.)

## רישיון

MIT — ראו `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->