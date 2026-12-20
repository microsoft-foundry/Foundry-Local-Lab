![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 12 部分：为 Zava 创意写作器构建 Web UI

> **目标:** 为 Zava 创意写作器添加基于浏览器的前端，让你能够实时查看多智能体流水线的运行情况，包括实时智能体状态徽章和流式文章文本，所有内容均由单个本地 Web 服务器提供。

在 [第 7 部分](part7-zava-creative-writer.md) 中，你将 Zava 创意写作器作为 **CLI 应用程序** (JavaScript、C#) 以及 **无头 API** (Python)进行了探索。在本实验中，你将把一个共享的 **原生 HTML/CSS/JavaScript** 前端连接到每个后端，让用户能够通过浏览器而不是终端与流水线交互。

---

## 你将学到什么

| 目标 | 说明 |
|-----------|-------------|
| 从后端提供静态文件 | 将 HTML/CSS/目录挂载到 API 路由旁边 |
| 在浏览器中处理流式 NDJSON | 使用 Fetch API 和 `ReadableStream` 读取以换行符分隔的 JSON |
| 流式消息 | 比较各后端的进度消息及其已知差异 |
| 渐进式 UI 更新 | 更新智能体状态徽章，并逐个 token 流式显示文章文本 |
| 为 CLI 应用添加 HTTP 层 | 将现有的编排器逻辑封装到 Express 风格的服务器或 ASP.NET Core 最小 API 中 (JS) 或 ASP.NET Core 最小 API (C#) |

---

## 架构

UI 是一组静态文件 (`index.html`, `style.css`, `app.js`) ，由所有三个后端共享。每个后端都公开相同的两个路由：

![Zava UI 架构——由三个后端共享的前端](../../../images/part12-architecture.svg)

| 路由 | 方法 | 用途 |
|-------|--------|---------|
| `/` | GET | 提供静态 UI |
| `/api/article` | POST | 运行多智能体流水线并流式传输进度消息 |

前端发送 JSON 请求体，并将响应作为以换行符分隔的 JSON (NDJSON)进行读取。它会处理带有 `type` 字段的对象行，以更新相应面板，并忽略其他 JSON 行：

请求体包含 `research`, `products`和 `assignment` 字符串字段。尽管各后端将响应媒体类型设为 `text/event-stream`，但它们并未使用服务器发送事件（Server-Sent Events）的帧格式 (`data:` 行和空行分隔符).

Python 后端会将每条进度消息和最终评估数组分别输出到独立的 JSON 行中。尚未验证这三个后端的行为是否完全一致。

| 消息类型 | 含义 |
|-------------|---------|
| `message` | 状态更新 (例如，“正在启动研究员智能体任务……”) |
| `researcher` | 研究结果已就绪 |
| `marketing` | 产品搜索结果已就绪 |
| `writer` | Writer 已启动或已完成 (包含 `{ start: true }` 或 `{ complete: true }`) |
| `partial` | 来自 Writer 的单个流式 token (包含 `{ text: "..." }`) |
| `editor` | 编辑器评审结果已就绪 |
| `error` | 发生错误 |

![浏览器中的消息类型路由](../../../images/part12-message-types.svg)

![流式传输顺序——浏览器与后端之间的通信](../../../images/part12-streaming-sequence.svg)

---

## 先决条件

- 完成 [第 7 部分：Zava 创意写作器](part7-zava-creative-writer.md)
- 受支持的 Foundry Local 平台：Windows 11，版本 24H2 (内部版本 26100) 或更高版本，或者 macOS/或受支持架构上的 Linux。有关平台详情，请参阅 [Foundry Local SDK 参考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 。
- 计划运行的后端所需的运行时： **Python 3.11–3.14**, **Node.js 22 或更高版本**, 或 **..NET 10 SDK**.
- 互联网连接和足够的磁盘空间，以供首次运行使用。每个后端都会使用 SDK 下载 `phi-3.5-mini` （如果尚未缓存）；无需安装 Foundry Local CLI 或预先下载模型。
- 现代 Web 浏览器 (Chrome、Edge、Firefox 或 Safari)

---

## 共享 UI

在修改任何后端代码之前，先花点时间了解三个语言分支都会使用的前端。文件位于 `zava-creative-writer-local/ui/`:

| 文件 | 用途 |
|------|---------|
| `index.html` | 页面布局：输入表单、智能体状态徽章、文章输出区域、可折叠的详细信息面板 |
| `style.css` | 简洁的样式，包含不同颜色状态的状态徽章 (等待中、运行中、已完成、出错) |
| `app.js` | Fetch 调用、 `ReadableStream` 行读取器和 DOM 更新逻辑 |

> **提示:** 直接在浏览器中打开 `index.html` ，即可预览布局。由于尚无后端，目前无法使用任何功能，但你可以查看页面结构。

### 流读取器的工作原理

以下摘录自 `app.js` ，它会逐块读取响应正文，并按换行符边界进行拆分：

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

每条解析后的消息都会分派到 `handleMessage()`，该函数会根据 `msg.type`更新相关的 DOM 元素。查看 `app.js` 中的完整函数，了解它如何处理流结束后的剩余缓冲区。

---

## 练习

### 练习 1：使用 UI 运行 Python 后端

Python (FastAPI) 版本已经有一个流式 API 端点。唯一需要做的改动是将 `ui/` 目录作为静态文件挂载。

**1.1** 进入 Python API 目录并安装依赖项：

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** 启动服务器：

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** 在浏览器中打开 `http://localhost:8000`。你应该会看到 Zava 创意写作器 UI，其中包含三个文本字段和一个“生成文章”按钮。

**1.4** 点击 <strong>生成文章</strong> 并使用默认值。观察智能体状态变化以及输出面板中的文章文本。如果编辑器要求修改，Writer 和编辑器会再次运行。

如果编辑器返回无效 JSON 或无法识别的决策，后端会发送错误，而不会擅自认定文章已获批准。

> **故障排除:** 如果页面显示的是 JSON 响应而非 UI，请确保运行的是已更新的 `main.py` （该版本会挂载静态文件）。 `/api/article` 端点仍在原路径上正常工作；静态文件挂载会在其他所有路由上提供 UI。

**工作原理:** 更新后的 `main.py` 会在文件末尾添加一行：

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

这会将 `zava-creative-writer-local/ui/` 中的所有文件作为静态资源提供，并将 `index.html` 设为默认文档。 `/api/article` POST 路由在静态文件挂载之前注册，因此优先级更高。

---

### 练习 2：为 JavaScript 版本添加 Web 服务器

JavaScript 版本目前是一个 CLI 应用程序 (`main.mjs`)。新增的文件 `server.mjs`会将相同的智能体模块封装在 HTTP 服务器后，并提供共享 UI。

**2.1** 进入 JavaScript 目录并安装依赖项：

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** 启动 Web 服务器：

```bash
node server.mjs
```

```powershell
node server.mjs
```

你应该会看到：

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** 在浏览器中打开 `http://localhost:3000` 并点击 <strong>生成文章</strong>. JavaScript 后端提供相同的 UI；请将其状态消息与 Python 后端进行比较。

**研读代码:** 打开 `server.mjs` 并留意以下关键模式：

- <strong>静态文件服务</strong> 使用 Node.js 内置的 `http`, `fs`和 `path` 模块，无需外部框架。
- <strong>路径遍历保护</strong> 会规范化请求路径，并验证路径仍位于 `ui/` 目录内。
- **NDJSON 流式传输** 使用一个 `sendLine()` 辅助函数，将每个对象序列化、移除内部换行符，并在末尾追加换行符。
- <strong>智能体编排</strong> 原样复用现有的 `researcher.mjs`, `product.mjs`, `writer.mjs`和 `editor.mjs` 模块。

<details>
<summary>server.mjs 中的关键代码摘录</summary>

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

### 练习 3：为 C# 版本添加最小 API

C# 版本目前是一个控制台应用程序。新项目 `csharp-web`使用 ASP.NET Core 最小 API，将同一条流水线公开为 Web 服务。

**3.1** 进入 C# Web 项目并还原程序包：

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** 运行 Web 服务器：

```bash
dotnet run
```

```powershell
dotnet run
```

你应该会看到：

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** 在浏览器中打开 `http://localhost:5000` 并点击 <strong>生成文章</strong>.

**研读代码:** 打开 `Program.cs` 目录中的 `csharp-web` ，并留意以下内容：

- 项目文件使用 `Microsoft.NET.Sdk.Web` 而不是 `Microsoft.NET.Sdk`，这样即可添加 ASP.NET Core 支持。
- 静态文件通过 `UseDefaultFiles` 提供，并且 `UseStaticFiles` 指向共享的 `ui/` 目录。
- 端点会将 NDJSON 行直接写入 `/api/article` ，并在每行写入后刷新，以实现实时流式传输。 `HttpContext.Response` 所有智能体逻辑
- 与控制台版本相同。 (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) csharp-web 中的关键代码摘录

<details>
<summary>Program.cs/练习 4：探索智能体状态徽章</summary>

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

### 既然你已经了解了 UI，接下来看看前端如何更新状态徽章。实际进度取决于后端、模型和流是否成功完成。

在编辑器中打开

**4.1** 。 `zava-creative-writer-local/ui/app.js` 找到

**4.2** 函数。注意它如何将消息类型映射到 DOM 更新： `handleMessage()` 消息类型

| UI 操作 | 包含“researcher”的消息 |
|-------------|-----------|
| `message` 将 Researcher 徽章设为“运行中” | 将 Researcher 徽章设为“已完成”，并填充 Research Results 面板 |
| `researcher` | 将 Product Search 徽章设为“已完成”，并填充 Product Matches 面板 |
| `marketing` | 包含 |
| `writer` 时 `data.start` | 将 Writer 徽章设为“运行中”，并清空文章输出 |
| `partial` | 将 token 文本追加到文章输出中 |
| `writer` 包含 `data.complete` | 时，将 Writer 徽章设为“已完成” |
| `editor` | 将 Editor 徽章设为“已完成”，并填充 Editor Feedback 面板 |

**4.3** 展开文章下方的“Research Results”、“Product Matches”和“Editor Feedback”面板，查看每个智能体生成的原始 JSON。

---

### 练习 5：自定义 UI (进阶)

尝试进行以下一项或多项改进：

**5.1 添加字数统计.** Writer 完成后，在输出面板下方显示文章字数。你可以在 `handleMessage` 中计算字数，条件是 `type === "writer"` 和 `data.complete` 均为 true：

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 添加重试指示器.** 编辑器要求修改时，流水线会重新运行。在状态面板中显示“第 1 次修订”或“第 2 次修订”横幅。监听包含“Revision”的 `message` 类型，并更新一个新的 DOM 元素。

**5.3 深色模式.** 添加切换按钮，并在 `.dark` 中添加一个 `<body>`类。通过 `style.css` 中的 `body.dark` 选择器覆盖背景、文本和面板颜色。

---

## 总结

| 完成的工作 | 方法 |
|-------------|-----|
| 从 Python 后端提供 UI | 在 FastAPI 中使用 `ui/` 目录和 `StaticFiles` 进行挂载 |
| 为 JavaScript 版本添加 HTTP 服务器 | 使用内置 Node.js `server.mjs` 模块创建 `http` 模块 |
| 为 C# 变体添加了 Web API | 创建了一个新的 `csharp-web` 项目，使用 ASP.NET Core 最小 API |
| 在浏览器中使用流式 NDJSON | 使用了 `fetch()` 配合 `ReadableStream` 和逐行 JSON 解析 |
| 实时更新了 UI | 将消息类型映射为 DOM 更新 (徽章、文本、可折叠面板) |

---

## 要点总结

1. 一个 <strong>共享的静态前端</strong> 可以与任何使用相同流式协议的后端配合使用，这进一步体现了 OpenAI 兼容 API 模式的价值。
2. **换行符分隔的 JSON (NDJSON)** 是一种简单直接的流式格式，可在浏览器 `ReadableStream` API 中原生使用。
3. 这个 **Python 变体** 改动最少，因为它已经有一个 FastAPI 端点；JavaScript 和 C# 变体则需要一个轻量的 HTTP 包装层。
4. 将 UI 保持为 **原生 HTML/CSS/JS** 可以避免构建工具、框架依赖以及给研讨会学员带来的额外复杂性。
5. 相同的代理模块 (研究员、产品经理、撰稿人、编辑) 无需修改即可重复使用；只有传输层发生变化。

---

## 延伸阅读

| 资源 | 链接 |
|----------|------|
| MDN：使用可读流 | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI 静态文件 | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core 静态文件 | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON 规范 | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

继续阅读 [第 13 部分：研讨会结束](part13-workshop-complete.md) 查看本研讨会中你构建的所有内容的总结。

---

[← 第 11 部分：工具调用](part11-tool-calling.md) | [第 13 部分：研讨会结束 →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->