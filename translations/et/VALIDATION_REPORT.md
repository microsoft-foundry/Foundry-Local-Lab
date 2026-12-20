# Valideerimisaruanne: SDK ja sisu värskendamine

## Ulatus ja kokkuvõte

See aruanne käsitleb ingliskeelse lähtetekstiga Foundry Locali töötuba, näiteid ja juurutusressursse. Aruandes on kirjas tehtud kontrollid ja valdkonnad, mida ei olnud võimalik valideerida. Genereeritud tõlked on välja jäetud.

- Värskendati Pythoni, JavaScripti ja C# SDK näiteid ja ingliskeelseid juhiseid; genereeritud tõlkeid ei muudetud.
- Windowsi x64-s käivitati vahemällu salvestatud väikese mudeliga mitu Pythoni näidet. Vaikemudeli hindamised läbisid kõigis kolmes harus mõlemad viie juhuga hindamistabelid; Pythoni ja JavaScripti lõplikud tööriistakutse vastused olid ebatäpsed, kuigi tööriistakutsed õnnestusid.
- Pythoni regressioonitestid ja JavaScripti makettidel põhinevad tööriistakutse testid läbisid. Kõik kolm C# projekti läbisid ranged järgud pärast Agent Frameworki versiooni 1.28.0 valimist põhiprojekti jaoks. Eraldatud JavaScripti käivitused katsetasid vahemällu salvestatud mudeliga SDK-d, tööriistakutseid ja piiratud Zava töövoogu.
- macOS, Windows ARM64/NPU, kohandatud mudeli teisendamine, vaikemudeli täielik katvus ja Zava kasutajaliidese täielik töövoog jäävad kontrollimata.

## Testimiskeskkond

Vaadeldud aktiivsed käivitused toimusid Windowsi x64-s Intel Core Ultra 9 285H-ga, kasutades Foundry Local CLI versiooni 0.14.0, Pythoni versiooni 3.13.14 ja Pythoni SDK versiooni 2.5.0. Python Agent Framework oli `1.0.0b261106`ning OpenAI Pythoni SDK oli versioon 2.54.0. Paigaldatud töötoa manifest lubab versioonivahemikku; need on tegelikult testitud versioonid.

Pythoni SDK 2.3.1 wheel, manifestis määratud miinimumversioon, deklareerib Whisperi näites kasutatavad audioimpordid. See staatiline kontroll ei tõenda, et näide töötaks selle vanema versiooniga.

JavaScripti kontrollides kasutati Node.js-i versiooni 24.24.0 ja OpenAI JavaScripti SDK versiooni 4.104.0. Esialgsetes käivitustes kasutati Foundry Locali JavaScripti SDK-d 1.2.4. Hilisemates ainult vahemälu kasutavates kontrollides kasutati SDK-d 2.5.0 koos ONNX Runtime'i versiooniga 1.32.0 ja ONNX Runtime GenAI versiooniga 0.20.0, mis taastati sessiooni ajutisse töökataloogi eraldi. C# ehituskontrollides kasutati .NET SDK versiooni 10.0.405.

Varasemates Pythoni aktiivsetes vestlustestides muudeti mudeli aliast ja vahemälu mälus, et kasutada vahemällu salvestatud `qwen2.5-0.5b` CPU varianti. Näidisfailides on endiselt vaikimisi kasutusel dokumenteeritud aliased. Edukates Whisperi testides kasutati `whisper-tiny`, mitte näite vaikeväärtust `whisper-medium`; hilisemaid vaikemudeli katseid kirjeldatakse allpool.

C# aktiivsetes käivitustes kasutati põhiprojekti sessioonikoopiat, mille sõltuvused olid samad mis töötoa projektil. Selles koopias kasutati vahemällu salvestatud `qwen2.5-0.5b` või `whisper-tiny` CPU mudeleid, jäeti käituspakkuja allalaadimised vahele ja ebaõnnestuti puuduva mudeli allalaadimise asemel. Need ei valideeri vaikealiaseid ega muutmata käivituskonfiguratsiooni.

Selles koopias `dotnet run --no-build --project <copy> -- <command>` lõpetas edukalt `chat`, `rag`, `agent`, `multi`, `toolcall` ja `whisper` (koos `samples/audio/zava-customer-inquiry.wav` läbis selgesõnaliselt). Käsk `eval` peatus kehtetu kohtuniku JSON-i tõttu pärast kuut tulemust. Protsessi edukas lõpp ei tõenda vastuste kvaliteeti.

C# lõputöö konsooli katsetati samuti sessioonikoopias, kasutades vahemällu salvestatud väikest mudelit, keelates allalaadimised ja korduskatsed ning lühendades viipasid ja tokenipiiranguid. Töövoog lõppes, kuid artikkel oli kärbitud ja sisaldas ebatäpseid väiteid. Koopia ehitati ilma SourceLinki metaandmeteta, kuna see asus väljaspool Giti hoidlat; tegelik projekt oli juba range järgu edukalt läbinud.

JavaScripti aktiivsetes käivitustes kasutati eraldatud koopiaid ja kohaliku koopia `qwen2.5-0.5b`kasutusest. Lõputöö jaoks asendati koopiates vaikimisi alias selle CPU-mudeliga, nõuti mudeli olemasolu vahemälus, keelati allalaadimised ja korduskatsed ning lühendati viipasid ja tokenipiiranguid. Veebikoopias kasutati ka ajutist loopback-porti. Piiratud CLI töövoogu korrati SDK versiooniga 2.5.0. Need käivitused ei tõenda vaikemudeli käitumist, täielikku tagasisideahelat ega vastuste täielikku kvaliteeti.

## Inventar

Inventar hõlmab jälgitavaid ingliskeelse lähtetekstiga faile ja nimetab sihitud teste, mitte põhjalikku testikatvust. Viimase commiti kuupäevad kehtivad selle haru kohta. Genereeritud tõlked ja tõlgitud pildid on välja jäetud.

| Tee | Tüüp | Keel/käituskeskkond | Sõltuvusfail | Testid | Viimane commit |
|---|---|---|---|---|---|
| `.gitignore` | Konfiguratsioon | Mitmesugune | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentatsioon | Markdown/tekst | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentatsioon | Markdown/tekst | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentatsioon | Markdown/tekst | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentatsioon | Markdown/tekst | — | N/A | 2026-03-06 |
| `README.md` | Dokumentatsioon | Markdown/tekst | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentatsioon | Markdown/tekst | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Näidis | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/BasicChat.cs` | Näidis | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/MultiAgent.cs` | Näidis | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/Program.cs` | Näidis | .NET | `csharp/csharp.csproj` | Ei | 2026-03-11 |
| `csharp/RagPipeline.cs` | Näidis | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/SingleAgent.cs` | Näidis | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/ToolCalling.cs` | Näidis | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Näidis | .NET | `csharp/csharp.csproj` | Sihitud | 2026-12-13 |
| `csharp/csharp.csproj` | Konfiguratsioon | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Ressurss | Pilt | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Ressurss | Pilt | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Ressurss | Pilt | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Ressurss | Pilt | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Ressurss | Pilt | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Ressurss | Pilt | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Ressurss | Pilt | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Ressurss | Pilt | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Ressurss | Pilt | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Näidis | Node.js | `javascript/package.json` | Sihitud | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Näidis | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Näidis | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Näidis | Node.js | `javascript/package.json` | Sihitud | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Näidis | Node.js | `javascript/package.json` | Sihitud | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Näidis | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/foundry-local.mjs` | Näidis | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/package.json` | Konfiguratsioon | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `labs/part1-getting-started.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Labor | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Labor | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Labor | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Konfiguratsioon | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Näidis | Python | `python/requirements.txt` | Sihitud | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Näidis | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/foundry-local-rag.py` | Näidis | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Näidis | Python | `python/requirements.txt` | Sihitud | 2026-12-13 |
| `python/foundry-local-whisper.py` | Näidis | Python | `python/requirements.txt` | Sihitud | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Näidis | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/foundry-local.py` | Näidis | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/requirements.txt` | Konfiguratsioon | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Ressurss | Heli/dokumentatsioon | Vaata heli README-faili | Ei | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skript | Python | Vaata heli README-faili | Fookustatud | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Ressurss | Heli/dokumentatsioon | Vaata heli README-faili | Ei | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Ressurss | Heli/dokumentatsioon | Vaata heli README-faili | Ei | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Ressurss | Heli/dokumentatsioon | Vaata heli README-faili | Ei | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Ressurss | Heli/dokumentatsioon | Vaata heli README-faili | Ei | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Ressurss | Heli/dokumentatsioon | Vaata heli README-faili | Ei | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Ressurss | Heli/dokumentatsioon | Vaata heli README-faili | Ei | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguratsioon | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skript | PowerShell | — | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Rakendus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguratsioon | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Rakendus | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguratsioon | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Rakendus | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguratsioon | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fookustatud | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguratsioon | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fookustatud | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Rakendus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Kasutajaliides | Brauser | — | Ei | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Kasutajaliides | Brauser | — | Ei | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Kasutajaliides | Brauser | — | Ei | 2026-03-11 |

Ei `.github/` kataloogi, hoidla CI töövoogu, Dependaboti konfiguratsiooni ega CodeQL-i töövoogu `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` või `CONTRIBUTING.md` ei leitud väljavõttest. Hoidla seadeid ja organisatsiooni tasemel turbefunktsioone ei kontrollitud.

## Laborite ja koodi vastendus

| Osa | Python | JavaScript | C# |
|---|---|---|---|
| 1: käsurida | Käsurea harjutused | Käsurea harjutused | Käsurea harjutused |
| 2–3: SDK ja vestlus | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Üksikagent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Mitmeagendiline | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava lõputöö | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Hindamine | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Kohandatud mudelid | Laborikäsud ja koodisisesed näited | Laborikäsud ja koodisisesed näited | Laborikäsud ja koodisisesed näited |
| 11: Tööriistakutsed | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Veebiliides | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Kokkuvõte | Kokkuvõte | Kokkuvõte | Kokkuvõte |

Osa 12 kasutab faile asukohas `zava-creative-writer-local/ui/`Osa 9 kasutab `samples/audio/`Osadel 1, 10 ja 13 pole igas keeles eraldi näidisfaili. Vastendatud failid on olemas; see kontroll ei kinnita, et kõiki koodinäiteid käivitati.

## Tulemused osade ja keeleradade kaupa

| Osa | Python | JavaScript | C# |
|---|---|---|---|
| 1: käsurida | Windowsis kontrolliti CLI versiooni, kataloogi ja mudeliteabe käske. Vaikimisi interaktiivset mudelikäivitust uuesti ei kontrollitud. | Sama CLI. | Sama CLI. |
| 2–3: SDK ja vestlus | SDK haldur, mudeli laadimine, dünaamiliselt tuvastatud lõpp-punkt ja voogedastusega vestlus töötasid vahemälus oleva väikese mudeliga. | SDK 2.5.0 algupärase vestlusnäidise vahemälupõhine koopia edastas vastuse voogedastusena. Vaikimisi aliast selles käivituses ei testitud ning vastus sisaldas faktivigu. | Vaikimisi vestlusnäidis töötas pärast teenusepakkuja seadistamist edukalt. |
| 4: RAG | Näidis töötas vahemälus oleva väikese mudeliga. Väljundi kvaliteeti ei hinnatud süstemaatiliselt. | SDK 2.5.0 piiratud koopia töötas vahemälus oleva mudeliga, kuid lisas installimise üksikasju, mida hangitud kontekstis polnud. | Vaikimisi RAG-näidis töötas pärast teenusepakkuja seadistamist; vastuste põhjendatuse kvaliteeti ei hinnatud süstemaatiliselt. |
| 5–6: Agendid | Ühe ja mitme agendi näidised töötasid vahemälus oleva väikese mudeliga. Täheldati Agent Frameworki täielikke ja voogedastusega vastuseid; kahevoorulises seansis meenutati esimeses voorus antud nime. | SDK 2.5.0 piiratud koopiad lõpetasid vahemälus oleva mudeliga ühe ja mitme agendi päringud; mitme agendi väljund kärbiti. | Vaikimisi ühe ja mitme agendi näidised lõpetasid töö pärast teenusepakkuja seadistamist; väljundi kvaliteeti ei hinnatud süstemaatiliselt. |
| 7: Zava lõputöö | Mock-andmetega agenditestid hõlmavad vastuvõtmist ja kahte muutmisvooru. Täielikku reaalajas API töövoogu ei käivitatud. | SDK 2.5.0-ga piiratud vahemälumudelil põhinev CLI koopia lõpetas uurimise, tooteotsingu, kirjutamise ja toimetamise. Vaikeseadeid ega muudatusi ei katsetatud. | Piiratud vahemälumudelil põhinev konsoolikoopia lõpetas töövoo. Artikkel kärbiti ja see sisaldas ebatäpsusi; vaikeseaded ja muudatused on endiselt kontrollimata. |
| 8: Hindamine | Vaikemudel lõpetas mõlemad viie juhtumiga hindamistabelid. Varasem väikese mudeli käivitus peatus pärast seitset tulemust vigase hindaja väljundi tõttu. | Vaikemudel lõpetas mõlemad viie juhtumiga hindamistabelid. Varasem piiratud väikese mudeli käivitus peatus pärast üht tulemust vigase hindaja väljundi tõttu. | Pärast teenusepakkuja seadistamise õnnestumist lõpetas vaikemudel mõlemad viie juhtumiga hindamistabelid. Varasem vahemälumudelil põhinev käivitus peatus pärast kuut tulemust vigase hindaja väljundi tõttu. |
| 9: Whisper | Vaikimisi `whisper-medium` näidis tagastas teksti kõigi kuue WAV-faili kohta tükeldamisega, kuid pikast transkriptsioonist puudus osi. Transkriptsiooni täielikku täpsust ei hinnatud. | Vaikimisi `whisper-medium` näidis tagastas teksti kõigi kuue WAV-faili kohta tükeldamisega, kuid pikast transkriptsioonist puudus osi. Transkriptsiooni täielikku täpsust ei hinnatud. | Protsessorile valitud `whisper-medium` valideerimiskoopia transkribeeris võrdluses kõik kuus faili. Vaikimisi CUDA variant laaditi, kuid transkriptsioon ebaõnnestus esimese faili puhul, sest käitusaja sõltuvused polnud saadaval. |
| 10: Kohandatud mudelid | Qwen3 teisendamist, registreerimist ega järeldamist ei käivitatud. | Kohandatud mudeli järeldamist ei käivitatud. | Kohandatud mudeli järeldamist ei käivitatud. |
| 11: Tööriistakutsed | Vahemälus olev mudel taotles `get_weather`; selle lõppvastus väitis ekslikult, et ilmnes tõrge. | Mock-põhised testid hõlmavad tööriista tulemuse vestlust ja otsest vastust. SDK 2.5.0 käivitus vahemälumudeliga taotles `get_weather`, kuid lõppvastus väitis ekslikult, et ilmnes tõrge. | Valideerimiskoopia taotles `get_weather`, kuid lõppvastus väitis ekslikult, et ilmnes tõrge. |
| 12: Veebiliides | Vaikimisi FastAPI käivitus edastas Edge'is kehtivat NDJSON-i ja kirjutaja teksti, kuid ei jõudnud kümne minuti jooksul redaktorini. | Vaikimisi veebikäivitus edastas Edge'is kehtivat NDJSON-i ja kirjutaja teksti, kuid ei jõudnud kümne minuti jooksul redaktorini. | Vaikimisi veebikäivitus edastas Edge'is kehtivat NDJSON-i ja jõudis redaktori taotletud muudatuseni. Järgmine redaktori vastus oli vigane ja kasutajaliides kuvas vea; kõik märgised jäid sellest hoolimata olekusse `done`. Edukat lõpetamist pole kinnitatud. |

Osa 13 ja ülejäänud muutmata töötoa sisu jäid selle sihipärase värskenduse ülevaatest välja. Märge „ei käivitatud” ei tähenda edukat tulemust.

### Täiendavad vaikemudeli kontrollid

Need kontrollid tehti Windows x64-s, kus mudelite ja käitusaja pakkujate allalaadimine oli lubatud. Need ei kinnita tulemusi teistel platvormidel ega riistvaral.

| Valdkond | Täheldatud tulemus |
|---|---|
| Pythoni vestlus ja RAG | Dokumenteeritud `phi-3.5-mini` vestluse ja RAG-i näidised andsid vastused. Ümbersuunatud vestlusväljund ebaõnnestus esialgu Windowsi konsooli kodeeringu tõttu; seadistamine `PYTHONUTF8=1` võimaldas vestluse lõpule viia. RAG-vastuse kvaliteeti ei hinnatud süstemaatiliselt. |
| Pythoni tööriistakutsed | Vaikimisi `qwen2.5-0.5b` näidis taotles ilmatööriista, kuid andis vale lõppvastuse. Seansipõhine koopia, milles muudeti ainult viipa, taotles rahvaarvu tööriista ja tagastas 8,8 miljonit. Ümbersuunatud väljund vajas UTF-8 kodeeringut. |
| Pythoni tööriistakutsed / Qwen3 | Mälus olevad koopiad, mis kasutasid `qwen3-0.6b` taotlesid vastavate viipade puhul ilma- ja rahvaarvutööriistu. Mõlemad tagastasid esialgu tühjad lõppvastused. Järgnevas ilmakäivituses koos uuendatud näidisega kuvati tööriista tulemus ja väljumisel anti selgesõnaline veateade tühja vastuse kohta. |
| Pythoni tööriistakutse / Phi-4-mini | Mälusisene koopia, mis kasutas `phi-4-mini` laadis mudeli alla ja laadis selle, kuid tagastas otsevastusena struktureeritud tööriistakutse asemel tekstilise JSON-funktsioonipäringu. Tööriista ei käivitatud. |
| Pythoni agent ja FastAPI | Esialgsed vaikeseadistustega käivitused ebaõnnestusid pärast kataloogi transporditõrkeid ja teatasid, et valitud mudelit ei leitud. See ei tõenda, et pseudonüüme pole olemas. Hilisem FastAPI korduskatse laadis vaikemudeli ja esitas ühist kasutajaliidest peata Edge'is. Artiklipäring tagastas HTTP 200 ja 789 kehtivat NDJSON-kirjet, sealhulgas voogedastatud kirjutaja teksti; uurija ja turunduse märgised jõudsid `done`ni, samal ajal kui kirjutaja jäi olekusse `running` ja toimetaja olekusse `waiting`. Päring ei jõudnud kümne minuti jooksul lõpule, seega hindaja tagasisideahelat ei kontrollitud. |
| Pythoni Whisper | Esimene vaikeseadistustega `whisper-medium` käivitus ebaõnnestus pärast kataloogi transporditõrkeid. Hilisem kaitstud korduskatse laadis mudeli alla, tagastas teksti kõigi kuue WAV-faili kohta ja lõppes edukalt; pikim fail jagati üheksaks lõiguks, kuid väljundist puudusid olulised lõigud. Transkriptsiooni täielikku täpsust ei hinnatud. |
| Pythoni hindamine | Pärast seda, kui esialgne käivitus mälupuuduse tõttu peatati, lõpetas vaikimisi `phi-3.5-mini` CPU-mudeliga kaitstud käivitus mõlemad viie juhtumiga hindamistabelid. Baastaseme koondskoor oli 0,95 ja spetsialiseeritud skoor 0,97; mudelhindaja andis kõigile kümnele vastusele hindeks 5/5. Need automaatsed skoorid ei tõenda vastuste kvaliteeti. |
| JavaScripti vestlus | Vaikimisi `phi-3.5-mini` mudel laaditi alla ja laaditi, kuid natiivne genereerimine ebaõnnestus mudeli 131 072 tokeniga konteksti võtme-väärtuse vahemälu eraldamisel. Väiksema väljundipiiranguga korduskäivitus väljastas vastuse, kuid peatati enne väljumise kinnitamist, kui samaaegsed kontrollid olid saadaoleva mälu peaaegu ammendanud. Järgmine kaitstud korduskatse peatati, kui vaba mälu langes alla ohutusläve. Piirangu toimimist lahendusena ei kontrollitud. |
| JavaScripti hindamine | Vaikimisi `phi-3.5-mini` mudel lõpetas mõlemad viie juhtumiga hindamistabelid. Baastaseme koondskoor oli 0,95 ja spetsialiseeritud skoor 0,97; mudelhindaja andis kõigile kümnele vastusele hindeks 5/5. Need automaatsed skoorid ei tõenda vastuste kvaliteeti. |
| JavaScripti tööriistakutse | Vaikimisi `qwen2.5-0.5b` näidis küsis ilmatööriista kasutamist ja kuvaski selle simuleeritud tulemuse, kuid lõppvastuses väideti ekslikult, et ilmnes tõrge. |
| JavaScripti tööriistakutse / Qwen3 | Isoleeritud koopia, milles muudeti ainult pseudonüüm väärtuseks `qwen3-0.6b` küsis ilmatööriista kasutamist ja kuvaski tulemuse, seejärel väljus uue selgesõnalise tühja vastuse veaga. |
| JavaScripti tööriistakutse / Phi-4-mini | Isoleeritud koopia, milles muudeti ainult pseudonüüm väärtuseks `phi-4-mini` peatati, kuna mudeli allalaadimine ei jõudnud kaheksa minuti jooksul lõpule. Tööriistakutset ei testitud. |
| JavaScripti Whisper | Vaikimisi näidis kasutas `openai-whisper-medium-generic-cpu:4`, tagastas teksti kõigi kuue WAV-faili kohta ja lõppes edukalt. Pikim salvestis jagati üheksaks lõiguks; väljundis oli väljajätteid ja transkriptsiooni täielikku täpsust ei hinnatud. |
| JavaScripti veebirakendus | Vaikimisi taustaprogrammi käivitamine ebaõnnestus algul pärast kataloogi transporditõrkeid; korduskatse laadis vaikimisi CPU-mudeli ja esitas ühist kasutajaliidest peata Edge'is. Artiklipäring tagastas HTTP 200 ja 724 kehtivat NDJSON-kirjet, sealhulgas voogedastatud kirjutaja teksti; uurija ja turunduse märgised jõudsid `done`ni, samal ajal kui kirjutaja jäi olekusse `running` ja toimetaja olekusse `waiting`. Päring ei jõudnud kümne minuti jooksul lõpule, seega hindaja tagasisideahelat ei kontrollitud. |
| C# vestlus, RAG ja agendid | Vestluse esialgne seadistus ebaõnnestus, kui SDK valis TensorRT RTX-mudeli pärast CUDA pakkuja allalaadimise tõrget. Pärast pakkuja edukat seadistamist käivitati muutmata `chat`, `rag`, `agent` ja `multi` käsud edukalt; väljundi kvaliteeti ei hinnatud süsteemselt. `phi-3.5-mini-instruct-trtrtx-gpu:2`Väljundi kvaliteeti ei hinnatud süsteemselt. |
| C# veebirakendus | Esialgsel käivitusel valiti TensorRT RTX variant pärast CUDA pakkuja allalaadimise tõrget; mudeli laadimine ebaõnnestus, sest CUDA teek puudus. Hilisem korduskatse lõpetas pakkuja seadistamise ja esitas kasutajaliidest peata Edge'is. Artiklipäring tagastas HTTP 200 ja 3016 kehtivat NDJSON-kirjet. Toimetaja palus teksti muuta, mistõttu uurimistöö ja kirjutamine käivitati uuesti, kuid järgmine toimetaja vastus oli vigane ja kasutajaliides kuvas vea, samal ajal kui kõik neli märgist jäid olekusse `done`. |
| C# tööriistakutse | Hilisemal käivitusel teatati käituspakkuja seadistamise õnnestumisest ja vaikimisi `qwen2.5-0.5b` laaditi alla, kuid valitud OpenVINO NPU variant ei laaditud, sest eksperimentaalne ONNX Runtime'i funktsioon polnud saadaval. Tööriistakutset ega selle lõppvastust ei saavutatud. |
| C# hindamine | Pärast käituspakkuja seadistamise õnnestumisest teatamist lõpetas vaikimisi `phi-3.5-mini-instruct-trtrtx-gpu:2` mudel mõlemad viie juhtumiga hindamistabelid. Baastaseme koondskoor oli 0,93 ja spetsialiseeritud skoor 0,94; mudelhindaja andis kõigile kümnele vastusele hindeks 5/5. Need automaatsed skoorid ei tõenda vastuste kvaliteeti. |
| C# Whisper | Vaikimisi `whisper-medium` allalaadimine ja `openai-whisper-medium-cuda-gpu:3` laadimine õnnestusid pärast pakkuja seadistamist. Transkriptsioon ebaõnnestus esimese WAV-faili puhul: käituskeskkond teatas, et puudub `nvrtc64_120_0.dll` ning esines cuDNN Flash Attentioni graafiviga. |
| 10. osa koostaja | `onnxruntime-genai` 0.20.0 installiti, kuid koostaja abiteave ei avanenud, sest puudus `onnx_ir` . Koostaja eeltingimuste installimine seadistatud paketiallikast põhjustas TLS-i ajalõppe ja paketi tervikluse kontrolli mittevastavuse. Üks järgnev korduskatse ebaõnnestus taas tervikluse kontrollis; sellest ei mindud mööda. Hugging Face'i mudeli konfiguratsioon oli kättesaadav, kuid teisendamist, vahemälu registreerimist ega järeldamist ei käivitatud. |

### 9. osa pika heli järelkontroll

Esialgsetest vaikimisi Pythoni ja JavaScripti käivitustest jäid mõlemast välja olulised lõigud `zava-full-project-walkthrough.wav` vaatamata sellele, et lõpulause prinditi. Eraldi piiratud Pythoni SDK 2.5.0 kontroll kasutas salvestise 30–60 sekundi lõigul sama `openai-whisper-medium-generic-cpu:4` mudelivarianti ja inglise keele valikut. See tagastas ainult `the`. Sama ajavahemiku jagamine kaheks 15-sekundiliseks päringuks tagastas generaatori võrdlusteksti sõnastusest märksa rohkem. See üks lõik ei võimaldanud kindlaks teha usaldusväärset lõigu pikkust.

Enne järgmist A/B-käitust määratles võrdlus **järjestatud sõnade tabamuse** kui väiketähtedeks teisendatud ASCII-tähtnumbriliste sõnatokenite pikima ühise alamjada pikkuse jagatuna võrdlusteksti tokenite arvuga `samples/audio/generate_samples.py`. See ei arvesta suur- ja väiketähti ega kirjavahemärke, kuid ei normaliseeri kõneldud arve ega tootenimesid; mõõdetakse sõnade kattuvust, mitte tähendust ega faktitäpsust. 15 sekundile üleminek pidi parandama mõlema lõpetatud raja kuue faili kaalumata keskmist vähemalt 0,05 võrra ning ükski fail ei tohtinud langeda rohkem kui 0,02. Need on praktilised kontrollkriteeriumid, mitte statistilised garantiid.

Pythoni, JavaScripti ja C# näidiste seansipõhised koopiad töötlesid kuut kaasasolevat WAV-faili Windows x64 keskkonnas SDK 2.5.0, inglise keele ja `openai-whisper-medium-generic-cpu:4`abil, kasutades kord 30-sekundilisi ja kord 15-sekundilisi lõike. Koopiad kasutasid seansi kohalikku mudelivahemälu; C# valis selgesõnaliselt CPU variandi ja jättis pakkujate allalaadimised vahele. Selle 15-sekundiline pakktöötlus jõudis viimase failini, enne kui viie minuti piirang selle peatas; see fail lõpetati eraldi uuel seansil sama mudeli ja lõigu pikkusega. Ümardatud tabamusskoorid olid kõigis kolmes rajas identsed:

| Salvestis | 30 sekundit | 15 sekundit |
|---|---:|---:|
| Kliendi päring | 1.000 | 1.000 |
| Projekti täielik ülevaade | 0.717 | 0.752 |
| Tootearvustus | 0.926 | 0.543 |
| Projekti kavandamine | 0.876 | 0.570 |
| Tugikõne | 0.988 | 0.988 |
| Töötoa ettevalmistus | 0.940 | 0.933 |
| **Kaalumata keskmine** | **0.908** | **0.798** |

Lühemad lõigud parandasid pika faili skoori, kuid vähendasid seda märgatavalt kahe teise faili puhul, mistõttu eelnevalt määratletud kontroll ebaõnnestus ja näidistes säilitati 30-sekundilised lõigud. Need on ühe CPU-variandiga kummagi seadistuse kohta tehtud üksikkäivitused; C# viimast faili käitati eraldi. Need ei tõenda üldist samaväärsust, täpsust ega väljajätete põhjust. Võrrelge täielikke transkriptsioone salvestistega.

### 8. osa kordusvõrdlus

Igas rajas käivitati järjest veel üks muutmata vaikemudeli hindamine samas Windows x64 masinas ning sama andmestiku, viibavariantide, SDK versioonide ja mudelivariantidega nagu eespool lõpetatud käivitustes. Python ja JavaScript kasutasid `Phi-3.5-mini-instruct-generic-cpu:2`; C# kasutas `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kõik kolm kordust lõpetati.

Enne kordusi määratles see kontroll kuvatud ümardatud skooride praktilised võrdluspiirid: koondskooride absoluutne erinevus kuni 0,05, iga reeglisoori puhul kuni 0,10 ja iga 1–5 hindamisskoori puhul üks punkt. Koondskoori piir on viie protsendipunkti suurune kontrollvahemik; reeglisoori piir arvestab väikest muutust diskreetses märksõnade kattuvuses ning hindamisskoori piir lubab ühe astme võrra muutust järjestusskaalal. Need on võrdlemiseks valitud piirid, mitte statistiliselt kinnitatud piirväärtused ega kvaliteedigarantiid.

| Rada | Baastaseme koondskoor: esimene → kordus | Spetsialiseeritud koondskoor: esimene → kordus | Juhtumite võrdlus |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Kõik kümme reeglisoori, hindamisskoori, märksõnaosa ja pikkuse/ning keelatud termini kontrollid jäid muutumatuks. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Kõik kümme reeglisoori, hindamisskoori, märksõnaosa ja pikkuse/ning keelatud termini kontrollid jäid muutumatuks. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Kümnest reeglisoorist seitse muutusid; kolm ületasid juhtumipõhise 0,10 tolerantsi. Kõik kümme hindamisskoori jäid väärtusele 5/5 ning pikkusekontrollid ei muutunud. Üks keelatud termini kontroll muutus ebaõnnestunust edukaks. |

C#puhul muutusid järgmised reeglisoorid: baastaseme juhtum 2: 0,87 → 1,00, 3: 0,93 → 0,87 ja 4: 0,87 → 1,00; spetsialiseeritud juhtum 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 ja 4: 0,67 → 0,93. Keelatud termini kontroll muutus spetsialiseeritud juhtumis 4. Kõik koondskooride muutused jäid 0,05 kontrollpiiri sisse; C# juhtumipõhine varieeruvus ületas reeglisoori kontrollpiiri, vaatamata koondskoorile. Näidised ei määra üldist juhtumipõhist läbimise piiri.

Need on kahe käivituse vaatlused raja kohta, mitte tõend üldise korratavuse või faktitäpsuse kohta. Identsed kuvatud skoorid ei tõenda, et mudeli vastused olid identsed.

## Kontrollid ja piirangud

| Kontroll | Tulemus |
|---|---|
| `python -m unittest discover -s python/tests -v` | Läbiti viisteist sihitud Pythoni testi, sealhulgas tööriista tulemuse väljastamine ja tühja vastuse käsitlemine, heligeneraatori veakäsitlus, hindaja vastuse sõelumine, pika WAV-faili tükeldamine, kirjutaja voo puhastamine ja orkestreerija muudatustaotluse raamimine. |
| Lõputöö toimetaja regressioonikontrollid | Kaks Pythoni testi, kaks JavaScripti testi ja C# testistik katavad aktsepteeritud, muudetud ja vigaseid toimetaja otsuseid. Pythoni ja JavaScripti testid katavad ka veasündmused esialgsel ja muudatuste järel käivitataval rajal. Mõlemad C# lõputööprojektid koostati nii, et hoiatusi käsitleti vigadena. |
| WAV-failide tükeldamise regressioonikontrollid | Läbiti üheksa seadistatud risti kasutatavat testi, sealhulgas kuue kaasasoleva WAV-faili päised, kanoonilised ja polsterdatud lõigud, PCM-andmete bait-baidilt säilimine ning vigaste sisendite tagasilükkamine JavaScriptis ja C#. Ainult JavaScripti käivituses läbiti neli testi ja jäeti viis risti kasutatavat juhtumit vahele, kui testistikud polnud seadistatud. |
| Pythoni kompileerimine | Kõik 20 jälgitavat ingliskeelse lähtekoodiga Pythoni faili kompileeriti, kasutades isoleeritud lühikesi väljundteid. |
| Pythoni veebirakenduse suitsutest | Võltsitud agentidega tagastas FastAPI testklient vastavad ühise kasutajaliidese failid ja 30 kehtivat NDJSON-kirjet artiklipäringu kohta, milles tehti kaks muudatust. See ei testinud töötavat mudelit ega brauserit. |
| `node --test` tööriistakutse ja hindamise testides | Isoleeritud SDK 2.5.0 installiga läbiti viis testi, sealhulgas lisatud tühja vastuse regressioonitest; API vastused olid võltsitud. |
| JavaScripti sõltuvuste kontrollid | Mõlema JavaScripti manifesti ajutised installid lahendasid SDK 2.5.0 ja deklareeritud sõltuvuspiirangud. Mõlema lahendatud sõltuvusgraafi turvanõuannete päringud ei leidnud probleeme; turvanõuannete allikate täielikkus pole teada. Hoidlasse lukustusfaile ei loodud. |
| `node --check` | Kõik 18 JavaScripti faili läbisid süntaksikontrollid. Pärast vastava natiivse koorma taastamist ajutisse keskkonda käivitusid edukalt isoleeritud SDK kontroll ja valitud vahemällu salvestatud mudelikäivitused. |
| JavaScripti veebirakenduse suitsutest | Isoleeritud koopia käivitati koos `node --no-warnings server.mjs` ja vahemällu salvestatud mudeliga. Piiratud `POST /api/article` tagastas 200 ning torustiku ja osalise kirjutaja sündmused. Pärast tee parandamist `GET /` ja `GET /app.js` tagastasid 200 ja vastasid ühise kasutajaliidese failidele; POST-päringut uuesti ei tehtud. |
| `dotnet build -warnaserror` | Mõlema lõputööprojekti sõltuvused taastati ja projektid koostati pärast ehitussõltuvuse uuendamist. Põhiprojekti sõltuvused taastati ja see koostati Agent Framework 1.28.0 ning OpenAI 2.15.0 abil. Versioon 1.29.0 oli valitud uusimaks stabiilseks väljalaskeks, kuid seda polnud seadistatud allikast saada (`NU1102`); selle käitusaegset käitumist ei kontrollitud. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Käsk ei teatanud praeguste allikate põhjal ühestki haavatavast paketist. See ei tõenda, et allikad sisaldavad täielikku nõuannete andmebaasi. |
| Põhiprojekti ühilduvusjärg | Seansi jaoks loodud koopia koostati 2. osa kataloogi, 5. osa vestluse ja 6. osa pealkirjade näidislõikudega, kasutades Agent Framework 1.28.0. Eraldi testimisraamistik läbis selle koopia põhjal 12 hindaja parseri testjuhtu. |
| C# RID-ita kontroll | Windowsi x64-süsteemis koostati seansi jaoks projekti koopia, millest `RuntimeIdentifier` omadus eemaldati; koostamine õnnestus hoiatuste käsitlemisel vigadena. Seejärel käivitati vahemällu salvestatud mudeliga vestlus SDK 2.5.0 abil; ARM64 ja macOS jäävad kontrollimata. |
| Ruff | Pythoni näidised, testid, heli generaator ja lõputöö API läbisid kontrolli `ruff check` pärast üheksa leiu lahendamist. |
| Dokumentatsioon | 136 viite seas ei leitud Markdowni ja HTML-i kohalike linkide, pildim viidete ega kohalike ankrute kontrollimisel vigu. Pärast platvormilingi parandamist vastasid edukalt 58 avalikku URL-i ja nende viidatud ankrud. Kontrollist jäeti välja üheksa kohalikku näidet, kolm XML-nimeruumi identifikaatorit ja üks paketiteenuse URL. Kontroll ei hõlma kõiki Markdowni lingivorminguid ega käivita kõiki koodilõike. |
| Pildi- ja helivarad | Kõik 18 jälgitavat pilti parsiti SVG-na või läbisid PNG CRC ja pildis voo kontrollid. Kõigi kuue jälgitava WAV-faili päised olid loetavad. Windowsi ajutises keskkonnas genereeriti pyttsx3 2.99 abil kuus WAV-faili; uuendatud skript genereeris ja kontrollis eraldi ühe lühikese WAV-faili ning jättis selle teisel käivitusel õigesti vahele. |
| Mermaid CLI | Juure manifesti skripte keelava ajutise installiga renderdati väike testdiagramm olemasoleva kohaliku Edge'i brauseri abil SVG-vormingusse. Repositooriumis pole jälgitavaid `.mmd` lähtefaile. |
| Genereeritud varad | Värskenduscommittidesse ei lisatud tõlgitud faile, mudelivarasid ega genereeritud heli. |
| NPU valideerimisskript | `tests/validate-npu-workaround.tests.ps1` läbis Windows PowerShellis ja PowerShell 7-s simuleeritud õnnestumise ja nurjumise juhtumid. Windowsi x64-süsteemis peatus tegelik eelkontroll punktis `NU1102` enne näidiste käivitamist; NPU käivitamist ei kinnitatud. |

Esimene tükeldamata Pythoni Whisperi päring kärpis 34,9-sekundilise salvestise. Tükeldamisega jõudis 251,8-sekundiline salvestis viimase lauseni. Kõik kolm rada tagastasid teksti kõigi kuue komplekti kuuluva salvestise kohta, kasutades ainult vahemälu `whisper-tiny` valideerimiskoopiaid. See näitab paremat katvust, mitte täielikku transkriptsioonikvaliteedi ega keeltevahelise võrdsuse testi. JavaScript ja C# leiavad nüüd RIFF-vormingu ja andmeplokid; Python kasutab standardset `wave` parserit.

Kuue failiga kontrollides kasutati käske `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` ja `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Koopiad kasutasid komplekti kuuluvat WAV-kataloogi ja vahemällu salvestatud CPU-mudelit ega lubanud mudeleid alla laadida; vaikekonfiguratsiooni ei testitud. JavaScripti testide täielik avastuskäivitus takerdus kahe muu testi puuduvate checkout-sõltuvuste taha; sihitud WAV-i ja redaktori testid läbisid kontrolli. `whisper-medium` Täielik JavaScripti testide avastuskäivitus takerdus kahe muu testi checkout-sõltuvuste puudumise tõttu; sihitud WAV-i ja redaktori testid läbisid kontrolli.

Hindamisnäidised aktsepteerivad nüüd paljast JSON-skoori või mitte-JSON-tekstis selgelt tuvastatavat skoori ning annavad teada, kui põhjendus puudub. Muud vigased hindaja vastused peatavad käivituse, selle asemel et luua vaikimisi skoor. Läbivaadatud laboritöödes kasutatakse olemasolevat töötoa struktuuri ning lisatakse sihitud selgitusi ja hoiatusi, kuid algajatele kirjutamise täielikku kontrollnimekirja – sh järkjärgulisi koodinäiteid ja jaotiste sissejuhatusi – ei järgita ühtselt. Enne täieliku stiilinõuetele vastavuse väitmist on vaja täiendavat pedagoogilist ülevaatust.

## Issue'ite ja pull request'ide olek

2026-12-13 tehtud kirjutuskaitstud päring tagastas kolm avatud issue'it, mitte ühtegi avatud pull request'i ega viimase 90 päeva jooksul suletud issue'it. Kõigil kolmel avatud issue'il puudusid sildid ja määratud kasutajad; #issue'il 7 polnud üle 60 päeva tegevust olnud. Allpool esitatud soovitused ei tähenda GitHubis tehtud toiminguid.

| Issue | Osa / keel | Kategooria | Tõsidus | Olek | Duplikaat / ülesvoolu | Soovitatav tegevus |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Pythoni SDK | SDK/API muudatus | Kõrge | Kinnitust leidis `origin/main`: teatatud 0.x-sõltuvus ja impordid on endiselt alles. Värskendusharus viidi näidised üle. | — | Enne sulgemise otsustamist vaadake üleviimine üle. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Paigaldamine / Windows ARM64 | Riistvara / installer | Kõrge | Algset paigaldustõrget ARM64 peal ei õnnestunud korrata. Teatatud väljalaskevara tagastas HEAD-päringule HTTP 200. | Seotud issue'iga #30; aluseks olev samaväärsus pole kinnitatud. | Enne otsustamist paluge värsket ARM64 paigaldustulemust. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Paigaldamine / Windows x64 | Installer | Kõrge | Algsel kuvatõmmisel on näha 404. Teatatud väljalaskevara tagastas HEAD-päringule HTTP 200; uut paigaldust ei proovitud. | Seotud issue'iga #29; arhitektuur on erinev. | Enne otsustamist paluge värsket x64 paigaldustulemust. |

| PR | Pealkiri | Tüüp | CI | Konfliktid | Risk | Soovitatav tegevus |
|---|---|---|---|---|---|---|
| — | Avatud pull request'e ei tagastatud | — | — | — | — | Tegevust pole vaja. |

Silte, kommentaare, sulgemisi ega ühinemisi ei tehtud. Ülaltoodud issue'ite olek on hetkeülesvõte, mitte ammendav taasesitus.

## Sisu ja valideerimise leiud

| ID | Valdkond | Leid | Kategooria | Tõsidus | Otsus / tõendid | Seotud issue |
|---|---|---|---|---|---|---|
| C1 | 8. osa / kõik rajad | Hindaja väljund võis Pythoni käivituse nurjata või vaikselt tekitada vaikeskoori. | Katkine näidis | Keskmine | Parsimine parandati ning lisati sihitud Pythoni ja JavaScripti testid. Vaikemudeli käivitused ja üks korduskäivitus läbisid kõigi kolme raja mõlemad hindamistabelid; varasemad väikese mudeliga käivitused peatusid vigase hindajaväljundi tõttu. C# näitas kordustestis juhtumite kaupa erinevusi; laiem korratavus jääb kontrollimata. | — |
| C2 | 10. osa | Lingitud Olive'i retseptide repositoorium tagastas HTTP 404. | Katkine link | Madal | Link asendati toimiva Olive'i dokumentatsiooniga; praegune Microsoft Learn juhend viitab endiselt kättesaamatule repositooriumile. Ülesvoolu teavitus on võimalik, kuid seda pole esitatud. | — |
| C3 | NPU valideerimisskript | Skript kasutas kõvakodeeritud kohaliku checkout'i teed ning kinnitas ajaloolisi seadme-, versiooni- ja käivitustulemusi. | Skript | Keskmine | Teed ja aruandlus parandati, lisati koostamise eelkontroll ning logi indikaatorid märgiti ebaselgeteks. Tegelik NPU käivitus on endiselt blokeeritud. | — |
| C4 | C# / põhiprojekt | Agent Framework 1.29.0 polnud seadistatud paketiallikast saadaval. | Sõltuvuse saadavus | Kõrge | Valiti stabiilne versioon 1.28.0; tegelik projekt taastati ja koostati ning vahemällu salvestatud mudeliga koopia katsetas Agent Frameworki täielikke ja voogedastusega kõnesid. Hilisemad väljalasked ja vaikemudeli käivitused jäävad kontrollimata. | — |
| C5 | JavaScript / kõik näidised ja lõputöö | Skripte keelavate SDK installidega ei kaasnenud täielikke natiivkäitusaja komponente. | Keskkond / SDK paigaldus | Kõrge | Vastavad natiivkomponendid taastati eraldi ajutises keskkonnas; SDK 2.5.0 käivitus ja valitud vahemällu salvestatud mudeli käivitused õnnestusid. Vaikimisi paigaldus ja ülejäänud näidised jäävad kontrollimata. | — |
| C6 | Paigaldamine / Windows | ARM64 ja x64 kohta teatati installeri 404-vigadest. | Mudeli / käituskeskkonna paigaldus | Kõrge | Mõlemad ajaloolised vara-URL-id tagastasid HEAD-päringule HTTP 200; paketi paigaldamist ja ARM64 käivitust uuesti ei testitud. | #29, #30 |
| C7 | 12. osa / JavaScript | Veebiserver lahendas jagatud kasutajaliidese asukohaks `src` lõputöö juurkausta asemel, mistõttu staatilised päringud tagastasid 404. | Katkine rakendus | Keskmine | Suhteline kasutajaliidese tee parandati; eraldatud server tagastas vastavad HTML- ja JavaScripti failid. | — |
| C8 | 9. osa / heligeneraator | Skript teatas edukast lõpetamisest ka siis, kui WAV-fail puudus või oli tühi. | Katkine skript | Keskmine | Puuduva või tühja väljundi korral lisati tõrge, nurjumisel peatati mootor ja lisati sihitud testid. | — |
| C9 | 9. osa / JavaScript | Lühike transkriptsioon tagastas loetava teksti, kuid SDK 1.2.4 ja 2.5.0 puhul ei teatanud heli kestust. | SDK / API käitumine | Madal | Enne ülesvoolu teavituse kaalumist võrrelge kestuse metaandmeid praeguse SDK lepinguga. | — |
| C10 | 7. ja 12. osa / Python | Redaktsiooniteavitused olid ennikud ning lõplikest hindamisloenditest puudusid reavahetused, mis rikkus NDJSON-i raamimist; samuti jäid välja viimase redaktsiooni lõpetamissündmused. | Katkine rakendus | Keskmine | Raamistus ja lõppoleku sündmused parandati; sihitud testid katavad aktsepteerimise, kaks redaktsiooni ja võltsitud HTTP-vastuse. Reaalajas käivitus voogedastas korrektset NDJSON-i, kuid ei jõudnud kümne minutiga redaktorini. | — |
| C11 | 7. ja 12. osa / kõik rajad | Vigast redaktori väljundit käsitleti aktsepteerimisena, mistõttu võis üle vaatamata artikkel saada heakskiidu. | Katkine rakendus | Kõrge | Pythonis, JavaScriptis ja mõlemas C# rakenduses lükatakse tagasi vigased või tundmatud otsused; veebitaustaprogrammid väljastavad vea. Sihitud võrguühenduseta testid katavad kõik rajad. | — |
| C12 | 9. osa / JavaScript ja C# | Tükeldajad eeldasid 44-baidist WAV-päist, kuid kõigi kuue komplekti kuuluva salvestise heliandmed algavad baidist 46. | Katkine näidis | Keskmine | RIFF-plokid parsitakse ja PCM-kaadrid säilitatakse; radadeülesed testid võrdlevad tükeldatud andmeid baithaaval ning vahemällu salvestatud mudeli valideerimiskoopiad transkribeerisid kõik kuus faili. | — |
| C13 | Natiivne JavaScripti vestlus | Vaikimisi `phi-3.5-mini` genereerimisel ei õnnestunud Windowsi x64-süsteemis konteksti vahemälu eraldada. | SDK / mudeli käitumine | Kõrge | Lisati tõrkeotsingu juhised; väiksem väljundipiirang ei tõendanud, et vaikekäivitus oleks ohutu ja lõpule jõuaks. Enne ülesvoolu teavituse esitamist korrake katset ja uurige konteksti eraldamist. | — |
| C14 | C# / käituskeskkonnad | Pakkuja ja mudeli valimine põhjustas järeldustõrkeid. | SDK / pakkuja valik | Kõrge | Vaikimisi vestlus ja veebikäivitus nurjusid algul pärast CUDA pakkuja seadistamise ebaõnnestumist ja TensorRT RTX mudeli valimist; hilisem hindamiskäivitus õnnestus pärast pakkuja seadistamist. Tööriistakutsetega OpenVINO NPU variant nurjus, sest katseline käituskeskkonna funktsioon polnud saadaval. CUDA vaikimisi Whisper nurjus järeldamisel puuduva NVRTC ja cuDNN-i vea tõttu. Eraldatud CPU variandi allalaadimine nurjus kõigis kaheksas kandidaatpiirkonnas, seega varuvarianti ei lisatud. | — |
| C15 | 11. osa / kõik rajad | Laboritöö juhendas õppijaid vastust tööriista tulemustega võrdlema, kuid näidised ei kuvanud tagastatud tulemusi. | Näidise väljund | Keskmine | Enne lõplikku vastust prinditakse kõigis kolmes rajas iga simuleeritud tööriistatulemus. Pythoni ja JavaScripti väljundite regressioonitestid läbisid kontrolli, Pythoni vaikekäivitus kuvas tulemuse ja C# läbis range koostamise; C# reaalajas väljund jääb kontrollimata. | — |
| C16 | 11. osa / kõik rajad | Mudel võib pärast tööriistakutset tagastada tühja vastuseteksti, kuid näidised teatasid protsessi õnnestumisest või ei kuvanud kasulikku vastust. | Näidise veakäsitlus | Keskmine | Tühjad otsesed või tööriistakutsejärgsed vastused kajastatakse vigadena. Sihitud Pythoni ja JavaScripti testid katavad mõlemad juhtumid ning reaalajas Qwen3 kontrollid käivitasid tööriistakutsejärgse vea mõlemas rajas. C# läbis range koostamise, kuid selle reaalajas vastusetee jääb kontrollimata. | — |
| C17 | 12. osa / jagatud kasutajaliides | Pärast redaktori tõrget C# redaktsiooni ajal kuvas kasutajaliides vea, kuid kõigil neljal agendi märgil oli endiselt olek `done`. | Olekute aruandlus | Keskmine | Redaktsiooni ajal lisati kõigisse radadesse uurija käivitumise sündmused ning redaktori käivitumise sündmused C# ja JavaScripti redaktsiooni voogudes. Edge'is deterministliku JavaScripti redaktsiooni-ja-vea voo käivitamisel kuvati viga ning redaktori märk jäi olekusse `running`, mitte olekusse `error`. Jagatud kasutajaliidese veaoleku käsitlemine ja edukas brauseri regressioonitest on endiselt tegemata. | — |
| C18 | 9. osa / pikk heli | Pythoni ja JavaScripti vaiketranskriptsioonidest puudusid olulised lõigud, kuigi jõuti viimase lauseni. | Mudeli / SDK käitumine | Kõrge | Kuue faili ja kolme raja CPU-võrdluses parandasid 15-sekundilised tükid ühe pika faili skoori, kuid vähendasid oluliselt kahe teise skoori. Säilitati 30-sekundilised tükid ja lisati õppijale juhised; põhjus, usaldusväärne tükeldamisstrateegia ja laiem võrdsus jäävad kontrollimata. | — |

Ajaloolised teadaolevad probleemid 1–3 ja 5 viitavad ülesvoolu aruannetele, mis suleti lõpetatuna; need sulgemised ei tõenda, et praegust SDK-d oleks Snapdragon-riistvaral valideeritud. Praegune SDK 2.5.0 pakett sisaldab `net8.0`, `net9.0` ja `netstandard2.0` kooste. JavaScripti Whisperi probleem jääb kontrollimata ning sellel pole kinnitatud vastavat issue'i linki.

## Turbeülevaatus

Privaatselt tehtud sihitud ülevaatus hõlmas värskendust ja asjakohaseid repositooriumi piire. Värskendusega seotud ärakasutatavat probleemi ei tuvastatud. Haru commit'i paikade regulaaravaldistega skannimisel ei leitud vasteid kontrollitud privaatvõtme, loa ega ühendusstringi mustritele; binaarsisu ja tundmatuid saladusevorminguid ei kontrollitud. Varasemas ajaloo kontrollis vaadeldi 1654 tekstiplokki, kuid jäeti vahele 611 binaarplokki ja kaks üle 2 MiB suurust plokki. Kumbki kontroll ei asenda spetsiaalset kogu ajaloo saladuste skannimist.

GitHub Advisory Database'i päringud hõlmasid kohalikust Pythoni valideerimiskeskkonnast ning vahemällu salvestatud npm- ja NuGet-sõltuvusgraafikutest 359 eri versiooni. Tulemused on talletatud privaatselt hooldajate ülevaatuseks. Need on lahendatud versioonide hetkeülesvõtted, mitte kõigi manifestides lubatud versioonide ega kõigi platvormipõhiste sõltuvuste audit. Repositooriumi turbesätete olemasolu ei õnnestunud kindlaks teha.

## Viited

- [Foundry Local SDK viide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK migreerimisjuhend](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Locali loomuliku heli juhend](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Locali kohandatud mudeli kompileerimise juhend](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI mudeliehitaja](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Soovitatavad järgmised sammud

1. Valideeri peamise C# #-projekti vaikemudelid ja kaalu uuemate Agent Frameworki versioonide kasutuselevõttu pärast nende väljalaskemärkmete kontrollimist.
2. Käivita iga vaikemudeli näidis ja kõik Zava taustaprogrammid Windowsis ja macOS-is, sealhulgas voogedastus, versioonid, hindamine, transkriptsioon ja tööriistakutse tulemuste kvaliteet. Märgi üles mudeli variant ja riistvara.
3. Valideeri Qwen3 teisendamise ja registreerimise töövoog algusest lõpuni või asenda see kontrollitud ajakohase retseptiga.
4. Kontrolli ajaloolisi teadaolevaid probleeme asjakohase riistvaraga. Lõpeta eraldi probleemide, tõmbetaotluste ja privaatse turbetöö töövood enne kogu hoidla valideerituks kuulutamist.
5. Lisa Windowsi ja macOS-i jaoks mudelivaba tõmbetaotluse töövoog, mis taastab sõltuvused, kompileerib ja kontrollib Pythoni lint-tööriistaga, käivitab valitud Pythoni ja JavaScripti testid, kontrollib JavaScripti süntaksit ning ehitab kõik kolm C# #-projekti. Lisa C# suitsutest.

## Haldaja tegevusloend

- **Tõmbetaotlused:** Varasem hetkeseis ei näidanud ühtegi avatud tõmbetaotlust. Värskendus on nüüd avatud kui #31; vaata enne ühendamist üle seal loetletud valideerimislüngad.
- **Probleemid:** Palu probleemide #29 ja #30 esitajatel oma vastavaid paigaldusi uuesti proovida. Vaata #7 migratsioon üle, enne kui otsustad, kas see sulgeda. Haldaja kinnituseta ei tehta ettepanekut midagi sulgeda ega ühendada.
- **Ülesvoolu:** Microsoft Learnsi kohandatud mudeli juhend viitab kättesaamatule Olive'i retseptide hoidlale. Teata sellest dokumentatsioonilingist ülesvoolu pärast sobiva kanali kinnitamist; ülesvoolu probleemi ei esitatud.
- **Kogukonna heaolu ja turvalisus:** Kaalu Microsofti standardseid `SECURITY.md` ja kaastööde/tugijuhiseid. Hoidla turbesätteid ei kontrollitud. Haldaja peaks sobivuse korral kontrollima ja lubama Dependaboti hoiatused ja turvavärskendused, saladuste skannimise koos tõukekaitsega ning CodeQL-i.
- **Saladused:** Spetsiaalset kogu ajalooga saladuste skannimist polnud saadaval, seega ei saa saladuste vahetamise kohta järeldusi teha.
- **Käitusajakeskkonnad ja mudelid:** Lõpeta vaikemudelite käivitamised, eriti loomuliku JavaScripti mälu eraldamise ja C# pakkuja valimise juhud; macOS-i ja NPU käivitamised on endiselt kontrollimata. Hinda uuemaid Agent Frameworki versioone eraldi.

### Ülesvoolu teadete mustandid

Need ülesvoolu kandidaadid on ainult mustandid. Enne teate esitamist kinnita õige hoidla ja taasesita käitumine.

**Loomuliku JavaScripti konteksti mälu eraldamine**

> **Pealkiri:** Phi-3.5 loomuliku vestluse vaikeseadistus proovib eraldada suure konteksti vahemälu
>
> Windows x64-s laaditi Foundry Locali JavaScripti SDK 2.5.0 `Phi-3.5-mini-instruct-generic-cpu:2`, kuid `ChatSession.processStreamingRequest()` 131 072 tokeniga konteksti võtme-väärtuse vahemälu eraldamine ebaõnnestus. Väljundi piirang ei taganud kontrollitud edukat käivitust. Palun selgitage, kuidas piirata loomulikku konteksti eraldamist ja kas mudeli teatatud konteksti pikkus on ootuspärane.

**C# pakkujast teadlik mudelivalik**

> **Pealkiri:** Pärast CUDA pakkuja seadistamise nurjumist valiti TensorRT RTX variant
>
> Windows x64-s Foundry Locali C# SDK 2.5.0-ga nurjus CUDA pakkuja allalaadimine, samal ajal kui teised pakkujad registreeriti. Vaikimisi `phi-3.5-mini` otsing valis TensorRT RTX variandi, mille laadimine seejärel ebaõnnestus, sest `onnxruntime-genai-cuda.dll` puudus. Palun selgitage, kuidas peaksid rakendused osalise pakkuja seadistamise järel kasutuskõlbliku variandi valima.

**Kohandatud mudeli dokumentatsiooni link**

> **Pealkiri:** Kohandatud mudeli kompileerimise juhend viitab kättesaamatutele Olive'i retseptidele
>
> Foundry Locali kohandatud mudeli kompileerimise juhend viitab Olive'i retseptide hoidlale, mis tagastas kontrollimise ajal HTTP 404. Palun kinnitage retseptide praegune asukoht ja uuendage linki. Töötuba viitab ajutise alternatiivina Olive'i dokumentatsioonile.

**JavaScripti heli kestuse metaandmed**

> **Pealkiri:** Selgitage loomuliku helitranskriptsiooni tagastatavaid kestuse metaandmeid
>
> Windows x64-s ainult vahemälu kasutavas kontrollis Foundry Locali JavaScripti SDK 2.5.0 ja `whisper-tiny`abil tagastati lühikese WAV-faili kohta transkriptsioonitekst, kuid heli kestust ei täheldatud. Palun kinnitage, kas kestuse metaandmeid peaks tagastama, ja kui jah, siis kirjeldage, kuidas neid hankida. Enne teate esitamist korrake katset praeguse SDK-ga.

**Whisperi pika heli väljajätmised**

> **Pealkiri:** Whisper medium võib 30-sekundilisest helipäringust suurema osa välja jätta
>
> Windows x64-s Pythoni SDK 2.5.0 ja `openai-whisper-medium-generic-cpu:4`korral tagastas töötoa `zava-full-project-walkthrough.wav` 30–60 sekundi vahemik ingliskeelse suvandiga ainult `the` . Sama vahemiku kohta esitatud kaks eraldi 15-sekundilist päringut tagastasid märksa rohkem kõnet. Muutmata Pythoni ja JavaScripti näidised jätsid ka kogu väljundis lõike vahele. Palun uurige eeldatavat päringu pikkust ja seda, kas see käitumine on omane mudeli variandile või käituskeskkonnale. See on mustand; ülesvoolu probleemi ei esitatud.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->