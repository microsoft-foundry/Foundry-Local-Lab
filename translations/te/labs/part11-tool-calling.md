![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# భాగం 11: స్థానిక మోడళ్లతో టూల్ కాలింగ్

> **లక్ష్యం:** మీ స్థానిక మోడల్ బాహ్య ఫంక్షన్‌లను కాల్ చేయగలిగేలా చేయండి (టూల్స్) దాంతో అది నిజ-సమయ డేటాను పొందగలదు, లెక్కలు చేయగలదు లేదా APIలతో పరస్పర చర్య చేయగలదు — ఇవన్నీ మీ పరికరంలోనే ప్రైవేట్‌గా జరుగుతాయి.

## టూల్ కాలింగ్ అంటే ఏమిటి?

టూల్ కాలింగ్ (దీనినే ఇలా కూడా అంటారు **ఫంక్షన్ కాలింగ్**) మీరు నిర్వచించిన ఫంక్షన్‌లను అమలు చేయమని భాషా మోడల్ అభ్యర్థించడానికి వీలు కల్పిస్తుంది. సమాధానాన్ని ఊహించడానికి బదులుగా, టూల్ ఉపయోగపడుతుందని మోడల్ గుర్తించి, మీ కోడ్ అమలు చేయడానికి ఒక నిర్మాణబద్ధమైన అభ్యర్థనను అందిస్తుంది. మీ అప్లికేషన్ ఫంక్షన్‌ను అమలు చేసి, ఫలితాన్ని తిరిగి పంపుతుంది; ఆ సమాచారాన్ని మోడల్ తన తుది సమాధానంలో పొందుపరుస్తుంది.

![టూల్-కాలింగ్ ప్రక్రియ](../../../images/tool-calling-flow.svg)

కింది పనులు చేయగల ఏజెంట్‌లను నిర్మించడానికి ఈ నమూనా చాలా అవసరం:

- **ప్రత్యక్ష డేటాను వెతకడం** (వాతావరణం, స్టాక్ ధరలు, డేటాబేస్ ప్రశ్నలు)
- **ఖచ్చితమైన లెక్కలు చేయడం** (గణితం, కొలతల మార్పిడులు)
- **చర్యలు చేయడం** (ఈమెయిల్‌లు పంపడం, టికెట్‌లు సృష్టించడం, రికార్డులను నవీకరించడం)
- **ప్రైవేట్ సిస్టమ్‌లను యాక్సెస్ చేయడం** (అంతర్గత APIలు, ఫైల్ సిస్టమ్‌లు)

---

## టూల్ కాలింగ్ ఎలా పనిచేస్తుంది

టూల్-కాలింగ్ ప్రక్రియలో నాలుగు దశలు ఉంటాయి:

| దశ | ఏమి జరుగుతుంది |
|-------|-------------|
| **1. టూల్స్ నిర్వచించండి** | JSON Schema ఉపయోగించి అందుబాటులో ఉన్న ఫంక్షన్‌లను వివరించండి — పేరు, వివరణ, పారామీటర్‌లు |
| **2. మోడల్ నిర్ణయిస్తుంది** | మోడల్‌కు మీ సందేశంతో పాటు టూల్ నిర్వచనాలు అందుతాయి. టూల్ ఉపయోగపడితే, అది ఒక `tool_calls` టెక్స్ట్ సమాధానానికి బదులుగా ప్రతిస్పందనను అందిస్తుంది |
| **3. స్థానికంగా అమలు చేయండి** | మీ కోడ్ టూల్ కాల్‌ను విశ్లేషించి, ఫంక్షన్‌ను అమలు చేసి, ఫలితాన్ని సేకరిస్తుంది |
| **4. తుది సమాధానం** | టూల్ ఫలితాన్ని మోడల్‌కు తిరిగి పంపితే, అది తుది సమాధానాన్ని రూపొందిస్తుంది |

> **ముఖ్యాంశం:** మోడల్ కోడ్‌ను ఎప్పుడూ అమలు చేయదు. అది కేవలం *అభ్యర్థిస్తుంది* ఒక టూల్‌ను కాల్ చేయాలని. ఆ అభ్యర్థనను అంగీకరించాలా వద్దా అనేది మీ అప్లికేషన్ నిర్ణయిస్తుంది — దీనివల్ల పూర్తి నియంత్రణ మీ చేతుల్లో ఉంటుంది.

---

## ఏ మోడళ్లు టూల్ కాలింగ్‌కు మద్దతు ఇస్తాయి?

ప్రతి మోడల్ టూల్ కాలింగ్‌కు మద్దతు ఇవ్వదు. కేటలాగ్‌లో ఈ సామర్థ్యం ఉందని తెలిపే `qwen2.5-0.5b`, `qwen3-0.6b` మరియు `phi-4-mini` వంటి మోడళ్లు ఉన్నాయి. వేరియంట్‌ను బట్టి లభ్యత, సామర్థ్యాలు, డౌన్‌లోడ్ పరిమాణాలు మారవచ్చు; కేటలాగ్ నవీకరించబడినప్పుడు ఇవి కూడా మారుతాయి.

మీరు ఉపయోగించాలనుకునే మోడల్‌ను తనిఖీ చేయండి:

```bash
foundry model info qwen2.5-0.5b -o json
```

దీని కోసం చూడండి `supportsToolCalling` మరియు ఉదాహరణను అమలు చేయడానికి ముందు ఎంచుకున్న వేరియంట్‌ను పరిశీలించండి. ఈ ల్యాబ్‌లో `qwen2.5-0.5b`ఉపయోగించబడుతుంది; మద్దతు ఉన్న మోడల్ కూడా ఊహించని టూల్ కాల్‌ను ఇవ్వవచ్చు లేదా టూల్‌ను కాల్ చేయకూడదని ఎంచుకోవచ్చు.

---

## నేర్చుకునే లక్ష్యాలు

ఈ ల్యాబ్ పూర్తయ్యేసరికి మీరు చేయగలిగేవి:

- టూల్-కాలింగ్ నమూనాను, AI ఏజెంట్‌లకు అది ఎందుకు ముఖ్యమో వివరించడం
- OpenAI ఫంక్షన్-కాలింగ్ ఫార్మాట్ ఉపయోగించి టూల్ స్కీమాలను నిర్వచించడం
- బహుళ-టర్న్ టూల్-కాలింగ్ సంభాషణ ప్రక్రియను నిర్వహించడం
- టూల్ కాల్‌లను స్థానికంగా అమలు చేసి, ఫలితాలను మోడల్‌కు తిరిగి పంపడం
- టూల్-కాలింగ్ సందర్భాలకు సరైన మోడల్‌ను ఎంచుకోవడం

---

## ముందస్తు అవసరాలు

| అవసరం | వివరాలు |
|-------------|---------|
| **Foundry Local CLI** | ఇన్‌స్టాల్ చేయబడి ఉండాలి, అలాగే మీ `PATH` ([భాగం 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript లేదా C# SDK ఇన్‌స్టాల్ చేయబడి ఉండాలి ([భాగం 2](part2-foundry-local-sdk.md)) |
| **టూల్-కాలింగ్ మోడల్** | qwen2.5-0.5b (స్వయంచాలకంగా డౌన్‌లోడ్ అవుతుంది) |

---

## అభ్యాసాలు

### అభ్యాసం 1 — టూల్-కాలింగ్ ప్రక్రియను అర్థం చేసుకోండి

కోడ్ రాయడానికి ముందు, ఈ క్రమ రేఖాచిత్రాన్ని పరిశీలించండి:

![టూల్-కాలింగ్ క్రమ రేఖాచిత్రం](../../../images/tool-calling-sequence.svg)

**ముఖ్యమైన పరిశీలనలు:**

1. JSON Schema ఆబ్జెక్టులుగా టూల్స్‌ను ముందుగానే నిర్వచిస్తారు
2. మోడల్ ప్రతిస్పందనలో `tool_calls` సాధారణ కంటెంట్‌కు బదులుగా ఉంటాయి
3. ప్రతి టూల్ కాల్‌కు ఒక ప్రత్యేకమైన `id` ఉంటుంది; ఫలితాలను తిరిగి పంపేటప్పుడు దానినే సూచించాలి
4. తుది సమాధానాన్ని రూపొందించేటప్పుడు మోడల్, మునుపటి సందేశాలన్నింటినీ *తో పాటు* టూల్ ఫలితాలను కూడా చూస్తుంది
5. ఒకే ప్రతిస్పందనలో అనేక టూల్ కాల్‌లు జరగవచ్చు

> **చర్చ:** ఫంక్షన్‌లను నేరుగా అమలు చేయడానికి బదులుగా మోడల్ టూల్ కాల్‌లను ఎందుకు అందిస్తుంది? దీని వల్ల ఎలాంటి భద్రతా ప్రయోజనాలు లభిస్తాయి?

---

### అభ్యాసం 2 — టూల్ స్కీమాలను నిర్వచించడం

ప్రామాణిక OpenAI ఫంక్షన్-కాలింగ్ ఫార్మాట్‌ను ఉపయోగించి టూల్స్‌ను నిర్వచిస్తారు. ప్రతి టూల్‌కు ఇవి అవసరం:

- **`type`**: ఎల్లప్పుడూ `"function"`
- **`function.name`**: వివరణాత్మకమైన ఫంక్షన్ పేరు (ఉదా. `get_weather`)
- **`function.description`**: స్పష్టమైన వివరణ — టూల్‌ను ఎప్పుడు కాల్ చేయాలో నిర్ణయించడానికి మోడల్ దీనిని ఉపయోగిస్తుంది
- **`function.parameters`**: అవసరమైన ఆర్గ్యుమెంట్‌లను వివరించే JSON Schema ఆబ్జెక్ట్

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

> **టూల్ వివరణల కోసం ఉత్తమ పద్ధతులు:**
> - నిర్దిష్టంగా చెప్పండి: "ఇచ్చిన నగరానికి ప్రస్తుత వాతావరణాన్ని పొందండి" అనేది "వాతావరణాన్ని పొందండి" కంటే మెరుగైనది
> - పారామీటర్‌లను స్పష్టంగా వివరించండి: సరైన విలువలను నింపడానికి మోడల్ ఈ వివరణలను చదువుతుంది
> - తప్పనిసరి, ఐచ్ఛిక పారామీటర్‌లను గుర్తించండి — ఇది ఏమి అడగాలో మోడల్ నిర్ణయించడంలో సహాయపడుతుంది

---

### అభ్యాసం 3 — టూల్-కాలింగ్ ఉదాహరణలను అమలు చేయండి

ప్రతి భాషా నమూనా రెండు టూల్స్‌ను నిర్వచిస్తుంది (`get_weather` మరియు `get_population`), టూల్ వినియోగాన్ని ప్రేరేపించే అవకాశం ఉన్న ప్రశ్నను పంపి, అభ్యర్థించిన టూల్‌లను స్థానికంగా అమలు చేసి, తుది సమాధానం కోసం ఫలితాన్ని తిరిగి పంపుతుంది.

నమూనాలోని టూల్స్ అందించేది **అనుకరణ డేటా**: వాతావరణ సమాచారం కోడ్‌లో స్థిరంగా ఇవ్వబడింది; జనాభా విలువలు చిన్న శోధన పట్టిక నుంచి వస్తాయి. అవి వాతావరణ సేవను సంప్రదించవు లేదా ప్రత్యక్ష సమాచారాన్ని పొందవు. మోడల్ టూల్‌ను ఉపయోగించకపోవచ్చు, ఖాళీ ప్రతిస్పందన ఇవ్వవచ్చు లేదా తప్పుడు తుది సమాధానం చెప్పవచ్చు; కాబట్టి దాని సమాధానాన్ని చూపిన టూల్ ఫలితంతో సరిపోల్చండి. సాధారణ టెక్స్ట్‌గా ముద్రించిన ఫంక్షన్ అభ్యర్థన నిర్మాణబద్ధమైన టూల్ కాల్ కాదు; నమూనాలు దాన్ని అమలు చేయవు.

<details>
<summary><strong>🐍 Python</strong></summary>

**ముందస్తు అవసరాలు:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**అమలు చేయండి:**
```bash
python foundry-local-tool-calling.py
```

> **సమస్య పరిష్కారం:** Windowsలో, దారి మళ్లించిన అవుట్‌పుట్ వల్ల `UnicodeEncodeError`లోపం వస్తే, నమూనాను ప్రారంభించే ముందు PowerShellలో `$env:PYTHONIOENCODING = "utf-8"` అమలు చేయండి.

**ఆశించిన అవుట్‌పుట్:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**కోడ్ వివరణ** (`python/foundry-local-tool-calling.py`):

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

**ముందస్తు అవసరాలు:**
```bash
cd javascript
npm install
```

**అమలు చేయండి:**
```bash
node foundry-local-tool-calling.mjs
```

**ఆశించిన అవుట్‌పుట్:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**కోడ్ వివరణ** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK మోడల్‌ను లోడ్ చేసి, స్థానిక సేవను ప్రారంభిస్తుంది. నమూనా `model.id` ను `modelId` గా సహాయక ఫంక్షన్‌కు పంపుతుంది; ఆ ఫంక్షన్ సందేశాలు, టూల్ నిర్వచనాలను పంపడానికి OpenAI SDKను ఉపయోగిస్తుంది:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

నమూనాలోని మిగతా భాగం `assistantMessage.tool_calls`ను తనిఖీ చేసి, అభ్యర్థించిన ప్రతి స్థానిక ఫంక్షన్‌ను అమలు చేసి, ఫలితాలను మోడల్‌కు తిరిగి పంపుతుంది. అవుట్‌పుట్ మోడల్‌ను, అమలును బట్టి మారుతుంది; తుది సమాధానాన్ని టూల్ ఫలితంతో సరిపోల్చి నిర్ధారించండి.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**ముందస్తు అవసరాలు:**
```bash
cd csharp
dotnet restore
```

**అమలు చేయండి:**
```bash
dotnet run toolcall
```

**ఆశించిన అవుట్‌పుట్:**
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

**కోడ్ వివరణ** (`csharp/ToolCalling.cs`):

C# ను నిర్వచించడానికి `ChatTool.CreateFunctionTool` సహాయక ఫంక్షన్‌ను ఉపయోగిస్తుంది:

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

### అభ్యాసం 4 — టూల్-కాలింగ్ సంభాషణ ప్రక్రియ

సందేశాల నిర్మాణాన్ని అర్థం చేసుకోవడం చాలా కీలకం. ప్రతి దశలోని `messages` అర్రేను చూపించే పూర్తి ప్రక్రియ ఇక్కడ ఉంది:

**దశ 1 — ప్రారంభ అభ్యర్థన:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**దశ 2 — మోడల్ tool_calls (కంటెంట్‌కు బదులుగా ప్రతిస్పందిస్తుంది):**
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

**దశ 3 — అసిస్టెంట్ సందేశాన్ని, అలాగే టూల్ ఫలితాన్ని జోడించండి:**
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

**దశ 4 — టూల్ ఫలితాన్ని ఉపయోగించి మోడల్ తుది సమాధానాన్ని రూపొందిస్తుంది.**

> **ముఖ్యం:** టూల్ సందేశంలోని `tool_call_id` తప్పనిసరిగా టూల్ కాల్‌లోని `id` తో సరిపోవాలి. ఫలితాలను అభ్యర్థనలతో మోడల్ అనుసంధానించేది ఈ విధంగానే.

---

### అభ్యాసం 5 — అనేక టూల్ కాల్‌లు

ఒకే ప్రతిస్పందనలో మోడల్ అనేక టూల్ కాల్‌లను అభ్యర్థించవచ్చు. అనేక కాల్‌లను ప్రేరేపించేలా వినియోగదారు సందేశాన్ని మార్చి ప్రయత్నించండి:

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

మోడల్ రెండు `tool_calls` లను ఇవ్వవచ్చు — ఒకటి `get_weather` కోసం, మరొకటి `get_population`కోసం. నమూనా వాటి ద్వారా లూప్ చేస్తూ అనేక కాల్‌లను నిర్వహిస్తుంది; అయితే మోడల్ తక్కువ కాల్‌లను ఎంచుకోవచ్చు లేదా నేరుగా సమాధానం ఇవ్వవచ్చు.

> **ప్రయత్నించండి:** వినియోగదారు సందేశాన్ని మార్చి నమూనాను మళ్లీ అమలు చేయండి. మోడల్ రెండు టూల్స్‌నూ కాల్ చేస్తుందా?

---

### అభ్యాసం 6 — మీ స్వంత టూల్‌ను జోడించండి

నమూనాల్లో ఒకదానికి కొత్త టూల్‌ను జోడించి విస్తరించండి. ఉదాహరణకు, ఒక `get_time` టూల్‌ను జోడించండి:

1. టూల్ స్కీమాను నిర్వచించండి:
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

2. అమలు లాజిక్‌ను జోడించండి:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. టూల్‌ను `tools` అర్రేకు జోడించి, "టోక్యోలో ఇప్పుడు సమయం ఎంత?" అని పరీక్షించండి

> **సవాలు:** ఉదాహరణకు, సెల్సియస్ మరియు ఫారెన్‌హీట్ మధ్య మార్పిడి చేసే `convert_temperature` వంటి లెక్క చేసే టూల్‌ను జోడించండి. "100°Fను సెల్సియస్‌కు మార్చండి" అని పరీక్షించండి.

---

### అభ్యాసం 7 — స్థానిక టూల్-కాలింగ్ క్లయింట్‌లను పోల్చండి

Python, JavaScript నమూనాలు Foundry Local స్థానిక REST endpointతో OpenAI SDKను ఉపయోగిస్తాయి. HTTP క్లయింట్ అవసరం లేని స్థానిక సెషన్ APIను కూడా Foundry Local SDK అందిస్తుంది.

నమూనాలోని అభ్యర్థన, టూల్ ఫలితాల లూప్‌ను JavaScript ఉదాహరణతో పోల్చండి: [Foundry Localతో టూల్ కాలింగ్ ఉపయోగించండి](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). ఈ రెండు విధానాల్లోనూ, మీ అప్లికేషన్ అభ్యర్థించిన ఫంక్షన్‌ను నిర్వహించి, దాని ఫలితాన్ని మోడల్‌కు తిరిగి పంపుతుంది.

---

### అభ్యాసం 8 — అర్థం చేసుకోవడం tool_choice

ఈ `tool_choice` పారామీటర్, మోడల్ టూల్స్‌ను ఎలా ఉపయోగించాలో అభ్యర్థిస్తుంది:

| విలువ | ప్రవర్తన |
|-------|-----------|
| `"auto"` | టూల్‌ను కాల్ చేయాలా వద్దా అని మోడల్ నిర్ణయిస్తుంది (డిఫాల్ట్) |
| `"none"` | టూల్స్ అందించినా, మోడల్ వాటిలో దేనినీ కాల్ చేయదు |
| `"required"` | కనీసం ఒక టూల్ కాల్‌ను అభ్యర్థిస్తుంది (సాధ్యమైనంత వరకు) |
| `{"type": "function", "function": {"name": "get_weather"}}` | పేరు పేర్కొన్న టూల్‌ను అభ్యర్థిస్తుంది (సాధ్యమైనంత వరకు) |

Python నమూనాలో ప్రతి ఎంపికను ప్రయత్నించండి:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **గమనిక:** మద్దతు మోడల్‌ను బట్టి మారుతుంది. `"required"` మరియు పేరు పేర్కొన్న ఫంక్షన్ ఎంపికలు సాధ్యమైనంత వరకే పనిచేస్తాయి; కాబట్టి వాటిని ప్రాసెస్ చేయడానికి ముందు ప్రతిస్పందనలో టూల్ కాల్‌లు ఉన్నాయో లేదో ఎల్లప్పుడూ తనిఖీ చేయండి.

---

## సాధారణ సమస్యలు

| సమస్య | పరిష్కారం |
|---------|----------|
| మోడల్ టూల్స్‌ను ఎప్పుడూ కాల్ చేయదు | మోడల్‌కు టూల్ కాలింగ్ సామర్థ్యం ఉందോയെന്ന് తనిఖీ చేసి, నిర్వచించిన టూల్‌లలో ఒకటి అవసరమయ్యే ప్రాంప్ట్‌ను ప్రయత్నించండి. |
| `tool_call_id` అసమతుల్యత | ఎల్లప్పుడూ `id` స్థిరంగా నిర్దేశించిన విలువను కాకుండా, టూల్ కాల్ ప్రతిస్పందనలోని దానినే ఉపయోగించండి |
| మోడల్ `arguments` | లో తప్పుగా రూపొందిన JSONను అందిస్తుంది. చిన్న మోడళ్లు అప్పుడప్పుడు చెల్లని JSONను రూపొందిస్తాయి. దీన్ని `JSON.parse()` try/catch |
| లో చుట్టండి | లేని టూల్‌ను మోడల్ కాల్ చేస్తుంది `execute_tool` ఫంక్షన్‌లో డిఫాల్ట్ హ్యాండ్లర్‌ను జోడించండి |
| అనంతమైన టూల్-కాలింగ్ లూప్ | గరిష్ఠ రౌండ్‌ల సంఖ్యను సెట్ చేయండి (ఉదా. 5) నియంత్రణలేని లూప్‌లను నివారించడానికి |

---

## ముఖ్యమైన విషయాలు

1. **టూల్ కాలింగ్** సమాధానాలను ఊహించడానికి బదులుగా ఫంక్షన్ అమలును మోడళ్లు అభ్యర్థించడానికి వీలు కల్పిస్తుంది
2. మోడల్ **కోడ్‌ను ఎప్పుడూ అమలు చేయదు**; ఏది అమలు చేయాలో మీ అప్లికేషన్ నిర్ణయిస్తుంది
3. టూల్స్‌ను **JSON Schema** ఆబ్జెక్టులుగా, OpenAI ఫంక్షన్-కాలింగ్ ఫార్మాట్‌ను అనుసరించి నిర్వచిస్తారు
4. సంభాషణలో **బహుళ-టర్న్ నమూనా**: వినియోగదారు, ఆపై అసిస్టెంట్ (tool_calls), ఆపై టూల్ (ఫలితాలు), ఆపై అసిస్టెంట్ (తుది సమాధానం)
5. మీరు ఎంచుకున్న **మోడల్, వేరియంట్ టూల్ కాలింగ్‌కు మద్దతు ఇస్తున్నాయో లేదో ఎల్లప్పుడూ తనిఖీ చేయండి**.
6. టూల్-కాలింగ్ అభ్యర్థనలను పంపడానికి OpenAI-అనుకూల స్థానిక endpointను లేదా SDK స్థానిక సెషన్ APIను ఉపయోగించండి

---

కొనసాగండి: [భాగం 12: Zava Creative Writer కోసం వెబ్ UI నిర్మాణం](part12-zava-ui.md) బహుళ-ఏజెంట్ పైప్‌లైన్‌కు నిజ-సమయ స్ట్రీమింగ్‌తో బ్రౌజర్-ఆధారిత ఫ్రంట్ ఎండ్‌ను జోడించడానికి.

---

[← భాగం 10: అనుకూల మోడళ్లు](part10-custom-models.md) | [భాగం 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->