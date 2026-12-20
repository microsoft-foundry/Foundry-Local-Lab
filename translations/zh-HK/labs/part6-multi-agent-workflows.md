![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 6 部分：多代理工作流程

> **目標:** 將專門代理連接成一個本機循序工作流程，並了解資訊如何在代理之間傳遞。

## 為何使用多代理？

在第 5 部分，你為一個代理設定了角色。多代理工作流程會將較大的工作拆分成較小的角色：例如，一個代理提出筆記，另一個撰寫初稿，第三個則負責審閱。

這種分工令每個步驟更容易檢查，但不會令結果自動變得準確。每個代理都可能重複或引入錯誤，因此請根據可靠來源核實重要說法。

![多代理工作流程](../../../translated_images/zh-HK/part6-multi-agent-flow.8814fb729ce55c93.webp)

| 模式 | 說明 |
|---------|-------------|
| 循序 | 某個步驟的輸出會成為下一步的輸入。 |
| 回饋循環 | 評估者的回饋會觸發修訂，並受停止規則限制。 |
| 共用模型 | 代理使用相同的本機模型或端點，但採用不同指示。這不會自動共用彼此的對話記錄。 |
| 結構化交接 | 經驗證的結構（例如 JSON 物件）可以令輸出更容易處理。 |

---

## 練習

### 練習 1 - 執行多代理管道

範例採用 Researcher → Writer → Editor 的順序。選擇一種語言，並在儲存庫根目錄執行完整範例。首次下載模型和執行提供者可能需要一些時間。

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

閱讀 [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs)。它會使用範例中手寫的三個 `ChatAgent`實例，而非 Microsoft Agent Framework。這些實例共用一個指向本機服務的 OpenAI 用戶端；這個多代理包裝程式不會保留對話記錄。

請使用 Node.js 22 或更新版本，詳情請參閱工作坊的 `package.json`.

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

**預期結果:** 程式會輸出研究筆記、初稿和編輯裁決。Python 範例使用 `phi-4-mini`；JavaScript 和 C# 範例則使用 `phi-3.5-mini`。輸出結果和模型是否可用各有不同。如有需要，請選擇另一個可用的聊天別名。

### 練習 2 - 追蹤交接

在你的範例中找出以下三個呼叫，並追蹤資料流向：

1. 「 **Researcher** 」會接收主題並產生筆記。
2. 「 **Writer** 」會接收那些筆記並撰寫文章初稿。
3. 「 **Editor** 」會同時接收筆記和初稿，並產生裁決。

在 Python 和 JavaScript 中，交接會使用上一個結果的 `.text`；C# 則會將傳回的回應物件插入下一個提示中。程式碼會明確按次序呼叫每個代理。雖然 Python 和 C# 使用 Agent Framework **代理程式，**, 但這三個範例都沒有建立 Agent Framework 工作流程：這個次序是由手寫的應用程式程式碼控制。

**預期結果:** 你能準確指出每個代理收到的文字。在這些範例中，Researcher 沒有網絡搜尋工具：它的「研究」是根據模型已有的知識生成，並非經過核實的證據。Editor 可以將初稿與筆記比較，但無法獨立確定筆記是否屬實。

> **提示:** 「 `ACCEPT` 」或「 `REVISE` 」在此處都只是生成的文字。範例會將它們輸出，但不會解析、重試或強制執行發佈規則。

### 練習 3 - 加入第四個代理

在你選用的範例副本中，於呼叫 Editor 之後加入一個標題撰寫代理。指示它提出三個不同的標題，並將初稿傳給它。使用現有代理相同的建構模式：Python `Agent(client=client, ...)`、JavaScript `new ChatAgent({ client, modelId: model.id, ... })`或 C# `chatClient.AsAIAgent(...)`.

請在輸出 Editor 的裁決後、清理之前插入相應的範例。這些程式碼片段會使用範例已建立的變數，並非可獨立執行的程式。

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

將程式碼片段放在現有的 `try` 區塊內，這樣用戶端就仍然保持開啟。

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

**預期結果:** 新步驟會根據初稿輸出標題建議。在現有流程中，無論 Editor 的裁決為何，這一步都會執行。如果你希望只在接受初稿後才執行，請明確實作並驗證該決定，不要假設文字裁決可靠。

你也可以改為加入一個「事實查核員」，用來比對說法與提供的筆記。除非它能存取獨立而可信的來源，否則應將它描述為 <strong>一致性檢查器</strong> 。

### 練習 4 - 設計工作流程

選擇一個領域，並在編寫程式碼前描述每個角色的輸入和輸出：

| 領域 | 流程範例 |
|--------|------------------|
| 程式碼審查 | 分析員 → 審閱者 → 摘要員 |
| 客戶支援 | 分類器 → 回覆者 → 品質檢查員 |
| 教育 | 測驗製作員 → 作答者 → 評分員 |
| 數據分析 | 解說員 → 分析員 → 報告撰寫員 |

1. 定義三個角色及其指示。
2. 決定哪些資訊會傳遞至每個步驟，以及回應缺失時的處理方式。
3. 使用你所選語言的範例，實作循序版本。
4. 可選擇加入修訂循環，並設定最高嘗試次數，以及達到上限時的明確結果。

**預期結果:** 你能說明呼叫次序、每個角色收到的上下文，以及工作流程何時停止。加入回饋循環是額外擴展功能，並非範例已有的功能。

---

## 協調模式

### 循序管道

![循序管道](../../../translated_images/zh-HK/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

循序管道會在前一個階段完成後才執行下一個階段。由於你可以檢查每次交接，因此很容易偵錯。

### 回饋循環

![回饋循環](../../../translated_images/zh-HK/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

審閱者可以要求再次嘗試。請實作明確的決定、嘗試次數上限和錯誤處理；單靠模型的裁決並非可靠的控制機制。

### 共用上下文

![共用上下文](../../../translated_images/zh-HK/part6-shared-context.63704188ab4995e4.webp)

共用用戶端或模型可省卻設定步驟，但本身不會共用對話記錄。範例會在提示中明確傳遞筆記和初稿。對於較大型的管道， [Agent Framework 循序協調](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) 提供工作流程建構器；其對話交接方式與這些手寫提示不同，因此請參閱指南，不要假設兩者行為相同。

---

## 重點摘要

| 概念 | 學到的內容 |
|---------|-----------------|
| 專門分工 | 指示會為每個代理設定不同角色。 |
| 交接 | 應用程式程式碼會將選定的輸出傳遞給後續步驟。 |
| 協調 | 範例會循序呼叫代理，但不會使用框架工作流程建構器。 |
| 核實 | 生成的研究內容和編輯裁決需要獨立查核。 |
| 回饋 | 必須明確實作重試和停止條件。 |

## 資源

- [Agent Framework 的 Foundry Local 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Agent Framework 的 OpenAI 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [循序協調](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## 下一步

繼續閱讀 [第 7 部分：Zava 創意寫作員](part7-zava-creative-writer.md) 探索規模更大的多代理應用程式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->