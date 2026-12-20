<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local 工作坊——在裝置上建構 AI 應用程式

透過實作工作坊，學習如何在自己的電腦上執行語言模型，並使用 [Foundry Local](https://foundrylocal.ai) 及 [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **甚麼是 Foundry Local?** Foundry Local 是一個輕量級執行階段，讓您可完全在自己的硬件上下載、管理及提供語言模型服務。它提供 **與 OpenAI 相容的 API** 因此，任何支援 OpenAI 的工具或 SDK 都可以連線，無需雲端帳戶。

### 🌐 多語言支援

#### 透過 GitHub Action 支援 (自動更新，並保持最新)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[阿拉伯文](../ar/README.md) | [孟加拉文](../bn/README.md) | [保加利亞文](../bg/README.md) | [緬甸文 (緬甸)](../my/README.md) | [中文 (簡體)](../zh-CN/README.md) | [中文 (繁體，香港)](../zh-HK/README.md) | [中文 (繁體，澳門)](./README.md) | [中文 (繁體，台灣)](../zh-TW/README.md) | [克羅地亞文](../hr/README.md) | [捷克文](../cs/README.md) | [丹麥文](../da/README.md) | [荷蘭文](../nl/README.md) | [愛沙尼亞文](../et/README.md) | [芬蘭文](../fi/README.md) | [法文](../fr/README.md) | [德文](../de/README.md) | [希臘文](../el/README.md) | [希伯來文](../he/README.md) | [印地文](../hi/README.md) | [匈牙利文](../hu/README.md) | [印尼文](../id/README.md) | [意大利文](../it/README.md) | [日文](../ja/README.md) | [卡納達文](../kn/README.md) | [高棉文](../km/README.md) | [韓文](../ko/README.md) | [立陶宛文](../lt/README.md) | [馬來文](../ms/README.md) | [馬拉雅拉姆文](../ml/README.md) | [馬拉地文](../mr/README.md) | [尼泊爾文](../ne/README.md) | [尼日利亞皮欽語](../pcm/README.md) | [挪威文](../no/README.md) | [波斯文 (法爾西文)](../fa/README.md) | [波蘭文](../pl/README.md) | [葡萄牙文 (巴西)](../pt-BR/README.md) | [葡萄牙文 (葡萄牙)](../pt-PT/README.md) | [旁遮普文 (古木基文)](../pa/README.md) | [羅馬尼亞文](../ro/README.md) | [俄文](../ru/README.md) | [塞爾維亞文 (西里爾字母)](../sr/README.md) | [斯洛伐克文](../sk/README.md) | [斯洛文尼亞文](../sl/README.md) | [西班牙文](../es/README.md) | [斯瓦希里文](../sw/README.md) | [瑞典文](../sv/README.md) | [他加祿文 (菲律賓文)](../tl/README.md) | [泰米爾文](../ta/README.md) | [泰盧固文](../te/README.md) | [泰文](../th/README.md) | [土耳其文](../tr/README.md) | [烏克蘭文](../uk/README.md) | [烏爾都文](../ur/README.md) | [越南文](../vi/README.md)

> **想在本機複製存放庫？?**
>
> 此存放庫包含 50 多種語言的翻譯，會大幅增加下載大小。如要在沒有翻譯的情況下複製，請使用 sparse checkout：
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> 這樣即可取得完成課程所需的一切，同時大幅加快下載速度。
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## 學習目標

完成本工作坊後，您將能夠：

| # | 目標 |
|---|-----------|
| 1 | 安裝 Foundry Local，並使用 CLI 管理模型 |
| 2 | 掌握 Foundry Local SDK API，以程式方式管理模型 |
| 3 | 使用 Python、JavaScript 及 C SDK 連線至本機推論伺服器# SDK |
| 4 | 建構檢索增強生成 (RAG) 管線，根據您自己的資料生成答案 |
| 5 | 建立具有持續指示及角色設定的 AI 代理 |
| 6 | 透過回饋循環協調多代理工作流程 |
| 7 | 探索正式環境風格的總結應用程式——Zava Creative Writer |
| 8 | 使用黃金資料集及 LLM-as-judge 評分建構評估框架 |
| 9 | 使用 Whisper 轉錄音訊——透過 Foundry Local SDK 在裝置上進行語音轉文字 |
| 10 | 使用 ONNX Runtime GenAI 及 Foundry Local 編譯並執行自訂或 Hugging Face 模型 |
| 11 | 讓本機模型使用工具呼叫模式呼叫外部函式 |
| 12 | 為 Zava Creative Writer 建構具即時串流功能的瀏覽器介面 |

---

## 先決條件

| 要求 | 詳細資料 |
|-------------|---------|
| <strong>硬件</strong> | 要求因模型及執行提供者而異；請為所選變體預留足夠的記憶體及磁碟空間。 |
| <strong>作業系統</strong> | Windows、Apple silicon 上的 macOS，或受支援的 Linux。請參閱 [受支援的平台](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | 安裝方式： `winget install Microsoft.FoundryLocal` (Windows) 或 `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS)。請參閱 [CLI 參考文件](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) 及 [版本](https://github.com/microsoft/Foundry-Local/releases) 以了解安裝詳情。 |
| <strong>語言執行階段</strong> | **Python 3.11–3.14**, **..NET 10 SDK**, 或 **Node.js 22+**, 視乎您選擇的學習路線而定 |
| **Git** | 用於複製此存放庫 |

---

## 開始使用

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| 語言 | 快速入門 |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## 工作坊單元

### 第 1 部分：開始使用 Foundry Local

**實驗指南:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- 甚麼是 Foundry Local，以及它如何運作
- 在 Windows 和 macOS 上安裝 CLI
- 探索模型——列出、下載及執行模型
- 了解模型別名及動態連接埠

---

### 第 2 部分：深入了解 Foundry Local SDK

**實驗指南:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- 為何應在應用程式開發中使用 SDK，而非 CLI
- Python、JavaScript 及 C 的現行 SDK 模式#
- 服務管理、型錄瀏覽、模型生命週期 (下載、載入、卸載)
- 快速入門模式：Python `initialize()`、JavaScript `create()`、C# `CreateAsync()`
- 模型中繼資料、別名及依硬件而定的變體選擇

---

### 第 3 部分：SDK 和 API

**實驗指南:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- 從 Python、JavaScript 及 C 連線至 Foundry Local#
- 使用 Foundry Local SDK 以程式方式管理服務
- 透過與 OpenAI 相容的 API 串流傳送聊天完成內容
- 各語言的 SDK 方法參考

**程式碼範例:**

| 語言 | 檔案 | 說明 |
|----------|------|-------------|
| Python | `python/foundry-local.py` | 基本串流聊天 |
| C# | `csharp/BasicChat.cs` | 使用 .NET 進行串流聊天 |
| JavaScript | `javascript/foundry-local.mjs` | 使用 Node.js 進行串流聊天 |

---

### 第 4 部分：檢索增強生成 (RAG)

**實驗指南:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- 甚麼是 RAG，以及它的重要性
- 建構記憶體內知識庫
- 使用評分的關鍵字重疊檢索
- 組合有根據的系統提示
- 在裝置上執行完整的 RAG 管線

**程式碼範例:**

| 語言 | 檔案 |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 第 5 部分：建構 AI 代理

**實驗指南:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- 甚麼是 AI 代理 (與直接呼叫 LLM 相比)
- 此 `ChatAgent` 模式及 Microsoft Agent Framework
- 系統指示、角色設定及多輪對話
- 結構化輸出 (JSON) 格式的代理輸出

**程式碼範例:**

| 語言 | 檔案 | 說明 |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | 使用 Agent Framework 的單一代理 |
| C# | `csharp/SingleAgent.cs` | 單一代理 (ChatAgent 模式) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | 單一代理 (ChatAgent 模式) |

---

### 第 6 部分：多代理工作流程

**實驗指南:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- 多代理管線：研究員 → 撰寫員 → 編輯員
- 循序協調及回饋循環
- 共用設定及結構化交接
- 設計您自己的多代理工作流程

**程式碼範例:**

| 語言 | 檔案 | 說明 |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | 三代理管線 |
| C# | `csharp/MultiAgent.cs` | 三代理管線 |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | 三代理管線 |

---

### 第 7 部分：Zava Creative Writer——總結應用程式

**實驗指南:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- 包含 4 個專門代理的正式環境風格多代理應用程式
- 由評估器驅動回饋循環的循序管線
- 串流輸出、產品型錄搜尋、結構化 JSON 交接
- 以 Python 完整實作 (FastAPI)、JavaScript (Node.js CLI)及 C# (.NET 主控台)

**程式碼範例:**

| 語言 | 目錄 | 說明 |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | 含協調器的 FastAPI 網絡服務 |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI 應用程式 |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 主控台應用程式 |

---

### 第 8 部分：以評估為導向的開發

**實驗指南:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- 使用黃金資料集為 AI 代理建構系統化評估框架
- 以規則為基礎的檢查 (長度、關鍵字涵蓋率、禁用詞) + LLM-as-judge 評分
- 並排比較不同提示變體，並生成綜合評分卡
- 將第 7 部分的 Zava Editor 代理模式擴展為離線測試套件
- Python、JavaScript 及 C# 學習路線

**程式碼範例:**

| 語言 | 檔案 | 說明 |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | 評估框架 |
| C# | `csharp/AgentEvaluation.cs` | 評估框架 |
| JavaScript | `javascript/foundry-local-eval.mjs` | 評估框架 |

---

### 第 9 部分：使用 Whisper 進行語音轉錄

**實驗指南:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- 使用在本機執行的 OpenAI Whisper 進行語音轉文字轉錄
- 以私隱為先的音訊處理——音訊絕不會離開您的裝置
- Python、JavaScript 及 C# 學習路線；JavaScript 範例使用原生 `AudioSession`
- 附有 Zava 主題的音訊範例檔案，供實作練習

**程式碼範例:**

| 語言 | 檔案 | 說明 |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper 語音轉錄 |
| C# | `csharp/WhisperTranscription.cs` | Whisper 語音轉錄 |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper 語音轉錄 |

> **注意:** 範例使用 Foundry Local SDK 下載並載入 Whisper 模型，然後透過原生音訊工作階段或用戶端進行轉錄。請查看目錄以了解可用的 Whisper 別名。下載模型需要網際網絡連線；推論則在本機執行。

---

### 第 10 部分：使用自訂或 Hugging Face 模型

**實驗指南:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- 使用 ONNX Runtime GenAI model builder，將 Hugging Face 模型編譯為經最佳化的 ONNX 格式
- 針對硬件進行編譯 (CPU、NVIDIA GPU、DirectML、WebGPU) 及量化 (int4、fp16、bf16)
- 為 Foundry Local 建立 chat-template 設定檔
- 將已編譯的模型新增至 Foundry Local 快取
- 透過 CLI、REST API 及 OpenAI SDK 執行自訂模型
- 參考範例：編譯 Qwen/Qwen3-0.6B 全流程

---

### 第 11 部分：使用本機模型呼叫工具

**實驗指南:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- 讓本機模型能夠呼叫外部函式 (工具/函式呼叫)
- 使用 OpenAI 函式呼叫格式定義工具結構描述
- 處理多輪工具呼叫對話流程
- 在本機執行工具呼叫，並將結果傳回模型
- 使用工具呼叫前，先檢查模型功能
- 使用相容 OpenAI 的用戶端進行工具呼叫

**程式碼範例:**

| 語言 | 檔案 | 描述 |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | 天氣工具呼叫/人口工具 |
| C# | `csharp/ToolCalling.cs` | 使用 .NET 進行工具呼叫 |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | 使用 OpenAI 用戶端進行工具呼叫 |

---

### 第 12 部分：為 Zava Creative Writer 建立網頁 UI

**實驗指南:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- 為 Zava Creative Writer 新增以瀏覽器為基礎的前端
- 透過 Python 提供共用 UI (FastAPI)、JavaScript (Node.js HTTP)及 C# (ASP.NET Core)
- 在瀏覽器中使用 Fetch API 和 ReadableStream 接收串流 NDJSON
- 即時代理程式狀態徽章及即時文章文字串流

**程式碼 (共用 UI):**

| 檔案 | 描述 |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | 頁面版面配置 |
| `zava-creative-writer-local/ui/style.css` | 樣式 |
| `zava-creative-writer-local/ui/app.js` | 串流讀取器及 DOM 更新邏輯 |

**後端新增項目:**

| 語言 | 檔案 | 描述 |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | 已更新以提供靜態 UI |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | 用來包裝協調程式的新 HTTP 伺服器 |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | 新的 ASP.NET Core Minimal API 專案 |

---

### 第 13 部分：工作坊完成

**實驗指南:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- 總結你在全部 12 個部分中建立的內容
- 進一步擴充應用程式的構想
- 資源及文件連結

---

## 專案結構

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## 資源

| 資源 | 連結 |
|----------|------|
| Foundry Local 網站 | [foundrylocal.ai](https://foundrylocal.ai) |
| 模型目錄 | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| 入門指南 | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK 參考 | [Microsoft Learn - SDK 參考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## 授權

本專案採用以下授權： [MIT 授權](../../LICENSE).

---

**祝你建置順利 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->