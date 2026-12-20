![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 11 部分：使用本機模型呼叫工具

> **目標:** 讓你的本機模型呼叫外部函式 (工具) 以便擷取即時資料、進行計算或與 API 互動，而且所有操作都在你的裝置上私密地執行。

## 甚麼是工具呼叫？

工具呼叫 (亦稱為 <strong>函式呼叫</strong>) 讓語言模型要求執行你定義的函式。模型不會胡亂猜答案，而是會識別何時需要使用工具，並傳回結構化要求，讓你的程式碼執行。你的應用程式會執行函式、傳回結果，然後模型會在最終回覆中整合這些資料。

![工具呼叫流程](../../../images/tool-calling-flow.svg)

這種模式對於建立能夠執行以下操作的代理程式至關重要：

- <strong>查詢即時資料</strong> (天氣、股價、資料庫查詢)
- <strong>進行精確計算</strong> (數學、單位換算)
- <strong>採取行動</strong> (傳送電郵、建立支援單、更新記錄)
- <strong>存取私人系統</strong> (內部 API、檔案系統)

---

## 工具呼叫的運作方式

工具呼叫流程分為四個階段：

| 階段 | 執行內容 |
|-------|-------------|
| **1. 定義工具** | 使用 JSON Schema 描述可用函式，包括名稱、描述和參數 |
| **2. 模型作出決定** | 模型會收到你的訊息及工具定義。如果使用工具會有幫助，它就會傳回 `tool_calls` 回應，而不是文字答案 |
| **3. 在本機執行** | 你的程式碼會剖析工具呼叫、執行函式並收集結果 |
| **4. 最終答案** | 你會將工具結果傳回模型，由模型產生最終回覆 |

> **重點:** 模型不會執行程式碼，只會 <em>要求</em> 呼叫工具。你的應用程式會決定是否接受該要求，讓你完全掌控一切。

---

## 哪些模型支援工具呼叫？

並非所有模型都支援工具呼叫。型錄中包括一些宣稱具備此功能的模型，例如 `qwen2.5-0.5b`, `qwen3-0.6b` 和 `phi-4-mini` 。可用性、功能和下載大小可能因變體而異，亦會隨型錄更新而改變。

檢查你打算使用的模型：

```bash
foundry model info qwen2.5-0.5b -o json
```

查看 `supportsToolCalling` 並在執行範例前檢查所選的變體。本實驗使用 `qwen2.5-0.5b`；即使是受支援的模型，仍可能產生非預期的工具呼叫，或選擇不呼叫工具。

---

## 學習目標

完成本實驗後，你將能夠：

- 解釋工具呼叫模式及其對 AI 代理程式的重要性
- 使用 OpenAI 函式呼叫格式定義工具結構描述
- 處理多輪工具呼叫對話流程
- 在本機執行工具呼叫，並將結果傳回模型
- 為工具呼叫情境選擇合適的模型

---

## 先決條件

| 要求 | 詳細資料 |
|-------------|---------|
| **Foundry Local CLI** | 已安裝，並已在你的 `PATH` ([第 1 部分](part1-getting-started.md)) |
| **Foundry Local SDK** | Python、JavaScript 或 C# 已安裝 SDK ([第 2 部分](part2-foundry-local-sdk.md)) |
| <strong>支援工具呼叫的模型</strong> | qwen2.5-0.5b (會自動下載) |

---

## 練習

### 練習 1 — 了解工具呼叫流程

編寫程式碼前，先研究以下循序圖：

![工具呼叫循序圖](../../../images/tool-calling-sequence.svg)

**重點觀察:**

1. 你會預先將工具定義為 JSON Schema 物件
2. 模型的回應會包含 `tool_calls` 而不是一般內容
3. 每個工具呼叫都有唯一的 `id` ，你必須在傳回結果時引用該值
4. 模型會看到所有先前的訊息 <em>以及</em> 工具結果，然後產生最終答案
5. 單一回應中可以包含多個工具呼叫

> **討論:** 為甚麼模型會傳回工具呼叫，而不是直接執行函式？這樣有甚麼安全優勢？

---

### 練習 2 — 定義工具結構描述

工具使用標準的 OpenAI 函式呼叫格式定義。每個工具都需要：

- **`type`**: 必須提供 `"function"`
- **`function.name`**: 具描述性的函式名稱 (例如 `get_weather`)
- **`function.description`**: 清晰的描述 — 模型會用它來判斷何時呼叫工具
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

> **撰寫工具描述的最佳做法:**
> - 內容要具體：「取得指定城市的目前天氣」比「取得天氣」好
> - 清晰描述參數：模型會閱讀這些描述，以填入正確的值
> - 標明必要與可選參數 — 這有助模型決定要詢問甚麼

---

### 練習 3 — 執行工具呼叫範例

每個語言範例都定義兩個工具 (`get_weather` 和 `get_population`)，傳送可能觸發工具使用的問題，在本機執行任何被要求的工具，並將結果傳回以產生最終答案。

範例工具會傳回 <strong>模擬資料</strong>: 天氣資料是硬編碼的，而人口數值來自一個小型查詢表。它們不會連接天氣服務或擷取即時資訊。模型亦可能拒絕使用工具、傳回空白回應，或給出不準確的最終答案，因此請將答案與顯示的工具結果作比較。以一般文字印出的函式要求並非結構化工具呼叫，範例也不會執行它。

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

> **疑難排解:** 在 Windows 上，如果重新導向輸出時出現 `UnicodeEncodeError`，請在啟動範例前於 PowerShell 執行 `$env:PYTHONIOENCODING = "utf-8"` 。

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

<strong>程式碼解說</strong> (`python/foundry-local-tool-calling.py`):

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

<strong>程式碼解說</strong> (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK 會載入模型並啟動本機服務。範例會將 `model.id` 作為 `modelId` 傳入輔助函式，該函式會使用 OpenAI SDK 傳送訊息和工具定義：

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

範例其餘部分會檢查 `assistantMessage.tool_calls`、執行每個被要求的本機函式，並將結果傳回模型。輸出會因模型和執行次數而異；請根據工具結果核實最終答案。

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

<strong>程式碼解說</strong> (`csharp/ToolCalling.cs`):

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

了解訊息結構至關重要。以下是完整流程，展示每個階段的 `messages` 陣列：

**階段 1 — 初始要求:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**階段 2 — 模型以 tool_calls (而非內容作出回應):**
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

**階段 3 — 加入 assistant 訊息及工具結果:**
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

**階段 4 — 模型使用工具結果產生最終答案.**

> **重要:** 工具訊息中的 `tool_call_id` 必須與工具呼叫中的 `id` 相符。模型會藉此將結果與要求配對。

---

### 練習 5 — 多個工具呼叫

模型可以在單一回應中要求多個工具呼叫。試着更改使用者訊息以觸發多個呼叫：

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

模型可能會傳回兩個 `tool_calls` — 一個用於 `get_weather` ，另一個用於 `get_population`。範例會透過逐一處理來處理多個呼叫，但模型亦可能選擇較少呼叫，或直接回答。

> **試試看:** 修改使用者訊息並再次執行範例。模型會呼叫兩個工具嗎？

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

3. 將工具新增至 `tools` 陣列，並用以下問題測試：「東京現在是甚麼時間？」

> **挑戰:** 新增一個可進行計算的工具，例如用來 `convert_temperature` 轉換攝氏和華氏溫度。用以下問題測試：「將 100°F 轉換為攝氏溫度。」

---

### 練習 7 — 比較本機工具呼叫用戶端

Python 和 JavaScript 範例會搭配 Foundry Local 的本機 REST 端點使用 OpenAI SDK。Foundry Local SDK 亦提供原生工作階段 API，無須 HTTP 用戶端。

將範例中的要求和工具結果迴圈，與 JavaScript 範例作比較： [使用 Foundry Local 呼叫工具](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)。在這兩種做法中，你的應用程式都會處理被要求執行的函式，並將結果傳回模型。

---

### 練習 8 — 了解 tool_choice

此 `tool_choice` 參數會指定模型應如何使用工具：

| 值 | 行為 |
|-------|-----------|
| `"auto"` | 由模型決定是否呼叫工具 (預設) |
| `"none"` | 即使有提供工具，模型也不會呼叫任何工具 |
| `"required"` | 要求至少呼叫一個工具 (盡力而為) |
| `{"type": "function", "function": {"name": "get_weather"}}` | 要求呼叫指定工具 (盡力而為) |

在 Python 範例中逐一試用各個選項：

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **注意:** 支援情況會因模型而異。 `"required"` 和指定函式選項都只是盡力而為，因此在處理回應前，務必檢查其中是否包含工具呼叫。

---

## 常見問題

| 問題 | 解決方法 |
|---------|----------|
| 模型從不呼叫工具 | 檢查模型是否具備工具呼叫功能，並嘗試使用需要其中一個已定義工具的提示。 |
| `tool_call_id` 不相符 | 請務必使用 `id` 工具呼叫回應中的值，而非硬編碼值 |
| 模型在 `arguments` | 中傳回格式錯誤的 JSON `JSON.parse()` 較小型的模型偶爾會產生無效 JSON。請使用 try/catch |
| 模型呼叫不存在的工具 | 在你的 `execute_tool` 函式中加入預設處理程序 |
| 工具呼叫無限循環 | 設定最多輪數 (例如 5 輪) 以防止無限循環 |

---

## 重點摘要

1. <strong>工具呼叫</strong> 讓模型要求執行函式，而不是胡亂猜答案
2. 模型 <strong>絕不會執行程式碼</strong>; 由你的應用程式決定執行甚麼
3. 工具會以 **JSON Schema** 物件定義，並遵循 OpenAI 函式呼叫格式
4. 對話採用 <strong>多輪模式</strong>: 使用者，然後 assistant (tool_calls)，接着是工具 (結果)，然後是 assistant 的 (最終答案)
5. 務必確認你選用的 <strong>模型和變體支援工具呼叫</strong>.
6. 使用 OpenAI 相容的本機端點或 SDK 的原生工作階段 API 傳送工具呼叫要求

---

繼續前往 [第 12 部分：為 Zava Creative Writer 建立網頁介面](part12-zava-ui.md) ，為多代理程式流程加入以瀏覽器為基礎的前端，並支援即時串流。

---

[← 第 10 部分：自訂模型](part10-custom-models.md) | [第 12 部分：Zava Writer 介面 →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->