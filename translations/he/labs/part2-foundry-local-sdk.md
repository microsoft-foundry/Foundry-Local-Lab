![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 2: העמקה ב-SDK של Foundry Local

> **מטרה:** שימוש ב-SDK של Foundry Local כדי לגלות ולנהל מודלים מקומיים, ולהבין מתי להשתמש בשירות אינטרנט מקומי.

## סקירה כללית

בחלק 1 השתמשתם בממשק שורת הפקודה של Foundry Local (CLI) כדי לעיין במודלים. כעת תוכלו לבצע את אותן פעולות מתוך יישום באמצעות ערכת פיתוח תוכנה (SDK). חשבו על ה-SDK כרכיב ביישום שלכם שמכין מודל; לאחר מכן קוד הצ'אט שלכם יכול להשתמש בו כדי לענות על שאלות.

תכירו את מחזור החיים של מודל ב-Python, ב-JavaScript או ב-C#. בחרו שפה אחת והתקדמו בתרגילים בקצב שלכם. ה [תיעוד ה-SDK העדכני](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) הוא המקור המוסמך לתיעוד ה-API המלא.

## יעדי למידה

בסוף המעבדה תוכלו:

- להסביר את ההבדל בין CLI ל-SDK.
- לאתחל מנהל ולאתר מודלים בקטלוג שלו.
- לתאר את ההבדל בין הורדה, טעינה ופריקה של מודל.
- להסביר כינויים, וריאנטים של חומרה וספקי ביצוע.
- לבחור בין הסקה מקורית לבין שירות האינטרנט המקומי האופציונלי.

---

## דרישות מקדימות

השלימו את [חלק 1](part1-getting-started.md). בדוגמאות הסדנה השתמשו ב-Python 3.11–3.14, ב-Node.js 22 ואילך או ב-.NET 10 SDK. טווח הגרסאות של Python מביא בחשבון גם את התלות ב-Agent Framework, שבה משתמשים בתרגילים מאוחרים יותר.

ה-CLI שימושי לעיון בקטלוג, אבל ה-SDK העדכני אינו מחייב התקנה של ה-CLI במכשיר של משתמש הקצה של היישום. נדרשת גישה לאינטרנט לצורך הורדות ראשוניות של חבילות ומודלים, ולעיתים גם של ספקי ביצוע.

> **הערה:** פרויקט ה-C# של הסדנה מיועד ל-.NET 10, גרסת תמיכה ארוכת טווח. התמיכה ב-.NET 9 הסתיימה ב-10 בנובמבר 2026; ראו את [מחזור החיים של .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## מושג: SDK ו-CLI

שני הכלים מנהלים מודלים מקומיים, אך הם מיועדים לצרכים שונים. השתמשו ב-CLI באופן אינטראקטיבי; השתמשו ב-SDK כשהתוכנית שלכם צריכה לנהל מודלים בעצמה.

| משימה | CLI | SDK |
|------|-----|-----|
| גילוי מודלים | `foundry model list` | עיון בקטלוג של המנהל |
| הורדת מודל | `foundry model download <alias>` | הורדה באמצעות אובייקט מודל |
| בדיקת השרת | `foundry server status` | הפעלת שירות האינטרנט האופציונלי וקריאת כתובות ה-URL שלו |
| הרצת הסקה | פקודות CLI | הסקה מקורית בתוך התהליך או נקודת קצה מקומית תואמת OpenAI |

מישור **הבקרה** מכין את המודל: הוא מגלה, מוריד, טוען ופורק אותו. מישור **הנתונים** מטפל בהסקה: שליחת הנחיה וקבלת התשובה שנוצרה. הסקה מקורית אינה זקוקה לשרת HTTP; SDK חיצוני להסקה משתמש בשירות האינטרנט המקומי האופציונלי.

---

## תרגילי המעבדה

### תרגיל 1: התקנת ה-SDK

השתמשו בקובץ התלויות של פרויקט הסדנה, במקום לשלב קוד מגרסאות שונות של ה-SDK. בדקו את הקבצים בעותק המקומי שלכם כדי לראות אילו גרסאות הותקנו בפועל.

<details>
<summary><h3>🐍 Python</h3></summary>

מתיקיית השורש של המאגר, צרו סביבה וירטואלית והפעילו אותה:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב-macOS או ב-Linux, השתמשו ב:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

החבילה העדכנית היא `foundry-local-sdk`, והיא מיובאת בשם `foundry_local_sdk`. האתחול באמצעות הייבוא והבנאי הישנים שייך ל-SDK מדור קודם; ראו את `foundry_local` מדריך ההעברה [מדריך העברה](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

קובץ ה `package.json` של הסדנה מצמיד את הגרסה ל `foundry-local-sdk` 2.5.0. קוד המקור של JavaScript v2 נמצא תחת [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); התיקייה הישנה יותר `sdk/js` מתארת את המימוש מדור קודם. אל תשלבו דוגמאות מגרסאות ראשיות שונות של החבילה.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

בפרויקט חדש, תיעוד ה-SDK [העדכני](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) משתמש ב `Microsoft.AI.Foundry.Local`. הגדרות הפרויקט הספציפיות לפלטפורמה, מזהה סביבת הריצה ותלויות GPU אופציונליות של Linux חשובות: פעלו לפי התיעוד הזה ופרויקט שרת האינטרנט [הרשמי](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), במקום להעתיק טווח ישן של חבילת WinML. דף החבילה של [NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) מציג את הגרסאות שפורסמו.

> **הערה:** ייתכן שהגדרות הפרויקט של הדוגמה הרשמית עצמה מיועדות ל-.NET 9. בדקו את גרסת היעד והתאימו אותה למסגרת נתמכת לפני השימוש בפרויקט חדש; אמתו את התוצאה בפלטפורמה שלכם.

</details>

### תרגיל 2: עיון בקטלוג

קטלוג **של** מציג מודלים הזמינים ל-SDK; אין פירוש הדבר שכל המודלים הורדו. התחילו במדריך ההתחלה המהירה הקצר לשפה שלכם, בתיעוד ה-SDK [העדכני](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). הוא יוצר מנהל ומציג את המודלים בלי לטעון אף אחד מהם.

| שפה | אתחול וקטלוג |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, ואז `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, ואז `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, ואז `FoundryLocalManager.Instance.GetCatalogAsync()` ו `ListModelsAsync()` |

הגישה למופע היחיד של Python היא חלק מ-API Python העדכני. ב-JavaScript 2.5.0, השתמשו במנהל שמוחזר על ידי `create()` ושחררו אותו כשתסיימו.

<details>
<summary><h3>🐍 Python</h3></summary>

שמרו את הדוגמה הזו בשם `inspect_catalog.py` בתוך `python`, ואז הריצו `python inspect_catalog.py` מאותה תיקייה:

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

**תוצאה צפויה:** המספר ועד עשרה כינויים יוצגו. הצגה זו אינה מורידה מודל. המנהל נסגר גם אם ההצגה נכשלת.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

נסו את הדוגמה המלאה הזו ב-JavaScript 2.5.0 לאחר התקנת תלויות הסדנה. שמרו אותה בשם `inspect-catalog.mjs` בתוך `javascript`, ואז הריצו `node inspect-catalog.mjs`:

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

**תוצאה צפויה:** תראו את מספר הכינויים, את המזהה שנבחר, ואת המזהים והמטא-נתונים הזמינים של הווריאנטים של הכינוי הזה. המספר והשדות משתנים בהתאם למכשיר ולקטלוג. אם הכינוי הזה אינו מופיע, בחרו אחד מתוך `foundry model list`. בדיקת הקטלוג אינה מורידה את המודל. הדוגמה הזו פועלת לפי [API המודלים של JavaScript בגרסה זו](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) וסוגי [המטא-נתונים](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

ב [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), הוסיפו את הקטע הבא מיד אחרי `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

הריצו `dotnet run chat` מתוך `csharp`. **תוצאה צפויה:** המספר ועד עשרה כינויים יוצגו לפני שהדוגמה תמשיך להוריד ולטעון את המודל שנבחר. הקטע הזה הוא תוספת למתודה הקיימת, ולא תוכנית עצמאית.

</details>

כדי לבדוק מטא-נתונים במסלולים שונים, השתמשו ב `foundry model info phi-3.5-mini` וב `foundry model list --variants` בלי להסתמך על שדות מה-API הישן של `FoundryModelInfo` .

### תרגיל 3: הורדה, טעינה ופריקה

כעת עקבו אחר מסלולו של המודל. מטמון הוא **אחסון** בדיסק; טעינה מעבירה את המודל שנבחר לסביבת הריצה לצורך הסקה. פריקה משחררת אותו מהזיכרון, אך אינה מוחקת את ההורדה מהמטמון.

1. בחרו כינוי מתוך `foundry model list` או מתוך קטלוג ה-SDK. כינוי **הוא** שם קצר, למשל `phi-4-mini`, `phi-3.5-mini`, או `qwen2.5-0.5b`.
2. אחזרו את אובייקט המודל באמצעות `manager.catalog.get_model(alias)` ב-Python, `await manager.catalog.getModel(alias)` ב-JavaScript, או `await catalog.GetModelAsync(alias)` ב-C#.
3. ודאו שאחזור המודל הצליח. הורידו אותו אם צריך, ואז טענו אותו. לאחר השימוש, פרקו אותו ושחררו את המשאבים.

לדוגמה מלאה של צ'אט, עיינו בדוגמת הסדנה המתאימה: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), או [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). חלק 3 מנחה אתכם בהרצה. הדוגמאות של Python ו-JavaScript משתמשות ב `finally` לניקוי; דוגמת C# פורקת את המודל במסלול הרגיל, לכן הוסיפו ניקוי בטוח במקרה של שגיאה כשאתם מתאימים אותה.

| שלב | Python | JavaScript | C# |
|------|--------|------------|----|
| הורדה | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| טעינה | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| פריקה | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

אלה פעולות נפרדות על המודל שאחזרתם בשלב 2, ולא תוכניות עצמאיות. העותק שהורד נשאר במטמון לאחר הפריקה, כך שניתן להשתמש בו שוב בהרצה מאוחרת יותר.

נסו תחילה את מחזור החיים המלא באמצעות ה-CLI; החליפו את הכינוי אם הוא אינו זמין:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**תוצאה צפויה:** המודל שבמטמון ימשיך להופיע לאחר פריקתו. ההורדה הראשונה עשויה להימשך זמן מה. הפקודות האלה מנהלות את הדמון של ה-CLI; יישומי SDK מנהלים את סביבת הריצה שלהם בתוך התהליך, וייתכן שתהיה להם תצורה או תיקיית מטמון אחרת. אל תניחו שרשימת המודלים הטעונים של הדמון היא הרשימה של יישום ה-SDK. ראו את [תיעוד ה-CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

כדי לראות את אותו מחזור חיים דרך SDK, השתמשו בדוגמה המלאה של JavaScript בתרגיל 5 להלן. היא בודקת מודלים שבמטמון ומודלים טעונים באמצעות המנהל שלה, לפני הפעולה ואחריה.

> **טיפ:** הורדה ראשונה יכולה להימשך כמה דקות ולתפוס שטח דיסק רב. זמינות, גודל המודל ותאימות החומרה עשויים להשתנות, לכן בדקו בקטלוג העדכני במקום להסתמך על רשימה קבועה. פרויקט [המקור](https://github.com/microsoft/Foundry-Local) מתאר משפחות מודלים ובהן GPT-OSS, Qwen, DeepSeek, Mistral ו-Phi; לא כל מודל או וריאנט זמינים בכל מכשיר.

### תרגיל 4: הבנת וריאנטים וחומרה

וריאנט **הוא מודל שהוכן עבור סביבת ריצה או מכשיר מסוימים. ספק** ביצוע **מחבר את ההסקה לחומרה, כגון CPU, GPU או NPU. כינוי מאפשר ל-SDK לבחור וריאנט מתאים שזמין; הוא אינו מבטיח שימוש בהתקן מסוים או את הביצועים הטובים ביותר בכל תצורה.** (EP) מחבר את ההסקה לחומרה, כגון CPU, GPU או NPU. כינוי מאפשר ל-SDK לבחור וריאנט מתאים שזמין; הוא אינו מבטיח שימוש בהתקן מסוים או את הביצועים הטובים ביותר בכל תצורה.

הריצו את `foundry model list --variants` ואת `foundry model info <alias>` כדי לבדוק את האפשרויות הזמינות. למידע על מטא-נתונים ושיטות בחירה הייחודיים ל-SDK, עיינו בתיעוד של הגרסה המותקנת.

מטא-נתונים יכולים לעזור לכם להשוות בין המשימה של המודל, הגודל, הרישיון והווריאנטים הזמינים לפני ההורדה. בדקו את הפרטים האלה בקטלוג העדכני; מודל שמתאים לצ'אט אינו בהכרח מתאים לתמלול דיבור או להפעלת כלים.

המדריך העדכני ל [שילוב הסקה](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) כולל בדוגמאות שלו רישום של ספקי ביצוע. התמיכה בחומרה וההגדרה שונות בין פלטפורמות וגרסאות חבילה. אל תניחו שנדרשת חבילת WinML נפרדת או שספק NPU מסוים זמין: בדקו את תצורת הפרויקט הרשמית ואת הספקים הזמינים במכשיר שלכם.

### תרגיל 5: הסקה מקורית או HTTP מקומי?

הסקה מקורית רצה בתהליך היישום. זו נקודת התחלה שימושית כשהמודל נחוץ רק ליישום הזה. מדריך הצ'אט [המקורי](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) מספק דוגמאות מלאות ועדכניות לכל שפה.

שירות האינטרנט המקומי חושף נקודת קצה REST תואמת OpenAI. השתמשו בו כש-SDK של OpenAI או לקוח HTTP אחר צריך לקרוא למודל. הפעילו את השירות לפני קריאת כתובת ה-URL שהוקצתה לו, והוסיפו `/v1` עבור לקוח OpenAI כפי שמוצג בחלק 3. יציאה שמוקצית באופן דינמי מונעת הנחה שיציאה קבועה פנויה.

> **הערה:** ב-SDK JavaScript 2.5.0 משתמשים ב `ChatSession` עבור הדוגמה המקורית להלן. השימוש הישן יותר הישיר ב `ChatClient` הוצא משימוש, ופורמט התשובה שלו שונה. ראו את [מדריך הצ'אט המקורי](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

נסו יחד הזרמה מקורית ובדיקת מחזור החיים של ה-SDK. שמרו את הדוגמה המלאה הזו של JavaScript 2.5.0 בשם `native-lifecycle.mjs` בתוך `javascript` והריצו `node native-lifecycle.mjs`:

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

**תוצאה צפויה:** הטקסט מתקבל במקטעים. לאחר הפריקה, המודל כבר אינו מופיע כטעון אצל מנהל זה, אך הוא נשאר במטמון. ייתכן שגם מודלים אחרים יופיעו ברשימות. דוגמה זו אינה מפעילה את שירות האינטרנט. אם המכשיר שלכם זקוק להגדרה נוספת של ספק ביצוע, עיינו ב [מדריך השילוב הרשמי](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **פתרון בעיות:** יצירה מקורית עשויה לדרוש זיכרון רב עבור מטמון ההקשר של המודל. אם ההקצאה נכשלת, סגרו יישומים אחרים שצורכים זיכרון רב או נסו מודל קטן יותר, כגון `qwen2.5-0.5b`, באמצעות שינוי הכינוי. התוצאות ודרישות הזיכרון משתנות בהתאם למודל ולמכשיר.

לומדי Python ו־C# יכולים לעיין בדוגמאות המלאות ב [מדריך הצ'אט המקורי](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), ואז להשוות את התוצאות לדוגמת ה-HTTP שלהם מחלק 3.

### תרגיל 6: בדיקת גרסאות מודל ועדכוני קטלוג

קטלוג המודלים הזמינים משתנה עם הזמן. בתרגיל הקטלוג של JavaScript 2.5.0, הוסיפו את הקטע הבא לאחר קבלת `model` כדי להשוות את הגרסה שנבחרה לגרסה התואמת העדכנית ביותר בקטלוג:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**תוצאה צפויה:** המזהים עשויים להיות זהים או שונים. הבדיקה הזו בוחנת את המטא-נתונים של הקטלוג ב-SDK; היא אינה מאלצת רענון, הורדה, טעינה או שדרוג של מודל. לפני בחירת גרסה אחרת, בדקו את הגרסה, הגודל, הרישיון והתאימות לחומרה. השיטה מתועדת ב [מקור הקטלוג לפי גרסה](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

הדוגמאות הישנות ב-Python `refresh_catalog()`, `is_model_upgradeable()`, וכן `upgrade_model()` הדוגמאות שייכות ל-API מדור קודם. לפני ניסיון לבצע רענון או שדרוג מפורשים, בדקו את ה [תיעוד העדכני](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ואת מדריך ההעברה של הגרסה המותקנת; המעבדה הזו אינה טוענת שקיימת פעולה ציבורית מקבילה ללא API מאומת.

### תרגיל 7: השוואה בין מודל הסקה

נסו כינוי נוסף של מודל צ'אט שזמין במכשיר שלכם. אם הקטלוג מציע את `phi-4-mini-reasoning` עבור החומרה שלכם, השוו אותו למודל צ'אט זמין אחר באמצעות אותה שאלת מתמטיקה. כרטיס המודל של Microsoft [כרטיס המודל](https://huggingface.co/microsoft/Phi-4-mini-reasoning) מתאר את ההתמקדות שלו בהסקה מתמטית.

לדוגמה, לאחר בדיקת הכינויים ב `foundry model list`, הריצו בנפרד את הקטע הבא:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**תוצאה צפויה:** השוו את התשובות ל-391, ושימו לב לזמן התגובה ולאורך הפלט. ייתכן שהמודלים יספקו תשובות שונות או שגויות. מודל הסקה עשוי לכלול סמנים ייחודיים למודל; אל תניחו שכל המודלים חושפים תהליכי הסקה או משתמשים באותן תגיות. אם כינוי מודל ההסקה אינו זמין, השוו במקום זאת בין שני מודלי צ'אט זמינים.

אם מודל לא נמצא או לא נטען, הציגו שוב את הקטלוג ונסו גרסה תואמת. בדקו את [תיעוד ה-CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ואת תיעוד ה-SDK עבור הגרסה המותקנת שלכם לפני שינוי הגדרות החומרה.

---

## נקודות עיקריות

| מושג | מה למדתם |
|---------|------------------|
| קטלוג ומטמון | המודלים הזמינים והמודלים שהורדו מופיעים ברשימות שונות. |
| מחזור חיים | גילוי → הורדה → טעינה → שימוש → פריקה. |
| כינויים | שמות קצרים עוזרים לבחור גרסה זמינה שמתאימה לחומרה. |
| מקורי ו-REST | הסקה בתוך התהליך אינה דורשת שירות אינטרנט; לקוחות תואמי OpenAI משתמשים בנקודת הקצה המקומית האופציונלית. |
| גרסאות | לדורות שונים של SDK יש ממשקי API שונים; השתמשו בדוגמאות התואמות לחבילה המותקנת שלכם. |

## משאבים

- [תיעוד SDK עדכני](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [מדריך העברה של SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [שילוב SDK להסקה](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [השלמות צ'אט מקוריות](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## הצעדים הבאים

המשיכו אל [חלק 3: שימוש ב-SDK עם OpenAI](part3-sdk-and-apis.md) כדי לחבר לקוח OpenAI למודל מקומי.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->