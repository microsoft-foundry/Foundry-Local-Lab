![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 12 部分：為 Zava Creative Writer 建立 Web UI

> **目標:** 為 Zava Creative Writer 新增以瀏覽器為基礎的前端，讓您即時查看多代理程式管線的執行狀況，包括即時代理程式狀態標籤和串流輸出的文章文字，並由單一本機 Web 伺服器提供所有內容。

在 [第 7 部分](part7-zava-creative-writer.md) 中，您曾探索將 Zava Creative Writer 作為 **CLI 應用程式** (JavaScript、C#) 以及 **無介面 API** (Python)使用。在本實驗室中，您會將共用的 **原生 HTML/CSS/JavaScript** 前端連接至各個後端，讓使用者能透過瀏覽器而非終端機與管線互動。

---

## 您將學到的內容

| 目標 | 說明 |
|-----------|-------------|
| 從後端提供靜態檔案 | 在 API 路由旁掛載 HTML/CSS/JS 目錄 |
| 在瀏覽器中使用 NDJSON 串流 | 使用 Fetch API 搭配 `ReadableStream` 讀取以換行符號分隔的 JSON |
| 串流訊息 | 比較各後端的進度訊息及其已知差異 |
| 漸進式 UI 更新 | 更新代理程式狀態標籤，並逐 token 串流輸出文章文字 |
| 為 CLI 應用程式新增 HTTP 層 | 將現有的協調器邏輯包裝在 Express 風格的伺服器中 (JS) 或 ASP.NET Core 最小 API (C#) |

---

## 架構

UI 是一組靜態檔案 (`index.html`, `style.css`, `app.js`) 由三個後端共用。每個後端都會公開相同的兩個路由：

![Zava UI 架構 — 三個後端共用同一個前端](../../../images/part12-architecture.svg)

| 路由 | 方法 | 用途 |
|-------|--------|---------|
| `/` | GET | 提供靜態 UI |
| `/api/article` | POST | 執行多代理程式管線並串流輸出進度訊息 |

前端會傳送 JSON 主體，並將回應讀取為以換行符號分隔的 JSON (NDJSON)。它會處理包含 `type` 欄位的物件行，以更新正確的面板，並忽略其他 JSON 行：

要求主體包含 `research`, `products`以及 `assignment` 字串欄位。雖然各後端會將回應媒體類型設為 `text/event-stream`，但它們並未使用 Server-Sent Events 框架格式 (`data:` 行和空白行分隔符).

Python 後端會將每則進度訊息和最終評估陣列各自輸出在獨立的 JSON 行中。尚未驗證三個後端的行為是否完全一致。

| 訊息類型 | 意義 |
|-------------|---------|
| `message` | 狀態更新 (例如：「正在啟動研究員代理程式工作……」) |
| `researcher` | 研究結果已就緒 |
| `marketing` | 產品搜尋結果已就緒 |
| `writer` | Writer 已啟動或完成 (包含 `{ start: true }` 或 `{ complete: true }`) |
| `partial` | Writer 串流輸出的一個 token (包含 `{ text: "..." }`) |
| `editor` | Editor 判定已就緒 |
| `error` | 發生錯誤 |

![瀏覽器中的訊息類型路由](../../../images/part12-message-types.svg)

![串流順序 — 瀏覽器與後端的通訊](../../../images/part12-streaming-sequence.svg)

---

## 先決條件

- 完成 [第 7 部分：Zava Creative Writer](part7-zava-creative-writer.md)
- 支援的 Foundry Local 平台：Windows 11 版本 24H2 (組建 26100) 或更新版本，或 macOS/支援架構上的 Linux。平台詳細資訊請參閱 [Foundry Local SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 。
- 您打算執行之後端的執行階段： **Python 3.11–3.14**, **Node.js 22 或更新版本**, 或 **..NET 10 SDK**.
- 可連線至網際網路，且有足夠的磁碟空間供首次執行使用。每個後端都會使用 SDK 下載 `phi-3.5-mini` （若尚未快取）；不需要安裝 Foundry Local CLI，也不必預先下載模型。
- 新式網頁瀏覽器 (Chrome、Edge、Firefox 或 Safari)

---

## 共用 UI

在修改任何後端程式碼之前，先花點時間探索三種語言版本都會使用的前端。檔案位於 `zava-creative-writer-local/ui/`:

| 檔案 | 用途 |
|------|---------|
| `index.html` | 頁面配置：輸入表單、代理程式狀態標籤、文章輸出區域、可摺疊的詳細資料面板 |
| `style.css` | 基本樣式，包含狀態標籤的色彩狀態 (等待中、執行中、完成、錯誤) |
| `app.js` | Fetch 呼叫、 `ReadableStream` 行讀取器和 DOM 更新邏輯 |

> **提示:** 直接在瀏覽器中開啟 `index.html` 即可預覽版面。目前尚無後端，因此功能都無法運作，但您可以先查看其結構。

### 串流讀取器的運作方式

以下摘錄自 `app.js` 會逐區塊讀取回應主體，並以換行邊界分割內容：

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

每則剖析後的訊息都會傳送至 `handleMessage()`，此函式會根據 `msg.type`更新相關的 DOM 元素。請查看 `app.js` 中的完整函式，了解串流結束後如何處理剩餘的緩衝區。

---

## 練習

### 練習 1：使用 UI 執行 Python 後端

Python (FastAPI) 版本已具備串流 API 端點。唯一需要的變更是將 `ui/` 資料夾掛載為靜態檔案。

**1.1** 前往 Python API 目錄並安裝相依套件：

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

**1.3** 在瀏覽器中開啟 `http://localhost:8000`。您應該會看到 Zava Creative Writer UI，其中有三個文字欄位和「產生文章」按鈕。

**1.4** 按一下 <strong>產生文章</strong> 並使用預設值。觀察代理程式狀態和輸出面板中的文章文字。如果 Editor 要求修改，Writer 和 Editor 會再次執行。

如果 Editor 傳回無效的 JSON 或無法辨識的決策，後端會傳送錯誤，而不會逕自假設文章已獲核准。

> **疑難排解:** 如果頁面顯示的是 JSON 回應而非 UI，請確認您執行的是已更新、會掛載靜態檔案的 `main.py` 。 `/api/article` 端點仍可透過原本的路徑使用；靜態檔案掛載會在其他所有路由上提供 UI。

**運作方式:** 已更新的 `main.py` 會在底部新增一行：

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

這會將 `zava-creative-writer-local/ui/` 中的每個檔案都以靜態資產提供，並以 `index.html` 作為預設文件。 `/api/article` POST 路由會在靜態掛載之前註冊，因此會優先處理。

---

### 練習 2：為 JavaScript 版本新增 Web 伺服器

JavaScript 版本目前是 CLI 應用程式 (`main.mjs`)。新增的檔案 `server.mjs`會將相同的代理程式模組包裝在 HTTP 伺服器後方，並提供共用 UI。

**2.1** 前往 JavaScript 目錄並安裝相依套件：

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** 啟動 Web 伺服器：

```bash
node server.mjs
```

```powershell
node server.mjs
```

您應該會看到：

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** 在瀏覽器中開啟 `http://localhost:3000` 並按一下 <strong>產生文章</strong>. JavaScript 後端提供相同的 UI；請比較它與 Python 後端的狀態訊息。

**研讀程式碼:** 開啟 `server.mjs` 並留意以下重要模式：

- <strong>提供靜態檔案</strong> 使用 Node.js 內建的 `http`, `fs`和 `path` 模組，不需要外部架構。
- <strong>路徑遍歷防護</strong> 會正規化要求的路徑，並確認路徑仍位於 `ui/` 目錄之內。
- **NDJSON 串流** 使用 `sendLine()` 輔助函式，將每個物件序列化、移除內部換行符號，並在結尾附加換行符號。
- <strong>代理程式協調</strong> 會原封不動地重複使用現有的 `researcher.mjs`, `product.mjs`, `writer.mjs`和 `editor.mjs` 模組。

<details>
<summary>server.mjs 的關鍵程式碼摘錄</summary>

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

### 練習 3：為 C# 版本新增最小 API

C# 版本目前是主控台應用程式。新專案 `csharp-web`會使用 ASP.NET Core 最小 API，將相同的管線公開為 Web 服務。

**3.1** 前往 C# Web 專案並還原套件：

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** 執行 Web 伺服器：

```bash
dotnet run
```

```powershell
dotnet run
```

您應該會看到：

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** 在瀏覽器中開啟 `http://localhost:5000` 並按一下 <strong>產生文章</strong>.

**研讀程式碼:** 開啟 `Program.cs` 目錄中的 `csharp-web` 並留意以下事項：

- 專案檔使用 `Microsoft.NET.Sdk.Web` 而非 `Microsoft.NET.Sdk`，藉此新增 ASP.NET Core 支援。
- 靜態檔案透過 `UseDefaultFiles` 提供，並由 `UseStaticFiles` 指向共用的 `ui/` 目錄。
- 此 `/api/article` 端點會將 NDJSON 行直接寫入 `HttpContext.Response` ，並在每一行寫入後進行 flush，以實現即時串流。
- 所有代理程式邏輯 (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) 都與主控台版本相同。

<details>
<summary>csharp-web 的關鍵程式碼摘錄/Program.cs</summary>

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

### 練習 4：探索代理程式狀態標籤

探索 UI 之後，請看看前端如何更新狀態標籤。實際進度取決於後端、模型和串流是否順利完成。

**4.1** 在編輯器中開啟 `zava-creative-writer-local/ui/app.js` 。

**4.2** 找到 `handleMessage()` 函式。請注意它如何將訊息類型對應至 DOM 更新：

| 訊息類型 | UI 動作 |
|-------------|-----------|
| `message` 包含「researcher」 | 將 Researcher 標籤設為「執行中」 |
| `researcher` | 將 Researcher 標籤設為「完成」，並填入 Research Results 面板 |
| `marketing` | 將 Product Search 標籤設為「完成」，並填入 Product Matches 面板 |
| `writer` 包含 `data.start` | 將 Writer 標籤設為「執行中」，並清除文章輸出 |
| `partial` | 將 token 文字附加至文章輸出 |
| `writer` 包含 `data.complete` | 將 Writer 標籤設為「完成」 |
| `editor` | 將 Editor 標籤設為「完成」，並填入 Editor Feedback 面板 |

**4.3** 開啟文章下方可摺疊的「Research Results」、「Product Matches」和「Editor Feedback」面板，查看各代理程式產生的原始 JSON。

---

### 練習 5：自訂 UI (進階挑戰)

嘗試進行以下一項或多項改進：

**5.1 新增字數統計.** Writer 完成後，在輸出面板下方顯示文章字數。您可以在 `handleMessage` 為 `type === "writer"` 且 `data.complete` 為 true 時計算字數：

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 新增重試指示器.** Editor 要求修改時，管線會重新執行。在狀態面板中顯示「修改 1」或「修改 2」橫幅。監聽包含「Revision」的 `message` 類型，並更新新的 DOM 元素。

**5.3 深色模式.** 新增切換按鈕和 `.dark` 類別至 `<body>`。在 `style.css` 中使用 `body.dark` 選取器覆寫背景、文字和面板色彩。

---

## 摘要

| 完成項目 | 方式 |
|-------------|-----|
| 由 Python 後端提供 UI | 使用 `ui/` 資料夾和 `StaticFiles` 掛載於 FastAPI |
| 為 JavaScript 版本新增 HTTP 伺服器 | 建立 `server.mjs` 使用內建的 Node.js `http` 模組 |
| 在 C# 版本中新增了 Web API | 建立新的 `csharp-web` 專案，使用 ASP.NET Core 最小 API |
| 在瀏覽器中讀取串流 NDJSON | 使用 `fetch()` 搭配 `ReadableStream` 並逐行解析 JSON |
| 即時更新 UI | 將訊息類型對應至 DOM 更新 (徽章、文字、可摺疊面板) |

---

## 重點摘要

1. 共用的 <strong>靜態前端</strong> 可搭配任何使用相同串流通訊協定的後端運作，突顯了與 OpenAI 相容的 API 模式的價值。
2. **以換行符號分隔的 JSON (NDJSON)** 是一種簡單直接的串流格式，可原生搭配瀏覽器 `ReadableStream` API。
3. 「 **Python 版本** 所需的變更最少，因為它本來就有 FastAPI 端點；JavaScript 和 C# 版本則需要精簡的 HTTP 包裝層。
4. 將 UI 維持為 **原生 HTML/CSS/JS** 可避免使用建置工具、依賴框架，並減少工作坊學員需要面對的複雜性。
5. 相同的代理程式模組 (研究員、產品、撰寫者、編輯者) 會繼續沿用，無須修改；只有傳輸層會改變。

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

繼續前往 [第 13 部分：工作坊完成](part13-workshop-complete.md) ，查看您在本工作坊中建置的所有內容摘要。

---

[← 第 11 部分：工具呼叫](part11-tool-calling.md) | [第 13 部分：工作坊完成 →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->