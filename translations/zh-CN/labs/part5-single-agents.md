![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 5 部分：使用 Agent Framework 构建 AI 代理

> **目标:** 使用指令和明确的角色，构建由本地 Foundry Local 模型驱动的代理。

## 什么是 AI 代理？

在第 3 部分中，你向模型发送了提示。代理则在模型周围添加指令和任务执行方式：例如，你可以让它扮演一名乐于助人的代码审查员。一些代理还可以使用工具或保留对话历史记录，但这些功能需要进行配置；“代理”一词并不保证具备这些能力。

在本实验中，你将运行代理、更改其角色，并了解如何在不同轮次之间传递上下文。答案仍由模型生成，因此请核查重要结果。

![ChatAgent 模式](../../../translated_images/zh-CN/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) 为不同的模型提供商提供代理抽象。Python 使用其 Foundry Local 集成。C# 则封装了一个通用的 OpenAI 兼容聊天客户端，并将其指向本地服务；该框架的 [Foundry Local 集成指南](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) 目前尚未列出原生 .NET 提供程序。JavaScript 示例则改为实现一个小型的 <strong>手动编写的</strong> `ChatAgent` OpenAI 客户端封装；这并非 Agent Framework 集成。

| 概念 | 本研习班中的含义 |
|---------|------------------|
| 客户端 | 将代理连接到本地模型。 |
| 指令 | 描述角色和期望的行为。 |
| 运行 | 发送任务并接收响应。 |
| 会话或历史记录 | 在明确重复使用时，携带之前的对话轮次。 |

---

## 练习

### 练习 1 - 了解代理模式

代理将模型客户端、指令和调用结合起来。指令与用户消息不同：指令描述代理持续承担的角色，而用户消息则为本次运行指定任务。

以代码审查员为例。它的指令可以要求提供建设性反馈；用户消息则提供要审查的代码。如果指令改为要求简短摘要，回答可能会有什么变化？

### 练习 2 - 运行单代理示例

选择一种语言。首次运行时可能会下载模型和执行提供程序，因此请留出足够的时间和磁盘空间。示例使用的别名不同：Python 使用 `phi-4-mini`；JavaScript 和 C# 使用 `phi-3.5-mini`。如果某个别名不可用，请从 `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

使用 Python 3.11–3.14。在存储库根目录下设置研习班环境：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

在 macOS 或 Linux 上：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

阅读 [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)。它从 `Agent` 导入 `agent_framework` ，从 `FoundryLocalClient` 导入 `agent_framework.foundry`，创建 `FoundryLocalClient(model=alias)`，并将其传递给 `Agent(client=client, ...)`。它会打印 `result.text`，然后使用 `agent.run(..., stream=True)` 获取流式响应。客户端会准备模型和本地 HTTP 服务；示例会在关闭时关闭客户端和管理器。请参阅 [官方 Foundry Local 集成文档](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

使用 Node.js 22 或更高版本。阅读 [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` 会返回管理器，并由它启动 Web 服务。示例会加载模型，并使用发现的 URL 以及 `/v1`构造 OpenAI 客户端。示例自身的 `ChatAgent` 会发送指令、已保存的历史记录和用户消息；它会将每一轮保存在内存数组中。

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

阅读 [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)。示例会准备执行提供程序和模型，启动本地服务，并创建一个 OpenAI `ChatClient` 客户端，将其指向发现的 URL。 `AsAIAgent()` 会将该客户端封装为 Agent Framework `AIAgent`. `RunAsync()` 并返回响应； `RunStreamingAsync()` 会生成更新。项目面向 .NET 10，并引用 `Microsoft.Agents.AI.OpenAI` 1.28.0。对于较新版本，请查看 [Agent Framework 发行说明](https://github.com/microsoft/agent-framework/releases) 以及 [官方 OpenAI 集成文档](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**预期结果:** Python 和 C# 会打印完整的笑话和流式响应。JavaScript 示例会打印一条完整响应。措辞会因模型和运行情况而异。

> **故障排除:** 如果找不到模型或无法加载，请检查第 1–2 部分中介绍的可用别名和硬件。请检查所选项目清单文件中的依赖项版本，不要混用较旧 SDK 的示例。

### 练习 3 - 更改角色设定

指令有助于塑造代理的响应。请将所选示例中的 `instructions` 文本替换为以下角色之一：

| 角色设定 | 指令示例 |
|---------|----------------------|
| 代码审查员 | “针对可读性和正确性提供建设性反馈。” |
| 旅行指南 | “为游客推荐活动，并简要说明每项推荐的理由。” |
| 苏格拉底式导师 | “通过提问引导学习者，而不是立即给出答案。” |
| 技术写作者 | “清晰地解释技术概念，并提供一个简短示例。” |

1. 更改用户提示，使其符合该角色。
2. 再次运行示例，并将回答与原回答进行比较。
3. 让指令更加具体，然后再试一次。

**预期结果:** 响应应体现新的角色，不过指令并不能保证输出正确或符合要求。

### 练习 4 - 在不同轮次之间传递上下文

代理的指令并不意味着独立调用会自动共享对话。一个 <strong>会话</strong> 会为对话保留上下文；请在两次调用中重复使用它。本研习班的 Python 和 C# 单代理示例不会传递共享会话，因此不应将其中的两次调用描述为记忆演示。对于本练习，请先将代理指令改为“你是一名乐于助人的助手”，然后再替换调用代码。

在 Python 示例中，创建 `agent`后，请将 `try` 中的非流式和流式演示代码块替换为：

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

在 C# 示例中，创建 `joker`后，请将从 `var prompt` 到流式输出的代码替换为：

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

这些代码是添加到现有示例方法中的内容，并非独立文件。在 JavaScript 中，单代理示例已经保留了 `this.history`。请在清理操作之前，将现有的 `agent.run()` 调用和打印语句替换为：

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

两次调用使用同一个代理实例。其历史记录仅保存在内存中，进程结束后便会丢失。

**预期结果:** 第二次响应可以使用第一轮中的姓名。如果没有，请检查消息或会话，然后重试；生成的答案并非确定性的。请参阅 [Agent Framework 对话和记忆](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### 练习 5 - 请求结构化输出

要求代理返回一个 JSON 对象，其中包含 `sentiment` 和 `summary` 字段，用于表示一个简短句子。以下 Python 练习基于现有的单代理示例：在导入语句附近添加 `import json` ，将代理指令更改为 `Return only JSON with string fields sentiment and summary.`，并将 `try` 中的演示调用替换为：

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

在 JavaScript 或 C#中，对指令进行相同的更改，并使用示例返回的文本搭配 `JSON.parse` 或 `System.Text.Json.JsonDocument.Parse`。处理解析错误，并在使用这两个字段之前，检查它们是否存在且内容为字符串。多次运行示例；如果验证失败，请比较原始响应。

**预期结果:** 你可能会得到有用的 JSON 对象，但仅凭指令无法强制执行架构，也无法保证响应有效。切勿将模型自我报告的置信度视为经过校准的概率。有关受支持的结构化输出选项，请参阅 [Agent Framework 结构化输出指南](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## 要点总结

| 概念 | 所学内容 |
|---------|-----------------|
| 角色 | 指令可以引导行为，但无法保证行为。 |
| 框架和自定义代码 | Python 和 C# 使用 Agent Framework；JavaScript 实现了自己的封装。 |
| 对话 | 重复使用会话或明确保留历史记录，以传递上下文。 |
| 结构化输出 | 即使请求 JSON，也要解析并验证模型输出。 |
| 本地执行 | Foundry Local 会在设备上运行模型；首次下载需要网络连接。 |

## 后续步骤

继续学习 [第 6 部分：多代理工作流](part6-multi-agent-workflows.md) ，将专用代理连接成一个流水线。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->