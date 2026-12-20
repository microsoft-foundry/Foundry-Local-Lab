# קובצי שמע לדוגמה עבור חלק 9: תמלול דיבור באמצעות Whisper

קובצי WAV אלה משתמשים ב־ `pyttsx3` להמרת טקסט לדיבור, והם עוסקים בנושא **מוצרי DIY של Zava** מהדגמת Creative Writer. הקבצים שנכללו במאגר נוצרו ב-Windows באמצעות SAPI5.

## יצירת הדוגמאות

התקינו את `pyttsx3` בסביבת Python שלכם, ואז הריצו את המחולל מספריית השורש של המאגר:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

המחולל מדלג על קבצים קיימים שאינם ריקים. כדי ליצור מחדש דוגמה, העבירו תחילה או הסירו את קובץ ה-WAV הספציפי שברצונכם להחליף. קובצי WAV חדשים מוחרגים מ-Git; שש הדוגמאות הקיימות שכבר נמצאות במעקב יישארו במעקב.

## קובצי דוגמה

| קובץ | תרחיש | משך הקובץ שבמאגר |
|------|----------|----------|
| `zava-customer-inquiry.wav` | לקוח ששואל על ה־ **מקדחה אלחוטית Zava ProGrip** - מומנט, חיי סוללה, תיק נשיאה | 23.4 שניות |
| `zava-product-review.wav` | לקוח שסוקר את ה־ **צבע הפנים Zava UltraSmooth** - כיסוי, זמן ייבוש, תכולת VOC נמוכה | 34.9 שניות |
| `zava-support-call.wav` | שיחת תמיכה בנושא ה־ **ארגז הכלים Zava TitanLock** - מפתחות חלופיים, כיסויי מגירה נוספים | 30.6 שניות |
| `zava-project-planning.wav` | חובב DIY שמתכנן דק בחצר האחורית עם **לוחות דק מרוכבים Zava EcoBoard** ותאורת BrightBeam | 38.3 שניות |
| `zava-workshop-setup.wav` | סיור מודרך בסדנה שלמה המשתמשת בכל חמשת **מוצרי Zava** | 48.9 שניות |
| `zava-full-project-walkthrough.wav` | סיור מודרך מורחב בשיפוץ מוסך באמצעות **כל מוצרי Zava** (לבדיקות של שמע ארוך, ראו את [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 שניות |

## הערות

- הסקריפט מעדיף קול מותקן באנגלית אמריקאית או את David; אם אף אחד מהם אינו זמין, הוא משתמש בקול המותקן הראשון או בברירת המחדל של המנוע. הוא מגדיר את קצב הדיבור ל-160 מילים בדקה. משך ההקלטה והקול שנוצר תלויים בפלטפורמה ובקולות המותקנים.
- כל התרחישים מתייחסים למוצרים של [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->