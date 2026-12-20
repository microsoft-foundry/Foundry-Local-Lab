![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 5: إنشاء وكلاء الذكاء الاصطناعي باستخدام إطار عمل الوكلاء

> **الهدف:** إنشاء وكيل له تعليمات ودور محدد، يعمل بنموذج Foundry Local محلي.

## ما الوكيل الذكي؟

في الجزء 3، أرسلت مطالبة إلى نموذج. يضيف الوكيل تعليمات وطريقة لتنفيذ المهام باستخدام ذلك النموذج؛ فعلى سبيل المثال، يمكنك أن تطلب منه أن يتصرف كمراجع شيفرة مساعد. ويمكن لبعض الوكلاء أيضًا استخدام الأدوات أو الاحتفاظ بسجل المحادثة، لكن هذه الإمكانات تحتاج إلى إعداد، ولا يضمنها مجرد وصفه بأنه «وكيل».

في هذا المختبر، ستشغّل وكيلاً، وتغيّر دوره، وتستكشف كيفية نقل السياق بين الأدوار. يظل النموذج هو من ينشئ الإجابة، لذا تحقّق من النتائج المهمة.

![نمط ChatAgent](../../../translated_images/ar/part5-agent-pattern.36289d1421169525.webp)

## إطار عمل الوكلاء من Microsoft

[يوفّر إطار عمل الوكلاء من Microsoft](https://learn.microsoft.com/en-us/agent-framework/) تجريدات للوكلاء مع موفّري نماذج مختلفين. تستخدم Python تكامله مع Foundry Local. أما C# فيغلّف عميلاً عاماً للمحادثة متوافقًا مع OpenAI وموجّهًا إلى الخدمة المحلية؛ ولا يسرد [دليل تكامل Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) حاليًا موفّرًا أصليًا لـ .NET. أما مثال JavaScript فينفّذ بدلاً من ذلك **مغلّفًا** `ChatAgent` مكتوبًا يدويًا حول عميل OpenAI؛ وليس تكاملاً مع إطار عمل الوكلاء.

| المفهوم | في هذه الورشة |
|---------|------------------|
| العميل | يربط الوكيل بنموذج محلي. |
| التعليمات | تصف الدور والسلوك المطلوب. |
| التنفيذ | يرسل مهمة ويتلقى استجابة. |
| الجلسة أو السجل | ينقل الأدوار السابقة عند إعادة استخدامه صراحةً. |

---

## التمارين

### التمرين 1 - فهم نمط الوكيل

يجمع الوكيل بين عميل نموذج وتعليمات واستدعاء. تختلف التعليمات عن رسالة المستخدم: فهي تصف الدور المستمر للوكيل، بينما تمنحه رسالة المستخدم مهمة لهذا التنفيذ.

تخيّل مراجعًا للشيفرة. قد تطلب منه تعليماته تقديم ملاحظات بنّاءة، بينما توفّر رسالة المستخدم الشيفرة المطلوب مراجعتها. كيف قد تتغير الإجابة لو طلبت التعليمات بدلاً من ذلك ملخصًا موجزًا؟

### التمرين 2 - تشغيل مثال الوكيل أحاديّ الوكيل

اختر لغة واحدة. قد يؤدي التشغيل الأول إلى تنزيل نموذج وموفّرات تنفيذ، لذا خصّص وقتًا ومساحة قرص كافيين. تستخدم العينات أسماء مستعارة مختلفة: تستخدم Python `phi-4-mini`؛ بينما يستخدم JavaScript وC# استخدم `phi-3.5-mini`. إذا لم يكن الاسم المستعار متاحًا، فاختر نموذج محادثة متوافقًا من `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

استخدم Python 3.11–3.14. أعدّ بيئة الورشة من جذر المستودع:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

على macOS أو Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

اقرأ [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). يستورد `Agent` من `agent_framework` و `FoundryLocalClient` من `agent_framework.foundry`، وينشئ `FoundryLocalClient(model=alias)`ويمرّره إلى `Agent(client=client, ...)`. يطبع `result.text`ثم يستخدم `agent.run(..., stream=True)` للحصول على استجابة متدفقة. يجهّز العميل النموذج وخدمة HTTP المحلية؛ وتغلق العينة العميل والمدير عند الإنهاء. راجع [تكامل Foundry Local الرسمي](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

استخدم Node.js 22 أو إصدارًا أحدث. اقرأ [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` يعيد المدير، الذي يشغّل خدمة الويب. تحمّل العينة النموذج وتنشئ عميلاً لـ OpenAI باستخدام عنوان URL المكتشف بالإضافة إلى `/v1`. أما `ChatAgent` الخاص بها فيرسل التعليمات والسجل المحفوظ ورسالة المستخدم؛ ويحفظ كل دور في مصفوفة داخل الذاكرة.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

اقرأ [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). تجهّز العينة موفّرات التنفيذ ونموذجًا، وتشغّل خدمة محلية، وتنشئ عميلاً لـ OpenAI `ChatClient` موجّهًا إلى عنوان URL المكتشف. `AsAIAgent()` ويغلّف ذلك العميل باعتباره وكيلاً في إطار عمل الوكلاء `AIAgent`. `RunAsync()` ويعيد استجابة؛ أما `RunStreamingAsync()` فيُصدر التحديثات. يستهدف المشروع .NET 10 ويشير إلى `Microsoft.Agents.AI.OpenAI` 1.28.0. للإصدارات الأحدث، راجع [ملاحظات إصدار إطار عمل الوكلاء](https://github.com/microsoft/agent-framework/releases) و [تكامل OpenAI الرسمي](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**النتيجة المتوقعة:** يطبع Python وC# نكتة كاملة واستجابة متدفقة. يطبع مثال JavaScript استجابة كاملة واحدة. تختلف الصياغة باختلاف النموذج والتشغيل.

> **استكشاف الأخطاء وإصلاحها:** إذا لم يُعثر على النموذج أو تعذّر تحميله، فتحقّق من الأسماء المستعارة والأجهزة المتاحة في الجزأين 1–2. تحقّق من إصدارات التبعيات في ملف بيان المشروع المحدد بدلاً من خلط أمثلة من حزم SDK أقدم.

### التمرين 3 - تغيير الشخصية

تساعد التعليمات في تشكيل استجابة الوكيل. جرّب أحد الأدوار التالية باستبدال `instructions` النص في العينة التي اخترتها:

| الشخصية | مثال على التعليمات |
|---------|----------------------|
| مراجع شيفرة | «قدّم ملاحظات بنّاءة حول سهولة القراءة والصحة.» |
| مرشد سياحي | «اقترح أنشطة للزائر واشرح بإيجاز سبب كل اختيار.» |
| مدرّس سقراطي | «وجّه المتعلّم بالأسئلة بدلاً من إعطائه الإجابة مباشرةً.» |
| كاتب تقني | «اشرح الأفكار التقنية بوضوح وأدرج مثالاً موجزًا.» |

1. غيّر مطالبة المستخدم لتناسب الدور.
2. شغّل المثال مجددًا وقارن الإجابة بالإجابة الأصلية.
3. اجعل التعليمات أكثر تحديدًا وجرّب مرة أخرى.

**النتيجة المتوقعة:** ينبغي أن تعكس الاستجابة الدور الجديد، مع أن التعليمات لا تضمن إخراجًا صحيحًا أو ملتزمًا بها.

### التمرين 4 - نقل السياق بين الأدوار

لا تعني تعليمات الوكيل تلقائيًا أن الاستدعاءات المستقلة تشترك في محادثة. تحتفظ **الجلسة** بسياق المحادثة؛ أعد استخدامها في كلا الاستدعاءين. لا تمرّر عينتا Python وC# أحاديّتا الوكيل في الورشة جلسة مشتركة، لذا لا ينبغي تقديم استدعائيهما على أنهما عرض للذاكرة. في هذا التمرين، غيّر تعليمات الوكيل إلى «أنت مساعد ودود» قبل استبدال الاستدعاءات.

في عينة Python، بعد إنشاء `agent`، استبدل كتلتَي العرض غير المتدفق والمتدفق داخل `try` بما يلي:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

في عينة C# ، بعد إنشاء `joker`، استبدل الشيفرة بدءًا من `var prompt` وحتى مخرجات البث بما يلي:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

هذه إضافات داخل أساليب العينات الموجودة، وليست ملفات مستقلة. في JavaScript، تحتفظ عينة الوكيل الأحاديّ بالفعل بـ `this.history`. استبدل استدعاء `agent.run()` الموجود وعبارة الطباعة، قبل التنظيف، بما يلي:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

يستخدم الاستدعاءان مثيل الوكيل نفسه. لا يُحفظ سجله إلا في الذاكرة ويُفقد عند انتهاء العملية.

**النتيجة المتوقعة:** يمكن للاستجابة الثانية استخدام الاسم الوارد في الدور الأول. إذا لم تفعل ذلك، فتحقّق من الرسائل أو الجلسة وحاول مرة أخرى؛ فالإجابات المُنشأة ليست حتمية. راجع [محادثات إطار عمل الوكلاء والذاكرة](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### التمرين 5 - طلب مخرجات منظّمة

اطلب من الوكيل إرجاع كائن JSON يتضمن `sentiment` و `summary` لحقلين في جملة قصيرة. يعتمد تمرين Python التالي على عينة الوكيل الأحاديّ الموجودة: أضف `import json` بالقرب من عمليات الاستيراد، وغيّر تعليمات الوكيل إلى `Return only JSON with string fields sentiment and summary.`، واستبدل استدعاءات العرض داخل `try` بما يلي:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

في JavaScript أو C#، طبّق التغيير نفسه على التعليمات واستخدم النص الذي تعيده العينة مع `JSON.parse` أو `System.Text.Json.JsonDocument.Parse`على التوالي. عالج أخطاء التحليل وتحقّق من وجود كلا الحقلين وأن قيمتيهما سلسلتان نصيتان قبل استخدامهما. شغّل المثال عدة مرات وقارن الاستجابات الخام إذا فشل التحقق.

**النتيجة المتوقعة:** قد تحصل على كائن JSON مفيد، لكن التعليمات وحدها لا تفرض مخططًا ولا تضمن استجابة صالحة. لا تتعامل مطلقًا مع الثقة التي يعلن عنها النموذج عن نفسه باعتبارها احتمالاً مضبوطًا. للاطلاع على خيارات المخرجات المنظّمة المدعومة، راجع [دليل المخرجات المنظّمة في إطار عمل الوكلاء](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## أهم النقاط

| المفهوم | ما تعلّمته |
|---------|-----------------|
| الدور | توجّه التعليمات السلوك لكنها لا تضمنه. |
| إطار العمل والشيفرة المخصصة | يستخدم Python وC# إطار عمل الوكلاء؛ أما JavaScript فينفّذ مغلّفًا خاصًا به. |
| المحادثة | أعِد استخدام جلسة أو احتفظ بالسجل صراحةً لنقل السياق. |
| المخرجات المنظّمة | حلّل مخرجات النموذج وتحقّق من صحتها، حتى عند طلب JSON. |
| التنفيذ المحلي | يشغّل Foundry Local النموذج على الجهاز؛ وتتطلب التنزيلات الأولية اتصالاً بالشبكة. |

## الخطوات التالية

تابع إلى [الجزء 6: مهام سير العمل متعددة الوكلاء](part6-multi-agent-workflows.md) لربط الوكلاء المتخصصين ضمن مسار عمل.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->