# 第 1 部分：開始使用 Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## 甚麼是 Foundry Local？

[Foundry Local](https://foundrylocal.ai) 讓你執行 AI 模型 <strong>直接在你的電腦上</strong>, 無需 Azure 訂閱。初次下載模型及執行提供者時需要連線至互聯網；設定完成後，推論會在本機執行。它：

- <strong>在本機下載及執行模型</strong> 並自動最佳化硬件 (GPU、CPU 或 NPU)
- **提供與 OpenAI 相容的 API** 讓你使用熟悉的 SDK 和工具
- **無需 Azure 訂閱** 或註冊帳戶——只需安裝即可開始開發

你可以將它想像成專屬於你的私人 AI，完全在你的電腦上執行。

## 學習目標

完成此實驗後，你將能夠：

- 在你的作業系統上安裝 Foundry Local CLI
- 了解甚麼是模型別名，以及它們如何運作
- 下載並執行你的第一個本機 AI 模型
- 從命令列向本機模型傳送聊天訊息
- 了解本機 AI 模型與雲端代管 AI 模型之間的分別

---

## 先決條件

### 系統需求

| 需求 | 最低要求 | 建議 |
|-------------|---------|-------------|
| **RAM** | 視乎模型而定 | 工作坊範例需要 8 GB 或以上 |
| <strong>磁碟空間</strong> | 視乎模型及執行提供者而定 | 工作坊下載需要 10 GB 可用空間 |
| **CPU / GPU / NPU** | 支援的裝置及執行提供者 | 查看 [硬件指引](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) 以了解適用於你的裝置的資訊 |
| <strong>作業系統</strong> | Windows、Apple silicon 上的 macOS，或受支援的 Linux | 請參閱 [平台資訊](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **注意:** 別名會選取適用於你硬件的可用變體。可用的 CPU、GPU 及 NPU 提供者取決於你的裝置、驅動程式及模型。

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

**Linux:** 請參閱 [Foundry Local 發行版本](https://github.com/microsoft/Foundry-Local/releases) 以查看可用的 Linux 套件及平台需求。

驗證安裝：
```bash
foundry --version
```

---

## 實驗練習

### 練習 1：探索可用模型

Foundry Local 包含預先最佳化的開源模型目錄。列出模型：

```bash
foundry model list
```

目錄包括聊天模型，例如 `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` 和 `qwen3-0.6b`，以及語音模型，例如 `whisper-base` 和 `whisper-large-v3-turbo`。不同模型變體的可用性、下載大小及支援功能各有不同。使用 `foundry model info <alias>` 和 `foundry model list --variants` 以檢視目前的目錄。

> **甚麼是模型別名？?** 例如 `phi-3.5-mini` 是一個簡短的模型名稱。Foundry Local 會為你的硬件選取可用的變體；如果需要指定裝置，請指定變體 ID。

### 練習 2：執行你的第一個模型

下載模型並開始互動式聊天：

```bash
foundry run phi-3.5-mini
```

第一次執行時，Foundry Local 會：
1. 偵測你的硬件
2. 下載最佳模型變體 (這可能需要幾分鐘)
3. 將模型載入記憶體
4. 開始互動式聊天工作階段

試着問它一些問題：
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

輸入 `exit` 或按 `Ctrl+C` 以退出。

### 練習 3：預先下載模型

如果你想下載模型而不開始聊天：

```bash
foundry model download phi-3.5-mini
```

檢查你的電腦上已下載哪些模型：

```bash
foundry cache list
```

### 練習 4：了解架構

SDK 可以在你的應用程式中執行推論，或提供可選的 **本機 HTTP 服務** 並配備與 OpenAI 相容的 REST API。本工作坊中以服務為基礎的範例會：

1. 當用戶端需要 HTTP 存取時，啟動本機服務。
2. 探索其端點，而不要假設連接埠。使用 `foundry server status` CLI 服務的端點；如使用 SDK 管理的服務，則使用 SDK 提供的端點資訊。
3. 使用相容的用戶端程式庫向該端點傳送要求。

![Foundry Local 架構](../../../translated_images/zh-HK/part1-architecture.f6887b84d23f9e1d.webp)

> **重要:** 本機服務可使用動態連接埠或已設定的連接埠。傳送要求前，請查看目前的端點；不要假設範例中的連接埠與你的電腦相同。

---

## 重點摘要

| 概念 | 所學內容 |
|---------|------------------|
| 裝置端 AI | 推論會在你的裝置上執行；初次下載模型及提供者需要連線至互聯網 |
| 模型別名 | 例如 `phi-3.5-mini` 這類別名會自動選取最適合你硬件的變體 |
| 服務連接埠 | 查看服務端點，而不要假設連接埠 |
| CLI 和 SDK | 使用 CLI (`foundry run`) 或 SDK；SDK 的 HTTP 服務為可選功能 |

---

## 下一步

繼續前往 [第 2 部分：深入探索 Foundry Local SDK](part2-foundry-local-sdk.md) 以掌握用於以程式方式管理模型、服務及快取的 SDK API。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->