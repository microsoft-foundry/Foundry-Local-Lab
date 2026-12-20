![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# حصہ 11: مقامی ماڈلز کے ساتھ ٹول کالنگ

> **مقصد:** اپنے مقامی ماڈل کو بیرونی فنکشنز کال کرنے کے قابل بنائیں (ٹولز) تاکہ یہ تازہ ترین ڈیٹا حاصل کر سکے، حساب کتاب کر سکے، یا APIs کے ساتھ تعامل کر سکے — یہ سب آپ کے آلے پر نجی طور پر چلتے ہوئے۔

## ٹول کالنگ کیا ہے؟

ٹول کالنگ (جسے یہ بھی کہا جاتا ہے **فنکشن کالنگ**) زبان کے ماڈل کو آپ کے متعین کردہ فنکشنز چلانے کی درخواست کرنے دیتی ہے۔ جواب کا اندازہ لگانے کے بجائے، ماڈل پہچانتا ہے کہ کوئی ٹول کب مددگار ہوگا اور آپ کے کوڈ کے چلانے کے لیے ایک منظم درخواست واپس کرتا ہے۔ آپ کی ایپلیکیشن فنکشن چلاتی ہے، نتیجہ واپس بھیجتی ہے، اور ماڈل اس معلومات کو اپنے حتمی جواب میں شامل کر لیتا ہے۔

![ٹول کالنگ کا طریقۂ کار](../../../images/tool-calling-flow.svg)

ایسے ایجنٹس بنانے کے لیے یہ طریقہ ضروری ہے جو یہ کام کر سکیں:

- **براہِ راست ڈیٹا تلاش کریں** (موسم، اسٹاک کی قیمتیں، ڈیٹابیس کے سوالات)
- **درست حساب کتاب کریں** (ریاضی، اکائیوں کی تبدیلی)
- **اقدامات کریں** (ای میل بھیجیں، ٹکٹ بنائیں، ریکارڈز اپ ڈیٹ کریں)
- **نجی سسٹمز تک رسائی حاصل کریں** (اندرونی APIs، فائل سسٹمز)

---

## ٹول کالنگ کیسے کام کرتی ہے

ٹول کالنگ کے طریقۂ کار کے چار مراحل ہیں:

| مرحلہ | کیا ہوتا ہے |
|-------|-------------|
| **1. ٹولز کی وضاحت کریں** | آپ JSON Schema کے ذریعے دستیاب فنکشنز — نام، تفصیل اور پیرامیٹرز — بیان کرتے ہیں |
| **2. ماڈل فیصلہ کرتا ہے** | ماڈل کو آپ کا پیغام اور ٹول کی تعریفیں موصول ہوتی ہیں۔ اگر کوئی ٹول مددگار ہو تو یہ ایک `tool_calls` متنی جواب کے بجائے جواب |
| **3. مقامی طور پر چلائیں** | آپ کا کوڈ ٹول کال کو پارس کرتا ہے، فنکشن چلاتا ہے اور نتیجہ جمع کرتا ہے |
| **4. حتمی جواب** | آپ ٹول کا نتیجہ ماڈل کو واپس بھیجتے ہیں، جو اپنا حتمی جواب تیار کرتا ہے |

> **اہم نکتہ:** ماڈل کبھی بھی کوڈ نہیں چلاتا۔ یہ صرف *درخواست کرتا ہے* کہ ایک ٹول چلایا جائے۔ اس درخواست پر عمل کرنا ہے یا نہیں، یہ آپ کی ایپلیکیشن طے کرتی ہے — اس طرح مکمل اختیار آپ کے پاس رہتا ہے۔

---

## کون سے ماڈلز ٹول کالنگ کی معاونت کرتے ہیں؟

ہر ماڈل ٹول کالنگ کی معاونت نہیں کرتا۔ کیٹلاگ میں ایسے ماڈلز شامل ہیں، مثلاً `qwen2.5-0.5b`, `qwen3-0.6b` اور `phi-4-mini` جو اس صلاحیت کی تشہیر کرتے ہیں۔ دستیابی، صلاحیتیں اور ڈاؤن لوڈ کے حجم ویریئنٹ کے لحاظ سے مختلف ہو سکتے ہیں اور کیٹلاگ اپ ڈیٹ ہونے کے ساتھ بدل سکتے ہیں۔

استعمال کرنے کے لیے منتخب کردہ ماڈل کی جانچ کریں:

```bash
foundry model info qwen2.5-0.5b -o json
```

دیکھیں `supportsToolCalling` اور مثال چلانے سے پہلے منتخب کردہ ویریئنٹ کا معائنہ کریں۔ اس لیب میں `qwen2.5-0.5b`استعمال ہوتا ہے؛ معاونت یافتہ ماڈل بھی غیر متوقع ٹول کال کر سکتا ہے یا کال کرنے کا انتخاب نہیں کر سکتا۔

---

## سیکھنے کے مقاصد

اس لیب کے اختتام تک آپ یہ کر سکیں گے:

- ٹول کالنگ کے طریقے اور AI ایجنٹس کے لیے اس کی اہمیت کی وضاحت کرنا
- OpenAI function-calling فارمیٹ استعمال کرتے ہوئے ٹول اسکیمے متعین کرنا
- کئی باریوں پر مشتمل ٹول کالنگ گفتگو کے طریقۂ کار کو سنبھالنا
- ٹول کالز مقامی طور پر چلانا اور نتائج ماڈل کو واپس بھیجنا
- ٹول کالنگ کے حالات کے لیے موزوں ماڈل منتخب کرنا

---

## ضروریات

| ضرورت | تفصیلات |
|-------------|---------|
| **Foundry Local CLI** | انسٹال شدہ اور آپ کے `PATH` ([حصہ 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python، JavaScript، یا C# SDK انسٹال شدہ ([حصہ 2](part2-foundry-local-sdk.md)) |
| **ٹول کالنگ والا ماڈل** | qwen2.5-0.5b (خودکار طور پر ڈاؤن لوڈ ہو جائے گا) |

---

## مشقیں

### مشق 1 — ٹول کالنگ کے طریقۂ کار کو سمجھیں

کوڈ لکھنے سے پہلے، اس سلسلہ وار خاکے کا مطالعہ کریں:

![ٹول کالنگ کا سلسلہ وار خاکہ](../../../images/tool-calling-sequence.svg)

**اہم مشاہدات:**

1. آپ ٹولز کی پہلے سے JSON Schema آبجیکٹس کی صورت میں تعریف کرتے ہیں
2. ماڈل کے جواب میں `tool_calls` عام متن کے بجائے
3. ہر ٹول کال کی ایک منفرد `id` ہوتی ہے، جس کا حوالہ نتائج واپس کرتے وقت دینا ضروری ہے
4. ماڈل تمام پچھلے پیغامات دیکھتا ہے *اور ساتھ* حتمی جواب تیار کرتے وقت ٹول کے نتائج بھی
5. ایک جواب میں متعدد ٹول کالز ہو سکتی ہیں

> **بحث:** ماڈل خود فنکشنز چلانے کے بجائے ٹول کالز کیوں واپس کرتا ہے؟ اس سے سیکیورٹی کے کیا فوائد حاصل ہوتے ہیں؟

---

### مشق 2 — ٹول اسکیموں کی تعریف

ٹولز کی تعریف معیاری OpenAI function-calling فارمیٹ کے ذریعے کی جاتی ہے۔ ہر ٹول کے لیے یہ چیزیں درکار ہیں:

- **`type`**: ہمیشہ `"function"`
- **`function.name`**: ایک وضاحتی فنکشن نام (مثلاً `get_weather`)
- **`function.description`**: واضح تفصیل — ماڈل اسی سے فیصلہ کرتا ہے کہ ٹول کب کال کرنا ہے
- **`function.parameters`**: متوقع آرگیومنٹس بیان کرنے والا JSON Schema آبجیکٹ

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

> **ٹول کی تفصیلات لکھنے کے بہترین طریقے:**
> - واضح رہیں: کسی شہر کا موجودہ موسم معلوم کریں، موسم معلوم کریں سے بہتر ہے
> - پیرامیٹرز واضح طور پر بیان کریں: ماڈل درست قدریں پُر کرنے کے لیے ان تفصیلات کو پڑھتا ہے
> - لازمی اور اختیاری پیرامیٹرز کی نشان دہی کریں — اس سے ماڈل کو یہ فیصلہ کرنے میں مدد ملتی ہے کہ کیا پوچھنا ہے

---

### مشق 3 — ٹول کالنگ کی مثالیں چلائیں

ہر زبان کا نمونہ دو ٹولز کی تعریف کرتا ہے (`get_weather` اور `get_population`)، ایسا سوال بھیجتا ہے جو ٹول کے استعمال کو متحرک کر سکتا ہے، کسی بھی مطلوبہ ٹول کو مقامی طور پر چلاتا ہے، اور حتمی جواب کے لیے نتیجہ واپس بھیجتا ہے۔

نمونے کے ٹولز **فرضی ڈیٹا**: واپس کرتے ہیں: موسم ہارڈ کوڈ کیا گیا ہے اور آبادی کی قدریں ایک چھوٹی تلاش کی جدول سے لی جاتی ہیں۔ یہ موسمی سروس سے رابطہ نہیں کرتے اور نہ ہی تازہ ترین معلومات حاصل کرتے ہیں۔ ماڈل ٹول استعمال کرنے سے انکار بھی کر سکتا ہے، خالی جواب دے سکتا ہے یا غلط حتمی جواب دے سکتا ہے، اس لیے اس کے جواب کا دکھائے گئے ٹول نتیجے سے موازنہ کریں۔ عام متن کے طور پر چھپی ہوئی فنکشن کی درخواست منظم ٹول کال نہیں ہوتی اور نمونے اسے نہیں چلاتے۔

<details>
<summary><strong>🐍 Python</strong></summary>

**ضروریات:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**چلائیں:**
```bash
python foundry-local-tool-calling.py
```

> **مسائل کا ازالہ:** Windows پر، اگر ری ڈائریکٹ کردہ آؤٹ پٹ `UnicodeEncodeError`کی خرابی دے، تو نمونہ شروع کرنے سے پہلے PowerShell میں `$env:PYTHONIOENCODING = "utf-8"` چلائیں۔

**متوقع آؤٹ پٹ:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**کوڈ کی وضاحت** (`python/foundry-local-tool-calling.py`):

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

**ضروریات:**
```bash
cd javascript
npm install
```

**چلائیں:**
```bash
node foundry-local-tool-calling.mjs
```

**متوقع آؤٹ پٹ:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**کوڈ کی وضاحت** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK ماڈل لوڈ کرتا ہے اور مقامی سروس شروع کرتا ہے۔ نمونہ `model.id` کو `modelId` بطور معاون فنکشن دیتا ہے، جو پیغامات اور ٹول کی تعریفیں بھیجنے کے لیے OpenAI SDK استعمال کرتا ہے:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

نمونے کا باقی حصہ `assistantMessage.tool_calls`کو جانچتا ہے، ہر مطلوبہ مقامی فنکشن چلاتا ہے اور نتائج واپس ماڈل کو بھیجتا ہے۔ آؤٹ پٹ ماڈل اور ہر بار چلانے کے لحاظ سے مختلف ہوتا ہے؛ حتمی جواب کی ٹول کے نتیجے سے تصدیق کریں۔

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**ضروریات:**
```bash
cd csharp
dotnet restore
```

**چلائیں:**
```bash
dotnet run toolcall
```

**متوقع آؤٹ پٹ:**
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

**کوڈ کی وضاحت** (`csharp/ToolCalling.cs`):

C# استعمال کرتا ہے `ChatTool.CreateFunctionTool` ٹولز کی تعریف کے لیے معاون فنکشن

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

### مشق 4 — ٹول کالنگ گفتگو کا طریقۂ کار

پیغام کی ساخت کو سمجھنا نہایت اہم ہے۔ یہاں مکمل طریقۂ کار دکھایا گیا ہے، جس میں ہر مرحلے پر `messages` ارے کو دکھایا گیا ہے:

**مرحلہ 1 — ابتدائی درخواست:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**مرحلہ 2 — ماڈل جواب دیتا ہے، جس میں tool_calls (مواد نہیں ہوتا):**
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

**مرحلہ 3 — آپ اسسٹنٹ کا پیغام اور ٹول کا نتیجہ شامل کرتے ہیں:**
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

**مرحلہ 4 — ماڈل ٹول کے نتیجے کو استعمال کرتے ہوئے حتمی جواب تیار کرتا ہے.**

> **اہم:** ٹول پیغام میں موجود `tool_call_id` کا ٹول کال کے `id` سے مماثل ہونا ضروری ہے۔ اسی طرح ماڈل نتائج کو درخواستوں سے منسلک کرتا ہے۔

---

### مشق 5 — متعدد ٹول کالز

ایک ماڈل ایک ہی جواب میں متعدد ٹول کالز کی درخواست کر سکتا ہے۔ متعدد کالز متحرک کرنے کے لیے صارف کا پیغام تبدیل کر کے دیکھیں:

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

ماڈل دو `tool_calls` واپس کر سکتا ہے — ایک `get_weather` کے لیے اور ایک `get_population`کے لیے۔ نمونہ متعدد کالز کو ایک ایک کر کے چلاتا ہے، لیکن ماڈل کم کالز کرنے یا براہِ راست جواب دینے کا انتخاب بھی کر سکتا ہے۔

> **آزما کر دیکھیں:** صارف کا پیغام تبدیل کریں اور نمونہ دوبارہ چلائیں۔ کیا ماڈل دونوں ٹولز کال کرتا ہے؟

---

### مشق 6 — اپنا ٹول شامل کریں

نمونوں میں سے کسی ایک کو نئے ٹول کے ساتھ وسعت دیں۔ مثال کے طور پر، ایک `get_time` ٹول شامل کریں:

1. ٹول اسکیمے کی تعریف کریں:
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

2. عمل درآمد کی منطق شامل کریں:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. ٹول کو `tools` ارے میں شامل کریں اور اس سوال سے آزمائیں: ٹوکیو میں کیا وقت ہے؟

> **چیلنج:** ایسا ٹول شامل کریں جو حساب کتاب کرے، مثلاً `convert_temperature` جو سیلسیس اور فارن ہائیٹ کے درمیان درجۂ حرارت تبدیل کرے۔ اسے اس سوال سے آزمائیں: 100°F کو سیلسیس میں تبدیل کریں۔

---

### مشق 7 — مقامی ٹول کالنگ کلائنٹس کا موازنہ

Python اور JavaScript کے نمونے Foundry Local کے مقامی REST endpoint کے ساتھ OpenAI SDK استعمال کرتے ہیں۔ Foundry Local SDK ایک مقامی سیشن API بھی فراہم کرتا ہے جس کے لیے HTTP کلائنٹ کی ضرورت نہیں ہوتی۔

نمونے کی درخواست اور ٹول کے نتیجے کے چکر کا موازنہ، JavaScript کی مثال [Foundry Local کے ساتھ ٹول کالنگ استعمال کریں](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)میں دیے گئے طریقے سے کریں۔ دونوں طریقوں میں آپ کی ایپلیکیشن مطلوبہ فنکشن چلاتی ہے اور اس کا نتیجہ ماڈل کو واپس کرتی ہے۔

---

### مشق 8 — سمجھنا tool_choice

پیرامیٹر `tool_choice` یہ درخواست کرتا ہے کہ ماڈل ٹولز کو کس طرح استعمال کرے:

| قدر | عمل |
|-------|-----------|
| `"auto"` | ماڈل فیصلہ کرتا ہے کہ ٹول کال کرنا ہے یا نہیں (طے شدہ) |
| `"none"` | ماڈل کوئی ٹول کال نہیں کرے گا، چاہے ٹولز فراہم کیے گئے ہوں |
| `"required"` | کم از کم ایک ٹول کال کی درخواست کریں (بہترین کوشش) |
| `{"type": "function", "function": {"name": "get_weather"}}` | نامزد ٹول کی درخواست کریں (بہترین کوشش) |

Python کے نمونے میں ہر اختیار آزمائیں:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **نوٹ:** معاونت ماڈل کے لحاظ سے مختلف ہوتی ہے۔ `"required"` اور نامزد فنکشن والے اختیارات بہترین کوشش کی بنیاد پر ہیں، اس لیے انہیں پراسیس کرنے سے پہلے ہمیشہ جواب میں ٹول کالز کی موجودگی چیک کریں۔

---

## عام مسائل

| مسئلہ | حل |
|---------|----------|
| ماڈل کبھی ٹولز کال نہیں کرتا | ماڈل کی ٹول کالنگ صلاحیت دیکھیں اور ایسا پرامپٹ آزمائیں جس کے لیے متعین کردہ ٹولز میں سے کسی ایک کی ضرورت ہو۔ |
| `tool_call_id` عدم مطابقت | ہمیشہ `id` ہارڈ کوڈ کردہ قدر کے بجائے ٹول کال کے جواب سے حاصل شدہ قدر استعمال کریں |
| ماڈل `arguments` | میں غلط JSON واپس کرتا ہے۔ چھوٹے ماڈلز کبھی کبھار غیر درست JSON تیار کرتے ہیں۔ اسے `JSON.parse()` try/catch |
| ماڈل ایسے ٹول کو کال کرتا ہے جو موجود نہیں | اپنے `execute_tool` فنکشن میں ایک طے شدہ ہینڈلر شامل کریں |
| لامتناہی ٹول کالنگ لوپ | زیادہ سے زیادہ راؤنڈز کی تعداد مقرر کریں (مثلاً 5) تاکہ لوپ بے قابو نہ ہو |

---

## اہم نکات

1. **ٹول کالنگ** ماڈلز کو جواب کا اندازہ لگانے کے بجائے فنکشن چلانے کی درخواست کرنے دیتی ہے
2. ماڈل **کبھی کوڈ نہیں چلاتا**; آپ کی ایپلیکیشن فیصلہ کرتی ہے کہ کیا چلانا ہے
3. ٹولز کی تعریف **JSON Schema** آبجیکٹس کے طور پر کی جاتی ہے، جو OpenAI function-calling فارمیٹ کی پیروی کرتے ہیں
4. گفتگو میں **کئی باریوں کا طریقہ**: صارف، پھر اسسٹنٹ (tool_calls)، پھر ٹول (کے نتائج)، پھر اسسٹنٹ کا (حتمی جواب)
5. ہمیشہ تصدیق کریں کہ منتخب کردہ **ماڈل اور ویریئنٹ ٹول کالنگ کی معاونت کرتے ہیں**.
6. ٹول کالنگ کی درخواستیں بھیجنے کے لیے OpenAI سے مطابقت رکھنے والا مقامی endpoint یا SDK کا مقامی سیشن API استعمال کریں

---

جاری رکھیں [حصہ 12: Zava Creative Writer کے لیے ویب UI بنانا](part12-zava-ui.md) تاکہ ملٹی ایجنٹ پائپ لائن میں حقیقی وقت کی اسٹریمنگ کے ساتھ براؤزر پر مبنی فرنٹ اینڈ شامل کیا جا سکے۔

---

[← حصہ 10: حسبِ ضرورت ماڈلز](part10-custom-models.md) | [حصہ 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->