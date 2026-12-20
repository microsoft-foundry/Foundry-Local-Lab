![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ផ្នែកទី 11៖ ការហៅឧបករណ៍ដោយប្រើម៉ូដែលក្នុងតំបន់

> **គោលដៅ:** អនុញ្ញាតឱ្យម៉ូដែលក្នុងតំបន់របស់អ្នកហៅមុខងារខាងក្រៅ (ឧបករណ៍) ដើម្បីឱ្យវាអាចទាញយកទិន្នន័យពេលវេលាជាក់ស្តែង ធ្វើការគណនា ឬធ្វើអន្តរកម្មជាមួយ API — ទាំងអស់ដំណើរការដោយឯកជននៅលើឧបករណ៍របស់អ្នក។

## តើការហៅឧបករណ៍ជាអ្វី?

ការហៅឧបករណ៍ (ដែលគេហៅផងដែរថា **ការហៅមុខងារ**) អនុញ្ញាតឱ្យម៉ូដែលភាសាស្នើសុំឱ្យដំណើរការមុខងារដែលអ្នកកំណត់។ ជំនួសឱ្យការទាយចម្លើយ ម៉ូដែលសម្គាល់ពេលដែលឧបករណ៍អាចជួយបាន ហើយត្រឡប់សំណើដែលមានរចនាសម្ព័ន្ធសម្រាប់កូដរបស់អ្នកដំណើរការ។ កម្មវិធីរបស់អ្នកដំណើរការមុខងារ ផ្ញើលទ្ធផលត្រឡប់ទៅវិញ ហើយម៉ូដែលបញ្ចូលព័ត៌មាននោះទៅក្នុងចម្លើយចុងក្រោយ។

![លំហូរការហៅឧបករណ៍](../../../images/tool-calling-flow.svg)

លំនាំនេះចាំបាច់សម្រាប់បង្កើតភ្នាក់ងារដែលអាច៖

- **ស្វែងរកទិន្នន័យបន្តផ្ទាល់** (អាកាសធាតុ តម្លៃភាគហ៊ុន សំណួរទៅកាន់មូលដ្ឋានទិន្នន័យ)
- **ធ្វើការគណនាយ៉ាងត្រឹមត្រូវ** (គណិតវិទ្យា ការបម្លែងឯកតា)
- **អនុវត្តសកម្មភាព** (ផ្ញើអ៊ីមែល បង្កើតសំបុត្រការងារ ធ្វើបច្ចុប្បន្នភាពកំណត់ត្រា)
- **ចូលប្រើប្រព័ន្ធឯកជន** (API ខាងក្នុង ប្រព័ន្ធឯកសារ)

---

## របៀបដំណើរការរបស់ការហៅឧបករណ៍

លំហូរការហៅឧបករណ៍មានបួនដំណាក់កាល៖

| ដំណាក់កាល | តើមានអ្វីកើតឡើង |
|-------|-------------|
| **1. កំណត់ឧបករណ៍** | អ្នកពិពណ៌នាអំពីមុខងារដែលមានដោយប្រើ JSON Schema — ឈ្មោះ ការពិពណ៌នា និងប៉ារ៉ាម៉ែត្រ |
| **2. ម៉ូដែលធ្វើការសម្រេចចិត្ត** | ម៉ូដែលទទួលសាររបស់អ្នក រួមជាមួយនឹងនិយមន័យឧបករណ៍។ ប្រសិនបើឧបករណ៍អាចជួយបាន វាត្រឡប់ `tool_calls` ការឆ្លើយតប ជំនួសឱ្យចម្លើយជាអត្ថបទ |
| **3. ដំណើរការក្នុងតំបន់** | កូដរបស់អ្នកញែកការហៅឧបករណ៍ ដំណើរការមុខងារ ហើយប្រមូលលទ្ធផល |
| **4. ចម្លើយចុងក្រោយ** | អ្នកផ្ញើលទ្ធផលឧបករណ៍ត្រឡប់ទៅម៉ូដែល ដែលបង្កើតចម្លើយចុងក្រោយរបស់វា |

> **ចំណុចសំខាន់:** ម៉ូដែលមិនដែលដំណើរការកូដទេ។ វាគ្រាន់តែ *ស្នើសុំ* ឱ្យហៅឧបករណ៍មួយប៉ុណ្ណោះ។ កម្មវិធីរបស់អ្នកសម្រេចថាតើត្រូវទទួលយកសំណើនោះឬអត់ — វាធ្វើឱ្យអ្នកមានការគ្រប់គ្រងពេញលេញ។

---

## តើម៉ូដែលណាខ្លះគាំទ្រការហៅឧបករណ៍?

មិនមែនគ្រប់ម៉ូដែលទាំងអស់សុទ្ធតែគាំទ្រការហៅឧបករណ៍ទេ។ កាតាឡុកមានម៉ូដែលដូចជា `qwen2.5-0.5b`, `qwen3-0.6b` និង `phi-4-mini` ដែលបញ្ជាក់ថាមានសមត្ថភាពនេះ។ ភាពអាចប្រើបាន សមត្ថភាព និងទំហំទាញយក អាចខុសគ្នាតាមវ៉ារ្យ៉ង់ ហើយអាចផ្លាស់ប្តូរនៅពេលធ្វើបច្ចុប្បន្នភាពកាតាឡុក។

ពិនិត្យម៉ូដែលដែលអ្នកគ្រោងនឹងប្រើ៖

```bash
foundry model info qwen2.5-0.5b -o json
```

រកមើល `supportsToolCalling` ហើយពិនិត្យមើលវ៉ារ្យ៉ង់ដែលបានជ្រើស មុនពេលដំណើរការឧទាហរណ៍។ មេរៀននេះប្រើ `qwen2.5-0.5b`; ម៉ូដែលដែលគាំទ្រក៏អាចបង្កើតការហៅឧបករណ៍ដែលមិនរំពឹងទុក ឬជ្រើសរើសមិនហៅឧបករណ៍ក៏បាន។

---

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមេរៀននេះ អ្នកនឹងអាច៖

- ពន្យល់អំពីលំនាំការហៅឧបករណ៍ និងមូលហេតុដែលវាសំខាន់ចំពោះភ្នាក់ងារ AI
- កំណត់ schema របស់ឧបករណ៍ដោយប្រើទម្រង់ការហៅមុខងាររបស់ OpenAI
- ដោះស្រាយលំហូរការសន្ទនាហៅឧបករណ៍ដែលមានច្រើនវេន
- ដំណើរការការហៅឧបករណ៍ក្នុងតំបន់ ហើយបញ្ជូនលទ្ធផលត្រឡប់ទៅម៉ូដែល
- ជ្រើសរើសម៉ូដែលដែលសមស្របសម្រាប់សេណារីយ៉ូការហៅឧបករណ៍

---

## តម្រូវការជាមុន

| តម្រូវការ | ព័ត៌មានលម្អិត |
|-------------|---------|
| **Foundry Local CLI** | បានដំឡើង និងនៅលើ `PATH` ([ផ្នែកទី 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript ឬ C# បានដំឡើង SDK ([ផ្នែកទី 2](part2-foundry-local-sdk.md)) |
| **ម៉ូដែលដែលគាំទ្រការហៅឧបករណ៍** | qwen2.5-0.5b (នឹងត្រូវបានទាញយកដោយស្វ័យប្រវត្តិ) |

---

## លំហាត់

### លំហាត់ទី 1 — ស្វែងយល់អំពីលំហូរការហៅឧបករណ៍

មុនពេលសរសេរកូដ សូមសិក្សាដ្យាក្រាមលំដាប់នេះ៖

![ដ្យាក្រាមលំដាប់ការហៅឧបករណ៍](../../../images/tool-calling-sequence.svg)

**ចំណុចសង្កេតសំខាន់ៗ:**

1. អ្នកកំណត់ឧបករណ៍ជាមុន ជាវត្ថុ JSON Schema
2. ការឆ្លើយតបរបស់ម៉ូដែលមាន `tool_calls` ជំនួសឱ្យខ្លឹមសារធម្មតា
3. ការហៅឧបករណ៍នីមួយៗមាន `id` តែមួយគត់ ដែលអ្នកត្រូវយោងនៅពេលបញ្ជូនលទ្ធផលត្រឡប់
4. ម៉ូដែលមើលឃើញសារមុនៗទាំងអស់ *រួមទាំង* លទ្ធផលឧបករណ៍ នៅពេលបង្កើតចម្លើយចុងក្រោយ
5. ការហៅឧបករណ៍ច្រើនអាចកើតឡើងក្នុងការឆ្លើយតបតែមួយ

> **ការពិភាក្សា:** ហេតុអ្វីបានជាម៉ូដែលត្រឡប់ការហៅឧបករណ៍ ជំនួសឱ្យការដំណើរការមុខងារដោយផ្ទាល់? តើវាផ្តល់អត្ថប្រយោជន៍ផ្នែកសុវត្ថិភាពអ្វីខ្លះ?

---

### លំហាត់ទី 2 — កំណត់ Tool Schema

ឧបករណ៍ត្រូវបានកំណត់ដោយប្រើទម្រង់ស្តង់ដារការហៅមុខងាររបស់ OpenAI។ ឧបករណ៍នីមួយៗត្រូវការ៖

- **`type`**: ជានិច្ច `"function"`
- **`function.name`**: ឈ្មោះមុខងារដែលពិពណ៌នាច្បាស់លាស់ (ឧទាហរណ៍ `get_weather`)
- **`function.description`**: ការពិពណ៌នាច្បាស់លាស់ — ម៉ូដែលប្រើវាដើម្បីសម្រេចថាពេលណាត្រូវហៅឧបករណ៍
- **`function.parameters`**: វត្ថុ JSON Schema ដែលពិពណ៌នាអំពីអាគុយម៉ង់ដែលរំពឹងទុក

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

> **ការអនុវត្តល្អបំផុតសម្រាប់ការពិពណ៌នាឧបករណ៍:**
> - បញ្ជាក់ឱ្យច្បាស់៖ “ទទួលបានអាកាសធាតុបច្ចុប្បន្នសម្រាប់ទីក្រុងមួយ” ល្អជាង “ទទួលបានអាកាសធាតុ”
> - ពិពណ៌នាប៉ារ៉ាម៉ែត្រឱ្យច្បាស់៖ ម៉ូដែលអានការពិពណ៌នាទាំងនេះ ដើម្បីបំពេញតម្លៃឱ្យបានត្រឹមត្រូវ
> - កំណត់ថាប៉ារ៉ាម៉ែត្រណាខ្លះត្រូវការ និងណាខ្លះជាជម្រើស — វាជួយម៉ូដែលសម្រេចថាត្រូវសួរអ្វី

---

### លំហាត់ទី 3 — ដំណើរការឧទាហរណ៍ការហៅឧបករណ៍

ឧទាហរណ៍កូដនីមួយៗកំណត់ឧបករណ៍ពីរ (`get_weather` និង `get_population`)ផ្ញើសំណួរដែលអាចបង្កឱ្យប្រើឧបករណ៍ ដំណើរការឧបករណ៍ដែលបានស្នើសុំណាមួយក្នុងតំបន់ ហើយផ្ញើលទ្ធផលត្រឡប់ទៅវិញ ដើម្បីទទួលបានចម្លើយចុងក្រោយ។

ឧបករណ៍គំរូផ្តល់ **ទិន្នន័យសាកល្បង**: អាកាសធាតុត្រូវបានកំណត់ជាមុនក្នុងកូដ ហើយតម្លៃចំនួនប្រជាជនបានមកពីតារាងស្វែងរកតូចមួយ។ វាមិនទាក់ទងសេវាអាកាសធាតុ ឬទាញយកព័ត៌មានបន្តផ្ទាល់ទេ។ ម៉ូដែលក៏អាចបដិសេធមិនប្រើឧបករណ៍ ត្រឡប់ការឆ្លើយតបទទេ ឬផ្តល់ចម្លើយចុងក្រោយមិនត្រឹមត្រូវ ដូច្នេះសូមប្រៀបធៀបចម្លើយរបស់វាជាមួយលទ្ធផលឧបករណ៍ដែលបង្ហាញ។ សំណើមុខងារដែលបោះពុម្ពជាអត្ថបទធម្មតា មិនមែនជាការហៅឧបករណ៍ដែលមានរចនាសម្ព័ន្ធទេ ហើយឧទាហរណ៍កូដក៏មិនដំណើរការវាដែរ។

<details>
<summary><strong>🐍 Python</strong></summary>

**តម្រូវការជាមុន:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**ដំណើរការ:**
```bash
python foundry-local-tool-calling.py
```

> **ការដោះស្រាយបញ្ហា:** នៅលើ Windows ប្រសិនបើការបញ្ជូនលទ្ធផលបញ្ចេញទៅទីតាំងផ្សេងបង្កកំហុស `UnicodeEncodeError`, សូមដំណើរការ `$env:PYTHONIOENCODING = "utf-8"` នៅក្នុង PowerShell មុនពេលចាប់ផ្តើមឧទាហរណ៍។

**លទ្ធផលដែលរំពឹងទុក:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ការណែនាំអំពីកូដ** (`python/foundry-local-tool-calling.py`):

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

**តម្រូវការជាមុន:**
```bash
cd javascript
npm install
```

**ដំណើរការ:**
```bash
node foundry-local-tool-calling.mjs
```

**លទ្ធផលដែលរំពឹងទុក:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ការណែនាំអំពីកូដ** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK ផ្ទុកម៉ូដែល ហើយចាប់ផ្តើមសេវាកម្មក្នុងតំបន់។ ឧទាហរណ៍បញ្ជូន `model.id` ជា `modelId` ទៅកាន់ helper ដែលប្រើ OpenAI SDK ដើម្បីផ្ញើសារ និងនិយមន័យឧបករណ៍៖

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

ផ្នែកដែលនៅសល់នៃឧទាហរណ៍ពិនិត្យ `assistantMessage.tool_calls`បន្ទាប់មកដំណើរការមុខងារក្នុងតំបន់ដែលបានស្នើនីមួយៗ ហើយផ្ញើលទ្ធផលត្រឡប់ទៅម៉ូដែល។ លទ្ធផលប្រែប្រួលទៅតាមម៉ូដែល និងការដំណើរការ។ សូមផ្ទៀងផ្ទាត់ចម្លើយចុងក្រោយជាមួយលទ្ធផលឧបករណ៍។

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**តម្រូវការជាមុន:**
```bash
cd csharp
dotnet restore
```

**ដំណើរការ:**
```bash
dotnet run toolcall
```

**លទ្ធផលដែលរំពឹងទុក:**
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

**ការណែនាំអំពីកូដ** (`csharp/ToolCalling.cs`):

C# ប្រើ `ChatTool.CreateFunctionTool` helper ដើម្បីកំណត់ឧបករណ៍៖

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

### លំហាត់ទី 4 — លំហូរការសន្ទនាហៅឧបករណ៍

ការយល់ដឹងអំពីរចនាសម្ព័ន្ធសារគឺសំខាន់ណាស់។ នេះជាលំហូរពេញលេញ ដែលបង្ហាញអំពី `messages` អារេនៅដំណាក់កាលនីមួយៗ៖

**ដំណាក់កាលទី 1 — សំណើដំបូង:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**ដំណាក់កាលទី 2 — ម៉ូដែលឆ្លើយតបដោយមាន tool_calls (មិនមែនខ្លឹមសារទេ):**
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

**ដំណាក់កាលទី 3 — អ្នកបន្ថែមសារ assistant និងលទ្ធផលឧបករណ៍:**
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

**ដំណាក់កាលទី 4 — ម៉ូដែលបង្កើតចម្លើយចុងក្រោយដោយប្រើលទ្ធផលឧបករណ៍.**

> **សំខាន់:** តម្លៃ `tool_call_id` នៅក្នុងសារឧបករណ៍ ត្រូវតែផ្គូផ្គងនឹង `id` ពីការហៅឧបករណ៍។ វាជាវិធីដែលម៉ូដែលភ្ជាប់លទ្ធផលទៅនឹងសំណើ។

---

### លំហាត់ទី 5 — ការហៅឧបករណ៍ច្រើន

ម៉ូដែលអាចស្នើសុំការហៅឧបករណ៍ច្រើនក្នុងការឆ្លើយតបតែមួយ។ សាកល្បងកែសាររបស់អ្នកប្រើ ដើម្បីបង្កឱ្យមានការហៅច្រើន៖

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

ម៉ូដែលអាចត្រឡប់ `tool_calls` ពីរ — មួយសម្រាប់ `get_weather` និងមួយសម្រាប់ `get_population`។ ឧទាហរណ៍ដោះស្រាយការហៅច្រើនដោយធ្វើរង្វិលជុំលើវា ប៉ុន្តែម៉ូដែលអាចជ្រើសរើសហៅតិចជាងនេះ ឬឆ្លើយតបដោយផ្ទាល់។

> **សាកល្បង:** កែសាររបស់អ្នកប្រើ ហើយដំណើរការឧទាហរណ៍ម្តងទៀត។ តើម៉ូដែលហៅឧបករណ៍ទាំងពីរឬទេ?

---

### លំហាត់ទី 6 — បន្ថែមឧបករណ៍ផ្ទាល់ខ្លួន

ពង្រីកឧទាហរណ៍មួយដោយបន្ថែមឧបករណ៍ថ្មី។ ឧទាហរណ៍ បន្ថែមឧបករណ៍ `get_time` ៖

1. កំណត់ schema របស់ឧបករណ៍៖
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

2. បន្ថែមតក្កវិជ្ជាសម្រាប់ដំណើរការ៖
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. បន្ថែមឧបករណ៍ទៅក្នុងអារេ `tools` ហើយសាកល្បងដោយប្រើ៖ “ម៉ោងនៅទីក្រុងតូក្យូប៉ុន្មាន?”

> **ការប្រកួតប្រជែង:** បន្ថែមឧបករណ៍ដែលធ្វើការគណនា ដូចជា `convert_temperature` ដែលបម្លែងរវាងអង្សាសេ និងហ្វារិនហៃ។ សាកល្បងវាដោយប្រើ៖ “បម្លែង 100°F ទៅជាអង្សាសេ។”

---

### លំហាត់ទី 7 — ប្រៀបធៀបកម្មវិធីហៅឧបករណ៍ក្នុងតំបន់

ឧទាហរណ៍ Python និង JavaScript ប្រើ OpenAI SDK ជាមួយ REST endpoint ក្នុងតំបន់របស់ Foundry Local។ Foundry Local SDK ក៏ផ្តល់ API សម័យប្រើប្រាស់ដើម ដែលមិនត្រូវការកម្មវិធីអតិថិជន HTTP ដែរ។

ប្រៀបធៀបសំណើ និងរង្វិលជុំលទ្ធផលឧបករណ៍របស់ឧទាហរណ៍ ជាមួយឧទាហរណ៍ JavaScript នៅក្នុង [ប្រើការហៅឧបករណ៍ជាមួយ Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)។ ក្នុងវិធីទាំងពីរ កម្មវិធីរបស់អ្នកដោះស្រាយមុខងារដែលបានស្នើ ហើយបញ្ជូនលទ្ធផលត្រឡប់ទៅម៉ូដែល។

---

### លំហាត់ទី 8 — ការយល់ដឹងអំពី tool_choice

ប៉ារ៉ាម៉ែត្រ `tool_choice` ស្នើសុំថាម៉ូដែលគួរប្រើឧបករណ៍យ៉ាងដូចម្តេច៖

| តម្លៃ | ឥរិយាបថ |
|-------|-----------|
| `"auto"` | ម៉ូដែលសម្រេចថាតើត្រូវហៅឧបករណ៍ឬអត់ (លំនាំដើម) |
| `"none"` | ម៉ូដែលនឹងមិនហៅឧបករណ៍ណាមួយទេ ទោះបីជាបានផ្តល់ឱ្យក៏ដោយ |
| `"required"` | ស្នើសុំការហៅឧបករណ៍យ៉ាងតិចមួយ (ព្យាយាមឱ្យអស់ពីសមត្ថភាព) |
| `{"type": "function", "function": {"name": "get_weather"}}` | ស្នើសុំឧបករណ៍ដែលបានដាក់ឈ្មោះ (ព្យាយាមឱ្យអស់ពីសមត្ថភាព) |

សាកល្បងជម្រើសនីមួយៗក្នុងឧទាហរណ៍ Python៖

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **ចំណាំ:** ការគាំទ្រប្រែប្រួលទៅតាមម៉ូដែល។ ជម្រើស `"required"` និងមុខងារដែលមានឈ្មោះ គ្រាន់តែជាការព្យាយាមឱ្យអស់ពីសមត្ថភាពប៉ុណ្ណោះ ដូច្នេះត្រូវពិនិត្យការឆ្លើយតបរកការហៅឧបករណ៍ជានិច្ច មុនពេលដំណើរការវា។

---

## បញ្ហាដែលជួបញឹកញាប់

| បញ្ហា | ដំណោះស្រាយ |
|---------|----------|
| ម៉ូដែលមិនដែលហៅឧបករណ៍ទេ | ពិនិត្យសមត្ថភាពហៅឧបករណ៍របស់ម៉ូដែល ហើយសាកល្បងប្រើប្រអប់បញ្ចូលដែលត្រូវការឧបករណ៍មួយក្នុងចំណោមឧបករណ៍ដែលបានកំណត់។ |
| `tool_call_id` មិនត្រូវគ្នា | ប្រើ `id` ពីការឆ្លើយតបនៃការហៅឧបករណ៍ជានិច្ច កុំប្រើតម្លៃដែលបានកំណត់ជាមុនក្នុងកូដ |
| ម៉ូដែលត្រឡប់ JSON ដែលមានទម្រង់ខូចក្នុង `arguments` | ម៉ូដែលតូចៗម្តងម្កាលបង្កើត JSON មិនត្រឹមត្រូវ។ ដាក់ `JSON.parse()` ក្នុង try/catch |
| ម៉ូដែលហៅឧបករណ៍ដែលមិនមាន | បន្ថែមកម្មវិធីដោះស្រាយលំនាំដើមនៅក្នុង `execute_tool` មុខងារ |
| រង្វិលជុំហៅឧបករណ៍គ្មានទីបញ្ចប់ | កំណត់ចំនួនជុំអតិបរមា (ឧទាហរណ៍ 5) ដើម្បីទប់ស្កាត់រង្វិលជុំដែលបន្តគ្មានទីបញ្ចប់ |

---

## ចំណុចសំខាន់ៗដែលត្រូវចងចាំ

1. **ការហៅឧបករណ៍** អនុញ្ញាតឱ្យម៉ូដែលស្នើសុំការដំណើរការមុខងារ ជំនួសឱ្យការទាយចម្លើយ
2. ម៉ូដែល **មិនដែលដំណើរការកូដទេ**; កម្មវិធីរបស់អ្នកសម្រេចថាត្រូវដំណើរការអ្វី
3. ឧបករណ៍ត្រូវបានកំណត់ជាវត្ថុ **JSON Schema** តាមទម្រង់ការហៅមុខងាររបស់ OpenAI
4. ការសន្ទនាប្រើលំនាំ **ច្រើនវេន**: អ្នកប្រើ បន្ទាប់មក assistant (tool_calls)បន្ទាប់មកឧបករណ៍ (លទ្ធផល)បន្ទាប់មក assistant (ចម្លើយចុងក្រោយ)
5. ត្រូវពិនិត្យជានិច្ចថា **ម៉ូដែល និងវ៉ារ្យ៉ង់ដែលអ្នកជ្រើសរើសគាំទ្រការហៅឧបករណ៍ឬអត់**.
6. ប្រើ endpoint ក្នុងតំបន់ដែលឆបគ្នាជាមួយ OpenAI ឬ API សម័យប្រើប្រាស់ដើមរបស់ SDK ដើម្បីផ្ញើសំណើហៅឧបករណ៍

---

បន្តទៅ [ផ្នែកទី 12៖ បង្កើត Web UI សម្រាប់ Zava Creative Writer](part12-zava-ui.md) ដើម្បីបន្ថែមផ្នែកខាងមុខដែលដំណើរការក្នុងកម្មវិធីរុករកទៅកាន់បំពង់ដំណើរការភ្នាក់ងារច្រើន ជាមួយនឹងការផ្សាយទិន្នន័យតាមពេលវេលាជាក់ស្តែង។

---

[← ផ្នែកទី 10៖ ម៉ូដែលផ្ទាល់ខ្លួន](part10-custom-models.md) | [ផ្នែកទី 12៖ UI របស់ Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->