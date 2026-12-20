# Ulat ng pagpapatunay: Pag-refresh ng SDK at nilalaman

## Saklaw at buod

Saklaw ng ulat na ito ang workshop, mga sample at mga resource sa deployment ng Foundry Local na may pinagmulang Ingles. Itinatala rito ang mga isinagawang pagsusuri at ang mga bahaging hindi napatunayan. Hindi kasama ang mga awtomatikong nabuong salin.

- Na-update ang mga halimbawa ng Python, JavaScript at C# SDK at gabay sa Ingles; hindi binago ang mga awtomatikong nabuong salin.
- Sa Windows x64, tumakbo ang ilang halimbawa ng Python gamit ang naka-cache na maliit na modelo. Nakumpleto ng mga pagsusuri sa default na modelo ang parehong limang-kasong scorecard sa tatlong track; hindi tumpak ang mga huling sagot sa pagtawag ng tool sa Python at JavaScript sa kabila ng matagumpay na mga pagtawag sa tool.
- Pumasa ang mga regression test ng Python at mga test ng pagtawag ng tool sa JavaScript na nakabatay sa mock. Pumasa ang lahat ng tatlong proyektong C# sa mahihigpit na build matapos piliin ang Agent Framework 1.28.0 para sa pangunahing proyekto. Sinubukan ng magkakahiwalay na pagpapatakbo ng JavaScript ang SDK, pagtawag ng tool at isang limitadong Zava pipeline gamit ang naka-cache na modelo.
- macOS, Windows ARM64/Hindi pa napatutunayan ang NPU, conversion ng custom na modelo, kumpletong pagsaklaw sa default na modelo at ang buong Zava UI pipeline.

## Kapaligiran ng pagsubok

Gumamit ang mga naobserbahang live run ng Windows x64 sa Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 at Python SDK 2.5.0. Ang Python Agent Framework ay `1.0.0b261106`, at ang OpenAI Python SDK ay 2.54.0. Nagpapahintulot ang naka-install na manifest ng workshop ng saklaw ng mga bersyon; ito ang mga bersyong aktuwal na sinubukan.

Ipinapahayag sa Python SDK 2.3.1 wheel, ang pinakamababang bersyong itinakda sa manifest, ang mga audio import na ginagamit ng sample ng Whisper. Hindi pinatutunayan ng static na pagsusuring iyon na tumatakbo ang sample sa mas lumang bersyong ito.

Gumamit ang mga pagsusuri sa JavaScript ng Node.js 24.24.0 at OpenAI JavaScript SDK 4.104.0. Ginamit sa mga unang run ang Foundry Local JavaScript SDK 1.2.4. Sa mga sumunod na pagsusuring cache-only, ginamit ang SDK 2.5.0 kasama ang ONNX Runtime 1.32.0 at ONNX Runtime GenAI 0.20.0 na hiwalay na na-restore sa pansamantalang scratch ng session. Ang mga pagsusuri sa build ng C# ay gumamit ng .NET SDK 10.0.405.

Sa mga naunang live na pagsubok ng chat sa Python, pansamantalang pinalitan sa memorya ang alias ng modelo at cache para magamit ang naka-cache na `qwen2.5-0.5b` CPU variant. Nananatili sa mga default ng dokumentadong alias ang mga sample file. Matagumpay ang mga pagsubok sa Whisper gamit ang `whisper-tiny`, hindi ang default na `whisper-medium`ginagamit ng sample; nakatala sa ibaba ang mga sumunod na pagtatangka gamit ang default na modelo.

Gumamit ang mga live run ng C# ng lokal na kopya ng pangunahing proyekto sa session na may kaparehong dependency ng proyekto ng workshop. Ginamit ng kopyang iyon ang naka-cache na mga modelong `qwen2.5-0.5b` o `whisper-tiny` CPU, nilaktawan ang pag-download ng execution provider at nabigo sa halip na mag-download ng nawawalang modelo. Hindi nito pinatutunayan ang mga default na alias o ang hindi binagong configuration sa pagsisimula.

Sa kopyang iyon, `dotnet run --no-build --project <copy> -- <command>` matagumpay na lumabas para sa `chat`, `rag`, `agent`, `multi`, `toolcall` at `whisper` (na may `samples/audio/zava-customer-inquiry.wav` tahasang ipinasa). Huminto ang command matapos ang anim na resulta dahil sa di-wastong JSON ng judge. Hindi pinatutunayan ng matagumpay na paglabas ng proseso ang kalidad ng mga sagot. `eval` Nabigo ang

capstone console# sinubukan din sa kopya sa loob ng session gamit ang naka-cache na maliit na modelo, nang hindi pinagana ang mga pag-download at muling pagsubok, at gamit ang mas maiikling prompt at limitasyon ng token. Nakumpleto ang pipeline, ngunit naputol ang artikulo at naglaman ito ng mga di-tumpak na pahayag. Binuo ang kopya nang walang metadata ng SourceLink dahil wala ito sa Git checkout; nakapasa na ang aktuwal na proyekto sa mahigpit na build.

Gumamit ang mga live run ng JavaScript ng magkakahiwalay na kopya at lokal na kopya ng `qwen2.5-0.5b`. Para sa capstone, pinalitan sa mga kopya ang default na alias ng modelong CPU na iyon, itinakdang dapat naka-cache na ang modelo, hindi pinagana ang mga pag-download at muling pagsubok, at pinaikli ang mga prompt at limitasyon ng token. Gumamit din ang web copy ng pansamantalang loopback port. Inulit ang limitadong CLI pipeline gamit ang SDK 2.5.0. Hindi pinatutunayan ng mga run na ito ang gawi ng default na modelo, ang kumpletong feedback loop o ang buong kalidad ng sagot.

## Imbentaryo

Saklaw ng imbentaryo ang mga sinusubaybayang file na may pinagmulang Ingles at tinutukoy nito ang mga nakatuong test, hindi ang komprehensibong saklaw ng pagsubok. Ang mga petsa ng huling commit ay tumutukoy sa branch na ito. Hindi kasama ang mga awtomatikong nabuong salin at mga isinaling larawan.

| Path | Uri | Wika/runtime | File ng dependency | Mga test | Huling commit |
|---|---|---|---|---|---|
| `.gitignore` | Configuration | Iba-iba | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentasyon | Markdown/teksto | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentasyon | Markdown/teksto | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentasyon | Markdown/teksto | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentasyon | Markdown/teksto | — | N/A | 2026-03-06 |
| `README.md` | Dokumentasyon | Markdown/teksto | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentasyon | Markdown/teksto | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Sample | .NET | `csharp/csharp.csproj` | Hindi | 2026-12-13 |
| `csharp/BasicChat.cs` | Sample | .NET | `csharp/csharp.csproj` | Hindi | 2026-12-13 |
| `csharp/MultiAgent.cs` | Sample | .NET | `csharp/csharp.csproj` | Hindi | 2026-12-13 |
| `csharp/Program.cs` | Sample | .NET | `csharp/csharp.csproj` | Hindi | 2026-03-11 |
| `csharp/RagPipeline.cs` | Sample | .NET | `csharp/csharp.csproj` | Hindi | 2026-12-13 |
| `csharp/SingleAgent.cs` | Sample | .NET | `csharp/csharp.csproj` | Hindi | 2026-12-13 |
| `csharp/ToolCalling.cs` | Sample | .NET | `csharp/csharp.csproj` | Hindi | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Sample | .NET | `csharp/csharp.csproj` | Nakatuon | 2026-12-13 |
| `csharp/csharp.csproj` | Configuration | .NET | `csharp/csharp.csproj` | Hindi | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Resource | Larawan | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Resource | Larawan | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Resource | Larawan | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Resource | Larawan | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Resource | Larawan | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Resource | Larawan | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Resource | Larawan | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Resource | Larawan | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Resource | Larawan | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Sample | Node.js | `javascript/package.json` | Nakatuon | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Sample | Node.js | `javascript/package.json` | Hindi | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Sample | Node.js | `javascript/package.json` | Hindi | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Sample | Node.js | `javascript/package.json` | Nakatuon | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Sample | Node.js | `javascript/package.json` | Nakatuon | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Sample | Node.js | `javascript/package.json` | Hindi | 2026-12-13 |
| `javascript/foundry-local.mjs` | Sample | Node.js | `javascript/package.json` | Hindi | 2026-12-13 |
| `javascript/package.json` | Configuration | Node.js | `javascript/package.json` | Hindi | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratoryo | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratoryo | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratoryo | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Configuration | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Sample | Python | `python/requirements.txt` | Nakatuon | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Sample | Python | `python/requirements.txt` | Hindi | 2026-12-13 |
| `python/foundry-local-rag.py` | Sample | Python | `python/requirements.txt` | Hindi | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Sample | Python | `python/requirements.txt` | Nakatuon | 2026-12-13 |
| `python/foundry-local-whisper.py` | Sample | Python | `python/requirements.txt` | Nakatuon | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Sample | Python | `python/requirements.txt` | Hindi | 2026-12-13 |
| `python/foundry-local.py` | Sample | Python | `python/requirements.txt` | Hindi | 2026-12-13 |
| `python/requirements.txt` | Configuration | Python | `python/requirements.txt` | Hindi | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Pagsubok | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Pagsubok | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Pagsubok | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Resource | Audio/docs | Tingnan ang README para sa Audio | Wala | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Tingnan ang README para sa Audio | Nakatutok | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Resource | Audio/docs | Tingnan ang README para sa Audio | Wala | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Resource | Audio/docs | Tingnan ang README para sa Audio | Wala | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Resource | Audio/docs | Tingnan ang README para sa Audio | Wala | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Resource | Audio/docs | Tingnan ang README para sa Audio | Wala | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Resource | Audio/docs | Tingnan ang README para sa Audio | Wala | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Resource | Audio/docs | Tingnan ang README para sa Audio | Wala | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Pagsubok | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Pagsubok | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configuration | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Pagsubok | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Wala | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Wala | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Wala | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Wala | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configuration | Python | `zava-creative-writer-local/src/api/requirements.txt` | Wala | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configuration | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Wala | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configuration | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Wala | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nakatutok | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Wala | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Wala | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configuration | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Wala | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Wala | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Wala | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Wala | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nakatutok | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Wala | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Pagsubok | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Pagsubok | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Pagsubok | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Pagsubok | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | Browser | — | Wala | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | Browser | — | Wala | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | Browser | — | Wala | 2026-03-11 |

Walang `.github/` directory, CI workflow ng repository, configuration ng Dependabot, workflow ng CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` o `CONTRIBUTING.md` ang natagpuan sa checkout. Hindi napatunayan ang mga setting ng repository at mga feature ng seguridad sa antas ng organisasyon.

## Mapa ng lab patungo sa code

| Bahagi | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Mga pagsasanay sa CLI | Mga pagsasanay sa CLI | Mga pagsasanay sa CLI |
| 2–3: SDK at chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Iisang agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Maramihang agent | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Panghuling proyekto ng Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Pagsusuri | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Mga custom na modelo | Mga command sa lab at mga halimbawang inline | Mga command sa lab at mga halimbawang inline | Mga command sa lab at mga halimbawang inline |
| 11: Pagtawag ng tool | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Web UI | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Pangwakas | Buod | Buod | Buod |

Ibinabahagi ng Bahagi 12 ang mga file sa ilalim ng `zava-creative-writer-local/ui/`. Ginagamit ng Bahagi 9 ang `samples/audio/`. Walang nakalaang sample file sa bawat wika para sa Bahagi 1, 10 at 13. Umiiral ang mga nakatalang file; hindi pinatutunayan ng pagsusuring ito na naipatupad ang bawat snippet.

## Mga resulta ayon sa bahagi at track

| Bahagi | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Naobserbahan sa Windows ang bersyon ng CLI, mga command para sa katalogo at impormasyon ng modelo. Hindi muling sinuri ang default na pagpapatakbo ng interactive na modelo. | Parehong CLI. | Parehong CLI. |
| 2–3: SDK at chat | Gumana ang SDK manager, pag-load ng modelo, dynamic na natuklasang endpoint at streamed na chat gamit ang naka-cache na maliit na modelo. | Nag-stream ng tugon ang cache-only na kopya ng native chat sample ng SDK 2.5.0. Hindi sinubukan ang default na alias sa pagpapatakbong iyon at may mga kamaliang pangkatotohanan ang tugon. | Matagumpay na tumakbo ang default na chat sample matapos i-set up ang provider. |
| 4: RAG | Tumakbo ang sample gamit ang naka-cache na maliit na modelo. Hindi sistematikong sinukat ang kalidad ng output. | Tumakbo ang may limitasyong kopya ng SDK 2.5.0 gamit ang naka-cache na modelo, ngunit may isinamang mga detalye ng pag-install na wala sa nakuhang konteksto. | Tumakbo ang default na RAG sample matapos i-set up ang provider; hindi sistematikong sinukat ang kalidad ng grounding. |
| 5–6: Mga agent | Tumakbo ang mga sample ng iisang agent at maramihang agent gamit ang naka-cache na maliit na modelo. Naobserbahan ang kumpleto at naka-stream na mga tugon ng Agent Framework; naalala ng isang sesyon na may dalawang turn ang pangalang ibinigay sa unang turn. | Nakumpleto ng mga may limitasyong kopya ng SDK 2.5.0 ang mga tawag sa iisang agent at maramihang agent gamit ang naka-cache na modelo; naputol ang output ng maramihang agent. | Nakumpleto ang mga default na sample ng iisang agent at maramihang agent matapos i-set up ang provider; hindi sistematikong sinukat ang kalidad ng output. |
| 7: Panghuling proyekto ng Zava | Sinasaklaw ng mga mock na pagsubok ng agent ang pagtanggap at dalawang pag-ulit ng rebisyon. Hindi pinatakbo ang buong live API pipeline. | Nakumpleto ng may limitasyong kopya ng CLI na gumagamit ng naka-cache na modelo ang pananaliksik, paghahanap ng produkto, pagsulat at pag-edit gamit ang SDK 2.5.0. Hindi sinubukan ang mga default na setting at rebisyon. | Nakumpleto ng may limitasyong kopya ng console na gumagamit ng naka-cache na modelo ang pipeline. Naputol ang artikulo nito at may mga kamalian; hindi pa napatutunayan ang mga default na setting at rebisyon. |
| 8: Pagsusuri | Nakumpleto ng default na modelo ang parehong scorecard na may tig-lilimang kaso. Huminto ang naunang pagpapatakbo gamit ang maliit na modelo matapos ang pitong resulta dahil sa di-wastong output ng tagahatol. | Nakumpleto ng default na modelo ang parehong scorecard na may tig-lilimang kaso. Huminto ang naunang limitadong pagpapatakbo gamit ang maliit na modelo matapos ang isang resulta dahil sa di-wastong output ng tagahatol. | Matapos matagumpay na ma-set up ang provider, nakumpleto ng default na modelo ang parehong scorecard na may tig-lilimang kaso. Huminto ang naunang pagpapatakbo gamit ang naka-cache na modelo matapos ang anim na resulta dahil sa di-wastong output ng tagahatol. |
| 9: Whisper | Ang default na `whisper-medium` sample ay nagbalik ng teksto para sa lahat ng anim na WAV gamit ang chunking, ngunit may mga naalis sa mahabang transcript. Hindi sinuri ang katumpakan ng buong transcript. | Ang default na `whisper-medium` sample ay nagbalik ng teksto para sa lahat ng anim na WAV gamit ang chunking, ngunit may mga naalis sa mahabang transcript. Hindi sinuri ang katumpakan ng buong transcript. | Isang kopyang pinili ang CPU para sa `whisper-medium` validation ang nag-transcribe sa lahat ng anim na file sa paghahambing sa ibaba. Na-load ang default na CUDA variant ngunit nabigo ang transcription sa unang file dahil hindi available ang mga dependency sa runtime. |
| 10: Mga custom na modelo | Hindi pinatakbo ang conversion, pagpaparehistro at inference ng Qwen3. | Hindi pinatakbo ang inference ng custom na modelo. | Hindi pinatakbo ang inference ng custom na modelo. |
| 11: Pagtawag ng tool | Hiniling ng naka-cache na modelo ang `get_weather`; maling sinabi ng huling sagot nito na may naganap na error. | Sinasaklaw ng mga pagsubok na nakabatay sa mock ang pag-uusap tungkol sa resulta ng tool at isang direktang sagot. Hiniling ng isang pagpapatakbo ng SDK 2.5.0 gamit ang naka-cache na modelo ang `get_weather`, ngunit maling sinabi ng huling sagot nito na may naganap na error. | Hiniling ng kopyang ginamit sa validation ang `get_weather`, ngunit maling sinabi ng huling sagot nito na may naganap na error. |
| 12: Web UI | Nag-stream ng wastong NDJSON at teksto ng manunulat sa Edge ang isang default na pagpapatakbo ng FastAPI, ngunit hindi ito nakarating sa editor sa loob ng sampung minuto. | Nag-stream ng wastong NDJSON at teksto ng manunulat sa Edge ang isang default na pagpapatakbo sa web, ngunit hindi ito nakarating sa editor sa loob ng sampung minuto. | Nag-stream ng wastong NDJSON sa Edge ang isang default na pagpapatakbo sa web at nakarating ito sa rebisyong hiniling ng editor. Di-wasto ang sumunod na tugon ng editor at nagpakita ng error ang UI; gayunman, nanatiling `done`. Hindi napatunayan ang matagumpay na pagkumpleto. |

Hindi saklaw ng nakatutok na pagsusuring ito ang Bahagi 13 at ang natitirang hindi binagong nilalaman ng workshop. Ang katayuang “hindi pinatakbo” ay hindi nangangahulugang pumasa ito.

### Mga karagdagang pagsusuri gamit ang default na modelo

Isinagawa ang mga pagsusuring ito sa Windows x64 nang pinagana ang pag-download ng modelo at execution provider. Hindi nito pinatutunayan ang mga resulta sa iba pang platform o hardware.

| Bahagi | Naobserbahang resulta |
|---|---|
| Python chat at RAG | Ang dokumentadong `phi-3.5-mini` mga sample ng chat at RAG ay nakagawa ng mga tugon. Noong una, nabigo ang na-redirect na output ng chat dahil sa encoding ng Windows console; nang itakda ang `PYTHONUTF8=1` natapos ang chat. Hindi sistematikong sinuri ang kalidad ng tugon ng RAG. |
| Pagtawag ng tool sa Python | Ang default na `qwen2.5-0.5b` sample ay humiling sa weather tool ngunit nagbigay ng maling huling sagot. Humiling ang isang kopyang para lang sa sesyon at binago lamang ang prompt ng population tool at nagbalik ito ng 8.8 milyon. Kinailangan ng UTF-8 ang na-redirect na output. |
| Pagtawag ng tool sa Python / Qwen3 | Ang mga kopyang nasa memorya gamit ang `qwen3-0.6b` ay humiling ng mga weather at population tool para sa kani-kanilang prompt. Pareho silang unang nagbalik ng mga walang lamang huling sagot. Sa kasunod na pagpapatakbo ng weather gamit ang na-update na sample, ipinakita ang resulta ng tool at lumabas ang programa na may tahasang error na walang laman ang sagot. |
| Pagtawag ng tool sa Python / Phi-4-mini | Isang kopyang nasa memorya na gumagamit ng `phi-4-mini` na-download at ni-load ang modelo, ngunit nagbalik ito ng textual na JSON function request bilang direktang tugon sa halip na structured na tool call. Hindi naisagawa ang tool. |
| Python agent at FastAPI | Nabigo ang mga unang pagsisimula gamit ang default matapos magkaroon ng mga error sa paglilipat ng catalogue, at iniulat na hindi nakita ang napiling modelo. Hindi ito patunay na wala ang mga alias. Sa sumunod na pagsubok muli ng FastAPI, na-load ang default na modelo at naihatid ang shared UI sa headless Edge. Nagbalik ang kahilingan sa artikulo ng HTTP 200 at 789 wastong NDJSON record, kabilang ang naka-stream na teksto ng writer; umabot sa `done`, samantalang nanatili ang writer sa `running` at ang editor sa `waiting`. Hindi nakumpleto ang kahilingan sa loob ng sampung minuto, kaya hindi napatunayan ang feedback loop ng evaluator. |
| Whisper sa Python | Ang unang default na `whisper-medium` run ay nabigo matapos magkaroon ng mga error sa paglilipat ng catalogue. Sa sumunod na retry na may mga pag-iingat, na-download ang modelo, nagbalik ito ng teksto para sa lahat ng anim na WAV at matagumpay na natapos; hinati sa siyam na chunk ang pinakamahabang file, ngunit maraming bahagi ang hindi naisama sa output nito. Hindi nasuri ang katumpakan ng buong transcript. |
| Pagsusuri sa Python | Matapos ihinto ang unang run dahil sa kakulangan ng memorya, natapos ng run na may mga pag-iingat gamit ang default na `phi-3.5-mini` CPU model ang dalawang scorecard na may tig-limang kaso. 0.95 ang pinagsamang baseline score at 0.97 ang espesyalisadong score; 5 ang ibinigay ng model judge sa lahat ng sampung sagot/5. Hindi pinatutunayan ng mga awtomatikong score na ito ang kalidad ng mga sagot. |
| Chat sa JavaScript | Ang default na `phi-3.5-mini` modelo ay na-download at na-load, ngunit nabigo ang native generation sa paglalaan ng key-value cache para sa 131,072-token na context ng modelo. Naglabas ng sagot ang retry na may mas mababang limitasyon sa output, ngunit itinigil ito bago makumpirma ang matagumpay na paglabas dahil muntik nang maubos ang available na memorya ng magkakasabay na pagsusuri. Itinigil din ang isa pang retry na may mga pag-iingat nang bumaba sa safety threshold ang libreng memorya. Hindi napatunayang lunas ang limitasyon. |
| Pagsusuri sa JavaScript | Natapos ng default na `phi-3.5-mini` modelo ang dalawang scorecard na may tig-limang kaso. 0.95 ang pinagsamang baseline score at 0.97 ang espesyalisadong score; 5 ang ibinigay ng model judge sa lahat ng sampung sagot/5. Hindi pinatutunayan ng mga awtomatikong score na ito ang kalidad ng mga sagot. |
| Pagtawag ng tool sa JavaScript | Humiling ang default na `qwen2.5-0.5b` sample ng weather tool at ipinakita ang kunwaring resulta nito, ngunit maling nagsabi ang huling sagot na nagkaroon ng error. |
| Pagtawag ng tool sa JavaScript / Qwen3 | Isang nakahiwalay na kopyang ang alias lamang ang binago tungo sa `qwen3-0.6b` ay humiling ng weather tool at ipinakita ang resulta, pagkatapos ay lumabas dahil sa bagong tahasang error na nagsasaad na walang sagot. |
| Pagtawag ng tool sa JavaScript / Phi-4-mini | Isang nakahiwalay na kopyang ang alias lamang ang binago tungo sa `phi-4-mini` ay itinigil matapos hindi matapos ang pag-download ng modelo sa loob ng walong minuto. Hindi sinubukan ang pagtawag ng tool. |
| Whisper sa JavaScript | Gumamit ang default na sample ng `openai-whisper-medium-generic-cpu:4`, nagbalik ng teksto para sa lahat ng anim na WAV at matagumpay na natapos. Hinati sa siyam na chunk ang pinakamahabang recording; may mga bahaging hindi naisama sa output nito, at hindi nasuri ang katumpakan ng buong transcript. |
| Web sa JavaScript | Unang nabigo ang default na backend matapos magkaroon ng mga error sa paglilipat ng catalogue; sa retry, na-load ang default na CPU model at naihatid ang shared UI sa headless Edge. Nagbalik ang kahilingan sa artikulo ng HTTP 200 at 724 wastong NDJSON record, kabilang ang naka-stream na teksto ng writer; umabot sa `done`, samantalang nanatili ang writer sa `running` at ang editor sa `waiting`. Hindi nakumpleto ang kahilingan sa loob ng sampung minuto, kaya hindi napatunayan ang feedback loop ng evaluator. |
| C# chat, RAG at mga agent | Nabigo ang paunang pag-setup ng chat nang pumili ang SDK ng TensorRT RTX model matapos mabigo ang pag-download ng CUDA provider. Matapos matagumpay na ma-setup ang provider, nakumpleto ang mga command na hindi binago na `chat`, `rag`, `agent` at `multi` gamit ang `phi-3.5-mini-instruct-trtrtx-gpu:2`. Hindi sistematikong nasukat ang kalidad ng output. |
| C# web | Sa unang run, napili ang TensorRT RTX variant matapos mabigo ang pag-download ng CUDA provider; nabigo ang pag-load ng modelo dahil wala ang CUDA library. Sa sumunod na retry, natapos ang pag-setup ng provider at naihatid ang UI sa headless Edge. Nagbalik ang kahilingan sa artikulo ng HTTP 200 at 3,016 wastong NDJSON record. Humiling ng rebisyon ang editor, na muling nagpatakbo ng pananaliksik at pagsulat, ngunit hindi wasto ang sumunod na tugon ng editor at nagpakita ng error ang UI habang nanatili ang apat na badge sa `done`. |
| C# pagtawag ng tool | Sa sumunod na run, iniulat na matagumpay ang pag-setup ng execution provider at `qwen2.5-0.5b` na-download ang default na |
| ngunit nabigong mag-load ang napiling OpenVINO NPU variant dahil hindi available ang isang pang-eksperimentong function ng ONNX Runtime. Hindi umabot sa pagtawag ng tool at huling sagot.# pagsusuri | Matapos iulat na matagumpay ang pag-setup ng execution provider, nakumpleto ng default na `phi-3.5-mini-instruct-trtrtx-gpu:2` modelo ang dalawang scorecard na may tig-limang kaso. 0.93 ang pinagsamang baseline score at 0.94 ang espesyalisadong score; 5 ang ibinigay ng model judge sa lahat ng sampung sagot/5. Hindi pinatutunayan ng mga awtomatikong score na ito ang kalidad ng mga sagot. |
| C# Whisper | Matagumpay na na-download at `whisper-medium` na-load ang default na `openai-whisper-medium-cuda-gpu:3` modelo matapos i-setup ang provider. Nabigo ang transcription sa unang WAV: iniulat ng runtime na nawawala ang `nvrtc64_120_0.dll` at may error sa cuDNN Flash Attention graph. |
| Tagabuo ng Part 10 | `onnxruntime-genai` Na-install ang 0.20.0, ngunit nabigo ang tulong ng builder dahil nawawala ang `onnx_ir` . Nagkaroon ng TLS timeout at hindi pagtutugma sa integridad ng package nang subukang i-install ang mga kinakailangan ng builder mula sa naka-configure na package source. Nabigo muli sa pagsusuri ng integridad ang sumunod na retry; hindi ito nilampasan. Maa-access ang configuration ng modelo sa Hugging Face, ngunit hindi isinagawa ang conversion, pagpaparehistro ng cache at inference. |

### Karagdagang pagsusuri sa mahabang audio ng Part 9

Maraming bahagi ang hindi naisama ng orihinal na default na run sa Python at JavaScript mula sa `zava-full-project-walkthrough.wav` sa kabila ng paglimbag ng huling pangungusap. Gumamit ang hiwalay at may limitasyong pagsusuri sa Python gamit ang SDK 2.5.0 ng parehong `openai-whisper-medium-generic-cpu:4` variant ng modelo at opsiyong English sa bahaging 30–60 segundo ng recording. Tanging `the`ang ibinalik nito. Nang hatiin sa dalawang kahilingang tig-15 segundo ang parehong pagitan, mas marami sa mga salitang nasa sangguniang teksto ng generator ang naibalik. Hindi sapat ang iisang bahaging ito upang matukoy ang maaasahang laki ng chunk.

Bago ang sumunod na A/B run, itinakda ng paghahambing ang **ordered word recall** bilang pinakamahabang common subsequence ng mga token ng salita na lowercase na ASCII alphanumeric, na hinati sa bilang ng mga token sa sanggunian sa `samples/audio/generate_samples.py`. Hindi nito isinasaalang-alang ang pagkakaiba ng malaking titik at bantas, ngunit hindi nito ginagawang pare-pareho ang mga binigkas na numero o pangalan ng produkto; sinusukat nito ang pagkatugma ng mga salita, hindi ang kahulugan o katumpakan ng impormasyon. Kinakailangan ng pagbabago sa 15 segundo ang pagbuting hindi bababa sa 0.05 sa hindi tinimbang na mean ng anim na file sa bawat nakumpletong track, nang walang file na bumaba nang mahigit sa 0.02. Mga praktikal na paunang pagsala lamang ang mga ito, hindi mga garantiyang estadistikal.

Pinroseso ng mga kopyang para lamang sa kasalukuyang session ng mga sample sa Python, JavaScript at C# ang anim na naka-check-in na WAV sa Windows x64 gamit ang SDK 2.5.0, English at `openai-whisper-medium-generic-cpu:4`, minsan gamit ang 30-segundong chunk at minsan gamit ang 15-segundong chunk. Gumamit ang mga kopya ng model cache na para lamang sa kasalukuyang session; tahasang pinili ng C# ang CPU variant at nilaktawan ang mga pag-download ng provider. Umabot sa huling file ang 15-segundong batch nito bago ito itinigil ng limang minutong guard; magkakahiwalay na nakumpleto ang file na iyon sa bagong session gamit ang parehong modelo at laki ng chunk. Magkakapareho ang ni-round na recall score sa tatlong track:

| Recording | 30 segundo | 15 segundo |
|---|---:|---:|
| Tanong ng customer | 1.000 | 1.000 |
| Buong walkthrough ng proyekto | 0.717 | 0.752 |
| Pagsusuri ng produkto | 0.926 | 0.543 |
| Pagpaplano ng proyekto | 0.876 | 0.570 |
| Tawag sa suporta | 0.988 | 0.988 |
| Pag-setup ng workshop | 0.940 | 0.933 |
| **Hindi tinimbang na mean** | **0.908** | **0.798** |

Pinahusay ng mas maiikling chunk ang score ng mahabang file ngunit malaki ang ibinaba nito sa dalawa pang file, kaya hindi pumasa sa paunang itinakdang pagsusuri at nanatili sa 30-segundong chunk ang mga sample. Tig-iisang run lamang ang mga ito sa bawat setting gamit ang iisang CPU variant, at hiwalay na pinatakbo ang huling file ng C# ; hindi nito pinatutunayan ang pangkalahatang pagkakapantay, katumpakan o sanhi ng mga bahaging hindi naisama. Suriin ang buong transcript kasabay ng mga recording nito.

### Ulit na paghahambing ng Part 8

Isang karagdagang pagsusuri ng hindi binagong default na modelo ang sunod-sunod na isinagawa sa bawat track sa parehong Windows x64 machine, gamit ang parehong dataset, mga variant ng prompt, bersyon ng SDK at variant ng modelo gaya ng mga nakumpletong run sa itaas. Gumamit ang Python at JavaScript ng `Phi-3.5-mini-instruct-generic-cpu:2`; ginamit naman ng C ang# para sa `phi-3.5-mini-instruct-trtrtx-gpu:2`. Nakumpleto ang lahat ng tatlong ulit.

Bago ang mga ulit na ito, itinakda ng pagsusuring ito ang mga praktikal na tolerance sa pagsala para sa mga ipinakitang ni-round na score: ganap na pagkakaiba na hindi hihigit sa 0.05 para sa pinagsamang score, 0.10 para sa bawat rule score, at isang puntos para sa bawat judge score na 1–5. Limang porsiyentong puntos ang hangganan para sa pinagsamang score; pinahihintulutan ng hangganan para sa rule score ang maliit na pagbabago sa discrete na saklaw ng keyword, at isang ordinal na hakbang ang pinapayagan ng hangganan para sa judge. Mga pagpili lamang ito sa paghahambing, hindi mga hangganang napatunayan sa estadistika o garantiya ng kalidad.

| Track | Pinagsamang baseline: una → ulit | Pinagsamang espesyalisado: una → ulit | Paghahambing bawat kaso |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Hindi nagbago ang lahat ng sampung rule score, judge score, bahagi ng keyword at haba/at mga pagsusuri sa ipinagbabawal na termino. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Hindi nagbago ang lahat ng sampung rule score, judge score, bahagi ng keyword at haba/at mga pagsusuri sa ipinagbabawal na termino. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Nagbago ang pito sa sampung rule score; lumampas sa tolerance na 0.10 bawat kaso ang tatlo. Nanatiling 5 ang lahat ng sampung judge score/5, at hindi nagbago ang mga pagsusuri sa haba. Nagbago ang isang pagsusuri sa ipinagbabawal na termino mula bagsak tungo sa pasado. |

Para sa C#, nagbago ang mga rule score sa mga baseline case 2: 0.87 → 1.00, 3: 0.93 → 0.87 at 4: 0.87 → 1.00; sa mga espesyalisadong case 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 at 4: 0.67 → 0.93. Sa espesyalisadong case 4 naganap ang pagbabago sa ipinagbabawal na termino. Pasok sa hangganang 0.05 ang lahat ng pagbabago sa pinagsamang score; lumampas ang pagkakaiba ng bawat kaso sa C# sa itinakdang hangganan nito para sa rule score, sa kabila ng pinagsama-samang resulta. Hindi nagtatakda ang mga sample ng pangkalahatang hangganan ng pagpasa para sa bawat kaso.

Mga obserbasyon ito mula sa tig-dalawang run bawat track, hindi patunay ng pangkalahatang kakayahang maulit o ng katumpakan ng impormasyon. Hindi pinatutunayan ng magkaparehong ipinakitang score na magkapareho ang mga tugon ng modelo.

## Mga pagsusuri at limitasyon

| Pagsusuri | Resulta |
|---|---|
| `python -m unittest discover -s python/tests -v` | Pumasa ang labinlimang nakatuong Python test, kabilang ang output ng resulta ng tool at paghawak sa walang-sagot, paghawak sa error ng audio generator, pag-parse ng judge, paghahati ng mahabang WAV sa mga chunk, paglilinis ng stream ng writer at pag-frame ng rebisyon ng orchestrator. |
| Mga regression check ng editor ng capstone | Sinasaklaw ng dalawang Python test, dalawang JavaScript test at isang C# harness ang mga tinanggap, binago at maling format na pasya ng editor. Sinasaklaw din ng mga Python at JavaScript test ang mga event ng error sa paunang proseso at sa proseso ng rebisyon. Binuo ang parehong C# capstone project nang ituring na error ang mga babala. |
| Mga regression check sa paghahati ng WAV sa mga chunk | Pumasa ang siyam na naka-configure na cross-track test, kabilang ang mga header ng anim na naka-check-in na WAV, mga canonical at padded chunk, pagpapanatili ng PCM na byte-for-byte at pagtanggi sa maling input sa JavaScript at C#. Pumasa sa apat na test ang JavaScript-only run at nilaktawan ang limang cross-track case nang walang naka-configure na harness. |
| Compilation ng Python | Na-compile ang lahat ng 20 sinusubaybayang Python file ng English source gamit ang maiikli at nakahiwalay na path para sa output. |
| Smoke check ng web sa Python | Gamit ang mga kunwaring agent, nagbalik ang FastAPI test client ng katugmang shared UI file at 30 wastong NDJSON record para sa kahilingan sa artikulong may dalawang rebisyon. Hindi nito sinubukan ang live na modelo o browser. |
| `node --test` sa mga test ng pagtawag ng tool at pagsusuri | Pumasa ang limang test gamit ang nakahiwalay na SDK 2.5.0 installation, kabilang ang idinagdag na regression para sa walang-sagot; kunwa lamang ang mga tugon ng API. |
| Mga pagsusuri sa dependency ng JavaScript | Nalutas ng mga pansubok na pag-install ng dalawang JavaScript manifest ang SDK 2.5.0 at ang mga idineklarang constraint ng mga ito sa dependency. Walang natuklasan ang mga query sa advisory para sa parehong nalutas na graph; hindi alam kung kumpleto ang mga advisory source. Walang nilikhang repository lockfile. |
| `node --check` | Pumasa sa mga syntax check ang lahat ng 18 JavaScript file. Matapos ibalik ang katugmang native payload sa pansubok na kapaligiran, matagumpay na nagsimula ang isang nakahiwalay na SDK probe at mga piling run gamit ang naka-cache na modelo. |
| Smoke check ng web sa JavaScript | Nagsimula ang isang nakahiwalay na kopya gamit ang `node --no-warnings server.mjs` at isang naka-cache na modelo. Nagbalik ang isang may limitasyong `POST /api/article` ng 200 kasama ang mga pipeline event at bahagyang event ng writer. Matapos ayusin ang path, `GET /` at `GET /app.js` ay nagbalik ng 200 at tumugma sa mga shared UI file; hindi na inulit ang POST. |
| `dotnet build -warnaserror` | Na-restore at nabuo ang parehong capstone project matapos i-update ang build dependency. Na-restore at nabuo ang pangunahing proyekto gamit ang Agent Framework 1.28.0 at OpenAI 2.15.0. Napili ang bersyong 1.29.0 bilang pinakabagong stable na release, ngunit hindi ito makuha mula sa naka-configure na source (`NU1102`); hindi napatunayan ang kilos nito sa runtime. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Iniulat ng command na walang package na bulnerable batay sa kasalukuyang mga source. Hindi nito pinatutunayang kumpleto ang database ng mga advisory sa mga source. |
| Build ng compatibility ng pangunahing proyekto | Isang kopyang lokal sa session na binuo gamit ang katalogo ng Part 2, mga snippet ng pag-uusap ng Part 5 at mga snippet ng headline ng Part 6 gamit ang Agent Framework 1.28.0. Naipasa ng hiwalay na harness ang 12 kaso ng judge-parser laban sa kopyang ito. |
| C# pagsusuri nang walang RID | Sa Windows x64, matagumpay na na-build ang kopya ng proyekto na lokal sa session, na inalis ang `RuntimeIdentifier` property at itinakda ang mga babala bilang error. Pagkatapos, nagpatakbo ito ng chat gamit ang naka-cache na modelo at SDK 2.5.0; hindi pa nabeberipika ang ARM64 at macOS. |
| Ruff | Naipasa ng mga sample at pagsubok sa Python, generator ng audio at capstone API ang `ruff check` matapos malutas ang siyam na isyu. |
| Dokumentasyon | Walang nakitang problema ang pagsusuri sa mga lokal na link ng Markdown at HTML, sanggunian ng larawan at lokal na anchor sa 136 na sanggunian. Matapos ayusin ang link ng platform, matagumpay na tumugon ang 58 pampublikong URL at ang mga anchor na tinutukoy ng mga ito. Hindi isinama ang siyam na lokal na halimbawa, tatlong identifier ng XML namespace at isang URL ng serbisyo ng package. Hindi saklaw ng pagsusuri ang lahat ng format ng link sa Markdown o ang pagpapatakbo sa bawat snippet. |
| Mga asset ng larawan at audio | Na-parse bilang SVG o pumasa sa mga pagsusuri ng PNG CRC at image-stream ang lahat ng 18 sinusubaybayang larawan. May nababasang header ang lahat ng anim na sinusubaybayang WAV file. Sa isang pansamantalang run sa Windows, nakabuo ng anim na WAV file gamit ang pyttsx3 2.99; hiwalay na nakabuo at nagsuri ang na-update na script ng isang maikling WAV at tama itong nilaktawan sa ikalawang run. |
| Mermaid CLI | Nag-render sa SVG ng maliit na test diagram ang pansamantalang pag-install ng root manifest nang hindi pinapagana ang mga script, gamit ang umiiral na lokal na Edge browser. Walang sinusubaybayang `.mmd` source file ang repository. |
| Mga nabuong asset | Walang isinaling file, asset ng modelo o nabuong audio na isinama sa mga commit ng refresh. |
| Script ng pagpapatunay ng NPU | `tests/validate-npu-workaround.tests.ps1` matagumpay na naipasa sa mga kunwaring kaso ng tagumpay at pagkabigo sa Windows PowerShell at PowerShell 7. Sa Windows x64, huminto ang aktuwal na preflight sa `NU1102` bago patakbuhin ang mga sample; hindi napatunayan ang pagpapatakbo ng NPU. |

Naputol ang unang hindi hinating kahilingan sa Python Whisper para sa 34.9 segundong recording. Nang gumamit ng chunking, umabot sa huling pangungusap ang 251.8 segundong recording. Nagbalik ng teksto ang lahat ng tatlong track para sa lahat ng anim na kasamang recording gamit ang mga kopya ng pagpapatunay na cache-only `whisper-tiny` . Katibayan ito ng mas malawak na saklaw, hindi ng kumpletong pagsusuri sa kalidad ng transkripsyon o pagkakapantay-pantay sa iba't ibang wika. Tinutukoy na ngayon ng JavaScript at C# ang mga RIFF format at data chunk; ginagamit ng Python ang karaniwang `wave` parser nito.

Para sa mga pagsusuri sa anim na file, ginamit ang mga command na `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` at `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Ginamit ng mga kopya ang kasamang direktoryo ng WAV at naka-cache na CPU model, at tumangging mag-download ng mga modelo; hindi nila sinubukan ang default na `whisper-medium` configuration. Nahadlangan ng nawawalang dependency sa checkout sa dalawa pang pagsubok ang buong JavaScript test discovery run; pumasa ang mga nakatuong pagsubok sa WAV at editor.

Tumatanggap na ngayon ang mga sample ng pagsusuri ng hubad na JSON score o score na malinaw na matutukoy sa tekstong hindi JSON, at nag-uulat ang mga ito kapag nawawala ang pangangatwiran. Pinatitigil ng iba pang di-wastong tugon ng judge ang run sa halip na bumuo ng default na score. Gumagamit ang mga nirepasong lab ng umiiral na istruktura ng workshop at nagdaragdag ng mga nakatuong paliwanag at paalala, ngunit hindi palaging natutugunan ang buong checklist sa pagsulat para sa mga baguhan—kabilang ang mga progresibong halimbawa ng code at pambungad sa mga seksyon. Kailangan pa ng karagdagang pagsusuring pedagogikal bago masabing ganap na sumusunod ito sa istilo.

## Katayuan ng mga issue at pull request

Nagbalik ang read-only na query noong 2026-12-13 ng tatlong bukas na issue, walang bukas na pull request at walang issue na isinara sa nakaraang 90 araw. Walang label o nakatalagang tao ang tatlong bukas na issue; #walang naging aktibidad sa #7 nang mahigit 60 araw. Hindi mga aksiyon sa GitHub ang mga rekomendasyon sa ibaba.

| Issue | Bahagi / wika | Kategorya | Kalubhaan | Katayuan | Kaugnay na duplicate / sa upstream | Inirerekomendang aksiyon |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Pagbabago sa API | Mataas | Nakumpirma laban sa `origin/main`: nananatili ang iniulat na 0.x dependency at mga import. Inililipat ng refresh branch ang mga sample. | — | Suriin ang migration bago magpasiyang isara ito. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Pag-install / Windows ARM64 | Hardware / installer | Mataas | Hindi naulit sa ARM64 ang orihinal na pagkabigo sa pag-install. Nagbalik ng HTTP 200 ang iniulat na release asset sa kahilingan na HEAD. | May kaugnayan sa #30; hindi nakumpirma ang pagkakapareho ng pinagbabatayang isyu. | Humingi ng sariwang resulta ng pag-install sa ARM64 bago magpasya. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Pag-install / Windows x64 | Installer | Mataas | Nagpapakita ng 404 ang orihinal na screenshot. Nagbalik ng HTTP 200 ang iniulat na release asset sa kahilingan na HEAD; hindi sinubukan ang panibagong pag-install. | May kaugnayan sa #29; magkaiba ang arkitektura. | Humingi ng sariwang resulta ng pag-install sa x64 bago magpasya. |

| PR | Pamagat | Uri | CI | Mga salungatan | Panganib | Inirerekomendang aksiyon |
|---|---|---|---|---|---|---|
| — | Walang ibinalik na bukas na pull request | — | — | — | — | Walang aksiyon. |

Walang binago sa mga label, komento, pagsasara o merge. Snapshot lamang ang mga katayuan ng issue sa itaas, hindi kumpletong muling pagsasagawa.

## Mga natuklasan sa nilalaman at pagpapatunay

| ID | Bahagi | Natuklasan | Kategorya | Kalubhaan | Pasya / katibayan | Naka-link na issue |
|---|---|---|---|---|---|---|
| C1 | Part 8 / lahat ng track | Maaaring mag-crash ang Python o tahimik na maglabas ng default na score dahil sa output ng judge. | Sirang sample | Katamtaman | Inayos ang pag-parse at nagdagdag ng nakatuong mga pagsubok sa Python at JavaScript. Nakumpleto ng mga run gamit ang default na modelo at isang pag-uulit ang parehong scorecard sa tatlong track; huminto ang naunang mga run gamit ang maliliit na modelo dahil sa di-wastong output ng judge. Nagpakita ang C# ng pagkakaiba-iba sa antas ng kaso sa pag-uulit; hindi pa nabeberipika ang mas malawak na reproducibility. | — |
| C2 | Part 10 | Nagbalik ng HTTP 404 ang naka-link na repository ng mga Olive recipe. | Sirang link | Mababa | Pinalitan ang link ng naaabot na dokumentasyon ng Olive; kasalukuyan pa ring nagli-link ang gabay ng Microsoft Learn sa repositoryong hindi makuha. Maaaring magsumite ng ulat sa upstream, ngunit hindi pa ito naisusumite. | — |
| C3 | Script ng pagpapatunay ng NPU | Gumamit ang script ng hard-coded na lokal na checkout path at nagpatunay ng makasaysayang resulta ng device, bersyon at pagpapatakbo. | Script | Katamtaman | Inayos ang mga path at pag-uulat, nagdagdag ng preflight para sa build, at nilagyan ng tatak na hindi tiyak ang mga palatandaan sa log. Nananatiling naka-block ang aktuwal na run ng NPU. | — |
| C4 | C# / pangunahing proyekto | Hindi makuha ang Agent Framework 1.29.0 mula sa naka-configure na package source. | Pagkakaroon ng dependency | Mataas | Pinili ang stable na 1.28.0; na-restore at na-build ang aktuwal na proyekto, at sinubukan ng kopyang may naka-cache na modelo ang kumpleto at streaming na mga tawag ng Agent Framework. Hindi pa nabeberipika ang mga susunod na release at run gamit ang default na modelo. | — |
| C5 | JavaScript / lahat ng sample at capstone | Walang kumpletong native runtime payload ang mga pag-install ng SDK na hindi pinagana ang mga script. | Kapaligiran / Pag-install ng SDK | Mataas | Hiwalay na na-restore ang mga katugmang native payload sa pansamantalang kapaligiran; nagtagumpay ang pagsisimula ng SDK 2.5.0 at piling run gamit ang naka-cache na modelo. Hindi pa nabeberipika ang default na pag-install at mga natitirang sample. | — |
| C6 | Pag-install / Windows | Iniulat ang mga 404 ng installer para sa ARM64 at x64. | Pag-install ng model / runtime | Mataas | Nagbalik ng HTTP 200 sa HEAD ang parehong makasaysayang URL ng asset; hindi muling sinubukan ang pag-install ng package at pagpapatakbo sa ARM64. | #29, #30 |
| C7 | Part 12 / JavaScript | Inilagay ng web server ang shared UI sa ilalim ng `src` sa halip na sa root ng capstone, kaya nagbalik ng 404 ang mga static request. | Sirang app | Katamtaman | Itinama ang relatibong path ng UI; nagbalik ang nakahiwalay na server ng katugmang mga HTML at JavaScript file. | — |
| C8 | Part 9 / generator ng audio | Iniulat ng script na matagumpay itong natapos kahit nawawala o walang laman ang isang WAV file. | Sirang script | Katamtaman | Nagpapalabas na ito ng error kapag nawawala o walang laman ang output, pinatitigil ang engine kapag may pagkabigo at may dagdag na nakatuong mga pagsubok. | — |
| C9 | Part 9 / JavaScript | Nagbalik ng nababasang teksto ang maikling transkripsyon ngunit walang iniulat na tagal ng audio sa SDK 1.2.4 at 2.5.0. | SDK / Gawi ng API | Mababa | Ihambing ang metadata ng tagal sa kasalukuyang kontrata ng SDK bago pag-isipan ang pag-uulat sa upstream. | — |
| C10 | Parts 7 at 12 / Python | Mga tuple ang mga notification ng rebisyon at walang line terminator ang mga huling evaluation array, kaya nasira ang NDJSON framing; hindi rin isinama ang mga completion event ng huling rebisyon. | Sirang app | Katamtaman | Inayos ang framing at mga panghuling event ng katayuan; sinasaklaw ng nakatuong mga pagsubok ang pagtanggap, dalawang rebisyon at kunwaring HTTP response. Nag-stream ng wastong NDJSON ang live run ngunit hindi nito narating ang editor sa loob ng sampung minuto. | — |
| C11 | Parts 7 at 12 / lahat ng track | Itinuring na pagtanggap ang di-wastong output ng editor, kaya maaaring magmukhang aprubado ang artikulong hindi nasuri. | Sirang app | Mataas | Tanggihan ang mga di-wasto o hindi nakikilalang pasya sa Python, JavaScript at parehong C# application; naglalabas ng error ang mga web backend. Sinasaklaw ng nakatuong offline na mga pagsubok ang bawat track. | — |
| C12 | Part 9 / JavaScript at C# | Ipinagpalagay ng mga chunker na 44 byte ang WAV header, ngunit nagsisimula ang audio data ng lahat ng anim na kasamang recording sa byte 46. | Sirang sample | Katamtaman | I-parse ang mga RIFF chunk at panatilihin ang mga PCM frame; ikinukumpara ng mga cross-track na pagsubok ang data ng chunk byte kada byte at na-transcribe ng mga kopya ng pagpapatunay na may naka-cache na modelo ang lahat ng anim na file. | — |
| C13 | Native JavaScript chat | Nabigo ang default na `phi-3.5-mini` generation na maglaan ng context cache sa Windows x64. | SDK / gawi ng modelo | Mataas | Nagdagdag ng gabay sa pag-troubleshoot; hindi napatunayan ng mas mababang limitasyon sa output ang ligtas at matagumpay na default na run. Ulitin at siyasatin ang paglalaan ng context bago magsumite ng ulat sa upstream. | — |
| C14 | C# / mga execution provider | Nagdulot ng mga pagkabigo sa inference ang pagpili ng provider at modelo. | SDK / pagpili ng provider | Mataas | Noong una, nabigo ang default na chat at pagsisimula ng web matapos mabigo ang pag-setup ng CUDA provider at mapili ang TensorRT RTX model; nagtagumpay ang mas huling evaluation run matapos ang pag-setup ng provider. Nabigo ang bersyong OpenVINO NPU ng tool-call dahil hindi makuha ang isang pang-eksperimentong runtime function. Nabigo ang default na CUDA Whisper habang nag-i-inference dahil nawawala ang NVRTC at may error sa cuDNN. Nabigo sa lahat ng walong posibleng rehiyon ang pag-download ng hiwalay na CPU variant, kaya walang idinagdag na fallback. | — |
| C15 | Part 11 / lahat ng track | Inutusan ng lab ang mga mag-aaral na ihambing ang sagot sa mga resulta ng tool, ngunit hindi ipinakita ng mga sample ang mga ibinalik na resulta. | Output ng sample | Katamtaman | I-print ang bawat kunwaring resulta ng tool bago ang huling sagot sa lahat ng tatlong track. Naipasa ang mga regression test sa output ng Python at JavaScript, ipinakita ng default na Python run ang resulta, at# pumasa sa mahigpit na build ang C; hindi pa nabeberipika ang live output ng C# . | — |
| C16 | Part 11 / lahat ng track | Maaaring magbalik ang modelo ng walang lamang teksto ng sagot pagkatapos ng tool call, samantalang nag-uulat ang mga sample na matagumpay ang proseso o walang kapaki-pakinabang na sagot na ipinapakita. | Pangangasiwa ng error sa sample | Katamtaman | Iulat bilang error ang walang lamang direkta o post-tool na sagot. Sinasaklaw ng nakatuong mga pagsubok sa Python at JavaScript ang parehong landas, at sinubukan ng mga live na pagsusuri sa Qwen3 ang post-tool na error sa parehong track. Pumasa ang C# sa mahigpit na build ngunit hindi pa nabeberipika ang live na landas ng sagot nito. | — |
| C17 | Part 12 / shared UI | Pagkatapos ng pagkabigo ng editor habang nasa isang C# rebisyon, ipinakita ng UI ang error ngunit ipinakita pa rin ng lahat ng apat na badge ng agent ang `done`. | Pag-uulat ng katayuan | Katamtaman | Nagdagdag ng mga event ng pagsisimula ng researcher sa rebisyon sa lahat ng track, at mga event ng pagsisimula ng editor sa mga daloy ng rebisyon ng C# at JavaScript. Nagpakita ang deterministikong JavaScript stream ng rebisyong sinundan ng error sa Edge ng error at iniwan ang badge ng editor sa katayuang `running`, hindi `error`. Nananatiling hindi naaayos ang pangangasiwa ng shared UI sa estado ng error at ang matagumpay na regression test sa browser. | — |
| C18 | Part 9 / mahabang audio | May malalaking bahaging hindi naisama sa mga default na transkripsyon ng Python at JavaScript kahit umabot ang mga ito sa huling pangungusap. | Modelo / gawi ng SDK | Mataas | Natuklasan sa paghahambing ng CPU sa anim na file at tatlong track na napabuti ng 15 segundong chunk ang score ng isang mahabang file ngunit lubhang pinababa ang dalawa pa. Pinanatili ang 30 segundong chunk at nagdagdag ng gabay para sa mga mag-aaral; hindi pa nabeberipika ang sanhi, maaasahang estratehiya sa chunking at mas malawak na pagkakapantay-pantay. | — |

Naka-link ang mga makasaysayang kilalang isyu 1–3 at 5 sa mga ulat sa upstream na isinara bilang kumpleto; hindi pinatutunayan ng mga pagsasarang iyon na napatunayan ang kasalukuyang SDK sa Snapdragon hardware. Kasama sa kasalukuyang package ng SDK 2.5.0 ang mga `net8.0`, `net9.0` at `netstandard2.0` assembly. Hindi pa nabeberipika ang isyu sa JavaScript Whisper at walang kumpirmadong katugmang link ng issue.

## Pagsusuri sa seguridad

Sinuri sa isang pribado at nakatuong pagsusuri ang refresh at mga kaugnay na hangganan ng repository. Walang natukoy na isyung partikular sa refresh na mapagsasamantalahan. Walang nahanap na tugma sa regex scan ng mga commit patch ng branch para sa mga sinubok na pattern ng pribadong key, token at connection string; hindi saklaw ang binary content at mga format ng lihim na hindi nakilala. Sinuri ng mas naunang pagsusuri sa history ang 1,654 text blob ngunit nilaktawan ang 611 binary blob at dalawang blob na lampas 2 MiB. Hindi kapalit ng nakalaang full-history scan para sa mga lihim ang alinmang pagsusuri.

Sinaklaw ng mga query sa GitHub Advisory Database ang 359 natatanging bersyon mula sa lokal na kapaligiran ng pagpapatunay ng Python at sa naka-cache na dependency graph ng npm at NuGet. Pribadong itinabi ang mga resulta para sa pagsusuri ng mga maintainer. Mga snapshot ito ng mga nalutas na bersyon, hindi pagsusuri sa bawat bersyong pinapayagan ng mga manifest o sa lahat ng dependency na partikular sa platform. Hindi matukoy ang mga setting ng seguridad ng repository.

## Mga sanggunian

- [Sanggunian ng Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Gabay sa migration ng Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Gabay sa native audio ng Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Gabay sa pag-compile ng custom na modelo ng Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Tagabuo ng modelo ng ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Mga inirerekomendang susunod na hakbang

1. Patunayan ang pangunahing C# na mga default na modelo ng proyekto at isaalang-alang ang mga mas bagong release ng Agent Framework matapos suriin ang mga tala ng release ng mga ito.
2. Patakbuhin ang bawat sample ng default na modelo at lahat ng Zava backend sa Windows at macOS, kabilang ang streaming, mga rebisyon, pagsusuri, transkripsiyon, at kalidad ng mga resulta ng tool call. Itala ang baryante ng modelo at hardware.
3. Patunayan ang buong proseso ng conversion at pagpaparehistro ng Qwen3, o palitan ito ng kasalukuyang recipe na napatunayan na.
4. Suriing muli ang mga dating kilalang isyu gamit ang nauukol na hardware. Kumpletuhin ang magkakahiwalay na gawain para sa mga isyu, pull request, at pribadong seguridad bago sabihing napatunayan ang buong repository.
5. Magdagdag ng workflow para sa pull request na hindi nangangailangan ng modelo sa Windows at macOS na nagbabalik ng mga dependency, nagko-compile at nagsusuri ng Python, nagpapatakbo ng mga nakatuong test sa Python at JavaScript, sumusuri sa syntax ng JavaScript, at bumubuo sa tatlong C# proyekto. Magdagdag ng# smoke test.

## Listahan ng mga aksiyon para sa maintainer

- **Mga pull request:** Walang nakabukas na pull request sa naunang snapshot. Bukas na ngayon ang refresh bilang #31; suriin ang mga nakalistang kakulangan sa pagpapatunay bago ito i-merge.
- **Mga isyu:** Hilingin sa mga nag-ulat ng #29 at #30 na subukang muli ang kani-kanilang pag-install. Suriin ang #7 migration bago magpasiyang isara ito. Walang iminumungkahing pagsasara o pag-merge nang walang kumpirmasyon ng maintainer.
- **Upstream:** May link sa gabay ng Microsoft Learn para sa mga custom na modelo papunta sa hindi magamit na repository ng mga recipe ng Olive. Iulat sa upstream ang link na ito sa dokumentasyon matapos kumpirmahin ang angkop na channel; walang iniulat na upstream na isyu.
- **Kalusugan at seguridad ng komunidad:** Isaalang-alang ang karaniwang gabay ng Microsoft para sa `SECURITY.md` at kontribusyon./Hindi natukoy ang mga setting ng seguridad ng repository. Dapat tiyakin at paganahin ng isang maintainer, kung naaangkop, ang mga alerto at update sa seguridad ng Dependabot, pag-scan ng mga lihim kasama ang proteksiyon sa push, at CodeQL.
- **Mga lihim:** Walang nakalaang pag-scan ng buong history para sa mga lihim, kaya walang mahihinuha tungkol sa pag-ikot ng mga ito.
- **Mga runtime at modelo:** Kumpletuhin ang pagpapatakbo ng mga default na modelo, lalo na ang mga kaso ng native JavaScript allocation at pagpili ng C# provider; hindi pa napatutunayan ang mga pagpapatakbo sa macOS at NPU. Suriin nang hiwalay ang mga mas bagong bersyon ng Agent Framework.

### Mga burador ng ulat sa upstream

Mga burador lamang ang mga posibleng ulat na ito sa upstream. Kumpirmahin ang tamang repository at ulitin ang pag-uugali bago magsumite.

**Paglalaan ng context sa native JavaScript**

> **Pamagat:** Sinusubukan ng native chat ng default na Phi-3.5 ang malaking paglalaan ng cache ng context
>
> Sa Windows x64, na-load ng Foundry Local JavaScript SDK 2.5.0 ang `Phi-3.5-mini-instruct-generic-cpu:2`, ngunit `ChatSession.processStreamingRequest()` nabigo itong maglaan ng key-value cache para sa context na may 131,072 token. Hindi nagresulta sa napatunayang matagumpay na pagpapatakbo ang limitasyon sa output. Pakilinaw kung paano lilimitahan ang paglalaan ng native context at kung inaasahan ba ang iniulat na haba ng context ng modelo.

**Pagpili ng modelo na isinasaalang-alang ang C# provider**

> **Pamagat:** Napili ang baryante ng TensorRT RTX matapos mabigo ang pag-set up ng CUDA provider
>
> Sa Windows x64 gamit ang Foundry Local C# SDK 2.5.0, nabigo ang pag-download ng CUDA provider habang nairehistro ang ibang provider. Pinili ng default na `phi-3.5-mini` lookup ang baryante ng TensorRT RTX, ngunit nabigo naman ang pag-load nito dahil nawawala ang `onnxruntime-genai-cuda.dll` . Pakilinaw kung paano dapat pumili ang mga application ng magagamit na baryante matapos ang bahagyang pag-set up ng provider.

**Link sa dokumentasyon para sa custom na modelo**

> **Pamagat:** May link ang gabay sa pag-compile ng custom na modelo sa hindi magamit na mga recipe ng Olive
>
> May link ang gabay sa pag-compile ng custom na modelo ng Foundry Local papunta sa repository ng mga recipe ng Olive na nagbalik ng HTTP 404 nang suriin ito. Pakikumpirma ang kasalukuyang lokasyon ng mga recipe at i-update ang link. Pansamantalang alternatibo ang link ng workshop papunta sa dokumentasyon ng Olive.

**Metadata ng tagal ng audio sa JavaScript**

> **Pamagat:** Linawin ang metadata ng tagal na ibinabalik ng native na transkripsiyon ng audio
>
> Sa pagsusuri sa Windows x64 na cache lamang gamit ang Foundry Local JavaScript SDK 2.5.0 at `whisper-tiny`, nagbalik ang isang maikling WAV ng teksto ng transkripsiyon ngunit walang nakitang tagal ng audio. Pakikumpirma kung inaasahan ang metadata ng tagal at, kung oo, idokumento kung paano ito makukuha. Ulitin ang pagsusuri gamit ang kasalukuyang SDK bago magsumite.

**Mga bahaging hindi nasasama sa mahabang audio ng Whisper**

> **Pamagat:** Maaaring hindi maisama ng Whisper medium ang karamihan sa 30 segundong kahilingan sa audio
>
> Sa Windows x64 gamit ang Python SDK 2.5.0 at `openai-whisper-medium-generic-cpu:4`, ang 30–60 segundong pagitan ng `zava-full-project-walkthrough.wav` ng workshop ay nagbalik lamang ng `the` kapag pinili ang English. Mas maraming pananalita ang naibalik ng dalawang magkahiwalay na kahilingan na tig-15 segundo para sa parehong pagitan. May mga bahaging hindi rin naisama sa buong output ng mga hindi binagong sample sa Python at JavaScript. Pakisiyasat ang inaasahang haba ng kahilingan at kung partikular sa baryante ng modelo o runtime ang ganitong pag-uugali. Burador ito; walang iniulat na upstream na isyu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->