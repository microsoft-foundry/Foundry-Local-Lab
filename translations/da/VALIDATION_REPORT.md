# Valideringsrapport: opdatering af SDK og indhold

## Omfang og resumé

Denne rapport dækker Foundry Local-workshoppen, eksemplerne og implementeringsressourcerne på engelsk. Den dokumenterer de gennemførte kontroller og de områder, der ikke kunne valideres. Genererede oversættelser er ikke medtaget.

- Opdaterede Python-, JavaScript- og C# SDK-eksempler og vejledning på engelsk; genererede oversættelser blev ikke redigeret.
- På Windows x64 blev flere Python-eksempler kørt med en lille model fra cachen. Evalueringerne med standardmodellen gennemførte begge scorekort med fem testtilfælde i alle tre spor; de endelige Python- og JavaScript-svar på værktøjskald var unøjagtige trods vellykkede værktøjskald.
- Python-regressionstest og JavaScript-test af værktøjskald baseret på mock-objekter bestod. Alle tre C# projekter bestod strenge builds efter valg af Agent Framework 1.28.0 til hovedprojektet. Isolerede JavaScript-kørsler afprøvede SDK'et, værktøjskald og en Zava-pipeline med begrænset omfang ved hjælp af en model fra cachen.
- macOS, Windows ARM64/NPU, konvertering af brugerdefinerede modeller, fuld dækning af standardmodellen og hele Zava-brugergrænsefladens pipeline er stadig ikke verificeret.

## Testmiljø

De observerede livekørsler brugte Windows x64 på en Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 og Python SDK 2.5.0. Python Agent Framework var `1.0.0b261106`, og OpenAI Python SDK var 2.54.0. Workshopmanifestet tillader et versionsinterval; dette er de versioner, der faktisk blev testet.

Python SDK 2.3.1-wheel'en, som er manifestets minimumsversion, angiver de lydimporter, der bruges i Whisper-eksemplet. Denne statiske kontrol fastslår ikke, at eksemplet kan køres med denne ældre version.

JavaScript-kontrollerne brugte Node.js 24.24.0 og OpenAI JavaScript SDK 4.104.0. De første kørsler brugte Foundry Local JavaScript SDK 1.2.4. Senere kontroller, der kun brugte cache, brugte SDK 2.5.0 med ONNX Runtime 1.32.0 og ONNX Runtime GenAI 0.20.0, som blev gendannet separat i midlertidig sessionslagring. C# buildkontrollerne brugte .NET SDK 10.0.405.

Tidligere livechat-test med Python tilsidesatte modelaliaset og cachen i hukommelsen for at bruge den cachelagrede `qwen2.5-0.5b` CPU-variant. Eksempelfilerne bruger stadig deres dokumenterede aliaser som standard. Vellykkede Whisper-test brugte `whisper-tiny`, ikke eksemplets standardmodel `whisper-medium`; senere forsøg med standardmodellen er dokumenteret nedenfor.

De livekørsler med C# brugte en sessionslokal kopi af hovedprojektet med de samme afhængigheder som workshopprojektet. Denne kopi brugte cachelagrede `qwen2.5-0.5b` eller `whisper-tiny` CPU-modeller, sprang downloads af eksekveringsudbydere over og fejlede i stedet for at downloade en manglende model. De validerer ikke standardaliaserne eller den uændrede opstartskonfiguration.

På denne kopi `dotnet run --no-build --project <copy> -- <command>` afsluttedes uden fejl for `chat`, `rag`, `agent`, `multi`, `toolcall` og `whisper` (med `samples/audio/zava-customer-inquiry.wav` angivet eksplicit). Kommandoen `eval` stoppede på grund af ugyldig judge-JSON efter seks resultater. Vellykkede procesafslutninger dokumenterer ikke svarenes kvalitet.

C# capstone-konsollen blev også afprøvet i en sessionslokal kopi med den cachelagrede lille model, downloads og gentagne forsøg deaktiveret samt kortere prompter og tokenbegrænsninger. Pipelinen blev gennemført, men artiklen blev afkortet og indeholdt unøjagtige påstande. Kopien blev bygget uden SourceLink-metadata, fordi den lå uden for en Git-checkout; det faktiske projekt havde allerede bestået et strengt build.

JavaScript-livekørslerne brugte isolerede kopier og en lokal kopi af `qwen2.5-0.5b`. Til capstone-opgaven erstattede kopierne standardaliaset med denne CPU-model, krævede en model, der allerede lå i cachen, deaktiverede downloads og gentagne forsøg og forkortede prompter og tokenbegrænsninger. Webkopien brugte også en midlertidig loopback-port. Den begrænsede CLI-pipeline blev gentaget med SDK 2.5.0. Disse kørsler fastslår ikke standardmodellens adfærd, den fulde feedbacksløjfe eller den fulde svarkvalitet.

## Fortegnelse

Fortegnelsen omfatter sporede engelsksprogede kildefiler og angiver målrettede test, ikke omfattende testdækning. Datoer for seneste commit gælder denne gren. Genererede oversættelser og oversatte billeder er ikke medtaget.

| Sti | Type | Sprog/kørselstid | Afhængighedsfil | Test | Seneste commit |
|---|---|---|---|---|---|
| `.gitignore` | Konfiguration | Diverse | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentation | Markdown/tekst | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentation | Markdown/tekst | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentation | Markdown/tekst | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentation | Markdown/tekst | — | N/A | 2026-03-06 |
| `README.md` | Dokumentation | Markdown/tekst | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentation | Markdown/tekst | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/BasicChat.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/MultiAgent.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/Program.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nej | 2026-03-11 |
| `csharp/RagPipeline.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/SingleAgent.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/ToolCalling.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Målrettet | 2026-12-13 |
| `csharp/csharp.csproj` | Konfiguration | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Ressource | Billede | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Ressource | Billede | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Ressource | Billede | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Ressource | Billede | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Ressource | Billede | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Ressource | Billede | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Ressource | Billede | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Ressource | Billede | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Ressource | Billede | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Eksempel | Node.js | `javascript/package.json` | Målrettet | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Eksempel | Node.js | `javascript/package.json` | Nej | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Eksempel | Node.js | `javascript/package.json` | Nej | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Eksempel | Node.js | `javascript/package.json` | Målrettet | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Eksempel | Node.js | `javascript/package.json` | Målrettet | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Eksempel | Node.js | `javascript/package.json` | Nej | 2026-12-13 |
| `javascript/foundry-local.mjs` | Eksempel | Node.js | `javascript/package.json` | Nej | 2026-12-13 |
| `javascript/package.json` | Konfiguration | Node.js | `javascript/package.json` | Nej | 2026-12-13 |
| `labs/part1-getting-started.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Øvelse | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Øvelse | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Øvelse | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Konfiguration | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Eksempel | Python | `python/requirements.txt` | Målrettet | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Eksempel | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/foundry-local-rag.py` | Eksempel | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Eksempel | Python | `python/requirements.txt` | Målrettet | 2026-12-13 |
| `python/foundry-local-whisper.py` | Eksempel | Python | `python/requirements.txt` | Målrettet | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Eksempel | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/foundry-local.py` | Eksempel | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/requirements.txt` | Konfiguration | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Ressource | Lyd/dokumentation | Se lydens README | Nej | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Se lydens README | Fokuseret | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Ressource | Lyd/dokumentation | Se lydens README | Nej | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Ressource | Lyd/dokumentation | Se lydens README | Nej | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Ressource | Lyd/dokumentation | Se lydens README | Nej | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Ressource | Lyd/dokumentation | Se lydens README | Nej | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Ressource | Lyd/dokumentation | Se lydens README | Nej | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Ressource | Lyd/dokumentation | Se lydens README | Nej | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguration | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguration | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguration | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguration | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokuseret | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguration | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokuseret | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Brugergrænseflade | Browser | — | Nej | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Brugergrænseflade | Browser | — | Nej | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Brugergrænseflade | Browser | — | Nej | 2026-03-11 |

Ingen `.github/` mappe, CI-arbejdsgang for repository, Dependabot-konfiguration, CodeQL-arbejdsgang, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` eller `CONTRIBUTING.md` blev fundet i checkouten. Repository-indstillinger og sikkerhedsfunktioner på organisationsniveau blev ikke verificeret.

## Kort over laboratorieøvelser og kode

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-øvelser | CLI-øvelser | CLI-øvelser |
| 2–3: SDK og chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Enkelt agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Flere agenter | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava-afslutningsprojekt | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluering | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Brugerdefinerede modeller | Laboratoriekommandoer og indlejrede eksempler | Laboratoriekommandoer og indlejrede eksempler | Laboratoriekommandoer og indlejrede eksempler |
| 11: Værktøjskald | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Webbrugergrænseflade | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Afslutning | Oversigt | Oversigt | Oversigt |

Del 12 deler filerne under `zava-creative-writer-local/ui/`. Del 9 bruger `samples/audio/`. Del 1, 10 og 13 har ikke en dedikeret eksempelfil på hvert sprog. De tilknyttede filer findes; denne kontrol fastslår ikke, at alle kodestykker blev kørt.

## Resultater efter del og spor

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-version, katalog- og modelinformationskommandoer blev observeret på Windows. Standardkørslen af den interaktive model blev ikke kontrolleret igen. | Samme CLI. | Samme CLI. |
| 2–3: SDK og chat | SDK-manageren, modelindlæsning, dynamisk fundet endpoint og streamet chat kørte med den cachelagrede lille model. | En cache-only-kopi af SDK 2.5.0's native chatsample streamede et svar. Standardaliaset blev ikke testet i den kørsel, og svaret indeholdt faktuelle fejl. | Standardsamplen til chat kørte uden problemer efter opsætning af udbyderen. |
| 4: RAG | Samplen kørte med den cachelagrede lille model. Outputkvaliteten blev ikke vurderet systematisk. | En afgrænset kopi af SDK 2.5.0 kørte med den cachelagrede model, men inkluderede installationsoplysninger, der ikke fandtes i den hentede kontekst. | Standardsamplen til RAG kørte efter opsætning af udbyderen; forankringens kvalitet blev ikke vurderet systematisk. |
| 5–6: Agenter | Samples med enkelt agent og flere agenter kørte med den cachelagrede lille model. Agent Frameworks komplette og streamede svar blev observeret; en session på to ture huskede navnet, der blev angivet i første tur. | Afgrænsede kopier af SDK 2.5.0 gennemførte kald med enkelt agent og flere agenter ved hjælp af den cachelagrede model; outputtet fra flere agenter blev afkortet. | Standardsamples med enkelt agent og flere agenter blev gennemført efter opsætning af udbyderen; outputkvaliteten blev ikke vurderet systematisk. |
| 7: Zava-afslutningsprojekt | Tests med mock-agenter dækker accept og to revisionsrunder. Den fulde live-API-pipeline blev ikke kørt. | En afgrænset CLI-kopi med cachelagret model gennemførte research, produktopslag, skrivning og redigering med SDK 2.5.0. Standardindstillinger og revisioner blev ikke afprøvet. | En afgrænset konsolkørsel med cachelagret model gennemførte pipelinen. Artiklen blev afkortet og indeholdt unøjagtigheder; standardindstillinger og revisioner er fortsat ikke verificeret. |
| 8: Evaluering | Standardmodellen gennemførte begge scorekort med fem testtilfælde. En tidligere kørsel med den lille model stoppede efter syv resultater på grund af ugyldigt output fra bedømmeren. | Standardmodellen gennemførte begge scorekort med fem testtilfælde. En tidligere afgrænset kørsel med den lille model stoppede efter ét resultat på grund af ugyldigt output fra bedømmeren. | Efter vellykket opsætning af udbyderen gennemførte standardmodellen begge scorekort med fem testtilfælde. En tidligere kørsel med cachelagret model stoppede efter seks resultater på grund af ugyldigt output fra bedømmeren. |
| 9: Whisper | Standardsamplen `whisper-medium` returnerede tekst for alle seks WAV-filer med opdeling i bidder, men den lange transskription manglede passager. Transskriptionens samlede nøjagtighed blev ikke vurderet. | Standardsamplen `whisper-medium` returnerede tekst for alle seks WAV-filer med opdeling i bidder, men den lange transskription manglede passager. Transskriptionens samlede nøjagtighed blev ikke vurderet. | En kopi valgt til CPU `whisper-medium` transskriberede alle seks filer i sammenligningen nedenfor. Standardvarianten med CUDA blev indlæst, men transskriptionen af den første fil mislykkedes, fordi runtime-afhængigheder ikke var tilgængelige. |
| 10: Brugerdefinerede modeller | Konvertering, registrering og inferens med Qwen3 blev ikke kørt. | Inferens med brugerdefinerede modeller blev ikke kørt. | Inferens med brugerdefinerede modeller blev ikke kørt. |
| 11: Værktøjskald | Den cachelagrede model anmodede om `get_weather`; dens endelige svar hævdede fejlagtigt, at der var opstået en fejl. | Tests baseret på mock-objekter dækker samtalen om værktøjsresultatet og et direkte svar. En kørsel med cachelagret model og SDK 2.5.0 anmodede om `get_weather`, men dens endelige svar hævdede fejlagtigt, at der var opstået en fejl. | Valideringskopien anmodede om `get_weather`, men dens endelige svar hævdede fejlagtigt, at der var opstået en fejl. |
| 12: Webbrugergrænseflade | En standardkørsel med FastAPI streamede gyldig NDJSON og forfattertekst i Edge, men nåede ikke frem til editoren inden for ti minutter. | En standardwebkørsel streamede gyldig NDJSON og forfattertekst i Edge, men nåede ikke frem til editoren inden for ti minutter. | En standardwebkørsel streamede gyldig NDJSON i Edge og nåede frem til en revision, som editoren anmodede om. Det næste editorsvar var ugyldigt, og brugergrænsefladen viste en fejl; alle badges forblev dog `done`. En vellykket gennemførelse er ikke verificeret. |

Del 13 og det resterende, uændrede workshopindhold var ikke omfattet af denne fokuserede gennemgang. Statussen »ikke kørt« er ikke et bestået resultat.

### Yderligere kontroller med standardmodellen

Disse kontroller blev kørt på Windows x64 med aktiverede downloads af modeller og eksekveringsudbydere. De fastslår ikke resultater på andre platforme eller anden hardware.

| Område | Observeret resultat |
|---|---|
| Python-chat og RAG | De dokumenterede `phi-3.5-mini` chat- og RAG-samples genererede svar. Omdirigeret chatoutput fejlede først på grund af Windows-konsollens tegnkodning; indstilling af `PYTHONUTF8=1` gjorde det muligt for chatten at blive gennemført. Kvaliteten af RAG-svaret blev ikke vurderet systematisk. |
| Python-værktøjskald | Standardsamplen `qwen2.5-0.5b` anmodede om vejr-værktøjet, men gav et forkert endeligt svar. En sessionslokal kopi, hvor kun prompten var ændret, anmodede om befolkningsværktøjet og returnerede 8,8 millioner. Omdirigeret output krævede UTF-8. |
| Python-værktøjskald / Qwen3 | Kopier i hukommelsen, der brugte `qwen3-0.6b` anmodede om vejr- og befolkningsværktøjerne for deres respektive prompts. Begge returnerede først tomme endelige svar. En efterfølgende vejrkørsel med den opdaterede sample viste værktøjsresultatet og afsluttedes med en eksplicit fejl om tomt svar. |
| Python-værktøjskald / Phi-4-mini | En kopi i hukommelsen med `phi-4-mini` downloadede og indlæste modellen, men returnerede en tekstlig JSON-funktionsanmodning som direkte svar i stedet for et struktureret værktøjskald. Værktøjet blev ikke kørt. |
| Python-agent og FastAPI | De første opstarter med standardindstillinger mislykkedes efter fejl i katalogtransporten og rapporterede, at den valgte model ikke blev fundet. Det er ikke et bevis på, at aliaserne ikke findes. Et senere FastAPI-forsøg indlæste standardmodellen og viste den fælles brugergrænseflade i Edge uden brugergrænseflade. Artikelanmodningen returnerede HTTP 200 og 789 gyldige NDJSON-poster, inklusive tekst fra den løbende writer-stream; researcher- og marketing-badges nåede op på `done`, mens writer forblev på `running` og editor på `waiting`. Anmodningen blev ikke færdig inden for ti minutter, så evaluatorens feedbacksløjfe blev ikke verificeret. |
| Python Whisper | Den første kørsel med standard- `whisper-medium` modellen mislykkedes efter fejl i katalogtransporten. Et senere afskærmet forsøg downloadede modellen, returnerede tekst for alle seks WAV-filer og afsluttedes korrekt; den længste fil blev opdelt i ni segmenter, men outputtet udelod betydelige passager. Transskriptionsnøjagtigheden blev ikke vurderet fuldt ud. |
| Python-evaluering | Efter at en indledende kørsel blev stoppet på grund af hukommelsespres, gennemførte en afskærmet kørsel af standard- `phi-3.5-mini` CPU-modellen begge scorekort med fem testtilfælde. Den samlede basisscore var 0.95, og den specialiserede score var 0.97; modeldommeren gav alle ti svar 5/5. Disse automatiske scorer fastslår ikke svarenes kvalitet. |
| JavaScript-chat | Standard- `phi-3.5-mini` modellen blev downloadet og indlæst, men den native generering mislykkedes under allokeringen af en key-value-cache til modellens kontekst på 131,072 tokens. Et nyt forsøg med en lavere outputgrænse udsendte et svar, men blev stoppet, før det var bekræftet, at processen var afsluttet, da samtidige kontroller næsten opbrugte den tilgængelige hukommelse. Et yderligere afskærmet forsøg blev stoppet, da den ledige hukommelse faldt under sikkerhedsgrænsen. Det er ikke verificeret, at grænsen løser problemet. |
| JavaScript-evaluering | Standard- `phi-3.5-mini` modellen gennemførte begge scorekort med fem testtilfælde. Den samlede basisscore var 0.95, og den specialiserede score var 0.97; modeldommeren gav alle ti svar 5/5. Disse automatiske scorer fastslår ikke svarenes kvalitet. |
| JavaScript-værktøjskald | Standard- `qwen2.5-0.5b` eksemplet anmodede om vejrværktøjet og viste dets simulerede resultat, men det endelige svar hævdede fejlagtigt, at der var opstået en fejl. |
| JavaScript-værktøjskald / Qwen3 | En isoleret kopi, hvor kun aliaset blev ændret til `qwen3-0.6b` anmodede om vejrværktøjet og viste resultatet, hvorefter processen afsluttedes med den nye, eksplicitte fejl for tomt svar. |
| JavaScript-værktøjskald / Phi-4-mini | En isoleret kopi, hvor kun aliaset blev ændret til `phi-4-mini` blev stoppet, efter at modeldownloaden ikke blev færdig inden for otte minutter. Værktøjskald blev ikke testet. |
| JavaScript Whisper | Standardeksemplet brugte `openai-whisper-medium-generic-cpu:4`, returnerede tekst for alle seks WAV-filer og afsluttedes korrekt. Den længste optagelse blev opdelt i ni segmenter; outputtet indeholdt udeladelser, og transskriptionsnøjagtigheden blev ikke vurderet fuldt ud. |
| JavaScript-web | Standardbackend'en mislykkedes først efter fejl i katalogtransporten; et nyt forsøg indlæste standard-CPU-modellen og viste den fælles brugergrænseflade i Edge uden brugergrænseflade. Artikelanmodningen returnerede HTTP 200 og 724 gyldige NDJSON-poster, inklusive tekst fra den løbende writer-stream; researcher- og marketing-badges nåede op på `done`, mens writer forblev på `running` og editor på `waiting`. Anmodningen blev ikke færdig inden for ti minutter, så evaluatorens feedbacksløjfe blev ikke verificeret. |
| C# chat, RAG og agenter | Den indledende chatopsætning mislykkedes, da SDK'et valgte en TensorRT RTX-model efter en fejl ved download af CUDA-provider. Efter vellykket opsætning af provideren blev de uændrede `chat`, `rag`, `agent` og `multi` kommandoer gennemført med `phi-3.5-mini-instruct-trtrtx-gpu:2`. Outputkvaliteten blev ikke vurderet systematisk. |
| C# web | En indledende kørsel valgte en TensorRT RTX-variant efter en fejl ved download af CUDA-provider; indlæsningen af modellen mislykkedes, fordi CUDA-biblioteket manglede. Et senere forsøg gennemførte opsætningen af provideren og viste brugergrænsefladen i Edge uden brugergrænseflade. Artikelanmodningen returnerede HTTP 200 og 3,016 gyldige NDJSON-poster. Editor bad om en revision, hvilket udløste ny research og skrivning, men den næste editor-reaktion var ugyldig, og brugergrænsefladen viste en fejl, mens alle fire badges stadig var `done`. |
| C# værktøjskald | Ved en senere kørsel blev opsætningen af eksekveringsprovideren meldt gennemført, og standard- `qwen2.5-0.5b` blev downloadet, men den valgte OpenVINO NPU-variant kunne ikke indlæses, fordi en eksperimentel ONNX Runtime-funktion ikke var tilgængelig. Værktøjskaldet og dets endelige svar blev ikke nået. |
| C# evaluering | Efter at opsætningen af eksekveringsprovideren var meldt gennemført, gennemførte standard- `phi-3.5-mini-instruct-trtrtx-gpu:2` modellen begge scorekort med fem testtilfælde. Den samlede basisscore var 0.93, og den specialiserede score var 0.94; modeldommeren gav alle ti svar 5/5. Disse automatiske scorer fastslår ikke svarenes kvalitet. |
| C# Whisper | Standard- `whisper-medium` download og `openai-whisper-medium-cuda-gpu:3` indlæsning lykkedes efter opsætningen af provideren. Transskriptionen mislykkedes på den første WAV-fil: kørselsmiljøet rapporterede, at `nvrtc64_120_0.dll` manglede, samt en fejl i cuDNN Flash Attention-grafen. |
| Del 10 Builder | `onnxruntime-genai` 0.20.0 blev installeret, men Builder-hjælpen mislykkedes, fordi `onnx_ir` manglede. Installation af Builder-forudsætninger fra den konfigurerede pakkekilde stødte på TLS-timeouts og en uoverensstemmelse i pakkens integritet. Et efterfølgende forsøg fejlede igen integritetskontrollen; den blev ikke omgået. Hugging Face-modelkonfigurationen kunne tilgås, men konvertering, cache-registrering og inferens blev ikke kørt. |

### Opfølgning på lang lyd i del 9

De oprindelige standardkørsler i Python og JavaScript udelod begge betydelige passager fra `zava-full-project-walkthrough.wav` trods udskrivning af den sidste sætning. En separat, afgrænset kontrol med Python SDK 2.5.0 brugte den samme `openai-whisper-medium-generic-cpu:4` modelvariant og engelske indstilling på optagelsens segment fra 30 til 60 sekunder. Den returnerede kun `the`. Opdeling af det samme interval i to anmodninger på 15 sekunder returnerede langt mere af ordlyden i generatorens referencetekst. Dette ene segment fastslog ikke en pålidelig segmentlængde.

Før en efterfølgende A/B-kørsel definerede sammenligningen **ordret genkaldelse i rækkefølge** som længden af den længste fælles delsekvens af små ASCII-alfanumeriske ordtokens divideret med antallet af referencetokens i `samples/audio/generate_samples.py`. Dette ignorerer store og små bogstaver samt tegnsætning, men normaliserer ikke tal, der siges højt, eller produktnavne; målet angiver ordmæssigt overlap, ikke betydning eller faktuel nøjagtighed. En ændring til 15 sekunder krævede en forbedring på mindst 0.05 i det uvægtede gennemsnit for de seks filer i hvert gennemført spor, uden at nogen fil faldt med mere end 0.02. Dette er praktiske kontrolkriterier, ikke statistiske garantier.

Sessionslokale kopier af Python-, JavaScript- og C# -eksemplerne behandlede de seks WAV-filer i projektet på Windows x64 med SDK 2.5.0, engelsk og `openai-whisper-medium-generic-cpu:4`, én gang med 30-sekunders segmenter og én gang med 15-sekunders segmenter. Kopierne brugte en sessionslokal modelcache; C# valgte udtrykkeligt CPU-varianten og sprang download af providere over. Dens 15-sekunders batch nåede den sidste fil, før femminuttersgrænsen stoppede den; den fil blev færdigbehandlet separat i en ny session med samme model og segmentlængde. De afrundede genkaldelsesscorer var identiske på tværs af de tre spor:

| Optagelse | 30 sekunder | 15 sekunder |
|---|---:|---:|
| Kundeforespørgsel | 1.000 | 1.000 |
| Gennemgang af hele projektet | 0.717 | 0.752 |
| Produktanmeldelse | 0.926 | 0.543 |
| Projektplanlægning | 0.876 | 0.570 |
| Supportopkald | 0.988 | 0.988 |
| Opsætning af workshop | 0.940 | 0.933 |
| **Uvægte­t gennemsnit** | **0.908** | **0.798** |

De kortere segmenter forbedrede scoren for den lange fil, men reducerede den betydeligt for to andre, så det foruddefinerede kontrolkriterium blev ikke opfyldt, og eksemplerne beholder 30-sekunders segmenter. Dette er enkeltstående kørsler pr. indstilling på én CPU-variant, hvor C# sidste fil blev kørt separat; de beviser ikke generel ensartethed, nøjagtighed eller årsagen til udeladelserne. Gennemgå de fulde transskriptioner i forhold til optagelserne.

### Gentagen sammenligning i del 8

Yderligere én evaluering med standardmodellen og uændrede indstillinger blev kørt sekventielt i hvert spor på den samme Windows x64-maskine med samme datasæt, promptvarianter, SDK-versioner og modelvarianter som i de gennemførte kørsler ovenfor. Python og JavaScript brugte `Phi-3.5-mini-instruct-generic-cpu:2`; C# brugte `phi-3.5-mini-instruct-trtrtx-gpu:2`. Alle tre gentagelser blev gennemført.

Før gentagelserne definerede denne kontrol praktiske tolerancer for screening af de viste, afrundede scorer: en absolut forskel på højst 0.05 for samlede scorer, 0.10 for hver regelbaseret score og ét point for hver bedømmerscore fra 1 til 5. Tærsklen for samlet score er en kontrol på fem procentpoint; tærsklen for regelscorer tager højde for mindre ændringer i diskret nøgleordsdækning, og bedømmerens tærskel tillader ét ordinalt trin. Dette er valgte sammenligningskriterier, ikke statistisk fastsatte grænser eller kvalitetsgarantier.

| Spor | Samlet basisscore: første → gentagelse | Samlet specialiseret score: første → gentagelse | Sammenligning pr. testtilfælde |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Alle ti regelscores, bedømmerscores, nøgleordsbrøker og længde-/kontroller for forbudte termer var uændrede. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Alle ti regelscores, bedømmerscores, nøgleordsbrøker og længde-/kontroller for forbudte termer var uændrede. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Syv af ti regelscores ændrede sig; tre overskred tolerancen på 0.10 pr. testtilfælde. Alle ti bedømmerscores forblev 5/5, og længdekontrollerne var uændrede. Én kontrol af forbudte termer ændrede sig fra ikke bestået til bestået. |

For C#ændrede regelscores sig for basisscorens testtilfælde 2: 0.87 → 1.00, 3: 0.93 → 0.87 og 4: 0.87 → 1.00; for den specialiserede score var det testtilfælde 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 og 4: 0.67 → 0.93. Ændringen i kontrollen af forbudte termer skete i specialiseret testtilfælde 4. Alle ændringer i samlet score lå inden for kontrolgrænsen på 0.05; C# variation pr. testtilfælde overskred kontrollens grænse for regelscores trods det samlede resultat. Eksemplerne definerer ikke en generel beståelsesgrænse pr. testtilfælde.

Dette er observationer fra to kørsler pr. spor, ikke bevis på generel reproducerbarhed eller faktuel nøjagtighed. Identiske viste scorer fastslår ikke, at modellens svar var identiske.

## Kontroller og begrænsninger

| Kontrol | Resultat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Femten målrettede Python-tests bestod, herunder tests af output fra værktøjsresultater og håndtering af tomme svar, håndtering af fejl fra lydgeneratoren, parsing af bedømmerresultater, segmentering af lange WAV-filer, oprydning af writer-streams og indramning af revisioner i orkestratoren. |
| Regressionskontroller af capstone-editor | To Python-tests, to JavaScript-tests og en C# -testharness dækker godkendte, reviderede og fejlformaterede editorbeslutninger. Python- og JavaScript-testene dækker også fejlhændelser på de indledende forløb og revisionsforløb. Begge C# capstone-projekter blev bygget med advarsler behandlet som fejl. |
| Regressionskontroller af WAV-segmentering | Ni konfigurerede tests på tværs af spor bestod, herunder kontroller af de seks WAV-filheaders, kanoniske og udfyldte segmenter, PCM-bevarelse byte for byte samt afvisning af fejlformaterede input i JavaScript og C#. Den JavaScript-baserede kørsel alene bestod fire tests og sprang fem tværgående tilfælde over, når testharnessene ikke var konfigureret. |
| Python-kompilering | Alle 20 Python-filer på engelsk, som indgår i projektet, blev kompileret med isolerede outputstier med korte stier. |
| Python-web-smoketest | Med simulerede agenter returnerede en FastAPI-testklient de matchende fælles brugergrænsefladefiler og 30 gyldige NDJSON-poster for en artikelanmodning med to revisioner. Testen omfattede ikke en aktiv model eller browser. |
| `node --test` på værktøjskalds- og evalueringstestene | Fem tests bestod mod en isoleret SDK 2.5.0-installation, herunder den tilføjede regressionstest for tomme svar; API-svarene var simulerede. |
| JavaScript-afhængighedskontroller | Midlertidige installationer af begge JavaScript-manifester løste SDK 2.5.0 og deres erklærede afhængighedsbegrænsninger. Forespørgsler om sikkerhedsadvarsler for begge løste afhængighedsgrafer viste ingen fund; det er uvist, om kilderne til sikkerhedsadvarsler er fuldstændige. Der blev ikke genereret lockfiler i projektet. |
| `node --check` | Alle 18 JavaScript-filer bestod syntakskontrollerne. Efter at den tilsvarende native payload var gendannet i et midlertidigt område, startede en isoleret SDK-probe og udvalgte kørsler med cachelagrede modeller korrekt. |
| JavaScript-web-smoketest | En isoleret kopi startede med `node --no-warnings server.mjs` og en cachelagret model. En afgrænset `POST /api/article` returnerede 200 med pipeline- og delvise writer-hændelser. Efter rettelsen af stien `GET /` og `GET /app.js` returnerede 200 og stemte overens med de fælles brugergrænsefladefiler; POST-anmodningen blev ikke gentaget. |
| `dotnet build -warnaserror` | Begge capstone-projekter blev gendannet og bygget efter en opdatering af byggeafhængighederne. Hovedprojektet blev gendannet og bygget med Agent Framework 1.28.0 og OpenAI 2.15.0. Version 1.29.0 var valgt som den nyeste stabile udgivelse, men var ikke tilgængelig fra den konfigurerede kilde (`NU1102`); dens adfærd under kørsel blev ikke verificeret. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Kommandoen rapporterede ingen sårbare pakker med de aktuelle kilder. Dette fastslår ikke, at kilderne indeholder en komplet database over sikkerhedsadviseringer. |
| Kompatibilitetsbuild af hovedprojektet | En sessionslokal kopi blev bygget med kataloget fra del 2, samtaleeksemplet fra del 5 og overskriftseksemplet fra del 6 ved hjælp af Agent Framework 1.28.0. En separat testharness bestod 12 judge-parser-tests mod denne kopi. |
| C# kontrol uden RID | På Windows x64 blev en projektdelkopi, der kun gjaldt for sessionen, med egenskaben `RuntimeIdentifier` fjernet, bygget med advarsler behandlet som fejl. Derefter kørte den chat med en cachelagret model og SDK 2.5.0; ARM64 og macOS er fortsat ikke verificeret. |
| Ruff | Python-eksemplerne, testene, lydgeneratoren og capstone-API'en bestod `ruff check` efter at ni fund var blevet afhjulpet. |
| Dokumentation | En kontrol af lokale Markdown- og HTML-links, billedreferencer og lokale ankre fandt ingen fejl blandt 136 referencer. Efter rettelse af platformlinket svarede 58 offentlige URL'er og deres refererede ankre korrekt. Ni lokale eksempler, tre XML-navneområdeidentifikatorer og én URL til en pakketjeneste blev udelukket. Kontrollen dækker ikke alle Markdown-linkformater og udfører ikke alle kodestykker. |
| Billed- og lydaktiver | Alle 18 versionssporede billeder kunne parses som SVG eller bestod PNG CRC- og billedstrømskontroller. Alle seks versionssporede WAV-filer havde læsbare headere. En Windows-kørsel i en midlertidig mappe genererede seks WAV-filer med pyttsx3 2.99; det opdaterede script genererede og kontrollerede separat én kort WAV-fil og sprang korrekt over den ved anden kørsel. |
| Mermaid CLI | En midlertidig installation af rodmanifestet med scripts deaktiveret gengav et lille testdiagram til SVG ved hjælp af en eksisterende lokal Edge-browser. Lageret har ingen versionssporede `.mmd` kildefiler. |
| Genererede aktiver | Ingen oversatte filer, modelaktiver eller genereret lyd blev inkluderet i opdateringscommits. |
| NPU-valideringsscript | `tests/validate-npu-workaround.tests.ps1` bestod med simulerede succes- og fejlsituationer i Windows PowerShell og PowerShell 7. På Windows x64 stoppede den faktiske forhåndskontrol ved `NU1102` før eksemplerne blev kørt; NPU-eksekvering blev ikke fastslået. |

Den første Python Whisper-anmodning uden chunking afkortede en optagelse på 34,9 sekunder. Med chunking nåede en optagelse på 251,8 sekunder frem til sin sidste sætning. Alle tre spor returnerede tekst for alle seks medfølgende optagelser ved hjælp af cachelagrede, skrivebeskyttede `whisper-tiny` valideringskopier. Dette er tegn på forbedret dækning, ikke en komplet test af transskriptionskvalitet eller paritet på tværs af sprog. JavaScript og C# finder nu RIFF-format- og datachunks; Python bruger standard `wave` parseren.

Til kontrollerne med de seks filer var kommandoerne `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` og `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopierne brugte den medfølgende WAV-mappe og den cachelagrede CPU-model og afviste download af modeller; de testede ikke standard `whisper-medium` konfigurationen. Den fulde JavaScript-testopdagelse blev blokeret af manglende afhængigheder i checkoutet i to andre tests; de målrettede WAV- og editortests bestod.

Evaluerings-eksemplerne accepterer nu en rå JSON-score eller en score, der tydeligt kan identificeres i ikke-JSON-tekst, og rapporterer, når begrundelse mangler. Andre ugyldige judge-svar stopper kørslen i stedet for at generere en standardscore. De gennemgåede labs følger den eksisterende workshopstruktur og tilføjer målrettede forklaringer og forbehold, men hele tjeklisten for begynderrettet tekst—herunder trinvise kodeeksempler og introduktioner til afsnit—er ikke opfyldt ensartet. Der er behov for yderligere pædagogisk gennemgang, før fuld stiloverensstemmelse kan hævdes.

## Status for issues og pull requests

Den skrivebeskyttede forespørgsel den 2026-12-13 returnerede tre åbne issues, ingen åbne pull requests og ingen issues lukket inden for de foregående 90 dage. Ingen af de tre åbne issues havde labels eller ansvarlige; #7 havde været uden aktivitet i mere end 60 dage. Anbefalingerne nedenfor er ikke GitHub-handlinger.

| Issue | Del / sprog | Kategori | Alvor | Status | Dublet / upstream | Anbefalet handling |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API-ændring | Høj | Bekræftet mod `origin/main`: den rapporterede 0.x-afhængighed og imports findes stadig. Opdateringsgrenen migrerer eksemplerne. | — | Gennemgå migreringen, før I beslutter, om issuen skal lukkes. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installation / Windows ARM64 | Hardware / installationsprogram | Høj | Den oprindelige installationsfejl kunne ikke reproduceres på ARM64. Det rapporterede udgivelsesaktiv returnerede HTTP 200 ved en HEAD-anmodning. | Relateret til #30; underliggende ækvivalens er ikke bekræftet. | Bed om et nyt ARM64-installationsresultat, før sagen afgøres. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installation / Windows x64 | Installationsprogram | Høj | Det oprindelige skærmbillede viser en 404. Det rapporterede udgivelsesaktiv returnerede HTTP 200 ved en HEAD-anmodning; et nyt installationsforsøg blev ikke udført. | Relateret til #29; arkitekturen er en anden. | Bed om et nyt x64-installationsresultat, før sagen afgøres. |

| PR | Titel | Type | CI | Konflikter | Risiko | Anbefalet handling |
|---|---|---|---|---|---|---|
| — | Ingen åbne pull requests blev returneret | — | — | — | — | Ingen handling. |

Ingen labels, kommentarer, lukninger eller merges blev foretaget. Issuestatusserne ovenfor er et øjebliksbillede, ikke en udtømmende reproduktion.

## Fund vedrørende indhold og validering

| ID | Område | Fund | Kategori | Alvor | Afgørelse / dokumentation | Tilknyttet issue |
|---|---|---|---|---|---|---|
| C1 | Del 8 / alle spor | Judge-output kunne få Python til at gå ned eller lydløst producere en standardscore. | Ødelagt eksempel | Middel | Parsing rettet, og målrettede Python- og JavaScript-tests tilføjet. Kørsel med standardmodellen og én gentagelse gennemførte begge scorecards i alle tre spor; tidligere kørsler med en lille model stoppede på grund af ugyldigt judge-output. C# viste variation på sagsniveau i gentagelsen; bredere reproducerbarhed er fortsat ikke verificeret. | — |
| C2 | Del 10 | Det linkede Olive-opskriftslager returnerede HTTP 404. | Ødelagt link | Lav | Linket blev erstattet med tilgængelig Olive-dokumentation; den aktuelle Microsoft Learn-vejledning linker stadig til det utilgængelige lager. En upstream-rapport er en mulighed, men den er ikke indsendt. | — |
| C3 | NPU-valideringsscript | Scriptet brugte en hardkodet lokal checkout-sti og hævdede historiske resultater for enhed, version og eksekvering. | Script | Middel | Stier og rapportering rettet, en build-forhåndskontrol tilføjet, og logindikatorer markeret som ikke entydige. Den faktiske NPU-kørsel er fortsat blokeret. | — |
| C4 | C# / hovedprojekt | Agent Framework 1.29.0 var ikke tilgængelig fra den konfigurerede pakkekilde. | Tilgængelighed af afhængighed | Høj | Den stabile version 1.28.0 blev valgt; det faktiske projekt blev gendannet og bygget, og en kopi med cachelagret model afprøvede Agent Frameworks complete- og streamingkald. Senere udgivelser og kørsler med standardmodellen er fortsat ikke verificeret. | — |
| C5 | JavaScript / alle eksempler og capstone | SDK-installationer med scripts deaktiveret indeholdt ikke deres fulde native runtime-indhold. | Miljø / SDK-installation | Høj | De tilsvarende native nyttelastfiler blev gendannet separat i en midlertidig mappe; opstart med SDK 2.5.0 og udvalgte kørsler med cachelagret model lykkedes. Standardinstallationen og de resterende eksempler er fortsat ikke verificeret. | — |
| C6 | Installation / Windows | Der blev rapporteret 404-fejl for installationsprogrammer til ARM64 og x64. | Model / runtime-installation | Høj | Begge historiske aktiv-URL'er returnerede HTTP 200 ved HEAD; pakkeinstallation og ARM64-eksekvering blev ikke testet igen. | #29, #30 |
| C7 | Del 12 / JavaScript | Webserveren fandt det delte brugerinterface under `src` i stedet for capstone-roden, så statiske anmodninger returnerede 404. | Ødelagt app | Middel | Den relative sti til brugergrænsefladen blev rettet; en isoleret server returnerede de tilsvarende HTML- og JavaScript-filer. | — |
| C8 | Del 9 / lydgenerator | Scriptet meldte, at kørslen var fuldført, selv når en WAV-fil manglede eller var tom. | Ødelagt script | Middel | Der kastes nu en fejl, hvis output mangler eller er tomt; motoren stoppes ved fejl, og målrettede tests er tilføjet. | — |
| C9 | Del 9 / JavaScript | En kort transskription returnerede læsbar tekst, men rapporterede ingen lydvarighed med SDK 1.2.4 og 2.5.0. | SDK / API-adfærd | Lav | Sammenlign varighedsmetadata med den aktuelle SDK-kontrakt, før en upstream-rapport overvejes. | — |
| C10 | Del 7 og 12 / Python | Revisionsnotifikationer var tupler, og de endelige evalueringsarrays manglede linjeterminatorer, hvilket ødelagde NDJSON-indramningen; fuldførelseshændelser for den sidste revision manglede også. | Ødelagt app | Middel | Indramning og endelige statusbegivenheder rettet; målrettede tests dækker accept, to revisioner og det simulerede HTTP-svar. En livekørsel sendte gyldig NDJSON, men nåede ikke editoren inden for ti minutter. | — |
| C11 | Del 7 og 12 / alle spor | Ugyldigt editoroutput blev behandlet som accept, så en artikel, der ikke var blevet gennemgået, kunne fremstå som godkendt. | Ødelagt app | Høj | Ugyldige eller ikke-genkendte afgørelser afvises i Python, JavaScript og begge C# programmer; webbackendene udsender en fejl. Målrettede offline-tests dækker hvert spor. | — |
| C12 | Del 9 / JavaScript og C# | Chunkerne antog en WAV-header på 44 byte, men lyddataene i alle seks medfølgende optagelser starter ved byte 46. | Ødelagt eksempel | Middel | RIFF-chunks parses, og PCM-frames bevares; tests på tværs af spor sammenligner chunkdata byte for byte, og valideringskopier med cachelagrede modeller transskriberede alle seks filer. | — |
| C13 | Native JavaScript-chat | Standard `phi-3.5-mini` generering kunne ikke allokere kontekstcachen på Windows x64. | SDK / modeladfærd | Høj | Vejledning til fejlfinding blev tilføjet; en lavere outputgrænse fastslog ikke, at en sikker standardkørsel kunne fuldføres. Genskab og undersøg kontekstallokeringen, før en upstream-rapport indsendes. | — |
| C14 | C# / eksekveringsudbydere | Valg af udbyder og model førte til inferensfejl. | SDK / valg af udbyder | Høj | Standardchat og opstart af webappen mislykkedes først, efter at CUDA-udbyderopsætningen fejlede, og en TensorRT RTX-model blev valgt; en senere evalueringskørsel lykkedes efter opsætning af udbyderen. OpenVINO NPU-varianten til tool-call fejlede på en utilgængelig eksperimentel runtime-funktion. Standard-CUDA Whisper fejlede under inferens med manglende NVRTC og en cuDNN-fejl. En isoleret download af CPU-varianten fejlede på tværs af alle otte mulige regioner, så der blev ikke tilføjet nogen fallback. | — |
| C15 | Del 11 / alle spor | Labbet bad eleverne sammenligne svaret med værktøjsresultaterne, men eksemplerne viste ikke de returnerede resultater. | Eksempeloutput | Middel | Udskriv hvert simuleret værktøjsresultat før det endelige svar i alle tre spor. Python- og JavaScript-outputregressionstests bestod, standardkørslen i Python viste resultatet, og C# bestod et strengt build; C# liveoutput er fortsat ikke verificeret. | — |
| C16 | Del 11 / alle spor | En model kan returnere en tom svartekst efter et værktøjskald, mens eksemplerne meldte, at processen lykkedes, eller ikke viste noget brugbart svar. | Fejlhåndtering i eksempler | Middel | Tomme direkte svar eller svar efter værktøjskald rapporteres nu som fejl. Målrettede Python- og JavaScript-tests dækker begge forløb, og livekontroller med Qwen3 afprøvede fejlen efter værktøjskald i begge spor. C# bestod et strengt build, men den livebaserede svarsti er fortsat ikke verificeret. | — |
| C17 | Del 12 / delt brugergrænseflade | Efter en editorfejl under en C# revision viste brugergrænsefladen fejlen, men alle fire agentbadges viste stadig `done`. | Statusrapportering | Middel | Forsker-start-hændelser blev tilføjet ved revision i alle spor samt editor-start-hændelser i C# - og JavaScript-revisionsforløbene. En deterministisk JavaScript-strøm med revision efterfulgt af fejl i Edge viste fejlen og lod editorbadgen stå som `running`og ikke `error`. Fejltilstandshåndteringen i den delte brugergrænseflade og en bestået browserregressionstest mangler fortsat. | — |
| C18 | Del 9 / lang lyd | Standardtransskriptioner i Python og JavaScript udelod væsentlige passager, selv om de nåede frem til den sidste sætning. | Model / SDK-adfærd | Høj | En CPU-sammenligning af seks filer på tværs af tre spor viste, at chunks på 15 sekunder forbedrede scoren for én lang fil, men reducerede den markant for to andre. Chunks på 30 sekunder blev beholdt, og vejledning til eleverne blev tilføjet; årsagen, en pålidelig chunkingstrategi og bredere paritet er fortsat ikke verificeret. | — |

Historiske kendte problemer 1–3 og 5 linker til upstream-rapporter, der er lukket som fuldført; disse lukninger beviser ikke, at den aktuelle SDK blev valideret på Snapdragon-hardware. Den aktuelle SDK 2.5.0-pakke indeholder `net8.0`, `net9.0` og `netstandard2.0` assemblies. JavaScript Whisper-problemet er fortsat ikke verificeret og har ikke noget bekræftet matchende issuelink.

## Sikkerhedsgennemgang

En privat, målrettet gennemgang undersøgte opdateringen og relevante grænser i lageret. Den fastslog ikke, at opdateringen indeholder et specifikt problem, der kan udnyttes. En regex-scanning af grenens commit-patches fandt ingen matches for de afprøvede mønstre for private nøgler, tokens og forbindelsesstrenge; binært indhold og ikke-genkendte hemmelighedsformater var ikke dækket. En tidligere kontrol af historikken omfattede 1.654 tekstblobs, men sprang 611 binære blobs og to blobs over, der var større end 2 MiB. Ingen af kontrollerne erstatter en dedikeret scanning af hele historikken for hemmeligheder.

Forespørgsler til GitHub Advisory Database dækkede 359 forskellige versioner fra det lokale Python-valideringsmiljø og de cachelagrede npm- og NuGet-afhængighedsgrafer. Resultaterne opbevares privat med henblik på vedligeholdergennemgang. Dette er øjebliksbilleder af de løste versioner, ikke en revision af alle versioner, som manifestfilerne tillader, eller af alle platformspecifikke afhængigheder. Det var ikke muligt at fastslå sikkerhedsindstillingerne for lageret.

## Referencer

- [Foundry Local SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Migreringsvejledning til Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Vejledning til indbygget lyd i Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guide til kompilering af brugerdefinerede modeller i Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI-modelbygger](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Anbefalede næste trin

1. Validér hovedprojektets C# #-projektets standardmodeller, og overvej nyere Agent Framework-udgivelser, når du har gennemgået deres versionsnoter.
2. Kør alle eksempler med standardmodeller og alle Zava-backends på Windows og macOS, herunder streaming, revisioner, evaluering, transskription og kvaliteten af værktøjskaldsresultater. Notér modelvarianten og hardwaren.
3. Validér konverterings- og registreringsforløbet for Qwen3 fra start til slut, eller erstat det med en verificeret, aktuel opskrift.
4. Kontrollér igen historiske kendte problemer på den relevante hardware. Gennemfør de separate arbejdsspor for problemer, pull requests og privat sikkerhed, før du hævder, at hele repositoryet er valideret.
5. Tilføj et pull request-workflow uden modeller på Windows og macOS, der gendanner afhængigheder, kompilerer og lint’er Python, kører de målrettede Python- og JavaScript-tests, kontrollerer JavaScript-syntaks og bygger alle tre C# projekter. Tilføj en C# smoketest.

## Vedligeholderens handlingsliste

- **Pull requests:** Det tidligere snapshot viste ingen åbne pull requests. Opdateringen er nu åben som #31; gennemgå de angivne valideringsmangler, før den flettes ind.
- **Problemer:** Bed indsenderne af #29 og #30 om at prøve deres respektive installationer igen. Gennemgå #7-migreringen, før du beslutter, om den skal lukkes. Der foreslås ingen lukning eller fletning uden bekræftelse fra en vedligeholder.
- **Upstream:** Microsoft Learn-guiden til brugerdefinerede modeller linker til et utilgængeligt repository med Olive-opskrifter. Indberet det dokumentationslink upstream, når den rette kanal er bekræftet; der blev ikke oprettet noget upstream-problem.
- **Fællesskabets sundhed og sikkerhed:** Overvej Microsofts standardvejledning om `SECURITY.md` og bidrag/support. Repositoryets sikkerhedsindstillinger blev ikke fastslået. En vedligeholder bør kontrollere og efter behov aktivere Dependabot-advarsler og sikkerhedsopdateringer, hemmelighedsscanning med push-beskyttelse samt CodeQL.
- **Hemmeligheder:** Der var ikke adgang til en dedikeret scanning af hele historikken for hemmeligheder, så der kan ikke drages nogen konklusion om rotation.
- **Kørselsmiljøer og modeller:** Gennemfør kørslerne med standardmodeller, især tilfældene med allokering i indbygget JavaScript og valg af C# -udbyder; kørsler på macOS og NPU er stadig ikke verificeret. Vurdér nyere Agent Framework-versioner separat.

### Udkast til upstream-rapporter

Disse mulige upstream-rapporter er kun udkast. Bekræft det rette repository, og reproducer funktionsmåden, før du indsender dem.

**Kontekstallokering i indbygget JavaScript**

> **Titel:** Standardchatten med Phi-3.5 forsøger at allokere en stor kontekstcache i den indbyggede løsning
>
> På Windows x64 indlæste Foundry Local JavaScript SDK 2.5.0 `Phi-3.5-mini-instruct-generic-cpu:2`, men `ChatSession.processStreamingRequest()` mislykkedes med at allokere en nøgle-værdi-cache til en kontekst på 131.072 tokens. En outputgrænse gav ikke en verificeret gennemført kørsel. Angiv venligst, hvordan kontekstallokering i den indbyggede løsning begrænses, og om modellens rapporterede kontekstlængde er forventet.

**C# udbyderbevidst modelvalg**

> **Titel:** TensorRT RTX-varianten blev valgt, efter at opsætningen af CUDA-udbyderen mislykkedes
>
> På Windows x64 med Foundry Local C# SDK 2.5.0 mislykkedes overførslen af CUDA-udbyderen, mens andre udbydere blev registreret. Standardopslaget `phi-3.5-mini` valgte en TensorRT RTX-variant, som derefter ikke kunne indlæses, fordi `onnxruntime-genai-cuda.dll` manglede. Angiv venligst, hvordan applikationer bør vælge en brugbar variant efter delvis opsætning af udbydere.

**Dokumentationslink til brugerdefinerede modeller**

> **Titel:** Guiden til kompilering af brugerdefinerede modeller linker til utilgængelige Olive-opskrifter
>
> Guiden til kompilering af brugerdefinerede modeller i Foundry Local linker til et repository med Olive-opskrifter, der returnerede HTTP 404 ved kontrol. Bekræft venligst den aktuelle placering af opskrifterne, og opdatér linket. Workshoppen linker til Olive-dokumentationen som et midlertidigt alternativ.

**Metadata for lydvarighed i JavaScript**

> **Titel:** Præcisér de varighedsmetadata, der returneres ved transskription af lyd i den indbyggede løsning
>
> Ved en kontrol af kun cache på Windows x64 med Foundry Local JavaScript SDK 2.5.0 og `whisper-tiny`returnerede en kort WAV-fil transskriptionstekst uden en observeret lydvarighed. Bekræft venligst, om varighedsmetadata forventes, og dokumentér i så fald, hvordan de hentes. Reproducer med den aktuelle SDK, før du indsender rapporten.

**Udeladelser ved lange Whisper-lydfiler**

> **Titel:** Whisper medium kan udelade det meste af en lydanmodning på 30 sekunder
>
> På Windows x64 med Python SDK 2.5.0 og `openai-whisper-medium-generic-cpu:4`returnerede intervallet på 30–60 sekunder fra workshoppen's `zava-full-project-walkthrough.wav` kun `the` med den engelske indstilling. To separate anmodninger på 15 sekunder for det samme interval returnerede betydeligt mere tale. De uændrede Python- og JavaScript-eksempler udelod også passager i deres fulde output. Undersøg venligst den forventede anmodningslængde, og om denne funktionsmåde er specifik for modelvarianten eller kørselsmiljøet. Dette er et udkast; der blev ikke indsendt noget upstream-problem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->