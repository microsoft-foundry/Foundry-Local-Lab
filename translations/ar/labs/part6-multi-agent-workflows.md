![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 6: سير عمل متعدد الوكلاء

> **الهدف:** ربط وكلاء متخصصين في سير عمل محلي ومتتابع، وفهم كيفية انتقال المعلومات بينهم.

## لماذا نستخدم عدة وكلاء؟

في الجزء 5، منحتَ وكيلاً واحداً دوراً. يقسّم سير العمل متعدد الوكلاء مهمة أكبر إلى أدوار أصغر: مثلاً، يقترح وكيل ملاحظات، ويكتب آخر مسودة، ثم يراجعها وكيل ثالث.

يسهّل هذا الفصل فحص كل خطوة، لكنه لا يجعل النتائج دقيقة تلقائياً. فقد يكرر كل وكيل الأخطاء أو يُدخلها، لذا تحقّق من الادعاءات المهمة بالرجوع إلى مصادر موثوقة.

![سير عمل متعدد الوكلاء](../../../translated_images/ar/part6-multi-agent-flow.8814fb729ce55c93.webp)

| النمط | الوصف |
|---------|-------------|
| متتابع | يصبح ناتج إحدى الخطوات مدخلاً للخطوة التالية. |
| حلقة تغذية راجعة | تؤدي ملاحظات المُقيِّم إلى مراجعة، مع مراعاة قاعدة إيقاف. |
| نموذج مشترك | يستخدم الوكلاء النموذج المحلي أو نقطة النهاية نفسها، لكن بتعليمات مختلفة. وهذا لا يعني أنهم يتشاركون تلقائياً سجلات محادثاتهم. |
| تسليم منظّم | يمكن لبنية تم التحقق منها، مثل كائن JSON، أن تسهّل معالجة المخرجات. |

---

## التمارين

### التمرين 1 - تشغيل مسار العمل متعدد الوكلاء

تستخدم الأمثلة تسلسلاً من باحث ← كاتب ← محرر. اختر لغة وشغّل المثال كاملاً من جذر المستودع. قد يستغرق تنزيل النموذج وموفّر التنفيذ وقتاً في المرة الأولى.

<details>
<summary><strong>🐍 Python</strong></summary>

باستخدام Python 3.11–3.14، أعدّ بيئة ورشة العمل:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

على macOS أو Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

اقرأ [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). ينشئ ثلاثة كائنات من Agent Framework `Agent` باستخدام `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

اقرأ [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). يستخدم ثلاث حالات من `ChatAgent`المكتوب يدوياً في العينة، وليس Microsoft Agent Framework. وتتشارك الحالات عميل OpenAI موجهاً إلى الخدمة المحلية؛ ولا يحتفظ هذا الغلاف متعدد الوكلاء بسجل المحادثة.

استخدم Node.js 22 أو إصداراً أحدث، وفقاً لما تحدده `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

اقرأ [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). يستخدم `AsAIAgent()` لإنشاء ثلاثة وكلاء من Agent Framework باستخدام عميل دردشة OpenAI محلي واحد. يستهدف المشروع .NET 10.

</details>

**النتيجة المتوقعة:** يطبع البرنامج ملاحظات البحث ومسودة وحكماً تحريرياً. يستخدم مثال Python `phi-4-mini`؛ أما مثالا JavaScript وC# فيستخدمان `phi-3.5-mini`. تختلف المخرجات ومدى توفر النماذج. اختر اسماً مستعاراً آخر للدردشة متاحاً عند الحاجة.

### التمرين 2 - تتبّع عمليات التسليم

اعثر على الاستدعاءات الثلاثة التالية في عينتك وتتبّع البيانات:

1. يتلقى **الباحث** الموضوع وينتج ملاحظات.
2. يتلقى **الكاتب** تلك الملاحظات ويكتب مسودة مقال.
3. يتلقى **المحرر** الملاحظات والمسودة معاً وينتج حكماً.

في Python وJavaScript، تستخدم عمليات التسليم `.text`للنتيجة السابقة؛ أما C# فيُدرج كائنات الاستجابة المُعادة في المطالبة التالية. يستدعي الكود كل وكيل صراحةً وبالترتيب. ومع أن Python وC# يستخدمان Agent Framework **للوكلاء،**, فإن أياً من هذه الأمثلة الثلاثة لا ينشئ سير عمل باستخدام Agent Framework: إذ يُكتب التسلسل يدوياً في كود التطبيق.

**النتيجة المتوقعة:** يمكنك تحديد النص الذي يتلقاه كل وكيل بدقة. لا يمتلك الباحث في هذه الأمثلة أداة للبحث على الويب؛ فـ«بحثه» يُنشأ من المعرفة الموجودة مسبقاً لدى النموذج، وليس دليلاً تم التحقق منه. ويمكن للمحرر مقارنة المسودة بالملاحظات، لكنه لا يستطيع التحقق بصورة مستقلة من صحة الملاحظات.

> **تلميح:** إن صدور حكم مثل `ACCEPT` أو `REVISE` ليس سوى نص مُنشأ في هذه الحالة. تطبع الأمثلة ذلك النص، لكنها لا تحلله أو تعيد المحاولة أو تفرض قواعد النشر.

### التمرين 3 - إضافة وكيل رابع

وسّع نسخة من العينة التي اخترتها بإضافة كاتب عناوين بعد استدعاء المحرر. اطلب منه اقتراح ثلاثة عناوين مختلفة، ومرّر إليه المسودة. استخدم نمط الإنشاء نفسه المتبع للوكلاء الموجودين: Python `Agent(client=client, ...)`أو JavaScript `new ChatAgent({ client, modelId: model.id, ... })`أو C# `chatClient.AsAIAgent(...)`.

أدرج المثال المطابق بعد طباعة حكم المحرر، وقبل التنظيف. تستخدم هذه المقاطع المتغيرات التي أنشأتها العينات مسبقاً؛ وهي ليست برامج مستقلة.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

أبقِ المقطع داخل `try` الموجودة كي يظل العميل مفتوحاً.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**النتيجة المتوقعة:** تطبع الخطوة الجديدة اقتراحات للعناوين استناداً إلى المسودة. وفي التسلسل الموجود، تُنفذ هذه الخطوة بصرف النظر عن حكم المحرر. إذا أردت تشغيلها بعد القبول فقط، فنفّذ هذا القرار وتحقق منه صراحةً بدلاً من افتراض موثوقية حكم نصي.

يمكنك بدلاً من ذلك إضافة «مدقق للحقائق» يقارن الادعاءات بالملاحظات المقدمة. صِفه بأنه **مدقق للاتساق** ما لم يكن لديه وصول إلى مصادر مستقلة وموثوقة.

### التمرين 4 - تصميم سير عمل

اختر مجالاً وصِف مدخلات كل دور ومخرجاته قبل كتابة الكود:

| المجال | تسلسل مثال |
|--------|------------------|
| مراجعة الكود | محلّل → مراجع → ملخّص |
| دعم العملاء | مصنّف → مستجيب → مدقق للجودة |
| التعليم | منشئ للاختبارات → مجيب → مصحّح |
| تحليل البيانات | مفسّر → محلّل → معدّ التقارير |

1. حدّد ثلاثة أدوار وتعليماتها.
2. قرّر المعلومات التي تنتقل إلى كل خطوة وما يجب فعله إذا لم تصل استجابة.
3. نفّذ إصداراً متتابعاً باستخدام العينة الخاصة بلغتك.
4. اختيارياً، أضف حلقة مراجعة بعدد أقصى للمحاولات ونتيجة واضحة عند بلوغ الحد.

**النتيجة المتوقعة:** يمكنك شرح ترتيب الاستدعاءات والسياق الذي يتلقاه كل دور ومتى يتوقف سير العمل. إضافة حلقة تغذية راجعة امتدادٌ للعمل، وليست ميزة موجودة أصلاً في العينة.

---

## أنماط التنسيق

### مسار عمل متتابع

![مسار عمل متتابع](../../../translated_images/ar/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

في مسار العمل المتتابع، تُنفذ كل مرحلة بعد المرحلة السابقة. ويسهل تصحيح أخطائه لأنك تستطيع فحص كل عملية تسليم.

### حلقة تغذية راجعة

![حلقة تغذية راجعة](../../../translated_images/ar/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

يمكن للمراجع طلب محاولة أخرى. نفّذ قراراً صريحاً، وحداً للمحاولات، ومعالجةً للأخطاء؛ فحكم النموذج وحده ليس آلية تحكم موثوقة.

### سياق مشترك

![سياق مشترك](../../../translated_images/ar/part6-shared-context.63704188ab4995e4.webp)

يوفّر العميل أو النموذج المشترك عناء الإعداد، لكنه لا يشارك سجل المحادثة بحد ذاته. تمرّر العينات الملاحظات والمسودة صراحةً في المطالبات. أما لمسارات العمل الأكبر، [فيوفر التنسيق المتتابع في Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) أدوات لإنشاء سير العمل؛ وتختلف عمليات تسليم المحادثة فيه عن المطالبات المكتوبة يدوياً هنا، لذا راجع الدليل بدلاً من افتراض تطابق السلوك.

---

## أهم النقاط

| المفهوم | ما تعلمته |
|---------|-----------------|
| التخصص | تمنح التعليمات كل وكيل دوراً مميزاً. |
| عمليات التسليم | يمرّر كود التطبيق مخرجات مختارة إلى الخطوات اللاحقة. |
| التنسيق | تستدعي العينات الوكلاء بالتتابع؛ ولا تستخدم منشئاً لسير العمل ضمن إطار عمل. |
| التحقق | يتطلب البحث المُنشأ والأحكام التحريرية عمليات تحقق مستقلة. |
| التغذية الراجعة | يجب تنفيذ إعادة المحاولة وشروط الإيقاف صراحةً. |

## الموارد

- [تكامل Foundry Local مع Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [تكامل OpenAI مع Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [التنسيق المتتابع](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## الخطوات التالية

تابع إلى [الجزء 7: كاتب Zava الإبداعي](part7-zava-creative-writer.md) لاستكشاف تطبيق أكبر متعدد الوكلاء.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->