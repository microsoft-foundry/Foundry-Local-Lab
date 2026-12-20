![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 6 部分：多代理工作流程

> **目標:** 將專門代理連接成一個本機、循序執行的工作流程，並了解資訊如何在代理之間傳遞。

## 為何使用多代理？

在第 5 部分，你為一個代理設定了角色。多代理工作流程會將較大的任務拆分成較小的角色，例如一個代理提出筆記，另一個代理撰寫草稿，第三個代理則進行審閱。

這種分工讓每個步驟更容易檢查，但不代表結果會自動變得準確。每個代理都可能重複或引入錯誤，因此請以可靠來源核實重要內容。

![多代理工作流程](../../../translated_images/zh-MO/part6-multi-agent-flow.8814fb729ce55c93.webp)

| 模式 | 說明 |
|---------|-------------|
| 循序執行 | 某個步驟的輸出會成為下一個步驟的輸入。 |
| 回饋迴圈 | 評估者的回饋會觸發修訂，並受停止規則限制。 |
| 共用模型 | 代理使用相同的本機模型或端點，但採用不同指示。這不會自動共用彼此的對話記錄。 |
| 結構化交接 | 經驗證的結構（例如 JSON 物件）可讓輸出更容易處理。 |

---

## 練習

### 練習 1 - 執行多代理管線

範例採用 Researcher → Writer → Editor 的流程。選擇一種語言，並在儲存庫根目錄執行完整範例。首次下載模型和執行提供者可能需要一些時間。

<details>
<summary><strong>🐍 Python</strong></summary>

使用 Python 3.11–3.14，設定工作坊環境：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

在 macOS 或 Linux 上：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

閱讀 [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py)。它會建立三個 Agent Framework `Agent` 物件，並使用同一個 `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

閱讀 [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)。它使用範例中手寫的三個 `ChatAgent`執行個體，而非 Microsoft Agent Framework。這些執行個體共用一個指向本機服務的 OpenAI 用戶端；這個多代理包裝程式不會保留對話記錄。

請使用 Node.js 22 或更新版本，工作坊的 `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

閱讀 [`MultiAgent.cs`](../../../csharp/MultiAgent.cs)。它使用 `AsAIAgent()` 透過一個本機 OpenAI 聊天用戶端建立三個 Agent Framework 代理。此專案以 .NET 10 為目標。

</details>

**預期結果:** 程式會列印研究筆記、草稿和編輯評語。Python 範例使用 `phi-4-mini`；JavaScript 和 C# 範例則使用 `phi-3.5-mini`。輸出結果和模型是否可用會有所不同。如有需要，請選用其他可用的聊天別名。

### 練習 2 - 追蹤交接

在範例中找出以下三個呼叫，並追蹤資料：

1. 「 **Researcher** 」會接收主題並產生筆記。
2. 「 **Writer** 」會接收這些筆記並撰寫文章草稿。
3. 「 **Editor** 」會同時接收筆記和草稿，並給出評語。

在 Python 和 JavaScript 中，交接會使用上一個結果的 `.text`；C# 則會將傳回的回應物件插入下一個提示中。程式碼會明確依次呼叫每個代理。雖然 Python 和 C# 使用 Agent Framework <strong>代理</strong>, ，但這三個範例都沒有建立 Agent Framework 工作流程：流程順序是以手寫應用程式碼實現的。

**預期結果:** 你能準確指出每個代理會收到哪些文字。這些範例中的 Researcher 沒有網絡搜尋工具：它所做的「研究」是根據模型已有知識生成的內容，而非經核實的證據。Editor 可以將草稿與筆記作比較，但無法獨立確認筆記是否屬實。

> **提示:** 此處的評語 `ACCEPT` 或 `REVISE` 都只是生成的文字。範例會列印這些文字，但不會解析內容、重試或執行發布規則。

### 練習 3 - 新增第四個代理

在你選用的範例副本中，於呼叫 Editor 之後新增一個標題撰寫代理。指示它提出三個不同的標題，並將草稿傳給它。沿用現有代理的建構模式：Python `Agent(client=client, ...)`、JavaScript `new ChatAgent({ client, modelId: model.id, ... })`或 C# `chatClient.AsAIAgent(...)`.

請將相應範例插入到列印 Editor 評語之後、清理工作之前。這些程式碼片段會使用範例中已建立的變數；它們並非獨立程式。

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

請將程式碼片段放在現有的 `try` 區塊內，這樣用戶端仍會保持開啟。

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**預期結果:** 新步驟會根據草稿列印標題建議。在現有流程中，無論 Editor 的評語如何，這個步驟都會執行。如果你希望它只在獲接納後執行，請明確實作並驗證該決策，不要假設文字評語可靠。

你也可以改為新增一個「事實查核器」，用來將主張與提供的筆記作比較。除非它能存取獨立可信的來源，否則請將它描述為 <strong>一致性檢查器</strong> 。

### 練習 4 - 設計工作流程

選擇一個領域，並在編寫程式碼前描述每個角色的輸入和輸出：

| 領域 | 範例流程 |
|--------|------------------|
| 程式碼審查 | 分析者 → 審閱者 → 摘要撰寫者 |
| 客戶支援 | 分類器 → 回應者 → 品質檢查者 |
| 教育 | 測驗題製作器 → 作答者 → 評分者 |
| 數據分析 | 解讀者 → 分析師 → 報告撰寫者 |

1. 定義三個角色及其指示。
2. 決定哪些資訊會傳遞至各個步驟，以及缺少回應時該如何處理。
3. 使用你所選語言的範例，實作循序版本。
4. 可選擇加入修訂迴圈，設定最大嘗試次數，並在達到上限時明確說明結果。

**預期結果:** 你能說明呼叫順序、各角色收到的上下文，以及工作流程何時停止。加入回饋迴圈屬於擴充功能，並非範例本身已有的功能。

---

## 編排模式

### 循序管線

![循序管線](../../../translated_images/zh-MO/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

在循序管線中，每個階段都會在前一個階段完成後執行。這種方式容易除錯，因為你可以檢查每次交接。

### 回饋迴圈

![回饋迴圈](../../../translated_images/zh-MO/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

審閱者可以要求再次嘗試。請實作明確的決策、嘗試次數上限和錯誤處理；單憑模型的評語並不是可靠的控制機制。

### 共用上下文

![共用上下文](../../../translated_images/zh-MO/part6-shared-context.63704188ab4995e4.webp)

共用用戶端或模型可省去重複設定，但本身不會共用對話記錄。範例會在提示中明確傳遞筆記和草稿。對於較大型的管線， [Agent Framework 的循序編排](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) 提供工作流程建構器；其對話交接方式與這些手寫提示不同，因此請參閱指南，不要假設兩者的行為完全相同。

---

## 重點摘要

| 概念 | 學習內容 |
|---------|-----------------|
| 專業分工 | 指示會賦予每個代理不同的角色。 |
| 交接 | 應用程式碼會將選定的輸出傳遞至後續步驟。 |
| 編排 | 範例會依次呼叫代理；它們並沒有使用框架的工作流程建構器。 |
| 核實 | 生成的研究內容和編輯評語需要獨立核查。 |
| 回饋 | 必須明確實作重試和停止條件。 |

## 資源

- [Agent Framework 的 Foundry Local 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Framework 的 OpenAI 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [循序編排](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## 下一步

繼續前往 [第 7 部分：Zava Creative Writer](part7-zava-creative-writer.md) 以探索較大型的多代理應用程式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->