# בעיות ידועות — סדנת Foundry Local

בעיות שנתקלנו בהן בעת בנייה ובדיקה של הסדנה הזו במכשיר **Snapdragon X Elite (ARM64)** המריץ Windows, עם Foundry Local SDK v0.9.0, CLI v0.8.117 ו-.NET SDK 10.0.

> **אימות החומרה האחרון:** 2026-03-11. הדיווחים האלה מתארים את הגרסאות המפורטות להלן, ולא בהכרח את ה-SDK הנוכחי. הם עדיין לא אומתו מחדש בחומרת Snapdragon לאחר המעבר ל-SDK החדש. דוגמאות JavaScript הנוכחיות משתמשות ב-SDK 2.5.0.

ב-Windows, הריצו `.\validate-npu-workaround.ps1` משורש המאגר כדי לבנות ולהפעיל את דוגמאות C# ‎. ייתכן שהדוגמאות יורידו מודלים. הסקריפט מתעד אינדיקציות ביומן הקשורות ל-NPU, אך אינדיקציות אלה לבדן אינן מוכיחות באיזו חומרה בוצעה ההסקה.

---

## 1. מעבד Snapdragon X Elite אינו מזוהה על ידי ONNX Runtime

**מצב:** דיווח היסטורי במעלה הזרם [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) נסגר; ההתנהגות הנוכחית לא אומתה מחדש
**חומרה:** אזהרה (לא חוסם)
**רכיב:** ONNX Runtime / cpuinfo
**שחזור היסטורי:** בכל הפעלה של שירות Foundry Local במכשיר Snapdragon X Elite שנבדק

ב-SDK הקודם, בכל הפעלה של שירות Foundry Local הופיעו שתי אזהרות:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**השפעה היסטורית:** ההסקה עבדה למרות האזהרות. צירוף ה-SDK והמכשיר הנוכחי לא נבדק.

**צפוי:** יש לזהות את Snapdragon X Elite כמעבד ARM64 נתמך בלי להציג הודעות ברמת שגיאה.

---

## 2. חריגת NullReferenceException של SingleAgent בהרצה הראשונה

**מצב:** דיווח היסטורי במעלה הזרם [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) נסגר; ההתנהגות הנוכחית לא אומתה מחדש
**חומרה:** קריטית (קריסה)
**רכיב:** Foundry Local C# SDK + Microsoft Agent Framework
**שחזור היסטורי:** בגרסאות המפורטות להלן, `dotnet run agent` קרס מיד לאחר טעינת המודל.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**הקשר:** בגרסה ההיסטורית, שורה 37 קראה ל- `model.IsCachedAsync(default)`. הקריסה התרחשה בהרצה הראשונה לאחר עצירת השירות. הרצות נוספות עם אותו קוד הצליחו. מאז השתנו הדוגמה ופקודות ה-CLI; הגרסה הנוכחית עדיין זקוקה לאימות בחומרה.

**השפעה:** לסירוגין — הדבר מרמז על תנאי מרוץ באתחול השירות או בשאילתת הקטלוג של ה-SDK. הקריאה ל- `GetModelAsync()` עשויה לחזור לפני שהשירות מוכן לחלוטין.

**צפוי:** `GetModelAsync()` אמור להמתין עד שהשירות יהיה מוכן, או להחזיר הודעת שגיאה ברורה אם השירות עדיין לא סיים אתחול.

---

## 3. C# ה-SDK דורש RuntimeIdentifier מפורש

**מצב:** דיווח היסטורי במעלה הזרם [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) נסגר. ב-Windows x64, עותק של דוגמה המשתמשת ב-SDK 2.5.0 נבנה והריץ צ'אט עם מודל שמור במטמון ללא RID מפורש. ARM64 ו-macOS עדיין לא אומתו.
**חומרה:** פער בתיעוד
**רכיב:** `Microsoft.AI.Foundry.Local` חבילת NuGet
**שחזור היסטורי:** צרו פרויקט ‎.NET 8+ ללא `<RuntimeIdentifier>` ב- `.csproj`

הבנייה נכשלת עם:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**הקשר היסטורי:** ה-SDK הקודם כלל קבצים בינאריים מקוריים, ודרש איתור של נכסים ספציפיים לפלטפורמה. הבדיקה של Windows x64 לעיל אינה קובעת אם נדרש אותו פתרון עוקף בפלטפורמות אחרות או בגרסאות אחרות של ה-SDK.

הדבר מתועד ב-MS Learn ([כיצד להשתמש בהשלמות צ'אט מקוריות](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), כאשר בהוראות ההרצה מוצג:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

עם זאת, המשתמשים צריכים לזכור את הדגל `-r` בכל פעם, וקל לשכוח אותו.

**פתרון עוקף:** הוסיפו fallback לזיהוי אוטומטי אל ה- `.csproj` כדי ש- `dotnet run` יעבוד ללא דגלים:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` הוא מאפיין MSBuild מובנה שמוגדר אוטומטית ל-RID של המחשב המארח. פרויקטי הבדיקה של ה-SDK עצמו כבר משתמשים בתבנית הזו. דגלי `-r` מפורשים עדיין תקפים כאשר מספקים אותם.

> **הערה:** הסדנה `.csproj` כוללת את ה-fallback הזה, כך ש- `dotnet run` יפעל מיד בכל פלטפורמה.

**צפוי:** תבנית ה- `.csproj` בתיעוד MS Learn אמורה לכלול את תבנית הזיהוי האוטומטי הזו, כדי שהמשתמשים לא יצטרכו לזכור את הדגל `-r` .

---

## 4. Whisper ב-JavaScript — תמלול שמע מחזיר פלט ריק/בינארי

**מצב:** הפלט הבינארי הריק ההיסטורי/לא שוחזר ב-Windows x64 עם JavaScript SDK 1.2.4 ו- `whisper-tiny`שמור במטמון; קובץ WAV קצר אחר הניב טקסט עם מספר שגיאות בזיהוי ודיווח על משך אפס להקלטה באורך 23.4 שניות. גם בדיקת SDK 2.5.0 לקובץ קצר החזירה טקסט, אך זיהתה באופן שגוי שמות מוצרים ולא החזירה משך. הקובץ ההיסטורי המקורי עדיין לא אומת. `AudioSession` חומרה
**משמעותית:** רכיב
**מימוש Whisper ב-JavaScript:** שחזור היסטורי (`foundry-local-whisper.mjs`) / `AudioSession`
**ב-JavaScript SDK v0.9.x,:** החזיר פלט ריק או בינארי במקום תמלול טקסט. `node foundry-local-whisper.mjs` במקור, רק קובץ השמע החמישי החזיר פלט ריק; החל מ-v0.9.x, כל חמשת הקבצים החזירו בייט יחיד

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

במקום טקסט מתומלל. בבדיקת x64 המאוחרת יותר, (`\ufffd`) הפיק תמלול לא ריק ללא תווי החלפה, אף ששמות מוצרים זוהו באופן שגוי. הקובץ ההיסטורי `zava-customer-inquiry.wav` אינו קיים בקובצי הבדיקה הנוכחיים. `zava-product-description.wav` צפוי

**אמור להחזיר תמלול טקסט שימושי. השוו שמות ופרטים אחרים להקלטה; הדיוק עשוי להשתנות בין מודלים ורצועות.:** `AudioSession` 5. מסגרת היעד של C ההיסטורי

---

## SDK 0.9.0# מצב

**תצפית היסטורית ב-SDK 0.9.0; דיווח קשור במעלה הזרם:** microsoft [Foundry-Local/נסגר#499](https://github.com/microsoft/Foundry-Local/issues/499) חומרה
**פער בתיעוד:** רכיב
**חבילת NuGet v0.9.0:** `Microsoft.AI.Foundry.Local` פקודת התקנה
**חבילת NuGet כוללת מסגרת יעד אחת בלבד::** `dotnet add package Microsoft.AI.Foundry.Local`

לא

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

או `net9.0` כלולים TFM. לעומת זאת, החבילה הנלווית `net10.0` v1.0.0-rc3 `Microsoft.Agents.AI.OpenAI` (כוללת) , ו- `net8.0`, `net9.0`, `net10.0`, `net472`בדיקות תאימות `netstandard2.0`.

### מסגרת יעד

| בנייה | הרצה | הערות | net8.0 |
|-----------------|-------|-----|-------|
| נתמך באופן רשמי | ✅ | ✅ | net9.0 |
| נבנה באמצעות תאימות קדימה — משמש בדוגמאות הסדנה | ✅ | ✅ | net10.0 |
| נבנה ופועל באמצעות תאימות קדימה עם סביבת זמן הריצה .NET 10.0.3 | ✅ | ✅ | מכלול net8.0 נטען בסביבות זמן ריצה חדשות יותר באמצעות מנגנון התאימות קדימה של .NET, ולכן הבנייה מצליחה. עם זאת, הדבר אינו מתועד ואינו נבדק על ידי צוות ה-SDK. |

חבילת SDK 2.5.0 המותקנת מכילה

וגם `net8.0`, `net9.0` מכלולים. הסדנה מכוונת ל-.NET 10; כל שלושת הפרויקטים נבנו ב-Windows x64, אך ההתנהגות הנוכחית בזמן ריצה במכשיר ARM64 ההיסטורי לא אומתה מחדש. הטבלה מתעדת רק את הבדיקות הקודמות. `netstandard2.0` פרטי הסביבה

---

## רכיב

| גרסה | מערכת הפעלה |
|-----------|---------|
| Windows 11 ARM64 | חומרה |
| Snapdragon X Elite | X1E78100 (Foundry Local CLI) |
| Foundry Local SDK | 0.8.117 |
| C (Microsoft.Agents.AI.OpenAI#) | 0.9.0 |
| 1.0.0-rc3 | OpenAI C |
| SDK# .NET SDK | 2.9.0 |
| foundry-local-sdk | 9.0.312, 10.0.104 |
| Python (0.5.x) | foundry-local-sdk |
| JS (0.9.x) | Node.js |
| ONNX Runtime | 18+ |
| 1.18+ | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->