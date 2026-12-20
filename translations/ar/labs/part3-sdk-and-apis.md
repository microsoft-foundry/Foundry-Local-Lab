![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 3: استخدام Foundry Local SDK مع OpenAI

> **الهدف:** الاتصال بنموذج محلي ومشاهدة استجابة متدفقة.

## نظرة عامة

في الجزء 2 تعرّفت إلى كيفية إعداد Foundry Local SDK لنموذج. في هذا المختبر، ستطرح عليه سؤالًا عبر جلسة أصلية أو عميل متوافق مع OpenAI.

يتولى SDK إدارة **طبقة التحكم**: من العثور على النموذج وتنزيله وتحميله. أما بالنسبة إلى **طبقة البيانات**, فيمكن لعميل OpenAI إرسال طلب محادثة إلى خدمة الويب المحلية الاختيارية، بينما تعمل الجلسة الأصلية داخل العملية. اختر Python أو JavaScript أو C#.

![بنية SDK](../../../translated_images/ar/part3-sdk-architecture.9925e51f20a277e5.webp)

## أهداف التعلّم

بحلول نهاية هذا المختبر، ستتمكن من:

- إعداد نموذج باستخدام Foundry Local SDK.
- وصف خدمة الويب الاختيارية وعنوان URL المحلي الخاص بها.
- إرسال طلب إكمال محادثة باستخدام جلسة أصلية أو عميل OpenAI SDK.
- شرح اختلاف البث عن استلام استجابة كاملة.
- مقارنة المحادثة الأصلية داخل العملية مع HTTP المتوافق مع OpenAI.

---

## المتطلبات الأساسية

أكمل [الجزء 1](part1-getting-started.md) و [الجزء 2](part2-foundry-local-sdk.md). ثبّت Python 3.11–3.14 أو Node.js 22 أو إصدارًا أحدث، أو .NET 10 SDK للمسار الذي اخترته. ويغطي نطاق إصدارات Python أيضًا تبعية Agent Framework في متطلبات ورشة العمل.

يستهدف مشروع C# الإصدار .NET 10. راجع [دورة حياة .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

ستحتاج إلى اتصال بالإنترنت لتنزيل الحزم والنماذج لأول مرة. يختلف توفر النماذج ودعم الأجهزة؛ استخدم `foundry model list` للاطلاع على الأسماء المستعارة المتاحة لجهازك.

---

## تمارين المختبر

### التمرين 1: إعداد بيئتك

استخدم بيان التبعيات المرفق بالعينة التي اخترتها. يضمن ذلك توافق واجهة API المثبتة مع العينة بدلًا من خلط أجيال مختلفة من SDK.

<details>
<summary><b>🐍 Python</b></summary>

من جذر المستودع، أنشئ بيئة افتراضية وفعّلها:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

على macOS أو Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

الحزمة الحالية من Foundry هي `foundry-local-sdk`، ويتم استيرادها باسم `foundry_local_sdk`; `openai` توفر العميل. أما `foundry_local` و `FoundryLocalManager(alias)` فهما واجهتا API قديمتان. راجع [دليل الترحيل](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

يثبّت المشروع `foundry-local-sdk` و `openai`. ويحدد ملف `package.json` إصدار SDK؛ فتحقّق منه قبل استخدام مثال من إصدار آخر.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

يستخدم المشروع حزم Foundry Local وOpenAI NuGet. للمشاريع الجديدة، استخدم [إعداد مشروع SDK الحالي](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) وإرشادات موفر التنفيذ الخاصة بكل منصة. تُعد ملفات المشاريع الأقدم التي تشير إلى الحزمة `0.9.x` WinML قديمة؛ فلا تدمج إعداداتها مع إرشادات SDK الحالية دون ترحيلها.

</details>

### التمرين 2: تشغيل إكمال محادثة متدفقة

افتح العينة الكاملة للمسار الذي اخترته وتتبع هذه الخطوات قبل تشغيلها:

1. **تهيئة المدير** والحصول على نموذج بالاسم المستعار من كتالوجه.
2. **تنزيل النموذج وتحميله** ليصبح جاهزًا للاستدلال.
3. **اختيار مسار الطلب:** يستخدم Python وC# خدمة الويب المحلية وعميل OpenAI. ينشئ JavaScript `ChatSession`، ولذلك لا يشغّل خدمة الويب.
4. **إرسال إكمال محادثة** باستخدام النموذج المحمّل. اطبع كل جزء نصي عند وصوله، ثم أجرِ التنظيف.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

اقرأ [`foundry-local.py`](../../../python/foundry-local.py)، ثم شغّله من المجلد `python` :

```bash
python foundry-local.py
```

ابحث عن `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`و `model.download()` / `model.load()`. بعد `manager.start_web_service()`، تنشئ العينة عنوان URL الأساسي لـ OpenAI انطلاقًا من `manager.urls[0]`. مفتاح API هو عنصر نائب لنقطة النهاية المحلية هذه.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

اقرأ [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)، ثم شغّله من المجلد `javascript` :

```bash
node foundry-local.mjs
```

قيمة الإرجاع من `FoundryLocalManager.create()`. تحصل العينة على نموذج وتحمله عبر `manager.catalog`، ثم تنشئ `ChatSession` و `Request`. وتطبع حلقة `for await` عناصر النص من `processStreamingRequest()`. ويجري تنظيف الجلسة والنموذج والمدير في `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

اقرأ [`BasicChat.cs`](../../../csharp/BasicChat.cs). يشغّل موجّه المستودع هذه العينة من المجلد `csharp` :

```bash
dotnet run chat
```

اتبع `CreateAsync`، والبحث في الكتالوج، والتنزيل والتحميل، ثم استدعاء OpenAI `ChatClient` . للاطلاع على مثال حديث آخر، راجع [مثال C# الرسمي لخادم الويب](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

من المفترض أن ترى استجابة لسؤال عن النسبة الذهبية. تختلف الصياغة الدقيقة. قد يستغرق تنزيل نموذج أو موفّرات التنفيذ بعض الوقت عند التشغيل لأول مرة؛ وإذا لم يتوفر اسم مستعار، فاختر نموذج محادثة آخر من الكتالوج.

> **استكشاف الأخطاء وإصلاحها:** إذا تعذّر على عميل OpenAI الاتصال، فتحقق من بدء خدمة الويب قبل قراءة عنوان URL، ومن استخدام العميل لهذا العنوان مع `/v1`. لا تستبدله بمنفذ تخميني. للاطلاع على الإعداد الحالي وتسجيل الموفّرات، قارن مع [أمثلة التكامل الرسمية](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

في Windows، إذا تسبّب توجيه مخرجات Python إلى مسار آخر في حدوث `UnicodeEncodeError`، فاضبط `$env:PYTHONIOENCODING = "utf-8"` في PowerShell قبل تشغيل العينة. قد تتضمن استجابات النموذج أحرفًا لا يدعمها الترميز الافتراضي للطرفية.

### التمرين 3: تجربة المطالبات

بعد تشغيل عينتك، غيّر شيئًا واحدًا في كل مرة وقارن النتائج:

1. غيّر سؤال المستخدم. ما المعلومات التي يحتاج إليها النموذج للإجابة عنه؟
2. أضف رسالة نظام تصف دور المساعد، ثم أبقِ سؤال المستخدم كما هو.
3. جرّب إكمالًا غير متدفق: يعيد العميل الإجابة كاملة بدلًا من طباعة الأجزاء عند وصولها. اتبع [دليل التكامل](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) للغة التي تستخدمها وإصدار SDK المثبت.
4. غيّر الاسم المستعار إلى نموذج محادثة آخر متاح. قارن سرعة الاستجابة وجودتها، لا حجم التنزيل فحسب.

الاسم المستعار هو الاسم المختصر المستخدم للبحث في الكتالوج؛ أما `model.id` فيحدد النسخة المختارة. تستخدمه عملاء HTTP في طلباتهم، بينما تُنشأ جلسة JavaScript الأصلية من كائن النموذج.

### التمرين 4: تجربة المحادثة الأصلية

يستخدم المثالان أعلاه في Python وC# نقطة نهاية HTTP محلية. أما مثال JavaScript فيستخدم المحادثة الأصلية، التي تعمل داخل العملية ولا تتطلب بدء نقطة النهاية تلك. وهذا مفيد عندما لا يحتاج تطبيقك إلى عميل HTTP خارجي.

تختلف واجهات API باختلاف جيل SDK. تدعم حزمة JavaScript 2.5.0 `ChatSession`؛ أما `ChatClient` المباشرة الأقدم فهي مهملة. يشرح [دليل المحادثة الأصلية](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) الجلسات الأصلية. استخدم المثال الكامل وإصدارات التبعيات المتوافقة مع واجهة API التي تختارها.

---

## أهم النقاط

| المفهوم | ما تعلّمته |
|---------|------------------|
| طبقة التحكم | يُعدّ Foundry Local النموذج ويديره. |
| طبقة البيانات | يرسل عميل الاستدلال مطالبة ويتلقى إجابة. |
| نقطة نهاية ديناميكية | اقرأ عنوان URL للخدمة بعد بدء التشغيل واستخدمه مع `/v1`. |
| البث | تصل الاستجابة على أجزاء بدلًا من رسالة كاملة واحدة. |
| التوافق | يدعم Foundry Local واجهات متوافقة مع OpenAI؛ وقد تختلف الميزات والنماذج الفردية. |
| المحادثة الأصلية | الاستدلال داخل العملية بديل لاستخدام عميل HTTP محلي. |

## الموارد

- [مرجع SDK الحالي](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [دليل ترحيل SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [تكامل الاستدلال المتوافق مع OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [إكمالات المحادثة الأصلية](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## الخطوات التالية

تابع إلى [الجزء 4: إنشاء تطبيق RAG](part4-rag-fundamentals.md) لتتعلم كيفية الاستناد بإجابات نموذج محلي إلى مستنداتك الخاصة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->