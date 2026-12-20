# 變更記錄 — Foundry Local Workshop

以下記錄本工作坊所有值得注意的變更。

---

## 未發布 — SDK 與工作坊更新

### 變更
- 已將 Python、JavaScript 和 C# 範例與 Zava 後端移轉至目前的 Foundry Local SDK API，包括 Python Agent Framework 連接器和原生音訊工作階段。
- 將工作坊先決條件更新為 Python 3.11–3.14、Node.js 22+ 和 .NET 10，並使 JavaScript 套件的引擎需求一致。
- 更新英文實驗指南和 README，以反映目前的 CLI 命令、模型功能探索、SDK 生命週期和自訂模型註冊方式。
- 釐清哪些歷史已知問題仍需使用目前的 SDK 版本和硬體進行驗證。
- 新增驗證報告，並還原引導式 SDK 和代理程式練習。
- 使 NPU 驗證指令碼不再依賴特定的簽出版本和硬體描述。
- 主要 C 專案採用 Agent Framework 1.28.0# 並在單一代理程式實驗中註明版本。
- 將 JavaScript SDK 更新至 2.5.0，並在聊天和轉錄功能中使用原生工作階段。

### 修正
- 在所有評估範例中一致處理非預期的評審回應，不再憑空設定預設分數。
- 將無法使用的 Olive recipes 連結替換為可存取的 Olive 文件。
- 修正 JavaScript 網頁伺服器指向共用 Zava UI 的路徑。
- 上游錨點變更後，更新平台資訊連結。
- 忽略新產生的範例 WAV 檔案和本機環境檔案變體。
- 將遺失或空白的產生音訊檔案回報為錯誤，並分別計算現存檔案數量。
- 修正 Python 範例和總結專題的 lint 問題。
- 確保 Python 總結專題的修訂與最終評估事件正確地以 NDJSON 格式呈現。
- 拒絕無效的總結專題編輯器決策，而不是將其視為接受。
- 在 JavaScript 和 C# 轉錄範例中，保留含有延伸或額外 RIFF 區塊之 WAV 檔案的 PCM 音訊。
- 修正範例音訊指南的章節編號、時長和產生指示。

---

## 2026-03-11 — 第 12 與 13 部分、網頁 UI、Whisper 改寫、WinML/QNN 修正與驗證

### 新增
- **第 12 部分：為 Zava Creative Writer 建立網頁 UI** — 新實驗指南 (`labs/part12-zava-ui.md`) 涵蓋串流 NDJSON、瀏覽器 `ReadableStream`、即時代理程式狀態徽章，以及文章文字即時串流的練習
- **第 13 部分：工作坊完成** — 新總結實驗 (`labs/part13-workshop-complete.md`) 回顧全部 12 個部分、延伸構想和資源連結
- **Zava UI 前端:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — 共用的原生 HTML/CSS/JS 瀏覽器介面，供三個後端使用
- **JavaScript HTTP 伺服器:** `zava-creative-writer-local/src/javascript/server.mjs` — 新增 Express 風格的 HTTP 伺服器，將協調器包裝起來，以供瀏覽器存取
- **C# ASP.NET Core 後端:** `zava-creative-writer-local/src/csharp-web/Program.cs` 以及 `ZavaCreativeWriterWeb.csproj` — 新增最小 API 專案，提供 UI 並串流 NDJSON
- **音訊範例產生器:** `samples/audio/generate_samples.py` — 離線 TTS 指令碼，使用 `pyttsx3` 產生以 Zava 為主題的 WAV 檔案，供第 9 部分使用
- **音訊範例:** `samples/audio/zava-full-project-walkthrough.wav` — 新增較長的音訊範例，供轉錄測試使用
- **驗證指令碼:** `validate-npu-workaround.ps1` — 自動化 PowerShell 指令碼，用於驗證 NPU/QNN 暫行解決方案在所有 C# 範例中的運作情況
- **Mermaid 圖表 SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML 跨平台支援:** 所有 3 個 C# `.csproj` 檔案 (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) 現在都使用條件式 TFM 和互斥的套件參考，以支援跨平台。在 Windows 上： `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (包含 QNN EP 外掛程式的超集合)。在非 Windows 上： `net9.0` TFM + `Microsoft.AI.Foundry.Local` (基本 SDK)。Zava 專案中硬編碼的 `win-arm64` RID 已由自動偵測取代。針對 `Microsoft.ML.OnnxRuntime.Gpu.Linux` 的轉移相依性暫行解決方案會排除原生資產，因為其 win-arm64 參考已損毀。先前的 try/catch NPU 暫行解決方案已從所有 7 個 C# 檔案中移除。

### 變更
- **第 9 部分 (Whisper):** 大幅改寫 — JavaScript 現在使用 SDK 內建的 `AudioClient` (`model.createAudioClient()`) ，而非手動執行 ONNX Runtime 推論；更新架構說明、比較表和管線圖，以反映 JS/C# `AudioClient` 方法與 Python ONNX Runtime 方法的差異
- **第 11 部分:** 更新導覽連結 (現在指向第 12 部分)；新增工具呼叫流程和序列的 SVG 呈現圖
- **第 10 部分:** 更新導覽，改為連結至第 12 部分，而非在此結束工作坊
- **Python Whisper (`foundry-local-whisper.py`):** 擴充更多音訊範例並改善錯誤處理
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** 改寫為使用 `model.createAudioClient()` 搭配 `audioClient.transcribe()` 取代手動 ONNX Runtime 工作階段
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** 更新為在提供 API 的同時，也提供靜態 UI 檔案
- **Zava C# 主控台 (`zava-creative-writer-local/src/csharp/Program.cs`):** 移除 NPU 暫行解決方案 (現在由 WinML 套件處理)
- **README.md:** 新增第 12 部分章節，包含程式碼範例表格和後端新增內容；新增第 13 部分章節；更新學習目標和專案結構
- **KNOWN-ISSUES.md:** 移除已解決的問題 #7 (C# SDK NPU 模型變體 — 現在由 WinML 套件處理)。將其餘問題重新編號為 #1–#6。以 .NET SDK 10.0.104 更新環境詳細資訊
- **AGENTS.md:** 以新增的 `zava-creative-writer-local` 項目更新專案結構樹 (`ui/`, `csharp-web/`, `server.mjs`)；更新 C# 主要套件和條件式 TFM 詳細資訊
- **實驗/part2-foundry-local-sdk.md:** 更新 `.csproj` 範例，展示含條件式 TFM、互斥套件參考和說明備註的完整跨平台模式

### 已驗證
- 所有 3 個 C# 專案 (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) 皆可在 Windows ARM64 上成功建置
- 聊天範例 (`dotnet run chat`)：模型會以 `phi-3.5-mini-instruct-qnn-npu:1` 的形式透過 WinML 載入/QNN — NPU 變體會直接載入，不會退回使用 CPU
- 代理程式範例 (`dotnet run agent`)：多輪對話端對端執行成功，結束代碼為 0
- Foundry Local CLI v0.8.117 和 .NET SDK 9.0.312 上的 SDK v0.9.0

---

## 2026-03-11 — 程式碼修正、模型清理、Mermaid 圖表與驗證

### 修正
- **全部 21 個程式碼範例 (7 個 Python、7 個 JavaScript、7 個 C#):** 新增 `model.unload()` / `unload_model()` / `model.UnloadAsync()` 在結束時進行清理，以解決 OGA 記憶體流失警告 (已知問題 #4)
- **csharp/WhisperTranscription.cs:** 將脆弱的 `AppContext.BaseDirectory` 相對路徑替換為 `FindSamplesDirectory()` 會逐層向上尋找目錄以定位 `samples/audio` 的方式 (已知問題 #7)
- **csharp/csharp.csproj:** 將硬編碼的 `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` 替換為使用 `$(NETCoreSdkRuntimeIdentifier)` 的自動偵測備援方式，讓 `dotnet run` 能在任何平台上運作，無須 `-r` 旗標 ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### 變更
- **第 8 部分:** 將以評估為導向的反覆執行流程，從 ASCII 方框圖改為 SVG 呈現圖
- **第 10 部分:** 將編譯管線圖從 ASCII 箭頭改為 SVG 呈現圖
- **第 11 部分:** 將工具呼叫流程和序列圖改為 SVG 呈現圖
- **第 10 部分:** 將「工作坊完成!」章節移至第 11 部分 (最後一個實驗)；並以「後續步驟」連結取代
- **KNOWN-ISSUES.md:** 依據 CLI v0.8.117 重新完整驗證所有問題。移除已解決的問題：OGA 記憶體流失 (已新增清理)、Whisper 路徑 (FindSamplesDirectory)、HTTP 500 持續推論問題 (無法重現， [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice 限制 (現在可搭配 `"required"` 使用，並可在 qwen2.5-0.5b 上指定函式)。更新 JS Whisper 問題 — 現在所有檔案都會傳回空白/二進位輸出 (這是 v0.9.x 引入的回歸問題，嚴重程度已提高為重大)。更新 #4 個 C# RID 的自動偵測暫行解決方案和 [#497](https://github.com/microsoft/Foundry-Local/issues/497) 連結。仍有 7 個未解決問題。
- **javascript/foundry-local-whisper.mjs:** 修正清理變數名稱 (`whisperModel` → `model`)

### 已驗證
- Python： `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — 執行成功並完成清理
- JavaScript： `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — 執行成功並完成清理
- C#: `dotnet build` 成功，0 個警告、0 個錯誤 (net9.0 目標)
- 所有 7 個 Python 檔案皆通過 `py_compile` 語法檢查
- 所有 7 個 JavaScript 檔案皆通過 `node --check` 語法驗證

---

## 2026-03-10 — 第 11 部分：工具呼叫、SDK API 擴充與模型涵蓋範圍

### 新增
- **第 11 部分：使用本機模型進行工具呼叫** — 新實驗指南 (`labs/part11-tool-calling.md`) 包含 8 個練習，涵蓋工具結構描述、多輪流程、多次工具呼叫、自訂工具、ChatClient 工具呼叫，以及 `tool_choice`
- **Python 範例:** `python/foundry-local-tool-calling.py` — 使用 `get_weather`/`get_population` 工具搭配 OpenAI SDK 進行工具呼叫
- **JavaScript 範例:** `javascript/foundry-local-tool-calling.mjs` — 使用 SDK 原生 `ChatClient` (`model.createChatClient()`)
- **C# 範例:** `csharp/ToolCalling.cs` — 使用 `ChatTool.CreateFunctionTool()` 搭配 OpenAI C# SDK 進行工具呼叫
- **第 2 部分，練習 7:** 原生 `ChatClient` — `model.createChatClient()` (JS) 和 `model.GetChatClientAsync()` (C#) 作為 OpenAI SDK 的替代方案
- **第 2 部分，練習 8:** 模型變體與硬體選擇 — `selectVariant()`, `variants`、NPU 變體表 (7 個模型)
- **第 2 部分，練習 9:** 模型升級與目錄更新 — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **第 2 部分，練習 10:** 推理模型 — `phi-4-mini-reasoning` 搭配 `<think>` 標籤剖析範例
- **第 3 部分，練習 4:** `createChatClient` 作為 OpenAI SDK 的替代方案，並附上串流回呼模式文件
- **AGENTS.md:** 新增工具呼叫、ChatClient 和推理模型的程式撰寫慣例

### 變更
- **第 1 部分:** 擴充模型目錄 — 新增 phi-4-mini-reasoning、gpt-oss-20b、phi-4、qwen2.5-7b、qwen2.5-coder-7b、whisper-large-v3-turbo
- **第 2 部分:** 擴充 API 參考表 — 新增 `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **第 2 部分:** 將練習 7–9 重新編號為 10–13，以容納新增的練習
- **第 3 部分:** 更新「重點整理」表格，納入原生 ChatClient
- **README.md:** 新增第 11 部分章節和程式碼範例表格；新增學習目標 #11；更新專案結構樹
- **csharp/Program.cs:** 新增 `toolcall` 案例至 CLI 路由器並更新說明文字

---

## 2026-03-09 — SDK v0.9.0 更新、英式英文與驗證

### 變更
- **所有程式碼範例 (Python、JavaScript、C#):** 已更新為 Foundry Local SDK v0.9.0 API — 修正 `await catalog.getModel()` (原本缺少 `await`)、更新 `FoundryLocalManager` 初始化模式，並修正端點探索
- **所有實驗指南 (第 1–10 部分):** 已轉換為英式英文 (例如 colour、catalogue、optimised 等。)
- **所有實驗指南:** 更新 SDK 程式碼範例，使其符合 v0.9.0 API 範圍
- **所有實驗指南:** 更新 API 參考表格與練習程式碼區塊
- **JavaScript 重大修正:** 補上缺少的 `await` 於 `catalog.getModel()` — 回傳的是一個 `Promise` 而非一個 `Model` 物件，導致後續發生無聲失敗

### 已驗證
- 所有 Python 範例皆可成功搭配 Foundry Local 服務執行
- 所有 JavaScript 範例皆可成功執行 (Node.js 18 以上版本)
- C# 專案可在 .NET 9.0 上建置並執行 (與 net8.0 SDK 組件向前相容)
- 已修改並驗證工作坊中的 29 個檔案

---

## 檔案索引

| 檔案 | 上次更新 | 說明 |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | 擴充模型目錄 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | 新增練習 7–10，擴充 API 表格 |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | 新增練習 4 (ChatClient)，更新重點整理 |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid 圖表 |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + 英式英文 |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid 圖表，將「工作坊完成」移至第 11 部分 |
| `labs/part11-tool-calling.md` | 2026-03-11 | 新增實驗、Mermaid 圖表、「工作坊完成」章節 |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | 新增：工具呼叫範例 |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | 新增：工具呼叫範例 |
| `csharp/ToolCalling.cs` | 2026-03-10 | 新增：工具呼叫範例 |
| `csharp/Program.cs` | 2026-03-10 | 新增 `toolcall` CLI 命令 |
| `README.md` | 2026-03-10 | 第 11 部分、專案結構 |
| `AGENTS.md` | 2026-03-10 | 工具呼叫 + ChatClient 慣例 |
| `KNOWN-ISSUES.md` | 2026-03-11 | 已移除已解決的問題 #7，仍有 6 個未解決的問題 |
| `csharp/csharp.csproj` | 2026-03-11 | 跨平台 TFM、WinML/基礎 SDK 條件式參考 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | 跨平台 TFM、自動偵測 RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | 跨平台 TFM、自動偵測 RID |
| `csharp/BasicChat.cs` | 2026-03-11 | 已移除 NPU try/catch 替代做法 |
| `csharp/SingleAgent.cs` | 2026-03-11 | 已移除 NPU try/catch 替代做法 |
| `csharp/MultiAgent.cs` | 2026-03-11 | 已移除 NPU try/catch 替代做法 |
| `csharp/RagPipeline.cs` | 2026-03-11 | 已移除 NPU try/catch 替代做法 |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | 已移除 NPU try/catch 替代做法 |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | 跨平台 .csproj 範例 |
| `AGENTS.md` | 2026-03-11 | 已更新 C# 套件與 TFM 詳細資訊 |
| `CHANGELOG.md` | 2026-03-11 | 此檔案 |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->