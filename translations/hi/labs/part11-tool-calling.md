![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग 11: स्थानीय मॉडल के साथ टूल कॉलिंग

> **लक्ष्य:** अपने स्थानीय मॉडल को बाहरी फ़ंक्शन कॉल करने में सक्षम बनाएँ (टूल) ताकि वह रीयल-टाइम डेटा प्राप्त कर सके, गणनाएँ कर सके या API के साथ इंटरैक्ट कर सके — यह सब आपके डिवाइस पर निजी रूप से चलता है।

## टूल कॉलिंग क्या है?

टूल कॉलिंग (जिसे **फ़ंक्शन कॉलिंग**) भी कहते हैं, भाषा मॉडल को आपके निर्धारित फ़ंक्शन चलाने का अनुरोध करने देती है। उत्तर का अनुमान लगाने के बजाय, मॉडल पहचानता है कि कोई टूल कब मददगार होगा और आपके कोड द्वारा चलाए जाने के लिए एक संरचित अनुरोध लौटाता है। आपका एप्लिकेशन फ़ंक्शन चलाता है, परिणाम वापस भेजता है और मॉडल उस जानकारी को अपने अंतिम उत्तर में शामिल करता है।

![टूल-कॉलिंग प्रवाह](../../../images/tool-calling-flow.svg)

यह पैटर्न ऐसे एजेंट बनाने के लिए ज़रूरी है जो ये काम कर सकें:

- **लाइव डेटा देखना** (मौसम, शेयर की कीमतें, डेटाबेस क्वेरी)
- **सटीक गणनाएँ करना** (गणित, इकाई रूपांतरण)
- **कार्रवाइयाँ करना** (ईमेल भेजना, टिकट बनाना, रिकॉर्ड अपडेट करना)
- **निजी सिस्टम तक पहुँचना** (आंतरिक API, फ़ाइल सिस्टम)

---

## टूल कॉलिंग कैसे काम करती है

टूल-कॉलिंग प्रवाह के चार चरण हैं:

| चरण | क्या होता है |
|-------|-------------|
| **1. टूल परिभाषित करें** | आप JSON Schema का उपयोग करके उपलब्ध फ़ंक्शन बताते हैं — नाम, विवरण और पैरामीटर |
| **2. मॉडल निर्णय लेता है** | मॉडल को आपका संदेश और टूल की परिभाषाएँ मिलती हैं। अगर कोई टूल मददगार हो, तो वह टेक्स्ट उत्तर के बजाय `tool_calls` प्रतिक्रिया लौटाता है |
| **3. स्थानीय रूप से चलाएँ** | आपका कोड टूल कॉल को पार्स करता है, फ़ंक्शन चलाता है और परिणाम एकत्र करता है |
| **4. अंतिम उत्तर** | आप टूल का परिणाम मॉडल को वापस भेजते हैं, जो उसका अंतिम उत्तर तैयार करता है |

> **मुख्य बात:** मॉडल कभी कोड नहीं चलाता। वह केवल *अनुरोध* करता है कि कोई टूल चलाया जाए। उस अनुरोध को मानना है या नहीं, यह आपका एप्लिकेशन तय करता है — इससे पूरा नियंत्रण आपके पास रहता है।

---

## कौन-से मॉडल टूल कॉलिंग का समर्थन करते हैं?

हर मॉडल टूल कॉलिंग का समर्थन नहीं करता। कैटलॉग में ऐसे मॉडल शामिल हैं, जैसे `qwen2.5-0.5b`, `qwen3-0.6b` और `phi-4-mini` जो इस क्षमता का विज्ञापन करते हैं। उपलब्धता, क्षमताएँ और डाउनलोड आकार वैरिएंट के अनुसार अलग-अलग हो सकते हैं और कैटलॉग अपडेट होने पर बदल सकते हैं।

जिस मॉडल का आप उपयोग करने की योजना बना रहे हैं, उसे जाँचें:

```bash
foundry model info qwen2.5-0.5b -o json
```

ढूँढ़ें `supportsToolCalling` और उदाहरण चलाने से पहले चुने गए वैरिएंट की जाँच करें। इस लैब में `qwen2.5-0.5b`का उपयोग किया गया है; समर्थित मॉडल भी अप्रत्याशित टूल कॉल कर सकता है या कोई टूल कॉल न करने का विकल्प चुन सकता है।

---

## सीखने के उद्देश्य

इस लैब के अंत तक आप ये काम कर सकेंगे:

- टूल-कॉलिंग पैटर्न समझाना और बताना कि AI एजेंटों के लिए यह क्यों महत्त्वपूर्ण है
- OpenAI function-calling फ़ॉर्मैट का उपयोग करके टूल स्कीमा परिभाषित करना
- बहु-टर्न टूल-कॉलिंग संवाद प्रवाह को संभालना
- स्थानीय रूप से टूल कॉल चलाना और परिणाम मॉडल को लौटाना
- टूल-कॉलिंग परिदृश्यों के लिए सही मॉडल चुनना

---

## पूर्वापेक्षाएँ

| आवश्यकता | विवरण |
|-------------|---------|
| **Foundry Local CLI** | इंस्टॉल किया हुआ और आपके `PATH` ([भाग 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript या C# SDK इंस्टॉल किया हुआ ([भाग 2](part2-foundry-local-sdk.md)) |
| **टूल-कॉलिंग मॉडल** | qwen2.5-0.5b (अपने आप डाउनलोड किया जाएगा) |

---

## अभ्यास

### अभ्यास 1 — टूल-कॉलिंग प्रवाह को समझें

कोड लिखने से पहले, इस क्रम आरेख का अध्ययन करें:

![टूल-कॉलिंग क्रम आरेख](../../../images/tool-calling-sequence.svg)

**मुख्य अवलोकन:**

1. आप पहले से ही JSON Schema ऑब्जेक्ट के रूप में टूल परिभाषित करते हैं
2. मॉडल के जवाब में नियमित सामग्री के बजाय `tool_calls` शामिल होता है
3. हर टूल कॉल का एक विशिष्ट `id` होता है, जिसका संदर्भ आपको परिणाम लौटाते समय देना होगा
4. अंतिम उत्तर तैयार करते समय मॉडल पिछले सभी संदेश *और* टूल के परिणाम देखता है
5. एक ही जवाब में कई टूल कॉल हो सकते हैं

> **चर्चा:** मॉडल सीधे फ़ंक्शन चलाने के बजाय टूल कॉल क्यों लौटाता है? इससे सुरक्षा के क्या लाभ मिलते हैं?

---

### अभ्यास 2 — टूल स्कीमा परिभाषित करना

टूल को मानक OpenAI function-calling फ़ॉर्मैट का उपयोग करके परिभाषित किया जाता है। हर टूल के लिए ये ज़रूरी हैं:

- **`type`**: हमेशा `"function"`
- **`function.name`**: एक वर्णनात्मक फ़ंक्शन नाम (उदाहरण के लिए, `get_weather`)
- **`function.description`**: एक स्पष्ट विवरण — मॉडल इसका उपयोग यह तय करने के लिए करता है कि टूल कब कॉल करना है
- **`function.parameters`**: अपेक्षित तर्कों का वर्णन करने वाला JSON Schema ऑब्जेक्ट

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

> **टूल विवरणों के लिए सर्वोत्तम तरीके:**
> - विशिष्ट रहें: “किसी दिए गए शहर का वर्तमान मौसम प्राप्त करें”, “मौसम प्राप्त करें” से बेहतर है
> - पैरामीटर स्पष्ट रूप से बताएँ: सही मान भरने के लिए मॉडल इन विवरणों को पढ़ता है
> - आवश्यक और वैकल्पिक पैरामीटर चिह्नित करें — इससे मॉडल को यह तय करने में मदद मिलती है कि क्या पूछना है

---

### अभ्यास 3 — टूल-कॉलिंग उदाहरण चलाएँ

हर भाषा का नमूना दो टूल परिभाषित करता है (`get_weather` और `get_population`), ऐसा प्रश्न भेजता है जिससे टूल का उपयोग शुरू हो सकता है, अनुरोधित टूल को स्थानीय रूप से चलाता है और अंतिम उत्तर के लिए परिणाम वापस भेजता है।

नमूना टूल **अनुकरण किया हुआ डेटा**: लौटाते हैं: मौसम हार्ड-कोड किया गया है और जनसंख्या के मान एक छोटी लुकअप तालिका से आते हैं। वे किसी मौसम सेवा से संपर्क नहीं करते या लाइव जानकारी प्राप्त नहीं करते। मॉडल टूल का उपयोग न करने, खाली जवाब देने या गलत अंतिम उत्तर देने का विकल्प भी चुन सकता है, इसलिए उसके जवाब की तुलना दिखाए गए टूल परिणाम से करें। सामान्य टेक्स्ट के रूप में छपा फ़ंक्शन अनुरोध संरचित टूल कॉल नहीं होता और नमूनों द्वारा चलाया नहीं जाता।

<details>
<summary><strong>🐍 Python</strong></summary>

**पूर्वापेक्षाएँ:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**चलाएँ:**
```bash
python foundry-local-tool-calling.py
```

> **समस्या निवारण:** Windows पर, यदि रीडायरेक्ट किए गए आउटपुट से `UnicodeEncodeError`त्रुटि आती है, तो नमूना शुरू करने से पहले PowerShell में `$env:PYTHONIOENCODING = "utf-8"` चलाएँ।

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

**कोड का विवरण** (`python/foundry-local-tool-calling.py`):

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

**पूर्वापेक्षाएँ:**
```bash
cd javascript
npm install
```

**चलाएँ:**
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

**कोड का विवरण** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK मॉडल लोड करता है और स्थानीय सेवा शुरू करता है। नमूना `model.id` को `modelId` के रूप में सहायक फ़ंक्शन को देता है, जो संदेश और टूल परिभाषाएँ भेजने के लिए OpenAI SDK का उपयोग करता है:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

नमूने का बाकी हिस्सा `assistantMessage.tool_calls`जाँचता है, हर अनुरोधित स्थानीय फ़ंक्शन चलाता है और परिणाम मॉडल को वापस भेजता है। आउटपुट मॉडल और रन के अनुसार बदलता है; अंतिम उत्तर को टूल परिणाम से मिलाकर जाँचें।

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**पूर्वापेक्षाएँ:**
```bash
cd csharp
dotnet restore
```

**चलाएँ:**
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

**कोड का विवरण** (`csharp/ToolCalling.cs`):

C# टूल परिभाषित करने के लिए `ChatTool.CreateFunctionTool` सहायक फ़ंक्शन का उपयोग करता है:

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

### अभ्यास 4 — टूल-कॉलिंग संवाद प्रवाह

संदेश संरचना को समझना महत्त्वपूर्ण है। यहाँ पूरा प्रवाह दिखाया गया है, जिसमें हर चरण पर `messages` ऐरे दिखाया गया है:

**चरण 1 — शुरुआती अनुरोध:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**चरण 2 — मॉडल जवाब में tool_calls (लौटाता है, सामग्री नहीं):**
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

**चरण 3 — आप असिस्टेंट संदेश और टूल परिणाम जोड़ते हैं:**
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

**चरण 4 — मॉडल टूल परिणाम का उपयोग करके अंतिम उत्तर देता है.**

> **महत्त्वपूर्ण:** टूल संदेश में मौजूद `tool_call_id` का मान टूल कॉल के `id` से मेल खाना चाहिए। इसी से मॉडल परिणामों को अनुरोधों से जोड़ता है।

---

### अभ्यास 5 — एक से अधिक टूल कॉल

मॉडल एक ही जवाब में कई टूल कॉल का अनुरोध कर सकता है। कई कॉल शुरू करने के लिए उपयोगकर्ता संदेश बदलकर देखें:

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

मॉडल दो `tool_calls` लौटा सकता है — एक `get_weather` के लिए और एक `get_population`के लिए। नमूना लूप चलाकर कई कॉल संभालता है, लेकिन मॉडल कम कॉल करने या सीधे जवाब देने का विकल्प चुन सकता है।

> **आज़माएँ:** उपयोगकर्ता संदेश बदलें और नमूना फिर चलाएँ। क्या मॉडल दोनों टूल कॉल करता है?

---

### अभ्यास 6 — अपना टूल जोड़ें

किसी एक नमूने में नया टूल जोड़ें। उदाहरण के लिए, एक `get_time` टूल जोड़ें:

1. टूल स्कीमा परिभाषित करें:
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

2. चलाने का लॉजिक जोड़ें:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. टूल को `tools` ऐरे में जोड़ें और इस प्रश्न से जाँचें: “टोक्यो में अभी क्या समय है?”

> **चुनौती:** ऐसा टूल जोड़ें जो कोई गणना करे, जैसे `convert_temperature` जो सेल्सियस और फ़ारेनहाइट के बीच रूपांतरण करता है। इसे इस प्रश्न से जाँचें: “100°F को सेल्सियस में बदलें।”

---

### अभ्यास 7 — स्थानीय टूल-कॉलिंग क्लाइंट की तुलना करें

Python और JavaScript नमूने Foundry Local के स्थानीय REST endpoint के साथ OpenAI SDK का उपयोग करते हैं। Foundry Local SDK एक नेटिव सेशन API भी देता है, जिसके लिए HTTP क्लाइंट की ज़रूरत नहीं होती।

नमूने के अनुरोध और टूल-परिणाम लूप की तुलना JavaScript उदाहरण से करें: [Foundry Local के साथ टूल कॉलिंग का उपयोग करें](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)। दोनों तरीकों में, आपका एप्लिकेशन अनुरोधित फ़ंक्शन संभालता है और उसका परिणाम मॉडल को लौटाता है।

---

### अभ्यास 8 — समझना tool_choice

पैरामीटर यह अनुरोध करता है कि मॉडल टूल का उपयोग किस तरह करे: `tool_choice` पैरामीटर यह अनुरोध करता है कि मॉडल टूल का उपयोग किस तरह करे:

| मान | व्यवहार |
|-------|-----------|
| `"auto"` | मॉडल तय करता है कि टूल कॉल करना है या नहीं (डिफ़ॉल्ट) |
| `"none"` | दिए गए टूल होने पर भी मॉडल कोई टूल कॉल नहीं करेगा |
| `"required"` | कम-से-कम एक टूल कॉल का अनुरोध करें (सर्वोत्तम प्रयास) |
| `{"type": "function", "function": {"name": "get_weather"}}` | नामित टूल का अनुरोध करें (सर्वोत्तम प्रयास) |

Python नमूने में हर विकल्प आज़माएँ:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **ध्यान दें:** समर्थन मॉडल के अनुसार बदलता है। `"required"` और नामित-फ़ंक्शन विकल्प सर्वोत्तम प्रयास पर आधारित हैं, इसलिए उन्हें संसाधित करने से पहले हमेशा जाँचें कि जवाब में टूल कॉल हैं या नहीं।

---

## आम समस्याएँ

| समस्या | समाधान |
|---------|----------|
| मॉडल कभी टूल कॉल नहीं करता | मॉडल की टूल-कॉलिंग क्षमता जाँचें और ऐसा प्रॉम्प्ट आज़माएँ जिसके लिए परिभाषित टूल में से किसी एक की ज़रूरत हो। |
| `tool_call_id` का बेमेल | हमेशा टूल कॉल के जवाब से प्राप्त `id` का उपयोग करें, न कि हार्ड-कोड किए गए मान का |
| मॉडल `arguments` | में कभी-कभी अमान्य JSON लौटाते हैं। इसे try `JSON.parse()` catch/से घेरें |
| मॉडल ऐसे टूल को कॉल करता है जो मौजूद नहीं है | अपने `execute_tool` फ़ंक्शन में डिफ़ॉल्ट हैंडलर जोड़ें |
| टूल-कॉलिंग का अनंत लूप | राउंड की अधिकतम संख्या निर्धारित करें (उदाहरण के लिए, 5) ताकि लूप अनियंत्रित न हो |

---

## मुख्य बातें

1. **टूल कॉलिंग** मॉडल को उत्तरों का अनुमान लगाने के बजाय फ़ंक्शन चलाने का अनुरोध करने देती है
2. मॉडल **कभी कोड नहीं चलाता**; आपका एप्लिकेशन तय करता है कि क्या चलाना है
3. टूल को **JSON Schema** ऑब्जेक्ट के रूप में, OpenAI function-calling फ़ॉर्मैट के अनुसार परिभाषित किया जाता है
4. संवाद में **बहु-टर्न पैटर्न**: उपयोगकर्ता, फिर असिस्टेंट (tool_calls), फिर टूल (परिणाम), फिर असिस्टेंट का (अंतिम उत्तर)
5. हमेशा जाँचें कि चुना गया **मॉडल और वैरिएंट टूल कॉलिंग का समर्थन करते हैं**.
6. टूल-कॉलिंग अनुरोध भेजने के लिए OpenAI-संगत स्थानीय endpoint या SDK का नेटिव सेशन API उपयोग करें

---

आगे बढ़ें: [भाग 12: Zava Creative Writer के लिए वेब UI बनाना](part12-zava-ui.md) ताकि रीयल-टाइम स्ट्रीमिंग के साथ बहु-एजेंट पाइपलाइन में ब्राउज़र-आधारित फ़्रंट एंड जोड़ा जा सके।

---

[← भाग 10: कस्टम मॉडल](part10-custom-models.md) | [भाग 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->