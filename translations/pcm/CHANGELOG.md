# Changelog — Foundry Local Workshop

Dem changes wey matter for dis workshop dey documented down here.

---

## Never release — SDK and workshop refresh

### Changes
- Migrate the Python, JavaScript and C# samples and Zava backends go current Foundry Local SDK APIs, including Python Agent Framework connector and native audio sessions.
- Update workshop prerequisites to Python 3.11–3.14, Node.js 22+ and .NET 10, and make JavaScript package engine requirements match.
- Refresh English lab guides and README for current CLI commands, model capability discovery, SDK lifecycle and custom-model registration.
- Make am clear which old known issues still need checking with current SDK versions and hardware.
- Add validation report and bring back guided SDK and agent exercises.
- Make NPU validation script work without depending on one particular checkout and hardware description.
- Choose Agent Framework 1.28.0 for the main C# project and write down the version for the single-agent lab.
- Update JavaScript SDK to 2.5.0 and use native sessions for chat and transcription.

### Fix
- Handle unexpected judge responses the same way across evaluation samples without making up default scores.
- Replace Olive recipes link wey no dey available with Olive documentation wey dey reachable.
- Correct the JavaScript web server path to the shared Zava UI.
- Update platform information link after upstream anchor change.
- Ignore newly generated sample WAV files and different local environment-file versions.
- Report missing or empty generated audio files as errors, and count existing files separately.
- Fix lint findings for Python samples and capstone.
- Keep Python capstone revision and final evaluation events properly formatted as NDJSON.
- Reject invalid capstone editor decisions instead of treating dem as acceptance.
- Keep PCM audio from WAV files wey get extra or extended RIFF chunks in the JavaScript and C# transcription samples.
- Correct sample audio guide part number, durations and instructions for generating am.

---

## 2026-03-11 — Part 12 & 13, Web UI, Whisper Rewrite, WinML/QNN Fix, and Validation

### Added
- **Part 12: How to Build Web UI for Zava Creative Writer** — new lab guide (`labs/part12-zava-ui.md`) wey get exercises about streaming NDJSON, browser `ReadableStream`, live agent status badges, and real-time article text streaming
- **Part 13: Workshop Don Complete** — new summary lab (`labs/part13-workshop-complete.md`) wey recap all 12 parts, more ideas, and resource links
- **Zava UI front end:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — shared vanilla HTML/CSS/JS browser interface wey all three backends dey use
- **JavaScript HTTP server:** `zava-creative-writer-local/src/javascript/server.mjs` — new Express-style HTTP server wey wrap the orchestrator for browser access
- **C# ASP.NET Core backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` and `ZavaCreativeWriterWeb.csproj` — new minimal API project wey dey serve UI and stream NDJSON
- **Audio sample generator:** `samples/audio/generate_samples.py` — offline TTS script wey use `pyttsx3` to generate WAV files with Zava theme for Part 9
- **Audio sample:** `samples/audio/zava-full-project-walkthrough.wav` — new longer audio sample for transcription testing
- **Validation script:** `validate-npu-workaround.ps1` — automated PowerShell script to validate NPU/QNN workaround across all C# samples
- **Mermaid diagram SVGs:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML cross-platform support:** All 3 C# `.csproj` files (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) now dey use conditional TFM and package references wey no fit work together, for cross-platform support. For Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset wey include QNN EP plugin). For non-Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (base SDK). Dem replace the hardcoded `win-arm64` RID for Zava projects with auto-detect. Workaround for transitive dependency dey exclude native assets from `Microsoft.ML.OnnxRuntime.Gpu.Linux` wey get broken win-arm64 reference. Dem don remove the old try/catch NPU workaround from all 7 C# files.

### Changes
- **Part 9 (Whisper):** Big rewrite — JavaScript now dey use the SDK built-in `AudioClient` (`model.createAudioClient()`) instead of manual ONNX Runtime inference; update architecture descriptions, comparison tables, and pipeline diagrams to show JS/C# `AudioClient` approach against Python ONNX Runtime approach
- **Part 11:** Update navigation links (now dey point to Part 12); add rendered SVG diagrams for tool-calling flow and sequence
- **Part 10:** Update navigation to go through Part 12 instead of ending the workshop
- **Python Whisper (`foundry-local-whisper.py`):** Expand am with more audio samples and better error handling
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Rewrite am to use `model.createAudioClient()` with `audioClient.transcribe()` instead of manual ONNX Runtime sessions
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Update am to serve static UI files together with the API
- **Zava C# console (`zava-creative-writer-local/src/csharp/Program.cs`):** Remove NPU workaround (WinML package dey handle am now)
- **README.md:** Add Part 12 section with code sample tables and backend additions; add Part 13 section; update learning objectives and project structure
- **KNOWN-ISSUES.md:** Remove resolved Issue #7 (C# SDK NPU Model Variant — WinML package dey handle am now). Renumber the other issues to #1–#6. Update environment details with .NET SDK 10.0.104
- **AGENTS.md:** Update project structure tree with new `zava-creative-writer-local` entries (`ui/`, `csharp-web/`, `server.mjs`); update C# key packages and conditional TFM details
- **labs/part2-foundry-local-sdk.md:** Update `.csproj` example to show full cross-platform pattern with conditional TFM, package references wey no fit work together, and explanatory note

### Validated
- All 3 C# projects (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) build successfully for Windows ARM64
- Chat sample (`dotnet run chat`): model load as `phi-3.5-mini-instruct-qnn-npu:1` through WinML/QNN — NPU variant load direct without CPU fallback
- Agent sample (`dotnet run agent`): run end-to-end with multi-turn conversation, exit code 0
- Foundry Local CLI v0.8.117 and SDK v0.9.0 for .NET SDK 9.0.312

---

## 2026-03-11 — Code Fixes, Model Cleanup, Mermaid Diagrams, and Validation

### Fixed
- **All 21 code samples (7 Python, 7 JavaScript, 7 C#):** Add `model.unload()` / `unload_model()` / `model.UnloadAsync()` cleanup wen dem exit to fix OGA memory leak warnings (Known Issue #4)
- **csharp/WhisperTranscription.cs:** Replace fragile `AppContext.BaseDirectory` relative path with `FindSamplesDirectory()` wey go up directories to find `samples/audio` well (Known Issue #7)
- **csharp/csharp.csproj:** Replace hardcoded `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` with auto-detect fallback wey use `$(NETCoreSdkRuntimeIdentifier)` so `dotnet run` e go work for any platform without `-r` flag ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Changes
- **Part 8:** Change eval-driven iteration loop from ASCII box diagram to rendered SVG image
- **Part 10:** Change compilation pipeline diagram from ASCII arrows to rendered SVG image
- **Part 11:** Change tool-calling flow and sequence diagrams to rendered SVG images
- **Part 10:** Move "Workshop Complete!" section go Part 11 (the final lab); replace am with "Next Steps" link
- **KNOWN-ISSUES.md:** Recheck all issues against CLI v0.8.117. Remove resolved ones: OGA Memory Leak (cleanup don add), Whisper path (FindSamplesDirectory), HTTP 500 sustained inference (no happen again, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice limitations (now dey work with `"required"` and specific function targeting for qwen2.5-0.5b). Update JS Whisper issue — now all files dey return empty/binary output (regression from v0.9.x, raise severity to Major). Update #4 C# RID with auto-detect workaround and [#497](https://github.com/microsoft/Foundry-Local/issues/497) link. 7 open issues remain.
- **javascript/foundry-local-whisper.mjs:** Fix cleanup variable name (`whisperModel` → `model`)

### Validated
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — run successfully with cleanup
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — run successfully with cleanup
- C#: `dotnet build` succeed with 0 warnings, 0 errors (net9.0 target)
- All 7 Python files pass `py_compile` syntax check
- All 7 JavaScript files pass `node --check` syntax validation

---

## 2026-03-10 — Part 11: Tool Calling, SDK API Expansion, and Model Coverage

### Added
- **Part 11: Tool Calling with Local Models** — new lab guide (`labs/part11-tool-calling.md`) wey get 8 exercises about tool schemas, multi-turn flow, multiple tool calls, custom tools, ChatClient tool calling, and `tool_choice`
- **Python sample:** `python/foundry-local-tool-calling.py` — tool calling with `get_weather`/`get_population` tools using OpenAI SDK
- **JavaScript sample:** `javascript/foundry-local-tool-calling.mjs` — tool calling with the SDK native `ChatClient` (`model.createChatClient()`)
- **C# sample:** `csharp/ToolCalling.cs` — tool calling with `ChatTool.CreateFunctionTool()` with the OpenAI C# SDK
- **Part 2, Exercise 7:** Native `ChatClient` — `model.createChatClient()` (JS) and `model.GetChatClientAsync()` (C#) as alternatives to OpenAI SDK
- **Part 2, Exercise 8:** Model variants and hardware selection — `selectVariant()`, `variants`, NPU variant table (7 models)
- **Part 2, Exercise 9:** Model upgrades and catalogue refresh — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Part 2, Exercise 10:** Reasoning models — `phi-4-mini-reasoning` with `<think>` tag parsing examples
- **Part 3, Exercise 4:** `createChatClient` as alternative to OpenAI SDK, with documentation for streaming callback pattern
- **AGENTS.md:** Add coding conventions for Tool Calling, ChatClient, and Reasoning Models

### Changes
- **Part 1:** Expand model catalogue — add phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Part 2:** Expand API reference tables — add `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Part 2:** Renumber exercises 7-9 → 10-13 to make room for new exercises
- **Part 3:** Update Key Takeaways table to include native ChatClient
- **README.md:** Add Part 11 section with code sample table; add learning objective #11; update project structure tree
- **csharp/Program.cs:** Add `toolcall` case to CLI router and update help text

---

## 2026-03-09 — SDK v0.9.0 Update, British English, and Validation Pass

### Changes
- **All code samples (Python, JavaScript, C#):** Update to Foundry Local SDK v0.9.0 API — fix `await catalog.getModel()` (no dey there `await`), update `FoundryLocalManager` init patterns, fix endpoint discovery
- **All lab guides (Parts 1-10):** Change go British English (colour, catalogue, optimised, etc.)
- **All lab guide dem:** Update SDK code example dem make dem match v0.9.0 API surface
- **All lab guide dem:** Update API reference table dem and exercise code block dem
- **Serious JavaScript fix:** Add the missing `await` for `catalog.getModel()` — return `Promise` no be `Model` object, wey dey cause silent failure later

### Wey don pass validation
- All Python sample dem run well against Foundry Local service
- All JavaScript sample dem run well (Node.js 18+)
- C# project dey build and run on .NET 9.0 (forward-compatibility from net8.0 SDK assembly)
- 29 file don change and pass validation across the workshop

---

## File Index

| File | Last Updated | Description |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Expanded model catalogue |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | New exercises 7-10, expanded API table dem |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | New Exercise 4 (ChatClient), update takeaways |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + British English |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + British English |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + British English |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + British English |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid diagram |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + British English |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid diagram, move Workshop Complete go Part 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | New lab, Mermaid diagram dem, Workshop Complete section |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | New: tool calling sample |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | New: tool calling sample |
| `csharp/ToolCalling.cs` | 2026-03-10 | New: tool calling sample |
| `csharp/Program.cs` | 2026-03-10 | Add `toolcall` CLI command |
| `README.md` | 2026-03-10 | Part 11, project structure |
| `AGENTS.md` | 2026-03-10 | Tool calling + ChatClient convention dem |
| `KNOWN-ISSUES.md` | 2026-03-11 | Remove Issue wey don resolve #7, 6 open issue remain |
| `csharp/csharp.csproj` | 2026-03-11 | Cross-platform TFM, WinML/base SDK conditional refs |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Cross-platform TFM, auto-detect RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Cross-platform TFM, auto-detect RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Remove NPU try/catch workaround |
| `csharp/SingleAgent.cs` | 2026-03-11 | Remove NPU try/catch workaround |
| `csharp/MultiAgent.cs` | 2026-03-11 | Remove NPU try/catch workaround |
| `csharp/RagPipeline.cs` | 2026-03-11 | Remove NPU try/catch workaround |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Remove NPU try/catch workaround |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Cross-platform .csproj example |
| `AGENTS.md` | 2026-03-11 | Update C# packages and TFM detail dem |
| `CHANGELOG.md` | 2026-03-11 | Dis file |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->