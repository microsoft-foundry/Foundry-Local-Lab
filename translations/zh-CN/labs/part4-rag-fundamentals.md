![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 4 部分：使用 Foundry Local 构建 RAG 应用程序

## 概述

大型语言模型功能强大，但它们只了解训练数据中的内容。 **检索增强生成 (RAG)** 通过在查询时向模型提供相关上下文来解决这个问题——这些上下文来自你自己的文档、数据库或知识库。

在本实验中，你将构建一个完整的 RAG 流水线， <strong>完全在你的设备上</strong> 使用 Foundry Local 运行。无需云服务、向量数据库或嵌入 API——只需本地检索和本地模型。

## 学习目标

完成本实验后，你将能够：

- 解释什么是 RAG，以及它为何对 AI 应用很重要
- 从文本文档构建本地知识库
- 实现简单的检索函数来查找相关上下文
- 编写系统提示词，使模型依据检索到的事实生成回答
- 在设备上运行完整的检索 → 增强 → 生成流水线
- 了解简单关键词检索与向量搜索之间的权衡

---

## 先决条件

- 完成 [第 3 部分：通过 OpenAI 使用 Foundry Local SDK](part3-sdk-and-apis.md)
- 已安装 Foundry Local CLI，且 `phi-3.5-mini` 已下载模型

---

## 概念：什么是 RAG？

没有 RAG 时，LLM 只能根据训练数据回答问题——这些数据可能已经过时、不完整，或缺少你的私人信息：

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

使用 RAG 时，你会先 <strong>检索</strong> 相关文档，然后 <strong>增强</strong> 提示词，将这些上下文加入其中，再 <strong>生成</strong> 回答：

![RAG 流水线](../../../translated_images/zh-CN/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

关键要点： **模型不需要“知道”答案；它只需要读取正确的文档.**

---

## 实验练习

### 练习 1：了解知识库

打开对应语言的 RAG 示例并检查知识库：

<details>
<summary><b>🐍 Python： <code>python/foundry-local-rag.py</code></b></summary>

知识库是一个简单的字典列表，其中包含 `title` 和 `content` 字段：

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

每个条目代表一个知识“块”——一段专注于某个主题的信息。

</details>

<details>
<summary><b>📘 JavaScript： <code>javascript/foundry-local-rag.mjs</code></b></summary>

知识库采用相同的结构，即对象数组：

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

知识库使用命名元组列表：

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> <strong>在实际应用中</strong>, 知识库可能来自磁盘上的文件、数据库、搜索索引或 API。本实验使用内存中的列表来简化操作。

---

### 练习 2：了解检索函数

检索步骤会为用户的问题找出最相关的内容块。此示例使用 <strong>关键词重叠</strong> ——统计查询中的词语有多少也出现在每个内容块中：

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**工作原理:**
1. 将查询拆分为单个词语
2. 对于每个知识块，统计其中出现了多少个查询词语
3. 按重叠得分排序 (从高到低)
4. 返回最相关的前 k 个内容块

> **权衡:** 关键词重叠方法简单但有局限；它无法理解同义词或含义。生产级 RAG 系统通常使用 <strong>嵌入向量</strong> 以及 <strong>向量数据库</strong> 进行语义搜索。不过，关键词重叠是很好的起点，而且不需要额外依赖项。

---

### 练习 3：了解增强后的提示词

检索到的上下文会注入 <strong>系统提示词</strong> 中，然后再发送给模型：

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

关键设计决策：
- **"仅使用所提供的信息"** - 防止模型编造上下文中没有的事实
- **"如果上下文信息不足，请如实说明"** - 鼓励诚实地回答“我不知道”
- 上下文放在系统消息中，因此会影响所有回答

---

### 练习 4：运行 RAG 流水线

运行完整示例：

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

你应该会看到打印出的三项内容：
1. <strong>提出的问题</strong> 内容
2. <strong>检索到的上下文</strong> - 从知识库中选出的内容块
3. <strong>答案</strong> - 模型仅根据这些上下文生成的答案

示例输出：
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

注意，模型的回答 <strong>基于</strong> 检索到的上下文——只提到了知识库文档中的事实。

---

### 练习 5：试验并扩展

尝试进行以下修改，以加深理解：

1. <strong>更改问题</strong> - 提出一个知识库中确实包含答案的问题，以及一个确实不包含答案的问题：
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   当答案不在上下文中时，模型能否正确地说“我不知道”？

2. <strong>添加新的知识块</strong> - 向 `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   中追加一个新条目。然后再次询问定价问题。

3. **更改 `top_k`** - 检索更多或更少的内容块：
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   上下文量如何影响答案质量？

4. <strong>移除依据上下文回答的指令</strong> - 将系统提示词改为“You are a helpful assistant.”，看看模型是否开始编造事实。

---

## 深入探讨：优化 RAG 的设备端性能

在设备上运行 RAG 会带来云端没有的限制：RAM 有限、没有专用 GPU (CPU/NPU 执行)，并且模型上下文窗口较小。以下设计决策直接针对这些限制，并借鉴了使用 Foundry Local 构建的生产级本地 RAG 应用中的实践模式。

### 分块策略：固定大小滑动窗口

分块——即将文档拆分成多个部分——是任何 RAG 系统中影响最大的决策之一。对于设备端场景，建议从以下方式开始： <strong>带重叠的固定大小滑动窗口</strong> ：

| 参数 | 建议值 | 原因 |
|-----------|------------------|-----|
| <strong>分块大小</strong> | ~200 个 token | 保持检索到的上下文简洁，为 Phi-3.5 Mini 的上下文窗口留出空间，以容纳系统提示词、对话历史和生成内容 |
| <strong>重叠量</strong> | ~25 个 token (12.5%) | 避免在分块边界丢失信息——这对流程和分步说明很重要 |
| <strong>分词</strong> | 按空白字符拆分 | 零依赖，无需分词器库。所有计算资源都留给 LLM |

重叠的工作方式类似滑动窗口：每个新块都从前一个块结束位置之前 25 个 token 处开始，因此跨越块边界的句子会同时出现在两个块中。

> **为何不采用其他策略?**
> - <strong>按句子拆分</strong> 会产生大小不一的内容块；有些安全流程是很长的单句，不适合拆分
> - <strong>按章节拆分</strong> (以 `##` 标题) 为依据会产生大小悬殊的内容块——有些太小，有些则太大，无法放入模型的上下文窗口
> - <strong>语义分块</strong> (基于嵌入的主题检测) 检索质量最高，但需要在内存中与 Phi-3.5 Mini 一同运行第二个模型——对于共享内存仅有 8-16 GB 的硬件而言风险较高

### 提升检索能力：TF-IDF 向量

本实验中的关键词重叠方法虽然可行，但如果你希望改善检索效果，又不想添加嵌入模型， **TF-IDF (词频-逆文档频率)** 是一个非常合适的折中方案：

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF 会根据每个词在相应内容块中的重要程度，将每个内容块转换为数值向量 <em>相对于所有内容块而言</em>. 在查询时，问题也会以相同方式向量化，并使用余弦相似度进行比较。你可以使用 SQLite 和纯 JavaScript/或 Python 实现——无需向量数据库，也无需嵌入 API。

> **性能:** 对固定大小内容块进行 TF-IDF 余弦相似度计算，通常可实现 **~1 毫秒检索**, 相比之下， ~使用嵌入模型编码每个查询需要 100-500 毫秒。20 多份文档都可以在一秒内完成分块和索引。

### Edge/面向受限设备的紧凑模式

在资源极其受限的硬件上运行时 (较旧的笔记本电脑、平板电脑、现场设备)，可以通过调整以下三个参数来降低资源使用量：

| 设置 | 标准模式 | Edge/紧凑模式 |
|---------|--------------|-------------------|
| <strong>系统提示词</strong> | ~300 个 token | ~80 个 token |
| **最大输出 token 数** | 1024 | 512 |
| **检索到的内容块 (top-k)** | 5 | 3 |

检索到的内容块越少，模型需要处理的上下文就越少，从而降低延迟和内存压力。缩短系统提示词可以为实际答案腾出更多上下文窗口空间。对于上下文窗口中的每个 token 都很宝贵的设备，这种权衡是值得的。

### 内存中仅保留一个模型

设备端 RAG 最重要的原则之一是： <strong>只加载一个模型</strong>. 如果使用嵌入模型进行检索 <em>以及</em> 使用语言模型进行生成，就必须在两个模型之间分配有限的 NPU/和 RAM 资源。轻量级检索方式 (关键词重叠、TF-IDF) 则完全避免了这种情况：

- 无需让嵌入模型与 LLM 争夺内存
- 冷启动更快——只需加载一个模型
- 内存使用可预测——LLM 能使用全部可用资源
- 可在 RAM 仅有 8 GB 的机器上运行

### 将 SQLite 用作本地向量存储

对于中小型文档集合 (从数百到数千个内容块), **SQLite 足以胜任** 暴力余弦相似度搜索，而且无需任何基础设施：

- 单个 `.db` 磁盘文件——无需服务器进程，也无需配置
- 内置于所有主流语言运行时 (Python `sqlite3`、Node.js `better-sqlite3`、.NET `Microsoft.Data.Sqlite`)
- 在一个表中存储文档内容块及其 TF-IDF 向量
- 在这种规模下，无需使用 Pinecone、Qdrant、Chroma 或 FAISS

### 性能摘要

这些设计选择结合起来，可在消费级硬件上实现响应迅速的 RAG：

| 指标 | 设备端性能 |
|--------|----------------------|
| <strong>检索延迟</strong> | ~1 毫秒 (TF-IDF) 至 ~5 毫秒 (关键词重叠) |
| <strong>数据摄取速度</strong> | 20 份文档完成分块和索引的时间为 < 1 秒 |
| <strong>内存中的模型</strong> | 1 (仅 LLM——无嵌入模型) |
| <strong>存储开销</strong> | < SQLite 中内容块和向量共 1 MB |
| <strong>冷启动</strong> | 仅加载一个模型，无需启动嵌入运行时 |
| <strong>最低硬件要求</strong> | 8 GB RAM，仅使用 CPU (无需 GPU) |

> **何时升级:** 如果规模扩大到数百份较长文档，包含混合内容类型 (表格、代码、散文)，或者需要语义理解查询，请考虑添加嵌入模型并改用向量相似度搜索。对于大多数使用专门文档集的设备端场景，TF-IDF + SQLite 只需极少资源就能提供出色效果。

---

## 关键概念

| 概念 | 说明 |
|---------|-------------|
| <strong>检索</strong> | 根据用户的查询，从知识库中查找相关文档 |
| <strong>增强</strong> | 将检索到的文档作为上下文插入提示词 |
| <strong>生成</strong> | LLM 根据提供的上下文生成答案 |
| <strong>分块</strong> | 将大型文档拆分成更小且主题集中的部分 |
| <strong>依据上下文回答</strong> | 限制模型只能使用提供的上下文 (从而减少幻觉) |
| **Top-k** | 要检索的最相关内容块数量 |

---

## 生产环境中的 RAG 与本实验

| 方面 | 本实验 | 针对设备端优化 | 云端生产环境 |
|--------|----------|--------------------|-----------------|
| <strong>知识库</strong> | 内存中的列表 | 磁盘文件、SQLite | 数据库、搜索索引 |
| <strong>检索</strong> | 关键词重叠 | TF-IDF + 余弦相似度 | 向量嵌入 + 相似度搜索 |
| <strong>嵌入</strong> | 无需 | 无需——使用 TF-IDF 向量 | 嵌入模型 (本地或云端) |
| <strong>向量存储</strong> | 无需 | SQLite (单个 `.db` 文件) | FAISS、Chroma、Azure AI Search 等 |
| <strong>分块</strong> | 手动 | 固定大小滑动窗口 (~200 个 token，重叠 25 个 token) | 语义分块或递归分块 |
| <strong>内存中的模型</strong> | 1 (LLM) | 1 (LLM) | 2+ (嵌入模型 + LLM) |
| <strong>检索延迟</strong> | ~5 毫秒 | ~1 毫秒 | ~100–500 毫秒 |
| <strong>规模</strong> | 5 个文档 | 数百个文档 | 数百万个文档 |

你在这里学到的模式 (检索、增强、生成) 在任何规模下都相同。检索方法会改进，但整体架构保持不变。中间一列展示了通过轻量级技术在设备上可以实现的效果；这通常是本地应用的理想选择，因为它以牺牲云端规模为代价，换来了隐私、离线能力，以及对外部服务的零延迟访问。

---

## 要点总结

| 概念 | 你学到的内容 |
|---------|------------------|
| RAG 模式 | 检索 + 增强 + 生成：为模型提供正确的上下文，它就能回答有关你数据的问题 |
| 设备端 | 所有操作都在本地运行，无需云端 API 或向量数据库订阅 |
| 依据约束指令 | 系统提示词约束对于防止幻觉至关重要 |
| 关键词重叠 | 简单而有效的检索起点 |
| TF-IDF + SQLite | 一种轻量级升级方案，无需嵌入模型即可将检索延迟保持在 1 毫秒以内 |
| 内存中仅运行一个模型 | 在硬件资源受限时，避免与 LLM 同时加载嵌入模型 |
| 分块大小 | 约 200 个 token 并采用重叠分块，可兼顾检索精度和上下文窗口效率 |
| 边缘/精简模式 | 对于资源极其受限的设备，减少分块数量并缩短提示词 |
| 通用模式 | 相同的 RAG 架构适用于任何数据源：文档、数据库、API 或维基 |

> **想看看完整的设备端 RAG 应用?** 请查看 [Gas Field Local RAG](https://github.com/leestott/local-rag)，这是一个采用 Foundry Local 和 Phi-3.5 Mini 构建的、面向生产环境的离线 RAG 智能体。它使用真实世界的文档集演示了这些优化模式。

---

## 后续步骤

继续阅读 [第 5 部分：构建 AI 智能体](part5-single-agents.md) ，了解如何使用 Microsoft Agent Framework，通过角色设定、指令和多轮对话来构建智能体。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->