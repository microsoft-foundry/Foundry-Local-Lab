# Valideringsrapport: SDK og innhold oppdatert

## Omfang og sammendrag

Denne rapporten dekker Foundry Local-verkstedet med engelsk kildetekst, eksempler og distribusjonsressurser. Den dokumenterer kontrollene som ble fullført, og områdene som ikke kunne valideres. Genererte oversettelser er ikke tatt med.

- Oppdaterte Python-, JavaScript- og C# SDK-eksempler og veiledning på engelsk; genererte oversettelser ble ikke redigert.
- På Windows x64 ble flere Python-eksempler kjørt med en liten modell fra hurtigbufferen. Evalueringene med standardmodellen fullførte begge poengkortene med fem tilfeller i alle tre sporene. De endelige Python- og JavaScript-svarene på verktøykall var unøyaktige til tross for vellykkede verktøykall.
- Python-regresjonstestene og JavaScript-testene av verktøykall basert på mock-objekter besto. Alle tre C# -prosjektene besto strenge bygg etter at Agent Framework 1.28.0 ble valgt for hovedprosjektet. Isolerte JavaScript-kjøringer testet SDK-et, verktøykall og en avgrenset Zava-pipeline med en modell fra hurtigbufferen.
- macOS, Windows ARM64/NPU, konvertering av egendefinerte modeller, fullstendig dekning av standardmodellen og hele Zava-grensesnittspipelinen er fortsatt ikke verifisert.

## Testmiljø

De observerte kjøringene med direkte tilkobling brukte Windows x64 på en Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 og Python SDK 2.5.0. Python Agent Framework var `1.0.0b261106`, og OpenAI Python SDK var 2.54.0. Det installerte verkstedmanifestet tillater et versjonsintervall; dette er versjonene som faktisk ble testet.

Hjulet for Python SDK 2.3.1, som er manifestets minimumsversjon, erklærer lydimportene som Whisper-eksemplet bruker. Denne statiske kontrollen fastslår ikke at eksemplet kjører med denne eldre versjonen.

JavaScript-kontrollene brukte Node.js 24.24.0 og OpenAI JavaScript SDK 4.104.0. De første kjøringene brukte Foundry Local JavaScript SDK 1.2.4. Senere kontroller som bare brukte hurtigbufferen, brukte SDK 2.5.0 med ONNX Runtime 1.32.0 og ONNX Runtime GenAI 0.20.0, gjenopprettet separat i midlertidig øktlagring. C# Byggkontrollene brukte .NET SDK 10.0.405.

Tidligere Python-chattester med direkte tilkobling overstyrte modellaliaset og hurtigbufferen i minnet for å bruke den bufrede `qwen2.5-0.5b` CPU-varianten. Eksempelfilene bruker fortsatt de dokumenterte aliasene som standard. Vellykkede Whisper-tester brukte `whisper-tiny`, ikke standardvarianten i eksemplet `whisper-medium`; senere forsøk med standardmodellen er dokumentert nedenfor.

C# Kjøringene med direkte tilkobling brukte en lokal kopi av hovedprosjektet i økten, med de samme avhengighetene som verkstedprosjektet. Denne kopien brukte bufrede `qwen2.5-0.5b` eller `whisper-tiny` CPU-modeller, hoppet over nedlastinger av kjøremiljøleverandører og feilet i stedet for å laste ned en manglende modell. De validerer ikke standardaliasene eller den uendrede oppstartskonfigurasjonen.

På denne kopien `dotnet run --no-build --project <copy> -- <command>` ble avsluttet uten feil for `chat`, `rag`, `agent`, `multi`, `toolcall` og `whisper` (med `samples/audio/zava-customer-inquiry.wav` bestått eksplisitt). Kommandoen `eval` stoppet på ugyldig JSON for dommeren etter seks resultater. Vellykkede prosessavslutninger fastslår ikke kvaliteten på svarene.

C# Konsollprogrammet for avslutningsprosjektet ble også testet i en lokal kopi i økten med den lille modellen fra hurtigbufferen, nedlastinger og nye forsøk deaktivert, og kortere ledetekster og tokenbegrensninger. Pipelinen ble fullført, men artikkelen ble avkortet og inneholdt unøyaktige påstander. Kopien ble bygget uten SourceLink-metadata fordi den lå utenfor en Git-utkasse; det faktiske prosjektet hadde allerede bestått en streng byggkontroll.

Kjøringene av JavaScript med direkte tilkobling brukte isolerte kopier og en lokal kopi av `qwen2.5-0.5b`. For avslutningsprosjektet byttet kopiene ut standardaliaset med denne CPU-modellen, krevde at modellen allerede lå i hurtigbufferen, deaktiverte nedlastinger og nye forsøk, og forkortet ledetekster og tokenbegrensninger. Nettkopien brukte også en midlertidig loopback-port. Den avgrensede CLI-pipelinen ble kjørt på nytt med SDK 2.5.0. Disse kjøringene fastslår ikke hvordan standardmodellen oppfører seg, at tilbakemeldingssløyfen er komplett, eller den samlede svarkvaliteten.

## Oversikt

Oversikten dekker sporede filer med engelsk kildetekst og identifiserer fokuserte tester, ikke omfattende testdekning. Datoene for siste innlegging gjelder denne grenen. Genererte oversettelser og oversatte bilder er utelatt.

| Filbane | Type | Språk/kjøremiljø | Avhengighetsfil | Tester | Siste innlegging |
|---|---|---|---|---|---|
| `.gitignore` | Konfigurasjon | Ulike | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentasjon | Markdown/tekst | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentasjon | Markdown/tekst | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentasjon | Markdown/tekst | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentasjon | Markdown/tekst | — | N/A | 2026-03-06 |
| `README.md` | Dokumentasjon | Markdown/tekst | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentasjon | Markdown/tekst | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nei | 2026-12-13 |
| `csharp/BasicChat.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nei | 2026-12-13 |
| `csharp/MultiAgent.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nei | 2026-12-13 |
| `csharp/Program.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nei | 2026-03-11 |
| `csharp/RagPipeline.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nei | 2026-12-13 |
| `csharp/SingleAgent.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nei | 2026-12-13 |
| `csharp/ToolCalling.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Nei | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Eksempel | .NET | `csharp/csharp.csproj` | Fokusert | 2026-12-13 |
| `csharp/csharp.csproj` | Konfigurasjon | .NET | `csharp/csharp.csproj` | Nei | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Ressurs | Bilde | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Ressurs | Bilde | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Ressurs | Bilde | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Ressurs | Bilde | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Ressurs | Bilde | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Ressurs | Bilde | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Ressurs | Bilde | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Ressurs | Bilde | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Ressurs | Bilde | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Eksempel | Node.js | `javascript/package.json` | Fokusert | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Eksempel | Node.js | `javascript/package.json` | Nei | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Eksempel | Node.js | `javascript/package.json` | Nei | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Eksempel | Node.js | `javascript/package.json` | Fokusert | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Eksempel | Node.js | `javascript/package.json` | Fokusert | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Eksempel | Node.js | `javascript/package.json` | Nei | 2026-12-13 |
| `javascript/foundry-local.mjs` | Eksempel | Node.js | `javascript/package.json` | Nei | 2026-12-13 |
| `javascript/package.json` | Konfigurasjon | Node.js | `javascript/package.json` | Nei | 2026-12-13 |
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
| `package.json` | Konfigurasjon | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Eksempel | Python | `python/requirements.txt` | Fokusert | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Eksempel | Python | `python/requirements.txt` | Nei | 2026-12-13 |
| `python/foundry-local-rag.py` | Eksempel | Python | `python/requirements.txt` | Nei | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Eksempel | Python | `python/requirements.txt` | Fokusert | 2026-12-13 |
| `python/foundry-local-whisper.py` | Eksempel | Python | `python/requirements.txt` | Fokusert | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Eksempel | Python | `python/requirements.txt` | Nei | 2026-12-13 |
| `python/foundry-local.py` | Eksempel | Python | `python/requirements.txt` | Nei | 2026-12-13 |
| `python/requirements.txt` | Konfigurasjon | Python | `python/requirements.txt` | Nei | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Ressurs | Lyd/docs | Se lyd-README | Nei | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skript | Python | Se lyd-README | Fokusert | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Ressurs | Lyd/docs | Se lyd-README | Nei | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Ressurs | Lyd/docs | Se lyd-README | Nei | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Ressurs | Lyd/docs | Se lyd-README | Nei | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Ressurs | Lyd/docs | Se lyd-README | Nei | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Ressurs | Lyd/docs | Se lyd-README | Nei | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Ressurs | Lyd/docs | Se lyd-README | Nei | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfigurasjon | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skript | PowerShell | — | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nei | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfigurasjon | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nei | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfigurasjon | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nei | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfigurasjon | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokusert | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nei | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfigurasjon | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokusert | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nei | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Grensesnitt | Nettleser | — | Nei | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Grensesnitt | Nettleser | — | Nei | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Grensesnitt | Nettleser | — | Nei | 2026-03-11 |

Ingen `.github/` katalog, CI-arbeidsflyt for repositoriet, Dependabot-konfigurasjon eller CodeQL-arbeidsflyt `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` eller `CONTRIBUTING.md` ble funnet i utsjekkingen. Innstillinger for repositoriet og sikkerhetsfunksjoner på organisasjonsnivå ble ikke verifisert.

## Sammenheng mellom lab og kode

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-øvelser | CLI-øvelser | CLI-øvelser |
| 2–3: SDK og chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Én agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Flere agenter | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava-avslutningsprosjekt | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluering | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Tilpassede modeller | Labkommandoer og eksempler i teksten | Labkommandoer og eksempler i teksten | Labkommandoer og eksempler i teksten |
| 11: Verktøykall | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Nettgrensesnitt | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Avslutning | Sammendrag | Sammendrag | Sammendrag |

Del 12 deler filene med `zava-creative-writer-local/ui/`. Del 9 bruker `samples/audio/`. Del 1, 10 og 13 har ikke en egen eksempelfil for hvert språk. De angitte filene finnes; denne kontrollen fastslår ikke at hvert kodeutdrag ble kjørt.

## Resultater etter del og spor

| Del | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-versjon, katalog og kommandoer for modellinformasjon ble observert i Windows. Standardkjøringen av den interaktive modellen ble ikke kontrollert på nytt. | Samme CLI. | Samme CLI. |
| 2–3: SDK og chat | SDK-behandling, modellinnlasting, dynamisk oppdaget endepunkt og strømmende chat fungerte med den hurtigbufrede, lille modellen. | En kopi av det opprinnelige chat-eksempelet fra SDK 2.5.0, begrenset til hurtigbufferen, strømmet et svar. Standardaliaset ble ikke testet i den kjøringen, og svaret inneholdt faktafeil. | Standardchateksempelet kjørte som forventet etter oppsett av leverandøren. |
| 4: RAG | Eksempelet kjørte med den hurtigbufrede, lille modellen. Kvaliteten på resultatet ble ikke vurdert systematisk. | En avgrenset kopi av SDK 2.5.0 kjørte med den hurtigbufrede modellen, men inkluderte installasjonsdetaljer som ikke fantes i den hentede konteksten. | Standardeksempelet for RAG kjørte etter oppsett av leverandøren; forankringskvaliteten ble ikke vurdert systematisk. |
| 5–6: Agenter | Eksemplene med én agent og flere agenter kjørte med den hurtigbufrede, lille modellen. Agent Framework fullførte og strømmet svar; en økt på to turer husket navnet som ble oppgitt i første tur. | Avgrensede kopier av SDK 2.5.0 fullførte kall med én agent og flere agenter ved bruk av den hurtigbufrede modellen; resultatet fra flere agenter ble avkortet. | Standardeksemplene med én agent og flere agenter ble fullført etter oppsett av leverandøren; kvaliteten på resultatene ble ikke vurdert systematisk. |
| 7: Zava-avslutningsprosjekt | Tester med simulerte agenter dekker godkjenning og to revisjonsrunder. Hele den aktive API-pipelinen ble ikke kjørt. | En avgrenset CLI-kopi med hurtigbufret modell fullførte research, produktsøk, skriving og redigering med SDK 2.5.0. Standardinnstillinger og revisjoner ble ikke testet. | En avgrenset konsollkopi med hurtigbufret modell fullførte pipelinen. Artikkelen ble avkortet og inneholdt unøyaktigheter; standardinnstillinger og revisjoner er fortsatt ikke verifisert. |
| 8: Evaluering | Standardmodellen fullførte begge vurderingsskjemaene med fem tilfeller. En tidligere kjøring med liten modell stanset etter sju resultater på grunn av ugyldig vurderingsresultat. | Standardmodellen fullførte begge vurderingsskjemaene med fem tilfeller. En tidligere avgrenset kjøring med liten modell stanset etter ett resultat på grunn av ugyldig vurderingsresultat. | Etter at oppsettet av leverandøren var vellykket, fullførte standardmodellen begge vurderingsskjemaene med fem tilfeller. En tidligere kjøring med hurtigbufret modell stanset etter seks resultater på grunn av ugyldig vurderingsresultat. |
| 9: Whisper | Standard `whisper-medium` eksempel returnerte tekst for alle de seks WAV-filene med oppdeling i biter, men den lange transkripsjonen manglet noe innhold. Nøyaktigheten av hele transkripsjonen ble ikke vurdert. | Standard `whisper-medium` eksempel returnerte tekst for alle de seks WAV-filene med oppdeling i biter, men den lange transkripsjonen manglet noe innhold. Nøyaktigheten av hele transkripsjonen ble ikke vurdert. | En CPU-valgt `whisper-medium` valideringskopi transkriberte alle de seks filene i sammenligningen nedenfor. Standardvarianten for CUDA ble lastet inn, men transkripsjonen mislyktes på den første filen fordi kjøretidsavhengigheter ikke var tilgjengelige. |
| 10: Tilpassede modeller | Konvertering, registrering og inferens for Qwen3 ble ikke kjørt. | Inferens med tilpasset modell ble ikke kjørt. | Inferens med tilpasset modell ble ikke kjørt. |
| 11: Verktøykall | Den hurtigbufrede modellen ba om `get_weather`; det endelige svaret hevdet feilaktig at det hadde oppstått en feil. | Tester basert på simulering dekker samtalen med verktøyresultatet og et direkte svar. En kjøring med hurtigbufret modell og SDK 2.5.0 ba om `get_weather`, men det endelige svaret hevdet feilaktig at det hadde oppstått en feil. | Valideringskopien ba om `get_weather`, men det endelige svaret hevdet feilaktig at det hadde oppstått en feil. |
| 12: Nettgrensesnitt | En standardkjøring av FastAPI strømmet gyldig NDJSON og tekst fra skribenten i Edge, men nådde ikke redigeringsverktøyet innen ti minutter. | En standardkjøring av nettappen strømmet gyldig NDJSON og tekst fra skribenten i Edge, men nådde ikke redigeringsverktøyet innen ti minutter. | En standardkjøring av nettappen strømmet gyldig NDJSON i Edge og nådde en revisjon som redigeringsverktøyet ba om. Det neste svaret fra redigeringsverktøyet var ugyldig, og grensesnittet viste en feil; alle merkene forble likevel `done`. Vellykket fullføring er ikke verifisert. |

Del 13 og det gjenværende, uendrede workshopinnholdet var utenfor omfanget av denne målrettede oppfriskningsgjennomgangen. Statusen «ikke kjørt» er ikke et bestått resultat.

### Flere kontroller med standardmodellen

Disse kontrollene ble kjørt på Windows x64 med nedlasting av modeller og kjøringsleverandører aktivert. De fastslår ikke resultatene på andre plattformer eller annen maskinvare.

| Område | Observert resultat |
|---|---|
| Python-chat og RAG | De dokumenterte `phi-3.5-mini` chat- og RAG-eksemplene ga svar. Omdirigert chat-utdata mislyktes først på grunn av tegnkodingen i Windows-konsollen; innstilling av `PYTHONUTF8=1` gjorde at chatten kunne fullføres. Kvaliteten på RAG-svaret ble ikke vurdert systematisk. |
| Verktøykall i Python | Standard `qwen2.5-0.5b` eksempel ba om værverktøyet, men ga et feilaktig sluttsvar. En kopi begrenset til økten, der bare ledeteksten ble endret, ba om befolkningsverktøyet og returnerte 8,8 millioner. Omdirigert utdata krevde UTF-8. |
| Verktøykall i Python / Qwen3 | Kopier i minnet som brukte `qwen3-0.6b` ba om henholdsvis vær- og befolkningsverktøyene for de tilhørende ledetekstene. Begge ga først tomme sluttsvar. En senere kjøring for vær med det oppdaterte eksempelet viste verktøyresultatet og avsluttet med en eksplisitt feil om tomt svar. |
| Python-verktøykall / Phi-4-mini | En kopi i minnet som bruker `phi-4-mini` lastet ned og lastet inn modellen, men returnerte en tekstlig JSON-forespørsel om en funksjon som direkte svar i stedet for et strukturert verktøykall. Verktøyet ble ikke kjørt. |
| Python-agent og FastAPI | De første oppstartsforsøkene med standardinnstillingene mislyktes etter transportfeil i katalogen, og rapporterte at den valgte modellen ikke ble funnet. Dette er ikke bevis på at aliasene ikke finnes. Et senere FastAPI-forsøk lastet inn standardmodellen og viste det delte brukergrensesnittet i headless Edge. Artikkelforespørselen returnerte HTTP 200 og 789 gyldige NDJSON-poster, inkludert strømmet tekst fra skribenten; merkene for researcher og marketing nådde `done`, mens skribenten forble på `running` og redaktøren på `waiting`. Forespørselen ble ikke fullført innen ti minutter, så evaluererens tilbakemeldingssløyfe ble ikke verifisert. |
| Python Whisper | Den første kjøringen med standardinnstillingene `whisper-medium` mislyktes etter transportfeil i katalogen. Et senere forsøk med sikkerhetssjekk lastet ned modellen, returnerte tekst for alle seks WAV-filene og ble avsluttet uten feil; den lengste filen ble delt i ni segmenter, men utdataene utelot betydelige passasjer. Transkripsjonsnøyaktigheten ble ikke vurdert fullt ut. |
| Python-evaluering | Etter at en innledende kjøring ble stoppet på grunn av minnepress, fullførte en kjøring med sikkerhetssjekk av standardmodellen `phi-3.5-mini` for CPU begge poengkortene med fem tilfeller. Den samlede grunnlinjeskåren var 0.95, og den spesialiserte var 0.97; modellbedømmeren ga alle ti svarene 5/5. Disse automatiske skårene fastslår ikke svarenes kvalitet. |
| JavaScript-chat | Standardmodellen `phi-3.5-mini` ble lastet ned og lastet inn, men den opprinnelige genereringen mislyktes da den skulle allokere en nøkkel-verdi-buffer for modellens kontekst på 131,072 tokener. Et nytt forsøk med en lavere utdata-grense ga et svar, men ble stoppet før avslutningen var bekreftet, da samtidige kontroller nesten brukte opp det tilgjengelige minnet. Et ytterligere forsøk med sikkerhetssjekk ble stoppet da ledig minne falt under sikkerhetsgrensen. Det er ikke verifisert at grensen løser problemet. |
| JavaScript-evaluering | Standardmodellen `phi-3.5-mini` fullførte begge poengkortene med fem tilfeller. Den samlede grunnlinjeskåren var 0.95, og den spesialiserte var 0.97; modellbedømmeren ga alle ti svarene 5/5. Disse automatiske skårene fastslår ikke svarenes kvalitet. |
| JavaScript-verktøykall | Standardeksemplet `qwen2.5-0.5b` ba om værverktøyet og viste det simulerte resultatet, men det endelige svaret hevdet feilaktig at det hadde oppstått en feil. |
| JavaScript-verktøykall / Qwen3 | En isolert kopi som bare endret aliaset til `qwen3-0.6b` ba om værverktøyet og viste resultatet, og ble deretter avsluttet med den nye, eksplisitte feilen om tomt svar. |
| JavaScript-verktøykall / Phi-4-mini | En isolert kopi som bare endret aliaset til `phi-4-mini` ble stoppet etter at modellnedlastingen ikke ble fullført innen åtte minutter. Verktøykall ble ikke testet. |
| JavaScript Whisper | Standardeksemplet brukte `openai-whisper-medium-generic-cpu:4`, returnerte tekst for alle seks WAV-filene og ble avsluttet uten feil. Det lengste opptaket ble delt i ni segmenter; utdataene hadde utelatelser, og transkripsjonsnøyaktigheten ble ikke vurdert fullt ut. |
| JavaScript-nett | Standardserverdelen mislyktes først etter transportfeil i katalogen; et nytt forsøk lastet inn standardmodellen for CPU og viste det delte brukergrensesnittet i headless Edge. Artikkelforespørselen returnerte HTTP 200 og 724 gyldige NDJSON-poster, inkludert strømmet tekst fra skribenten; merkene for researcher og marketing nådde `done`, mens skribenten forble på `running` og redaktøren på `waiting`. Forespørselen ble ikke fullført innen ti minutter, så evaluererens tilbakemeldingssløyfe ble ikke verifisert. |
| C# chat, RAG og agenter | Det første oppsettet av chat mislyktes da SDK-en valgte en TensorRT RTX-modell etter en mislykket nedlasting av CUDA-leverandøren. Etter vellykket oppsett av leverandøren ble den uendrede `chat`, `rag`, `agent` og `multi` kommandoene fullført med `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kvaliteten på utdataene ble ikke skåret systematisk. |
| C# nett | En innledende kjøring valgte en TensorRT RTX-variant etter at nedlasting av CUDA-leverandøren mislyktes; innlasting av modellen mislyktes fordi CUDA-biblioteket manglet. Et senere forsøk fullførte oppsettet av leverandøren og viste brukergrensesnittet i headless Edge. Artikkelforespørselen returnerte HTTP 200 og 3,016 gyldige NDJSON-poster. Redaktøren ba om en revisjon, som kjørte research og skriving på nytt, men det neste svaret fra redaktøren var ugyldig, og brukergrensesnittet viste en feil mens alle fire merkene fortsatt var `done`. |
| C# verktøykall | I en senere kjøring ble oppsett av kjøringsleverandøren rapportert som vellykket, og standardmodellen `qwen2.5-0.5b` ble lastet ned, men den valgte OpenVINO NPU-varianten kunne ikke lastes inn fordi en eksperimentell ONNX Runtime-funksjon ikke var tilgjengelig. Verktøykallet og det endelige svaret ble ikke nådd. |
| C# evaluering | Etter at oppsett av kjøringsleverandøren ble rapportert som vellykket, fullførte standardmodellen `phi-3.5-mini-instruct-trtrtx-gpu:2` begge poengkortene med fem tilfeller. Den samlede grunnlinjeskåren var 0.93, og den spesialiserte var 0.94; modellbedømmeren ga alle ti svarene 5/5. Disse automatiske skårene fastslår ikke svarenes kvalitet. |
| C# Whisper | Nedlasting og innlasting av standardmodellen `whisper-medium` lyktes etter oppsett av leverandøren. Transkripsjonen mislyktes for den første WAV-filen: kjøretidsmiljøet rapporterte at `openai-whisper-medium-cuda-gpu:3` manglet, og en feil i cuDNN Flash Attention-grafen. `nvrtc64_120_0.dll` manglet, og en feil i cuDNN Flash Attention-grafen. |
| Del 10-bygger | `onnxruntime-genai` 0.20.0 ble installert, men hjelp for byggeren mislyktes fordi `onnx_ir` manglet. Forsøk på å installere forutsetningene for byggeren fra den konfigurerte pakkekilden møtte TLS-tidsavbrudd og et avvik i pakkeintegriteten. Ett senere forsøk mislyktes igjen i integritetskontrollen; den ble ikke omgått. Hugging Face-modellkonfigurasjonen var tilgjengelig, men konvertering, hurtigbufferregistrering og inferens ble ikke kjørt. |

### Oppfølging av lang lyd – del 9

De opprinnelige Python- og JavaScript-kjøringene med standardinnstillinger utelot begge betydelige passasjer fra `zava-full-project-walkthrough.wav` til tross for at den siste setningen ble skrevet ut. En separat, avgrenset kontroll med Python SDK 2.5.0 brukte samme `openai-whisper-medium-generic-cpu:4` modellvariant og engelske alternativ for opptakets segment på 30–60 sekunder. Den returnerte bare `the`. Da det samme intervallet ble delt i to forespørsler på 15 sekunder, ble langt mer av ordlyden i generatorens referansetekst returnert. Dette ene segmentet fastslo ikke en pålitelig segmentlengde.

Før en påfølgende A/B-kjøring definerte sammenligningen **ordnet ordgjenfinning** som lengden på den lengste felles delsekvensen av små alfanumeriske ASCII-ordtokener delt på antallet referansetokener i `samples/audio/generate_samples.py`. Dette ignorerer store og små bokstaver og tegnsetting, men normaliserer ikke uttalte tall eller produktnavn; målet er ordlikhet, ikke mening eller faktanøyaktighet. En endring til 15 sekunder krevde en forbedring på minst 0.05 i det uvektede gjennomsnittet for de seks filene i hvert fullførte spor, uten at noen fil gikk ned med mer enn 0.02. Dette er praktiske sjekkpunkter, ikke statistiske garantier.

Øktlokale kopier av Python-, JavaScript- og C# -eksemplene behandlet de seks inkluderte WAV-filene på Windows x64 med SDK 2.5.0, engelsk og `openai-whisper-medium-generic-cpu:4`, én gang med segmenter på 30 sekunder og én gang med segmenter på 15 sekunder. Kopiene brukte en øktlokal modellhurtigbuffer; C# valgte CPU-varianten eksplisitt og hoppet over nedlastinger av leverandører. Batchen med 15-sekunderssegmenter nådde den siste filen før femminuttersgrensen stoppet den; filen ble fullført separat i en ny økt med samme modell og segmentlengde. Avrundede gjenfinningsskårer var identiske på tvers av de tre sporene:

| Opptak | 30 sekunder | 15 sekunder |
|---|---:|---:|
| Kundehenvendelse | 1.000 | 1.000 |
| Full gjennomgang av prosjektet | 0.717 | 0.752 |
| Produktanmeldelse | 0.926 | 0.543 |
| Prosjektplanlegging | 0.876 | 0.570 |
| Støttesamtale | 0.988 | 0.988 |
| Klargjøring av verksted | 0.940 | 0.933 |
| **Uvektet gjennomsnitt** | **0.908** | **0.798** |

De kortere segmentene forbedret skåren for den lange filen, men reduserte den betydelig for to andre filer, så den forhåndsdefinerte sjekkgrensen ble ikke bestått, og eksemplene beholder segmenter på 30 sekunder. Dette er enkeltkjøringer per innstilling på én CPU-variant, med C# -filen kjørt separat; de beviser ikke generell paritet, nøyaktighet eller årsaken til utelatelsene. Gjennomgå fullstendige transkripsjoner opp mot opptakene.

### Gjentatt sammenligning – del 8

Én ekstra evaluering med standardmodellen og uendrede innstillinger ble kjørt sekvensielt i hvert spor på den samme Windows x64-maskinen, med samme datasett, promptvarianter, SDK-versjoner og modellvarianter som i de fullførte kjøringene ovenfor. Python og JavaScript brukte `Phi-3.5-mini-instruct-generic-cpu:2`; C# brukte `phi-3.5-mini-instruct-trtrtx-gpu:2`. Alle tre gjentakelsene ble fullført.

Før gjentakelsene definerte denne kontrollen praktiske toleransegrenser for de viste, avrundede skårene: et absolutt avvik på høyst 0.05 for samlede skårer, 0.10 for hver regelbaserte skår og ett poeng for hver bedømmerskår fra 1 til 5. Grensen for totalskåren er en sjekk på fem prosentpoeng; grensen for regelbaserte skårer tillater en liten endring i diskret nøkkelorddekning, og grensen for bedømmerskåren tillater ett ordinalt trinn. Dette er valgte sammenligningsgrenser, ikke statistisk fastsatte rammer eller kvalitetsgarantier.

| Spor | Samlet grunnlinjeskår: første → gjentakelse | Samlet spesialisert skår: første → gjentakelse | Sammenligning per tilfelle |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Alle ti regelbaserte skårer, bedømmerskårer, nøkkelordsbrøker og lengde/kontroller for forbudte termer var uendret. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Alle ti regelbaserte skårer, bedømmerskårer, nøkkelordsbrøker og lengde/kontroller for forbudte termer var uendret. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Sju av ti regelbaserte skårer endret seg; tre overskred toleransen på 0.10 per tilfelle. Alle ti bedømmerskårene forble 5/5, og lengdekontrollene var uendret. Én kontroll av forbudte termer endret seg fra ikke bestått til bestått. |

For C#endret de regelbaserte skårene seg slik: grunnlinjetilfelle 2: 0.87 → 1.00, 3: 0.93 → 0.87 og 4: 0.87 → 1.00; spesialiserte tilfeller 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 og 4: 0.67 → 0.93. Endringen i kontrollen av forbudte termer skjedde i spesialisert tilfelle 4. Alle endringer i totalskåren lå innenfor sjekkgrensen på 0.05; C# variasjonen per tilfelle overskred sjekkgrensen for regelbaserte skårer til tross for aggregatet. Eksemplene definerer ingen generell beståttgrense per tilfelle.

Dette er observasjoner fra to kjøringer per spor, ikke bevis på generell reproduserbarhet eller faktanøyaktighet. Identiske viste skårer fastslår ikke at modellens svar var identiske.

## Kontroller og begrensninger

| Kontroll | Resultat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Femten målrettede Python-tester besto, inkludert tester av utdata fra verktøyresultater og håndtering av tomme svar, feilbehandling for lydgeneratoren, parsing av bedømmersvar, segmentering av lange WAV-filer, opprydding etter strømmen fra skribenten og innramming av revisjoner i orkestratoren. |
| Regresjonskontroller for Capstone-redaktøren | To Python-tester, to JavaScript-tester og en C# -testharness dekker godkjente, reviderte og feilformaterte redaktørbeslutninger. Python- og JavaScript-testene dekker også feilhendelser i de innledende kjørings- og revisjonsløpene. Begge C# Capstone-prosjektene ble bygget med advarsler behandlet som feil. |
| Regresjonskontroller for WAV-segmentering | Ni konfigurerte tester på tvers av spor besto, inkludert kontroll av overskriftene i de seks inkluderte WAV-filene, kanoniske og utfylte segmenter, PCM-bevaring byte for byte og avvisning av feilformaterte inndata i JavaScript og C#. Den rene JavaScript-kjøringen besto fire tester og hoppet over fem tester på tvers av spor da testharnessene ikke var konfigurert. |
| Python-kompilering | Alle 20 sporede Python-filer med engelsk kildetekst ble kompilert ved bruk av isolerte, korte utdatabaner. |
| Python-kontroll av nettfunksjonen | Med simulerte agenter returnerte en FastAPI-testklient de tilhørende delte brukergrensesnittfilene og 30 gyldige NDJSON-poster for en artikkelforespørsel med to revisjoner. Dette testet ikke en aktiv modell eller nettleser. |
| `node --test` for verktøykall- og evalueringstestene | Fem tester besto mot en isolert SDK 2.5.0-installasjon, inkludert den nye regresjonstesten for tomme svar; API-svarene var simulert. |
| JavaScript-avhengighetskontroller | Midlertidige installasjoner av begge JavaScript-manifestene løste til SDK 2.5.0 og de deklarerte avhengighetsbegrensningene. Rådgivningsforespørsler for begge de løste avhengighetsgrafene rapporterte ingen funn; det er ukjent hvor fullstendige rådgivningskildene er. Ingen låsefiler for prosjektet ble generert. |
| `node --check` | Alle 18 JavaScript-filer besto syntakskontroller. Etter at den tilsvarende opprinnelige nyttelasten var gjenopprettet i et midlertidig område, startet en isolert SDK-kontroll og utvalgte kjøringer med hurtigbufrede modeller uten problemer. |
| JavaScript-kontroll av nettfunksjonen | En isolert kopi startet med `node --no-warnings server.mjs` og en hurtigbufret modell. En avgrenset `POST /api/article` returnerte 200 med pipeline- og delvise skribenthendelser. Etter rettingen av banen `GET /` og `GET /app.js` returnerte 200 og samsvarte med de delte brukergrensesnittfilene; POST-forespørselen ble ikke gjentatt. |
| `dotnet build -warnaserror` | Begge Capstone-prosjektene ble gjenopprettet og bygget etter en oppdatering av byggeavhengighetene. Hovedprosjektet ble gjenopprettet og bygget med Agent Framework 1.28.0 og OpenAI 2.15.0. Versjon 1.29.0 var valgt som den nyeste stabile utgaven, men var ikke tilgjengelig fra den konfigurerte kilden (`NU1102`); kjøretidsoppførselen ble ikke verifisert. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Kommandoen rapporterte ingen sårbare pakker med de gjeldende kildene. Dette fastslår ikke at kildene inneholder en komplett rådgivningsdatabase. |
| Kompatibilitetsbygging av hovedprosjektet | En prosjektkopi lokal for økten ble bygget med Part 2-katalogen, Part 5-samtalen og Part 6-overskriftsutdragene ved hjelp av Agent Framework 1.28.0. En separat testharness besto 12 parsertester for dommerresultater mot denne kopien. |
| Kontroll av# uten RID | På Windows x64 ble en prosjektkopi lokal for økten, der egenskapen `RuntimeIdentifier` var fjernet, bygget med advarsler behandlet som feil. Deretter kjørte den chat med en bufret modell og SDK 2.5.0; ARM64 og macOS er fortsatt ikke verifisert. |
| Ruff | Python-eksemplene, testene, lydgeneratoren og capstone-API-et besto `ruff check` etter at ni funn var løst. |
| Dokumentasjon | En kontroll av lokale Markdown- og HTML-koblinger, bildereferanser og lokale ankre fant ingen feil blant 136 referanser. Etter at plattformkoblingen var rettet, svarte 58 offentlige URL-er og de tilhørende refererte ankrene som forventet. Ni lokale eksempler, tre XML-navneområdeidentifikatorer og én URL til en pakketjeneste ble utelatt. Kontrollen dekker ikke alle Markdown-koblingsformater eller kjører alle kodeutdrag. |
| Bilde- og lydressurser | Alle 18 sporede bilder kunne tolkes som SVG eller besto PNG CRC- og bildestrømkontroller. Alle seks sporede WAV-filer hadde lesbare headere. En midlertidig Windows-kjøring genererte seks WAV-filer med pyttsx3 2.99; det oppdaterte skriptet genererte og kontrollerte separat én kort WAV-fil, og hoppet riktig over den ved den andre kjøringen. |
| Mermaid CLI | En midlertidig installasjon av rotmanifestet med skript deaktivert gjenga et lite testdiagram til SVG ved hjelp av en eksisterende lokal Edge-nettleser. Repositoriet har ingen sporede `.mmd` kildefiler. |
| Genererte ressurser | Ingen oversatte filer, modellressurser eller generert lyd ble inkludert i oppdateringsinnsendingene. |
| Valideringsskript for NPU | `tests/validate-npu-workaround.tests.ps1` bestod med simulerte tilfeller for vellykket og mislykket kjøring i Windows PowerShell og PowerShell 7. På Windows x64 stoppet den faktiske forhåndskontrollen ved `NU1102` før eksemplene ble kjørt; NPU-kjøring ble ikke verifisert. |

Den første Python Whisper-forespørselen uten oppdeling trunkerte et opptak på 34,9 sekunder. Med oppdeling nådde et opptak på 251,8 sekunder den siste setningen. Alle tre sporene returnerte tekst for alle seks medfølgende opptak ved hjelp av valideringskopier som bare brukte hurtigbufferen. Dette er tegn på bedre dekning, ikke en fullstendig test av transkripsjonskvalitet eller samsvar på tvers av språk. `whisper-tiny` JavaScript og C# finner nå RIFF-format- og datablokker; Python bruker standard `wave` parser.

For kontrollene av de seks filene var kommandoene `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` og `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopiene brukte den medfølgende WAV-katalogen og en bufret CPU-modell, og avviste nedlasting av modeller; de testet ikke standard `whisper-medium` konfigurasjonen. Den fullstendige testoppdagelsen for JavaScript ble blokkert av manglende avhengigheter i utsjekkingen i to andre tester; de målrettede WAV- og redigeringstestene besto.

Evalueringsprogrammene godtar nå en ren JSON-poengsum eller en poengsum som kan identifiseres uttrykkelig i tekst som ikke er JSON, og rapporterer når begrunnelse mangler. Andre ugyldige svar fra dommeren stanser kjøringen i stedet for å generere en standardpoengsum. De gjennomgåtte laboratorieoppgavene bruker den eksisterende verkstedstrukturen og legger til målrettede forklaringer og forbehold, men sjekklisten for fullstendig nybegynnerrettet skriving – inkludert progressive kodeeksempler og innledninger til delene – er ikke oppfylt konsekvent. Det trengs ytterligere pedagogisk gjennomgang før man kan hevde full stilmessig samsvar.

## Status for issues og pull requests

Det skrivebeskyttede søket 2026-12-13 returnerte tre åpne issues, ingen åpne pull requests og ingen issues lukket de foregående 90 dagene. Ingen av de tre åpne issuen hadde etiketter eller ansvarlige; #7 hadde ikke hatt aktivitet på over 60 dager. Anbefalingene nedenfor innebærer ingen GitHub-handlinger.

| Issue | Del / språk | Kategori | Alvorlighetsgrad | Status | Duplikat / oppstrøms | Anbefalt handling |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API-endring | Høy | Bekreftet mot `origin/main`: den rapporterte 0.x-avhengigheten og importene er fortsatt til stede. Oppdateringsgrenen migrerer eksemplene. | — | Gjennomgå migreringen før dere bestemmer om den skal lukkes. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installasjon / Windows ARM64 | Maskinvare / installer | Høy | Den opprinnelige installasjonsfeilen ble ikke gjenskapt på ARM64. Den rapporterte utgivelsesressursen returnerte HTTP 200 ved en HEAD-forespørsel. | Relatert til #30; underliggende ekvivalens er ikke bekreftet. | Be om et nytt ARM64-installasjonsresultat før saken avgjøres. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installasjon / Windows x64 | Installer | Høy | Det opprinnelige skjermbildet viser en 404-feil. Den rapporterte utgivelsesressursen returnerte HTTP 200 ved en HEAD-forespørsel; en ny installasjon ble ikke forsøkt. | Relatert til #29; arkitekturen er forskjellig. | Be om et nytt x64-installasjonsresultat før saken avgjøres. |

| PR | Tittel | Type | CI | Konflikter | Risiko | Anbefalt handling |
|---|---|---|---|---|---|---|
| — | Ingen åpne pull requests ble returnert | — | — | — | — | Ingen handling. |

Ingen etiketter, kommentarer, lukkinger eller sammenslåinger ble utført. Statusene for issuen ovenfor er et øyeblikksbilde, ikke en uttømmende gjengivelse.

## Funn om innhold og validering

| ID | Område | Funn | Kategori | Alvorlighetsgrad | Beslutning / bevis | Tilknyttet issue |
|---|---|---|---|---|---|---|
| C1 | Del 8 / alle spor | Resultater fra dommeren kunne føre til krasj i Python eller stille gi en standardpoengsum. | Ødelagt eksempel | Middels | Rettet opp parsing og la til målrettede Python- og JavaScript-tester. Kjøringer med standardmodellen og én gjentakelse fullførte begge poengkortene i alle tre sporene; tidligere kjøringer med en liten modell stoppet på grunn av ugyldige resultater fra dommeren. C# viste variasjon mellom enkelttilfeller i gjentakelsen; bredere reproduserbarhet er fortsatt ikke verifisert. | — |
| C2 | Del 10 | Den tilknyttede Olive-oppskriftsrepoen returnerte HTTP 404. | Ødelagt kobling | Lav | Koblingen ble erstattet med tilgjengelig Olive-dokumentasjon; den gjeldende Microsoft Learn-veiledningen viser fortsatt til den utilgjengelige repoen. En rapport til oppstrømsprosjektet er aktuell, men ikke sendt inn. | — |
| C3 | Valideringsskript for NPU | Skriptet brukte en hardkodet lokal utsjekkingsbane og hevdet historiske resultater for enheter, versjoner og kjøringer. | Skript | Middels | Banene og rapporteringen ble rettet, en forhåndskontroll av byggingen ble lagt til, og loggindikatorer ble merket som uavklarte. Den faktiske NPU-kjøringen er fortsatt blokkert. | — |
| C4 | C# / hovedprosjekt | Agent Framework 1.29.0 var ikke tilgjengelig fra den konfigurerte pakkekilden. | Tilgjengelighet for avhengigheter | Høy | En stabil 1.28.0 ble valgt; det faktiske prosjektet gjenopprettet avhengighetene og ble bygget, og en kopi med bufret modell testet Agent Framework-kallene for fullføring og strømming. Senere utgaver og kjøringer med standardmodellen er fortsatt ikke verifisert. | — |
| C5 | JavaScript / alle eksempler og capstone | SDK-installasjoner med skript deaktivert inneholdt ikke hele den opprinnelige kjøretidsnyttelasten. | Miljø / SDK-installasjon | Høy | Tilsvarende opprinnelige nyttelaster ble gjenopprettet separat i et midlertidig miljø; oppstart med SDK 2.5.0 og utvalgte kjøringer med bufret modell lyktes. Standardinstallasjonen og de gjenværende eksemplene er fortsatt ikke verifisert. | — |
| C6 | Installasjon / Windows | Det ble rapportert 404-feil for installasjonsprogrammer for ARM64 og x64. | Modell / kjøretidsinstallasjon | Høy | Begge historiske ressurs-URL-ene returnerte HTTP 200 ved HEAD; pakkeinstallasjon og ARM64-kjøring ble ikke testet på nytt. | #29, #30 |
| C7 | Del 12 / JavaScript | Webserveren fant det delte brukergrensesnittet under `src` i stedet for capstone-roten, slik at statiske forespørsler returnerte 404. | Ødelagt app | Middels | Den relative banen til brukergrensesnittet ble rettet; en isolert server returnerte de tilhørende HTML- og JavaScript-filene. | — |
| C8 | Del 9 / lydgenerator | Skriptet rapporterte at kjøringen var fullført uten feil selv når en WAV-fil manglet eller var tom. | Ødelagt skript | Middels | Utløste en feil hvis utdata manglet eller var tomme, stoppet motoren ved feil og la til målrettede tester. | — |
| C9 | Del 9 / JavaScript | En kort transkripsjon returnerte lesbar tekst, men rapporterte ingen lydvarighet med SDK 1.2.4 og 2.5.0. | SDK / API-oppførsel | Lav | Sammenlign metadata for varighet med den gjeldende SDK-kontrakten før dere vurderer å sende inn en rapport til oppstrømsprosjektet. | — |
| C10 | Del 7 og 12 / Python | Varsler om revisjoner var tupler, og endelige evalueringsarrayer manglet linjeavslutninger, noe som brøt NDJSON-innrammingen; fullføringshendelsene for den siste revisjonen manglet også. | Ødelagt app | Middels | Innramming og endelige status-hendelser ble rettet; målrettede tester dekker godkjenning, to revisjoner og det simulerte HTTP-svaret. En direkte kjøring strømmet gyldig NDJSON, men nådde ikke redigeringsprogrammet innen ti minutter. | — |
| C11 | Del 7 og 12 / alle spor | Ugyldige resultater fra redigeringsprogrammet ble tolket som godkjenning, slik at en ikke-gjennomgått artikkel kunne fremstå som godkjent. | Ødelagt app | Høy | Avvis ugyldige eller ukjente beslutninger i Python, JavaScript og begge C# -applikasjonene; nettbackendene sender en feil. Målrettede frakoblede tester dekker hvert spor. | — |
| C12 | Del 9 / JavaScript og C# | Oppdelingsrutinene forutsatte en WAV-header på 44 byte, men lyden i alle seks medfølgende opptak begynner ved byte 46. | Ødelagt eksempel | Middels | Parse RIFF-blokker og bevar PCM-rammer; tester på tvers av spor sammenligner blokkdata byte for byte, og valideringskopier med bufret modell transkriberte alle seks filene. | — |
| C13 | Innebygd JavaScript-chat | Standard `phi-3.5-mini` generering klarte ikke å allokere kontekstbufferen på Windows x64. | SDK / modelloppførsel | Høy | Feilsøkingsveiledning ble lagt til; en lavere utdata-grense beviste ikke at en standardkjøring kunne fullføres på en trygg måte. Gjenskap og undersøk kontekstallokeringen før dere sender inn en rapport til oppstrømsprosjektet. | — |
| C14 | C# / kjøringsleverandører | Valg av leverandør og modell førte til feil under inferens. | SDK / valg av leverandør | Høy | Standardchat og oppstart av nettet mislyktes først etter at oppsettet av CUDA-leverandøren feilet og en TensorRT RTX-modell ble valgt; en senere evalueringskjøring lyktes etter oppsett av leverandøren. OpenVINO NPU-varianten for verktøykall feilet på grunn av en utilgjengelig eksperimentell kjøretidsfunksjon. Standard CUDA Whisper feilet under inferens med manglende NVRTC og en cuDNN-feil. En isolert nedlasting av CPU-varianten feilet i alle åtte kandidatregionene, så ingen reserve ble lagt til. | — |
| C15 | Del 11 / alle spor | Laboratorieoppgaven ba deltakerne sammenligne svaret med verktøyresultatene, men eksemplene viste ikke resultatene som ble returnert. | Eksempelutdata | Middels | Skriv ut hvert simulert verktøyresultat før det endelige svaret i alle tre sporene. Regresjonstestene for Python- og JavaScript-utdata besto, standardkjøringen for Python viste resultatet, og C# bestod en streng bygging; direkte C# -utdata er fortsatt ikke verifisert. | — |
| C16 | Del 11 / alle spor | En modell kan returnere tom svartekst etter et verktøykall, mens eksemplene rapporterte at prosessen lyktes eller ikke viste noe nyttig svar. | Feilhåndtering i eksempler | Middels | Rapporter tomme direkte svar eller svar etter verktøykall som feil. Målrettede Python- og JavaScript-tester dekker begge forløpene, og direkte Qwen3-kontroller testet feilen etter verktøykall i begge sporene. C# bestod en streng bygging, men den direkte svarbanen er fortsatt ikke verifisert. | — |
| C17 | Del 12 / delt brukergrensesnitt | Etter en redigeringsfeil under en C# -revisjon viste brukergrensesnittet feilen, men alle fire agentmerkene viste fortsatt `done`. | Statusrapportering | Middels | Hendelser for oppstart av forskeren ved revisjon ble lagt til i alle spor, og hendelser for oppstart av redigeringsprogrammet ble lagt til i revisjonsflytene for C# og JavaScript. En deterministisk JavaScript-strøm med revisjon etterfulgt av feil i Edge viste feilen og lot redigeringsmerket stå som `running`, ikke `error`. Feilhåndteringstilstanden i det delte brukergrensesnittet og en bestått regresjonstest i nettleser gjenstår. | — |
| C18 | Del 9 / lang lyd | Standardtranskripsjonene for Python og JavaScript utelot betydelige tekstpassasjer til tross for at de nådde den siste setningen. | Modell / SDK-oppførsel | Høy | En CPU-sammenligning av seks filer på tre spor fant at 15-sekunders bolker forbedret poengsummen for én lang fil, men reduserte den betydelig for to andre. Bolker på 30 sekunder ble beholdt, og veiledning for deltakerne ble lagt til; årsaken, en pålitelig oppdelingsstrategi og bredere samsvar er fortsatt ikke verifisert. | — |

Historiske kjente problemer 1–3 og 5 viser til rapporter oppstrøms som er lukket som fullført; disse lukkingene beviser ikke at gjeldende SDK ble validert på Snapdragon-maskinvare. Den gjeldende SDK 2.5.0-pakken inneholder `net8.0`, `net9.0` og `netstandard2.0` -sammenstillinger. Whisper-problemet i JavaScript er fortsatt ikke verifisert, og det finnes ingen bekreftet kobling til en tilsvarende issue.

## Sikkerhetsgjennomgang

En privat, målrettet gjennomgang undersøkte oppdateringen og relevante grenser i repositoriet. Den påviste ingen utnyttbar feil som spesifikt skyldtes oppdateringen. Et regex-søk i grenens commit-patcher fant ingen treff for de testede mønstrene for private nøkler, tokener og tilkoblingsstrenger; binært innhold og ukjente hemmelighetsformater var ikke dekket. En tidligere historikkontroll dekket 1 654 tekstblobber, men hoppet over 611 binærblobber og to blobber på over 2 MiB. Ingen av kontrollene erstatter en dedikert skanning av hele historikken etter hemmeligheter.

Søk i GitHub Advisory Database dekket 359 unike versjoner fra det lokale Python-valideringsmiljøet og de bufrede npm- og NuGet-avhengighetsgrafene. Resultatene oppbevares privat for gjennomgang hos vedlikeholderne. Dette er øyeblikksbilder av løste versjoner, ikke en revisjon av alle versjoner som manifestene tillater eller alle plattformspesifikke avhengigheter. Det lot seg ikke fastslå hvilke sikkerhetsinnstillinger repositoriet har.

## Referanser

- [Referanse for Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Migreringsveiledning for Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Veiledning for innebygd lyd i Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Veiledning for kompilering av egendefinerte modeller i Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI-modellbygger](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Anbefalte neste steg

1. Valider hovedprosjektets C# standardmodeller og vurder nyere Agent Framework-utgivelser etter å ha lest utgivelsesnotatene.
2. Kjør alle eksemplene med standardmodeller og alle Zava-bakender på Windows og macOS, inkludert strømming, revisjoner, evaluering, transkripsjon og kvaliteten på verktøykallresultater. Registrer modellvarianten og maskinvaren.
3. Valider konverterings- og registreringsløpet for Qwen3 fra ende til ende, eller erstatt det med en verifisert, oppdatert oppskrift.
4. Kontroller historiske kjente problemer på den relevante maskinvaren på nytt. Fullfør de separate arbeidsløpene for problemer, pull requests og privat sikkerhetsarbeid før du hevder at hele repositoriet er validert.
5. Legg til en pull request-arbeidsflyt uten modeller for Windows og macOS som gjenoppretter avhengigheter, kompilerer og lint-er Python, kjører de målrettede Python- og JavaScript-testene, kontrollerer JavaScript-syntaksen og bygger alle de tre C# prosjektene. Legg til en C# røyktest.

## Vedlikeholdsansvarliges handlingsliste

- **Pull requests:** Det tidligere øyeblikksbildet viste ingen åpne pull requests. Oppdateringen er nå åpen som #31; gå gjennom de oppførte valideringsmanglene før den flettes inn.
- **Problemer:** Be innmelderne av #29 og #30 om å prøve de respektive installasjonene på nytt. Gå gjennom #migreringen før dere bestemmer om den skal lukkes. Det foreslås ikke å lukke eller flette inn noe uten bekreftelse fra en vedlikeholdsansvarlig.
- **Oppstrøms:** Veiledningen for egendefinerte modeller på Microsoft Learn lenker til et utilgjengelig repositorium med Olive-oppskrifter. Meld fra om denne dokumentasjonslenken oppstrøms etter å ha bekreftet riktig kanal; det ble ikke opprettet noe oppstrømsproblem.
- **Helse og sikkerhet i fellesskapet:** Vurder standardveiledningen fra Microsoft om `SECURITY.md` og veiledningen for bidrag/. Sikkerhetsinnstillingene for repositoriet er ikke fastslått. En vedlikeholdsansvarlig bør kontrollere og aktivere Dependabot-varsler og sikkerhetsoppdateringer, skanning etter hemmeligheter med push-beskyttelse og CodeQL, etter behov.
- **Hemmeligheter:** Det var ikke tilgjengelig noen egen skanning av hele historikken etter hemmeligheter, så det kan ikke trekkes noen konklusjon om rotasjon.
- **Kjøretider og modeller:** Fullfør kjøringene med standardmodellene, særlig allokeringen i native JavaScript og C# tilfellene for valg av leverandør; kjøringer på macOS og NPU er fortsatt ikke verifisert. Vurder nyere versjoner av Agent Framework separat.

### Utkast til oppstrømsrapporter

Disse forslagene til oppstrømsrapporter er bare utkast. Bekreft riktig repositorium og gjenskap atferden før dere sender inn rapporten.

**Kontekstallokering i native JavaScript**

> **Tittel:** Standard Phi-3.5 native chat forsøker en stor allokering av kontekstbufferen
>
> På Windows x64 lastet Foundry Local JavaScript SDK 2.5.0 `Phi-3.5-mini-instruct-generic-cpu:2`inn, men `ChatSession.processStreamingRequest()` klarte ikke å allokere en nøkkelverdibuffer for en kontekst på 131 072 tokener. En grense for utdata ga ikke en verifisert fullført kjøring. Vennligst presiser hvordan allokering av innebygd kontekst kan begrenses, og om modellens rapporterte kontekstlengde er forventet.

**C# leverandørbevisst modellvalg**

> **Tittel:** TensorRT RTX-varianten ble valgt etter at oppsettet av CUDA-leverandøren mislyktes
>
> På Windows x64 med Foundry Local C# SDK 2.5.0 mislyktes nedlastingen av CUDA-leverandøren, mens andre leverandører ble registrert. Standardoppslaget `phi-3.5-mini` valgte en TensorRT RTX-variant, som deretter ikke kunne lastes fordi `onnxruntime-genai-cuda.dll` manglet. Vennligst presiser hvordan applikasjoner bør velge en brukbar variant etter delvis oppsett av leverandører.

**Dokumentasjonslenke for egendefinerte modeller**

> **Tittel:** Veiledningen for kompilering av egendefinerte modeller lenker til utilgjengelige Olive-oppskrifter
>
> Veiledningen for kompilering av egendefinerte modeller i Foundry Local lenker til et repositorium med Olive-oppskrifter som returnerte HTTP 404 da det ble kontrollert. Bekreft hvor oppskriftene finnes nå, og oppdater lenken. Workshopen lenker til Olive-dokumentasjonen som et midlertidig alternativ.

**Varighetsmetadata for JavaScript-lyd**

> **Tittel:** Presiser varighetsmetadataene som returneres av innebygd lydtranskripsjon
>
> I en kontroll på Windows x64 som bare brukte hurtigbufferen, med Foundry Local JavaScript SDK 2.5.0 og `whisper-tiny`returnerte en kort WAV-fil transkripsjonstekst uten at noen lydvarighet ble observert. Bekreft om varighetsmetadata forventes, og dokumenter i så fall hvordan de kan hentes. Gjenskap problemet med gjeldende SDK før rapporten sendes inn.

**Utelatelser ved lange Whisper-lydopptak**

> **Tittel:** Whisper medium kan utelate det meste av en lydforespørsel på 30 sekunder
>
> På Windows x64 med Python SDK 2.5.0 og `openai-whisper-medium-generic-cpu:4`returnerte intervallet på 30–60 sekunder i workshopens `zava-full-project-walkthrough.wav` bare `the` med engelsk-alternativet. To separate forespørsler på 15 sekunder for det samme intervallet returnerte betydelig mer tale. De uendrede Python- og JavaScript-eksemplene utelot også passasjer i de fullstendige resultatene sine. Undersøk forventet forespørselslengde, og om denne atferden er spesifikk for modellvarianten eller kjøretiden. Dette er et utkast; det ble ikke sendt inn noe oppstrømsproblem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->