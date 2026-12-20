![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 7 部分：Zava 創意寫作工具－綜合應用程式

> **目標:** 探索一個多代理程式應用程式，四個專門代理程式協作，使用本機模型為 Zava Retail DIY 撰寫文章。

這是工作坊的 <strong>綜合實驗</strong> 。它整合了你所學的一切：SDK 整合 (第 3 部分)、從本機資料擷取內容 (第 4 部分)、代理程式角色設定 (第 5 部分)和多代理程式協調 (第 6 部分) ，並將它們組成一個完整應用程式，提供 **Python**, **JavaScript**, 和 **C#**.

---

## 你將探索的內容

| 概念 | 在 Zava Writer 中的實現位置 |
|---------|----------------------------|
| 模型準備 | 共用設定會選取、下載並載入本機模型 |
| RAG 式擷取 | 產品代理程式會搜尋本機目錄 |
| 代理程式專門化 | 4 個具有不同系統提示的代理程式 |
| 串流輸出 | Writer 即時逐個輸出 token |
| 結構化交接 | Researcher → JSON、Editor → JSON 判斷 |
| 回饋循環 | Editor 最多可要求兩次修訂 |

---

## 架構

Zava Creative Writer 使用 <strong>由評估器驅動回饋的循序管線</strong>. 三種語言的實作都遵循相同架構：

![Zava Creative Writer 架構](../../../translated_images/zh-MO/part7-zava-architecture.6abd0d700b667bf6.webp)

### 四個代理程式

| 代理程式 | 輸入 | 輸出 | 用途 |
|-------|-------|--------|---------|
| **Researcher** | 主題 + 可選的回饋 | `{"web": [{url, name, description}, ...]}` | 透過 LLM 蒐集背景研究資料 |
| **Product Search** | 產品背景字串 | 符合條件的產品清單 | 由 LLM 產生查詢，並對本機目錄進行關鍵字搜尋 |
| **Writer** | 研究資料 + 產品 + 寫作要求 + 回饋 | 串流文章文字 (在此處分割 `---`) | 即時撰寫雜誌品質的文章 |
| **Editor** | 文章 + Writer 的自我回饋 | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | 檢查品質，並在需要時觸發重試 |

### 管線流程

1. **Researcher** 接收主題並產生結構化研究筆記 (JSON)
2. **Product Search** 使用 LLM 產生的搜尋字詞查詢本機產品目錄
3. **Writer** 結合研究資料 + 產品 + 寫作要求，串流輸出文章，並在 `---` 分隔符
4. <strong>之後附上自我回饋</strong> 檢查文章並傳回 JSON 判定：
   - `"accept"` → 管線完成
   - `"revise"` → 將回饋送回 Researcher 和 Writer (最多重試 2 次)

> **重要事項:** Researcher 使用模型產生筆記；它不會搜尋網絡或核實來源。使用文章前，請檢查所有事實和引文。Editor 的判定同樣由模型產生，並不保證文章品質。

如果 Editor 傳回無效 JSON 或無法識別的判定，管線會回報錯誤，而不會將文章視為已接受。

---

## 先決條件

- 完成 [第 6 部分：多代理程式工作流程](part6-multi-agent-workflows.md)
- 受支援的裝置，以及足夠的磁碟空間來儲存 `phi-3.5-mini` 模型；如有需要，範例會下載模型
- Python 服務需要 Python 3.11–3.14；JavaScript 需要 Node.js 22 或更新版本；C 則需要 .NET 10 SDK#

---

## 練習

### 練習 1－執行 Zava Creative Writer

選擇你的語言並執行應用程式：

<details>
<summary><strong>🐍 Python－FastAPI 網絡服務</strong></summary>

Python 版本會以本機 <strong>網絡服務</strong> 的形式執行，並提供 REST API。這是工作坊範例，並非經過生產環境強化的後端。

**設定 (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**設定 (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**執行:**
```bash
uvicorn main:app --reload
```

**在另一個終端機中測試 (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**在另一個終端機中測試 (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

端點宣告為 `text/event-stream` ，但輸出的是以換行分隔的 JSON，而非 Server-Sent Events。PowerShell 可能會緩衝回應。Editor 的修訂和最終評估記錄都會各自顯示在獨立的 JSON 行上。

</details>

<details>
<summary><strong>📦 JavaScript－Node.js CLI</strong></summary>

JavaScript 版本會以 **CLI 應用程式**, 的形式執行，並直接在主控台顯示代理程式進度和文章。

**設定:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**執行:**
```bash
node main.mjs
```

你會看到：
1. Foundry Local 模型下載和載入狀態
2. 每個代理程式依序執行並顯示狀態訊息
3. 文章即時串流至主控台
4. Editor 的接受/／修訂判定

</details>

<details>
<summary><strong>💜 C# －.NET 主控台應用程式</strong></summary>

C# 版本會以 **..NET 主控台應用程式** 的形式執行，並提供相同的管線和串流輸出。

**設定:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**執行:**
```bash
dotnet run
```

輸出模式與 JavaScript 版本相同：代理程式狀態訊息、串流文章和 Editor 判定。

</details>

---

### 練習 2－了解程式碼結構

每種語言的實作都有相同的邏輯元件。比較各種結構：

**Python** (`src/api/`):
| 檔案 | 用途 |
|------|---------|
| `foundry_config.py` | 共用的 Foundry Local 管理器、模型和用戶端 |
| `orchestrator.py` | 以回饋循環協調管線 |
| `main.py` | FastAPI 端點 (`POST /api/article`) |
| `agents/researcher/researcher.py` | 以 LLM 進行研究並輸出 JSON |
| `agents/product/product.py` | LLM 產生查詢 + 關鍵字搜尋 |
| `agents/writer/writer.py` | 串流文章生成 |
| `agents/editor/editor.py` | 以 JSON 表示接受/／修訂判定 |

**JavaScript** (`src/javascript/`):
| 檔案 | 用途 |
|------|---------|
| `foundryConfig.mjs` | 共用的 Foundry Local 設定和下載狀態 |
| `main.mjs` | 協調器 + CLI 進入點 |
| `researcher.mjs` | 以 LLM 為基礎的研究代理程式 |
| `product.mjs` | LLM 查詢生成 + 關鍵字搜尋 |
| `writer.mjs` | 串流文章生成 (非同步產生器) |
| `editor.mjs` | JSON 接受/／修訂判定 |
| `products.mjs` | 產品目錄資料 |

**C#** (`src/csharp/`):
| 檔案 | 用途 |
|------|---------|
| `Program.cs` | 完整管線：模型載入、代理程式、協調器、回饋循環 |
| `ZavaCreativeWriter.csproj` | 使用 Foundry Local 和 OpenAI 套件的 .NET 10 專案 |

> **設計說明:** Python 將每個代理程式分開存放於各自的檔案/目錄 (適合較大型團隊)。JavaScript 每個代理程式使用一個模組 (適合中型專案)。C# 將所有內容和本機函式放在單一檔案中 (適合自包含範例)。在生產環境中，請選擇符合團隊慣例的模式。

---

### 練習 3－追蹤共用設定

管線中的每個代理程式都共用單一 Foundry Local 模型用戶端。了解各種語言如何設定：

<details>
<summary><strong>🐍 Python－ foundry_config.py</strong></summary>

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

此摘錄顯示別名如何轉換為已載入的模型和本機 HTTP 用戶端。所有代理程式都會匯入 `client` 和 `model_id`；完整檔案亦會處理設定失敗，並在關閉時關閉用戶端、服務、模型和管理器。

</details>

<details>
<summary><strong>📦 JavaScript－foundryConfig.mjs</strong></summary>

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

此摘錄會啟動服務，並在建構用戶端前準備模型。所有代理程式都會匯入 `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# －Program.cs 檔案開頭</strong></summary>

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

代理程式函式會在同一個檔案中使用共用的 `chatClient` 。完整範例亦會探索執行提供者；這些是可啟用硬件加速的執行階段元件。

</details>

> **主要模式:** 選取模型，如有需要便下載，並在傳送請求前載入模型。Python 範例會在載入模型後啟動網絡服務；JavaScript 和 C# 範例則會先啟動服務。每種實作都會使用動態指派的服務 URL。

---

### 練習 4－了解回饋循環

回饋循環令這條管線變得「智能」：Editor 可以將工作送回修訂。追蹤其邏輯：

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

**思考問題:**
- 為甚麼重試次數上限設為 2？如果增加次數會怎樣？
- 為甚麼 Researcher 會收到 `researchFeedback` 但 Writer 卻會收到 `editorFeedback`?
- 如果 Editor 總是要求「修訂」，會發生甚麼事？

---

### 練習 5－修改代理程式

嘗試更改其中一個代理程式的行為，並觀察它對管線的影響：

| 修改項目 | 修改內容 |
|-------------|----------------|
| **更嚴格的 Editor** | 更改 Editor 的系統提示，令它至少要求一次修訂 |
| <strong>更長的文章</strong> | 將 Writer 提示中的「800-1000 個字」改為「1500-2000 個字」 |
| <strong>不同產品</strong> | 在產品目錄中新增或修改產品 |
| <strong>新的研究主題</strong> | 將預設的 `researchContext` 改為不同主題 |
| **僅輸出 JSON 的 Researcher** | 要求 Researcher 傳回 10 個項目，而非 3-5 個 |

> **提示:** 由於三種語言都實作相同的架構，你可以選擇最熟悉的語言進行相同修改。

---

### 練習 6－新增第五個代理程式

在管線中加入新的代理程式。以下是一些構思：

| 代理程式 | 在管線中的位置 | 用途 |
|-------|-------------------|---------|
| <strong>事實查核員</strong> | Writer 之後、Editor 之前 | 根據研究資料核實聲明 |
| **SEO 最佳化工具** | Editor 接受後 | 新增 meta description、關鍵字和 slug |
| <strong>插畫師</strong> | Editor 接受後 | 為文章產生圖像提示 |
| <strong>翻譯員</strong> | Editor 接受後 | 將文章翻譯成另一種語言 |

**步驟:**
1. 撰寫代理程式的系統提示
2. 建立代理程式函式 (遵循你所用語言中的現有模式)
3. 在適當位置將它插入協調器
4. 更新輸出/記錄，以顯示新代理程式所作的貢獻

---

## Foundry Local 和代理程式如何協同運作

此應用程式使用一般聊天呼叫和精簡提示來建立專門代理程式。協調邏輯寫在應用程式中，並非由代理程式架構提供：

| 層級 | 元件 | 角色 |
|-------|-----------|------|
| <strong>執行階段</strong> | Foundry Local | 在本機下載、管理和提供模型 |
| <strong>用戶端</strong> | OpenAI SDK | 向本機端點傳送聊天完成請求 |
| <strong>代理程式</strong> | 系統提示 + 聊天呼叫 | 透過精簡指示實現專門行為 |
| <strong>協調器</strong> | 管線協調器 | 管理資料流、執行順序和回饋循環 |

重要之處在於：相同的通用協調概念亦可用於本機端點。模型能力、輸出品質和支援的 API 可能與雲端服務有所不同。如要了解另一種以架構為基礎的方法，請參閱 [Foundry Local 與 Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## 重點總結

| 概念 | 所學內容 |
|---------|-----------------|
| 應用程式架構 | 如何使用共用設定和獨立代理程式來建構多代理程式範例 |
| 模型準備 | 如何選取、快取、載入模型並連線至模型 |
| 代理程式專門化 | 4 個代理程式各自具有精簡指示和特定輸出格式 |
| 串流生成 | Writer 即時逐個輸出 token，讓使用者介面能快速回應 |
| 回饋循環 | 由 Editor 驅動的重試可以要求修訂，但輸出仍須審核 |
| 跨語言模式 | 相同架構適用於 Python、JavaScript 和 C# |
| 本機 API | Foundry Local 提供與 OpenAI 相容的本機推論端點 |

---

## 下一步

繼續前往 [第 8 部分：以評估為主導的開發](part8-evaluation-led-development.md) 為代理程式建立系統化評估架構，使用黃金資料集、規則式檢查和 LLM 評審評分。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->