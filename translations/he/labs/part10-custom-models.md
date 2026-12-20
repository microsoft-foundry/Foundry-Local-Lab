![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 10: שימוש במודלים מותאמים אישית או במודלים של Hugging Face עם Foundry Local

> **מטרה:** ללמוד כיצד להמיר מודל Hugging Face תואם לפורמט ONNX, לרשום אותו ב-Foundry Local ולהשתמש ב-CLI וב-API התואם ל-OpenAI.

## סקירה כללית

Foundry Local מגיע עם קטלוג של מודלים שעברו הידור מראש, אך אינכם מוגבלים לרשימה הזו. ניתן להמיר מודלים מסוימים הזמינים ב- [Hugging Face](https://huggingface.co/) או המאוחסנים באופן מקומי במשקלי PyTorch / Safetensors לפורמט מודל תואם של ONNX Runtime GenAI. התמיכה תלויה בארכיטקטורת המודל, בכלי ההמרה ובחומרת היעד.

התרגילים הבאים בוחנים את **ONNX Runtime GenAI Model Builder**. Microsoft מתעדת גם את [Olive להידור מודלים](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) וממליצה לבדוק מתכונים עדכניים עבור מודלים ספציפיים. פקודות ההמרה והארכיטקטורות הנתמכות עשויות להשתנות בין גרסאות.

במעבדה הזו נשתמש ב- **Qwen/Qwen3-0.6B** מ-Hugging Face כדוגמה. הדוגמה דורשת הורדת מודל ולא אומתה מחדש מול כל גרסה עדכנית של Model Builder. אם ההמרה נכשלת, עיינו ב- [מדריך ההידור של Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) העדכני ובמתכון של המודל לפני שתמשיכו.

---

## מטרות הלמידה

בסיום המעבדה תוכלו:

- להסביר מדוע הידור של מודל מותאם אישית מועיל ומתי ייתכן שתזדקקו לו
- להתקין את ONNX Runtime GenAI Model Builder
- להדר מודל Hugging Face לפורמט ONNX שעבר אופטימיזציה באמצעות פקודה אחת
- להבין את פרמטרי ההידור המרכזיים (ספק הביצוע, הדיוק)
- ליצור מטא-נתונים לאיתור במטמון של ה-SDK
- לרשום מודל תואם שעבר הידור באמצעות Foundry Local CLI
- להריץ הסקה מול המודל המותאם אישית באמצעות CLI,‏ REST API ו-OpenAI SDK

---

## דרישות מוקדמות

| דרישה | פרטים |
|-------------|---------|
| **Foundry Local CLI** | מותקן וזמין ב- `PATH` ([חלק 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | טווח גרסאות Python הנתמך בסדנה; ל-Builder יש גם דרישות גרסה משלו |
| **pip** | מנהל החבילות של Python |
| **שטח דיסק** | לפחות 5 GB פנויים עבור קובצי המקור של המודל והמודל שעבר הידור |
| **חשבון Hugging Face** | בחלק מהמודלים צריך לאשר רישיון לפני ההורדה. Qwen3-0.6B משתמש ברישיון Apache 2.0 וזמין בחינם. |

---

## הגדרת הסביבה

הידור מודלים דורש כמה חבילות Python גדולות (PyTorch,‏ ONNX Runtime GenAI,‏ Transformers). צרו סביבה וירטואלית ייעודית כדי למנוע הפרעה ל-Python של המערכת או לפרויקטים אחרים.

```bash
# From the repository root
python -m venv .venv
```

הפעילו את הסביבה:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

שדרגו את pip כדי למנוע בעיות בפתרון תלות:

```bash
python -m pip install --upgrade pip
```

> **טיפ:** אם כבר יש לכם `.venv` ממעבדות קודמות, תוכלו להשתמש בו שוב. רק ודאו שהוא מופעל לפני שתמשיכו.

---

## מושג: צינור עיבוד ההידור

Foundry Local דורש מודלים בפורמט ONNX עם תצורת ONNX Runtime GenAI. רוב המודלים בקוד פתוח ב-Hugging Face מופצים כמשקלי PyTorch או Safetensors, ולכן נדרש שלב המרה.

![צינור עיבוד להידור מודל מותאם אישית](../../../images/custom-model-pipeline.svg)

### מה עושה Model Builder?

1. **מוריד** את מודל המקור מ-Hugging Face (או קורא אותו מנתיב מקומי).
2. **ממיר** את משקלי PyTorch / או Safetensors לפורמט ONNX.
3. **מבצע קוונטיזציה** של המודל לדיוק נמוך יותר (לדוגמה, int4) כדי לצמצם את השימוש בזיכרון ולשפר את קצב העיבוד.
4. **מפיק** את תצורת ONNX Runtime GenAI (`genai_config.json`), את תבנית הצ'אט (`chat_template.jinja`), ואת כל קובצי הטוקנייזר, כדי ש-Foundry Local יוכל לטעון את המודל ולהגיש אותו.

### ONNX Runtime GenAI Model Builder לעומת Microsoft Olive

ייתכן שתיתקלו בהתייחסויות ל- **Microsoft Olive** ככלי חלופי לאופטימיזציה של מודלים. שני הכלים יכולים להפיק מודלים של ONNX, אך הם מיועדים למטרות שונות ויש ביניהם הבדלים:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **חבילה** | `onnxruntime-genai` | `olive-ai` |
| **מטרה עיקרית** | המרה וקוונטיזציה של מודלי בינה מלאכותית יוצרת לצורך הסקה באמצעות ONNX Runtime GenAI | מסגרת מקצה לקצה לאופטימיזציה של מודלים, התומכת במגוון מנועי עיבוד ויעדי חומרה |
| **קלות שימוש** | פקודה אחת — המרה וקוונטיזציה בשלב אחד | מבוסס תהליכי עבודה — צינורות מרובי שלבים הניתנים להגדרה באמצעות YAML/ו-JSON |
| **פורמט פלט** | פורמט ONNX Runtime GenAI | ONNX כללי, ONNX Runtime GenAI או פורמטים אחרים, בהתאם לתהליך העבודה |
| **יעדי חומרה** | CPU,‏ CUDA,‏ DirectML,‏ TensorRT RTX,‏ WebGPU | CPU,‏ CUDA,‏ DirectML,‏ TensorRT,‏ Qualcomm QNN ועוד |
| **אפשרויות קוונטיזציה** | int4,‏ int8,‏ fp16,‏ fp32 | int4 (AWQ,‏ GPTQ,‏ RTN),‏ int8,‏ fp16, וכן אופטימיזציות של הגרף וכוונון לפי שכבות |
| **תחום המודלים** | מודלים של בינה מלאכותית יוצרת (LLM,‏ SLM) | כל מודל שניתן להמיר ל-ONNX (ראייה ממוחשבת, NLP,‏ אודיו ורב-מודאליות) |
| **מתאים במיוחד ל-** | הידור מהיר של מודל יחיד להסקה מקומית | צינורות ייצור שדורשים שליטה מדויקת באופטימיזציה |
| **טביעת הרגל של התלויות** | בינונית (PyTorch,‏ Transformers,‏ ONNX Runtime) | גדולה יותר (כוללת את מסגרת Olive ותוספות אופציונליות לכל תהליך עבודה) |
| **שילוב עם Foundry Local** | דורש נכסים תואמים ורישום | תלוי במתכון שנבחר ובפורמט הפלט |

> **הערה:** הפלט והתמיכה בחומרה של Model Builder משתנים בהתאם לגרסה ולמודל. המדריך העדכני של [Foundry Local להידור](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) משתמש ב-Olive; בדקו אותו ואת [התיעוד של Olive](https://microsoft.github.io/Olive/) כדי למצוא נתיב המרה עדכני. מאגר המתכונים שאליו קישור מופיע במדריך ההידור לא היה זמין בעת הבדיקה.

> **הערה:** ההמרה של Qwen3 והרישום שבא אחריה במעבדה זו לא אומתו מחדש מקצה לקצה באמצעות הכלים העדכניים. אם הם נכשלים, השתמשו במדריך ההידור העדכני של Foundry Local ובמתכון הנתמך שמופיע בו.

---

## תרגילי המעבדה

### תרגיל 1: התקנת ONNX Runtime GenAI Model Builder

התקינו את חבילת ONNX Runtime GenAI, הכוללת את כלי Model Builder:

```bash
pip install onnxruntime-genai
```

ודאו שההתקנה הצליחה ובדקו ש-Model Builder זמין:

```bash
python -m onnxruntime_genai.models.builder --help
```

אמור להופיע פלט עזרה שמפרט פרמטרים כגון `-m` (שם המודל), `-o` (נתיב הפלט), `-p` (דיוק), ו- `-e` (ספק הביצוע).

> **הערה:** ל-Model Builder יש תלות ב-PyTorch,‏ Transformers,‏ ONNX IR ובחבילות נוספות. ייתכן שהתקנת חבילת `onnxruntime-genai` לבד לא תתקין את התלויות האלה של Builder. אם פקודת העזרה מדווחת על מודול חסר, התקינו את התלויות הנדרשות ממקור חבילות מאושר ונסו שוב.

הורידו מודלים רק ממקורות מהימנים ובדקו את הרישיונות שלהם. האפשרות `hf_remote=true` של Builder מאפשרת להריץ קוד שסופק עם המודל; השאירו אותה מושבתת אלא אם בדקתם את הקוד ואתם נותנים בו אמון. עיינו ב- [תיעוד של Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### תרגיל 2: הידור Qwen3-0.6B עבור CPU

הריצו את הפקודה הבאה כדי להוריד את מודל Qwen3-0.6B מ-Hugging Face ולהדר אותו להסקה ב-CPU עם קוונטיזציה מסוג int4:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### מה עושה כל פרמטר

| פרמטר | מטרה | הערך שנעשה בו שימוש |
|-----------|---------|------------|
| `-m` | מזהה המודל ב-Hugging Face או נתיב לתיקייה מקומית | `Qwen/Qwen3-0.6B` |
| `-o` | התיקייה שבה יישמר מודל ONNX שעבר הידור | `models/qwen3` |
| `-p` | דיוק הקוונטיזציה שמוחל במהלך ההידור | `int4` |
| `-e` | ספק הביצוע של ONNX Runtime (חומרת היעד) | `cpu` |
| `--extra_options hf_token=false` | מדלג על אימות מול Hugging Face (מתאים למודלים ציבוריים) | `hf_token=false` |

משך ההידור והשימוש בזיכרון תלויים בחומרה, במודל ובגרסת Builder.

לאחר השלמת הפקודה אמורה להופיע תיקיית `models/qwen3` המכילה את קובצי המודל שעבר הידור. ודאו שהפלט תקין:

```bash
ls models/qwen3
```

בדקו אם קיימים `genai_config.json`, נכסי מודל ONNX ותצורת הטוקנייזר. שמות הקבצים וקובצי התמיכה עשויים להשתנות בהתאם למודל ולגרסת Builder.

---

### תרגיל 3: הידור עבור GPU (אופציונלי)

אם יש לכם GPU של NVIDIA עם תמיכה ב-CUDA, תוכלו להדר גרסה שעברה אופטימיזציה ל-GPU להסקה מהירה יותר:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **הערה:** הידור ל-GPU דורש `onnxruntime-gpu` והתקנת CUDA תקינה. אם אלה אינם זמינים, Model Builder יציג שגיאה. אפשר לדלג על התרגיל ולהמשיך עם גרסת ה-CPU.

#### מדריך ייחוס להידור המותאם לחומרה

| יעד | ספק ביצוע (`-e`) | דיוק מומלץ (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU של NVIDIA | `cuda` | `fp16` או `int4` |
| DirectML (GPU של Windows) | `dml` | `fp16` או `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### פשרות בבחירת דיוק

| דיוק | גודל | שיקולים |
|-----------|------|----------------|
| `fp32` | גדול יותר | ערך בסיס; השוו על החומרה שלכם |
| `fp16` | קטן יותר מ-fp32 | מתאים לעיתים קרובות לחומרת GPU נתמכת |
| `int8` | משקלים קטנים יותר | מדדו את האיכות והמהירות עבור המודל שלכם |
| `int4` | משקלים קטנים יותר | מדדו את האיכות והמהירות עבור המודל שלכם |

קוונטיזציה עשויה להשפיע באופן שונה על האיכות והביצועים בין מודלים ומכשירים. בצעו השוואת ביצועים בין האפשרויות הנתמכות על ידי המודל וספק הביצוע שלכם.

בתצורות CUDA נתמכות, Builder מציע גם את `--extra_options use_cuda_bf16=true` עבור סוגי קלט ופלט מסוג BF16. בדקו את [מדריך העזר של Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) לקבלת מידע על מגבלות הקשורות למודלים ולגרסאות; BF16 אינו תחליף אוניברסלי לערכי `-p` הדיוק שלמעלה.

---

### תרגיל 4: בדיקת תצורת המודל

התיקייה שעברה הידור אמורה לכלול את `genai_config.json` ואת קובצי הטוקנייזר ותבנית הצ'אט של המודל. הקבצים המדויקים ופורמט התבנית תלויים במודל ובכלי ההמרה. בדקו את [מדריך ההידור העדכני](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) אם הפלט שונה.

#### שלב 1: בדיקת הפלט שעבר הידור

הציגו את תוכן התיקייה של המודל שעבר הידור:

```bash
ls models/qwen3
```

בדקו אם קיימים נכסי ONNX שנוצרו, `genai_config.json`, וקובצי טוקנייזר. ייתכן שלא יהיה קובץ נפרד של תבנית צ'אט.

#### שלב 2: יצירת מטא-נתונים לאיתור במטמון של ה-SDK

מדריך ההידור העדכני משתמש בקובץ `inference_model.json` כדי לתת שם למודל שעבר הידור לצורך איתור במטמון של ה-SDK. צרו סקריפט Python בשם `generate_model_metadata.py` **בתיקיית הבסיס של המאגר**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

הריצו את הסקריפט מתיקיית הבסיס של המאגר:

```bash
python generate_model_metadata.py
```

ה- `Name` מזהה את המודל שעבר הידור עבור דוגמת המטמון של ה-SDK. גם רישום ה-CLI בתרגיל 6 משתמש בשם הייחודי הזה כדי להבדיל אותו ממודל ה- `qwen3-0.6b` שבקטלוג.

#### שלב 3: אימות התצורה

פתחו את `models/qwen3/inference_model.json` ווודאו שהוא מכיל את השדה `Name` . קובצי הטוקנייזר ותבנית הצ'אט של המודל נפרדים ממטא-נתונים אלה.

---

### תרגיל 5: אימות מבנה תיקיית המודל

Model Builder ממקם את כל הקבצים שעברו הידור ישירות בתיקיית הפלט שציינתם. ודאו שהמבנה הסופי נראה תקין:

```bash
ls models/qwen3
```

התיקייה עשויה להכיל קבצים כגון אלה; השמות ונכסי התמיכה תלויים ב-Builder ובמודל:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

ה-CLI דורש תיקייה תואמת המכילה את `genai_config.json` ואת נכסי המודל שלו.

---

### תרגיל 6: רישום המודל באמצעות ה-CLI

רשמו את התיקייה שעברה הידור באמצעות מזהה מודל ייחודי. הרישום מפנה לקבצים הקיימים ואינו מעתיק אותם למטמון:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

בדקו את המודל הרשום:

```bash
foundry model info qwen3-workshop:1
```

השאירו את התיקייה שעברה הידור במקומה כל עוד נעשה שימוש ברישום. `foundry cache cd` משנה את תיקיית המטמון; היא אינה רושמת מודל.

---

### תרגיל 7: הפעלת המודל המותאם אישית באמצעות ה-CLI

התחל הפעלת צ'אט אינטראקטיבית עם מזהה המודל שרשמת:

```bash
foundry run qwen3-workshop:1 --verbose
```

הדגל `--verbose` מציג מידע אבחוני נוסף, שמועיל כשבודקים מודל מותאם אישית בפעם הראשונה. אם טעינת המודל תצליח, תופיע הנחיה אינטראקטיבית. נסה כמה הודעות:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

הקלד `exit` או לחץ על `Ctrl+C` כדי לסיים את ההפעלה.

> **פתרון בעיות:** אם טעינת המודל נכשלת, בדוק את הדברים הבאים:
> - קובץ ה `genai_config.json` נוצר באמצעות בונה המודלים.
> - התיקייה שעברה קומפילציה עדיין נמצאת בנתיב שהועבר אל `foundry model register`.
> - קובצי מודל ONNX נמצאים בספרייה הנכונה.
> - יש לך מספיק זיכרון RAM זמין עבור המודל, סביבת זמן הריצה וספק הביצוע שנבחר.
> - אם המודל פולט `<think>...</think>` תגים, בדוק בתיעוד הספציפי למודל ובתבנית הצ'אט אילו הגדרות חשיבה נתמכות.

---

### תרגיל 8: שאילתת המודל המותאם אישית דרך REST API

אם יצאת מההפעלה האינטראקטיבית בתרגיל 7, ייתכן שהמודל כבר לא טעון. הפעל תחילה את שירות Foundry Local וטען את המודל:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

בדוק באיזו יציאה השירות פועל:

```bash
foundry server status
```

לאחר מכן שלח בקשה (החלף `5273` ביציאה שלך בפועל אם היא שונה):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **הערה ל-Windows:** הפקודה `curl` שלמעלה משתמשת בתחביר של bash. ב-Windows, השתמש במקום זאת בפקודת PowerShell `Invoke-RestMethod` שלהלן.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### תרגיל 9: שימוש במודל המותאם אישית עם OpenAI SDK

אפשר להתחבר למודל המותאם אישית שלך באמצעות בדיוק אותו קוד OpenAI SDK שבו השתמשת עבור המודלים המובנים (ראו [חלק 3](part3-sdk-and-apis.md)). ההבדל היחיד הוא שם המודל.

בכל דוגמה, החלף את `5273` ביציאה שדווחה על ידי `foundry server status` בתרגיל 8. השאר את השירות פועל ואת המודל הרשום טעון בזמן שליחת הבקשה.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **נקודה חשובה:** מודלים רשומים תואמים משתמשים באותו API מקומי. מודלים שונים עשויים לתמוך בתכונות ובפרמטרים שונים של בקשות.

---

### תרגיל 10: בדיקת המודל המותאם אישית עם Foundry Local SDK

רישום באמצעות CLI וקטלוג מודלים שמנוהל באמצעות SDK הן שתי דרכים נפרדות לאיתור מודל מותאם אישית. כדי להתנסות בהסקה שמנוהלת באמצעות SDK, השתמש בדוגמאות Python, JavaScript או C# שבמדריך הקומפילציה [העדכני](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

הגדר את ספריית מטמון המודלים של ה-SDK ל **תיקיית האב** של ספריית המודל שעבר קומפילציה, בחר את `qwen3-workshop:1` מתוך המודלים שבמטמון, ופרוק אותו לאחר השימוש. בדוגמאות שבמדריך נעשה שימוש בשם מודל ובנתיב אחרים, לכן התאם את שניהם לתרגיל הזה. גילוי מודלים דרך מטמון ה-SDK והמרת Qwen3 לא נבדקו מחדש מקצה לקצה עבור סדנה זו.

---

## בחירת מודל לקומפילציה

Qwen3-0.6B משמש כדוגמת ייחוס במעבדה הזו, משום שהוא קטן, מהיר לקומפילציה וזמין בחופשיות תחת רישיון Apache 2.0. עם זאת, אפשר לבצע קומפילציה של מודלים רבים אחרים. הנה כמה הצעות:

| מודל | מזהה Hugging Face | פרמטרים | רישיון | הערות |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | קטן מאוד, קומפילציה מהירה, מתאים לבדיקה |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | איכות טובה יותר, ועדיין מהיר לקומפילציה |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | איכות גבוהה, דורש יותר RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | נדרשת הסכמה לרישיון ב-Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | איכות גבוהה, הורדה גדולה יותר וקומפילציה ממושכת יותר |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | כבר נמצא בקטלוג Foundry Local (שימושי להשוואה) |

> **תזכורת לגבי הרישיון:** בדוק תמיד את רישיון המודל ב-Hugging Face לפני השימוש בו. מודלים מסוימים (כמו Llama) מחייבים אותך להסכים להסכם רישיון ולהתחבר באמצעות `huggingface-cli login` לפני ההורדה.

---

## מושגים: מתי להשתמש במודלים מותאמים אישית

| תרחיש | למה לבצע קומפילציה בעצמך? |
|----------|----------------------|
| **המודל הדרוש לך אינו נמצא בקטלוג** | קטלוג Foundry Local כולל מבחר אוצר. אם המודל הרצוי אינו מופיע בו, בצע את הקומפילציה בעצמך. |
| **מודלים שעברו כוונון עדין** | אם ביצעת כוונון עדין למודל באמצעות נתונים מתחום מסוים, עליך לבצע קומפילציה למשקולות שלך. |
| **דרישות קוונטיזציה מסוימות** | ייתכן שתרצה להשתמש באסטרטגיית דיוק או קוונטיזציה השונה מברירת המחדל של הקטלוג. |
| **גרסאות חדשות יותר של מודלים** | כשמודל חדש מתפרסם ב-Hugging Face, ייתכן שהוא עדיין לא יופיע בקטלוג Foundry Local. ביצוע קומפילציה בעצמך מעניק לך גישה מיידית אליו. |
| **מחקר וניסויים** | התנסות מקומית בארכיטקטורות, גדלים או תצורות שונות של מודלים לפני שמתחייבים לבחירה לשימוש בסביבת ייצור. |

---

## סיכום

במעבדה הזו למדת כיצד:

| שלב | מה עשית |
|------|-------------|
| 1 | התקנת את בונה המודלים ONNX Runtime GenAI |
| 2 | ביצעת קומפילציה של `Qwen/Qwen3-0.6B` מ-Hugging Face למודל ONNX ממוטב |
| 3 | יצרת מטא-נתונים של המודל לצורך גילוי דרך מטמון ה-SDK |
| 4 | רשמת את המודל שעבר קומפילציה באמצעות CLI |
| 5 | הפעלת צ'אט אינטראקטיבי עם המודל המותאם אישית דרך CLI |
| 6 | שלחת שאילתה למודל דרך REST API תואם OpenAI |
| 7 | התחברת באמצעות Python, JavaScript ו-C# בעזרת OpenAI SDK |
| 8 | עיינת בדוגמאות העדכניות של SDK למודלים מותאמים אישית |

מודלים תואמים דורשים ארכיטקטורה נתמכת, נכסי ONNX Runtime GenAI ותצורה מתאימה. ה-API התואם ל-OpenAI מאפשר ללקוחות להשתמש במודל רשום דרך השירות המקומי.

---

## נקודות עיקריות

| מושג | פרטים |
|---------|--------|
| בונה המודלים ONNX Runtime GenAI | ממיר מודלים של Hugging Face לפורמט ONNX עם קוונטיזציה, באמצעות פקודה אחת |
| פורמט ONNX | Foundry Local דורש מודלי ONNX עם תצורת ONNX Runtime GenAI |
| תבניות צ'אט | הטוקנייזר והתבנית של המודל מתארים כיצד לעצב הנחיות |
| יעדי חומרה | בצע קומפילציה עבור CPU, GPU של NVIDIA (CUDA), ‏DirectML (GPU של Windows), או WebGPU, בהתאם לחומרה שלך |
| קוונטיזציה | דיוק נמוך יותר (int4) מקטין את הגודל ומשפר את המהירות במחיר של פגיעה מסוימת בדיוק; fp16 שומר על איכות גבוהה במעבדי GPU |
| תאימות API | מודלים מותאמים אישית משתמשים באותו API תואם OpenAI כמו המודלים המובנים |
| Foundry Local SDK | הגדר את מטמון ה-SDK או את הקטלוג המקומי כדי לגלות מודל מותאם אישית |

---

## קריאה נוספת

| משאב | קישור |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| המדריך של Foundry Local למודלים מותאמים אישית | [קומפילציה של מודלים עבור Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| משפחת המודלים Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| תיעוד Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## השלבים הבאים

המשך אל [חלק 11: קריאה לכלים באמצעות מודלים מקומיים](part11-tool-calling.md) כדי ללמוד כיצד לאפשר למודלים המקומיים שלך לקרוא לפונקציות חיצוניות.

[← חלק 9: תמלול קולי באמצעות Whisper](part9-whisper-voice-transcription.md) | [חלק 11: קריאה לכלים →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->