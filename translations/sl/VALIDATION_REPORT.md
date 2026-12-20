# Poročilo o preverjanju: SDK in osvežitev vsebine

## Obseg in povzetek

To poročilo zajema delavnico Foundry Local v angleškem izvirniku, vzorce in vire za uvajanje. Zabeležena so opravljena preverjanja in področja, ki jih ni bilo mogoče preveriti. Samodejno ustvarjeni prevodi so izključeni.

- Posodobljeni so bili Python, JavaScript in C# Primeri SDK-jev in angleška navodila; samodejno ustvarjeni prevodi niso bili urejeni.
- V sistemu Windows x64 se je več primerov Python zagnalo z majhnim modelom iz predpomnilnika. Vrednotenja s privzetim modelom so v vseh treh razvojnih sklopih uspešno zaključila obe ocenjevalni lestvici s petimi primeri; končna odgovora v Pythonu in JavaScriptu, ki sta uporabljala klice orodij, sta bila netočna, čeprav so se klici orodij uspešno izvedli.
- Regresijski testi za Python in testi klicev orodij v JavaScriptu, ki so uporabljali nadomestne objekte, so bili uspešni. Vsi trije projekti C# so uspešno prestali stroge gradnje, potem ko je bila za glavni projekt izbrana različica Agent Framework 1.28.0. Izolirani zagoni JavaScripta so preizkusili SDK, klice orodij in omejen cevovod Zava z modelom iz predpomnilnika.
- macOS, Windows ARM64/NPU, pretvorba modelov po meri, popolna pokritost privzetega modela in celoten cevovod uporabniškega vmesnika Zava niso bili preverjeni.

## Testno okolje

Opaženi zagoni v živo so uporabljali sistem Windows x64 s procesorjem Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 in SDK za Python 2.5.0. Agent Framework za Python je bil `1.0.0b261106`, SDK OpenAI za Python pa je bil različice 2.54.0. Nameščeni manifest delavnice dovoljuje razpon različic; navedene so dejansko preizkušene različice.

Paket wheel SDK-ja za Python 2.3.1, ki je najnižja različica, navedena v manifestu, deklarira zvočne uvoze, ki jih uporablja vzorec Whisper. To statično preverjanje ne potrjuje, da se vzorec izvaja s to starejšo različico.

Preverjanja JavaScripta so uporabljala Node.js 24.24.0 in SDK OpenAI za JavaScript 4.104.0. Začetni zagoni so uporabljali SDK Foundry Local za JavaScript 1.2.4. Poznejša preverjanja, omejena na predpomnilnik, so uporabljala SDK 2.5.0 z ONNX Runtime 1.32.0 in ONNX Runtime GenAI 0.20.0, ki sta bila ločeno obnovljena v začasnem prostoru seje. C# preverjanja gradnje so uporabljala .NET SDK 10.0.405.

Prejšnji preizkusi klepeta v Pythonu v živo so v pomnilniku preglasili vzdevek modela in predpomnilnik, da bi uporabili predpomnjeno različico `qwen2.5-0.5b` CPU. Vzorčne datoteke še vedno privzeto uporabljajo svoje dokumentirane vzdevke. Uspešni preizkusi Whisper so uporabljali `whisper-tiny`, ne privzete različice vzorca `whisper-medium`; poznejši poskusi s privzetim modelom so navedeni spodaj.

Zagoni v živo za C# so uporabljali lokalno kopijo glavnega projekta, ustvarjeno samo za sejo, z enakimi odvisnostmi kot projekt delavnice. Ta kopija je uporabljala predpomnjene modele `qwen2.5-0.5b` ali `whisper-tiny` CPU, preskočila prenos ponudnikov izvajanja in se ob manjkajočem modelu končala z napako, namesto da bi ga prenesla. S tem niso preverjeni privzeti vzdevki ali nespremenjena zagonska konfiguracija.

V tej kopiji se je `dotnet run --no-build --project <copy> -- <command>` uspešno končal za `chat`, `rag`, `agent`, `multi`, `toolcall` in `whisper` (z `samples/audio/zava-customer-inquiry.wav` izrecno posredovanim). Ukaz `eval` se je po šestih rezultatih ustavil zaradi neveljavnega JSON-a ocenjevalnika. Uspešen zaključek procesa ne potrjuje kakovosti odgovorov.

Konzola zaključnega projekta v C# je bila prav tako preizkušena v lokalni kopiji, ustvarjeni samo za sejo, z majhnim modelom iz predpomnilnika, onemogočenimi prenosi in ponovnimi poskusi ter krajšimi pozivi in omejitvami žetonov. Cevovod se je zaključil, vendar je bil članek odrezan in je vseboval netočne trditve. Kopija je bila zgrajena brez metapodatkov SourceLink, ker ni bila znotraj odjave Git; dejanski projekt je že uspešno prestal strogo gradnjo.

Zagoni JavaScripta v živo so uporabljali izolirane kopije in lokalno kopijo `qwen2.5-0.5b`. Za zaključni projekt so kopije privzeti vzdevek nadomestile s tem modelom CPU, zahtevale že predpomnjen model, onemogočile prenose in ponovne poskuse ter skrajšale pozive in omejitve žetonov. Tudi spletna kopija je uporabljala prehodna vrata povratne zanke. Omejeni cevovod CLI je bil ponovljen s SDK-jem 2.5.0. Ti zagoni ne potrjujejo delovanja s privzetim modelom, celotne povratne zanke ali celovite kakovosti odgovorov.

## Popis

Popis zajema datoteke v angleškem izvirniku, ki jim sledi nadzor različic, in navaja ciljno usmerjene teste, ne pa celovite pokritosti s testi. Datumi zadnje objave se nanašajo na to vejo. Samodejno ustvarjeni prevodi in prevedene slike so izključeni.

| Pot | Vrsta | Jezik/izvajalno okolje | Datoteka odvisnosti | Testi | Zadnja objava |
|---|---|---|---|---|---|
| `.gitignore` | Konfiguracija | Razno | — | Ne/Da | 2026-03-10 |
| `AGENTS.md` | Dokumentacija | Markdown/besedilo | — | Ne/Da | 2026-12-13 |
| `CHANGELOG.md` | Dokumentacija | Markdown/besedilo | — | Ne/Da | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentacija | Markdown/besedilo | — | Ne/Da | 2026-12-13 |
| `LICENSE` | Dokumentacija | Markdown/besedilo | — | Ne/Da | 2026-03-06 |
| `README.md` | Dokumentacija | Markdown/besedilo | — | Ne/Da | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentacija | Markdown/besedilo | — | Ne/Da | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/BasicChat.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/MultiAgent.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/Program.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ne | 2026-03-11 |
| `csharp/RagPipeline.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/SingleAgent.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/ToolCalling.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Vzorec | .NET | `csharp/csharp.csproj` | Ciljno usmerjeno | 2026-12-13 |
| `csharp/csharp.csproj` | Konfiguracija | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Vir | Slika | — | Ne/Da | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Vir | Slika | — | Ne/Da | 2026-03-11 |
| `images/part1-architecture.png` | Vir | Slika | — | Ne/Da | 2026-03-06 |
| `images/part12-architecture.svg` | Vir | Slika | — | Ne/Da | 2026-03-11 |
| `images/part12-message-types.svg` | Vir | Slika | — | Ne/Da | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Vir | Slika | — | Ne/Da | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part5-agent-pattern.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part6-feedback-loop.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part6-shared-context.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part7-zava-architecture.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Vir | Slika | — | Ne/Da | 2026-03-08 |
| `images/tool-calling-flow.svg` | Vir | Slika | — | Ne/Da | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Vir | Slika | — | Ne/Da | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Vzorec | Node.js | `javascript/package.json` | Ciljno usmerjeno | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | Ne/Da | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Vzorec | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Vzorec | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Vzorec | Node.js | `javascript/package.json` | Ciljno usmerjeno | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | Ne/Da | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Vzorec | Node.js | `javascript/package.json` | Ciljno usmerjeno | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | Ne/Da | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Vzorec | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local.mjs` | Vzorec | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/package.json` | Konfiguracija | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratorij | Markdown | — | Ne/Da | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratorij | Markdown | — | Ne/Da | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratorij | Markdown | — | Ne/Da | 2026-12-13 |
| `package.json` | Konfiguracija | Node.js | `package.json` | Ne/Da | 2026-03-06 |
| `python/foundry-local-eval.py` | Vzorec | Python | `python/requirements.txt` | Ciljno usmerjeno | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Vzorec | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-rag.py` | Vzorec | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Vzorec | Python | `python/requirements.txt` | Ciljno usmerjeno | 2026-12-13 |
| `python/foundry-local-whisper.py` | Vzorec | Python | `python/requirements.txt` | Ciljno usmerjeno | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Vzorec | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local.py` | Vzorec | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/requirements.txt` | Konfiguracija | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | Ne/Da | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | Ne/Da | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | Ne/Da | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Preizkus | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Preizkus | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Preizkus | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Vir | Zvok/dokumentacija | Glejte README za zvok | Ne | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skript | Python | Glejte README za zvok | Ciljno preverjeno | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Vir | Zvok/dokumentacija | Glejte README za zvok | Ne | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Vir | Zvok/dokumentacija | Glejte README za zvok | Ne | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Vir | Zvok/dokumentacija | Glejte README za zvok | Ne | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Vir | Zvok/dokumentacija | Glejte README za zvok | Ne | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Vir | Zvok/dokumentacija | Glejte README za zvok | Ne | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Vir | Zvok/dokumentacija | Glejte README za zvok | Ne | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Preizkus | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Preizkus | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguracija | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Preizkus | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skript | PowerShell | — | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplikacija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguracija | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplikacija | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguracija | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplikacija | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguracija | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ciljno preverjeno | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguracija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ciljno preverjeno | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplikacija | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Preizkus | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Preizkus | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Preizkus | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Preizkus | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Uporabniški vmesnik | Brskalnik | — | Ne | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Uporabniški vmesnik | Brskalnik | — | Ne | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Uporabniški vmesnik | Brskalnik | — | Ne | 2026-03-11 |

Imenik `.github/` delovnega toka CI za repozitorij, konfiguracije Dependabot ali delovnega toka CodeQL `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` ali `CONTRIBUTING.md` v prevzeti kopiji ni bilo najdenega. Nastavitve repozitorija in varnostne funkcije na ravni organizacije niso bile preverjene.

## Povezava laboratorijskih vaj s kodo

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Vaje CLI | Vaje CLI | Vaje CLI |
| 2–3: SDK in klepet | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: En agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Več agentov | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zaključna vaja Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Vrednotenje | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Modeli po meri | Ukazi laboratorijskih vaj in primeri v vrstici | Ukazi laboratorijskih vaj in primeri v vrstici | Ukazi laboratorijskih vaj in primeri v vrstici |
| 11: Klicanje orodij | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Spletni uporabniški vmesnik | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Zaključek | Povzetek | Povzetek | Povzetek |

Del 12 uporablja datoteke v `zava-creative-writer-local/ui/`. Del 9 uporablja `samples/audio/`. Deli 1, 10 in 13 nimajo namenske vzorčne datoteke za vsak jezik. Preslikane datoteke obstajajo; to preverjanje ne potrjuje, da je bil izveden vsak delček kode.

## Rezultati po delih in poteh

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Različica CLI, katalog in ukazi za informacije o modelu so bili preverjeni v sistemu Windows. Privzeti interaktivni zagon modela ni bil ponovno preverjen. | Isti CLI. | Isti CLI. |
| 2–3: SDK in klepet | Upravljalnik SDK, nalaganje modela, dinamično odkrita končna točka in pretočni klepet so delovali s predpomnjenim majhnim modelom. | Kopija izvornega primera klepeta z SDK 2.5.0, omejena na uporabo predpomnilnika, je pretočno vrnila odgovor. Privzeti vzdevek v tem zagonu ni bil preizkušen, odgovor pa je vseboval dejanske napake. | Privzeti vzorec klepeta se je po nastavitvi ponudnika uspešno zagnal. |
| 4: RAG | Vzorec se je zagnal s predpomnjenim majhnim modelom. Kakovost izhoda ni bila sistematično ocenjena. | Omejena kopija SDK 2.5.0 se je zagnala s predpomnjenim modelom, vendar je vključila podrobnosti o namestitvi, ki jih v pridobljenem kontekstu ni bilo. | Privzeti vzorec RAG se je po nastavitvi ponudnika zagnal; kakovost utemeljevanja na virih ni bila sistematično ocenjena. |
| 5–6: Agenti | Vzorci za enega in več agentov so se zagnali s predpomnjenim majhnim modelom. Opazovani so bili popolni in pretočni odgovori v Agent Framework; dvokrožna seja si je zapomnila ime, navedeno v prvem krogu. | Omejeni izvodi SDK 2.5.0 so s predpomnjenim modelom uspešno izvedli klice za enega in več agentov; izhod za več agentov je bil odrezan. | Privzeta vzorca za enega in več agentov sta se po nastavitvi ponudnika uspešno izvedla; kakovost izhoda ni bila sistematično ocenjena. |
| 7: Zaključna vaja Zava | Preizkusi agentov z navideznimi podatki pokrivajo sprejem in dva kroga popravkov. Celoten cevovod z dejanskimi API-ji ni bil zagnan. | Omejena kopija CLI-ja s predpomnjenim modelom je s SDK 2.5.0 dokončala raziskavo, iskanje izdelkov, pisanje in urejanje. Privzete nastavitve in popravki niso bili preizkušeni. | Omejena kopija konzole s predpomnjenim modelom je dokončala cevovod. Članek je bil odrezan in je vseboval netočnosti; privzete nastavitve in popravki ostajajo nepreverjeni. |
| 8: Vrednotenje | Privzeti model je dokončal obe ocenjevalni tabeli s petimi primeri. Prejšnji zagon z majhnim modelom se je po sedmih rezultatih ustavil zaradi neveljavnega izhoda ocenjevalca. | Privzeti model je dokončal obe ocenjevalni tabeli s petimi primeri. Prejšnji omejeni zagon z majhnim modelom se je po enem rezultatu ustavil zaradi neveljavnega izhoda ocenjevalca. | Po uspešni nastavitvi ponudnika je privzeti model dokončal obe ocenjevalni tabeli s petimi primeri. Prejšnji zagon s predpomnjenim modelom se je po šestih rezultatih ustavil zaradi neveljavnega izhoda ocenjevalca. |
| 9: Whisper | Privzeti `whisper-medium` vzorec je vrnil besedilo za vseh šest datotek WAV z razdeljevanjem na dele, vendar je dolg prepis vseboval izpuste. Natančnost celotnega prepisa ni bila ocenjena. | Privzeti `whisper-medium` vzorec je vrnil besedilo za vseh šest datotek WAV z razdeljevanjem na dele, vendar je dolg prepis vseboval izpuste. Natančnost celotnega prepisa ni bila ocenjena. | Različica za preverjanje, izbrana za CPU, `whisper-medium` je prepisala vseh šest datotek v spodnji primerjavi. Privzeta različica CUDA se je naložila, vendar prepis prve datoteke ni uspel, ker izvajalne odvisnosti niso bile na voljo. |
| 10: Modeli po meri | Pretvorba, registracija in sklepanje z Qwen3 niso bili izvedeni. | Sklepanje z modelom po meri ni bilo izvedeno. | Sklepanje z modelom po meri ni bilo izvedeno. |
| 11: Klicanje orodij | Predpomnjeni model je zahteval `get_weather`; v končnem odgovoru je napačno trdil, da je prišlo do napake. | Preizkusi na podlagi navideznih objektov pokrivajo pogovor z rezultatom orodja in neposredni odgovor. Zagon SDK 2.5.0 s predpomnjenim modelom je zahteval `get_weather`, vendar je v končnem odgovoru napačno trdil, da je prišlo do napake. | Različica za preverjanje je zahtevala `get_weather`, vendar je v končnem odgovoru napačno trdila, da je prišlo do napake. |
| 12: Spletni uporabniški vmesnik | Privzeti zagon FastAPI je v brskalniku Edge pretočno pošiljal veljaven NDJSON in besedilo pisca, vendar v desetih minutah ni dosegel urejevalnika. | Privzeti spletni zagon je v brskalniku Edge pretočno pošiljal veljaven NDJSON in besedilo pisca, vendar v desetih minutah ni dosegel urejevalnika. | Privzeti spletni zagon je v brskalniku Edge pretočno pošiljal veljaven NDJSON in dosegel popravek, ki ga je zahteval urejevalnik. Naslednji odgovor urejevalnika ni bil veljaven in uporabniški vmesnik je prikazal napako; vse značke so kljub temu ostale `done`. Uspešen zaključek ni preverjen. |

Del 13 in preostala nespremenjena vsebina delavnice nista bila vključena v ta ciljno usmerjeni pregled osvežitve. Stanje »ni zagnano« ne pomeni uspešnega rezultata.

### Dodatna preverjanja s privzetim modelom

Ta preverjanja so bila izvedena v sistemu Windows x64 z omogočenimi prenosi modelov in izvajalnih ponudnikov. Rezultati ne veljajo nujno za druge platforme ali strojno opremo.

| Področje | Opaženi rezultat |
|---|---|
| Klepet in RAG v Pythonu | Dokumentirana `phi-3.5-mini` vzorca za klepet in RAG sta vrnila odgovore. Preusmerjeni izhod klepeta sprva ni deloval zaradi kodiranja konzole Windows; nastavitev `PYTHONUTF8=1` je omogočila dokončanje klepeta. Kakovost odgovora RAG ni bila sistematično ocenjena. |
| Klicanje orodij v Pythonu | Privzeti `qwen2.5-0.5b` vzorec je zahteval vremensko orodje, vendar podal napačen končni odgovor. Kopija, omejena na posamezno sejo in spremenjena samo glede poziva, je zahtevala orodje za prebivalstvo ter vrnila 8,8 milijona. Za preusmerjeni izhod je bil potreben UTF-8. |
| Klicanje orodij v Pythonu / Qwen3 | Kopije v pomnilniku z uporabo `qwen3-0.6b` so za ustrezna poziva zahtevale vremensko orodje in orodje za prebivalstvo. Obe sta sprva vrnili prazen končni odgovor. Kasnejši zagon za vreme s posodobljenim vzorcem je prikazal rezultat orodja in se končal z izrecno napako zaradi praznega odgovora. |
| Klicanje orodij v Pythonu / Phi-4-mini | Kopija v pomnilniku z `phi-4-mini` model je prenesel in naložil, vendar je kot neposreden odgovor vrnil besedilno zahtevo za funkcijo v JSON-u namesto strukturiranega klica orodja. Orodje se ni izvedlo. |
| Python agent in FastAPI | Začetni poskusi zagona s privzetimi nastavitvami so po napakah pri prenosu kataloga spodleteli in sporočili, da izbrani model ni bil najden. To ni dokaz, da vzdevki ne obstajajo. Poznejši ponovni poskus FastAPI je naložil privzeti model in v brezglavem brskalniku Edge prikazal skupni uporabniški vmesnik. Zahteva za članek je vrnila HTTP 200 in 789 veljavnih zapisov NDJSON, vključno s pretočnim besedilom pisca; znački raziskovalca in trženja sta dosegli `done`, pisec pa je ostal pri `running` in urednik pri `waiting`. Zahteva se ni zaključila v desetih minutah, zato povratna zanka vrednotenja ni bila preverjena. |
| Whisper za Python | Prvi privzeti `whisper-medium` zagon je po napakah pri prenosu kataloga spodletel. Poznejši ponovni poskus z varovalko je prenesel model, vrnil besedilo za vseh šest datotek WAV in se uspešno zaključil; najdaljša datoteka je bila razdeljena na devet kosov, vendar je njen izhod izpustil precej odlomkov. Natančnost celotnega prepisa ni bila ocenjena. |
| Vrednotenje v Pythonu | Potem ko je bil začetni zagon ustavljen zaradi pomanjkanja pomnilnika, je zagon privzetega `phi-3.5-mini` modela CPU z varovalko uspešno izvedel obe petprimerčni točkovalni tabeli. Skupna osnovna ocena je bila 0,95, specializirana pa 0,97; ocenjevalni model je vsem desetim odgovorom dodelil oceno 5/od 5. Te samodejne ocene ne potrjujejo kakovosti odgovorov. |
| Klepet v JavaScriptu | Privzeti `phi-3.5-mini` model je bil prenesen in naložen, vendar ustvarjanje z izvornim izvajalnikom ni uspelo pri dodeljevanju predpomnilnika ključ-vrednost za kontekst modela z 131.072 žetoni. Ponovni poskus z manjšo omejitvijo izhoda je ustvaril odgovor, vendar je bil ustavljen, preden je bilo potrjeno njegovo dokončanje, saj so vzporedna preverjanja skoraj izčrpala razpoložljivi pomnilnik. Nadaljnji ponovni poskus z varovalko je bil ustavljen, ko je prosti pomnilnik padel pod varnostni prag. Ni preverjeno, ali je omejitev odpravila težavo. |
| Vrednotenje v JavaScriptu | Privzeti `phi-3.5-mini` model je izvedel obe petprimerčni točkovalni tabeli. Skupna osnovna ocena je bila 0,95, specializirana pa 0,97; ocenjevalni model je vsem desetim odgovorom dodelil oceno 5/od 5. Te samodejne ocene ne potrjujejo kakovosti odgovorov. |
| Klicanje orodij v JavaScriptu | Privzeti `qwen2.5-0.5b` vzorec je zahteval vremensko orodje in prikazal njegov simulirani rezultat, vendar je končni odgovor napačno trdil, da je prišlo do napake. |
| Klicanje orodij v JavaScriptu / Qwen3 | Izolirana kopija, ki je spremenila samo vzdevek v `qwen3-0.6b` je zahtevala vremensko orodje in prikazala rezultat, nato pa se zaključila z novo izrecno napako za prazen odgovor. |
| Klicanje orodij v JavaScriptu / Phi-4-mini | Izolirana kopija, ki je spremenila samo vzdevek v `phi-4-mini` je bila ustavljena, ker prenos modela ni bil dokončan v osmih minutah. Klicanje orodij ni bilo preizkušeno. |
| Whisper za JavaScript | Privzeti vzorec je uporabljal `openai-whisper-medium-generic-cpu:4`, vrnil besedilo za vseh šest datotek WAV in se uspešno zaključil. Najdaljši posnetek je bil razdeljen na devet kosov; njegov izhod je vseboval izpuščene odlomke, natančnost celotnega prepisa pa ni bila ocenjena. |
| Spletna aplikacija v JavaScriptu | Privzeti zaledni sistem je sprva odpovedal po napakah pri prenosu kataloga; ponovni poskus je naložil privzeti model CPU in v brezglavem brskalniku Edge prikazal skupni uporabniški vmesnik. Zahteva za članek je vrnila HTTP 200 in 724 veljavnih zapisov NDJSON, vključno s pretočnim besedilom pisca; znački raziskovalca in trženja sta dosegli `done`, pisec pa je ostal pri `running` in urednik pri `waiting`. Zahteva se ni zaključila v desetih minutah, zato povratna zanka vrednotenja ni bila preverjena. |
| C# klepet, RAG in agenti | Začetna nastavitev klepeta je spodletela, ko je SDK po napaki pri prenosu ponudnika CUDA izbral model TensorRT RTX. Po uspešni nastavitvi ponudnika sta nespremenjena ukaza `chat`, `rag`, `agent` in `multi` se zaključila z `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kakovost izhoda ni bila sistematično ocenjena. |
| C# spletna aplikacija | Začetni zagon je po neuspelem prenosu ponudnika CUDA izbral različico TensorRT RTX; nalaganje modela je spodletelo, ker knjižnica CUDA ni bila na voljo. Poznejši ponovni poskus je uspešno nastavil ponudnika in v brezglavem brskalniku Edge prikazal uporabniški vmesnik. Zahteva za članek je vrnila HTTP 200 in 3.016 veljavnih zapisov NDJSON. Urednik je zahteval predelavo, zaradi česar sta se raziskava in pisanje ponovila, vendar je bil naslednji odgovor urednika neveljaven in uporabniški vmesnik je prikazal napako, medtem ko so vse štiri značke ostale `done`. |
| C# klicanje orodij | V poznejšem zagonu je bila nastavitev izvajalnega ponudnika označena kot uspešna in privzeti `qwen2.5-0.5b` model je bil prenesen, vendar se izbrana različica OpenVINO NPU ni naložila, ker poskusna funkcija ONNX Runtime ni bila na voljo. Do klica orodja in njegovega končnega odgovora ni prišlo. |
| C# vrednotenje | Po uspešnem zaključku nastavitve izvajalnega ponudnika je privzeti `phi-3.5-mini-instruct-trtrtx-gpu:2` model izvedel obe petprimerčni točkovalni tabeli. Skupna osnovna ocena je bila 0,93, specializirana pa 0,94; ocenjevalni model je vsem desetim odgovorom dodelil oceno 5/od 5. Te samodejne ocene ne potrjujejo kakovosti odgovorov. |
| C# Whisper | Privzeti `whisper-medium` prenos in `openai-whisper-medium-cuda-gpu:3` nalaganje sta po nastavitvi ponudnika uspela. Prepisovanje je spodletelo pri prvi datoteki WAV: izvajalno okolje je sporočilo, da manjka `nvrtc64_120_0.dll` in da je prišlo do napake grafa Flash Attention v cuDNN. |
| Graditelj iz dela 10 | `onnxruntime-genai` različica 0.20.0 je bila nameščena, vendar pomoč graditelja ni delovala, ker ni bilo na voljo `onnx_ir` . Namestitev predpogojev graditelja iz konfiguriranega vira paketov je naletela na časovne omejitve TLS in neskladje integritete paketa. En poznejši ponovni poskus je ponovno spodletel pri preverjanju integritete; preverjanje ni bilo obideno. Konfiguracija modela Hugging Face je bila dosegljiva, vendar pretvorba, registracija predpomnilnika in sklepanje niso bili izvedeni. |

### Nadaljnje preverjanje dolgega zvoka iz dela 9

Prvotna privzeta zagona v Pythonu in JavaScriptu sta oba izpustila precej odlomkov iz `zava-full-project-walkthrough.wav` kljub temu, da sta izpisala zadnji stavek. Ločeno omejeno preverjanje s SDK-jem Python 2.5.0 je uporabilo isto različico modela `openai-whisper-medium-generic-cpu:4` in angleško nastavitev za odsek posnetka od 30. do 60. sekunde. Vrnilo je samo `the`. Razdelitev istega intervala na dve 15-sekundni zahtevi je vrnila precej več besedila, ki se je ujemalo z referenčnim besedilom generatorja. Ta en sam odsek ni določil zanesljive dolžine kosov.

Pred naslednjim zagonom A/B je primerjava opredelila **priklic besed po vrstnem redu** kot dolžino najdaljšega skupnega podzaporedja žetonov besed, sestavljenih iz malih črk ASCII in alfanumeričnih znakov, deljeno s številom referenčnih žetonov v `samples/audio/generate_samples.py`. Pri tem se prezreta velike in male črke ter ločila, ne normalizirajo pa se izgovorjena števila ali imena izdelkov; meri se prekrivanje besed, ne pomen ali dejanska točnost. Sprememba na 15 sekund je morala v vsaki zaključeni različici izboljšati neuteženo povprečje šestih datotek za najmanj 0,05, pri čemer se nobena datoteka ni smela poslabšati za več kot 0,02. To so praktična preverjanja, ne statistična jamstva.

Lokalne kopije sej vzorcev za Python, JavaScript in C# so obdelale šest priloženih datotek WAV v sistemu Windows x64 s SDK 2.5.0, angleščino in `openai-whisper-medium-generic-cpu:4`, enkrat s 30-sekundnimi kosi in enkrat s 15-sekundnimi kosi. Kopije so uporabljale lokalni predpomnilnik modela za sejo; C# je izrecno izbral različico CPU in preskočil prenose ponudnikov. Paketna obdelava s 15-sekundnimi kosi je v različici C dosegla zadnjo datoteko, preden jo je ustavila petminutna varovalka; datoteka je bila nato ločeno obdelana v novi seji z istim modelom in velikostjo kosov. Zaokrožene ocene priklica so bile v vseh treh različicah enake:

| Posnetek | 30 sekund | 15 sekund |
|---|---:|---:|
| Povpraševanje stranke | 1.000 | 1.000 |
| Celoten sprehod skozi projekt | 0.717 | 0.752 |
| Ocena izdelka | 0.926 | 0.543 |
| Načrtovanje projekta | 0.876 | 0.570 |
| Klic podpore | 0.988 | 0.988 |
| Priprava delavnice | 0.940 | 0.933 |
| **Neuteženo povprečje** | **0.908** | **0.798** |

Krajši kosi so izboljšali oceno dolge datoteke, vendar jo za dve drugi znatno znižali, zato vnaprej določeno preverjanje ni bilo uspešno in vzorci ohranjajo 30-sekundne kose. To so posamezni zagoni za vsako nastavitev na eni različici CPU, pri čemer je bila zadnja datoteka za C# obdelana ločeno; ne dokazujejo splošne enakovrednosti, natančnosti ali vzroka izpuščenih odlomkov. Celotne prepise preverite glede na posnetke.

### Ponovljena primerjava iz dela 8

V vsaki različici je bilo zaporedno izvedeno še eno vrednotenje nespremenjenega privzetega modela na istem računalniku z Windows x64, z enakim naborom podatkov, različicami pozivov, različicami SDK-ja in različicami modela kot pri zgoraj navedenih zaključenih zagonih. Python in JavaScript sta uporabljala `Phi-3.5-mini-instruct-generic-cpu:2`; C# pa je uporabljal `phi-3.5-mini-instruct-trtrtx-gpu:2`. Vsi trije ponovljeni zagoni so se zaključili.

Pred ponovitvami je to preverjanje določilo praktične mejne vrednosti za prikazane zaokrožene ocene: absolutna razlika največ 0,05 za skupne ocene, 0,10 za vsako oceno pravila in ena točka za vsako oceno razsodnika od 1 do 5. Prag za skupno oceno je preverjanje razlike petih odstotnih točk; prag za pravila dopušča majhno spremembo diskretnega pokritja ključnih besed, prag za razsodnika pa eno ordinalno stopnjo. To so izbrane primerjalne meje, ne statistično utemeljene omejitve ali jamstva kakovosti.

| Različica | Skupna osnovna ocena: prvi zagon → ponovitev | Skupna specializirana ocena: prvi zagon → ponovitev | Primerjava posameznih primerov |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Vseh deset ocen pravil, ocen razsodnika, deležev ključnih besed in preverjanj dolžine/ter preverjanj prepovedanih izrazov je ostalo nespremenjenih. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Vseh deset ocen pravil, ocen razsodnika, deležev ključnih besed in preverjanj dolžine/ter preverjanj prepovedanih izrazov je ostalo nespremenjenih. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sedem od desetih ocen pravil se je spremenilo; tri so presegle toleranco 0,10 za posamezen primer. Vseh deset ocen razsodnika je ostalo 5/od 5, preverjanja dolžine pa so ostala nespremenjena. Eno preverjanje prepovedanega izraza se je spremenilo iz neuspešnega v uspešno. |

Za C#, so se spremenile naslednje ocene pravil: osnovni primeri 2: 0,87 → 1,00, 3: 0,93 → 0,87 in 4: 0,87 → 1,00; specializirani primeri 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 in 4: 0,67 → 0,93. Sprememba preverjanja prepovedanega izraza se je pojavila pri specializiranem primeru 4. Vse spremembe skupnih ocen so bile znotraj meje 0,05; pri C# je bila razlika med posameznimi primeri večja od praga za ocene pravil, čeprav je bila skupna ocena znotraj meje. Vzorci ne določajo splošnega praga za uspeh posameznega primera.

Gre za opažanja iz dveh zagonov v vsaki različici, ne za dokaz splošne ponovljivosti ali dejanske točnosti. Enake prikazane ocene ne dokazujejo, da so bili odzivi modela enaki.

## Preverjanja in omejitve

| Preverjanje | Rezultat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Uspešno je bilo opravljenih petnajst usmerjenih testov za Python, vključno z izpisom rezultata orodja in obravnavo praznega odgovora, obravnavo napak generatorja zvoka, razčlenjevanjem ocen razsodnika, razdeljevanjem dolgih datotek WAV na kose, čiščenjem pisčevega toka in oblikovanjem pozivov za revizijo v orkestratorju. |
| Regresijski testi urejevalnika zaključnega projekta | Dva testa za Python, dva testa za JavaScript in ogrodje za C# preverjajo sprejete, popravljene in nepravilno oblikovane odločitve urejevalnika. Testi za Python in JavaScript preverjajo tudi dogodke napak na začetni poti in poti po reviziji. Oba projekta zaključnega# dela za C sta bila zgrajena brez opozoril. |
| Regresijski testi razdeljevanja WAV na kose | Uspešno je bilo opravljenih devet konfiguriranih medjezikovnih testov, vključno s preverjanjem glav šestih priloženih datotek WAV, kanoničnih in dopolnjenih kosov, ohranitve zvoka PCM bajt za bajtom ter zavrnitve nepravilnih vhodov v JavaScriptu in C#. Samostojni zagon JavaScripta je opravil štiri teste, pet medjezikovnih primerov pa je preskočil, ker ogrodja niso bila konfigurirana. |
| Prevajanje Pythona | Vseh 20 spremljanih izvornih datotek Python v angleščini se je uspešno prevedlo z uporabo izoliranih, kratkih izhodnih poti. |
| Preizkus delovanja spletne aplikacije v Pythonu | Testni odjemalec FastAPI je z lažnimi agenti vrnil ustrezne datoteke skupnega uporabniškega vmesnika in 30 veljavnih zapisov NDJSON za zahtevo za članek z dvema revizijama. Pri tem nista bila uporabljena model v živo ali brskalnik. |
| `node --test` pri testih klicanja orodij in vrednotenja | Pet testov je bilo uspešnih v izolirani namestitvi SDK 2.5.0, vključno z dodanim regresijskim testom za prazen odgovor; odzivi API-ja so bili ponarejeni. |
| Preverjanja odvisnosti JavaScripta | Poskusne namestitve obeh manifestov JavaScript sta razrešile SDK 2.5.0 in omejitve navedenih odvisnosti. Poizvedbe o varnostnih priporočilih za oba razrešena grafa niso pokazale nobenih ugotovitev; ni znano, ali je vir priporočil popoln. Datoteke zaklepa v repozitoriju niso bile ustvarjene. |
| `node --check` | Vseh 18 datotek JavaScript je uspešno prestalo preverjanja sintakse. Po obnovitvi ustreznega izvornega paketa v začasno okolje sta se izolirana preizkusna različica SDK-ja in izbrani zagoni s predpomnjenimi modeli uspešno začeli. |
| Preizkus delovanja spletne aplikacije v JavaScriptu | Izolirana kopija se je zagnala z `node --no-warnings server.mjs` in predpomnjenim modelom. Omejena zahteva `POST /api/article` je vrnila 200 ter dogodke cevovoda in delnega pisanja. Po popravku poti sta `GET /` in `GET /app.js` vrnila 200 in se ujemala z datotekami skupnega uporabniškega vmesnika; zahteva POST ni bila ponovljena. |
| `dotnet build -warnaserror` | Oba projekta zaključnega dela sta bila po posodobitvi odvisnosti za gradnjo obnovljena in zgrajena. Glavni projekt je bil obnovljen in zgrajen z Agent Framework 1.28.0 in OpenAI 2.15.0. Izbrana je bila različica 1.29.0 kot najnovejša stabilna izdaja, vendar ni bila na voljo v konfiguriranem viru (`NU1102`); njeno delovanje med izvajanjem ni bilo preverjeno. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Ukaz glede na trenutne vire ni poročal o ranljivih paketih. To ne dokazuje, da viri vsebujejo popolno zbirko varnostnih obvestil. |
| Gradnja za združljivost z glavnim projektom | Lokalna kopija seje, zgrajena s katalogom iz 2. dela, pogovorom iz 5. dela in odlomki naslovov iz 6. dela z uporabo Agent Framework 1.28.0. Ločen preskusni program je na tej kopiji uspešno prestal 12 primerov razčlenjevalnika ocenjevalnika. |
| C# preverjanje brez RID | V sistemu Windows x64 je bila kopija projekta za trenutno sejo z odstranjeno lastnostjo `RuntimeIdentifier` zgrajena z opozorili kot napakami. Nato je izvedla klepet z modelom iz predpomnilnika in SDK 2.5.0; ARM64 in macOS ostajata nepreverjena. |
| Ruff | Vzorci za Python, testi, generator zvoka in zaključni projektni API so uspešno prestali `ruff check` po odpravi devetih ugotovitev. |
| Dokumentacija | Pri preverjanju lokalnih povezav v Markdownu in HTML-ju, sklicev na slike ter lokalnih sidrišč ni bilo napak med 136 sklici. Po popravku povezave do platforme se je uspešno odzvalo 58 javnih URL-jev in njihova navedena sidrišča. Iz preverjanja je bilo izključenih devet lokalnih primerov, trije identifikatorji imenskih prostorov XML in en URL storitve za pakete. Preverjanje ne zajema vseh oblik povezav Markdown ali izvajanja vseh odlomkov. |
| Slikovna in zvočna sredstva | Vseh 18 evidentiranih slik je bilo mogoče razčleniti kot SVG ali pa so uspešno prestale preverjanja CRC PNG in slikovnih tokov. Vseh šest evidentiranih datotek WAV je imelo berljive glave. Poskusni zagon v sistemu Windows je ustvaril šest datotek WAV s pyttsx3 2.99; posodobljeni skript je ločeno ustvaril in preveril eno kratko datoteko WAV ter jo pri drugem zagonu pravilno preskočil. |
| Mermaid CLI | Poskusna namestitev korenskega manifesta z onemogočenimi skripti je z obstoječim lokalnim brskalnikom Edge upodobila majhen preskusni diagram v SVG. V repozitoriju ni evidentiranih `.mmd` izvornih datotek. |
| Ustvarjena sredstva | V osvežitvene potrditve niso bile vključene prevedene datoteke, sredstva modelov ali ustvarjeni zvok. |
| Skript za preverjanje NPU | `tests/validate-npu-workaround.tests.ps1` je uspešno prestal simulirane primere uspeha in napake v Windows PowerShell in PowerShell 7. V sistemu Windows x64 se je dejansko preverjanje predpogojev ustavilo pri `NU1102` pred zagonom vzorcev; izvajanje na NPU ni bilo potrjeno. |

Prva neprekinjena zahteva Python Whisper je odrezala posnetek, dolg 34,9 sekunde. Z razdeljevanjem na dele je 251,8-sekundni posnetek dosegel zadnji stavek. Vse tri različice so vrnile besedilo za vseh šest priloženih posnetkov z uporabo kopij za preverjanje, ki so uporabljale samo predpomnilnik `whisper-tiny` To je dokaz izboljšane pokritosti, ne pa popoln preizkus kakovosti prepisa ali enakovrednosti med jeziki. JavaScript in C# zdaj poiščeta bloke RIFF format in data; Python uporablja standardni `wave` razčlenjevalnik.

Pri preverjanjih šestih datotek so bili uporabljeni ukazi `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` in `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopije so uporabljale priloženi imenik WAV in predpomnjeni model CPU ter so zavrnile prenose modelov; privzete `whisper-medium` konfiguracije niso preskusile. Celotno odkrivanje testov JavaScript je bilo onemogočeno zaradi manjkajočih odvisnosti v dveh drugih testih; ciljno usmerjena testa WAV in urejevalnika sta bila uspešna.

Vzorci za ocenjevanje zdaj sprejmejo golo oceno JSON ali jasno prepoznavno oceno v besedilu, ki ni JSON, ter poročajo, kadar manjka utemeljitev. Drugi neveljavni odgovori ocenjevalnika ustavijo izvajanje, namesto da bi ustvarili privzeto oceno. Pregledane laboratorijske vaje uporabljajo obstoječo strukturo delavnice ter dodajajo ciljno usmerjene razlage in opozorila, vendar kontrolni seznam za pisanje za začetnike kot celota — vključno s postopnimi primeri kode in uvodi v razdelke — ni dosledno izpolnjen. Preden je mogoče trditi, da je slog v celoti skladen, je potreben dodaten pedagoški pregled.

## Stanje prijav in zahtevkov za združitev

Poizvedba samo za branje z dne 2026-12-13 je vrnila tri odprte prijave, nobenega odprtega zahtevka za združitev in nobene prijave, zaprte v preteklih 90 dneh. Nobena od treh odprtih prijav ni imela oznak ali dodeljenih oseb; #pri prijavi 7 več kot 60 dni ni bilo dejavnosti. Spodnja priporočila ne predstavljajo dejanj v GitHubu.

| Prijava | Del / jezik | Kategorija | Resnost | Stanje | Podvojenost / v nadrejenem projektu | Priporočeni ukrep |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Sprememba API-ja | Visoka | Potrjeno glede na `origin/main`: prijavljena odvisnost 0.x in uvozi so še vedno prisotni. Veja osvežitve prenese vzorce. | — | Preden se odločite, ali jo zapreti, preglejte migracijo. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Namestitev / Windows ARM64 | Strojna oprema / namestitveni program | Visoka | Prvotne napake pri namestitvi na ARM64 ni bilo mogoče ponoviti. Prijavljeno sredstvo izdaje je na zahtevo HEAD vrnilo HTTP 200. | Povezano z #29; enakovrednost v ozadju ni potrjena. | Pred odločitvijo zahtevajte nov rezultat namestitve na ARM64. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Namestitev / Windows x64 | Namestitveni program | Visoka | Izvirni posnetek zaslona prikazuje napako 404. Prijavljeno sredstvo izdaje je na zahtevo HEAD vrnilo HTTP 200; nove namestitve niso poskusili. | Povezano z #29; arhitektura se razlikuje. | Pred odločitvijo zahtevajte nov rezultat namestitve na x64. |

| Zahtevek za združitev | Naslov | Vrsta | CI | Spori | Tveganje | Priporočeni ukrep |
|---|---|---|---|---|---|---|
| — | Ni vrnjen noben odprt zahtevek za združitev | — | — | — | — | Brez ukrepanja. |

Oznake, komentarji, zapiranja ali združitve niso bili izvedeni. Zgoraj prikazana stanja prijav so posnetek stanja, ne pa izčrpna ponovitev.

## Ugotovitve o vsebini in preverjanju

| ID | Področje | Ugotovitev | Kategorija | Resnost | Odločitev / dokazi | Povezana prijava |
|---|---|---|---|---|---|---|
| C1 | 8. del / vse različice | Izhod ocenjevalnika je lahko povzročil sesutje Pythona ali tiho ustvaril privzeto oceno. | Nedelujoč vzorec | Srednja | Razčlenjevanje je bilo popravljeno in dodani so bili ciljno usmerjeni testi za Python in JavaScript. Izvajanja s privzetim modelom in eno ponovitev sta v vseh treh različicah uspešno zaključila obe ocenjevalni tabeli; prejšnja izvajanja z manjšim modelom so se ustavila zaradi neveljavnega izhoda ocenjevalnika. C# je pri ponovitvi pokazal odstopanja med posameznimi primeri; širša ponovljivost ostaja nepreverjena. | — |
| C2 | 10. del | Povezani repozitorij receptov Olive je vrnil HTTP 404. | Nedelujoča povezava | Nizka | Povezava je bila zamenjana z dostopno dokumentacijo Olive; trenutni vodnik Microsoft Learn še vedno vodi do nedostopnega repozitorija. Prijava v nadrejenem projektu je možen predlog, vendar ni bila vložena. | — |
| C3 | Skript za preverjanje NPU | Skript je uporabljal trdo kodirano lokalno pot do delovnega imenika ter uveljavljal zgodovinske rezultate naprave, različice in izvajanja. | Skript | Srednja | Poti in poročanje so bili popravljeni, dodano je bilo predhodno preverjanje gradnje, kazalniki v dnevniku pa so bili označeni kot nedokončni. Dejansko izvajanje na NPU je še vedno onemogočeno. | — |
| C4 | C# / glavni projekt | Agent Framework 1.29.0 ni bil na voljo v konfiguriranem viru paketov. | Razpoložljivost odvisnosti | Visoka | Izbrana je bila stabilna različica 1.28.0; dejanski projekt je uspešno obnovil odvisnosti in se zgradil, kopija z modelom iz predpomnilnika pa je preizkusila klice Agent Framework za dokončanje in pretakanje. Poznejše izdaje in izvajanja s privzetim modelom ostajajo nepreverjena. | — |
| C5 | JavaScript / vsi vzorci in zaključni projekt | Namestitve SDK z onemogočenimi skripti niso vsebovale vseh potrebnih izvornih komponent izvajalnega okolja. | Okolje / Namestitev SDK | Visoka | Ustrezne izvorne komponente so bile ločeno obnovljene v poskusnem okolju; zagon SDK 2.5.0 in izbrana izvajanja z modelom iz predpomnilnika so bila uspešna. Privzeta namestitev in preostali vzorci ostajajo nepreverjeni. | — |
| C6 | Namestitev / Windows | Za namestitvena programa ARM64 in x64 so bile prijavljene napake 404. | Model / namestitev izvajalnega okolja | Visoka | Oba zgodovinska URL-ja sredstev sta na zahtevo HEAD vrnila HTTP 200; namestitev paketa in izvajanje na ARM64 nista bila ponovno preverjena. | #29, #30 |
| C7 | 12. del / JavaScript | Spletni strežnik je skupni uporabniški vmesnik razrešil pod `src` namesto pod korensko mapo zaključnega projekta, zato so statične zahteve vrnile 404. | Nedelujoča aplikacija | Srednja | Relativna pot do uporabniškega vmesnika je bila popravljena; ločen strežnik je vrnil ustrezni datoteki HTML in JavaScript. | — |
| C8 | 9. del / generator zvoka | Skript je poročal o uspešnem zaključku, tudi ko je datoteka WAV manjkala ali je bila prazna. | Nedelujoči skript | Srednja | Ob manjkajočem ali praznem izhodu zdaj sproži napako, ob napaki ustavi pogon in vključuje ciljno usmerjene teste. | — |
| C9 | 9. del / JavaScript | Kratek prepis je vrnil berljivo besedilo, vendar ni poročal o trajanju zvoka pri SDK 1.2.4 in 2.5.0. | SDK / Delovanje API-ja | Nizka | Pred morebitno prijavo v nadrejenem projektu primerjajte metapodatke o trajanju s trenutno pogodbo SDK. | — |
| C10 | 7. in 12. del / Python | Obvestila o popravkih so bila terke, končna polja za vrednotenje pa niso imela zaključnih znakov vrstic, kar je kršilo okvirjanje NDJSON; izpuščeni so bili tudi dogodki dokončanja zadnjega popravka. | Nedelujoča aplikacija | Srednja | Okvirjanje in končni dogodki stanja so bili popravljeni; ciljno usmerjeni testi pokrivajo sprejem, dva popravka in ponarejeni odgovor HTTP. Izvajanje v živo je oddajalo veljaven NDJSON, vendar v desetih minutah ni doseglo urejevalnika. | — |
| C11 | 7. in 12. del / vse različice | Neveljaven izhod urejevalnika je bil obravnavan kot sprejetje, zato je bil nepregledan članek lahko prikazan kot odobren. | Nedelujoča aplikacija | Visoka | V Pythonu, JavaScriptu in obeh aplikacijah C zavrni# neveljavne ali neprepoznane odločitve; zaledni sistemi spleta naj oddajo napako. Ciljno usmerjeni preskusi brez povezave pokrivajo vsako različico. | — |
| C12 | 9. del / JavaScript in C# | Delilnika na dele sta predpostavljala 44-bajtno glavo WAV, vendar se pri vseh šestih priloženih posnetkih zvočni podatki začnejo pri bajtu 46. | Nedelujoč vzorec | Srednja | Razčlenijo se bloki RIFF in ohranijo sličice PCM; medpanožni testi primerjajo podatke delov bajt za bajtom, kopije za preverjanje z modelom iz predpomnilnika pa so prepisale vseh šest datotek. | — |
| C13 | Izvorni klepet JavaScript | Privzeta `phi-3.5-mini` generacija ni mogla dodeliti predpomnilnika konteksta v sistemu Windows x64. | SDK / delovanje modela | Visoka | Dodana so bila navodila za odpravljanje težav; z manjšo omejitvijo izhoda ni bilo dokazano varno in uspešno privzeto izvajanje. Pred vložitvijo prijave v nadrejenem projektu ponovite in raziščite dodeljevanje konteksta. | — |
| C14 | C# / ponudniki izvajanja | Izbira ponudnika in modela je povzročila napake pri sklepanju. | SDK / izbira ponudnika | Visoka | Klepet s privzetimi nastavitvami in zagon spletne aplikacije sta sprva spodletela, ker ni bilo mogoče nastaviti ponudnika CUDA, izbran pa je bil model TensorRT RTX; poznejše vrednotenje je uspelo po nastavitvi ponudnika. Različica OpenVINO NPU za klice orodij je odpovedala zaradi nedostopne funkcije eksperimentalnega izvajalnega okolja. Privzeti CUDA Whisper je med sklepanjem odpovedal zaradi manjkajočega NVRTC in napake cuDNN. Ločen prenos različice CPU je spodletel v vseh osmih regijah kandidatkah, zato nadomestna možnost ni bila dodana. | — |
| C15 | 11. del / vse različice | Laboratorijska vaja je učencem naročila, naj odgovor primerjajo z rezultati orodij, vendar vzorci vrnjenih rezultatov niso prikazali. | Izhod vzorca | Srednja | Pred končnim odgovorom izpiši vsak simulirani rezultat orodja v vseh treh različicah. Preverjanja izhodov regresij Python in JavaScript so bila uspešna, privzeto izvajanje Python je prikazalo rezultat, C# je prestal strogo gradnjo; izhod C# v živo ostaja nepreverjen. | — |
| C16 | 11. del / vse različice | Model lahko po klicu orodja vrne prazno besedilo odgovora, medtem ko vzorci sporočijo uspešno izvajanje ali ne prikažejo uporabnega odgovora. | Obravnava napak v vzorcu | Srednja | Prazne neposredne odgovore ali prazne odgovore po klicu orodja obravnavaj kot napake. Ciljno usmerjeni testi Python in JavaScript pokrivajo obe poti, preverjanja Qwen3 v živo pa so v obeh različicah preizkusila napako po klicu orodja. C# je prestal strogo gradnjo, vendar njegova pot odgovora v živo ostaja nepreverjena. | — |
| C17 | 12. del / skupni uporabniški vmesnik | Po napaki urejevalnika med popravkom C# je uporabniški vmesnik prikazal napako, vendar so vse štiri značke agentov še vedno kazale `done`. | Poročanje o stanju | Srednja | V vseh različicah so bili ob popravku dodani dogodki začetka dela raziskovalca, v potekih popravkov C# in JavaScript pa dogodki začetka dela urejevalnika. Določen tok JavaScript »popravek in nato napaka« je v Edge prikazal napako, značka urejevalnika pa je ostala `running`in ne `error`. Obravnava stanja napake v skupnem uporabniškem vmesniku in uspešen regresijski preizkus v brskalniku še nista izvedena. | — |
| C18 | 9. del / dolg zvok | Privzeta prepisa Python in JavaScript sta izpustila znatne odlomke, čeprav sta dosegla zadnji stavek. | Model / delovanje SDK | Visoka | Primerjava šestih datotek, treh različic in procesorja CPU je pokazala, da so 15-sekundni deli izboljšali oceno ene dolge datoteke, pri dveh drugih pa so jo znatno poslabšali. Ohranili so 30-sekundne dele in dodali navodila za učence; vzrok, zanesljiva strategija deljenja na dele in širša enakovrednost ostajajo nepreverjeni. | — |

Zgodovinske znane težave 1–3 in 5 vsebujejo povezave do poročil v nadrejenem projektu, ki so bila zaprta kot dokončana; ta zaprtja ne dokazujejo, da je bil trenutni SDK preverjen na strojni opremi Snapdragon. Trenutni paket SDK 2.5.0 vključuje `net8.0`, `net9.0` in `netstandard2.0` sklope. Težava Whisper v JavaScriptu ostaja nepreverjena in nima potrjene povezave do ustrezne prijave.

## Varnostni pregled

Zaupni, ciljno usmerjeni pregled je zajel osvežitev in ustrezne meje repozitorija. Pri njem ni bila ugotovljena izkoristljiva težava, značilna za osvežitev. Pregled regularnih izrazov nad popravki vejinih potrditev ni našel ujemanj za preverjene vzorce zasebnih ključev, žetonov in povezovalnih nizov; binarna vsebina in neprepoznane oblike skrivnosti niso bile zajete. Predhodno preverjanje zgodovine je zajelo 1.654 besedilnih objektov, preskočilo pa 611 binarnih objektov in dva objekta, večja od 2 MiB. Nobeno preverjanje ne nadomesti namenskega pregledovanja skrivnosti v celotni zgodovini.

Poizvedbe v zbirki varnostnih obvestil GitHub Advisory Database so zajele 359 različnih različic iz lokalnega okolja za preverjanje Python ter predpomnjenih grafov odvisnosti npm in NuGet. Rezultati so shranjeni zaupno za pregled vzdrževalcev. Gre za posnetke razrešenih različic, ne za pregled vseh različic, dovoljenih z manifesti, ali vseh odvisnosti, značilnih za posamezne platforme. Nastavitev varnosti repozitorija ni bilo mogoče ugotoviti.

## Viri

- [Referenca za Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Vodnik za migracijo Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Navodila za izvorni zvok Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Vodnik za prevajanje modelov po meri v Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Graditelj modelov ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Priporočeni naslednji koraki

1. Preverite privzete modele glavnega projekta C# # in po pregledu opomb ob izdaji razmislite o novejših izdajah Agent Frameworka.
2. Zaženite vse vzorce s privzetimi modeli in vsa zaledja Zava v sistemih Windows in macOS, vključno s pretakanjem, popravki, vrednotenjem, prepisovanjem in kakovostjo rezultatov klicev orodij. Zabeležite različico modela in strojno opremo.
3. Od začetka do konca preverite pot pretvorbe in registracije Qwen3 ali jo zamenjajte s preverjenim aktualnim postopkom.
4. Znova preverite zgodovinsko znane težave na ustrezni strojni opremi. Preden trdite, da je preverjen celoten repozitorij, dokončajte ločene tokove dela za težave, zahtevke za združitev in zasebnost.
5. Dodajte potek dela za zahtevke za združitev, neodvisen od modelov, za sistema Windows in macOS, ki obnovi odvisnosti, prevede in preveri sintakso Pythona, zažene izbrane teste Pythona in JavaScripta, preveri sintakso JavaScripta ter zgradi vse tri projekte C# projekti. Dodajte preizkus delovanja C# projekta.

## Seznam opravil vzdrževalca

- **Zahtevki za združitev:** Prejšnji pregled ni našel odprtih zahtevkov za združitev. Osvežitev je zdaj odprta kot #31; pred združitvijo preglejte navedene vrzeli pri preverjanju.
- **Težave:** Avtorje težav #29 in #30 prosite, naj znova poskusijo z ustreznima namestitvama. Pred odločitvijo o zaprtju preglejte selitev #7. Brez potrditve vzdrževalca ne predlagamo zaprtja ali združitve.
- **Nadrejeni projekt:** Vodnik za modele po meri na Microsoft Learn vsebuje povezavo do nedostopnega repozitorija receptov Olive. Ko potrdite ustrezen kanal, o tej povezavi v dokumentaciji obvestite nadrejeni projekt; težava v nadrejenem projektu ni bila prijavljena.
- **Stanje skupnosti in varnost:** Razmislite o standardnih Microsoftovih `SECURITY.md` in navodilih za prispevanje/ter podporo. Varnostne nastavitve repozitorija niso bile preverjene. Vzdrževalec naj preveri in po potrebi omogoči opozorila in varnostne posodobitve Dependabota, pregledovanje skrivnosti z zaščito pri potisku ter CodeQL.
- **Skrivnosti:** Na voljo ni bilo namenskega pregledovanja celotne zgodovine za skrivnosti, zato ni mogoče sklepati, ali jih je treba zamenjati.
- **Izvajalna okolja in modeli:** Dokončajte izvajanja s privzetimi modeli, zlasti primere dodeljevanja v izvornem JavaScriptu in izbire ponudnika za C# #; izvajanja v sistemu macOS in na NPU še niso preverjena. Novejše različice Agent Frameworka ocenite ločeno.

### Osnutki prijav nadrejenim projektom

Ti predlogi za nadrejene projekte so samo osnutki. Pred prijavo potrdite pravi repozitorij in ponovite postopek, da reproducirate vedenje.

**Dodeljevanje konteksta v izvornem JavaScriptu**

> **Naslov:** Izvorni klepet Phi-3.5 privzeto poskuša dodeliti velik predpomnilnik konteksta
>
> V sistemu Windows x64 je SDK Foundry Local JavaScript 2.5.0 naložil `Phi-3.5-mini-instruct-generic-cpu:2`, vendar `ChatSession.processStreamingRequest()` ni uspel dodeliti predpomnilnika ključ-vrednost za kontekst z 131.072 žetoni. Omejitev izhoda ni omogočila preverjenega dokončanega izvajanja. Prosimo, pojasnite, kako omejiti dodeljevanje izvornega konteksta in ali je pričakovano, da model poroča o takšni dolžini konteksta.

**Izbira modela za C# # glede na ponudnika**

> **Naslov:** Po neuspešni nastavitvi ponudnika CUDA je bila izbrana različica TensorRT RTX
>
> V sistemu Windows x64 s SDK-jem Foundry Local C# 2.5.0 je prenos ponudnika CUDA spodletel, medtem ko so se drugi ponudniki registrirali. Privzeto `phi-3.5-mini` iskanje je izbralo različico TensorRT RTX, ki se nato ni naložila, ker je manjkal `onnxruntime-genai-cuda.dll` . Prosimo, pojasnite, kako naj aplikacije po delni nastavitvi ponudnikov izberejo uporabno različico.

**Povezava do dokumentacije za modele po meri**

> **Naslov:** Vodnik za prevajanje modelov po meri vodi do nedostopnih receptov Olive
>
> Vodnik za prevajanje modelov po meri v Foundry Local vsebuje povezavo do repozitorija receptov Olive, ki je ob preverjanju vrnil HTTP 404. Prosimo, potrdite trenutno lokacijo receptov in posodobite povezavo. Delavnica kot začasno alternativo navaja dokumentacijo Olive.

**Metapodatki o trajanju zvoka v JavaScriptu**

> **Naslov:** Pojasnite metapodatke o trajanju, ki jih vrne izvorno prepisovanje zvoka
>
> Pri preverjanju samo iz predpomnilnika v sistemu Windows x64 s SDK-jem Foundry Local JavaScript 2.5.0 in `whisper-tiny`, je bila za kratek WAV vrnjena transkripcija brez zaznanega trajanja zvoka. Prosimo, potrdite, ali so metapodatki o trajanju pričakovani, in če so, dokumentirajte, kako jih pridobiti. Pred prijavo ponovite postopek z aktualnim SDK-jem.

**Izpuščeni deli pri dolgih zvočnih posnetkih Whisper**

> **Naslov:** Whisper medium lahko izpusti večino 30-sekundnega zvočnega zahtevka
>
> V sistemu Windows x64 s SDK-jem Python 2.5.0 in `openai-whisper-medium-generic-cpu:4`je bilo iz 30–60-sekundnega odseka delavnice `zava-full-project-walkthrough.wav` vrnjeno samo `the` ob izbiri angleščine. Dva ločena 15-sekundna zahtevka za isti odsek sta vrnila bistveno več govora. Nespremenjena vzorca za Python in JavaScript sta prav tako izpustila odlomke v celotnem izhodu. Prosimo, raziščite pričakovano dolžino zahtevka in ali je to vedenje značilno za različico modela ali izvajalno okolje. To je osnutek; težava v nadrejenem projektu ni bila prijavljena.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->