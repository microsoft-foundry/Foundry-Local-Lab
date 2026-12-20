# المشكلات المعروفة — ورشة Foundry Local

المشكلات التي واجهناها أثناء إنشاء هذه الورشة واختبارها على جهاز **Snapdragon X Elite (ARM64)** يعمل بنظام Windows، مع Foundry Local SDK v0.9.0 وCLI v0.8.117 و.NET SDK 10.0.

> **آخر تحقق من العتاد:** 2026-03-11. تصف هذه التقارير الإصدارات المذكورة أدناه، وليس بالضرورة SDK الحالي. ولم يُعَد التحقق منها بعد على أجهزة Snapdragon إثر ترحيل SDK. تستخدم عينات JavaScript الحالية SDK 2.5.0.

على Windows، شغّل `.\validate-npu-workaround.ps1` من جذر المستودع لإنشاء عينات C واختبارها# قد تنزّل العينات نماذج. يسجّل البرنامج النصي أي مؤشرات في السجلات مرتبطة بـNPU، لكن هذه المؤشرات وحدها لا تثبت العتاد الذي نُفّذ عليه الاستدلال.

---

## 1. لا يتعرّف ONNX Runtime على وحدة المعالجة المركزية Snapdragon X Elite

**الحالة:** تقرير تاريخي من الجهة المطوّرة [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) أُغلق؛ ولم يُعَد التحقق من السلوك الحالي
**الخطورة:** تحذير (لا يمنع التشغيل)
**المكوّن:** ONNX Runtime / cpuinfo
**إعادة الإنتاج التاريخية:** كل مرة تُشغَّل فيها خدمة Foundry Local على جهاز Snapdragon X Elite الذي خضع للاختبار

مع SDK السابق، أصدرت كل مرة تُشغَّل فيها خدمة Foundry Local تحذيرين:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**التأثير التاريخي:** عمل الاستدلال رغم التحذيرات. ولم يُختبر توافق SDK الحالي مع الجهاز.

**المتوقع:** ينبغي التعرّف على Snapdragon X Elite بوصفها وحدة معالجة مركزية ARM64 مدعومة، من دون إصدار رسائل بمستوى الخطأ.

---

## 2. استثناء NullReferenceException في SingleAgent عند التشغيل الأول

**الحالة:** تقرير تاريخي من الجهة المطوّرة [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) أُغلق؛ ولم يُعَد التحقق من السلوك الحالي
**الخطورة:** حرج (تعطّل)
**المكوّن:** Foundry Local C# SDK + Microsoft Agent Framework
**إعادة الإنتاج التاريخية:** مع الإصدارات المذكورة أدناه، `dotnet run agent` تعطّل مباشرة بعد تحميل النموذج.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**السياق:** في الإصدار التاريخي، استدعى السطر 37 `model.IsCachedAsync(default)`. حدث التعطّل عند التشغيل الأول بعد إيقاف الخدمة. ونجحت عمليات التشغيل اللاحقة باستخدام الرمز نفسه. وقد تغيّرت منذ ذلك الحين العينة وأوامر CLI؛ وما زال الإصدار الحالي بحاجة إلى التحقق على العتاد.

**التأثير:** متقطع — ما يشير إلى وجود حالة تسابق في تهيئة الخدمة أو استعلام الكتالوج في SDK. قد يُرجع الاستدعاء `GetModelAsync()` النتيجة قبل أن تصبح الخدمة جاهزة بالكامل.

**المتوقع:** `GetModelAsync()` ينبغي أن ينتظر حتى تصبح الخدمة جاهزة، أو أن يعيد رسالة خطأ واضحة إذا لم تنتهِ الخدمة من التهيئة.

---

## 3. يتطلب C# SDK تحديد RuntimeIdentifier صراحةً

**الحالة:** تقرير تاريخي من الجهة المطوّرة [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) أُغلق. على Windows x64، أُنشئت نسخة من عينة تستخدم SDK 2.5.0 وشُغّلت لإجراء محادثة باستخدام نموذج مخزّن مؤقتًا، من دون تحديد RID صراحةً. لم يُتحقق بعد من ARM64 وmacOS.
**الخطورة:** نقص في التوثيق
**المكوّن:** `Microsoft.AI.Foundry.Local` حزمة NuGet
**إعادة الإنتاج التاريخية:** أنشئ مشروع .NET 8+ من دون `<RuntimeIdentifier>` ضمن `.csproj`

يفشل الإنشاء مع الرسالة التالية:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**السياق التاريخي:** كانت الإصدارات السابقة من SDK تتضمن ملفات ثنائية أصلية، وتتطلب حل الأصول الخاصة بكل منصة. ولا يثبت اختبار Windows x64 أعلاه ما إذا كان الحل نفسه مطلوبًا على منصات أخرى أو مع إصدارات أخرى من SDK.

هذا موثّق على MS Learn ([كيفية استخدام إكمالات الدردشة الأصلية](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))، حيث تعرض تعليمات التشغيل ما يلي:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

لكن على المستخدمين تذكّر علامة `-r` في كل مرة، ومن السهل نسيانها.

**الحل البديل:** أضف خيارًا احتياطيًا للكشف التلقائي إلى `.csproj` كي يعمل `dotnet run` من دون أي علامات:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` خاصية MSBuild مضمّنة تُحل إلى RID الخاص بالجهاز المضيف تلقائيًا. وتستخدم مشاريع الاختبار الخاصة بـSDK هذا النمط بالفعل. أما علامات `-r` الصريحة فتظل معتمدة عند توفيرها.

> **ملاحظة:** تتضمن الورشة `.csproj` هذا الخيار الاحتياطي، لذا يعمل `dotnet run` مباشرةً على أي منصة.

**المتوقع:** ينبغي أن يتضمن القالب `.csproj` في مستندات MS Learn نمط الكشف التلقائي هذا، حتى لا يحتاج المستخدمون إلى تذكّر علامة `-r` .

---

## 4. Whisper في JavaScript — يعيد تفريغ الصوت ناتجًا ثنائيًا فارغًا/ثنائي

**الحالة:** لم تتكرر مشكلة الناتج/الثنائي الفارغ التاريخي على Windows x64 باستخدام JavaScript SDK 1.2.4 ونموذج مخزّن مؤقتًا `whisper-tiny`؛ إذ أنتج ملف WAV قصير مختلف نصًا مع بعض أخطاء التعرّف، وأبلغ عن مدة صفرية لتسجيل مدته 23.4 ثانية. كما أعاد اختبار قصير الملف باستخدام SDK 2.5.0 `AudioSession` نصًا، لكنه أخطأ في التعرّف على أسماء المنتجات ولم يُرجع مدة. ولم يُتحقق من الملف التاريخي الأصلي بعد.
**الخطورة:** مرتفع
**المكوّن:** تنفيذ Whisper في JavaScript (`foundry-local-whisper.mjs`) / `AudioSession`
**إعادة الإنتاج التاريخية:** مع JavaScript SDK v0.9.x، أعاد `node foundry-local-whisper.mjs` ناتجًا فارغًا أو ثنائيًا بدلًا من تفريغ نصي.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

في البداية، لم يُرجع الملف الصوتي الخامس وحده أي نتيجة؛ أما بدءًا من v0.9.x، فأعادت الملفات الخمسة كلها بايتًا واحدًا (`\ufffd`) بدلًا من النص المفرّغ. وفي اختبار x64 اللاحق، أنتج `zava-customer-inquiry.wav` تفريغًا غير فارغ وخاليًا من أحرف الاستبدال، مع أخطاء في التعرّف على أسماء المنتجات. أما `zava-product-description.wav` التاريخي فغير موجود في ملفات الاختبار الحالية.

**المتوقع:** `AudioSession` ينبغي أن يعيد تفريغًا نصيًا صالحًا للاستخدام. قارن الأسماء والتفاصيل الأخرى بالتسجيل؛ فقد تختلف الدقة باختلاف النماذج والمسارات الصوتية.

---

## 5. إطار العمل المستهدف التاريخي لـC# SDK 0.9.0

**الحالة:** ملاحظة تاريخية حول SDK 0.9.0؛ أُغلق تقرير ذو صلة من الجهة المطوّرة [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) أُغلق
**الخطورة:** نقص في التوثيق
**المكوّن:** `Microsoft.AI.Foundry.Local` حزمة NuGet v0.9.0
**أمر التثبيت:** `dotnet add package Microsoft.AI.Foundry.Local`

لا تتضمن حزمة NuGet سوى إطار عمل مستهدف واحد:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

لم يُضمَّن `net9.0` ولا `net10.0` من TFM. وعلى النقيض، تتضمن الحزمة المصاحبة `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) ما يلي `net8.0`, `net9.0`, `net10.0`, `net472`، و `netstandard2.0`.

### اختبار التوافق

| إطار العمل المستهدف | الإنشاء | التشغيل | ملاحظات |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | مدعوم رسميًا |
| net9.0 | ✅ | ✅ | يُنشأ بتوافق أمامي — ويُستخدم في عينات الورشة |
| net10.0 | ✅ | ✅ | يُنشأ ويعمل بتوافق أمامي مع بيئة تشغيل .NET 10.0.3 |

يُحمَّل التجميع net8.0 على بيئات التشغيل الأحدث عبر آلية التوافق الأمامي في .NET، لذا ينجح الإنشاء. لكن هذا الأمر غير موثّق ولم يختبره فريق SDK.

تتضمن حزمة SDK 2.5.0 المثبّتة `net8.0`, `net9.0` و `netstandard2.0` من التجميعات. تستهدف الورشة .NET 10؛ وقد أُنشئت المشاريع الثلاثة على Windows x64، لكن لم يُعَد التحقق من سلوك وقت التشغيل الحالي على جهاز ARM64 التاريخي. ويسجّل الجدول الاختبارات السابقة فقط.

---

## تفاصيل البيئة

| المكوّن | الإصدار |
|-----------|---------|
| نظام التشغيل | Windows 11 ARM64 |
| العتاد | Snapdragon X Elite (X1E78100) |
| واجهة Foundry Local لسطر الأوامر | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| C الخاصة بـOpenAI# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->