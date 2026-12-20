![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 5 部分：使用 Agent Framework 建立 AI 代理程式

> **目標:** 使用指示和明確定義的角色，透過本機 Foundry Local 模型建立代理程式。

## 甚麼是 AI 代理程式？

在第 3 部分，你向模型傳送了提示。代理程式會在模型周圍加入指示和執行工作的方式：例如，你可以要求它扮演樂於助人的程式碼審查員。有些代理程式亦可以使用工具或保留對話記錄，但這些功能需要設定；「代理程式」一詞本身並不保證具備這些功能。

在這個實驗中，你會執行代理程式、變更其角色，並探索如何在不同回合之間傳遞上下文。答案仍然由模型產生，因此請核實重要結果。

![ChatAgent 模式](../../../translated_images/zh-HK/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) 為不同模型提供者提供代理程式抽象層。Python 使用其 Foundry Local 整合。C# 會包裝一個指向本機服務的通用 OpenAI 相容聊天用戶端；該框架的 [Foundry Local 整合指南](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) 目前未有列出原生 .NET 提供者。JavaScript 範例則自行實作一個小型 <strong>手寫包裝程式</strong> `ChatAgent` ，用於 OpenAI 用戶端；這並非 Agent Framework 整合。

| 概念 | 本工作坊中的說明 |
|---------|------------------|
| 用戶端 | 將代理程式連接至本機模型。 |
| 指示 | 描述角色和期望的行為。 |
| 執行 | 傳送工作並接收回應。 |
| 工作階段或記錄 | 明確重用時會保留之前的回合。 |

---

## 練習

### 練習 1 - 了解代理程式模式

代理程式結合模型用戶端、指示和呼叫。指示與使用者訊息不同：指示描述代理程式持續擔任的角色，而使用者訊息則提供本次執行的工作。

以程式碼審查員為例。其指示可能要求提供具建設性的意見；使用者訊息則會提供要審查的程式碼。如果指示改為要求簡短摘要，答案可能會有甚麼不同？

### 練習 2 - 執行單一代理程式範例

選擇一種語言。首次執行時可能會下載模型和執行提供者，因此請預留時間和磁碟空間。範例使用不同的別名：Python 使用 `phi-4-mini`；JavaScript 和 C# 使用 `phi-3.5-mini`。如果某個別名無法使用，請從 `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

使用 Python 3.11–3.14。在存放庫根目錄設定工作坊環境：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

在 macOS 或 Linux 上：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

閱讀 [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)。它會匯入 `Agent` 自 `agent_framework` 及 `FoundryLocalClient` 自 `agent_framework.foundry`，建立 `FoundryLocalClient(model=alias)`，並將其傳遞給 `Agent(client=client, ...)`。它會列印 `result.text`，然後使用 `agent.run(..., stream=True)` 以串流方式取得回應。用戶端會準備模型和本機 HTTP 服務；範例會在關閉時關閉其用戶端和管理員。請參閱 [官方 Foundry Local 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

使用 Node.js 22 或更新版本。閱讀 [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` 會傳回管理員，並由它啟動網絡服務。範例會載入模型，並使用已探索到的 URL 加上 `/v1`來建立 OpenAI 用戶端。範例本身的 `ChatAgent` 會傳送指示、已儲存的記錄和使用者訊息；並會將每個回合儲存在記憶體陣列中。

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

閱讀 [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)。範例會準備執行提供者和模型、啟動本機服務，並建立一個 OpenAI `ChatClient` ，指向已探索到的 URL。 `AsAIAgent()` 會將該用戶端包裝成 Agent Framework `AIAgent`. `RunAsync()` 會傳回回應； `RunStreamingAsync()` 會提供更新。專案以 .NET 10 為目標，並參照 `Microsoft.Agents.AI.OpenAI` 1.28.0。若使用較新版本，請查看 [Agent Framework 版本資訊](https://github.com/microsoft/agent-framework/releases) 和 [官方 OpenAI 整合](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**預期結果:** Python 和 C# 會列印完整笑話和串流回應。JavaScript 範例會列印一個完整回應。措辭會因模型和每次執行而異。

> **疑難排解:** 如果找不到模型或無法載入，請檢查第 1–2 部分中的可用別名和硬件。請查看所選專案資訊清單中的相依項目版本，不要混用較舊 SDK 的範例。

### 練習 3 - 變更角色

指示有助塑造代理程式的回應。請將所選範例中的 `instructions` 文字替換為以下其中一種角色：

| 角色 | 指示範例 |
|---------|----------------------|
| 程式碼審查員 | 「就可讀性和正確性提供具建設性的意見。」 |
| 旅遊指南 | 「為旅客建議活動，並簡短解釋每項選擇。」 |
| 蘇格拉底式導師 | 「透過提問引導學習者，而不是立即給出答案。」 |
| 技術撰稿人 | 「清晰地解釋技術概念，並提供簡短範例。」 |

1. 變更使用者提示，使其配合角色。
2. 再次執行範例，並將答案與原本的答案比較。
3. 進一步明確指示，然後再試一次。

**預期結果:** 回應應反映新角色，但指示並不能保證輸出正確或符合要求。

### 練習 4 - 在不同回合之間傳遞上下文

代理程式的指示並不代表不同呼叫會自動共用對話。一個 <strong>工作階段</strong> 會保留對話的上下文；請在兩次呼叫中重用它。工作坊中的 Python 和 C# 單一代理程式範例並未傳入共用工作階段，因此不應將它們的兩次呼叫描述為記憶示範。進行此練習時，請先將代理程式指示改為「你是一個樂於助人的助理」，再替換呼叫。

在 Python 範例中，建立 `agent`之後，請將 `try` 內的非串流和串流示範程式碼區塊替換為：

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

在 C# 範例中，建立 `joker`之後，請將從 `var prompt` 到串流輸出的程式碼替換為：

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

這些內容是加入現有範例方法中的程式碼，並非獨立檔案。在 JavaScript 中，單一代理程式範例已會保留 `this.history`。請在清理之前，替換現有的 `agent.run()` 呼叫和列印陳述式，改為：

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

兩次呼叫都會使用同一個代理程式執行個體。其記錄只儲存在記憶體中，程序結束後便會消失。

**預期結果:** 第二個回應可以使用第一回合中的名稱。如果沒有，請檢查訊息或工作階段並重試；生成的答案並非確定不變。請參閱 [Agent Framework 對話和記憶](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### 練習 5 - 要求結構化輸出

要求代理程式傳回一個 JSON 物件，當中包含 `sentiment` 和 `summary` 欄位，用來表示一個簡短句子。以下 Python 練習以現有的單一代理程式範例為基礎：在匯入項目附近加入 `import json` ，將代理程式指示改為 `Return only JSON with string fields sentiment and summary.`，並將 `try` 內的示範呼叫替換為：

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

在 JavaScript 或 C#中，對指示作出相同變更，並使用範例傳回的文字搭配 `JSON.parse` 或 `System.Text.Json.JsonDocument.Parse`。處理剖析錯誤，並在使用前檢查兩個欄位是否存在且內容為字串。多次執行範例；如果驗證失敗，請比較原始回應。

**預期結果:** 你可能會得到實用的 JSON 物件，但單靠指示並不能強制使用某個結構描述，也不能保證回應有效。切勿將模型自行報告的信心視為經校準的概率。如需了解支援的結構化輸出選項，請參閱 [Agent Framework 結構化輸出指南](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## 重點摘要

| 概念 | 所學內容 |
|---------|-----------------|
| 角色 | 指示會引導行為，但不能保證行為符合預期。 |
| 框架和自訂程式碼 | Python 和 C# 使用 Agent Framework；JavaScript 則自行實作包裝程式。 |
| 對話 | 重用工作階段或明確保留記錄，以傳遞上下文。 |
| 結構化輸出 | 即使要求輸出 JSON，仍要剖析並驗證模型輸出。 |
| 本機執行 | Foundry Local 會在裝置上執行模型；首次下載需要網絡連線。 |

## 下一步

繼續前往 [第 6 部分：多代理程式工作流程](part6-multi-agent-workflows.md) ，將專門代理程式連接成管道。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->