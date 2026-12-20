<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# סדנת Foundry Local — בניית אפליקציות AI במכשיר

סדנה מעשית להפעלת מודלי שפה במחשב שלכם ולבניית יישומים חכמים באמצעות [Foundry Local](https://foundrylocal.ai) ו- [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **מהו Foundry Local?** Foundry Local היא סביבת ריצה קלת משקל שמאפשרת להוריד, לנהל ולהגיש מודלי שפה באופן מלא בחומרה שלכם. היא מספקת **API תואם OpenAI** כך שכל כלי או SDK שתומכים ב-OpenAI יכולים להתחבר — ללא צורך בחשבון בענן.

### 🌐 תמיכה בריבוי שפות

#### נתמכות באמצעות GitHub Action (אוטומטי ותמיד מעודכן)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ערבית](../ar/README.md) | [בנגלית](../bn/README.md) | [בולגרית](../bg/README.md) | [בורמזית (מיאנמר)](../my/README.md) | [סינית (מפושטת)](../zh-CN/README.md) | [סינית (מסורתית, הונג קונג)](../zh-HK/README.md) | [סינית (מסורתית, מקאו)](../zh-MO/README.md) | [סינית (מסורתית, טאיוואן)](../zh-TW/README.md) | [קרואטית](../hr/README.md) | [צ'כית](../cs/README.md) | [דנית](../da/README.md) | [הולנדית](../nl/README.md) | [אסטונית](../et/README.md) | [פינית](../fi/README.md) | [צרפתית](../fr/README.md) | [גרמנית](../de/README.md) | [יוונית](../el/README.md) | [עברית](./README.md) | [הינדית](../hi/README.md) | [הונגרית](../hu/README.md) | [אינדונזית](../id/README.md) | [איטלקית](../it/README.md) | [יפנית](../ja/README.md) | [קנאדה](../kn/README.md) | [חמרית](../km/README.md) | [קוריאנית](../ko/README.md) | [ליטאית](../lt/README.md) | [מלאית](../ms/README.md) | [מלאיאלאם](../ml/README.md) | [מראטהית](../mr/README.md) | [נפאלית](../ne/README.md) | [פידג'ין ניגרית](../pcm/README.md) | [נורווגית](../no/README.md) | [פרסית (פרסית)](../fa/README.md) | [פולנית](../pl/README.md) | [פורטוגזית (ברזיל)](../pt-BR/README.md) | [פורטוגזית (פורטוגל)](../pt-PT/README.md) | [פנג'אבית (גורמוקי)](../pa/README.md) | [רומנית](../ro/README.md) | [רוסית](../ru/README.md) | [סרבית (קירילית)](../sr/README.md) | [סלובקית](../sk/README.md) | [סלובנית](../sl/README.md) | [ספרדית](../es/README.md) | [סווהילית](../sw/README.md) | [שוודית](../sv/README.md) | [טגלוג (פיליפינית)](../tl/README.md) | [טמילית](../ta/README.md) | [טלוגו](../te/README.md) | [תאית](../th/README.md) | [טורקית](../tr/README.md) | [אוקראינית](../uk/README.md) | [אורדו](../ur/README.md) | [וייטנאמית](../vi/README.md)

> **מעדיפים לשכפל את המאגר באופן מקומי?**
>
> מאגר זה כולל תרגומים ליותר מ-50 שפות, מה שמגדיל משמעותית את גודל ההורדה. כדי לשכפל את המאגר ללא התרגומים, השתמשו ב-sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> כך תקבלו את כל מה שנחוץ להשלמת הקורס, בהורדה מהירה הרבה יותר.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## יעדי הלמידה

בסוף הסדנה תוכלו:

| # | יעד |
|---|-----------|
| 1 | להתקין את Foundry Local ולנהל מודלים באמצעות ה-CLI |
| 2 | לשלוט ב-API של Foundry Local SDK לניהול מודלים באופן תכנותי |
| 3 | להתחבר לשרת ההסקה המקומי באמצעות Python, JavaScript ו-C# SDKs |
| 4 | לבנות תהליך (RAG) של Generation מוגבר באחזור, המבסס תשובות על הנתונים שלכם |
| 5 | ליצור סוכני AI עם הוראות מתמשכות ואישיויות |
| 6 | לתזמר תהליכי עבודה מרובי-סוכנים עם לולאות משוב |
| 7 | להכיר אפליקציית גמר בסגנון ייצור — Zava Creative Writer |
| 8 | לבנות מסגרות הערכה עם מערכי נתונים לדוגמה וניקוד LLM-as-judge |
| 9 | לתמלל אודיו באמצעות Whisper — המרת דיבור לטקסט במכשיר באמצעות Foundry Local SDK |
| 10 | לקמפל ולהריץ מודלים מותאמים אישית או מודלים מ-Hugging Face באמצעות ONNX Runtime GenAI ו-Foundry Local |
| 11 | לאפשר למודלים מקומיים לקרוא לפונקציות חיצוניות באמצעות תבנית קריאה לכלים |
| 12 | לבנות ממשק משתמש מבוסס דפדפן עבור Zava Creative Writer עם הזרמה בזמן אמת |

---

## דרישות קדם

| דרישה | פרטים |
|-------------|---------|
| **חומרה** | הדרישות משתנות בהתאם למודל ולספק הביצוע; יש לוודא שיש מספיק זיכרון ושטח דיסק עבור הגרסה שנבחרה. |
| **מערכת הפעלה** | Windows, macOS במחשבי Apple silicon או Linux נתמכת. ראו [פלטפורמות נתמכות](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | התקינו באמצעות `winget install Microsoft.FoundryLocal` (Windows) או `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). ראו את [מדריך ה-CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ואת [המהדורות](https://github.com/microsoft/Foundry-Local/releases) לפרטי ההתקנה. |
| **סביבת זמן ריצה לשפות** | **Python 3.11–3.14**, **.‏NET 10 SDK**, או **Node.js 22+**, בהתאם למסלול שתבחרו |
| **Git** | לשכפול המאגר הזה |

---

## תחילת העבודה

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| שפה | התחלה מהירה |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## חלקי הסדנה

### חלק 1: תחילת העבודה עם Foundry Local

**מדריך המעבדה:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- מהו Foundry Local וכיצד הוא פועל
- התקנת ה-CLI ב-Windows וב-macOS
- היכרות עם מודלים — הצגה, הורדה והרצה
- הבנת כינויים למודלים ויציאות דינמיות

---

### חלק 2: העמקה ב-Foundry Local SDK

**מדריך המעבדה:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- למה להשתמש ב-SDK לפיתוח יישומים במקום ב-CLI
- תבניות SDK עדכניות עבור Python, JavaScript ו-C#
- ניהול שירותים, עיון בקטלוג ומחזור החיים של מודלים (הורדה, טעינה, פריקה)
- תבניות התחלה מהירה: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- מטא-נתונים של מודלים, כינויים ובחירת גרסה בהתאם לחומרה

---

### חלק 3: ערכות SDK וממשקי API

**מדריך המעבדה:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- התחברות ל-Foundry Local מתוך Python, JavaScript ו-C#
- שימוש ב-Foundry Local SDK לניהול תכנותי של השירות
- הזרמת השלמות צ'אט באמצעות ה-API התואם ל-OpenAI
- מדריך עזר לשיטות ה-SDK בכל שפה

**דוגמאות קוד:**

| שפה | קובץ | תיאור |
|----------|------|-------------|
| Python | `python/foundry-local.py` | צ'אט בסיסי בהזרמה |
| C# | `csharp/BasicChat.cs` | צ'אט בהזרמה עם .NET |
| JavaScript | `javascript/foundry-local.mjs` | צ'אט בהזרמה עם Node.js |

---

### חלק 4: Generation מוגבר באחזור (‏RAG)

**מדריך המעבדה:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- מהו RAG ולמה הוא חשוב
- בניית מאגר ידע בזיכרון
- אחזור על סמך חפיפה של מילות מפתח עם ניקוד
- הרכבת הנחיות מערכת המעוגנות במידע
- הפעלת תהליך RAG מלא במכשיר

**דוגמאות קוד:**

| שפה | קובץ |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### חלק 5: בניית סוכני AI

**מדריך המעבדה:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- מהו סוכן AI (לעומת קריאה ישירה ל-LLM)
- התבנית `ChatAgent` ו-Microsoft Agent Framework
- הוראות מערכת, אישיויות ושיחות מרובות תורות
- פלט מובנה (‏JSON) מסוכנים

**דוגמאות קוד:**

| שפה | קובץ | תיאור |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | סוכן יחיד עם Agent Framework |
| C# | `csharp/SingleAgent.cs` | סוכן יחיד (תבנית ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | סוכן יחיד (תבנית ChatAgent) |

---

### חלק 6: תהליכי עבודה מרובי-סוכנים

**מדריך המעבדה:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- צינורות מרובי-סוכנים: חוקר → כותב → עורך
- תזמור סדרתי ולולאות משוב
- תצורה משותפת והעברת מידע מובנית
- תכנון תהליך עבודה משלכם עם מספר סוכנים

**דוגמאות קוד:**

| שפה | קובץ | תיאור |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | צינור בן שלושה סוכנים |
| C# | `csharp/MultiAgent.cs` | צינור בן שלושה סוכנים |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | צינור בן שלושה סוכנים |

---

### חלק 7: Zava Creative Writer — אפליקציית גמר

**מדריך המעבדה:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- אפליקציה מרובת-סוכנים בסגנון ייצור, הכוללת 4 סוכנים ייעודיים
- צינור סדרתי עם לולאות משוב המונעות בידי מעריך
- פלט זורם, חיפוש בקטלוג מוצרים והעברות JSON מובנות
- מימוש מלא ב-Python (FastAPI), JavaScript (CLI של Node.js), ו-C# (מסוף .NET)

**דוגמאות קוד:**

| שפה | תיקייה | תיאור |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | שירות אינטרנט FastAPI עם מתזמר |
| JavaScript | `zava-creative-writer-local/src/javascript/` | יישום CLI של Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | יישום מסוף .NET 10 |

---

### חלק 8: פיתוח מונחה הערכה

**מדריך המעבדה:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- בניית מסגרת הערכה שיטתית לסוכני AI באמצעות מערכי נתונים לדוגמה
- בדיקות מבוססות כללים (אורך, כיסוי מילות מפתח, מונחים אסורים) + ניקוד LLM-as-judge
- השוואה זו לצד זו של גרסאות הנחיות, עם כרטיסי ניקוד מצטברים
- מרחיב את תבנית סוכן העורך של Zava מחלק 7 לחבילת בדיקות לא מקוונת
- מסלולי Python, JavaScript ו-C# מסלולים

**דוגמאות קוד:**

| שפה | קובץ | תיאור |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | מסגרת הערכה |
| C# | `csharp/AgentEvaluation.cs` | מסגרת הערכה |
| JavaScript | `javascript/foundry-local-eval.mjs` | מסגרת הערכה |

---

### חלק 9: תמלול קולי באמצעות Whisper

**מדריך המעבדה:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- תמלול דיבור לטקסט באמצעות OpenAI Whisper שפועל באופן מקומי
- עיבוד אודיו עם עדיפות לפרטיות — האודיו לעולם אינו עוזב את המכשיר שלכם
- מסלולי Python, JavaScript ו-C# מסלולים; דוגמת JavaScript משתמשת ב- `AudioSession`
- כולל קובצי אודיו לדוגמה בנושא Zava לתרגול מעשי

**דוגמאות קוד:**

| שפה | קובץ | תיאור |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | תמלול קולי באמצעות Whisper |
| C# | `csharp/WhisperTranscription.cs` | תמלול קולי באמצעות Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | תמלול קולי באמצעות Whisper |

> **הערה:** הדוגמאות משתמשות ב-Foundry Local SDK כדי להוריד ולטעון מודל Whisper, ולאחר מכן לתמלל באמצעות הפעלות שמע או לקוחות מקוריים. בדקו בקטלוג אילו כינויים של Whisper זמינים. הורדת מודלים דורשת גישה לאינטרנט; ההסקה מתבצעת באופן מקומי.

---

### חלק 10: שימוש במודלים מותאמים אישית או במודלים של Hugging Face

**מדריך המעבדה:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- הידור מודלים של Hugging Face לפורמט ONNX מיטבי באמצעות בונה המודלים ONNX Runtime GenAI
- הידור מותאם לחומרה (מעבד, כרטיס NVIDIA GPU, DirectML, WebGPU) וכימות (int4, fp16, bf16)
- יצירת קובצי תצורה לתבניות צ'אט עבור Foundry Local
- הוספת מודלים מהודרים למטמון של Foundry Local
- הרצת מודלים מותאמים אישית דרך ה-CLI, ה-REST API ו-OpenAI SDK
- דוגמה לעיון: הידור Qwen/Qwen3-0.6B מקצה לקצה

---

### חלק 11: קריאה לכלים באמצעות מודלים מקומיים

**מדריך המעבדה:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- הפעלת מודלים מקומיים לקריאה לפונקציות חיצוניות (כלים/קריאה לפונקציות)
- הגדרת סכמות לכלים באמצעות פורמט הקריאה לפונקציות של OpenAI
- טיפול בזרימת השיחה הרב-תורית של קריאה לכלים
- ביצוע קריאות לכלים באופן מקומי והחזרת התוצאות למודל
- בדיקת יכולות המודל לפני שימוש בקריאה לכלים
- שימוש בלקוחות תואמי OpenAI לצורך קריאה לכלים

**דוגמאות קוד:**

| שפה | קובץ | תיאור |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | קריאה לכלים של מזג אוויר/כלי אוכלוסייה |
| C# | `csharp/ToolCalling.cs` | קריאה לכלים באמצעות .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | קריאה לכלים באמצעות לקוח OpenAI |

---

### חלק 12: בניית ממשק משתמש אינטרנטי עבור Zava Creative Writer

**מדריך המעבדה:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- הוספת ממשק משתמש מבוסס דפדפן ל-Zava Creative Writer
- הגשת ממשק המשתמש המשותף באמצעות Python (FastAPI), JavaScript (Node.js HTTP), ו-C# (ASP.NET Core)
- צריכת NDJSON בזרימה בדפדפן באמצעות Fetch API ו-ReadableStream
- תגי מצב פעיל של סוכן והזרמת טקסט של מאמר בזמן אמת

**קוד (ממשק משתמש משותף):**

| קובץ | תיאור |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | פריסת העמוד |
| `zava-creative-writer-local/ui/style.css` | עיצוב |
| `zava-creative-writer-local/ui/app.js` | לוגיקת קורא הזרם ועדכון ה-DOM |

**תוספות לקצה העורפי:**

| שפה | קובץ | תיאור |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | עודכן כדי להגיש ממשק משתמש סטטי |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | שרת HTTP חדש העוטף את המתזמר |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | פרויקט API מינימלי חדש של ASP.NET Core |

---

### חלק 13: סיום הסדנה

**מדריך המעבדה:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- סיכום של כל מה שבניתם לאורך כל 12 החלקים
- רעיונות נוספים להרחבת היישומים שלכם
- קישורים למשאבים ולתיעוד

---

## מבנה הפרויקט

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## משאבים

| משאב | קישור |
|----------|------|
| אתר Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| קטלוג המודלים | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| מאגר GitHub של Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| מדריך תחילת העבודה | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| עיון ב-Foundry Local SDK | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## רישיון

הפרויקט הזה מופץ תחת רישיון [MIT](../../LICENSE).

---

**בהצלחה בבנייה! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->