# Ripoti ya validation: SDK and content refresh

## Wetin scope cover and summary

Dis report cover Foundry Local workshop wey dem write for English, samples and deployment resources. E record checks wey dem complete and areas wey dem no fit validate. Generated translations no dey inside.

- Dem update Python, JavaScript and C# SDK examples and English guidance; dem no edit generated translations.
- For Windows x64, some Python examples run with small model wey dey cache. Default-model evaluations finish both five-case scorecards for all three tracks; last Python and JavaScript tool-calling answers no correct, even though tool calls work.
- Python regression tests and JavaScript mock-based tool-call tests pass. All three C# projects pass strict builds after dem select Agent Framework 1.28.0 for the main project. Separate JavaScript runs test the SDK, tool calling and bounded Zava pipeline with model wey dey cache.
- macOS, Windows ARM64/NPU, custom-model conversion, full default-model coverage and the complete Zava UI pipeline still never get verification.

## Test environment

The live runs wey dem observe use Windows x64 for Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 and Python SDK 2.5.0. Python Agent Framework na `1.0.0b261106`, and OpenAI Python SDK na 2.54.0. The installed workshop manifest allow range of versions; na these versions dem really test.

Python SDK 2.3.1 wheel, wey be the minimum for manifest, declare the audio imports wey Whisper sample use. This static check no show say the sample go run with this older version.

JavaScript checks use Node.js 24.24.0 and OpenAI JavaScript SDK 4.104.0. First runs use Foundry Local JavaScript SDK 1.2.4. Later cache-only checks use SDK 2.5.0 with ONNX Runtime 1.32.0 and ONNX Runtime GenAI 0.20.0 wey dem restore separately for session scratch. C# build checks use .NET SDK 10.0.405.

Earlier live Python chat tests change model alias and cache for memory to use the cached `qwen2.5-0.5b` CPU variant. The sample files still use the aliases wey dem document as default. Whisper tests wey work use `whisper-tiny`, no be the sample default `whisper-medium`; dem record later attempts with default model down here.

The C# live runs use session-local copy of the main project with the same dependencies as workshop project. That copy use cached `qwen2.5-0.5b` or `whisper-tiny` CPU models, skip execution-provider downloads and fail instead of downloading model wey no dey. Dem no validate the default aliases or the startup configuration wey no change.

For that copy, `dotnet run --no-build --project <copy> -- <command>` finish successfully for `chat`, `rag`, `agent`, `multi`, `toolcall` and `whisper` (with `samples/audio/zava-customer-inquiry.wav` dem pass am directly). The `eval` command stop on invalid judge JSON after six results. Process exits wey work no prove say answers good.

The C# capstone console also get test for session-local copy with small model wey dey cache, downloads and retries off, and shorter prompts and token limits. The pipeline finish, but article cut short and get claims wey no correct. Dem build the copy without SourceLink metadata because e dey outside Git checkout; the actual project don already pass strict build.

The JavaScript live runs use separate copies and local copy of `qwen2.5-0.5b`. For capstone, the copies use that CPU model instead of default alias, require model wey don already dey cache, disable downloads and retries, and shorten prompts and token limits. The web copy also use temporary loopback port. Dem repeat the bounded CLI pipeline with SDK 2.5.0. These runs no prove how default model go behave, the full feedback loop or full answer quality.

## Inventory

The inventory cover tracked files wey dem write for English and show focused tests, no be full test coverage. Last-commit dates na for this branch. Generated translations and translated images no dey inside.

| Path | Type | Language/runtime | Dependencies file | Tests | Last commit |
|---|---|---|---|---|---|
| `.gitignore` | Configuration | Different | — | N/A | 2026-03-10 |
| `AGENTS.md` | Documentation | Markdown/text | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Documentation | Markdown/text | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Documentation | Markdown/text | — | N/A | 2026-12-13 |
| `LICENSE` | Documentation | Markdown/text | — | N/A | 2026-03-06 |
| `README.md` | Documentation | Markdown/text | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Documentation | Markdown/text | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Sample | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/BasicChat.cs` | Sample | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/MultiAgent.cs` | Sample | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/Program.cs` | Sample | .NET | `csharp/csharp.csproj` | No | 2026-03-11 |
| `csharp/RagPipeline.cs` | Sample | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/SingleAgent.cs` | Sample | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/ToolCalling.cs` | Sample | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Sample | .NET | `csharp/csharp.csproj` | Focused | 2026-12-13 |
| `csharp/csharp.csproj` | Configuration | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Resource | Image | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Resource | Image | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Resource | Image | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Resource | Image | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Resource | Image | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Resource | Image | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Resource | Image | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Resource | Image | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Resource | Image | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Sample | Node.js | `javascript/package.json` | Focused | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Sample | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Sample | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Sample | Node.js | `javascript/package.json` | Focused | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Sample | Node.js | `javascript/package.json` | Focused | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Sample | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/foundry-local.mjs` | Sample | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `javascript/package.json` | Configuration | Node.js | `javascript/package.json` | No | 2026-12-13 |
| `labs/part1-getting-started.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Lab | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Lab | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Configuration | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Sample | Python | `python/requirements.txt` | Focused | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-rag.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Sample | Python | `python/requirements.txt` | Focused | 2026-12-13 |
| `python/foundry-local-whisper.py` | Sample | Python | `python/requirements.txt` | Focused | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/requirements.txt` | Configuration | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Resource | Audio/docs | See audio README | No | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | See audio README | Focused | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Resource | Audio/docs | See audio README | No | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Resource | Audio/docs | See audio README | No | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Resource | Audio/docs | See audio README | No | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Resource | Audio/docs | See audio README | No | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Resource | Audio/docs | See audio README | No | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Resource | Audio/docs | See audio README | No | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Config | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Config | Python | `zava-creative-writer-local/src/api/requirements.txt` | No | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Config | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | No | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Config | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Focused | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Config | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Focused | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | No | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | Browser | — | No | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | Browser | — | No | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | Browser | — | No | 2026-03-11 |

No `.github/` directory, repository CI workflow, Dependabot configuration, CodeQL workflow, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` or `CONTRIBUTING.md` was found in the checkout. Dem no verify repository settings and security features wey dey for organisation level.

## Map wey show lab to code

| Part | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI exercises | CLI exercises | CLI exercises |
| 2–3: SDK and chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Single agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Multi-agent | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava capstone | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluation | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Custom models | Lab commands and inline examples | Lab commands and inline examples | Lab commands and inline examples |
| 11: Tool calling | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Web UI | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Wrap-up | Summary | Summary | Summary |

Part 12 dey share the files wey dey inside `zava-creative-writer-local/ui/`. Part 9 dey use `samples/audio/`. Parts 1, 10 and 13 no get sample file wey dem dedicate for each language. The mapped files dey, but this check no show say dem run every snippet.

## Results by part and track

| Part | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | We check CLI version, catalogue and model-information commands for Windows. We no check the default interactive model run again. | Same CLI. | Same CLI. |
| 2–3: SDK and chat | SDK manager, model loading, endpoint wey dem discover dynamically and streamed chat run with the cached small model. | A cache-only copy of the SDK 2.5.0 native chat sample stream one response. Dem no test the default alias for that run, and the response get factual errors. | The default chat sample run well after provider setup. |
| 4: RAG | Sample run with the cached small model. Dem no score output quality systematically. | A bounded SDK 2.5.0 copy run with the cached model, but e include installation details wey no dey for the retrieved context. | The default RAG sample run after provider setup; dem no score grounding quality systematically. |
| 5–6: Agents | Single-agent and multi-agent samples run with the cached small model. Dem observe complete and streamed Agent Framework responses; one two-turn session remember the name wey dem give am for the first turn. | Bounded SDK 2.5.0 copies finish single-agent and multi-agent calls with the cached model; dem truncate the multi-agent output. | The default single-agent and multi-agent samples finish after provider setup; dem no score output quality systematically. |
| 7: Zava capstone | Mocked agent tests cover acceptance and two revision passes. Dem no run the full live API pipeline. | One bounded cached-model CLI copy finish research, product lookup, writing and editing with SDK 2.5.0. Dem no try default settings and revisions. | One bounded cached-model console copy finish the pipeline. Dem truncate the article and e contain wrong details; default settings and revisions still never verify. |
| 8: Evaluation | The default model finish both five-case scorecards. One earlier small-model run stop after seven results because judge output no valid. | The default model finish both five-case scorecards. One previous bounded small-model run stop after one result because judge output no valid. | After provider setup work, the default model finish both five-case scorecards. One previous cached-model run stop after six results because judge output no valid. |
| 9: Whisper | The default `whisper-medium` sample return text for all six WAVs with chunking, but the long transcript miss some parts. Dem no assess full transcript accuracy. | The default `whisper-medium` sample return text for all six WAVs with chunking, but the long transcript miss some parts. Dem no assess full transcript accuracy. | One CPU-selected `whisper-medium` validation copy transcribe all six files for the comparison wey dey below. The default CUDA variant load, but transcription fail for the first file because runtime dependencies no dey available. |
| 10: Custom models | Dem no run Qwen3 conversion, registration and inference. | Dem no run custom-model inference. | Dem no run custom-model inference. |
| 11: Tool calling | The cached model request `get_weather`; e final answer wrongly claim say error happen. | Mock-based tests cover the tool-result conversation and one direct answer. One cached-model SDK 2.5.0 run request `get_weather`, but e final answer wrongly claim say error happen. | The validation copy request `get_weather`, but e final answer wrongly claim say error happen. |
| 12: Web UI | One default FastAPI run stream valid NDJSON and writer text for Edge, but e no reach the editor within ten minutes. | One default web run stream valid NDJSON and writer text for Edge, but e no reach the editor within ten minutes. | One default web run stream valid NDJSON for Edge and reach one revision wey the editor request. The next editor response no valid and the UI show error; even so, all badges remain `done`. Dem no verify say e finish successfully. |

Part 13 and the remaining workshop content wey dem no modify no dey inside this focused refresh review. Status of “not run” no mean say na passing result.

### Extra checks with default model

Dem run these checks for Windows x64 with model and execution-provider downloads enabled. This no show results for other platforms or hardware.

| Area | Result wey dem observe |
|---|---|
| Python chat and RAG | The documented `phi-3.5-mini` chat and RAG samples produce responses. Chat output wey dem redirect first fail because of Windows console encoding; setting `PYTHONUTF8=1` make chat finish. Dem no assess RAG response quality systematically. |
| Python tool calling | The default `qwen2.5-0.5b` sample request the weather tool but give wrong final answer. One session-local copy wey change only the prompt request the population tool and return 8.8 million. Redirected output need UTF-8. |
| Python tool calling / Qwen3 | Copies wey use `qwen3-0.6b` for memory request the weather and population tools for their own prompts. At first, both return empty final answers. One later weather run with the updated sample show the tool result and exit with one clear empty-answer error. |
| Python tool calling / Phi-4-mini | Copy we keep for inside memory using `phi-4-mini` download and load the model, but e return JSON function request as plain text directly instead of structured tool call. Dem no run the tool. |
| Python agent and FastAPI | The first default starts fail after catalogue transport errors, and report say dem no find the selected model. This no prove say the aliases no dey. One later FastAPI retry load the default model and serve the shared UI for headless Edge. The article request return HTTP 200 and 789 valid NDJSON records, including writer text wey stream; researcher and marketing badges reach `done`, while writer remain `running` and editor `waiting`. The request no finish within ten minutes, so dem no verify the evaluator feedback loop. |
| Python Whisper | The first default `whisper-medium` run fail after catalogue transport errors. One later retry with guard download the model, return text for all six WAVs and finish successfully; dem split the longest file into nine chunks, but plenty parts no dey for the output. Dem no assess full transcript accuracy. |
| Python evaluation | After dem stop the first run because memory no plenty, one run with guard using the default `phi-3.5-mini` CPU model finish both five-case scorecards. Baseline combined score na 0.95 and specialised na 0.97; the model judge give all ten answers score 5/5. These automatic scores no prove say the answers good. |
| JavaScript chat | The default `phi-3.5-mini` model download and load, but native generation fail as e try allocate key-value cache for the model 131,072-token context. One retry with smaller output limit produce answer, but dem stop am before dem confirm e don finish because checks wey dey run at the same time nearly use all the available memory. Dem stop another retry with guard when free memory drop below the safety threshold. Dem no verify say the limit solve am. |
| JavaScript evaluation | The default `phi-3.5-mini` model finish both five-case scorecards. Baseline combined score na 0.95 and specialised na 0.97; the model judge give all ten answers score 5/5. These automatic scores no prove say the answers good. |
| JavaScript tool calling | The default `qwen2.5-0.5b` sample ask for the weather tool and show the result wey e simulate, but the final answer wrongly claim say error happen. |
| JavaScript tool calling / Qwen3 | One separate copy wey change only the alias to `qwen3-0.6b` ask for the weather tool and show the result, then e stop with the new explicit empty-answer error. |
| JavaScript tool calling / Phi-4-mini | One separate copy wey change only the alias to `phi-4-mini` dem stop am after the model download no finish within eight minutes. Dem no test tool calling. |
| JavaScript Whisper | The default sample use `openai-whisper-medium-generic-cpu:4`, return text for all six WAVs and finish successfully. Dem split the longest recording into nine chunks; some parts no dey for the output, and dem no assess full transcript accuracy. |
| JavaScript web | The default backend first fail after catalogue transport errors; one retry load the default CPU model and serve the shared UI for headless Edge. The article request return HTTP 200 and 724 valid NDJSON records, including writer text wey stream; researcher and marketing badges reach `done`, while writer remain `running` and editor `waiting`. The request no finish within ten minutes, so dem no verify the evaluator feedback loop. |
| C# chat, RAG and agents | The first chat setup fail when the SDK choose TensorRT RTX model after CUDA provider download fail. After provider setup succeed, the unchanged `chat`, `rag`, `agent` and `multi` commands finish with `phi-3.5-mini-instruct-trtrtx-gpu:2`. Dem no score output quality systematically. |
| C# web | The first run choose TensorRT RTX variant after CUDA provider download fail; model loading fail because the CUDA library no dey. One later retry finish provider setup and serve the UI for headless Edge. The article request return HTTP 200 and 3,016 valid NDJSON records. The editor ask for revision, wey make research and writing run again, but the next editor response no valid and the UI show error while all four badges still dey `done`. |
| C# tool calling | For one later run, execution-provider setup report say e succeed and the default `qwen2.5-0.5b` download, but the selected OpenVINO NPU variant no load because one experimental ONNX Runtime function no dey available. Dem no reach the tool call and final answer. |
| C# evaluation | After execution-provider setup report say e succeed, the default `phi-3.5-mini-instruct-trtrtx-gpu:2` model finish both five-case scorecards. Baseline combined score na 0.93 and specialised na 0.94; the model judge give all ten answers score 5/5. These automatic scores no prove say the answers good. |
| C# Whisper | The default `whisper-medium` download and `openai-whisper-medium-cuda-gpu:3` load succeed after provider setup. Transcription fail for the first WAV: the runtime report say `nvrtc64_120_0.dll` no dey, and report cuDNN Flash Attention graph error. |
| Part 10 builder | `onnxruntime-genai` 0.20.0 install, but builder help fail because `onnx_ir` no dey. As dem try install builder prerequisites from the package source wey dem configure, TLS timeouts and package integrity mismatch happen. One next retry fail the integrity check again; dem no bypass am. Dem fit reach the Hugging Face model configuration, but dem no run conversion, cache registration or inference. |

### Part 9 long-audio follow-up

The first default Python and JavaScript runs both leave out plenty parts from `zava-full-project-walkthrough.wav` even though dem print the final sentence. One separate check with Python SDK 2.5.0 and a limit use the same `openai-whisper-medium-generic-cpu:4` model variant and English option for the recording segment from 30–60 seconds. E return only `the`. When dem divide that same interval into two 15-second requests, e return much more of the wording wey dey inside the generator reference text. This one segment no prove say any chunk size reliable.

Before one later A/B run, the comparison define **ordered word recall** as the longest common subsequence of lowercase ASCII alphanumeric word tokens divided by the number of reference tokens inside `samples/audio/generate_samples.py`. E ignore case and punctuation, but e no standardise spoken numbers or product names; e measure word overlap, no be meaning or factual accuracy. To change am to 15 seconds, the unweighted mean for the six files had to improve by at least 0.05 for each completed track, and no file fit drop by more than 0.02. These na practical checks, no be statistical guarantees.

The session-local copies of the Python, JavaScript and C# samples process the six WAVs wey dey checked-in on Windows x64 with SDK 2.5.0, English and `openai-whisper-medium-generic-cpu:4`, once with 30-second chunks and once with 15-second chunks. The copies use model cache wey dey inside the session; C# choose the CPU variant directly and skip provider downloads. The C 15-second batch reach the last file before the five-minute guard stop am; the file finish separately for new session with the same model and chunk size. The rounded recall scores na the same for all three tracks:

| Recording | 30 seconds | 15 seconds |
|---|---:|---:|
| Customer inquiry | 1.000 | 1.000 |
| Full project walkthrough | 0.717 | 0.752 |
| Product review | 0.926 | 0.543 |
| Project planning | 0.876 | 0.570 |
| Support call | 0.988 | 0.988 |
| Workshop setup | 0.940 | 0.933 |
| **Unweighted mean** | **0.908** | **0.798** |

The shorter chunks improve the long file score but reduce am plenty for two other files, so the predeclared check fail and the samples keep 30-second chunks. These na single runs for each setting on one CPU variant, with the C# final file run separately; dem no prove general parity, accuracy or the reason why parts dey missing. Check the complete transcripts against the recordings.

### Part 8 repeat comparison

One extra evaluation with the unchanged default model run one after another for each track on the same Windows x64 machine, with the same dataset, prompt variants, SDK versions and model variants as the completed runs above. Python and JavaScript use `Phi-3.5-mini-instruct-generic-cpu:2`; C# use `phi-3.5-mini-instruct-trtrtx-gpu:2`. All three repeat runs finish.

Before the repeat runs, this check set practical screening limits for the scores wey show, after rounding: maximum absolute difference of 0.05 for combined scores, 0.10 for each rule score, and one point for each 1–5 judge score. The combined limit na a five-percentage-point check; the rule limit allow small change for discrete keyword coverage, while the judge limit allow one step for ordinal scores. These na choices for comparison, no be limits proven by statistics or guarantees of quality.

| Track | Baseline combined: first → repeat | Specialised combined: first → repeat | Comparison for each case |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | All ten rule scores, judge scores, keyword fractions and length/checks for forbidden terms no change. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | All ten rule scores, judge scores, keyword fractions and length/checks for forbidden terms no change. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Seven out of ten rule scores change; three pass the 0.10 case limit. All ten judge scores still remain 5/5, and length checks no change. One check for forbidden terms change from fail to pass. |

For C#, the rule scores wey change na baseline cases 2: 0.87 → 1.00, 3: 0.93 → 0.87 and 4: 0.87 → 1.00; specialised cases 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 and 4: 0.67 → 0.93. The forbidden-term change happen for specialised case 4. All combined-score changes dey within the 0.05 check; C# variation for each case pass the rule-score check even though the overall score no. The samples no set overall pass limit for each case.

These na wetin two runs show for each track, no be proof say results go repeat generally or say facts correct. Same scores wey show no prove say model responses na the same.

## Checks and limitations

| Check | Result |
|---|---|
| `python -m unittest discover -s python/tests -v` | Fifteen focused Python tests pass, including output for tool results and handling of empty answers, audio-generator error handling, judge parsing, long-WAV chunking, writer stream cleanup and orchestrator revision framing. |
| Capstone editor regression checks | Two Python tests, two JavaScript tests and one C# harness test accepted, revised and malformed editor decisions. The Python and JavaScript tests also test error events for the first and revision paths. Both C# capstone projects build with warnings treated as errors. |
| WAV chunking regression checks | Nine configured tests across tracks pass, including the six checked-in WAV headers, standard and padded chunks, PCM preservation byte for byte, and rejection of bad inputs for JavaScript and C#. The JavaScript-only run pass four tests and skip five cross-track cases when harnesses no dey configured. |
| Python compilation | All 20 tracked Python files for the English source compile using separate short output paths. |
| Python web smoke check | With mocked agents, one FastAPI test client return the matching shared UI files and 30 valid NDJSON records for an article request with two revisions. This no test live model or browser. |
| `node --test` for the tool-call and evaluation tests | Five tests pass against one separate SDK 2.5.0 installation, including the added empty-answer regression test; dem mock the API responses. |
| JavaScript dependency checks | Scratch installs for both JavaScript manifests resolve SDK 2.5.0 and the dependency limits wey dem declare. Advisory queries for both resolved graphs report no findings; e no clear whether the advisory sources complete. Dem no create repository lockfiles. |
| `node --check` | All 18 JavaScript files pass syntax checks. After dem restore the matching native payload into scratch, one separate SDK probe and selected runs with cached models start successfully. |
| JavaScript web smoke check | One separate copy start with `node --no-warnings server.mjs` and one cached model. One bounded `POST /api/article` return 200 with pipeline and partial-writer events. After the path fix, `GET /` and `GET /app.js` return 200 and match the shared UI files; dem no repeat the POST. |
| `dotnet build -warnaserror` | Both capstone projects restore and build after one update to build dependencies. The main project restore and build with Agent Framework 1.28.0 and OpenAI 2.15.0. Dem choose version 1.29.0 as the latest stable release, but e no dey available from the source wey dem configure (`NU1102`); dem no verify how e go behave when running. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Di command report say no vulnerable package dey, based on di sources wey dey now. This no prove say di sources get complete advisory database. |
| Main-project compatibility build | A copy wey dem build for one session, using di Part 2 catalogue, Part 5 conversation and Part 6 headline snippets with Agent Framework 1.28.0. One separate harness pass 12 judge-parser cases against dis copy. |
| C# no-RID check | For Windows x64, one project copy wey dem make for one session and wey get di `RuntimeIdentifier` property removed build with warnings as errors. E come run cached-model chat with SDK 2.5.0; dem never verify ARM64 and macOS. |
| Ruff | Di Python samples, tests, audio generator and capstone API pass `ruff check` after dem resolve nine findings. |
| Documentation | One check of local Markdown and HTML links, image references and local anchors no find any failure among 136 references. After dem fix di platform link, 58 public URLs and di anchors wey dem point to respond successfully. Dem no include nine local examples, three XML namespace identifiers and one package-service URL. Di check no cover every Markdown link format or run every snippet. |
| Image and audio assets | All 18 tracked images parse as SVG or pass PNG CRC and image-stream checks. All six tracked WAV files get readable headers. One Windows scratch run generate six WAV files with pyttsx3 2.99; di updated script generate and check one short WAV separately, and skip am correctly when dem run am again. |
| Mermaid CLI | One scratch installation of di root manifest with scripts disabled render one small test diagram to SVG, using one local Edge browser wey dey already. Di repository no get any tracked `.mmd` source files. |
| Generated assets | No translated files, model assets or generated audio enter di refresh commits. |
| NPU validation script | `tests/validate-npu-workaround.tests.ps1` pass with simulated success and failure cases for Windows PowerShell and PowerShell 7. For Windows x64, di real preflight stop for `NU1102` before e run samples; dem no establish NPU execution. |

Di first Python Whisper request wey no use chunks cut off one 34.9-second recording. When dem use chunks, one 251.8-second recording reach di last sentence. All three tracks return text for all six recordings wey come with am, using cache-only `whisper-tiny` validation copies. Dis show say coverage improve, but e no be complete transcription-quality or cross-language parity test. JavaScript and C# now fit find RIFF format and data chunks; Python dey use di standard `wave` parser.

For di six-file checks, di commands na `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` and `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Di copies use di bundled WAV directory and cached CPU model, and dem no allow model downloads; dem no test di default `whisper-medium` configuration. Missing checkout dependencies for two other tests block di full JavaScript test discovery run; di targeted WAV and editor tests pass.

Di evaluation samples now accept plain JSON score or score wey dem fit identify clearly inside non-JSON text, and dem report when reasoning dey missing. Other invalid judge responses stop di run instead of making default score. Di labs wey dem review use di workshop structure wey dey already and add targeted explanations and caveats, but dem no follow di full beginner-writing checklist everywhere—including progressive code examples and section introductions. Dem need more teaching-focused review before dem fit claim say dem follow di full style.

## Issue and pull request status

Di read-only query wey dem run on 2026-12-13 return three open issues, no open pull requests and no issues wey dem close during di previous 90 days. All three open issues no get labels or assignees; #7 no get activity for more than 60 days. Di recommendations below no be GitHub actions.

| Issue | Part / language | Category | Severity | Status | Duplicate / upstream | Recommended action |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API change | High | Dem confirm am against `origin/main`: di reported 0.x dependency and imports dey there still. Di refresh branch move di samples to di new version. | — | Review di migration before you decide whether to close am. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installation / Windows ARM64 | Hardware / installer | High | Dem no reproduce di original installation failure for ARM64. Di reported release asset return HTTP 200 for HEAD request. | Related to #30; dem never confirm whether di underlying things be equivalent. | Ask for new ARM64 installation result before you decide wetin to do. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installation / Windows x64 | Installer | High | Di original screenshot show 404. Di reported release asset return HTTP 200 for HEAD request; dem no try fresh installation. | Related to #29; di architecture no be di same. | Ask for new x64 installation result before you decide wetin to do. |

| PR | Title | Type | CI | Conflicts | Risk | Recommended action |
|---|---|---|---|---|---|---|
| — | No open pull requests come back | — | — | — | — | No action. |

Dem no make any label, comment, closure or merge. Di issue statuses above na one snapshot, no be full reproduction.

## Content and validation findings

| ID | Area | Finding | Category | Severity | Decision / evidence | Linked issue |
|---|---|---|---|---|---|---|
| C1 | Part 8 / all tracks | Judge output fit crash Python or quietly make default score. | Broken sample | Medium | Fix parsing and add targeted Python and JavaScript tests. Runs with default model and one repeat finish both scorecards for all three tracks; earlier runs with small model stop because judge output no valid. C# show different results from case to case for di repeat; dem never verify wider reproducibility. | — |
| C2 | Part 10 | Di Olive recipes repository wey di link point to return HTTP 404. | Broken link | Low | Dem replace di link with Olive documentation wey dey reachable; di current Microsoft Learn guide still link to di unavailable repository. One upstream report na option, dem never file am. | — |
| C3 | NPU validation script | Di script use one local checkout path wey dem hard-code, and e assert old device, version and execution results. | Script | Medium | Fix di paths and reporting, add build preflight, and mark log indicators as inconclusive. Di actual NPU run still block. | — |
| C4 | C# / main project | Agent Framework 1.29.0 no dey available from di package source wey dem configure. | Dependency availability | High | Dem choose stable 1.28.0; di actual project restore and build, and one cached-model copy try Agent Framework complete and streaming calls. Dem never verify later releases or runs with default model. | — |
| C5 | JavaScript / all samples and capstone | SDK installations wey scripts disable no include all di native runtime payloads dem need. | Environment / SDK installation | High | Dem restore di matching native payloads separately in scratch; SDK 2.5.0 start-up and selected cached-model runs work. Dem never verify di default installation or di remaining samples. | — |
| C6 | Installation / Windows | Dem report installer 404s for ARM64 and x64. | Model / runtime installation | High | Both old asset URLs return HTTP 200 to HEAD; dem no test package installation or ARM64 execution again. | #29, #30 |
| C7 | Part 12 / JavaScript | Di web server find di shared UI under `src` instead of di capstone root, so static requests return 404. | Broken app | Medium | Dem fix di relative UI path; one isolated server return di matching HTML and JavaScript files. | — |
| C8 | Part 9 / audio generator | Di script report say e finish successfully even when WAV file no dey or e empty. | Broken script | Medium | Make am raise error if output no dey or e empty, stop di engine when failure happen and add targeted tests. | — |
| C9 | Part 9 / JavaScript | One short transcription return readable text but no audio duration with SDK 1.2.4 and 2.5.0. | SDK / API behaviour | Low | Compare duration metadata with di current SDK contract before you consider upstream report. | — |
| C10 | Parts 7 and 12 / Python | Revision notifications be tuples and final evaluation arrays no get line terminators, so NDJSON framing break; dem also leave out completion events for di last revision. | Broken app | Medium | Fix framing and final status events; targeted tests cover acceptance, two revisions and di mocked HTTP response. One live run stream valid NDJSON but no reach di editor within ten minutes. | — |
| C11 | Parts 7 and 12 / all tracks | Di samples treat invalid editor output as acceptance, so unreviewed article fit look approved. | Broken app | High | Reject invalid or unrecognised decisions for Python, JavaScript and both C# applications; di web backends send error. Targeted offline tests cover each track. | — |
| C12 | Part 9 / JavaScript and C# | Di chunkers assume say WAV header always be 44 bytes, but all six bundled recordings start audio data for byte 46. | Broken sample | Medium | Parse RIFF chunks and keep PCM frames; cross-track tests compare chunk data byte by byte, and cached-model validation copies transcribe all six files. | — |
| C13 | Native JavaScript chat | Default `phi-3.5-mini` generation no fit allocate di context cache for Windows x64. | SDK / model behaviour | High | Add troubleshooting guidance; smaller output limit no prove say default run fit finish safely. Reproduce and investigate context allocation before you file upstream report. | — |
| C14 | C# / execution providers | Provider and model selection cause inference failures. | SDK / provider selection | High | Default chat and web start-up first fail after CUDA provider setup fail and dem select TensorRT RTX model; one later evaluation run succeed after provider setup. Di tool-call OpenVINO NPU version fail because one experimental runtime function no dey available. Default CUDA Whisper fail during inference because NVRTC no dey and one cuDNN error happen. One isolated CPU-version download fail across all eight candidate regions, so dem no add fallback. | — |
| C15 | Part 11 / all tracks | Di lab tell learners make dem compare di answer with tool results, but di samples no show di results wey come back. | Sample output | Medium | Print each simulated tool result before di final answer for all three tracks. Python and JavaScript output regression tests pass, di default Python run show di result, and C# pass one strict build; C# live output still never verify. | — |
| C16 | Part 11 / all tracks | Model fit return empty answer text after tool call, but di samples report say process succeed or show no useful answer. | Sample error handling | Medium | Report empty direct or after-tool answers as errors. Targeted Python and JavaScript tests cover both paths, and live Qwen3 checks try di after-tool error for both tracks. C# pass one strict build but dem never verify di live answer path. | — |
| C17 | Part 12 / shared UI | After editor fail during one C# revision, di UI show di error but all four agent badges still show `done`. | Status reporting | Medium | Add researcher-start events during revision for all tracks, and editor-start events for di C# and JavaScript revision flows. One deterministic JavaScript revision-then-error stream for Edge show di error and leave di editor badge `running`, no be `error`. Shared UI error-state handling and one passing browser regression still remain to do. | — |
| C18 | Part 9 / long audio | Default Python and JavaScript transcripts leave out plenty of passages even though dem reach di last sentence. | Model / SDK behaviour | High | One six-file, three-track CPU comparison find say 15-second chunks improve one long-file score but reduce two others plenty. Dem keep 30-second chunks and add guidance for learners; dem never verify di cause, one reliable chunking strategy or wider parity. | — |

Historical known issues 1–3 and 5 link to upstream reports wey dem close as completed; those closures no prove say dem validate di current SDK on Snapdragon hardware. Di current SDK 2.5.0 package get `net8.0`, `net9.0` and `netstandard2.0` assemblies. Dem never verify di JavaScript Whisper issue, and no confirmed matching issue link dey.

## Security review

One private, focused review check di refresh and di repository boundaries wey dey relevant. E no establish any exploitable issue wey di refresh cause. One regex scan of di branch commit patches no find matches for di private-key, token and connection-string patterns wey dem test; dem no check binary content or secret formats wey dem no recognise. One earlier history check cover 1,654 text blobs but skip 611 binary blobs and two blobs bigger than 2 MiB. Neither check replace one dedicated full-history secrets scan.

GitHub Advisory Database queries cover 359 different versions from di local Python validation environment and di cached npm and NuGet dependency graphs. Dem keep di results private for maintainer review. These na snapshots of resolved versions, no be audit of every version wey di manifests allow or all platform-specific dependencies. Dem no establish di repository security settings.

## References

- [Foundry Local SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local guide for native audio](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guide to compiling custom models for Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Wetin to do next

1. Check the main C# project default models, and consider newer Agent Framework releases after you don check their release notes.
2. Run every default-model sample and all Zava backends for Windows and macOS, including streaming, revisions, evaluation, transcription, and quality of tool-call results. Record the model variant and hardware.
3. Check the Qwen3 conversion and registration process from beginning to end, or replace am with a current recipe wey don verify.
4. Check historical known issues again on the hardware wey dem concern. Complete the separate issue, pull request, and private security workstreams before you claim say the whole repository don pass validation.
5. Add a model-free pull request workflow for Windows and macOS wey go restore dependencies, compile and lint Python, run the focused Python and JavaScript tests, check JavaScript syntax, and build all three C# projects. Add a C# smoke test.

## Maintainer action list

- **Pull requests:** The earlier snapshot no show any open pull request. The refresh don open as #31; review the validation gaps wey e list before you merge am.
- **Issues:** Ask the people wey report #29 and #30 to try their installations again. Review the #7 migration before you decide whether to close am. No closure or merge dey proposed without maintainer confirmation.
- **Upstream:** The Microsoft Learn guide for custom models links to one Olive recipes repository wey no dey available. Report the documentation link upstream after you confirm the correct channel; nobody don file upstream issue.
- **Community health and security:** Consider the standard Microsoft `SECURITY.md` and contribution/support guidance. Dem never confirm the repository security settings. A maintainer suppose check and enable, where e make sense, Dependabot alerts and security updates, secret scanning with push protection, and CodeQL.
- **Secrets:** No dedicated secret scan wey check the full history dey available, so nobody fit conclude whether secrets need rotation.
- **Runtimes and models:** Complete the default-model runs, especially native JavaScript allocation and C# provider-selection cases; dem never verify macOS and NPU runs. Assess newer Agent Framework versions separately.

### Draft upstream reports

These upstream suggestions na drafts only. Confirm the correct repository and reproduce the behaviour before you file them.

**Native JavaScript context allocation**

> **Title:** Default Phi-3.5 native chat try to allocate large context cache
>
> For Windows x64, Foundry Local JavaScript SDK 2.5.0 load `Phi-3.5-mini-instruct-generic-cpu:2`, but `ChatSession.processStreamingRequest()` e fail to allocate key-value cache for 131,072-token context. An output limit no produce any verified completed run. Abeg clarify how to limit native context allocation and whether the model-reported context length na wetin dem expect.

**C# provider-aware model selection**

> **Title:** TensorRT RTX variant select after CUDA provider setup fail
>
> For Windows x64 with Foundry Local C# SDK 2.5.0, CUDA provider download fail while other providers register. The default `phi-3.5-mini` lookup select TensorRT RTX variant, but e no load because `onnxruntime-genai-cuda.dll` no dey available. Abeg clarify how applications suppose choose a variant wey fit work after provider setup only partly succeed.

**Custom-model documentation link**

> **Title:** Custom-model compilation guide link to Olive recipes wey no dey available
>
> The Foundry Local guide for compiling custom models links to one Olive recipes repository wey return HTTP 404 when dem check am. Abeg confirm the current location of the recipe and update the link. The workshop links to the Olive documentation as temporary alternative.

**JavaScript audio duration metadata**

> **Title:** Clarify duration metadata wey native audio transcription return
>
> For one Windows x64 cache-only check with Foundry Local JavaScript SDK 2.5.0 and `whisper-tiny`, one short WAV return transcription text without any audio duration wey dem observe. Abeg confirm whether duration metadata suppose dey available and, if e suppose dey, explain how to get am. Reproduce am with the current SDK before you file issue.

**Whisper long-audio omissions**

> **Title:** Whisper medium fit leave out most of one 30-second audio request
>
> For Windows x64 with Python SDK 2.5.0 and `openai-whisper-medium-generic-cpu:4`, the 30–60 second interval from the workshop `zava-full-project-walkthrough.wav` return only `the` with the English option. Two separate 15-second requests for the same interval return much more speech. The Python and JavaScript samples wey dem never modify also leave out some parts from their full outputs. Abeg investigate the expected request length and whether this behaviour depend on the model variant or runtime. Na draft be this; nobody don file upstream issue.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->