# 第 1 部分：開始使用 Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## 什麼是 Foundry Local？

[Foundry Local](https://foundrylocal.ai) 可讓您執行 AI 模型 <strong>直接在您的電腦上</strong>, 而不需要 Azure 訂閱。初次下載模型和執行提供者時需要網際網路連線；完成設定後，推論會在本機執行。它可以：

- <strong>在本機下載並執行模型</strong> 並自動最佳化硬體設定 (GPU、CPU 或 NPU)
- **提供與 OpenAI 相容的 API** 讓您使用熟悉的 SDK 和工具
- **不需要 Azure 訂閱** 也不需要註冊帳戶，只要安裝就能開始開發

您可以把它想成專屬於自己的私人 AI，完全在您的電腦上執行。

## 學習目標

完成本實驗後，您將能夠：

- 在您的作業系統上安裝 Foundry Local CLI
- 了解模型別名及其運作方式
- 下載並執行您的第一個本機 AI 模型
- 從命令列向本機模型傳送聊天訊息
- 了解本機 AI 模型與雲端代管 AI 模型的差異

---

## 必要條件

### 系統需求

| 需求項目 | 最低需求 | 建議需求 |
|-------------|---------|-------------|
| **RAM** | 依模型而異 | 工作坊範例建議使用 8 GB 或更多 |
| <strong>磁碟空間</strong> | 依模型和執行提供者而異 | 工作坊下載內容需要 10 GB 可用空間 |
| **CPU / GPU / NPU** | 支援的裝置和執行提供者 | 請參閱 [硬體指引](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) 以了解您的裝置 |
| <strong>作業系統</strong> | Windows、搭載 Apple 晶片的 macOS，或受支援的 Linux | 請參閱 [平台資訊](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **注意:** 別名會為您的硬體選擇可用的變體。可用的 CPU、GPU 和 NPU 提供者取決於您的裝置、驅動程式和模型。

### 安裝 Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** 請參閱 [Foundry Local 發行版本](https://github.com/microsoft/Foundry-Local/releases) 以取得可用的 Linux 套件和平台需求。

確認安裝：
```bash
foundry --version
```

---

## 實驗練習

### 練習 1：探索可用模型

Foundry Local 隨附經過預先最佳化的開放原始碼模型目錄。列出這些模型：

```bash
foundry model list
```

目錄包含聊天模型，例如 `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` 和 `qwen3-0.6b`，以及語音模型，例如 `whisper-base` 和 `whisper-large-v3-turbo`。可用性、下載大小和支援的功能會因模型變體而異。使用 `foundry model info <alias>` 和 `foundry model list --variants` 來查看目前的目錄。

> **什麼是模型別名?** 像 `phi-3.5-mini` 這樣的別名是簡短的模型名稱。Foundry Local 會為您的硬體選擇可用的變體；如果您需要特定裝置，請指定變體 ID。

### 練習 2：執行您的第一個模型

下載模型並開始互動式聊天：

```bash
foundry run phi-3.5-mini
```

第一次執行時，Foundry Local 將會：
1. 偵測您的硬體
2. 下載最佳的模型變體 (這可能需要幾分鐘)
3. 將模型載入記憶體
4. 開始互動式聊天工作階段

試著問它幾個問題：
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

輸入 `exit` 或按下 `Ctrl+C` 即可結束。

### 練習 3：預先下載模型

如果您想下載模型，但不開始聊天：

```bash
foundry model download phi-3.5-mini
```

查看您的電腦上已下載的模型：

```bash
foundry cache list
```

### 練習 4：了解架構

SDK 可以在您的應用程式中執行推論，也可以選擇性地公開 **本機 HTTP 服務** 並提供與 OpenAI 相容的 REST API。在本工作坊以服務為基礎的範例中：

1. 當用戶端需要 HTTP 存取時，請啟動本機服務。
2. 請查詢服務端點，不要假設連接埠號。使用 `foundry server status` 來取得 CLI 服務的端點；若是由 SDK 管理的服務，則使用 SDK 提供的端點資訊。
3. 使用相容的用戶端程式庫，向該端點傳送要求。

![Foundry Local 架構](../../../translated_images/zh-TW/part1-architecture.f6887b84d23f9e1d.webp)

> **重要:** 本機服務可以使用動態連接埠或設定的連接埠。傳送要求前，請確認目前的端點；不要假設範例中的連接埠與您的電腦相同。

---

## 重點整理

| 概念 | 學習內容 |
|---------|------------------|
| 裝置端 AI | 推論會在您的裝置上執行；初次下載模型和提供者時需要網際網路連線 |
| 模型別名 | 例如 `phi-3.5-mini` 這類別名會自動為您的硬體選擇最佳變體 |
| 服務連接埠 | 請查詢服務端點，不要假設連接埠號 |
| CLI 和 SDK | 使用 CLI (`foundry run`) 或 SDK；SDK 的 HTTP 服務為選用功能 |

---

## 接下來

繼續閱讀 [第 2 部分：深入探索 Foundry Local SDK](part2-foundry-local-sdk.md) 以精通 SDK API，透過程式管理模型、服務和快取。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->