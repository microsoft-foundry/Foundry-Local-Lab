![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 11: स्थानिक मॉडेल्ससह टूल कॉलिंग

> **उद्दिष्ट:** तुमच्या स्थानिक मॉडेलला बाह्य फंक्शन्स कॉल करण्याची क्षमता द्या (टूल्स) जेणेकरून ते रिअल-टाइम डेटा मिळवू शकेल, गणना करू शकेल किंवा API शी संवाद साधू शकेल — आणि हे सर्व तुमच्या डिव्हाइसवर खाजगीरीत्या चालेल.

## टूल कॉलिंग म्हणजे काय?

टूल कॉलिंग (याला असेही म्हणतात **फंक्शन कॉलिंग**) यामुळे भाषा मॉडेलला तुम्ही परिभाषित केलेल्या फंक्शन्सच्या अंमलबजावणीची विनंती करता येते. उत्तराचा अंदाज बांधण्याऐवजी, एखादे टूल उपयोगी ठरेल हे मॉडेल ओळखते आणि तुमच्या कोडद्वारे अंमलात आणण्यासाठी संरचित विनंती परत करते. तुमचे ॲप्लिकेशन फंक्शन चालवते, त्याचा परिणाम परत पाठवते आणि मॉडेल ही माहिती आपल्या अंतिम प्रतिसादात समाविष्ट करते.

![टूल कॉलिंगचा प्रवाह](../../../images/tool-calling-flow.svg)

अशा प्रकारे एजंट तयार करता येतात जे:

- **थेट डेटा शोधू शकतात** (हवामान, शेअरचे भाव, डेटाबेस क्वेरी)
- **अचूक गणना करू शकतात** (गणित, एकक रूपांतरणे)
- **कृती करू शकतात** (ईमेल पाठवणे, तिकिटे तयार करणे, रेकॉर्ड अपडेट करणे)
- **खाजगी सिस्टीम्सना ॲक्सेस करू शकतात** (अंतर्गत API, फाइल सिस्टीम)

---

## टूल कॉलिंग कसे कार्य करते

टूल कॉलिंगच्या प्रवाहाचे चार टप्पे आहेत:

| टप्पा | काय घडते |
|-------|-------------|
| **1. टूल्स परिभाषित करा** | JSON Schema वापरून उपलब्ध फंक्शन्सचे वर्णन करा — नाव, वर्णन आणि पॅरामीटर्स |
| **2. मॉडेल निर्णय घेते** | मॉडेलला तुमचा संदेश आणि टूलच्या व्याख्या मिळतात. एखादे टूल उपयोगी ठरल्यास, ते मजकूर उत्तराऐवजी `tool_calls` प्रतिसाद परत करते |
| **3. स्थानिक पातळीवर अंमलात आणा** | तुमचा कोड टूल कॉलचे विश्लेषण करतो, फंक्शन चालवतो आणि परिणाम गोळा करतो |
| **4. अंतिम उत्तर** | तुम्ही टूलचा परिणाम मॉडेलला परत पाठवता आणि ते अंतिम प्रतिसाद तयार करते |

> **महत्त्वाचा मुद्दा:** मॉडेल कधीही कोड अंमलात आणत नाही. ते फक्त *विनंती करते* की एखादे टूल कॉल केले जावे. ती विनंती स्वीकारायची की नाही हे तुमचे ॲप्लिकेशन ठरवते — त्यामुळे संपूर्ण नियंत्रण तुमच्याकडे राहते.

---

## कोणती मॉडेल्स टूल कॉलिंगला समर्थन देतात?

प्रत्येक मॉडेल टूल कॉलिंगला समर्थन देत नाही. कॅटलॉगमध्ये या क्षमतेची माहिती देणाऱ्या `qwen2.5-0.5b`, `qwen3-0.6b` आणि `phi-4-mini` यांसारख्या मॉडेल्सचा समावेश आहे. उपलब्धता, क्षमता आणि डाउनलोडचा आकार व्हेरिएंटनुसार बदलू शकतो आणि कॅटलॉग अपडेट होताना बदलू शकतो.

तुम्ही वापरण्याची योजना असलेले मॉडेल तपासा:

```bash
foundry model info qwen2.5-0.5b -o json
```

शोधा `supportsToolCalling` आणि उदाहरण चालवण्यापूर्वी निवडलेल्या व्हेरिएंटची तपासणी करा. या प्रात्यक्षिकात `qwen2.5-0.5b`वापरले आहे; समर्थित मॉडेलही अनपेक्षित टूल कॉल करू शकते किंवा टूल कॉल न करण्याचा निर्णय घेऊ शकते.

---

## अभ्यासाची उद्दिष्टे

या प्रात्यक्षिकाच्या अखेरीस तुम्ही हे करू शकाल:

- टूल कॉलिंगची पद्धत आणि AI एजंट्ससाठी तिचे महत्त्व स्पष्ट करणे
- OpenAI function-calling फॉरमॅट वापरून टूल स्कीमा परिभाषित करणे
- अनेक टप्प्यांच्या टूल-कॉलिंग संभाषणाचा प्रवाह हाताळणे
- टूल कॉल स्थानिक पातळीवर अंमलात आणून त्यांचे परिणाम मॉडेलला परत देणे
- टूल-कॉलिंग परिस्थितींसाठी योग्य मॉडेल निवडणे

---

## पूर्वतयारी

| आवश्यकता | तपशील |
|-------------|---------|
| **Foundry Local CLI** | स्थापित केलेले आणि तुमच्या `PATH` ([भाग 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript किंवा C# SDK स्थापित केलेले ([भाग 2](part2-foundry-local-sdk.md)) |
| **टूल कॉलिंगसाठीचे मॉडेल** | qwen2.5-0.5b (आपोआप डाउनलोड केले जाईल) |

---

## सराव

### सराव 1 — टूल कॉलिंगचा प्रवाह समजून घ्या

कोड लिहिण्यापूर्वी, हा क्रम आकृतीत अभ्यासा:

![टूल कॉलिंगच्या क्रमाची आकृती](../../../images/tool-calling-sequence.svg)

**महत्त्वाची निरीक्षणे:**

1. तुम्ही JSON Schema ऑब्जेक्ट्स म्हणून टूल्स आधीच परिभाषित करता
2. मॉडेलच्या प्रतिसादात नियमित मजकुराऐवजी `tool_calls` असते
3. प्रत्येक टूल कॉलला एक अद्वितीय `id` असतो, परिणाम परत करताना त्याचा संदर्भ देणे आवश्यक असते
4. अंतिम उत्तर तयार करताना मॉडेलला मागील सर्व संदेश *आणि* टूलचे परिणाम दिसतात
5. एका प्रतिसादात अनेक टूल कॉल होऊ शकतात

> **चर्चा:** फंक्शन्स थेट अंमलात आणण्याऐवजी मॉडेल टूल कॉल का परत करते? यामुळे कोणते सुरक्षा फायदे मिळतात?

---

### सराव 2 — टूल स्कीमा परिभाषित करणे

टूल्सची व्याख्या OpenAI च्या मानक function-calling फॉरमॅटचा वापर करून केली जाते. प्रत्येक टूलसाठी हे आवश्यक आहे:

- **`type`**: नेहमी `"function"`
- **`function.name`**: वर्णनात्मक फंक्शन नाव (उदा. `get_weather`)
- **`function.description`**: स्पष्ट वर्णन — टूल कधी कॉल करायचे हे ठरवण्यासाठी मॉडेल याचा वापर करते
- **`function.parameters`**: अपेक्षित आर्ग्युमेंट्सचे वर्णन करणारा JSON Schema ऑब्जेक्ट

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

> **टूलच्या वर्णनांसाठी सर्वोत्तम पद्धती:**
> - विशिष्ट रहा: "दिलेल्या शहराचे सध्याचे हवामान मिळवा" हे "हवामान मिळवा" यापेक्षा चांगले आहे
> - पॅरामीटर्सचे स्पष्ट वर्णन करा: योग्य मूल्ये भरण्यासाठी मॉडेल ही वर्णने वाचते
> - आवश्यक आणि ऐच्छिक पॅरामीटर्स स्पष्टपणे चिन्हांकित करा — यामुळे काय विचारायचे हे ठरवण्यात मॉडेलला मदत होते

---

### सराव 3 — टूल-कॉलिंगची उदाहरणे चालवा

प्रत्येक भाषेतील नमुना दोन टूल्स परिभाषित करतो (`get_weather` आणि `get_population`), टूलचा वापर सुरू करू शकणारा प्रश्न पाठवतो, विनंती केलेले टूल स्थानिक पातळीवर चालवतो आणि अंतिम उत्तरासाठी परिणाम परत पाठवतो.

नमुना टूल्स **अनुकरण केलेला डेटा**: परत करतात: हवामानाची माहिती कोडमध्ये निश्चित केलेली असते आणि लोकसंख्येची मूल्ये एका छोट्या लुकअप टेबलमधून मिळतात. ते हवामान सेवेशी संपर्क साधत नाहीत किंवा थेट माहिती मिळवत नाहीत. मॉडेल टूल वापरण्यास नकार देऊ शकते, रिकामा प्रतिसाद देऊ शकते किंवा चुकीचे अंतिम उत्तर देऊ शकते; त्यामुळे त्याच्या उत्तराची दाखवलेल्या टूल परिणामाशी तुलना करा. सामान्य मजकूर म्हणून छापलेली फंक्शनची विनंती ही संरचित टूल कॉल नसते आणि नमुन्यांद्वारे अंमलात आणली जात नाही.

<details>
<summary><strong>🐍 Python</strong></summary>

**पूर्वतयारी:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**चालवा:**
```bash
python foundry-local-tool-calling.py
```

> **समस्यानिवारण:** Windows वर, पुनर्निर्देशित आउटपुटमुळे `UnicodeEncodeError`त्रुटी आल्यास, नमुना सुरू करण्यापूर्वी PowerShell मध्ये `$env:PYTHONIOENCODING = "utf-8"` चालवा.

**अपेक्षित आउटपुट:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**कोडची माहिती** (`python/foundry-local-tool-calling.py`):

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

**पूर्वतयारी:**
```bash
cd javascript
npm install
```

**चालवा:**
```bash
node foundry-local-tool-calling.mjs
```

**अपेक्षित आउटपुट:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**कोडची माहिती** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK मॉडेल लोड करते आणि स्थानिक सेवा सुरू करते. नमुन्यात `model.id` हे `modelId` म्हणून हेल्परला दिले जाते; तो OpenAI SDK वापरून संदेश आणि टूलच्या व्याख्या पाठवतो:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

नमुन्याचा उर्वरित भाग `assistantMessage.tool_calls`तपासतो, विनंती केलेले प्रत्येक स्थानिक फंक्शन चालवतो आणि परिणाम मॉडेलला परत पाठवतो. मॉडेल आणि रननुसार आउटपुट बदलते; अंतिम उत्तराची टूलच्या परिणामाशी पडताळणी करा.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**पूर्वतयारी:**
```bash
cd csharp
dotnet restore
```

**चालवा:**
```bash
dotnet run toolcall
```

**अपेक्षित आउटपुट:**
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

**कोडची माहिती** (`csharp/ToolCalling.cs`):

C# टूल्स परिभाषित करण्यासाठी `ChatTool.CreateFunctionTool` हेल्पर वापरते:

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

### सराव 4 — टूल-कॉलिंग संभाषणाचा प्रवाह

संदेशांची रचना समजून घेणे अत्यंत महत्त्वाचे आहे. प्रत्येक टप्प्यावरचा `messages` ॲरे दाखवणारा संपूर्ण प्रवाह येथे दिला आहे:

**टप्पा 1 — सुरुवातीची विनंती:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**टप्पा 2 — मॉडेलचा प्रतिसाद tool_calls (मजकूराऐवजी):**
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

**टप्पा 3 — तुम्ही असिस्टंटचा संदेश आणि टूलचा परिणाम जोडता:**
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

**टप्पा 4 — टूलचा परिणाम वापरून मॉडेल अंतिम उत्तर तयार करते.**

> **महत्त्वाचे:** टूल संदेशातील `tool_call_id` हे टूल कॉलमधील `id` शी जुळले पाहिजे. यामुळे मॉडेल परिणामांचा विनंत्यांशी संबंध जोडते.

---

### सराव 5 — अनेक टूल कॉल

एका प्रतिसादात मॉडेल अनेक टूल कॉलची विनंती करू शकते. अनेक कॉल सुरू करण्यासाठी वापरकर्त्याचा संदेश बदलून पाहा:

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

मॉडेल दोन `tool_calls` परत करू शकते — एक `get_weather` साठी आणि एक `get_population`साठी. नमुना अनेक कॉल हाताळण्यासाठी त्यांच्यावर लूप चालवतो; परंतु मॉडेल कमी कॉल करू शकते किंवा थेट उत्तर देऊ शकते.

> **प्रयत्न करून पाहा:** वापरकर्त्याचा संदेश बदला आणि नमुना पुन्हा चालवा. मॉडेल दोन्ही टूल्स कॉल करते का?

---

### सराव 6 — स्वतःचे टूल जोडा

नमुन्यांपैकी एकामध्ये नवीन टूल जोडा. उदाहरणार्थ, एक `get_time` टूल जोडा:

1. टूल स्कीमा परिभाषित करा:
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

2. अंमलबजावणीचा लॉजिक जोडा:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. टूल `tools` ॲरेमध्ये जोडा आणि या प्रश्नासह चाचणी करा: "टोकियोमध्ये किती वाजले आहेत?"

> **आव्हान:** गणना करणारे टूल जोडा, उदाहरणार्थ `convert_temperature` सेल्सिअस आणि फॅरेनहाइटमध्ये रूपांतरण करणारे टूल. यासह चाचणी करा: "100°F चे सेल्सिअसमध्ये रूपांतर करा."

---

### सराव 7 — स्थानिक टूल-कॉलिंग क्लायंट्सची तुलना करा

Python आणि JavaScript नमुने Foundry Local च्या स्थानिक REST endpoint सह OpenAI SDK वापरतात. Foundry Local SDK मध्ये HTTP क्लायंटची गरज नसलेला मूळ session API देखील आहे.

नमुन्यातील विनंती आणि टूल-परिणाम लूपची JavaScript उदाहरणाशी तुलना करा: [Foundry Local सह टूल कॉलिंग वापरा](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)दोन्ही पद्धतींमध्ये, तुमचे ॲप्लिकेशन विनंती केलेले फंक्शन हाताळते आणि त्याचा परिणाम मॉडेलला परत देते.

---

### सराव 8 — समजून घेणे tool_choice

हे `tool_choice` पॅरामीटर मॉडेलने टूल्स कसे वापरावेत याची विनंती करतो:

| मूल्य | वर्तन |
|-------|-----------|
| `"auto"` | टूल कॉल करायचे की नाही हे मॉडेल ठरवते (मूलभूत) |
| `"none"` | टूल्स दिली असली तरी मॉडेल कोणतेही टूल कॉल करणार नाही |
| `"required"` | किमान एक टूल कॉल करण्याची विनंती करा (शक्य तितका प्रयत्न) |
| `{"type": "function", "function": {"name": "get_weather"}}` | नाव दिलेले टूल वापरण्याची विनंती करा (शक्य तितका प्रयत्न) |

Python नमुन्यात प्रत्येक पर्याय वापरून पाहा:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **टीप:** समर्थन मॉडेलनुसार बदलते. `"required"` आणि नाव दिलेल्या फंक्शनचे पर्याय शक्य तितक्या प्रयत्नांवर आधारित आहेत; त्यामुळे त्यांची प्रक्रिया करण्यापूर्वी प्रतिसादात टूल कॉल आहेत का हे नेहमी तपासा.

---

## सामान्य अडचणी

| समस्या | उपाय |
|---------|----------|
| मॉडेल कधीही टूल कॉल करत नाही | मॉडेलची टूल-कॉलिंग क्षमता तपासा आणि परिभाषित टूल्सपैकी एखाद्याची गरज असलेला प्रॉम्प्ट वापरून पाहा. |
| `tool_call_id` जुळत नाही | नेहमी टूल कॉल प्रतिसादातील `id` वापरा; हार्डकोड केलेले मूल्य वापरू नका |
| मॉडेल `arguments` | मध्ये चुकीचा JSON परत करते. लहान मॉडेल्स कधीकधी अवैध JSON तयार करतात. त्याभोवती `JSON.parse()` try/catch |
| ब्लॉक वापरा | मॉडेल अस्तित्वात नसलेले टूल कॉल करते `execute_tool` तुमच्या |
| फंक्शनमध्ये डीफॉल्ट हँडलर जोडा | टूल-कॉलिंगचे अनंत लूप (उदा. 5) अनियंत्रित लूप टाळण्यासाठी फेऱ्यांची कमाल संख्या ठरवा |

---

## मुख्य मुद्दे

1. **टूल कॉलिंगमुळे** मॉडेल्सना उत्तरांचा अंदाज बांधण्याऐवजी फंक्शन अंमलात आणण्याची विनंती करता येते
2. मॉडेल **कधीही कोड अंमलात आणत नाही**; काय चालवायचे हे तुमचे ॲप्लिकेशन ठरवते
3. टूल्सची व्याख्या **JSON Schema** ऑब्जेक्ट्स म्हणून केली जाते; हे OpenAI function-calling फॉरमॅटचे पालन करतात
4. संभाषणात **अनेक टप्प्यांची पद्धत**: वापरकर्ता, मग असिस्टंट (tool_calls)नंतर टूल (परिणाम)आणि मग असिस्टंटचे (अंतिम उत्तर)
5. तुम्ही निवडलेले **मॉडेल आणि व्हेरिएंट टूल कॉलिंगला समर्थन देतात का हे नेहमी तपासा**.
6. टूल-कॉलिंग विनंत्या पाठवण्यासाठी OpenAI-सुसंगत स्थानिक endpoint किंवा SDK चा मूळ session API वापरा

---

पुढे सुरू ठेवा [भाग 12: Zava Creative Writer साठी वेब UI तयार करणे](part12-zava-ui.md) रिअल-टाइम स्ट्रीमिंगसह मल्टी-एजंट पाइपलाइनमध्ये ब्राउझर-आधारित फ्रंट एंड जोडण्यासाठी.

---

[← भाग 10: कस्टम मॉडेल्स](part10-custom-models.md) | [भाग 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->