![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 4: בניית יישום RAG עם Foundry Local

## סקירה כללית

מודלי שפה גדולים הם רבי־עוצמה, אך הם מכירים רק את המידע שהיה בנתוני האימון שלהם. **יצירה מועשרת באחזור (RAG)** פותר זאת בכך שהוא מספק למודל הקשר רלוונטי בזמן השאילתה — שנשלף מהמסמכים, ממסדי הנתונים או ממאגרי הידע שלכם.

במעבדה הזו תבנו צינור RAG מלא שפועל **כולו במכשיר שלכם** באמצעות Foundry Local. בלי שירותי ענן, בלי מסדי נתונים וקטוריים, בלי API להטמעות — רק אחזור מקומי ומודל מקומי.

## מטרות הלמידה

בסוף המעבדה הזו תוכלו:

- להסביר מהו RAG ולמה הוא חשוב ליישומי AI
- לבנות מאגר ידע מקומי ממסמכי טקסט
- לממש פונקציית אחזור פשוטה לאיתור הקשר רלוונטי
- לנסח הנחיית מערכת שמבססת את תשובת המודל על עובדות שאוחזרו
- להריץ במכשיר את צינור העבודה המלא: אחזור → הרחבה → יצירה
- להבין את הפשרות בין אחזור פשוט לפי מילות מפתח לבין חיפוש וקטורי

---

## דרישות מקדימות

- השלימו את [חלק 3: שימוש ב־Foundry Local SDK עם OpenAI](part3-sdk-and-apis.md)
- התקנת Foundry Local CLI ו `phi-3.5-mini` הורדת מודל

---

## מושג: מהו RAG?

ללא RAG, מודל LLM יכול להשיב רק על סמך נתוני האימון שלו — שעשויים להיות מיושנים, חלקיים או לא לכלול את המידע הפרטי שלכם:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

עם RAG, אתם **מאחזרים** תחילה מסמכים רלוונטיים, ואז **מרחיבים** את ההנחיה באמצעות ההקשר הזה לפני **יצירת** תשובה:

![צינור RAG](../../../translated_images/he/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

התובנה המרכזית: **המודל לא צריך ״לדעת״ את התשובה; הוא רק צריך לקרוא את המסמכים הנכונים.**

---

## תרגילי המעבדה

### תרגיל 1: הכרת מאגר הידע

פתחו את דוגמת ה־RAG בשפה שלכם ובחנו את מאגר הידע:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

מאגר הידע הוא רשימה פשוטה של מילונים עם השדות `title` ו־ `content` :

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

כל רשומה מייצגת ״קטע״ ידע — פיסת מידע ממוקדת בנושא אחד.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

מאגר הידע משתמש באותו מבנה של מערך אובייקטים:

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

מאגר הידע משתמש ברשימה של זוגות בעלי שמות:

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **ביישום אמיתי**, מאגר הידע היה מגיע מקבצים בדיסק, ממסד נתונים, מאינדקס חיפוש או מ־API. במעבדה הזו נשתמש ברשימה בזיכרון כדי לשמור על פשטות.

---

### תרגיל 2: הכרת פונקציית האחזור

שלב האחזור מאתר את הקטעים הרלוונטיים ביותר לשאלת המשתמש. בדוגמה הזו נעשה שימוש ב **חפיפה בין מילות מפתח** — ספירה של מספר המילים בשאילתה שמופיעות גם בכל קטע:

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**איך זה עובד:**
1. פצלו את השאילתה למילים בודדות
2. עבור כל קטע ידע, ספרו כמה ממילות השאילתה מופיעות בו
3. מיינו לפי ציון החפיפה (מהגבוה לנמוך)
4. החזירו את k הקטעים הרלוונטיים ביותר

> **פשרה:** חפיפה בין מילות מפתח היא פשוטה אך מוגבלת; היא לא מבינה מילים נרדפות או משמעות. מערכות RAG לייצור משתמשות בדרך כלל ב **וקטורי הטמעות** וב **מסד נתונים וקטורי** לחיפוש סמנטי. עם זאת, חפיפה בין מילות מפתח היא נקודת התחלה מצוינת ואינה דורשת תלויות נוספות.

---

### תרגיל 3: הכרת ההנחיה המורחבת

ההקשר שאוחזר מוזרק ל **הנחיית המערכת** לפני שליחתה למודל:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

החלטות תכנון מרכזיות:
- **"רק המידע שסופק"** — מונע מהמודל להזות עובדות שאינן מופיעות בהקשר
- **"אם אין בהקשר מספיק מידע, ציין זאת"** — מעודד תשובות כנות בסגנון ״אני לא יודע״
- ההקשר ממוקם בהודעת המערכת כדי לעצב את כל התשובות

---

### תרגיל 4: הרצת צינור RAG

הריצו את הדוגמה המלאה:

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

אמורים להופיע שלושה דברים:
1. **השאלה** שנשאלת
2. **ההקשר שאוחזר** — הקטעים שנבחרו ממאגר הידע
3. **התשובה** — שנוצרה על ידי המודל תוך שימוש בהקשר הזה בלבד

פלט לדוגמה:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

שימו לב שהתשובה של המודל **מבוססת** על ההקשר שאוחזר — היא מזכירה רק עובדות מתוך מסמכי מאגר הידע.

---

### תרגיל 5: ניסוי והרחבה

נסו את השינויים הבאים כדי להעמיק את ההבנה שלכם:

1. **שנו את השאלה** — שאלו על משהו שנמצא במאגר הידע לעומת משהו שאינו נמצא בו:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   האם המודל אומר נכון ״אני לא יודע״ כשהתשובה אינה מופיעה בהקשר?

2. **הוסיפו קטע ידע חדש** — הוסיפו רשומה חדשה ל `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   כעת שאלו שוב על התמחור.

3. **שנו את `top_k`** — אחזרו יותר קטעים או פחות קטעים:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   איך כמות ההקשר משפיעה על איכות התשובה?

4. **הסירו את הנחיית הביסוס** — שנו את הנחיית המערכת ל״אתה עוזר מועיל״ בלבד ובדקו אם המודל מתחיל להזות עובדות.

---

## העמקה: מיטוב RAG לביצועים במכשיר

הרצת RAG במכשיר מציבה מגבלות שאינן קיימות בענן: זיכרון RAM מוגבל, ללא GPU ייעודי (CPU/או הרצה באמצעות NPU), וחלון הקשר קטן של המודל. החלטות התכנון שלהלן מתמודדות ישירות עם המגבלות האלה ומבוססות על דפוסים מיישומי RAG מקומיים בסגנון ייצור, שנבנו באמצעות Foundry Local.

### אסטרטגיית חלוקה לקטעים: חלון נע בגודל קבוע

חלוקה לקטעים — האופן שבו מפצלים מסמכים לחלקים — היא אחת ההחלטות המשפיעות ביותר בכל מערכת RAG. בתרחישים של הרצה במכשיר, **חלון נע בגודל קבוע עם חפיפה** הוא נקודת פתיחה מומלצת:

| פרמטר | ערך מומלץ | סיבה |
|-----------|------------------|-----|
| **גודל הקטע** | ~200 טוקנים | שומר על הקשר שאוחזר קומפקטי ומשאיר מקום בחלון ההקשר של Phi-3.5 Mini להנחיית המערכת, להיסטוריית השיחה ולפלט שנוצר |
| **חפיפה** | ~25 טוקנים (12.5%) | מונעת אובדן מידע בגבולות הקטעים — דבר חשוב לנהלים ולהוראות שלב אחר שלב |
| **טוקניזציה** | פיצול לפי רווחים | ללא תלויות, אין צורך בספריית טוקניזציה. כל תקציב החישוב נשאר זמין ל־LLM |

החפיפה פועלת כמו חלון נע: כל קטע חדש מתחיל 25 טוקנים לפני המקום שבו הסתיים הקטע הקודם, כך שמשפטים החוצים את גבולות הקטעים מופיעים בשני הקטעים.

> **למה לא אסטרטגיות אחרות?**
> - **פיצול לפי משפטים** מפיק קטעים בגדלים בלתי צפויים; חלק מנהלי הבטיחות הם משפטים ארוכים יחידים שאי אפשר לפצל היטב
> - **פיצול מודע למבנה המקטעים** (לפי `##` כותרות) יוצר קטעים בגדלים שונים מאוד — חלקם קטנים מדי ואחרים גדולים מדי עבור חלון ההקשר של המודל
> - **חלוקה סמנטית לקטעים** (זיהוי נושאים מבוסס הטמעות) מספקת את איכות האחזור הטובה ביותר, אך דורשת מודל נוסף בזיכרון לצד Phi-3.5 Mini — דבר מסוכן בחומרה עם 8–16 GB של זיכרון משותף

### שדרוג האחזור: וקטורי TF-IDF

גישת חפיפת מילות המפתח במעבדה הזו עובדת, אך אם רוצים אחזור משופר בלי להוסיף מודל הטמעות, **TF-IDF (תדירות מונח — תדירות מסמך הפוכה)** הוא פתרון ביניים מצוין:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF ממיר כל קטע לווקטור מספרי על סמך מידת החשיבות של כל מילה בתוך אותו קטע *בהשוואה לכל הקטעים*. בזמן השאילתה, השאלה מומרת לווקטור באותה דרך ומושווית באמצעות דמיון קוסינוס. אפשר לממש זאת באמצעות SQLite ו־JavaScript טהור/או Python — ללא מסד נתונים וקטורי וללא API להטמעות.

> **ביצועים:** דמיון קוסינוס של TF-IDF על פני קטעים בגודל קבוע משיג בדרך כלל **~אחזור בתוך 1ms**, לעומת ~100–500ms כאשר מודל הטמעות מקודד כל שאילתה. אפשר לחלק לקטעים ולאנדקס את כל 20 המסמכים ומעלה בתוך פחות משנייה.

### Edge/מצב קומפקטי למכשירים מוגבלי משאבים

בהרצה על חומרה מוגבלת מאוד (מחשבים ניידים ישנים, טאבלטים, מכשירי שטח), אפשר להפחית את צריכת המשאבים על ידי צמצום שלושה פרמטרים:

| הגדרה | מצב רגיל | Edge/מצב קומפקטי |
|---------|--------------|-------------------|
| **הנחיית מערכת** | ~300 טוקנים | ~80 טוקנים |
| **מספר טוקני פלט מרבי** | 1024 | 512 |
| **קטעים שאוחזרו (ערך k עליון)** | 5 | 3 |

אחזור של פחות קטעים פירושו פחות הקשר לעיבוד עבור המודל, וכך פוחתים זמן ההשהיה ועומס הזיכרון. הנחיית מערכת קצרה יותר מפנה חלק גדול יותר מחלון ההקשר לתשובה עצמה. הפשרה הזו משתלמת במכשירים שבהם כל טוקן בחלון ההקשר חשוב.

### מודל יחיד בזיכרון

אחד העקרונות החשובים ביותר ל־RAG במכשיר: **להשאיר טעון רק מודל אחד**. אם משתמשים במודל הטמעות לאחזור *וב* מודל שפה ליצירה, אתם מחלקים את המשאבים המוגבלים של NPU/ושל זיכרון RAM בין שני מודלים. אחזור קל משקל באמצעות (חפיפת מילות מפתח או TF-IDF) מונע זאת לחלוטין:

- אין מודל הטמעות שמתחרה ב־LLM על הזיכרון
- הפעלה קרה מהירה יותר — יש לטעון רק מודל אחד
- שימוש צפוי בזיכרון — ה־LLM מקבל את כל המשאבים הזמינים
- עובד במחשבים עם זיכרון RAM של 8 GB בלבד

### SQLite כחנות וקטורית מקומית

עבור אוספי מסמכים קטנים עד בינוניים (מאות עד אלפי קטעים בודדים), **SQLite מהיר מספיק** לחיפוש דמיון קוסינוס בכוח גס ואינו דורש תשתית נוספת:

- קובץ `.db` יחיד בדיסק — ללא תהליך שרת וללא הגדרות
- כלול בסביבות הריצה של כל השפות המרכזיות (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- שומר באותה טבלה את קטעי המסמכים לצד וקטורי TF-IDF שלהם
- בהיקף כזה אין צורך ב־Pinecone, Qdrant, Chroma או FAISS

### סיכום ביצועים

הבחירות התכנוניות האלה יחד מספקות RAG מהיר וחלק בחומרת צרכן:

| מדד | ביצועים במכשיר |
|--------|----------------------|
| **זמן השהיה של האחזור** | ~1ms (TF-IDF) עד ~5ms (חפיפת מילות מפתח) |
| **מהירות קליטת נתונים** | 20 מסמכים מחולקים לקטעים ומאונדקסים בתוך < שנייה אחת |
| **מודלים בזיכרון** | 1 (LLM בלבד — ללא מודל הטמעות) |
| **תקורת אחסון** | < 1 MB לקטעים ולווקטורים ב־SQLite |
| **הפעלה קרה** | טעינת מודל יחיד, ללא הפעלה של סביבת זמן ריצה להטמעות |
| **דרישת חומרה מינימלית** | זיכרון RAM של 8 GB, מעבד בלבד (אין צורך ב־GPU) |

> **מתי כדאי לשדרג:** אם המערכת מתרחבת למאות מסמכים ארוכים, לתוכן מסוגים מעורבים (טבלאות, קוד, טקסט), או אם נדרשת הבנה סמנטית של שאילתות, שקלו להוסיף מודל הטמעות ולעבור לחיפוש לפי דמיון וקטורי. ברוב מקרי השימוש במכשיר, עם קבוצות מסמכים ממוקדות, TF-IDF ו־SQLite מספקים תוצאות מצוינות בצריכת משאבים מינימלית.

---

## מושגי מפתח

| מושג | תיאור |
|---------|-------------|
| **אחזור** | איתור מסמכים רלוונטיים מתוך מאגר ידע על סמך שאילתת המשתמש |
| **הרחבה** | הכנסת מסמכים שאוחזרו להנחיה בתור הקשר |
| **יצירה** | ה־LLM מפיק תשובה המבוססת על ההקשר שסופק |
| **חלוקה לקטעים** | פיצול מסמכים גדולים לחלקים קטנים וממוקדים יותר |
| **ביסוס** | הגבלת המודל לשימוש בהקשר שסופק בלבד (מפחיתה הזיות) |
| **Top-k** | מספר הקטעים הרלוונטיים ביותר לאחזור |

---

## RAG בייצור לעומת המעבדה הזו

| היבט | המעבדה הזו | מיטוב להרצה במכשיר | ייצור בענן |
|--------|----------|--------------------|-----------------|
| **מאגר ידע** | רשימה בזיכרון | קבצים בדיסק, SQLite | מסד נתונים, אינדקס חיפוש |
| **אחזור** | חפיפת מילות מפתח | TF-IDF ודמיון קוסינוס | הטמעות וקטוריות וחיפוש דמיון |
| **הטמעות** | אין צורך | אין — וקטורי TF-IDF | מודל הטמעות (מקומי או בענן) |
| **חנות וקטורית** | אין צורך | SQLite (יחיד `.db` קובץ) | FAISS, Chroma, Azure AI Search וכדומה |
| **חלוקה לקטעים** | ידנית | חלון נע בגודל קבוע (~200 טוקנים, חפיפה של 25 טוקנים) | חלוקה סמנטית או רקורסיבית לקטעים |
| **מודלים בזיכרון** | 1 (LLM) | 1 (LLM) | 2+ (מודל הטמעות ו־LLM) |
| **השהיית אחזור** | ~5 מילישניות | ~1 מילישנייה | ~100–500 מילישניות |
| **קנה מידה** | 5 מסמכים | מאות מסמכים | מיליוני מסמכים |

התבניות שלומדים כאן (אחזור, העשרה ויצירה) זהות בכל קנה מידה. שיטת האחזור משתפרת, אך הארכיטקטורה הכוללת נשארת זהה. העמודה האמצעית מציגה את מה שניתן להשיג במכשיר באמצעות טכניקות קלות, ולעיתים קרובות זהו האיזון האופטימלי עבור יישומים מקומיים, שבהם מוותרים על קנה המידה של הענן תמורת פרטיות, יכולת עבודה לא מקוונת והשהיה אפסית מול שירותים חיצוניים.

---

## נקודות עיקריות

| מושג | מה למדתם |
|---------|------------------|
| תבנית RAG | אחזרו + העשירו + צרו: ספקו למודל את ההקשר המתאים, והוא יוכל לענות על שאלות בנוגע לנתונים שלכם |
| במכשיר | הכול פועל באופן מקומי, ללא ממשקי API בענן וללא מנויים למסדי נתונים וקטוריים |
| הנחיות לעיגון | אילוצים בהנחיית המערכת חיוניים למניעת הזיות |
| חפיפה במילות מפתח | נקודת התחלה פשוטה אך יעילה לאחזור |
| TF-IDF + SQLite | מסלול שדרוג קל משקל ששומר על זמן אחזור של פחות מ־1 מילישנייה, ללא מודל הטמעות |
| מודל אחד בזיכרון | הימנעו מטעינת מודל הטמעות לצד ה־LLM בחומרה מוגבלת |
| גודל מקטע | כ־200 אסימונים עם חפיפה מאזנים בין דיוק האחזור לניצול יעיל של חלון ההקשר |
| קצה/מצב קומפקטי | השתמשו בפחות מקטעים ובהנחיות קצרות יותר במכשירים מוגבלים מאוד |
| תבנית אוניברסלית | אותה ארכיטקטורת RAG פועלת עם כל מקור נתונים: מסמכים, מסדי נתונים, ממשקי API או ויקי |

> **רוצים לראות יישום RAG מלא שפועל במכשיר?** עיינו ב־ [Gas Field Local RAG](https://github.com/leestott/local-rag), סוכן RAG לא מקוון בסגנון יישומי ייצור, שנבנה באמצעות Foundry Local ו־Phi-3.5 Mini ומדגים את דפוסי האופטימיזציה האלה באמצעות אוסף מסמכים מהעולם האמיתי.

---

## השלבים הבאים

המשיכו אל [חלק 5: בניית סוכני AI](part5-single-agents.md) כדי ללמוד כיצד לבנות סוכנים חכמים עם פרסונות, הנחיות ושיחות מרובות תורות באמצעות Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->