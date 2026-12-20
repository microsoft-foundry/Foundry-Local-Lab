![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 7 部分：Zava 創意寫作工具－整合應用程式

> **目標:** 探索一個多代理程式應用程式，其中四個專業代理程式協作，使用本機模型為 Zava Retail DIY 撰寫文章。

這是 <strong>工作坊的整合實驗</strong> 。它整合了你學到的所有內容－SDK 整合 (第 3 部分)、從本機資料擷取內容 (第 4 部分)、代理程式角色設定 (第 5 部分)以及多代理程式協調 (第 6 部分) －成為一個完整的應用程式，提供 **Python**, **JavaScript**, 和 **C#**.

---

## 你將探索的內容

| 概念 | 在 Zava Writer 中的位置 |
|---------|----------------------------|
| 模型準備 | 共用組態會選取、下載並載入本機模型 |
| RAG 式擷取 | 產品代理程式會搜尋本機型錄 |
| 代理程式專業化 | 4 個具有不同系統提示的代理程式 |
| 串流輸出 | Writer 即時輸出詞元 |
| 結構化交接 | Researcher → JSON、Editor → JSON 判定 |
| 回饋迴圈 | Editor 最多可要求兩次修訂 |

---

## 架構

Zava Creative Writer 使用 <strong>由評估器驅動回饋的循序管線</strong>. 三種語言的實作都遵循相同架構：

![Zava Creative Writer 架構](../../../translated_images/zh-TW/part7-zava-architecture.6abd0d700b667bf6.webp)

### 四個代理程式

| 代理程式 | 輸入 | 輸出 | 用途 |
|-------|-------|--------|---------|
| **Researcher** | 主題 + 選擇性回饋 | `{"web": [{url, name, description}, ...]}` | 透過 LLM 蒐集背景研究資料 |
| **Product Search** | 產品情境字串 | 符合條件的產品清單 | LLM 產生的查詢 + 對本機型錄進行關鍵字搜尋 |
| **Writer** | 研究資料 + 產品 + 指派內容 + 回饋 | 串流文章文字 (分割於 `---`) | 即時撰寫出雜誌品質的文章 |
| **Editor** | 文章 + Writer 的自我回饋 | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | 檢查品質，必要時觸發重試 |

### 管線流程

1. **Researcher** 接收主題並產生結構化研究筆記 (JSON)
2. **Product Search** 使用 LLM 產生的搜尋詞查詢本機產品型錄
3. **Writer** 結合研究資料 + 產品 + 指派內容，串流輸出文章，並在 `---` 分隔符
4. **後附上自我回饋。** Editor
   - `"accept"` 檢查文章並傳回 JSON 判定：
   - `"revise"` → 管線完成 (→ 將回饋傳回 Researcher 和 Writer)

> **最多重試 2 次:** 重要

研究人員會使用模型產生筆記；它不會搜尋網路或驗證來源。使用文章前，請檢查所有事實和引文。Editor 的判定同樣由模型產生，並不保證品質。

---

## 如果 Editor 傳回無效 JSON 或無法辨識的判定，管線會回報錯誤，而不會將文章視為已接受。

- 必要條件 [完成](part6-multi-agent-workflows.md)
- 第 6 部分：多代理程式工作流程 `phi-3.5-mini` 支援的裝置，以及足夠的磁碟空間來存放
- 模型；若有需要，範例會下載模型#

---

## Python 服務需要 Python 3.11–3.14；JavaScript 需要 Node.js 22 或更新版本；C# 則需要 .NET 10 SDK

### 練習

練習 1－執行 Zava Creative Writer

<details>
<summary><strong>選擇你的語言並執行應用程式：</strong></summary>

🐍 Python－FastAPI Web 服務 **Python 版本會以本機** Web 服務

**的形式執行，並提供 REST API。這是工作坊範例，並非經過正式環境安全強化的後端。 (設定/macOS):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Linux (設定):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Windows PowerShell:**
```bash
uvicorn main:app --reload
```

**執行 (從另一個終端機進行測試):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**bash (從另一個終端機進行測試):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

PowerShell `text/event-stream` 端點宣告使用

</details>

<details>
<summary><strong>但實際輸出的是以換行分隔的 JSON，而非 Server-Sent Events。PowerShell 可能會緩衝回應。Editor 的修訂和最終評估記錄都會各自出現在獨立的 JSON 行中。</strong></summary>

📦 JavaScript－Node.js CLI **JavaScript 版本會以**, CLI 應用程式

**的形式執行，並直接在主控台列印代理程式進度和文章。:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**設定:**
```bash
node main.mjs
```

執行
1. 你會看到：
2. Foundry Local 模型下載和載入狀態
3. 每個代理程式依序執行並顯示狀態訊息
4. 文章即時串流至主控台/Editor 的接受

</details>

<details>
<summary><strong>或修訂判定# 💜 C#</strong></summary>

－.NET 主控台應用程式# C# **.版本會以** .NET 主控台應用程式

**的形式執行，並具有相同的管線和串流輸出。:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**設定:**
```bash
dotnet run
```

執行

</details>

---

### 輸出模式與 JavaScript 版本相同－代理程式狀態訊息、串流文章和 Editor 判定。

練習 2－了解程式碼結構

**每種語言的實作都包含相同的邏輯元件。比較其結構：** (`src/api/`):
| Python | 檔案 |
|------|---------|
| `foundry_config.py` | 用途 |
| `orchestrator.py` | 共用的 Foundry Local 管理器、模型和用戶端 |
| `main.py` | 具有回饋迴圈的管線協調 (`POST /api/article`) |
| `agents/researcher/researcher.py` | FastAPI 端點 |
| `agents/product/product.py` | 以 LLM 進行研究並輸出 JSON |
| `agents/writer/writer.py` | LLM 產生的查詢 + 關鍵字搜尋 |
| `agents/editor/editor.py` | 串流文章生成/以 JSON 表示的接受 |

<strong>或修訂判定</strong> (`src/javascript/`):
| JavaScript | 檔案 |
|------|---------|
| `foundryConfig.mjs` | 用途 |
| `main.mjs` | 共用的 Foundry Local 組態和下載狀態 |
| `researcher.mjs` | 協調器 + CLI 進入點 |
| `product.mjs` | 以 LLM 為基礎的研究代理程式 |
| `writer.mjs` | LLM 查詢生成 + 關鍵字搜尋 (串流文章生成) |
| `editor.mjs` | 非同步產生器/JSON 接受 |
| `products.mjs` | 或修訂判定 |

**產品型錄資料#** (`src/csharp/`):
| C# | 檔案 |
|------|---------|
| `Program.cs` | 用途 |
| `ZavaCreativeWriter.csproj` | 完整管線：模型載入、代理程式、協調器、回饋迴圈 |

> **包含 Foundry Local 和 OpenAI 套件的 .NET 10 專案:** 設計說明/Python 將每個代理程式分別放在自己的檔案 (目錄中)適合較大型團隊 (。JavaScript 每個代理程式使用一個模組)適合中型專案# 。C# (將所有內容和區域函式放在單一檔案中)適合自足式範例

---

### 。在正式環境中，請選擇符合團隊慣例的模式。

練習 3－追蹤共用組態

<details>
<summary><strong>管線中的每個代理程式都共用單一 Foundry Local 模型用戶端。了解各語言如何設定： foundry_config🐍 Python－</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

.py `client` 此程式碼片段會示範別名如何轉換為已載入的模型和本機 HTTP 用戶端。所有代理程式都會匯入 `model_id`和

</details>

<details>
<summary><strong>；完整檔案也會處理設定失敗的情況，並在關閉時關閉用戶端、服務、模型和管理器。</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

📦 JavaScript－foundryConfig.mjs `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>此程式碼片段會啟動服務，並在建立用戶端前準備模型。所有代理程式都會匯入# 💜 C#</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

－Program.cs 開頭 `chatClient` 代理程式函式會在同一個檔案中使用共用的

</details>

> **。完整範例也會探索執行提供者；這些是可啟用硬體加速的執行階段元件。:** 重要模式# 選取模型，必要時下載，並在傳送要求前載入模型。Python 範例會在載入模型後啟動 Web 服務；JavaScript 和 C#

---

### 範例則會先啟動服務。每個範例都會使用動態指派的服務 URL。

練習 4－了解回饋迴圈

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**回饋迴圈讓這條管線變得「聰明」－Editor 可以將工作退回要求修訂。追蹤其邏輯：:**
- 思考問題
- 為什麼重試上限設為 2？如果提高上限會怎樣？ `researchFeedback` 為什麼研究人員會收到 `editorFeedback`?
- ，但 Writer 卻會收到

---

### ？

如果 Editor 總是回覆「修訂」，會發生什麼事？

| 練習 5－修改代理程式 | 嘗試變更其中一個代理程式的行為，並觀察它對管線的影響： |
|-------------|----------------|
| <strong>修改項目</strong> | 變更內容 |
| **更嚴格的 Editor** | 修改 Editor 的系統提示，使其至少要求一次修訂 |
| <strong>更長的文章</strong> | 將 Writer 的提示從「800-1000 字」改為「1500-2000 字」 |
| <strong>不同的產品</strong> | 在產品型錄中新增或修改產品 `researchContext` 新的研究主題 |
| <strong>將預設的</strong> | 改成不同主題 |

> **僅輸出 JSON 的研究人員:** 讓研究人員回傳 10 個項目，而非 3-5 個

---

### 提示

由於三種語言都實作了相同的架構，你可以使用自己最熟悉的語言進行相同的修改。

| 練習 6－新增第五個代理程式 | 在管線中新增代理程式。以下是一些構想： | 代理程式 |
|-------|-------------------|---------|
| <strong>在管線中的位置</strong> | 用途 | 事實查核員 |
| **在 Writer 之後、Editor 之前** | 根據研究資料驗證主張 | SEO 最佳化工具 |
| **Editor 接受後** | 新增中繼描述、關鍵字和網址代稱 | 插畫家 |
| **Editor 接受後** | 為文章產生圖片提示 | 翻譯員 |

**Editor 接受後:**
1. 將文章翻譯成另一種語言
2. 步驟 (撰寫代理程式的系統提示)
3. 建立代理程式函式
4. 依照你使用的語言中現有的模式/將其插入協調器中的適當位置

---

## 更新輸出

記錄內容，以顯示新代理程式的貢獻

| Foundry Local 與代理程式如何協同運作 | 此應用程式使用一般的聊天呼叫和精簡提示來建立專業代理程式。協調流程是寫在應用程式中，而非由代理程式架構提供： | 層級 |
|-------|-----------|------|
| <strong>元件</strong> | 角色 | 執行階段 |
| **Foundry Local** | 在本機下載、管理並提供模型服務 | 用戶端 |
| **OpenAI SDK** | 將聊天完成要求傳送至本機端點 | 代理程式 |
| **系統提示 + 聊天呼叫** | 透過精簡指示實現專業化行為 | 協調器 |

管線協調器 [管理資料流程、執行順序和回饋迴圈](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## 關鍵要點是：相同的廣泛協調概念也能用於本機端點。模型功能、輸出品質和支援的 API 可能與雲端服務不同。若要了解以架構為基礎的另一種做法，請參閱

| Foundry Local 與 Microsoft Agent Framework | 重點整理 |
|---------|-----------------|
| 概念 | 你學到的內容 |
| 應用程式架構 | 如何使用共用組態和獨立代理程式建構多代理程式範例 |
| 模型準備 | 如何選取、快取、載入模型並連線至模型 |
| 代理程式專業化 | 4 個代理程式各自具有精簡指示和特定輸出格式 |
| 串流生成 | Writer 即時輸出詞元，讓 UI 能即時回應 |
| 回饋迴圈 | 由 Editor 驅動的重試可要求修訂，但仍需檢查輸出# |
| 跨語言模式 | 相同架構適用於 Python、JavaScript 和 C# |

---

## 本機 API

Foundry Local 提供與 OpenAI 相容的本機推論端點 [下一步](part8-evaluation-led-development.md) 繼續前往

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->