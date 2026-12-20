![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 11 部分：使用本地模型调用工具

> **目标:** 让本地模型能够调用外部函数 (工具) 从而检索实时数据、执行计算或与 API 交互——所有操作都在你的设备上私密运行。

## 什么是工具调用？

工具调用 (也称为 <strong>函数调用</strong>) 允许语言模型请求执行你定义的函数。模型不会猜测答案，而是会识别何时需要工具，并返回结构化请求供你的代码执行。你的应用运行函数、将结果发回，然后模型会将这些信息纳入最终回复。

![工具调用流程](../../../images/tool-calling-flow.svg)

这种模式对于构建能够执行以下操作的智能体至关重要：

- <strong>查询实时数据</strong> (天气、股价、数据库查询)
- <strong>执行精确计算</strong> (数学运算、单位换算)
- <strong>执行操作</strong> (发送电子邮件、创建工单、更新记录)
- <strong>访问私有系统</strong> (内部 API、文件系统)

---

## 工具调用的工作原理

工具调用流程分为四个阶段：

| 阶段 | 发生的情况 |
|-------|-------------|
| **1. 定义工具** | 使用 JSON Schema 描述可用函数——包括名称、说明和参数 |
| **2. 模型做出决定** | 模型会收到你的消息和工具定义。如果某个工具能提供帮助，它会返回一个 `tool_calls` 响应，而不是文本答案 |
| **3. 在本地执行** | 你的代码解析工具调用、运行函数并收集结果 |
| **4. 最终回答** | 你将工具结果发回模型，由模型生成最终回复 |

> **要点:** 模型不会执行代码，只会 <em>请求</em> 调用工具。你的应用决定是否满足该请求——这让你始终拥有完全控制权。

---

## 哪些模型支持工具调用？

并非所有模型都支持工具调用。目录中包含一些支持此功能的模型，例如 `qwen2.5-0.5b`, `qwen3-0.6b` 和 `phi-4-mini` 可用性、功能和下载大小可能因变体而异，并会随着目录更新而变化。

检查你计划使用的模型：

```bash
foundry model info qwen2.5-0.5b -o json
```

查找 `supportsToolCalling` 并在运行示例前检查所选变体。本实验使用 `qwen2.5-0.5b`；即使是受支持的模型，也可能产生意外的工具调用，或选择不调用工具。

---

## 学习目标

完成本实验后，你将能够：

- 解释工具调用模式及其对 AI 智能体的重要性
- 使用 OpenAI 函数调用格式定义工具架构
- 处理多轮工具调用对话流程
- 在本地执行工具调用并将结果返回给模型
- 为工具调用场景选择合适的模型

---

## 先决条件

| 要求 | 详情 |
|-------------|---------|
| **Foundry Local CLI** | 已安装，并且在你的 `PATH` ([第 1 部分](part1-getting-started.md)) |
| **Foundry Local SDK** | Python、JavaScript 或 C# SDK 已安装 ([第 2 部分](part2-foundry-local-sdk.md)) |
| <strong>支持工具调用的模型</strong> | qwen2.5-0.5b (将自动下载) |

---

## 练习

### 练习 1 — 了解工具调用流程

编写代码之前，先学习以下时序图：

![工具调用时序图](../../../images/tool-calling-sequence.svg)

**关键观察点:**

1. 你要预先将工具定义为 JSON Schema 对象
2. 模型的响应包含 `tool_calls` 而不是常规内容
3. 每次工具调用都有一个唯一的 `id` 你在返回结果时必须引用它
4. 模型会看到所有之前的消息 <em>以及</em> 工具结果，然后据此生成最终回答
5. 一次响应中可以发生多次工具调用

> **讨论:** 为什么模型返回工具调用，而不是直接执行函数？这能带来哪些安全优势？

---

### 练习 2 — 定义工具架构

工具使用标准的 OpenAI 函数调用格式定义。每个工具都需要：

- **`type`**: 始终 `"function"`
- **`function.name`**: 一个描述性的函数名称 (例如 `get_weather`)
- **`function.description`**: 清晰的说明——模型会据此判断何时调用该工具
- **`function.parameters`**: 描述预期参数的 JSON Schema 对象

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

> **工具说明的最佳实践:**
> - 要具体：“获取指定城市的当前天气”比“获取天气”更好
> - 清楚描述参数：模型会阅读这些说明，以填入正确的值
> - 标明必需参数和可选参数——这有助于模型判断需要询问什么

---

### 练习 3 — 运行工具调用示例

每个语言示例都定义了两个工具 (`get_weather` 和 `get_population`)，发送一个可能触发工具调用的问题，在本地执行所请求的工具，然后将结果发回以生成最终回答。

示例工具返回 <strong>模拟数据</strong>: 天气数据是硬编码的，人口数据来自一个小型查找表。它们不会联系天气服务，也不会检索实时信息。模型也可能选择不使用工具、返回空响应或给出不准确的最终答案，因此请将其答案与显示的工具结果进行比较。以普通文本形式打印的函数请求并非结构化工具调用，示例也不会执行它。

<details>
<summary><strong>🐍 Python</strong></summary>

**先决条件:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**运行:**
```bash
python foundry-local-tool-calling.py
```

> **故障排除:** 在 Windows 上，如果重定向输出时出现 `UnicodeEncodeError`，请在启动示例之前于 PowerShell 中运行 `$env:PYTHONIOENCODING = "utf-8"` 。

**预期输出:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>代码讲解</strong> (`python/foundry-local-tool-calling.py`):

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

**先决条件:**
```bash
cd javascript
npm install
```

**运行:**
```bash
node foundry-local-tool-calling.mjs
```

**预期输出:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>代码讲解</strong> (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK 会加载模型并启动本地服务。示例将 `model.id` 作为 `modelId` 传递给一个辅助函数，该函数使用 OpenAI SDK 发送消息和工具定义：

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

示例的其余部分会检查 `assistantMessage.tool_calls`，运行每个被请求的本地函数，并将结果发回模型。输出会因模型和运行情况而异；请根据工具结果核实最终答案。

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**先决条件:**
```bash
cd csharp
dotnet restore
```

**运行:**
```bash
dotnet run toolcall
```

**预期输出:**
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

<strong>代码讲解</strong> (`csharp/ToolCalling.cs`):

C# 使用 `ChatTool.CreateFunctionTool` 辅助函数定义工具：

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

### 练习 4 — 工具调用对话流程

理解消息结构至关重要。以下是完整流程，展示了各阶段的 `messages` 数组：

**阶段 1 — 初始请求:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**阶段 2 — 模型返回 tool_calls (而非内容):**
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

**阶段 3 — 添加助手消息和工具结果:**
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

**阶段 4 — 模型利用工具结果生成最终回答.**

> **重要:** 工具消息中的 `tool_call_id` 必须与工具调用中的 `id` 相匹配。模型据此将结果与请求关联起来。

---

### 练习 5 — 多次工具调用

模型可以在一次响应中请求多次工具调用。尝试更改用户消息以触发多次调用：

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

模型可能会返回两个 `tool_calls` ——一个用于 `get_weather` ，另一个用于 `get_population`。示例通过循环处理多次调用，但模型也可能选择较少的调用次数或直接作答。

> **试试看:** 修改用户消息并再次运行示例。模型会调用两个工具吗？

---

### 练习 6 — 添加自己的工具

为其中一个示例扩展一个新工具。例如，添加一个 `get_time` 工具：

1. 定义工具架构：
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

2. 添加执行逻辑：
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. 将工具添加到 `tools` 数组中，并使用以下问题进行测试：“东京现在几点？”

> **挑战:** 添加一个执行计算的工具，例如 `convert_temperature` 用于在摄氏度和华氏度之间转换的工具。使用以下问题进行测试：“将 100°F 转换为摄氏度。”

---

### 练习 7 — 比较本地工具调用客户端

Python 和 JavaScript 示例使用 OpenAI SDK 访问 Foundry Local 的本地 REST 端点。Foundry Local SDK 还提供原生会话 API，无需 HTTP 客户端。

将示例中的请求和工具结果循环与 JavaScript 示例进行比较： [在 Foundry Local 中使用工具调用](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)。在这两种方式中，你的应用都会处理所请求的函数，并将其结果返回给模型。

---

### 练习 8 — 理解 tool_choice

参数 `tool_choice` 用于指定模型应如何使用工具：

| 值 | 行为 |
|-------|-----------|
| `"auto"` | 由模型决定是否调用工具 (默认) |
| `"none"` | 即使提供了工具，模型也不会调用任何工具 |
| `"required"` | 请求至少调用一个工具 (尽力而为) |
| `{"type": "function", "function": {"name": "get_weather"}}` | 请求调用指定的工具 (尽力而为) |

在 Python 示例中尝试每种选项：

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **注意:** 支持情况因模型而异。 `"required"` 和指定函数的选项都只是尽力而为，因此在处理响应之前务必检查其中是否包含工具调用。

---

## 常见问题

| 问题 | 解决方案 |
|---------|----------|
| 模型从不调用工具 | 检查模型是否支持工具调用，并尝试使用一个需要调用已定义工具的问题。 |
| `tool_call_id` 不匹配 | 务必使用 `id` 工具调用响应中的值，而不是硬编码的值 |
| 模型在 `arguments` | 中返回格式错误的 JSON。较小的模型偶尔会生成无效 JSON。请用 try `JSON.parse()` catch/进行包装 |
| 模型调用了不存在的工具 | 在你的 `execute_tool` 函数中添加默认处理程序 |
| 工具调用陷入无限循环 | 设置最大轮数 (例如 5) 以防止循环失控 |

---

## 要点总结

1. <strong>工具调用</strong> 允许模型请求执行函数，而不是猜测答案
2. 模型 <strong>绝不会执行代码</strong>; 由你的应用决定运行什么
3. 工具定义为遵循 OpenAI 函数调用格式的 **JSON Schema** 对象
4. 对话采用 <strong>多轮模式</strong>: 用户，然后是助手 (tool_calls)，然后是工具 (结果)，最后是助手的 (最终回答)
5. 务必检查你选择的 <strong>模型和变体是否支持工具调用</strong>.
6. 使用兼容 OpenAI 的本地端点或 SDK 的原生会话 API 发送工具调用请求

---

继续学习 [第 12 部分：为 Zava Creative Writer 构建 Web UI](part12-zava-ui.md) 为多智能体流程添加基于浏览器的前端，并实现实时流式输出。

---

[← 第 10 部分：自定义模型](part10-custom-models.md) | [第 12 部分：Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->