# ملفات صوتية نموذجية للجزء 9: نسخ الكلام باستخدام Whisper

تستخدم ملفات WAV هذه `pyttsx3` تحويل النص إلى كلام، وتدور موضوعاتها حول **منتجات Zava للأعمال اليدوية** من العرض التوضيحي Creative Writer. أُنشئت الملفات المضمّنة في المستودع على Windows باستخدام SAPI5.

## إنشاء العينات

ثبّت `pyttsx3` في بيئة Python لديك، ثم شغّل أداة الإنشاء من جذر المستودع:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

يتجاوز المولّد الملفات الموجودة وغير الفارغة. لإعادة إنشاء عينة، انقل أولاً ملف WAV المحدد الذي تريد استبداله أو احذفه. تُتجاهل ملفات WAV الجديدة بواسطة Git؛ وتظل العينات الست الموجودة والمتتبعة في المستودع متتبعة.

## الملفات النموذجية

| الملف | السيناريو | المدة في الملفات المضمّنة بالمستودع |
|------|----------|----------|
| `zava-customer-inquiry.wav` | عميل يستفسر عن **Zava ProGrip Cordless Drill** - عزم الدوران، وعمر البطارية، وحقيبة الحمل | 23.4 ثانية |
| `zava-product-review.wav` | عميل يراجع **Zava UltraSmooth Interior Paint** - التغطية، ووقت الجفاف، وانخفاض المركبات العضوية المتطايرة | 34.9 ثانية |
| `zava-support-call.wav` | مكالمة دعم بشأن **Zava TitanLock Tool Chest** - مفاتيح بديلة، وبطانات أدراج إضافية | 30.6 ثانية |
| `zava-project-planning.wav` | هاوٍ للأعمال اليدوية يخطط لبناء سطح في الفناء الخلفي باستخدام **Zava EcoBoard Composite Decking** وأضواء BrightBeam | 38.3 ثانية |
| `zava-workshop-setup.wav` | جولة تعريفية بورشة عمل كاملة تستخدم **منتجات Zava الخمسة جميعها** | 48.9 ثانية |
| `zava-full-project-walkthrough.wav` | جولة موسعة لتجديد المرآب باستخدام **جميع منتجات Zava** (لاختبار الصوت الطويل، راجع [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 ثانية |

## ملاحظات

- يفضّل البرنامج النصي صوتاً إنجليزياً أمريكياً أو صوت David مثبّتاً؛ وإذا لم يتوفر أي منهما، فإنه يستخدم أول صوت مثبّت أو الصوت الافتراضي للمحرك. ويضبط سرعة الكلام على 160 كلمة في الدقيقة. تعتمد مدة الصوت المُنشأ والصوت المستخدم على المنصة والأصوات المثبّتة.
- تشير جميع السيناريوهات إلى منتجات من [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->