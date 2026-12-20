![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 11 部分：使用本機模型呼叫工具

> **目標:** 讓您的本機模型呼叫外部函式 (工具) 藉此擷取即時資料、執行計算或與 API 互動 — 所有作業都在您的裝置上私密執行。

## 什麼是工具呼叫？

工具呼叫 (也稱為 <strong>函式呼叫</strong>) 讓語言模型要求執行您定義的函式。模型不會猜測答案，而是會辨識何時需要使用工具，並傳回結構化要求供您的程式執行。您的應用程式會執行函式、將結果傳回模型，然後模型會將該資訊納入最終回覆。

![工具呼叫流程](../../../images/tool-calling-flow.svg)

此模式是建置下列代理程式的關鍵：

- <strong>查詢即時資料</strong> (天氣、股價、資料庫查詢)
- <strong>執行精確計算</strong> (數學、單位換算)
- <strong>採取行動</strong> (傳送電子郵件、建立票單、更新記錄)
- <strong>存取私人系統</strong> (內部 API、檔案系統)

---

## 工具呼叫的運作方式

工具呼叫流程分為四個階段：

| 階段 | 發生的情況 |
|-------|-------------|
| **1. 定義工具** | 您使用 JSON Schema 描述可用函式 — 名稱、說明和參數 |
| **2. 模型做出決定** | 模型會收到您的訊息以及工具定義。如果使用工具會有所幫助，模型便會傳回 `tool_calls` 回應，而不是文字答案 |
| **3. 在本機執行** | 您的程式會剖析工具呼叫、執行函式並取得結果 |
| **4. 最終答案** | 您將工具結果傳回模型，由模型產生最終回覆 |

> **重點:** 模型絕不會執行程式碼，只會 <em>要求</em> 呼叫工具。您的應用程式會決定是否接受該要求 — 讓您完全掌控一切。

---

## 哪些模型支援工具呼叫？

並非所有模型都支援工具呼叫。目錄中包含宣稱具備此功能的模型，例如 `qwen2.5-0.5b`, `qwen3-0.6b` 和 `phi-4-mini` 。可用性、功能和下載大小可能會因變體而異，也可能隨著目錄更新而改變。

請確認您打算使用的模型：

```bash
foundry model info qwen2.5-0.5b -o json
```

尋找 `supportsToolCalling` 並在執行範例前檢查所選變體。本實驗使用 `qwen2.5-0.5b`；即使模型受支援，也可能產生非預期的工具呼叫，或選擇不呼叫工具。

---

## 學習目標

完成本實驗後，您將能夠：

- 說明工具呼叫模式及其對 AI 代理程式的重要性
- 使用 OpenAI 函式呼叫格式定義工具結構描述
- 處理多回合工具呼叫對話流程
- 在本機執行工具呼叫，並將結果傳回模型
- 為工具呼叫情境選擇合適的模型

---

## 先決條件

| 需求 | 詳細資料 |
|-------------|---------|
| **Foundry Local CLI** | 已安裝，且位於您的 `PATH` ([第 1 部分](part1-getting-started.md)) |
| **Foundry Local SDK** | Python、JavaScript 或 C# 已安裝 SDK ([第 2 部分](part2-foundry-local-sdk.md)) |
| <strong>支援工具呼叫的模型</strong> | qwen2.5-0.5b (會自動下載) |

---

## 練習

### 練習 1 — 了解工具呼叫流程

開始撰寫程式碼之前，請先研究此序列圖：

![工具呼叫序列圖](../../../images/tool-calling-sequence.svg)

**重要觀察:**

1. 您會事先將工具定義為 JSON Schema 物件
2. 模型的回應會包含 `tool_calls` 而不是一般內容
3. 每個工具呼叫都有唯一的 `id` 您必須在傳回結果時參照此識別碼
4. 模型會看到所有先前的訊息 <em>以及</em> 工具結果，並據此產生最終答案
5. 單一回應中可以包含多個工具呼叫

> **討論:** 模型為什麼會傳回工具呼叫，而不直接執行函式？這樣做能帶來哪些安全優勢？

---

### 練習 2 — 定義工具結構描述

工具是使用標準的 OpenAI 函式呼叫格式定義。每個工具都需要：

- **`type`**: 一律 `"function"`
- **`function.name`**: 具描述性的函式名稱 (例如 `get_weather`)
- **`function.description`**: 清楚的說明 — 模型會據此判斷何時呼叫工具
- **`function.parameters`**: 描述預期引數的 JSON Schema 物件

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **撰寫工具說明的最佳做法:**
> - 描述具體：「取得指定城市的目前天氣」比「取得天氣」更好
> - 清楚描述參數：模型會讀取這些描述，以填入正確的值
> - 標示必要與選用參數 — 這有助於模型判斷要詢問哪些內容

---

### 練習 3 — 執行工具呼叫範例

每個語言範例都會定義兩個工具 (`get_weather` 和 `get_population`)，傳送可能觸發工具使用的問題，在本機執行所要求的工具，並將結果傳回以產生最終答案。

範例工具會傳回 <strong>模擬資料</strong>: 天氣是硬式編碼的，人口數值則來自小型查詢表。這些工具不會連線至天氣服務，也不會擷取即時資訊。模型也可能選擇不使用工具、傳回空白回應，或給出不正確的最終答案，因此請將其答案與顯示的工具結果比對。以一般文字列印的函式要求不是結構化工具呼叫，範例也不會執行它。

<details>
<summary><strong>🐍 Python</strong></summary>

**先決條件:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**執行:**
```bash
python foundry-local-tool-calling.py
```

> **疑難排解:** 在 Windows 上，如果重新導向輸出時出現 `UnicodeEncodeError`，請在啟動範例前於 PowerShell 中執行 `$env:PYTHONIOENCODING = "utf-8"` 。

**預期輸出:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>程式碼說明</strong> (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**先決條件:**
```bash
cd javascript
npm install
```

**執行:**
```bash
node foundry-local-tool-calling.mjs
```

**預期輸出:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>程式碼說明</strong> (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK 會載入模型並啟動本機服務。範例會將 `model.id` 作為 `modelId` 傳遞給輔助函式，由該函式使用 OpenAI SDK 傳送訊息和工具定義：

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

範例的其餘部分會檢查 `assistantMessage.tool_calls`、執行每個要求的本機函式，並將結果傳回模型。輸出會因模型和執行次數而異；請根據工具結果核對最終答案。

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**先決條件:**
```bash
cd csharp
dotnet restore
```

**執行:**
```bash
dotnet run toolcall
```

**預期輸出:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

<strong>程式碼說明</strong> (`csharp/ToolCalling.cs`):

C# 使用 `ChatTool.CreateFunctionTool` 輔助函式來定義工具：

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### 練習 4 — 工具呼叫對話流程

了解訊息結構至關重要。以下是完整流程，顯示各階段的 `messages` 陣列：

**階段 1 — 初始要求:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**階段 2 — 模型以 tool_calls (而非內容回應):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**階段 3 — 您加入助理訊息及工具結果:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**階段 4 — 模型根據工具結果產生最終答案.**

> **重要:** 工具訊息中的 `tool_call_id` 必須與工具呼叫中的 `id` 相符。模型會藉此將結果與要求關聯。

---

### 練習 5 — 多個工具呼叫

模型可以在單一回應中要求多個工具呼叫。請嘗試變更使用者訊息，以觸發多個呼叫：

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

模型可能會傳回兩個 `tool_calls` — 一個用於 `get_weather` ，另一個用於 `get_population`。範例會透過迴圈處理多個呼叫，但模型可能選擇較少的呼叫，或直接回答。

> **試試看:** 修改使用者訊息並再次執行範例。模型有呼叫兩個工具嗎？

---

### 練習 6 — 新增自己的工具

在其中一個範例中新增工具。例如，新增一個 `get_time` 工具：

1. 定義工具結構描述：
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. 新增執行邏輯：
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. 將工具新增至 `tools` 陣列，並使用下列問題進行測試：「東京現在幾點？」

> **挑戰:** 新增可執行計算的工具，例如 `convert_temperature` 可在攝氏與華氏之間換算的工具。使用下列問題測試：「將 100°F 換算成攝氏。」

---

### 練習 7 — 比較本機工具呼叫用戶端

Python 和 JavaScript 範例使用 OpenAI SDK，搭配 Foundry Local 的本機 REST 端點。Foundry Local SDK 也提供原生工作階段 API，無需 HTTP 用戶端。

將範例中的要求與工具結果迴圈，與 JavaScript 範例進行比較： [使用 Foundry Local 呼叫工具](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)。無論採用哪種方式，您的應用程式都會處理所要求的函式，並將結果傳回模型。

---

### 練習 8 — 了解 tool_choice

參數 `tool_choice` 參數會指定模型應如何使用工具：

| 值 | 行為 |
|-------|-----------|
| `"auto"` | 由模型決定是否呼叫工具 (預設) |
| `"none"` | 即使提供工具，模型也不會呼叫任何工具 |
| `"required"` | 要求至少呼叫一個工具 (盡力而為) |
| `{"type": "function", "function": {"name": "get_weather"}}` | 要求呼叫指定工具 (盡力而為) |

請在 Python 範例中逐一嘗試各個選項：

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **注意:** 支援情況因模型而異。 `"required"` 和指定函式選項都只能盡力而為，因此在處理回應前，請務必檢查其中是否包含工具呼叫。

---

## 常見問題

| 問題 | 解決方法 |
|---------|----------|
| 模型從未呼叫工具 | 請確認模型具備工具呼叫功能，並嘗試撰寫需要使用其中一個已定義工具的提示。 |
| `tool_call_id` 不相符 | 請一律使用 `id` 工具呼叫回應中的識別碼，不要使用硬式編碼值 |
| 模型在 `arguments` | 中傳回格式錯誤的 JSON `JSON.parse()` 較小的模型偶爾會產生無效的 JSON。請使用 try/catch |
| 模型呼叫了不存在的工具 | 請在您的 `execute_tool` 函式中新增預設處理常式 |
| 無限工具呼叫迴圈 | 設定最大回合數 (例如 5) 以避免迴圈失控 |

---

## 重點整理

1. <strong>工具呼叫</strong> 讓模型要求執行函式，而不是猜測答案
2. 模型 <strong>絕不會執行程式碼</strong>; 由您的應用程式決定要執行什麼
3. 工具是以 **JSON Schema** 物件定義，並遵循 OpenAI 函式呼叫格式
4. 對話採用 <strong>多回合模式</strong>: 使用者，接著是助理 (tool_calls)，然後是工具 (結果)，最後是助理的 (最終答案)
5. 請務必確認您選擇的 <strong>模型和變體支援工具呼叫</strong>.
6. 使用與 OpenAI 相容的本機端點或 SDK 原生工作階段 API，傳送工具呼叫要求

---

繼續閱讀 [第 12 部分：為 Zava Creative Writer 建立網頁 UI](part12-zava-ui.md) ，為多代理程式管線新增支援即時串流的瀏覽器前端。

---

[← 第 10 部分：自訂模型](part10-custom-models.md) | [第 12 部分：Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->