# 编码代理说明

此文件为 AI 编码代理提供背景信息 (GitHub Copilot、Copilot Workspace、Codex 等) 在此代码库中工作时。

## 项目概述

这是一个 <strong>动手实践工作坊</strong> 用于构建 AI 应用，使用 [Foundry Local](https://foundrylocal.ai) ——一个轻量级运行时，可在设备本地下载、管理和提供语言模型服务，并通过兼容 OpenAI 的 API 进行访问。工作坊包含循序渐进的实验指南，以及 Python、JavaScript 和 C 语言的可运行代码示例#.

## 代码库结构

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## 语言与框架详情

### Python
- **位置:** `python/`, `zava-creative-writer-local/src/api/`
- **依赖项:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **关键包:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **工作坊支持的版本范围:** Python 3.11–3.14 (Agent Framework 连接器要求)
- **运行:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **位置:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **依赖项:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **关键包:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** 两个 JavaScript 清单都固定使用 `foundry-local-sdk` 2.5.0.
- **模块系统:** ES 模块 (`.mjs` 文件、 `"type": "module"`)
- **最低版本:** Node.js 22+
- **运行:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **位置:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **项目文件:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **关键包:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **目标:** .NET 10.0 (条件 TFM： `net10.0-windows10.0.26100` 在 Windows 上， `net10.0` 在其他平台上)
- **运行:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## 编码规范

### 通用规范
- 所有代码示例都是 <strong>独立的单文件示例</strong> ——不使用共享实用程序库或抽象层。
- 安装各自的依赖项后，每个示例都可以独立运行。
- API 密钥使用明显虚构的占位符，例如 `"foundry-local"` 或 `"not-required"`.
- 在运行时发现动态本地服务 URL (`manager.urls[0]` 在 Python 和 JavaScript 中)，然后追加 `/v1` 以供 OpenAI 客户端使用。
- Foundry Local SDK 负责启动服务并发现端点；优先采用 SDK 模式，而不是硬编码端口。

### Python
- 使用 `openai` SDK 与 `OpenAI(base_url=..., api_key="not-required")`.
- 初始化 `FoundryLocalManager` 使用 `Configuration` 从 `foundry_local_sdk`，然后使用 `FoundryLocalManager.instance` 管理 SDK 的生命周期。
- 流式处理：迭代 `stream` 对象，使用 `for chunk in stream:`.
- 示例文件中不添加类型注解 (让示例对工作坊学员而言简洁易懂).

### JavaScript
- ES 模块语法： `import ... from "..."`.
- 使用以下方式创建管理器 `FoundryLocalManager.create({ appName })`，然后通过以下方式获取并加载模型 `manager.catalog`.
- 对于原生聊天，使用 `ChatSession`, `Request` 和 `Item`；使用以下方式消费 `processStreamingRequest()` 以及 `for await` 并释放会话和管理器。
- Whisper 示例使用 `AudioSession` 和 `Item.audioFromUri()`；检查返回的 `speechResult` 文本。
- 对于兼容 OpenAI 的 HTTP 示例，启动 Web 服务并使用 `OpenAI` 从 `"openai"` 配合发现的 URL。
- 顶层 `await` 在整个项目中均有使用。

### C#
- 已启用可空引用类型、隐式 using 和 .NET 10。
- 使用 `FoundryLocalManager.CreateAsync()` 和 `manager.StartWebServiceAsync()` 管理 SDK 的生命周期。
- 流式处理： `CompleteChatStreaming()` 与 `foreach (var update in completionUpdates)`.
- 主 `csharp/Program.cs` 是一个 CLI 路由器，用于分派到静态 `RunAsync()` 方法。

### 工具调用
- 不同模型及其变体对工具调用的支持各不相同；请查看当前目录中的元数据。
- 工具架构遵循 OpenAI 函数调用 JSON 格式 (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- 对话采用多轮模式：用户 → 助手 (tool_calls) → 工具 (结果) → 助手 (最终答复).
- 工具结果消息中的 `tool_call_id` 必须与 `id` 模型工具调用中的一致。
- 示例使用兼容 OpenAI 的客户端；C# 使用以下方式定义工具 `ChatTool.CreateFunctionTool()`.

### 原生 SDK 客户端
- JavaScript SDK 2.5.0 支持原生 `ChatSession` 和 `AudioSession`。其旧版直接 `ChatClient` 和 `AudioClient` 已弃用； `completeStreamingChat()` 返回一个异步可迭代对象。
- JavaScript 工具调用示例仍使用兼容 OpenAI 的 HTTP，因为直接 `ChatClient` 消息验证会拒绝内容为空的助手工具调用。
- 原生 API 会因 SDK 版本而异；请使用 [当前 SDK 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 中适用于已安装包的示例。

### 推理模型
- 推理标记因模型而异。解析前请查阅所选模型的文档。

## 实验指南

实验文件位于 `labs/` ，采用 Markdown 格式，并遵循统一的结构：
- 徽标标题图片
- 标题和目标说明框
- 概述、学习目标、先决条件
- 包含图表的概念讲解章节
- 带有代码块和预期输出的编号练习
- 摘要表、关键要点、延伸阅读
- 指向下一部分的导航链接

编辑实验内容时：
- 保持现有的 Markdown 格式风格和章节层级。
- 代码块必须注明语言 (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- 如果操作系统会影响 shell 命令，请同时提供 bash 和 PowerShell 版本。
- 使用 `> **Note:**`, `> **Tip:**`，以及 `> **Troubleshooting:**` 提示框样式。
- 表格使用 `| Header | Header |` 管道符格式。

## 构建与测试命令

| 操作 | 命令 |
|--------|---------|
| **Python 示例** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS 示例** | `cd javascript && npm install && node <script>.mjs` |
| **C# 示例** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (Web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (Web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| <strong>生成图表</strong> | `npx mmdc -i <input>.mmd -o <output>.svg` (需要 root 权限 `npm install`) |

## 外部依赖项

- **Foundry Local CLI** 用于 CLI 练习 (`winget install Microsoft.FoundryLocal` 或 `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK 的可选 **Foundry Local Web 服务** 会在动态端口上提供兼容 OpenAI 的 REST API。
- 运行任何示例都不需要云服务、API 密钥或 Azure 订阅。
- 第 10 部分 (自定义模型) 还需要 `onnxruntime-genai` 并从 Hugging Face 下载模型权重。

## 不应提交到代码库的文件

该 `.gitignore` 应排除 (大多数情况下也会排除):
- `.venv/` ——Python 虚拟环境
- `node_modules/` ——npm 依赖项
- `models/` ——编译生成的 ONNX 模型输出 (第 10 部分生成的大型二进制文件)
- `cache_dir/` ——Hugging Face 模型下载缓存
- `.olive-cache/` ——Microsoft Olive 工作目录
- `samples/audio/*.wav` ——生成的音频示例 (可通过以下方式重新生成 `python samples/audio/generate_samples.py`)
- 标准 Python 构建产物 (`__pycache__/`, `*.egg-info/`, `dist/`等。)

## 许可证

MIT——参见 `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->