# 驗證報告：SDK 與內容更新

## 範圍與摘要

本報告涵蓋 Foundry Local 工作坊、範例及部署資源的英文來源內容。報告記錄已完成的檢查，以及無法驗證的項目。不包含產生的翻譯。

- 已更新 Python、JavaScript 和 C# SDK 範例及英文指南；未編輯產生的翻譯。
- 在 Windows x64 上，使用快取的小型模型執行了數個 Python 範例。預設模型評估在三個追蹤中都完成了兩個各含五個案例的評分表；儘管工具呼叫成功，最終的 Python 和 JavaScript 工具呼叫答案仍不正確。
- Python 迴歸測試和以 JavaScript 模擬為基礎的工具呼叫測試皆已通過。三個 C# 專案在為主要專案選用 Agent Framework 1.28.0 後，皆通過嚴格建置。隔離的 JavaScript 執行使用快取模型測試了 SDK、工具呼叫及受限的 Zava 管線。
- macOS、Windows ARM64/NPU、自訂模型轉換、完整的預設模型涵蓋範圍，以及完整的 Zava UI 管線仍未經驗證。

## 測試環境

觀察到的實際執行使用 Windows x64、Intel Core Ultra 9 285H、Foundry Local CLI 0.14.0、Python 3.13.14 和 Python SDK 2.5.0。Python Agent Framework 為 `1.0.0b261106`，而 OpenAI Python SDK 為 2.54.0。已安裝的工作坊資訊清單允許一系列版本；以上是實際測試的版本。

Python SDK 2.3.1 wheel（資訊清單中允許的最低版本）宣告了 Whisper 範例使用的音訊匯入項目。這項靜態檢查並不能證明範例可在這個較舊版本上執行。

JavaScript 檢查使用 Node.js 24.24.0 和 OpenAI JavaScript SDK 4.104.0。初次執行使用 Foundry Local JavaScript SDK 1.2.4。後續僅使用快取的檢查，則在工作階段暫存區分別還原 SDK 2.5.0、ONNX Runtime 1.32.0 和 ONNX Runtime GenAI 0.20.0。C# 建置檢查使用 .NET SDK 10.0.405。

先前的實際 Python 聊天測試在記憶體中覆寫模型別名和快取，以使用快取的 `qwen2.5-0.5b` CPU 變體。範例檔案仍預設使用文件所述的別名。成功的 Whisper 測試使用了 `whisper-tiny`，而非範例的預設值 `whisper-medium`；後續預設模型的嘗試記錄如下。

C# 實際執行使用主要專案的工作階段本機副本，其相依性與工作坊專案相同。該副本使用快取的 `qwen2.5-0.5b` 或 `whisper-tiny` CPU 模型，略過執行提供者下載，並在模型不存在時直接失敗，而非下載模型。這些執行無法驗證預設別名或未修改的啟動組態。

在該副本上， `dotnet run --no-build --project <copy> -- <command>` 成功完成 `chat`, `rag`, `agent`, `multi`, `toolcall` 和 `whisper` (，並明確傳入 `samples/audio/zava-customer-inquiry.wav` 後通過)。 `eval` 命令在取得六個結果後，因評審 JSON 無效而停止。程序成功結束並不能證明答案品質。

C# 頂石專案主控台也在工作階段本機副本中進行測試，使用快取的小型模型、停用下載和重試，並縮短提示和 token 限制。管線雖已完成，但文章遭到截斷，且包含不正確的說法。由於副本位於 Git 工作目錄之外，因此在未包含 SourceLink 中繼資料的情況下建置；實際專案先前已通過嚴格建置。

JavaScript 實際執行使用隔離副本，以及本機副本的 `qwen2.5-0.5b`。頂石專案的副本以該 CPU 模型取代預設別名，要求模型已在快取中，停用下載和重試，並縮短提示和 token 限制。網頁副本也使用暫時的迴路通訊埠。使用 SDK 2.5.0 重複執行了受限的 CLI 管線。這些執行無法證明預設模型的行為、完整的回饋迴圈或完整的答案品質。

## 清單

清單涵蓋受版本控制的英文來源檔案，並標示專項測試，而非全面的測試涵蓋範圍。最後提交日期是指此分支。排除產生的翻譯和翻譯後的圖片。

| 路徑 | 類型 | 語言/執行階段 | 相依性檔案 | 測試 | 最後提交 |
|---|---|---|---|---|---|
| `.gitignore` | 組態 | 各式 | — | N/A | 2026-03-10 |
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
| `csharp/WhisperTranscription.cs` | 範例 | .NET | `csharp/csharp.csproj` | 專項 | 2026-12-13 |
| `csharp/csharp.csproj` | 組態 | .NET | `csharp/csharp.csproj` | 否 | 2026-12-13 |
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
| `javascript/foundry-local-eval.mjs` | 範例 | Node.js | `javascript/package.json` | 專項 | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | 測試 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | 範例 | Node.js | `javascript/package.json` | 專項 | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | 測試 | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | 範例 | Node.js | `javascript/package.json` | 專項 | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | 測試 | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/foundry-local.mjs` | 範例 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
| `javascript/package.json` | 組態 | Node.js | `javascript/package.json` | 否 | 2026-12-13 |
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
| `package.json` | 組態 | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | 範例 | Python | `python/requirements.txt` | 專項 | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local-rag.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | 範例 | Python | `python/requirements.txt` | 專項 | 2026-12-13 |
| `python/foundry-local-whisper.py` | 範例 | Python | `python/requirements.txt` | 專項 | 2026-12-13 |
| `python/foundry-local-with-agf.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/foundry-local.py` | 範例 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/requirements.txt` | 組態 | Python | `python/requirements.txt` | 否 | 2026-12-13 |
| `python/tests/test_audio_generator.py` | 測試 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | 測試 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | 測試 | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | 測試 | Python | `python/requirements.txt` | 否/不適用 | 2026-12-13 |
| `python/tests/test_whisper_response.py` | 測試 | Python | `python/requirements.txt` | 否/不適用 | 2026-12-13 |
| `python/tests/test_writer_stream.py` | 測試 | Python | `python/requirements.txt` | 否/不適用 | 2026-12-13 |
| `samples/audio/README.md` | 資源 | 音訊/文件 | 請參閱音訊 README | 否 | 2026-03-11 |
| `samples/audio/generate_samples.py` | 指令碼 | Python | 請參閱音訊 README | 聚焦 | 2026-12-13 |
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
| `validate-npu-workaround.ps1` | 指令碼 | PowerShell | — | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | 應用程式 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | 設定 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | 應用程式 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | 應用程式 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 設定 | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 聚焦 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | 設定 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 聚焦 | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | 應用程式 | Node.js | `zava-creative-writer-local/src/javascript/package.json` | 否 | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 測試 | .NET | — | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | 測試 | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | 測試 | Node.js | — | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | 測試 | Python | `zava-creative-writer-local/src/api/requirements.txt` | 否/不適用 | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | 使用者介面 | 瀏覽器 | — | 否 | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | 使用者介面 | 瀏覽器 | — | 否 | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | 使用者介面 | 瀏覽器 | — | 否 | 2026-03-11 |

未找到 `.github/` 目錄、儲存庫 CI 工作流程、Dependabot 設定、CodeQL 工作流程 `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` 或 `CONTRIBUTING.md` 是在 checkout 中找到。未驗證儲存庫設定與組織層級的安全性功能。

## 實驗單元與程式碼對照表

| 部分 | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | CLI 練習 | CLI 練習 | CLI 練習 |
| 2–3：SDK 與聊天 | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4：RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5：單一代理程式 | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6：多代理程式 | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7：Zava 專題實作 | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8：評估 | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9：Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10：自訂模型 | 實驗單元指令與行內範例 | 實驗單元指令與行內範例 | 實驗單元指令與行內範例 |
| 11：工具呼叫 | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12：Web 使用者介面 | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13：總結 | 摘要 | 摘要 | 摘要 |

第 12 部分共用 `zava-creative-writer-local/ui/`第 9 部分使用 `samples/audio/`第 1、10 和 13 部分在各語言中都沒有專屬的範例檔案。對應的檔案確實存在；此檢查無法證明每個程式碼片段都已執行。

## 依部分與學習路徑分類的結果

| 部分 | Python | JavaScript | C# |
|---|---|---|---|
| 1：CLI | 在 Windows 上觀察到 CLI 版本、目錄和模型資訊指令。未重新檢查預設的互動式模型執行。 | 相同的 CLI。 | 相同的 CLI。 |
| 2–3：SDK 與聊天 | 使用快取的小型模型，執行了 SDK 管理器、模型載入、動態探索的端點和串流聊天。 | 以快取限定的 SDK 2.5.0 原生聊天範例副本成功串流回應。該次執行未測試預設別名，且回應包含事實錯誤。 | 完成提供者設定後，預設聊天範例成功執行。 |
| 4：RAG | 使用快取的小型模型執行範例。未系統性評分輸出品質。 | 以快取模型執行了受限的 SDK 2.5.0 副本，但輸出包含檢索內容中沒有的安裝細節。 | 完成提供者設定後，預設 RAG 範例成功執行；未系統性評分依據檢索內容生成回答的品質。 |
| 5–6：代理程式 | 使用快取的小型模型執行單一代理程式和多代理程式範例。觀察到 Agent Framework 完整回應與串流回應；兩輪工作階段記住了第一輪提供的名稱。 | 使用快取模型完成受限的 SDK 2.5.0 單一代理程式和多代理程式呼叫；多代理程式輸出遭截斷。 | 完成提供者設定後，預設的單一代理程式和多代理程式範例皆成功執行；未系統性評分輸出品質。 |
| 7：Zava 專題實作 | 模擬代理程式測試涵蓋驗收和兩輪修訂。未執行完整的即時 API 管線。 | 使用快取模型的受限 CLI 副本透過 SDK 2.5.0 完成研究、產品查詢、撰寫和編輯。未測試預設設定和修訂。 | 使用快取模型的受限主控台副本完成整個管線。文章遭截斷且包含不準確內容；預設設定和修訂仍未驗證。 |
| 8：評估 | 預設模型完成了兩組各含五個案例的評分表。先前的小型模型執行因評審輸出無效，在七筆結果後停止。 | 預設模型完成了兩組各含五個案例的評分表。先前受限的小型模型執行因評審輸出無效，在一筆結果後停止。 | 提供者設定成功後，預設模型完成了兩組各含五個案例的評分表。先前的快取模型執行因評審輸出無效，在六筆結果後停止。 |
| 9：Whisper | 預設 `whisper-medium` 範例以分塊方式為全部六個 WAV 檔傳回文字，但較長的逐字稿有遺漏。未評估完整逐字稿的準確度。 | 預設 `whisper-medium` 範例以分塊方式為全部六個 WAV 檔傳回文字，但較長的逐字稿有遺漏。未評估完整逐字稿的準確度。 | 選用 CPU 的 `whisper-medium` 驗證副本在下方的比較中轉錄了全部六個檔案。預設 CUDA 變體已載入，但因執行階段相依性無法使用，轉錄在第一個檔案上失敗。 |
| 10：自訂模型 | 未執行 Qwen3 轉換、註冊和推論。 | 未執行自訂模型推論。 | 未執行自訂模型推論。 |
| 11：工具呼叫 | 快取模型要求使用 `get_weather`；其最終回答錯誤地聲稱發生錯誤。 | 以模擬為基礎的測試涵蓋工具結果對話和直接回答。使用快取模型執行的 SDK 2.5.0 測試要求使用 `get_weather`，但其最終回答錯誤地聲稱發生錯誤。 | 驗證副本要求使用 `get_weather`，但其最終回答錯誤地聲稱發生錯誤。 |
| 12：Web 使用者介面 | 預設 FastAPI 執行在 Edge 中串流了有效的 NDJSON 和撰寫者文字，但十分鐘內未抵達編輯器。 | 預設 Web 執行在 Edge 中串流了有效的 NDJSON 和撰寫者文字，但十分鐘內未抵達編輯器。 | 預設 Web 執行在 Edge 中串流了有效的 NDJSON，並抵達由編輯器要求的修訂步驟。下一個編輯器回應無效，使用者介面顯示錯誤；然而所有徽章仍保持 `done`。尚未驗證是否能成功完成。 |

第 13 部分及其餘未修改的工作坊內容不在此次聚焦更新審查範圍內。「未執行」不代表通過。

### 其他預設模型檢查

這些檢查是在 Windows x64 上執行，並啟用模型和執行提供者下載。這些結果不代表其他平台或硬體上的結果。

| 範圍 | 觀察結果 |
|---|---|
| Python 聊天與 RAG | 文件記載的 `phi-3.5-mini` 聊天和 RAG 範例皆產生了回應。重新導向聊天輸出時，最初因 Windows 主控台編碼而失敗；設定 `PYTHONUTF8=1` 後，聊天順利完成。未系統性評估 RAG 回應品質。 |
| Python 工具呼叫 | 預設 `qwen2.5-0.5b` 範例要求使用天氣工具，但給出了錯誤的最終回答。僅修改提示詞的工作階段本機副本要求使用人口工具，並回傳 880 萬。重新導向輸出需要 UTF-8。 |
| Python 工具呼叫 / Qwen3 | 使用 `qwen3-0.6b` 的記憶體內副本，針對各自的提示詞要求使用天氣和人口工具。兩者最初都傳回空白的最終回答。接著使用更新後範例執行的天氣查詢顯示了工具結果，並以明確的空白回答錯誤結束。 |
| Python 工具呼叫 / Phi-4-mini | 使用 `phi-4-mini` 的記憶體內副本下載並載入模型，但直接回應的是文字形式的 JSON 函式請求，而非結構化工具呼叫。工具並未執行。 |
| Python 代理程式與 FastAPI | 初次以預設設定啟動時，在目錄傳輸錯誤後失敗，並回報找不到所選模型。這並不能證明這些別名不存在。之後透過 FastAPI 重試，成功載入預設模型，並在無頭模式的 Edge 中提供共用 UI。文章請求回傳 HTTP 200 和 789 筆有效的 NDJSON 記錄，其中包含串流傳送的撰寫者文字；研究員與行銷徽章達到 `done`，而撰寫者仍為 `running` ，編輯者則為 `waiting`。請求在十分鐘內未完成，因此未能驗證評估器回饋迴圈。 |
| Python Whisper | 首次使用預設設定的 `whisper-medium` 執行在目錄傳輸錯誤後失敗。之後受保護的重試下載模型，為全部六個 WAV 檔案回傳文字並成功結束；最長的檔案被分成九個區塊，但輸出遺漏了大量段落。未評估完整轉錄的準確度。 |
| Python 評估 | 首次執行因記憶體壓力而停止後，受保護的預設 `phi-3.5-mini` CPU 模型執行完成兩組各五個案例的評分表。基準組合分數為 0.95，專用組合分數為 0.97；模型評審給全部十個答案的分數都是 5/分（滿分 5 分）。這些自動評分無法證明答案品質。 |
| JavaScript 聊天 | 預設的 `phi-3.5-mini` 模型已下載並載入，但原生生成在為模型的 131,072 個 token 上下文配置鍵值快取時失敗。限制輸出長度後重試，雖然產生了答案，但並行檢查幾乎耗盡可用記憶體，因此在確認程序結束狀態前便停止。當可用記憶體低於安全門檻時，又停止了另一次受保護的重試。尚未驗證此限制是否能解決問題。 |
| JavaScript 評估 | 預設的 `phi-3.5-mini` 模型完成兩組各五個案例的評分表。基準組合分數為 0.95，專用組合分數為 0.97；模型評審給全部十個答案的分數都是 5/分（滿分 5 分）。這些自動評分無法證明答案品質。 |
| JavaScript 工具呼叫 | 預設的 `qwen2.5-0.5b` 範例要求使用天氣工具並顯示其模擬結果，但最終答案卻錯誤地聲稱發生錯誤。 |
| JavaScript 工具呼叫 / Qwen3 | 僅將別名改為 `qwen3-0.6b` 的獨立副本要求使用天氣工具並顯示結果，接著因新增的明確空答案錯誤而結束。 |
| JavaScript 工具呼叫 / Phi-4-mini | 僅將別名改為 `phi-4-mini` 的獨立副本因模型下載在八分鐘內未完成而停止。未測試工具呼叫。 |
| JavaScript Whisper | 預設範例使用 `openai-whisper-medium-generic-cpu:4`，為全部六個 WAV 檔案回傳文字並成功結束。最長的錄音被分成九個區塊；輸出有遺漏，且未評估完整轉錄的準確度。 |
| JavaScript 網頁 | 預設後端最初在目錄傳輸錯誤後失敗；重試後載入預設 CPU 模型，並在無頭模式的 Edge 中提供共用 UI。文章請求回傳 HTTP 200 和 724 筆有效的 NDJSON 記錄，其中包含串流傳送的撰寫者文字；研究員與行銷徽章達到 `done`，而撰寫者仍為 `running` ，編輯者則為 `waiting`。請求在十分鐘內未完成，因此未能驗證評估器回饋迴圈。 |
| C# 聊天、RAG 與代理程式 | 初次聊天設定失敗，因為 SDK 在 CUDA 提供者下載失敗後選擇了 TensorRT RTX 模型。提供者設定成功後，未修改的 `chat`, `rag`, `agent` 與 `multi` 命令成功完成，並輸出 `phi-3.5-mini-instruct-trtrtx-gpu:2`。未對輸出品質進行系統性評分。 |
| C# 網頁 | 首次執行在 CUDA 提供者下載失敗後選擇了 TensorRT RTX 變體；模型載入因缺少 CUDA 程式庫而失敗。之後重試完成提供者設定，並在無頭模式的 Edge 中提供 UI。文章請求回傳 HTTP 200 和 3,016 筆有效的 NDJSON 記錄。編輯者要求修訂，系統因此重新執行研究與撰寫，但下一次編輯者回應無效，UI 顯示錯誤，而四個徽章仍全部維持 `done`. |
| C# 工具呼叫 | 之後一次執行中，執行提供者設定回報成功，預設的 `qwen2.5-0.5b` 已下載，但所選的 OpenVINO NPU 變體因無法使用實驗性的 ONNX Runtime 函式而載入失敗。未能進行工具呼叫或取得最終答案。 |
| C# 評估 | 執行提供者設定回報成功後，預設的 `phi-3.5-mini-instruct-trtrtx-gpu:2` 模型完成兩組各五個案例的評分表。基準組合分數為 0.93，專用組合分數為 0.94；模型評審給全部十個答案的分數都是 5/分（滿分 5 分）。這些自動評分無法證明答案品質。 |
| C# Whisper | 預設模型的 `whisper-medium` 下載與 `openai-whisper-medium-cuda-gpu:3` 載入在提供者設定後成功。轉錄在第一個 WAV 檔案上失敗：執行階段回報 `nvrtc64_120_0.dll` 缺失，並出現 cuDNN Flash Attention 圖形錯誤。 |
| 第 10 部分建置器 | `onnxruntime-genai` 已安裝 0.20.0，但建置器說明因缺少 `onnx_ir` 而失敗。從已設定的套件來源安裝建置器先決條件時，遇到 TLS 逾時和套件完整性不符。之後再重試一次仍未通過完整性檢查；未略過此檢查。可連線至 Hugging Face 模型設定，但未執行轉換、快取註冊或推論。 |

### 第 9 部分長音訊後續測試

原先以預設設定執行的 Python 和 JavaScript 測試都遺漏了 `zava-full-project-walkthrough.wav` 中的大量段落，儘管兩者都輸出了最後一句。另一項有界限的 Python SDK 2.5.0 檢查，使用相同的 `openai-whisper-medium-generic-cpu:4` 模型變體與英文選項，測試錄音中第 30 至 60 秒的片段。結果僅回傳 `the`。將同一段時間分成兩個 15 秒請求後，回傳內容就更完整地涵蓋了生成器參考文字中的措辭。這個單一片段不足以確立可靠的區塊長度。

在接下來的 A/B 測試前，這項比較將 <strong>有序詞彙召回率</strong> 定義為小寫 ASCII 英數字詞元的最長共同子序列，除以 `samples/audio/generate_samples.py`中的參考詞元數。此方法忽略大小寫與標點，但不會正規化口語數字或產品名稱；它衡量詞彙重疊程度，而非意義或事實準確性。將區塊長度改為 15 秒，必須在每個已完成的測試路徑中，使六個檔案未加權平均值至少提升 0.05，且任何檔案的分數都不得下降超過 0.02。這些是實用的篩選標準，並非統計保證。

Python、JavaScript 與 C 的工作階段本機副本# 使用 SDK 2.5.0、英文和 `openai-whisper-medium-generic-cpu:4`，在 Windows x64 上處理六個已簽入的 WAV 檔案；分別使用 30 秒區塊和 15 秒區塊各執行一次。副本使用工作階段本機模型快取；C# 明確選擇 CPU 變體，並略過提供者下載。其 15 秒批次在五分鐘防護機制停止前已執行到最後一個檔案；該檔案接著在新工作階段中使用相同模型與區塊長度單獨完成。三個測試路徑四捨五入後的召回率分數完全相同：

| 錄音 | 30 秒 | 15 秒 |
|---|---:|---:|
| 客戶詢問 | 1.000 | 1.000 |
| 完整專案導覽 | 0.717 | 0.752 |
| 產品評論 | 0.926 | 0.543 |
| 專案規劃 | 0.876 | 0.570 |
| 支援通話 | 0.988 | 0.988 |
| 工作坊設定 | 0.940 | 0.933 |
| <strong>未加權平均</strong> | **0.908** | **0.798** |

較短的區塊提高了長檔案的分數，但使另外兩個檔案的分數大幅降低，因此未通過預先設定的篩選標準，範例仍採用 30 秒區塊。這些是在單一 CPU 變體上、每種設定僅執行一次的測試，且 C# 最後一個檔案是另外執行的；這些結果無法證明一般性的同等表現或準確性，也無法確認遺漏的原因。請將完整轉錄內容與錄音逐一核對。

### 第 8 部分重複比較

每個測試路徑都在同一台 Windows x64 電腦上，依序使用與上述已完成測試相同的資料集、提示變體、SDK 版本和模型變體，額外執行一次未修改的預設模型評估。Python 和 JavaScript 使用 `Phi-3.5-mini-instruct-generic-cpu:2`；C# 則使用 `phi-3.5-mini-instruct-trtrtx-gpu:2`。三項重複測試皆已完成。

重複測試前，這項檢查針對顯示並經四捨五入的分數，定義了實用的篩選容許範圍：組合分數的絕對差異不超過 0.05、每項規則分數不超過 0.10，以及每個 1–5 評審分數不超過 1 分。組合分數門檻是五個百分點的篩選標準；規則分數門檻可容許離散關鍵字涵蓋率的小幅變動；評審分數門檻則容許一個序位級距。這些是比較時採用的選擇，並非經統計確立的界限或品質保證。

| 測試路徑 | 基準組合分數：首次 → 重複 | 專用組合分數：首次 → 重複 | 每個案例的比較 |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | 全部十項規則分數、評審分數、關鍵字比例與長度/的禁用詞檢查均未變動。 |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | 全部十項規則分數、評審分數、關鍵字比例與長度/的禁用詞檢查均未變動。 |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | 十項規則分數中有七項變動；其中三項超出 0.10 的案例容許範圍。全部十項評審分數仍為 5/分（滿分 5 分），長度檢查也未變動。一項禁用詞檢查由未通過變為通過。 |

對 C#而言，變動的規則分數為：基準組案例 2：0.87 → 1.00、案例 3：0.93 → 0.87、案例 4：0.87 → 1.00；專用組案例 1：1.00 → 0.93、案例 2：1.00 → 0.93、案例 3：0.87 → 0.93、案例 4：0.67 → 0.93。禁用詞檢查的變動發生在專用組案例 4。所有組合分數的變動都在 0.05 的篩選範圍內；C# 的案例層級變異仍超出其規則分數篩選門檻，即使整體分數符合標準。這些範例並未定義整體的個別案例通過門檻。

這些是每個測試路徑執行兩次所得的觀察結果，並不能證明一般性的可重現性或事實準確性。顯示的分數相同，也不代表模型回應完全相同。

## 檢查項目與限制

| 檢查項目 | 結果 |
|---|---|
| `python -m unittest discover -s python/tests -v` | 15 項 Python 專項測試皆通過，包含工具結果輸出與空答案處理、音訊生成器錯誤處理、評審解析、長 WAV 分塊、撰寫者串流清理，以及協調器修訂框架。 |
| Capstone 編輯者迴歸檢查 | 兩項 Python 測試、兩項 JavaScript 測試及一個 C# 測試框架涵蓋接受、修訂及格式錯誤的編輯者決策。Python 和 JavaScript 測試也涵蓋初始與修訂路徑上的錯誤事件。兩個 C# Capstone 專案皆以將警告視為錯誤的設定建置成功。 |
| WAV 分塊迴歸檢查 | 九項已設定的跨測試路徑測試皆通過，包含六個已簽入 WAV 檔案的標頭、標準與補齊區塊、逐位元組 PCM 保留，以及 JavaScript 和 C#中的格式錯誤輸入拒絕。未設定測試框架時，僅限 JavaScript 的執行通過四項測試，並略過五項跨測試路徑案例。 |
| Python 編譯 | 所有 20 個受追蹤的英文原始碼 Python 檔案，都使用隔離且路徑較短的輸出位置完成編譯。 |
| Python 網頁冒煙測試 | 使用模擬代理程式時，FastAPI 測試用戶端針對包含兩次修訂的文章請求，回傳相符的共用 UI 檔案和 30 筆有效的 NDJSON 記錄。此測試未使用即時模型或瀏覽器。 |
| `node --test` 工具呼叫與評估測試 | 在隔離的 SDK 2.5.0 安裝環境中，五項測試皆通過，其中包含新增的空答案迴歸測試；API 回應均為模擬結果。 |
| JavaScript 相依性檢查 | 兩份 JavaScript manifest 的暫存安裝均解析出 SDK 2.5.0，且符合宣告的相依性限制。對兩個已解析相依圖進行的安全性公告查詢均未發現問題；公告來源是否完整尚不明。未產生任何儲存庫鎖定檔。 |
| `node --check` | 全部 18 個 JavaScript 檔案都通過語法檢查。將相符的原生套件還原至暫存環境後，隔離的 SDK 探測與所選快取模型的執行皆能成功啟動。 |
| JavaScript 網頁冒煙測試 | 以 `node --no-warnings server.mjs` 和快取模型啟動的獨立副本。受限時長的 `POST /api/article` 回傳 200，並包含流程與部分撰寫者事件。修正路徑後， `GET /` 與 `GET /app.js` 回傳 200，且與共用 UI 檔案相符；沒有再次執行 POST。 |
| `dotnet build -warnaserror` | 兩個 Capstone 專案在更新建置相依性後，都完成還原與建置。主專案使用 Agent Framework 1.28.0 和 OpenAI 2.15.0 還原並建置成功。曾選定最新穩定版 1.29.0，但無法從已設定的來源取得 (`NU1102`)；其執行階段行為未經驗證。 |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | 使用目前的來源時，命令回報沒有易受攻擊的套件。這並不能證明來源包含完整的公告資料庫。 |
| 主要專案相容性建置 | 使用 Agent Framework 1.28.0，以第 2 部分目錄、第 5 部分對話和第 6 部分標題片段建立的工作階段本機副本。獨立的測試程式以此副本通過 12 個評審解析器案例。 |
| C# 不含 RID 的檢查 | 在 Windows x64 上，移除 `RuntimeIdentifier` 屬性的工作階段本機專案副本，在警告視為錯誤的設定下成功建置。接著使用 SDK 2.5.0 執行快取模型聊天；ARM64 和 macOS 尚未驗證。 |
| Ruff | Python 範例、測試、音訊產生器和 capstone API 均通過 `ruff check` 修正九項發現後。 |
| 文件 | Markdown 和 HTML 本機連結、圖片參照及本機錨點檢查中，136 個參照皆未發現失敗。修正平台連結後，58 個公開 URL 及其參照錨點均成功回應。九個本機範例、三個 XML 命名空間識別項和一個套件服務 URL 未納入檢查。此檢查未涵蓋所有 Markdown 連結格式，也未執行每個程式碼片段。 |
| 圖片和音訊資產 | 所有 18 張受追蹤圖片皆可解析為 SVG，或通過 PNG CRC 和影像串流檢查。所有六個受追蹤 WAV 檔案的標頭皆可讀取。在 Windows 暫存環境中，使用 pyttsx3 2.99 產生了六個 WAV 檔案；更新後的指令碼另外產生並檢查一個短 WAV，且在第二次執行時正確略過該檔案。 |
| Mermaid CLI | 在停用指令碼的情況下，於暫存環境安裝根目錄資訊清單，並使用現有的本機 Edge 瀏覽器將小型測試圖表轉譯為 SVG。儲存庫沒有受追蹤的 `.mmd` 原始程式檔。 |
| 產生的資產 | 更新提交中未包含翻譯檔案、模型資產或產生的音訊。 |
| NPU 驗證指令碼 | `tests/validate-npu-workaround.tests.ps1` 在 Windows PowerShell 和 PowerShell 7 中，以模擬成功和失敗案例通過測試。在 Windows x64 上，實際預檢在 `NU1102` 處停止，尚未執行範例；無法證實 NPU 執行結果。 |

未分塊的第一個 Python Whisper 請求截斷了一段 34.9 秒的錄音。啟用分塊後，長度 251.8 秒的錄音成功處理到最後一句。使用僅快取的 `whisper-tiny` 驗證副本時，三個追蹤版本都能為六個隨附錄音提供文字。這證明涵蓋範圍有所改善，但並非完整的轉錄品質或跨語言一致性測試。JavaScript 和 C# 現在會尋找 RIFF 格式和資料區塊；Python 則使用標準 `wave` 解析器。

針對六個檔案的檢查，使用的命令為 `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` 和 `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`。副本使用隨附的 WAV 目錄和快取 CPU 模型，並拒絕下載模型；未測試預設 `whisper-medium` 設定。JavaScript 完整測試探索程序因另外兩項測試缺少簽出相依性而受阻；指定的 WAV 和編輯器測試則通過。

評估範例現在接受純 JSON 評分，或非 JSON 文字中可明確識別的評分，並會在缺少推理內容時提出告知。其他無效的評審回應會停止執行，而不會產生預設分數。經審查的實驗室採用現有工作坊結構，並新增特定說明和注意事項，但並未一致滿足完整的新手寫作檢查清單，包括循序漸進的程式碼範例和各節導言。若要宣稱完全符合風格要求，仍需進一步的教學設計審查。

## Issue 和 pull request 狀態

2026-12-13 的唯讀查詢傳回三個開啟中的 issue、沒有開啟中的 pull request，且過去 90 天沒有已關閉的 issue。三個開啟中的 issue 都沒有標籤或指派對象； #其中 7 個超過 60 天沒有活動。以下建議並非 GitHub 操作。

| Issue | 部分 / 語言 | 類別 | 嚴重性 | 狀態 | 重複項目 / 上游 | 建議措施 |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API 變更 | 高 | 已確認與 `origin/main`相符：所回報的 0.x 相依性和匯入項目仍存在。更新分支已遷移範例。 | — | 在決定是否關閉前，先審查遷移內容。 |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | 安裝 / Windows ARM64 | 硬體 / 安裝程式 | 高 | 未能在 ARM64 上重現原始安裝失敗。所回報的發行資產在 HEAD 請求中回傳 HTTP 200。 | 與 #相關；尚未確認底層是否等效。 | 在處理前，請索取最新的 ARM64 安裝結果。 |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | 安裝 / Windows x64 | 安裝程式 | 高 | 原始螢幕擷取畫面顯示 404。所回報的發行資產在 HEAD 請求中回傳 HTTP 200；未嘗試重新安裝。 | 與 #相關；架構不同。 | 在處理前，請索取最新的 x64 安裝結果。 |

| PR | 標題 | 類型 | CI | 衝突 | 風險 | 建議措施 |
|---|---|---|---|---|---|---|
| — | 未傳回開啟中的 pull request | — | — | — | — | 不需採取行動。 |

未執行任何標籤、留言、關閉或合併操作。上述 issue 狀態僅為快照，並非完整重現。

## 內容與驗證發現

| ID | 領域 | 發現 | 類別 | 嚴重性 | 處理結果 / 證據 | 關聯 issue |
|---|---|---|---|---|---|---|
| C1 | 第 8 部分 / 所有追蹤版本 | 評審輸出可能導致 Python 當機，或默默產生預設分數。 | 範例錯誤 | 中 | 已修正解析方式，並新增針對性的 Python 和 JavaScript 測試。三個追蹤版本均以預設模型執行，且有一次重複執行成功完成兩份評分表；先前使用小型模型的執行因評審輸出無效而停止。C# 在重複執行中呈現個案層級的差異；尚未驗證更廣泛的可重現性。 | — |
| C2 | 第 10 部分 | 連結的 Olive recipes 儲存庫回傳 HTTP 404。 | 連結失效 | 低 | 已將連結替換為可存取的 Olive 文件；目前的 Microsoft Learn 指南仍連往無法使用的儲存庫。可考慮向上游回報，但尚未提出。 | — |
| C3 | NPU 驗證指令碼 | 指令碼使用硬式編碼的本機簽出路徑，並斷言歷史上的裝置、版本和執行結果。 | 指令碼 | 中 | 已修正路徑和回報內容、新增建置預檢，並將記錄指標標示為不具決定性。實際 NPU 執行仍受阻。 | — |
| C4 | C# / 主要專案 | 從設定的套件來源無法取得 Agent Framework 1.29.0。 | 相依性可用性 | 高 | 選用穩定版 1.28.0；實際專案成功還原並建置，且快取模型副本測試了 Agent Framework 的完成和串流呼叫。後續版本和預設模型執行仍未驗證。 | — |
| C5 | JavaScript / 所有範例和 capstone | 停用指令碼的 SDK 安裝未包含完整的原生執行階段負載。 | 環境 / SDK 安裝 | 高 | 已在暫存環境另外還原相符的原生負載；SDK 2.5.0 啟動和選定的快取模型執行均成功。預設安裝和其餘範例仍未驗證。 | — |
| C6 | 安裝 / Windows | ARM64 和 x64 均曾回報安裝程式 404。 | 模型 / 執行階段安裝 | 高 | 兩個歷史資產 URL 的 HEAD 請求均回傳 HTTP 200；未重新測試套件安裝和 ARM64 執行。 | #29, #30 |
| C7 | 第 12 部分 / JavaScript | Web 伺服器將共用 UI 解析至 `src` 而非 capstone 根目錄，因此靜態請求回傳 404。 | 應用程式錯誤 | 中 | 已修正 UI 的相對路徑；隔離的伺服器傳回相符的 HTML 和 JavaScript 檔案。 | — |
| C8 | 第 9 部分 / 音訊產生器 | 即使 WAV 檔案遺失或為空，指令碼仍回報成功完成。 | 指令碼錯誤 | 中 | 已對輸出遺失或為空的情況引發錯誤、在失敗時停止引擎，並新增針對性測試。 | — |
| C9 | 第 9 部分 / JavaScript | 使用 SDK 1.2.4 和 2.5.0 時，短音訊的轉錄有可讀文字，但未回報音訊長度。 | SDK / API 行為 | 低 | 在考慮提出上游回報前，先將長度中繼資料與目前的 SDK 契約比對。 | — |
| C10 | 第 7 和第 12 部分 / Python | 修訂通知是 tuple，且最終評估陣列缺少行終止符，導致 NDJSON 框定格式錯誤；最後一次修訂的完成事件也遭到省略。 | 應用程式錯誤 | 中 | 已修正框定格式和最終狀態事件；針對性測試涵蓋接受、兩次修訂和模擬的 HTTP 回應。即時執行串流了有效的 NDJSON，但十分鐘內未進入編輯器。 | — |
| C11 | 第 7 和第 12 部分 / 所有追蹤版本 | 無效的編輯器輸出被視為接受，導致未經審查的文章看似已獲核准。 | 應用程式錯誤 | 高 | 已在 Python、JavaScript 和兩個 C# 應用程式中拒絕無效或無法識別的決策；Web 後端會產生錯誤。針對性離線測試涵蓋每個追蹤版本。 | — |
| C12 | 第 9 部分 / JavaScript 和 C# | 分塊器假設 WAV 標頭長度為 44 位元組，但所有六個隨附錄音的音訊資料都從第 46 位元組開始。 | 範例錯誤 | 中 | 已解析 RIFF 區塊並保留 PCM 音框；跨追蹤版本測試逐位元組比較區塊資料，快取模型驗證副本則轉錄了全部六個檔案。 | — |
| C13 | 原生 JavaScript 聊天 | 預設 `phi-3.5-mini` 在 Windows x64 上，產生內容時無法配置內容快取。 | SDK / 模型行為 | 高 | 已新增疑難排解指南；降低輸出限制仍無法證明預設執行安全且能完成。提出上游回報前，請先重現並調查內容配置問題。 | — |
| C14 | C# / 執行提供者 | 提供者和模型選取導致推論失敗。 | SDK / 提供者選取 | 高 | CUDA 提供者設定失敗且選取了 TensorRT RTX 模型後，預設聊天和 Web 啟動最初皆失敗；提供者設定完成後，後續評估執行成功。工具呼叫的 OpenVINO NPU 變體因實驗性執行階段函式無法使用而失敗。預設 CUDA Whisper 在推論期間因缺少 NVRTC 和發生 cuDNN 錯誤而失敗。隔離的 CPU 變體下載在全部八個候選區域均失敗，因此未新增後援方案。 | — |
| C15 | 第 11 部分 / 所有追蹤版本 | 實驗室指示學員將答案與工具結果比較，但範例未顯示傳回的結果。 | 範例輸出 | 中 | 已在所有三個追蹤版本中於最終答案前列印每個模擬工具結果。Python 和 JavaScript 輸出回歸測試通過，預設 Python 執行也顯示了結果，且 C# 通過嚴格建置；C# 即時輸出仍未驗證。 | — |
| C16 | 第 11 部分 / 所有追蹤版本 | 模型可能在工具呼叫後傳回空白答案文字，而範例仍回報程序成功，或未顯示有用答案。 | 範例錯誤處理 | 中 | 已將直接回答或工具呼叫後的空白答案回報為錯誤。針對性 Python 和 JavaScript 測試涵蓋這兩種情況，且即時 Qwen3 檢查在兩個追蹤版本中都測試了工具呼叫後的錯誤。C# 通過嚴格建置，但即時回答流程仍未驗證。 | — |
| C17 | 第 12 部分 / 共用 UI | C# 修訂期間編輯器失敗後，UI 顯示了錯誤，但四個代理程式徽章仍全部顯示 `done`. | 狀態回報 | 中 | 已在所有追蹤版本的修訂流程中新增研究員啟動事件，並在 C# 和 JavaScript 修訂流程中新增編輯器啟動事件。Edge 中確定性的 JavaScript「修訂後發生錯誤」串流顯示了錯誤，並讓編輯器徽章保持 `running`，而非 `error`。共用 UI 的錯誤狀態處理和通過的瀏覽器回歸測試仍待完成。 | — |
| C18 | 第 9 部分 / 長音訊 | 預設 Python 和 JavaScript 轉錄即使處理到最後一句，仍省略了大量內容。 | 模型 / SDK 行為 | 高 | 六個檔案、三個追蹤版本的 CPU 比較發現，15 秒分塊改善了一個長檔案的分數，但使另外兩個檔案的分數大幅下降。因此保留 30 秒分塊並新增學習者指引；原因、可靠的分塊策略及更廣泛的一致性仍未驗證。 | — |

歷史上的已知問題 1–3 和 5 連結至已標記為完成的上游回報；那些已關閉的回報並不能證明目前的 SDK 已在 Snapdragon 硬體上驗證。目前的 SDK 2.5.0 套件包含 `net8.0`, `net9.0` 和 `netstandard2.0` 組件。JavaScript Whisper 問題仍未驗證，也沒有確認相符的 issue 連結。

## 安全性審查

以私下方式進行的專項審查檢視了更新內容及相關的儲存庫邊界。審查未確認更新特有且可被利用的問題。對分支提交修補程式所做的 regex 掃描，未發現符合已測試之私密金鑰、權杖和連線字串模式的項目；未涵蓋二進位內容和無法識別的祕密格式。較早的歷史記錄檢查涵蓋 1,654 個文字 Blob，但略過 611 個二進位 Blob，以及兩個超過 2 MiB 的 Blob。這兩項檢查都不能取代專門的完整歷史祕密掃描。

GitHub Advisory Database 查詢涵蓋本機 Python 驗證環境以及快取的 npm 和 NuGet 相依性圖中的 359 個不同版本。結果已私下保留供維護者審查。這些是已解析版本的快照，並非對資訊清單允許的所有版本或所有平台特定相依性的稽核。無法確認儲存庫的安全性設定。

## 參考資料

- [Foundry Local SDK 參考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK 遷移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local 原生音訊指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local 自訂模型編譯指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI 模型建置工具](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## 建議的後續步驟

1. 驗證主要的 C# 專案預設模型，並在查看發行說明後考慮較新的 Agent Framework 發行版本。
2. 在 Windows 和 macOS 上執行每個預設模型範例和所有 Zava 後端，包括串流、修訂、評估、轉錄和工具呼叫結果品質。記錄模型變體和硬體。
3. 端對端驗證 Qwen3 轉換和註冊流程，或以經驗證且最新的操作方式取代。
4. 在相關硬體上重新檢查歷史已知問題。完成個別的問題、提取要求和私人安全性工作流程，再宣稱已完成整個儲存庫的驗證。
5. 新增不依賴模型的提取要求工作流程，在 Windows 和 macOS 上還原相依性、編譯及 lint Python、執行指定的 Python 和 JavaScript 測試、檢查 JavaScript 語法，並建置全部三個 C# 專案。新增 C# 冒煙測試。

## 維護者待辦清單

- **提取要求:** 先前的快照顯示沒有未完成的提取要求。目前已開啟更新版本，網址為 #31；合併前請檢視其中列出的驗證缺口。
- **問題:** 請問題回報者 #29 和 #30 是否願意重新嘗試各自的安裝。請檢視 #7 的遷移，再決定是否關閉。在未經維護者確認前，不建議關閉或合併。
- **上游:** Microsoft Learn 的自訂模型指南連結至無法使用的 Olive recipes 儲存庫。確認合適的回報管道後，請向上游回報該文件連結問題；目前尚未建立上游問題。
- **社群健康與安全性:** 請考慮標準的 Microsoft `SECURITY.md` 與貢獻/支援指南。尚未確認儲存庫的安全性設定。維護者應確認並視需要啟用 Dependabot 警示和安全性更新、含推送保護的機密掃描，以及 CodeQL。
- **機密:** 目前沒有可用的完整歷史記錄機密掃描，因此無法對是否需要輪替做出結論。
- **執行階段與模型:** 完成預設模型執行，尤其是原生 JavaScript 配置和 C# 提供者選取案例；macOS 和 NPU 執行仍未驗證。請另外評估較新的 Agent Framework 版本。

### 上游回報草稿

以下上游候選內容僅為草稿。提交前請確認正確的儲存庫並重現該行為。

**原生 JavaScript 內容配置**

> **標題:** 預設 Phi-3.5 原生聊天嘗試配置大型內容快取
>
> 在 Windows x64 上，Foundry Local JavaScript SDK 2.5.0 載入了 `Phi-3.5-mini-instruct-generic-cpu:2`，但 `ChatSession.processStreamingRequest()` 為 131,072 個 token 的內容配置 key-value 快取時失敗。設定輸出上限並未能確認執行完成。請說明如何限制原生內容配置，以及模型回報的內容長度是否符合預期。

**C# 提供者感知的模型選取**

> **標題:** CUDA 提供者設定失敗後選取了 TensorRT RTX 變體
>
> 在 Windows x64 上使用 Foundry Local C# SDK 2.5.0 時，CUDA 提供者下載失敗，但其他提供者已註冊。預設 `phi-3.5-mini` 查詢選取了 TensorRT RTX 變體，但載入時因缺少 `onnxruntime-genai-cuda.dll` 而失敗。請說明應用程式在提供者僅部分完成設定後，應如何選取可用的變體。

<strong>自訂模型文件連結</strong>

> **標題:** 自訂模型編譯指南連結至無法使用的 Olive recipes
>
> Foundry Local 自訂模型編譯指南連結至 Olive recipes 儲存庫；檢查時該連結回傳 HTTP 404。請確認目前的 recipes 位置並更新連結。工作坊暫時改以 Olive 文件作為替代連結。

**JavaScript 音訊長度中繼資料**

> **標題:** 釐清原生音訊轉錄傳回的長度中繼資料
>
> 在 Windows x64 上，使用 Foundry Local JavaScript SDK 2.5.0 和 `whisper-tiny`進行僅使用快取的檢查時，短 WAV 檔案傳回了轉錄文字，但未觀察到音訊長度。請確認是否預期會有長度中繼資料；若是，請說明如何取得。提交前請使用目前的 SDK 重現問題。

**Whisper 長音訊內容遺漏**

> **標題:** Whisper medium 可能會遺漏 30 秒音訊請求中的大部分內容
>
> 在 Windows x64 上使用 Python SDK 2.5.0 和 `openai-whisper-medium-generic-cpu:4`時，工作坊的 `zava-full-project-walkthrough.wav` 中 30–60 秒的區段只傳回 `the` （使用英文選項）。針對相同區段分別提出兩次 15 秒請求，傳回的語音內容明顯更多。未修改的 Python 和 JavaScript 範例在完整輸出中也遺漏了部分內容。請調查預期的請求長度，以及此行為是否僅出現在特定模型變體或執行階段。這是草稿；尚未建立上游問題。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->