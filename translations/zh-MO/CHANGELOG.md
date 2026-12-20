# 變更記錄 — Foundry Local Workshop

本工作坊所有值得注意的變更均記錄如下。

---

## 尚未發佈 — SDK 及工作坊更新

### 已變更
- 已將 Python、JavaScript 及 C# 範例及 Zava 後端遷移至目前的 Foundry Local SDK API，包括 Python Agent Framework 連接器及原生音訊工作階段。
- 已將工作坊的先決條件更新為 Python 3.11–3.14、Node.js 22+ 及 .NET 10，並統一 JavaScript 套件的引擎需求。
- 已更新英文實驗指南及 README，以配合目前的 CLI 命令、模型功能探索、SDK 生命週期及自訂模型註冊方式。
- 已釐清哪些歷史已知問題仍需使用目前的 SDK 版本及硬件進行驗證。
- 已新增驗證報告，並恢復循序引導的 SDK 及代理程式練習。
- 已使 NPU 驗證指令碼不再依賴特定的檢出版本或硬件描述。
- 為主要 C# 專案選用 Agent Framework 1.28.0，並在單一代理程式實驗中註明版本。
- 已將 JavaScript SDK 更新至 2.5.0，並在聊天及轉錄中使用原生工作階段。

### 已修正
- 在各評估範例中一致處理非預期的評審回應，不再憑空設定預設分數。
- 已將無法使用的 Olive recipes 連結替換為可正常瀏覽的 Olive 文件。
- 已修正 JavaScript 網絡伺服器指向共用 Zava UI 的路徑。
- 上游錨點變更後，已更新平台資訊連結。
- 忽略新產生的範例 WAV 檔案及本機環境檔案的不同變體。
- 將缺失或空白的生成音訊檔案報告為錯誤，並另外統計現有檔案。
- 已修正 Python 範例及總結專題的 lint 問題。
- 確保 Python 總結專題的修訂及最終評估事件均正確封裝為 NDJSON。
- 拒絕無效的總結專題編輯決定，而不再將其視為接受。
- 在 JavaScript 及 C# 轉錄範例中，保留含有擴展或額外 RIFF 區塊的 WAV 檔案中的 PCM 音訊。
- 已修正範例音訊指南的部分編號、時長及生成指示。

---

## 2026-03-11 — 第 12 及 13 部分、Web UI、Whisper 重寫、WinML/QNN 修正及驗證

### 新增
- **第 12 部分：為 Zava Creative Writer 建立 Web UI** — 新增實驗指南 (`labs/part12-zava-ui.md`) 內容包括串流 NDJSON、瀏覽器 `ReadableStream`、即時代理程式狀態徽章，以及即時文章文字串流的練習
- **第 13 部分：完成工作坊** — 新增總結實驗 (`labs/part13-workshop-complete.md`) 回顧全部 12 個部分、延伸構想及資源連結
- **Zava UI 前端:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — 共用的原生 HTML/CSS/JS 瀏覽器介面，供所有三個後端使用
- **JavaScript HTTP 伺服器:** `zava-creative-writer-local/src/javascript/server.mjs` — 新增類 Express HTTP 伺服器，將協調器封裝起來，以便透過瀏覽器存取
- **C# ASP.NET Core 後端:** `zava-creative-writer-local/src/csharp-web/Program.cs` 及 `ZavaCreativeWriterWeb.csproj` — 新增極簡 API 專案，負責提供 UI 及串流 NDJSON
- **音訊範例產生器:** `samples/audio/generate_samples.py` — 離線 TTS 指令碼，使用 `pyttsx3` 生成以 Zava 為主題的 WAV 檔案，供第 9 部分使用
- **音訊範例:** `samples/audio/zava-full-project-walkthrough.wav` — 新增較長的音訊範例，用於轉錄測試
- **驗證指令碼:** `validate-npu-workaround.ps1` — 自動化 PowerShell 指令碼，用於驗證 NPU/QNN 權宜方案適用於所有 C# 範例
- **Mermaid 圖表 SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML 跨平台支援:** 所有 3 個 C# `.csproj` 檔案 (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) 現在均使用條件式 TFM 及互斥的套件參考，以支援跨平台。在 Windows 上： `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (包含 QNN EP 外掛程式的超集)。在非 Windows 平台上： `net9.0` TFM + `Microsoft.AI.Foundry.Local` (基礎 SDK)。Zava 專案中寫死的 `win-arm64` RID 已改為自動偵測。針對某個依賴項的權宜做法會排除 `Microsoft.ML.OnnxRuntime.Gpu.Linux` 的原生資產，因為其 win-arm64 參考有問題。之前所有 7 個 C/檔案中的 try-catch NPU 權宜方案均已移除。# 檔案。

### 已變更
- **第 9 部分 (Whisper):** 大幅重寫 — JavaScript 現在使用 SDK 內置的 `AudioClient` (`model.createAudioClient()`) ，而不再手動執行 ONNX Runtime 推論；已更新架構說明、比較表及流程圖，以反映 JS/C# `AudioClient` 方案與 Python ONNX Runtime 方案的比較
- **第 11 部分:** 已更新導覽連結 (現在會連至第 12 部分)；新增工具呼叫流程及序列的 SVG 圖表
- **第 10 部分:** 已更新導覽，使其連至第 12 部分，而不是在此結束工作坊
- **Python Whisper (`foundry-local-whisper.py`):** 已擴充，加入更多音訊範例並改善錯誤處理
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** 已重寫，改為使用 `model.createAudioClient()` 及 `audioClient.transcribe()` ，而不再手動建立 ONNX Runtime 工作階段
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** 已更新，使其在提供 API 的同時亦提供靜態 UI 檔案
- **Zava C# 主控台 (`zava-creative-writer-local/src/csharp/Program.cs`):** 已移除 NPU 權宜方案 (現在由 WinML 套件處理)
- **README.md:** 新增第 12 部分章節，包含程式碼範例表及後端新增內容；新增第 13 部分章節；更新學習目標及專案結構
- **KNOWN-ISSUES.md:** 已移除已解決的問題 #7 (C# SDK NPU 模型變體 — 現在由 WinML 套件處理)。其餘問題已重新編號為 #1–#6。已使用 .NET SDK 10.0.104 更新環境資訊
- **AGENTS.md:** 已使用新 `zava-creative-writer-local` 項目更新專案結構樹 (`ui/`, `csharp-web/`, `server.mjs`)；已更新 C# 主要套件及條件式 TFM 詳情
- **實驗/part2-foundry-local-sdk.md:** 已更新 `.csproj` 範例，以展示完整的跨平台模式，包括條件式 TFM、互斥的套件參考及說明備註

### 已驗證
- 所有 3 個 C# 專案 (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) 均可在 Windows ARM64 上成功建置
- 聊天範例 (`dotnet run chat`)：模型以 `phi-3.5-mini-instruct-qnn-npu:1` 透過 WinML 載入/QNN — NPU 變體直接載入，不會回退至 CPU
- 代理程式範例 (`dotnet run agent`)：可端對端執行多輪對話，結束代碼為 0
- 在 .NET SDK 9.0.312 上使用 Foundry Local CLI v0.8.117 及 SDK v0.9.0

---

## 2026-03-11 — 程式碼修正、模型整理、Mermaid 圖表及驗證

### 已修正
- **全部 21 個程式碼範例 (包括 7 個 Python、7 個 JavaScript 及 7 個 C#):** 已新增 `model.unload()` / `unload_model()` / `model.UnloadAsync()` 退出時清理，以解決 OGA 記憶體洩漏警告 (已知問題 #4)
- **csharp/WhisperTranscription.cs:** 已將不可靠的 `AppContext.BaseDirectory` 相對路徑替換為 `FindSamplesDirectory()` 會逐層向上搜尋目錄以尋找 `samples/audio` 的方式 (已知問題 #7)
- **csharp/csharp.csproj:** 已將寫死的 `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` 替換為使用 `$(NETCoreSdkRuntimeIdentifier)` 的自動偵測後備方案，令 `dotnet run` 可在任何平台上運作，無需 `-r` 旗標 ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### 已變更
- **第 8 部分:** 已將以評估結果驅動的迭代迴圈由 ASCII 方框圖改為已渲染的 SVG 圖像
- **第 10 部分:** 已將編譯流程圖由 ASCII 箭頭改為已渲染的 SVG 圖像
- **第 11 部分:** 已將工具呼叫流程及序列圖改為已渲染的 SVG 圖像
- **第 10 部分:** 已將「完成工作坊!」章節移至第 11 部分 (即最後一個實驗)；並以「後續步驟」連結取代
- **KNOWN-ISSUES.md:** 已根據 CLI v0.8.117 對所有問題進行全面重新驗證。已移除已解決項目：OGA 記憶體洩漏 (已加入清理)、Whisper 路徑 (FindSamplesDirectory)、HTTP 500 持續推論 (未能重現， [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice 限制 (現在支援使用 `"required"` 及在 qwen2.5-0.5b 上指定函式)。已更新 JS Whisper 問題 — 現在所有檔案均會傳回空白/二進制輸出 (這是 v0.9.x 中出現的退化問題，嚴重程度已調高至「重大」)。已更新 #4 個 C# RID 的自動偵測權宜方案及 [#497](https://github.com/microsoft/Foundry-Local/issues/497) 連結。仍有 7 個未解決問題。
- **javascript/foundry-local-whisper.mjs:** 已修正清理變數名稱 (`whisperModel` → `model`)

### 已驗證
- Python： `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — 執行成功並完成清理
- JavaScript： `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — 執行成功並完成清理
- C#: `dotnet build` 成功，警告 0 個，錯誤 0 個 (net9.0 目標)
- 全部 7 個 Python 檔案均通過 `py_compile` 語法檢查
- 全部 7 個 JavaScript 檔案均通過 `node --check` 語法驗證

---

## 2026-03-10 — 第 11 部分：工具呼叫、SDK API 擴充及模型支援

### 新增
- **第 11 部分：使用本機模型進行工具呼叫** — 新增實驗指南 (`labs/part11-tool-calling.md`) 包括 8 個練習，涵蓋工具結構描述、多輪流程、多次工具呼叫、自訂工具、ChatClient 工具呼叫，以及 `tool_choice`
- **Python 範例:** `python/foundry-local-tool-calling.py` — 使用 `get_weather`/`get_population` 工具透過 OpenAI SDK 進行工具呼叫
- **JavaScript 範例:** `javascript/foundry-local-tool-calling.mjs` — 使用 SDK 原生 `ChatClient` (`model.createChatClient()`)
- **C# 範例:** `csharp/ToolCalling.cs` — 使用 `ChatTool.CreateFunctionTool()` 及 OpenAI C# SDK 進行工具呼叫
- **第 2 部分，練習 7:** 原生 `ChatClient` — `model.createChatClient()` (JS) 及 `model.GetChatClientAsync()` (C#) 作為 OpenAI SDK 的替代方案
- **第 2 部分，練習 8:** 模型變體及硬件選擇 — `selectVariant()`, `variants`、NPU 變體表 (7 個模型)
- **第 2 部分，練習 9:** 模型升級及目錄更新 — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **第 2 部分，練習 10:** 推理模型 — `phi-4-mini-reasoning` 及 `<think>` 標籤解析範例
- **第 3 部分，練習 4:** `createChatClient` 作為 OpenAI SDK 的替代方案，並附有串流回呼模式文件
- **AGENTS.md:** 新增工具呼叫、ChatClient 及推理模型的編碼慣例

### 已變更
- **第 1 部分:** 擴充模型目錄 — 新增 phi-4-mini-reasoning、gpt-oss-20b、phi-4、qwen2.5-7b、qwen2.5-coder-7b、whisper-large-v3-turbo
- **第 2 部分:** 擴充 API 參考表 — 新增 `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **第 2 部分:** 為配合新增練習，將練習 7–9 重新編號為 10–13
- **第 3 部分:** 已更新「重點摘要」表格，加入原生 ChatClient
- **README.md:** 新增第 11 部分章節及程式碼範例表；新增學習目標 #11；更新專案結構樹
- **csharp/Program.cs:** 新增 `toolcall` 分支至 CLI 路由器，並更新說明文字

---

## 2026-03-09 — SDK v0.9.0 更新、英式英語及驗證

### 已變更
- **所有程式碼範例 (包括 Python、JavaScript 及 C#):** 已更新至 Foundry Local SDK v0.9.0 API — 已修正 `await catalog.getModel()` (之前缺少的項目 `await`)，並更新 `FoundryLocalManager` init 模式及修正端點探索
- **所有實驗指南 (第 1–10 部分):** 已轉換為英式英語 (例如 colour、catalogue、optimised 等。)
- **所有實驗指南:** 已更新 SDK 程式碼範例，以符合 v0.9.0 API 範圍
- **所有實驗指南:** 已更新 API 參考表及練習程式碼區塊
- **JavaScript 重要修正:** 已補上缺少的 `await` 在 `catalog.getModel()` — 回傳了 `Promise` 而非 `Model` 物件，導致下游發生無提示失敗

### 已驗證
- 所有 Python 範例均可在 Foundry Local 服務上成功執行
- 所有 JavaScript 範例均可成功執行 (Node.js 18 或以上版本)
- C# 專案可在 .NET 9.0 上建置及執行 (與 net8.0 SDK 組件向前相容)
- 工作坊中共有 29 個檔案經過修改及驗證

---

## 檔案索引

| 檔案 | 最後更新日期 | 描述 |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | 擴充模型目錄 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | 新增練習 7–10，擴充 API 表格 |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | 新增練習 4 (ChatClient)，已更新重點摘要 |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid 圖表 |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid 圖表，將「工作坊完成」移至第 11 部分 |
| `labs/part11-tool-calling.md` | 2026-03-11 | 新增實驗、Mermaid 圖表、「工作坊完成」部分 |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | 新增：工具呼叫範例 |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | 新增：工具呼叫範例 |
| `csharp/ToolCalling.cs` | 2026-03-10 | 新增：工具呼叫範例 |
| `csharp/Program.cs` | 2026-03-10 | 已新增 `toolcall` CLI 指令 |
| `README.md` | 2026-03-10 | 第 11 部分、專案結構 |
| `AGENTS.md` | 2026-03-10 | 工具呼叫 + ChatClient 慣例 |
| `KNOWN-ISSUES.md` | 2026-03-11 | 已移除已解決的問題 #7，仍有 6 個未解決問題 |
| `csharp/csharp.csproj` | 2026-03-11 | 跨平台 TFM、WinML/基本 SDK 條件式參考 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | 跨平台 TFM、自動偵測 RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | 跨平台 TFM、自動偵測 RID |
| `csharp/BasicChat.cs` | 2026-03-11 | 已移除 NPU 的 try/catch 變通做法 |
| `csharp/SingleAgent.cs` | 2026-03-11 | 已移除 NPU 的 try/catch 變通做法 |
| `csharp/MultiAgent.cs` | 2026-03-11 | 已移除 NPU 的 try/catch 變通做法 |
| `csharp/RagPipeline.cs` | 2026-03-11 | 已移除 NPU 的 try/catch 變通做法 |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | 已移除 NPU 的 try/catch 變通做法 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | 跨平台 .csproj 範例 |
| `AGENTS.md` | 2026-03-11 | 已更新 C# 套件及 TFM 詳情 |
| `CHANGELOG.md` | 2026-03-11 | 此檔案 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->