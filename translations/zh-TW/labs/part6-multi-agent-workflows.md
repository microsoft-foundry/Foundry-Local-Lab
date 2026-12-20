![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 6 部分：多代理程式工作流程

> **目標:** 將專精於不同領域的代理程式串接成一個本機循序工作流程，並了解資訊如何在代理程式之間傳遞。

## 為什麼要使用多代理程式？

在第 5 部分中，你為一個代理程式設定了角色。多代理程式工作流程會將較大的任務拆分成較小的角色：例如，一個代理程式提出筆記，另一個撰寫草稿，第三個負責審閱。

這種區分讓每個步驟更容易檢查，但不代表結果會自動正確。每個代理程式都可能重複或引入錯誤，因此請對照可靠來源，查證重要主張。

![多代理程式工作流程](../../../translated_images/zh-TW/part6-multi-agent-flow.8814fb729ce55c93.webp)

| 模式 | 說明 |
|---------|-------------|
| 循序 | 某個步驟的輸出會成為下一個步驟的輸入。 |
| 回饋迴圈 | 評估者的回饋會觸發修訂，並受停止規則限制。 |
| 共用模型 | 代理程式使用相同的本機模型或端點，但採用不同的指示。這不會自動共用彼此的對話記錄。 |
| 結構化交接 | 經過驗證的結構（例如 JSON 物件）可讓輸出更容易處理。 |

---

## 練習

### 練習 1 - 執行多代理程式管線

範例採用研究員 → 撰稿者 → 編輯的順序。選擇一種語言，並從儲存庫根目錄執行完整範例。首次下載模型和執行提供者可能需要一些時間。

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

閱讀 [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py)。它會建立三個 Agent Framework `Agent` 物件，並使用一個 `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

閱讀 [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)。它使用範例中手寫的三個 `ChatAgent`實例，而非 Microsoft Agent Framework。這些實例共用一個指向本機服務的 OpenAI 用戶端；這個多代理程式包裝層不會保留對話記錄。

請使用 Node.js 22 或更新版本，詳見工作坊的 `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

閱讀 [`MultiAgent.cs`](../../../csharp/MultiAgent.cs)。它會使用 `AsAIAgent()` 從一個本機 OpenAI 聊天用戶端建立三個 Agent Framework 代理程式。此專案以 .NET 10 為目標。

</details>

**預期結果:** 程式會輸出研究筆記、草稿和編輯判定。Python 範例使用 `phi-4-mini`；JavaScript 和 C# 範例使用 `phi-3.5-mini`。輸出和模型可用性可能有所不同。如有需要，請選擇其他可用的聊天別名。

### 練習 2 - 追蹤交接

在你的範例中找出以下三個呼叫，並追蹤資料流向：

1. 「 <strong>研究員</strong> 」會收到主題並產生筆記。
2. 「 <strong>撰稿者</strong> 」會收到這些筆記並撰寫文章草稿。
3. 「 <strong>編輯</strong> 」會收到筆記和草稿，並產生判定。

在 Python 和 JavaScript 中，交接會使用前一個結果的 `.text`；C# 會將回傳的回應物件插入下一個提示。程式碼會依序明確呼叫每個代理程式。雖然 Python 和 C# 使用 Agent Framework <strong>代理程式</strong>, 但這三個範例都沒有建立 Agent Framework 工作流程：其循序執行是以手寫的應用程式程式碼實作。

**預期結果:** 你能明確指出每個代理程式收到的文字。這些範例中的研究員沒有網頁搜尋工具：它的「研究」是根據模型既有知識生成，而非經過查證的證據。編輯可以將草稿與筆記進行比較，但無法獨立確認筆記內容是否屬實。

> **提示:** 此處的判定 `ACCEPT` 或 `REVISE` 都只是生成的文字。範例會輸出判定，但不會剖析內容、重試或強制執行發布規則。

### 練習 3 - 新增第四個代理程式

在你選擇的範例副本中，於編輯呼叫之後新增一個標題撰寫者。指示它提出三個不同的標題，並傳入草稿。請沿用現有代理程式的建構模式：Python `Agent(client=client, ...)`、JavaScript `new ChatAgent({ client, modelId: model.id, ... })`或 C# `chatClient.AsAIAgent(...)`.

在輸出編輯判定後、清理之前，插入對應的範例。這些程式片段會使用範例中已建立的變數；它們不是可獨立執行的程式。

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

請將程式片段放在現有的 `try` 區塊內，確保用戶端仍保持開啟。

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

**預期結果:** 新的步驟會根據草稿輸出標題建議。在現有順序中，無論編輯的判定為何，都會執行這個步驟。如果你希望只在接受稿件後執行，就應明確實作並驗證該決策，而不是假設文字判定可靠。

你也可以改為新增一個「事實查核器」，用來比對主張與提供的筆記。除非它能存取獨立且可信賴的來源，否則應將它描述為 <strong>一致性檢查器</strong> 。

### 練習 4 - 設計工作流程

選擇一個領域，並在撰寫程式碼前描述每個角色的輸入與輸出：

| 領域 | 範例順序 |
|--------|------------------|
| 程式碼審查 | 分析者 → 審查者 → 摘要者 |
| 客戶支援 | 分類器 → 回覆者 → 品質檢查者 |
| 教育 | 測驗出題者 → 作答者 → 評分者 |
| 資料分析 | 解譯者 → 分析者 → 報告撰寫者 |

1. 定義三個角色及其指示。
2. 決定哪些資訊會傳遞至每個步驟，以及回應缺漏時該如何處理。
3. 使用適用於你所選語言的範例，實作循序版本。
4. 可選擇新增修訂迴圈，設定最大嘗試次數，並明確定義達到上限時的處理結果。

**預期結果:** 你能說明呼叫順序、每個角色收到的上下文，以及工作流程何時停止。新增回饋迴圈是額外擴充功能，範例中並未包含。

---

## 協調模式

### 循序管線

![循序管線](../../../translated_images/zh-TW/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

在循序管線中，每個階段都會在前一個階段完成後執行。這種方式容易除錯，因為你可以檢查每次交接。

### 回饋迴圈

![回饋迴圈](../../../translated_images/zh-TW/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

審閱者可以要求再次嘗試。請實作明確的決策、嘗試次數上限和錯誤處理；單靠模型的判定並不是可靠的控制機制。

### 共用上下文

![共用上下文](../../../translated_images/zh-TW/part6-shared-context.63704188ab4995e4.webp)

共用用戶端或模型可省去重複設定，但本身不會共用對話記錄。範例會在提示中明確傳遞筆記和草稿。對於較大型的管線， [Agent Framework 循序協調](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) 提供工作流程建構工具；其對話交接方式與這些手寫提示不同，因此請參閱指南，而不要假設兩者的行為完全相同。

---

## 重點摘要

| 概念 | 學習內容 |
|---------|-----------------|
| 專業分工 | 指示會賦予每個代理程式不同的角色。 |
| 交接 | 應用程式程式碼會將選定的輸出傳遞給後續步驟。 |
| 協調 | 範例會依序呼叫代理程式；它們不會使用框架的工作流程建構工具。 |
| 驗證 | 生成的研究內容和編輯判定都需要獨立查證。 |
| 回饋 | 必須明確實作重試和停止條件。 |

## 資源

- [Agent Framework 的 Foundry Local 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Framework 的 OpenAI 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [循序協調](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## 下一步

繼續閱讀 [第 7 部分：Zava 創意寫手](part7-zava-creative-writer.md) ，探索規模更大的多代理程式應用程式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->