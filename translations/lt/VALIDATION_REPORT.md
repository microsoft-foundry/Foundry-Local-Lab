# Patvirtinimo ataskaita: SDK ir turinio atnaujinimas

## Apimtis ir santrauka

Šioje ataskaitoje apžvelgiami anglų kalba parengti Foundry Local praktiniai užsiėmimai, pavyzdžiai ir diegimo ištekliai. Joje nurodomi atlikti patikrinimai ir sritys, kurių nepavyko patvirtinti. Sugeneruoti vertimai neįtraukti.

- Atnaujinti Python, JavaScript ir C# SDK pavyzdžiai ir anglų kalba parengtos instrukcijos; sugeneruoti vertimai nebuvo redaguojami.
- Windows x64 aplinkoje keli Python pavyzdžiai buvo paleisti naudojant talpykloje esantį mažą modelį. Pagal numatytąjį modelį atlikti vertinimai visuose trijuose scenarijuose sėkmingai užbaigė abi penkių atvejų vertinimo lenteles; galutiniai Python ir JavaScript atsakymai su įrankių iškvietimu buvo netikslūs, nors įrankiai buvo sėkmingai iškviesti.
- Python regresijos testai ir JavaScript įrankių iškvietimo testai, pagrįsti imitacijomis, buvo sėkmingi. Visi trys C# projektai sėkmingai praėjo griežtą kompiliavimą, pagrindiniam projektui pasirinkus Agent Framework 1.28.0. Atskirai paleidus JavaScript, buvo išbandytas SDK, įrankių iškvietimas ir apribotas Zava procesas su talpykloje esančiu modeliu.
- macOS, Windows ARM64/NPU, pasirinktinių modelių konvertavimas, išsamus numatytojo modelio aprėpties tikrinimas ir visas Zava naudotojo sąsajos procesas lieka nepatvirtinti.

## Testavimo aplinka

Stebėti tiesioginiai paleidimai vyko Windows x64 aplinkoje su Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 ir Python SDK 2.5.0. Python Agent Framework buvo `1.0.0b261106`, o OpenAI Python SDK buvo 2.54.0. Įdiegtame praktinių užsiėmimų manifeste leidžiamas versijų intervalas; čia nurodytos faktiškai išbandytos versijos.

Python SDK 2.3.1 pakete „wheel“ – minimaliame manifeste nurodytame variante – deklaruojami garso importai, naudojami Whisper pavyzdyje. Šis statinis patikrinimas nepatvirtina, kad pavyzdys veikia su šia senesne versija.

JavaScript patikrinimams naudoti Node.js 24.24.0 ir OpenAI JavaScript SDK 4.104.0. Pradiniuose paleidimuose naudotas Foundry Local JavaScript SDK 1.2.4. Vėlesniuose patikrinimuose, kai buvo naudojama tik talpykla, naudotas SDK 2.5.0, o ONNX Runtime 1.32.0 ir ONNX Runtime GenAI 0.20.0 buvo atskirai atkurti laikinoje sesijos aplinkoje. C# kompiliavimo patikrinimams naudotas .NET SDK 10.0.405.

Ankstesniuose tiesioginiuose Python pokalbių bandymuose modelio pseudonimas ir talpykla atmintyje buvo perrašyti, kad būtų naudojamas talpykloje esantis `qwen2.5-0.5b` CPU variantas. Pavyzdžių failuose vis dar nustatyti dokumentuoti pseudonimai. Sėkmingiems Whisper bandymams naudotas `whisper-tiny`, o ne numatytasis pavyzdžio `whisper-medium`; vėlesni bandymai su numatytuoju modeliu aprašyti toliau.

C# tiesioginiai paleidimai naudojo pagrindinio projekto vietinę sesijos kopiją su tomis pačiomis priklausomybėmis kaip praktinio užsiėmimo projektas. Toje kopijoje naudoti talpykloje esantys `qwen2.5-0.5b` arba `whisper-tiny` CPU modeliai, praleisti vykdymo teikėjų atsisiuntimai, o trūkstamo modelio nebuvo bandoma atsisiųsti. Šie bandymai nepatvirtina numatytųjų pseudonimų ar nepakeistos paleisties konfigūracijos.

Toje kopijoje `dotnet run --no-build --project <copy> -- <command>` buvo sėkmingai užbaigtas su `chat`, `rag`, `agent`, `multi`, `toolcall` ir `whisper` (buvo aiškiai nurodytas `samples/audio/zava-customer-inquiry.wav` išlaikė). Komanda `eval` sustojo gavusi netinkamą vertintojo JSON po šešių rezultatų. Sėkmingas proceso užbaigimas nepatvirtina atsakymų kokybės.

C# baigiamasis konsolės projektas taip pat buvo išbandytas vietinėje sesijos kopijoje, naudojant talpykloje esantį mažą modelį, išjungus atsisiuntimus ir pakartotinius bandymus bei sutrumpinus raginimus ir žetonų limitus. Procesas buvo užbaigtas, tačiau straipsnis buvo sutrumpintas ir jame buvo netikslių teiginių. Kopija buvo sukompiliuota be SourceLink metaduomenų, nes ji buvo už Git saugyklos ribų; pats projektas jau buvo sėkmingai praėjęs griežtą kompiliavimą.

JavaScript tiesioginiai paleidimai naudojo izoliuotas kopijas ir vietinę kopiją `qwen2.5-0.5b`. Baigiamojo projekto kopijose šis CPU modelis pakeitė numatytąjį pseudonimą, buvo reikalaujama, kad modelis jau būtų talpykloje, išjungti atsisiuntimai ir pakartotiniai bandymai, sutrumpinti raginimai ir žetonų limitai. Žiniatinklio kopija taip pat naudojo laikiną grįžtamojo ryšio sąsajos prievadą. Apribotas CLI procesas buvo pakartotas su SDK 2.5.0. Šie bandymai nepatvirtina veikimo su numatytuoju modeliu, viso grįžtamojo ryšio ciklo ar visos atsakymų kokybės.

## Inventorius

Inventoriuje išvardyti anglų kalba parengti sekami failai ir nurodyti tiksliniai testai, o ne išsamus testų aprėpties vertinimas. Paskutinio įrašo datos nurodytos pagal šią šaką. Sugeneruoti vertimai ir išversti vaizdai neįtraukti.

| Kelias | Tipas | Kalba/vykdymo aplinka | Priklausomybių failas | Testai | Paskutinis įrašas |
|---|---|---|---|---|---|
| `.gitignore` | Konfigūracija | Įvairūs | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentacija | Markdown/tekstas | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentacija | Markdown/tekstas | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentacija | Markdown/tekstas | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentacija | Markdown/tekstas | — | N/A | 2026-03-06 |
| `README.md` | Dokumentacija | Markdown/tekstas | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentacija | Markdown/tekstas | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/BasicChat.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/MultiAgent.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/Program.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Ne | 2026-03-11 |
| `csharp/RagPipeline.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/SingleAgent.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/ToolCalling.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Pavyzdys | .NET | `csharp/csharp.csproj` | Tiksliniai | 2026-12-13 |
| `csharp/csharp.csproj` | Konfigūracija | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Išteklius | Vaizdas | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Išteklius | Vaizdas | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Išteklius | Vaizdas | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Išteklius | Vaizdas | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Išteklius | Vaizdas | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Išteklius | Vaizdas | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Išteklius | Vaizdas | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Išteklius | Vaizdas | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Išteklius | Vaizdas | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Pavyzdys | Node.js | `javascript/package.json` | Tikslinis | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Testas | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Pavyzdys | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Pavyzdys | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Pavyzdys | Node.js | `javascript/package.json` | Tikslinis | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Testas | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Pavyzdys | Node.js | `javascript/package.json` | Tikslinis | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Testas | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Pavyzdys | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local.mjs` | Pavyzdys | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/package.json` | Konfigūracija | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `labs/part1-getting-started.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Praktinis užsiėmimas | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Konfigūracija | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Pavyzdys | Python | `python/requirements.txt` | Tikslinis | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Pavyzdys | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-rag.py` | Pavyzdys | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Pavyzdys | Python | `python/requirements.txt` | Tikslinis | 2026-12-13 |
| `python/foundry-local-whisper.py` | Pavyzdys | Python | `python/requirements.txt` | Tikslinis | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Pavyzdys | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local.py` | Pavyzdys | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/requirements.txt` | Konfigūracija | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Testas | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Testas | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Testas | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Bandymas | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Bandymas | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Bandymas | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Išteklius | Garso/dokumentacijoje | Žr. garso README | Ne | 2026-03-11 |
| `samples/audio/generate_samples.py` | Scenarijus | Python | Žr. garso README | Tikslinis | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Išteklius | Garso/dokumentacijoje | Žr. garso README | Ne | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Išteklius | Garso/dokumentacijoje | Žr. garso README | Ne | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Išteklius | Garso/dokumentacijoje | Žr. garso README | Ne | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Išteklius | Garso/dokumentacijoje | Žr. garso README | Ne | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Išteklius | Garso/dokumentacijoje | Žr. garso README | Ne | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Išteklius | Garso/dokumentacijoje | Žr. garso README | Ne | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Bandymas | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Bandymas | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfigūracija | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Bandymas | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Scenarijus | PowerShell | — | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Programa | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfigūracija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Programa | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfigūracija | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Programa | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfigūracija | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tikslinis | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfigūracija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tikslinis | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Programa | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Bandymas | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Bandymas | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Bandymas | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Bandymas | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Naudotojo sąsaja | Naršyklė | — | Ne | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Naudotojo sąsaja | Naršyklė | — | Ne | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Naudotojo sąsaja | Naršyklė | — | Ne | 2026-03-11 |

Nerasta `.github/` katalogo, saugyklos CI darbo eigos, Dependabot konfigūracijos, CodeQL darbo eigos, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` arba `CONTRIBUTING.md` Buvo rasta atsiskaitymo kopijoje. Saugyklos nustatymai ir organizacijos lygmens saugumo funkcijos nebuvo tikrinti.

## Laboratorinių darbų ir kodo failų atitikmenys

| Dalis | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI pratimai | CLI pratimai | CLI pratimai |
| 2–3: SDK ir pokalbis | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Vienas agentas | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Keli agentai | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava baigiamasis projektas | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Vertinimas | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Tinkinti modeliai | Laboratorinių darbų komandos ir įterptieji pavyzdžiai | Laboratorinių darbų komandos ir įterptieji pavyzdžiai | Laboratorinių darbų komandos ir įterptieji pavyzdžiai |
| 11: Įrankių iškvietimas | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Žiniatinklio sąsaja | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Apibendrinimas | Santrauka | Santrauka | Santrauka |

12 dalyje naudojami failai iš `zava-creative-writer-local/ui/`. 9 dalyje naudojamas `samples/audio/`. 1, 10 ir 13 dalyse nėra atskiro kiekvienos kalbos pavyzdžio failo. Susieti failai egzistuoja; šis patikrinimas nepatvirtina, kad buvo įvykdytas kiekvienas fragmentas.

## Rezultatai pagal dalį ir kalbą

| Dalis | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Windows sistemoje patikrintos CLI versijos, katalogo ir modelio informacijos komandos. Numatytojo interaktyvaus modelio paleidimas nebuvo pakartotinai tikrintas. | Tas pats CLI. | Tas pats CLI. |
| 2–3: SDK ir pokalbis | Su talpykloje esančiu mažu modeliu veikė SDK tvarkytuvė, modelio įkėlimas, dinamiškai aptiktas galinis punktas ir srautinis pokalbis. | Tik iš talpyklos veikianti SDK 2.5.0 savosios pokalbio pavyzdžio kopija srautiniu būdu pateikė atsakymą. Numatytoji alternatyva to paleidimo metu nebuvo išbandyta, o atsakyme buvo faktinių klaidų. | Numatytasis pokalbio pavyzdys sėkmingai paleistas atlikus teikėjo sąranką. |
| 4: RAG | Pavyzdys paleistas su talpykloje esančiu mažu modeliu. Išvesties kokybė nebuvo sistemingai įvertinta. | Ribota SDK 2.5.0 kopija paleista su talpykloje esančiu modeliu, tačiau joje buvo įtraukta diegimo informacija, kurios nebuvo gautame kontekste. | Numatytasis RAG pavyzdys paleistas atlikus teikėjo sąranką; įžeminimo kokybė nebuvo sistemingai įvertinta. |
| 5–6: Agentai | Vieno ir kelių agentų pavyzdžiai paleisti su talpykloje esančiu mažu modeliu. Pastebėta, kad Agent Framework pateikė užbaigtus ir srautinius atsakymus; per dviejų ėjimų sesiją prisimintas pirmame ėjime nurodytas vardas. | Ribotos SDK 2.5.0 kopijos atliko vieno ir kelių agentų iškvietimus su talpykloje esančiu modeliu; kelių agentų išvestis buvo sutrumpinta. | Numatytieji vieno ir kelių agentų pavyzdžiai užbaigti atlikus teikėjo sąranką; išvesties kokybė nebuvo sistemingai įvertinta. |
| 7: Zava baigiamasis projektas | Imituojamų agentų testai apima priėmimo ir du taisymo etapus. Visas tiesioginis API konvejeris nebuvo paleistas. | Ribota CLI kopija su talpykloje esančiu modeliu atliko tyrimą, produkto paiešką, rašymą ir redagavimą naudodama SDK 2.5.0. Numatytieji nustatymai ir taisymai nebuvo išbandyti. | Ribota konsolės kopija su talpykloje esančiu modeliu užbaigė konvejerį. Straipsnis buvo sutrumpintas ir jame buvo netikslumų; numatytieji nustatymai ir taisymai lieka nepatikrinti. |
| 8: Vertinimas | Numatytasis modelis užbaigė abi penkių atvejų vertinimo lenteles. Ankstesnis mažo modelio bandymas sustojo po septynių rezultatų dėl netinkamos vertintojo išvesties. | Numatytasis modelis užbaigė abi penkių atvejų vertinimo lenteles. Ankstesnis ribotas mažo modelio bandymas sustojo po vieno rezultato dėl netinkamos vertintojo išvesties. | Sėkmingai atlikus teikėjo sąranką, numatytasis modelis užbaigė abi penkių atvejų vertinimo lenteles. Ankstesnis bandymas su talpykloje esančiu modeliu sustojo po šešių rezultatų dėl netinkamos vertintojo išvesties. |
| 9: Whisper | Numatytasis `whisper-medium` pavyzdys pateikė tekstą iš visų šešių WAV failų, naudodamas skaidymą į dalis, tačiau ilgoje transkripcijoje buvo praleidimų. Viso transkripcijos tikslumas nebuvo įvertintas. | Numatytasis `whisper-medium` pavyzdys pateikė tekstą iš visų šešių WAV failų, naudodamas skaidymą į dalis, tačiau ilgoje transkripcijoje buvo praleidimų. Viso transkripcijos tikslumas nebuvo įvertintas. | CPU parinkta `whisper-medium` patvirtinimo kopija transkribavo visus šešis toliau lyginamus failus. Numatytoji CUDA versija įsikėlė, tačiau transkripcija nepavyko apdorojant pirmąjį failą, nes nebuvo pasiekiamos vykdymo aplinkos priklausomybės. |
| 10: Tinkinti modeliai | Qwen3 konvertavimas, registravimas ir išvadų gavimas nebuvo vykdomi. | Tinkinto modelio išvadų gavimas nebuvo vykdomas. | Tinkinto modelio išvadų gavimas nebuvo vykdomas. |
| 11: Įrankių iškvietimas | Talpykloje esantis modelis paprašė `get_weather`; galutiniame atsakyme jis klaidingai nurodė, kad įvyko klaida. | Imitavimu pagrįsti testai apima pokalbį su įrankio rezultatu ir tiesioginį atsakymą. SDK 2.5.0 paleidimas su talpykloje esančiu modeliu paprašė `get_weather`, tačiau galutiniame atsakyme klaidingai nurodė, kad įvyko klaida. | Patvirtinimo kopija paprašė `get_weather`, tačiau galutiniame atsakyme klaidingai nurodė, kad įvyko klaida. |
| 12: Žiniatinklio sąsaja | Numatytasis FastAPI paleidimas srautiniu būdu pateikė galiojantį NDJSON ir rašytojo tekstą naršyklėje Edge, tačiau per dešimt minučių nepasiekė redaktoriaus. | Numatytasis žiniatinklio paleidimas srautiniu būdu pateikė galiojantį NDJSON ir rašytojo tekstą naršyklėje Edge, tačiau per dešimt minučių nepasiekė redaktoriaus. | Numatytasis žiniatinklio paleidimas srautiniu būdu pateikė galiojantį NDJSON naršyklėje Edge ir pasiekė redaktoriaus paprašytą pataisymą. Kitas redaktoriaus atsakymas buvo netinkamas, o sąsaja parodė klaidą; visos žymos vis tiek liko `done`. Sėkmingas užbaigimas nepatvirtintas. |

13 dalis ir likęs nepakeistas praktinio seminaro turinys nebuvo įtraukti į šią tikslinę atnaujinimo peržiūrą. Būsena „nevykdyta“ nereiškia, kad rezultatas teigiamas.

### Papildomi patikrinimai naudojant numatytąjį modelį

Šie patikrinimai atlikti Windows x64 sistemoje, leidus atsisiųsti modelius ir vykdymo teikėjus. Jie nepatvirtina rezultatų kitose platformose ar aparatinėje įrangoje.

| Sritis | Pastebėtas rezultatas |
|---|---|
| Python pokalbis ir RAG | Dokumentuoti `phi-3.5-mini` pokalbio ir RAG pavyzdžiai pateikė atsakymus. Iš pradžių peradresuota pokalbio išvestis nepavyko dėl Windows konsolės koduotės; nustačius `PYTHONUTF8=1` pokalbis buvo užbaigtas. RAG atsakymo kokybė nebuvo sistemingai įvertinta. |
| Python įrankių iškvietimas | Numatytasis `qwen2.5-0.5b` pavyzdys paprašė orų įrankio, bet pateikė neteisingą galutinį atsakymą. Seanso kopija, kurioje pakeista tik užklausa, paprašė gyventojų skaičiaus įrankio ir grąžino 8,8 mln. Peradresuojamai išvesčiai reikėjo UTF-8. |
| Python įrankių iškvietimas / Qwen3 | Atmintyje esančios kopijos, naudojančios `qwen3-0.6b` paprašė orų ir gyventojų skaičiaus įrankių pagal atitinkamas užklausas. Abi iš pradžių grąžino tuščius galutinius atsakymus. Vėlesnis orų bandymas su atnaujintu pavyzdžiu parodė įrankio rezultatą ir baigėsi aiškia tuščio atsakymo klaida. |
| Python įrankių iškvietimas / Phi-4-mini | Atmintyje laikoma kopija naudojant `phi-4-mini` modelį atsisiuntė ir įkėlė, tačiau vietoj struktūruoto įrankio iškvietimo tiesiogiai grąžino tekstinę JSON funkcijos užklausą. Įrankis nebuvo vykdomas. |
| Python agentas ir FastAPI | Pradiniai paleidimai su numatytuoju modeliu nepavyko dėl katalogo perdavimo klaidų; buvo pranešta, kad pasirinktas modelis nerastas. Tai neįrodo, kad pseudonimai neegzistuoja. Vėliau pakartojus užklausą per FastAPI, numatytasis modelis buvo įkeltas, o bendra naudotojo sąsaja pateikta naudojant „headless Edge“. Straipsnio užklausa grąžino HTTP 200 ir 789 galiojančius NDJSON įrašus, įskaitant srautiniu būdu pateiktą rašytojo tekstą; tyrėjo ir rinkodaros žymos pasiekė `done`, o rašytojo žyma liko `running` ir redaktoriaus žyma `waiting`. Užklausa nebuvo įvykdyta per dešimt minučių, todėl vertintojo grįžtamojo ryšio ciklas nebuvo patikrintas. |
| Python Whisper | Pirmasis paleidimas su numatytuoju modeliu `whisper-medium` nepavyko dėl katalogo perdavimo klaidų. Vėliau atlikus pakartotinį paleidimą su apsaugomis, modelis buvo atsisiųstas, grąžintas tekstas iš visų šešių WAV failų ir programa sėkmingai baigė darbą; ilgiausias failas buvo padalytas į devynis segmentus, tačiau išvestyje praleista nemažai teksto. Visas transkripcijos tikslumas nebuvo vertintas. |
| Python vertinimas | Pradinį paleidimą sustabdžius dėl atminties trūkumo, apsaugotai paleidus numatytąjį `phi-3.5-mini` CPU modelį buvo užpildytos abi penkių atvejų vertinimo lentelės. Pradinis bendrasis balas buvo 0.95, o specializuotas – 0.97; modelio vertintojas visiems dešimčiai atsakymų skyrė 5/5. Šie automatiniai balai nepatvirtina atsakymų kokybės. |
| JavaScript pokalbis | Numatytasis `phi-3.5-mini` modelis buvo atsisiųstas ir įkeltas, tačiau generavimas savąja programa nepavyko, nes nepavyko paskirti rakto ir reikšmės podėlio 131,072 žetonų kontekstui. Pakartojus bandymą su mažesne išvesties riba, atsakymas buvo pateiktas, tačiau programa buvo sustabdyta dar nepatvirtinus jos pabaigos, kai lygiagrečios patikros beveik išeikvojo turimą atmintį. Dar vienas pakartotinis bandymas su apsaugomis buvo sustabdytas, kai laisvos atminties kiekis nukrito žemiau saugos ribos. Nepatvirtinta, kad ribos nustatymas išsprendžia problemą. |
| JavaScript vertinimas | Numatytasis `phi-3.5-mini` modelis užpildė abi penkių atvejų vertinimo lenteles. Pradinis bendrasis balas buvo 0.95, o specializuotas – 0.97; modelio vertintojas visiems dešimčiai atsakymų skyrė 5/5. Šie automatiniai balai nepatvirtina atsakymų kokybės. |
| JavaScript įrankių iškvietimas | Numatytasis `qwen2.5-0.5b` pavyzdys paprašė orų įrankio ir parodė jo imituotą rezultatą, tačiau galutiniame atsakyme klaidingai teigta, kad įvyko klaida. |
| JavaScript įrankių iškvietimas / Qwen3 | Atskira kopija, kurioje pakeistas tik pseudonimas į `qwen3-0.6b` paprašė orų įrankio ir parodė rezultatą, tada baigė darbą su nauja aiškia klaidos žinute apie tuščią atsakymą. |
| JavaScript įrankių iškvietimas / Phi-4-mini | Atskira kopija, kurioje pakeistas tik pseudonimas į `phi-4-mini` buvo sustabdyta, nes modelio atsisiuntimas neužbaigtas per aštuonias minutes. Įrankių iškvietimas nebuvo išbandytas. |
| JavaScript Whisper | Numatytajame pavyzdyje naudotas `openai-whisper-medium-generic-cpu:4`, grąžintas tekstas iš visų šešių WAV failų ir programa sėkmingai baigė darbą. Ilgiausias įrašas buvo padalytas į devynis segmentus; išvestyje buvo praleidimų, o visas transkripcijos tikslumas nebuvo vertintas. |
| JavaScript žiniatinklis | Numatytoji posistemė iš pradžių neveikė dėl katalogo perdavimo klaidų; pakartojus bandymą, buvo įkeltas numatytasis CPU modelis ir bendra naudotojo sąsaja pateikta naudojant „headless Edge“. Straipsnio užklausa grąžino HTTP 200 ir 724 galiojančius NDJSON įrašus, įskaitant srautiniu būdu pateiktą rašytojo tekstą; tyrėjo ir rinkodaros žymos pasiekė `done`, o rašytojo žyma liko `running` ir redaktoriaus žyma `waiting`. Užklausa nebuvo įvykdyta per dešimt minučių, todėl vertintojo grįžtamojo ryšio ciklas nebuvo patikrintas. |
| C# pokalbiai, RAG ir agentai | Pradinė pokalbio sąranka nepavyko, kai SDK po nesėkmingo CUDA teikėjo atsisiuntimo pasirinko TensorRT RTX modelį. Sėkmingai nustačius teikėją, nepakeistos `chat`, `rag`, `agent` ir `multi` komandos buvo įvykdytos su rezultatu `phi-3.5-mini-instruct-trtrtx-gpu:2`. Išvesties kokybė nebuvo sistemingai vertinta. |
| C# žiniatinklis | Pradinio paleidimo metu po nesėkmingo CUDA teikėjo atsisiuntimo buvo pasirinktas TensorRT RTX variantas; modelio įkelti nepavyko, nes trūko CUDA bibliotekos. Vėliau pakartojus bandymą, teikėjo sąranka buvo užbaigta ir naudotojo sąsaja pateikta naudojant „headless Edge“. Straipsnio užklausa grąžino HTTP 200 ir 3,016 galiojančių NDJSON įrašų. Redaktorius paprašė pataisyti tekstą, todėl tyrimas ir rašymas buvo atlikti iš naujo, tačiau kitas redaktoriaus atsakymas buvo netinkamas, o sąsajoje parodyta klaida, nors visos keturios žymos liko `done`. |
| C# įrankių iškvietimas | Vėlesnio paleidimo metu pranešta, kad vykdymo teikėjo sąranka pavyko, o numatytasis `qwen2.5-0.5b` modelis buvo atsisiųstas, tačiau pasirinkto OpenVINO NPU varianto nepavyko įkelti, nes nebuvo pasiekiama eksperimentinė ONNX Runtime funkcija. Įrankio iškvietimo ir galutinio atsakymo nepasiekta. |
| C# vertinimas | Vykdymo teikėjo sąranką nurodžius kaip sėkmingą, numatytasis `phi-3.5-mini-instruct-trtrtx-gpu:2` modelis užpildė abi penkių atvejų vertinimo lenteles. Pradinis bendrasis balas buvo 0.93, o specializuotas – 0.94; modelio vertintojas visiems dešimčiai atsakymų skyrė 5/5. Šie automatiniai balai nepatvirtina atsakymų kokybės. |
| C# Whisper | Numatytojo modelio `whisper-medium` atsisiuntimas ir `openai-whisper-medium-cuda-gpu:3` įkėlimas po teikėjo sąrankos pavyko. Transkripcija nepavyko apdorojant pirmąjį WAV failą: vykdymo aplinka pranešė, kad `nvrtc64_120_0.dll` trūksta, ir pateikė cuDNN Flash Attention grafiko klaidą. |
| 10 dalies kūrimo įrankis | `onnxruntime-genai` įdiegta versija 0.20.0, tačiau kūrimo įrankio žinyno parodyti nepavyko, nes trūko `onnx_ir` . Diegiant kūrimo įrankio būtinas priklausomybes iš sukonfigūruoto paketų šaltinio, įvyko TLS skirtųjų laiko klaidų ir nustatytas paketo vientisumo neatitikimas. Vienas vėlesnis pakartotinis bandymas vėl nepraėjo vientisumo patikros; ji nebuvo apeita. „Hugging Face“ modelio konfigūracija buvo pasiekiama, tačiau konvertavimas, podėlio registravimas ir išvedimas nebuvo vykdomi. |

### 9 dalies tolesnė ilgo garso patikra

Per pradinius numatytojo modelio paleidimus Python ir JavaScript aplinkose abiejose buvo praleista nemažai teksto iš `zava-full-project-walkthrough.wav` nors buvo išspausdintas paskutinis sakinys. Atskiroje ribotoje Python SDK 2.5.0 patikroje tam pačiam `openai-whisper-medium-generic-cpu:4` modelio variantui ir anglų kalbos parinkčiai naudota įrašo 30–60 sekundžių atkarpa. Grąžinta tik `the`. Padalijus tą patį intervalą į dvi 15 sekundžių užklausas, grąžinta gerokai daugiau teksto, atitinkančio generatoriaus pamatinį tekstą. Ši viena atkarpa neleidžia nustatyti patikimo segmentų ilgio.

Prieš vėlesnį A/B paleidimą palyginime buvo apibrėžtas **žodžių aprėpties rodiklis** kaip ilgiausios bendros žemesniosiomis raidėmis užrašytų ASCII raidinių ir skaitinių žodžių sekos ilgis, padalytas iš pamatinio teksto žodžių skaičiaus `samples/audio/generate_samples.py`. Neatsižvelgiama į raidžių registrą ir skyrybą, tačiau nenormalizuojami ištarti skaičiai ar produktų pavadinimai; rodiklis matuoja žodžių sutapimą, o ne prasmę ar faktinį tikslumą. Pakeitus trukmę į 15 sekundžių, kiekvienos užbaigtos aplinkos šešių failų nesvertinis vidurkis turėjo pagerėti bent 0.05, o nė vieno failo rodiklis neturėjo sumažėti daugiau nei 0.02. Tai praktinės patikros, o ne statistinės garantijos.

Sesijos aplinkoje laikomos Python, JavaScript ir C# pavyzdžių kopijos apdorojo šešis įtrauktus WAV failus sistemoje „Windows x64“, naudodamos SDK 2.5.0, anglų kalbą ir `openai-whisper-medium-generic-cpu:4`, vieną kartą su 30 sekundžių segmentais ir kitą – su 15 sekundžių segmentais. Kopijose naudotas sesijos aplinkoje laikomas modelio podėlis; C# aiškiai parinktas CPU variantas ir praleisti teikėjų atsisiuntimai. Apdorojant paketus su 15 sekundžių segmentais, C pasiekė paskutinį failą, kol penkių minučių apsauga sustabdė procesą; tas failas buvo apdorotas atskirai, naujoje sesijoje, naudojant tą patį modelį ir segmentų trukmę. Suapvalinti aprėpties balai visose trijose aplinkose buvo vienodi:

| Įrašas | 30 sekundžių | 15 sekundžių |
|---|---:|---:|
| Kliento užklausa | 1.000 | 1.000 |
| Viso projekto apžvalga | 0.717 | 0.752 |
| Produkto apžvalga | 0.926 | 0.543 |
| Projekto planavimas | 0.876 | 0.570 |
| Pagalbos skambutis | 0.988 | 0.988 |
| Dirbtuvių paruošimas | 0.940 | 0.933 |
| **Nesvertinis vidurkis** | **0.908** | **0.798** |

Trumpesni segmentai pagerino ilgo failo balą, tačiau gerokai jį sumažino dviejuose kituose failuose, todėl iš anksto nustatyta patikra nebuvo įveikta ir pavyzdžiuose palikti 30 sekundžių segmentai. Tai pavieniai kiekvieno nustatymo bandymai naudojant vieną CPU variantą, o C# paskutinis failas buvo apdorotas atskirai; jie neįrodo bendro lygiavertiškumo, tikslumo ar praleidimų priežasties. Peržiūrėkite visus transkriptus, palygindami juos su įrašais.

### 8 dalies pakartotinis palyginimas

Kiekvienoje aplinkoje nuosekliai atliktas dar vienas numatytojo modelio vertinimas nepakeistu pavyzdžiu tame pačiame „Windows x64“ kompiuteryje, naudojant tą patį duomenų rinkinį, užklausų variantus, SDK versijas ir modelių variantus kaip ir pirmiau aprašytuose užbaigtuose paleidimuose. Python ir JavaScript naudojo `Phi-3.5-mini-instruct-generic-cpu:2`; C# naudojo `phi-3.5-mini-instruct-trtrtx-gpu:2`. Visi trys pakartotiniai bandymai buvo užbaigti.

Prieš pakartotinius bandymus šioje patikroje buvo nustatytos praktinės suapvalintų balų palyginimo tolerancijos: ne didesnis nei 0.05 absoliutus bendrųjų balų skirtumas, ne didesnis nei 0.10 kiekvieno taisyklių balo skirtumas ir ne didesnis nei vieno balo skirtumas kiekviename vertinime pagal skalę nuo 1 iki 5. Bendrojo balo riba yra penkių procentinių punktų patikra; taisyklių balo riba leidžia nedidelį diskrečiųjų raktažodžių aprėpties pokytį, o vertintojo balo riba – vieną ranginį žingsnį. Tai palyginimo pasirinkimai, o ne statistiškai pagrįstos ribos ar kokybės garantijos.

| Aplinka | Pradinis bendrasis balas: pirmas → pakartotinis | Specializuotas bendrasis balas: pirmas → pakartotinis | Palyginimas pagal atvejį |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Visi dešimt taisyklių balų, vertintojo balų, raktažodžių dalių ir ilgio/draudžiamų terminų patikros nepakito. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Visi dešimt taisyklių balų, vertintojo balų, raktažodžių dalių ir ilgio/draudžiamų terminų patikros nepakito. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Pasikeitė septyni iš dešimties taisyklių balų; trys viršijo 0.10 atvejo toleranciją. Visi dešimt vertintojo balų liko 5/5, o ilgio patikros nepakito. Viena draudžiamo termino patikra pasikeitė iš neigiamos į teigiamą. |

C#aplinkoje pasikeitę taisyklių balai buvo tokie: pradinio vertinimo 2 atvejis: 0.87 → 1.00, 3 atvejis: 0.93 → 0.87 ir 4 atvejis: 0.87 → 1.00; specializuoto vertinimo 1 atvejis: 1.00 → 0.93, 2 atvejis: 1.00 → 0.93, 3 atvejis: 0.87 → 0.93 ir 4 atvejis: 0.67 → 0.93. Draudžiamo termino patikra pasikeitė specializuoto vertinimo 4 atveju. Visi bendrųjų balų pokyčiai neviršijo 0.05 ribos; C# atvejų lygmens kaita viršijo taisyklių balams nustatytą ribą, nors bendrasis balas ją atitiko. Pavyzdžiuose nenustatyta bendra kiekvieno atvejo išlaikymo riba.

Tai dviejų bandymų kiekvienoje aplinkoje stebėjimai, o ne bendro pakartojamumo ar faktinio tikslumo įrodymas. Vienodi rodomi balai nereiškia, kad modelio atsakymai vienodi.

## Patikros ir apribojimai

| Patikra | Rezultatas |
|---|---|
| `python -m unittest discover -s python/tests -v` | Išlaikyta penkiolika tikslinių Python testų, įskaitant įrankio rezultato pateikimo ir tuščio atsakymo apdorojimą, garso generatoriaus klaidų apdorojimą, vertintojo atsakymų analizę, ilgų WAV failų skaidymą į segmentus, rašytojo srauto išvalymą ir orkestratoriaus pataisų įrėminimą. |
| Baigiamojo projekto redaktoriaus regresijos patikros | Du Python testai, du JavaScript testai ir C# patikros modulis apima priimtus, pataisytus ir netinkamus redaktoriaus sprendimus. Python ir JavaScript testai taip pat apima klaidų įvykius pradiniame ir pataisymo etapuose. Abu C# baigiamieji projektai sukurti taip, kad įspėjimai būtų laikomi klaidomis. |
| WAV skaidymo į segmentus regresijos patikros | Išlaikyti devyni sukonfigūruoti visų aplinkų testai, įskaitant šešių įtrauktų WAV failų antraštes, standartinius ir papildytais duomenimis užpildytus segmentus, bitų lygmens PCM išsaugojimą ir netinkamos įvesties atmetimą JavaScript ir C#. Tik JavaScript skirto bandymo metu išlaikyti keturi testai, o penki visų aplinkų atvejai praleisti, nes nebuvo sukonfigūruotų patikros modulių. |
| Python kompiliavimas | Sėkmingai sukompiliuoti visi 20 stebimų Python failų su angliškuoju pradiniu tekstu, naudojant atskirus trumpus išvesties kelius. |
| Python žiniatinklio veikimo patikra | Naudojant imituotus agentus, FastAPI testavimo klientas grąžino atitinkamus bendros naudotojo sąsajos failus ir 30 galiojančių NDJSON įrašų straipsnio užklausai su dviem pataisymais. Tai neapėmė tikro modelio ar naršyklės. |
| `node --test` įrankio iškvietimo ir vertinimo testuose | Penki testai išlaikyti naudojant atskirą SDK 2.5.0 diegimą, įskaitant pridėtą tuščio atsakymo regresijos testą; API atsakymai buvo imituoti. |
| JavaScript priklausomybių patikros | Į laikinuosius katalogus įdiegiant abiejų JavaScript manifestų paketus, buvo išspręstos SDK 2.5.0 ir deklaruotų priklausomybių versijos sąlygos. Abiejų išspręstų priklausomybių grafų pažeidžiamumų patikros nieko nerado; pažeidžiamumų šaltinių aprėptis nežinoma. Saugyklos užrakinimo failai nebuvo generuojami. |
| `node --check` | Visi 18 JavaScript failų sėkmingai patikrinti sintaksiškai. Į laikiną katalogą grąžinus atitinkamą savąjį paketą, sėkmingai paleisti atskiras SDK patikrinimas ir pasirinkti paleidimai su podėlyje esančiu modeliu. |
| JavaScript žiniatinklio veikimo patikra | Atskira kopija paleista su `node --no-warnings server.mjs` ir podėlyje esančiu modeliu. Ribota `POST /api/article` užklausa grąžino 200 ir konvejerio bei dalinio rašytojo įvykius. Ištaisius kelią, `GET /` ir `GET /app.js` užklausos grąžino 200 ir atitiko bendros naudotojo sąsajos failus; POST užklausa nebuvo kartojama. |
| `dotnet build -warnaserror` | Abu baigiamieji projektai buvo atkurti ir sukurti atnaujinus kūrimo priklausomybę. Pagrindinis projektas buvo atkurtas ir sukurtas naudojant Agent Framework 1.28.0 ir OpenAI 2.15.0. Versija 1.29.0 buvo pasirinkta kaip naujausia stabili versija, tačiau iš sukonfigūruoto šaltinio jos nepavyko gauti (`NU1102`); jos veikimas vykdymo metu nebuvo patikrintas. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Komanda, naudojant dabartinius šaltinius, nepranešė apie pažeidžiamų paketų radimą. Tai neįrodo, kad šaltiniuose yra visa rekomendacijų duomenų bazė. |
| Pagrindinio projekto suderinamumo versija | Seansui skirta kopija, sukurta naudojant 2 dalies katalogą, 5 dalies pokalbį ir 6 dalies antraščių fragmentus su Agent Framework 1.28.0. Atskira bandymų programa su šia kopija sėkmingai įveikė 12 vertinimo analizatoriaus atvejų. |
| C# patikra be RID | „Windows x64“ sistemoje projekto kopija, skirta tik seansui ir be `RuntimeIdentifier` ypatybės, buvo sukurta su klaidas laikant įspėjimais. Tada joje vykdytas pokalbis su talpykloje esančiu modeliu ir SDK 2.5.0; ARM64 ir „macOS“ veikimas nepatikrintas. |
| Ruff | „Python“ pavyzdžiai, testai, garso generatorius ir baigiamojo darbo API sėkmingai įveikė `ruff check` pašalinus devynias problemas. |
| Dokumentacija | Patikrinus vietines „Markdown“ ir HTML nuorodas, vaizdų nuorodas bei vietines žymas, tarp 136 nuorodų klaidų nerasta. Pataisius nuorodą į platformą, 58 viešieji URL ir juose nurodytos žymos sėkmingai atsakė. Į patikrą neįtraukti devyni vietiniai pavyzdžiai, trys XML vardų srities identifikatoriai ir vienas paketų tarnybos URL. Patikra apėmė ne visus „Markdown“ nuorodų formatus ir neįvykdė visų fragmentų. |
| Vaizdų ir garso ištekliai | Visi 18 sekamų vaizdų buvo išanalizuoti kaip SVG arba sėkmingai perėjo PNG CRC ir vaizdo srauto patikras. Visų šešių sekamų WAV failų antraštės buvo įskaitomos. Bandomasis vykdymas sistemoje „Windows“ sugeneravo šešis WAV failus su pyttsx3 2.99; atnaujintas scenarijus atskirai sugeneravo ir patikrino vieną trumpą WAV failą, o vykdomas antrą kartą jį teisingai praleido. |
| Mermaid CLI | Įdiegus pagrindinį manifestą bandomojoje aplinkoje ir išjungus scenarijus, maža bandomoji diagrama buvo pateikta kaip SVG naudojant jau įdiegtą vietinę „Edge“ naršyklę. Saugykloje nėra sekamų `.mmd` šaltinio failų. |
| Sugeneruoti ištekliai | Atnaujinimo įrašuose nebuvo išverstų failų, modelių išteklių ar sugeneruoto garso. |
| NPU tikrinimo scenarijus | `tests/validate-npu-workaround.tests.ps1` sėkmingai veikė su imituotais sėkmės ir nesėkmės atvejais „Windows PowerShell“ ir „PowerShell 7“. Sistemoje „Windows x64“ tikroji išankstinė patikra sustojo ties `NU1102` prieš paleidžiant pavyzdžius; NPU vykdymas nebuvo patvirtintas. |

Pirmoji neskaidyta „Python Whisper“ užklausa nukirpo 34,9 sekundės įrašą. Įrašą suskaidžius dalimis, 251,8 sekundės trukmės įrašas pasiekė paskutinį sakinį. Visos trys kalbos pateikė tekstą visiems šešiems kartu pateiktiems įrašams, naudojant tik talpyklos `whisper-tiny` tikrinimo kopijas. Tai rodo geresnę aprėptį, bet neįrodo visiškos transkripcijos kokybės ar lygiavertiškumo skirtingose kalbose. „JavaScript“ ir C# dabar aptinka RIFF formato ir duomenų dalis; „Python“ naudoja standartinį `wave` analizatorių.

Šešių failų patikroms naudotos komandos `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` ir `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopijose naudotas kartu pateiktas WAV katalogas ir talpykloje esantis CPU modelis; jos atsisakė atsisiųsti modelius, todėl numatytoji `whisper-medium` konfigūracija nebuvo išbandyta. Visų „JavaScript“ testų paieškos vykdymą sustabdė trūkstamos priklausomybės dviejuose kituose testuose; tiksliniai WAV ir redaktoriaus testai buvo sėkmingi.

Vertinimo pavyzdžiai dabar priima paprastą JSON balą arba aiškiai atpažįstamą balą ne JSON tekste ir praneša, kai trūksta argumentavimo. Dėl kitų netinkamų vertintojo atsakymų vykdymas sustabdomas, o ne sugeneruojamas numatytasis balas. Peržiūrėtose laboratorijose naudojama esama praktinių užsiėmimų struktūra, pateikiama konkrečių paaiškinimų ir išlygų, tačiau ne visur nuosekliai laikomasi viso pradedantiesiems skirto rašymo kontrolinio sąrašo, įskaitant laipsniškus kodo pavyzdžius ir skyrių įžangas. Prieš teigiant, kad stiliaus reikalavimų visiškai laikomasi, reikia papildomos pedagoginės peržiūros.

## Užduočių ir traukimo užklausų būsena

2026-12-13 atlikta tik skaitymo užklausa grąžino tris atviras užduotis, nė vienos atviros traukimo užklausos ir nė vienos per pastarąsias 90 dienų uždarytos užduoties. Visos trys atviros užduotys neturėjo žymų ar priskirtų asmenų; #7 nebuvo atnaujinta ilgiau nei 60 dienų. Toliau pateiktos rekomendacijos nėra „GitHub“ veiksmai.

| Užduotis | Dalis / kalba | Kategorija | Svarba | Būsena | Dublikatas / pradiniame projekte | Rekomenduojamas veiksmas |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | „Python“ SDK | SDK/API pakeitimas | Didelė | Patvirtinta pagal `origin/main`: nurodyta 0.x priklausomybė ir importai tebėra. Atnaujinimo šakoje pavyzdžiai perkeliami į naują versiją. | — | Prieš sprendžiant, ar uždaryti, peržiūrėti perkėlimą. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Diegimas / „Windows ARM64“ | Aparatinė įranga / diegimo programa | Didelė | Pradinio diegimo nesėkmė ARM64 sistemoje nebuvo atkartota. Nurodytas leidimo išteklius atsakė HTTP 200 į HEAD užklausą. | Susijusi su #30; atitiktis pagrindinei priežasčiai nepatvirtinta. | Prieš priimant sprendimą paprašyti naujo ARM64 diegimo rezultato. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Diegimas / „Windows x64“ | Diegimo programa | Didelė | Pradinėje ekrano kopijoje matoma 404 klaida. Nurodytas leidimo išteklius atsakė HTTP 200 į HEAD užklausą; naujas diegimas nebuvo bandytas. | Susijusi su #29; skiriasi architektūra. | Prieš priimant sprendimą paprašyti naujo x64 diegimo rezultato. |

| Traukimo užklausa | Pavadinimas | Tipas | CI | Konfliktai | Rizika | Rekomenduojamas veiksmas |
|---|---|---|---|---|---|---|
| — | Atvirų traukimo užklausų nerasta | — | — | — | — | Nieko nedaryti. |

Nebuvo pridėta žymų ar komentarų, užduotys nebuvo uždarytos ar sujungtos. Pirmiau pateiktos užduočių būsenos yra momentinė apžvalga, o ne išsami reprodukcija.

## Turinio ir tikrinimo išvados

| ID | Sritis | Išvada | Kategorija | Svarba | Sprendimas / įrodymai | Susieta užduotis |
|---|---|---|---|---|---|---|
| C1 | 8 dalis / visos kalbos | Vertintojo išvestis galėjo sugadinti „Python“ vykdymą arba tyliai pateikti numatytąjį balą. | Sugedęs pavyzdys | Vidutinė | Analizavimas pataisytas ir pridėti tiksliniai „Python“ bei „JavaScript“ testai. Numatytųjų modelių vykdymai ir vienas pakartojimas užbaigė visų trijų kalbų abiejų vertinimo lentelių sudarymą; ankstesni vykdymai su mažais modeliais nutrūko dėl netinkamos vertintojo išvesties. C# pakartojimo metu parodė atvejų skirtumų; platesnis atkuriamumas nepatikrintas. | — |
| C2 | 10 dalis | Susieta „Olive“ receptų saugykla grąžino HTTP 404. | Sugedusi nuoroda | Maža | Nuoroda pakeista veikiančia „Olive“ dokumentacija; dabartiniame „Microsoft Learn“ vadove vis dar pateikta nuoroda į nepasiekiamą saugyklą. Pranešimą pradiniam projektui galima pateikti, bet jis dar nepateiktas. | — |
| C3 | NPU tikrinimo scenarijus | Scenarijuje buvo įrašytas nekintamas vietinės išsiregistruotos kopijos kelias ir tikrinti istoriniai įrenginio, versijos bei vykdymo rezultatai. | Scenarijus | Vidutinė | Keliai ir ataskaitų teikimas pataisyti, pridėta komponavimo išankstinė patikra, o žurnalų rodikliai pažymėti kaip neįtikinami. Tikrasis NPU vykdymas vis dar užblokuotas. | — |
| C4 | C# / pagrindinis projektas | Agent Framework 1.29.0 nebuvo pasiekiamas iš sukonfigūruoto paketų šaltinio. | Priklausomybės pasiekiamumas | Didelė | Pasirinkta stabili 1.28.0 versija; tikrasis projektas atkūrė priklausomybes ir buvo sėkmingai sukurtas, o talpykloje esančio modelio kopijoje išbandyti Agent Framework užbaigimo ir srautiniai iškvietimai. Vėlesnės versijos ir vykdymai su numatytuoju modeliu nepatikrinti. | — |
| C5 | „JavaScript“ / visi pavyzdžiai ir baigiamasis darbas | SDK dieginiuose, įdiegtuose išjungus scenarijus, nebuvo viso reikalingo savųjų vykdymo aplinkos failų paketo. | Aplinka / SDK diegimas | Didelė | Atitinkami savieji failai atskirai atkurti bandomojoje aplinkoje; SDK 2.5.0 paleidimas ir pasirinkti vykdymai su talpykloje esančiu modeliu buvo sėkmingi. Numatytasis diegimas ir likę pavyzdžiai nepatikrinti. | — |
| C6 | Diegimas / „Windows“ | Pranešta apie diegimo programos 404 klaidas ARM64 ir x64 sistemose. | Modelio / vykdymo aplinkos diegimas | Didelė | Abu istoriniai išteklių URL atsakė HTTP 200 į HEAD užklausą; paketų diegimas ir ARM64 vykdymas nebuvo išbandyti iš naujo. | #29, #30 |
| C7 | 12 dalis / „JavaScript“ | Žiniatinklio serveris bendrą naudotojo sąsają rado po `src` katalogu, o ne baigiamojo darbo šakniniame kataloge, todėl statinės užklausos grąžino 404. | Sugedusi programa | Vidutinė | Santykinis naudotojo sąsajos kelias pataisytas; atskiras serveris grąžino atitinkančius HTML ir „JavaScript“ failus. | — |
| C8 | 9 dalis / garso generatorius | Scenarijus pranešė apie sėkmingą užbaigimą net tada, kai WAV failo trūko arba jis buvo tuščias. | Sugedęs scenarijus | Vidutinė | Jei išvesties nėra arba ji tuščia, dabar pateikiama klaida; nesėkmės atveju variklis sustabdomas ir pridėti tiksliniai testai. | — |
| C9 | 9 dalis / „JavaScript“ | Trumpa transkripcija grąžino įskaitomą tekstą, tačiau nenurodė garso trukmės naudojant SDK 1.2.4 ir 2.5.0. | SDK / API veikimas | Maža | Prieš teikiant pranešimą pradiniam projektui, palyginti trukmės metaduomenis su dabartine SDK sutartimi. | — |
| C10 | 7 ir 12 dalys / „Python“ | Pakeitimų pranešimai buvo kortežai, o galutiniuose vertinimo masyvuose trūko eilučių skirtukų, todėl buvo pažeistas NDJSON formatavimas; taip pat nebuvo pateikti paskutinio pakeitimo užbaigimo įvykiai. | Sugedusi programa | Vidutinė | Formatavimas ir galutinės būsenos įvykiai pataisyti; tiksliniai testai apima priėmimą, du pakeitimus ir imituotą HTTP atsakymą. Tiesioginis vykdymas perdavė tinkamą NDJSON srautą, bet per dešimt minučių redaktoriaus nepasiekė. | — |
| C11 | 7 ir 12 dalys / visos kalbos | Netinkama redaktoriaus išvestis buvo laikoma priėmimu, todėl neperžiūrėtas straipsnis galėjo būti pažymėtas kaip patvirtintas. | Sugedusi programa | Didelė | „Python“, „JavaScript“ ir abiejose C# programose atmetami netinkami arba neatpažinti sprendimai; žiniatinklio serverio komponentai pateikia klaidą. Kiekvienai kalbai atlikti tiksliniai autonominiai testai. | — |
| C12 | 9 dalis / „JavaScript“ ir C# | Dalių skaidymo priemonės darė prielaidą, kad WAV antraštė yra 44 baitų, tačiau visuose šešiuose kartu pateiktuose įrašuose garso duomenys prasideda ties 46-uoju baitu. | Sugedęs pavyzdys | Vidutinė | RIFF dalys analizuojamos, o PCM kadrai išsaugomi; skirtingų kalbų testuose dalių duomenys palyginami baitas po baito, o tikrinimo kopijos su talpykloje esančiu modeliu transkribavo visus šešis failus. | — |
| C13 | Savasis „JavaScript“ pokalbis | Numatytoji `phi-3.5-mini` generacija sistemoje „Windows x64“ negalėjo paskirstyti konteksto talpyklos. | SDK / modelio veikimas | Didelė | Pridėtos trikčių šalinimo gairės; mažesnė išvesties riba nepatvirtino, kad numatytasis vykdymas būtų saugus ir sėkmingai užbaigtas. Prieš teikiant pranešimą pradiniam projektui, reikia atkartoti ir ištirti konteksto paskirstymo problemą. | — |
| C14 | C# / vykdymo teikėjai | Pasirinkus teikėją ir modelį, išvedimas nepavyko. | SDK / teikėjo pasirinkimas | Didelė | Numatytasis pokalbis ir žiniatinklio serverio paleidimas iš pradžių nepavyko, nes nepavyko nustatyti CUDA teikėjo ir buvo pasirinktas „TensorRT RTX“ modelis; vėlesnis vertinimo vykdymas pavyko nustačius teikėją. Įrankio iškvietimo „OpenVINO NPU“ variantas nepavyko dėl nepasiekiamos eksperimentinės vykdymo aplinkos funkcijos. Numatytoji CUDA „Whisper“ transkripcija nepavyko išvedimo metu dėl trūkstamo NVRTC ir cuDNN klaidos. Atskiro CPU varianto atsisiųsti nepavyko nė viename iš aštuonių galimų regionų, todėl atsarginis variantas nepridėtas. | — |
| C15 | 11 dalis / visos kalbos | Laboratorijoje buvo nurodyta palyginti atsakymą su įrankių rezultatais, tačiau pavyzdžiuose grąžinti rezultatai nebuvo rodomi. | Pavyzdžio išvestis | Vidutinė | Visose trijose kalbose prieš galutinį atsakymą pateikiami kiekvieno imituojamo įrankio rezultatai. „Python“ ir „JavaScript“ išvesties regresijos testai buvo sėkmingi, numatytasis „Python“ vykdymas parodė rezultatą, o C# sėkmingai perėjo griežtą komponavimo patikrą; C# tiesioginė išvestis nepatikrinta. | — |
| C16 | 11 dalis / visos kalbos | Iškvietęs įrankį modelis gali grąžinti tuščią atsakymo tekstą, tačiau pavyzdžiai pranešė apie sėkmingą proceso pabaigą arba nerodė jokio naudingo atsakymo. | Pavyzdžio klaidų apdorojimas | Vidutinė | Tušti tiesioginiai arba po įrankio iškvietimo pateikti atsakymai pranešami kaip klaidos. Tiksliniai „Python“ ir „JavaScript“ testai apima abu atvejus, o tiesioginės Qwen3 patikros abiejose kalbose išbandė klaidą po įrankio iškvietimo. C# sėkmingai perėjo griežtą komponavimo patikrą, tačiau jo tiesioginis atsakymo kelias nepatikrintas. | — |
| C17 | 12 dalis / bendra naudotojo sąsaja | Redaktoriui nepavykus atlikti C# pakeitimo, naudotojo sąsaja parodė klaidą, tačiau visų keturių agentų ženkleliuose vis tiek buvo rodoma `done`. | Būsenos ataskaitos | Vidutinė | Visose kalbose keičiant tekstą pridėti tyrėjo paleidimo įvykiai, o C# ir „JavaScript“ pakeitimų procesuose – redaktoriaus paleidimo įvykiai. „Edge“ naršyklėje deterministinis „JavaScript“ srautas su pakeitimu ir vėliau įvykusia klaida parodė klaidą, o redaktoriaus ženklelis liko `running`ne `error`. Vis dar reikia pataisyti bendrą naudotojo sąsajos klaidos būsenos apdorojimą ir sėkmingai atlikti naršyklės regresijos testą. | — |
| C18 | 9 dalis / ilgas garso įrašas | Numatytosios „Python“ ir „JavaScript“ transkripcijos praleido dideles teksto atkarpas, nors pasiekė paskutinį sakinį. | Modelio / SDK veikimas | Didelė | Šešių failų ir trijų kalbų CPU palyginimas parodė, kad 15 sekundžių dalys pagerino vieno ilgo failo įvertį, tačiau gerokai pablogino dviejų kitų failų rezultatus. Paliktos 30 sekundžių dalys ir pridėtos gairės besimokantiesiems; priežastis, patikima skaidymo strategija ir platesnis lygiavertiškumas nepatikrinti. | — |

Istorinės žinomos 1–3 ir 5 problemos susietos su pradinio projekto pranešimais, kurie uždaryti kaip išspręsti; šie uždarymai neįrodo, kad dabartinis SDK buvo patikrintas „Snapdragon“ aparatinėje įrangoje. Dabartiniame SDK 2.5.0 pakete yra `net8.0`, `net9.0` ir `netstandard2.0` surinkti failai. „JavaScript Whisper“ problema tebėra nepatikrinta ir nėra patvirtintos nuorodos į atitinkamą problemą.

## Saugumo peržiūra

Atlikta konfidenciali, tikslinė atnaujinimo ir susijusių saugyklos ribų peržiūra. Konkretaus atnaujinimui būdingo išnaudojamo pažeidžiamumo nenustatyta. Šakos pakeitimų pataisų regex paieškoje nebuvo atitikčių tikrintiems privačiųjų raktų, prieigos žetonų ir prisijungimo eilučių šablonams; dvejetainis turinys ir neatpažinti paslapčių formatai nebuvo tikrinami. Ankstesnė istorijos patikra apėmė 1 654 tekstinius objektus, bet praleido 611 dvejetainių objektų ir du objektus, didesnius nei 2 MiB. Nė viena patikra nepakeičia specialios išsamios visos istorijos paslapčių paieškos.

„GitHub Advisory Database“ užklausos apėmė 359 skirtingas versijas iš vietinės „Python“ tikrinimo aplinkos ir talpykloje esančių npm bei NuGet priklausomybių grafų. Rezultatai saugomi privačiai, kad juos peržiūrėtų prižiūrėtojai. Tai yra išspręstų versijų momentinės nuotraukos, o ne visų manifestuose leidžiamų versijų ar visų konkrečioms platformoms skirtų priklausomybių auditas. Nepavyko nustatyti saugyklos saugumo nuostatų.

## Nuorodos

- [„Foundry Local SDK“ nuoroda](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [„Foundry Local SDK“ perkėlimo vadovas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local vietinio garso gairės](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local tinkintų modelių kompiliavimo vadovas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI modelių kūrimo įrankis](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Rekomenduojami tolesni veiksmai

1. Patikrinkite pagrindinio C# projekto numatytuosius modelius ir, peržiūrėję leidimų pastabas, apsvarstykite naujesnius Agent Framework leidimus.
2. Paleiskite kiekvieną numatytojo modelio pavyzdį ir visas Zava posistemes „Windows“ bei „macOS“ aplinkose, įskaitant srautinį apdorojimą, versijų taisymą, vertinimą, transkribavimą ir įrankių iškvietimų rezultatų kokybę. Užrašykite modelio variantą ir aparatinę įrangą.
3. Patikrinkite visą Qwen3 konvertavimo ir registravimo procesą arba pakeiskite jį patikrintu dabartiniu receptu.
4. Iš naujo patikrinkite istorines žinomas problemas atitinkamoje aparatinėje įrangoje. Prieš teigdami, kad patikrinta visa saugykla, užbaikite atskirus problemų, pull requestų ir privataus saugumo darbus.
5. Pridėkite nuo modelių nepriklausomą pull requestų darbo eigą „Windows“ ir „macOS“ aplinkose, kuri atkuria priklausomybes, kompiliuoja ir tikrina Python kodą, vykdo tikslinius Python ir JavaScript testus, tikrina JavaScript sintaksę ir sukuria visus tris C# projektus. Pridėkite C# dūmų testą.

## Prižiūrėtojo veiksmų sąrašas

- **Pull requestai:** Ankstesnėje momentinėje kopijoje atvirų pull requestų nebuvo. Dabar atnaujinimas pateiktas kaip #31; prieš sujungdami peržiūrėkite jame išvardytas patikros spragas.
- **Problemos:** Paprašykite problemų pranešėjų, pateikusių #29 ir #30, pakartoti atitinkamą diegimą. Prieš nuspręsdami, ar uždaryti #7 migraciją, ją peržiūrėkite. Be prižiūrėtojo patvirtinimo nesiūloma nei uždaryti, nei sujungti.
- **Aukštesnio lygmens projektas:** „Microsoft Learn“ tinkintų modelių vadove pateikiama nuoroda į nepasiekiamą „Olive“ receptų saugyklą. Patvirtinę tinkamą kanalą, praneškite apie šią dokumentacijos nuorodą aukštesnio lygmens projekto prižiūrėtojams; jokia aukštesnio lygmens problema nebuvo pateikta.
- **Bendruomenės sveikata ir saugumas:** Apsvarstykite standartines „Microsoft“ `SECURITY.md` ir indėlio teikimo/gaires. Saugyklos saugumo nustatymai nebuvo patikrinti. Prižiūrėtojas turėtų patikrinti ir, jei reikia, įjungti „Dependabot“ įspėjimus ir saugos naujinimus, slaptųjų duomenų skenavimą su apsauga nuo jų įkėlimo bei „CodeQL“.
- **Slaptieji duomenys:** Nebuvo prieinamas specialus visos istorijos slaptųjų duomenų skenavimas, todėl negalima daryti išvadų apie jų pakeitimą.
- **Vykdymo aplinkos ir modeliai:** Užbaikite numatytųjų modelių paleidimus, ypač vietinio JavaScript paskirstymo ir C# tiekėjo pasirinkimo atvejus; „macOS“ ir NPU paleidimai tebėra nepatikrinti. Naujesnes Agent Framework versijas įvertinkite atskirai.

### Aukštesnio lygmens projektui skirtų pranešimų juodraščiai

Tai tik galimų pranešimų aukštesnio lygmens projektui juodraščiai. Prieš pateikdami pranešimą patvirtinkite, kad pasirinkta tinkama saugykla, ir atkurkite elgseną.

**Vietinio JavaScript konteksto paskirstymas**

> **Pavadinimas:** Numatytasis Phi-3.5 vietinio pokalbio bandymas skiria daug atminties konteksto talpyklai
>
> „Windows“ x64 aplinkoje Foundry Local JavaScript SDK 2.5.0 įkėlė `Phi-3.5-mini-instruct-generic-cpu:2`, tačiau `ChatSession.processStreamingRequest()` nepavyko paskirti rakto ir reikšmės talpyklos 131 072 žetonų kontekstui. Išvesties apribojimas neužtikrino, kad paleidimas būtų sėkmingai užbaigtas. Prašome paaiškinti, kaip apriboti vietinio konteksto paskirstymą ir ar tikėtinas modelio nurodomas konteksto ilgis.

**C# tiekėją atsižvelgiantis modelio pasirinkimas**

> **Pavadinimas:** Pasirinktas TensorRT RTX variantas, nors CUDA tiekėjo sąranka nepavyko
>
> „Windows“ x64 aplinkoje su Foundry Local C# SDK 2.5.0 nepavyko atsisiųsti CUDA tiekėjo, nors kiti tiekėjai buvo užregistruoti. Numatytoji `phi-3.5-mini` paieška pasirinko TensorRT RTX variantą, kurio nepavyko įkelti, nes trūko `onnxruntime-genai-cuda.dll` . Prašome paaiškinti, kaip programos turėtų pasirinkti tinkamą variantą, kai dalies tiekėjų sąranka nepavyksta.

**Tinkintų modelių dokumentacijos nuoroda**

> **Pavadinimas:** Tinkintų modelių kompiliavimo vadove pateikiama nuoroda į nepasiekiamus „Olive“ receptus
>
> Foundry Local tinkintų modelių kompiliavimo vadove pateikiama nuoroda į „Olive“ receptų saugyklą, kuri patikros metu grąžino HTTP 404 klaidą. Prašome patvirtinti dabartinę receptų vietą ir atnaujinti nuorodą. Kaip laikiną alternatyvą, dirbtuvės pateikia nuorodą į „Olive“ dokumentaciją.

**JavaScript garso trukmės metaduomenys**

> **Pavadinimas:** Patikslinkite vietinio garso transkribavimo grąžinamus trukmės metaduomenis
>
> „Windows“ x64 aplinkoje, atliekant patikrą tik iš talpyklos su Foundry Local JavaScript SDK 2.5.0 ir `whisper-tiny`, trumpas WAV failas grąžino transkripcijos tekstą, tačiau garso trukmė nebuvo pastebėta. Prašome patvirtinti, ar tikimasi trukmės metaduomenų, ir, jei taip, dokumentuoti, kaip juos gauti. Prieš pateikdami pranešimą, pakartokite bandymą su dabartiniu SDK.

**Whisper ilgo garso įrašo praleidimai**

> **Pavadinimas:** Whisper medium gali praleisti didžiąją dalį 30 sekundžių garso užklausos
>
> „Windows“ x64 aplinkoje su Python SDK 2.5.0 ir `openai-whisper-medium-generic-cpu:4`, 30–60 sekundžių intervalas iš dirbtuvių `zava-full-project-walkthrough.wav` grąžino tik `the` naudojant anglų kalbos parinktį. Dvi atskiros 15 sekundžių užklausos tam pačiam intervalui grąžino gerokai daugiau kalbos. Nepakeisti Python ir JavaScript pavyzdžiai taip pat praleido ištraukas visuose savo rezultatuose. Prašome ištirti, koks užklausos ilgis tikėtinas ir ar ši elgsena būdinga konkrečiam modelio variantui arba vykdymo aplinkai. Tai juodraštis; jokia aukštesnio lygmens problema nebuvo pateikta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->