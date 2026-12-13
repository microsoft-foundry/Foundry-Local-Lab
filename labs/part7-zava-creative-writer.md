![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 7: Zava Creative Writer - Capstone Application

> **Goal:** Explore a multi-agent application where four specialised agents collaborate to draft articles for Zava Retail DIY using a local model.

This is the **capstone lab** of the workshop. It brings together everything you have learned - SDK integration (Part 3), retrieval from local data (Part 4), agent personas (Part 5), and multi-agent orchestration (Part 6) - into a complete application available in **Python**, **JavaScript**, and **C#**.

---

## What You Will Explore

| Concept | Where in the Zava Writer |
|---------|----------------------------|
| Model preparation | Shared configuration selects, downloads, and loads a local model |
| RAG-style retrieval | Product agent searches a local catalog |
| Agent Specialisation | 4 agents with distinct system prompts |
| Streaming output | Writer yields tokens in real-time |
| Structured hand-offs | Researcher → JSON, Editor → JSON decision |
| Feedback loops | Editor can request up to two revisions |

---

## Architecture

The Zava Creative Writer uses a **sequential pipeline with evaluator-driven feedback**. All three language implementations follow the same architecture:

![Zava Creative Writer Architecture](../images/part7-zava-architecture.png)

### The Four Agents

| Agent | Input | Output | Purpose |
|-------|-------|--------|---------|
| **Researcher** | Topic + optional feedback | `{"web": [{url, name, description}, ...]}` | Gathers background research via LLM |
| **Product Search** | Product context string | List of matching products | LLM-generated queries + keyword search against local catalog |
| **Writer** | Research + products + assignment + feedback | Streamed article text (split at `---`) | Drafts a magazine-quality article in real time |
| **Editor** | Article + writer's self-feedback | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Reviews quality, triggers retry if needed |

### Pipeline Flow

1. **Researcher** receives the topic and produces structured research notes (JSON)
2. **Product Search** queries the local product catalog using LLM-generated search terms
3. **Writer** combines research + products + assignment into a streaming article, appending self-feedback after a `---` separator
4. **Editor** reviews the article and returns a JSON verdict:
   - `"accept"` → pipeline completes
   - `"revise"` → feedback is sent back to the Researcher and Writer (max 2 retries)

> **Important:** The researcher generates notes using the model; it does not search the web or verify sources. Check all facts and citations before using an article. The editor's verdict is also model-generated and does not guarantee quality.

---

## Prerequisites

- Complete [Part 6: Multi-Agent Workflows](part6-multi-agent-workflows.md)
- A supported device and enough disk space for the `phi-3.5-mini` model, which the samples download if needed
- Python 3.11–3.14 for the Python service; Node.js 22 or later for JavaScript; or the .NET 10 SDK for C#

---

## Exercises

### Exercise 1 - Run the Zava Creative Writer

Choose your language and run the application:

<details>
<summary><strong>🐍 Python - FastAPI Web Service</strong></summary>

The Python version runs as a local **web service** with a REST API. It is a workshop example, not a production-hardened backend.

**Setup (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Setup (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Run:**
```bash
uvicorn main:app --reload
```

**Test it from another terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Test it from another terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

The endpoint declares `text/event-stream` and emits progress mainly as newline-delimited JSON; PowerShell may buffer the response. The final JSON arrays are not newline-terminated, and the current retry path yields a tuple rather than a JSON line, so a revision can interrupt the stream. Treat this as a workshop limitation rather than assuming every response completes.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

The JavaScript version runs as a **CLI application**, printing agent progress and the article directly to the console.

**Setup:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Run:**
```bash
node main.mjs
```

You will see:
1. Foundry Local model download and loading status
2. Each agent executing in sequence with status messages
3. The article streamed to the console in real time
4. The editor's accept/revise decision

</details>

<details>
<summary><strong>💜 C# - .NET Console App</strong></summary>

The C# version runs as a **.NET console application** with the same pipeline and streaming output.

**Setup:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Run:**
```bash
dotnet run
```

Same output pattern as the JavaScript version - agent status messages, streamed article, and editor verdict.

</details>

---

### Exercise 2 - Study the Code Structure

Each language implementation has the same logical components. Compare the structures:

**Python** (`src/api/`):
| File | Purpose |
|------|---------|
| `foundry_config.py` | Shared Foundry Local manager, model, and client |
| `orchestrator.py` | Pipeline coordination with feedback loop |
| `main.py` | FastAPI endpoints (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-based research with JSON output |
| `agents/product/product.py` | LLM-generated queries + keyword search |
| `agents/writer/writer.py` | Streaming article generation |
| `agents/editor/editor.py` | JSON-based accept/revise decision |

**JavaScript** (`src/javascript/`):
| File | Purpose |
|------|---------|
| `foundryConfig.mjs` | Shared Foundry Local config and download status |
| `main.mjs` | Orchestrator + CLI entry point |
| `researcher.mjs` | LLM-based research agent |
| `product.mjs` | LLM query generation + keyword search |
| `writer.mjs` | Streaming article generation (async generator) |
| `editor.mjs` | JSON accept/revise decision |
| `products.mjs` | Product catalog data |

**C#** (`src/csharp/`):
| File | Purpose |
|------|---------|
| `Program.cs` | Complete pipeline: model loading, agents, orchestrator, feedback loop |
| `ZavaCreativeWriter.csproj` | .NET 10 project with Foundry Local + OpenAI packages |

> **Design note:** Python separates each agent into its own file/directory (good for larger teams). JavaScript uses one module per agent (good for medium projects). C# keeps everything in a single file with local functions (good for self-contained examples). In production, choose the pattern that fits your team's conventions.

---

### Exercise 3 - Trace the Shared Configuration

Every agent in the pipeline shares a single Foundry Local model client. Study how this is set up in each language:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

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

This excerpt shows how the alias becomes a loaded model and a local HTTP client. All agents import `client` and `model_id`; the full file also handles failed setup and closes the client, service, model, and manager on shutdown.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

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

This excerpt starts the service and prepares a model before constructing the client. All agents import `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - top of Program.cs</strong></summary>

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

The agent functions use the shared `chatClient` in the same file. The full sample also discovers execution providers, which are runtime components that can enable hardware acceleration.

</details>

> **Key pattern:** Select a model, download it if necessary, and load it before sending requests. The Python sample starts its web service after loading; the JavaScript and C# samples start theirs first. Each uses the dynamically assigned service URL.

---

### Exercise 4 - Understand the Feedback Loop

The feedback loop is what makes this pipeline "smart" - the Editor can send work back for revision. Trace the logic:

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

**Questions to consider:**
- Why is the retry limit set to 2? What happens if you increase it?
- Why does the researcher get `researchFeedback` but the writer gets `editorFeedback`?
- What would happen if the editor always says "revise"?

---

### Exercise 5 - Modify an Agent

Try changing one agent's behaviour and observe how it affects the pipeline:

| Modification | What to change |
|-------------|----------------|
| **Stricter editor** | Change the editor's system prompt to always request at least one revision |
| **Longer articles** | Change the writer's prompt from "800-1000 words" to "1500-2000 words" |
| **Different products** | Add or modify products in the product catalog |
| **New research topic** | Change the default `researchContext` to a different subject |
| **JSON-only researcher** | Make the researcher return 10 items instead of 3-5 |

> **Tip:** Since all three languages implement the same architecture, you can make the same modification in whichever language you are most comfortable with.

---

### Exercise 6 - Add a Fifth Agent

Extend the pipeline with a new agent. Some ideas:

| Agent | Where in pipeline | Purpose |
|-------|-------------------|---------|
| **Fact-Checker** | After Writer, before Editor | Verify claims against the research data |
| **SEO Optimiser** | After Editor accepts | Add meta description, keywords, slug |
| **Illustrator** | After Editor accepts | Generate image prompts for the article |
| **Translator** | After Editor accepts | Translate the article to another language |

**Steps:**
1. Write the agent's system prompt
2. Create the agent function (matching the existing pattern in your language)
3. Insert it into the orchestrator at the right point
4. Update the output/logging to show the new agent's contribution

---

## How Foundry Local and the Agents Work Together

This application uses ordinary chat calls and focused prompts to create specialised agents. The orchestration is written in the application, not provided by an agent framework:

| Layer | Component | Role |
|-------|-----------|------|
| **Runtime** | Foundry Local | Downloads, manages, and serves the model locally |
| **Client** | OpenAI SDK | Sends chat completions to the local endpoint |
| **Agent** | System prompt + chat call | specialised behaviour through focused instructions |
| **Orchestrator** | Pipeline coordinator | Manages data flow, sequencing, and feedback loops |

The key insight: the same broad orchestration ideas can be used with a local endpoint. Model capabilities, output quality, and supported APIs can differ from a cloud service. For a separate framework-based approach, see [Foundry Local with Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Key Takeaways

| Concept | What You Learned |
|---------|-----------------|
| Application architecture | How to structure a multi-agent example with shared config and separate agents |
| Model preparation | How to select, cache, load, and connect to a model |
| Agent Specialisation | Each of 4 agents has focused instructions and a specific output format |
| Streaming generation | Writer yields tokens in real time, enabling responsive UIs |
| Feedback loops | Editor-driven retry can request revisions, but output still needs review |
| Cross-language patterns | Same architecture works in Python, JavaScript, and C# |
| Local API | Foundry Local provides an OpenAI-compatible endpoint for local inference |

---

## Next Step

Continue to [Part 8: Evaluation-Led Development](part8-evaluation-led-development.md) to build a systematic evaluation framework for your agents, using golden datasets, rule-based checks, and LLM-as-judge scoring.
