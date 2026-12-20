# יומן שינויים — Foundry Local Workshop

כל השינויים הבולטים בסדנה זו מתועדים להלן.

---

## טרם פורסם — רענון SDK והסדנה

### שונה
- הועברו דוגמאות Python, JavaScript ו-C# ושירותי הקצה של Zava לשימוש בממשקי ה-API העדכניים של Foundry Local SDK, כולל מחבר Python Agent Framework והפעלות שמע מקוריות.
- עודכנו דרישות הקדם לסדנה: Python 3.11–3.14, ‏Node.js 22+ ו-.NET 10, ודרישות מנוע החבילות של JavaScript הותאמו בהתאם.
- רועננו מדריכי המעבדה באנגלית וקובץ README כך שישקפו את פקודות ה-CLI העדכניות, גילוי יכולות המודלים, מחזור החיים של SDK ורישום מודלים מותאמים אישית.
- הובהר אילו בעיות ידועות היסטוריות עדיין טעונות אימות עם גרסאות SDK וחומרה עדכניות.
- נוספו דוח אימות ותרגילי SDK והסוכנים המודרכים הוחזרו.
- סקריפט אימות ה-NPU הותאם לפעול ללא תלות בעותק עבודה או בתיאור חומרה מסוימים.
- נבחרה גרסה 1.28.0 של Agent Framework עבור פרויקט C# הראשי, והגרסה צוינה במעבדת הסוכן היחיד.
- ה-SDK של JavaScript עודכן לגרסה 2.5.0, והפעלות מקוריות משמשות לצ'אט ולתמלול.

### תוקן
- הטיפול בתגובות שופט בלתי צפויות אוחד בכל דוגמאות ההערכה, בלי להמציא ציוני ברירת מחדל.
- הקישור למתכוני Olive שאינו זמין הוחלף בקישור לתיעוד Olive הזמין.
- הנתיב של שרת האינטרנט JavaScript לממשק המשתמש המשותף של Zava תוקן.
- הקישור למידע על הפלטפורמה עודכן לאחר שינוי העוגן במאגר המקור.
- נוספו התעלמות מקובצי WAV חדשים שנוצרו ומווריאציות מקומיות של קובצי סביבה.
- קובצי שמע שנוצרו וחסרים או ריקים מדווחים כשגיאות, וקבצים קיימים נספרים בנפרד.
- תוקנו ממצאי lint בדוגמאות Python ובפרויקט הגמר.
- אירועי התיקון וההערכה הסופית של פרויקט הגמר ב-Python נשמרו בפורמט NDJSON תקין.
- החלטות עריכה לא תקינות בפרויקט הגמר נדחות במקום להתפרש כאישור.
- שימור שמע PCM מקובצי WAV עם מקטעי RIFF מורחבים או נוספים בדוגמאות JavaScript ו-C# לתמלול.
- תוקנו מספר החלק, משכי הזמן והוראות היצירה במדריך לשמע לדוגמה.

---

## 2026-03-11 — חלקים 12 ו-13, ממשק משתמש אינטרנטי, שכתוב Whisper, תיקון WinML/של QNN ואימות

### נוסף
- **חלק 12: בניית ממשק משתמש אינטרנטי עבור Zava Creative Writer** — מדריך מעבדה חדש (`labs/part12-zava-ui.md`) עם תרגילים בנושאי NDJSON זורם, דפדפן `ReadableStream`, תגי מצב סוכן חיים והזרמה בזמן אמת של טקסט מאמר
- **חלק 13: השלמת הסדנה** — מעבדת סיכום חדשה (`labs/part13-workshop-complete.md`) עם סקירה של כל 12 החלקים, רעיונות להמשך וקישורים למשאבים
- **ממשק הקצה של Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — ממשק דפדפן משותף המבוסס על HTML/CSS/ו-JS רגילים, המשמש את שלושת שירותי הקצה
- **שרת HTTP ב-JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — שרת HTTP חדש בסגנון Express העוטף את המתזמר ומאפשר גישה דרך הדפדפן
- **שרת קצה ב-C# ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` ו `ZavaCreativeWriterWeb.csproj` — פרויקט Minimal API חדש שמגיש את הממשק ומזרים NDJSON
- **מחולל דוגמאות שמע:** `samples/audio/generate_samples.py` — סקריפט TTS לא מקוון המשתמש ב- `pyttsx3` ליצירת קובצי WAV בנושא Zava עבור חלק 9
- **דוגמת שמע:** `samples/audio/zava-full-project-walkthrough.wav` — נוספה דוגמת שמע ארוכה יותר לבדיקת תמלול
- **סקריפט אימות:** `validate-npu-workaround.ps1` — סקריפט PowerShell אוטומטי לאימות פתרון העקיפה של NPU/QNN בכל דוגמאות C# הקוד
- **תרשימי Mermaid בפורמט SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **תמיכה חוצת-פלטפורמות ב-WinML:** כל שלושת קובצי C# `.csproj` הקוד (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) משתמשים כעת ב-TFM מותנה ובהפניות חבילה שאינן חופפות לתמיכה חוצת-פלטפורמות. ב-Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (חבילת-על הכוללת את התוסף QNN EP). במערכות שאינן Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (ערכת SDK בסיסית). ה- `win-arm64` RID שהוגדר במפורש בפרויקטים של Zava הוחלף בזיהוי אוטומטי. פתרון עקיפה לתלות טרנזיטיבית מחריג נכסים מקוריים מתוך `Microsoft.ML.OnnxRuntime.Gpu.Linux` שיש לה הפניה שבורה ל-win-arm64. פתרון העקיפה הקודם של try/catch ל-NPU הוסר מכל 7 קובצי C# הקוד.

### שונה
- **חלק 9 (Whisper):** שכתוב נרחב — JavaScript משתמש כעת ב- `AudioClient` (`model.createAudioClient()`) המובנה ב-SDK במקום בהסקה ידנית של ONNX Runtime; תיאורי הארכיטקטורה, טבלאות ההשוואה ותרשימי הצינור עודכנו כדי לשקף את הגישה של JS/ו-C# `AudioClient` לעומת גישת ONNX Runtime של Python
- **חלק 11:** קישורי הניווט עודכנו (כעת מוביל לחלק 12); נוספו תרשימי SVG מוצגים של זרימת קריאות לכלים ושל רצף
- **חלק 10:** הניווט עודכן כך שיוביל דרך חלק 12 במקום לסיים את הסדנה
- **Whisper ב-Python (`foundry-local-whisper.py`):** הורחב באמצעות דוגמאות שמע נוספות וטיפול משופר בשגיאות
- **Whisper ב-JavaScript (`foundry-local-whisper.mjs`):** נכתב מחדש לשימוש ב- `model.createAudioClient()` עם `audioClient.transcribe()` במקום בהפעלות ידניות של ONNX Runtime
- **FastAPI ב-Python (`zava-creative-writer-local/src/api/main.py`):** עודכן כך שיגיש קובצי ממשק משתמש סטטיים לצד ה-API
- **מסוף C# של Zava (`zava-creative-writer-local/src/csharp/Program.cs`):** פתרון העקיפה של NPU הוסר (כעת מטופל על ידי חבילת WinML)
- **README.md:** נוסף סעיף של חלק 12 עם טבלאות דוגמאות קוד ותוספות לשירותי הקצה; נוסף סעיף של חלק 13; יעדי הלמידה ומבנה הפרויקט עודכנו
- **KNOWN-ISSUES.md:** הבעיה שנפתרה הוסרה: בעיה #7 (של C# וריאנט מודל SDK של NPU — כעת מטופל על ידי חבילת WinML). שאר הבעיות מוספרו מחדש ל- #1–#6. פרטי הסביבה עודכנו עם .NET SDK 10.0.104
- **AGENTS.md:** עץ מבנה הפרויקט עודכן עם רשומות חדשות של `zava-creative-writer-local` קבצים (`ui/`, `csharp-web/`, `server.mjs`); חבילות C# המרכזיות ופרטי ה-TFM המותנה עודכנו
- **מעבדות/part2-foundry-local-sdk.md:** דוגמת `.csproj` עודכנה כך שתציג את התבנית המלאה חוצת-הפלטפורמות עם TFM מותנה, הפניות חבילה שאינן חופפות והערת הסבר

### אומת
- כל שלושת פרויקטי C# הקוד (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) נבנים בהצלחה ב-Windows ARM64
- דוגמת הצ'אט (`dotnet run chat`): המודל נטען כ- `phi-3.5-mini-instruct-qnn-npu:1` דרך WinML/QNN — וריאנט NPU נטען ישירות ללא מעבר גיבוי ל-CPU
- דוגמת הסוכן (`dotnet run agent`): פועלת מקצה לקצה עם שיחה מרובת תורות וקוד יציאה 0
- Foundry Local CLI v0.8.117 ו-SDK v0.9.0 עם .NET SDK 9.0.312

---

## 2026-03-11 — תיקוני קוד, ניקוי מודלים, תרשימי Mermaid ואימות

### תוקן
- **כל 21 דוגמאות הקוד (7 ב-Python, ‏7 ב-JavaScript ו-7 ב-C#):** נוסף `model.unload()` / `unload_model()` / `model.UnloadAsync()` ניקוי בעת יציאה כדי לפתור אזהרות על דליפת זיכרון של OGA (בעיה ידועה #4)
- **csharp/WhisperTranscription.cs:** הנתיב השברירי `AppContext.BaseDirectory` היחסי הוחלף ב- `FindSamplesDirectory()` שמטפס מעלה בתיקיות כדי לאתר את `samples/audio` באופן מהימן (בעיה ידועה #7)
- **csharp/csharp.csproj:** הערך המקודד הקשיח של `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` הוחלף בזיהוי אוטומטי עם גיבוי המשתמש ב- `$(NETCoreSdkRuntimeIdentifier)` כך ש- `dotnet run` פועל בכל פלטפורמה ללא דגל `-r` מפורש ([של Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### שונה
- **חלק 8:** לולאת האיטרציה המונחית על ידי הערכה הומרה מתרשים ASCII בקופסה לתמונת SVG מוצגת
- **חלק 10:** תרשים צינור ההידור הומר מחיצי ASCII לתמונת SVG מוצגת
- **חלק 11:** תרשימי זרימת קריאות הכלים והרצף הומרו לתמונות SVG מוצגות
- **חלק 10:** הקטע "השלמת הסדנה!" הועבר לחלק 11 (המעבדה האחרונה); הוחלף בקישור "הצעדים הבאים"
- **KNOWN-ISSUES.md:** כל הבעיות אומתו מחדש במלואן מול CLI v0.8.117. הוסרו בעיות שנפתרו: דליפת זיכרון של OGA (נוסף ניקוי), נתיב Whisper (FindSamplesDirectory), הסקה ממושכת עם HTTP 500 (לא ניתן לשחזור, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice מגבלות (כעת פועל עם `"required"` וכיוון פונקציות ספציפיות ב-qwen2.5-0.5b). עודכנה בעיית Whisper ב-JS — כעת כל הקבצים מחזירים פלט ריק/בינארי (רגרסיה מ-v0.9.x, דרגת החומרה הועלתה ל-Major). עודכן #4 קובצי C# RID עם פתרון עקיפה של זיהוי אוטומטי וכן [#497](https://github.com/microsoft/Foundry-Local/issues/497) קישור. נותרו 7 בעיות פתוחות.
- **javascript/foundry-local-whisper.mjs:** תוקן שם משתנה הניקוי (`whisperModel` → `model`)

### אומת
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — רץ בהצלחה עם ניקוי
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — רץ בהצלחה עם ניקוי
- C#: `dotnet build` עובר עם 0 אזהרות ו-0 שגיאות (יעד net9.0)
- כל 7 קובצי Python עוברים בדיקת `py_compile` תחביר
- כל 7 קובצי JavaScript עוברים אימות `node --check` תחביר

---

## 2026-03-10 — חלק 11: קריאות לכלים, הרחבת API של SDK וכיסוי מודלים

### נוסף
- **חלק 11: קריאות לכלים עם מודלים מקומיים** — מדריך מעבדה חדש (`labs/part11-tool-calling.md`) עם 8 תרגילים העוסקים בסכמות כלים, זרימה מרובת תורות, קריאות לכלים מרובים, כלים מותאמים אישית, קריאות לכלים באמצעות ChatClient ו- `tool_choice`
- **דוגמת Python:** `python/foundry-local-tool-calling.py` — קריאות לכלים עם `get_weather`/`get_population` כלים באמצעות OpenAI SDK
- **דוגמת JavaScript:** `javascript/foundry-local-tool-calling.mjs` — קריאות לכלים באמצעות ה- `ChatClient` (`model.createChatClient()`)
- **דוגמת C# הקוד:** `csharp/ToolCalling.cs` — קריאות לכלים באמצעות `ChatTool.CreateFunctionTool()` של OpenAI ב-C# SDK
- **חלק 2, תרגיל 7:** מקורי `ChatClient` — `model.createChatClient()` (של JS) ו- `model.GetChatClientAsync()` (של C#) כחלופות ל-OpenAI SDK
- **חלק 2, תרגיל 8:** וריאנטים של מודלים ובחירת חומרה — `selectVariant()`, `variants`, טבלת וריאנטים של NPU (7 מודלים)
- **חלק 2, תרגיל 9:** שדרוגי מודלים ורענון הקטלוג — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **חלק 2, תרגיל 10:** מודלי הסקה — `phi-4-mini-reasoning` עם `<think>` דוגמאות לניתוח תגיות
- **חלק 3, תרגיל 4:** `createChatClient` כחלופה ל-OpenAI SDK, עם תיעוד של תבנית callback לזרימה
- **AGENTS.md:** נוספו מוסכמות קידוד עבור קריאות לכלים, ChatClient ומודלי הסקה

### שונה
- **חלק 1:** קטלוג המודלים הורחב — נוספו phi-4-mini-reasoning, ‏gpt-oss-20b, ‏phi-4, ‏qwen2.5-7b, ‏qwen2.5-coder-7b ו-whisper-large-v3-turbo
- **חלק 2:** טבלאות העזר של ה-API הורחבו — נוספו `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **חלק 2:** התרגילים מוספרו מחדש: 7–9 → 10–13, כדי לאפשר את התרגילים החדשים
- **חלק 3:** טבלת הנקודות המרכזיות עודכנה כך שתכלול את ChatClient המקורי
- **README.md:** נוסף סעיף של חלק 11 עם טבלת דוגמאות קוד; נוסף יעד למידה #11; עץ מבנה הפרויקט עודכן
- **csharp/Program.cs:** נוסף `toolcall` מקרה לנתב ה-CLI, וטקסט העזרה עודכן

---

## 2026-03-09 — עדכון SDK v0.9.0, אנגלית בריטית ומעבר אימות

### שונה
- **כל דוגמאות הקוד (Python, JavaScript ו-C#):** עודכנו ל-API של Foundry Local SDK v0.9.0 — תוקן `await catalog.getModel()` (היה חסר `await`), ועודכן `FoundryLocalManager` דפוסי האתחול, וגילוי נקודת הקצה תוקן
- **כל מדריכי המעבדה (חלקים 1–10):** הותאמו לאנגלית בריטית (colour, catalogue, optimised וכו')
- **כל מדריכי המעבדה:** דוגמאות הקוד של ה-SDK עודכנו כדי להתאים לממשק ה-API של v0.9.0
- **כל מדריכי המעבדה:** טבלאות העזר של ה-API ובלוקי הקוד של התרגילים עודכנו
- **תיקון קריטי ב-JavaScript:** נוסף רכיב חסר `await` ב־ `catalog.getModel()` — החזיר ערך מסוג `Promise` ולא `Model` אובייקט, וגרם לכשלים שקטים בהמשך

### אומתו
- כל דוגמאות Python פועלות בהצלחה מול שירות Foundry Local
- כל דוגמאות JavaScript פועלות בהצלחה (Node.js 18 ומעלה)
- C# הפרויקט נבנה ופועל ב-.NET 9.0 (תאימות קדימה להרכבת ה-SDK של net8.0)
- 29 קבצים שונו ואומתו ברחבי הסדנה

---

## אינדקס קבצים

| קובץ | עודכן לאחרונה | תיאור |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | קטלוג המודלים הורחב |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | תרגילים חדשים 7–10, טבלאות API מורחבות |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | תרגיל 4 חדש (ChatClient)נקודות עיקריות מעודכנות |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + אנגלית בריטית |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + אנגלית בריטית |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + אנגלית בריטית |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + אנגלית בריטית |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | תרשים Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + אנגלית בריטית |
| `labs/part10-custom-models.md` | 2026-03-11 | תרשים Mermaid, הסדנה הושלמה הועבר לחלק 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | מעבדה חדשה, תרשימי Mermaid, מקטע הסדנה הושלמה |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | חדש: דוגמת קריאה לכלים |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | חדש: דוגמת קריאה לכלים |
| `csharp/ToolCalling.cs` | 2026-03-10 | חדש: דוגמת קריאה לכלים |
| `csharp/Program.cs` | 2026-03-10 | נוספה `toolcall` פקודת CLI |
| `README.md` | 2026-03-10 | חלק 11, מבנה הפרויקט |
| `AGENTS.md` | 2026-03-10 | קריאה לכלים + מוסכמות ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | הוסרה בעיה שנפתרה #7, נותרו 6 בעיות פתוחות |
| `csharp/csharp.csproj` | 2026-03-11 | TFM חוצה פלטפורמות, WinML/הפניות מותנות ל-SDK הבסיסי |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM חוצה פלטפורמות, זיהוי RID אוטומטי |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM חוצה פלטפורמות, זיהוי RID אוטומטי |
| `csharp/BasicChat.cs` | 2026-03-11 | הוסר ניסיון ה-NPU/פתרון עוקף באמצעות catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | הוסר ניסיון ה-NPU/פתרון עוקף באמצעות catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | הוסר ניסיון ה-NPU/פתרון עוקף באמצעות catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | הוסר ניסיון ה-NPU/פתרון עוקף באמצעות catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | הוסר ניסיון ה-NPU/פתרון עוקף באמצעות catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | דוגמת ‎.csproj חוצת פלטפורמות |
| `AGENTS.md` | 2026-03-11 | עודכנו פרטי חבילות C# ופרטי TFM |
| `CHANGELOG.md` | 2026-03-11 | קובץ זה |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->