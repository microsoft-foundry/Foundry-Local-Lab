# 驗證報告：SDK 及內容更新

## 範圍及摘要

本報告涵蓋以英文為來源的 Foundry Local 工作坊、範例及部署資源，記錄已完成的檢查及未能驗證的範疇。不包括產生的翻譯。

- 已更新 Python、JavaScript 及 C# SDK 範例及英文指引；未有編輯產生的翻譯。
- 在 Windows x64 上，數個 Python 範例使用快取的小型模型成功執行。預設模型評估在三個追蹤中均完成兩份各有五個案例的評分表；儘管工具呼叫成功，Python 及 JavaScript 最後給出的工具呼叫答案仍不準確。
- Python 回歸測試及以 JavaScript 模擬為基礎的工具呼叫測試均通過。全部三個 C# 專案在主專案選用 Agent Framework 1.28.0 後均通過嚴格建置。獨立執行的 JavaScript 測試使用快取模型，驗證了 SDK、工具呼叫及有界的 Zava 管線。
- macOS、Windows ARM64/NPU、自訂模型轉換、完整的預設模型測試範圍，以及完整的 Zava UI 管線仍未經驗證。

## 測試環境

實際觀察到的執行使用 Windows x64、Intel Core Ultra 9 285H、Foundry Local CLI 0.14.0、Python 3.13.14 及 Python SDK 2.5.0。Python Agent Framework 為 `1.0.0b261106`，而 OpenAI Python SDK 為 2.54.0。已安裝的工作坊資訊清單允許使用一定範圍的版本；以上是實際測試的版本。

Python SDK 2.3.1 wheel（資訊清單列出的最低版本）有宣告 Whisper 範例所用的音訊匯入項目。這項靜態檢查並不能證明範例可在這個較舊版本上執行。

JavaScript 檢查使用 Node.js 24.24.0 及 OpenAI JavaScript SDK 4.104.0。初次執行使用 Foundry Local JavaScript SDK 1.2.4。其後僅使用快取的檢查，則在工作階段暫存目錄中另行還原 SDK 2.5.0、ONNX Runtime 1.32.0 及 ONNX Runtime GenAI 0.20.0。C# 建置檢查使用 .NET SDK 10.0.405。

較早的 Python 即時聊天測試在記憶體中覆寫模型別名及快取，以使用快取的 `qwen2.5-0.5b` CPU 版本。範例檔案仍預設使用文件所述的別名。成功的 Whisper 測試使用了 `whisper-tiny`，而非範例的預設 `whisper-medium`；以下亦記錄其後使用預設模型的嘗試。

C# 即時執行使用主專案的工作階段本機副本，並採用與工作坊專案相同的相依項目。該副本使用快取的 `qwen2.5-0.5b` 或 `whisper-tiny` CPU 模型，略過執行提供者下載，並在模型缺失時選擇失敗，而不會下載模型。這些測試未能驗證預設別名或未修改的啟動設定。

在該副本上， `dotnet run --no-build --project <copy> -- <command>` 成功完成 `chat`, `rag`, `agent`, `multi`, `toolcall` 及 `whisper` (，並明確傳入 `samples/audio/zava-customer-inquiry.wav` 後通過)。 `eval` 指令在取得六個結果後，因評審用的 JSON 無效而停止。程序成功結束並不能證明答案品質良好。

C# 頂峰專案主控台亦曾在工作階段本機副本中測試，使用快取的小型模型、停用下載及重試，並縮短提示及 token 限制。管線成功完成，但文章遭截斷，並包含不準確的說法。由於副本位於 Git 工作目錄之外，因此建置時沒有 SourceLink 中繼資料；實際專案早已通過嚴格建置。

JavaScript 即時執行使用隔離副本及本機副本的 `qwen2.5-0.5b`。頂峰專案的副本以該 CPU 模型代替預設別名，要求模型必須已在快取中，停用下載及重試，並縮短提示及 token 限制。網頁副本亦使用臨時的 loopback 埠。使用 SDK 2.5.0 再次執行了有界 CLI 管線。這些執行未能證明預設模型的行為、完整的回饋迴圈或整體答案品質。

## 資源清單

資源清單涵蓋受版本控制的英文來源檔案，並列出針對性測試，而非全面的測試覆蓋率。最後提交日期是指此分支。產生的翻譯及已翻譯圖片不包括在內。

| 路徑 | 類型 | 語言/執行階段 | 相依項目檔案 | 測試 | 最後提交 |
|---|---|---|---|---|---|
| `.gitignore` | 設定 | 各種 | — | N/A | 2026-03-10 |
| `AGENTS.md` | 文件 | Markdown/文字 | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | 文件 | Markdown/文字 | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | 文件 | Markdown/文字 | — | N/A | 2026-12-13 |
| `LICENSE` | 文件 | Markdown/文字 | — | N/A | 2026-03-06 |
| `README.md` | 文件 | Markdown/文字 | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | 文件 | Markdown/文字 | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | 範例 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
| `csharp/BasicChat.cs` | 範例 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
| `csharp/MultiAgent.cs` | 範例 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
| `csharp/Program.cs` | 範例 | .NET | `csharp/csharp.csproj` | 否 | 2026-03-11 |
| `csharp/RagPipeline.cs` | 範例 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
| `csharp/SingleAgent.cs` | 範例 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
| `csharp/ToolCalling.cs` | 範例 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | 範例 | .NET | `csharp/csharp.csproj` | 針對性 | 2026-12-13 |
| `csharp/csharp.csproj` | 設定 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
| `images/custom-model-pipeline.svg` | 資源 | 圖片 | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | 資源 | 圖片 | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | 資源 | 圖片 | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | 資源 | 圖片 | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | 資源 | 圖片 | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | 資源 | 圖片 | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | 資源 | 圖片 | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | 資源 | 圖片 | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | 資源 | 圖片 | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | 範例 | Node.js | `javascript/package.json` | 針對性 | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | 測試 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | 範例 | Node.js | `javascript/package.json` | 針對性 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | 測試 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | 範例 | Node.js | `javascript/package.json` | 針對性 | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | 測試 | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/package.json` | 設定 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `labs/part1-getting-started.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | 實驗室 | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | 實驗室 | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | 實驗室 | Markdown | — | N/A | 2026-12-13 |
| `package.json` | 設定 | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | 範例 | Python | `python/requirements.txt` | 針對性 | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local-rag.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | 範例 | Python | `python/requirements.txt` | 針對性 | 2026-12-13 |
| `python/foundry-local-whisper.py` | 範例 | Python | `python/requirements.txt` | 針對性 | 2026-12-13 |
| `python/foundry-local-with-agf.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/requirements.txt` | 設定 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/tests/test_audio_generator.py` | 測試 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | 測試 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | 測試 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | 測試 | Python | `python/requirements.txt` | 否/不適用 | 2026-12-13 |
| `python/tests/test_whisper_response.py` | 測試 | Python | `python/requirements.txt` | 否/不適用 | 2026-12-13 |
| `python/tests/test_writer_stream.py` | 測試 | Python | `python/requirements.txt` | 否/不適用 | 2026-12-13 |
| `samples/audio/README.md` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-11 |
| `samples/audio/generate_samples.py` | 指令碼 | Python | 請參閱音訊 README | 專項 | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | 測試 | PowerShell | — | 否/不適用 | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | 測試 | .NET | `tests/WhisperChunkHarness.csproj` | 否/不適用 | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | 設定 | .NET | `csharp/csharp.csproj` | 否/不適用 | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | 測試 | Python | — | 否/不適用 | 2026-12-13 |
| `validate-npu-workaround.ps1` | 指令碼 | PowerShell | — | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | 設定 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | 應用程式 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | 應用程式 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 專項 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | 設定 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 專項 | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 測試 | .NET | — | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | 測試 | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | 測試 | Node.js | — | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | 測試 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | 使用者介面 | 瀏覽器 | — | 否 | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | 使用者介面 | 瀏覽器 | — | 否 | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | 使用者介面 | 瀏覽器 | — | 否 | 2026-03-11 |

沒有 `.github/` 目錄、儲存庫 CI 工作流程、Dependabot 設定、CodeQL 工作流程， `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` 或 `CONTRIBUTING.md` 在此 checkout 中找到。未有核實儲存庫設定及組織層級的安全功能。

## 實驗到程式碼對照表

| 部分 | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | CLI 練習 | CLI 練習 | CLI 練習 |
| 2–3：SDK 與聊天 | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4：RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5：單一代理 | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6：多代理 | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7：Zava 綜合專案 | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8：評估 | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9：Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10：自訂模型 | 實驗室指令及內嵌範例 | 實驗室指令及內嵌範例 | 實驗室指令及內嵌範例 |
| 11：工具呼叫 | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12：網頁介面 | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13：總結 | 摘要 | 摘要 | 摘要 |

第 12 部分共用 `zava-creative-writer-local/ui/`中的檔案。第 9 部分使用 `samples/audio/`。第 1、10 和 13 部分並無各語言專用的範例檔案。對照表列出的檔案均存在；此檢查並不代表已執行每個程式碼片段。

## 按部分及技術路線劃分的結果

| 部分 | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | 已在 Windows 上確認 CLI 版本、目錄及模型資訊指令。未有重新檢查預設互動式模型執行。 | 相同 CLI。 | 相同 CLI。 |
| 2–3：SDK 與聊天 | 使用快取的小型模型執行了 SDK 管理程式、模型載入、動態探索的端點及串流聊天。 | 使用快取的小型模型，複製 SDK 2.5.0 原生聊天範例後以僅使用快取的方式執行，並串流傳回回應。該次執行未有測試預設別名，而且回應包含事實錯誤。 | 完成提供者設定後，預設聊天範例成功執行。 |
| 4：RAG | 使用快取的小型模型執行範例。未有系統化評分輸出質素。 | 使用快取模型執行有界的 SDK 2.5.0 複本，但當中包含檢索內容沒有提及的安裝詳情。 | 完成提供者設定後，預設 RAG 範例成功執行；未有系統化評分內容根據檢索資料的質素。 |
| 5–6：代理 | 使用快取的小型模型執行單一代理及多代理範例。觀察到 Agent Framework 完整回應及串流回應；雙輪對話記起了第一輪提供的名稱。 | 使用快取模型及有界的 SDK 2.5.0 複本完成單一代理及多代理呼叫；多代理輸出遭截斷。 | 完成提供者設定後，預設的單一代理及多代理範例均執行完畢；未有系統化評分輸出質素。 |
| 7：Zava 綜合專案 | 模擬代理測試涵蓋驗收及兩輪修訂。未有執行完整的即時 API 流程。 | 使用快取模型的有界 CLI 複本完成研究、產品查詢、撰寫及編輯，並使用 SDK 2.5.0。未有測試預設設定及修訂。 | 使用快取模型的有界主控台複本完成整個流程。文章遭截斷並包含不準確之處；預設設定及修訂仍未核實。 |
| 8：評估 | 預設模型完成兩份各有五個案例的評分表。較早前的小型模型執行因評判輸出無效，在七個結果後停止。 | 預設模型完成兩份各有五個案例的評分表。較早前有界的小型模型執行因評判輸出無效，在一個結果後停止。 | 成功完成提供者設定後，預設模型完成兩份各有五個案例的評分表。較早前使用快取模型的執行因評判輸出無效，在六個結果後停止。 |
| 9：Whisper | 預設 `whisper-medium` 範例使用分塊處理，為全部六個 WAV 檔案傳回文字，但較長的轉錄內容有所遺漏。未有評估完整轉錄的準確度。 | 預設 `whisper-medium` 範例使用分塊處理，為全部六個 WAV 檔案傳回文字，但較長的轉錄內容有所遺漏。未有評估完整轉錄的準確度。 | 選用 CPU 的 `whisper-medium` 驗證複本在下方比較中轉錄了全部六個檔案。預設 CUDA 變體成功載入，但由於缺少執行階段相依項目，在第一個檔案上轉錄失敗。 |
| 10：自訂模型 | 未有執行 Qwen3 轉換、註冊及推論。 | 未有執行自訂模型推論。 | 未有執行自訂模型推論。 |
| 11：工具呼叫 | 快取模型要求使用 `get_weather`；其最終答案卻錯誤地聲稱發生錯誤。 | 以模擬為基礎的測試涵蓋工具結果對話及直接回答。使用快取模型及 SDK 2.5.0 執行後，模型要求使用 `get_weather`，但其最終答案卻錯誤地聲稱發生錯誤。 | 驗證複本要求使用 `get_weather`，但其最終答案卻錯誤地聲稱發生錯誤。 |
| 12：網頁介面 | 預設 FastAPI 執行在 Edge 中串流傳回有效的 NDJSON 及撰寫者文字，但十分鐘內未能到達編輯器。 | 預設網頁執行在 Edge 中串流傳回有效的 NDJSON 及撰寫者文字，但十分鐘內未能到達編輯器。 | 預設網頁執行在 Edge 中串流傳回有效的 NDJSON，並到達由編輯器要求的修訂。編輯器隨後的回應無效，介面顯示錯誤；但所有徽章仍然保持 `done`。未有核實成功完成。 |

第 13 部分及其餘未修改的工作坊內容不在本次專項更新檢視範圍內。「未執行」並不代表測試合格。

### 其他預設模型檢查

這些檢查在 Windows x64 上進行，並啟用了模型及執行提供者下載。這些結果不適用於其他平台或硬件。

| 範疇 | 觀察結果 |
|---|---|
| Python 聊天及 RAG | 有文件說明的 `phi-3.5-mini` 聊天及 RAG 範例均產生了回應。重新導向的聊天輸出最初因 Windows 主控台編碼問題而失敗；設定 `PYTHONUTF8=1` 後，聊天便能完成。未有系統化評估 RAG 回應質素。 |
| Python 工具呼叫 | 預設 `qwen2.5-0.5b` 範例要求使用天氣工具，但給出了錯誤的最終答案。僅修改提示詞的工作階段本機複本要求使用人口工具，並傳回 880 萬。重新導向輸出需要使用 UTF-8。 |
| Python 工具呼叫 / Qwen3 | 使用 `qwen3-0.6b` 的記憶體內複本，分別按照提示詞要求使用天氣及人口工具。兩者最初都傳回空白的最終答案。其後使用更新版範例執行天氣工具時，顯示了工具結果，並以明確的空白答案錯誤訊息結束。 |
| Python 工具呼叫 / Phi-4-mini | 使用記憶體內副本，透過 `phi-4-mini` 下載並載入模型，但模型直接回傳文字形式的 JSON 函式要求，而非結構化工具呼叫。工具並未執行。 |
| Python 代理程式和 FastAPI | 最初使用預設設定啟動時，在目錄傳輸錯誤後失敗，並顯示找不到所選模型。這並不能證明別名不存在。之後 FastAPI 重試時載入了預設模型，並在無頭模式的 Edge 中提供共用 UI。文章要求回傳 HTTP 200 和 789 條有效 NDJSON 記錄，包括串流傳回的 writer 文字；researcher 和 marketing 標記達到 `done`，而 writer 仍為 `running` ，editor 則為 `waiting`。要求在十分鐘內未能完成，因此未能驗證評估器回饋迴圈。 |
| Python Whisper | 首次使用預設設定的 `whisper-medium` 執行在目錄傳輸錯誤後失敗。之後受保護的重試下載了模型，為全部六個 WAV 檔案傳回文字並成功結束；最長的檔案被分成九個區塊，但輸出省略了大量內容。未有評估完整轉錄的準確度。 |
| Python 評估 | 首次執行因記憶體壓力而停止後，使用預設 `phi-3.5-mini` CPU 模型的受保護執行完成了兩組各含五個案例的評分表。基準組合分數為 0.95，專用組合分數為 0.97；模型評審給予全部十個答案 5/分。這些自動分數不能證明答案質素。 |
| JavaScript 聊天 | 預設 `phi-3.5-mini` 模型已下載並載入，但原生生成程序在為模型的 131,072 個 token 上下文配置鍵值快取時失敗。使用較小輸出上限重試後產生了答案，但並行檢查幾乎耗盡可用記憶體，因此在確認程序結束前便停止。之後再次受保護重試時，可用記憶體跌至安全門檻以下，因而停止。尚未確認調低上限能否解決問題。 |
| JavaScript 評估 | 預設 `phi-3.5-mini` 模型完成了兩組各含五個案例的評分表。基準組合分數為 0.95，專用組合分數為 0.97；模型評審給予全部十個答案 5/分。這些自動分數不能證明答案質素。 |
| JavaScript 工具呼叫 | 預設 `qwen2.5-0.5b` 範例要求使用天氣工具並顯示其模擬結果，但最終答案錯誤地聲稱發生錯誤。 |
| JavaScript 工具呼叫 / Qwen3 | 只把別名改為 `qwen3-0.6b` 的獨立副本要求使用天氣工具並顯示結果，隨後以新增的明確「答案為空」錯誤訊息結束。 |
| JavaScript 工具呼叫 / Phi-4-mini | 只把別名改為 `phi-4-mini` 的獨立副本在模型下載未能於八分鐘內完成後停止。未有測試工具呼叫。 |
| JavaScript Whisper | 預設範例使用 `openai-whisper-medium-generic-cpu:4`，為全部六個 WAV 檔案傳回文字並成功結束。最長的錄音被分成九個區塊；輸出有遺漏，且未有評估完整轉錄的準確度。 |
| JavaScript 網頁 | 預設後端最初在目錄傳輸錯誤後失敗；重試後載入了預設 CPU 模型，並在無頭模式的 Edge 中提供共用 UI。文章要求回傳 HTTP 200 和 724 條有效 NDJSON 記錄，包括串流傳回的 writer 文字；researcher 和 marketing 標記達到 `done`，而 writer 仍為 `running` ，editor 則為 `waiting`。要求在十分鐘內未能完成，因此未能驗證評估器回饋迴圈。 |
| C# 聊天、RAG 和代理程式 | 初始聊天設定在 SDK 因 CUDA provider 下載失敗而選取 TensorRT RTX 模型時失敗。成功設定 provider 後，未修改的 `chat`, `rag`, `agent` 和 `multi` 指令以 `phi-3.5-mini-instruct-trtrtx-gpu:2`完成。未有系統地評分輸出質素。 |
| C# 網頁 | 首次執行在 CUDA provider 下載失敗後選取了 TensorRT RTX 版本；由於缺少 CUDA 程式庫，模型載入失敗。之後重試時完成了 provider 設定，並在無頭模式的 Edge 中提供 UI。文章要求回傳 HTTP 200 和 3,016 條有效 NDJSON 記錄。editor 要求修改，系統因此重新執行研究和撰寫，但 editor 隨後的回應無效，UI 顯示錯誤，而全部四個標記仍維持 `done`. |
| C# 工具呼叫 | 其後一次執行中，執行 provider 設定報告成功，預設 `qwen2.5-0.5b` 已下載，但所選的 OpenVINO NPU 版本因無法使用一項實驗性 ONNX Runtime 函式而載入失敗。尚未進行工具呼叫，亦未產生最終答案。 |
| C# 評估 | 執行 provider 設定報告成功後，預設 `phi-3.5-mini-instruct-trtrtx-gpu:2` 模型完成了兩組各含五個案例的評分表。基準組合分數為 0.93，專用組合分數為 0.94；模型評審給予全部十個答案 5/分。這些自動分數不能證明答案質素。 |
| C# Whisper | 預設 `whisper-medium` 下載和 `openai-whisper-medium-cuda-gpu:3` 載入在設定 provider 後成功。第一個 WAV 檔案的轉錄失敗：執行環境回報 `nvrtc64_120_0.dll` 缺失，並出現 cuDNN Flash Attention 圖形錯誤。 |
| 第 10 部分建置工具 | `onnxruntime-genai` 已安裝 0.20.0，但建置工具說明指令因缺少 `onnx_ir` 而失敗。從已設定的套件來源安裝建置工具先決條件時，遇到 TLS 逾時和套件完整性不符。其後一次重試再次未能通過完整性檢查；沒有略過檢查。可連接 Hugging Face 模型設定，但未有執行轉換、快取註冊或推論。 |

### 第 9 部分長音訊後續測試

最初使用預設設定的 Python 和 JavaScript 執行時，都省略了 `zava-full-project-walkthrough.wav` 的大量內容，儘管兩者都印出了最後一句。另一次有時限的 Python SDK 2.5.0 檢查，使用相同的 `openai-whisper-medium-generic-cpu:4` 模型版本和英文選項，處理錄音中第 30 至 60 秒的片段。結果只回傳 `the`。把同一時段分成兩個 15 秒要求後，回傳的內容更接近生成器參考文字中的措辭。這個單一片段不足以確立可靠的區塊大小。

其後進行 A/B 比較前，這項比較把 <strong>有序詞語召回率</strong> 定義為小寫 ASCII 英數詞語 token 的最長共同子序列，除以 `samples/audio/generate_samples.py`中的參考 token 數目。此方法會忽略大小寫和標點，但不會正規化口語數字或產品名稱；它衡量詞語重疊，而非意思或事實準確度。改用 15 秒區塊，必須令每個已完成測試軌道中六個檔案的無加權平均值至少提升 0.05，而且任何檔案的分數都不得下降超過 0.02。這些是實用篩選標準，並非統計保證。

Python、JavaScript 和 C 的工作階段本機副本# 在 Windows x64 上使用 SDK 2.5.0、英文和 `openai-whisper-medium-generic-cpu:4`處理六個已簽入的 WAV 檔案，分別使用 30 秒和 15 秒區塊。副本使用工作階段本機模型快取；C# 明確選取 CPU 版本並略過 provider 下載。其 15 秒批次在五分鐘保護時限停止前處理到最後一個檔案；該檔案隨後在新工作階段中使用相同模型和區塊大小獨立完成。三個測試軌道四捨五入後的召回率分數相同：

| 錄音 | 30 秒 | 15 秒 |
|---|---:|---:|
| 客戶查詢 | 1.000 | 1.000 |
| 完整專案導覽 | 0.717 | 0.752 |
| 產品評價 | 0.926 | 0.543 |
| 專案規劃 | 0.876 | 0.570 |
| 支援通話 | 0.988 | 0.988 |
| 工作坊設定 | 0.940 | 0.933 |
| <strong>無加權平均值</strong> | **0.908** | **0.798** |

較短區塊提高了長檔案的分數，但令另外兩個檔案的分數大幅下降，因此未能通過預先訂明的篩選標準，範例仍採用 30 秒區塊。每項設定只在一個 CPU 版本上執行一次，而 C# 的最後一個檔案是在另一個工作階段執行；這些結果不能證明一般情況下的等同性、準確度或遺漏原因。請對照錄音檢視完整轉錄稿。

### 第 8 部分重複比較

每個測試軌道各自按順序額外執行了一次未修改的預設模型評估，使用同一部 Windows x64 電腦、相同資料集、提示變體、SDK 版本和模型版本，與以上已完成的執行相同。Python 和 JavaScript 使用 `Phi-3.5-mini-instruct-generic-cpu:2`；C# 則使用 `phi-3.5-mini-instruct-trtrtx-gpu:2`。三次重複測試均已完成。

重複測試前，這項檢查為顯示且已四捨五入的分數訂定實用篩選容差：組合分數的絕對差異最多為 0.05，每項規則分數最多為 0.10，每項 1 至 5 評審分數最多相差 1 分。組合分數門檻是五個百分點的篩選標準；規則分數門檻容許離散關鍵字涵蓋率稍有變化，而評審分數門檻容許相差一個序位。這些是比較設定，並非經統計確立的界限或質素保證。

| 測試軌道 | 基準組合分數：首次 → 重複 | 專用組合分數：首次 → 重複 | 每個案例的比較 |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | 全部十項規則分數、評審分數、關鍵字比例和長度/以及禁用詞檢查均沒有變化。 |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | 全部十項規則分數、評審分數、關鍵字比例和長度/以及禁用詞檢查均沒有變化。 |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | 十項規則分數中有七項變化；其中三項超出 0.10 的案例容差。全部十項評審分數仍為 5/分，長度檢查亦沒有變化。一項禁用詞檢查由不合格變為合格。 |

對於 C#，變化的規則分數如下：基準組案例 2：0.87 → 1.00、案例 3：0.93 → 0.87、案例 4：0.87 → 1.00；專用組案例 1：1.00 → 0.93、案例 2：1.00 → 0.93、案例 3：0.87 → 0.93、案例 4：0.67 → 0.93。禁用詞檢查的變化出現在專用組案例 4。所有組合分數的變化均在 0.05 篩選範圍內；C# 的案例層級變化仍超出其規則分數篩選標準，儘管整體分數符合標準。這些範例沒有訂定整體的每案例合格門檻。

這些是每個測試軌道兩次執行所得的觀察結果，不能證明一般情況下可重現或事實準確。顯示分數相同，不代表模型回應完全相同。

## 檢查和限制

| 檢查項目 | 結果 |
|---|---|
| `python -m unittest discover -s python/tests -v` | 15 項針對性 Python 測試全部通過，包括工具結果輸出和空答案處理、音訊生成器錯誤處理、評審解析、長 WAV 分塊、writer 串流清理，以及協調器修改框架。 |
| Capstone editor 回歸檢查 | 兩項 Python 測試、兩項 JavaScript 測試和一個 C# 測試框架涵蓋已接受、已修改和格式錯誤的 editor 決策。Python 和 JavaScript 測試亦涵蓋初始和修改流程中的錯誤事件。兩個 C# capstone 專案均以將警告視為錯誤的設定成功建置。 |
| WAV 分塊回歸檢查 | 九項已設定的跨測試軌道測試全部通過，包括六個已簽入 WAV 檔案的標頭、標準和補齊區塊、逐位元組 PCM 保留，以及 JavaScript 和 C#中的格式錯誤輸入拒絕檢查。未設定測試框架的純 JavaScript 執行通過了四項測試，並略過五項跨測試軌道案例。 |
| Python 編譯 | 全部 20 個已追蹤的英文來源 Python 檔案，均使用隔離且輸出路徑較短的設定完成編譯。 |
| Python 網頁冒煙測試 | 使用模擬代理程式時，FastAPI 測試用戶端為含兩次修改的文章要求傳回相符的共用 UI 檔案和 30 條有效 NDJSON 記錄。此測試沒有使用實際模型或瀏覽器。 |
| `node --test` 工具呼叫和評估測試 | 隔離安裝的 SDK 2.5.0 通過了五項測試，包括新增的空答案回歸測試；API 回應均為模擬。 |
| JavaScript 依賴項檢查 | 兩份 JavaScript 清單的暫存安裝均解析出 SDK 2.5.0 和已宣告的依賴項限制。對兩個已解析依賴關係圖進行的諮詢查詢均未發現問題；諮詢來源是否完整則未知。沒有產生任何儲存庫 lockfile。 |
| `node --check` | 全部 18 個 JavaScript 檔案均通過語法檢查。把相符的原生套件放回暫存環境後，隔離的 SDK 探測和選定的快取模型執行均成功啟動。 |
| JavaScript 網頁冒煙測試 | 隔離副本使用 `node --no-warnings server.mjs` 和快取模型啟動。有時限的 `POST /api/article` 傳回 200，並包含 pipeline 和部分 writer 事件。修正路徑後， `GET /` 和 `GET /app.js` 傳回 200，且與共用 UI 檔案相符；沒有再次執行 POST。 |
| `dotnet build -warnaserror` | 兩個 capstone 專案在更新建置依賴項後均成功還原和建置。主專案使用 Agent Framework 1.28.0 和 OpenAI 2.15.0 還原並建置成功。原先選用 1.29.0 作為最新穩定版本，但已設定的來源無法提供 (`NU1102`)；其執行階段行為未經驗證。 |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | 根據目前的來源，命令回報沒有易受攻擊的套件。這並不能證明來源包含完整的公告資料庫。 |
| 主專案相容性建置 | 使用 Part 2 目錄、Part 5 對話及 Part 6 標題片段建立的工作階段本機副本，採用 Agent Framework 1.28.0。另一個獨立測試程式以此副本通過了 12 個 judge-parser 測試案例。 |
| C# no-RID 檢查 | 在 Windows x64 上，移除了 `RuntimeIdentifier` 屬性的工作階段本機專案副本，在將警告視為錯誤的設定下成功建置。其後使用 SDK 2.5.0 執行了快取模型聊天；ARM64 和 macOS 仍未經驗證。 |
| Ruff | Python 範例、測試、音訊產生器及 capstone API 均通過 `ruff check` 並解決了九項發現。 |
| 文件 | 檢查 Markdown 和 HTML 本機連結、圖片參照及本機錨點後，136 個參照中沒有發現失效項目。修正平台連結後，58 個公開 URL 及其參照的錨點均成功回應。九個本機範例、三個 XML 命名空間識別碼及一個套件服務 URL 不在檢查範圍內。此檢查未涵蓋所有 Markdown 連結格式，也未執行所有程式碼片段。 |
| 圖片及音訊資產 | 所有 18 張已追蹤圖片均能解析為 SVG，或通過 PNG CRC 及影像串流檢查。所有六個已追蹤 WAV 檔案的標頭均可讀取。在 Windows 暫存環境中使用 pyttsx3 2.99 產生了六個 WAV 檔案；更新後的指令碼另外產生並檢查了一個短 WAV 檔案，並在第二次執行時正確略過該檔案。 |
| Mermaid CLI | 在停用指令碼的情況下，於暫存環境安裝根目錄資訊清單，並使用現有的本機 Edge 瀏覽器將小型測試圖表轉譯為 SVG。儲存庫沒有已追蹤的 `.mmd` 原始程式檔。 |
| 產生的資產 | 更新提交中沒有包含已翻譯檔案、模型資產或產生的音訊。 |
| NPU 驗證指令碼 | `tests/validate-npu-workaround.tests.ps1` 在 Windows PowerShell 和 PowerShell 7 中，模擬成功及失敗案例後均通過。在 Windows x64 上，實際預檢在 `NU1102` 處停止，未執行範例；尚未證實能執行 NPU。 |

第一次未分塊的 Python Whisper 請求截斷了一段 34.9 秒的錄音。採用分塊後，一段 251.8 秒的錄音成功轉錄至最後一句。使用僅快取的 `whisper-tiny` 驗證副本，三個技術軌道均為全部六個隨附錄音產生了文字。這證明覆蓋範圍有所改善，但並非完整的轉錄品質或跨語言一致性測試。JavaScript 和 C# 目前會定位 RIFF 格式區塊和資料區塊；Python 則使用標準 `wave` 剖析器。

六個檔案的檢查使用了以下命令： `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` 及 `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`。副本使用隨附的 WAV 目錄和快取 CPU 模型，並拒絕下載模型；它們沒有測試預設 `whisper-medium` 設定。由於另外兩項測試缺少檢出依賴項，完整的 JavaScript 測試探索執行受阻；指定的 WAV 和編輯器測試則通過。

評估範例目前接受純 JSON 分數，或非 JSON 文字中可明確識別的分數，並會在缺少推理內容時作出提示。其他無效的 judge 回應會令執行停止，而非產生預設分數。經審閱的實驗室沿用現有工作坊結構，並加入針對性的說明和注意事項，但並未一致地滿足完整的初學者寫作清單，包括循序漸進的程式碼範例和章節引言。若要聲稱完全符合風格要求，仍需進一步進行教學法審閱。

## Issue 和 pull request 狀態

2026-12-13 的唯讀查詢回傳三個未結 issue、沒有未結 pull request，亦沒有在之前 90 日內結案的 issue。三個未結 issue 均沒有標籤或指派人； ##7 超過 60 日沒有活動。以下建議並非 GitHub 操作。

| Issue | 部分 / 語言 | 類別 | 嚴重程度 | 狀態 | 重複 / 上游 | 建議行動 |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API 變更 | 高 | 已確認與 `origin/main`一致：所述的 0.x 依賴項和匯入仍然存在。更新分支已遷移範例。 | — | 在決定是否結案前，先審閱遷移內容。 |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | 安裝 / Windows ARM64 | 硬件 / 安裝程式 | 高 | 未能在 ARM64 上重現原本的安裝失敗。以 HEAD 請求測試所述的發行資產，回應為 HTTP 200。 | 與 ##30 相關；尚未確認根本原因是否相同。 | 在決定如何處理前，請對方提供最新的 ARM64 安裝結果。 |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | 安裝 / Windows x64 | 安裝程式 | 高 | 原始截圖顯示 404。以 HEAD 請求測試所述的發行資產，回應為 HTTP 200；未有嘗試重新安裝。 | 與 ##29 相關；架構不同。 | 請對方提供最新的 x64 安裝結果，再決定如何處理。 |

| PR | 標題 | 類型 | CI | 衝突 | 風險 | 建議行動 |
|---|---|---|---|---|---|---|
| — | 未有回傳未結 pull request | — | — | — | — | 毋須採取行動。 |

沒有新增標籤或留言，也沒有結案或合併任何項目。以上 issue 狀態只是某一時點的快照，並非詳盡重現。

## 內容及驗證結果

| ID | 範圍 | 發現 | 類別 | 嚴重程度 | 處理決定 / 證據 | 相關 issue |
|---|---|---|---|---|---|---|
| C1 | Part 8 / 所有技術軌道 | Judge 輸出可能令 Python 當機，或默默產生預設分數。 | 範例失效 | 中 | 已修正剖析方式，並加入針對性的 Python 和 JavaScript 測試。三個技術軌道均以預設模型完成執行及一次重複執行，兩次均完成兩份評分表；先前使用小型模型的執行則因 judge 輸出無效而停止。C# 在重複執行中出現個別案例的差異；更廣泛的可重現性仍未經驗證。 | — |
| C2 | Part 10 | 連結的 Olive recipes 儲存庫回傳 HTTP 404。 | 連結失效 | 低 | 已將連結換成可瀏覽的 Olive 文件；目前的 Microsoft Learn 指南仍連結至無法使用的儲存庫。向上游回報可作為候選方案，但尚未提交。 | — |
| C3 | NPU 驗證指令碼 | 指令碼使用硬編碼的本機檢出路徑，並斷言歷史裝置、版本及執行結果。 | 指令碼 | 中 | 已修正路徑和回報方式，加入建置預檢，並標示日誌指標為未能確定。實際 NPU 執行仍受阻。 | — |
| C4 | C# / 主專案 | 在已設定的套件來源中無法取得 Agent Framework 1.29.0。 | 依賴項供應情況 | 高 | 已選用穩定版 1.28.0；實際專案已還原並成功建置，而快取模型副本亦測試了 Agent Framework 的完整和串流呼叫。較新版本及使用預設模型的執行仍未經驗證。 | — |
| C5 | JavaScript / 所有範例及 capstone | 停用指令碼安裝的 SDK 未包含完整的原生執行階段負載。 | 環境 / SDK 安裝 | 高 | 已在暫存環境另外還原相符的原生負載；SDK 2.5.0 啟動及指定的快取模型執行均成功。預設安裝和其餘範例仍未經驗證。 | — |
| C6 | 安裝 / Windows | ARM64 和 x64 均有回報安裝程式回傳 404。 | 模型 / 執行階段安裝 | 高 | 兩個歷史資產 URL 以 HEAD 請求測試時均回傳 HTTP 200；未有重新測試套件安裝和 ARM64 執行。 | #29, #30 |
| C7 | Part 12 / JavaScript | 網絡伺服器將共用 UI 解析至 `src` 之下，而非 capstone 根目錄，因此靜態請求回傳 404。 | 應用程式失效 | 中 | 已修正 UI 的相對路徑；獨立伺服器成功回傳相符的 HTML 和 JavaScript 檔案。 | — |
| C8 | Part 9 / 音訊產生器 | 即使 WAV 檔案缺失或為空，指令碼仍會回報成功完成。 | 指令碼失效 | 中 | 已針對輸出缺失或為空的情況觸發錯誤、在失敗時停止引擎，並加入指定測試。 | — |
| C9 | Part 9 / JavaScript | 使用 SDK 1.2.4 和 2.5.0 時，短篇轉錄雖回傳可讀文字，卻沒有回報音訊時長。 | SDK / API 行為 | 低 | 考慮向上游回報前，先對照目前 SDK 規格確認時長中繼資料。 | — |
| C10 | Parts 7 and 12 / Python | 修訂通知是 tuple，而最終評估陣列缺少行結束符，令 NDJSON 框定失效；最後一次修訂的完成事件亦遭遺漏。 | 應用程式失效 | 中 | 已修正框定方式和最終狀態事件；指定測試涵蓋接受、兩次修訂及模擬 HTTP 回應。即時執行串流傳送了有效的 NDJSON，但十分鐘內未能到達編輯器。 | — |
| C11 | Parts 7 and 12 / 所有技術軌道 | 無效的編輯器輸出被視為接受，令未經審閱的文章看似已獲批准。 | 應用程式失效 | 高 | 已在 Python、JavaScript 和兩個 C# 應用程式中拒絕無效或無法識別的決定；網頁後端會發出錯誤。指定的離線測試涵蓋各技術軌道。 | — |
| C12 | Part 9 / JavaScript 和 C# | 分塊器假設 WAV 標頭長 44 個位元組，但全部六個隨附錄音的音訊資料都從位元組 46 開始。 | 範例失效 | 中 | 已剖析 RIFF 區塊並保留 PCM 音訊影格；跨技術軌道測試逐位元組比較分塊資料，使用快取模型的驗證副本亦成功轉錄全部六個檔案。 | — |
| C13 | 原生 JavaScript 聊天 | 預設 `phi-3.5-mini` 在 Windows x64 上產生內容時，無法配置內容快取。 | SDK / 模型行為 | 高 | 已加入疑難排解指引；降低輸出上限仍未能證明預設執行安全並可完成。提交上游報告前，應先重現並調查內容配置問題。 | — |
| C14 | C# / 執行提供者 | 提供者和模型選擇導致推論失敗。 | SDK / 提供者選擇 | 高 | CUDA 提供者設定失敗並選用了 TensorRT RTX 模型後，預設聊天和網頁啟動最初均告失敗；提供者設定完成後，較後一次評估執行成功。工具呼叫的 OpenVINO NPU 變體因實驗性執行階段函式無法使用而失敗。預設 CUDA Whisper 在推論期間因缺少 NVRTC 及發生 cuDNN 錯誤而失敗。獨立 CPU 變體下載在全部八個候選地區均告失敗，因此沒有加入後備方案。 | — |
| C15 | Part 11 / 所有技術軌道 | 實驗室指示學員將答案與工具結果比較，但範例沒有顯示回傳的結果。 | 範例輸出 | 中 | 已在所有三個技術軌道中，於最終答案之前列印每項模擬工具結果。Python 和 JavaScript 輸出回歸測試均通過，Python 預設執行亦顯示結果，而 C# 通過嚴格建置；C# 即時輸出仍未經驗證。 | — |
| C16 | Part 11 / 所有技術軌道 | 模型可能在工具呼叫後回傳空白答案文字，但範例仍會回報程序成功，或不顯示有用答案。 | 範例錯誤處理 | 中 | 已將直接回答或工具呼叫後的空白答案回報為錯誤。指定的 Python 和 JavaScript 測試涵蓋兩種情況，而即時 Qwen3 檢查亦在兩個技術軌道中測試了工具呼叫後的錯誤。C# 通過嚴格建置，但其即時回答流程仍未經驗證。 | — |
| C17 | Part 12 / 共用 UI | C# 修訂期間編輯器發生錯誤後，UI 顯示了錯誤，但四個代理程式徽章仍全部顯示 `done`. | 狀態回報 | 中 | 已在所有技術軌道的修訂期間加入研究員開始事件，並在 C# 和 JavaScript 修訂流程中加入編輯器開始事件。在 Edge 中執行確定性的 JavaScript「修訂後發生錯誤」串流後，UI 顯示錯誤，並令編輯器徽章保持 `running`而非 `error`。共用 UI 的錯誤狀態處理，以及通過的瀏覽器回歸測試仍有待完成。 | — |
| C18 | Part 9 / 長篇音訊 | 預設 Python 和 JavaScript 轉錄雖到達最後一句，仍遺漏了大量段落。 | 模型 / SDK 行為 | 高 | 以 CPU 對六個檔案及三個技術軌道進行比較後發現，15 秒分塊改善了一個長檔案的分數，卻大幅降低另外兩個檔案的分數。保留了 30 秒分塊並加入學員指引；原因、可靠的分塊策略及更廣泛的一致性仍未經驗證。 | — |

歷史已知問題 1–3 和 5 連結至已標記為完成的上游報告；這些報告已結案，並不能證明目前的 SDK 已在 Snapdragon 硬件上驗證。目前的 SDK 2.5.0 套件包含 `net8.0`, `net9.0` 和 `netstandard2.0` 組件。JavaScript Whisper 問題仍未經驗證，亦沒有已確認相符的 issue 連結。

## 安全性審查

一項範圍有限的私下審查檢查了更新內容及相關儲存庫邊界。審查未能證明有更新專屬且可被利用的問題。對分支提交修補內容進行的正則表示式掃描，沒有找到符合受測私密金鑰、權杖及連線字串模式的項目；掃描未涵蓋二進位內容和無法識別的秘密格式。較早前的歷史記錄檢查涵蓋 1,654 個文字 blob，但略過了 611 個二進位 blob，以及兩個大於 2 MiB 的 blob。兩項檢查均不能取代專門且涵蓋完整歷史記錄的秘密掃描。

GitHub Advisory Database 查詢涵蓋本機 Python 驗證環境，以及快取 npm 和 NuGet 依賴項圖中的 359 個不同版本。結果已私下保留，供維護者審閱。這些只是已解析版本的快照，並非對資訊清單允許的所有版本或所有平台專屬依賴項進行審核。無法確定儲存庫的安全設定。

## 參考資料

- [Foundry Local SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK 遷移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local 原生音訊指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local 自訂模型編譯指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI 模型建置工具](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## 建議的後續步驟

1. 驗證主要 C# # 專案的預設模型，並在查閱發行說明後考慮較新的 Agent Framework 發行版本。
2. 在 Windows 和 macOS 上執行每個預設模型範例及所有 Zava 後端，包括串流、修訂、評估、轉錄和工具呼叫結果品質。記錄模型變體和硬件。
3. 端對端驗證 Qwen3 轉換和註冊流程，或以經驗證的現行做法取代。
4. 在相關硬件上重新檢查歷史已知問題。聲稱已驗證整個存放庫前，先完成各自獨立的問題、拉取要求和私隱安全工作流程。
5. 新增不依賴模型的拉取要求工作流程，適用於 Windows 和 macOS，並會還原相依項目、編譯及 lint Python、執行針對性的 Python 和 JavaScript 測試、檢查 JavaScript 語法，以及建置全部三個 C# 專案。新增 C# 冒煙測試。

## 維護者行動清單

- **拉取要求:** 較早的快照未有找到任何未結束的拉取要求。目前已開啟更新項目，網址為 #31；合併前請檢視其中列出的驗證缺口。
- **問題:** 請要求 #29 和 #30 的回報者重新嘗試各自的安裝。檢視 #7 的遷移情況，再決定是否關閉。未經維護者確認，不會建議關閉或合併。
- **上游:** Microsoft Learn 的自訂模型指南連結至無法使用的 Olive recipes 存放庫。確認合適的渠道後，向上游回報該文件連結問題；目前未提交上游問題。
- **社群健康與安全:** 考慮參閱 Microsoft 標準 `SECURITY.md` 及貢獻/支援指引。尚未確認存放庫的安全設定。維護者應檢查並視乎情況啟用 Dependabot 警示和安全性更新、附有推送保護的秘密掃描，以及 CodeQL。
- **秘密:** 目前沒有可用的專用完整歷史秘密掃描，因此無法就輪替作出結論。
- **執行階段和模型:** 完成預設模型執行，尤其是原生 JavaScript 配置及 C# 提供者選擇案例；macOS 和 NPU 執行仍未經驗證。另行評估較新的 Agent Framework 版本。

### 上游報告草稿

以下上游候選項目僅為草稿。提交前請確認正確的存放庫，並重現相關行為。

**原生 JavaScript 內容配置**

> **標題:** 預設 Phi-3.5 原生聊天嘗試配置大型內容快取
>
> 在 Windows x64 上，Foundry Local JavaScript SDK 2.5.0 已載入 `Phi-3.5-mini-instruct-generic-cpu:2`，但 `ChatSession.processStreamingRequest()` 在配置可容納 131,072 個 token 的內容時，未能配置鍵值快取。設定輸出上限仍未能確認執行已完成。請說明如何限制原生內容配置，以及模型回報的內容長度是否符合預期。

**C# 提供者感知模型選擇**

> **標題:** CUDA 提供者設定失敗後選取了 TensorRT RTX 變體
>
> 在 Windows x64 上，使用 Foundry Local C# SDK 2.5.0 時，CUDA 提供者下載失敗，但其他提供者已註冊。預設 `phi-3.5-mini` 查找選取了 TensorRT RTX 變體，但載入時因缺少 `onnxruntime-genai-cuda.dll` 而失敗。請說明在提供者僅部分完成設定後，應用程式應如何選擇可用的變體。

<strong>自訂模型文件連結</strong>

> **標題:** 自訂模型編譯指南連結至無法使用的 Olive recipes
>
> Foundry Local 自訂模型編譯指南連結至 Olive recipes 存放庫；檢查時該連結回傳 HTTP 404。請確認目前的 recipes 位置並更新連結。工作坊暫時改以 Olive 文件作為替代連結。

**JavaScript 音訊時長中繼資料**

> **標題:** 釐清原生音訊轉錄傳回的時長中繼資料
>
> 在 Windows x64 的僅快取檢查中，使用 Foundry Local JavaScript SDK 2.5.0 和 `whisper-tiny`時，一段短 WAV 音訊傳回了轉錄文字，但未觀察到音訊時長。請確認是否預期會有時長中繼資料；如有，請說明如何取得。提交前請使用目前的 SDK 重現問題。

**Whisper 長音訊內容遺漏**

> **標題:** Whisper medium 可能遺漏 30 秒音訊請求的大部分內容
>
> 在 Windows x64 上，使用 Python SDK 2.5.0 和 `openai-whisper-medium-generic-cpu:4`時，工作坊的 `zava-full-project-walkthrough.wav` 中的 30 至 60 秒片段只傳回了 `the` （英文選項）。對同一片段分別提出兩個 15 秒請求，傳回的語音內容多得多。未經修改的 Python 和 JavaScript 範例，在完整輸出中也遺漏了部分內容。請調查預期的請求長度，以及此行為是否只與特定模型變體或執行階段有關。這是草稿；目前未提交上游問題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->