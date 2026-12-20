![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 3: שימוש ב־Foundry Local SDK עם OpenAI

> **מטרה:** התחברו למודל מקומי וצפו בתגובה זורמת.

## סקירה כללית

בחלק 2 גיליתם כיצד Foundry Local SDK מכין מודל. במעבדה זו תשאלו אותו שאלה באמצעות הפעלה מקורית או לקוח תואם OpenAI.

ערכת ה־SDK מנהלת את **מישור הבקרה**: איתור המודל, הורדתו וטעינתו. עבור **מישור הנתונים**, לקוח OpenAI יכול לשלוח בקשת צ׳אט לשירות האינטרנט המקומי האופציונלי, בעוד שהפעלה מקורית פועלת בתוך התהליך. בחרו ב־Python, JavaScript או C#.

![ארכיטקטורת SDK](../../../translated_images/he/part3-sdk-architecture.9925e51f20a277e5.webp)

## יעדי למידה

בסוף המעבדה תוכלו:

- להכין מודל באמצעות Foundry Local SDK.
- לתאר את שירות האינטרנט האופציונלי ואת כתובת ה־URL המקומית שלו.
- לשלוח בקשת השלמת צ׳אט באמצעות הפעלה מקורית או לקוח SDK של OpenAI.
- להסביר במה שונה הזרמת תגובה מקבלת תגובה מלאה.
- להשוות בין צ׳אט מקורי בתוך התהליך לבין HTTP תואם OpenAI.

---

## דרישות מוקדמות

השלימו את [חלק 1](part1-getting-started.md) ואת [חלק 2](part2-foundry-local-sdk.md). התקינו Python 3.11–3.14, ‏Node.js 22 ואילך, או את ‎.NET 10 SDK עבור המסלול שבחרתם. טווח גרסאות Python מתאים גם לתלות Agent Framework שבדרישות הסדנה.

פרויקט C# מיועד ל־‎.NET 10. ראו את מחזור החיים של [.NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

נדרשת גישה לאינטרנט להורדת החבילות והמודלים הראשונים. זמינות המודלים ותמיכת החומרה משתנות; השתמשו ב `foundry model list` כדי לראות אילו כינויים זמינים במכשיר שלכם.

---

## תרגילי המעבדה

### תרגיל 1: הגדרת הסביבה

השתמשו בקובץ המניפסט של התלויות המצורף לדוגמה שבחרתם. כך הגרסה המותקנת של ה־API והדוגמה תואמות זו לזו, במקום לערבב בין דורות שונים של SDK.

<details>
<summary><b>🐍 Python</b></summary>

מתיקיית השורש של המאגר, צרו והפעילו סביבה וירטואלית:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

ב־macOS או Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

חבילת Foundry הנוכחית היא `foundry-local-sdk`, המיובאת בשם `foundry_local_sdk`; `openai` מספקת את הלקוח. ה־API הישן של `foundry_local` וה־API של `FoundryLocalManager(alias)` הם ממשקי API מדור קודם. עיינו ב [מדריך ההעברה](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

הפרויקט מתקין את `foundry-local-sdk` ואת `openai`. ה `package.json` קובע את גרסת ה־SDK: בדקו אותו לפני שימוש בדוגמה מגרסה אחרת.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

הפרויקט משתמש בחבילות NuGet של Foundry Local ושל OpenAI. עבור פרויקט חדש, השתמשו ב [בהגדרת הפרויקט העדכנית של ה־SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ובהנחיות לספקי ביצוע ספציפיים לפלטפורמה. קובצי פרויקט ישנים שמפנים לחבילת `0.9.x` WinML הם מדור קודם; אל תשלבו את ההגדרות שלהם עם הוראות עדכניות של ה־SDK בלי לבצע העברה.

</details>

### תרגיל 2: הרצת השלמת צ׳אט זורמת

פתחו את הדוגמה המלאה למסלול שלכם ועקבו אחר השלבים הבאים לפני הרצתה:

1. **אתחלו את המנהל** וקבלו מודל לפי כינוי מהקטלוג שלו.
2. **הורידו וטענו את המודל** כדי שיהיה מוכן להסקה.
3. **בחרו את נתיב הבקשה:** Python ו־C# משתמשים בשירות האינטרנט המקומי ובלקוח OpenAI. JavaScript יוצר הפעלה מקורית `ChatSession`, ולכן אינו מפעיל את שירות האינטרנט.
4. **שלחו בקשת השלמת צ׳אט** באמצעות המודל שנטען. הדפיסו כל מקטע טקסט כשהוא מגיע, ולאחר מכן נקו את המשאבים.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

קראו את [`foundry-local.py`](../../../python/foundry-local.py), ולאחר מכן הריצו אותו מתיקיית `python` :

```bash
python foundry-local.py
```

חפשו את `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, את `model.download()` / `model.load()`ואת `manager.start_web_service()`. לאחר `manager.urls[0]`, הדוגמה בונה את כתובת הבסיס של OpenAI מתוך

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

קראו את [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), ולאחר מכן הריצו אותו מתיקיית `javascript` :

```bash
node foundry-local.mjs
```

ערך ההחזרה של `FoundryLocalManager.create()`הוא המנהל. הדוגמה משיגה וטוענת מודל באמצעות `manager.catalog`, ולאחר מכן יוצרת `ChatSession` ואת `Request`. לולאת ה `for await` מדפיסה פריטי טקסט מתוך `processStreamingRequest()`. ההפעלה, המודל והמנהל מנוקים ב `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

קראו את [`BasicChat.cs`](../../../csharp/BasicChat.cs). הנתב של המאגר מריץ את הדוגמה הזו מתיקיית `csharp` :

```bash
dotnet run chat
```

עקבו אחר `CreateAsync`, חיפוש בקטלוג, הורדה וטעינה, ולאחר מכן קריאת OpenAI `ChatClient` . לדוגמה עדכנית נוספת, עיינו ב [דוגמת C# הרשמית של שרת האינטרנט](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

אתם אמורים לראות תגובה לשאלה על יחס הזהב. הניסוח המדויק משתנה. בהרצה הראשונה, הורדת מודל או ספקי ביצוע עלולה להימשך זמן; אם כינוי אינו זמין, בחרו מודל צ׳אט אחר מהקטלוג.

> **פתרון בעיות:** אם לקוח OpenAI אינו מצליח להתחבר, בדקו ששירות האינטרנט הופעל לפני קריאת כתובת ה־URL שלו ושהלקוח משתמש בכתובת זו עם `/v1`. אל תחליפו אותה ביציאה משוערת. להשוואה מול הוראות ההתקנה ורישום הספקים העדכניות, עיינו ב [דוגמאות השילוב הרשמיות](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

ב־Windows, אם פלט Python מנותב מחדש גורם להעלאת `UnicodeEncodeError`, הגדירו את `$env:PYTHONIOENCODING = "utf-8"` ב־PowerShell לפני הרצת הדוגמה. תגובות המודל עשויות לכלול תווים שאינם נתמכים בקידוד ברירת המחדל של המסוף.

### תרגיל 3: ניסוי עם הנחיות

לאחר שהדוגמה פועלת, שנו דבר אחד בכל פעם והשוו בין התוצאות:

1. שנו את שאלת המשתמש. איזה מידע נדרש למודל כדי לענות עליה?
2. הוסיפו הודעת מערכת המתארת את תפקיד העוזר, והשאירו את שאלת המשתמש ללא שינוי.
3. נסו השלמה שאינה זורמת: הלקוח מחזיר את התשובה המלאה במקום להדפיס מקטעים כשהם מגיעים. פעלו לפי [מדריך השילוב](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) עבור השפה וה־SDK המותקן שלכם.
4. שנו את הכינוי למודל צ׳אט זמין אחר. השוו בין זמני התגובה והאיכות, ולא רק בין גדלי ההורדה.

כינוי הוא השם הקצר המשמש לחיפוש בקטלוג; `model.id` מזהה את הגרסה שנבחרה. לקוחות HTTP משתמשים במזהה הזה בבקשות שלהם, ואילו ההפעלה המקורית של JavaScript נוצרת מאובייקט המודל.

### תרגיל 4: התנסות בצ׳אט מקורי

דוגמאות Python ו־C# שלמעלה משתמשות בנקודת קצה מקומית של HTTP. דוגמת JavaScript משתמשת בצ׳אט מקורי, שפועל בתוך התהליך ואינו מחייב להפעיל את נקודת הקצה הזו. אפשרות זו שימושית כאשר היישום שלכם אינו זקוק ללקוח HTTP חיצוני.

ממשקי ה־API שונים בין דורות ה־SDK. חבילת JavaScript 2.5.0 תומכת ב `ChatSession`; השימוש הישיר הישן יותר ב־ `ChatClient` הוצא משימוש. ה [מדריך הצ׳אט המקורי](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) מציג הפעלות מקוריות. השתמשו בדוגמה המלאה ובגרסאות התלויות השייכות ל־API שבחרתם.

---

## נקודות עיקריות

| מושג | מה למדתם |
|---------|------------------|
| מישור הבקרה | Foundry Local מכין ומנהל את המודל. |
| מישור הנתונים | לקוח ההסקה שולח הנחיה ומקבל תשובה. |
| נקודת קצה דינמית | קראו את כתובת ה־URL של השירות לאחר הפעלתו והשתמשו בה עם `/v1`. |
| הזרמה | התגובה מגיעה במקטעים במקום כהודעה מלאה אחת. |
| תאימות | Foundry Local תומך בממשקים תואמי OpenAI; תכונות ומודלים ספציפיים עשויים להיות שונים. |
| צ׳אט מקורי | הסקה בתוך התהליך היא חלופה לשימוש בלקוח HTTP מקומי. |

## משאבים

- [הפניה עדכנית ל־SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [מדריך העברת SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [שילוב הסקה תואם OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [השלמות צ׳אט מקוריות](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## השלבים הבאים

המשיכו אל [חלק 4: בניית יישום RAG](part4-rag-fundamentals.md) כדי ללמוד כיצד לבסס את תשובותיו של מודל מקומי על המסמכים שלכם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->