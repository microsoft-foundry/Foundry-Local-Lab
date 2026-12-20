# Ripoti ya uthibitishaji: SDK na uboreshaji wa maudhui

## Wigo na muhtasari

Ripoti hii inahusu warsha ya Foundry Local yenye chanzo cha Kiingereza, sampuli na rasilimali za usambazaji. Inaorodhesha ukaguzi uliokamilishwa na maeneo ambayo hayakuweza kuthibitishwa. Tafsiri zilizozalishwa hazijajumuishwa.

- Imesasishwa Python, JavaScript na C# Mifano ya SDK na mwongozo wa Kiingereza; tafsiri zilizozalishwa hazikuhaririwa.
- Kwenye Windows x64, mifano kadhaa ya Python iliendeshwa kwa kutumia modeli ndogo iliyohifadhiwa kwenye akiba. Tathmini za modeli chaguomsingi zilikamilisha kadi zote mbili za alama za visa vitano katika nyimbo zote tatu; majibu ya mwisho ya Python na JavaScript ya kutumia zana hayakuwa sahihi licha ya miito ya zana kufanikiwa.
- Majaribio ya urejeshaji wa Python na majaribio ya JavaScript ya miito ya zana yaliyotumia mock yalifaulu. Miradi yote mitatu ya C# ilifaulu ujenzi mkali baada ya kuchagua Agent Framework 1.28.0 kwa mradi mkuu. Uendeshaji tofauti wa JavaScript ulijaribu SDK, matumizi ya zana na mchakato wa Zava wenye mipaka kwa kutumia modeli iliyohifadhiwa kwenye akiba.
- macOS, Windows ARM64/NPU, ubadilishaji wa modeli maalum, majaribio kamili ya modeli chaguomsingi na mchakato mzima wa UI ya Zava bado havijathibitishwa.

## Mazingira ya majaribio

Uendeshaji wa moja kwa moja ulioangaliwa ulitumia Windows x64 kwenye Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 na Python SDK 2.5.0. Python Agent Framework ilikuwa `1.0.0b261106`, na OpenAI Python SDK ilikuwa 2.54.0. Faili ya manifest ya warsha iliyosakinishwa inaruhusu anuwai ya matoleo; haya ndiyo matoleo yaliyojaribiwa kwa hakika.

Wheel ya Python SDK 2.3.1, ambayo ndiyo kiwango cha chini kinachoruhusiwa na manifest, hutangaza uingizaji wa sauti unaotumiwa na sampuli ya Whisper. Ukaguzi huo tuli hautathibitishi kuwa sampuli inaendeshwa na toleo hilo la zamani.

Ukaguzi wa JavaScript ulitumia Node.js 24.24.0 na OpenAI JavaScript SDK 4.104.0. Uendeshaji wa awali ulitumia Foundry Local JavaScript SDK 1.2.4. Ukaguzi wa baadaye wa akiba pekee ulitumia SDK 2.5.0 pamoja na ONNX Runtime 1.32.0 na ONNX Runtime GenAI 0.20.0 zilizorejeshwa kando katika eneo la muda la kipindi. Ukaguzi wa ujenzi wa C# ulitumia .NET SDK 10.0.405.

Majaribio ya awali ya mazungumzo ya Python ya moja kwa moja yalibadilisha jina la utani la modeli na akiba kwenye kumbukumbu ili kutumia toleo la `qwen2.5-0.5b` CPU lililohifadhiwa kwenye akiba. Faili za sampuli bado hutumia majina yao ya utani yaliyoandikwa kwenye nyaraka. Majaribio ya Whisper yaliyofaulu yalitumia `whisper-tiny`, si chaguomsingi ya sampuli `whisper-medium`; majaribio ya baadaye ya modeli chaguomsingi yameorodheshwa hapa chini.

Uendeshaji wa moja kwa moja wa C# ulitumia nakala ya kipindi cha mradi mkuu yenye utegemezi sawa na mradi wa warsha. Nakala hiyo ilitumia modeli za `qwen2.5-0.5b` au `whisper-tiny` CPU zilizohifadhiwa kwenye akiba, iliruka upakuaji wa watoa huduma wa utekelezaji na ikashindwa badala ya kupakua modeli iliyokosekana. Hauthibitishi majina ya utani chaguomsingi au usanidi wa uanzishaji ambao haujabadilishwa.

Kwenye nakala hiyo, `dotnet run --no-build --project <copy> -- <command>` ilikamilika kwa mafanikio kwa `chat`, `rag`, `agent`, `multi`, `toolcall` na `whisper` (kwa kutumia `samples/audio/zava-customer-inquiry.wav` zilizopitishwa waziwazi). Amri ya `eval` ilisitisha utekelezaji baada ya matokeo sita kutokana na JSON batili ya jaji. Mchakato kumalizika kwa mafanikio hakuthibitishi ubora wa majibu.

Dashibodi ya mwisho ya C# pia ilijaribiwa katika nakala ya kipindi kwa kutumia modeli ndogo iliyohifadhiwa kwenye akiba, huku vipakuliwa na majaribio ya kurudia vikiwa vimezimwa, na vidokezo pamoja na vikomo vya tokeni vikiwa vifupi zaidi. Mchakato ulikamilika, lakini makala ilikatizwa na ilikuwa na madai yasiyo sahihi. Nakala hiyo iliundwa bila metadata ya SourceLink kwa kuwa haikuwa ndani ya hifadhi ya Git; mradi halisi ulikuwa tayari umefaulu ujenzi mkali.

Uendeshaji wa moja kwa moja wa JavaScript ulitumia nakala zilizotengwa na nakala ya ndani ya `qwen2.5-0.5b`. Kwa mradi wa mwisho, nakala zilibadilisha jina la utani chaguomsingi kwa modeli hiyo ya CPU, zikahitaji modeli iliyokuwa tayari imehifadhiwa kwenye akiba, zikazima upakuaji na majaribio ya kurudia, na kufupisha vidokezo pamoja na vikomo vya tokeni. Nakala ya wavuti pia ilitumia mlango wa muda wa loopback. Mchakato wa CLI wenye mipaka ulirudiwa kwa SDK 2.5.0. Uendeshaji huu hauthibitishi tabia ya modeli chaguomsingi, mzunguko kamili wa maoni au ubora kamili wa majibu.

## Orodha ya vitu

Orodha inahusu faili zinazofuatiliwa zenye chanzo cha Kiingereza na inaonyesha majaribio maalum, si ufunikaji kamili wa majaribio. Tarehe za commit ya mwisho zinahusu tawi hili. Tafsiri zilizozalishwa na picha zilizotafsiriwa hazijajumuishwa.

| Njia | Aina | Lugha/ya utekelezaji | Faili ya utegemezi | Majaribio | Commit ya mwisho |
|---|---|---|---|---|---|
| `.gitignore` | Usanidi | Mbalimbali | — | N/A | 2026-03-10 |
| `AGENTS.md` | Nyaraka | Markdown/maandishi | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Nyaraka | Markdown/maandishi | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Nyaraka | Markdown/maandishi | — | N/A | 2026-12-13 |
| `LICENSE` | Nyaraka | Markdown/maandishi | — | N/A | 2026-03-06 |
| `README.md` | Nyaraka | Markdown/maandishi | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Nyaraka | Markdown/maandishi | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Hapana | 2026-12-13 |
| `csharp/BasicChat.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Hapana | 2026-12-13 |
| `csharp/MultiAgent.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Hapana | 2026-12-13 |
| `csharp/Program.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Hapana | 2026-03-11 |
| `csharp/RagPipeline.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Hapana | 2026-12-13 |
| `csharp/SingleAgent.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Hapana | 2026-12-13 |
| `csharp/ToolCalling.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Hapana | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Sampuli | .NET | `csharp/csharp.csproj` | Maalum | 2026-12-13 |
| `csharp/csharp.csproj` | Usanidi | .NET | `csharp/csharp.csproj` | Hapana | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Rasilimali | Picha | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Rasilimali | Picha | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Rasilimali | Picha | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Rasilimali | Picha | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Rasilimali | Picha | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Rasilimali | Picha | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Rasilimali | Picha | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Rasilimali | Picha | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Rasilimali | Picha | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Sampuli | Node.js | `javascript/package.json` | Maalum | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Jaribio | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Sampuli | Node.js | `javascript/package.json` | Hapana | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Sampuli | Node.js | `javascript/package.json` | Hapana | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Sampuli | Node.js | `javascript/package.json` | Maalum | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Jaribio | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Sampuli | Node.js | `javascript/package.json` | Maalum | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Jaribio | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Sampuli | Node.js | `javascript/package.json` | Hapana | 2026-12-13 |
| `javascript/foundry-local.mjs` | Sampuli | Node.js | `javascript/package.json` | Hapana | 2026-12-13 |
| `javascript/package.json` | Usanidi | Node.js | `javascript/package.json` | Hapana | 2026-12-13 |
| `labs/part1-getting-started.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Maabara | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Maabara | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Maabara | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Usanidi | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Sampuli | Python | `python/requirements.txt` | Maalum | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Sampuli | Python | `python/requirements.txt` | Hapana | 2026-12-13 |
| `python/foundry-local-rag.py` | Sampuli | Python | `python/requirements.txt` | Hapana | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Sampuli | Python | `python/requirements.txt` | Maalum | 2026-12-13 |
| `python/foundry-local-whisper.py` | Sampuli | Python | `python/requirements.txt` | Maalum | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Sampuli | Python | `python/requirements.txt` | Hapana | 2026-12-13 |
| `python/foundry-local.py` | Sampuli | Python | `python/requirements.txt` | Hapana | 2026-12-13 |
| `python/requirements.txt` | Usanidi | Python | `python/requirements.txt` | Hapana | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Jaribio | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Jaribio | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Jaribio | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Jaribio | Python | `python/requirements.txt` | Hapana/Haitumiki | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Jaribio | Python | `python/requirements.txt` | Hapana/Haitumiki | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Jaribio | Python | `python/requirements.txt` | Hapana/Haitumiki | 2026-12-13 |
| `samples/audio/README.md` | Rasilimali | Sauti/nyaraka | Tazama README ya sauti | Hapana | 2026-03-11 |
| `samples/audio/generate_samples.py` | Hati | Python | Tazama README ya sauti | Lengo maalum | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Rasilimali | Sauti/nyaraka | Tazama README ya sauti | Hapana | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Rasilimali | Sauti/nyaraka | Tazama README ya sauti | Hapana | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Rasilimali | Sauti/nyaraka | Tazama README ya sauti | Hapana | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Rasilimali | Sauti/nyaraka | Tazama README ya sauti | Hapana | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Rasilimali | Sauti/nyaraka | Tazama README ya sauti | Hapana | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Rasilimali | Sauti/nyaraka | Tazama README ya sauti | Hapana | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Jaribio | PowerShell | — | Hapana/Haitumiki | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Jaribio | .NET | `tests/WhisperChunkHarness.csproj` | Hapana/Haitumiki | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Usanidi | .NET | `csharp/csharp.csproj` | Hapana/Haitumiki | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Jaribio | Python | — | Hapana/Haitumiki | 2026-12-13 |
| `validate-npu-workaround.ps1` | Hati | PowerShell | — | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hapana | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hapana | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hapana | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hapana | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Programu | Python | `zava-creative-writer-local/src/api/requirements.txt` | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Usanidi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hapana | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Programu | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Usanidi | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Hapana | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Programu | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Usanidi | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Hapana | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Lengo maalum | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hapana | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hapana | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Usanidi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hapana | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hapana | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hapana | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hapana | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Lengo maalum | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Programu | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hapana | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Jaribio | .NET | — | Hapana/Haitumiki | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Jaribio | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Hapana/Haitumiki | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Jaribio | Node.js | — | Hapana/Haitumiki | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Jaribio | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hapana/Haitumiki | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Kiolesura cha mtumiaji | Kivinjari | — | Hapana | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Kiolesura cha mtumiaji | Kivinjari | — | Hapana | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Kiolesura cha mtumiaji | Kivinjari | — | Hapana | 2026-03-11 |

Hakuna `.github/` folda, mtiririko wa kazi wa CI wa hazina, usanidi wa Dependabot, mtiririko wa kazi wa CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` au `CONTRIBUTING.md` uliopatikana kwenye nakala iliyokaguliwa. Mipangilio ya hazina na vipengele vya usalama vya kiwango cha shirika havikuthibitishwa.

## Ramani ya maabara na msimbo

| Sehemu | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Mazoezi ya CLI | Mazoezi ya CLI | Mazoezi ya CLI |
| 2–3: SDK na gumzo | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Wakala mmoja | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Mawakala wengi | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Mradi wa mwisho wa Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Tathmini | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Miundo maalum | Amri za maabara na mifano iliyo ndani ya maandishi | Amri za maabara na mifano iliyo ndani ya maandishi | Amri za maabara na mifano iliyo ndani ya maandishi |
| 11: Kuitisha zana | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Kiolesura cha wavuti | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Hitimisho | Muhtasari | Muhtasari | Muhtasari |

Sehemu ya 12 hutumia faili zilizo chini ya `zava-creative-writer-local/ui/`. Sehemu ya 9 hutumia `samples/audio/`. Sehemu za 1, 10 na 13 hazina faili mahususi ya mfano kwa kila lugha. Faili zilizoorodheshwa zipo; ukaguzi huu hauthibitishi kwamba kila kipande cha msimbo kiliendeshwa.

## Matokeo kwa kila sehemu na lugha

| Sehemu | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Matoleo ya CLI, katalogi na amri za taarifa za modeli zilionekana kwenye Windows. Uendeshaji chaguomsingi wa modeli shirikishi haukukaguliwa tena. | CLI ileile. | CLI ileile. |
| 2–3: SDK na gumzo | Msimamizi wa SDK, upakiaji wa modeli, endpoint iliyogunduliwa kwa nguvu na gumzo lililotiririshwa vilifanya kazi kwa kutumia modeli ndogo iliyohifadhiwa kwenye akiba. | Nakala ya mfano wa gumzo asilia ya SDK 2.5.0, iliyowekewa kikomo cha kutumia akiba pekee, ilitiririsha jibu. Lakabu chaguomsingi haikujaribiwa katika uendeshaji huo, na jibu lilikuwa na makosa ya ukweli. | Mfano chaguomsingi wa gumzo ulifanya kazi kwa mafanikio baada ya kusanidi mtoa huduma. |
| 4: RAG | Mfano uliendeshwa kwa kutumia modeli ndogo iliyohifadhiwa kwenye akiba. Ubora wa matokeo haukupimwa kwa utaratibu. | Nakala ya SDK 2.5.0 yenye upeo uliowekewa mipaka iliendeshwa kwa kutumia modeli iliyohifadhiwa kwenye akiba, lakini ilijumuisha maelezo ya usakinishaji ambayo hayakuwapo kwenye muktadha uliorejeshwa. | Mfano chaguomsingi wa RAG uliendeshwa baada ya kusanidi mtoa huduma; ubora wa msingi wa majibu haukupimwa kwa utaratibu. |
| 5–6: Mawakala | Mifano ya wakala mmoja na mawakala wengi iliendeshwa kwa modeli ndogo iliyohifadhiwa kwenye akiba. Majibu kamili na yaliyotiririshwa ya Agent Framework yalionekana; kipindi cha zamu mbili kilikumbuka jina lililotolewa kwenye zamu ya kwanza. | Nakala zenye upeo uliowekewa mipaka za SDK 2.5.0 zilikamilisha miito ya wakala mmoja na mawakala wengi kwa kutumia modeli iliyohifadhiwa kwenye akiba; matokeo ya mawakala wengi yalikatizwa. | Mifano chaguomsingi ya wakala mmoja na mawakala wengi ilikamilika baada ya kusanidi mtoa huduma; ubora wa matokeo haukupimwa kwa utaratibu. |
| 7: Mradi wa mwisho wa Zava | Majaribio ya wakala bandia yanashughulikia kukubaliwa na raundi mbili za marekebisho. Mchakato kamili wa API ya moja kwa moja haukuendeshwa. | Nakala ya CLI iliyowekewa kikomo na kutumia modeli iliyohifadhiwa kwenye akiba ilikamilisha utafiti, utafutaji wa bidhaa, uandishi na uhariri kwa SDK 2.5.0. Mipangilio chaguomsingi na marekebisho havikujaribiwa. | Nakala ya kiweko iliyowekewa kikomo na kutumia modeli iliyohifadhiwa kwenye akiba ilikamilisha mchakato. Makala yake ilikatizwa na ilikuwa na makosa; mipangilio chaguomsingi na marekebisho bado hayajathibitishwa. |
| 8: Tathmini | Modeli chaguomsingi ilikamilisha kadi zote mbili za alama zenye visa vitano. Uendeshaji wa awali wa modeli ndogo ulisimama baada ya matokeo saba kwa sababu ya matokeo batili ya mwamuzi. | Modeli chaguomsingi ilikamilisha kadi zote mbili za alama zenye visa vitano. Uendeshaji wa awali wa modeli ndogo wenye upeo uliowekewa mipaka ulisimama baada ya matokeo moja kwa sababu ya matokeo batili ya mwamuzi. | Baada ya usanidi wa mtoa huduma kufanikiwa, modeli chaguomsingi ilikamilisha kadi zote mbili za alama zenye visa vitano. Uendeshaji wa awali wa modeli iliyohifadhiwa kwenye akiba ulisimama baada ya matokeo sita kwa sababu ya matokeo batili ya mwamuzi. |
| 9: Whisper | Chaguomsingi `whisper-medium` ya mfano ilirejesha maandishi ya faili zote sita za WAV kwa kutumia ugawaji wa vipande, lakini nakala ndefu ya sauti ilikuwa na sehemu zilizoachwa. Usahihi wa nakala nzima ya sauti haukutathminiwa. | Chaguomsingi `whisper-medium` ya mfano ilirejesha maandishi ya faili zote sita za WAV kwa kutumia ugawaji wa vipande, lakini nakala ndefu ya sauti ilikuwa na sehemu zilizoachwa. Usahihi wa nakala nzima ya sauti haukutathminiwa. | Nakala ya uthibitishaji iliyochagua CPU `whisper-medium` ilinakili sauti ya faili zote sita katika ulinganisho ulio hapa chini. Lahaja chaguomsingi ya CUDA ilipakiwa lakini unukuzi wa sauti ulishindwa kwenye faili ya kwanza kwa sababu vitegemezi vya wakati wa utekelezaji havikupatikana. |
| 10: Miundo maalum | Ubadilishaji, usajili na uelekezaji wa Qwen3 havikuendeshwa. | Uelekezaji wa modeli maalum haukuendeshwa. | Uelekezaji wa modeli maalum haukuendeshwa. |
| 11: Kuitisha zana | Modeli iliyohifadhiwa kwenye akiba iliomba `get_weather`; jibu lake la mwisho lilidai kimakosa kwamba kulikuwa na hitilafu. | Majaribio yanayotumia mifano bandia yanashughulikia mazungumzo ya matokeo ya zana na jibu la moja kwa moja. Uendeshaji wa SDK 2.5.0 uliotumia modeli iliyohifadhiwa kwenye akiba uliomba `get_weather`, lakini jibu lake la mwisho lilidai kimakosa kwamba kulikuwa na hitilafu. | Nakala ya uthibitishaji iliomba `get_weather`, lakini jibu lake la mwisho lilidai kimakosa kwamba kulikuwa na hitilafu. |
| 12: Kiolesura cha wavuti | Uendeshaji chaguomsingi wa FastAPI ulitiririsha NDJSON halali na maandishi ya mwandishi katika Edge, lakini haukufikia kihariri ndani ya dakika kumi. | Uendeshaji chaguomsingi wa wavuti ulitiririsha NDJSON halali na maandishi ya mwandishi katika Edge, lakini haukufikia kihariri ndani ya dakika kumi. | Uendeshaji chaguomsingi wa wavuti ulitiririsha NDJSON halali katika Edge na kufikia marekebisho yaliyoombwa na kihariri. Jibu lililofuata la kihariri halikuwa halali na kiolesura kilionyesha hitilafu; hata hivyo, beji zote zilibaki `done`. Kukamilika kwa mafanikio hakujathibitishwa. |

Sehemu ya 13 na maudhui mengine ya warsha ambayo hayakurekebishwa hayakujumuishwa katika ukaguzi huu wa marekebisho mahususi. Hali ya “haikuendeshwa” haimaanishi kuwa matokeo yamefaulu.

### Ukaguzi wa ziada kwa kutumia modeli chaguomsingi

Ukaguzi huu uliendeshwa kwenye Windows x64 huku upakuaji wa modeli na watoa huduma wa utekelezaji ukiwa umewezeshwa. Hauthibitishi matokeo kwenye mifumo au maunzi mengine.

| Eneo | Matokeo yaliyoonekana |
|---|---|
| Gumzo na RAG za Python | Mifano iliyoandikwa kwenye nyaraka ya `phi-3.5-mini` gumzo na RAG ilitoa majibu. Matokeo ya gumzo yaliyoelekezwa kwenye faili mwanzoni yalishindwa kutokana na usimbaji wa herufi wa kiweko cha Windows; kuweka `PYTHONUTF8=1` kuliruhusu gumzo kukamilika. Ubora wa majibu ya RAG haukupimwa kwa utaratibu. |
| Kuitisha zana kwa Python | Chaguomsingi `qwen2.5-0.5b` ya mfano iliomba zana ya hali ya hewa lakini ikatoa jibu la mwisho lisilo sahihi. Nakala ya ndani ya kipindi iliyobadilisha kidokezo pekee iliomba zana ya idadi ya watu na kurejesha milioni 8.8. Matokeo yaliyoelekezwa kwenye faili yalihitaji UTF-8. |
| Kuitisha zana kwa Python / Qwen3 | Nakala za kumbukumbu za ndani zilizotumia `qwen3-0.6b` ziliomba zana za hali ya hewa na idadi ya watu kwa vidokezo vyake husika. Zote mbili mwanzoni zilitoa majibu ya mwisho matupu. Uendeshaji uliofuata wa hali ya hewa kwa kutumia mfano uliosasishwa ulionyesha matokeo ya zana na kukamilika kwa hitilafu iliyoeleza wazi kuwa jibu lilikuwa tupu. |
| Kuitisha zana kwa Python / Phi-4-mini | Nakala iliyohifadhiwa kwenye kumbukumbu kwa kutumia `phi-4-mini` ilipakua na kupakia modeli, lakini ikarudisha ombi la kitendaji katika JSON ya maandishi kama jibu lake la moja kwa moja badala ya mwito wa zana uliopangwa. Zana haikutekelezwa. |
| Wakala wa Python na FastAPI | Majaribio ya awali ya kuanzisha kwa chaguo-msingi yalishindwa baada ya hitilafu za usafirishaji wa katalogi, na kuripoti kwamba modeli iliyochaguliwa haikupatikana. Hii si ushahidi kwamba lakabu hizo hazipo. Jaribio la baadaye la FastAPI lilipakia modeli ya chaguo-msingi na kutoa UI ya pamoja katika Edge isiyo na kichwa. Ombi la makala lilirudisha HTTP 200 na rekodi 789 halali za NDJSON, zikiwemo maandishi ya mwandishi yaliyotiririshwa; beji za mtafiti na masoko zilifikia `done`, huku za mwandishi zikiwa `running` na za mhariri `waiting`. Ombi halikukamilika ndani ya dakika kumi, kwa hivyo mzunguko wa maoni ya tathmini haukuthibitishwa. |
| Whisper ya Python | Jaribio la kwanza la chaguo-msingi la `whisper-medium` kuendesha lilishindwa baada ya hitilafu za usafirishaji wa katalogi. Jaribio la baadaye lililolindwa lilipakua modeli, likarudisha maandishi ya faili zote sita za WAV na kumaliza kwa mafanikio; faili ndefu zaidi iligawanywa katika vipande tisa, lakini matokeo yake yaliacha sehemu nyingi muhimu. Usahihi kamili wa unukuzi haukutathminiwa. |
| Tathmini ya Python | Baada ya jaribio la awali kusitishwa kwa sababu ya shinikizo la kumbukumbu, jaribio lililolindwa la `phi-3.5-mini` modeli ya CPU ya chaguo-msingi lilikamilisha kadi zote mbili za alama zenye visa vitano. Alama ya jumla ya msingi ilikuwa 0.95 na maalumu ilikuwa 0.97; modeli ya hakimu ilipa majibu yote kumi alama ya 5/5. Alama hizi za kiotomatiki hazithibitishi ubora wa majibu. |
| Gumzo la JavaScript | Modeli ya chaguo-msingi ya `phi-3.5-mini` ilipakuliwa na kupakiwa, lakini uzalishaji asilia ulishindwa ilipojaribu kutenga akiba ya key-value kwa muktadha wa modeli wa tokeni 131,072. Jaribio la pili lililotumia kikomo kidogo cha matokeo lilitoa jibu, lakini lilisitishwa kabla ya kuthibitisha kwamba limekamilika wakati ukaguzi wa wakati mmoja ulipokaribia kumaliza kumbukumbu iliyopatikana. Jaribio jingine lililolindwa lilisitishwa wakati kumbukumbu huru iliposhuka chini ya kizingiti cha usalama. Haijathibitishwa kuwa kikomo hicho ni suluhisho. |
| Tathmini ya JavaScript | Modeli ya chaguo-msingi ya `phi-3.5-mini` ilikamilisha kadi zote mbili za alama zenye visa vitano. Alama ya jumla ya msingi ilikuwa 0.95 na maalumu ilikuwa 0.97; modeli ya hakimu ilipa majibu yote kumi alama ya 5/5. Alama hizi za kiotomatiki hazithibitishi ubora wa majibu. |
| Kuitisha zana kwa JavaScript | Sampuli ya `qwen2.5-0.5b` chaguo-msingi iliomba zana ya hali ya hewa na kuonyesha matokeo yake yaliyoigizwa, lakini jibu la mwisho lilidai kimakosa kwamba kulitokea hitilafu. |
| Kuitisha zana kwa JavaScript / Qwen3 | Nakala iliyotengwa iliyobadilisha lakabu pekee kuwa `qwen3-0.6b` iliomba zana ya hali ya hewa na kuonyesha matokeo, kisha ikatoka ikiwa na hitilafu mpya ya jibu tupu iliyo wazi. |
| Kuitisha zana kwa JavaScript / Phi-4-mini | Nakala iliyotengwa iliyobadilisha lakabu pekee kuwa `phi-4-mini` ilisitishwa baada ya upakuaji wa modeli yake kutokamilika ndani ya dakika nane. Kuitisha zana hakukujaribiwa. |
| Whisper ya JavaScript | Sampuli ya chaguo-msingi ilitumia `openai-whisper-medium-generic-cpu:4`, ikarudisha maandishi ya faili zote sita za WAV na kumaliza kwa mafanikio. Rekodi ndefu zaidi iligawanywa katika vipande tisa; matokeo yake yalikuwa na sehemu zilizoachwa, na usahihi kamili wa unukuzi haukutathminiwa. |
| Wavuti ya JavaScript | Seva ya chaguo-msingi ilishindwa mwanzoni baada ya hitilafu za usafirishaji wa katalogi; jaribio la pili lilipakia modeli ya CPU ya chaguo-msingi na kutoa UI ya pamoja katika Edge isiyo na kichwa. Ombi la makala lilirudisha HTTP 200 na rekodi 724 halali za NDJSON, zikiwemo maandishi ya mwandishi yaliyotiririshwa; beji za mtafiti na masoko zilifikia `done`, huku za mwandishi zikiwa `running` na za mhariri `waiting`. Ombi halikukamilika ndani ya dakika kumi, kwa hivyo mzunguko wa maoni ya tathmini haukuthibitishwa. |
| C# gumzo, RAG na mawakala | Usanidi wa awali wa gumzo ulishindwa SDK ilipochagua modeli ya TensorRT RTX baada ya kushindwa kwa upakuaji wa mtoa huduma wa CUDA. Baada ya usanidi wa mtoa huduma kufanikiwa, amri zisizobadilishwa za `chat`, `rag`, `agent` na `multi` zilikamilika kwa `phi-3.5-mini-instruct-trtrtx-gpu:2`. Ubora wa matokeo haukupimwa kwa utaratibu. |
| C# wavuti | Jaribio la awali lilichagua lahaja ya TensorRT RTX baada ya kushindwa kwa upakuaji wa mtoa huduma wa CUDA; upakiaji wa modeli ulishindwa kwa sababu maktaba ya CUDA haikupatikana. Jaribio la baadaye lilimaliza usanidi wa mtoa huduma na kutoa UI katika Edge isiyo na kichwa. Ombi la makala lilirudisha HTTP 200 na rekodi halali 3,016 za NDJSON. Mhariri aliomba marekebisho, jambo lililosababisha utafiti na uandishi kurudiwa, lakini jibu lililofuata la mhariri halikuwa halali na UI ilionyesha hitilafu huku beji zote nne zikiwa `done`. |
| C# kuitisha zana | Katika jaribio la baadaye, usanidi wa mtoa huduma wa utekelezaji uliripoti mafanikio na `qwen2.5-0.5b` chaguo-msingi ilipakuliwa, lakini lahaja iliyochaguliwa ya OpenVINO NPU ilishindwa kupakiwa kwa sababu kitendaji cha majaribio cha ONNX Runtime hakikupatikana. Mwito wa zana na jibu lake la mwisho havikufikiwa. |
| C# tathmini | Baada ya usanidi wa mtoa huduma wa utekelezaji kuripoti mafanikio, `phi-3.5-mini-instruct-trtrtx-gpu:2` modeli ya chaguo-msingi ilikamilisha kadi zote mbili za alama zenye visa vitano. Alama ya jumla ya msingi ilikuwa 0.93 na maalumu ilikuwa 0.94; modeli ya hakimu ilipa majibu yote kumi alama ya 5/5. Alama hizi za kiotomatiki hazithibitishi ubora wa majibu. |
| C# Whisper | Chaguo-msingi la `whisper-medium` kupakua na `openai-whisper-medium-cuda-gpu:3` kupakia lilifanikiwa baada ya usanidi wa mtoa huduma. Unukuzi ulishindwa kwenye WAV ya kwanza: runtime iliripoti kuwa `nvrtc64_120_0.dll` haikupatikana na hitilafu ya grafu ya cuDNN Flash Attention. |
| Kisakinishi cha Part 10 | `onnxruntime-genai` 0.20.0 ilisakinishwa, lakini usaidizi wa kisakinishi ulishindwa kwa sababu `onnx_ir` haikupatikana. Kusakinisha mahitaji ya awali ya kisakinishi kutoka chanzo cha vifurushi kilichosanidiwa kulikumbwa na muda kuisha wa TLS na kutolingana kwa uadilifu wa kifurushi. Jaribio moja lililofuata lilishindwa tena katika ukaguzi wa uadilifu; halikupitishwa kwa kulazimisha. Usanidi wa modeli ya Hugging Face ulipatikana, lakini ubadilishaji, usajili wa akiba na uelekezaji wa hitimisho havikuendeshwa. |

### Ufuatiliaji wa sauti ndefu wa Part 9

Majaribio ya awali ya chaguo-msingi kwa Python na JavaScript yote yaliacha sehemu nyingi muhimu kutoka `zava-full-project-walkthrough.wav` licha ya kuchapisha sentensi ya mwisho. Ukaguzi tofauti wenye mipaka kwa Python SDK 2.5.0 ulitumia `openai-whisper-medium-generic-cpu:4` lahaja ileile ya modeli na chaguo la Kiingereza kwenye sehemu ya sekunde 30–60 ya rekodi. Ulirudisha `the`. Kugawa muda huohuo katika maombi mawili ya sekunde 15 kulirudisha sehemu kubwa zaidi ya maneno katika maandishi rejea ya jenereta. Sehemu hii moja haikuthibitisha ukubwa wa kipande unaotegemeka.

Kabla ya jaribio la baadaye la A/B, ulinganisho ulifafanua **ukumbukaji wa maneno kwa mpangilio** kuwa mfuatano mdogo zaidi wa pamoja wa maneno wa tokeni za alfanumeriki za ASCII zilizoandikwa kwa herufi ndogo, ukigawanywa kwa idadi ya tokeni za marejeo katika `samples/audio/generate_samples.py`. Hupuuza tofauti za herufi kubwa na alama za uandishi lakini haibadili namba zilizosemwa au majina ya bidhaa kuwa umbo sanifu; hupima mwingiliano wa maneno, si maana au usahihi wa ukweli. Mabadiliko ya sekunde 15 yalihitaji uboreshaji wa angalau 0.05 katika wastani usiopimwa kwa uzito wa faili sita katika kila mkondo uliokamilika, bila faili yoyote kupungua kwa zaidi ya 0.02. Hizi ni vigezo vya vitendo vya awali, si dhamana za takwimu.

Nakala za Python, JavaScript na C zilizohifadhiwa ndani ya kipindi# zilichakata faili sita za WAV zilizojumuishwa kwenye hifadhi kwenye Windows x64 kwa SDK 2.5.0, Kiingereza na `openai-whisper-medium-generic-cpu:4`, mara moja kwa vipande vya sekunde 30 na mara moja kwa vipande vya sekunde 15. Nakala zilitumia akiba ya modeli ya kipindi; C# ilichagua wazi lahaja ya CPU na kuruka upakuaji wa watoa huduma. Kundi lake la sekunde 15 lilifikia faili ya mwisho kabla ya ulinzi wa dakika tano kulisimamisha; faili hiyo ilikamilishwa kando katika kipindi kipya kwa modeli na ukubwa uleule wa kipande. Alama za ukumbukaji zilizozungushwa zilikuwa sawa katika mikondo yote mitatu:

| Rekodi | sekunde 30 | sekunde 15 |
|---|---:|---:|
| Ombi la mteja | 1.000 | 1.000 |
| Maelezo kamili ya mradi | 0.717 | 0.752 |
| Tathmini ya bidhaa | 0.926 | 0.543 |
| Upangaji wa mradi | 0.876 | 0.570 |
| Simu ya usaidizi | 0.988 | 0.988 |
| Maandalizi ya warsha | 0.940 | 0.933 |
| **Wastani usiopimwa kwa uzito** | **0.908** | **0.798** |

Vipande vifupi viliboresha alama ya faili ndefu lakini viliipunguza kwa kiasi kikubwa katika faili nyingine mbili, kwa hivyo kigezo kilichotangazwa mapema hakikufaulu na sampuli zilibaki na vipande vya sekunde 30. Haya ni majaribio ya mara moja kwa kila mpangilio kwenye lahaja moja ya CPU, huku faili ya mwisho ya C# ikiendeshwa kando; hayathibitishi usawa wa jumla, usahihi au sababu ya sehemu zilizoachwa. Kagua unukuzi kamili ukilinganisha na rekodi zake.

### Ulinganisho wa marudio wa Part 8

Tathmini moja ya ziada ya modeli ya chaguo-msingi isiyobadilishwa iliendeshwa kwa mfuatano katika kila mkondo kwenye mashine ileile ya Windows x64, kwa kutumia mkusanyiko uleule wa data, matoleo ya kidokezo, matoleo ya SDK na lahaja za modeli kama majaribio yaliyokamilika hapo juu. Python na JavaScript zilitumia `Phi-3.5-mini-instruct-generic-cpu:2`; C# ilitumia `phi-3.5-mini-instruct-trtrtx-gpu:2`. Marudio yote matatu yalikamilika.

Kabla ya marudio, ukaguzi huu ulifafanua viwango vya vitendo vya uchunguzi kwa alama zilizoonyeshwa na kuzungushwa: tofauti kamili isiyozidi 0.05 kwa alama za jumla, 0.10 kwa kila alama ya kanuni, na pointi moja kwa kila alama ya hakimu ya 1–5. Kizingiti cha jumla ni kipimo cha tofauti ya asilimia tano; kizingiti cha kanuni huruhusu mabadiliko madogo katika ufunikaji wa maneno muhimu ya viwango tofauti, na kizingiti cha hakimu huruhusu hatua moja ya kipimo cha mpangilio. Haya ni machaguo ya ulinganisho, si mipaka iliyothibitishwa kitakwimu wala dhamana za ubora.

| Mkondo | Jumla ya msingi: la kwanza → marudio | Jumla maalumu: la kwanza → marudio | Ulinganisho kwa kila kisa |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Alama zote kumi za kanuni, alama za hakimu, sehemu za maneno muhimu na urefu/na ukaguzi wa maneno yaliyopigwa marufuku havikubadilika. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Alama zote kumi za kanuni, alama za hakimu, sehemu za maneno muhimu na urefu/na ukaguzi wa maneno yaliyopigwa marufuku havikubadilika. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Alama saba kati ya kumi za kanuni zilibadilika; tatu zilizidi uvumilivu wa kisa wa 0.10. Alama zote kumi za hakimu zilibaki 5/5, na ukaguzi wa urefu haukubadilika. Ukaguzi mmoja wa maneno yaliyopigwa marufuku ulibadilika kutoka kufeli hadi kufaulu. |

Kwa C#, alama za kanuni zilizobadilika zilikuwa: visa vya msingi 2: 0.87 → 1.00, 3: 0.93 → 0.87 na 4: 0.87 → 1.00; visa maalumu 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 na 4: 0.67 → 0.93. Mabadiliko ya ukaguzi wa maneno yaliyopigwa marufuku yalitokea katika kisa maalumu cha 4. Mabadiliko yote ya alama za jumla yalikuwa ndani ya kigezo cha 0.05; C# tofauti za kiwango cha kisa zilizidi kigezo chake cha alama ya kanuni licha ya matokeo ya jumla. Sampuli hazifafanui kizingiti cha jumla cha kufaulu kwa kila kisa.

Haya ni matokeo ya majaribio mawili kwa kila mkondo, si uthibitisho wa urudiwaji wa jumla au usahihi wa ukweli. Alama zilizoonyeshwa kuwa sawa hazithibitishi kwamba majibu ya modeli yalikuwa sawa.

## Ukaguzi na vikwazo

| Ukaguzi | Matokeo |
|---|---|
| `python -m unittest discover -s python/tests -v` | Majaribio kumi na tano mahususi ya Python yalifaulu, yakiwemo utoaji wa matokeo ya zana na ushughulikiaji wa jibu tupu, ushughulikiaji wa hitilafu za jenereta ya sauti, uchanganuzi wa hakimu, kugawa WAV ndefu vipande, usafishaji wa mtiririko wa mwandishi na uundaji wa fremu za marekebisho za mpangaji. |
| Ukaguzi wa urejeshaji wa mhariri wa Capstone | Majaribio mawili ya Python, majaribio mawili ya JavaScript na# mfumo wa majaribio hufunika maamuzi ya mhariri yaliyokubaliwa, yaliyorekebishwa na yasiyo sahihi. Majaribio ya Python na JavaScript pia hufunika matukio ya hitilafu katika njia za awali na za marekebisho. Miradi yote miwili ya C# ya capstone iliundwa huku maonyo yakichukuliwa kama hitilafu. |
| Ukaguzi wa urejeshaji wa kugawa WAV vipande | Majaribio tisa yaliyosanidiwa ya mikondo mbalimbali yalifaulu, yakiwemo vichwa vya faili sita za WAV zilizojumuishwa, vipande vya kawaida na vilivyoongezwa nafasi, uhifadhi wa PCM ulio sawa byte kwa byte na kukataa ingizo lisilo sahihi katika JavaScript na C#. Jaribio la JavaScript pekee lilifaulu kwa majaribio manne na kuruka visa vitano vya mikondo mbalimbali wakati mifumo ya majaribio haikuwa imesanidiwa. |
| Ukusanyaji wa Python | Faili zote 20 za Python za chanzo cha Kiingereza zilizofuatiliwa zilikusanywa kwa kutumia njia za matokeo zilizotengwa na fupi. |
| Ukaguzi wa haraka wa wavuti ya Python | Kwa mawakala wa kuiga, mteja wa majaribio wa FastAPI ulirudisha faili zinazolingana za UI ya pamoja na rekodi 30 halali za NDJSON kwa ombi la makala lenye marekebisho mawili. Hili halikujaribu modeli au kivinjari halisi. |
| `node --test` kwenye majaribio ya kuitisha zana na tathmini | Majaribio matano yalifaulu dhidi ya usakinishaji uliotengwa wa SDK 2.5.0, yakiwemo jaribio la urejeshaji lililoongezwa la jibu tupu; majibu ya API yaliigwa. |
| Ukaguzi wa vitegemezi vya JavaScript | Usakinishaji wa majaribio wa faili zote mbili za usanidi wa JavaScript ulipata SDK 2.5.0 na masharti ya vitegemezi yaliyotangazwa. Maswali ya ushauri kwa grafu zote mbili zilizopatikana hayakuripoti matokeo; ukamilifu wa chanzo cha ushauri haujulikani. Hakuna faili za kufunga vitegemezi za hifadhi zilizozalishwa. |
| `node --check` | Faili zote 18 za JavaScript zilifaulu ukaguzi wa sintaksia. Baada ya kurejesha mzigo asilia unaolingana katika eneo la majaribio, uchunguzi uliotengwa wa SDK na majaribio yaliyochaguliwa kwa modeli zilizohifadhiwa kwenye akiba yalianza kwa mafanikio. |
| Ukaguzi wa haraka wa wavuti ya JavaScript | Nakala iliyotengwa ilianza kwa kutumia `node --no-warnings server.mjs` na modeli iliyohifadhiwa kwenye akiba. Ombi lenye kikomo `POST /api/article` lilirudisha 200 pamoja na matukio ya mchakato na sehemu ya maandishi ya mwandishi. Baada ya kurekebisha njia, `GET /` na `GET /app.js` zilirudisha 200 na kuendana na faili za UI ya pamoja; ombi la POST halikurudiwa. |
| `dotnet build -warnaserror` | Miradi yote miwili ya capstone ilirejeshwa na kujengwa baada ya kusasisha tegemezi za ujenzi. Mradi mkuu ulirejeshwa na kujengwa kwa Agent Framework 1.28.0 na OpenAI 2.15.0. Toleo la 1.29.0 lilikuwa limechaguliwa kuwa toleo thabiti la hivi karibuni lakini halikupatikana kutoka chanzo kilichosanidiwa (`NU1102`); tabia yake wakati wa utekelezaji haikuthibitishwa. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Amri iliripoti kuwa hakuna vifurushi vilivyo hatarini kwa kutumia vyanzo vya sasa. Hii haithibitishi kuwa vyanzo vina hifadhidata kamili ya ushauri wa usalama. |
| Mkusanyiko wa uoanifu wa mradi mkuu | Nakala ya kipindi cha sasa iliyoundwa kwa katalogi ya Sehemu ya 2, vijisehemu vya mazungumzo vya Sehemu ya 5 na vijisehemu vya vichwa vya habari vya Sehemu ya 6 kwa kutumia Agent Framework 1.28.0. Harness tofauti ilifaulu katika visa 12 vya kichanganua-maamuzi dhidi ya nakala hii. |
| C# ukaguzi wa no-RID | Kwenye Windows x64, nakala ya mradi ya kipindi cha sasa bila sifa ya `RuntimeIdentifier` ilijengwa bila makosa. Kisha iliendesha mazungumzo kwa kutumia modeli iliyohifadhiwa kwenye akiba na SDK 2.5.0; ARM64 na macOS bado havijathibitishwa. |
| Ruff | Sampuli za Python, majaribio, jenereta ya sauti na API ya mradi wa mwisho zilifaulu `ruff check` baada ya kutatua matatizo tisa. |
| Nyaraka | Ukaguzi wa viungo vya ndani vya Markdown na HTML, marejeleo ya picha na viambatisho vya ndani haukupata hitilafu katika marejeleo 136. Baada ya kurekebisha kiungo cha jukwaa, URL 58 za umma na viambatisho vilivyorejelewa vilijibu kwa mafanikio. Mifano tisa ya ndani, vitambulisho vitatu vya nafasi ya majina ya XML na URL moja ya huduma ya vifurushi viliondolewa kwenye ukaguzi. Ukaguzi huu haujumuishi kila aina ya kiungo cha Markdown wala kutekeleza kila kijisehemu. |
| Vipengee vya picha na sauti | Picha zote 18 zinazofuatiliwa zilichanganuliwa kama SVG au zilifaulu ukaguzi wa PNG CRC na mtiririko wa picha. Faili zote sita za WAV zinazofuatiliwa zilikuwa na vichwa vinavyosomeka. Jaribio la muda kwenye Windows lilizalisha faili sita za WAV kwa kutumia pyttsx3 2.99; hati iliyosasishwa ilizalisha na kukagua kando faili moja fupi ya WAV na kuiruka ipasavyo ilipoendeshwa tena. |
| CLI ya Mermaid | Usakinishaji wa majaribio wa manifesti ya mzizi uliozima hati ulitengeneza mchoro mdogo wa majaribio kuwa SVG kwa kutumia kivinjari cha Edge cha ndani kilichokuwepo. Hazina haina faili za `.mmd` chanzo zinazofuatiliwa. |
| Vipengee vilivyotengenezwa | Hakuna faili zilizotafsiriwa, vipengee vya modeli au sauti iliyotengenezwa vilivyojumuishwa kwenye commit za uboreshaji. |
| Hati ya uthibitishaji wa NPU | `tests/validate-npu-workaround.tests.ps1` ilifaulu katika hali za mafanikio na hitilafu zilizoigwa kwenye Windows PowerShell na PowerShell 7. Kwenye Windows x64, ukaguzi halisi wa awali ulisimama kwenye `NU1102` kabla ya kuendesha sampuli; utekelezaji wa NPU haukuthibitishwa. |

Ombi la kwanza la Python Whisper bila kugawa vipande lilikata rekodi ya sekunde 34.9. Kwa kugawa vipande, rekodi ya sekunde 251.8 ilifikia sentensi yake ya mwisho. Mitiririko yote mitatu ilirejesha maandishi ya rekodi zote sita zilizojumuishwa kwa kutumia nakala za uthibitishaji za `whisper-tiny` akiba pekee. Huu ni ushahidi wa uboreshaji wa ushughulikiaji, si jaribio kamili la ubora wa unukuzi au ulinganifu wa lugha mbalimbali. JavaScript na C# sasa hutambua vipande vya umbizo la RIFF na data; Python hutumia kichanganuzi cha kawaida cha `wave` .

Kwa ukaguzi wa faili sita, amri zilikuwa `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` na `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Nakala hizo zilitumia folda ya WAV iliyojumuishwa na modeli ya CPU iliyohifadhiwa kwenye akiba, na zilikataa upakuaji wa modeli; hazikujaribu `whisper-medium` usanidi chaguomsingi. Ugunduzi kamili wa majaribio ya JavaScript ulizuiwa na utegemezi wa checkout ambao haukuwepo katika majaribio mengine mawili; majaribio yaliyolengwa ya WAV na kihariri yalifaulu.

Sampuli za tathmini sasa zinakubali alama tupu ya JSON au alama inayoweza kutambuliwa waziwazi ndani ya maandishi yasiyo ya JSON, na huripoti hoja inapokosekana. Majibu mengine batili ya mwamuzi husimamisha uendeshaji badala ya kutoa alama chaguomsingi. Maabara zilizokaguliwa hutumia muundo uliopo wa warsha na kuongeza maelezo na tahadhari zilizolengwa, lakini orodha kamili ya ukaguzi wa uandishi kwa wanaoanza—ikiwemo mifano ya msimbo inayoendelea hatua kwa hatua na utangulizi wa sehemu—haijatekelezwa kwa uthabiti. Ukaguzi zaidi wa ufundishaji unahitajika kabla ya kudai utiifu kamili wa mtindo.

## Hali ya masuala na maombi ya kuvuta

Hoja ya kusoma pekee ya tarehe 2026-12-13 ilirejesha masuala matatu yaliyo wazi, hakuna maombi ya kuvuta yaliyo wazi na hakuna masuala yaliyofungwa katika siku 90 zilizotangulia. Masuala yote matatu yaliyo wazi hayakuwa na lebo wala waliokabidhiwa; #7 hayakuwa na shughuli kwa zaidi ya siku 60. Mapendekezo yaliyo hapa chini si vitendo vya GitHub.

| Suala | Sehemu / lugha | Aina | Ukali | Hali | Nakala / chanzo cha juu | Hatua inayopendekezwa |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Mabadiliko ya API | Juu | Imethibitishwa dhidi ya `origin/main`: utegemezi na uingizaji ulioripotiwa wa 0.x bado vipo. Tawi la uboreshaji linahamisha sampuli. | — | Kagua uhamishaji kabla ya kuamua kama suala lifungwe. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Usakinishaji / Windows ARM64 | Vifaa / kisakinishi | Juu | Hitilafu ya awali ya usakinishaji haikurudiwa kwenye ARM64. Raslimali ya toleo iliyoripotiwa ilijibu HTTP 200 kwa ombi la HEAD. | Inahusiana na #30; ulinganifu wa msingi haujathibitishwa. | Omba matokeo mapya ya usakinishaji wa ARM64 kabla ya kufanya uamuzi. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Usakinishaji / Windows x64 | Kisakinishi | Juu | Picha ya skrini ya awali inaonyesha 404. Raslimali ya toleo iliyoripotiwa ilijibu HTTP 200 kwa ombi la HEAD; usakinishaji mpya haukujaribiwa. | Inahusiana na #29; usanifu ni tofauti. | Omba matokeo mapya ya usakinishaji wa x64 kabla ya kufanya uamuzi. |

| PR | Kichwa | Aina | CI | Migongano | Hatari | Hatua inayopendekezwa |
|---|---|---|---|---|---|---|
| — | Hakuna maombi ya kuvuta yaliyo wazi yaliyorejeshwa | — | — | — | — | Hakuna hatua. |

Hakuna lebo, maoni, kufungwa au kuunganishwa kulikofanyika. Hali za masuala zilizo hapo juu ni picha ya wakati huo, si uwasilishaji upya kamili.

## Matokeo ya maudhui na uthibitishaji

| Kitambulisho | Eneo | Matokeo | Aina | Ukali | Uamuzi / ushahidi | Suala lililounganishwa |
|---|---|---|---|---|---|---|
| C1 | Sehemu ya 8 / mitiririko yote | Matokeo ya mwamuzi yanaweza kusababisha Python kuanguka au kutoa alama chaguomsingi kimyakimya. | Sampuli iliyoharibika | Wastani | Uchanganuzi ulirekebishwa na majaribio mahususi ya Python na JavaScript yakaongezwa. Uendeshaji kwa modeli chaguomsingi na urudiaji mmoja vilikamilisha kadi zote mbili za alama katika mitiririko yote mitatu; uendeshaji wa awali kwa modeli ndogo ulisimama kutokana na matokeo batili ya mwamuzi. C# ilionyesha tofauti katika kiwango cha visa kwenye urudiaji; uwezo mpana wa kurudiwa bado haujathibitishwa. | — |
| C2 | Sehemu ya 10 | Hazina ya mapishi ya Olive iliyounganishwa ilirejesha HTTP 404. | Kiungo kilichoharibika | Chini | Kiungo kilibadilishwa na nyaraka za Olive zinazofikika; mwongozo wa sasa wa Microsoft Learn bado unaunganisha hazina isiyopatikana. Ripoti kwa chanzo cha juu ni pendekezo, haijawasilishwa. | — |
| C3 | Hati ya uthibitishaji wa NPU | Hati ilitumia njia ya checkout ya ndani iliyowekwa moja kwa moja na kudai matokeo ya kihistoria ya kifaa, toleo na utekelezaji. | Hati | Wastani | Njia na utoaji wa ripoti vilirekebishwa, ukaguzi wa awali wa ujenzi ukaongezwa na viashiria vya kumbukumbu vikawekewa lebo kuwa havitoi hitimisho. Uendeshaji halisi wa NPU bado umezuiwa. | — |
| C4 | C# / mradi mkuu | Agent Framework 1.29.0 haikupatikana kutoka kwenye chanzo cha vifurushi kilichosanidiwa. | Upatikanaji wa utegemezi | Juu | Toleo thabiti la 1.28.0 lilichaguliwa; mradi halisi ulirejesha utegemezi na kujengwa, na nakala iliyotumia modeli ya akiba ilijaribu miito ya Agent Framework ya kukamilisha na kutiririsha. Matoleo yaliyotolewa baadaye na uendeshaji kwa modeli chaguomsingi bado havijathibitishwa. | — |
| C5 | JavaScript / sampuli zote na mradi wa mwisho | Usakinishaji wa SDK uliozima hati haukuwa na vipengele vyote vya wakati wa utekelezaji asilia. | Mazingira / Usakinishaji wa SDK | Juu | Vipengele asilia vinavyolingana vilirejeshwa kando katika mazingira ya majaribio; uanzishaji wa SDK 2.5.0 na uendeshaji uliochaguliwa kwa kutumia modeli ya akiba vilifaulu. Usakinishaji chaguomsingi na sampuli zilizosalia bado havijathibitishwa. | — |
| C6 | Usakinishaji / Windows | 404 za kisakinishi ziliripotiwa kwa ARM64 na x64. | Modeli / usakinishaji wa wakati wa utekelezaji | Juu | URL zote mbili za raslimali za kihistoria zilijibu HTTP 200 kwa ombi la HEAD; usakinishaji wa kifurushi na utekelezaji wa ARM64 havikujaribiwa tena. | #29, #30 |
| C7 | Sehemu ya 12 / JavaScript | Seva ya wavuti ilitatua UI ya pamoja chini ya `src` badala ya mzizi wa mradi wa mwisho, kwa hiyo maombi ya faili tuli yalirejesha 404. | Programu iliyoharibika | Wastani | Njia ya UI inayohusiana ilirekebishwa; seva iliyotengwa ilirejesha faili za HTML na JavaScript zinazolingana. | — |
| C8 | Sehemu ya 9 / jenereta ya sauti | Hati iliripoti kukamilika kwa mafanikio hata faili ya WAV ilipokosekana au kuwa tupu. | Hati iliyoharibika | Wastani | Hitilafu sasa hutolewa ikiwa matokeo hayapo au ni tupu, injini husimamishwa hitilafu inapotokea na majaribio mahususi yameongezwa. | — |
| C9 | Sehemu ya 9 / JavaScript | Unukuzi mfupi ulirejesha maandishi yanayosomeka lakini haukuripoti muda wa sauti kwa SDK 1.2.4 na 2.5.0. | SDK / Tabia ya API | Chini | Linganisha metadata ya muda na mkataba wa sasa wa SDK kabla ya kufikiria kuwasilisha ripoti kwa chanzo cha juu. | — |
| C10 | Sehemu za 7 na 12 / Python | Arifa za masahihisho zilikuwa tuple na safu za mwisho za tathmini hazikuwa na viishio vya mstari, hivyo kuvunja uundaji wa fremu za NDJSON; matukio ya kukamilika ya masahihisho ya mwisho pia yaliachwa. | Programu iliyoharibika | Wastani | Uundaji wa fremu na matukio ya hali ya mwisho yalirekebishwa; majaribio mahususi yanahusu kukubali, masahihisho mawili na jibu la HTTP lililoigwa. Uendeshaji wa moja kwa moja ulitiririsha NDJSON halali lakini haukufikia kihariri ndani ya dakika kumi. | — |
| C11 | Sehemu za 7 na 12 / mitiririko yote | Matokeo batili ya kihariri yalichukuliwa kuwa yamekubaliwa, na kuruhusu makala ambayo haikukaguliwa kuonekana kuwa imeidhinishwa. | Programu iliyoharibika | Juu | Kataa maamuzi batili au yasiyotambulika katika Python, JavaScript na programu zote mbili za C# ; mifumo ya nyuma ya wavuti hutoa hitilafu. Majaribio mahususi ya nje ya mtandao yanahusu kila mtiririko. | — |
| C12 | Sehemu ya 9 / JavaScript na C# | Vigawanya-vipande vilidhani kuwa kichwa cha WAV kina baiti 44, ilhali rekodi zote sita zilizounganishwa huanza data ya sauti kwenye baiti ya 46. | Sampuli iliyoharibika | Wastani | Changanua vipande vya RIFF na hifadhi fremu za PCM; majaribio ya mitiririko mbalimbali hulinganisha data ya vipande baiti kwa baiti, na nakala za uthibitishaji za modeli ya akiba zilinukuu faili zote sita. | — |
| C13 | Mazungumzo ya JavaScript asilia | Chaguomsingi `phi-3.5-mini` uundaji wa matokeo ulishindwa kutenga akiba ya muktadha kwenye Windows x64. | SDK / tabia ya modeli | Juu | Mwongozo wa utatuzi uliongezwa; kikomo kidogo cha matokeo hakikuthibitisha uendeshaji chaguomsingi salama na kamili. Rudia na chunguza ugawaji wa muktadha kabla ya kuwasilisha ripoti kwa chanzo cha juu. | — |
| C14 | C# / watoa huduma wa utekelezaji | Uteuzi wa mtoa huduma na modeli ulisababisha hitilafu za ukisiaji. | SDK / uteuzi wa mtoa huduma | Juu | Mazungumzo chaguomsingi na uanzishaji wa wavuti vilishindwa mwanzoni baada ya usanidi wa mtoa huduma wa CUDA kushindwa na modeli ya TensorRT RTX kuchaguliwa; uendeshaji wa tathmini wa baadaye ulifaulu baada ya usanidi wa mtoa huduma. Lahaja ya OpenVINO NPU ya miito ya zana ilishindwa kwa sababu kitendakazi cha majaribio hakikupatikana wakati wa utekelezaji. Whisper ya CUDA chaguomsingi ilishindwa wakati wa ukisiaji kutokana na NVRTC kukosekana na hitilafu ya cuDNN. Upakuaji uliotengwa wa lahaja ya CPU ulishindwa katika maeneo yote nane yaliyopendekezwa, kwa hiyo hakuna mbadala ulioongezwa. | — |
| C15 | Sehemu ya 11 / mitiririko yote | Maabara iliwaelekeza wanafunzi kulinganisha jibu na matokeo ya zana, lakini sampuli hazikuonyesha matokeo yaliyorejeshwa. | Matokeo ya sampuli | Wastani | Chapisha kila matokeo ya zana iliyoigwa kabla ya jibu la mwisho katika mitiririko yote mitatu. Marekebisho ya matokeo ya Python na JavaScript yalifaulu, uendeshaji chaguomsingi wa Python ulionyesha matokeo, na C# ilifaulu ujenzi mkali; matokeo ya moja kwa moja ya C# bado hayajathibitishwa. | — |
| C16 | Sehemu ya 11 / mitiririko yote | Modeli inaweza kurejesha maandishi ya jibu tupu baada ya mwito wa zana, ilhali sampuli ziliripoti mafanikio ya mchakato au hazikuonyesha jibu lenye manufaa. | Ushughulikiaji wa hitilafu wa sampuli | Wastani | Ripoti majibu tupu ya moja kwa moja au ya baada ya kutumia zana kama hitilafu. Majaribio mahususi ya Python na JavaScript yanahusu njia zote mbili, na ukaguzi wa moja kwa moja wa Qwen3 ulijaribu hitilafu ya baada ya kutumia zana katika mitiririko yote miwili. C# ilifaulu ujenzi mkali lakini njia yake ya jibu la moja kwa moja bado haijathibitishwa. | — |
| C17 | Sehemu ya 12 / UI ya pamoja | Baada ya hitilafu ya kihariri wakati wa# masahihisho, UI ilionyesha hitilafu lakini beji zote nne za mawakala bado zilionyesha `done`. | Utoaji wa hali | Wastani | Matukio ya kuanza kwa mtafiti yaliongezwa wakati wa masahihisho katika mitiririko yote, na matukio ya kuanza kwa kihariri yakaongezwa katika mtiririko wa masahihisho wa C# na JavaScript. Mtiririko wa JavaScript uliobainishwa wa masahihisho kisha hitilafu katika Edge ulionyesha hitilafu na kuacha beji ya kihariri ikiwa `running`, si `error`. Ushughulikiaji wa hali ya hitilafu katika UI ya pamoja na jaribio la kivinjari lililofaulu bado havijakamilika. | — |
| C18 | Sehemu ya 9 / sauti ndefu | Unukuzi chaguomsingi wa Python na JavaScript uliacha sehemu nyingi za maudhui licha ya kufikia sentensi ya mwisho. | Modeli / Tabia ya SDK | Juu | Ulinganisho wa CPU wa faili sita katika mitiririko mitatu uligundua kuwa vipande vya sekunde 15 viliboresha alama ya faili moja ndefu lakini vilipunguza sana alama za faili nyingine mbili. Vipande vya sekunde 30 vilibakizwa na mwongozo kwa wanafunzi ukaongezwa; chanzo, mkakati wa kuaminika wa kugawa vipande na ulinganifu mpana bado havijathibitishwa. | — |

Masuala ya kihistoria yanayojulikana 1–3 na 5 yana viungo vya ripoti za chanzo cha juu zilizofungwa kama zimekamilika; kufungwa huko hakuthibitishi kuwa SDK ya sasa ilithibitishwa kwenye vifaa vya Snapdragon. Kifurushi cha sasa cha SDK 2.5.0 kina `net8.0`, `net9.0` na `netstandard2.0` makusanyiko. Suala la JavaScript Whisper bado halijathibitishwa na hakuna kiungo cha suala linalolingana kilichothibitishwa.

## Ukaguzi wa usalama

Ukaguzi wa faragha na uliozingatia maeneo maalumu ulikagua uboreshaji na mipaka husika ya hazina. Haukuonyesha kuwepo kwa tatizo linaloweza kutumiwa vibaya lililosababishwa mahususi na uboreshaji. Uchanganuzi wa regex wa viraka vya commit za tawi haukupata vinavyolingana na mifumo iliyojaribiwa ya funguo za faragha, tokeni na mifuatano ya muunganisho; maudhui ya mfumo jozi na miundo ya siri isiyotambuliwa hayakukaguliwa. Ukaguzi wa awali wa historia ulihusu blob 1,654 za maandishi lakini uliruka blob 611 za mfumo jozi na blob mbili zilizozidi MiB 2. Hakuna kati ya ukaguzi huu inayochukua nafasi ya uchanganuzi kamili mahususi wa siri katika historia yote.

Hoja za GitHub Advisory Database zilihusu matoleo 359 ya kipekee kutoka mazingira ya ndani ya uthibitishaji wa Python na grafu za utegemezi za npm na NuGet zilizohifadhiwa kwenye akiba. Matokeo yamehifadhiwa kwa faragha ili wakarabati wayakague. Hizi ni picha za matoleo yaliyotatuliwa, si ukaguzi wa kila toleo linaloruhusiwa na manifesti au utegemezi wote mahususi wa jukwaa. Mipangilio ya usalama ya hazina haikuweza kuthibitishwa.

## Marejeleo

- [Marejeleo ya Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Mwongozo wa uhamishaji wa Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Mwongozo wa sauti asilia wa Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Mwongozo wa kutengeneza miundo maalum ya Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI model builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Hatua zinazopendekezwa zinazofuata

1. Thibitisha mradi mkuu wa C# wa miundo chaguomsingi na uzingatie matoleo mapya ya Agent Framework baada ya kukagua madokezo yake ya matoleo.
2. Endesha kila sampuli ya modeli chaguomsingi na mifumo yote ya Zava kwenye Windows na macOS, ikijumuisha utiririshaji, marekebisho, tathmini, unukuzi na ubora wa matokeo ya miito ya zana. Rekodi lahaja ya modeli na maunzi.
3. Thibitisha mchakato mzima wa ubadilishaji na usajili wa Qwen3, au ubadilishe kwa utaratibu wa sasa uliothibitishwa.
4. Kagua tena matatizo ya kihistoria yanayojulikana kwenye maunzi husika. Kamilisha shughuli tofauti za suala, ombi la kuunganisha na usalama wa faragha kabla ya kudai kuwa hazina nzima imethibitishwa.
5. Ongeza mtiririko wa kazi wa ombi la kuunganisha usiotegemea modeli kwenye Windows na macOS, unaorejesha vitegemezi, kukusanya na kukagua Python, kuendesha majaribio mahususi ya Python na JavaScript, kukagua sintaksia ya JavaScript na kujenga miradi yote mitatu ya C# miradi. Ongeza jaribio la awali la C# jaribio.

## Orodha ya hatua za msimamizi

- **Maombi ya kuunganisha:** Picha ya awali haikuonyesha maombi yoyote ya kuunganisha yaliyo wazi. Sasisho sasa liko wazi kama #31; kagua mapengo ya uthibitishaji yaliyoorodheshwa kabla ya kuunganisha.
- **Masuala:** Waombe waliofungua #29 na #30 wajaribu tena usakinishaji wao husika. Kagua #7 kabla ya kuamua kulifunga. Hakuna pendekezo la kufunga au kuunganisha bila uthibitisho wa msimamizi.
- **Mradi wa chanzo:** Mwongozo wa modeli maalum wa Microsoft Learn unaunganisha na hazina ya mapishi ya Olive ambayo haipatikani. Ripoti kiungo hicho cha nyaraka kwa mradi wa chanzo baada ya kuthibitisha njia inayofaa; hakuna suala lililowasilishwa kwa mradi wa chanzo.
- **Afya ya jumuiya na usalama:** Zingatia mwongozo wa kawaida wa Microsoft `SECURITY.md` na michango/wa usaidizi. Mipangilio ya usalama ya hazina haikuthibitishwa. Msimamizi anapaswa kuthibitisha na kuwezesha, inapofaa, arifa na masasisho ya usalama ya Dependabot, uchanganuzi wa siri pamoja na ulinzi wa kusukuma mabadiliko, na CodeQL.
- **Siri:** Hakukuwa na uchanganuzi maalum wa siri uliohusu historia nzima, kwa hivyo hakuna hitimisho kuhusu kubadilisha siri linaloweza kutolewa.
- **Mazingira ya uendeshaji na modeli:** Kamilisha majaribio ya modeli chaguomsingi, hasa ugawaji wa kumbukumbu wa JavaScript asilia na hali za uteuzi wa mtoa huduma wa C# ; majaribio ya macOS na NPU bado hayajathibitishwa. Tathmini matoleo mapya ya Agent Framework kivyake.

### Rasimu za ripoti kwa miradi ya chanzo

Mapendekezo haya ya kuripoti kwa miradi ya chanzo ni rasimu pekee. Thibitisha hazina sahihi na urudie tabia hiyo kabla ya kuwasilisha.

**Ugawaji wa muktadha wa JavaScript asilia**

> **Kichwa:** Jaribio la kawaida la mazungumzo ya Phi-3.5 asilia hujaribu kugawa akiba kubwa ya muktadha
>
> Kwenye Windows x64, Foundry Local JavaScript SDK 2.5.0 ilipakia `Phi-3.5-mini-instruct-generic-cpu:2`, lakini `ChatSession.processStreamingRequest()` ilishindwa kugawa akiba ya jozi za ufunguo-thamani kwa muktadha wa tokeni 131,072. Kikomo cha matokeo hakikufanikisha jaribio lililothibitishwa kuwa limekamilika. Tafadhali fafanua jinsi ya kuweka kikomo cha ugawaji wa muktadha asilia na kama urefu wa muktadha unaoripotiwa na modeli unatarajiwa.

**C# uteuzi wa modeli unaozingatia mtoa huduma**

> **Kichwa:** Lahaja ya TensorRT RTX ilichaguliwa baada ya usanidi wa mtoa huduma wa CUDA kushindwa
>
> Kwenye Windows x64 na Foundry Local C# SDK 2.5.0, upakuaji wa mtoa huduma wa CUDA ulishindwa huku watoa huduma wengine wakisajiliwa. Utafutaji chaguomsingi wa `phi-3.5-mini` ulichagua lahaja ya TensorRT RTX, ambayo upakiaji wake ulishindwa kwa sababu `onnxruntime-genai-cuda.dll` haikuwepo. Tafadhali fafanua jinsi programu zinavyopaswa kuchagua lahaja inayoweza kutumika baada ya usanidi wa baadhi tu ya watoa huduma kufanikiwa.

**Kiungo cha nyaraka za modeli maalum**

> **Kichwa:** Mwongozo wa utayarishaji wa modeli maalum unaunganisha na mapishi ya Olive yasiyopatikana
>
> Mwongozo wa utayarishaji wa modeli maalum wa Foundry Local unaunganisha na hazina ya mapishi ya Olive iliyorudisha HTTP 404 ilipokaguliwa. Tafadhali thibitisha mahali pa sasa pa mapishi na usasishe kiungo. Warsha inaunganisha na nyaraka za Olive kama mbadala wa muda.

**Metadata ya muda wa sauti ya JavaScript**

> **Kichwa:** Fafanua metadata ya muda inayorejeshwa na unukuzi wa sauti asilia
>
> Katika ukaguzi wa akiba pekee kwenye Windows x64 kwa Foundry Local JavaScript SDK 2.5.0 na `whisper-tiny`, faili fupi ya WAV ilirejesha maandishi ya unukuzi bila muda wa sauti ulioonekana. Tafadhali thibitisha kama metadata ya muda inatarajiwa na, ikiwa ndivyo, eleza jinsi ya kuipata. Rudia jaribio kwa SDK ya sasa kabla ya kuwasilisha.

**Sehemu za sauti ndefu zinazoachwa na Whisper**

> **Kichwa:** Whisper medium inaweza kuacha sehemu kubwa ya ombi la sauti la sekunde 30
>
> Kwenye Windows x64 kwa Python SDK 2.5.0 na `openai-whisper-medium-generic-cpu:4`ya warsha `zava-full-project-walkthrough.wav` ilirejesha tu `the` kwa chaguo la Kiingereza. Maombi mawili tofauti ya sekunde 15 kwa muda huohuo yalirejesha matamshi mengi zaidi. Sampuli za Python na JavaScript ambazo hazikubadilishwa pia ziliacha vifungu katika matokeo yake kamili. Tafadhali chunguza urefu unaotarajiwa wa ombi na kama tabia hii inahusu lahaja ya modeli au mazingira ya uendeshaji pekee. Hii ni rasimu; hakuna suala lililowasilishwa kwa mradi wa chanzo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->