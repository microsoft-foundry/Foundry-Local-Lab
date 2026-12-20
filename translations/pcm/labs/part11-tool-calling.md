![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 11: Tool Calling wit Local Models

> **Goal:** Make your local model fit call external functions (tools) so e fit get real-time data, do calculations, or interact wit APIs — all dey run privately for your device.

## Wetin Be Tool Calling?

Tool calling (wey dem dey also call **function calling**) dey allow language model request make dem run functions wey you define. Instead make e guess answer, the model dey recognise when tool go help and return structured request make your code run am. Your application go run the function, send the result back, and the model go use that information for im final response.

![Tool-calling flow](../../../images/tool-calling-flow.svg)

This pattern na important part of building agents wey fit:

- **Find live data** (weather, stock prices, database queries)
- **Do correct calculations** (maths, unit conversions)
- **Take action** (send emails, create tickets, update records)
- **Access private systems** (internal APIs, file systems)

---

## How Tool Calling Dey Work

Tool-calling flow get four stages:

| Stage | Wetin Dey Happen |
|-------|-------------|
| **1. Define tools** | You go describe available functions wit JSON Schema — name, description, and parameters |
| **2. Model decide** | The model go receive your message plus the tool definitions. If tool go help, e go return `tool_calls` response instead of text answer |
| **3. Run am locally** | Your code go parse the tool call, run the function, and collect the result |
| **4. Final answer** | You go send the tool result back to the model, wey go produce im final response |

> **Important point:** The model no dey run code. E only dey *request* make dem call tool. Na your application go decide whether to follow that request — this one make you get full control.

---

## Which Models Fit Use Tool Calling?

No be every model dey support tool calling. The catalogue get models like `qwen2.5-0.5b`, `qwen3-0.6b` and `phi-4-mini` wey show say dem support this ability. Availability, capabilities and download sizes fit change by variant, and fit change as dem update the catalogue.

Check the model wey you plan to use:

```bash
foundry model info qwen2.5-0.5b -o json
```

Look for `supportsToolCalling` and check the variant wey you select before you run example. This lab dey use `qwen2.5-0.5b`; even supported model fit make unexpected tool call or choose not to call any one.

---

## Wetín You Go Learn

By the time you finish this lab, you go fit:

- Explain tool-calling pattern and why e matter for AI agents
- Define tool schemas wit OpenAI function-calling format
- Handle the multi-turn tool-calling conversation flow
- Run tool calls locally and return results to the model
- Choose the correct model for tool-calling situations

---

## Wetin You Need First

| Requirement | Details |
|-------------|---------|
| **Foundry Local CLI** | Don install am and e dey for your `PATH` ([Part 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript, or C# SDK don install ([Part 2](part2-foundry-local-sdk.md)) |
| **Tool-calling model** | qwen2.5-0.5b (go download am automatically) |

---

## Exercises

### Exercise 1 — Understand Tool-Calling Flow

Before you write code, study this sequence diagram:

![Tool-calling sequence diagram](../../../images/tool-calling-sequence.svg)

**Important things to notice:**

1. You go define the tools from the beginning as JSON Schema objects
2. The model response go contain `tool_calls` instead of normal content
3. Each tool call get unique `id` wey you must refer to when you dey return results
4. The model go see all previous messages *plus* the tool results when e dey generate final answer
5. Several tool calls fit happen for one response

> **Discussion:** Why the model dey return tool calls instead make e run functions directly? Wetin security benefits this one get?

---

### Exercise 2 — Define Tool Schemas

Dem dey define tools wit the standard OpenAI function-calling format. Each tool need:

- **`type`**: Always `"function"`
- **`function.name`**: Function name wey clear (for example `get_weather`)
- **`function.description`**: Clear description — the model dey use am decide when e go call the tool
- **`function.parameters`**: JSON Schema object wey dey describe the arguments wey dem expect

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

> **Best practices for tool descriptions:**
> - Be specific: "Get the current weather for a given city" better pass "Get weather"
> - Describe parameters clearly: the model dey read these descriptions to fill the correct values
> - Mark required and optional parameters — this one dey help the model decide wetin e go ask for

---

### Exercise 3 — Run Tool-Calling Examples

Each language sample dey define two tools (`get_weather` and `get_population`), send question wey fit make dem use tool, run any tool wey dem request locally, and send the result back for final answer.

The sample tools dey return **simulated data**: dem don hard-code the weather and population values come from small lookup table. Dem no dey contact weather service or get live information. Model fit also decide not to use tool, return empty response, or give wrong final answer, so compare im answer wit the tool result wey dem show. Function request wey dem print as normal text no be structured tool call, and the samples no dey run am.

<details>
<summary><strong>🐍 Python</strong></summary>

**Wetin You Need First:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Run am:**
```bash
python foundry-local-tool-calling.py
```

> **Troubleshooting:** For Windows, if redirected output raise `UnicodeEncodeError`, run `$env:PYTHONIOENCODING = "utf-8"` for PowerShell before you start the sample.

**Wetin You Go Expect:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Code walkthrough** (`python/foundry-local-tool-calling.py`):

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

**Wetin You Need First:**
```bash
cd javascript
npm install
```

**Run am:**
```bash
node foundry-local-tool-calling.mjs
```

**Wetin You Go Expect:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Code walkthrough** (`javascript/foundry-local-tool-calling.mjs`):

The Foundry Local SDK dey load the model and start the local service. The sample dey pass `model.id` as `modelId` give helper, wey dey use OpenAI SDK send the messages and tool definitions:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

The rest of the sample dey check `assistantMessage.tool_calls`, run each local function wey dem request, and send the results back to the model. Output fit change by model and each run; check final answer against tool result.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Wetin You Need First:**
```bash
cd csharp
dotnet restore
```

**Run am:**
```bash
dotnet run toolcall
```

**Wetin You Go Expect:**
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

**Code walkthrough** (`csharp/ToolCalling.cs`):

C# dey use the `ChatTool.CreateFunctionTool` helper to define tools:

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

### Exercise 4 — Tool-Calling Conversation Flow

E important make you understand the message structure. Na the complete flow be this, wey dey show the `messages` array for each stage:

**Stage 1 — First request:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Stage 2 — Model respond wit tool_calls (no be content):**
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

**Stage 3 — You add the assistant message AND tool result:**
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

**Stage 4 — Model produce final answer wit the tool result.**

> **Important:** The `tool_call_id` wey dey inside the tool message must match the `id` from the tool call. Na so the model dey connect results wit requests.

---

### Exercise 5 — Several Tool Calls

Model fit request several tool calls for one response. Try change the user message to make several calls happen:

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

The model fit return two `tool_calls` — one for `get_weather` and one for `get_population`. The sample dey handle several calls by looping through dem, but model fit choose fewer calls or answer straight.

> **Try am:** Change the user message and run the sample again. Model call both tools?

---

### Exercise 6 — Add Your Own Tool

Add new tool to one of the samples. For example, add `get_time` tool:

1. Define the tool schema:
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

2. Add the execution logic:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Add the tool to the `tools` array and test wit: "What time is it in Tokyo?"

> **Challenge:** Add tool wey dey do calculation, like `convert_temperature` wey dey convert Celsius to Fahrenheit and Fahrenheit to Celsius. Test am wit: "Convert 100°F to Celsius."

---

### Exercise 7 — Compare local tool-calling clients

The Python and JavaScript samples dey use OpenAI SDK wit Foundry Local local REST endpoint. Foundry Local SDK get native session API too, wey no need HTTP client.

Compare the sample request and tool-result loop wit the JavaScript example for [Use tool calling wit Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). For both methods, na your application dey handle the function wey dem request and return im result to the model.

---

### Exercise 8 — Understand tool_choice

The `tool_choice` parameter dey request how the model suppose use tools:

| Value | Wetin E Dey Do |
|-------|-----------|
| `"auto"` | Model go decide whether to call tool (default) |
| `"none"` | Model no go call any tools, even if you provide dem |
| `"required"` | Request at least one tool call (best effort) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Request the tool wey dem name (best effort) |

Try each option for the Python sample:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Note:** Support fit change by model. The `"required"` and named-function options na best effort, so always check response for tool calls before you process dem.

---

## Common Problems

| Problem | Solution |
|---------|----------|
| Model no dey call tools | Check whether the model fit use tool calling, and try prompt wey need one of the tools wey you define. |
| `tool_call_id` mismatch | Always use the `id` from the tool call response, no be value wey you hard-code |
| Model return JSON wey no correct for `arguments` | Smaller models sometimes dey produce invalid JSON. Wrap `JSON.parse()` inside try/catch |
| Model call tool wey no dey exist | Add default handler for your `execute_tool` function |
| Tool-calling loop wey no dey end | Set maximum number of rounds (for example 5) to prevent loop wey no get end |

---

## Main Points

1. **Tool calling** dey let models request make dem run functions instead of guessing answers
2. The model **no dey ever run code**; na your application dey decide wetin to run
3. Dem dey define tools as **JSON Schema** objects wey follow OpenAI function-calling format
4. The conversation dey use **multi-turn pattern**: user, then assistant (tool_calls), then tool (results), then assistant (final answer)
5. Always check say the **model and variant wey you choose dey support tool calling**.
6. Use OpenAI-compatible local endpoint or the SDK native session API to send tool-calling requests

---

Continue go [Part 12: Build Web UI for Zava Creative Writer](part12-zava-ui.md) to add browser-based front end to the multi-agent pipeline wit real-time streaming.

---

[← Part 10: Custom Models](part10-custom-models.md) | [Part 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->