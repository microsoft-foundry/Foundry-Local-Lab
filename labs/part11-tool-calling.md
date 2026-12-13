![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 11: Tool Calling with Local Models

> **Goal:** Enable your local model to call external functions (tools) so it can retrieve real-time data, perform calculations, or interact with APIs — all running privately on your device.

## What Is Tool Calling?

Tool calling (also known as **function calling**) lets a language model request the execution of functions you define. Instead of guessing an answer, the model recognises when a tool would help and returns a structured request for your code to execute. Your application runs the function, sends the result back, and the model incorporates that information into its final response.

![Tool-calling flow](../images/tool-calling-flow.svg)

This pattern is essential for building agents that can:

- **Look up live data** (weather, stock prices, database queries)
- **Perform precise calculations** (maths, unit conversions)
- **Take actions** (send emails, create tickets, update records)
- **Access private systems** (internal APIs, file systems)

---

## How Tool Calling Works

The tool-calling flow has four stages:

| Stage | What Happens |
|-------|-------------|
| **1. Define tools** | You describe available functions using JSON Schema — name, description, and parameters |
| **2. Model decides** | The model receives your message plus the tool definitions. If a tool would help, it returns a `tool_calls` response instead of a text answer |
| **3. Execute locally** | Your code parses the tool call, runs the function, and collects the result |
| **4. Final answer** | You send the tool result back to the model, which produces its final response |

> **Key point:** The model never executes code. It only *requests* that a tool be called. Your application decides whether to honour that request — this keeps you in full control.

---

## Which Models Support Tool Calling?

Not every model supports tool calling. The catalogue includes models such as `qwen2.5-0.5b`, `qwen3-0.6b` and `phi-4-mini` that advertise this capability. Availability, capabilities and download sizes can vary by variant and change as the catalogue is updated.

Check the model you plan to use:

```bash
foundry model info qwen2.5-0.5b -o json
```

Look for `supportsToolCalling` and inspect the selected variant before running an example. This lab uses `qwen2.5-0.5b`; a supported model can still produce an unexpected tool call or choose not to call one.

---

## Learning Objectives

By the end of this lab you will be able to:

- Explain the tool-calling pattern and why it matters for AI agents
- Define tool schemas using the OpenAI function-calling format
- Handle the multi-turn tool-calling conversation flow
- Execute tool calls locally and return results to the model
- Choose the right model for tool-calling scenarios

---

## Prerequisites

| Requirement | Details |
|-------------|---------|
| **Foundry Local CLI** | Installed and on your `PATH` ([Part 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript, or C# SDK installed ([Part 2](part2-foundry-local-sdk.md)) |
| **A tool-calling model** | qwen2.5-0.5b (will be downloaded automatically) |

---

## Exercises

### Exercise 1 — Understand the Tool-Calling Flow

Before writing code, study this sequence diagram:

![Tool-calling sequence diagram](../images/tool-calling-sequence.svg)

**Key observations:**

1. You define the tools upfront as JSON Schema objects
2. The model's response contains `tool_calls` instead of regular content
3. Each tool call has a unique `id` you must reference when returning results
4. The model sees all previous messages *plus* the tool results when generating the final answer
5. Multiple tool calls can happen in a single response

> **Discussion:** Why does the model return tool calls rather than executing functions directly? What security advantages does this provide?

---

### Exercise 2 — Defining Tool Schemas

Tools are defined using the standard OpenAI function-calling format. Each tool needs:

- **`type`**: Always `"function"`
- **`function.name`**: A descriptive function name (e.g. `get_weather`)
- **`function.description`**: A clear description — the model uses this to decide when to call the tool
- **`function.parameters`**: A JSON Schema object describing the expected arguments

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
> - Be specific: "Get the current weather for a given city" is better than "Get weather"
> - Describe parameters clearly: the model reads these descriptions to fill in the right values
> - Mark required vs optional parameters — this helps the model decide what to ask for

---

### Exercise 3 — Run the Tool-Calling Examples

Each language sample defines two tools (`get_weather` and `get_population`), sends a question that may trigger tool use, executes any requested tool locally, and sends the result back for a final answer.

The sample tools return **simulated data**: the weather is hard-coded and population values come from a small lookup table. They don't contact a weather service or retrieve live information. A model may also decline to use a tool, return an empty response, or give an inaccurate final answer, so compare its answer with the displayed tool result. A function request printed as ordinary text is not a structured tool call and is not executed by the samples.

<details>
<summary><strong>🐍 Python</strong></summary>

**Prerequisites:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Run:**
```bash
python foundry-local-tool-calling.py
```

> **Troubleshooting:** On Windows, if redirected output raises `UnicodeEncodeError`, run `$env:PYTHONIOENCODING = "utf-8"` in PowerShell before starting the sample.

**Expected output:**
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

**Prerequisites:**
```bash
cd javascript
npm install
```

**Run:**
```bash
node foundry-local-tool-calling.mjs
```

**Expected output:**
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

The Foundry Local SDK loads the model and starts the local service. The sample passes `model.id` as `modelId` to a helper, which uses the OpenAI SDK to send the messages and tool definitions:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

The rest of the sample checks `assistantMessage.tool_calls`, runs each requested local function, and sends the results back to the model. Output varies by model and run; verify the final answer against the tool result.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Prerequisites:**
```bash
cd csharp
dotnet restore
```

**Run:**
```bash
dotnet run toolcall
```

**Expected output:**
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

C# uses the `ChatTool.CreateFunctionTool` helper to define tools:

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

### Exercise 4 — The Tool-Calling Conversation Flow

Understanding the message structure is critical. Here is the complete flow, showing the `messages` array at each stage:

**Stage 1 — Initial request:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Stage 2 — Model responds with tool_calls (not content):**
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

**Stage 3 — You add the assistant message AND the tool result:**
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

**Stage 4 — Model produces the final answer using the tool result.**

> **Important:** The `tool_call_id` in the tool message must match the `id` from the tool call. This is how the model associates results with requests.

---

### Exercise 5 — Multiple Tool Calls

A model can request several tool calls in a single response. Try changing the user message to trigger multiple calls:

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

The model may return two `tool_calls` — one for `get_weather` and one for `get_population`. The sample handles multiple calls by looping through them, but the model might choose fewer calls or answer directly.

> **Try it:** Modify the user message and run the sample again. Does the model call both tools?

---

### Exercise 6 — Add Your Own Tool

Extend one of the samples with a new tool. For example, add a `get_time` tool:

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

3. Add the tool to the `tools` array and test with: "What time is it in Tokyo?"

> **Challenge:** Add a tool that performs a calculation, such as `convert_temperature` that converts between Celsius and Fahrenheit. Test it with: "Convert 100°F to Celsius."

---

### Exercise 7 — Compare local tool-calling clients

The Python and JavaScript samples use the OpenAI SDK with Foundry Local's local REST endpoint. The Foundry Local SDK also offers a native session API that doesn't require an HTTP client.

Compare the sample's request and tool-result loop with the JavaScript example in [Use tool calling with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). In both approaches, your application handles the requested function and returns its result to the model.

---

### Exercise 8 — Understanding tool_choice

The `tool_choice` parameter requests how the model should use tools:

| Value | Behaviour |
|-------|-----------|
| `"auto"` | Model decides whether to call a tool (default) |
| `"none"` | Model will not call any tools, even if provided |
| `"required"` | Request at least one tool call (best effort) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Request the named tool (best effort) |

Try each option in the Python sample:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Note:** Support varies by model. The `"required"` and named-function choices are best effort, so always check the response for tool calls before processing them.

---

## Common Pitfalls

| Problem | Solution |
|---------|----------|
| Model never calls tools | Check the model's tool-calling capability and try a prompt that needs one of the defined tools. |
| `tool_call_id` mismatch | Always use the `id` from the tool call response, not a hardcoded value |
| Model returns malformed JSON in `arguments` | Smaller models occasionally produce invalid JSON. Wrap `JSON.parse()` in a try/catch |
| Model calls a tool that does not exist | Add a default handler in your `execute_tool` function |
| Infinite tool-calling loop | Set a maximum number of rounds (e.g. 5) to prevent runaway loops |

---

## Key Takeaways

1. **Tool calling** lets models request function execution rather than guessing answers
2. The model **never executes code**; your application decides what to run
3. Tools are defined as **JSON Schema** objects following the OpenAI function-calling format
4. The conversation uses a **multi-turn pattern**: user, then assistant (tool_calls), then tool (results), then assistant (final answer)
5. Always check that your chosen **model and variant support tool calling**.
6. Use an OpenAI-compatible local endpoint or the SDK's native session API to send tool-calling requests

---

Continue to [Part 12: Building a Web UI for the Zava Creative Writer](part12-zava-ui.md) to add a browser-based front end to the multi-agent pipeline with real-time streaming.

---

[← Part 10: Custom Models](part10-custom-models.md) | [Part 12: Zava Writer UI →](part12-zava-ui.md)
