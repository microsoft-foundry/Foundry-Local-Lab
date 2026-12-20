![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 5: בניית סוכני AI באמצעות Agent Framework

> **מטרה:** לבנות סוכן עם הוראות ותפקיד מוגדר, המופעל באמצעות מודל מקומי של Foundry Local.

## מהו סוכן AI?

בחלק 3 שלחתם הנחיה למודל. סוכן מוסיף למודל הזה הוראות ואמצעי לביצוע משימות: לדוגמה, אפשר לבקש ממנו לפעול כמבקר קוד מועיל. סוכנים מסוימים יכולים גם להשתמש בכלים או לשמור היסטוריית שיחה, אך יש להגדיר את היכולות האלה; המילה „סוכן” כשלעצמה אינה מבטיחה שהן זמינות.

במעבדה הזו תפעילו סוכן, תשנו את תפקידו ותבדקו כיצד להעביר הקשר בין תורות שיחה. המודל עדיין מייצר את התשובה, לכן בדקו תוצאות חשובות.

![תבנית ChatAgent](../../../translated_images/he/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) מספק הפשטות של סוכנים עבור ספקי מודלים שונים. ב-Python משתמשים באינטגרציה שלו עם Foundry Local. C# עוטף לקוח צ'אט גנרי התואם ל-OpenAI ומפנה אותו לשירות המקומי; מדריך האינטגרציה של המסגרת עבור [Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) אינו כולל כרגע ספק .NET מובנה. לעומת זאת, בדוגמה של JavaScript ממומש רכיב קטן **ידני** `ChatAgent` סביב לקוח OpenAI; זו אינה אינטגרציה של Agent Framework.

| מושג | בסדנה הזו |
|---------|------------------|
| לקוח | מחבר את הסוכן למודל מקומי. |
| הוראות | מתארות את התפקיד ואת ההתנהגות הרצויה. |
| הרצה | שולחת משימה ומקבלת תגובה. |
| הפעלה או היסטוריה | מעבירות תורות קודמים כשמשתמשים בהן שוב במפורש. |

---

## תרגילים

### תרגיל 1 - הבנת תבנית הסוכן

סוכן משלב לקוח מודל עם הוראות ועם הפעלה. הוראות שונות מהודעת המשתמש: הן מתארות את התפקיד המתמשך של הסוכן, ואילו הודעת המשתמש נותנת לו משימה להרצה הנוכחית.

חשבו על מבקר קוד. ההוראות שלו עשויות לבקש משוב בונה; הודעת המשתמש מספקת את הקוד לבדיקה. כיצד עשויה התשובה להשתנות אם ההוראות היו מבקשות במקום זאת תקציר קצר?

### תרגיל 2 - הרצת הדוגמה של סוכן יחיד

בחרו שפה אחת. בהרצה הראשונה ייתכן שיורדו מודל וספקי ביצוע, לכן הקצו לכך זמן ונפח אחסון. בדוגמאות נעשה שימוש בכינויים שונים: ב-Python משתמשים ב- `phi-4-mini`; ב-JavaScript וב-C# משתמשים ב- `phi-3.5-mini`. אם הכינוי אינו זמין, בחרו מודל צ'אט תואם מתוך `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

השתמשו ב-Python 3.11–3.14. משורש המאגר, הגדירו את סביבת הסדנה:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

ב-macOS או ב-Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

עיינו בקובץ [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). הוא מייבא את `Agent` מתוך `agent_framework` ואת `FoundryLocalClient` מתוך `agent_framework.foundry`, יוצר את `FoundryLocalClient(model=alias)`, ומעביר אותו אל `Agent(client=client, ...)`. הוא מדפיס את `result.text`, ואז משתמש ב- `agent.run(..., stream=True)` לתגובה בזרימה. הלקוח מכין את המודל ואת שירות ה-HTTP המקומי; הדוגמה סוגרת את הלקוח ואת המנהל בעת הכיבוי. עיינו ב- [אינטגרציה הרשמית של Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

השתמשו ב-Node.js 22 ואילך. עיינו בקובץ [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` מחזירה את המנהל, שמפעיל את שירות האינטרנט. הדוגמה טוענת את המודל ובונה לקוח OpenAI באמצעות כתובת ה-URL שהתגלתה יחד עם `/v1`. הרכיב שלה `ChatAgent` שולח את ההוראות, את ההיסטוריה השמורה ואת הודעת המשתמש; הוא שומר כל תור במערך שנמצא בזיכרון.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

עיינו בקובץ [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). הדוגמה מכינה ספקי ביצוע ומודל, מפעילה שירות מקומי ויוצרת לקוח OpenAI `ChatClient` שמכוון לכתובת ה-URL שהתגלתה עבורו. `AsAIAgent()` עוטף את הלקוח הזה כסוכן של Agent Framework `AIAgent`. `RunAsync()` מחזירה תגובה; `RunStreamingAsync()` מניבה עדכונים. הפרויקט מיועד ל-.NET 10 ומפנה אל `Microsoft.Agents.AI.OpenAI` 1.28.0. עבור גרסאות חדשות יותר, בדקו את [הערות הגרסה של Agent Framework](https://github.com/microsoft/agent-framework/releases) ואת [האינטגרציה הרשמית של OpenAI](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**תוצאה צפויה:** ב-Python וב-C# מודפסות בדיחה מלאה ותגובה בזרימה. בדוגמת JavaScript מודפסת תגובה מלאה אחת. הניסוח משתנה בהתאם למודל ולהרצה.

> **פתרון בעיות:** אם המודל לא נמצא או לא נטען, בדקו את הכינויים הזמינים ואת החומרה בחלקים 1–2. בדקו את גרסאות התלויות במניפסט של הפרויקט שבחרתם במקום לערבב דוגמאות מערכות SDK ישנות יותר.

### תרגיל 3 - שינוי האישיות

ההוראות עוזרות לעצב את תגובת הסוכן. נסו אחד מהתפקידים הבאים על ידי החלפת טקסט ה- `instructions` בדוגמה שבחרתם:

| אישיות | דוגמה להוראות |
|---------|----------------------|
| מבקר קוד | „תנו משוב בונה על קריאות הקוד ועל נכונותו.” |
| מדריך טיולים | „הציעו פעילויות למבקרים והסבירו בקצרה כל בחירה.” |
| מורה סוקרטי | „הנחו את הלומד באמצעות שאלות במקום לתת מיד את התשובה.” |
| כותב טכני | „הסבירו רעיונות טכניים בבירור והוסיפו דוגמה קצרה.” |

1. שנו את הנחיית המשתמש כך שתתאים לתפקיד.
2. הריצו שוב את הדוגמה והשוו את התשובה למקורית.
3. הפכו את ההוראות למפורטות יותר ונסו פעם נוספת.

**תוצאה צפויה:** התגובה אמורה לשקף את התפקיד החדש, אף שהוראה אינה מבטיחה פלט נכון או תואם.

### תרגיל 4 - העברת הקשר בין תורות שיחה

הוראות של סוכן אינן גורמות אוטומטית לכך ששיחות נפרדות ישתפו שיחה אחת. אובייקט **הפעלה** שומר הקשר של שיחה; השתמשו בו שוב עבור שתי הקריאות. בדוגמאות של סוכן יחיד בסדנה עבור Python ו-C# לא מועברת הפעלה משותפת, לכן אין להציג את שתי הקריאות שלהן כהדגמה של זיכרון. בתרגיל הזה, שנו את הוראות הסוכן ל„אתה עוזר מועיל” לפני החלפת הקריאות.

בדוגמת Python, לאחר יצירת `agent`, החליפו את מקטעי ההדגמה של תגובה שאינה בזרימה ושל תגובה בזרימה בתוך `try` בקטע הבא:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

בדוגמת C# , לאחר יצירת `joker`, החליפו את הקוד שמתחיל ב- `var prompt` ומסתיים בפלט בזרימה בקטע הבא:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

אלה תוספות בתוך מתודות הדוגמה הקיימות, ולא קבצים עצמאיים. בדוגמת JavaScript, הדוגמה של סוכן יחיד כבר שומרת את `this.history`. החליפו את הקריאה הקיימת ל- `agent.run()` ואת פקודת ההדפסה, לפני הניקוי, בקטע הבא:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

שתי הקריאות משתמשות באותו מופע של הסוכן. ההיסטוריה שלו נשמרת בזיכרון בלבד ואובדת עם סיום התהליך.

**תוצאה צפויה:** התשובה השנייה עשויה להשתמש בשם מהתור הראשון. אם לא, בדקו את ההודעות או את ההפעלה ונסו שוב; התשובות שנוצרות אינן דטרמיניסטיות. עיינו ב- [שיחות וזיכרון ב-Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### תרגיל 5 - בקשת פלט מובנה

בקשו מהסוכן להחזיר אובייקט JSON עם השדות `sentiment` ו- `summary` עבור משפט קצר. תרגיל Python הבא מבוסס על דוגמת הסוכן היחיד הקיימת: הוסיפו את `import json` ליד הייבואים, שנו את הוראות הסוכן ל- `Return only JSON with string fields sentiment and summary.`, והחליפו את קריאות ההדגמה בתוך `try` בקטע הבא:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

ב-JavaScript או ב-C#, בצעו את אותו שינוי בהוראות והשתמשו בטקסט המוחזר מהדוגמה עם `JSON.parse` או `System.Text.Json.JsonDocument.Parse`, בהתאמה. טפלו בשגיאות ניתוח ובדקו ששני השדות קיימים ומכילים מחרוזות לפני השימוש בהם. הריצו את הדוגמה כמה פעמים והשוו את התגובות הגולמיות אם האימות נכשל.

**תוצאה צפויה:** ייתכן שתקבלו אובייקט JSON שימושי, אך הוראות לבדן אינן אוכפות סכימה ואינן מבטיחות תגובה תקינה. לעולם אל תתייחסו לרמת הביטחון שהמודל מדווח עליה בעצמו כהסתברות מכוילת. למידע על אפשרויות פלט מובנה נתמכות, עיינו ב- [המדריך לפלט מובנה של Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## נקודות עיקריות

| מושג | מה למדתם |
|---------|-----------------|
| תפקיד | ההוראות מכוונות את ההתנהגות אך אינן מבטיחות אותה. |
| מסגרת קוד וקוד מותאם אישית | ב-Python וב-C# נעשה שימוש ב-Agent Framework; ב-JavaScript ממומש מעטפת משלו. |
| שיחה | השתמשו שוב בהפעלה או שמרו במפורש את ההיסטוריה כדי להעביר הקשר. |
| פלט מובנה | נתחו ואמתו את פלט המודל, גם כשמבקשים JSON. |
| ביצוע מקומי | Foundry Local מריץ את המודל במכשיר; ההורדות הראשוניות דורשות חיבור לרשת. |

## השלבים הבאים

המשיכו אל [חלק 6: תהליכי עבודה מרובי סוכנים](part6-multi-agent-workflows.md) כדי לחבר סוכנים מתמחים לצינור עיבוד.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->