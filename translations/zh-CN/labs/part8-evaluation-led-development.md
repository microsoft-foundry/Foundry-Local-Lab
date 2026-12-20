![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 8 部分：使用 Foundry Local 进行评估驱动开发

> **目标:** 构建一个评估框架，系统地测试和评分你的 AI 智能体；使用同一个本地模型作为被测智能体和评审模型，让你在发布前能够有把握地迭代提示词。

## 为什么要采用评估驱动开发？

构建 AI 智能体时，“看起来差不多”并不足够。 <strong>评估驱动开发</strong> 将智能体输出视为代码：先编写测试、衡量质量，并且只有在分数达到阈值时才发布。

在 Zava 创意写作助手的 (第 7 部分)中， <strong>编辑器智能体</strong> 已经充当了一个轻量级评估器；它会决定接受还是修改。本实验将这一模式正式化为可重复的评估框架，你可以将它应用于任何智能体或流水线。

| 问题 | 解决方案 |
|---------|----------|
| 提示词更改会悄无声息地损害质量 | <strong>黄金数据集</strong> 可捕获回归问题 |
| “在一个示例上可行”的偏差 | <strong>多个测试用例</strong> 可揭示边界情况 |
| 主观的质量评估 | **基于规则 + LLM 评审评分** 可提供量化结果 |
| 无法比较不同提示词变体 | <strong>并排运行评估</strong> 并汇总评分 |

---

## 关键概念

### 1. 黄金数据集

黄金数据集 <strong>黄金数据集</strong> 是经过精心整理的测试用例集合，其中包含已知的预期输出。每个测试用例包括：

- <strong>输入</strong>: 要发送给智能体的提示词或问题
- <strong>预期输出</strong>: 正确或高质量的回复应包含的内容 (关键词、结构、事实)
- <strong>类别</strong>: 用于汇总报告的分组 (例如“事实准确性”“语气”“完整性”)

### 2. 基于规则的检查

快速、确定性且不需要 LLM 的检查：

| 检查项 | 测试内容 |
|-------|--------------|
| <strong>长度范围</strong> | 回复不能太短（避免敷衍） (敷衍) 也不能太长 (冗长) |
| <strong>必需关键词</strong> | 回复中提及预期术语或实体 |
| <strong>格式验证</strong> | JSON 可解析，且包含 Markdown 标题 |
| <strong>禁止内容</strong> | 没有捏造的品牌名称，也没有提及竞争对手 |

### 3. LLM 评审

使用 <strong>同一个本地模型</strong> 为其自身输出评分 (或为不同提示词变体的输出评分)。评审模型会收到：

- 原始问题
- 智能体的回复
- 评分标准

并返回结构化评分。这与第 7 部分的编辑器模式类似，但会系统地应用于整个测试套件。

### 4. 评估驱动的迭代循环

![评估驱动的迭代循环](../../../images/eval-loop-flowchart.svg)

---

## 先决条件

| 要求 | 详细信息 |
|-------------|---------|
| **Foundry Local SDK** | 示例直接使用 SDK；是否安装 Foundry Local CLI 为可选项。示例会下载 `phi-3.5-mini` 尚未缓存的模型，因此首次运行时请确保可以访问互联网并有足够的磁盘空间。 |
| <strong>支持的平台</strong> | Windows 11，版本 24H2 (内部版本 26100) 或更高版本；SDK 也支持在受支持的架构上运行的 macOS 和 Linux。平台详情请参阅 [Foundry Local SDK 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 。 |
| <strong>语言运行时</strong> | 使用所选开发路线对应的运行时： **Python 3.11–3.14**, **Node.js 22 或更高版本**, 或 **.NET 10 SDK**. |
| <strong>已完成</strong> | [第 5 部分：单智能体](part5-single-agents.md) 和 [第 6 部分：多智能体工作流](part6-multi-agent-workflows.md) |

---

## 实验练习

### 练习 1 - 运行评估框架

本研讨会包含一个完整的评估示例，用于针对一组与 Zava DIY 相关的问题黄金数据集，测试 Foundry Local 智能体。

<details>
<summary><strong>🐍 Python</strong></summary>

**设置:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**运行:**
```bash
python foundry-local-eval.py
```

**运行内容:**
1. 连接到 Foundry Local 并加载模型
2. 定义包含 5 个测试用例的黄金数据集 (Zava 产品问题)
3. 针对每个测试用例运行两个提示词变体
4. 使用以下方式为每个回复评分： <strong>基于规则的检查</strong> (长度、关键词、格式)
5. 使用以下方式为每个回复评分： **LLM 评审** (同一个模型为质量打 1–5 分)
6. 打印评分卡以比较两个提示词变体

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**设置:**
```bash
cd javascript
npm install
```

**运行:**
```bash
node foundry-local-eval.mjs
```

**相同的评估流水线:** 黄金数据集、双提示词运行、基于规则 + LLM 评分、评分卡。

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**设置:**
```bash
cd csharp
dotnet restore
```

**运行:**
```bash
dotnet run eval
```

**相同的评估流水线:** 黄金数据集、双提示词运行、基于规则 + LLM 评分、评分卡。

</details>

---

### 练习 2 - 了解黄金数据集

查看评估示例中定义的测试用例。每个测试用例包含：

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**思考问题:**
1. 为什么预期值采用 <strong>关键词</strong> 而不是完整句子？
2. 要获得可靠的评估，需要多少个测试用例？
3. 你会为自己的应用添加哪些类别？

---

### 练习 3 - 了解基于规则与 LLM 评审评分

评估框架使用 <strong>两个评分层</strong>:

#### 基于规则的检查 (快速、确定性)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM 评审 (细致、定性)

同一个本地模型会根据结构化评分标准充当评审：

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**思考问题:**
1. 什么时候你会更信任基于规则的检查，而不是 LLM 评审？
2. 模型能可靠地评判自己的输出吗？有哪些局限？
3. 这与第 7 部分的编辑器智能体模式相比如何？

---

### 练习 4 - 比较提示词变体

示例将 <strong>两个提示词变体</strong> 应用于相同的测试用例：

| 变体 | 系统提示词风格 |
|---------|-------------------|
| <strong>基线</strong> | 通用：“你是一个乐于助人的助手” |
| <strong>专业化</strong> | 详细：“你是一位 Zava DIY 专家，会推荐具体产品并提供分步指导” |

运行后，你会看到类似这样的评分卡：

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

这些数字仅作示例，并非预期结果。如果评审模型返回的是 1 到 5 之间的 JSON 数字，而不是要求的对象，示例会记录分数，但不包含推理过程。对于只返回一个带标签的分数或首行包含分数的非 JSON 回复，示例也会发出提示。其他无效回复会使评估停止，而不是凭空生成分数。一次成功完成的运行并不保证之后的运行也能完成或得到相同的分数。分数并不能证明事实准确性，因此请检查回复，并与可信参考资料进行比较。

**练习:**
1. 运行评估并记录每个变体的分数
2. 修改专业化提示词，使其更加具体。分数提高了吗？
3. 添加第三个提示词变体，并比较这三个变体。
4. 尝试更改模型别名 (例如 `phi-4-mini` 与 `phi-3.5-mini`) 比较结果。

---

### 练习 5 - 将评估应用于你自己的智能体

将评估框架用作你自己的智能体的模板：

1. <strong>定义黄金数据集</strong>: 编写 5 到 10 个包含预期关键词的测试用例。
2. <strong>编写系统提示词</strong>: 即你要测试的智能体指令。
3. <strong>运行评估</strong>: 获取基线评分。
4. <strong>迭代</strong>: 调整提示词、重新运行并进行比较。
5. <strong>设置阈值</strong>: 例如“综合评分低于 0.75 时不得发布”。

---

### 练习 6 - 联系 Zava 编辑器模式

回顾 Zava 创意写作助手中的编辑器智能体 (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

这是 <strong>相同的概念</strong> ，与第 8 部分的 LLM 评审一致，但它嵌入在生产流水线中，而不是离线测试套件中。这两种模式都：

- 使用模型生成结构化 JSON 输出。
- 应用系统提示词中定义的质量标准。
- 作出通过/或失败的判定。

**区别在于:** 编辑器在生产环境中运行 (并处理每个请求)。评估框架则在开发期间运行 (并且在发布之前运行).

---

## 要点总结

| 概念 | 要点 |
|---------|----------|
| <strong>黄金数据集</strong> | 尽早整理测试用例；它们是 AI 的回归测试 |
| <strong>基于规则的检查</strong> | 快速、确定性，并能捕获明显的问题 (长度、关键词、格式) |
| **LLM 评审** | 使用同一个本地模型进行细致的质量评分 |
| <strong>提示词比较</strong> | 针对同一个测试套件运行多个变体，以选出最佳方案 |
| <strong>设备端优势</strong> | 所有评估都在本地运行：无需 API 费用、没有速率限制，数据也不会离开你的设备 |
| <strong>发布前评估</strong> | 设置质量阈值，并根据评估分数决定是否发布 |

---

## 后续步骤

- <strong>扩大规模</strong>: 为黄金数据集添加更多测试用例和类别。
- <strong>自动化</strong>: 将评估集成到 CI/CD 流水线中。
- <strong>高级评审模型</strong>: 使用更大的模型作为评审模型，同时测试较小模型的输出。
- <strong>持续跟踪</strong>: 保存评估结果，以比较不同提示词和模型版本。

---

## 下一个实验

继续学习 [第 9 部分：使用 Whisper 进行语音转录](part9-whisper-voice-transcription.md) ，探索如何使用 Foundry Local SDK 在设备端进行语音转文本。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->