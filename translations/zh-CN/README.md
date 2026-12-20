<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local 工作坊 - 在设备上构建 AI 应用

动手工作坊：在自己的计算机上运行语言模型，并使用 [Foundry Local](https://foundrylocal.ai) 和 [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **什么是 Foundry Local?** Foundry Local 是一款轻量级运行时，可让你完全在自己的硬件上下载、管理和提供语言模型。它提供 **兼容 OpenAI 的 API** 因此，任何支持 OpenAI 的工具或 SDK 都可以连接，无需云帐户。

### 🌐 多语言支持

#### 通过 GitHub Action 支持 (自动更新，始终保持最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯语](../ar/README.md) | [孟加拉语](../bn/README.md) | [保加利亚语](../bg/README.md) | [缅甸语 (缅甸语)](../my/README.md) | [中文 (简体)](./README.md) | [中文 (繁体，香港)](../zh-HK/README.md) | [中文 (繁体，澳门)](../zh-MO/README.md) | [中文 (繁体，台湾)](../zh-TW/README.md) | [克罗地亚语](../hr/README.md) | [捷克语](../cs/README.md) | [丹麦语](../da/README.md) | [荷兰语](../nl/README.md) | [爱沙尼亚语](../et/README.md) | [芬兰语](../fi/README.md) | [法语](../fr/README.md) | [德语](../de/README.md) | [希腊语](../el/README.md) | [希伯来语](../he/README.md) | [印地语](../hi/README.md) | [匈牙利语](../hu/README.md) | [印度尼西亚语](../id/README.md) | [意大利语](../it/README.md) | [日语](../ja/README.md) | [卡纳达语](../kn/README.md) | [高棉语](../km/README.md) | [韩语](../ko/README.md) | [立陶宛语](../lt/README.md) | [马来语](../ms/README.md) | [马拉雅拉姆语](../ml/README.md) | [马拉地语](../mr/README.md) | [尼泊尔语](../ne/README.md) | [尼日利亚皮钦语](../pcm/README.md) | [挪威语](../no/README.md) | [波斯语 (波斯语)](../fa/README.md) | [波兰语](../pl/README.md) | [葡萄牙语 (巴西)](../pt-BR/README.md) | [葡萄牙语 (葡萄牙)](../pt-PT/README.md) | [旁遮普语 (古木基文)](../pa/README.md) | [罗马尼亚语](../ro/README.md) | [俄语](../ru/README.md) | [塞尔维亚语 (西里尔字母)](../sr/README.md) | [斯洛伐克语](../sk/README.md) | [斯洛文尼亚语](../sl/README.md) | [西班牙语](../es/README.md) | [斯瓦希里语](../sw/README.md) | [瑞典语](../sv/README.md) | [他加禄语 (菲律宾语)](../tl/README.md) | [泰米尔语](../ta/README.md) | [泰卢固语](../te/README.md) | [泰语](../th/README.md) | [土耳其语](../tr/README.md) | [乌克兰语](../uk/README.md) | [乌尔都语](../ur/README.md) | [越南语](../vi/README.md)

> **更愿意在本地克隆?**
>
> 此存储库包含 50 多种语言的翻译，会显著增加下载大小。若要克隆时不包含翻译，请使用稀疏检出：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 这样你就能获得完成课程所需的一切，同时大幅缩短下载时间。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## 学习目标

完成本工作坊后，你将能够：

| # | 目标 |
|---|-----------|
| 1 | 安装 Foundry Local，并使用 CLI 管理模型 |
| 2 | 掌握 Foundry Local SDK API，以编程方式管理模型 |
| 3 | 使用 Python、JavaScript 和 C 连接本地推理服务器# SDK |
| 4 | 构建检索增强生成 (RAG) 管道，让回答以你自己的数据为依据 |
| 5 | 创建具有持久指令和角色设定的 AI 智能体 |
| 6 | 通过反馈循环编排多智能体工作流 |
| 7 | 探索生产级综合应用——Zava Creative Writer |
| 8 | 使用黄金数据集和 LLM 评审评分构建评估框架 |
| 9 | 使用 Whisper 转录音频——通过 Foundry Local SDK 在设备上进行语音转文本 |
| 10 | 使用 ONNX Runtime GenAI 和 Foundry Local 编译并运行自定义模型或 Hugging Face 模型 |
| 11 | 使用工具调用模式让本地模型调用外部函数 |
| 12 | 为 Zava Creative Writer 构建基于浏览器的 UI，并实现实时流式传输 |

---

## 先决条件

| 要求 | 详细信息 |
|-------------|---------|
| <strong>硬件</strong> | 具体要求因模型和执行提供程序而异；请为所选变体预留足够的内存和磁盘空间。 |
| <strong>操作系统</strong> | Windows、Apple 芯片版 macOS 或受支持的 Linux。请参阅 [受支持的平台](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | 通过以下方式安装： `winget install Microsoft.FoundryLocal` (Windows) 或 `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)。有关安装详细信息，请参阅 [CLI 参考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) 和 [版本](https://github.com/microsoft/Foundry-Local/releases) 。 |
| <strong>语言运行时</strong> | **Python 3.11–3.14**, **.NET 10 SDK**, 或 **Node.js 22+**, 具体取决于你选择的学习方向 |
| **Git** | 用于克隆此存储库 |

---

## 开始使用

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| 语言 | 快速入门 |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## 工作坊内容

### 第 1 部分：开始使用 Foundry Local

**实验指南:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- 什么是 Foundry Local 及其工作原理
- 在 Windows 和 macOS 上安装 CLI
- 探索模型——列出、下载和运行模型
- 了解模型别名和动态端口

---

### 第 2 部分：深入了解 Foundry Local SDK

**实验指南:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- 在应用开发中，相比 CLI 使用 SDK 的优势
- Python、JavaScript 和 C 的当前 SDK 模式#
- 服务管理、目录浏览和模型生命周期 (下载、加载、卸载)
- 快速入门模式：Python `initialize()`、JavaScript `create()`、C# `CreateAsync()`
- 模型元数据、别名及依赖硬件的变体选择

---

### 第 3 部分：SDK 和 API

**实验指南:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- 从 Python、JavaScript 和 C 连接到 Foundry Local#
- 使用 Foundry Local SDK 以编程方式管理服务
- 通过兼容 OpenAI 的 API 流式传输聊天补全
- 各语言的 SDK 方法参考

**代码示例:**

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| Python | `python/foundry-local.py` | 基本流式聊天 |
| C# | `csharp/BasicChat.cs` | 使用 .NET 的流式聊天 |
| JavaScript | `javascript/foundry-local.mjs` | 使用 Node.js 的流式聊天 |

---

### 第 4 部分：检索增强生成 (RAG)

**实验指南:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- 什么是 RAG，以及它为何重要
- 构建内存知识库
- 通过关键词重叠检索并评分
- 编写基于依据的系统提示
- 在设备上运行完整的 RAG 管道

**代码示例:**

| 语言 | 文件 |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 第 5 部分：构建 AI 智能体

**实验指南:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- 什么是 AI 智能体 (与直接调用 LLM 相比)
- 模式和 Microsoft Agent Framework `ChatAgent` 模式和 Microsoft Agent Framework
- 系统指令、角色设定和多轮对话
- 结构化输出 (JSON) 智能体生成的

**代码示例:**

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | 使用 Agent Framework 的单智能体 |
| C# | `csharp/SingleAgent.cs` | 单智能体 (ChatAgent 模式) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | 单智能体 (ChatAgent 模式) |

---

### 第 6 部分：多智能体工作流

**实验指南:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- 多智能体管道：研究员 → 撰稿人 → 编辑
- 顺序编排和反馈循环
- 共享配置和结构化交接
- 设计自己的多智能体工作流

**代码示例:**

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | 三智能体管道 |
| C# | `csharp/MultiAgent.cs` | 三智能体管道 |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | 三智能体管道 |

---

### 第 7 部分：Zava Creative Writer——综合应用

**实验指南:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 采用生产级风格、包含 4 个专用智能体的多智能体应用
- 带有评估器驱动反馈循环的顺序管道
- 流式输出、产品目录搜索、结构化 JSON 交接
- Python 中的完整实现 (FastAPI)、JavaScript (Node.js CLI)和 C# (.NET 控制台)

**代码示例:**

| 语言 | 目录 | 说明 |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | 带编排器的 FastAPI Web 服务 |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI 应用程序 |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 控制台应用程序 |

---

### 第 8 部分：以评估为导向的开发

**实验指南:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- 使用黄金数据集为 AI 智能体构建系统化评估框架
- 基于规则的检查 (长度、关键词覆盖率、禁用词) + LLM 评审评分
- 并排比较提示变体，并汇总评分卡
- 将第 7 部分中的 Zava Editor 智能体模式扩展为离线测试套件
- Python、JavaScript 和 C# 学习方向

**代码示例:**

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | 评估框架 |
| C# | `csharp/AgentEvaluation.cs` | 评估框架 |
| JavaScript | `javascript/foundry-local-eval.mjs` | 评估框架 |

---

### 第 9 部分：使用 Whisper 进行语音转录

**实验指南:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- 使用本地运行的 OpenAI Whisper 进行语音转文本转录
- 以隐私为先的音频处理——音频绝不会离开你的设备
- Python、JavaScript 和 C# 学习方向；JavaScript 示例使用原生 `AudioSession`
- 包含 Zava 主题的示例音频文件，供动手练习

**代码示例:**

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper 语音转录 |
| C# | `csharp/WhisperTranscription.cs` | Whisper 语音转录 |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper 语音转录 |

> **注意:** 示例使用 Foundry Local SDK 下载并加载 Whisper 模型，然后使用原生音频会话或客户端进行转录。请查看目录，了解可用的 Whisper 别名。下载模型需要互联网连接；推理在本地运行。

---

### 第 10 部分：使用自定义模型或 Hugging Face 模型

**实验指南:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- 使用 ONNX Runtime GenAI 模型生成器，将 Hugging Face 模型编译为优化的 ONNX 格式
- 针对硬件进行编译 (CPU、NVIDIA GPU、DirectML、WebGPU) 和量化 (int4、fp16、bf16)
- 为 Foundry Local 创建聊天模板配置文件
- 将编译后的模型添加到 Foundry Local 缓存
- 通过 CLI、REST API 和 OpenAI SDK 运行自定义模型
- 参考示例：编译 Qwen/Qwen3-0.6B 端到端

---

### 第 11 部分：使用本地模型调用工具

**实验指南:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- 启用本地模型调用外部函数 (工具/函数调用)
- 使用 OpenAI 函数调用格式定义工具架构
- 处理多轮工具调用对话流程
- 在本地执行工具调用并将结果返回给模型
- 使用工具调用前检查模型功能
- 使用兼容 OpenAI 的客户端进行工具调用

**代码示例:**

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | 天气工具调用/人口统计工具 |
| C# | `csharp/ToolCalling.cs` | 使用 .NET 进行工具调用 |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | 使用 OpenAI 客户端进行工具调用 |

---

### 第 12 部分：为 Zava 创意写作助手构建 Web UI

**实验指南:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- 为 Zava 创意写作助手添加基于浏览器的前端
- 通过 Python 提供共享 UI (FastAPI)、JavaScript (Node.js HTTP)和 C# (ASP.NET Core)
- 使用 Fetch API 和 ReadableStream 在浏览器中处理流式 NDJSON
- 实时智能体状态徽章和文章文本流

**代码 (共享 UI):**

| 文件 | 说明 |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | 页面布局 |
| `zava-creative-writer-local/ui/style.css` | 样式 |
| `zava-creative-writer-local/ui/app.js` | 流读取器和 DOM 更新逻辑 |

**后端新增内容:**

| 语言 | 文件 | 说明 |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | 已更新为提供静态 UI |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | 包装协调器的新 HTTP 服务器 |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | 新的 ASP.NET Core Minimal API 项目 |

---

### 第 13 部分：研讨会完成

**实验指南:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- 总结你在全部 12 个部分中构建的内容
- 扩展应用的更多想法
- 资源和文档链接

---

## 项目结构

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## 资源

| 资源 | 链接 |
|----------|------|
| Foundry Local 网站 | [foundrylocal.ai](https://foundrylocal.ai) |
| 模型目录 | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| 入门指南 | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK 参考 | [Microsoft Learn - SDK 参考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## 许可证

本项目根据 [MIT 许可证](../../LICENSE).

---

**祝你构建愉快！ 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->