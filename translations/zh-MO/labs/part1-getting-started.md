# 第 1 部分：開始使用 Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## 甚麼是 Foundry Local？

[Foundry Local](https://foundrylocal.ai) 讓您執行 AI 模型 <strong>直接在您的電腦上</strong>, 無需 Azure 訂閱。首次下載模型和執行提供者時需要網際網絡連線；設定完成後，推論會在本機執行。它可以：

- <strong>在本機下載及執行模型</strong> 並自動進行硬件最佳化 (GPU、CPU 或 NPU)
- **提供與 OpenAI 相容的 API** 讓您使用熟悉的 SDK 和工具
- **無需 Azure 訂閱** 亦無需註冊——只需安裝並開始開發

您可以把它想像成專屬於您的私人 AI，完全在您的電腦上執行。

## 學習目標

完成本實驗後，您將能夠：

- 在您的作業系統上安裝 Foundry Local CLI
- 了解模型別名是甚麼以及其運作方式
- 下載並執行您的第一個本機 AI 模型
- 從命令列向本機模型傳送聊天訊息
- 了解本機 AI 模型與雲端託管 AI 模型的分別

---

## 先決條件

### 系統需求

| 需求 | 最低配置 | 建議配置 |
|-------------|---------|-------------|
| **RAM** | 視乎模型而定 | 工作坊範例需要 8 GB 或以上 |
| <strong>磁碟空間</strong> | 視乎模型及執行提供者而定 | 工作坊下載需要 10 GB 可用空間 |
| **CPU / GPU / NPU** | 受支援的裝置及執行提供者 | 請查看 [硬件指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) 以了解您的裝置 |
| <strong>作業系統</strong> | Windows、Apple silicon 上的 macOS，或受支援的 Linux | 請參閱 [平台資訊](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **注意:** 別名會為您的硬件選取可用的變體。可用的 CPU、GPU 和 NPU 提供者視乎您的裝置、驅動程式及模型而定。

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

**Linux:** 請參閱 [Foundry Local 版本](https://github.com/microsoft/Foundry-Local/releases) 以查看可用的 Linux 套件及平台需求。

驗證安裝：
```bash
foundry --version
```

---

## 實驗練習

### 練習 1：探索可用模型

Foundry Local 內含經過預先最佳化的開源模型目錄。列出這些模型：

```bash
foundry model list
```

目錄包含聊天模型，例如 `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` 及 `qwen3-0.6b`，以及語音模型，例如 `whisper-base` 及 `whisper-large-v3-turbo`。不同模型變體的可用性、下載大小及支援功能各有不同。使用 `foundry model info <alias>` 及 `foundry model list --variants` 以檢視目前的目錄。

> **甚麼是模型別名?** 例如 `phi-3.5-mini` 這類別名是簡短的模型名稱。Foundry Local 會為您的硬件選取可用的變體；如需指定裝置，請指定變體 ID。

### 練習 2：執行您的第一個模型

下載模型並以互動方式開始聊天：

```bash
foundry run phi-3.5-mini
```

首次執行時，Foundry Local 會：
1. 偵測您的硬件
2. 下載最佳模型變體 (這可能需要數分鐘)
3. 將模型載入記憶體
4. 開始互動式聊天工作階段

試著向它提問：
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

輸入 `exit` 或按 `Ctrl+C` 以結束。

### 練習 3：預先下載模型

如果您想下載模型但不開始聊天：

```bash
foundry model download phi-3.5-mini
```

查看哪些模型已下載至您的電腦：

```bash
foundry cache list
```

### 練習 4：了解架構

SDK 可在您的應用程式中執行推論，亦可選擇性地提供 **本機 HTTP 服務** 並使用與 OpenAI 相容的 REST API。對於本工作坊中以服務為基礎的範例：

1. 當用戶端需要 HTTP 存取時，啟動本機服務。
2. 請查明其端點，不要假設連接埠。使用 `foundry server status` CLI 服務，或使用由 SDK 管理的服務所提供的端點資訊。
3. 使用相容的用戶端程式庫向該端點傳送請求。

![Foundry Local 架構](../../../translated_images/zh-MO/part1-architecture.f6887b84d23f9e1d.webp)

> **重要:** 本機服務可以使用動態或已設定的連接埠。傳送請求前請查看目前的端點；不要假設範例中的連接埠與您的電腦相同。

---

## 重點摘要

| 概念 | 您學到的內容 |
|---------|------------------|
| 裝置端 AI | 推論在您的裝置上執行；首次下載模型及提供者時需要網際網絡連線 |
| 模型別名 | 例如 `phi-3.5-mini` 這類別名會自動為您的硬件選取最佳變體 |
| 服務連接埠 | 查看服務端點，而不要假設連接埠 |
| CLI 和 SDK | 使用 CLI (`foundry run`) 或 SDK；SDK 的 HTTP 服務屬於可選功能 |

---

## 後續步驟

繼續閱讀 [第 2 部分：深入了解 Foundry Local SDK](part2-foundry-local-sdk.md) 以掌握用於以程式管理模型、服務及快取的 SDK API。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->