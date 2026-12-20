![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# भाग ११: स्थानीय मोडेलहरूसँग उपकरण आह्वान

> **लक्ष्य:** तपाईंको स्थानीय मोडेललाई बाह्य प्रकार्यहरू आह्वान गर्न सक्षम बनाउनुहोस् (उपकरणहरू) ताकि यसले वास्तविक-समयको डेटा प्राप्त गर्न, गणना गर्न वा API हरूसँग अन्तरक्रिया गर्न सकोस् — यी सबै तपाईंको उपकरणमा निजी रूपमा चल्छन्।

## उपकरण आह्वान भनेको के हो?

उपकरण आह्वान (यसलाई यो नामले पनि चिनिन्छ **प्रकार्य आह्वान**) यसले भाषा मोडेललाई तपाईंले परिभाषित गरेका प्रकार्यहरू कार्यान्वयन गर्न अनुरोध गर्न दिन्छ। उत्तर अड्कल गर्नुको सट्टा, मोडेलले उपकरण उपयोगी हुने अवस्था पहिचान गर्छ र तपाईंको कोडले कार्यान्वयन गर्न सक्ने संरचित अनुरोध फर्काउँछ। तपाईंको अनुप्रयोगले प्रकार्य चलाउँछ, परिणाम फिर्ता पठाउँछ र मोडेलले त्यो जानकारीलाई आफ्नो अन्तिम जवाफमा समावेश गर्छ।

![उपकरण आह्वानको प्रवाह](../../../images/tool-calling-flow.svg)

यो ढाँचा निम्न कार्य गर्न सक्ने एजेन्टहरू निर्माण गर्न आवश्यक छ:

- **ताजा डेटा खोज्नुहोस्** (मौसम, सेयर मूल्य, डेटाबेस क्वेरीहरू)
- **सटीक गणना गर्नुहोस्** (गणित, एकाइ रूपान्तरण)
- **कार्यहरू गर्नुहोस्** (इमेल पठाउने, टिकट सिर्जना गर्ने, अभिलेख अद्यावधिक गर्ने)
- **निजी प्रणालीहरूमा पहुँच गर्नुहोस्** (आन्तरिक API हरू, फाइल प्रणालीहरू)

---

## उपकरण आह्वान कसरी काम गर्छ

उपकरण आह्वानको प्रवाहमा चार चरण छन्:

| चरण | के हुन्छ |
|-------|-------------|
| **१. उपकरणहरू परिभाषित गर्नुहोस्** | JSON Schema प्रयोग गरी उपलब्ध प्रकार्यहरू वर्णन गर्नुहोस् — नाम, विवरण र प्यारामिटरहरू |
| **२. मोडेलले निर्णय गर्छ** | मोडेलले तपाईंको सन्देश र उपकरण परिभाषाहरू प्राप्त गर्छ। उपकरण उपयोगी हुने भए यसले `tool_calls` पाठको जवाफको सट्टा प्रतिक्रिया फर्काउँछ |
| **३. स्थानीय रूपमा कार्यान्वयन गर्नुहोस्** | तपाईंको कोडले उपकरण आह्वान पार्स गर्छ, प्रकार्य चलाउँछ र परिणाम सङ्कलन गर्छ |
| **४. अन्तिम जवाफ** | तपाईंले उपकरणको परिणाम मोडेललाई फिर्ता पठाउनुहुन्छ, जसले आफ्नो अन्तिम जवाफ तयार गर्छ |

> **मुख्य कुरा:** मोडेलले कहिल्यै कोड कार्यान्वयन गर्दैन। यसले केवल *अनुरोध गर्छ* कि कुनै उपकरण आह्वान गरियोस्। तपाईंको अनुप्रयोगले त्यो अनुरोध स्वीकार गर्ने कि नगर्ने निर्णय गर्छ — यसले तपाईंलाई पूर्ण नियन्त्रणमा राख्छ।

---

## कुन मोडेलहरूले उपकरण आह्वान समर्थन गर्छन्?

सबै मोडेलले उपकरण आह्वान समर्थन गर्दैनन्। सूचीमा यो क्षमता भएको भनी उल्लेख गरिएका `qwen2.5-0.5b`, `qwen3-0.6b` र `phi-4-mini` जस्ता मोडेलहरू छन्। उपलब्धता, क्षमता र डाउनलोड आकार भेरियन्टअनुसार फरक हुन सक्छन् र सूची अद्यावधिक हुँदा परिवर्तन हुन सक्छन्।

तपाईंले प्रयोग गर्ने योजना बनाएको मोडेल जाँच गर्नुहोस्:

```bash
foundry model info qwen2.5-0.5b -o json
```

खोज्नुहोस् `supportsToolCalling` र उदाहरण चलाउनुअघि चयन गरिएको भेरियन्ट जाँच गर्नुहोस्। यो अभ्यासमा `qwen2.5-0.5b`प्रयोग गरिएको छ; समर्थन गरिएको मोडेलले पनि अप्रत्याशित उपकरण आह्वान गर्न सक्छ वा कुनै उपकरण आह्वान नगर्ने निर्णय गर्न सक्छ।

---

## सिकाइका उद्देश्यहरू

यो अभ्यासको अन्त्यसम्ममा तपाईं सक्षम हुनुहुनेछ:

- उपकरण आह्वानको ढाँचा र AI एजेन्टहरूका लागि यसको महत्त्व व्याख्या गर्न
- OpenAI को function-calling ढाँचा प्रयोग गरेर उपकरण स्किमा परिभाषित गर्न
- बहु-चरणीय उपकरण आह्वान संवाद प्रवाह सम्हाल्न
- उपकरण आह्वानहरू स्थानीय रूपमा कार्यान्वयन गरी परिणामहरू मोडेललाई फर्काउन
- उपकरण आह्वानका परिस्थितिका लागि उपयुक्त मोडेल छान्न

---

## पूर्वापेक्षाहरू

| आवश्यकता | विवरण |
|-------------|---------|
| **Foundry Local CLI** | स्थापना गरिएको र तपाईंको `PATH` ([भाग १](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript वा C# SDK स्थापना गरिएको ([भाग २](part2-foundry-local-sdk.md)) |
| **उपकरण आह्वान गर्ने मोडेल** | qwen2.5-0.5b (स्वचालित रूपमा डाउनलोड गरिनेछ) |

---

## अभ्यासहरू

### अभ्यास १ — उपकरण आह्वानको प्रवाह बुझ्नुहोस्

कोड लेख्नुअघि, यो क्रमरेखा अध्ययन गर्नुहोस्:

![उपकरण आह्वानको क्रमरेखा](../../../images/tool-calling-sequence.svg)

**मुख्य अवलोकनहरू:**

1. तपाईंले उपकरणहरू JSON Schema वस्तुका रूपमा पहिले नै परिभाषित गर्नुहुन्छ
2. मोडेलको प्रतिक्रियामा सामान्य सामग्रीको सट्टा `tool_calls` हुन्छ
3. प्रत्येक उपकरण आह्वानको छुट्टै `id` हुन्छ, परिणाम फर्काउँदा तपाईंले त्यसलाई सन्दर्भ गर्नुपर्छ
4. मोडेलले अघिल्ला सबै सन्देशहरू *साथै* अन्तिम जवाफ तयार गर्दा उपकरणका परिणामहरू पनि देख्छ
5. एउटै प्रतिक्रियामा धेरै उपकरण आह्वान हुन सक्छन्

> **छलफल:** मोडेलले प्रकार्यहरू सिधै कार्यान्वयन गर्नुको सट्टा उपकरण आह्वान किन फर्काउँछ? यसले के-कस्ता सुरक्षा लाभ दिन्छ?

---

### अभ्यास २ — उपकरण स्किमा परिभाषित गर्ने

उपकरणहरू मानक OpenAI function-calling ढाँचा प्रयोग गरेर परिभाषित गरिन्छन्। प्रत्येक उपकरणलाई यी कुरा चाहिन्छ:

- **`type`**: सधैँ `"function"`
- **`function.name`**: वर्णनात्मक प्रकार्य नाम (जस्तै `get_weather`)
- **`function.description`**: स्पष्ट विवरण — उपकरण कहिले आह्वान गर्ने भनेर निर्णय गर्न मोडेलले यसको प्रयोग गर्छ
- **`function.parameters`**: अपेक्षित आर्गुमेन्टहरू वर्णन गर्ने JSON Schema वस्तु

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

> **उपकरण विवरणका लागि उत्तम अभ्यासहरू:**
> - स्पष्ट हुनुहोस्: “दिइएको सहरको हालको मौसम प्राप्त गर्नुहोस्” भन्ने “मौसम प्राप्त गर्नुहोस्” भन्दा राम्रो हो
> - प्यारामिटरहरू स्पष्ट रूपमा वर्णन गर्नुहोस्: सही मानहरू भर्न मोडेलले यी विवरणहरू पढ्छ
> - आवश्यक र वैकल्पिक प्यारामिटर छुट्याउनुहोस् — यसले मोडेललाई के सोध्ने भनेर निर्णय गर्न मद्दत गर्छ

---

### अभ्यास ३ — उपकरण आह्वानका उदाहरणहरू चलाउनुहोस्

प्रत्येक भाषाको नमुनाले दुईवटा उपकरण परिभाषित गर्छ (`get_weather` र `get_population`), उपकरण प्रयोग हुन सक्ने प्रश्न पठाउँछ, अनुरोध गरिएका उपकरणहरू स्थानीय रूपमा कार्यान्वयन गर्छ र अन्तिम जवाफका लागि परिणाम फिर्ता पठाउँछ।

नमुनाका उपकरणहरूले फर्काउने डेटा **अनुकरण गरिएको**: मौसमलाई कोडमै निश्चित गरिएको छ र जनसङ्ख्याका मानहरू सानो खोज तालिकाबाट लिइन्छन्। तिनीहरूले मौसम सेवासँग सम्पर्क गर्दैनन् वा ताजा जानकारी प्राप्त गर्दैनन्। मोडेलले उपकरण प्रयोग नगर्ने, खाली प्रतिक्रिया दिने वा गलत अन्तिम जवाफ दिने निर्णय पनि गर्न सक्छ, त्यसैले यसको जवाफलाई देखाइएको उपकरण परिणामसँग तुलना गर्नुहोस्। सामान्य पाठका रूपमा छापिएको प्रकार्य अनुरोध संरचित उपकरण आह्वान होइन र नमुनाहरूले त्यसलाई कार्यान्वयन गर्दैनन्।

<details>
<summary><strong>🐍 Python</strong></summary>

**पूर्वापेक्षाहरू:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**चलाउनुहोस्:**
```bash
python foundry-local-tool-calling.py
```

> **समस्या समाधान:** Windows मा, रिडाइरेक्ट गरिएको आउटपुटले `UnicodeEncodeError`त्रुटि देखाएमा, नमुना सुरु गर्नुअघि PowerShell मा `$env:PYTHONIOENCODING = "utf-8"` चलाउनुहोस्।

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

**कोडको व्याख्या** (`python/foundry-local-tool-calling.py`):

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

**पूर्वापेक्षाहरू:**
```bash
cd javascript
npm install
```

**चलाउनुहोस्:**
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

**कोडको व्याख्या** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK ले मोडेल लोड गर्छ र स्थानीय सेवा सुरु गर्छ। नमुनाले `model.id` लाई `modelId` सहायकमा पठाउँछ, जसले सन्देश र उपकरण परिभाषाहरू पठाउन OpenAI SDK प्रयोग गर्छ:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

नमुनाको बाँकी भागले `assistantMessage.tool_calls`जाँच गर्छ, अनुरोध गरिएका प्रत्येक स्थानीय प्रकार्य चलाउँछ र परिणामहरू मोडेललाई फिर्ता पठाउँछ। आउटपुट मोडेल र चलाइएको पटकअनुसार फरक हुन्छ; अन्तिम जवाफलाई उपकरण परिणामसँग जाँच गर्नुहोस्।

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**पूर्वापेक्षाहरू:**
```bash
cd csharp
dotnet restore
```

**चलाउनुहोस्:**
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

**कोडको व्याख्या** (`csharp/ToolCalling.cs`):

C# प्रयोग गर्छ `ChatTool.CreateFunctionTool` उपकरणहरू परिभाषित गर्न सहायक:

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

### अभ्यास ४ — उपकरण आह्वानको संवाद प्रवाह

सन्देश संरचना बुझ्नु अत्यन्त महत्त्वपूर्ण छ। यहाँ प्रत्येक चरणको `messages` एरे देखाइएको पूर्ण प्रवाह छ:

**चरण १ — प्रारम्भिक अनुरोध:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**चरण २ — मोडेलले tool_calls (सामग्री होइन):**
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

**सहित प्रतिक्रिया दिन्छ:**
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

**चरण ४ — मोडेलले उपकरणको परिणाम प्रयोग गरेर अन्तिम जवाफ तयार गर्छ.**

> **महत्त्वपूर्ण:** उपकरण सन्देशमा भएको `tool_call_id` उपकरण आह्वानको `id` सँग मेल खानुपर्छ। यसरी मोडेलले परिणामहरूलाई अनुरोधसँग जोड्छ।

---

### अभ्यास ५ — धेरै उपकरण आह्वानहरू

मोडेलले एउटै प्रतिक्रियामा धेरै उपकरण आह्वान अनुरोध गर्न सक्छ। धेरै आह्वान हुने गरी प्रयोगकर्ता सन्देश परिवर्तन गरेर हेर्नुहोस्:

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

मोडेलले दुईवटा `tool_calls` फर्काउन सक्छ — एउटा `get_weather` का लागि र अर्को `get_population`का लागि। नमुनाले तिनलाई लुपमार्फत सम्हाल्छ, तर मोडेलले कम आह्वान रोज्न वा सिधै जवाफ दिन सक्छ।

> **प्रयास गर्नुहोस्:** प्रयोगकर्ता सन्देश परिमार्जन गरेर नमुना फेरि चलाउनुहोस्। के मोडेलले दुवै उपकरण आह्वान गर्छ?

---

### अभ्यास ६ — आफ्नै उपकरण थप्नुहोस्

एउटा नयाँ उपकरण थपेर कुनै नमुनालाई विस्तार गर्नुहोस्। उदाहरणका लागि, एउटा `get_time` उपकरण थप्नुहोस्:

1. उपकरण स्किमा परिभाषित गर्नुहोस्:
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

2. कार्यान्वयनको तर्क थप्नुहोस्:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. उपकरणलाई `tools` एरेमा थपेर यो प्रश्न परीक्षण गर्नुहोस्: “टोकियोमा अहिले कति बज्यो?”

> **चुनौती:** गणना गर्ने उपकरण थप्नुहोस्, जस्तै `convert_temperature` सेल्सियस र फरेनहाइटबीच रूपान्तरण गर्ने उपकरण। यस प्रश्नबाट परीक्षण गर्नुहोस्: “100°F लाई सेल्सियसमा रूपान्तरण गर्नुहोस्।”

---

### अभ्यास ७ — स्थानीय उपकरण आह्वान क्लाइन्टहरू तुलना गर्नुहोस्

Python र JavaScript नमुनाहरूले Foundry Local को स्थानीय REST endpoint सँग OpenAI SDK प्रयोग गर्छन्। Foundry Local SDK ले HTTP क्लाइन्ट आवश्यक नपर्ने नेटिभ सेसन API पनि उपलब्ध गराउँछ।

नमुनाको अनुरोध र उपकरण-परिणाम लुपलाई JavaScript उदाहरणसँग तुलना गर्नुहोस्: [Foundry Local सँग उपकरण आह्वान प्रयोग गर्नुहोस्](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)। दुवै तरिकामा, तपाईंको अनुप्रयोगले अनुरोध गरिएको प्रकार्य सम्हाल्छ र त्यसको परिणाम मोडेललाई फर्काउँछ।

---

### अभ्यास ८ — बुझाइ tool_choice

यो `tool_choice` प्यारामिटरले मोडेलले उपकरणहरू कसरी प्रयोग गरोस् भन्ने अनुरोध गर्छ:

| मान | व्यवहार |
|-------|-----------|
| `"auto"` | उपकरण आह्वान गर्ने कि नगर्ने भनेर मोडेलले निर्णय गर्छ (पूर्वनिर्धारित) |
| `"none"` | उपकरणहरू उपलब्ध गराइए पनि मोडेलले कुनै उपकरण आह्वान गर्दैन |
| `"required"` | कम्तीमा एउटा उपकरण आह्वान गर्न अनुरोध गर्नुहोस् (उत्तम प्रयास) |
| `{"type": "function", "function": {"name": "get_weather"}}` | नाम दिइएको उपकरण आह्वान गर्न अनुरोध गर्नुहोस् (उत्तम प्रयास) |

Python नमुनामा प्रत्येक विकल्प प्रयोग गरेर हेर्नुहोस्:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **ध्यान दिनुहोस्:** समर्थन मोडेलअनुसार फरक हुन्छ। `"required"` र नाम दिइएको प्रकार्य छनोट उत्तम प्रयास मात्र हुन्, त्यसैले तिनलाई प्रशोधन गर्नुअघि प्रतिक्रियामा उपकरण आह्वान छ कि छैन सधैँ जाँच गर्नुहोस्।

---

## सामान्य समस्याहरू

| समस्या | समाधान |
|---------|----------|
| मोडेलले कहिल्यै उपकरण आह्वान गर्दैन | मोडेलमा उपकरण आह्वान गर्ने क्षमता छ कि छैन जाँच्नुहोस् र परिभाषित उपकरणमध्ये कुनै एउटा आवश्यक पर्ने प्रम्प्ट प्रयास गर्नुहोस्। |
| `tool_call_id` बेमेल | सधैँ `id` उपकरण आह्वान प्रतिक्रियामा आएको मान प्रयोग गर्नुहोस्, पहिल्यै निश्चित गरिएको मान होइन |
| मोडेलले `arguments` | मा गलत JSON फर्काउँछ। साना मोडेलहरूले कहिलेकाहीँ अमान्य JSON दिन्छन्। `JSON.parse()` लाई try/catch |
| मोडेलले नभएको उपकरण आह्वान गर्छ | आफ्नो `execute_tool` प्रकार्यमा पूर्वनिर्धारित ह्यान्डलर थप्नुहोस् |
| अन्त्यहीन उपकरण आह्वान लुप | चरणहरूको अधिकतम सङ्ख्या तोक्नुहोस् (जस्तै ५) नियन्त्रणबाहिर जाने लुप रोक्न |

---

## मुख्य सिकाइहरू

1. **उपकरण आह्वानले** मोडेललाई जवाफ अड्कल गर्नुको सट्टा प्रकार्य कार्यान्वयन गर्न अनुरोध गर्न दिन्छ
2. मोडेलले **कहिल्यै कोड कार्यान्वयन गर्दैन**; के चलाउने भनेर तपाईंको अनुप्रयोगले निर्णय गर्छ
3. उपकरणहरूलाई **JSON Schema** वस्तुका रूपमा, OpenAI function-calling ढाँचाअनुसार परिभाषित गरिन्छ
4. संवादमा **बहु-चरणीय ढाँचा**: प्रयोगकर्ता, त्यसपछि सहायक (tool_calls), त्यसपछि उपकरण (परिणामहरू), त्यसपछि सहायकको (अन्तिम जवाफ)
5. तपाईंले छानेको **मोडेल र भेरियन्टले उपकरण आह्वान समर्थन गर्छन् कि गर्दैनन् सधैँ जाँच गर्नुहोस्**.
6. उपकरण आह्वानका अनुरोध पठाउन OpenAI-सँग मिल्ने स्थानीय endpoint वा SDK को नेटिभ सेसन API प्रयोग गर्नुहोस्

---

अगाडि बढ्नुहोस्: [भाग १२: Zava Creative Writer का लागि वेब UI निर्माण](part12-zava-ui.md) वास्तविक-समय स्ट्रिमिङसहित बहु-एजेन्ट पाइपलाइनमा ब्राउजर-आधारित फ्रन्ट एन्ड थप्न।

---

[← भाग १०: आफूअनुकूल मोडेलहरू](part10-custom-models.md) | [भाग १२: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->