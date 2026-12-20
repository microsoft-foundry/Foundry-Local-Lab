![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# পর্ব ১১: স্থানীয় মডেলের মাধ্যমে টুল কলিং

> **লক্ষ্য:** আপনার স্থানীয় মডেলকে বাহ্যিক ফাংশন কল করতে সক্ষম করুন (টুল) যাতে এটি রিয়েল-টাইম ডেটা সংগ্রহ করতে, গণনা সম্পাদন করতে বা API-এর সঙ্গে যোগাযোগ করতে পারে—সবকিছুই আপনার ডিভাইসে ব্যক্তিগতভাবে চলবে।

## টুল কলিং কী?

টুল কলিং (যা আরও পরিচিত **ফাংশন কলিং**) নামে, একটি ভাষা মডেলকে আপনার সংজ্ঞায়িত ফাংশনগুলো সম্পাদনের অনুরোধ করতে দেয়। উত্তর অনুমান করার পরিবর্তে, কোনো টুল সহায়ক হতে পারে বুঝলে মডেলটি আপনার কোডের সম্পাদনের জন্য একটি কাঠামোবদ্ধ অনুরোধ ফেরত দেয়। আপনার অ্যাপ্লিকেশন ফাংশনটি চালায়, ফলাফলটি ফেরত পাঠায়, এবং মডেল সেই তথ্যকে তার চূড়ান্ত উত্তরে অন্তর্ভুক্ত করে।

![টুল কলিংয়ের প্রবাহ](../../../images/tool-calling-flow.svg)

এ ধরনের পদ্ধতি এমন এজেন্ট তৈরির জন্য অপরিহার্য, যারা পারে:

- **সরাসরি হালনাগাদ ডেটা খুঁজে দেখা** (আবহাওয়া, শেয়ারের দাম, ডেটাবেস অনুসন্ধান)
- **নির্ভুল গণনা করা** (গণিত, একক রূপান্তর)
- **পদক্ষেপ নেওয়া** (ইমেইল পাঠানো, টিকিট তৈরি, রেকর্ড হালনাগাদ)
- **ব্যক্তিগত সিস্টেমে প্রবেশ করা** (অভ্যন্তরীণ API, ফাইল সিস্টেম)

---

## টুল কলিং কীভাবে কাজ করে

টুল কলিংয়ের প্রবাহে চারটি ধাপ রয়েছে:

| ধাপ | কী ঘটে |
|-------|-------------|
| **১. টুল সংজ্ঞায়িত করুন** | JSON Schema ব্যবহার করে উপলভ্য ফাংশনগুলোর বিবরণ দিন—নাম, বিবরণ এবং প্যারামিটার |
| **২. মডেল সিদ্ধান্ত নেয়** | মডেল আপনার বার্তার সঙ্গে টুলের সংজ্ঞাগুলো পায়। কোনো টুল সহায়ক হলে, এটি একটি `tool_calls` পাঠ্য উত্তরের পরিবর্তে প্রতিক্রিয়া |
| **৩. স্থানীয়ভাবে সম্পাদন করুন** | আপনার কোড টুল কলটি পার্স করে, ফাংশনটি চালায় এবং ফলাফল সংগ্রহ করে |
| **৪. চূড়ান্ত উত্তর** | টুলের ফলাফল মডেলকে ফেরত পাঠান, তারপর মডেল তার চূড়ান্ত উত্তর তৈরি করে |

> **মূল বিষয়:** মডেল কখনো কোড চালায় না। এটি কেবল *অনুরোধ করে* যেন কোনো টুল কল করা হয়। সেই অনুরোধ মানা হবে কি না, তা আপনার অ্যাপ্লিকেশন ঠিক করে—এতে সম্পূর্ণ নিয়ন্ত্রণ আপনার হাতে থাকে।

---

## কোন মডেলগুলো টুল কলিং সমর্থন করে?

সব মডেল টুল কলিং সমর্থন করে না। ক্যাটালগে এমন মডেল রয়েছে, যেমন `qwen2.5-0.5b`, `qwen3-0.6b` এবং `phi-4-mini` যেগুলো এই সক্ষমতার কথা উল্লেখ করে। সংস্করণভেদে প্রাপ্যতা, সক্ষমতা ও ডাউনলোডের আকার আলাদা হতে পারে এবং ক্যাটালগ হালনাগাদ হলে পরিবর্তিত হতে পারে।

আপনি যে মডেলটি ব্যবহার করার পরিকল্পনা করছেন, তা যাচাই করুন:

```bash
foundry model info qwen2.5-0.5b -o json
```

খুঁজে দেখুন `supportsToolCalling` এবং উদাহরণ চালানোর আগে নির্বাচিত সংস্করণটি পরীক্ষা করুন। এই ল্যাবে ব্যবহার করা হয়েছে `qwen2.5-0.5b`; সমর্থিত মডেলও অপ্রত্যাশিত টুল কল তৈরি করতে পারে বা কোনো টুল কল না করার সিদ্ধান্ত নিতে পারে।

---

## শেখার উদ্দেশ্য

এই ল্যাব শেষে আপনি পারবেন:

- টুল কলিংয়ের পদ্ধতি ব্যাখ্যা করতে এবং AI এজেন্টের জন্য এর গুরুত্ব বুঝতে
- OpenAI-এর ফাংশন-কলিং ফরম্যাট ব্যবহার করে টুল স্কিমা সংজ্ঞায়িত করতে
- বহু-টার্নের টুল-কলিং কথোপকথনের প্রবাহ পরিচালনা করতে
- স্থানীয়ভাবে টুল কল সম্পাদন করে ফলাফল মডেলকে ফেরত দিতে
- টুল-কলিং পরিস্থিতির জন্য উপযুক্ত মডেল বেছে নিতে

---

## পূর্বশর্ত

| প্রয়োজনীয়তা | বিবরণ |
|-------------|---------|
| **Foundry Local CLI** | ইনস্টল করা আছে এবং আপনার `PATH` ([পর্ব ১](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript, অথবা C# SDK ইনস্টল করা আছে ([পর্ব ২](part2-foundry-local-sdk.md)) |
| **টুল কলিং-সমর্থিত একটি মডেল** | qwen2.5-0.5b (স্বয়ংক্রিয়ভাবে ডাউনলোড করা হবে) |

---

## অনুশীলন

### অনুশীলন ১ — টুল কলিংয়ের প্রবাহ বুঝুন

কোড লেখার আগে, এই সিকোয়েন্স ডায়াগ্রামটি দেখুন:

![টুল কলিংয়ের সিকোয়েন্স ডায়াগ্রাম](../../../images/tool-calling-sequence.svg)

**মূল পর্যবেক্ষণ:**

1. আপনি আগে থেকেই JSON Schema অবজেক্ট হিসেবে টুলগুলো সংজ্ঞায়িত করেন
2. মডেলের প্রতিক্রিয়ায় থাকে `tool_calls` সাধারণ কনটেন্টের পরিবর্তে
3. প্রতিটি টুল কলে একটি স্বতন্ত্র `id` থাকে, যা ফলাফল ফেরত দেওয়ার সময় আপনাকে উল্লেখ করতে হবে
4. মডেল আগের সব বার্তা দেখে *এবং* চূড়ান্ত উত্তর তৈরি করার সময় টুলের ফলাফলও দেখে
5. একটি প্রতিক্রিয়ায় একাধিক টুল কল হতে পারে

> **আলোচনা:** মডেল সরাসরি ফাংশন সম্পাদন না করে টুল কল ফেরত দেয় কেন? এতে কী কী নিরাপত্তাগত সুবিধা পাওয়া যায়?

---

### অনুশীলন ২ — টুল স্কিমা সংজ্ঞায়িত করা

OpenAI-এর স্ট্যান্ডার্ড ফাংশন-কলিং ফরম্যাট ব্যবহার করে টুল সংজ্ঞায়িত করা হয়। প্রতিটি টুলের প্রয়োজন:

- **`type`**: সর্বদা `"function"`
- **`function.name`**: বর্ণনামূলক ফাংশনের নাম (যেমন `get_weather`)
- **`function.description`**: স্পষ্ট বিবরণ—কখন টুলটি কল করতে হবে, মডেল তা এই বিবরণ থেকে ঠিক করে
- **`function.parameters`**: প্রত্যাশিত আর্গুমেন্ট বর্ণনাকারী একটি JSON Schema অবজেক্ট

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

> **টুলের বিবরণ লেখার সর্বোত্তম পদ্ধতি:**
> - নির্দিষ্টভাবে লিখুন: “একটি নির্দিষ্ট শহরের বর্তমান আবহাওয়া জানুন” কথাটি “আবহাওয়া জানুন”-এর চেয়ে ভালো
> - প্যারামিটারগুলো স্পষ্টভাবে বর্ণনা করুন: সঠিক মান পূরণ করতে মডেল এই বিবরণগুলো পড়ে
> - কোন প্যারামিটার আবশ্যক আর কোনটি ঐচ্ছিক, তা চিহ্নিত করুন—এতে মডেল কী জানতে চাইবে তা ঠিক করতে পারে

---

### অনুশীলন ৩ — টুল-কলিং উদাহরণ চালান

প্রতিটি ভাষার নমুনায় দুটি টুল সংজ্ঞায়িত করা হয়েছে (`get_weather` এবং `get_population`)একটি প্রশ্ন পাঠায়, যা টুল ব্যবহারের সূচনা করতে পারে; অনুরোধ করা টুল স্থানীয়ভাবে চালায় এবং চূড়ান্ত উত্তরের জন্য ফলাফলটি ফেরত পাঠায়।

নমুনার টুলগুলো ফেরত দেয় **সিমুলেটেড ডেটা**: আবহাওয়ার তথ্য কোডে নির্দিষ্ট করা এবং জনসংখ্যার মান একটি ছোট লুকআপ টেবিল থেকে নেওয়া হয়। এগুলো কোনো আবহাওয়া পরিষেবার সঙ্গে যোগাযোগ করে না বা সরাসরি হালনাগাদ তথ্য সংগ্রহ করে না। মডেল কোনো টুল ব্যবহার না করার সিদ্ধান্ত নিতে পারে, খালি প্রতিক্রিয়া দিতে পারে, অথবা ভুল চূড়ান্ত উত্তর দিতে পারে; তাই তার উত্তরকে প্রদর্শিত টুলের ফলাফলের সঙ্গে মিলিয়ে দেখুন। সাধারণ পাঠ্য হিসেবে ছাপানো কোনো ফাংশন অনুরোধ কাঠামোবদ্ধ টুল কল নয় এবং নমুনাগুলো সেটি সম্পাদন করে না।

<details>
<summary><strong>🐍 Python</strong></summary>

**পূর্বশর্ত:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**চালান:**
```bash
python foundry-local-tool-calling.py
```

> **সমস্যা সমাধান:** Windows-এ, পুনর্নির্দেশিত আউটপুটের কারণে যদি `UnicodeEncodeError`ত্রুটি দেখা দেয়, তাহলে নমুনা শুরু করার আগে PowerShell-এ `$env:PYTHONIOENCODING = "utf-8"` চালান।

**প্রত্যাশিত আউটপুট:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**কোডের ধাপে ধাপে ব্যাখ্যা** (`python/foundry-local-tool-calling.py`):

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

**পূর্বশর্ত:**
```bash
cd javascript
npm install
```

**চালান:**
```bash
node foundry-local-tool-calling.mjs
```

**প্রত্যাশিত আউটপুট:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**কোডের ধাপে ধাপে ব্যাখ্যা** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK মডেলটি লোড করে এবং স্থানীয় পরিষেবা চালু করে। নমুনাটি `model.id` হিসেবে `modelId` একটি হেল্পারে পাঠায়, যা OpenAI SDK ব্যবহার করে বার্তা ও টুলের সংজ্ঞাগুলো পাঠায়:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

নমুনার বাকি অংশে যাচাই করা হয় `assistantMessage.tool_calls`; এরপর প্রতিটি অনুরোধ করা স্থানীয় ফাংশন চালিয়ে ফলাফলগুলো মডেলে ফেরত পাঠানো হয়। মডেল ও রানভেদে আউটপুট আলাদা হয়; চূড়ান্ত উত্তরকে টুলের ফলাফলের সঙ্গে মিলিয়ে দেখুন।

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**পূর্বশর্ত:**
```bash
cd csharp
dotnet restore
```

**চালান:**
```bash
dotnet run toolcall
```

**প্রত্যাশিত আউটপুট:**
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

**কোডের ধাপে ধাপে ব্যাখ্যা** (`csharp/ToolCalling.cs`):

C# ব্যবহার করে `ChatTool.CreateFunctionTool` টুল সংজ্ঞায়িত করার হেল্পারটি:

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

### অনুশীলন ৪ — টুল-কলিং কথোপকথনের প্রবাহ

বার্তার কাঠামো বোঝা অত্যন্ত গুরুত্বপূর্ণ। প্রতিটি পর্যায়ে `messages` অ্যারে দেখানো সম্পূর্ণ প্রবাহটি এখানে দেওয়া হলো:

**ধাপ ১ — প্রাথমিক অনুরোধ:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**ধাপ ২ — মডেল প্রতিক্রিয়ায় দেয় tool_calls (কনটেন্ট নয়):**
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

**ধাপ ৩ — আপনি অ্যাসিস্ট্যান্ট বার্তা এবং টুলের ফলাফল যোগ করেন:**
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

**ধাপ ৪ — টুলের ফলাফল ব্যবহার করে মডেল চূড়ান্ত উত্তর তৈরি করে.**

> **গুরুত্বপূর্ণ:** টুল বার্তায় থাকা `tool_call_id` টুল কলের `id` এর সঙ্গে মিলতে হবে। এভাবেই মডেল ফলাফলকে অনুরোধের সঙ্গে যুক্ত করে।

---

### অনুশীলন ৫ — একাধিক টুল কল

একটি প্রতিক্রিয়ায় মডেল একাধিক টুল কলের অনুরোধ করতে পারে। একাধিক কলের সূচনা করতে ব্যবহারকারীর বার্তাটি পরিবর্তন করে দেখুন:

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

মডেল দুটি `tool_calls` ফেরত দিতে পারে—একটি `get_weather` এর জন্য এবং একটি `get_population`এর জন্য। নমুনাটি লুপের মাধ্যমে একাধিক কল পরিচালনা করে, তবে মডেল কমসংখ্যক কল বেছে নিতে পারে বা সরাসরি উত্তর দিতে পারে।

> **চেষ্টা করে দেখুন:** ব্যবহারকারীর বার্তাটি পরিবর্তন করে নমুনাটি আবার চালান। মডেল কি দুটি টুলই কল করে?

---

### অনুশীলন ৬ — নিজের টুল যোগ করুন

নমুনাগুলোর একটিতে নতুন টুল যোগ করুন। উদাহরণস্বরূপ, একটি `get_time` টুল যোগ করুন:

1. টুল স্কিমা সংজ্ঞায়িত করুন:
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

2. সম্পাদনের লজিক যোগ করুন:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. টুলটি `tools` অ্যারেতে যোগ করুন এবং এই প্রশ্ন দিয়ে পরীক্ষা করুন: “টোকিওতে এখন কয়টা বাজে?”

> **চ্যালেঞ্জ:** এমন একটি টুল যোগ করুন যা গণনা করতে পারে, যেমন `convert_temperature` যেটি সেলসিয়াস ও ফারেনহাইটের মধ্যে রূপান্তর করে। এটি দিয়ে পরীক্ষা করুন: “১০০°F-কে সেলসিয়াসে রূপান্তর করুন।”

---

### অনুশীলন ৭ — স্থানীয় টুল-কলিং ক্লায়েন্টগুলোর তুলনা করুন

Python ও JavaScript নমুনাগুলো Foundry Local-এর স্থানীয় REST endpoint-এর সঙ্গে OpenAI SDK ব্যবহার করে। Foundry Local SDK-তে একটি নেটিভ সেশন API-ও রয়েছে, যার জন্য HTTP ক্লায়েন্টের প্রয়োজন হয় না।

নমুনার অনুরোধ ও টুল-ফলাফলের লুপের সঙ্গে JavaScript উদাহরণটির তুলনা করুন [Foundry Local-এর সঙ্গে টুল কলিং ব্যবহার করুন](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)। উভয় পদ্ধতিতেই আপনার অ্যাপ্লিকেশন অনুরোধ করা ফাংশনটি পরিচালনা করে এবং তার ফলাফল মডেলকে ফেরত দেয়।

---

### অনুশীলন ৮ — বোঝা tool_choice

প্যারামিটারটি `tool_choice` মডেলকে কীভাবে টুল ব্যবহার করতে হবে, তা নির্দিষ্ট করে:

| মান | আচরণ |
|-------|-----------|
| `"auto"` | টুল কল করবে কি না, মডেল নিজেই সিদ্ধান্ত নেয় (ডিফল্ট) |
| `"none"` | টুল দেওয়া থাকলেও মডেল কোনো টুল কল করবে না |
| `"required"` | অন্তত একটি টুল কলের অনুরোধ করুন (সর্বোত্তম প্রচেষ্টা) |
| `{"type": "function", "function": {"name": "get_weather"}}` | নির্দিষ্ট নামের টুলটির অনুরোধ করুন (সর্বোত্তম প্রচেষ্টা) |

Python নমুনায় প্রতিটি বিকল্প চেষ্টা করে দেখুন:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **দ্রষ্টব্য:** সমর্থন মডেলভেদে আলাদা। `"required"` এবং নির্দিষ্ট-ফাংশন বিকল্পগুলো সর্বোত্তম প্রচেষ্টাভিত্তিক, তাই সেগুলো প্রক্রিয়াকরণের আগে প্রতিক্রিয়ায় টুল কল আছে কি না, তা সর্বদা যাচাই করুন।

---

## সাধারণ সমস্যা

| সমস্যা | সমাধান |
|---------|----------|
| মডেল কখনো টুল কল করে না | মডেলের টুল-কলিং সক্ষমতা যাচাই করুন এবং সংজ্ঞায়িত টুলগুলোর কোনো একটির প্রয়োজন হয় এমন প্রম্পট ব্যবহার করে দেখুন। |
| `tool_call_id` এর অমিল | সর্বদা `id` কঠিনভাবে নির্ধারিত মান নয়, টুল কলের প্রতিক্রিয়া থেকে পাওয়া মান ব্যবহার করুন |
| মডেল `arguments` | এ মাঝে মাঝে ভুল JSON তৈরি করে। `JSON.parse()` try/catch |
| মডেল এমন টুল কল করে, যা নেই | আপনার `execute_tool` ফাংশনে একটি ডিফল্ট হ্যান্ডলার যোগ করুন |
| অসীম টুল-কলিং লুপ | সর্বোচ্চ রাউন্ডের সংখ্যা নির্ধারণ করুন (যেমন, ৫) যাতে নিয়ন্ত্রণহীন লুপ ঠেকানো যায় |

---

## মূল শিক্ষণীয় বিষয়

1. **টুল কলিং** মডেলকে উত্তর অনুমান করার পরিবর্তে ফাংশন সম্পাদনের অনুরোধ করতে দেয়
2. মডেল **কখনো কোড সম্পাদন করে না**; কী চালানো হবে, তা আপনার অ্যাপ্লিকেশন ঠিক করে
3. টুল সংজ্ঞায়িত করা হয় **JSON Schema** অবজেক্ট হিসেবে, যা OpenAI-এর ফাংশন-কলিং ফরম্যাট অনুসরণ করে
4. কথোপকথনে ব্যবহৃত হয় একটি **বহু-টার্নের প্যাটার্ন**: ব্যবহারকারী, তারপর অ্যাসিস্ট্যান্ট (tool_calls), তারপর টুল (ফলাফল), তারপর অ্যাসিস্ট্যান্টের (চূড়ান্ত উত্তর)
5. আপনার নির্বাচিত **মডেল ও সংস্করণ টুল কলিং সমর্থন করে কি না, তা সর্বদা যাচাই করুন**.
6. টুল-কলিং অনুরোধ পাঠাতে OpenAI-সামঞ্জস্যপূর্ণ স্থানীয় endpoint অথবা SDK-এর নেটিভ সেশন API ব্যবহার করুন

---

এগিয়ে যান [পর্ব ১২: Zava Creative Writer-এর জন্য ওয়েব UI তৈরি](part12-zava-ui.md) বহু-এজেন্ট পাইপলাইনে রিয়েল-টাইম স্ট্রিমিংসহ ব্রাউজারভিত্তিক ফ্রন্ট এন্ড যোগ করতে।

---

[← পর্ব ১০: কাস্টম মডেল](part10-custom-models.md) | [পর্ব ১২: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->