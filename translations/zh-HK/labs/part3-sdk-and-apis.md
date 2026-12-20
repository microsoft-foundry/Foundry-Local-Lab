![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 3 部分：使用 Foundry Local SDK 搭配 OpenAI

> **目標:** 連線至本機模型，並觀察串流回應。

## 概覽

在第 2 部分中，你已了解 Foundry Local SDK 如何準備模型。在本實驗中，你會透過原生工作階段或 OpenAI 相容用戶端向模型提問。

SDK 管理 <strong>控制平面</strong>: 尋找、下載及載入模型。至於 <strong>數據平面</strong>, OpenAI 用戶端可以向選用的本機網絡服務傳送聊天請求，而原生工作階段則在處理程序內執行。選擇 Python、JavaScript 或 C#.

![SDK 架構](../../../translated_images/zh-HK/part3-sdk-architecture.9925e51f20a277e5.webp)

## 學習目標

完成本實驗後，你將能夠：

- 使用 Foundry Local SDK 準備模型。
- 說明選用的網絡服務及其本機 URL。
- 使用原生工作階段或 OpenAI SDK 用戶端傳送聊天完成請求。
- 解釋串流回應與接收完整回應有何不同。
- 比較原生處理程序內聊天與 OpenAI 相容 HTTP。

---

## 先決條件

完成 [第 1 部分](part1-getting-started.md) 及 [第 2 部分](part2-foundry-local-sdk.md)。為你選擇的路線安裝 Python 3.11–3.14、Node.js 22 或更新版本，或 .NET 10 SDK。Python 版本範圍亦涵蓋工作坊需求中的 Agent Framework 相依項目。

C# 專案以 .NET 10 為目標。請參閱 [.NET 生命週期](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

首次下載套件和模型時需要互聯網連線。模型可用性和硬件支援各有不同；請使用 `foundry model list` 查看你的裝置可用的別名。

---

## 實驗練習

### 練習 1：設定環境

使用與你選擇的範例配套的相依項目清單。這樣可確保已安裝的 API 與範例配合，避免混用不同世代的 SDK。

<details>
<summary><b>🐍 Python</b></summary>

在儲存庫根目錄建立並啟用虛擬環境：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 或 Linux 上：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

目前的 Foundry 套件是 `foundry-local-sdk`，匯入名稱為 `foundry_local_sdk`; `openai` 提供用戶端。舊的 `foundry_local` 匯入方式和 `FoundryLocalManager(alias)` bootstrap 是舊版 API。請參閱 [遷移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

此專案會安裝 `foundry-local-sdk` 及 `openai`。其 `package.json` 會決定 SDK 版本：使用其他版本的範例前，請先檢查版本。

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

此專案使用 Foundry Local 和 OpenAI NuGet 套件。建立新專案時，請使用 [目前的 SDK 專案設定](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 及其平台專屬的執行提供者指南。參照 `0.9.x` WinML 套件的舊專案檔屬於舊版；未完成遷移前，請勿將其設定與目前的 SDK 指示混用。

</details>

### 練習 2：執行串流聊天完成

開啟你所選路線的完整範例，並在執行前逐步了解以下步驟：

1. <strong>初始化管理員</strong> 並從其目錄按別名取得模型。
2. <strong>下載並載入模型</strong> 以便模型準備好進行推論。
3. **選擇請求路徑:** Python 和 C# 會使用本機網絡服務和 OpenAI 用戶端。JavaScript 會建立原生 `ChatSession`，因此不會啟動網絡服務。
4. <strong>傳送聊天完成請求</strong> 並使用已載入的模型。文字區塊到達時逐一列印，然後進行清理。

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

閱讀 [`foundry-local.py`](../../../python/foundry-local.py)，然後從 `python` 目錄執行：

```bash
python foundry-local.py
```

留意 `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`、以及 `model.download()` / `model.load()`。在 `manager.start_web_service()`之後，範例會根據 `manager.urls[0]`建立 OpenAI 基底 URL。API 金鑰只是這個本機端點的佔位符。

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

閱讀 [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)，然後從 `javascript` 目錄執行：

```bash
node foundry-local.mjs
```

管理員是 `FoundryLocalManager.create()`的傳回值。範例會透過 `manager.catalog`取得並載入模型，然後建立 `ChatSession` 和 `Request`。其 `for await` 迴圈會列印 `processStreamingRequest()`中的文字項目。工作階段、模型和管理員會在 `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

閱讀 [`BasicChat.cs`](../../../csharp/BasicChat.cs)。儲存庫的路由器會從 `csharp` 目錄執行此範例：

```bash
dotnet run chat
```

依序執行 `CreateAsync`、目錄查詢、下載和載入，然後進行 OpenAI `ChatClient` 呼叫。如需另一個目前版本的範例，請參閱 [官方 C# 網絡伺服器範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

你應該會看到一個回答黃金比例相關問題的回應。實際措辭會有所不同。首次執行時，下載模型或執行提供者可能需要一些時間；如果某個別名無法使用，請從目錄中選擇另一個聊天模型。

> **疑難排解:** 如果 OpenAI 用戶端無法連線，請檢查網絡服務是否已在讀取其 URL 前啟動，以及用戶端是否使用該 URL，並附上 `/v1`。不要猜測連接埠。若要了解目前的設定和提供者註冊方式，請參考 [官方整合範例](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

在 Windows 上，如果重新導向的 Python 輸出引發 `UnicodeEncodeError`，請在執行範例前於 PowerShell 設定 `$env:PYTHONIOENCODING = "utf-8"` 。模型回應可能包含超出終端機預設編碼範圍的字元。

### 練習 3：試驗提示

範例成功執行後，每次只改動一項內容，並比較結果：

1. 更改使用者問題。模型需要哪些資訊才能回答？
2. 加入系統訊息以描述助理的角色，然後保留相同的使用者問題。
3. 試用非串流完成：用戶端會傳回完整答案，而不是在區塊到達時逐一列印。請按照 [整合指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) 中適用於你的語言和已安裝 SDK 的指示操作。
4. 將別名改為另一個可用的聊天模型。比較回應速度和質素，而不只是下載大小。

別名是用於查詢目錄的簡短名稱； `model.id` 則用來識別所選的變體。HTTP 用戶端會在請求中使用該 ID，而 JavaScript 原生工作階段則由模型物件建立。

### 練習 4：試用原生聊天

上面的 Python 和 C# 範例使用本機 HTTP 端點。JavaScript 範例使用原生聊天，會在處理程序內執行，無需啟動該端點。如果你的應用程式不需要外部 HTTP 用戶端，這種方式便很實用。

不同世代的 SDK API 各有不同。JavaScript 套件 2.5.0 支援 `ChatSession`；較舊的直接 `ChatClient` 已棄用。 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) 示範了原生工作階段。請使用與你所選 API 相符的完整範例和相依項目版本。

---

## 重點摘要

| 概念 | 學到的內容 |
|---------|------------------|
| 控制平面 | Foundry Local 會準備和管理模型。 |
| 數據平面 | 推論用戶端會傳送提示並接收答案。 |
| 動態端點 | 在服務啟動後讀取服務 URL，並將其與 `/v1`. |
| 串流 | 回應會以區塊形式傳送，而非一次傳回完整訊息。 |
| 相容性 | Foundry Local 支援 OpenAI 相容介面；不同功能和模型可能有所差異。 |
| 原生聊天 | 處理程序內推論是本機 HTTP 用戶端以外的另一種選擇。 |

## 資源

- [目前的 SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK 遷移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI 相容推論整合](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [原生聊天完成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 下一步

繼續前往 [第 4 部分：建立 RAG 應用程式](part4-rag-fundamentals.md) 了解如何根據你自己的文件，為本機模型的答案提供依據。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->