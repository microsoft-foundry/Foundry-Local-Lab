# 變更記錄 — Foundry Local Workshop

以下記錄本工作坊所有值得注意的變更。

---

## 未發布 — SDK 及工作坊更新

### 變更
- 已將 Python、JavaScript 及 C# 範例及 Zava 後端遷移至目前的 Foundry Local SDK API，包括 Python Agent Framework 連接器及原生音訊工作階段。
- 將工作坊的先決條件更新至 Python 3.11–3.14、Node.js 22+ 及 .NET 10，並統一 JavaScript 套件的引擎需求。
- 更新英文實驗指南及 README，以配合目前的 CLI 指令、模型功能探索、SDK 生命週期及自訂模型註冊方式。
- 釐清哪些歷史已知問題仍需使用目前的 SDK 版本及硬件進行驗證。
- 新增驗證報告，並恢復有指引的 SDK 及代理程式練習。
- 令 NPU 驗證指令碼不再依賴特定的程式碼庫檢出版本及硬件描述。
- 為主要 C# 專案選用 Agent Framework 1.28.0，並在單一代理程式實驗中註明版本。
- 將 JavaScript SDK 更新至 2.5.0，並在聊天及轉錄功能中使用原生工作階段。

### 修正
- 在各評估範例中以一致方式處理意料之外的評審回應，不虛構預設分數。
- 將無法使用的 Olive recipes 連結換成可正常瀏覽的 Olive 文件連結。
- 修正 JavaScript 網頁伺服器指向共用 Zava UI 的路徑。
- 上游錨點變更後，更新平台資訊連結。
- 忽略新產生的範例 WAV 檔案及本機環境檔案變體。
- 將遺失或空白的產生音訊檔案報告為錯誤，並分開計算現有檔案。
- 修正 Python 範例及總結專題中的 lint 問題。
- 確保 Python 總結專題的修訂及最終評估事件正確地以 NDJSON 格式表示。
- 拒絕無效的總結專題編輯器決定，不再將其視為接受。
- 在 JavaScript 及 C# 轉錄範例中，保留含有擴充或額外 RIFF 區塊的 WAV 檔案中的 PCM 音訊。
- 修正範例音訊指南中的部分編號、時長及產生指示。

---

## 2026-03-11 — 第 12 及 13 部分、網頁 UI、Whisper 重寫、WinML/QNN 修正及驗證

### 新增
- **第 12 部分：為 Zava Creative Writer 建立網頁 UI** — 新實驗指南 (`labs/part12-zava-ui.md`) 內容包括 NDJSON 串流、瀏覽器 `ReadableStream`、即時代理程式狀態徽章，以及文章文字即時串流的練習
- **第 13 部分：工作坊總結** — 新總結實驗 (`labs/part13-workshop-complete.md`) 回顧全部 12 個部分，並提供延伸構想及資源連結
- **Zava UI 前端:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — 共用的原生 HTML/CSS/JS 瀏覽器介面，供全部三個後端使用
- **JavaScript HTTP 伺服器:** `zava-creative-writer-local/src/javascript/server.mjs` — 新增類 Express HTTP 伺服器，包裝協調器以供瀏覽器存取
- **C# ASP.NET Core 後端:** `zava-creative-writer-local/src/csharp-web/Program.cs` 及 `ZavaCreativeWriterWeb.csproj` — 新增極簡 API 專案，負責提供 UI 及串流 NDJSON
- **音訊範例產生器:** `samples/audio/generate_samples.py` — 離線 TTS 指令碼，使用 `pyttsx3` 產生以 Zava 為主題的 WAV 檔案，供第 9 部分使用
- **音訊範例:** `samples/audio/zava-full-project-walkthrough.wav` — 新增較長的音訊範例，用於轉錄測試
- **驗證指令碼:** `validate-npu-workaround.ps1` — 自動化 PowerShell 指令碼，用於驗證 NPU/QNN 暫行方案在所有 C# 範例中的運作情況
- **Mermaid 圖表 SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML 跨平台支援:** 所有 3 個 C# `.csproj` 檔案 (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) 現在都使用條件式 TFM 及互斥的套件參考，以支援跨平台。在 Windows 上： `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (包含 QNN EP 外掛程式的超集)。在非 Windows 平台上： `net9.0` TFM + `Microsoft.AI.Foundry.Local` (基本 SDK)。Zava 專案中硬編碼的 `win-arm64` RID 已改為自動偵測。透過轉移相依性暫行方案，排除來自 `Microsoft.ML.OnnxRuntime.Gpu.Linux` 的原生資產，因為該套件含有錯誤的 win-arm64 參考。所有 7 個 C/檔案均已移除先前的 try# catch NPU 暫行方案。

### 變更
- **第 9 部分 (Whisper):** 大幅重寫 — JavaScript 現在使用 SDK 內置的 `AudioClient` (`model.createAudioClient()`) ，而非手動執行 ONNX Runtime 推論；更新架構說明、比較表及流程圖，以反映 JS/C# `AudioClient` 的做法與 Python ONNX Runtime 做法之間的差異
- **第 11 部分:** 更新導覽連結 (現在會連至第 12 部分)；新增工具呼叫流程及循序圖的已繪製 SVG
- **第 10 部分:** 更新導覽，令工作坊透過第 12 部分繼續，而非就此結束
- **Python Whisper (`foundry-local-whisper.py`):** 擴充更多音訊範例並改善錯誤處理
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** 已重寫，改用 `model.createAudioClient()` 及 `audioClient.transcribe()` ，而非手動建立 ONNX Runtime 工作階段
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** 更新為除了 API 外，也提供靜態 UI 檔案
- **Zava C# 主控台 (`zava-creative-writer-local/src/csharp/Program.cs`):** 已移除 NPU 暫行方案 (現在由 WinML 套件處理)
- **README.md:** 新增第 12 部分章節及程式碼範例表、增設第 13 部分章節，並更新學習目標及專案結構
- **KNOWN-ISSUES.md:** 已移除已解決的問題 #7 (C# SDK NPU 模型變體 — 現在由 WinML 套件處理)。其餘問題重新編號為 #1–#6。環境詳細資料已更新為 .NET SDK 10.0.104
- **AGENTS.md:** 新增專案結構樹狀圖，並列出 `zava-creative-writer-local` 項目 (`ui/`, `csharp-web/`, `server.mjs`)；更新 C# 主要套件及條件式 TFM 詳細資料
- **實驗/part2-foundry-local-sdk.md:** 更新 `.csproj` 範例，展示完整的跨平台模式，包括條件式 TFM、互斥的套件參考及說明附註

### 已驗證
- 所有 3 個 C# 專案 (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) 均可在 Windows ARM64 上成功建置
- 聊天範例 (`dotnet run chat`)：模型以 `phi-3.5-mini-instruct-qnn-npu:1` 形式載入，使用 WinML/QNN — NPU 變體直接載入，不會退回使用 CPU
- 代理程式範例 (`dotnet run agent`)：端對端執行多輪對話，結束代碼為 0
- Foundry Local CLI v0.8.117 及 .NET SDK 9.0.312 上的 SDK v0.9.0

---

## 2026-03-11 — 程式碼修正、模型清理、Mermaid 圖表及驗證

### 修正
- **全部 21 個程式碼範例 (包括 7 個 Python、7 個 JavaScript 及 7 個 C#):** 新增 `model.unload()` / `unload_model()` / `model.UnloadAsync()` 退出時清理，以解決 OGA 記憶體洩漏警告 (已知問題 #4)
- **csharp/WhisperTranscription.cs:** 將脆弱的 `AppContext.BaseDirectory` 相對路徑替換為 `FindSamplesDirectory()` 會逐層向上搜尋目錄以尋找 `samples/audio` 的路徑 (已知問題 #7)
- **csharp/csharp.csproj:** 將硬編碼的 `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` 替換為使用 `$(NETCoreSdkRuntimeIdentifier)` 的自動偵測後備方案，令 `dotnet run` 可在任何平台上運作，不需使用 `-r` 旗標 ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### 變更
- **第 8 部分:** 將由評估結果驅動的迭代循環，從 ASCII 方框圖改為已繪製的 SVG 圖像
- **第 10 部分:** 將編譯流程圖從 ASCII 箭頭改為已繪製的 SVG 圖像
- **第 11 部分:** 將工具呼叫流程圖及循序圖改為已繪製的 SVG 圖像
- **第 10 部分:** 將「工作坊總結!」章節移至第 11 部分 (最後一個實驗)；並以「後續步驟」連結取代
- **KNOWN-ISSUES.md:** 根據 CLI v0.8.117 全面重新驗證所有問題。已移除已解決的問題：OGA 記憶體洩漏 (已新增清理)、Whisper 路徑 (FindSamplesDirectory)、HTTP 500 持續推論問題 (未能重現、 [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice 限制 (現在可配合 `"required"` 及在 qwen2.5-0.5b 上指定函式使用)。已更新 JS Whisper 問題 — 現在所有檔案都會傳回空白/二進制輸出 (這是 v0.9.x 的退化問題，嚴重程度已提高至重大)。已更新 #4 個 C# RID，加入自動偵測暫行方案及 [#497](https://github.com/microsoft/Foundry-Local/issues/497) 連結。仍有 7 個未解決問題。
- **javascript/foundry-local-whisper.mjs:** 修正清理變數名稱 (`whisperModel` → `model`)

### 已驗證
- Python： `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — 成功執行並完成清理
- JavaScript： `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — 成功執行並完成清理
- C#: `dotnet build` 成功執行，0 個警告、0 個錯誤 (net9.0 目標)
- 全部 7 個 Python 檔案均通過 `py_compile` 語法檢查
- 全部 7 個 JavaScript 檔案均通過 `node --check` 語法驗證

---

## 2026-03-10 — 第 11 部分：工具呼叫、SDK API 擴充及模型涵蓋範圍

### 新增
- **第 11 部分：使用本機模型進行工具呼叫** — 新實驗指南 (`labs/part11-tool-calling.md`) 包括工具結構描述、多輪流程、多次工具呼叫、自訂工具、ChatClient 工具呼叫，以及 `tool_choice`
- **Python 範例:** `python/foundry-local-tool-calling.py` — 使用 `get_weather`/`get_population` 工具配合 OpenAI SDK 進行工具呼叫
- **JavaScript 範例:** `javascript/foundry-local-tool-calling.mjs` — 使用 SDK 原生 `ChatClient` (`model.createChatClient()`)
- **C# 範例:** `csharp/ToolCalling.cs` — 使用 `ChatTool.CreateFunctionTool()` 及 OpenAI C# SDK 進行工具呼叫
- **第 2 部分，練習 7:** 原生 `ChatClient` — `model.createChatClient()` (JS) 及 `model.GetChatClientAsync()` (C#) 作為 OpenAI SDK 的替代方案
- **第 2 部分，練習 8:** 模型變體及硬件選擇 — `selectVariant()`, `variants`、NPU 變體表 (7 個模型)
- **第 2 部分，練習 9:** 模型升級及目錄更新 — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **第 2 部分，練習 10:** 推理模型 — `phi-4-mini-reasoning` 配合 `<think>` 標籤剖析範例
- **第 3 部分，練習 4:** `createChatClient` 作為 OpenAI SDK 的替代方案，並附有串流回呼模式文件
- **AGENTS.md:** 新增工具呼叫、ChatClient 及推理模型的編碼慣例

### 變更
- **第 1 部分:** 擴充模型目錄 — 新增 phi-4-mini-reasoning、gpt-oss-20b、phi-4、qwen2.5-7b、qwen2.5-coder-7b、whisper-large-v3-turbo
- **第 2 部分:** 擴充 API 參考表 — 新增 `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **第 2 部分:** 重新編排練習編號，將 7–9 改為 10–13，以配合新增的練習
- **第 3 部分:** 更新「重點摘要」表格，加入原生 ChatClient
- **README.md:** 新增第 11 部分章節及程式碼範例表；新增學習目標 #11；更新專案結構樹狀圖
- **csharp/Program.cs:** 新增 `toolcall` 個案至 CLI 路由器，並更新說明文字

---

## 2026-03-09 — SDK v0.9.0 更新、英式英文及驗證

### 變更
- **所有程式碼範例 (Python、JavaScript、C#):** 已更新為 Foundry Local SDK v0.9.0 API — 修正 `await catalog.getModel()` (遺漏的內容 `await`)，更新 `FoundryLocalManager` 初始化模式，並修正端點探索
- **所有實驗指南 (第 1 至 10 部分):** 已轉換為英式英文 (例如 colour、catalogue、optimised 等。)
- **所有實驗指南:** 更新 SDK 程式碼範例，以符合 v0.9.0 API 範圍
- **所有實驗指南:** 更新 API 參考表格及練習程式碼區塊
- **JavaScript 重要修正:** 補上缺少的 `await` 在 `catalog.getModel()` — 傳回了一個 `Promise` 而非一個 `Model` 物件，導致下游靜默失敗

### 已驗證
- 所有 Python 範例均可成功使用 Foundry Local 服務執行
- 所有 JavaScript 範例均可成功執行 (Node.js 18 或以上版本)
- C# 專案可在 .NET 9.0 上建置及執行 (與 net8.0 SDK 組件向前相容)
- 已修改及驗證工作坊中的 29 個檔案

---

## 檔案索引

| 檔案 | 最近更新 | 描述 |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | 擴充模型目錄 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | 新增練習 7 至 10，擴充 API 表格 |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | 新增練習 4 (ChatClient)，更新重點摘要 |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid 圖表 |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid 圖表，將「工作坊已完成」移至第 11 部分 |
| `labs/part11-tool-calling.md` | 2026-03-11 | 新增實驗、Mermaid 圖表及「工作坊已完成」部分 |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | 新增：工具呼叫範例 |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | 新增：工具呼叫範例 |
| `csharp/ToolCalling.cs` | 2026-03-10 | 新增：工具呼叫範例 |
| `csharp/Program.cs` | 2026-03-10 | 新增 `toolcall` CLI 命令 |
| `README.md` | 2026-03-10 | 第 11 部分、專案結構 |
| `AGENTS.md` | 2026-03-10 | 工具呼叫及 ChatClient 慣例 |
| `KNOWN-ISSUES.md` | 2026-03-11 | 移除已解決的 Issue #7，仍有 6 個未解決的 Issue |
| `csharp/csharp.csproj` | 2026-03-11 | 跨平台 TFM、WinML/基礎 SDK 條件式參考 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | 跨平台 TFM、自動偵測 RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | 跨平台 TFM、自動偵測 RID |
| `csharp/BasicChat.cs` | 2026-03-11 | 移除 NPU try/catch 變通方案 |
| `csharp/SingleAgent.cs` | 2026-03-11 | 移除 NPU try/catch 變通方案 |
| `csharp/MultiAgent.cs` | 2026-03-11 | 移除 NPU try/catch 變通方案 |
| `csharp/RagPipeline.cs` | 2026-03-11 | 移除 NPU try/catch 變通方案 |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | 移除 NPU try/catch 變通方案 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | 跨平台 .csproj 範例 |
| `AGENTS.md` | 2026-03-11 | 更新 C# # 套件及 TFM 詳情 |
| `CHANGELOG.md` | 2026-03-11 | 此檔案 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->