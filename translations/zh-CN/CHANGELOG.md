# 变更日志 — Foundry Local Workshop

下文记录了本 Workshop 的所有重要变更。

---

## 未发布 — SDK 和 Workshop 更新

### 变更
- 将 Python、JavaScript 和 C# 示例及 Zava 后端迁移到当前 Foundry Local SDK API，包括 Python Agent Framework 连接器和原生音频会话。
- 将 Workshop 的先决条件更新为 Python 3.11–3.14、Node.js 22+ 和 .NET 10，并使 JavaScript 包的引擎要求保持一致。
- 更新了英文实验指南和 README，以反映当前 CLI 命令、模型能力发现、SDK 生命周期和自定义模型注册。
- 明确指出哪些历史已知问题仍需使用当前 SDK 版本和硬件进行验证。
- 新增验证报告，并恢复引导式 SDK 和智能体练习。
- 使 NPU 验证脚本不再依赖特定的检出目录和硬件说明。
- 主 C# 项目采用 Agent Framework 1.28.0，并在单智能体实验中注明该版本。
- 将 JavaScript SDK 更新至 2.5.0，并使用原生会话进行聊天和转录。

### 修复
- 在所有评估示例中以一致方式处理意外的评判器响应，不再臆造默认分数。
- 将不可用的 Olive recipes 链接替换为可访问的 Olive 文档链接。
- 修正 JavaScript Web 服务器指向共享 Zava UI 的路径。
- 上游锚点变更后，更新了平台信息链接。
- 忽略新生成的示例 WAV 文件和本地环境文件变体。
- 将缺失或为空的生成音频文件报告为错误，并单独统计现有文件。
- 修复 Python 示例和 capstone 中的 lint 问题。
- 确保 Python capstone 修订和最终评估事件正确采用 NDJSON 格式。
- 拒绝无效的 capstone 编辑器决策，而不将其视为接受。
- 在 JavaScript 和 C# 转录示例中，保留含有扩展或额外 RIFF 块的 WAV 文件中的 PCM 音频。
- 修正示例音频指南的部分编号、时长和生成说明。

---

## 2026-03-11 — 第 12 和 13 部分、Web UI、Whisper 重写、WinML/QNN 修复和验证

### 新增
- **第 12 部分：为 Zava Creative Writer 构建 Web UI** — 新实验指南 (`labs/part12-zava-ui.md`) 包含 NDJSON 流式传输、浏览器 `ReadableStream`、实时智能体状态徽章以及文章文本实时流式传输相关练习
- **第 13 部分：Workshop 完成** — 新总结实验 (`labs/part13-workshop-complete.md`) 回顾全部 12 个部分，并提供后续创意和资源链接
- **Zava UI 前端:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — 共享的原生 HTML/CSS/JS 浏览器界面，供所有三个后端使用
- **JavaScript HTTP 服务器:** `zava-creative-writer-local/src/javascript/server.mjs` — 新增 Express 风格 HTTP 服务器，将编排器封装起来以供浏览器访问
- **C# ASP.NET Core 后端:** `zava-creative-writer-local/src/csharp-web/Program.cs` 以及 `ZavaCreativeWriterWeb.csproj` — 新增最小 API 项目，用于提供 UI 并流式传输 NDJSON
- **音频样本生成器:** `samples/audio/generate_samples.py` — 离线 TTS 脚本，使用 `pyttsx3` 生成以 Zava 为主题的 WAV 文件，供第 9 部分使用
- **音频样本:** `samples/audio/zava-full-project-walkthrough.wav` — 新增较长的音频样本，用于转录测试
- **验证脚本:** `validate-npu-workaround.ps1` — 自动化 PowerShell 脚本，用于验证 NPU/QNN 变通方案在所有 C# 示例中的适用情况
- **Mermaid 图表 SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML 跨平台支持:** 所有 3 个 C# `.csproj` 文件 (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) 现已使用有条件的 TFM 和互斥的包引用来支持跨平台。在 Windows 上： `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (包含 QNN EP 插件的超集)。在非 Windows 系统上： `net9.0` TFM + `Microsoft.AI.Foundry.Local` (基础 SDK)。Zava 项目中的硬编码 `win-arm64` RID 已替换为自动检测。针对一个引用已损坏 win-arm64 的 `Microsoft.ML.OnnxRuntime.Gpu.Linux` ，采用了传递依赖变通方案，排除其原生资源。此前所有 7 个 C/文件中的 try-catch NPU 变通方案现已移除。# 文件

### 变更
- **第 9 部分 (Whisper):** 大幅重写 — JavaScript 现使用 SDK 内置的 `AudioClient` (`model.createAudioClient()`) 而非手动进行 ONNX Runtime 推理；更新了架构说明、比较表和管线图，以反映 JS/C# `AudioClient` 方案与 Python ONNX Runtime 方案之间的区别
- **第 11 部分:** 更新了导航链接 (现在指向第 12 部分)；新增了工具调用流程和时序的渲染 SVG 图
- **第 10 部分:** 更新了导航，使其跳转至第 12 部分，而不是在此结束 Workshop
- **Python Whisper (`foundry-local-whisper.py`):** 扩充了更多音频样本，并改进了错误处理
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** 重写为使用 `model.createAudioClient()` 并搭配 `audioClient.transcribe()` ，而不再使用手动的 ONNX Runtime 会话
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** 更新为在提供 API 的同时提供静态 UI 文件
- **Zava C# 控制台 (`zava-creative-writer-local/src/csharp/Program.cs`):** 移除了 NPU 变通方案 (现由 WinML 包处理)
- **README.md:** 新增第 12 部分章节，其中包含代码示例表和后端新增内容；新增第 13 部分章节；更新学习目标和项目结构
- **KNOWN-ISSUES.md:** 移除了已解决的问题 #7 (C# SDK NPU 模型变体 — 现由 WinML 包处理)。将其余问题重新编号为 #1–#6。使用 .NET SDK 10.0.104 更新环境详细信息
- **AGENTS.md:** 使用新增内容更新了项目结构树 `zava-creative-writer-local` 条目 (`ui/`, `csharp-web/`, `server.mjs`)；更新了 C# 关键包和有条件 TFM 的详细信息
- **实验/part2-foundry-local-sdk.md:** 已更新 `.csproj` 示例，展示包含有条件 TFM、互斥包引用和说明性注释的完整跨平台模式

### 已验证
- 所有 3 个 C# 项目 (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) 均可在 Windows ARM64 上成功构建
- 聊天示例 (`dotnet run chat`)：模型通过 WinML 加载为 `phi-3.5-mini-instruct-qnn-npu:1` QNN — NPU 变体直接加载，不回退到 CPU/智能体示例
- ：端到端运行多轮对话，退出代码为 0 (`dotnet run agent`)在 .NET SDK 9.0.312 上使用 Foundry Local CLI v0.8.117 和 SDK v0.9.0
- Foundry Local CLI v0.8.117 和 SDK v0.9.0（.NET SDK 9.0.312）

---

## 2026-03-11 — 代码修复、模型清理、Mermaid 图表和验证

### 修复
- **全部 21 个代码示例 (7 个 Python、7 个 JavaScript、7 个 C#):** 新增 `model.unload()` / `unload_model()` / `model.UnloadAsync()` 退出时清理，以解决 OGA 内存泄漏警告 (已知问题 #4)
- **csharp/WhisperTranscription.cs:** 将脆弱的 `AppContext.BaseDirectory` 相对路径替换为 `FindSamplesDirectory()` 向上遍历目录以查找 `samples/audio` ，确保其可靠运行 (已知问题 #7)
- **csharp/csharp.csproj:** 将硬编码的 `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` 替换为使用 `$(NETCoreSdkRuntimeIdentifier)` 的自动检测回退方案，因此 `dotnet run` 无需 `-r` 标志即可在任何平台上运行 ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### 变更
- **第 8 部分:** 将由评估驱动的迭代循环从 ASCII 框图转换为渲染后的 SVG 图像
- **第 10 部分:** 将编译管线图从 ASCII 箭头转换为渲染后的 SVG 图像
- **第 11 部分:** 将工具调用流程和时序图转换为渲染后的 SVG 图像
- **第 10 部分:** 将“Workshop 完成”!部分移至第 11 部分 (最后一个实验)；替换为“后续步骤”链接
- **KNOWN-ISSUES.md:** 针对 CLI v0.8.117 对所有问题进行了全面重新验证。已移除已解决的问题：OGA 内存泄漏 (已添加清理)、Whisper 路径 (FindSamplesDirectory)、HTTP 500 持续推理 (无法复现、 [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice 限制 (现已支持 `"required"` 以及针对 qwen2.5-0.5b 的特定函数目标定位)。更新了 JS Whisper 问题 — 现所有文件均返回空/二进制输出 (这是 v0.9.x 中的回归问题，严重性已提升至“重大”)。已更新 #4 个 C# RID，采用自动检测变通方案，并添加 [#497](https://github.com/microsoft/Foundry-Local/issues/497) 链接。仍有 7 个未解决问题。
- **javascript/foundry-local-whisper.mjs:** 修正清理变量名称 (`whisperModel` → `model`)

### 已验证
- Python： `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — 运行成功并完成清理
- JavaScript： `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — 运行成功并完成清理
- C#: `dotnet build` 成功，0 个警告，0 个错误 (net9.0 目标)
- 全部 7 个 Python 文件均通过 `py_compile` 语法检查
- 全部 7 个 JavaScript 文件均通过 `node --check` 语法验证

---

## 2026-03-10 — 第 11 部分：工具调用、SDK API 扩展和模型覆盖

### 新增
- **第 11 部分：使用本地模型进行工具调用** — 新实验指南 (`labs/part11-tool-calling.md`) 包含 8 个练习，涵盖工具架构、多轮流程、多次工具调用、自定义工具、ChatClient 工具调用以及 `tool_choice`
- **Python 示例:** `python/foundry-local-tool-calling.py` — 使用 `get_weather`/`get_population` 工具，通过 OpenAI SDK 进行工具调用
- **JavaScript 示例:** `javascript/foundry-local-tool-calling.mjs` — 使用 SDK 的原生 `ChatClient` (`model.createChatClient()`)
- **C# 示例:** `csharp/ToolCalling.cs` — 使用 `ChatTool.CreateFunctionTool()` 和 OpenAI C# SDK 进行工具调用
- **第 2 部分，练习 7:** 原生 `ChatClient` — `model.createChatClient()` (JS) 和 `model.GetChatClientAsync()` (C#) 作为 OpenAI SDK 的替代方案
- **第 2 部分，练习 8:** 模型变体和硬件选择 — `selectVariant()`, `variants`、NPU 变体表 (7 个模型)
- **第 2 部分，练习 9:** 模型升级和目录更新 — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **第 2 部分，练习 10:** 推理模型 — `phi-4-mini-reasoning` 配合 `<think>` 标签解析示例
- **第 3 部分，练习 4:** `createChatClient` 作为 OpenAI SDK 的替代方案，并附有流式传输回调模式文档
- **AGENTS.md:** 新增工具调用、ChatClient 和推理模型编码规范

### 变更
- **第 1 部分:** 扩展模型目录 — 新增 phi-4-mini-reasoning、gpt-oss-20b、phi-4、qwen2.5-7b、qwen2.5-coder-7b、whisper-large-v3-turbo
- **第 2 部分:** 扩展 API 参考表 — 新增 `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **第 2 部分:** 将练习 7–9 重新编号为 10–13，以便加入新练习
- **第 3 部分:** 更新“关键要点”表，加入原生 ChatClient
- **README.md:** 新增第 11 部分章节和代码示例表；新增学习目标 #11；更新项目结构树
- **csharp/Program.cs:** 新增 `toolcall` 分支到 CLI 路由器，并更新帮助文本

---

## 2026-03-09 — SDK v0.9.0 更新、英式英语和验证

### 变更
- **所有代码示例 (Python、JavaScript、C#):** 已更新为 Foundry Local SDK v0.9.0 API — 修复了 `await catalog.getModel()` (缺失的 `await`)，更新了 `FoundryLocalManager` init 模式，并修复了端点发现
- **所有实验指南 (第 1–10 部分):** 已转换为英式英语 (例如 colour、catalogue、optimised 等。)
- **所有实验指南:** 更新 SDK 代码示例，使其与 v0.9.0 API 范围一致
- **所有实验指南:** 更新 API 参考表和练习代码块
- **JavaScript 关键修复:** 添加缺失的 `await` 上 `catalog.getModel()` — 返回了一个 `Promise` 而不是一个 `Model` 对象，导致下游静默失败

### 已验证
- 所有 Python 示例均可针对 Foundry Local 服务成功运行
- 所有 JavaScript 示例均可成功运行 (Node.js 18+)
- C# 项目可在 .NET 9.0 上构建并运行 (与 net8.0 SDK 程序集向前兼容)
- 已修改并验证工作坊中的 29 个文件

---

## 文件索引

| 文件 | 最后更新 | 说明 |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | 扩展模型目录 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | 新增练习 7–10，扩展 API 表 |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | 新增练习 4 (ChatClient)，更新了要点 |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + 英式英语 |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + 英式英语 |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + 英式英语 |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + 英式英语 |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid 图表 |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + 英式英语 |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid 图表，将“工作坊完成”移至第 11 部分 |
| `labs/part11-tool-calling.md` | 2026-03-11 | 新增实验、Mermaid 图表、“工作坊完成”部分 |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | 新增：工具调用示例 |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | 新增：工具调用示例 |
| `csharp/ToolCalling.cs` | 2026-03-10 | 新增：工具调用示例 |
| `csharp/Program.cs` | 2026-03-10 | 添加了 `toolcall` CLI 命令 |
| `README.md` | 2026-03-10 | 第 11 部分、项目结构 |
| `AGENTS.md` | 2026-03-10 | 工具调用 + ChatClient 惯例 |
| `KNOWN-ISSUES.md` | 2026-03-11 | 移除了已解决的问题 #7 个，仍有 6 个未解决问题 |
| `csharp/csharp.csproj` | 2026-03-11 | 跨平台 TFM、WinML/基础 SDK 条件引用 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | 跨平台 TFM，自动检测 RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | 跨平台 TFM，自动检测 RID |
| `csharp/BasicChat.cs` | 2026-03-11 | 移除了 NPU 的 try/catch 变通方案 |
| `csharp/SingleAgent.cs` | 2026-03-11 | 移除了 NPU 的 try/catch 变通方案 |
| `csharp/MultiAgent.cs` | 2026-03-11 | 移除了 NPU 的 try/catch 变通方案 |
| `csharp/RagPipeline.cs` | 2026-03-11 | 移除了 NPU 的 try/catch 变通方案 |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | 移除了 NPU 的 try/catch 变通方案 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | 跨平台 .csproj 示例 |
| `AGENTS.md` | 2026-03-11 | 更新了 C# 包和 TFM 详情 |
| `CHANGELOG.md` | 2026-03-11 | 此文件 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->