![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 11: קריאה לכלים באמצעות מודלים מקומיים

> **מטרה:** לאפשר למודל המקומי שלך לקרוא לפונקציות חיצוניות (כלים) כדי שיוכל לאחזר נתונים בזמן אמת, לבצע חישובים או לתקשר עם ממשקי API — והכול באופן פרטי במכשיר שלך.

## מהי קריאה לכלים?

קריאה לכלים (המכונה גם **קריאה לפונקציות**) מאפשרת למודל שפה לבקש ביצוע של פונקציות שהגדרת. במקום לנחש תשובה, המודל מזהה מתי כלי עשוי לעזור ומחזיר בקשה מובנית שהקוד שלך יוכל לבצע. היישום שלך מפעיל את הפונקציה, שולח את התוצאה בחזרה, והמודל משלב את המידע בתשובתו הסופית.

![תהליך הקריאה לכלים](../../../images/tool-calling-flow.svg)

תבנית זו חיונית לבניית סוכנים שיכולים:

- **לאחזר נתונים עדכניים** (מזג אוויר, מחירי מניות, שאילתות למסדי נתונים)
- **לבצע חישובים מדויקים** (מתמטיקה, המרות יחידות)
- **לבצע פעולות** (לשלוח הודעות דוא״ל, ליצור כרטיסי תמיכה, לעדכן רשומות)
- **לגשת למערכות פרטיות** (ממשקי API פנימיים, מערכות קבצים)

---

## איך פועלת קריאה לכלים

תהליך הקריאה לכלים כולל ארבעה שלבים:

| שלב | מה קורה |
|-------|-------------|
| **1. הגדרת כלים** | מתארים את הפונקציות הזמינות באמצעות JSON Schema — שם, תיאור ופרמטרים |
| **2. המודל מחליט** | המודל מקבל את ההודעה שלך יחד עם הגדרות הכלים. אם כלי עשוי לעזור, הוא מחזיר `tool_calls` תגובה במקום תשובת טקסט |
| **3. ביצוע מקומי** | הקוד שלך מנתח את קריאת הכלי, מפעיל את הפונקציה ואוסף את התוצאה |
| **4. תשובה סופית** | שולחים למודל את תוצאת הכלי, והוא מנסח את תשובתו הסופית |

> **נקודה חשובה:** המודל לעולם אינו מבצע קוד. הוא רק *מבקש* להפעיל כלי. היישום שלך מחליט אם להיענות לבקשה — כך השליטה המלאה נשארת בידיך.

---

## אילו מודלים תומכים בקריאה לכלים?

לא כל מודל תומך בקריאה לכלים. בקטלוג יש מודלים כגון `qwen2.5-0.5b`, `qwen3-0.6b` וגם `phi-4-mini` שמציינים יכולת זו. הזמינות, היכולות וגדלי ההורדה עשויים להשתנות בין גרסאות ולהתעדכן כשהקטלוג מתעדכן.

בדוק את המודל שבכוונתך להשתמש בו:

```bash
foundry model info qwen2.5-0.5b -o json
```

חפש את `supportsToolCalling` ובדוק את הגרסה שנבחרה לפני הפעלת דוגמה. במעבדה זו נעשה שימוש ב־ `qwen2.5-0.5b`; גם מודל נתמך עלול להפיק קריאת כלי בלתי צפויה או לבחור שלא לקרוא לכלי.

---

## יעדי הלמידה

בסוף המעבדה תוכל:

- להסביר את תבנית הקריאה לכלים ואת חשיבותה לסוכני AI
- להגדיר סכמות של כלים בפורמט הקריאה לפונקציות של OpenAI
- לטפל בתהליך שיחה רב־תורי של קריאה לכלים
- להפעיל קריאות לכלים באופן מקומי ולהחזיר את התוצאות למודל
- לבחור את המודל המתאים לתרחישים של קריאה לכלים

---

## דרישות קדם

| דרישה | פרטים |
|-------------|---------|
| **ממשק שורת הפקודה Foundry Local** | מותקן וזמין ב־ `PATH` ([חלק 1](part1-getting-started.md)) |
| **ערכת הפיתוח Foundry Local** | Python, JavaScript או C# ערכת פיתוח מותקנת ([חלק 2](part2-foundry-local-sdk.md)) |
| **מודל שתומך בקריאה לכלים** | qwen2.5-0.5b (יורד באופן אוטומטי) |

---

## תרגילים

### תרגיל 1 — הבנת תהליך הקריאה לכלים

לפני כתיבת קוד, עיין בתרשים הרצף הזה:

![תרשים רצף של קריאה לכלים](../../../images/tool-calling-sequence.svg)

**תצפיות מרכזיות:**

1. מגדירים מראש את הכלים כאובייקטים של JSON Schema
2. תגובת המודל מכילה `tool_calls` במקום תוכן רגיל
3. לכל קריאת כלי יש `id` ייחודי שיש לציין בעת החזרת התוצאות
4. המודל רואה את כל ההודעות הקודמות *בתוספת* תוצאות הכלים, בעת יצירת התשובה הסופית
5. תגובה אחת יכולה לכלול כמה קריאות לכלים

> **לדיון:** מדוע המודל מחזיר קריאות לכלים במקום לבצע פונקציות ישירות? אילו יתרונות אבטחה הדבר מספק?

---

### תרגיל 2 — הגדרת סכמות של כלים

כלים מוגדרים באמצעות הפורמט התקני של קריאה לפונקציות ב־OpenAI. כל כלי זקוק ל:

- **`type`**: תמיד `"function"`
- **`function.name`**: שם פונקציה תיאורי (לדוגמה, `get_weather`)
- **`function.description`**: תיאור ברור — המודל משתמש בו כדי להחליט מתי לקרוא לכלי
- **`function.parameters`**: אובייקט JSON Schema שמתאר את הארגומנטים הצפויים

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **שיטות מומלצות לתיאורי כלים:**
> - יש לדייק: „קבלת מזג האוויר הנוכחי בעיר מסוימת” עדיף על „קבלת מזג אוויר”
> - יש לתאר את הפרמטרים בבירור: המודל קורא את התיאורים האלה כדי למלא את הערכים הנכונים
> - יש לציין אילו פרמטרים נדרשים ואילו אופציונליים — הדבר עוזר למודל להחליט מה לשאול

---

### תרגיל 3 — הפעלת דוגמאות לקריאה לכלים

כל דוגמת קוד בשפה מסוימת מגדירה שני כלים (`get_weather` וגם `get_population`), שולחת שאלה שעשויה להפעיל כלי, מריצה באופן מקומי כל כלי שהתבקש, ושולחת את התוצאה בחזרה כדי לקבל תשובה סופית.

כלי הדוגמה מחזירים **נתונים מדומים**: נתוני מזג האוויר מקודדים מראש, וערכי האוכלוסייה נלקחים מטבלת חיפוש קטנה. הם אינם פונים לשירות מזג אוויר או מאחזרים מידע עדכני. ייתכן גם שהמודל יבחר שלא להשתמש בכלי, יחזיר תשובה ריקה או ייתן תשובה סופית לא מדויקת, לכן השווה את תשובתו לתוצאת הכלי המוצגת. בקשה לפונקציה שמודפסת כטקסט רגיל אינה קריאת כלי מובנית, ודוגמאות הקוד אינן מבצעות אותה.

<details>
<summary><strong>🐍 Python</strong></summary>

**דרישות קדם:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**הרצה:**
```bash
python foundry-local-tool-calling.py
```

> **פתרון בעיות:** ב־Windows, אם ניתוב הפלט גורם לשגיאת `UnicodeEncodeError`, הפעל את `$env:PYTHONIOENCODING = "utf-8"` ב־PowerShell לפני הפעלת הדוגמה.

**פלט צפוי:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**הסבר על הקוד** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (‏Node.js)</strong></summary>

**דרישות קדם:**
```bash
cd javascript
npm install
```

**הרצה:**
```bash
node foundry-local-tool-calling.mjs
```

**פלט צפוי:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**הסבר על הקוד** (`javascript/foundry-local-tool-calling.mjs`):

ערכת הפיתוח Foundry Local טוענת את המודל ומפעילה את השירות המקומי. הדוגמה מעבירה את `model.id` בתור `modelId` למסייע, שמשתמש בערכת הפיתוח של OpenAI כדי לשלוח את ההודעות ואת הגדרות הכלים:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

שאר הדוגמה בודקת את `assistantMessage.tool_calls`, מפעילה כל פונקציה מקומית שהתבקשה ושולחת את התוצאות בחזרה למודל. הפלט משתנה בהתאם למודל ולהרצה; אמת את התשובה הסופית מול תוצאת הכלי.

</details>

<details>
<summary><strong>🟦 C# (‎.NET)</strong></summary>

**דרישות קדם:**
```bash
cd csharp
dotnet restore
```

**הרצה:**
```bash
dotnet run toolcall
```

**פלט צפוי:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**הסבר על הקוד** (`csharp/ToolCalling.cs`):

C# משתמשת במסייע `ChatTool.CreateFunctionTool` כדי להגדיר כלים:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### תרגיל 4 — תהליך השיחה של קריאה לכלים

הבנת מבנה ההודעות היא קריטית. הנה התהליך המלא, שמציג את `messages` בכל שלב:

**שלב 1 — בקשה ראשונית:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**שלב 2 — המודל משיב עם tool_calls (ולא עם תוכן):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**שלב 3 — מוסיפים את הודעת העוזר וגם את תוצאת הכלי:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**שלב 4 — המודל מפיק את התשובה הסופית באמצעות תוצאת הכלי.**

> **חשוב:** ה־ `tool_call_id` בהודעת הכלי חייב להתאים ל־ `id` מקריאת הכלי. כך המודל מקשר בין התוצאות לבקשות.

---

### תרגיל 5 — כמה קריאות לכלים

מודל יכול לבקש כמה קריאות לכלים בתגובה אחת. נסה לשנות את הודעת המשתמש כדי להפעיל כמה קריאות:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

המודל עשוי להחזיר שתי `tool_calls` — אחת עבור `get_weather` ואחת עבור `get_population`. הדוגמה מטפלת בכמה קריאות באמצעות מעבר בלולאה על כולן, אך ייתכן שהמודל יבחר לבצע פחות קריאות או לענות ישירות.

> **נסה זאת:** שנה את הודעת המשתמש והריץ שוב את הדוגמה. האם המודל קורא לשני הכלים?

---

### תרגיל 6 — הוספת כלי משלך

הרחב אחת מהדוגמאות באמצעות כלי חדש. לדוגמה, הוסף כלי `get_time` :

1. הגדר את סכמה של הכלי:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. הוסף את לוגיקת הביצוע:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. הוסף את הכלי למערך `tools` ובדוק באמצעות: „מה השעה בטוקיו?”

> **אתגר:** הוסף כלי שמבצע חישוב, כגון כלי `convert_temperature` שממיר בין צלזיוס לפרנהייט. בדוק אותו באמצעות: „המר 100°F לצלזיוס.”

---

### תרגיל 7 — השוואת לקוחות מקומיים לקריאה לכלים

דוגמאות הקוד ב־Python וב־JavaScript משתמשות בערכת הפיתוח של OpenAI עם נקודת הקצה המקומית של Foundry Local מסוג REST. ערכת הפיתוח של Foundry Local מציעה גם API מקורי של הפעלות, שאינו דורש לקוח HTTP.

השווה את לולאת הבקשה ותוצאת הכלי שבדוגמה לדוגמת JavaScript שב־ [שימוש בקריאה לכלים עם Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). בשתי הגישות, היישום שלך מטפל בפונקציה שהתבקשה ומחזיר את התוצאה שלה למודל.

---

### תרגיל 8 — הבנת tool_choice

הפרמטר `tool_choice` מבקש לקבוע כיצד המודל ישתמש בכלים:

| ערך | התנהגות |
|-------|-----------|
| `"auto"` | המודל מחליט אם לקרוא לכלי (ברירת מחדל) |
| `"none"` | המודל לא יקרא לאף כלי, גם אם סופקו לו כלים |
| `"required"` | בקשה לקריאה לכלי אחד לפחות (מאמץ מיטבי) |
| `{"type": "function", "function": {"name": "get_weather"}}` | בקשה לשימוש בכלי ששמו צוין (מאמץ מיטבי) |

נסה כל אפשרות בדוגמת Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **הערה:** התמיכה משתנה בהתאם למודל. האפשרויות `"required"` והפונקציה ששמה צוין הן בגדר מאמץ מיטבי, לכן יש לבדוק תמיד אם התגובה מכילה קריאות לכלים לפני העיבוד שלה.

---

## בעיות נפוצות

| בעיה | פתרון |
|---------|----------|
| המודל לעולם אינו קורא לכלים | בדוק את התמיכה של המודל בקריאה לכלים ונסה הנחיה שדורשת אחד מהכלים שהוגדרו. |
| `tool_call_id` אי־התאמה | השתמש תמיד ב־ `id` מתגובת קריאת הכלי, ולא בערך מקודד מראש |
| המודל מחזיר JSON פגום ב־ `arguments` | מודלים קטנים יותר מפיקים מדי פעם JSON לא תקין. עטוף את `JSON.parse()` ב־try/וב־catch |
| המודל קורא לכלי שאינו קיים | הוסף מטפל ברירת מחדל בפונקציית `execute_tool` הפונקציה |
| לולאת קריאה אינסופית לכלים | הגדר מספר מרבי של סבבים (לדוגמה, 5) כדי למנוע לולאות בלתי נשלטות |

---

## נקודות עיקריות

1. **קריאה לכלים** מאפשרת למודלים לבקש ביצוע של פונקציות במקום לנחש תשובות
2. המודל **לעולם אינו מבצע קוד**; היישום שלך מחליט מה להפעיל
3. כלים מוגדרים כאובייקטי **JSON Schema** בהתאם לפורמט הקריאה לפונקציות של OpenAI
4. השיחה משתמשת בתבנית **רב־תורית**: של משתמש, אחר כך עוזר (tool_calls), אחר כך כלי (ותוצאות), ואז תשובה סופית של העוזר (סופית)
5. יש לוודא תמיד שה־ **מודל והגרסה שבחרת תומכים בקריאה לכלים**.
6. יש להשתמש בנקודת קצה מקומית תואמת OpenAI או ב־API המקורי של ההפעלות בערכת הפיתוח, כדי לשלוח בקשות לקריאה לכלים

---

המשך אל [חלק 12: בניית ממשק משתמש אינטרנטי ל־Zava Creative Writer](part12-zava-ui.md) כדי להוסיף ממשק קדמי מבוסס דפדפן לצינור הרב־סוכני, עם הזרמה בזמן אמת.

---

[← חלק 10: מודלים מותאמים אישית](part10-custom-models.md) | [חלק 12: ממשק המשתמש של Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->