# Validation report: SDK and content refresh

## Scope and summary

This report covers the English-source Foundry Local workshop, samples and deployment resources. It records the checks completed and the areas that could not be validated. Generated translations are excluded.

- Updated the Python, JavaScript and C# SDK examples and English guidance; generated translations were not edited.
- On Windows x64, several Python examples ran with a cached small model. The evaluation run scored seven cases before rejecting another unexpected judge response; the final tool-calling answer was inaccurate despite a successful tool call.
- Python regression tests and JavaScript mock-based tool-call tests passed. All three C# projects passed strict builds after selecting Agent Framework 1.28.0 for the main project. Isolated JavaScript runs exercised the SDK, tool calling and a bounded Zava pipeline with a cached model.
- macOS, Windows ARM64/NPU, custom-model conversion, all default-model runs and the full Zava UI pipeline remain unverified.

## Test environment

The observed live runs used Windows x64 on an Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 and the Python SDK 2.5.0. Python Agent Framework was `1.0.0b261106`, and the OpenAI Python SDK was 2.54.0. The installed workshop manifest permits a range of versions; these are the versions actually tested.

The Python SDK 2.3.1 wheel, the manifest's minimum, declares the audio imports used by the Whisper sample. That static check does not establish that the sample runs with this older version.

JavaScript checks used Node.js 24.24.0 and OpenAI JavaScript SDK 4.104.0. Initial runs used Foundry Local JavaScript SDK 1.2.4. Later cache-only checks used SDK 2.5.0 with ONNX Runtime 1.32.0 and ONNX Runtime GenAI 0.20.0 restored separately in session scratch. C# build checks used .NET SDK 10.0.405.

For live Python chat tests, the model alias and cache were overridden in memory to use the cached `qwen2.5-0.5b` CPU variant. The sample files still default to their documented aliases. Whisper tests used `whisper-tiny`, not the sample's default `whisper-medium`.

The C# live runs used a session-local copy of the main project with the same dependencies as the workshop project. That copy used cached `qwen2.5-0.5b` or `whisper-tiny` CPU models, skipped execution-provider downloads and failed rather than downloading a missing model. They do not validate the default aliases or the unmodified startup configuration.

On that copy, `dotnet run --no-build --project <copy> -- <command>` exited successfully for `chat`, `rag`, `agent`, `multi`, `toolcall` and `whisper` (with `samples/audio/zava-customer-inquiry.wav` passed explicitly). The `eval` command stopped on invalid judge JSON after six results. Successful process exits do not establish answer quality.

The C# capstone console was also exercised in a session-local copy with the cached small model, downloads and retries disabled, and shorter prompts and token limits. The pipeline completed, but the article was truncated and contained inaccurate claims. The copy was built without SourceLink metadata because it was outside a Git checkout; the actual project had already passed a strict build.

The JavaScript live runs used isolated copies and a local copy of `qwen2.5-0.5b`. For the capstone, the copies substituted that CPU model for the default alias, required an already cached model, disabled downloads and retries, and shortened prompts and token limits. The web copy also used an ephemeral loopback port. The bounded CLI pipeline was repeated with SDK 2.5.0. These runs do not establish default-model behaviour, the complete feedback loop or full answer quality.

## Inventory

The inventory covers tracked English-source files and identifies focused tests, not comprehensive test coverage. Last-commit dates refer to this branch. Generated translations and translated images are excluded.

| Path | Type | Language/runtime | Dependencies file | Tests | Last commit |
|---|---|---|---|---|---|
| `.gitignore` | Config | Various | — | N/A | 2026-03-10 |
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
| `csharp/csharp.csproj` | Config | .NET | `csharp/csharp.csproj` | No | 2026-12-13 |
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
| `javascript/package.json` | Config | Node.js | `javascript/package.json` | No | 2026-12-13 |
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
| `package.json` | Config | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Sample | Python | `python/requirements.txt` | Focused | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-rag.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local-whisper.py` | Sample | Python | `python/requirements.txt` | Focused | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/foundry-local.py` | Sample | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/requirements.txt` | Config | Python | `python/requirements.txt` | No | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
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

No `.github/` directory, repository CI workflow, Dependabot configuration, CodeQL workflow, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` or `CONTRIBUTING.md` was found in the checkout. Repository settings and organisation-level security features were not verified.

## Lab-to-code map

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

Part 12 shares the files under `zava-creative-writer-local/ui/`. Part 9 uses `samples/audio/`. Parts 1, 10 and 13 do not have a dedicated sample file in each language. The mapped files exist; this check does not establish that every snippet was executed.

## Results by part and track

| Part | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI version, catalogue and model-information commands observed on Windows. The default interactive model run was not rechecked. | Same CLI. | Same CLI. |
| 2–3: SDK and chat | SDK manager, model loading, dynamically discovered endpoint and streamed chat ran with the cached small model. | A cache-only copy of the SDK 2.5.0 native chat sample streamed a response. The default alias was not tested and the response contained factual errors. | Cached-model validation copy streamed a response and exited successfully. |
| 4: RAG | Sample ran with the cached small model. Output quality was not systematically scored. | A bounded SDK 2.5.0 copy ran with the cached model, but included installation details absent from the retrieved context. | Cached-model validation copy ran; its response included inaccurate claims, so grounding quality is not established. |
| 5–6: Agents | Single-agent and multi-agent samples ran with the cached small model. Agent Framework complete and streamed responses were observed; a two-turn session recalled the name supplied in the first turn. | Bounded SDK 2.5.0 copies completed single-agent and multi-agent calls with the cached model; the multi-agent output was truncated. | Agent Framework complete and streaming calls and the multi-agent workflow completed with the cached-model validation copy. Output quality was not systematically scored. |
| 7: Zava capstone | Mocked agent tests cover acceptance and two revision passes. Full live API pipeline not run. | A bounded cached-model CLI copy completed research, product lookup, writing and editing with SDK 2.5.0. Default settings and revisions were not exercised. | A bounded cached-model console copy completed the pipeline. Its article was truncated and contained inaccuracies; default settings and revisions remain unverified. |
| 8: Evaluation | With the cached small model, seven judge results were processed before an invalid response stopped the run. Default-model behaviour and complete scorecards are unverified. | A bounded SDK 2.5.0 copy processed one judge result before invalid JSON stopped the run; mocked judge tests passed. No complete scorecard was produced. | A compatibility harness passed 12 judge-parser cases. The cached-model validation copy processed six judge results before an invalid response stopped the run; no complete scorecard was produced. |
| 9: Whisper | A cache-only validation copy using `whisper-tiny` returned text for all six WAVs with 30-second chunking. Transcripts misrecognised some product names; full accuracy and default-model behaviour are unverified. | A cache-only SDK 2.5.0 validation copy using `whisper-tiny` returned text for all six WAVs with the corrected chunker. Transcripts contained recognition errors; full accuracy and default-model behaviour remain unverified. | A cache-only validation copy using `whisper-tiny` returned text for all six WAVs with the corrected chunker. Transcripts contained recognition errors; full accuracy and default-model behaviour remain unverified. |
| 10: Custom models | Qwen3 conversion, registration and inference were not run. | Custom-model inference not run. | Custom-model inference not run. |
| 11: Tool calling | The cached model requested `get_weather`; its final answer incorrectly claimed an error. | Mock-based tests cover the tool-result conversation and a direct answer. A cached-model SDK 2.5.0 run requested `get_weather`, but its final answer incorrectly claimed an error. | The validation copy requested `get_weather`, but its final answer incorrectly claimed an error. |
| 12: Web UI | A FastAPI test client served the shared UI and processed two mocked revisions as valid NDJSON. Live model inference and browser behaviour were not checked. | A bounded web copy streamed pipeline and partial-writer events. After correcting the UI path, `/` and `/app.js` returned the matching shared files. Browser behaviour and evaluator retries were not checked. | Web project passed a strict build; full UI and feedback loop not run. |

Part 13 and the remaining unmodified workshop content were outside this focused refresh review. A status of “not run” is not a passing result.

## Checks and limitations

| Check | Result |
|---|---|
| `python -m unittest discover -s python/tests -v` | Thirteen focused Python tests passed, including audio-generator error handling, judge parsing, long-WAV chunking, writer stream cleanup and orchestrator revision framing. |
| Capstone editor regression checks | Two Python tests, two JavaScript tests and a C# harness cover accepted, revised and malformed editor decisions. The Python and JavaScript tests also cover error events on the initial and revision paths. Both C# capstone projects built with warnings as errors. |
| WAV chunking regression checks | Nine configured cross-track tests passed, including the six checked-in WAV headers, canonical and padded chunks, byte-for-byte PCM preservation and malformed-input rejection in JavaScript and C#. The JavaScript-only run passed four tests and skipped five cross-track cases when harnesses were not configured. |
| Python compilation | All 20 tracked English-source Python files compiled using isolated, short output paths. |
| Python web smoke check | With mocked agents, a FastAPI test client returned the matching shared UI files and 30 valid NDJSON records for an article request with two revisions. This did not exercise a live model or browser. |
| `node --test` on the tool-call and evaluation tests | Four tests passed against an isolated SDK 2.5.0 installation; the API responses were mocked. |
| JavaScript dependency checks | Scratch installs of both JavaScript manifests resolved SDK 2.5.0 and their declared dependency constraints. Advisory queries for both resolved graphs reported no findings; advisory-source completeness is unknown. No repository lockfiles were generated. |
| `node --check` | All 18 JavaScript files passed syntax checks. After restoring the matching native payload into scratch, an isolated SDK probe and selected cached-model runs started successfully. |
| JavaScript web smoke check | An isolated copy started with `node --no-warnings server.mjs` and a cached model. A bounded `POST /api/article` returned 200 with pipeline and partial-writer events. After the path fix, `GET /` and `GET /app.js` returned 200 and matched the shared UI files; the POST was not repeated. |
| `dotnet build -warnaserror` | Both capstone projects restored and built after a build-dependency update. The main project restored and built with Agent Framework 1.28.0 and OpenAI 2.15.0. Version 1.29.0 had been selected as the latest stable release but was unavailable from the configured source (`NU1102`); its runtime behaviour was not verified. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | The command reported no vulnerable packages given the current sources. This does not establish that the sources contain a complete advisory database. |
| Main-project compatibility build | A session-local copy built with the Part 2 catalogue, Part 5 conversation and Part 6 headline snippets using Agent Framework 1.28.0. A separate harness passed 12 judge-parser cases against this copy. |
| C# no-RID check | On Windows x64, a session-local project copy with the `RuntimeIdentifier` property removed built with warnings as errors. It then ran cached-model chat with SDK 2.5.0; ARM64 and macOS remain unverified. |
| Ruff | The Python samples, tests, audio generator and capstone API passed `ruff check` after resolving nine findings. |
| Documentation | A check of Markdown and HTML local links, image references and local anchors found no failures among 136 references. After fixing the platform link, 58 public URLs and their referenced anchors responded successfully. Nine local examples, three XML namespace identifiers and one package-service URL were excluded. The check does not cover every Markdown link format or execute every snippet. |
| Image and audio assets | All 18 tracked images parsed as SVG or passed PNG CRC and image-stream checks. All six tracked WAV files had readable headers. A Windows scratch run generated six WAV files with pyttsx3 2.99; the updated script separately generated and checked one short WAV and correctly skipped it on a second run. |
| Mermaid CLI | A scratch installation of the root manifest with scripts disabled rendered a small test diagram to SVG using an existing local Edge browser. The repository has no tracked `.mmd` source files. |
| Generated assets | No translated files, model assets or generated audio were included in the refresh commits. |
| NPU validation script | `tests/validate-npu-workaround.tests.ps1` passed with simulated success and failure cases in Windows PowerShell and PowerShell 7. On Windows x64, the real preflight stopped at `NU1102` before running samples; NPU execution was not established. |

The first unchunked Python Whisper request truncated a 34.9-second recording. With chunking, a 251.8-second recording reached its final sentence. All three tracks returned text for all six bundled recordings using cache-only `whisper-tiny` validation copies. This is evidence of improved coverage, not a complete transcription-quality or cross-language parity test. JavaScript and C# now locate RIFF format and data chunks; Python uses the standard `wave` parser.

For the six-file checks, the commands were `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` and `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. The copies used the bundled WAV directory and cached CPU model, and refused model downloads; they did not test the default `whisper-medium` configuration. The full JavaScript test discovery run was blocked by missing checkout dependencies in two other tests; the targeted WAV and editor tests passed.

The evaluation samples now accept a bare JSON score or an explicitly identifiable score in non-JSON text, and report when reasoning is missing. Other invalid judge responses stop the run instead of generating a default score. The reviewed labs use the existing workshop structure and add targeted explanations and caveats, but the complete beginner-writing checklist—including progressive code examples and section introductions—is not satisfied uniformly. Additional pedagogical review is needed before claiming full style compliance.

## Issue and pull request status

The read-only query on 2026-12-13 returned three open issues, no open pull requests and no issues closed in the previous 90 days. All three open issues had no labels or assignees; #7 had no activity for more than 60 days. Recommendations below are not GitHub actions.

| Issue | Part / language | Category | Severity | Status | Duplicate / upstream | Recommended action |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API change | High | Confirmed against `origin/main`: the reported 0.x dependency and imports remain. The refresh branch migrates the samples. | — | Review the migration before deciding whether to close. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installation / Windows ARM64 | Hardware / installer | High | Original install failure not reproduced on ARM64. The reported release asset returned HTTP 200 on a HEAD request. | Related to #30; underlying equivalence unconfirmed. | Ask for a fresh ARM64 install result before disposition. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installation / Windows x64 | Installer | High | Original screenshot shows a 404. The reported release asset returned HTTP 200 on a HEAD request; a fresh installation was not attempted. | Related to #29; architecture differs. | Ask for a fresh x64 install result before disposition. |

| PR | Title | Type | CI | Conflicts | Risk | Recommended action |
|---|---|---|---|---|---|---|
| — | No open pull requests returned | — | — | — | — | No action. |

No labels, comments, closures, merges or other issue/PR actions were performed. The issue statuses above are a snapshot, not an exhaustive reproduction.

## Content and validation findings

| ID | Area | Finding | Category | Severity | Decision / evidence | Linked issue |
|---|---|---|---|---|---|---|
| C1 | Part 8 / all tracks | Judge output could crash Python or silently produce a default score. | Broken sample | Medium | Fixed parsing and added focused Python and JavaScript tests. A small-model run still stopped on another invalid response, as intended; complete scorecards remain unverified. | — |
| C2 | Part 10 | The linked Olive recipes repository returned HTTP 404. | Broken link | Low | Replaced the link with reachable Olive documentation; the current Microsoft Learn guide still links to the unavailable repository. An upstream report is a candidate, not filed. | — |
| C3 | NPU validation script | The script used a hard-coded local checkout path and asserted historical device, version and execution results. | Script | Medium | Fixed the paths and reporting, added a build preflight, and labelled log indicators as inconclusive. The actual NPU run remains blocked. | — |
| C4 | C# / main project | Agent Framework 1.29.0 was unavailable from the configured package source. | Dependency availability | High | Selected stable 1.28.0; the actual project restored and built, and a cached-model copy exercised the Agent Framework complete and streaming calls. Later releases and default-model runs remain unverified. | — |
| C5 | JavaScript / all samples and capstone | Script-disabled SDK installations did not contain their complete native runtime payloads. | Environment / SDK installation | High | Restored matching native payloads separately in scratch; SDK 2.5.0 startup and selected cached-model runs succeeded. The default installation and remaining samples remain unverified. | — |
| C6 | Installation / Windows | Installer 404s were reported for ARM64 and x64. | Model / runtime installation | High | Both historical asset URLs returned HTTP 200 to HEAD; package installation and ARM64 execution were not retested. | #29, #30 |
| C7 | Part 12 / JavaScript | The web server resolved the shared UI beneath `src` rather than the capstone root, so static requests returned 404. | Broken app | Medium | Corrected the relative UI path; an isolated server returned the matching HTML and JavaScript files. | — |
| C8 | Part 9 / audio generator | The script reported successful completion even when a WAV file was missing or empty. | Broken script | Medium | Raised an error for missing or empty output, stopped the engine on failure and added focused tests. | — |
| C9 | Part 9 / JavaScript | A short transcription returned readable text but reported no audio duration with SDK 1.2.4 and 2.5.0. | SDK / API behaviour | Low | Compare duration metadata against the current SDK contract before considering an upstream report. | — |
| C10 | Parts 7 and 12 / Python | Revision notifications were tuples and final evaluation arrays lacked line terminators, breaking NDJSON framing; the last revision's completion events were also omitted. | Broken app | Medium | Fixed framing and final status events; focused tests cover acceptance, two revisions and the mocked HTTP response. Live inference remains unverified. | — |
| C11 | Parts 7 and 12 / all tracks | Invalid editor output was treated as acceptance, allowing an unreviewed article to appear approved. | Broken app | High | Reject invalid or unrecognised decisions in Python, JavaScript and both C# applications; the web backends emit an error. Focused offline tests cover each track. | — |
| C12 | Part 9 / JavaScript and C# | The chunkers assumed a 44-byte WAV header, but all six bundled recordings start audio data at byte 46. | Broken sample | Medium | Parse RIFF chunks and preserve PCM frames; cross-track tests compare chunk data byte for byte and cached-model validation copies transcribed all six files. | — |

Historical known issues 1–3 and 5 link to upstream reports closed as completed; those closures do not prove that the current SDK was validated on Snapdragon hardware. The current SDK 2.5.0 package includes `net8.0`, `net9.0` and `netstandard2.0` assemblies. The JavaScript Whisper issue remains unverified and has no confirmed matching issue link.

## Security review

A private, focused review examined the refresh and relevant repository boundaries. It did not establish a refresh-specific exploitable issue. A regex scan of the branch's commit patches found no matches for the tested private-key, token and connection-string patterns; binary content and unrecognised secret formats were not covered. An earlier history check covered 1,654 text blobs but skipped 611 binary blobs and two blobs over 2 MiB. Neither check replaces a dedicated full-history secrets scan.

GitHub Advisory Database queries covered 359 distinct versions from the local Python validation environment and the cached npm and NuGet dependency graphs. The results are retained privately for maintainer review. These are snapshots of resolved versions, not an audit of every version allowed by the manifests or all platform-specific dependencies. Repository security settings could not be established.

## References

- [Foundry Local SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local native audio guidance](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local custom-model compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Recommended next steps

1. Validate the main C# project's default models and consider newer Agent Framework releases after checking their release notes.
2. Run each default-model sample and all Zava backends on Windows and macOS, including streaming, revisions, evaluation, transcription and tool-call result quality. Record the model variant and hardware.
3. Validate the Qwen3 conversion and registration path end to end, or replace it with a verified current recipe.
4. Recheck historical known issues on their relevant hardware. Complete the separate issue, pull request and private security workstreams before claiming repository-wide validation.
5. Add a model-free pull request workflow on Windows and macOS that restores dependencies, compiles and lints Python, runs the focused Python and JavaScript tests, checks JavaScript syntax, and builds all three C# projects. Add a C# smoke test.

## Maintainer action list

- **Pull requests:** No open pull requests were returned by the earlier snapshot query. Review this refresh with its listed validation gaps before merging.
- **Issues:** Ask reporters of #29 and #30 to retry their respective installations. Review the #7 migration before deciding whether to close it. No closure or merge is proposed without maintainer confirmation.
- **Upstream:** The Microsoft Learn custom-model guide links to an unavailable Olive recipes repository. Report that documentation link upstream after confirming the appropriate channel; no upstream issue was filed.
- **Community health and security:** Consider the standard Microsoft `SECURITY.md` and contribution/support guidance. The repository's security settings were not established. A maintainer should verify and enable, as appropriate, Dependabot alerts and security updates, secret scanning with push protection, and CodeQL.
- **Secrets:** No dedicated full-history secret scan was available, so no conclusion about rotation can be drawn.
- **Runtimes and models:** Default-model, macOS and NPU runs remain unverified; assess newer Agent Framework versions separately.

### Draft upstream reports

The findings above do not currently classify a new repository issue as the selected action. These upstream candidates are drafts only. Confirm the right repository and reproduce the behaviour before filing.

**Custom-model documentation link**

> **Title:** Custom-model compilation guide links to unavailable Olive recipes
>
> The Foundry Local custom-model compilation guide links to an Olive recipes repository that returned HTTP 404 when checked. Please confirm the current recipe location and update the link. The workshop links to the Olive documentation as a temporary alternative.

**JavaScript audio duration metadata**

> **Title:** Clarify duration metadata returned by native audio transcription
>
> In a Windows x64 cache-only check with Foundry Local JavaScript SDK 2.5.0 and `whisper-tiny`, a short WAV returned transcription text without an observed audio duration. Please confirm whether duration metadata is expected and, if so, document how to obtain it. Reproduce with the current SDK before filing.
