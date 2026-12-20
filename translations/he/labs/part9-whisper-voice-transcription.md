![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# חלק 9: תמלול דיבור באמצעות Whisper ו-Foundry Local

> **מטרה:** להשתמש במודל Whisper מקומי כדי להמיר הקלטת שמע לטקסט, ואז להשוות את התמלול למה שנאמר.

## סקירה כללית

בתרגילים הקודמים שלחתם טקסט למודל צ'אט. כאן תשתמשו במקום זאת במודל דיבור-לטקסט: הוא מקבל הקלטה ומחזיר את המילים שהוא מזהה.

הדוגמאות של Python, JavaScript ו-C# נטענות `whisper-medium` באמצעות Foundry Local ומתמללות קבצים במכשיר שלכם. ייתכן שבהרצה הראשונה יהיה צורך בחיבור לאינטרנט כדי להוריד את תלויות ה-SDK ואת המודל.

---

## מטרות הלמידה

בסוף התרגיל תוכלו:

- להסביר את ההבדל בין יצירת צ'אט לבין המרת דיבור לטקסט.
- להכין מודל שמע ולהריץ דוגמת תמלול בשפה שתבחרו.
- להשוות תמלול למקור ולזהות שגיאות בזיהוי.
- לתאר את הגישות השונות לטיפול בשמע ארוך שבהן משתמשות הדוגמאות.

---

## דרישות מוקדמות

השלימו את [חלק 2: היכרות מעמיקה עם Foundry Local SDK](part2-foundry-local-sdk.md) ואת [חלק 3: ערכות SDK וממשקי API](part3-sdk-and-apis.md). בחרו מסלול שפה אחד וודאו שיש במכשיר שלכם מספיק מקום בדיסק עבור המודל.

| מסלול | סביבת ריצה | דוגמה |
|-------|---------|--------|
| Python | Python 3.11–3.14 בהתאם לדרישות הסדנה | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 ואילך | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **הערה:** זמינות המודל, גודל ההורדה והחומרה התואמת עשויים להשתנות. הדוגמאות מבקשות את `whisper-medium` הכינוי; ה-SDK בוחר גרסה זמינה. דוגמת C# מאתרת גם ספקי ביצוע ורושמת אותם אם צריך.

---

## איך התמלול עובד

חשבו על המודל כעל מאזין שרושם הערות. הקלטה נכנסת למודל הדיבור, שמפיק תמלול טקסט. בניגוד לדוגמאות הצ'אט, המשימה הזאת לא מתחילה בהודעת משתמש למודל שיחה.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

הדוגמאות יוצרות פריט שמע מנתיב הקובץ ושולחות אותו אל ממשק `AudioSession`המקורי. שלושתן מבקשות תמלול באנגלית. דוגמת C# צורכת באופן פנימי מקטעי דיבור מוזרמים, ואז מדפיסה את התמלול המלא עבור כל קובץ או מקטע.

| שלב | דוגמת Python | דוגמת JavaScript | דוגמת C# # |
|------|---------------|-------------------|-----------|
| בחירת מודל | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| הכנה | `model.download()` ו `model.load()` | `model.download()` ו `model.load()` | `model.DownloadAsync()` ו `model.LoadAsync()` |
| תמלול | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| קריאת הטקסט | `transcription_text(response)` מחלצת טקסט מפריטי התגובה | איתור פריט ה `speechResult` וקריאה של `result.text` | הדוגמה מחברת את ערכי ה `SpeechSegmentItem.Text` ערכים |

> **הערה:** [הנחיות השמע של Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) מציגות הפעלות שמע מקוריות ופריטי שמע. דוגמת Python מטפלת גם בטקסט בתוך `MessageItem` תגובות.

---

## תרגיל 1 - הכנת שמע

אפשר להשתמש בהקלטת WAV קצרה משלכם או ליצור את שש הקלטות Zava של הסדנה. המחולל משתמש ב `pyttsx3` ובקול סינתזת דיבור שהותקן במערכת; ההגדרה המתועדת עבור Windows משתמשת ב-SAPI5. מאפייני הקול והשמע שנוצרו תלויים במחשב.

משורש המאגר, צרו סביבת Python והפיקו את הקבצים. אם כבר יש לכם קובץ WAV מתאים, תוכלו לדלג על השלב הזה.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **פתרון בעיות:** נדרשים מנוע דיבור וקול תקינים של המערכת. אם יצירת הקבצים נכשלת, השתמשו במקום זאת בקובץ PCM WAV קצר משלכם. קובצי דוגמה קיימים שאינם ריקים מדולגים על ידי המחולל.

הקבצים נשמרים ב `samples/audio/`:

| קובץ | תרחיש |
|------|----------|
| `zava-customer-inquiry.wav` | שאלה על מקדחה נטענת |
| `zava-product-review.wav` | ביקורת על צבע פנים |
| `zava-support-call.wav` | בקשת תמיכה בנוגע לארגז כלים |
| `zava-project-planning.wav` | תכנון פרויקט דק עץ |
| `zava-workshop-setup.wav` | תיאור של סדנה |
| `zava-full-project-walkthrough.wav` | סיור ארוך יותר בפרויקט שיפוץ |

המילים הצפויות נמצאות ב `samples/audio/generate_samples.py`. שמרו אותן בהישג יד כדי לבדוק מה המודל שמע.

### הבנת קובץ ה-WAV שלכם

קובץ WAV הוא מכל שמע. **PCM** היא אחת הדרכים לאחסן בו צליל לא דחוס. ה **קצב הדגימה** הוא מספר מדידות הצליל בשנייה: 16 kHz פירושו 16,000 מדידות בכל שנייה. **מונו** פירושו ערוץ שמע אחד.

להקלטת התחלה, נסו קובץ PCM WAV קצר, ברור בדיבור, בקצב 16 kHz, במונו וב-16 סיביות. זהו קלט בדיקה מעשי, אך אין בכך הבטחה לתאימות או לדיוק. הדוגמאות אינן מבצעות דגימה מחדש לקלט שלכם באופן מפורש. Python קוראת קובצי PCM WAV באמצעות המודול התקני `wave` . JavaScript ו-C# קוראות את מקטעי RIFF של קובץ ה-WAV כדי לאתר את הפורמט ואת נתוני השמע, גם כאשר קיימים מקטעים נוספים.

אפשר לבדוק את המאפיינים של קובץ PCM WAV באמצעות המודול התקני של Python `wave` . משורש המאגר, החליפו את הנתיב לדוגמה בקובץ שלכם במידת הצורך:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

אותה פקודה פועלת גם ב-PowerShell; השאירו את הלוכסנים קדימה בתוך מחרוזת Python. לרוחב של דגימת 16 סיביות נדרשים שני בתים. הבדיקה הזאת מדווחת על מאפיינים בסיסיים; היא אינה מבטיחה שהמודל יקבל את השמע או יתמלל אותו במדויק. אם `wave` אינו יכול לפתוח את ההקלטה שלכם, ייצאו קובץ PCM WAV תואם ונסו שוב.

---

## תרגיל 2 - הרצת דוגמה

כל דוגמה מקבלת נתיב לקובץ אחד. אם לא מציינים נתיב, היא מחפשת את כל קובצי `zava-*.wav` בתיקייה `samples/audio/`. התחילו בהקלטה קצרה כדי שתוכלו לבדוק את התוצאה לפני שתנסו הקלטה ארוכה יותר.

### Python

התקינו את הדרישות בסביבת Python שבחרתם, ואז הריצו את הדוגמה משורש המאגר:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

ב-PowerShell הנתיבים המקבילים משתמשים בלוכסנים הפוכים:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

התוכנית מורידה את המודל אם הוא לא נמצא במטמון, טוענת אותו, מדפיסה את הטקסט שזוהה וסוגרת את הפעלת השמע. עבור קבצים שאורכם עולה על 30 שניות, היא יוצרת מקטעי PCM WAV זמניים ומחברת את התמלולים שלהם. היא מנקה את התיקייה הזמנית כשמקטע ההקשר של המקטעים מסתיים, ומשחררת את המודל וסוגרת את המנהל בתוך בלוק `finally` .

### JavaScript

התקינו את התלויות מתיקיית JavaScript, ואז הריצו את הדוגמה משורש המאגר:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

ב-PowerShell, השתמשו באותן פקודות עם `javascript\foundry-local-whisper.mjs` ו `samples\audio\zava-customer-inquiry.wav` בפקודה האחרונה.

הדוגמה יוצרת אובייקט `AudioSession`, מגדירה את שפת הבקשה ל `"en"`, ומדפיסה את הטקסט של פריט ה `speechResult` . היא משחררת את המשאבים של ההפעלה ושל המנהל ומבטלת את טעינת המודל ב `finally`; היא לא מפעילה שירות אינטרנט.

### C#

הריצו את הפרויקט הקיים משורש המאגר. `whisper` בוחר את התרגיל הזה בנתב הפקודות של הפרויקט:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

נתיב PowerShell המקביל הוא:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

הדוגמה יוצרת `AudioSession`מקורי, מגדירה את השפה ל `"en"` דרך `RequestOptions`, ומפעילה הזרמה. היא אוספת טקסט של `SpeechSegmentItem` לפני הדפסת התמלול. ההפעלה משוחררת והמודל נפרק לאחר עיבוד מוצלח.

> **פתרון בעיות:** אם המודל חסר בקטלוג או לא ניתן לטעון אותו, בדקו את המכשיר, סביבת הריצה, שטח הדיסק וההתקנה של Foundry Local. הורדת המודל הראשונה עשויה להימשך כמה דקות.

---

## תרגיל 3 - מעקב אחר הקוד

כעת עקבו אחר ההקלטה מבחירת המודל ועד לתמלול. קטעי הקוד שלהלן לקוחים מהדוגמאות הקיימות ואינם תוכניות עצמאיות; כדי לכלול את ההגדרה ואת הניקוי, הריצו את הקבצים מתרגיל 2.

### מתחילים במודל

ב-Python, הכינוי הוא השם הידידותי שבעזרתו מוצאים את המודל בקטלוג:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

הדוגמה המלאה בודקת אם המודל חסר, מורידה אותו אם צריך וטוענת אותו. ההכנה הזאת הופכת את המודל לזמין להפעלת שמע.

### הוספת בקשה

דוגמת Python מייצגת הקלטה או מקטע כפריט שמע. הקטע הזה משתמש ב `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` מציין את הקובץ שיש לתמלל. הדוגמה המלאה יוצרת וסוגרת את הבקשה במנהל הקשר, כפי שמוצג בהמשך.

### עיבוד הבקשה

ההפעלה מנהלת את פעולת התמלול. מנהל ההקשר של `audio_chunks()` מספק את הנתיב המקורי עבור קובץ קצר, או את נתיבי המקטעים הזמניים עבור קובץ ארוך יותר; מנהלי ההקשר של הבקשה והתגובה משחררים את המשאבים שלהם לאחר השימוש:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

אפשרויות ההפעלה מבקשות תמלול באנגלית. פונקציית העזר קוראת מסגרות WAV באמצעות `wave` ומנקה את התיקייה הזמנית כשההקשר מסתיים, גם במקרה של חריגה. פונקציית העזר של הדוגמה מחברת טקסט מתוך `transcription_text()` ו `SpeechResultItem` תגובות, וכן מתוך חלקי `TextItem` בתוך `TextItem` היא מעלה שגיאה אם לא מוחזרים פריטי טקסט של תמלול. `MessageItem`פנימיים.

### השוואה להפעלה של JavaScript

גם דוגמת JavaScript משתמשת בהפעלה מקורית. הקטע הזה מניח ש `AudioSession`, `Request`, ו `Item` מיובאים ושהמודל כבר נטען:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

ה `audioPath` מצביע על קובץ ה-WAV הקצר המקורי או על אחד המקטעים הזמניים של הקלטה ארוכה יותר. הדוגמה המלאה יוצרת הפעלה אחת ומשתמשת בה מחדש עבור כל קובץ או מקטע.

### השוואה להפעלת C# #

גם דוגמת C# משתמשת בהפעלה מקורית, אך מבקשת תוצאות זורמות. פונקציית העזר שלה אוספת כל מקטע לתמלול במקום להדפיס מקטעים כשהם מגיעים. הקטע הזה מניח שההפעלה כבר נוצרה והזרמה כבר הופעלה:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

פונקציית העזר המלאה מחזירה `transcript.ToString()`. שחרור פריטי התגובה, התגובה הסופית וההפעלה משחרר את המשאבים שלהם.

---

## תרגיל 4 - השוואת הקלטות קצרות וארוכות

תחילה השוו את התמלול הקצר לטקסט שבמחולל. שימו לב במיוחד לשמות מוצרים, למספרים ולמונחים טכניים. פלט המודל עשוי להשתנות, ולכן תמלול שנשמע סביר אינו בהכרח נכון.

בבדיקת Windows x64 עם JavaScript SDK 2.5.0, הקלטה קצרה הניבה טקסט אך שמות מוצרים זוהו באופן שגוי; משך השמע לא הוחזר. הזמן שדוגמת הקוד מדפיסה הוא זמן העיבוד, ולא משך ההקלטה.

לאחר מכן נסו הקלטה ארוכה יותר ושימו לב להבדלים בין המימושים:

| מסלול | הגישה לטיפול בשמע ארוך במאגר |
|-------|---------------------------------------|
| Python | משתמשת ב `wave` כדי לקרוא מסגרות PCM WAV, כותבת מקטעים זמניים עבור קבצים שאורכם עולה על 30 שניות ומחברת את התמלולים שלהם. |
| JavaScript | מאתרת את מקטעי הפורמט והנתונים בקובץ PCM WAV, כותבת מקטעים זמניים עבור קבצים שאורכם עולה על 30 שניות ומחברת את התמלולים שלהם. |
| C# | מאתרת את מקטעי הפורמט והנתונים בקובץ PCM WAV ומשתמשת במקטעים זמניים של 30 שניות לפני חיבור התוצאות. |

> **חשוב:** חלוקה למקטעים אינה מבטיחה תמלול מלא. בבדיקת Windows x64, דוגמאות `whisper-medium` Python ו-JavaScript הגיעו לסוף ההקלטה הארוכה אך השמיטו קטעים משמעותיים מתוכה. השוואה של 15 שניות שחזרה יותר מההקלטה הזאת, אך החמיצה יותר מילים בשתי הקלטות אחרות. בדקו את התמלול כולו מול המקור, ולא רק את ההתחלה ואת הסוף. התוצאות עשויות להשתנות בהתאם למודל ולמכשיר.

מחלקי המקטעים של JavaScript ו-C# תומכים בקובצי PCM WAV לא דחוסים עם דגימות של 8, 16, 24 או 32 סיביות; הם דוחים פורמטים פגומים או שאינם נתמכים. אין במאגר דוגמאות מבוססות לתמיכה בשמע דחוס, MP3 או M4A. כל שלוש הדוגמאות מנקות קובצי מקטעים זמניים לאחר העיבוד, גם אם התמלול נכשל. השתמשו רק בהקלטות שאתם מורשים לעבד.

### נסו את דוגמאות האצווה

לאחר שקובץ קצר פועל, הריצו את הדוגמה שבחרתם **ללא ארגומנט של קובץ** משורש המאגר. היא מאתרת כל קובץ `zava-*.wav` כולל הסיור הארוך יותר, אם הוא קיים:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

ב-PowerShell השתמשו ב `python python\foundry-local-whisper.py` או ב `node javascript\foundry-local-whisper.mjs`; הפקודה של C# זהה. פקודות אלה עשויות להימשך זמן רב: הריצו רק את המסלול שברצונכם לבדוק.

### השוואה למה ששמעתם

1. בחרו דוגמה קצרה ואתרו את קובץ ה `text` שלה בתיקייה `samples/audio/generate_samples.py`. קראו את המקור בזמן שאתם מאזינים להקלטה.
2. השווה את התמלול לטקסט הזה. שים לב לשם מוצר, למספר או למונח טכני אחד שהמודל זיהה נכון ולאחד שפספס. אם אין טעויות, נסה הקלטה אחרת.
3. אם הגדרת מסלול שפה נוסף, הפעל את **אותו קובץ WAV** באמצעותו והשווה בין ההשמטות לניסוח. ההבדלים עשויים לנבוע מנתיב הבקשה או מגרסת המודל; זהו תרגיל תצפית, לא בדיקת שקילות.
4. אפשר גם לתמלל `zava-full-project-walkthrough.wav` במפורש. חפש הודעות על מקטעים במסלול שבחרת, ואז בדוק את ההתחלה, גבול שנראה לעין ואת הסוף מול המקור. עצור ובדוק אם העיבוד נכשל; פלט מוצלח אינו מוכיח שכל התוכן כוסה.

> **טיפ:** מקטע הוא חלק קצר מהקלטה. שלוש הדוגמאות מחלקות הקלטות ארוכות בנקודות קבועות של 30 שניות, ולא בגבולות של משפטים, ולכן מילים או הקשר סמוך לנקודת הפיצול עלולים ללכת לאיבוד או להשתנות.

### שאלות למחשבה

1. אילו מילים המודל שמע לא נכון, וכיצד אפשר לבדוק אותן?
2. איזה מידע עלול ללכת לאיבוד כשמשפט חוצה גבול בין מקטעים?
3. מדוע ייתכן שצריך לבדוק תמלול בידי אדם לפני שמשתפים אותו?

---

## תרגיל 5 - ניסוי ופתרון בעיות

נסה שינוי קטן בקלט שלך ובחן את התוצאה. חדר שקט, דיבור ברור והקלטה קצרה יקלו עליך להבין אם צינור העיבוד פועל.

1. **הקלט משפט קצר:** שמור קובץ PCM WAV באמצעות כלי ההקלטה הרגיל שלך, בדוק את המאפיינים שלו כפי שעשית בתרגיל 1, והעבר את הנתיב שלו לאחת הדוגמאות. השווה את התמלול למשפט שלך.
2. **שנה את הנושא:** נסה דוגמת Zava אחרת או הקלטה משלך שיש לך הרשאה להשתמש בה. בדוק אם שמות ומספרים מזוהים באופן אמין.
3. **השתמש בטקסט במשימת צ'אט:** לאחר שבדקת את התמלול לאיתור שגיאות, הדבק קטע קצר ממנו בדוגמת צ'אט מחלק 3 ובקש סיכום. השווה את הסיכום לתמלול; הסיכום עלול להוסיף טעויות.

אם התוצאה אינה מה שציפית, השתמש בתסמין כדי לצמצם את הצעד הבא:

| תסמין | מה לבדוק |
|---------|---------------|
| הקובץ לא נמצא או שאין דוגמאות | הפעל מתיקיית השורש של המאגר, בדוק את הנתיב ואת הסיומת, או צור את קובצי ה-WAV לדוגמה בתרגיל 1. |
| ההורדה או הטעינה של המודל נכשלת | בדוק את החיבור לרשת לצורך ההורדה הראשונית, את שטח הדיסק הזמין, את גרסת סביבת הריצה ואת התמיכה בהתקן. דוגמת C# הפלט מדווח גם על מצב הגדרת ספק הביצוע. |
| אי אפשר לקרוא את קובץ ה-WAV או לחלק אותו למקטעים | בדוק את הפורמט ואת משך הקובץ; ייצא קובץ PCM WAV לא דחוס ונסה שוב. |
| תמלול ריק או לא מדויק | נסה הקלטה קצרה וברורה באנגלית, בדוק את הגדרת השפה והשווה למקור. Python מדווחת על שגיאה אם התגובה שלה אינה מכילה פריטי טקסט של תמלול. |
| נראה שהפלט הארוך אינו שלם | השווה את התמלול כולו למקור. נסה הקלטות קצרות יותר או מקטעים קצרים יותר שהוכנו ידנית, ולאחר מכן בדוק גם את התוצאות האלה; אין ערובה שמקטעים קצרים יותר יהיו שלמים. |

---

## נקודות עיקריות

עברת מהנחיית טקסט לקלט שמע, תוך שמירה על הסקה מקומית. הקטלוג עדיין מסייע למצוא ולטעון מודל, אך התמלול משתמש בממשקי API ייעודיים לשמע.

דוגמאות המאגר משתמשות בנתיבי בקשת שמע שונים ובדרכים שונות לטיפול בקבצים ארוכים. השווה בין התוצאות שלהן במקום להניח שהדיוק או הכיסוי שלהן זהים.

| מושג | מה חשוב לזכור |
|---------|------------------|
| הכנת המודל | בחר, הורד במידת הצורך וטען `whisper-medium`. |
| שפה | כל שלוש הדוגמאות מבקשות אנגלית. בדוק תמיד את הפלט. |
| טיפול בשמע | כל שלוש הדוגמאות מחלקות קובצי PCM WAV ארוכים יותר למקטעים; Python משתמשת ב־ `wave`, ואילו JavaScript ו־C# מאתרות את מקטעי הפורמט והנתונים של RIFF. |
| אימות | לא נקבעו שקילות בעיבוד שמע ארוך או דיוק בתמלול. |

---

## משאבים

- [Microsoft Learn: תמלול קובצי שמע באמצעות Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: שילוב עם ערכות SDK להסקה](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [ערכת ה-SDK של Foundry Local ל-Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## השלב הבא

המשך אל [חלק 10: שימוש במודלים מותאמים אישית או במודלים של Hugging Face](part10-custom-models.md) כדי ללמוד כיצד להביא מודל אחר אל Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->