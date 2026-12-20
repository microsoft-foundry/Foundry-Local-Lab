![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 6: תהליכי עבודה מרובי סוכנים

> **מטרה:** לחבר סוכנים ייעודיים לתהליך עבודה מקומי ורציף, ולהבין כיצד מידע עובר ביניהם.

## למה ריבוי סוכנים?

בחלק 5 נתתם לסוכן אחד תפקיד. תהליך עבודה מרובה סוכנים מחלק משימה גדולה יותר לתפקידים קטנים יותר: למשל, סוכן אחד מציע הערות, אחר כותב טיוטה, ושלישי עורך ביקורת.

ההפרדה הזו מקלה על בדיקת כל שלב, אך אינה הופכת את התוצאות לאמינות באופן אוטומטי. כל סוכן עלול לחזור על שגיאות או להוסיף שגיאות, לכן יש לאמת טענות חשובות מול מקורות אמינים.

![תהליך עבודה מרובה סוכנים](../../../translated_images/he/part6-multi-agent-flow.8814fb729ce55c93.webp)

| תבנית | תיאור |
|---------|-------------|
| רציף | הפלט של שלב אחד הופך לקלט של השלב הבא. |
| לולאת משוב | משוב של מעריך מוביל לתיקון, בכפוף לכלל עצירה. |
| מודל משותף | הסוכנים משתמשים באותו מודל מקומי או באותה נקודת קצה, אך בהנחיות שונות. אין פירוש הדבר שהיסטוריית השיחות שלהם משותפת באופן אוטומטי. |
| העברה מובנית | מבנה שעבר אימות, כגון אובייקט JSON, יכול להקל על עיבוד הפלטים. |

---

## תרגילים

### תרגיל 1 - הרצת צינור העיבוד מרובה הסוכנים

הדוגמאות משתמשות ברצף חוקר → כותב → עורך. בחרו שפה והריצו את הדוגמה המלאה מתיקיית השורש של המאגר. הורדות ראשוניות של המודל וספק ההרצה עשויות להימשך זמן.

<details>
<summary><strong>🐍 Python</strong></summary>

עם Python 3.11–3.14, הגדירו את סביבת הסדנה:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

ב-macOS או ב-Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

קראו את [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). הוא יוצר שלושה אובייקטים של Agent Framework `Agent` באמצעות `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

קראו את [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). הוא משתמש בשלושה מופעים של `ChatAgent`, שנכתבו ידנית כחלק מהדוגמה, ולא ב-Microsoft Agent Framework. המופעים חולקים לקוח OpenAI שמצביע לשירות המקומי; מעטפת מרובת סוכנים זו אינה שומרת היסטוריית שיחות.

השתמשו ב-Node.js 22 ואילך, כפי שמצוין ב- `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

קראו את [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). הוא משתמש ב- `AsAIAgent()` כדי ליצור שלושה סוכני Agent Framework מלקוח OpenAI מקומי אחד לצ'אט. הפרויקט מיועד ל-.NET 10.

</details>

**תוצאה צפויה:** התוכנית מדפיסה הערות מחקר, טיוטה ופסק דין עריכתי. דוגמת Python משתמשת ב- `phi-4-mini`; דוגמאות JavaScript ו-C# משתמשות ב- `phi-3.5-mini`. הפלט וזמינות המודלים משתנים. בחרו כינוי צ'אט זמין אחר במידת הצורך.

### תרגיל 2 - מעקב אחר העברת הנתונים

מצאו את שלוש הקריאות האלה בדוגמה שלכם ועקבו אחר הנתונים:

1. ה- **חוקר** מקבל את הנושא ומפיק הערות.
2. ה- **כותב** מקבל את ההערות האלה וכותב טיוטת מאמר.
3. ה- **עורך** מקבל הן את ההערות והן את הטיוטה, ומפיק פסק דין.

ב-Python וב-JavaScript, העברת הנתונים משתמשת בתוצאה של השלב הקודם, ב- `.text`; ב-C# משלב את אובייקטי התגובה שהוחזרו בהנחיה הבאה. הקוד קורא לכל סוכן במפורש לפי הסדר. אף ש-Python ו-C# משתמשים בסוכני Agent Framework **סוכנים**, אף אחת משלוש הדוגמאות האלה אינה בונה תהליך עבודה של Agent Framework: הרצף ממומש בקוד היישום שנכתב ידנית.

**תוצאה צפויה:** אתם יכולים לזהות בדיוק איזה טקסט כל סוכן מקבל. לסוכן החוקר אין בדוגמאות האלה כלי לחיפוש באינטרנט: ה״מחקר״ שלו נוצר מתוך הידע הקיים של המודל ואינו ראיות מאומתות. העורך יכול להשוות בין הטיוטה להערות, אך אינו יכול לקבוע באופן עצמאי שההערות נכונות.

> **טיפ:** פסק דין מסוג `ACCEPT` או `REVISE` הוא רק טקסט שנוצר כאן. הדוגמאות מדפיסות אותו; הן אינן מנתחות אותו, מנסות שוב או אוכפות כללי פרסום.

### תרגיל 3 - הוספת סוכן רביעי

הרחיבו עותק של הדוגמה שבחרתם באמצעות הוספת כותב כותרות אחרי הקריאה לעורך. הנחו אותו להציע שלוש כותרות שונות והעבירו לו את הטיוטה. השתמשו בדפוס הבנייה של הסוכנים הקיימים: ב-Python `Agent(client=client, ...)`, ב-JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, או ב-C# `chatClient.AsAIAgent(...)`.

הכניסו את הדוגמה המתאימה אחרי הדפסת פסק הדין של העורך, אך לפני הניקוי. קטעי הקוד האלה משתמשים במשתנים שכבר נוצרו בדוגמאות; הם אינם תוכניות עצמאיות.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

השאירו את קטע הקוד בתוך בלוק ה- `try` הקיים, כדי שהלקוח יישאר פתוח.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**תוצאה צפויה:** השלב החדש מדפיס הצעות לכותרות המבוססות על הטיוטה. ברצף הקיים, השלב הזה מופעל ללא קשר לפסק הדין של העורך. אם תרצו להפעיל אותו רק לאחר אישור, ממשו את ההחלטה הזו במפורש ואמתו אותה, במקום להניח שאפשר לסמוך על פסק דין טקסטואלי.

במקום זאת, תוכלו להוסיף ״בודק עובדות״ שישווה טענות להערות שסופקו. תארו אותו כ- **בודק עקביות** אלא אם יש לו גישה למקורות עצמאיים ואמינים.

### תרגיל 4 - תכנון תהליך עבודה

בחרו תחום ותארו את הקלטים והפלטים של כל תפקיד לפני כתיבת קוד:

| תחום | רצף לדוגמה |
|--------|------------------|
| סקירת קוד | מנתח → מבקר → מסכם |
| תמיכת לקוחות | מסווג → משיב → בודק איכות |
| חינוך | יוצר חידונים → משיב → בודק |
| ניתוח נתונים | מפרש → מנתח → מדווח |

1. הגדירו שלושה תפקידים ואת ההנחיות שלהם.
2. החליטו איזה מידע מועבר לכל שלב ומה קורה אם חסרה תשובה.
3. ממשו גרסה רציפה באמצעות הדוגמה לשפה שלכם.
4. אפשר להוסיף לולאת תיקון עם מספר ניסיונות מרבי ותוצאה ברורה במקרה שמגיעים למגבלה.

**תוצאה צפויה:** אתם יכולים להסביר את סדר הקריאות, את ההקשר שמקבל כל תפקיד ואת הנקודה שבה תהליך העבודה נעצר. הוספת לולאת משוב היא הרחבה, ולא תכונה שכבר קיימת בדוגמה.

---

## דפוסי תזמור

### צינור עיבוד רציף

![צינור עיבוד רציף](../../../translated_images/he/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

בצינור עיבוד רציף כל שלב מופעל אחרי השלב הקודם. קל לנפות בו שגיאות, כי אפשר לבדוק כל העברת נתונים.

### לולאת משוב

![לולאת משוב](../../../translated_images/he/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

מבקר יכול לבקש ניסיון נוסף. ממשו החלטה מפורשת, הגבלת ניסיונות וטיפול בשגיאות; פסק הדין של המודל לבדו אינו מנגנון בקרה אמין.

### הקשר משותף

![הקשר משותף](../../../translated_images/he/part6-shared-context.63704188ab4995e4.webp)

לקוח או מודל משותף חוסכים בהגדרה, אך אינם משתפים כשלעצמם את היסטוריית השיחות. הדוגמאות מעבירות את ההערות והטיוטה במפורש בהנחיות. בצינורות עיבוד גדולים יותר, [תזמור רציף של Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) מספק בוני תהליכי עבודה; העברות השיחות בו שונות מההנחיות שנכתבו ידנית כאן, לכן עיינו במדריך במקום להניח שההתנהגות זהה.

---

## נקודות עיקריות

| מושג | מה למדתם |
|---------|-----------------|
| התמחות | ההנחיות מעניקות לכל סוכן תפקיד ייחודי. |
| העברת נתונים | קוד היישום מעביר פלטים נבחרים לשלבים הבאים. |
| תזמור | הדוגמאות קוראות לסוכנים ברצף; הן אינן משתמשות בבונה תהליכי עבודה של מסגרת. |
| אימות | מחקר שנוצר ופסקי דין עריכתיים מחייבים בדיקה עצמאית. |
| משוב | יש לממש ניסיונות חוזרים ותנאי עצירה במפורש. |

## משאבים

- [שילוב Foundry Local עם Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [שילוב OpenAI עם Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [תזמור רציף](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## השלבים הבאים

המשיכו אל [חלק 7: הכותב היצירתי Zava](part7-zava-creative-writer.md) כדי להכיר יישום מרובה סוכנים גדול יותר.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->