![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# الجزء 11: استدعاء الأدوات باستخدام النماذج المحلية

> **الهدف:** تمكين النموذج المحلي من استدعاء وظائف خارجية (أدوات) كي يتمكن من استرجاع بيانات آنية، وإجراء حسابات، أو التفاعل مع واجهات API — وكل ذلك مع الحفاظ على خصوصية البيانات على جهازك.

## ما استدعاء الأدوات؟

استدعاء الأدوات (المعروف أيضًا باسم **استدعاء الدوال**) يتيح لنموذج اللغة طلب تنفيذ وظائف تحددها أنت. فبدلًا من تخمين إجابة، يتعرّف النموذج على الحالات التي تكون فيها الأداة مفيدة، ويُرجع طلبًا منظمًا لكي ينفذه الكود لديك. يشغّل تطبيقك الوظيفة، ويرسل النتيجة مجددًا، ثم يضمّن النموذج هذه المعلومات في رده النهائي.

![تدفق استدعاء الأدوات](../../../images/tool-calling-flow.svg)

هذا النمط ضروري لبناء وكلاء يمكنهم:

- **البحث عن بيانات مباشرة** (الطقس، وأسعار الأسهم، واستعلامات قواعد البيانات)
- **إجراء حسابات دقيقة** (الرياضيات، وتحويل الوحدات)
- **تنفيذ إجراءات** (إرسال رسائل البريد الإلكتروني، وإنشاء التذاكر، وتحديث السجلات)
- **الوصول إلى الأنظمة الخاصة** (واجهات API الداخلية، وأنظمة الملفات)

---

## كيفية عمل استدعاء الأدوات

يتكون تدفق استدعاء الأدوات من أربع مراحل:

| المرحلة | ما يحدث |
|-------|-------------|
| **1. تعريف الأدوات** | تصف الوظائف المتاحة باستخدام JSON Schema — الاسم والوصف والمعلمات |
| **2. يقرر النموذج** | يتلقى النموذج رسالتك بالإضافة إلى تعريفات الأدوات. وإذا كانت إحدى الأدوات مفيدة، فإنه يُرجع `tool_calls` استجابة بدلًا من إجابة نصية |
| **3. التنفيذ محليًا** | يحلل الكود استدعاء الأداة، ويشغّل الوظيفة، ويجمع النتيجة |
| **4. الإجابة النهائية** | ترسل نتيجة الأداة إلى النموذج، الذي يُنشئ رده النهائي |

> **نقطة أساسية:** النموذج لا ينفذ التعليمات البرمجية أبدًا. إنه يكتفي *بطلب* استدعاء أداة. ويقرر تطبيقك ما إذا كان سينفذ هذا الطلب — وهذا يبقيك متحكمًا بالكامل.

---

## ما النماذج التي تدعم استدعاء الأدوات؟

لا تدعم جميع النماذج استدعاء الأدوات. يتضمن الفهرس نماذج مثل `qwen2.5-0.5b`, `qwen3-0.6b` و `phi-4-mini` التي تعلن عن هذه الإمكانية. وقد يختلف التوفر والإمكانات وأحجام التنزيل حسب المتغير، كما قد تتغير مع تحديث الفهرس.

تحقق من النموذج الذي تنوي استخدامه:

```bash
foundry model info qwen2.5-0.5b -o json
```

ابحث عن `supportsToolCalling` وتفحّص المتغير المحدد قبل تشغيل مثال. يستخدم هذا التدريب العملي `qwen2.5-0.5b`؛ إذ قد يُصدر النموذج المدعوم استدعاء أداة غير متوقع أو يختار عدم استدعاء أي أداة.

---

## الأهداف التعليمية

بنهاية هذا التدريب العملي، ستتمكن من:

- شرح نمط استدعاء الأدوات وأهميته لوكلاء الذكاء الاصطناعي
- تعريف مخططات الأدوات باستخدام تنسيق استدعاء الدوال في OpenAI
- معالجة تدفق المحادثة متعدد الأدوار لاستدعاء الأدوات
- تنفيذ استدعاءات الأدوات محليًا وإعادة النتائج إلى النموذج
- اختيار النموذج المناسب لسيناريوهات استدعاء الأدوات

---

## المتطلبات المسبقة

| المتطلب | التفاصيل |
|-------------|---------|
| **واجهة سطر أوامر Foundry Local** | مثبّتة وعلى جهازك `PATH` ([الجزء 1](part1-getting-started.md)) |
| **SDK الخاصة بـ Foundry Local** | Python أو JavaScript أو C# مثبّتة SDK ([الجزء 2](part2-foundry-local-sdk.md)) |
| **نموذج يدعم استدعاء الأدوات** | qwen2.5-0.5b (سيتم تنزيله تلقائيًا) |

---

## التمارين

### التمرين 1 — فهم تدفق استدعاء الأدوات

قبل كتابة الكود، ادرس مخطط التسلسل هذا:

![مخطط تسلسل استدعاء الأدوات](../../../images/tool-calling-sequence.svg)

**ملاحظات أساسية:**

1. تعرّف الأدوات مسبقًا على هيئة كائنات JSON Schema
2. تتضمن استجابة النموذج `tool_calls` بدلًا من المحتوى العادي
3. ولكل استدعاء أداة معرّف فريد `id` يجب الرجوع إليه عند إعادة النتائج
4. يرى النموذج جميع الرسائل السابقة *بالإضافة إلى* نتائج الأدوات عند إنشاء الإجابة النهائية
5. يمكن أن تحدث عدة استدعاءات للأدوات في استجابة واحدة

> **للنقاش:** لماذا يُرجع النموذج استدعاءات الأدوات بدلًا من تنفيذ الوظائف مباشرة؟ وما مزايا الأمان التي يوفرها ذلك؟

---

### التمرين 2 — تعريف مخططات الأدوات

تُعرّف الأدوات باستخدام تنسيق استدعاء الدوال القياسي في OpenAI. وتحتاج كل أداة إلى:

- **`type`**: دائمًا `"function"`
- **`function.name`**: اسم وصفي للوظيفة (مثل `get_weather`)
- **`function.description`**: وصف واضح — يستخدمه النموذج ليقرر متى يستدعي الأداة
- **`function.parameters`**: كائن JSON Schema يصف الوسيطات المتوقعة

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **أفضل الممارسات لوصف الأدوات:**
> - كن محددًا: «الحصول على الطقس الحالي لمدينة معينة» أفضل من «الحصول على الطقس»
> - صِف المعلمات بوضوح: يقرأ النموذج هذه الأوصاف لإدخال القيم المناسبة
> - حدّد المعلمات المطلوبة والاختيارية — فهذا يساعد النموذج على تحديد ما ينبغي أن يسأل عنه

---

### التمرين 3 — تشغيل أمثلة استدعاء الأدوات

يعرّف كل نموذج لغوي أداتين (`get_weather` و `get_population`)، ويرسل سؤالًا قد يؤدي إلى استخدام أداة، وينفذ محليًا أي أداة مطلوبة، ثم يرسل النتيجة مجددًا للحصول على إجابة نهائية.

تعيد أدوات النموذج **بيانات محاكاة**: فالطقس محدد مسبقًا، وقيم عدد السكان مأخوذة من جدول بحث صغير. ولا تتصل الأدوات بخدمة طقس ولا تسترجع معلومات مباشرة. وقد يختار النموذج أيضًا عدم استخدام أداة، أو يعيد استجابة فارغة، أو يقدم إجابة نهائية غير دقيقة؛ لذا قارن إجابته بنتيجة الأداة المعروضة. أما طلب الوظيفة الذي يظهر كنص عادي، فليس استدعاء أداة منظمًا، ولن تنفذه النماذج.

<details>
<summary><strong>🐍 Python</strong></summary>

**المتطلبات المسبقة:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**التشغيل:**
```bash
python foundry-local-tool-calling.py
```

> **استكشاف الأخطاء وإصلاحها:** في Windows، إذا تسبب توجيه المخرجات في ظهور `UnicodeEncodeError`، فنفّذ `$env:PYTHONIOENCODING = "utf-8"` في PowerShell قبل بدء النموذج.

**المخرجات المتوقعة:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**شرح الكود** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**المتطلبات المسبقة:**
```bash
cd javascript
npm install
```

**التشغيل:**
```bash
node foundry-local-tool-calling.mjs
```

**المخرجات المتوقعة:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**شرح الكود** (`javascript/foundry-local-tool-calling.mjs`):

تحمّل SDK الخاصة بـ Foundry Local النموذج وتبدأ الخدمة المحلية. ويمرر النموذج `model.id` بصفته `modelId` إلى دالة مساعدة، تستخدم OpenAI SDK لإرسال الرسائل وتعريفات الأدوات:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

يتحقق باقي النموذج من `assistantMessage.tool_calls`، وينفذ كل وظيفة محلية مطلوبة، ثم يرسل النتائج مجددًا إلى النموذج. تختلف المخرجات باختلاف النموذج والتشغيل؛ لذا تحقّق من الإجابة النهائية بمقارنتها بنتيجة الأداة.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**المتطلبات المسبقة:**
```bash
cd csharp
dotnet restore
```

**التشغيل:**
```bash
dotnet run toolcall
```

**المخرجات المتوقعة:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**شرح الكود** (`csharp/ToolCalling.cs`):

C# يستخدم `ChatTool.CreateFunctionTool` الدالة المساعدة لتعريف الأدوات:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### التمرين 4 — تدفق المحادثة لاستدعاء الأدوات

يُعد فهم بنية الرسائل أمرًا بالغ الأهمية. إليك التدفق الكامل، مع عرض مصفوفة `messages` في كل مرحلة:

**المرحلة 1 — الطلب الأولي:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**المرحلة 2 — يرد النموذج باستخدام tool_calls (وليس المحتوى):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**المرحلة 3 — تضيف رسالة المساعد ونتيجة الأداة:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**المرحلة 4 — يُنشئ النموذج الإجابة النهائية باستخدام نتيجة الأداة.**

> **مهم:** يجب أن يتطابق `tool_call_id` في رسالة الأداة مع `id` الوارد في استدعاء الأداة. وبهذه الطريقة يربط النموذج النتائج بالطلبات.

---

### التمرين 5 — استدعاءات أدوات متعددة

يمكن للنموذج طلب عدة استدعاءات للأدوات في استجابة واحدة. جرّب تغيير رسالة المستخدم لتحفيز استدعاءات متعددة:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

قد يُرجع النموذج استدعاءين من `tool_calls` — أحدهما لـ `get_weather` والآخر لـ `get_population`. يتعامل النموذج مع استدعاءات متعددة عبر تكرارها، لكن قد يختار عددًا أقل من الاستدعاءات أو يجيب مباشرةً.

> **جرّب ذلك:** عدّل رسالة المستخدم وشغّل النموذج مجددًا. هل يستدعي النموذج الأداتين؟

---

### التمرين 6 — إضافة أداتك الخاصة

وسّع أحد النماذج بإضافة أداة جديدة. مثلًا، أضف أداة `get_time` :

1. عرّف مخطط الأداة:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. أضف منطق التنفيذ:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. أضف الأداة إلى المصفوفة `tools` واختبرها بالسؤال: «كم الساعة في طوكيو؟»

> **تحدٍ:** أضف أداة لإجراء عملية حسابية، مثل أداة `convert_temperature` تحوّل بين الدرجتين المئوية والفهرنهايت. اختبرها بالسؤال: «حوّل 100°F إلى الدرجة المئوية.»

---

### التمرين 7 — مقارنة عملاء استدعاء الأدوات المحليين

تستخدم نماذج Python وJavaScript لغة OpenAI SDK مع نقطة نهاية REST المحلية في Foundry Local. كما توفر SDK الخاصة بـ Foundry Local واجهة جلسة أصلية لا تتطلب عميل HTTP.

قارن بين حلقة الطلب ونتيجة الأداة في النموذج وبين مثال JavaScript في [استخدام استدعاء الأدوات مع Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). في كلا النهجين، يتولى تطبيقك معالجة الوظيفة المطلوبة وإعادة نتيجتها إلى النموذج.

---

### التمرين 8 — فهم tool_choice

تطلب المعلمة `tool_choice` كيفية استخدام النموذج للأدوات:

| القيمة | السلوك |
|-------|-----------|
| `"auto"` | يقرر النموذج ما إذا كان سيستدعي أداة (افتراضي) |
| `"none"` | لن يستدعي النموذج أي أدوات، حتى إن كانت متاحة |
| `"required"` | طلب استدعاء أداة واحدة على الأقل (أفضل جهد) |
| `{"type": "function", "function": {"name": "get_weather"}}` | طلب الأداة المحددة بالاسم (أفضل جهد) |

جرّب كل خيار في نموذج Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **ملاحظة:** يختلف الدعم حسب النموذج. ويُنفذ خيارا `"required"` والدالة المحددة بالاسم بأفضل جهد، لذا تحقّق دائمًا من الاستجابة بحثًا عن استدعاءات الأدوات قبل معالجتها.

---

## المشكلات الشائعة

| المشكلة | الحل |
|---------|----------|
| النموذج لا يستدعي الأدوات مطلقًا | تحقّق من قدرة النموذج على استدعاء الأدوات، وجرّب توجيهًا يحتاج إلى إحدى الأدوات المعرّفة. |
| `tool_call_id` عدم تطابق | استخدم دائمًا `id` الوارد في استجابة استدعاء الأداة، وليس قيمة ثابتة محددة مسبقًا |
| يعيد النموذج JSON غير صالح في `arguments` | تنتج النماذج الأصغر أحيانًا JSON غير صالح. أضف معالجة للأخطاء حول `JSON.parse()` باستخدام try/وcatch |
| يستدعي النموذج أداة غير موجودة | أضف معالجًا افتراضيًا في `execute_tool` الوظيفة |
| حلقة استدعاء أدوات لا نهائية | حدّد حدًا أقصى لعدد الجولات (مثلًا، 5) لمنع استمرار الحلقات بلا توقف |

---

## أهم النقاط

1. **يتيح استدعاء الأدوات** للنماذج طلب تنفيذ الوظائف بدلًا من تخمين الإجابات
2. النموذج **لا ينفذ التعليمات البرمجية أبدًا**; فتطبيقك هو من يقرر ما الذي سينفذه
3. تُعرّف الأدوات على هيئة كائنات **JSON Schema** وفق تنسيق استدعاء الدوال في OpenAI
4. تستخدم المحادثة نمطًا **متعدد الأدوار**: المستخدم، ثم المساعد (tool_calls)، ثم الأداة (والنتائج)، ثم المساعد (والإجابة النهائية)
5. تحقّق دائمًا من أن **النموذج والمتغير اللذين اخترتهما يدعمان استدعاء الأدوات**.
6. استخدم نقطة نهاية محلية متوافقة مع OpenAI أو واجهة الجلسة الأصلية في SDK لإرسال طلبات استدعاء الأدوات

---

تابع إلى [الجزء 12: إنشاء واجهة ويب لكاتب Zava الإبداعي](part12-zava-ui.md) لإضافة واجهة أمامية تعمل في المتصفح إلى مسار العمل متعدد الوكلاء، مع بث مباشر.

---

[← الجزء 10: النماذج المخصصة](part10-custom-models.md) | [الجزء 12: واجهة مستخدم Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->