# Valideringsrapport: SDK- och innehållsuppdatering

## Omfattning och sammanfattning

Den här rapporten omfattar Foundry Local-workshopen med engelska som källspråk, exempel och distributionsresurser. Den dokumenterar genomförda kontroller och områden som inte kunde valideras. Genererade översättningar ingår inte.

- Uppdaterade exemplen för Python, JavaScript och C# SDK-exempel och vägledning på engelska; genererade översättningar redigerades inte.
- På Windows x64 kördes flera Python-exempel med en cachad liten modell. Utvärderingarna med standardmodellen slutförde båda poängkorten med fem testfall i alla tre spåren; de slutliga Python- och JavaScript-svaren vid verktygsanrop var felaktiga trots att verktygsanropen lyckades.
- Python-regressionstester och JavaScript-tester av verktygsanrop baserade på mock-objekt godkändes. Alla tre C# -projekten klarade strikta byggen efter att Agent Framework 1.28.0 valdes för huvudprojektet. Isolerade JavaScript-körningar testade SDK:t, verktygsanrop och en avgränsad Zava-pipeline med en cachad modell.
- macOS, Windows ARM64/NPU, konvertering av anpassade modeller, fullständig täckning av standardmodellen och hela Zava-gränssnittspipelinen är fortfarande overifierade.

## Testmiljö

De observerade livekörningarna använde Windows x64 på en Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 och Python SDK 2.5.0. Python Agent Framework var `1.0.0b261106`, och OpenAI Python SDK var 2.54.0. Det installerade workshopmanifestet tillåter ett versionsintervall; det här är de versioner som faktiskt testades.

Hjulet för Python SDK 2.3.1, som är manifestets minimiversion, deklarerar ljudimporterna som används i Whisper-exemplet. Den här statiska kontrollen visar inte att exemplet körs med den äldre versionen.

JavaScript-kontrollerna använde Node.js 24.24.0 och OpenAI JavaScript SDK 4.104.0. De första körningarna använde Foundry Local JavaScript SDK 1.2.4. Senare cachebaserade kontroller använde SDK 2.5.0 med ONNX Runtime 1.32.0 och ONNX Runtime GenAI 0.20.0, som återställdes separat i sessionsarbetskatalogen. C# -byggkontrollerna använde .NET SDK 10.0.405.

Tidigare livechattester i Python åsidosatte modellaliaset och cachen i minnet för att använda den cachade `qwen2.5-0.5b` CPU-varianten. Exempelfilerna använder fortfarande sina dokumenterade alias som standard. Godkända Whisper-tester använde `whisper-tiny`, inte det standardvärde `whisper-medium`som används i exemplet; senare försök med standardmodellen redovisas nedan.

C# -livekörningarna använde en sessionslokal kopia av huvudprojektet med samma beroenden som workshopprojektet. Kopian använde cachade `qwen2.5-0.5b` - eller `whisper-tiny` CPU-modeller, hoppade över nedladdningar av körningsleverantörer och avbröts i stället för att ladda ned en saknad modell. De validerar inte standardaliasen eller den oförändrade startkonfigurationen.

På den kopian `dotnet run --no-build --project <copy> -- <command>` avslutades `chat`, `rag`, `agent`, `multi`, `toolcall` och `whisper` (med `samples/audio/zava-customer-inquiry.wav` godkändes uttryckligen). Kommandot avbröts vid ogiltig JSON från bedömaren efter sex resultat. Att processen avslutas framgångsrikt visar inte att svarskvaliteten är god. `eval` C

-konsolprogrammet för slutprojektet testades också i en sessionslokal kopia med den cachade lilla modellen, inaktiverade nedladdningar och återförsök samt kortare prompter och tokenbegränsningar. Pipelinen slutfördes, men artikeln trunkerades och innehöll felaktiga påståenden. Kopian byggdes utan SourceLink-metadata eftersom den låg utanför en Git-arbetskopia; det faktiska projektet hade redan klarat ett strikt bygge.# JavaScript-livekörningarna använde isolerade kopior och en lokal kopia av

. För slutprojektet bytte kopiorna ut standardaliaset mot den CPU-modellen, krävde en redan cachad modell, inaktiverade nedladdningar och återförsök samt kortade ned prompter och tokenbegränsningar. Webbkopian använde också en tillfällig loopback-port. Den avgränsade CLI-pipelinen upprepades med SDK 2.5.0. Dessa körningar visar inte beteendet med standardmodellen, den fullständiga återkopplingsslingan eller den övergripande svarskvaliteten. `qwen2.5-0.5b`Inventering

## Inventeringen omfattar spårade filer med engelska som källspråk och identifierar riktade tester, inte heltäckande testtäckning. Datum för senaste incheckning avser den här grenen. Genererade översättningar och översatta bilder är exkluderade.

Sökväg

| Typ | Språk | körmiljö/Beroendefil | Tester | Senaste incheckning | Konfiguration |
|---|---|---|---|---|---|
| `.gitignore` | Olika | N | — | A/Dokumentation | 2026-03-10 |
| `AGENTS.md` | Markdown | text/N | — | A/Dokumentation | 2026-12-13 |
| `CHANGELOG.md` | Markdown | text/N | — | A/Dokumentation | 2026-12-13 |
| `KNOWN-ISSUES.md` | Markdown | text/N | — | A/Dokumentation | 2026-12-13 |
| `LICENSE` | Markdown | text/N | — | A/Dokumentation | 2026-03-06 |
| `README.md` | Markdown | text/N | — | A/Exempel | 2026-12-13 |
| `VALIDATION_REPORT.md` | .NET | Nej/Exempel | — | .NET/Nej | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Exempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/BasicChat.cs` | Exempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/MultiAgent.cs` | Exempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/Program.cs` | Exempel | .NET | `csharp/csharp.csproj` | Nej | 2026-03-11 |
| `csharp/RagPipeline.cs` | Exempel | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/SingleAgent.cs` | Exempel | .NET | `csharp/csharp.csproj` | Riktade | 2026-12-13 |
| `csharp/ToolCalling.cs` | Konfiguration | .NET | `csharp/csharp.csproj` | Nej | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Resurs | Bild | `csharp/csharp.csproj` | N | 2026-12-13 |
| `csharp/csharp.csproj` | A | Resurs | `csharp/csharp.csproj` | Bild | 2026-12-13 |
| `images/custom-model-pipeline.svg` | N | A | — | Resurs/Bild | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | N | A | — | Resurs/Bild | 2026-03-11 |
| `images/part1-architecture.png` | N | A | — | Resurs/Bild | 2026-03-06 |
| `images/part12-architecture.svg` | N | A | — | Resurs/Bild | 2026-03-11 |
| `images/part12-message-types.svg` | N | A | — | Resurs/Bild | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | N | A | — | Resurs/Bild | 2026-03-11 |
| `images/part3-sdk-architecture.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part4-rag-pipeline.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part5-agent-pattern.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part6-feedback-loop.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part6-shared-context.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part7-zava-architecture.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/part9-whisper-architecture.png` | N | A | — | Resurs/Bild | 2026-03-08 |
| `images/tool-calling-flow.svg` | N | A | — | Resurs/Bild | 2026-03-11 |
| `images/tool-calling-sequence.svg` | N | A | — | Exempel/Node.js | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Riktade | Test | `javascript/package.json` | Node.js | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | N | A | `javascript/package.json` | Exempel/Node.js | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Nej | Exempel | `javascript/package.json` | Node.js | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Nej | Exempel | `javascript/package.json` | Node.js | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Riktade | Test | `javascript/package.json` | Node.js | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | N | A | `javascript/package.json` | Exempel/Node.js | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Riktade | Test | `javascript/package.json` | Node.js | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | N | A | — | Exempel/Node.js | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Nej | Exempel | `javascript/package.json` | Node.js | 2026-12-13 |
| `javascript/foundry-local.mjs` | Nej | Konfiguration | `javascript/package.json` | Node.js | 2026-12-13 |
| `javascript/package.json` | Nej | Lab | `javascript/package.json` | Markdown | 2026-12-13 |
| `labs/part1-getting-started.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part10-custom-models.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part11-tool-calling.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part12-zava-ui.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part13-workshop-complete.md` | N | A | — | Lab/Markdown | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | N | A | — | Lab/Markdown | 2026-03-11 |
| `labs/part5-single-agents.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | N | A | — | Lab/Markdown | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | N | A | — | Konfiguration/Node.js | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | N | A | — | Exempel/Python | 2026-12-13 |
| `package.json` | Riktade | Exempel | `package.json` | Python/Nej | 2026-03-06 |
| `python/foundry-local-eval.py` | Exempel | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Exempel | Python | `python/requirements.txt` | Riktade | 2026-12-13 |
| `python/foundry-local-rag.py` | Exempel | Python | `python/requirements.txt` | Riktade | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Exempel | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/foundry-local-whisper.py` | Exempel | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Konfiguration | Python | `python/requirements.txt` | Nej | 2026-12-13 |
| `python/foundry-local.py` | Test | Python | `python/requirements.txt` | N | 2026-12-13 |
| `python/requirements.txt` | A | Test | `python/requirements.txt` | Python | 2026-12-13 |
| `python/tests/test_audio_generator.py` | N | A | `python/requirements.txt` | Test/Python | 2026-12-13 |
| `python/tests/test_eval_judge.py` | N | A | `python/requirements.txt` | Test/Python | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | N | A | `python/requirements.txt` | 2026-12-13/2026-12-13 | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Resurs | Ljud/dokumentation | Se ljudets README | Nej | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skript | Python | Se ljudets README | Avgränsad | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Resurs | Ljud/dokumentation | Se ljudets README | Nej | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Resurs | Ljud/dokumentation | Se ljudets README | Nej | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Resurs | Ljud/dokumentation | Se ljudets README | Nej | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Resurs | Ljud/dokumentation | Se ljudets README | Nej | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Resurs | Ljud/dokumentation | Se ljudets README | Nej | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Resurs | Ljud/dokumentation | Se ljudets README | Nej | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguration | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skript | PowerShell | — | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguration | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguration | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguration | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Avgränsad | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguration | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Avgränsad | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nej | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Gränssnitt | Webbläsare | — | Nej | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Gränssnitt | Webbläsare | — | Nej | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Gränssnitt | Webbläsare | — | Nej | 2026-03-11 |

Ingen `.github/` katalog, CI-arbetsflöde för arkivet, Dependabot-konfiguration, CodeQL-arbetsflöde, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` eller `CONTRIBUTING.md` hittades i utcheckningen. Arkivinställningar och säkerhetsfunktioner på organisationsnivå verifierades inte.

## Mappning från labb till kod

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-övningar | CLI-övningar | CLI-övningar |
| 2–3: SDK och chatt | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Enskild agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Flera agenter | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava-avslutningsprojekt | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Utvärdering | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Anpassade modeller | Labbkommandon och infogade exempel | Labbkommandon och infogade exempel | Labbkommandon och infogade exempel |
| 11: Verktygsanrop | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Webbgränssnitt | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Avslutning | Sammanfattning | Sammanfattning | Sammanfattning |

Del 12 delar filerna under `zava-creative-writer-local/ui/`. Del 9 använder `samples/audio/`. Delarna 1, 10 och 13 har ingen särskild exempelfil på varje språk. De mappade filerna finns; den här kontrollen visar inte att varje kodsnutt kördes.

## Resultat per del och spår

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-version, katalog- och modellinformationskommandon observerades i Windows. Den interaktiva standardkörningen av modellen kontrollerades inte igen. | Samma CLI. | Samma CLI. |
| 2–3: SDK och chatt | SDK-hanteraren, modellinläsningen, den dynamiskt upptäckta slutpunkten och strömmad chatt kördes med den cachade lilla modellen. | En cachebaserad kopia av det inbyggda chatexemplet i SDK 2.5.0 strömmade ett svar. Standardaliaset testades inte i den körningen och svaret innehöll sakfel. | Standardchatexemplet kördes utan problem efter konfiguration av providern. |
| 4: RAG | Exemplet kördes med den cachade lilla modellen. Utdatakvaliteten poängsattes inte systematiskt. | En avgränsad kopia av SDK 2.5.0 kördes med den cachade modellen, men inkluderade installationsdetaljer som saknades i den hämtade kontexten. | Standardexemplet för RAG kördes efter konfiguration av providern; förankringskvaliteten poängsattes inte systematiskt. |
| 5–6: Agenter | Exemplen för enskilda agenter och flera agenter kördes med den cachade lilla modellen. Agent Frameworks fullständiga och strömmade svar observerades; en session med två turer kom ihåg namnet som angavs i den första turen. | Avgränsade kopior av SDK 2.5.0 slutförde anrop för enskilda agenter och flera agenter med den cachade modellen; resultatet från flera agenter var trunkerat. | Standardexemplen för enskilda agenter och flera agenter slutfördes efter konfiguration av providern; utdatakvaliteten poängsattes inte systematiskt. |
| 7: Zava-avslutningsprojekt | Mockade agenttester täcker godkännande och två revisionsomgångar. Hela live-API-pipelinen kördes inte. | En avgränsad CLI-kopia med den cachade modellen slutförde research, produktsökning, skrivning och redigering med SDK 2.5.0. Standardinställningar och revideringar testades inte. | En avgränsad konsolkopia med den cachade modellen slutförde pipelinen. Artikeln var trunkerad och innehöll felaktigheter; standardinställningar och revideringar är fortfarande overifierade. |
| 8: Utvärdering | Standardmodellen slutförde båda poängkorten med fem fall. En tidigare körning med den lilla modellen avbröts efter sju resultat på grund av ogiltig bedömarutdata. | Standardmodellen slutförde båda poängkorten med fem fall. En tidigare avgränsad körning med den lilla modellen avbröts efter ett resultat på grund av ogiltig bedömarutdata. | När konfigurationen av providern hade slutförts utan problem slutförde standardmodellen båda poängkorten med fem fall. En tidigare körning med den cachade modellen avbröts efter sex resultat på grund av ogiltig bedömarutdata. |
| 9: Whisper | Standard- `whisper-medium` exemplet returnerade text för alla sex WAV-filer med segmentering, men den långa transkriptionen innehöll utelämningar. Transkriptionens fullständiga korrekthet bedömdes inte. | Standard- `whisper-medium` exemplet returnerade text för alla sex WAV-filer med segmentering, men den långa transkriptionen innehöll utelämningar. Transkriptionens fullständiga korrekthet bedömdes inte. | En CPU-vald `whisper-medium` valideringskopia transkriberade alla sex filer i jämförelsen nedan. Standardvarianten för CUDA lästes in, men transkriberingen misslyckades för den första filen eftersom körningsberoenden saknades. |
| 10: Anpassade modeller | Konvertering, registrering och inferens av Qwen3 kördes inte. | Inferens med anpassad modell kördes inte. | Inferens med anpassad modell kördes inte. |
| 11: Verktygsanrop | Den cachade modellen begärde `get_weather`; det slutliga svaret påstod felaktigt att ett fel hade uppstått. | Mockbaserade tester täcker konversationen med verktygsresultatet och ett direkt svar. En körning med SDK 2.5.0 och den cachade modellen begärde `get_weather`, men det slutliga svaret påstod felaktigt att ett fel hade uppstått. | Valideringskopian begärde `get_weather`, men det slutliga svaret påstod felaktigt att ett fel hade uppstått. |
| 12: Webbgränssnitt | En standardkörning av FastAPI strömmade giltig NDJSON och text från skribenten i Edge, men nådde inte redigeraren inom tio minuter. | En standardkörning av webbappen strömmade giltig NDJSON och text från skribenten i Edge, men nådde inte redigeraren inom tio minuter. | En standardkörning av webbappen strömmade giltig NDJSON i Edge och nådde en revidering som redigeraren begärde. Nästa svar från redigeraren var ogiltigt och gränssnittet visade ett fel; alla märken förblev ändå `done`. En lyckad slutförning är inte verifierad. |

Del 13 och det återstående oförändrade workshopinnehållet ingick inte i den här riktade uppdateringsgranskningen. Statusen ”kördes inte” är inte ett godkänt resultat.

### Ytterligare kontroller med standardmodellen

Dessa kontroller kördes på Windows x64 med nedladdning av modeller och körningsprovidrar aktiverad. De fastställer inte resultat på andra plattformar eller med annan maskinvara.

| Område | Observerat resultat |
|---|---|
| Python-chatt och RAG | De dokumenterade `phi-3.5-mini` chatt- och RAG-exemplen genererade svar. Omdirigerad chattutdata misslyckades till en början på grund av Windows-konsolens teckenkodning; när `PYTHONUTF8=1` angavs kunde chatten slutföras. RAG-svarens kvalitet bedömdes inte systematiskt. |
| Python-verktygsanrop | Standard- `qwen2.5-0.5b` exemplet begärde väderverktyget men gav ett felaktigt slutsvar. En lokal kopia av sessionen, där endast prompten ändrats, begärde befolkningsverktyget och returnerade 8,8 miljoner. Omdirigerad utdata krävde UTF-8. |
| Python-verktygsanrop / Qwen3 | Kopior i minnet som använde `qwen3-0.6b` begärde väder- och befolkningsverktygen för respektive prompt. Båda returnerade först tomma slutsvar. En senare väderkörning med det uppdaterade exemplet visade verktygsresultatet och avslutades med ett uttryckligt fel om tomt svar. |
| Python-verktygsanrop / Phi-4-mini | En kopia i minnet med `phi-4-mini` modellen nedladdad och inläst returnerade dock en textbaserad JSON-funktionsbegäran som direkt svar i stället för ett strukturerat verktygsanrop. Verktyget kördes inte. |
| Python-agent och FastAPI | De första försöken med standardinställningarna misslyckades efter transportfel i katalogen och rapporterade att den valda modellen inte hittades. Detta är inget belägg för att aliasen inte finns. Vid ett senare FastAPI-försök lästes standardmodellen in och det gemensamma gränssnittet visades i headless Edge. Artikelbegäran returnerade HTTP 200 och 789 giltiga NDJSON-poster, inklusive strömmande skribenttext; märkena för researcher och marketing nådde `done`, medan writer stannade på `running` och editor på `waiting`. Begäran slutfördes inte inom tio minuter, så utvärderarens återkopplingsloop verifierades inte. |
| Python Whisper | Den första körningen med standardinställningarna `whisper-medium` misslyckades efter transportfel i katalogen. Ett senare skyddat omförsök laddade ned modellen, returnerade text för alla sex WAV-filer och avslutades utan fel; den längsta filen delades upp i nio segment, men utdata utelämnade betydande avsnitt. Transkriptionens fullständiga korrekthet bedömdes inte. |
| Python-utvärdering | Efter att en första körning stoppats på grund av minnesbrist slutförde en skyddad körning av standardmodellen `phi-3.5-mini` för CPU båda poängkorten med fem fall. Baslinjens sammanlagda poäng var 0.95 och den specialiserade 0.97; modellbedömaren gav alla tio svar betyget 5/av 5. Dessa automatiska poäng fastställer inte svarens kvalitet. |
| JavaScript-chatt | Standardmodellen `phi-3.5-mini` laddades ned och lästes in, men den inbyggda genereringen misslyckades när en nyckel-värde-cache skulle allokeras för modellens kontext på 131 072 token. Ett omförsök med en lägre utmatningsgräns gav ett svar, men stoppades innan det bekräftats att körningen avslutats när samtidiga kontroller nästan förbrukade det tillgängliga minnet. Ytterligare ett skyddat omförsök stoppades när det lediga minnet sjönk under säkerhetsgränsen. Det är inte verifierat att gränsen löser problemet. |
| JavaScript-utvärdering | Standardmodellen `phi-3.5-mini` slutförde båda poängkorten med fem fall. Baslinjens sammanlagda poäng var 0.95 och den specialiserade 0.97; modellbedömaren gav alla tio svar betyget 5/av 5. Dessa automatiska poäng fastställer inte svarens kvalitet. |
| JavaScript-verktygsanrop | Standardexemplet `qwen2.5-0.5b` begärde väderverktyget och visade dess simulerade resultat, men det slutliga svaret påstod felaktigt att ett fel hade inträffat. |
| JavaScript-verktygsanrop / Qwen3 | En isolerad kopia där endast aliaset ändrats till `qwen3-0.6b` begärde väderverktyget och visade resultatet, och avslutades sedan med det nya uttryckliga felet för tomt svar. |
| JavaScript-verktygsanrop / Phi-4-mini | En isolerad kopia där endast aliaset ändrats till `phi-4-mini` stoppades när nedladdningen av modellen inte blev klar inom åtta minuter. Verktygsanrop testades inte. |
| JavaScript Whisper | Standardexemplet använde `openai-whisper-medium-generic-cpu:4`, returnerade text för alla sex WAV-filer och avslutades utan fel. Den längsta inspelningen delades upp i nio segment; utdata innehöll utelämnanden och transkriptionens fullständiga korrekthet bedömdes inte. |
| JavaScript-webb | Standardserverdelen misslyckades först efter transportfel i katalogen; ett omförsök läste in standardmodellen för CPU och visade det gemensamma gränssnittet i headless Edge. Artikelbegäran returnerade HTTP 200 och 724 giltiga NDJSON-poster, inklusive strömmande skribenttext; märkena för researcher och marketing nådde `done`, medan writer stannade på `running` och editor på `waiting`. Begäran slutfördes inte inom tio minuter, så utvärderarens återkopplingsloop verifierades inte. |
| C# chatt, RAG och agenter | Den första konfigurationen av chatten misslyckades när SDK:t valde en TensorRT RTX-modell efter ett misslyckat försök att ladda ned CUDA-providern. Efter att providerkonfigurationen slutförts utan fel kördes de oförändrade `chat`, `rag`, `agent` - och `multi` -kommandona klart med `phi-3.5-mini-instruct-trtrtx-gpu:2`. Utdatakvaliteten poängsattes inte systematiskt. |
| C# webb | En första körning valde en TensorRT RTX-variant efter ett misslyckat försök att ladda ned CUDA-providern; modellinläsningen misslyckades eftersom CUDA-biblioteket saknades. Ett senare omförsök slutförde providerkonfigurationen och visade gränssnittet i headless Edge. Artikelbegäran returnerade HTTP 200 och 3 016 giltiga NDJSON-poster. Editorn begärde en revidering, vilket ledde till att research och skrivande kördes igen, men nästa editorsvar var ogiltigt och gränssnittet visade ett fel medan alla fyra märken förblev `done`. |
| C# verktygsanrop | Vid en senare körning rapporterades konfigurationen av körningsprovidern som lyckad och standardmodellen `qwen2.5-0.5b` laddades ned, men den valda OpenVINO NPU-varianten kunde inte läsas in eftersom en experimentell ONNX Runtime-funktion saknades. Verktygsanropet och det slutliga svaret nåddes inte. |
| C# utvärdering | Efter att konfigurationen av körningsprovidern rapporterats som lyckad slutförde standardmodellen `phi-3.5-mini-instruct-trtrtx-gpu:2` båda poängkorten med fem fall. Baslinjens sammanlagda poäng var 0.93 och den specialiserade 0.94; modellbedömaren gav alla tio svar betyget 5/av 5. Dessa automatiska poäng fastställer inte svarens kvalitet. |
| C# Whisper | Nedladdningen och inläsningen av standardmodellen `whisper-medium` lyckades efter providerkonfigurationen. Transkriberingen misslyckades för den första WAV-filen: körningsmiljön rapporterade att `openai-whisper-medium-cuda-gpu:3` saknades och ett fel i cuDNN-grafen för Flash Attention. `nvrtc64_120_0.dll` saknades och ett fel i cuDNN-grafen för Flash Attention. |
| Del 10-byggare | `onnxruntime-genai` 0.20.0 installerades, men hjälpen för byggaren misslyckades eftersom `onnx_ir` saknades. Installationen av byggarens förutsättningar från den konfigurerade paketkällan stötte på TLS-timeouter och en avvikelse i paketintegriteten. Ett efterföljande omförsök misslyckades åter med integritetskontrollen; den kringgicks inte. Hugging Face-modellkonfigurationen gick att nå, men konvertering, cacheregistrering och inferens kördes inte. |

### Uppföljning av långt ljud i del 9

De ursprungliga Python- och JavaScript-körningarna med standardinställningarna utelämnade båda betydande avsnitt från `zava-full-project-walkthrough.wav` trots att de skrev ut den sista meningen. En separat, tidsbegränsad kontroll med Python SDK 2.5.0 använde samma `openai-whisper-medium-generic-cpu:4` modellvariant och engelska alternativ för inspelningens segment på 30–60 sekunder. Den returnerade endast `the`. När samma intervall delades upp i två begäranden på 15 sekunder återgavs mycket mer av formuleringarna i generatorns referenstext. Detta enda segment fastställde inte en tillförlitlig segmentlängd.

Innan en efterföljande A/B-körning definierade jämförelsen **ordnad ordträff** som den längsta gemensamma delsekvensen av ordtoken med gemener och ASCII-alfanumeriska tecken, dividerad med antalet referenstoken i `samples/audio/generate_samples.py`. Detta bortser från skiftläge och skiljetecken men normaliserar inte tal som uttalas eller produktnamn; måttet avser överlappning mellan ord, inte betydelse eller faktamässig korrekthet. En ändring till 15 sekunder krävde en förbättring på minst 0.05 i det oviktade medelvärdet för de sex filerna i varje slutfört spår, utan att någon fil minskade med mer än 0.02. Det här är praktiska kontroller, inte statistiska garantier.

Sessionslokala kopior av Python-, JavaScript- och C# -exemplen bearbetade de sex inkluderade WAV-filerna på Windows x64 med SDK 2.5.0, engelska och `openai-whisper-medium-generic-cpu:4`, en gång med segment på 30 sekunder och en gång med segment på 15 sekunder. Kopiorna använde en sessionslokal modellcache; C# valde uttryckligen CPU-varianten och hoppade över nedladdningar av providers. C:s batch med 15-sekunderssegment nådde den sista filen innan femminutersgränsen stoppade den; den filen slutfördes separat i en ny session med samma modell och segmentlängd. Avrundade träffpoäng var identiska för de tre spåren:

| Inspelning | 30 sekunder | 15 sekunder |
|---|---:|---:|
| Kundförfrågan | 1.000 | 1.000 |
| Genomgång av hela projektet | 0.717 | 0.752 |
| Produktrecension | 0.926 | 0.543 |
| Projektplanering | 0.876 | 0.570 |
| Supportsamtal | 0.988 | 0.988 |
| Förberedelser inför workshop | 0.940 | 0.933 |
| **Oviktat medelvärde** | **0.908** | **0.798** |

De kortare segmenten förbättrade poängen för den långa filen men sänkte den betydligt för två andra, så den förhandsbestämda kontrollen underkändes och exemplen behåller 30-sekunderssegment. Detta är enstaka körningar per inställning på en enda CPU-variant, där C:s# sista fil kördes separat; de bevisar inte generell likvärdighet, korrekthet eller orsaken till utelämnandena. Granska fullständiga transkriptioner mot inspelningarna.

### Jämförelse av upprepningar i del 8

Ytterligare en utvärdering med den oförändrade standardmodellen kördes sekventiellt i varje spår på samma Windows x64-dator, med samma datauppsättning, promptvarianter, SDK-versioner och modellvarianter som i de slutförda körningarna ovan. Python och JavaScript använde `Phi-3.5-mini-instruct-generic-cpu:2`; C# använde `phi-3.5-mini-instruct-trtrtx-gpu:2`. Alla tre upprepningarna slutfördes.

Före upprepningarna fastställde denna kontroll praktiska toleransgränser för de visade, avrundade poängen: en absolut skillnad på högst 0.05 för sammanlagda poäng, 0.10 för varje regelpoäng och en poäng för varje domarpoäng på skalan 1–5. Gränsen för sammanlagda poäng är en kontroll på fem procentenheter; regelgränsen tillåter en liten förändring i den diskreta täckningen av nyckelord, och domargränsen medger ett steg på ordinalskalan. Detta är jämförelseval, inte statistiskt fastställda gränser eller kvalitetsgarantier.

| Spår | Sammanlagd baslinjepoäng: första → upprepning | Specialiserad sammanlagd poäng: första → upprepning | Jämförelse per fall |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Alla tio regelpoäng, domarpoäng, nyckelordsandelar och längd/kontroller av förbjudna termer var oförändrade. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Alla tio regelpoäng, domarpoäng, nyckelordsandelar och längd/kontroller av förbjudna termer var oförändrade. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sju av tio regelpoäng ändrades; tre överskred toleransen på 0.10 per fall. Alla tio domarpoäng förblev 5/av 5 och längdkontrollerna var oförändrade. En kontroll av förbjudna termer ändrades från underkänd till godkänd. |

För C#ändrades följande regelpoäng: baslinjefall 2: 0.87 → 1.00, 3: 0.93 → 0.87 och 4: 0.87 → 1.00; specialiserade fall 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 och 4: 0.67 → 0.93. Ändringen av kontrollen för förbjudna termer inträffade i specialiserat fall 4. Alla förändringar av sammanlagda poäng låg inom gränsen 0.05; C:s# variation på fallnivå överskred gränsen för regelpoäng trots det sammanlagda resultatet. Exemplen fastställer ingen övergripande gräns för godkänt per fall.

Detta är observationer från två körningar per spår, inte bevis för generell reproducerbarhet eller faktamässig korrekthet. Identiska visade poäng fastställer inte att modellsvaren var identiska.

## Kontroller och begränsningar

| Kontroll | Resultat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Femton riktade Python-tester godkändes, bland annat tester för utdata av verktygsresultat och hantering av tomma svar, felhantering i ljudgeneratorn, parsning av domarutdata, segmentering av långa WAV-filer, rensning av skribentströmmen och inramning av ändringar i orkestreraren. |
| Regressionstester för capstone-redigeraren | Två Python-tester, två JavaScript-tester och en C# -testmiljö täcker godkända, reviderade och felaktigt formaterade redigeringsbeslut. Python- och JavaScript-testerna täcker även felhändelser i det inledande flödet och vid revidering. Båda C# -capstoneprojekten byggdes med varningar som fel. |
| Regressionstester för WAV-segmentering | Nio konfigurerade tester för flera spår godkändes, bland annat kontroller av de sex inkluderade WAV-filernas huvuden, kanoniska och utfyllda segment, PCM-bevarande byte för byte och avvisning av felaktiga indata i JavaScript och C#. Den JavaScript-specifika körningen godkände fyra tester och hoppade över fem tester för flera spår när testmiljöerna inte var konfigurerade. |
| Python-kompilering | Alla 20 spårade Python-filer med engelska källtexter kompilerades med isolerade, korta utdatasökvägar. |
| Röktest av Python-webben | Med simulerade agenter returnerade en FastAPI-testklient de matchande gemensamma gränssnittsfilerna och 30 giltiga NDJSON-poster för en artikelbegäran med två revideringar. Testet använde inte en aktiv modell eller webbläsare. |
| `node --test` för verktygsanrops- och utvärderingstesterna | Fem tester godkändes mot en isolerad installation av SDK 2.5.0, inklusive det tillagda regressionstestet för tomma svar; API-svaren var simulerade. |
| JavaScript-kontroller av beroenden | Tillfälliga installationer av båda JavaScript-manifesten löste SDK 2.5.0 och deras deklarerade beroendekrav. Förfrågningar om säkerhetsråd för båda lösta beroendegraferna rapporterade inga fynd; det är okänt om källorna för säkerhetsråd är fullständiga. Inga låsfiler skapades i kodförrådet. |
| `node --check` | Alla 18 JavaScript-filer klarade syntaxkontrollerna. Efter att den matchande inbyggda nyttolasten återställts i en tillfällig miljö startade en isolerad SDK-kontroll och utvalda körningar med cachade modeller utan problem. |
| Röktest av JavaScript-webben | En isolerad kopia startade med `node --no-warnings server.mjs` och en cachad modell. En tidsbegränsad `POST /api/article` returnerade 200 med pipeline- och partiella skribenthändelser. Efter sökvägskorrigeringen returnerade `GET /` och `GET /app.js` 200 och matchade de gemensamma gränssnittsfilerna; POST-begäran upprepades inte. |
| `dotnet build -warnaserror` | Båda capstoneprojekten återställdes och byggdes efter en uppdatering av byggberoendena. Huvudprojektet återställdes och byggdes med Agent Framework 1.28.0 och OpenAI 2.15.0. Version 1.29.0 hade valts som den senaste stabila versionen men gick inte att hämta från den konfigurerade källan (`NU1102`); dess körningsbeteende verifierades inte. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Kommandot rapporterade inga sårbara paket med de aktuella källorna. Detta fastställer inte att källorna innehåller en fullständig rådgivningsdatabas. |
| Kompatibilitetsbygge av huvudprojektet | En sessionslokal kopia byggdes med katalogen från del 2, konversationssnutten från del 5 och rubriksnutten från del 6, med Agent Framework 1.28.0. En separat testkörning klarade 12 testfall för domartolkaren mot den här kopian. |
| C# kontroll utan RID | På Windows x64 byggdes en sessionslokal projektkopia där egenskapen `RuntimeIdentifier` tagits bort, med varningar behandlade som fel. Därefter kördes chatt med den cachade modellen och SDK 2.5.0; ARM64 och macOS är fortfarande overifierade. |
| Ruff | Python-exemplen, testerna, ljudgeneratorn och capstone-API:t klarade `ruff check` efter att nio problem hade åtgärdats. |
| Dokumentation | En kontroll av lokala länkar i Markdown och HTML, bildreferenser och lokala ankare hittade inga fel bland 136 referenser. Efter att plattformslänken åtgärdats svarade 58 offentliga URL:er och deras refererade ankare korrekt. Nio lokala exempel, tre XML-namnrymdsidentifierare och en URL till en pakettjänst undantogs. Kontrollen omfattar inte alla Markdown-länkformat och kör inte alla kodsnuttar. |
| Bild- och ljudresurser | Alla 18 spårade bilder kunde tolkas som SVG eller klarade PNG-kontrollerna av CRC och bildström. Alla sex spårade WAV-filer hade läsbara huvuden. En tillfällig körning på Windows genererade sex WAV-filer med pyttsx3 2.99; det uppdaterade skriptet genererade och kontrollerade separat en kort WAV-fil och hoppade korrekt över den vid en andra körning. |
| Mermaid CLI | En tillfällig installation av rotmanifestet med skript inaktiverade återgav ett litet testdiagram som SVG med en befintlig lokal Edge-webbläsare. Förvaret har inga spårade `.mmd` källfiler. |
| Genererade resurser | Inga översatta filer, modellresurser eller genererade ljudfiler ingick i uppdateringscommittarna. |
| NPU-valideringsskript | `tests/validate-npu-workaround.tests.ps1` klarade simulerade lyckade och misslyckade fall i Windows PowerShell och PowerShell 7. På Windows x64 stoppades den faktiska förkontrollen vid `NU1102` innan några exempel kördes; NPU-körning har inte kunnat bekräftas. |

Den första Python Whisper-begäran utan uppdelning trunkerade en inspelning på 34,9 sekunder. Med uppdelning nådde en inspelning på 251,8 sekunder sin sista mening. Alla tre spåren returnerade text för samtliga sex medföljande inspelningar med hjälp av valideringskopior som enbart använde cache. `whisper-tiny` Detta är belägg för förbättrad täckning, inte ett fullständigt test av transkriptionskvalitet eller paritet mellan språk. JavaScript och C# hittar nu RIFF-format- och datadelar; Python använder standard `wave` tolkaren.

För kontrollerna av de sex filerna användes kommandona `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` och `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopiorna använde den medföljande WAV-katalogen och den cachade CPU-modellen, och vägrade ladda ned modeller; de testade inte standard `whisper-medium` konfigurationen. Den fullständiga testupptäckten för JavaScript blockerades av saknade beroenden i utcheckningen för två andra tester; de riktade WAV- och redigeringstesterna klarade.

Utvärderingsexemplen godtar nu ett naket JSON-poängtal eller ett poängtal som uttryckligen kan identifieras i text som inte är JSON, och rapporterar när resonemang saknas. Andra ogiltiga domarsvar stoppar körningen i stället för att generera ett standardpoängtal. De granskade labbarna följer den befintliga workshopstrukturen och lägger till riktade förklaringar och förbehåll, men hela checklistan för nybörjarvänligt skrivande – inklusive gradvis introducerade kodexempel och introduktioner till avsnitt – uppfylls inte konsekvent. Ytterligare pedagogisk granskning behövs innan fullständig stilöverensstämmelse kan hävdas.

## Status för ärenden och pull-begäranden

Den skrivskyddade förfrågan den 2026-12-13 returnerade tre öppna ärenden, inga öppna pull-begäranden och inga ärenden som stängts under de föregående 90 dagarna. Inget av de tre öppna ärendena hade etiketter eller tilldelade personer; #7 hade inte haft någon aktivitet på mer än 60 dagar. Rekommendationerna nedan innebär inga GitHub-åtgärder.

| Ärende | Del / språk | Kategori | Allvarlighetsgrad | Status | Dubblett / uppströms | Rekommenderad åtgärd |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API-ändring | Hög | Bekräftat mot `origin/main`: det rapporterade 0.x-beroendet och importerna finns kvar. Uppdateringsgrenen migrerar exemplen. | — | Granska migreringen innan ni beslutar om ärendet ska stängas. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installation / Windows ARM64 | Hårdvara / installationsprogram | Hög | Det ursprungliga installationsfelet kunde inte återskapas på ARM64. Den rapporterade versionsresursen returnerade HTTP 200 vid en HEAD-begäran. | Relaterat till #30; underliggande likvärdighet har inte bekräftats. | Be om ett nytt ARM64-installationsresultat innan ni fattar beslut. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installation / Windows x64 | Installationsprogram | Hög | Den ursprungliga skärmbilden visar en 404. Den rapporterade versionsresursen returnerade HTTP 200 vid en HEAD-begäran; en ny installation genomfördes inte. | Relaterat till #29; arkitekturen skiljer sig åt. | Be om ett nytt x64-installationsresultat innan ni fattar beslut. |

| Pull-begäran | Titel | Typ | CI | Konflikter | Risk | Rekommenderad åtgärd |
|---|---|---|---|---|---|---|
| — | Inga öppna pull-begäranden returnerades | — | — | — | — | Ingen åtgärd. |

Inga etiketter, kommentarer, stängningar eller sammanslagningar gjordes. Ärendestatusarna ovan är en ögonblicksbild, inte en uttömmande reproduktion.

## Innehålls- och valideringsresultat

| ID | Område | Resultat | Kategori | Allvarlighetsgrad | Beslut / belägg | Länkat ärende |
|---|---|---|---|---|---|---|
| C1 | Del 8 / alla spår | Domarsvaret kunde få Python att krascha eller tyst generera ett standardpoängtal. | Trasigt exempel | Medel | Tolkningen åtgärdades och riktade Python- och JavaScript-tester lades till. Körningar med standardmodellen och en upprepning slutförde båda poängkorten i alla tre spår; tidigare körningar med små modeller stoppades vid ogiltiga domarsvar. C# visade variation på enskilda fall vid upprepningen; bredare reproducerbarhet är fortfarande overifierad. | — |
| C2 | Del 10 | Den länkade Olive-receptförvaret returnerade HTTP 404. | Trasig länk | Låg | Länken ersattes med tillgänglig Olive-dokumentation; den aktuella Microsoft Learn-guiden länkar fortfarande till det otillgängliga förvaret. En rapport till uppströmsprojektet är ett förslag, inte inskickad. | — |
| C3 | NPU-valideringsskript | Skriptet använde en hårdkodad lokal sökväg till utcheckningen och bekräftade historiska enhets-, versions- och körningsresultat. | Skript | Medel | Sökvägarna och rapporteringen åtgärdades, en förkontroll av bygget lades till och loggindikatorer märktes som ofullständiga belägg. Den faktiska NPU-körningen är fortfarande blockerad. | — |
| C4 | C# / huvudprojekt | Agent Framework 1.29.0 var inte tillgängligt från den konfigurerade paketkällan. | Tillgänglighet för beroenden | Hög | Den stabila versionen 1.28.0 valdes; det faktiska projektet återställdes och byggdes, och en kopia med cachad modell testade Agent Framework-anropen för både fullständiga svar och strömning. Senare versioner och körningar med standardmodellen är fortfarande overifierade. | — |
| C5 | JavaScript / alla exempel och capstone | SDK-installationer med skript inaktiverade saknade hela sina inbyggda körningskomponenter. | Miljö / SDK-installation | Hög | Motsvarande inbyggda komponenter återställdes separat i en tillfällig miljö; uppstart med SDK 2.5.0 och utvalda körningar med cachad modell lyckades. Standardinstallationen och de återstående exemplen är fortfarande overifierade. | — |
| C6 | Installation / Windows | 404-fel rapporterades för installationsprogrammen för ARM64 och x64. | Modell / körningsmiljöinstallation | Hög | Båda historiska resurs-URL:erna returnerade HTTP 200 vid HEAD; paketinstallationen och körningen på ARM64 testades inte på nytt. | #29, #30 |
| C7 | Del 12 / JavaScript | Webbservern löste upp den delade användargränssnittssökvägen under `src` i stället för capstone-roten, så begäranden om statiska resurser returnerade 404. | Trasig app | Medel | Den relativa sökvägen till användargränssnittet korrigerades; en isolerad server returnerade matchande HTML- och JavaScript-filer. | — |
| C8 | Del 9 / ljudgenerator | Skriptet rapporterade att körningen slutförts utan fel även när en WAV-fil saknades eller var tom. | Trasigt skript | Medel | Ett fel utlöses nu om utdata saknas eller är tomma, motorn stoppas vid fel och riktade tester har lagts till. | — |
| C9 | Del 9 / JavaScript | En kort transkribering returnerade läsbar text men ingen ljudlängd rapporterades med SDK 1.2.4 och 2.5.0. | SDK / API-beteende | Låg | Jämför längdmetadata med det aktuella SDK-kontraktet innan en rapport till uppströmsprojektet övervägs. | — |
| C10 | Del 7 och 12 / Python | Revisionsmeddelanden var tupler och de slutliga utvärderingsarrayerna saknade radavslut, vilket bröt NDJSON-inramningen; dessutom utelämnades sluthändelserna för den sista revisionen. | Trasig app | Medel | Inramningen och slutstatushändelserna åtgärdades; riktade tester omfattar godkännande, två revisioner och det simulerade HTTP-svaret. En livekörning strömmade giltig NDJSON men nådde inte redigeraren inom tio minuter. | — |
| C11 | Del 7 och 12 / alla spår | Ogiltiga utdata från redigeraren behandlades som godkännande, vilket gjorde att en ogranskad artikel kunde visas som godkänd. | Trasig app | Hög | Ogiltiga eller oigenkända beslut avvisas i Python, JavaScript och båda C# applikationerna; webbservrarna returnerar ett fel. Riktade offline-tester omfattar varje spår. | — |
| C12 | Del 9 / JavaScript och C# | Uppdelarna antog ett WAV-huvud på 44 byte, men ljuddata i alla sex medföljande inspelningar börjar vid byte 46. | Trasigt exempel | Medel | RIFF-delar tolkas nu och PCM-bildrutor bevaras; tester mellan spåren jämför deldata byte för byte, och valideringskopior med cachad modell transkriberade alla sex filer. | — |
| C13 | Inbyggd JavaScript-chatt | Standard `phi-3.5-mini` generering misslyckades med att allokera kontextcachen på Windows x64. | SDK / modellbeteende | Hög | Felsökningsvägledning lades till; en lägre utmatningsgräns visade inte att en säker standardkörning kunde slutföras. Återskapa och undersök kontextallokeringen innan en rapport till uppströmsprojektet skickas. | — |
| C14 | C# / körningsleverantörer | Val av leverantör och modell ledde till inferensfel. | SDK / val av leverantör | Hög | Standardchatt och uppstart av webben misslyckades först efter att konfigurationen av CUDA-leverantören misslyckats och en TensorRT RTX-modell valts; en senare utvärderingskörning lyckades efter leverantörskonfigurationen. OpenVINO NPU-varianten för verktygsanrop misslyckades eftersom en experimentell körningsfunktion saknades. Standardversionen av CUDA Whisper misslyckades under inferensen på grund av saknad NVRTC och ett cuDNN-fel. En isolerad nedladdning av CPU-varianten misslyckades i samtliga åtta kandidatområden, så ingen reservlösning lades till. | — |
| C15 | Del 11 / alla spår | Labben instruerade deltagarna att jämföra svaret med verktygsresultaten, men exemplen visade inte de returnerade resultaten. | Exempelutdata | Medel | Varje simulerat verktygsresultat skrivs ut före det slutliga svaret i alla tre spår. Regressionstesterna av utdata för Python och JavaScript klarade, standardkörningen i Python visade resultatet och C# klarade ett strikt bygge; C# liveutdata är fortfarande overifierade. | — |
| C16 | Del 11 / alla spår | En modell kan returnera tom svarstext efter ett verktygsanrop, samtidigt som exemplen rapporterade att processen lyckats eller inte visade något användbart svar. | Felhantering i exempel | Medel | Tomma direkta svar eller svar efter verktygsanrop rapporteras nu som fel. Riktade Python- och JavaScript-tester omfattar båda vägarna, och livekontroller med Qwen3 testade felet efter verktygsanrop i båda spåren. C# klarade ett strikt bygge, men dess liveväg för svar är fortfarande overifierad. | — |
| C17 | Del 12 / delat användargränssnitt | Efter ett redigeringsfel under en C# revision visade användargränssnittet felet, men alla fyra agentbrickor visade fortfarande `done`. | Statusrapportering | Medel | Händelser för start av forskaren lades till vid revision i alla spår, och händelser för start av redigeraren lades till i C# och JavaScripts revisionsflöden. En deterministisk JavaScript-ström med revision följd av fel i Edge visade felet och lämnade redigerarbrickan `running`, inte `error`. Felhanteringstillståndet i det delade användargränssnittet och en godkänd webbläsarregressionstestning återstår. | — |
| C18 | Del 9 / långt ljud | Standardtranskriptionerna i Python och JavaScript utelämnade betydande avsnitt trots att de nådde den sista meningen. | Modell / SDK-beteende | Hög | En CPU-jämförelse av sex filer i tre spår visade att 15-sekunderssegment förbättrade poängen för en lång fil men försämrade poängen för två andra avsevärt. 30-sekunderssegment behölls och vägledning för deltagarna lades till; orsaken, en tillförlitlig strategi för segmentering och bredare paritet är fortfarande overifierade. | — |

Historiska kända problem 1–3 och 5 länkar till rapporter hos uppströmsprojektet som stängts som slutförda; dessa stängningar bevisar inte att det aktuella SDK:t validerades på Snapdragon-maskinvara. Det aktuella SDK-paketet 2.5.0 innehåller `net8.0`, `net9.0` och `netstandard2.0` sammansättningar. JavaScript Whisper-problemet är fortfarande overifierat och har ingen bekräftad matchande ärendelänk.

## Säkerhetsgranskning

En begränsad, riktad granskning av uppdateringen och relevanta gränser i förvaret genomfördes privat. Den fastställde inte att det fanns ett exploaterbart problem specifikt för uppdateringen. En regex-genomsökning av grenens commit-patchar gav inga träffar för de testade mönstren för privata nycklar, token och anslutningssträngar; binärt innehåll och oigenkända format för hemligheter omfattades inte. En tidigare historikkontroll omfattade 1 654 textblobbar men hoppade över 611 binärblobbar och två blobbar som var större än 2 MiB. Ingen av kontrollerna ersätter en särskild genomsökning av hela historiken efter hemligheter.

Förfrågningar till GitHub Advisory Database omfattade 359 unika versioner från den lokala Python-valideringsmiljön samt de cachade beroendegraferna för npm och NuGet. Resultaten har sparats privat för underhållarnas granskning. Dessa är ögonblicksbilder av lösta versioner, inte en granskning av alla versioner som manifesten tillåter eller av alla plattformsspecifika beroenden. Det gick inte att fastställa förvarets säkerhetsinställningar.

## Referenser

- [Referens för Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Migreringsguide för Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Vägledning för inbyggt ljud i Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Guide till kompilering av anpassade modeller i Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI-modellbyggare](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Rekommenderade nästa steg

1. Validera huvudprojektet i C# projektets standardmodeller och överväg nyare versioner av Agent Framework efter att ha granskat versionsinformationen.
2. Kör varje exempel med standardmodellen och alla Zava-backends på Windows och macOS, inklusive strömning, revideringar, utvärdering, transkribering och kvaliteten på verktygsanropsresultat. Dokumentera modellvarianten och maskinvaran.
3. Validera konverterings- och registreringsflödet för Qwen3 från början till slut, eller ersätt det med ett verifierat aktuellt tillvägagångssätt.
4. Kontrollera på nytt historiska kända problem på relevant maskinvara. Slutför de separata arbetsflödena för problem, pull requests och privat säkerhetsarbete innan ni hävdar att validering av hela kodarkivet har genomförts.
5. Lägg till ett modellfritt arbetsflöde för pull requests på Windows och macOS som återställer beroenden, kompilerar och lintar Python, kör de riktade Python- och JavaScript-testerna, kontrollerar JavaScript-syntaxen och bygger alla tre C# -projekten. Lägg till ett C# röktest.

## Åtgärdslista för underhållare

- **Pull requests:** Den tidigare ögonblicksbilden visade inga öppna pull requests. Uppdateringen är nu öppen som #31; granska de angivna valideringsbristerna innan den slås samman.
- **Problem:** Be rapportörerna för #29 och #30 att försöka installera igen. Granska migreringen för #7 innan ni beslutar om den ska stängas. Inget förslag om stängning eller sammanslagning görs utan bekräftelse från en underhållare.
- **Uppströms:** Microsoft Learn-guiden för anpassade modeller länkar till ett otillgängligt Olive-receptarkiv. Rapportera den dokumentationslänken uppströms efter att ha bekräftat lämplig kanal; inget uppströmsproblem har rapporterats.
- **Hälsa och säkerhet i communityn:** Överväg Microsofts standardvägledning om `SECURITY.md` och bidrag/support. Säkerhetsinställningarna för kodarkivet har inte fastställts. En underhållare bör kontrollera och vid behov aktivera Dependabot-aviseringar och säkerhetsuppdateringar, hemlighetsskanning med push-skydd och CodeQL.
- **Hemligheter:** Ingen särskild skanning av hela historiken efter hemligheter var tillgänglig, så det går inte att dra någon slutsats om rotation.
- **Körmiljöer och modeller:** Slutför körningarna med standardmodeller, särskilt fallen med inbyggd JavaScript-allokering och val av C# -provider; körningar på macOS och NPU har ännu inte verifierats. Utvärdera nyare versioner av Agent Framework separat.

### Utkast till uppströmsrapporter

Dessa förslag till uppströmsrapporter är endast utkast. Bekräfta rätt kodarkiv och återskapa beteendet innan ni skickar in dem.

**Kontextallokering i inbyggd JavaScript**

> **Titel:** Inbyggd chatt med standardmodellen Phi-3.5 försöker göra en stor allokering av kontextcachen
>
> På Windows x64 läste Foundry Local JavaScript SDK 2.5.0 in `Phi-3.5-mini-instruct-generic-cpu:2`, men `ChatSession.processStreamingRequest()` misslyckades med att allokera en nyckel-värdecache för en kontext på 131 072 token. En utdata gräns ledde inte till en verifierad slutförd körning. Förtydliga hur den inbyggda kontextallokeringen kan begränsas och om modellens rapporterade kontextlängd är förväntad.

**C# -medvetet modellval**

> **Titel:** TensorRT RTX-variant valdes efter att CUDA-providerkonfigurationen misslyckades
>
> På Windows x64 med Foundry Local C# SDK 2.5.0 misslyckades nedladdningen av CUDA-providern medan andra providers registrerades. Standarduppslaget `phi-3.5-mini` valde en TensorRT RTX-variant, vars inläsning sedan misslyckades eftersom `onnxruntime-genai-cuda.dll` saknades. Förtydliga hur program bör välja en användbar variant efter en ofullständig providerkonfiguration.

**Dokumentationslänk för anpassade modeller**

> **Titel:** Guiden för kompilering av anpassade modeller länkar till otillgängliga Olive-recept
>
> Guiden för kompilering av anpassade modeller i Foundry Local länkar till ett Olive-receptarkiv som gav HTTP 404 vid kontroll. Bekräfta den aktuella platsen för recepten och uppdatera länken. Workshoppen länkar till Olive-dokumentationen som ett tillfälligt alternativ.

**Metadata för ljudlängd i JavaScript**

> **Titel:** Förtydliga metadata för ljudlängd som returneras av inbyggd ljudtranskribering
>
> Vid en kontroll av enbart cache på Windows x64 med Foundry Local JavaScript SDK 2.5.0 och `whisper-tiny`returnerade en kort WAV-fil transkriptionstext utan någon observerad ljudlängd. Bekräfta om metadata för ljudlängd förväntas och dokumentera i så fall hur de hämtas. Återskapa med aktuell SDK innan rapporten skickas in.

**Utelämnanden vid långa ljud i Whisper**

> **Titel:** Whisper medium kan utelämna större delen av en ljudbegäran på 30 sekunder
>
> På Windows x64 med Python SDK 2.5.0 och `openai-whisper-medium-generic-cpu:4`returnerade intervallet på 30–60 sekunder i workshopens `zava-full-project-walkthrough.wav` endast `the` med alternativet engelska. Två separata begäranden på 15 sekunder för samma intervall returnerade betydligt mer tal. De oförändrade Python- och JavaScript-exemplen utelämnade också avsnitt i sina fullständiga utdata. Undersök förväntad begärandelängd och om detta beteende är specifikt för modellvarianten eller körmiljön. Detta är ett utkast; inget uppströmsproblem har rapporterats.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->