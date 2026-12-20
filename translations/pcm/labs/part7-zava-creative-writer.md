![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 7: Zava Creative Writer - Capstone Application

> **Goal:** Explore multi-agent application wey four specialised agents dey work together to draft articles for Zava Retail DIY, using local model.

Na **capstone lab** for this workshop. E bring together everything wey you don learn - SDK integration (Part 3), retrieval from local data (Part 4), agent personas (Part 5), and multi-agent orchestration (Part 6) - into complete application wey dey available for **Python**, **JavaScript**, and **C#**.

---

## Wetin You Go Explore

| Concept | Where E Dey for Zava Writer |
|---------|----------------------------|
| Model preparation | Shared configuration dey choose, download, and load local model |
| RAG-style retrieval | Product agent dey search local catalog |
| Agent Specialisation | 4 agents wey get different system prompts |
| Streaming output | Writer dey send tokens out as e dey generate dem |
| Structured hand-offs | Researcher → JSON, Editor → JSON decision |
| Feedback loops | Editor fit request up to two revisions |

---

## Architecture

Zava Creative Writer dey use **sequential pipeline wey evaluator dey guide with feedback**. All three language implementations dey follow the same architecture:

![Zava Creative Writer Architecture](../../../translated_images/pcm/part7-zava-architecture.6abd0d700b667bf6.webp)

### The Four Agents

| Agent | Input | Output | Purpose |
|-------|-------|--------|---------|
| **Researcher** | Topic + optional feedback | `{"web": [{url, name, description}, ...]}` | E gather background research through LLM |
| **Product Search** | Product context string | List of products wey match | LLM-generated queries + keyword search against local catalog |
| **Writer** | Research + products + assignment + feedback | Article text wey dey stream (wey split for `---`) | E dey draft magazine-quality article as e dey happen |
| **Editor** | Article + writer self-feedback | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | E dey check quality, and trigger another try if e need am |

### Pipeline Flow

1. **Researcher** dey receive the topic and produce structured research notes (JSON)
2. **Product Search** dey query local product catalog with search terms wey LLM generate
3. **Writer** dey combine research + products + assignment into article wey dey stream, then add self-feedback after `---` separator
4. **Editor** dey review the article and return JSON verdict:
   - `"accept"` → pipeline don finish
   - `"revise"` → dem go send feedback back to Researcher and Writer (maximum 2 retries)

> **Important:** Researcher dey use the model to generate notes; e no dey search web or verify sources. Check all facts and citations before you use any article. The editor verdict na model-generated too, and e no guarantee say the quality good.

If editor return invalid JSON or decision wey dem no recognise, pipeline go report error instead of treating the article as accepted.

---

## Prerequisites

- Finish [Part 6: Multi-Agent Workflows](part6-multi-agent-workflows.md)
- Supported device and enough disk space for the `phi-3.5-mini` model, wey the samples go download if e need am
- Python 3.11–3.14 for Python service; Node.js 22 or later for JavaScript; or .NET 10 SDK for C#

---

## Exercises

### Exercise 1 - Run Zava Creative Writer

Choose your language and run the application:

<details>
<summary><strong>🐍 Python - FastAPI Web Service</strong></summary>

Python version dey run as local **web service** wey get REST API. Na workshop example, e no be production-hardened backend.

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

**Test am from another terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Test am from another terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

The endpoint dey declare `text/event-stream` but e dey send newline-delimited JSON instead of Server-Sent Events. PowerShell fit buffer the response. Editor revisions and the final evaluation records dey show, each one for im own JSON line.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript version dey run as **CLI application**, wey dey print agent progress and the article straight to console.

**Setup:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Run:**
```bash
node main.mjs
```

You go see:
1. Foundry Local model download and loading status
2. Each agent dey run one after the other with status messages
3. The article dey stream to console as e happen
4. the editor decision to accept/or revise

</details>

<details>
<summary><strong>💜 C# - .NET Console App</strong></summary>

The C# version dey run as **..NET console application** wey get the same pipeline and streaming output.

**Setup:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Run:**
```bash
dotnet run
```

The output pattern na the same as JavaScript version - agent status messages, article wey dey stream, and editor verdict.

</details>

---

### Exercise 2 - Study the Code Structure

Each language implementation get the same logical components. Compare the structures:

**Python** (`src/api/`):
| File | Purpose |
|------|---------|
| `foundry_config.py` | Shared Foundry Local manager, model, and client |
| `orchestrator.py` | Pipeline coordination with feedback loop |
| `main.py` | FastAPI endpoints (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-based research with JSON output |
| `agents/product/product.py` | LLM-generated queries + keyword search |
| `agents/writer/writer.py` | Streaming article generation |
| `agents/editor/editor.py` | JSON-based decision to accept/or revise |

**JavaScript** (`src/javascript/`):
| File | Purpose |
|------|---------|
| `foundryConfig.mjs` | Shared Foundry Local config and download status |
| `main.mjs` | Orchestrator + CLI entry point |
| `researcher.mjs` | LLM-based research agent |
| `product.mjs` | LLM query generation + keyword search |
| `writer.mjs` | Streaming article generation (async generator) |
| `editor.mjs` | JSON accept/or revise decision |
| `products.mjs` | Product catalog data |

**C#** (`src/csharp/`):
| File | Purpose |
|------|---------|
| `Program.cs` | Complete pipeline: model loading, agents, orchestrator, feedback loop |
| `ZavaCreativeWriter.csproj` | .NET 10 project with Foundry Local + OpenAI packages |

> **Design note:** Python dey put each agent for im own file/directory (wey good for bigger teams). JavaScript dey use one module for each agent (wey good for medium-sized projects). C# dey keep everything inside one file with local functions (wey good for examples wey stand on their own). For production, choose the pattern wey match your team conventions.

---

### Exercise 3 - Trace the Shared Configuration

Every agent for the pipeline dey share one Foundry Local model client. Study how dem set am up for each language:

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

This excerpt show how the alias turn to loaded model and local HTTP client. All agents dey import `client` and `model_id`; the complete file still dey handle failed setup and close the client, service, model, and manager during shutdown.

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

This excerpt start the service and prepare model before e construct the client. All agents dey import `{ client, modelId } from "./foundryConfig.mjs"`.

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

The agent functions dey use the shared `chatClient` for the same file. The full sample still dey discover execution providers, wey be runtime components wey fit enable hardware acceleration.

</details>

> **Key pattern:** Choose model, download am if e need am, and load am before you send requests. Python sample start im web service after loading; the JavaScript and C# samples start their own services first. Each one dey use the service URL wey dem assign dynamically.

---

### Exercise 4 - Understand the Feedback Loop

The feedback loop na wetin make this pipeline "smart" - the Editor fit send work back for revision. Follow the logic:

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
- Why dem set the retry limit to 2? Wetin go happen if you increase am?
- Why researcher dey get `researchFeedback` but writer dey get `editorFeedback`?
- Wetin go happen if editor always talk say "revise"?

---

### Exercise 5 - Modify an Agent

Try change how one agent dey behave and see how e affect the pipeline:

| Modification | Wetin to change |
|-------------|----------------|
| **Stricter editor** | Change editor system prompt make e always request at least one revision |
| **Longer articles** | Change writer prompt from "800-1000 words" to "1500-2000 words" |
| **Different products** | Add or change products for product catalog |
| **New research topic** | Change the default `researchContext` to another subject |
| **JSON-only researcher** | Make researcher return 10 items instead of 3-5 |

> **Tip:** Since all three languages dey use the same architecture, you fit make the same change for whichever language you dey most comfortable with.

---

### Exercise 6 - Add Fifth Agent

Extend the pipeline with new agent. Some ideas:

| Agent | Where for pipeline | Purpose |
|-------|-------------------|---------|
| **Fact-Checker** | After Writer, before Editor | Verify claims against the research data |
| **SEO Optimiser** | After Editor accept am | Add meta description, keywords, slug |
| **Illustrator** | After Editor accept am | Generate image prompts for the article |
| **Translator** | After Editor accept am | Translate the article to another language |

**Steps:**
1. Write the agent system prompt
2. Create the agent function (wey match the existing pattern for your language)
3. Put am inside the orchestrator for the correct place
4. Update the output/logging to show wetin the new agent contribute

---

## How Foundry Local and the Agents Work Together

This application dey use ordinary chat calls and focused prompts to create specialised agents. The orchestration dey written inside the application; agent framework no provide am:

| Layer | Component | Role |
|-------|-----------|------|
| **Runtime** | Foundry Local | E dey download, manage, and serve the model locally |
| **Client** | OpenAI SDK | E dey send chat completions to the local endpoint |
| **Agent** | System prompt + chat call | specialised behaviour through focused instructions |
| **Orchestrator** | Pipeline coordinator | E dey manage data flow, order, and feedback loops |

The main point be say you fit use the same broad orchestration ideas with local endpoint. Model abilities, output quality, and supported APIs fit different from cloud service. If you wan see another approach wey use framework, check [Foundry Local with Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Key Takeaways

| Concept | Wetin You Learn |
|---------|-----------------|
| Application architecture | How to arrange multi-agent example with shared config and separate agents |
| Model preparation | How to choose, cache, load, and connect to model |
| Agent Specialisation | Each of the 4 agents get focused instructions and specific output format |
| Streaming generation | Writer dey send tokens out as e dey happen, so UIs fit respond quickly |
| Feedback loops | Editor fit request revisions through retries, but output still need review |
| Cross-language patterns | The same architecture dey work for Python, JavaScript, and C# |
| Local API | Foundry Local dey provide OpenAI-compatible endpoint for local inference |

---

## Next Step

Continue to [Part 8: Evaluation-Led Development](part8-evaluation-led-development.md) to build systematic evaluation framework for your agents, using golden datasets, rule-based checks, and LLM-as-judge scoring.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->