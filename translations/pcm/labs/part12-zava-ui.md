![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 12: How to Build Web UI for Zava Creative Writer

> **Goal:** Add browser-based front end to Zava Creative Writer so you fit watch the multi-agent pipeline as e dey run for real time, with live agent status badges and article text wey dey stream, all served from one local web server.

For [Part 7](part7-zava-creative-writer.md) you don explore Zava Creative Writer as **CLI application** (JavaScript, C#) and **headless API** (Python). For dis lab, you go connect shared **vanilla HTML/CSS/JavaScript** front end to each backend so users fit interact with the pipeline through browser instead of terminal.

---

## Wetin You Go Learn

| Objective | Description |
|-----------|-------------|
| Serve static files from backend | Mount HTML/CSS/JS directory beside your API route |
| Use streaming NDJSON for browser | Use Fetch API with `ReadableStream` to read JSON wey dem separate with newline |
| Streaming messages | Compare the backends' progress messages and their known differences |
| Progressive UI updates | Update agent status badges and stream article text token by token |
| Add HTTP layer to CLI app | Wrap existing orchestrator logic inside Express-style server (JS) or ASP.NET Core minimal API (C#) |

---

## Architecture

The UI na one set of static files (`index.html`, `style.css`, `app.js`) wey all three backends dey share. Each backend get the same two routes:

![Zava UI architecture — front end wey three backends dey share](../../../images/part12-architecture.svg)

| Route | Method | Purpose |
|-------|--------|---------|
| `/` | GET | E dey serve static UI |
| `/api/article` | POST | E dey run multi-agent pipeline and stream progress messages |

The front end dey send JSON body and read response as newline-delimited JSON (NDJSON). E dey process object lines wey get `type` field to update the correct panel, and e dey ignore other JSON lines:

The request body get `research`, `products`, and `assignment` string fields. Even though the backends set response media type to `text/event-stream`, dem no dey use Server-Sent Events framing (`data:` lines and blank-line separators).

The Python backend dey send each progress message and final evaluation array on separate JSON line. Dem never confirm say the three backends dey behave the same way.

| Message type | Meaning |
|-------------|---------|
| `message` | Status update (for example, "Starting researcher agent task...") |
| `researcher` | Research results don ready |
| `marketing` | Product search results don ready |
| `writer` | Writer don start or finish (get `{ start: true }` or `{ complete: true }`) |
| `partial` | One streamed token from the Writer (get `{ text: "..." }`) |
| `editor` | Editor verdict don ready |
| `error` | Something no work well |

![Message type routing for browser](../../../images/part12-message-types.svg)

![Streaming sequence — communication between Browser and Backend](../../../images/part12-streaming-sequence.svg)

---

## Prerequisites

- Complete [Part 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Supported Foundry Local platform: Windows 11, version 24H2 (build 26100) or newer, or macOS/Linux wey dey run for supported architecture. See [Foundry Local SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for platform details.
- The runtime for the backend wey you plan to run: **Python 3.11–3.14**, **Node.js 22 or newer**, or **.NET 10 SDK**.
- Internet access and enough disk space for the first run. Each backend dey use the SDK to download `phi-3.5-mini` if e never dey cached; you no need install Foundry Local CLI or download the model before.
- Modern web browser (Chrome, Edge, Firefox, or Safari)

---

## The UI Wey Dem Share

Before you touch any backend code, take small time to explore the front end wey all three language tracks go use. The files dey inside `zava-creative-writer-local/ui/`:

| File | Purpose |
|------|---------|
| `index.html` | Page layout: input form, agent status badges, article output area, detail panels wey fit collapse |
| `style.css` | Simple styling with status-badge colour states (waiting, running, done, error) |
| `app.js` | Fetch call, `ReadableStream` line reader, and DOM update logic |

> **Tip:** Open `index.html` directly for your browser to preview the layout. Nothing go work yet because backend no dey, but you fit see how e arrange.

### How the Stream Reader Dey Work

The excerpt wey follow from `app.js` dey read response body chunk by chunk and split am for newline boundaries:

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

Each message wey e parse dey go to `handleMessage()`, wey dey update the correct DOM element based on `msg.type`. Read the full function inside `app.js` to see how e dey handle the remaining buffer after the stream don end.

---

## Exercises

### Exercise 1: Run the Python Backend with the UI

The Python (FastAPI) version already get streaming API endpoint. The only change na to mount the `ui/` folder as static files.

**1.1** Go to the Python API directory and install dependencies:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Start the server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Open your browser for `http://localhost:8000`. You suppose see Zava Creative Writer UI with three text fields and "Generate Article" button.

**1.4** Click **Generate Article** with the default values. Watch how agent status dey change and article text dey show for output panel. If the editor ask for revision, the writer and editor go run again.

If the editor return invalid JSON or decision wey e no recognise, the backend go send error instead of assuming say dem approve the article.

> **Troubleshooting:** If the page show JSON response instead of UI, make sure say you dey run the updated `main.py` wey dey mount the static files. The `/api/article` endpoint still dey work for the original path; the static file mount dey serve UI for every other route.

**How e dey work:** The updated `main.py` add one line for the bottom:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

This dey serve every file from `zava-creative-writer-local/ui/` as static asset, with `index.html` as the default document. The `/api/article` POST route dey register before the static mount, so e get priority.

---

### Exercise 2: Add Web Server to JavaScript Version

The JavaScript version na CLI application for now (`main.mjs`). New file, `server.mjs`, dey wrap the same agent modules behind HTTP server and serve the UI wey dem share.

**2.1** Go to JavaScript directory and install dependencies:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Start the web server:

```bash
node server.mjs
```

```powershell
node server.mjs
```

You suppose see:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Open `http://localhost:3000` for your browser and click **Generate Article**. The JavaScript backend dey serve the same UI; compare its status messages with the Python backend.

**Study the code:** Open `server.mjs` and notice the important patterns:

- **Static file serving** dey use Node.js built-in `http`, `fs`, and `path` modules without needing external framework.
- **Path-traversal protection** dey normalise the requested path and check say e dey inside the `ui/` directory.
- **NDJSON streaming** dey use `sendLine()` helper wey dey serialise each object, remove internal newlines, and add newline for the end.
- **Agent orchestration** dey reuse the existing `researcher.mjs`, `product.mjs`, `writer.mjs`, and `editor.mjs` modules as dem be.

<details>
<summary>Important excerpt from server.mjs</summary>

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

### Exercise 3: Add Minimal API to the C# Version

The C# version na console application for now. New project, `csharp-web`, dey use ASP.NET Core minimal APIs to expose the same pipeline as web service.

**3.1** Go to C# web project and restore packages:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Run the web server:

```bash
dotnet run
```

```powershell
dotnet run
```

You suppose see:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Open `http://localhost:5000` for your browser and click **Generate Article**.

**Study the code:** Open `Program.cs` inside the `csharp-web` directory and notice:

- The project file dey use `Microsoft.NET.Sdk.Web` instead of `Microsoft.NET.Sdk`, wey dey add ASP.NET Core support.
- Static files dey serve through `UseDefaultFiles` and `UseStaticFiles` wey point to the shared `ui/` directory.
- The `/api/article` endpoint dey write NDJSON lines direct to `HttpContext.Response` and flush after each line for real-time streaming.
- All agent logic (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) na the same as the console version.

<details>
<summary>Important excerpt from csharp-web/Program.cs</summary>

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

### Exercise 4: Explore the Agent Status Badges

Now wey you don explore the UI, check how the front end dey update the status badges. Actual progress depend on the backend, model, and whether the stream finish successfully.

**4.1** Open `zava-creative-writer-local/ui/app.js` for your editor.

**4.2** Find the `handleMessage()` function. Notice how e dey map message types to DOM updates:

| Message type | UI action |
|-------------|-----------|
| `message` wey get "researcher" | E set Researcher badge to "Running" |
| `researcher` | E set Researcher badge to "Done" and fill Research Results panel |
| `marketing` | E set Product Search badge to "Done" and fill Product Matches panel |
| `writer` with `data.start` | E set Writer badge to "Running" and clear article output |
| `partial` | E add token text to article output |
| `writer` with `data.complete` | E set Writer badge to "Done" |
| `editor` | E set Editor badge to "Done" and fill Editor Feedback panel |

**4.3** Open the collapsible "Research Results", "Product Matches", and "Editor Feedback" panels wey dey below the article to check the raw JSON wey each agent produce.

---

### Exercise 5: Customise the UI (Extra challenge)

Try one or more of these improvements:

**5.1 Add word count.** After Writer finish, show the article word count below the output panel. You fit calculate am inside `handleMessage` when `type === "writer"` and `data.complete` na true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Add retry indicator.** When Editor ask for revision, the pipeline go run again. Show "Revision 1" or "Revision 2" banner for status panel. Listen for a `message` type wey get "Revision" and update new DOM element.

**5.3 Dark mode.** Add toggle button and `.dark` class to the `<body>`. Override background, text, and panel colours inside `style.css` with `body.dark` selector.

---

## Summary

| Wetin you do | How |
|-------------|-----|
| You serve UI from Python backend | You mount `ui/` folder with `StaticFiles` for FastAPI |
| You add HTTP server to JavaScript version | You create `server.mjs` using Node.js built-in `http` module |
| Add web API to di C# variant | Create new `csharp-web` project wit ASP.NET Core minimal APIs |
| Use streaming NDJSON inside browser | Use `fetch()` wit `ReadableStream` and JSON parsing line by line |
| Update di UI as e dey happen | Map message types to DOM updates (badges, text, panels wey person fit collapse) |

---

## Main Tings to Remember

1. One **shared static front end** fit work wit any backend wey dey use di same streaming protocol, and dis show di value of di OpenAI-compatible API pattern.
2. **JSON wey newline separate (NDJSON)** na simple streaming format wey browser fit use directly wit di `ReadableStream` API.
3. Di **Python variant** need di least change because e already get FastAPI endpoint; di JavaScript and C# variants need small HTTP wrapper.
4. If di UI remain as **vanilla HTML/CSS/JS** e no need build tools, framework dependencies, or extra complexity for people wey dey learn for workshop.
5. Di same agent modules (Researcher, Product, Writer, Editor) dem reuse am witout any change; na only di transport layer change.

---

## More Tings to Read

| Resource | Link |
|----------|------|
| MDN: How to Use Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI Static Files | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core Static Files | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON Specification | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Continue go [Part 13: Workshop don Finish](part13-workshop-complete.md) make you see summary of everything wey you don build for dis workshop.

---

[← Part 11: Tool Calling](part11-tool-calling.md) | [Part 13: Workshop don Finish →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->