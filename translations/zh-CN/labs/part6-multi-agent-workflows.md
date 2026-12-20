![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 6 部分：多智能体工作流

> **目标:** 将专门化的智能体连接成一个本地的顺序工作流，并了解信息如何在它们之间传递。

## 为什么使用多智能体？

在第 5 部分中，你为一个智能体设定了角色。多智能体工作流会将较大的任务拆分为较小的角色：例如，一个智能体整理研究笔记，另一个撰写草稿，第三个进行审阅。

这种拆分让每个步骤更容易检查，但并不意味着结果会自动准确。每个智能体都可能重复或引入错误，因此请对照可靠来源核实重要说法。

![多智能体工作流](../../../translated_images/zh-CN/part6-multi-agent-flow.8814fb729ce55c93.webp)

| 模式 | 说明 |
|---------|-------------|
| 顺序执行 | 一个步骤的输出成为下一步的输入。 |
| 反馈循环 | 评估者的反馈会触发修订，并受停止规则约束。 |
| 共享模型 | 智能体使用相同的本地模型或终结点，但采用不同的指令。这不会自动共享它们的对话历史。 |
| 结构化交接 | 经过验证的结构（例如 JSON 对象）可以让输出更易于处理。 |

---

## 练习

### 练习 1 - 运行多智能体流水线

示例采用 Researcher → Writer → Editor 顺序。选择一种语言，并从仓库根目录运行完整示例。首次下载模型和执行提供程序可能需要一些时间。

<details>
<summary><strong>🐍 Python</strong></summary>

使用 Python 3.11–3.14，设置工作坊环境：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

在 macOS 或 Linux 上：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

阅读 [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py)。它会创建三个 Agent Framework `Agent` 对象，并使用同一个 `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

阅读 [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)。它使用该示例中手写的三个实例 `ChatAgent`，而不是 Microsoft Agent Framework。这些实例共享一个指向本地服务的 OpenAI 客户端；这个多智能体封装不会保留对话历史。

使用 Node.js 22 或更高版本，具体版本要求见工作坊的 `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

阅读 [`MultiAgent.cs`](../../../csharp/MultiAgent.cs)。它使用 `AsAIAgent()` 通过一个本地 OpenAI 聊天客户端创建三个 Agent Framework 智能体。该项目以 .NET 10 为目标框架。

</details>

**预期结果:** 程序会打印研究笔记、草稿和编辑意见。Python 示例使用 `phi-4-mini`；JavaScript 和 C# 示例使用 `phi-3.5-mini`。输出和模型可用性可能有所不同。如有需要，请选择其他可用的聊天别名。

### 练习 2 - 追踪交接

在示例中找到以下三个调用，并追踪数据流：

1. The **Researcher** 接收主题并生成笔记。
2. The **Writer** 接收这些笔记并起草文章。
3. The **Editor** 接收笔记和草稿，并给出编辑意见。

在 Python 和 JavaScript 中，交接使用前一个结果的 `.text`；C# 会将返回的响应对象插值到下一个提示中。代码会按顺序显式调用每个智能体。虽然 Python 和 C# 使用 Agent Framework <strong>智能体</strong>, 但这三个示例都没有构建 Agent Framework 工作流：顺序编排是通过手写的应用程序代码完成的。

**预期结果:** 你能够准确指出每个智能体收到的文本。这些示例中的 Researcher 没有网页搜索工具：它的“研究”是根据模型已有知识生成的，而不是经过核实的证据。Editor 可以将草稿与笔记进行比较，但无法独立确认笔记是否属实。

> **提示:** 此处生成的意见 `ACCEPT` 或 `REVISE` 都只是生成的文本。示例会将其打印出来，但不会解析它、重试或强制执行发布规则。

### 练习 3 - 添加第四个智能体

在所选示例的副本中扩展代码，在调用编辑器之后添加一个标题撰写器。指示它提出三个不同的标题，并将草稿传给它。采用现有智能体相同的构建模式：Python `Agent(client=client, ...)`、JavaScript `new ChatAgent({ client, modelId: model.id, ... })`或 C# `chatClient.AsAIAgent(...)`.

在打印编辑意见后、清理操作前插入对应示例。这些代码片段使用示例中已经创建的变量；它们不是独立程序。

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

将代码片段放在现有的 `try` 代码块中，这样客户端仍处于打开状态。

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**预期结果:** 新步骤会根据草稿打印标题建议。在现有顺序中，无论编辑意见是什么，这一步都会运行。如果你希望它只在通过审核后运行，请明确实现并验证该决策，不要假设文本意见是可靠的。

你也可以改为添加一个“事实核查器”，用来将说法与提供的笔记进行比较。如果它无法访问独立、可信的来源，请将其描述为 <strong>一致性检查器</strong> 。

### 练习 4 - 设计工作流

选择一个领域，并在编写代码前描述每个角色的输入和输出：

| 领域 | 示例顺序 |
|--------|------------------|
| 代码审查 | 分析者 → 审阅者 → 总结者 |
| 客户支持 | 分类器 → 回复者 → 质量检查器 |
| 教育 | 测验生成器 → 答题者 → 评分者 |
| 数据分析 | 解释器 → 分析师 → 报告撰写者 |

1. 定义三个角色及其指令。
2. 确定哪些信息会传递给每个步骤，以及缺少响应时该如何处理。
3. 使用对应语言的示例，实现一个顺序版本。
4. 可选：添加修订循环，设置最大尝试次数，并明确说明达到上限时的处理结果。

**预期结果:** 你能够说明调用顺序、每个角色收到的上下文，以及工作流何时停止。添加反馈循环是扩展功能，并非示例中已有的功能。

---

## 编排模式

### 顺序流水线

![顺序流水线](../../../translated_images/zh-CN/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

在顺序流水线中，每个阶段都在前一阶段完成后运行。这种方式便于调试，因为你可以检查每次交接。

### 反馈循环

![反馈循环](../../../translated_images/zh-CN/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

审阅者可以要求再次尝试。请实现明确的决策、尝试次数上限和错误处理；仅凭模型意见并不是可靠的控制机制。

### 共享上下文

![共享上下文](../../../translated_images/zh-CN/part6-shared-context.63704188ab4995e4.webp)

共享客户端或模型可以节省设置工作，但本身并不会共享对话历史。示例会在提示中显式传递笔记和草稿。对于更大型的流水线， [Agent Framework 顺序编排](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) 提供工作流构建器；它的对话交接方式与这些手写提示不同，因此请查阅指南，不要假设两者行为相同。

---

## 要点

| 概念 | 所学内容 |
|---------|-----------------|
| 专业化 | 指令为每个智能体设定不同的角色。 |
| 交接 | 应用程序代码将选定的输出传递给后续步骤。 |
| 编排 | 示例会依次调用智能体；它们不会使用框架工作流构建器。 |
| 核验 | 生成的研究内容和编辑意见需要独立核查。 |
| 反馈 | 必须明确实现重试和停止条件。 |

## 资源

- [Agent Framework 的 Foundry Local 集成](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Framework 的 OpenAI 集成](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [顺序编排](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## 后续步骤

继续阅读 [第 7 部分：Zava 创意写作器](part7-zava-creative-writer.md) ，探索一个规模更大的多智能体应用程序。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->