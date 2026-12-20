# 验证报告：SDK 与内容更新

## 范围与摘要

本报告涵盖英文源版本的 Foundry Local 工作坊、示例和部署资源。报告记录了已完成的检查以及无法验证的部分。不包括生成的翻译。

- 更新了 Python、JavaScript 和 C# SDK 示例及英文指南；未编辑生成的翻译。
- 在 Windows x64 上，多个 Python 示例使用缓存的小型模型运行。默认模型评估在三个轨道中均完成了两份包含五个案例的评分表；尽管工具调用成功，最终的 Python 和 JavaScript 工具调用回答仍不准确。
- Python 回归测试和基于 JavaScript 模拟对象的工具调用测试均通过。所有三个 C# 项目在为主项目选择 Agent Framework 1.28.0 后均通过严格构建。隔离运行的 JavaScript 测试使用缓存模型验证了 SDK、工具调用以及受限的 Zava 流水线。
- macOS、Windows ARM64/NPU、自定义模型转换、完整的默认模型覆盖范围以及完整的 Zava UI 流水线仍未验证。

## 测试环境

已观察到的实时运行使用 Windows x64，处理器为 Intel Core Ultra 9 285H，Foundry Local CLI 0.14.0、Python 3.13.14 和 Python SDK 2.5.0。Python Agent Framework 的版本为 `1.0.0b261106`，OpenAI Python SDK 的版本为 2.54.0。已安装的工作坊清单允许使用一定范围的版本；以上是实际测试的版本。

Python SDK 2.3.1 wheel（清单中规定的最低版本）声明了 Whisper 示例所用的音频导入项。这项静态检查并不能证明该示例能在这个较旧版本上运行。

JavaScript 检查使用了 Node.js 24.24.0 和 OpenAI JavaScript SDK 4.104.0。初始运行使用 Foundry Local JavaScript SDK 1.2.4。后续仅使用缓存的检查在会话临时目录中单独恢复 SDK 2.5.0、ONNX Runtime 1.32.0 和 ONNX Runtime GenAI 0.20.0。C# 构建检查使用了 .NET SDK 10.0.405。

较早的实时 Python 聊天测试在内存中覆盖了模型别名和缓存，以使用缓存的 `qwen2.5-0.5b` CPU 变体。示例文件仍默认使用文档中指定的别名。成功的 Whisper 测试使用了 `whisper-tiny`，而不是示例的默认值 `whisper-medium`；后续默认模型尝试记录如下。

C# 实时运行使用了主项目的会话本地副本，其依赖项与工作坊项目相同。该副本使用缓存的 `qwen2.5-0.5b` 或 `whisper-tiny` CPU 模型，跳过执行提供程序下载，并在缺少模型时失败而非下载模型。这些运行无法验证默认别名或未经修改的启动配置。

在该副本上， `dotnet run --no-build --project <copy> -- <command>` 成功退出，适用于 `chat`, `rag`, `agent`, `multi`, `toolcall` 和 `whisper` (使用 `samples/audio/zava-customer-inquiry.wav` 显式传入后通过)。 `eval` 命令在获得六条结果后因评估器 JSON 无效而停止。进程成功退出并不能证明回答质量。

C# 顶点项目控制台也在会话本地副本中进行了测试，使用缓存的小型模型，禁用下载和重试，并缩短提示词和令牌限制。流水线运行完成，但文章内容被截断，且包含不准确的说法。由于副本位于 Git 检出目录之外，因此构建时未包含 SourceLink 元数据；实际项目此前已通过严格构建。

JavaScript 实时运行使用了隔离副本和 `qwen2.5-0.5b`的本地副本。对于顶点项目，副本使用该 CPU 模型替代默认别名，要求模型已缓存，禁用下载和重试，并缩短提示词和令牌限制。Web 副本还使用了临时的环回端口。受限的 CLI 流水线使用 SDK 2.5.0 重复运行。这些运行无法证明默认模型行为、完整反馈循环或回答的整体质量。

## 清单

清单涵盖受跟踪的英文源文件，并列出针对性测试，而非全面的测试覆盖情况。最后提交日期指本分支。生成的翻译和已翻译图像不在范围内。

| 路径 | 类型 | 语言/运行时 | 依赖项文件 | 测试 | 最近提交 |
|---|---|---|---|---|---|
| `.gitignore` | 配置 | 多种 | — | N/A | 2026-03-10 |
| `AGENTS.md` | 文档 | Markdown/文本 | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | 文档 | Markdown/文本 | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | 文档 | Markdown/文本 | — | N/A | 2026-12-13 |
| `LICENSE` | 文档 | Markdown/文本 | — | N/A | 2026-03-06 |
| `README.md` | 文档 | Markdown/文本 | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | 文档 | Markdown/文本 | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | 示例 | .NET | `csharp/csharp.csproj` | 无 | 2026-12-13 |
| `csharp/BasicChat.cs` | 示例 | .NET | `csharp/csharp.csproj` | 无 | 2026-12-13 |
| `csharp/MultiAgent.cs` | 示例 | .NET | `csharp/csharp.csproj` | 无 | 2026-12-13 |
| `csharp/Program.cs` | 示例 | .NET | `csharp/csharp.csproj` | 无 | 2026-03-11 |
| `csharp/RagPipeline.cs` | 示例 | .NET | `csharp/csharp.csproj` | 无 | 2026-12-13 |
| `csharp/SingleAgent.cs` | 示例 | .NET | `csharp/csharp.csproj` | 无 | 2026-12-13 |
| `csharp/ToolCalling.cs` | 示例 | .NET | `csharp/csharp.csproj` | 无 | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | 示例 | .NET | `csharp/csharp.csproj` | 针对性 | 2026-12-13 |
| `csharp/csharp.csproj` | 配置 | .NET | `csharp/csharp.csproj` | 无 | 2026-12-13 |
| `images/custom-model-pipeline.svg` | 资源 | 图像 | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | 资源 | 图像 | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | 资源 | 图像 | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | 资源 | 图像 | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | 资源 | 图像 | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | 资源 | 图像 | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | 资源 | 图像 | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | 资源 | 图像 | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | 资源 | 图像 | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | 示例 | Node.js | `javascript/package.json` | 针对性 | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | 测试 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | 示例 | Node.js | `javascript/package.json` | 无 | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | 示例 | Node.js | `javascript/package.json` | 无 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | 示例 | Node.js | `javascript/package.json` | 针对性 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | 测试 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | 示例 | Node.js | `javascript/package.json` | 针对性 | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | 测试 | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | 示例 | Node.js | `javascript/package.json` | 无 | 2026-12-13 |
| `javascript/foundry-local.mjs` | 示例 | Node.js | `javascript/package.json` | 无 | 2026-12-13 |
| `javascript/package.json` | 配置 | Node.js | `javascript/package.json` | 无 | 2026-12-13 |
| `labs/part1-getting-started.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | 实验 | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | 实验 | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | 实验 | Markdown | — | N/A | 2026-12-13 |
| `package.json` | 配置 | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | 示例 | Python | `python/requirements.txt` | 针对性 | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | 示例 | Python | `python/requirements.txt` | 无 | 2026-12-13 |
| `python/foundry-local-rag.py` | 示例 | Python | `python/requirements.txt` | 无 | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | 示例 | Python | `python/requirements.txt` | 针对性 | 2026-12-13 |
| `python/foundry-local-whisper.py` | 示例 | Python | `python/requirements.txt` | 针对性 | 2026-12-13 |
| `python/foundry-local-with-agf.py` | 示例 | Python | `python/requirements.txt` | 无 | 2026-12-13 |
| `python/foundry-local.py` | 示例 | Python | `python/requirements.txt` | 无 | 2026-12-13 |
| `python/requirements.txt` | 配置 | Python | `python/requirements.txt` | 无 | 2026-12-13 |
| `python/tests/test_audio_generator.py` | 测试 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | 测试 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | 测试 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | 测试 | Python | `python/requirements.txt` | 不适用/不适用 | 2026-12-13 |
| `python/tests/test_whisper_response.py` | 测试 | Python | `python/requirements.txt` | 不适用/不适用 | 2026-12-13 |
| `python/tests/test_writer_stream.py` | 测试 | Python | `python/requirements.txt` | 不适用/不适用 | 2026-12-13 |
| `samples/audio/README.md` | 资源 | 音频/文档 | 参见音频 README | 否 | 2026-03-11 |
| `samples/audio/generate_samples.py` | 脚本 | Python | 参见音频 README | 重点 | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | 资源 | 音频/文档 | 参见音频 README | 否 | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | 资源 | 音频/文档 | 参见音频 README | 否 | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | 资源 | 音频/文档 | 参见音频 README | 否 | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | 资源 | 音频/文档 | 参见音频 README | 否 | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | 资源 | 音频/文档 | 参见音频 README | 否 | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | 资源 | 音频/文档 | 参见音频 README | 否 | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | 测试 | PowerShell | — | 不适用/不适用 | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | 测试 | .NET | `tests/WhisperChunkHarness.csproj` | 不适用/不适用 | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | 配置 | .NET | `csharp/csharp.csproj` | 不适用/不适用 | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | 测试 | Python | — | 不适用/不适用 | 2026-12-13 |
| `validate-npu-workaround.ps1` | 脚本 | PowerShell | — | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | 应用 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | 配置 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | 应用 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 配置 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | 应用 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 配置 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 重点 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | 配置 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 重点 | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | 应用 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 测试 | .NET | — | 不适用/不适用 | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | 测试 | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 不适用/不适用 | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | 测试 | Node.js | — | 不适用/不适用 | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | 测试 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 不适用/不适用 | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | 界面 | 浏览器 | — | 否 | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | 界面 | 浏览器 | — | 否 | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | 界面 | 浏览器 | — | 否 | 2026-03-11 |

未在检出内容中找到 `.github/` 目录、仓库 CI 工作流、Dependabot 配置、CodeQL 工作流， `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` 或 `CONTRIBUTING.md` 。未验证仓库设置和组织级安全功能。

## 实验到代码映射

| 部分 | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | CLI 练习 | CLI 练习 | CLI 练习 |
| 2–3：SDK 和聊天 | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4：RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5：单智能体 | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6：多智能体 | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7：Zava 综合项目 | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8：评估 | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9：Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10：自定义模型 | 实验命令和行内示例 | 实验命令和行内示例 | 实验命令和行内示例 |
| 11：工具调用 | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12：Web 界面 | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13：总结 | 总结 | 总结 | 总结 |

第 12 部分共用以下文件 `zava-creative-writer-local/ui/`。第 9 部分使用 `samples/audio/`。第 1、10 和 13 部分并非每种语言都有专用示例文件。映射的文件确实存在；此检查并不能证明每个代码片段都已执行。

## 按部分和开发轨道划分的结果

| 部分 | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | 在 Windows 上观察到 CLI 版本、目录和模型信息命令。未重新检查默认交互式模型运行。 | 同一 CLI。 | 同一 CLI。 |
| 2–3：SDK 和聊天 | 使用缓存的小型模型运行了 SDK 管理器、模型加载、动态发现的终结点和流式聊天。 | 缓存模式下的 SDK 2.5.0 原生聊天示例副本成功流式传回响应。该次运行未测试默认别名，且响应包含事实错误。 | 完成提供程序设置后，默认聊天示例成功运行。 |
| 4：RAG | 使用缓存的小型模型运行了示例。未对输出质量进行系统评分。 | 使用缓存模型运行了一个受限的 SDK 2.5.0 副本，但其中包含检索上下文中没有的安装详情。 | 完成提供程序设置后，默认 RAG 示例成功运行；未对依据检索内容生成的质量进行系统评分。 |
| 5–6：智能体 | 使用缓存的小型模型运行了单智能体和多智能体示例。观察到 Agent Framework 的完整响应和流式响应；一个两轮会话记住了第一轮提供的姓名。 | 使用缓存模型运行受限的 SDK 2.5.0 副本，完成了单智能体和多智能体调用；多智能体输出被截断。 | 完成提供程序设置后，默认单智能体和多智能体示例均已完成；未对输出质量进行系统评分。 |
| 7：Zava 综合项目 | 模拟智能体测试覆盖验收和两轮修订。未运行完整的实时 API 流程。 | 使用 SDK 2.5.0 的受限缓存模型 CLI 副本完成了研究、产品查询、撰写和编辑。未测试默认设置和修订。 | 受限的缓存模型控制台副本完成了该流程。文章被截断且包含不准确内容；默认设置和修订仍未验证。 |
| 8：评估 | 默认模型完成了两个包含五个用例的评分表。较早的一次小型模型运行因评判器输出无效，在七个结果后停止。 | 默认模型完成了两个包含五个用例的评分表。先前一次受限的小型模型运行因评判器输出无效，在一个结果后停止。 | 提供程序设置成功后，默认模型完成了两个包含五个用例的评分表。先前一次缓存模型运行因评判器输出无效，在六个结果后停止。 |
| 9：Whisper | 默认 `whisper-medium` 示例对全部六个 WAV 文件进行了分块处理并返回文本，但长篇转录有所遗漏。未评估完整转录的准确性。 | 默认 `whisper-medium` 示例对全部六个 WAV 文件进行了分块处理并返回文本，但长篇转录有所遗漏。未评估完整转录的准确性。 | 选择 CPU 的 `whisper-medium` 验证副本转录了下方比较中的全部六个文件。默认 CUDA 变体成功加载，但由于运行时依赖不可用，在第一个文件上转录失败。 |
| 10：自定义模型 | 未运行 Qwen3 转换、注册和推理。 | 未运行自定义模型推理。 | 未运行自定义模型推理。 |
| 11：工具调用 | 缓存模型请求了 `get_weather`；其最终回答却错误地声称发生了错误。 | 基于模拟的测试覆盖了工具结果对话和直接回答。使用缓存模型运行的 SDK 2.5.0 副本请求了 `get_weather`，但其最终回答却错误地声称发生了错误。 | 验证副本请求了 `get_weather`，但其最终回答却错误地声称发生了错误。 |
| 12：Web 界面 | 默认 FastAPI 运行在 Edge 中流式传输了有效的 NDJSON 和撰写文本，但十分钟内未到达编辑器。 | 默认 Web 运行在 Edge 中流式传输了有效的 NDJSON 和撰写文本，但十分钟内未到达编辑器。 | 默认 Web 运行在 Edge 中流式传输了有效的 NDJSON，并到达了编辑器要求修订的步骤。下一条编辑器响应无效，界面显示错误；但所有徽章仍保持 `done`。尚未验证是否能成功完成。 |

第 13 部分和其余未经修改的研讨会内容不在本次重点刷新审查范围内。“未运行”不代表通过。

### 其他默认模型检查

这些检查在启用了模型和执行提供程序下载的 Windows x64 上运行。它们不能证明其他平台或硬件上的结果。

| 领域 | 观察到的结果 |
|---|---|
| Python 聊天和 RAG | 文档中介绍的 `phi-3.5-mini` 聊天和 RAG 示例均生成了响应。重定向的聊天输出最初因 Windows 控制台编码问题而失败；设置 `PYTHONUTF8=1` 后，聊天得以完成。未对 RAG 响应质量进行系统评估。 |
| Python 工具调用 | 默认 `qwen2.5-0.5b` 示例请求了天气工具，但最终回答错误。仅更改提示词的会话本地副本请求了人口工具，并返回 880 万。重定向输出需要使用 UTF-8。 |
| Python 工具调用 / Qwen3 | 使用 `qwen3-0.6b` 进行的内存中副本分别针对各自提示词请求了天气和人口工具。两者最初都返回了空的最终回答。随后使用更新后的示例再次运行天气查询，显示了工具结果，但以明确的空回答错误退出。 |
| Python 工具调用 / Phi-4-mini | 使用……的内存副本 `phi-4-mini` 下载并加载了模型，但直接返回的是文本形式的 JSON 函数请求，而不是结构化工具调用。工具未执行。 |
| Python 智能体和 FastAPI | 初始默认启动在目录传输错误后失败，并报告找不到所选模型。这并不能证明这些别名不存在。随后重试 FastAPI，成功加载默认模型，并在无头 Edge 中提供共享 UI。文章请求返回 HTTP 200 和 789 条有效 NDJSON 记录，包括流式写作者文本；研究员和营销人员徽章达到 `done`，而写作者仍为 `running` ，编辑为 `waiting`。请求在十分钟内未完成，因此未能验证评估器反馈循环。 |
| Python Whisper | 首次默认 `whisper-medium` 运行在目录传输错误后失败。随后受保护的重试下载了模型，为全部六个 WAV 文件返回文本并成功退出；最长文件被拆分为九个块，但输出遗漏了大量内容。未评估完整转录的准确性。 |
| Python 评估 | 首次运行因内存压力而停止后，受保护的默认 `phi-3.5-mini` CPU 模型运行完成了两份各含五个用例的评分卡。基线综合得分为 0.95，专用得分为 0.97；模型评审器给出的十个答案均为 5/分。这些自动评分不能证明答案质量。 |
| JavaScript 聊天 | 默认 `phi-3.5-mini` 模型已下载并加载，但原生生成在为模型的 131,072-token 上下文分配键值缓存时失败。使用较小输出限制重试后生成了答案，但在并发检查几乎耗尽可用内存时，因未确认其退出状态而停止。另一次受保护的重试在可用内存低于安全阈值时停止。尚未验证该限制能否解决问题。 |
| JavaScript 评估 | 默认 `phi-3.5-mini` 模型完成了两份各含五个用例的评分卡。基线综合得分为 0.95，专用得分为 0.97；模型评审器给出的十个答案均为 5/分。这些自动评分不能证明答案质量。 |
| JavaScript 工具调用 | 默认 `qwen2.5-0.5b` 示例请求了天气工具并显示其模拟结果，但最终答案错误地声称发生了错误。 |
| JavaScript 工具调用 / Qwen3 | 仅将别名改为……的独立副本 `qwen3-0.6b` 请求了天气工具并显示结果，随后因新的显式空答案错误而退出。 |
| JavaScript 工具调用 / Phi-4-mini | 仅将别名改为……的独立副本 `phi-4-mini` 模型下载在八分钟内未完成，因此运行被停止。未测试工具调用。 |
| JavaScript Whisper | 默认示例使用了 `openai-whisper-medium-generic-cpu:4`，为全部六个 WAV 文件返回文本并成功退出。最长录音被拆分为九个块；输出有所遗漏，且未评估完整转录的准确性。 |
| JavaScript 网页 | 默认后端最初在目录传输错误后失败；重试后加载了默认 CPU 模型，并在无头 Edge 中提供共享 UI。文章请求返回 HTTP 200 和 724 条有效 NDJSON 记录，包括流式写作者文本；研究员和营销人员徽章达到 `done`，而写作者仍为 `running` ，编辑为 `waiting`。请求在十分钟内未完成，因此未能验证评估器反馈循环。 |
| C# 聊天、RAG 和智能体 | 初始聊天设置失败，因为 SDK 在 CUDA 提供程序下载失败后选择了 TensorRT RTX 模型。提供程序设置成功后，未修改的 `chat`, `rag`, `agent` 和 `multi` 命令成功完成，结果为 `phi-3.5-mini-instruct-trtrtx-gpu:2`。未对输出质量进行系统评分。 |
| C# 网页 | 首次运行在 CUDA 提供程序下载失败后选择了 TensorRT RTX 变体；模型加载因缺少 CUDA 库而失败。之后重试成功完成提供程序设置，并在无头 Edge 中提供 UI。文章请求返回 HTTP 200 和 3,016 条有效 NDJSON 记录。编辑器要求修改，于是重新运行了研究和写作，但随后编辑器的响应无效，UI 显示错误，而四个徽章仍全部保持 `done`. |
| C# 工具调用 | 后续一次运行中，执行提供程序设置报告成功，默认 `qwen2.5-0.5b` 已下载，但所选 OpenVINO NPU 变体因缺少一项实验性 ONNX Runtime 函数而无法加载。未能执行工具调用，也未生成最终答案。 |
| C# 评估 | 执行提供程序设置报告成功后，默认 `phi-3.5-mini-instruct-trtrtx-gpu:2` 模型完成了两份各含五个用例的评分卡。基线综合得分为 0.93，专用得分为 0.94；模型评审器给出的十个答案均为 5/分。这些自动评分不能证明答案质量。 |
| C# Whisper | 默认 `whisper-medium` 下载和 `openai-whisper-medium-cuda-gpu:3` 加载在提供程序设置后成功。转录在第一个 WAV 文件上失败：运行时报告 `nvrtc64_120_0.dll` 缺失，并出现 cuDNN Flash Attention 图错误。 |
| 第 10 部分构建器 | `onnxruntime-genai` 已安装 0.20.0，但构建器帮助命令因缺少 `onnx_ir` 而失败。从已配置的软件包源安装构建器先决条件时遇到了 TLS 超时和软件包完整性不匹配。之后的一次重试再次未通过完整性检查；没有绕过检查。可以访问 Hugging Face 模型配置，但未执行转换、缓存注册和推理。 |

### 第 9 部分长音频后续检查

最初的 Python 和 JavaScript 默认运行都遗漏了 `zava-full-project-walkthrough.wav` 中的大量内容，尽管打印出了最后一句话。另一次有界 Python SDK 2.5.0 检查使用了同一 `openai-whisper-medium-generic-cpu:4` 模型变体和英语选项，处理录音中 30–60 秒的片段。它只返回了 `the`。将同一时间段拆分为两个 15 秒请求后，返回内容更完整地覆盖了生成器参考文本中的措辞。这个单独片段不足以确定可靠的分块时长。

后续进行 A/B 运行前，比较将 <strong>有序词语召回率</strong> 定义为：小写 ASCII 字母数字词元的最长公共子序列长度，除以 `samples/audio/generate_samples.py`中的参考词元数量。这种方法忽略大小写和标点，但不会对口语数字或产品名称进行归一化；它衡量的是词语重合度，而非含义或事实准确性。将时长改为 15 秒，要求每条已完成轨道的六个文件未加权平均值至少提高 0.05，且任何文件的得分降幅不超过 0.02。这些是实用筛查标准，并非统计保证。

Python、JavaScript 和 C# 示例的会话本地副本在 Windows x64 上使用 SDK 2.5.0、英语和 `openai-whisper-medium-generic-cpu:4`，分别以 30 秒和 15 秒分块处理了六个已检入的 WAV 文件。副本使用会话本地模型缓存；C# 显式选择了 CPU 变体并跳过提供程序下载。15 秒批次在五分钟保护限制停止运行前处理到了最后一个文件；随后在新会话中使用相同模型和分块时长单独完成了该文件。三条轨道的四舍五入召回率得分相同：

| 录音 | 30 秒 | 15 秒 |
|---|---:|---:|
| 客户咨询 | 1.000 | 1.000 |
| 完整项目演示 | 0.717 | 0.752 |
| 产品评论 | 0.926 | 0.543 |
| 项目规划 | 0.876 | 0.570 |
| 支持电话 | 0.988 | 0.988 |
| 工作坊设置 | 0.940 | 0.933 |
| <strong>未加权平均值</strong> | **0.908** | **0.798** |

较短的分块提高了较长文件的得分，但使另外两个文件的得分显著下降，因此未通过预先声明的筛查标准，示例仍保留 30 秒分块。这些是在一个 CPU 变体上对每种设置各进行一次运行；C# 最后一个文件是单独运行的；这些结果不能证明普遍的一致性、准确性，也不能确定遗漏内容的原因。请将完整转录与录音进行核对。

### 第 8 部分重复比较

每条轨道都在同一台 Windows x64 机器上顺序运行了一次额外的默认模型评估，使用与上述已完成运行相同的数据集、提示变体、SDK 版本和模型变体。Python 和 JavaScript 使用 `Phi-3.5-mini-instruct-generic-cpu:2`；C# 使用 `phi-3.5-mini-instruct-trtrtx-gpu:2`。三次重复运行均已完成。

重复运行前，本次检查针对显示的四舍五入得分定义了实用筛查容差：综合得分绝对差异不超过 0.05；每条规则得分不超过 0.10；每个 1–5 评审分数不超过 1 分。综合得分阈值是五个百分点的筛查标准；规则得分阈值允许离散关键词覆盖率发生小幅变化；评审分数阈值允许一个序数级别的变动。这些是用于比较的选择，并非经过统计验证的界限或质量保证。

| 轨道 | 基线综合得分：首次 → 重复 | 专用综合得分：首次 → 重复 | 逐用例比较 |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | 全部十个规则得分、评审分数、关键词比例和长度/禁用词检查均未变化。 |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | 全部十个规则得分、评审分数、关键词比例和长度/禁用词检查均未变化。 |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | 十个规则得分中有七个发生变化；其中三个超过了 0.10 的单用例容差。全部十个评审分数仍为 5/分，长度检查未变化。有一项禁用词检查从失败变为通过。 |

对于 C#，发生变化的规则得分为：基线用例 2：0.87 → 1.00，3：0.93 → 0.87，4：0.87 → 1.00；专用用例 1：1.00 → 0.93，2：1.00 → 0.93，3：0.87 → 0.93，4：0.67 → 0.93。禁用词变化发生在专用用例 4 中。所有综合得分变化均在 0.05 筛查范围内；C# 的单用例差异超出了规则得分筛查标准，尽管汇总得分在范围内。示例未定义总体的逐用例通过阈值。

这些是每条轨道两次运行的观察结果，并不能证明普遍的可重复性或事实准确性。显示得分相同并不能证明模型响应完全相同。

## 检查和局限性

| 检查 | 结果 |
|---|---|
| `python -m unittest discover -s python/tests -v` | 15 项 Python 定向测试全部通过，包括工具结果输出和空答案处理、音频生成器错误处理、评审器解析、长 WAV 分块、写作者流清理以及编排器修订框定。 |
| 结业项目编辑器回归检查 | 两项 Python 测试、两项 JavaScript 测试和一个 C# 测试框架覆盖了已接受、已修订和格式错误的编辑器决策。Python 和 JavaScript 测试还覆盖了初始路径和修订路径上的错误事件。两个 C# 结业项目均在将警告视为错误的条件下成功构建。 |
| WAV 分块回归检查 | 九项已配置的跨轨道测试全部通过，包括六个已检入 WAV 文件的标头、标准和填充分块、逐字节 PCM 保留，以及 JavaScript 和 C#中的畸形输入拒绝。未配置测试框架时，仅运行 JavaScript 的测试通过了四项，并跳过五项跨轨道用例。 |
| Python 编译 | 全部 20 个受跟踪的英文源文件均使用隔离的短输出路径成功编译。 |
| Python 网页冒烟测试 | 使用模拟智能体时，FastAPI 测试客户端为一篇有两次修订的文章请求返回了匹配的共享 UI 文件和 30 条有效 NDJSON 记录。此测试未调用实时模型或浏览器。 |
| `node --test` 工具调用和评估测试 | 针对隔离安装的 SDK 2.5.0 运行的五项测试全部通过，包括新增的空答案回归测试；API 响应均为模拟结果。 |
| JavaScript 依赖项检查 | 两个 JavaScript 清单的临时安装均解析出了 SDK 2.5.0 及其声明的依赖约束。对两个解析后的依赖图进行的公告查询均未发现问题；公告源是否完整未知。未生成存储库锁文件。 |
| `node --check` | 全部 18 个 JavaScript 文件均通过语法检查。将匹配的原生负载恢复到临时目录后，隔离的 SDK 探测和选定的缓存模型运行均成功启动。 |
| JavaScript 网页冒烟测试 | 一个隔离副本在……的情况下启动，并使用了缓存模型。一个有界的 `node --no-warnings server.mjs` 返回了 200，并包含管线和部分写作者事件。修复路径问题后， `POST /api/article` 和 `GET /` 返回了 200，且与共享 UI 文件匹配；未再次发送 POST 请求。 `GET /app.js` 两个结业项目在更新构建依赖项后均已还原并构建成功。主项目使用 Agent Framework 1.28.0 和 OpenAI 2.15.0 还原并构建成功。1.29.0 曾被选为最新稳定版本，但无法从已配置的软件源获取 |
| `dotnet build -warnaserror` | ；其运行时行为未经验证。 (`NU1102`)均 |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | 根据当前源，命令未报告存在易受攻击的软件包。这并不能证明这些源包含完整的安全公告数据库。 |
| 主项目兼容性构建 | 使用第 2 部分目录、第 5 部分对话和第 6 部分标题片段创建的会话本地副本，使用 Agent Framework 1.28.0 构建。单独的测试框架针对该副本通过了 12 个评判器解析器用例。 |
| C# 无 RID 检查 | 在 Windows x64 上，移除 `RuntimeIdentifier` 属性后的会话本地项目副本以将警告视为错误的方式成功构建。随后它使用 SDK 2.5.0 运行了缓存模型聊天；ARM64 和 macOS 尚未验证。 |
| Ruff | Python 示例、测试、音频生成器和顶点 API 均通过 `ruff check` 修复九项问题后。 |
| 文档 | 对 Markdown 和 HTML 本地链接、图像引用及本地锚点的检查，在 136 个引用中未发现失败。修复平台链接后，58 个公共 URL 及其引用的锚点均成功响应。九个本地示例、三个 XML 命名空间标识符和一个软件包服务 URL 未纳入检查。该检查未涵盖所有 Markdown 链接格式，也未执行每个代码片段。 |
| 图像和音频资源 | 所有 18 张受跟踪图像均能解析为 SVG，或通过 PNG CRC 和图像流检查。所有六个受跟踪 WAV 文件的文件头均可读取。在 Windows 临时环境中，使用 pyttsx3 2.99 生成了六个 WAV 文件；更新后的脚本单独生成并检查了一个短 WAV 文件，并在第二次运行时正确跳过该文件。 |
| Mermaid CLI | 在临时环境中安装根清单并禁用脚本后，使用现有的本地 Edge 浏览器将一个小型测试图表渲染为 SVG。仓库中没有受跟踪的 `.mmd` 源文件。 |
| 生成的资源 | 刷新提交中未包含翻译文件、模型资源或生成的音频。 |
| NPU 验证脚本 | `tests/validate-npu-workaround.tests.ps1` 在 Windows PowerShell 和 PowerShell 7 中通过了模拟成功和失败用例。在 Windows x64 上，实际预检在运行示例前停止于 `NU1102` ，因此未能确认 NPU 执行。 |

首次未分块的 Python Whisper 请求截断了一段 34.9 秒的录音。使用分块后，一段 251.8 秒的录音处理到了最后一句。使用仅缓存 `whisper-tiny` 验证副本时，所有三个轨道均为全部六段捆绑录音返回了文本。这表明覆盖范围有所改善，但并非完整的转录质量或跨语言一致性测试。JavaScript 和 C# 现在会定位 RIFF 格式块和数据块；Python 使用标准 `wave` 解析器。

对于六文件检查，使用的命令是 `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` 和 `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`。这些副本使用捆绑的 WAV 目录和缓存的 CPU 模型，并拒绝下载模型；它们未测试默认 `whisper-medium` 配置。完整的 JavaScript 测试发现运行因另外两个测试缺少检出依赖项而受阻；针对 WAV 和编辑器的测试通过。

评估示例现在接受纯 JSON 分数，或非 JSON 文本中可明确识别的分数，并在缺少推理内容时发出提示。其他无效的评判器响应会停止运行，而不是生成默认分数。经审阅的实验沿用现有工作坊结构，并补充了有针对性的说明和注意事项，但并未一致满足面向初学者写作的完整清单要求——包括渐进式代码示例和章节导言。在宣称完全符合风格要求之前，还需进行更多教学法审查。

## 问题和拉取请求状态

2026-12-13 的只读查询返回三个未关闭问题、没有未关闭的拉取请求，且过去 90 天内没有已关闭的问题。三个未关闭问题均没有标签或受指派人； #7 已超过 60 天没有活动。以下建议不是 GitHub 操作。

| 问题 | 部分 / 语言 | 类别 | 严重性 | 状态 | 重复项 / 上游 | 建议操作 |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API 变更 | 高 | 已确认： `origin/main`报告中的 0.x 依赖项和导入仍然存在。刷新分支已迁移这些示例。 | — | 审查迁移后，再决定是否关闭。 |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | 安装 / Windows ARM64 | 硬件 / 安装程序 | 高 | 未能在 ARM64 上复现原始安装失败。执行 HEAD 请求时，报告中提到的发行资源返回了 HTTP 200。 | 与 #30 有关；尚未确认根本问题是否相同。 | 在处理该问题前，请求提供新的 ARM64 安装结果。 |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | 安装 / Windows x64 | 安装程序 | 高 | 原始截图显示 404。执行 HEAD 请求时，报告中提到的发行资源返回了 HTTP 200；未尝试重新安装。 | 与 #29 有关；架构不同。 | 在处理该问题前，请求提供新的 x64 安装结果。 |

| PR | 标题 | 类型 | CI | 冲突 | 风险 | 建议操作 |
|---|---|---|---|---|---|---|
| — | 未返回未关闭的拉取请求 | — | — | — | — | 无需操作。 |

未执行任何标签添加、评论、关闭或合并操作。以上问题状态只是一个快照，并非详尽复现。

## 内容和验证结果

| ID | 区域 | 发现 | 类别 | 严重性 | 处理结果 / 证据 | 关联问题 |
|---|---|---|---|---|---|---|
| C1 | 第 8 部分 / 所有轨道 | 评判器输出可能导致 Python 崩溃，或静默地产生默认分数。 | 示例故障 | 中 | 修复了解析逻辑，并添加了针对性的 Python 和 JavaScript 测试。默认模型运行和一次重复运行均在三个轨道中完成了两份评分表；此前的小型模型运行因评判器输出无效而停止。C# 在重复运行中出现了用例级差异；更广泛的可复现性尚未验证。 | — |
| C2 | 第 10 部分 | 链接指向的 Olive 配方仓库返回 HTTP 404。 | 链接失效 | 低 | 已将链接替换为可访问的 Olive 文档；当前 Microsoft Learn 指南仍链接到无法访问的仓库。向上游报告问题是一个备选方案，但尚未提交。 | — |
| C3 | NPU 验证脚本 | 脚本使用硬编码的本地检出路径，并断言历史设备、版本和执行结果。 | 脚本 | 中 | 已修复路径和报告逻辑，添加构建预检，并将日志指示标记为无法据此定论。实际 NPU 运行仍受阻。 | — |
| C4 | C# / 主项目 | 配置的软件包源中没有 Agent Framework 1.29.0。 | 依赖项可用性 | 高 | 选择了稳定版 1.28.0；实际项目已还原并构建，缓存模型副本也运行了 Agent Framework 的完整调用和流式调用。后续版本和默认模型运行仍未验证。 | — |
| C5 | JavaScript / 所有示例和顶点项目 | 禁用脚本的 SDK 安装不包含完整的本机运行时负载。 | 环境 / SDK 安装 | 高 | 已在临时环境中单独还原匹配的本机负载；SDK 2.5.0 启动成功，选定的缓存模型运行也成功。默认安装和其余示例仍未验证。 | — |
| C6 | 安装 / Windows | 有报告称 ARM64 和 x64 的安装程序返回 404。 | 模型 / 运行时安装 | 高 | 两个历史资源 URL 的 HEAD 请求均返回 HTTP 200；未重新测试软件包安装和 ARM64 执行。 | #29, #30 |
| C7 | 第 12 部分 / JavaScript | Web 服务器将共享 UI 解析到了 `src` 之下，而不是顶点项目根目录，因此静态请求返回 404。 | 应用故障 | 中 | 已修正 UI 相对路径；隔离运行的服务器返回了匹配的 HTML 和 JavaScript 文件。 | — |
| C8 | 第 9 部分 / 音频生成器 | 即使 WAV 文件缺失或为空，脚本仍报告成功完成。 | 脚本故障 | 中 | 现已对缺失或为空的输出抛出错误，失败时停止引擎，并添加了针对性测试。 | — |
| C9 | 第 9 部分 / JavaScript | 使用 SDK 1.2.4 和 2.5.0 时，短音频转录返回了可读文本，但未报告音频时长。 | SDK / API 行为 | 低 | 在考虑向上游报告之前，应先将时长元数据与当前 SDK 契约进行比较。 | — |
| C10 | 第 7 和第 12 部分 / Python | 修订通知采用元组形式，最终评估数组缺少行终止符，破坏了 NDJSON 分帧；最后一次修订的完成事件也被遗漏。 | 应用故障 | 中 | 已修复分帧和最终状态事件；针对性测试覆盖了接受、两次修订和模拟 HTTP 响应。实时运行流式输出了有效 NDJSON，但十分钟内未到达编辑器。 | — |
| C11 | 第 7 和第 12 部分 / 所有轨道 | 无效的编辑器输出被当作接受处理，导致未经审查的文章看起来已获批准。 | 应用故障 | 高 | 已在 Python、JavaScript 和两个 C# # 应用中拒绝无效或无法识别的决策；Web 后端会发出错误。针对性的离线测试覆盖了每个轨道。 | — |
| C12 | 第 9 部分 / JavaScript 和 C# | 分块器假定 WAV 文件头为 44 字节，但所有六段捆绑录音的音频数据都从第 46 字节开始。 | 示例故障 | 中 | 解析 RIFF 块并保留 PCM 帧；跨轨道测试逐字节比较分块数据，缓存模型验证副本已转录全部六个文件。 | — |
| C13 | 原生 JavaScript 聊天 | 默认 `phi-3.5-mini` 生成过程在 Windows x64 上无法分配上下文缓存。 | SDK / 模型行为 | 高 | 已添加故障排除指南；降低输出限制仍不能证明默认运行安全且能完成。在提交上游报告之前，应复现并调查上下文分配问题。 | — |
| C14 | C# / 执行提供程序 | 提供程序和模型选择导致推理失败。 | SDK / 提供程序选择 | 高 | CUDA 提供程序设置失败并选中了 TensorRT RTX 模型后，默认聊天和 Web 启动最初均失败；随后，在提供程序设置完成后，一次评估运行成功。工具调用 OpenVINO NPU 变体因缺少实验性运行时函数而失败。默认 CUDA Whisper 在推理期间因缺少 NVRTC 并发生 cuDNN 错误而失败。独立 CPU 变体下载在全部八个候选区域均失败，因此没有添加回退方案。 | — |
| C15 | 第 11 部分 / 所有轨道 | 实验要求学习者将答案与工具结果进行比较，但示例未显示返回的结果。 | 示例输出 | 中 | 已在所有三个轨道中于最终答案前打印每项模拟工具结果。Python 和 JavaScript 输出回归测试通过，默认 Python 运行显示了结果，C# # 严格构建通过；C# # 的实时输出仍未验证。 | — |
| C16 | 第 11 部分 / 所有轨道 | 调用工具后，模型可能返回空答案文本，而示例却报告进程成功，或不显示有用答案。 | 示例错误处理 | 中 | 将直接回答或工具调用后回答为空的情况报告为错误。针对性 Python 和 JavaScript 测试覆盖了这两种路径，实时 Qwen3 检查也在两个轨道中触发了工具调用后的错误。C# # 严格构建通过，但其实时回答路径仍未验证。 | — |
| C17 | 第 12 部分 / 共享 UI | C# # 修订期间编辑器发生故障后，UI 显示了错误，但所有四个代理徽章仍显示 `done`. | 状态报告 | 中 | 已在所有轨道的修订过程中添加研究员启动事件，并在 C# # 和 JavaScript 修订流程中添加编辑器启动事件。在 Edge 中运行的确定性 JavaScript“修订后出错”流显示了错误，并使编辑器徽章处于 `running`，而非 `error`。共享 UI 的错误状态处理和通过浏览器回归测试仍有待完成。 | — |
| C18 | 第 9 部分 / 长音频 | 尽管处理到了最后一句，默认 Python 和 JavaScript 转录仍遗漏了大量内容。 | 模型 / SDK 行为 | 高 | 对三个轨道进行的六文件 CPU 比较发现，15 秒分块提高了一段长文件的评分，但使另外两段的评分大幅下降。保留了 30 秒分块并添加学习者指南；原因、可靠的分块策略和更广泛的一致性仍未验证。 | — |

历史已知问题 1–3 和 5 链接到已关闭并标记为已完成的上游报告；这些关闭状态不能证明当前 SDK 已在 Snapdragon 硬件上得到验证。当前 SDK 2.5.0 软件包包含 `net8.0`, `net9.0` 和 `netstandard2.0` 程序集。JavaScript Whisper 问题仍未验证，也没有确认的对应问题链接。

## 安全审查

已对刷新内容及相关仓库边界进行了私密的定向审查。审查未能确认刷新内容中存在可利用的特定问题。对分支提交补丁进行的正则表达式扫描，未发现与所测试的私钥、令牌和连接字符串模式匹配的内容；未涵盖二进制内容和无法识别的机密格式。此前的历史检查覆盖了 1,654 个文本 blob，但跳过了 611 个二进制 blob 和两个超过 2 MiB 的 blob。这两项检查均不能替代专门的全历史机密扫描。

GitHub Advisory Database 查询涵盖了本地 Python 验证环境以及缓存的 npm 和 NuGet 依赖关系图中的 359 个不同版本。结果已私下保留，供维护者审查。这些只是已解析版本的快照，并非对清单允许的每个版本或所有特定平台依赖项的审计。无法确认仓库的安全设置。

## 参考资料

- [Foundry Local SDK 参考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK 迁移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local 原生音频指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local 自定义模型编译指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI 模型生成器](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## 建议的后续步骤

1. 验证主要的 C# # 项目的默认模型，并在查阅发行说明后考虑使用较新的 Agent Framework 版本。
2. 在 Windows 和 macOS 上运行每个默认模型示例和所有 Zava 后端，涵盖流式处理、修订、评估、转录和工具调用结果质量。记录模型变体和硬件。
3. 端到端验证 Qwen3 转换和注册流程，或者将其替换为经过验证的当前方案。
4. 在相关硬件上重新检查历史已知问题。在声称已完成整个仓库的验证之前，先完成独立的问题、拉取请求和私有安全工作流。
5. 添加一个无需模型的拉取请求工作流，在 Windows 和 macOS 上还原依赖项、编译并检查 Python 代码、运行有针对性的 Python 和 JavaScript 测试、检查 JavaScript 语法，并构建全部三个 C# # 项目。添加一个 C# # 冒烟测试。

## 维护者行动清单

- **拉取请求:** 先前的快照未显示任何未关闭的拉取请求。现在刷新已作为 #31 开放；合并前请审查其中列出的验证缺口。
- **问题:** 请 #29 和 #30 的报告者分别重试相应的安装。请审查 #7 迁移，再决定是否关闭。在未获得维护者确认前，不建议关闭或合并。
- **上游:** Microsoft Learn 自定义模型指南链接到了一个无法访问的 Olive recipes 仓库。确认合适的反馈渠道后，请向上游报告此文档链接问题；尚未提交上游问题。
- **社区健康与安全:** 考虑采用 Microsoft 的标准 `SECURITY.md` 和贡献/支持指南。尚未确认仓库的安全设置。维护者应核实并酌情启用 Dependabot 警报和安全更新、带推送保护的机密扫描以及 CodeQL。
- **机密:** 没有可用的专用全历史机密扫描，因此无法就轮换情况得出结论。
- **运行时和模型:** 完成默认模型运行，尤其是原生 JavaScript 分配和 C# # 提供程序选择案例；macOS 和 NPU 运行仍未验证。请单独评估较新的 Agent Framework 版本。

### 上游报告草稿

以下上游候选内容仅为草稿。提交之前，请确认正确的仓库并复现相关行为。

**原生 JavaScript 上下文分配**

> **标题:** 默认 Phi-3.5 原生聊天尝试进行大型上下文缓存分配
>
> 在 Windows x64 上，Foundry Local JavaScript SDK 2.5.0 已加载 `Phi-3.5-mini-instruct-generic-cpu:2`，但 `ChatSession.processStreamingRequest()` 在为 131,072 个令牌的上下文分配键值缓存时失败。设置输出上限并未产生经过验证的完整运行结果。请说明如何限制原生上下文分配，以及模型报告的上下文长度是否符合预期。

**C# # 感知型提供程序模型选择**

> **标题:** CUDA 提供程序设置失败后选择了 TensorRT RTX 变体
>
> 在 Windows x64 上，Foundry Local C# # SDK 2.5.0 的 CUDA 提供程序下载失败，而其他提供程序已注册。默认 `phi-3.5-mini` 查找选择了 TensorRT RTX 变体，但加载失败，因为 `onnxruntime-genai-cuda.dll` 缺失。请说明在提供程序仅部分完成设置后，应用程序应如何选择可用的变体。

<strong>自定义模型文档链接</strong>

> **标题:** 自定义模型编译指南链接到了无法访问的 Olive recipes
>
> 检查时，Foundry Local 自定义模型编译指南链接到的 Olive recipes 仓库返回了 HTTP 404。请确认当前的配方位置并更新链接。作为临时替代方案，研讨会链接到了 Olive 文档。

**JavaScript 音频时长元数据**

> **标题:** 说明原生音频转录返回的时长元数据
>
> 在 Windows x64 上使用 Foundry Local JavaScript SDK 2.5.0 进行仅缓存检查时，短 WAV 文件返回了转录文本，但未观察到音频时长。请确认是否预期会提供时长元数据；如果是，请说明如何获取。提交之前，请使用当前 SDK 复现。 `whisper-tiny`，一段短 WAV 文件返回了转录文本，但未观察到音频时长。请确认是否预期会提供时长元数据；如果是，请说明如何获取。提交之前，请使用当前 SDK 复现。

**Whisper 长音频遗漏**

> **标题:** Whisper medium 可能会遗漏 30 秒音频请求中的大部分内容
>
> 在 Windows x64 上使用 Python SDK 2.5.0 和 `openai-whisper-medium-generic-cpu:4`时，研讨会中 `zava-full-project-walkthrough.wav` 的 30–60 秒区间仅返回了 `the` （英文选项下）。对同一区间分别进行两次 15 秒请求，返回的语音内容明显更多。未经修改的 Python 和 JavaScript 示例在完整输出中也遗漏了部分内容。请调查预期的请求时长，以及此行为是否仅限于特定模型变体或运行时。这是草稿；尚未提交上游问题。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->