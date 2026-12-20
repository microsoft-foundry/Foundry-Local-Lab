![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 12 部分：為 Zava Creative Writer 建立網頁介面

> **目標:** 為 Zava Creative Writer 加入以瀏覽器為基礎的前端，讓你即時查看多代理程式流程的執行狀況，包括即時代理程式狀態徽章及串流輸出的文章文字，並全部由單一本機網頁伺服器提供。

在 [第 7 部分](part7-zava-creative-writer.md) 中，你探索了 Zava Creative Writer 作為 <strong>命令列介面應用程式</strong> (JavaScript、C#) 以及 **無頭 API** (Python)的形式。本實驗會把共用的 **原生 HTML/CSS/JavaScript** 前端連接至每個後端，讓使用者透過瀏覽器而非終端機與流程互動。

---

## 你將學到的內容

| 目標 | 說明 |
|-----------|-------------|
| 由後端提供靜態檔案 | 在 API 路由旁掛載 HTML/CSS/JS 目錄 |
| 在瀏覽器中讀取串流 NDJSON | 使用 Fetch API 配合 `ReadableStream` 讀取以換行符號分隔的 JSON |
| 串流訊息 | 比較各後端的進度訊息及其已知差異 |
| 漸進式 UI 更新 | 更新代理程式狀態徽章，並逐個 token 串流輸出文章文字 |
| 為 CLI 應用程式加入 HTTP 層 | 以 Express 風格的伺服器包裝現有的協調器邏輯 (JS) 或 ASP.NET Core Minimal API (C#) |

---

## 架構

UI 是一組靜態檔案 (`index.html`, `style.css`, `app.js`) 由三個後端共用。每個後端都提供相同的兩個路由：

![Zava UI 架構 — 三個後端共用同一個前端](../../../images/part12-architecture.svg)

| 路由 | 方法 | 用途 |
|-------|--------|---------|
| `/` | GET | 提供靜態 UI |
| `/api/article` | POST | 執行多代理程式流程並串流傳送進度訊息 |

前端會傳送 JSON 主體，並以換行分隔的 JSON 格式讀取回應 (NDJSON)。它會處理包含 `type` 欄位的物件行，以更新相應的面板，並忽略其他 JSON 行：

要求主體包含 `research`, `products`，以及 `assignment` 字串欄位。雖然後端會將回應媒體類型設為 `text/event-stream`，但不會使用伺服器傳送事件（SSE）的訊框格式 (`data:` 行和空白行分隔符).

Python 後端會在各自的 JSON 行中輸出每則進度訊息和最終評估陣列。尚未驗證三個後端的行為是否完全一致。

| 訊息類型 | 含義 |
|-------------|---------|
| `message` | 狀態更新 (例如「正在啟動研究員代理程式工作……」) |
| `researcher` | 研究結果已就緒 |
| `marketing` | 產品搜尋結果已就緒 |
| `writer` | Writer 已啟動或已完成 (包含 `{ start: true }` 或 `{ complete: true }`) |
| `partial` | Writer 串流輸出的一個 token (包含 `{ text: "..." }`) |
| `editor` | Editor 判定結果已就緒 |
| `error` | 發生錯誤 |

![瀏覽器中的訊息類型路由](../../../images/part12-message-types.svg)

![串流順序 — 瀏覽器與後端之間的通訊](../../../images/part12-streaming-sequence.svg)

---

## 先決條件

- 完成 [第 7 部分：Zava Creative Writer](part7-zava-creative-writer.md)
- 受支援的 Foundry Local 平台：Windows 11 24H2 版本 (組建 26100) 或更新版本，或 macOS/支援架構上的 Linux。請參閱 [Foundry Local SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 了解平台詳情。
- 你計劃執行的後端所需的執行環境： **Python 3.11–3.14**, **Node.js 22 或更新版本**, 或 **.NET 10 SDK**.
- 可連接互聯網，並有足夠磁碟空間供首次執行使用。每個後端都會使用 SDK 下載 `phi-3.5-mini` （如果尚未快取）；毋須安裝 Foundry Local CLI 或預先下載模型。
- 新式網頁瀏覽器 (Chrome、Edge、Firefox 或 Safari)

---

## 共用 UI

在修改任何後端程式碼之前，先花點時間探索三種語言版本都會使用的前端。檔案位於 `zava-creative-writer-local/ui/`:

| 檔案 | 用途 |
|------|---------|
| `index.html` | 頁面配置：輸入表單、代理程式狀態徽章、文章輸出區域、可摺疊的詳細資料面板 |
| `style.css` | 基本樣式，並以不同顏色表示狀態徽章 (等待中、執行中、完成、錯誤) |
| `app.js` | Fetch 呼叫、 `ReadableStream` 逐行讀取器，以及 DOM 更新邏輯 |

> **提示:** 直接在瀏覽器中開啟 `index.html` 以預覽版面。由於尚未有後端，現時不會有任何功能，但你可以先查看其結構。

### 串流讀取器的運作方式

以下摘錄自 `app.js` 會逐個區塊讀取回應主體，並按換行邊界分割：

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

每則已剖析的訊息都會傳送至 `handleMessage()`，該函式會根據 `msg.type`更新相關的 DOM 元素。請閱讀 `app.js` 中的完整函式，了解串流結束後如何處理剩餘緩衝區。

---

## 練習

### 練習 1：使用 UI 執行 Python 後端

Python (FastAPI) 版本已經有串流 API 端點。唯一要作的變更是將 `ui/` 資料夾掛載為靜態檔案。

**1.1** 前往 Python API 目錄並安裝相依項目：

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** 啟動伺服器：

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** 在瀏覽器中開啟 `http://localhost:8000`。你應該會看到 Zava Creative Writer UI，其中有三個文字欄位和「Generate Article」按鈕。

**1.4** 按一下 **Generate Article** 並使用預設值。留意代理程式狀態變化，以及輸出面板中的文章文字。如果 Editor 要求修訂，Writer 和 Editor 會再次執行。

如果 Editor 傳回無效 JSON 或無法識別的決定，後端會傳送錯誤，而不會假設文章已獲批核。

> **疑難排解:** 如果頁面顯示 JSON 回應而非 UI，請確保你執行的是已更新、 `main.py` 並掛載靜態檔案的 `/api/article` 。端點仍可透過原有路徑使用；靜態檔案掛載則會在其他所有路由提供 UI。

**運作方式:** 已更新的 `main.py` 在底部新增一行：

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

這會將 `zava-creative-writer-local/ui/` 中的所有檔案作為靜態資產提供，並以 `index.html` 作為預設文件。 `/api/article` POST 路由會在靜態掛載之前註冊，因此會優先處理。

---

### 練習 2：為 JavaScript 版本加入網頁伺服器

JavaScript 版本目前是命令列應用程式 (`main.mjs`)。新檔案 `server.mjs`會在 HTTP 伺服器後方包裝相同的代理程式模組，並提供共用 UI。

**2.1** 前往 JavaScript 目錄並安裝相依項目：

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** 啟動網頁伺服器：

```bash
node server.mjs
```

```powershell
node server.mjs
```

你應該會看到：

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** 在瀏覽器中開啟 `http://localhost:3000` ，然後按一下 **Generate Article**. JavaScript 後端提供相同的 UI；請比較它與 Python 後端的狀態訊息。

**研讀程式碼:** 開啟 `server.mjs` 並留意以下重要模式：

- <strong>提供靜態檔案</strong> 使用 Node.js 內置的 `http`, `fs`，以及 `path` 模組，毋須外部框架。
- <strong>路徑遍歷防護</strong> 會正規化要求的路徑，並確認路徑仍位於 `ui/` 目錄之內。
- **NDJSON 串流** 使用 `sendLine()` 輔助函式將每個物件序列化、移除內部換行符號，並在末尾附加換行符號。
- <strong>代理程式協調</strong> 會重用現有的 `researcher.mjs`, `product.mjs`, `writer.mjs`，以及 `editor.mjs` 模組，不作任何修改。

<details>
<summary>server.mjs 的重要程式碼摘錄</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### 練習 3：為 C# 版本加入 Minimal API

C# 版本目前是主控台應用程式。新專案 `csharp-web`使用 ASP.NET Core Minimal API，將相同的流程公開為網頁服務。

**3.1** 前往 C# 網頁專案並還原套件：

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** 執行網頁伺服器：

```bash
dotnet run
```

```powershell
dotnet run
```

你應該會看到：

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** 在瀏覽器中開啟 `http://localhost:5000` ，然後按一下 **Generate Article**.

**研讀程式碼:** 開啟 `Program.cs` 目錄中的 `csharp-web` 並留意：

- 專案檔使用 `Microsoft.NET.Sdk.Web` 而非 `Microsoft.NET.Sdk`，以加入 ASP.NET Core 支援。
- 靜態檔案透過 `UseDefaultFiles` 提供，而 `UseStaticFiles` 則指向共用的 `ui/` 目錄。
- 端點會將 NDJSON 行直接寫入 `/api/article` ，並在每行之後刷新，以即時串流傳送。 `HttpContext.Response` 所有代理程式邏輯
- 都與主控台版本相同。 (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) csharp-web 的重要程式碼摘錄

<details>
<summary>Program.cs/練習 4：探索代理程式狀態徽章</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### 現在你已探索過 UI，請看看前端如何更新狀態徽章。實際進度取決於後端、模型及串流能否順利完成。

在編輯器中開啟

**4.1** 。 `zava-creative-writer-local/ui/app.js` 找出

**4.2** 函式。留意它如何將訊息類型對應至 DOM 更新： `handleMessage()` 訊息類型

| UI 動作 | 包含「researcher」 |
|-------------|-----------|
| `message` 將 Researcher 徽章設為「Running」 | 將 Researcher 徽章設為「Done」，並填入 Research Results 面板 |
| `researcher` | 將 Product Search 徽章設為「Done」，並填入 Product Matches 面板 |
| `marketing` | 包含 |
| `writer` 將 Writer 徽章設為「Running」，並清除文章輸出 `data.start` | 將 token 文字附加至文章輸出 |
| `partial` | 包含 |
| `writer` 將 Writer 徽章設為「Done」 `data.complete` | 將 Editor 徽章設為「Done」，並填入 Editor Feedback 面板 |
| `editor` | 打開文章下方可摺疊的「Research Results」、「Product Matches」及「Editor Feedback」面板，檢視每個代理程式產生的原始 JSON。 |

**4.3** 練習 5：自訂 UI

---

### 進階挑戰 (嘗試以下一項或多項改進：)

5.1 加入字數統計

**Writer 完成後，在輸出面板下方顯示文章字數。你可以在.** 中計算，當 `handleMessage` 和 `type === "writer"` 為 true 時： `data.complete` 5.2 加入重試指示器

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**Editor 要求修訂時，流程會重新執行。在狀態面板中顯示「Revision 1」或「Revision 2」橫額。監聽.** 類型中包含「Revision」的訊息，並更新新的 DOM 元素。 `message` 5.3 深色模式

**加入切換按鈕，以及.** 類別至 `.dark` 。在 `<body>`中使用 `style.css` 選擇器覆寫背景、文字及面板顏色。 `body.dark` 總結

---

## 完成的工作

| 方式 | 由 Python 後端提供 UI |
|-------------|-----|
| 在 FastAPI 中使用 | 資料夾及 `ui/` 掛載靜態檔案 `StaticFiles` 為 JavaScript 版本加入 HTTP 伺服器 |
| 使用 Node.js 內置的 | 模組建立 `server.mjs` 模組 `http` NDJSON |
| 為 C# 變體新增網絡 API | 建立了新的 `csharp-web` 專案，採用 ASP.NET Core 最簡 API |
| 在瀏覽器中讀取串流 NDJSON | 使用 `fetch()` 配合 `ReadableStream` 及逐行 JSON 解析 |
| 即時更新 UI | 將訊息類型對應至 DOM 更新 (徽章、文字、可摺疊面板) |

---

## 重點摘要

1. 一個 <strong>共用的靜態前端</strong> 可與任何使用相同串流協定的後端配合，突顯 OpenAI 相容 API 模式的價值。
2. **以換行符分隔的 JSON (NDJSON)** 是一種直接簡單的串流格式，可在瀏覽器的 `ReadableStream` API 中原生使用。
3. 這個 **Python 變體** 所需的改動最少，因為它本身已有 FastAPI 端點；JavaScript 和 C# 變體則需要一層輕量的 HTTP 包裝程式。
4. 將 UI 保持為 **原生 HTML/CSS/JS** 可避免使用建置工具和框架相依項目，亦可減少工作坊學員面對的複雜程度。
5. 相同的代理模組 (研究員、產品經理、撰稿人、編輯) 會原封不動地重用；只有傳輸層有所改動。

---

## 延伸閱讀

| 資源 | 連結 |
|----------|------|
| MDN：使用可讀取串流 | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI 靜態檔案 | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core 靜態檔案 | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON 規格 | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

繼續前往 [第 13 部分：工作坊完成](part13-workshop-complete.md) ，總結你在整個工作坊中建立的所有內容。

---

[← 第 11 部分：工具呼叫](part11-tool-calling.md) | [第 13 部分：工作坊完成 →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->