# 程式撰寫代理指示

此檔案提供 AI 程式撰寫代理所需的背景資訊 (GitHub Copilot、Copilot Workspace、Codex 等) 在此存放庫中工作時使用。

## 專案概覽

這是一個 <strong>實作工作坊</strong> 用來建置 AI 應用程式，並使用 [Foundry Local](https://foundrylocal.ai) ——一種輕量級執行階段，可透過與 OpenAI 相容的 API，完全在裝置端下載、管理及提供語言模型服務。此工作坊包含逐步實驗室指南，以及可執行的 Python、JavaScript 和 C 程式碼範例。#.

## 存放庫結構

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

## 語言與架構詳細資訊

### Python
- **位置:** `python/`, `zava-creative-writer-local/src/api/`
- **相依性:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **主要套件:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **工作坊支援範圍:** Python 3.11–3.14 (Agent Framework 連接器需求)
- **執行:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **位置:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **相依性:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **主要套件:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** 兩個 JavaScript manifest 都固定使用 `foundry-local-sdk` 2.5.0.
- **模組系統:** ES 模組 (`.mjs` 檔案， `"type": "module"`)
- **最低版本:** Node.js 22 以上
- **執行:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **位置:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **專案檔案:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **主要套件:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **目標:** .NET 10.0 (條件式 TFM： `net10.0-windows10.0.26100` 在 Windows 上， `net10.0` 其他平台)
- **執行:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## 程式撰寫慣例

### 一般
- 所有程式碼範例都是 <strong>可獨立執行的單一檔案範例</strong> ——不使用共用的工具程式庫或抽象層。
- 安裝各自的相依套件後，每個範例都能獨立執行。
- API 金鑰使用明確的假值佔位符，例如 `"foundry-local"` 或 `"not-required"`.
- 在執行階段探索動態的本機服務 URL (`manager.urls[0]` （適用於 Python 和 JavaScript）)，然後加上 `/v1` 以供 OpenAI 用戶端使用。
- Foundry Local SDK 會處理服務啟動和端點探索；請優先採用 SDK 模式，而非寫死連接埠。

### Python
- 使用 `openai` SDK 搭配 `OpenAI(base_url=..., api_key="not-required")`.
- 初始化 `FoundryLocalManager` 時使用 `Configuration` 並使用 `foundry_local_sdk`接著使用 `FoundryLocalManager.instance` 來管理 SDK 的生命週期。
- 串流：逐一走訪 `stream` 搭配 `for chunk in stream:`.
- 範例檔案中不加上型別註釋 (讓範例對工作坊學員來說簡潔易懂).

### JavaScript
- ES 模組語法： `import ... from "..."`.
- 使用……建立管理員，接著透過……取得並載入模型 `FoundryLocalManager.create({ appName })`接著透過 `manager.catalog`.
- 若要使用原生聊天，請使用 `ChatSession`, `Request` 和 `Item`；使用 `processStreamingRequest()` 並搭配 `for await` 處置工作階段和管理員。
- Whisper 範例使用 `AudioSession` 和 `Item.audioFromUri()`；檢查傳回的 `speechResult` 文字。
- 對於與 OpenAI 相容的 HTTP 範例，請啟動 Web 服務並使用 `OpenAI` 以及 `"openai"` 搭配探索到的 URL。
- 頂層 `await` 會在所有範例中使用。

### C#
- 啟用 Nullable 和隱含 using，使用 .NET 10。
- 使用 `FoundryLocalManager.CreateAsync()` 和 `manager.StartWebServiceAsync()` 管理 SDK 的生命週期。
- 串流： `CompleteChatStreaming()` 搭配 `foreach (var update in completionUpdates)`.
- 主要的 `csharp/Program.cs` 是將請求分派至靜態方法的 CLI 路由器 `RunAsync()` 方法。

### 工具呼叫
- 不同模型及其變體對工具呼叫的支援各異；請查看目前的型錄中繼資料。
- 工具結構描述遵循 OpenAI 函式呼叫 JSON 格式 (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- 對話採用多輪模式：使用者 → 助理 (tool_calls) → 工具 (結果) → 助理 (最終回答).
- 工具結果訊息中的 `tool_call_id` 必須與 `id` 模型工具呼叫中的內容相符。
- 範例使用與 OpenAI 相容的用戶端；C# 使用……定義工具 `ChatTool.CreateFunctionTool()`.

### 原生 SDK 用戶端
- JavaScript SDK 2.5.0 支援原生 `ChatSession` 和 `AudioSession`。其舊版直接 `ChatClient` 和 `AudioClient` 已棄用； `completeStreamingChat()` 會傳回非同步可列舉物件。
- JavaScript 工具呼叫範例仍使用與 OpenAI 相容的 HTTP，因為直接 `ChatClient` 訊息驗證會拒絕內容為 null 的助理工具呼叫。
- 原生 API 會因 SDK 版本而異；請使用 [目前的 SDK 參考文件](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 中適用於已安裝套件的範例。

### 推理模型
- 推理標記因模型而異。解析前請先查看所選模型的文件。

## 實驗室指南

實驗室檔案位於 `labs/` ，格式為 Markdown。其結構一致：
- 標誌頁首圖片
- 標題與目標提示框
- 概覽、學習目標、先備條件
- 含圖表的概念說明章節
- 附有程式碼區塊和預期輸出的編號練習
- 摘要表格、重點整理、延伸閱讀
- 前往下一部分的導覽連結

編輯實驗室內容時：
- 維持現有的 Markdown 格式風格和章節階層。
- 程式碼區塊必須指定語言 (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- 若作業系統會影響 shell 指令，請同時提供 bash 和 PowerShell 版本。
- 使用 `> **Note:**`, `> **Tip:**`，以及 `> **Troubleshooting:**` 提示框樣式。
- 表格使用 `| Header | Header |` 管線格式。

## 建置與測試指令

| 動作 | 指令 |
|--------|---------|
| **Python 範例** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS 範例** | `cd javascript && npm install && node <script>.mjs` |
| **C# 範例** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (網頁)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (網頁)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| <strong>產生圖表</strong> | `npx mmdc -i <input>.mmd -o <output>.svg` (需要 root 權限 `npm install`) |

## 外部相依項目

- **Foundry Local CLI** 用於 CLI 練習 (`winget install Microsoft.FoundryLocal` 或 `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK 的選用 **Foundry Local Web 服務** 會在動態連接埠上提供與 OpenAI 相容的 REST API。
- 執行任何範例都不需要雲端服務、API 金鑰或 Azure 訂閱。
- 第 10 部分 (自訂模型) 另外需要 `onnxruntime-genai` 並從 Hugging Face 下載模型權重。

## 不應提交的檔案

此 `.gitignore` 應排除 (大多數情況下也會排除):
- `.venv/` ——Python 虛擬環境
- `node_modules/` ——npm 相依套件
- `models/` ——編譯後的 ONNX 模型輸出 (第 10 部分產生的大型二進位檔)
- `cache_dir/` ——Hugging Face 模型下載快取
- `.olive-cache/` ——Microsoft Olive 工作目錄
- `samples/audio/*.wav` ——產生的音訊範例 (可透過……重新產生 `python samples/audio/generate_samples.py`)
- 標準 Python 建置產物 (`__pycache__/`, `*.egg-info/`, `dist/`等。)

## 授權條款

MIT——請參閱 `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->