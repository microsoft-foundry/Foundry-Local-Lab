# Instructions for AI Coding Agents

Dis file dey give AI coding agents context (GitHub Copilot, Copilot Workspace, Codex, etc.) wey dey work for dis repository.

## Project Overview

Dis na **hands-on workshop** wey teach how to build AI applications wit [Foundry Local](https://foundrylocal.ai) — lightweight runtime wey dey download, manage, and serve language models fully for the device through OpenAI-compatible API. The workshop get step-by-step lab guides and runnable code samples for Python, JavaScript, and C#.

## Repository Structure

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Language & Framework Details

### Python
- **Location:** `python/`, `zava-creative-writer-local/src/api/`
- **Dependencies:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Main packages:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Workshop version range wey e support:** Python 3.11–3.14 (Agent Framework connector requirement)
- **Run am:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Location:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dependencies:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Main packages:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Both JavaScript manifests lock `foundry-local-sdk` 2.5.0.
- **Module system:** ES modules (`.mjs` files, `"type": "module"`)
- **Minimum version:** Node.js 22+
- **Run am:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Location:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Project files:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Main packages:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Target:** .NET 10.0 (conditional TFM: `net10.0-windows10.0.26100` for Windows, `net10.0` for other places)
- **Run am:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Coding Conventions

### General
- All code samples dey **complete examples wey dey inside one file** — no shared utility libraries or abstractions.
- Each sample dey run by itself after you install its own dependencies.
- API keys na clearly fake placeholders, like `"foundry-local"` or `"not-required"`.
- Find the dynamic local service URL while e dey run (`manager.urls[0]` for Python and JavaScript), then add `/v1` for the OpenAI client.
- Foundry Local SDK dey handle service startup and endpoint discovery; use SDK patterns instead of hard-coded ports.

### Python
- Use `openai` SDK wit `OpenAI(base_url=..., api_key="not-required")`.
- Start `FoundryLocalManager` wit `Configuration` from `foundry_local_sdk`, then use `FoundryLocalManager.instance` for the SDK-managed lifecycle.
- For streaming, loop through `stream` object wit `for chunk in stream:`.
- No type annotations dey inside sample files (make the samples easy for workshop learners to understand).

### JavaScript
- ES module syntax: `import ... from "..."`.
- Create the manager wit `FoundryLocalManager.create({ appName })`, then get and load one model through `manager.catalog`.
- For native chat, use `ChatSession`, `Request` and `Item`; use `processStreamingRequest()` wit `for await` and close the session and manager.
- The Whisper sample dey use `AudioSession` and `Item.audioFromUri()`; check the `speechResult` text wey e return.
- For OpenAI-compatible HTTP samples, start the web service and use `OpenAI` from `"openai"` wit the URL wey you discover.
- Top-level `await` dey used everywhere.

### C#
- Nullable dey enabled, implicit usings, .NET 10.
- Use `FoundryLocalManager.CreateAsync()` and `manager.StartWebServiceAsync()` for SDK-managed lifecycle.
- For streaming: `CompleteChatStreaming()` wit `foreach (var update in completionUpdates)`.
- The main `csharp/Program.cs` na CLI router wey send work to static `RunAsync()` methods.

### Tool Calling
- Tool-calling support dey change depending on model and variant; check the current catalogue metadata.
- Tool schemas dey follow OpenAI function-calling JSON format (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- The conversation dey use multi-turn pattern: user → assistant (tool_calls) → tool (results) → assistant (final answer).
- The `tool_call_id` inside tool result messages must match the `id` from the model tool call.
- The samples dey use OpenAI-compatible clients; C# dey define tools wit `ChatTool.CreateFunctionTool()`.

### Native SDK Clients
- JavaScript SDK 2.5.0 dey support native `ChatSession` and `AudioSession`. The old direct `ChatClient` and `AudioClient` don old; `completeStreamingChat()` dey return async iterable.
- The JavaScript tool-calling sample still dey use OpenAI-compatible HTTP because direct `ChatClient` message validation no dey accept assistant tool calls wey get null content.
- Native APIs dey change depending on SDK version; use examples from [the current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for the package wey dem install.

### Reasoning Models
- Reasoning markers dey depend on the model. Check the documentation for the model wey you choose before you parse them.

## Lab Guides

Lab files dey inside `labs/` as Markdown. Dem dey follow one consistent structure:
- Logo header image
- Title and goal callout
- Overview, Learning Objectives, Prerequisites
- Sections wey explain concepts, wit diagrams
- Exercises wey get numbers, code blocks, and expected output
- Summary table, Key Takeaways, Further Reading
- Navigation link go the next part

When you dey edit lab content:
- Keep the Markdown formatting style and section hierarchy wey dey there already.
- Code blocks must state the language (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Provide both bash and PowerShell versions for shell commands when OS make difference.
- Use `> **Note:**`, `> **Tip:**`, and `> **Troubleshooting:**` callout styles.
- Tables dey use `| Header | Header |` pipe format.

## Build & Test Commands

| Action | Command |
|--------|---------|
| **Python samples** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS samples** | `cd javascript && npm install && node <script>.mjs` |
| **C# samples** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Generate diagrams** | `npx mmdc -i <input>.mmd -o <output>.svg` (need root `npm install`) |

## External Dependencies

- **Foundry Local CLI** dem dey use am for CLI exercises (`winget install Microsoft.FoundryLocal` or `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- The SDK get optional **Foundry Local web service** wey dey provide OpenAI-compatible REST API for dynamic port.
- You no need cloud services, API keys, or Azure subscriptions to run any sample.
- Part 10 (custom models) also need `onnxruntime-genai` and e dey download model weights from Hugging Face.

## Files Wey You No Suppose Commit

The `.gitignore` suppose exclude (and e dey do so for most):
- `.venv/` — Python virtual environments
- `node_modules/` — npm dependencies
- `models/` — compiled ONNX model output (large binary files wey Part 10 generate)
- `cache_dir/` — Hugging Face model download cache
- `.olive-cache/` — Microsoft Olive working directory
- `samples/audio/*.wav` — generated audio samples (wey you fit generate again through `python samples/audio/generate_samples.py`)
- Standard Python build artifacts (`__pycache__/`, `*.egg-info/`, `dist/`, etc.)

## Licence

MIT — see `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->