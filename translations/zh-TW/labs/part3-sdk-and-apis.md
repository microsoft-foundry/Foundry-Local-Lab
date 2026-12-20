![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 3 部分：使用 Foundry Local SDK 搭配 OpenAI

> **目標:** 連線至本機模型並觀察串流回應。

## 概觀

在第 2 部分中，你已了解 Foundry Local SDK 如何準備模型。在本實驗中，你將透過原生工作階段或 OpenAI 相容用戶端向模型提問。

SDK 負責管理 <strong>控制平面</strong>: 尋找、下載及載入模型。至於 <strong>資料平面</strong>, OpenAI 用戶端可向選用的本機 Web 服務傳送聊天請求，而原生工作階段則在處理程序內執行。請選擇 Python、JavaScript 或 C#.

![SDK 架構](../../../translated_images/zh-TW/part3-sdk-architecture.9925e51f20a277e5.webp)

## 學習目標

完成本實驗後，你將能夠：

- 使用 Foundry Local SDK 準備模型。
- 說明選用的 Web 服務及其本機 URL。
- 使用原生工作階段或 OpenAI SDK 用戶端傳送聊天完成請求。
- 說明串流回應與接收完整回應有何不同。
- 比較在處理程序內執行的原生聊天與 OpenAI 相容 HTTP。

---

## 必要條件

完成 [第 1 部分](part1-getting-started.md) 和 [第 2 部分](part2-foundry-local-sdk.md)。請為所選路徑安裝 Python 3.11–3.14、Node.js 22 或更新版本，或 .NET 10 SDK。Python 版本範圍也涵蓋工作坊需求中的 Agent Framework 相依性。

C# 專案的目標版本為 .NET 10。請參閱 [.NET 生命週期](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

首次下載套件和模型時需要網際網路連線。模型的可用性和硬體支援狀況各不相同；請使用 `foundry model list` 查看裝置可用的別名。

---

## 實驗練習

### 練習 1：設定環境

使用所選範例隨附的相依性資訊清單。這可確保安裝的 API 與範例相符，避免混用不同世代的 SDK。

<details>
<summary><b>🐍 Python</b></summary>

在存放庫根目錄中建立並啟用虛擬環境：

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

目前的 Foundry 套件是 `foundry-local-sdk`，匯入時使用 `foundry_local_sdk`; `openai` 提供用戶端。舊版的 `foundry_local` 匯入和 `FoundryLocalManager(alias)` 啟動程序是舊版 API。請參閱 [移轉指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

此專案會安裝 `foundry-local-sdk` 和 `openai`。其 `package.json` 會決定 SDK 版本：使用其他版本的範例前，請先確認版本。

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

此專案使用 Foundry Local 和 OpenAI NuGet 套件。建立新專案時，請使用 [目前的 SDK 專案設定](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 及其平台專屬的執行提供者指引。參照 `0.9.x` WinML 套件的舊版專案檔案已過時；未先進行移轉時，請勿將其中的設定與目前的 SDK 指示混用。

</details>

### 練習 2：執行串流聊天完成

開啟所選路徑的完整範例，並在執行前依序查看以下步驟：

1. <strong>初始化管理員</strong> 並從其目錄中依別名取得模型。
2. <strong>下載並載入模型</strong> 讓模型準備好進行推論。
3. **選擇請求路徑:** Python 和 C# 會使用本機 Web 服務和 OpenAI 用戶端。JavaScript 會建立原生 `ChatSession`，因此不會啟動 Web 服務。
4. <strong>傳送聊天完成請求</strong> 使用已載入的模型。文字區塊送達時逐一列印，然後進行清理。

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

閱讀 [`foundry-local.py`](../../../python/foundry-local.py)，然後從 `python` 目錄執行：

```bash
python foundry-local.py
```

請留意 `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`和 `model.download()` / `model.load()`。在 `manager.start_web_service()`之後，範例會從 `manager.urls[0]`建構 OpenAI 基底 URL。API 金鑰只是此本機端點的佔位符。

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

閱讀 [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)，然後從 `javascript` 目錄執行：

```bash
node foundry-local.mjs
```

管理員是 `FoundryLocalManager.create()`的回傳值。範例會透過 `manager.catalog`取得並載入模型，接著建立 `ChatSession` 和 `Request`。其 `for await` 迴圈會列印來自 `processStreamingRequest()`的文字項目。工作階段、模型和管理員會在 `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

閱讀 [`BasicChat.cs`](../../../csharp/BasicChat.cs)。存放庫的路由器會從 `csharp` 目錄執行此範例：

```bash
dotnet run chat
```

依序查看 `CreateAsync`、目錄查詢、下載和載入，然後查看 OpenAI `ChatClient` 呼叫。如需另一個目前版本的範例，請參閱 [官方 C# Web 伺服器範例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

你應該會看到模型回答與黃金比例相關的問題。實際措辭可能有所不同。首次執行時，下載模型或執行提供者可能需要一些時間；如果某個別名無法使用，請從目錄中選擇其他聊天模型。

> **疑難排解:** 如果 OpenAI 用戶端無法連線，請確認 Web 服務已在讀取其 URL 之前啟動，而且用戶端使用該 URL 並搭配 `/v1`。請勿自行猜測連接埠。若要確認目前的設定和提供者註冊方式，請參考 [官方整合範例](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

在 Windows 上，如果重新導向的 Python 輸出引發 `UnicodeEncodeError`，請在執行範例前於 PowerShell 中設定 `$env:PYTHONIOENCODING = "utf-8"` 。模型回應可能包含超出終端機預設編碼範圍的字元。

### 練習 3：嘗試不同提示

範例成功執行後，每次只改變一個項目並比較結果：

1. 更改使用者問題。模型需要哪些資訊才能回答？
2. 新增系統訊息來描述助理的角色，然後保留相同的使用者問題。
3. 嘗試非串流完成：用戶端會傳回完整答案，而不是在文字區塊送達時逐一列印。請依照 [整合指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) 中適用於你所用語言和已安裝 SDK 的說明操作。
4. 將別名改成其他可用的聊天模型。請比較回應時間和品質，而不只是下載大小。

別名是用於目錄查詢的簡短名稱； `model.id` 則會識別所選的變體。HTTP 用戶端會在請求中使用該 ID，而 JavaScript 原生工作階段則是從模型物件建立。

### 練習 4：嘗試原生聊天

上述 Python 和 C# 範例使用本機 HTTP 端點。JavaScript 範例使用原生聊天，會在處理程序內執行，且不需要啟動該端點。如果你的應用程式不需要外部 HTTP 用戶端，這種方式就很實用。

各世代 SDK 的 API 不同。JavaScript 套件 2.5.0 支援 `ChatSession`；較舊的直接 `ChatClient` 已淘汰。請參閱 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) 以了解原生工作階段。請使用與所選 API 相符的完整範例和相依性版本。

---

## 重點整理

| 概念 | 學習內容 |
|---------|------------------|
| 控制平面 | Foundry Local 會準備並管理模型。 |
| 資料平面 | 推論用戶端會傳送提示並接收答案。 |
| 動態端點 | 服務啟動後讀取服務 URL，並搭配 `/v1`. |
| 串流 | 回應會以區塊形式送達，而非一次傳回完整訊息。 |
| 相容性 | Foundry Local 支援 OpenAI 相容介面；個別功能和模型可能有所不同。 |
| 原生聊天 | 在處理程序內進行推論，是本機 HTTP 用戶端以外的另一種選擇。 |

## 資源

- [目前的 SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK 移轉指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI 相容推論整合](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [原生聊天完成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 後續步驟

繼續前往 [第 4 部分：建置 RAG 應用程式](part4-rag-fundamentals.md) 了解如何以自己的文件為本機模型的回答提供依據。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->