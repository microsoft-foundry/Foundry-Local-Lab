# Validation report: SDK and content refresh

## Scope and summary

This report covers the English-source Foundry Local model, SDK and API refresh. It is not a complete workshop, security, issue or pull request audit. Results below distinguish an observed run from a syntax check, build or untested track.

- Updated the Python, JavaScript and C# SDK examples and English guidance; generated translations were not edited.
- On Windows x64, several Python examples ran with a cached small model. The evaluation run failed on one unexpected judge response, and the final tool-calling answer was inaccurate despite a successful tool call.
- Python regression tests and JavaScript mock-based tool-call tests passed. The main C# project could not restore its declared Agent Framework version, and strict builds of all three C# projects failed.
- macOS, Windows ARM64/NPU, custom-model conversion, all default-model runs and the full Zava UI pipeline remain unverified.

## Test environment

The observed live runs used Windows x64 on an Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 and the Python SDK 2.5.0. Python Agent Framework was `1.0.0b261106`, and the OpenAI Python SDK was 2.54.0. The installed workshop manifest permits a range of versions; these are the versions actually tested.

The Python SDK 2.3.1 wheel, the manifest's minimum, declares the audio imports used by the Whisper sample. That static check does not establish that the sample runs with this older version.

JavaScript checks used Node.js 24.24.0, Foundry Local JavaScript SDK 1.2.4 and OpenAI JavaScript SDK 4.104.0. The isolated SDK installation lacked native binaries, so these checks did not establish that the JavaScript manager starts or performs inference. C# build checks used .NET SDK 10.0.405.

For live Python chat tests, the model alias and cache were overridden in memory to use the cached `qwen2.5-0.5b` CPU variant. The sample files still default to their documented aliases. Whisper tests used `whisper-tiny`, not the sample's default `whisper-medium`.

## Results by part and track

| Part | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI version, catalogue and model-information commands observed on Windows. The default interactive model run was not rechecked. | Same CLI. | Same CLI. |
| 2–3: SDK and chat | SDK manager, model loading, dynamically discovered endpoint and streamed chat ran with the cached small model. | Imports, installed SDK declarations and syntax checked; native initialisation and inference unverified. | Main project restore blocked; no current SDK chat run. |
| 4: RAG | Sample ran with the cached small model. Output quality was not systematically scored. | Syntax checked; inference unverified. | Main project restore blocked. |
| 5–6: Agents | Single-agent and multi-agent samples ran with the cached small model. Agent Framework complete and streamed responses were observed; a two-turn session recalled the name supplied in the first turn. | Syntax checked; inference unverified. | Main project restore blocked. |
| 7: Zava capstone | Full API pipeline not run end to end. Writer stream cleanup has a focused regression test. | CLI and HTTP pipeline not run end to end. | Console project built without warnings-as-errors; pipeline not run. |
| 8: Evaluation | With the cached small model, the run stopped when the judge returned a JSON number where the sample expected an object. Default-model behaviour and scorecards are unverified. | Syntax checked; evaluation and scorecard unverified. | Main project restore blocked. |
| 9: Whisper | `whisper-tiny` transcribed short audio and, with 30-second chunking, a longer recording through its final sentence. Complete accuracy and default-model behaviour are unverified. | Syntax checked; transcription and long-audio parity unverified. | Main project restore blocked; transcription unverified. |
| 10: Custom models | Qwen3 conversion, registration and inference were not run. | Custom-model inference not run. | Custom-model inference not run. |
| 11: Tool calling | The cached model requested `get_weather`; its final answer incorrectly claimed an error. | Two mock-based tests cover the tool-result conversation and a direct answer; live inference unverified. | Main project restore blocked; live tool calls unverified. |
| 12: Web UI | Full UI and feedback loop not run. The documented revision-path streaming limitation remains. | Full UI and feedback loop not run. | Web project built without warnings-as-errors; full UI and feedback loop not run. |

Part 13 and the remaining unmodified workshop content were outside this focused refresh review. A status of “not run” is not a passing result.

## Checks and limitations

| Check | Result |
|---|---|
| `python -m unittest discover -s python/tests -v` | Five focused Python tests passed, including long-WAV chunking and writer stream cleanup. |
| Python compilation | All 16 Python sample, test and FastAPI files compiled using isolated, short output paths. |
| `node --test` on the tool-call test | Two tests passed against an isolated dependency installation; the API responses were mocked. |
| `node --check` | JavaScript sample and capstone modules passed syntax checks. |
| `dotnet build --no-restore -warnaserror` | All three C# projects failed. The main project reported `NU1102` and `NU1902`; both capstone projects reported `NU1902`. The declared main-project Agent Framework 1.29.0 was unavailable from the configured package source. |
| Normal C# builds | The capstone console and web projects built. A session-local compatibility copy of the main project built with the Part 2 catalogue, Part 5 conversation and Part 6 headline snippets using Agent Framework 1.28.0; this does not validate the declared 1.29.0 dependency. |
| Ruff | Nine findings remain in pre-existing evaluation and capstone code. |
| Documentation | Changed Markdown files were checked for relative paths, local heading anchors, paired code fences and whitespace. External links and every code snippet were not exhaustively tested. |
| Generated assets | No translated files, model assets or generated audio were included in the refresh commits. |

The first unchunked Python Whisper request truncated a 34.9-second recording. With chunking, a 251.8-second recording reached its final sentence. This is evidence of improved coverage, not a complete transcription-quality or cross-language parity test. JavaScript and C# chunkers assume a 44-byte WAV header; the Python sample uses the standard `wave` parser.

The reviewed labs use the existing workshop structure and add targeted explanations and caveats, but the complete beginner-writing checklist—including progressive code examples and section introductions—is not satisfied uniformly. Additional pedagogical review is needed before claiming full style compliance.

## Security review

A private, focused review examined the refresh and relevant repository boundaries. It did not establish a refresh-specific exploitable issue. Cached dependency advisories and unresolved build checks need further assessment; a full dependency audit and dedicated full-history secrets scan were not completed.

## References

- [Foundry Local SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local native audio guidance](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local custom-model compilation guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Recommended next steps

1. Restore and build the exact C# dependency set from an available approved source, then resolve or privately assess the strict-build advisory warnings.
2. Run each default-model sample and all Zava backends on Windows and macOS, including streaming, revisions, evaluation, transcription and tool-call result quality. Record the model variant and hardware.
3. Validate the Qwen3 conversion and registration path end to end, or replace it with a verified current recipe.
4. Recheck historical known issues on their relevant hardware. Complete the separate issue, pull request and private security workstreams before claiming repository-wide validation.
