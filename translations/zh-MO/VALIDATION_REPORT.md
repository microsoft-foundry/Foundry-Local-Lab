# 驗證報告：SDK 及內容更新

## 範圍及摘要

本報告涵蓋英文來源的 Foundry Local 工作坊、範例及部署資源。報告記錄已完成的檢查，以及無法驗證的範圍。不包括自動產生的翻譯。

- 已更新 Python、JavaScript 及 C# SDK 範例及英文指南；未編輯自動產生的翻譯。
- Windows x64 上，數個 Python 範例使用快取的小型模型執行。預設模型評估在三個路線中均完成兩份各含五個案例的評分表；儘管工具呼叫成功，最終的 Python 及 JavaScript 工具呼叫答案仍不準確。
- Python 回歸測試及以 JavaScript 模擬工具呼叫的測試均通過。全部三個 C# 專案在主要專案選用 Agent Framework 1.28.0 後，均通過嚴格建置。隔離的 JavaScript 執行使用快取模型測試了 SDK、工具呼叫及範圍受限的 Zava 流程。
- macOS、Windows ARM64/NPU、自訂模型轉換、完整的預設模型覆蓋範圍及完整 Zava UI 流程仍未經驗證。

## 測試環境

觀察到的即時執行使用 Windows x64，配備 Intel Core Ultra 9 285H、Foundry Local CLI 0.14.0、Python 3.13.14 及 Python SDK 2.5.0。Python Agent Framework 為 `1.0.0b261106`，而 OpenAI Python SDK 為 2.54.0。已安裝的工作坊 manifest 允許使用一個版本範圍；以上是實際測試的版本。

Python SDK 2.3.1 wheel（manifest 指定的最低版本）宣告了 Whisper 範例所用的音訊匯入項目。這項靜態檢查並不能證明範例能在這個較舊版本上執行。

JavaScript 檢查使用 Node.js 24.24.0 及 OpenAI JavaScript SDK 4.104.0。初次執行使用 Foundry Local JavaScript SDK 1.2.4。其後僅使用快取的檢查，使用 SDK 2.5.0，並在工作階段暫存區另外還原 ONNX Runtime 1.32.0 及 ONNX Runtime GenAI 0.20.0。C# 建置檢查使用 .NET SDK 10.0.405。

先前的即時 Python 聊天測試在記憶體中覆寫模型別名及快取，以使用已快取的 `qwen2.5-0.5b` CPU 版本。範例檔案仍預設使用其文件所述的別名。成功的 Whisper 測試使用了 `whisper-tiny`，而非範例的預設值 `whisper-medium`；以下記錄了其後使用預設模型的嘗試。

C# 即時執行使用主要專案的工作階段本機副本，其相依項目與工作坊專案相同。該副本使用已快取的 `qwen2.5-0.5b` 或 `whisper-tiny` CPU 模型、略過執行提供者下載，並在模型缺失時停止，而不會下載。這些測試無法驗證預設別名或未修改的啟動設定。

在該副本上， `dotnet run --no-build --project <copy> -- <command>` 成功完成 `chat`, `rag`, `agent`, `multi`, `toolcall` 及 `whisper` (並明確傳入 `samples/audio/zava-customer-inquiry.wav` 通過)。 `eval` 指令在取得六個結果後，因評判器 JSON 無效而停止。程序成功結束並不能證明答案質素。

C# 頂尖專案控制台亦在工作階段本機副本中進行測試，使用已快取的小型模型、停用下載及重試，並縮短提示及 token 限制。流程已完成，但文章遭截斷，且包含不準確的說法。由於該副本位於 Git checkout 之外，因此在沒有 SourceLink metadata 的情況下建置；實際專案此前已通過嚴格建置。

JavaScript 即時執行使用隔離副本及本機副本 `qwen2.5-0.5b`。對於頂尖專案，副本以該 CPU 模型代替預設別名，要求模型已在快取中，停用下載及重試，並縮短提示及 token 限制。網頁副本亦使用臨時的 loopback 連接埠。使用 SDK 2.5.0 重複執行了範圍受限的 CLI 流程。這些執行不能證明預設模型的行為、完整的回饋迴圈或完整答案質素。

## 清單

清單涵蓋受版本控制的英文來源檔案，並指出重點測試，而非全面測試覆蓋範圍。最後提交日期指此分支。不包括自動產生的翻譯及已翻譯圖片。

| 路徑 | 類型 | 語言/執行階段 | 相依項目檔案 | 測試 | 最後提交 |
|---|---|---|---|---|---|
| `.gitignore` | 設定 | 各類 | — | N/A | 2026-03-10 |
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
| `csharp/WhisperTranscription.cs` | 範例 | .NET | `csharp/csharp.csproj` | 重點 | 2026-12-13 |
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
| `javascript/foundry-local-eval.mjs` | 範例 | Node.js | `javascript/package.json` | 重點 | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | 測試 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | 範例 | Node.js | `javascript/package.json` | 重點 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | 測試 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | 範例 | Node.js | `javascript/package.json` | 重點 | 2026-12-13 |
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
| `python/foundry-local-eval.py` | 範例 | Python | `python/requirements.txt` | 重點 | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local-rag.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | 範例 | Python | `python/requirements.txt` | 重點 | 2026-12-13 |
| `python/foundry-local-whisper.py` | 範例 | Python | `python/requirements.txt` | 重點 | 2026-12-13 |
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
| `samples/audio/generate_samples.py` | 指令碼 | Python | 請參閱音訊 README | 重點 | 2026-12-13 |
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
| `validate-npu-workaround.ps1` | 指令碼 | PowerShell | — | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | 設定 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | 應用程式 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | 應用程式 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 重點 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | 設定 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 重點 | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 測試 | .NET | — | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | 測試 | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | 測試 | Node.js | — | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | 測試 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | 使用者介面 | 瀏覽器 | — | 否 | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | 使用者介面 | 瀏覽器 | — | 否 | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | 使用者介面 | 瀏覽器 | — | 否 | 2026-03-11 |

沒有找到 `.github/` 目錄、repository CI workflow、Dependabot 設定、CodeQL workflow， `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` 或 `CONTRIBUTING.md` checkout 中的項目。未核實 repository 設定及組織層級的安全功能。

## 實驗項目與程式碼對照表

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
| 10：自訂模型 | 實驗指令及行內範例 | 實驗指令及行內範例 | 實驗指令及行內範例 |
| 11：工具呼叫 | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12：網頁使用者介面 | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13：總結 | 摘要 | 摘要 | 摘要 |

第 12 部分共用以下檔案 `zava-creative-writer-local/ui/`。第 9 部分使用 `samples/audio/`。第 1、10 及 13 部分沒有各語言專屬的範例檔案。對照表所列檔案均存在；此檢查並不代表每個程式碼片段都已執行。

## 按部分及程式語言分類的結果

| 部分 | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | 在 Windows 上觀察到 CLI 版本、目錄及模型資訊指令。未重新檢查預設互動式模型執行。 | 相同的 CLI。 | 相同的 CLI。 |
| 2–3：SDK 與聊天 | 使用快取的小型模型執行了 SDK 管理程式、模型載入、動態探索的端點及串流聊天。 | 快取模式下執行 SDK 2.5.0 原生聊天範例的副本，並串流傳回回應。該次執行未測試預設別名，而且回應包含事實錯誤。 | 設定提供者後，預設聊天範例成功執行。 |
| 4：RAG | 使用快取的小型模型執行範例。未有系統地評分輸出品質。 | 使用快取模型執行了受限的 SDK 2.5.0 副本，但內容包含檢索所得內容中沒有的安裝詳情。 | 設定提供者後，預設 RAG 範例成功執行；未有系統地評分內容的依據品質。 |
| 5–6：代理 | 使用快取的小型模型執行單一代理及多代理範例。觀察到 Agent Framework 的完整回應及串流回應；一段兩輪對話記住了第一輪提供的姓名。 | 使用快取模型完成受限的 SDK 2.5.0 單一代理及多代理呼叫；多代理輸出遭截斷。 | 設定提供者後，預設單一代理及多代理範例均成功完成；未有系統地評分輸出品質。 |
| 7：Zava 綜合專案 | 模擬代理測試涵蓋驗收及兩輪修訂。未執行完整的即時 API 管線。 | 使用快取模型的 CLI 副本完成了研究、產品查詢、撰寫及編輯，並採用 SDK 2.5.0。未測試預設設定及修訂。 | 使用快取模型的主控台副本完成了管線。文章遭截斷且包含不準確之處；預設設定及修訂仍未核實。 |
| 8：評估 | 預設模型完成了兩份各含五個案例的評分表。較早前一次小型模型執行因評審輸出無效，在產生七個結果後停止。 | 預設模型完成了兩份各含五個案例的評分表。先前一次受限的小型模型執行因評審輸出無效，在產生一個結果後停止。 | 提供者設定成功後，預設模型完成了兩份各含五個案例的評分表。先前一次快取模型執行因評審輸出無效，在產生六個結果後停止。 |
| 9：Whisper | 預設 `whisper-medium` 範例使用分塊處理，為全部六個 WAV 檔案傳回文字，但較長的逐字稿有所遺漏。未評估完整逐字稿的準確度。 | 預設 `whisper-medium` 範例使用分塊處理，為全部六個 WAV 檔案傳回文字，但較長的逐字稿有所遺漏。未評估完整逐字稿的準確度。 | 選用 CPU 的 `whisper-medium` 驗證副本在以下比較中轉錄了全部六個檔案。預設 CUDA 版本成功載入，但由於無法使用執行階段相依項目，轉錄第一個檔案時失敗。 |
| 10：自訂模型 | 未執行 Qwen3 轉換、註冊及推論。 | 未執行自訂模型推論。 | 未執行自訂模型推論。 |
| 11：工具呼叫 | 快取模型要求使用 `get_weather`；其最終答案錯誤地聲稱發生錯誤。 | 以模擬為基礎的測試涵蓋工具結果對話及直接回答。一次使用快取模型的 SDK 2.5.0 執行要求使用 `get_weather`，但其最終答案錯誤地聲稱發生錯誤。 | 驗證副本要求使用 `get_weather`，但其最終答案錯誤地聲稱發生錯誤。 |
| 12：網頁使用者介面 | 使用 Edge 執行預設 FastAPI 時，串流傳送了有效的 NDJSON 及撰寫者文字，但十分鐘內未到達編輯器。 | 使用 Edge 執行預設網頁時，串流傳送了有效的 NDJSON 及撰寫者文字，但十分鐘內未到達編輯器。 | 使用 Edge 執行預設網頁時，串流傳送了有效的 NDJSON，並到達由編輯器要求的修訂。下一次編輯器回應無效，使用者介面顯示錯誤；但所有狀態標記仍然維持 `done`。尚未核實能否成功完成。 |

第 13 部分及其餘未修改的工作坊內容不在本次重點更新審查範圍內。「未執行」不代表結果合格。

### 其他預設模型檢查

這些檢查在 Windows x64 上進行，並啟用了模型及執行提供者下載功能。這些結果不代表其他平台或硬件上的結果。

| 範疇 | 觀察結果 |
|---|---|
| Python 聊天及 RAG | 文件所述的 `phi-3.5-mini` 聊天及 RAG 範例均產生了回應。重定向聊天輸出最初因 Windows 主控台編碼而失敗；設定 `PYTHONUTF8=1` 後，聊天得以完成。未有系統地評估 RAG 回應品質。 |
| Python 工具呼叫 | 預設 `qwen2.5-0.5b` 範例要求使用天氣工具，但最終答案有誤。只修改提示的工作階段本機副本要求使用人口工具，並傳回 880 萬。重定向輸出需要 UTF-8。 |
| Python 工具呼叫 / Qwen3 | 使用 `qwen3-0.6b` 的記憶體內副本，分別根據相應提示要求使用天氣及人口工具。兩者最初都傳回空白的最終答案。其後使用更新版範例進行的天氣執行顯示了工具結果，並因答案明確為空而報錯退出。 |
| Python 工具呼叫 / Phi-4-mini | 使用……的記憶體內副本 `phi-4-mini` 下載並載入了模型，但直接返回文字形式的 JSON 函數請求，而非結構化工具呼叫。工具並未執行。 |
| Python 代理程式及 FastAPI | 初次使用預設設定啟動時，在目錄傳輸錯誤後失敗，並報告找不到所選模型。這並不能證明這些別名不存在。其後透過 FastAPI 重試，成功載入預設模型，並在無頭模式的 Edge 中提供共用介面。文章請求返回 HTTP 200 及 789 條有效的 NDJSON 記錄，包括串流輸出的撰稿人文字；研究員和市場推廣人員徽章達到 `done`，而撰稿人仍為 `running` 及編輯仍為 `waiting`。請求在十分鐘內未能完成，因此未能驗證評估器回饋循環。 |
| Python Whisper | 首次使用預設設定的 `whisper-medium` 執行在目錄傳輸錯誤後失敗。其後受保護的重試下載了模型，為全部六個 WAV 檔返回文字並成功結束；最長的檔案被分成九個片段，但輸出遺漏了大量內容。未有評估完整轉錄的準確度。 |
| Python 評估 | 初次執行因記憶體壓力而停止後，受保護的預設 `phi-3.5-mini` CPU 模型執行完成兩份各含五個案例的評分表。基準綜合分數為 0.95，專門化分數為 0.97；模型裁判給全部十個答案的評分均為 5/分（滿分 5 分）。這些自動評分並不能證明答案品質。 |
| JavaScript 聊天 | 預設 `phi-3.5-mini` 模型已下載並載入，但原生生成在為模型的 131,072 個 token 上下文分配鍵值快取時失敗。使用較小輸出上限重試後產生了答案，但在確認程序結束前，因並行檢查幾乎耗盡可用記憶體而被停止。當可用記憶體低於安全門檻時，另一次受保護的重試亦被停止。尚未驗證該上限能否修正問題。 |
| JavaScript 評估 | 預設 `phi-3.5-mini` 模型完成兩份各含五個案例的評分表。基準綜合分數為 0.95，專門化分數為 0.97；模型裁判給全部十個答案的評分均為 5/分（滿分 5 分）。這些自動評分並不能證明答案品質。 |
| JavaScript 工具呼叫 | 預設 `qwen2.5-0.5b` 範例要求呼叫天氣工具並顯示其模擬結果，但最終答案錯誤地聲稱發生錯誤。 |
| JavaScript 工具呼叫 / Qwen3 | 只將別名改為……的獨立副本 `qwen3-0.6b` 要求呼叫天氣工具並顯示結果，然後因新的明確空答案錯誤而結束。 |
| JavaScript 工具呼叫 / Phi-4-mini | 只將別名改為……的獨立副本 `phi-4-mini` 模型下載在八分鐘內未能完成後，該副本便被停止。未有測試工具呼叫。 |
| JavaScript Whisper | 預設範例使用了 `openai-whisper-medium-generic-cpu:4`，為全部六個 WAV 檔返回文字並成功結束。最長的錄音被分成九個片段；其輸出有所遺漏，且未有評估完整轉錄的準確度。 |
| JavaScript 網頁 | 預設後端最初在目錄傳輸錯誤後失敗；重試後載入了預設 CPU 模型，並在無頭模式的 Edge 中提供共用介面。文章請求返回 HTTP 200 及 724 條有效的 NDJSON 記錄，包括串流輸出的撰稿人文字；研究員和市場推廣人員徽章達到 `done`，而撰稿人仍為 `running` 及編輯仍為 `waiting`。請求在十分鐘內未能完成，因此未能驗證評估器回饋循環。 |
| C# 聊天、RAG 及代理程式 | 初始聊天設定失敗，原因是 SDK 在 CUDA 提供者下載失敗後選用了 TensorRT RTX 模型。成功設定提供者後，未經修改的 `chat`, `rag`, `agent` 及 `multi` 指令成功完成，並顯示 `phi-3.5-mini-instruct-trtrtx-gpu:2`。未有系統地評分輸出品質。 |
| C# 網頁 | 初次執行在 CUDA 提供者下載失敗後選用了 TensorRT RTX 版本；由於缺少 CUDA 程式庫，模型載入失敗。其後重試完成了提供者設定，並在無頭模式的 Edge 中提供介面。文章請求返回 HTTP 200 及 3,016 條有效的 NDJSON 記錄。編輯要求修改，因而重新執行研究及撰寫；但編輯接下來的回應無效，介面顯示錯誤，而全部四個徽章仍為 `done`. |
| C# 工具呼叫 | 其後一次執行中，執行提供者設定顯示成功，預設 `qwen2.5-0.5b` 已下載，但所選的 OpenVINO NPU 版本因實驗性 ONNX Runtime 函數無法使用而載入失敗。未能進行工具呼叫及生成最終答案。 |
| C# 評估 | 執行提供者設定顯示成功後，預設 `phi-3.5-mini-instruct-trtrtx-gpu:2` 模型完成兩份各含五個案例的評分表。基準綜合分數為 0.93，專門化分數為 0.94；模型裁判給全部十個答案的評分均為 5/分（滿分 5 分）。這些自動評分並不能證明答案品質。 |
| C# Whisper | 預設 `whisper-medium` 下載及 `openai-whisper-medium-cuda-gpu:3` 載入在設定提供者後成功。轉錄在第一個 WAV 檔上失敗：執行環境報告 `nvrtc64_120_0.dll` 缺失，並出現 cuDNN Flash Attention 圖表錯誤。 |
| 第 10 部分建置工具 | `onnxruntime-genai` 已安裝 0.20.0，但建置工具說明因缺少 `onnx_ir` 而無法使用。從已設定的套件來源安裝建置工具先決條件時，遇到 TLS 逾時及套件完整性不符。其後一次重試再次未能通過完整性檢查；沒有繞過檢查。可連線至 Hugging Face 模型設定，但未有執行轉換、快取註冊及推論。 |

### 第 9 部分長音訊後續測試

Python 和 JavaScript 的原始預設設定執行均遺漏了……中的大量內容 `zava-full-project-walkthrough.wav` 儘管有輸出最後一句。另一次有時限的 Python SDK 2.5.0 檢查，使用相同的 `openai-whisper-medium-generic-cpu:4` 模型版本及 English 選項，處理錄音中第 30 至 60 秒的片段。它只返回 `the`。將同一時段分成兩個 15 秒請求後，返回的措辭更接近生成器參考文字中的內容。這個單一片段未能確立可靠的分段時長。

在其後一次 A/B 測試前，比較項目將 <strong>按詞排序的召回率</strong> 定義為小寫 ASCII 字母數字詞語 token 的最長共同子序列，除以 `samples/audio/generate_samples.py`中的參考 token 數量。此方法不考慮大小寫及標點，但不會將口語數字或產品名稱標準化；它衡量詞語重疊，而非含義或事實準確度。若要改為 15 秒，每個已完成測試軌道的六個檔案等權平均值均須至少提升 0.05，而且任何檔案的分數不得下降超過 0.02。這些是實用篩選標準，並非統計保證。

Python、JavaScript 及 C 的工作階段本機副本# 使用 SDK 2.5.0、English 及 `openai-whisper-medium-generic-cpu:4`，在 Windows x64 上處理六個已納入版本控制的 WAV 檔；分別使用 30 秒及 15 秒片段。副本使用工作階段本機模型快取；C# 明確選用了 CPU 版本並略過提供者下載。其 15 秒批次在五分鐘保護時間停止前處理至最後一個檔案；該檔案其後於新工作階段中使用相同模型及片段時長單獨完成。三個測試軌道的四捨五入召回率分數完全相同：

| 錄音 | 30 秒 | 15 秒 |
|---|---:|---:|
| 客戶查詢 | 1.000 | 1.000 |
| 完整專案導覽 | 0.717 | 0.752 |
| 產品評價 | 0.926 | 0.543 |
| 專案規劃 | 0.876 | 0.570 |
| 支援通話 | 0.988 | 0.988 |
| 工作坊設定 | 0.940 | 0.933 |
| <strong>等權平均值</strong> | **0.908** | **0.798** |

較短的片段提升了長檔案的分數，但令另外兩個檔案的分數大幅下降，因此未能通過預先訂定的篩選標準，範例仍保留 30 秒片段。每種設定僅在單一 CPU 版本上執行一次，而 C# 的最後一個檔案是在另一個工作階段中執行；這些結果不能證明普遍的效能相若、準確度或遺漏內容的原因。請對照錄音檢查完整轉錄內容。

### 第 8 部分重複比較

每個測試軌道另以未經修改的預設模型執行一次評估，在同一部 Windows x64 電腦上依次進行，並使用與上述已完成執行相同的資料集、提示變體、SDK 版本及模型版本。Python 和 JavaScript 使用 `Phi-3.5-mini-instruct-generic-cpu:2`；C# 使用 `phi-3.5-mini-instruct-trtrtx-gpu:2`。三次重複測試均已完成。

重複測試前，此檢查為畫面顯示的四捨五入分數訂定了實用篩選容差：綜合分數的絕對差異最多為 0.05、每項規則分數最多為 0.10，而每項 1 至 5 分的裁判評分最多相差一分。綜合分數門檻是五個百分點的篩選標準；規則分數門檻容許離散關鍵詞涵蓋率的小幅變動，而裁判評分門檻則容許相差一個序位。這些是比較標準，並非經統計確立的界限或品質保證。

| 測試軌道 | 基準綜合分數：首次 → 重複 | 專門化綜合分數：首次 → 重複 | 逐案例比較 |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | 全部十項規則分數、裁判評分、關鍵詞比例及長度/違禁詞檢查均沒有變化。 |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | 全部十項規則分數、裁判評分、關鍵詞比例及長度/違禁詞檢查均沒有變化。 |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | 十項規則分數中有七項變動；其中三項超出 0.10 的案例容差。全部十項裁判評分仍為 5/分（滿分 5 分），長度檢查亦沒有變化。一項違禁詞檢查由不合格變為合格。 |

對於 C#，變動的規則分數為：基準案例 2：0.87 → 1.00、案例 3：0.93 → 0.87，以及案例 4：0.87 → 1.00；專門化案例 1：1.00 → 0.93、案例 2：1.00 → 0.93、案例 3：0.87 → 0.93，以及案例 4：0.67 → 0.93。違禁詞檢查的變動出現在專門化案例 4。所有綜合分數的變動均在 0.05 篩選標準範圍內；C# 的個案層面變動超出了其規則分數篩選標準，儘管整體分數符合標準。這些範例並未訂定整體個案合格門檻。

這些是每個測試軌道各執行兩次所得的觀察結果，並不能證明普遍的可重現性或事實準確度。顯示分數相同並不能證明模型回應完全一致。

## 檢查及限制

| 檢查項目 | 結果 |
|---|---|
| `python -m unittest discover -s python/tests -v` | 15 項重點 Python 測試全部通過，包括工具結果輸出及空答案處理、音訊生成器錯誤處理、裁判解析、長 WAV 分段、撰稿人串流清理，以及協調器修改指令框架。 |
| Capstone 編輯器回歸檢查 | 兩項 Python 測試、兩項 JavaScript 測試及一個 C# 測試框架涵蓋已接受、已修改及格式錯誤的編輯決定。Python 和 JavaScript 測試亦涵蓋初始及修改流程中的錯誤事件。兩個 C# Capstone 專案均在將警告視為錯誤的設定下成功建置。 |
| WAV 分段回歸檢查 | 九項已設定的跨軌道測試全部通過，包括六個已納入版本控制的 WAV 標頭、標準及填補片段、逐位元組 PCM 保留，以及 JavaScript 和 C#中的格式錯誤輸入拒絕處理。未設定測試框架時，僅執行 JavaScript 的測試通過四項，並略過五項跨軌道案例。 |
| Python 編譯 | 全部 20 個受版本控制的英文原始碼 Python 檔案，均使用隔離且較短的輸出路徑成功編譯。 |
| Python 網頁冒煙測試 | 使用模擬代理程式時，FastAPI 測試用戶端為一篇經過兩次修改的文章請求返回相符的共用介面檔案及 30 條有效 NDJSON 記錄。此測試未有使用即時模型或瀏覽器。 |
| `node --test` 針對工具呼叫及評估測試 | 在隔離安裝的 SDK 2.5.0 上，五項測試全部通過，包括新增的空答案回歸測試；API 回應均為模擬。 |
| JavaScript 相依項檢查 | 兩個 JavaScript manifest 的臨時安裝均解析出 SDK 2.5.0 及其宣告的相依性限制。對兩個已解析相依圖進行的公告查詢均未發現問題；公告來源是否完整則未知。沒有產生任何儲存庫鎖定檔。 |
| `node --check` | 全部 18 個 JavaScript 檔案均通過語法檢查。將相符的原生負載還原至臨時目錄後，隔離的 SDK 探測及選定的快取模型執行均成功啟動。 |
| JavaScript 網頁冒煙測試 | 使用……啟動的隔離副本 `node --no-warnings server.mjs` 及一個快取模型。有時限的 `POST /api/article` 返回 200，並包含管線及部分撰稿人事件。修正路徑後， `GET /` 及 `GET /app.js` 返回 200，且介面檔案相符；沒有再次執行 POST。 |
| `dotnet build -warnaserror` | 兩個 Capstone 專案在更新建置相依項後均成功還原及建置。主專案使用 Agent Framework 1.28.0 及 OpenAI 2.15.0 成功還原及建置。原先選定的最新穩定版本 1.29.0 無法從已設定來源取得 (`NU1102`)；其執行階段行為尚未驗證。 |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | 根據目前的來源，命令回報沒有易受攻擊的套件。這並不能證明這些來源包含完整的公告資料庫。 |
| 主專案相容性建置 | 使用第 2 部分目錄、第 5 部分對話及第 6 部分標題片段建置的工作階段本機副本，採用 Agent Framework 1.28.0。另一個測試程式以此副本通過了 12 個 judge-parser 個案。 |
| C# no-RID 檢查 | 在 Windows x64 上，移除 `RuntimeIdentifier` 屬性的工作階段本機專案副本，在將警告視為錯誤的情況下成功建置。其後使用 SDK 2.5.0 執行了快取模型聊天；ARM64 和 macOS 尚未驗證。 |
| Ruff | Python 範例、測試、音訊產生器及 capstone API 通過了 `ruff check` 修正九項問題後。 |
| 文件 | Markdown 和 HTML 本機連結、圖片參照及本機錨點檢查，在 136 個參照中未發現失效項目。修正平台連結後，58 個公開 URL 及其參照的錨點均成功回應。九個本機範例、三個 XML 命名空間識別碼及一個套件服務 URL 不在檢查範圍內。此檢查並未涵蓋所有 Markdown 連結格式，也沒有執行每個程式碼片段。 |
| 圖片及音訊資產 | 所有 18 張已追蹤圖片均可解析為 SVG，或通過 PNG CRC 和影像串流檢查。所有六個已追蹤 WAV 檔案的標頭均可讀取。Windows 暫存測試使用 pyttsx3 2.99 產生六個 WAV 檔案；更新後的指令碼另行產生並檢查了一個短 WAV，並在第二次執行時正確略過它。 |
| Mermaid CLI | 在停用指令碼的情況下，從根目錄資訊清單進行暫存安裝，並使用現有的本機 Edge 瀏覽器將小型測試圖表轉換為 SVG。儲存庫沒有已追蹤的 `.mmd` 原始碼檔案。 |
| 產生的資產 | 更新提交中沒有包含翻譯檔案、模型資產或產生的音訊。 |
| NPU 驗證指令碼 | `tests/validate-npu-workaround.tests.ps1` 在 Windows PowerShell 和 PowerShell 7 中，以模擬成功和失敗案例測試均通過。在 Windows x64 上，實際預檢在執行範例之前便停止於 `NU1102` 因此無法確認 NPU 是否能執行。 |

首次未分塊的 Python Whisper 請求截斷了一段 34.9 秒的錄音。使用分塊後，一段 251.8 秒的錄音成功處理至最後一句。使用僅含快取的 `whisper-tiny` 驗證副本，三條技術路線均為全部六個隨附錄音提供了文字。這是覆蓋率有所改善的證據，並非完整的轉錄品質或跨語言一致性測試。JavaScript 和 C# 現可定位 RIFF 格式區塊及資料區塊；Python 使用標準 `wave` 剖析器。

六個檔案的檢查所用命令為 `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` 和 `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`。副本使用隨附的 WAV 目錄和已快取的 CPU 模型，並拒絕下載模型；這些檢查並未測試預設 `whisper-medium` 設定。由於另外兩項測試缺少檢出依賴項，完整的 JavaScript 測試探索執行受阻；指定的 WAV 和編輯器測試則通過。

評估範例現可接受裸 JSON 分數，或非 JSON 文字中可明確識別的分數，並會在缺少推理內容時作出回報。其他無效的 judge 回應會令執行停止，而不是產生預設分數。經審閱的實驗室沿用現有工作坊結構，並加入指定說明及注意事項，但並未一致地滿足完整的初學者寫作清單，包括循序漸進的程式碼範例和章節引言。聲稱完全符合風格要求前，仍需進一步進行教學設計審閱。

## Issue 和 pull request 狀態

2026-12-13 的唯讀查詢回傳三個開啟中的 issue、沒有開啟中的 pull request，且過去 90 天沒有關閉任何 issue。三個開啟中的 issue 均沒有標籤或指派對象； ##7 已超過 60 天沒有活動。以下建議並非 GitHub 操作。

| Issue | 部分 / 語言 | 類別 | 嚴重程度 | 狀態 | 重複 / 上游 | 建議採取的行動 |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API 變更 | 高 | 已確認與 `origin/main`一致：所報告的 0.x 依賴項和匯入內容仍然存在。更新分支已將範例遷移。 | — | 審閱遷移內容後，再決定是否關閉。 |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | 安裝 / Windows ARM64 | 硬件 / 安裝程式 | 高 | 未能在 ARM64 上重現原本的安裝失敗。所報告的發行資產在 HEAD 請求中回傳 HTTP 200。 | 與 ##30 相關；尚未確認底層問題是否相同。 | 在決定如何處理前，請要求對方提供新的 ARM64 安裝結果。 |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | 安裝 / Windows x64 | 安裝程式 | 高 | 原始截圖顯示 404。所報告的發行資產在 HEAD 請求中回傳 HTTP 200；未有嘗試重新安裝。 | 與 ##29 相關；架構不同。 | 在決定如何處理前，請要求對方提供新的 x64 安裝結果。 |

| PR | 標題 | 類型 | CI | 衝突 | 風險 | 建議採取的行動 |
|---|---|---|---|---|---|---|
| — | 查詢沒有回傳開啟中的 pull request | — | — | — | — | 無需採取行動。 |

沒有新增標籤、留言、關閉或合併項目。以上 issue 狀態只是某一時點的快照，並非全面重現。

## 內容及驗證結果

| ID | 範圍 | 發現 | 類別 | 嚴重程度 | 處理決定 / 證據 | 相關 issue |
|---|---|---|---|---|---|---|
| C1 | 第 8 部分 / 所有技術路線 | Judge 輸出可能導致 Python 當機，或靜默產生預設分數。 | 範例失效 | 中 | 已修正剖析方式，並新增針對性的 Python 和 JavaScript 測試。預設模型執行及一次重複執行，均在全部三條技術路線中完成兩份評分表；較早的小型模型執行則因 judge 輸出無效而停止。C# 在重複執行中顯示個別案例有所差異；更廣泛的可重現性仍未驗證。 | — |
| C2 | 第 10 部分 | 連結的 Olive recipes 儲存庫回傳 HTTP 404。 | 連結失效 | 低 | 已將連結改為可連線的 Olive 文件；目前的 Microsoft Learn 指南仍連往無法使用的儲存庫。可考慮向上游回報，但尚未提交。 | — |
| C3 | NPU 驗證指令碼 | 指令碼使用硬編碼的本機檢出路徑，並斷言歷史上的裝置、版本及執行結果。 | 指令碼 | 中 | 已修正路徑及回報方式、加入建置預檢，並將日誌指標標示為未能作出定論。實際 NPU 執行仍受阻。 | — |
| C4 | C# / 主專案 | 已設定的套件來源無法提供 Agent Framework 1.29.0。 | 依賴項可用性 | 高 | 已選用穩定版 1.28.0；實際專案已成功還原及建置，並以快取模型副本測試了 Agent Framework 的完整及串流呼叫。較新版本及預設模型執行仍未驗證。 | — |
| C5 | JavaScript / 所有範例及 capstone | 停用指令碼的 SDK 安裝並未包含完整的原生執行階段套件。 | 環境 / SDK 安裝 | 高 | 已在暫存環境中另外還原相符的原生套件；SDK 2.5.0 啟動及指定的快取模型執行均成功。預設安裝及其餘範例仍未驗證。 | — |
| C6 | 安裝 / Windows | 曾回報 ARM64 和 x64 的安裝程式回傳 404。 | 模型 / 執行階段安裝 | 高 | 兩個歷史資產 URL 在 HEAD 請求中均回傳 HTTP 200；未有重新測試套件安裝及 ARM64 執行。 | #29, #30 |
| C7 | 第 12 部分 / JavaScript | 網頁伺服器將共用 UI 解析至 `src` 而不是 capstone 根目錄，因此靜態請求回傳 404。 | 應用程式失效 | 中 | 已修正 UI 相對路徑；獨立伺服器成功回傳相符的 HTML 和 JavaScript 檔案。 | — |
| C8 | 第 9 部分 / 音訊產生器 | 即使 WAV 檔案不存在或是空檔，指令碼仍會回報成功完成。 | 指令碼失效 | 中 | 已在輸出不存在或為空時觸發錯誤、在失敗時停止引擎，並新增針對性測試。 | — |
| C9 | 第 9 部分 / JavaScript | 使用 SDK 1.2.4 和 2.5.0 時，短錄音轉錄結果有可讀文字，但未提供音訊時長。 | SDK / API 行為 | 低 | 考慮向上游回報前，先根據目前的 SDK 合約比較時長中繼資料。 | — |
| C10 | 第 7 及第 12 部分 / Python | 修訂通知採用 tuple，而最終評估陣列缺少行終止符，破壞了 NDJSON 的訊框格式；亦遺漏最後一次修訂的完成事件。 | 應用程式失效 | 中 | 已修正訊框格式及最終狀態事件；針對性測試涵蓋接受結果、兩次修訂及模擬 HTTP 回應。即時執行串流輸出了有效 NDJSON，但在十分鐘內未能到達編輯器。 | — |
| C11 | 第 7 及第 12 部分 / 所有技術路線 | 無效的編輯器輸出被視為接受，導致未經審閱的文章看似已獲批准。 | 應用程式失效 | 高 | 已在 Python、JavaScript 及兩個 C# 應用程式中拒絕無效或無法識別的決定；網頁後端會輸出錯誤。針對性離線測試涵蓋各條技術路線。 | — |
| C12 | 第 9 部分 / JavaScript 和 C# | 分塊器假設 WAV 標頭為 44 個位元組，但六個隨附錄音的音訊資料均從第 46 個位元組開始。 | 範例失效 | 中 | 已解析 RIFF 區塊並保留 PCM 音訊影格；跨技術路線測試會逐位元組比較分塊資料，而快取模型驗證副本已轉錄全部六個檔案。 | — |
| C13 | 原生 JavaScript 聊天 | 預設 `phi-3.5-mini` 在 Windows x64 上無法為內容快取配置記憶體，生成失敗。 | SDK / 模型行為 | 高 | 已新增疑難排解指引；降低輸出上限仍未能證明預設執行安全且可完成。向上游提交報告前，應重現並調查內容配置問題。 | — |
| C14 | C# / 執行提供者 | 提供者及模型選擇導致推論失敗。 | SDK / 提供者選擇 | 高 | CUDA 提供者設定失敗並選用了 TensorRT RTX 模型後，預設聊天及網頁啟動最初均告失敗；其後在提供者設定完成後，評估執行成功。工具呼叫的 OpenVINO NPU 變體因實驗性執行階段函式不可用而失敗。預設 CUDA Whisper 在推論期間因缺少 NVRTC 及出現 cuDNN 錯誤而失敗。單獨下載 CPU 變體時，八個候選地區全部失敗，因此未加入後備方案。 | — |
| C15 | 第 11 部分 / 所有技術路線 | 實驗室要求學員將答案與工具結果比較，但範例沒有顯示傳回的結果。 | 範例輸出 | 中 | 已在全部三條技術路線中，於最終答案前輸出每項模擬工具結果。Python 和 JavaScript 輸出回歸測試均通過，預設 Python 執行亦顯示了結果，而 C# 通過了嚴格建置；C# 即時輸出仍未驗證。 | — |
| C16 | 第 11 部分 / 所有技術路線 | 模型在工具呼叫後可能傳回空白答案文字，而範例仍會回報程序成功，或沒有顯示有用答案。 | 範例錯誤處理 | 中 | 已將直接回答或工具呼叫後的空白答案回報為錯誤。針對性 Python 和 JavaScript 測試涵蓋這兩種路徑，而即時 Qwen3 檢查則在兩條技術路線中測試了工具呼叫後的錯誤。C# 通過了嚴格建置，但其即時回答路徑仍未驗證。 | — |
| C17 | 第 12 部分 / 共用 UI | C 發生編輯器錯誤後# 的修訂期間，UI 顯示了錯誤，但全部四個代理程式徽章仍顯示 `done`. | 狀態回報 | 中 | 已在所有技術路線的修訂期間加入研究員開始事件，並在 C# 及 JavaScript 修訂流程中加入編輯器開始事件。在 Edge 中以確定性的 JavaScript 修訂後錯誤串流進行測試時，畫面顯示錯誤，且編輯器徽章維持 `running`，而非 `error`。共用 UI 錯誤狀態處理及通過的瀏覽器回歸測試仍待完成。 | — |
| C18 | 第 9 部分 / 長音訊 | 預設 Python 和 JavaScript 轉錄雖然處理到最後一句，但仍遺漏了大量內容。 | 模型 / SDK 行為 | 高 | 六個檔案、三條技術路線的 CPU 比較顯示，15 秒分塊改善了一個長檔案的分數，但令另外兩個分數大幅下降。因此保留 30 秒分塊並加入學員指引；成因、可靠的分塊策略及更廣泛的一致性仍未驗證。 | — |

歷史已知問題 1–3 和 5 連往已標示為完成的上游報告；這些報告的關閉狀態並不能證明目前的 SDK 已在 Snapdragon 硬件上驗證。目前的 SDK 2.5.0 套件包含 `net8.0`, `net9.0` 及 `netstandard2.0` 組件。JavaScript Whisper 問題仍未驗證，亦沒有已確認相符的 issue 連結。

## 安全性審查

我們進行了範圍明確的私下審查，檢查更新內容及相關儲存庫界線。審查未能確認更新特有且可被利用的問題。對分支提交修補內容進行的 regex 掃描，未發現符合已測試私密金鑰、權杖及連線字串模式的項目；二進位內容及無法識別的密碼格式不在檢查範圍內。較早的歷史記錄檢查涵蓋 1,654 個文字 blob，但略過了 611 個二進位 blob，以及兩個超過 2 MiB 的 blob。兩項檢查均不能取代專門的完整歷史記錄密碼掃描。

GitHub Advisory Database 查詢涵蓋本機 Python 驗證環境，以及已快取 npm 和 NuGet 依賴項圖中的 359 個不同版本。結果已私下保留，供維護人員審閱。這些只是已解析版本的快照，並非對資訊清單允許的所有版本或所有特定平台依賴項進行審核。無法確認儲存庫的安全設定。

## 參考資料

- [Foundry Local SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK 遷移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local 原生音訊指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local 自訂模型編譯指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI 模型建置工具](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## 建議的後續步驟

1. 驗證主要的 C# # 專案的預設模型，並在查閱版本說明後考慮採用較新的 Agent Framework 版本。
2. 在 Windows 和 macOS 上執行每個預設模型範例及所有 Zava 後端，包括串流、修訂、評估、轉錄和工具呼叫結果品質。記錄模型變體和硬件。
3. 端對端驗證 Qwen3 轉換和註冊流程，或以經驗證且最新的操作方法取代。
4. 在相關硬件上重新檢查歷史已知問題。在聲稱已完成全儲存庫驗證前，完成獨立的問題、拉取要求和私密安全工作流程。
5. 在 Windows 和 macOS 上新增不依賴模型的拉取要求工作流程，以還原相依項目、編譯及檢查 Python、執行指定的 Python 和 JavaScript 測試、檢查 JavaScript 語法，並建置全部三個 C# 專案。新增 C# 冒煙測試。

## 維護人員行動清單

- **拉取要求:** 較早的快照顯示沒有開啟中的拉取要求。現在已開啟的更新為 #31；合併前請檢視其中列出的驗證缺口。
- **問題:** 請 #29 和 #30 的回報者重新嘗試各自的安裝。檢視 #7 的遷移情況，再決定是否關閉。未經維護人員確認，不建議關閉或合併。
- **上游:** Microsoft Learn 的自訂模型指南連結至一個無法使用的 Olive recipes 儲存庫。確認適當的渠道後，向上游回報該文件連結問題；目前尚未提交上游問題。
- **社群健康與安全:** 考慮採用標準的 Microsoft `SECURITY.md` 及貢獻/支援指引。尚未確認儲存庫的安全設定。維護人員應視乎情況，確認並啟用 Dependabot 警示和安全性更新、具推送保護功能的密碼掃描，以及 CodeQL。
- **密碼:** 未能進行專用的完整歷史記錄密碼掃描，因此無法就輪換密碼作出結論。
- **執行階段和模型:** 完成預設模型測試，尤其是原生 JavaScript 配置及 C# 提供者選擇案例；macOS 和 NPU 測試仍未經驗證。另行評估較新的 Agent Framework 版本。

### 上游回報草稿

以下上游候選內容僅為草稿。提交前請確認正確的儲存庫並重現相關行為。

**原生 JavaScript 內容配置**

> **標題:** 預設 Phi-3.5 原生聊天嘗試配置大型內容快取
>
> 在 Windows x64 上，Foundry Local JavaScript SDK 2.5.0 載入了 `Phi-3.5-mini-instruct-generic-cpu:2`，但 `ChatSession.processStreamingRequest()` 未能為 131,072 個 token 的內容配置鍵值快取。設定輸出上限後，仍未能確認執行已完成。請說明如何限制原生內容配置，以及模型回報的內容長度是否符合預期。

**C# 感知提供者的模型選擇**

> **標題:** CUDA 提供者設定失敗後選取了 TensorRT RTX 變體
>
> 在 Windows x64 上，Foundry Local C# SDK 2.5.0 的 CUDA 提供者下載失敗，但其他提供者已註冊。預設 `phi-3.5-mini` 查找選取了 TensorRT RTX 變體，但載入時因缺少 `onnxruntime-genai-cuda.dll` 而失敗。請說明在提供者僅部分完成設定後，應用程式應如何選擇可用的變體。

<strong>自訂模型文件連結</strong>

> **標題:** 自訂模型編譯指南連結至無法使用的 Olive recipes
>
> Foundry Local 自訂模型編譯指南連結至 Olive recipes 儲存庫；檢查時該連結回傳 HTTP 404。請確認目前的 recipes 位置並更新連結。工作坊暫時改為連結至 Olive 文件。

**JavaScript 音訊時長中繼資料**

> **標題:** 釐清原生音訊轉錄所回傳的時長中繼資料
>
> 在 Windows x64 上，使用 Foundry Local JavaScript SDK 2.5.0 進行僅快取檢查時，短 WAV 檔案回傳了轉錄文字，但未觀察到音訊時長。請確認是否預期會有時長中繼資料；如果有，請說明如何取得。提交前請使用目前的 SDK 重現問題。 `whisper-tiny`，

**Whisper 長音訊遺漏內容**

> **標題:** Whisper medium 可能會遺漏 30 秒音訊請求中的大部分內容
>
> 在 Windows x64 上，使用 Python SDK 2.5.0 和 `openai-whisper-medium-generic-cpu:4`，工作坊的 `zava-full-project-walkthrough.wav` 30–60 秒區間僅回傳 `the` （使用英文選項）。對同一區間分別發出兩個 15 秒請求，回傳的語音內容明顯較多。未修改的 Python 和 JavaScript 範例在完整輸出中也遺漏了部分內容。請調查預期的請求時長，以及此行為是否僅限於特定模型變體或執行階段。這是草稿；尚未提交上游問題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->