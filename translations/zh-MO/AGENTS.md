# 編碼代理指示

本檔案為 AI 編碼代理提供背景資料 (例如 GitHub Copilot、Copilot Workspace、Codex 等) 在此儲存庫中工作時。

## 專案概覽

這是一個 <strong>實作工作坊</strong> 用於建構 AI 應用程式，使用 [Foundry Local](https://foundrylocal.ai) ——一個輕量級執行階段，可透過相容 OpenAI 的 API 完全在裝置上下載、管理及提供語言模型。本工作坊包括循序漸進的實驗指南，以及以 Python、JavaScript 和 C 編寫、可執行的程式碼範例#.

## 儲存庫結構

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

## 語言及架構詳細資料

### Python
- **位置:** `python/`, `zava-creative-writer-local/src/api/`
- **相依套件:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **主要套件:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **工作坊支援範圍:** Python 3.11–3.14 (Agent Framework 連接器要求)
- **執行:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **位置:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **相依套件:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **主要套件:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** 兩個 JavaScript 套件清單均固定 `foundry-local-sdk` 2.5.0.
- **模組系統:** ES 模組 (`.mjs` 檔案， `"type": "module"`)
- **最低版本:** Node.js 22+
- **執行:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **位置:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **專案檔案:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **主要套件:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **目標:** .NET 10.0 (條件式 TFM： `net10.0-windows10.0.26100` 在 Windows 上， `net10.0` 其他平台)
- **執行:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## 編碼慣例

### 一般
- 所有程式碼範例均為 <strong>自足的單檔範例</strong> ——不使用共用工具程式庫或抽象層。
- 安裝各自的相依套件後，每個範例都可獨立執行。
- API 金鑰使用明確的虛構佔位值，例如 `"foundry-local"` 或 `"not-required"`.
- 在執行階段探索動態本機服務 URL (`manager.urls[0]` （適用於 Python 和 JavaScript），)然後附加 `/v1` 以供 OpenAI 用戶端使用。
- Foundry Local SDK 負責啟動服務及探索端點；請優先採用 SDK 模式，而非硬編碼連接埠。

### Python
- 使用 `openai` SDK 搭配 `OpenAI(base_url=..., api_key="not-required")`.
- 使用 `FoundryLocalManager` 初始化 `Configuration` 自 `foundry_local_sdk`，然後使用 `FoundryLocalManager.instance` 管理 SDK 的生命週期。
- 串流：反覆迭代 `stream` 帶有 `for chunk in stream:`.
- 範例檔案中不加型別註釋 (以便工作坊學員輕鬆理解範例).

### JavaScript
- ES 模組語法： `import ... from "..."`.
- 使用以下項目建立管理器： `FoundryLocalManager.create({ appName })`，然後透過以下項目取得並載入模型： `manager.catalog`.
- 原生聊天請使用 `ChatSession`, `Request` 及 `Item`；使用 `processStreamingRequest()` 搭配 `for await` 並處置工作階段及管理器。
- Whisper 範例使用 `AudioSession` 及 `Item.audioFromUri()`；檢查傳回的 `speechResult` 文字。
- 對於相容 OpenAI 的 HTTP 範例，請啟動 Web 服務並使用 `OpenAI` 來自 `"openai"` 以及探索到的 URL。
- 頂層 `await` 在整個程式中均有使用。

### C#
- 已啟用可為 null 型別、隱含 using，並使用 .NET 10。
- 使用 `FoundryLocalManager.CreateAsync()` 及 `manager.StartWebServiceAsync()` 以管理 SDK 的生命週期。
- 串流： `CompleteChatStreaming()` 搭配 `foreach (var update in completionUpdates)`.
- 主要的 `csharp/Program.cs` 是將請求分派至靜態方法的 CLI 路由器 `RunAsync()` 方法。

### 工具呼叫
- 工具呼叫支援因模型及變體而異；請查看目前的目錄中繼資料。
- 工具結構描述採用 OpenAI 函式呼叫 JSON 格式 (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- 對話採用多輪模式：使用者 → 助理 (tool_calls) → 工具 (結果) → 助理 (最終答案).
- 工具結果訊息中的 `tool_call_id` 必須符合 `id` 模型工具呼叫中的內容。
- 範例使用相容 OpenAI 的用戶端；C# 使用以下方式定義工具： `ChatTool.CreateFunctionTool()`.

### 原生 SDK 用戶端
- JavaScript SDK 2.5.0 支援原生 `ChatSession` 及 `AudioSession`。其舊版直接 `ChatClient` 及 `AudioClient` 已棄用； `completeStreamingChat()` 會傳回非同步可迭代物件。
- JavaScript 工具呼叫範例仍採用相容 OpenAI 的 HTTP，因為直接 `ChatClient` 訊息驗證會拒絕內容為 null 的助理工具呼叫。
- 原生 API 因 SDK 版本而異；請使用 [目前的 SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 中適用於已安裝套件的範例。

### 推理模型
- 推理標記因模型而異。解析前，請先查看所選模型的文件。

## 實驗指南

實驗檔案位於 `labs/` ，格式為 Markdown，並採用一致的結構：
- 標誌標題圖片
- 標題及目標說明框
- 概覽、學習目標、先決條件
- 附有圖表的概念說明章節
- 附有程式碼區塊及預期輸出的編號練習
- 摘要表、重點整理、延伸閱讀
- 前往下一部分的導覽連結

編輯實驗內容時：
- 維持現有的 Markdown 格式風格及章節層級。
- 程式碼區塊必須指定語言 (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- 如作業系統會影響指令，請同時提供 bash 和 PowerShell 版本。
- 使用 `> **Note:**`, `> **Tip:**`、 `> **Troubleshooting:**` 說明框樣式。
- 表格採用 `| Header | Header |` 管道符號格式。

## 建置及測試指令

| 操作 | 指令 |
|--------|---------|
| **Python 範例** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS 範例** | `cd javascript && npm install && node <script>.mjs` |
| **C# 範例** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (Web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (Web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| <strong>產生圖表</strong> | `npx mmdc -i <input>.mmd -o <output>.svg` (需要 root 權限 `npm install`) |

## 外部相依項

- **Foundry Local CLI** 用於 CLI 練習 (`winget install Microsoft.FoundryLocal` 或 `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK 的選用 **Foundry Local Web 服務** 會在動態連接埠上提供相容 OpenAI 的 REST API。
- 執行任何範例均不需要雲端服務、API 金鑰或 Azure 訂用帳戶。
- 第 10 部分 (自訂模型) 另需 `onnxruntime-genai` 並會從 Hugging Face 下載模型權重。

## 不應提交的檔案

此 `.gitignore` 應排除 (而且大部分項目均已排除):
- `.venv/` ——Python 虛擬環境
- `node_modules/` ——npm 相依項
- `models/` ——已編譯的 ONNX 模型輸出 (——大型二進位檔案，由第 10 部分產生)
- `cache_dir/` ——Hugging Face 模型下載快取
- `.olive-cache/` ——Microsoft Olive 工作目錄
- `samples/audio/*.wav` ——產生的音訊範例 (可透過以下方式重新產生 `python samples/audio/generate_samples.py`)
- 標準 Python 建置成品 (`__pycache__/`, `*.egg-info/`, `dist/`等。)

## 授權條款

MIT——請參閱 `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->