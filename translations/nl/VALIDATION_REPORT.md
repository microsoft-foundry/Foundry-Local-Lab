# Validatierapport: SDK- en contentvernieuwing

## Reikwijdte en samenvatting

Dit rapport behandelt de Foundry Local-workshop, voorbeelden en implementatiebronnen op basis van Engelse bronteksten. Het beschrijft de uitgevoerde controles en de onderdelen die niet konden worden gevalideerd. Gegenereerde vertalingen zijn uitgesloten.

- De Python-, JavaScript- en C# SDK-voorbeelden en Engelstalige richtlijnen bijgewerkt; gegenereerde vertalingen zijn niet bewerkt.
- Op Windows x64 werden verschillende Python-voorbeelden uitgevoerd met een gecachet klein model. De evaluaties met het standaardmodel voltooiden in alle drie de tracks beide scorekaarten van vijf gevallen; de uiteindelijke antwoorden van Python en JavaScript voor toolaanroepen waren onjuist, ondanks geslaagde toolaanroepen.
- Python-regressietests en JavaScript-tests voor toolaanroepen op basis van mocks zijn geslaagd. Alle drie de C# projecten slaagden voor strikte builds nadat Agent Framework 1.28.0 voor het hoofdproject was geselecteerd. Afzonderlijke JavaScript-uitvoeringen testten de SDK, toolaanroepen en een begrensde Zava-pijplijn met een gecachet model.
- macOS, Windows ARM64/NPU, conversie van aangepaste modellen, volledige dekking van het standaardmodel en de volledige Zava-gebruikersinterfacepijplijn blijven niet geverifieerd.

## Testomgeving

De waargenomen live-uitvoeringen gebruikten Windows x64 op een Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 en de Python SDK 2.5.0. Python Agent Framework was `1.0.0b261106`, en de OpenAI Python SDK was 2.54.0. Het geïnstalleerde workshopmanifest staat een reeks versies toe; dit zijn de daadwerkelijk geteste versies.

Het Python SDK 2.3.1-wheelbestand, de minimumversie volgens het manifest, declareert de audio-imports die door het Whisper-voorbeeld worden gebruikt. Deze statische controle bewijst niet dat het voorbeeld met deze oudere versie kan worden uitgevoerd.

Bij de JavaScript-controles werden Node.js 24.24.0 en de OpenAI JavaScript SDK 4.104.0 gebruikt. De eerste uitvoeringen gebruikten Foundry Local JavaScript SDK 1.2.4. Bij latere controles met alleen de cache werden SDK 2.5.0, ONNX Runtime 1.32.0 en ONNX Runtime GenAI 0.20.0 afzonderlijk in tijdelijke sessieopslag hersteld. De C# buildcontroles gebruikten .NET SDK 10.0.405.

Bij eerdere live Python-chattests werden de modelalias en cache in het geheugen overschreven om het gecachete `qwen2.5-0.5b` CPU-model te gebruiken. De voorbeeldbestanden gebruiken nog steeds standaard hun gedocumenteerde aliassen. Geslaagde Whisper-tests gebruikten `whisper-tiny`, niet het standaardmodel van het voorbeeld `whisper-medium`; latere pogingen met het standaardmodel worden hieronder vermeld.

De live-uitvoeringen van C# gebruikten een sessielokale kopie van het hoofdproject met dezelfde afhankelijkheden als het workshopproject. Die kopie gebruikte gecachete `qwen2.5-0.5b` of `whisper-tiny` CPU-modellen, sloeg downloads van uitvoeringsproviders over en stopte met een foutmelding in plaats van een ontbrekend model te downloaden. Deze tests valideren de standaardaliassen of de ongewijzigde opstartconfiguratie niet.

In die kopie `dotnet run --no-build --project <copy> -- <command>` werd met succes uitgevoerd voor `chat`, `rag`, `agent`, `multi`, `toolcall` en `whisper` (met `samples/audio/zava-customer-inquiry.wav` uitdrukkelijk doorgegeven). De `eval` opdracht stopte na zes resultaten vanwege ongeldige JSON voor de beoordelaar. Succesvolle procesafsluitingen bewijzen niet dat de antwoorden kwalitatief goed zijn.

De C# capstoneconsole is ook getest in een sessielokale kopie met het gecachete kleine model, uitgeschakelde downloads en nieuwe pogingen, en kortere prompts en tokenlimieten. De pijplijn werd voltooid, maar het artikel was afgebroken en bevatte onjuiste beweringen. De kopie is gebouwd zonder SourceLink-metadata omdat deze zich buiten een Git-checkout bevond; het daadwerkelijke project was al geslaagd voor een strikte build.

Bij de live JavaScript-uitvoeringen werden geïsoleerde kopieën en een lokale kopie van `qwen2.5-0.5b`gebruikt. Voor de capstone vervingen de kopieën de standaardalias door dat CPU-model, vereisten ze een reeds gecachet model, schakelden ze downloads en nieuwe pogingen uit en verkortten ze prompts en tokenlimieten. De webkopie gebruikte ook een tijdelijke loopbackpoort. De begrensde CLI-pijplijn werd herhaald met SDK 2.5.0. Deze uitvoeringen bewijzen niet hoe het standaardmodel zich gedraagt, noch valideren ze de volledige feedbacklus of de algehele antwoordkwaliteit.

## Inventaris

De inventaris omvat bijgehouden bestanden met Engelse bronteksten en vermeldt gerichte tests, geen uitgebreide testdekking. De datums van de laatste commit hebben betrekking op deze branch. Gegenereerde vertalingen en vertaalde afbeeldingen zijn uitgesloten.

| Pad | Type | Taal/runtime | Afhankelijkhedenbestand | Tests | Laatste commit |
|---|---|---|---|---|---|
| `.gitignore` | Configuratie | Diverse | — | N/A | 2026-03-10 |
| `AGENTS.md` | Documentatie | Markdown/tekst | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Documentatie | Markdown/tekst | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Documentatie | Markdown/tekst | — | N/A | 2026-12-13 |
| `LICENSE` | Documentatie | Markdown/tekst | — | N/A | 2026-03-06 |
| `README.md` | Documentatie | Markdown/tekst | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Documentatie | Markdown/tekst | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Nee | 2026-12-13 |
| `csharp/BasicChat.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Nee | 2026-12-13 |
| `csharp/MultiAgent.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Nee | 2026-12-13 |
| `csharp/Program.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Nee | 2026-03-11 |
| `csharp/RagPipeline.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Nee | 2026-12-13 |
| `csharp/SingleAgent.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Nee | 2026-12-13 |
| `csharp/ToolCalling.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Nee | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Voorbeeld | .NET | `csharp/csharp.csproj` | Gericht | 2026-12-13 |
| `csharp/csharp.csproj` | Configuratie | .NET | `csharp/csharp.csproj` | Nee | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Bron | Afbeelding | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Bron | Afbeelding | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Bron | Afbeelding | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Bron | Afbeelding | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Bron | Afbeelding | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Bron | Afbeelding | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Bron | Afbeelding | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Bron | Afbeelding | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Bron | Afbeelding | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Voorbeeld | Node.js | `javascript/package.json` | Gericht | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Voorbeeld | Node.js | `javascript/package.json` | Nee | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Voorbeeld | Node.js | `javascript/package.json` | Nee | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Voorbeeld | Node.js | `javascript/package.json` | Gericht | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Voorbeeld | Node.js | `javascript/package.json` | Gericht | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Voorbeeld | Node.js | `javascript/package.json` | Nee | 2026-12-13 |
| `javascript/foundry-local.mjs` | Voorbeeld | Node.js | `javascript/package.json` | Nee | 2026-12-13 |
| `javascript/package.json` | Configuratie | Node.js | `javascript/package.json` | Nee | 2026-12-13 |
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
| `package.json` | Configuratie | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Voorbeeld | Python | `python/requirements.txt` | Gericht | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Voorbeeld | Python | `python/requirements.txt` | Nee | 2026-12-13 |
| `python/foundry-local-rag.py` | Voorbeeld | Python | `python/requirements.txt` | Nee | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Voorbeeld | Python | `python/requirements.txt` | Gericht | 2026-12-13 |
| `python/foundry-local-whisper.py` | Voorbeeld | Python | `python/requirements.txt` | Gericht | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Voorbeeld | Python | `python/requirements.txt` | Nee | 2026-12-13 |
| `python/foundry-local.py` | Voorbeeld | Python | `python/requirements.txt` | Nee | 2026-12-13 |
| `python/requirements.txt` | Configuratie | Python | `python/requirements.txt` | Nee | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/V | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/V | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/V | 2026-12-13 |
| `samples/audio/README.md` | Bron | Audio/documentatie | Zie de audio-README | Nee | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Zie de audio-README | Gericht | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Bron | Audio/documentatie | Zie de audio-README | Nee | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Bron | Audio/documentatie | Zie de audio-README | Nee | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Bron | Audio/documentatie | Zie de audio-README | Nee | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Bron | Audio/documentatie | Zie de audio-README | Nee | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Bron | Audio/documentatie | Zie de audio-README | Nee | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Bron | Audio/documentatie | Zie de audio-README | Nee | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/V | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/V | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configuratie | .NET | `csharp/csharp.csproj` | N/V | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/V | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nee | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nee | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nee | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nee | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | App | Python | `zava-creative-writer-local/src/api/requirements.txt` | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configuratie | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nee | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configuratie | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nee | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | App | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configuratie | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nee | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Gericht | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nee | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nee | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configuratie | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nee | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nee | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nee | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nee | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Gericht | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | App | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nee | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/V | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/V | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/V | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/V | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | Browser | — | Nee | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | Browser | — | Nee | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | Browser | — | Nee | 2026-03-11 |

Geen `.github/` directory, repository-CI-workflow, Dependabot-configuratie, CodeQL-workflow, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` of `CONTRIBUTING.md` is aangetroffen in de checkout. Repositoryinstellingen en beveiligingsfuncties op organisatieniveau zijn niet gecontroleerd.

## Overzicht van labs en code

| Onderdeel | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-oefeningen | CLI-oefeningen | CLI-oefeningen |
| 2–3: SDK en chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Eén agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Meerdere agents | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava-eindproject | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluatie | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Aangepaste modellen | Labopdrachten en inlinevoorbeelden | Labopdrachten en inlinevoorbeelden | Labopdrachten en inlinevoorbeelden |
| 11: Toolaanroepen | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Webinterface | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Afronding | Samenvatting | Samenvatting | Samenvatting |

Onderdeel 12 deelt de bestanden in `zava-creative-writer-local/ui/`. Onderdeel 9 gebruikt `samples/audio/`. Onderdelen 1, 10 en 13 hebben niet in elke taal een afzonderlijk voorbeeldbestand. De toegewezen bestanden bestaan; deze controle stelt niet vast of elk codefragment is uitgevoerd.

## Resultaten per onderdeel en traject

| Onderdeel | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-versie-, catalogus- en modelinformatieopdrachten waargenomen op Windows. De standaard interactieve modeluitvoering is niet opnieuw gecontroleerd. | Dezelfde CLI. | Dezelfde CLI. |
| 2–3: SDK en chat | SDK-beheerder, modelladen, dynamisch gevonden endpoint en gestreamde chat zijn uitgevoerd met het gecachete kleine model. | Een cache-only kopie van het native ch voorbeeld uit SDK 2.5.0 streamde een antwoord. De standaardalias is tijdens die uitvoering niet getest en het antwoord bevatte feitelijke fouten. | Het standaardchatvoorbeeld is na het instellen van de provider succesvol uitgevoerd. |
| 4: RAG | Het voorbeeld is uitgevoerd met het gecachete kleine model. De kwaliteit van de uitvoer is niet systematisch beoordeeld. | Een begrensde kopie van SDK 2.5.0 is met het gecachete model uitgevoerd, maar bevatte installatiegegevens die niet in de opgehaalde context stonden. | Het standaard-RAG-voorbeeld is na het instellen van de provider uitgevoerd; de kwaliteit van de grounding is niet systematisch beoordeeld. |
| 5–6: Agents | De voorbeelden voor één agent en meerdere agents zijn uitgevoerd met het gecachete kleine model. Er zijn volledige en gestreamde antwoorden van Agent Framework waargenomen; een sessie van twee beurten herinnerde zich de naam die in de eerste beurt was opgegeven. | Begrensde kopieën van SDK 2.5.0 hebben aanroepen voor één agent en meerdere agents met het gecachete model voltooid; de uitvoer van meerdere agents was afgekapt. | De standaardvoorbeelden voor één agent en meerdere agents zijn na het instellen van de provider voltooid; de kwaliteit van de uitvoer is niet systematisch beoordeeld. |
| 7: Zava-eindproject | Gemockte agenttests omvatten acceptatie en twee revisierondes. De volledige live-API-pijplijn is niet uitgevoerd. | Een begrensde CLI-kopie met gecachet model heeft onderzoek, productopzoeking, schrijven en redigeren voltooid met SDK 2.5.0. Standaardinstellingen en revisies zijn niet getest. | Een begrensde consolekopie met gecachet model heeft de pijplijn voltooid. Het artikel was afgekapt en bevatte onjuistheden; standaardinstellingen en revisies blijven ongeverifieerd. |
| 8: Evaluatie | Het standaardmodel heeft beide scorekaarten van vijf gevallen voltooid. Een eerdere uitvoering met het kleine model stopte na zeven resultaten vanwege ongeldige uitvoer van de beoordelaar. | Het standaardmodel heeft beide scorekaarten van vijf gevallen voltooid. Een eerdere begrensde uitvoering met het kleine model stopte na één resultaat vanwege ongeldige uitvoer van de beoordelaar. | Nadat het instellen van de provider was geslaagd, heeft het standaardmodel beide scorekaarten van vijf gevallen voltooid. Een eerdere uitvoering met het gecachete model stopte na zes resultaten vanwege ongeldige uitvoer van de beoordelaar. |
| 9: Whisper | Het standaard `whisper-medium` voorbeeld gaf tekst terug voor alle zes WAV-bestanden met chunking, maar het lange transcript bevatte weglatingen. De nauwkeurigheid van het volledige transcript is niet beoordeeld. | Het standaard `whisper-medium` voorbeeld gaf tekst terug voor alle zes WAV-bestanden met chunking, maar het lange transcript bevatte weglatingen. De nauwkeurigheid van het volledige transcript is niet beoordeeld. | Een voor de CPU geselecteerde `whisper-medium` validatiekopie transcribeerde alle zes bestanden in de onderstaande vergelijking. De standaard CUDA-variant werd geladen, maar de transcriptie van het eerste bestand mislukte omdat runtime-afhankelijkheden niet beschikbaar waren. |
| 10: Aangepaste modellen | Conversie, registratie en inferentie van Qwen3 zijn niet uitgevoerd. | Inferentie van aangepaste modellen niet uitgevoerd. | Inferentie van aangepaste modellen niet uitgevoerd. |
| 11: Toolaanroepen | Het gecachete model vroeg om `get_weather`; het uiteindelijke antwoord beweerde ten onrechte dat er een fout was opgetreden. | Tests op basis van mocks omvatten het gesprek met het toolresultaat en een rechtstreeks antwoord. Een uitvoering met het gecachete model en SDK 2.5.0 vroeg om `get_weather`, maar het uiteindelijke antwoord beweerde ten onrechte dat er een fout was opgetreden. | De validatiekopie vroeg om `get_weather`, maar het uiteindelijke antwoord beweerde ten onrechte dat er een fout was opgetreden. |
| 12: Webinterface | Een standaarduitvoering van FastAPI streamde geldige NDJSON en tekst van de schrijver in Edge, maar bereikte de editor niet binnen tien minuten. | Een standaarduitvoering van de webapp streamde geldige NDJSON en tekst van de schrijver in Edge, maar bereikte de editor niet binnen tien minuten. | Een standaarduitvoering van de webapp streamde geldige NDJSON in Edge en bereikte een door de editor aangevraagde revisie. Het volgende antwoord van de editor was ongeldig en de UI gaf een fout weer; alle badges bleven desondanks `done`. Succesvolle voltooiing is niet geverifieerd. |

Onderdeel 13 en de resterende ongewijzigde workshopinhoud vielen buiten deze gerichte vernieuwingscontrole. De status 'niet uitgevoerd' betekent niet dat het resultaat geslaagd is.

### Aanvullende controles met het standaardmodel

Deze controles zijn uitgevoerd op Windows x64 met downloads van modellen en uitvoeringsproviders ingeschakeld. Ze stellen de resultaten op andere platforms of hardware niet vast.

| Gebied | Waargenomen resultaat |
|---|---|
| Python-chat en RAG | De gedocumenteerde `phi-3.5-mini` chat- en RAG-voorbeelden leverden antwoorden op. Omgeleide chatuitvoer mislukte aanvankelijk vanwege de Windows-consolecodering; het instellen van `PYTHONUTF8=1` zorgde ervoor dat de chat kon worden voltooid. De kwaliteit van de RAG-antwoorden is niet systematisch beoordeeld. |
| Python-toolaanroepen | Het standaard `qwen2.5-0.5b` voorbeeld vroeg om de weertool, maar gaf een onjuist uiteindelijk antwoord. Een kopie met alleen een lokale wijziging van de prompt vroeg om de bevolkings-tool en gaf 8,8 miljoen terug. Omgeleide uitvoer vereiste UTF-8. |
| Python-toolaanroepen / Qwen3 | Kopieën in het geheugen met `qwen3-0.6b` vroegen voor hun respectieve prompts om de weer- en bevolkingstools. Beide gaven aanvankelijk lege uiteindelijke antwoorden. Een latere weerrun met het bijgewerkte voorbeeld toonde het toolresultaat en eindigde met een expliciete foutmelding voor een leeg antwoord. |
| Python-toolaanroepen / Phi-4-mini | Een kopie in het geheugen met `phi-4-mini` heeft het model gedownload en geladen, maar gaf als rechtstreeks antwoord een tekstueel JSON-functieverzoek terug in plaats van een gestructureerde toolaanroep. De tool is niet uitgevoerd. |
| Python-agent en FastAPI | De eerste starts met de standaardinstellingen mislukten na fouten met het catalogustransport en meldden dat het geselecteerde model niet was gevonden. Dit bewijst niet dat de aliassen niet bestaan. Bij een latere FastAPI-poging werd het standaardmodel geladen en de gedeelde UI weergegeven in headless Edge. Het artikelverzoek gaf HTTP 200 en 789 geldige NDJSON-records terug, inclusief gestreamde schrijverstekst; de badges voor onderzoeker en marketing bereikten `done`, terwijl die voor schrijver op `running` en die voor redacteur op `waiting`bleef staan. Het verzoek was na tien minuten nog niet voltooid, dus de feedbacklus van de evaluator is niet geverifieerd. |
| Python Whisper | De eerste standaard `whisper-medium` uitvoering mislukte na fouten met het catalogustransport. Een latere poging met beveiligingscontrole downloadde het model, gaf tekst terug voor alle zes WAV-bestanden en werd succesvol afgesloten; het langste bestand werd opgesplitst in negen chunks, maar de uitvoer liet aanzienlijke passages weg. De nauwkeurigheid van de volledige transcriptie is niet beoordeeld. |
| Python-evaluatie | Nadat een eerste uitvoering wegens geheugendruk was gestopt, voltooide een uitvoering met beveiligingscontrole van het standaard `phi-3.5-mini` CPU-model beide scorekaarten met vijf gevallen. De gecombineerde basisscore was 0.95 en de gespecialiseerde score was 0.97; de modelbeoordelaar gaf alle tien antwoorden een score van 5/5. Deze automatische scores stellen de kwaliteit van de antwoorden niet vast. |
| JavaScript-chat | Het standaard `phi-3.5-mini` model is gedownload en geladen, maar native generatie mislukte bij het toewijzen van een key-value-cache voor de context van 131,072 tokens van het model. Bij een nieuwe poging met een lagere uitvoerlimiet werd een antwoord gegenereerd, maar de uitvoering werd gestopt voordat het afsluiten was bevestigd, omdat gelijktijdige controles het beschikbare geheugen bijna volledig opgebruikten. Een verdere poging met beveiligingscontrole werd gestopt toen het vrije geheugen onder de veiligheidsdrempel zakte. De limiet is niet als oplossing geverifieerd. |
| JavaScript-evaluatie | Het standaard `phi-3.5-mini` model voltooide beide scorekaarten met vijf gevallen. De gecombineerde basisscore was 0.95 en de gespecialiseerde score was 0.97; de modelbeoordelaar gaf alle tien antwoorden een score van 5/5. Deze automatische scores stellen de kwaliteit van de antwoorden niet vast. |
| JavaScript-toolaanroepen | Het standaard `qwen2.5-0.5b` voorbeeld vroeg de weertool aan en toonde het gesimuleerde resultaat, maar het uiteindelijke antwoord beweerde ten onrechte dat er een fout was opgetreden. |
| JavaScript-toolaanroepen / Qwen3 | Een geïsoleerde kopie waarin alleen de alias was gewijzigd in `qwen3-0.6b` vroeg de weertool aan en toonde het resultaat, en werd vervolgens afgesloten met de nieuwe expliciete foutmelding voor een leeg antwoord. |
| JavaScript-toolaanroepen / Phi-4-mini | Een geïsoleerde kopie waarin alleen de alias was gewijzigd in `phi-4-mini` werd gestopt nadat het downloaden van het model niet binnen acht minuten was voltooid. Toolaanroepen zijn niet getest. |
| JavaScript Whisper | Het standaardvoorbeeld gebruikte `openai-whisper-medium-generic-cpu:4`, gaf tekst terug voor alle zes WAV-bestanden en werd succesvol afgesloten. De langste opname werd opgesplitst in negen chunks; de uitvoer bevatte weglatingen en de nauwkeurigheid van de volledige transcriptie is niet beoordeeld. |
| JavaScript-web | De standaardbackend mislukte aanvankelijk na fouten met het catalogustransport; bij een nieuwe poging werd het standaard-CPU-model geladen en de gedeelde UI weergegeven in headless Edge. Het artikelverzoek gaf HTTP 200 en 724 geldige NDJSON-records terug, inclusief gestreamde schrijverstekst; de badges voor onderzoeker en marketing bereikten `done`, terwijl die voor schrijver op `running` en die voor redacteur op `waiting`bleef staan. Het verzoek was na tien minuten nog niet voltooid, dus de feedbacklus van de evaluator is niet geverifieerd. |
| C# chat, RAG en agents | De eerste chatconfiguratie mislukte toen de SDK een TensorRT RTX-model selecteerde na een mislukte download van de CUDA-provider. Nadat de providerconfiguratie succesvol was voltooid, werden de ongewijzigde `chat`, `rag`, `agent` en `multi` commando's voltooid met `phi-3.5-mini-instruct-trtrtx-gpu:2`. De kwaliteit van de uitvoer is niet systematisch beoordeeld. |
| C# web | Een eerste uitvoering selecteerde een TensorRT RTX-variant nadat het downloaden van de CUDA-provider was mislukt; het laden van het model mislukte omdat de CUDA-bibliotheek ontbrak. Bij een latere poging werd de providerconfiguratie voltooid en de UI weergegeven in headless Edge. Het artikelverzoek gaf HTTP 200 en 3,016 geldige NDJSON-records terug. De redacteur vroeg om een herziening, waarna onderzoek en schrijven opnieuw werden uitgevoerd, maar het volgende antwoord van de redacteur was ongeldig en de UI toonde een fout terwijl alle vier badges op `done`. |
| C# toolaanroepen | Bij een latere uitvoering werd gemeld dat de configuratie van de uitvoeringsprovider succesvol was voltooid en werd het standaard `qwen2.5-0.5b` gedownload, maar de geselecteerde OpenVINO NPU-variant kon niet worden geladen omdat een experimentele ONNX Runtime-functie niet beschikbaar was. De toolaanroep en het uiteindelijke antwoord werden niet bereikt. |
| C# evaluatie | Nadat was gemeld dat de configuratie van de uitvoeringsprovider succesvol was voltooid, voltooide het standaard `phi-3.5-mini-instruct-trtrtx-gpu:2` model beide scorekaarten met vijf gevallen. De gecombineerde basisscore was 0.93 en de gespecialiseerde score was 0.94; de modelbeoordelaar gaf alle tien antwoorden een score van 5/5. Deze automatische scores stellen de kwaliteit van de antwoorden niet vast. |
| C# Whisper | Het standaard `whisper-medium` downloaden en `openai-whisper-medium-cuda-gpu:3` laden slaagden nadat de provider was geconfigureerd. De transcriptie mislukte bij het eerste WAV-bestand: de runtime meldde dat `nvrtc64_120_0.dll` ontbrak en gaf een cuDNN Flash Attention-grafiekfout. |
| Part 10-builder | `onnxruntime-genai` 0.20.0 is geïnstalleerd, maar de builder-help mislukte omdat `onnx_ir` ontbrak. Bij het installeren van de builder-vereisten vanaf de geconfigureerde pakketbron traden TLS-time-outs en een afwijking in de pakketintegriteit op. Een daaropvolgende nieuwe poging mislukte opnieuw bij de integriteitscontrole; deze is niet omzeild. De configuratie van het Hugging Face-model was bereikbaar, maar conversie, cache-registratie en inferentie zijn niet uitgevoerd. |

### Vervolgonderzoek naar lange audio in deel 9

Bij de oorspronkelijke uitvoeringen met de standaardinstellingen lieten Python en JavaScript allebei aanzienlijke passages weg uit `zava-full-project-walkthrough.wav` ondanks dat de laatste zin werd afgedrukt. Bij een afzonderlijke, begrensde controle met Python SDK 2.5.0 werd hetzelfde `openai-whisper-medium-generic-cpu:4` modelvariant en de Engelse optie gebruikt voor het segment van 30–60 seconden van de opname. Er werd slechts `the`teruggegeven. Toen datzelfde interval werd opgesplitst in twee verzoeken van 15 seconden, kwam de formulering in de uitvoer veel beter overeen met de referentietekst van de generator. Met dit ene segment kon geen betrouwbare chunkgrootte worden vastgesteld.

Voorafgaand aan een latere A/B-uitvoering definieerde de vergelijking **geordende woordherinnering** als de langste gemeenschappelijke subsequentie van kleine ASCII-alfanumerieke woordtokens, gedeeld door het aantal tokens in de referentie in `samples/audio/generate_samples.py`. Hierbij worden hoofdletters en interpunctie genegeerd, maar gesproken getallen of productnamen niet genormaliseerd; de maatstaf meet woordoverlap, niet betekenis of feitelijke juistheid. Voor een wijziging naar 15 seconden was een verbetering van ten minste 0.05 vereist in het ongewogen gemiddelde over zes bestanden van elk voltooide traject, zonder dat een bestand met meer dan 0.02 daalde. Dit zijn praktische toetsen, geen statistische garanties.

Sessiegebonden kopieën van de Python-, JavaScript- en C# voorbeelden verwerkten de zes meegeleverde WAV-bestanden op Windows x64 met SDK 2.5.0, Engels en `openai-whisper-medium-generic-cpu:4`, eenmaal met chunks van 30 seconden en eenmaal met chunks van 15 seconden. De kopieën gebruikten een sessiegebonden modelcache; C# selecteerde expliciet de CPU-variant en sloeg providerdownloads over. De batch met chunks van 15 seconden bereikte het laatste bestand voordat de limiet van vijf minuten de uitvoering stopzette; dat bestand werd afzonderlijk voltooid in een nieuwe sessie met hetzelfde model en dezelfde chunkgrootte. De afgeronde herinneringsscores waren gelijk voor alle drie de trajecten:

| Opname | 30 seconden | 15 seconden |
|---|---:|---:|
| Klantvraag | 1.000 | 1.000 |
| Volledige projectrondleiding | 0.717 | 0.752 |
| Productbeoordeling | 0.926 | 0.543 |
| Projectplanning | 0.876 | 0.570 |
| Ondersteuningsgesprek | 0.988 | 0.988 |
| Workshopopstelling | 0.940 | 0.933 |
| **Ongewogen gemiddelde** | **0.908** | **0.798** |

De kortere chunks verbeterden de score van het lange bestand, maar verlaagden die aanzienlijk voor twee andere bestanden. De vooraf vastgestelde toets werd dus niet gehaald en de voorbeelden behouden chunks van 30 seconden. Dit zijn afzonderlijke uitvoeringen per instelling op één CPU-variant, waarbij het laatste C# bestand afzonderlijk is uitgevoerd; hiermee wordt geen algemene gelijkwaardigheid, nauwkeurigheid of oorzaak van weglatingen bewezen. Controleer volledige transcripties aan de hand van de opnamen.

### Herhaalvergelijking in deel 8

In elk traject werd één extra evaluatie met het ongewijzigde standaardmodel achtereenvolgens uitgevoerd op dezelfde Windows x64-machine, met dezelfde dataset, promptvarianten, SDK-versies en modelvarianten als de hierboven voltooide uitvoeringen. Python en JavaScript gebruikten `Phi-3.5-mini-instruct-generic-cpu:2`; C# gebruikte `phi-3.5-mini-instruct-trtrtx-gpu:2`. Alle drie de herhalingen zijn voltooid.

Voorafgaand aan de herhalingen stelde deze controle praktische toleranties vast voor de weergegeven, afgeronde scores: een absoluut verschil van maximaal 0.05 voor gecombineerde scores, 0.10 voor elke regelscores en één punt voor elke beoordelaarsscore van 1–5. De drempel voor gecombineerde scores is een toets van vijf procentpunten; de drempel voor regelscores houdt rekening met een kleine wijziging in de discrete dekking van trefwoorden, en de drempel voor de beoordelaar laat één ordinale stap toe. Dit zijn vergelijkingskeuzes, geen statistisch vastgestelde grenzen of kwaliteitsgaranties.

| Traject | Gecombineerde basisscore: eerste → herhaling | Gespecialiseerde gecombineerde score: eerste → herhaling | Vergelijking per geval |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Alle tien regelscores, beoordelaarsscores, trefwoordfracties en controles van de lengte/en verboden termen bleven ongewijzigd. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Alle tien regelscores, beoordelaarsscores, trefwoordfracties en controles van de lengte/en verboden termen bleven ongewijzigd. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Zeven van de tien regelscores veranderden; drie overschreden de tolerantie van 0.10 per geval. Alle tien beoordelaarsscores bleven 5/5 en de lengtecontroles bleven ongewijzigd. Eén controle op verboden termen veranderde van niet geslaagd naar geslaagd. |

Voor C#, veranderden de regelscores als volgt: basisgevallen 2: 0.87 → 1.00, 3: 0.93 → 0.87 en 4: 0.87 → 1.00; gespecialiseerde gevallen 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 en 4: 0.67 → 0.93. De wijziging in de controle op verboden termen trad op bij gespecialiseerd geval 4. Alle wijzigingen in gecombineerde scores bleven binnen de toets van 0.05; de variatie per# geval overschreed bij C de toets voor regelscores, ondanks het aggregaat. De voorbeelden definiëren geen algemene slaagdrempel per geval.

Dit zijn waarnemingen uit twee uitvoeringen per traject, geen bewijs voor algemene reproduceerbaarheid of feitelijke juistheid. Gelijke weergegeven scores tonen niet aan dat de modelantwoorden identiek zijn.

## Controles en beperkingen

| Controle | Resultaat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Vijftien gerichte Python-tests zijn geslaagd, waaronder tests voor de uitvoer van toolresultaten en de afhandeling van lege antwoorden, foutafhandeling in de audiogenerator, het parsen van beoordelaarsuitvoer, het opdelen van lange WAV-bestanden in chunks, het opruimen van schrijversstreams en de opmaak van herzieningen door de orchestrator. |
| Regressiecontroles voor capstone-editor | Twee Python-tests, twee JavaScript-tests en een C# -harnas bestrijken geaccepteerde, herziene en onjuist opgemaakte beslissingen van de redacteur. De Python- en JavaScript-tests bestrijken ook foutgebeurtenissen bij het eerste verzoek en bij herzieningen. Beide C# -capstoneprojecten zijn gebouwd waarbij waarschuwingen als fouten worden behandeld. |
| Regressiecontroles voor WAV-chunking | Negen geconfigureerde cross-tracktests zijn geslaagd, waaronder controles van de zes meegeleverde WAV-headers, canonieke en opgevulde chunks, behoud van PCM-bytegegevens en afwijzing van ongeldige invoer in JavaScript en C#. De JavaScript-only-uitvoering slaagde voor vier tests en sloeg vijf cross-trackgevallen over omdat de testharnassen niet waren geconfigureerd. |
| Python-compilatie | Alle 20 bijgehouden Python-bronbestanden in het Engels zijn gecompileerd met geïsoleerde, korte uitvoerpaden. |
| Python-web-sanitycheck | Met gemockte agents retourneerde een FastAPI-testclient de overeenkomende gedeelde UI-bestanden en 30 geldige NDJSON-records voor een artikelverzoek met twee herzieningen. Hierbij is geen live model of browser gebruikt. |
| `node --test` voor de tests van toolaanroepen en evaluatie | Vijf tests zijn geslaagd met een geïsoleerde installatie van SDK 2.5.0, waaronder de toegevoegde regressietest voor lege antwoorden; de API-antwoorden waren gemockt. |
| JavaScript-afhankelijkheidscontroles | Tijdelijke installaties van beide JavaScript-manifesten losten SDK 2.5.0 en de gedeclareerde afhankelijkheidsbeperkingen op. Adviescontroles voor beide opgeloste afhankelijkheidsgrafieken meldden geen bevindingen; het is onbekend of de adviesbronnen volledig zijn. Er zijn geen lockbestanden voor de repository gegenereerd. |
| `node --check` | Alle 18 JavaScript-bestanden slaagden voor syntaxcontroles. Nadat de overeenkomende native payload was teruggezet in een tijdelijke omgeving, startten een geïsoleerde SDK-test en geselecteerde uitvoeringen met modellen uit de cache succesvol. |
| JavaScript-web-sanitycheck | Een geïsoleerde kopie startte met `node --no-warnings server.mjs` en een model uit de cache. Een begrensde `POST /api/article` gaf 200 terug met pipeline- en gedeeltelijke schrijversgebeurtenissen. Na de reparatie van het pad gaven `GET /` en `GET /app.js` 200 terug en kwamen ze overeen met de gedeelde UI-bestanden; de POST is niet opnieuw uitgevoerd. |
| `dotnet build -warnaserror` | Beide capstoneprojecten zijn hersteld en gebouwd na een update van de buildafhankelijkheid. Het hoofdproject is hersteld en gebouwd met Agent Framework 1.28.0 en OpenAI 2.15.0. Versie 1.29.0 was geselecteerd als de nieuwste stabiele release, maar was niet beschikbaar via de geconfigureerde bron (`NU1102`); het runtimegedrag is niet geverifieerd. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | De opdracht heeft geen kwetsbare pakketten gemeld op basis van de huidige bronnen. Dit toont niet aan dat de bronnen een volledige database met beveiligingsadviezen bevatten. |
| Compatibiliteitsbuild van het hoofdproject | Een sessielokale kopie gebouwd met de catalogus van deel 2, de conversatie van deel 5 en de headlineteksten van deel 6, met Agent Framework 1.28.0. Een afzonderlijke testharnas doorstond 12 judge-parsergevallen tegen deze kopie. |
| C# controle zonder RID | Op Windows x64 is een sessielokale projectkopie met de `RuntimeIdentifier` eigenschap verwijderd gebouwd met waarschuwingen als fouten. Vervolgens is chat met een gecachet model uitgevoerd met SDK 2.5.0; ARM64 en macOS zijn niet geverifieerd. |
| Ruff | De Python-voorbeelden, tests, audiogenerator en capstone-API doorstonden `ruff check` na het oplossen van negen bevindingen. |
| Documentatie | Een controle van lokale Markdown- en HTML-links, afbeeldingsverwijzingen en lokale ankers leverde geen fouten op bij 136 verwijzingen. Na het herstellen van de platformlink reageerden 58 openbare URL's en de bijbehorende ankers succesvol. Negen lokale voorbeelden, drie XML-naamruimte-identificaties en één URL van een pakketservice zijn uitgesloten. De controle omvat niet elke Markdown-linknotatie en voert niet elk fragment uit. |
| Afbeeldings- en audioassets | Alle 18 bijgehouden afbeeldingen zijn als SVG geparseerd of slaagden voor PNG CRC- en afbeeldingsstroomcontroles. Alle zes bijgehouden WAV-bestanden hadden leesbare headers. Een tijdelijke Windows-uitvoering genereerde zes WAV-bestanden met pyttsx3 2.99; het bijgewerkte script genereerde en controleerde afzonderlijk één korte WAV en sloeg deze bij een tweede uitvoering correct over. |
| Mermaid CLI | Een tijdelijke installatie van het rootmanifest met scripts uitgeschakeld heeft met een bestaande lokale Edge-browser een klein testdiagram naar SVG gerenderd. De repository bevat geen bijgehouden `.mmd` bronbestanden. |
| Gegenereerde assets | Er zijn geen vertaalde bestanden, modelassets of gegenereerde audio opgenomen in de commits voor deze vernieuwing. |
| NPU-validatiescript | `tests/validate-npu-workaround.tests.ps1` slaagde voor gesimuleerde succes- en foutgevallen in Windows PowerShell en PowerShell 7. Op Windows x64 stopte de echte preflight bij `NU1102` voordat voorbeelden werden uitgevoerd; uitvoering op de NPU is niet vastgesteld. |

Het eerste Python Whisper-verzoek zonder chunking kapte een opname van 34,9 seconden af. Met chunking bereikte een opname van 251,8 seconden de laatste zin. Alle drie de tracks leverden tekst op voor alle zes meegeleverde opnamen met validatiekopieën die uitsluitend de cache gebruikten `whisper-tiny` Dit is bewijs voor een verbeterde dekking, geen volledige test van transcriptiekwaliteit of pariteit tussen talen. JavaScript en C# lokaliseren nu RIFF-indelings- en datachunks; Python gebruikt de standaard `wave` parser.

Voor de controles met zes bestanden waren de opdrachten `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` en `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. De kopieën gebruikten de meegeleverde WAV-map en het gecachete CPU-model en weigerden modeldownloads; de standaard `whisper-medium` configuratie is niet getest. De volledige JavaScript-testdetectie werd geblokkeerd door ontbrekende afhankelijkheden in de checkout bij twee andere tests; de gerichte WAV- en editortests slaagden.

De evaluatievoorbeelden accepteren nu een kale JSON-score of een expliciet herkenbare score in niet-JSON-tekst en melden wanneer de redenering ontbreekt. Andere ongeldige judge-antwoorden stoppen de uitvoering in plaats van een standaardscore te genereren. De beoordeelde labs gebruiken de bestaande workshopstructuur en voegen gerichte uitleg en kanttekeningen toe, maar voldoen niet overal aan de volledige checklist voor schrijven voor beginners, inclusief stapsgewijze codevoorbeelden en inleidingen van secties. Er is aanvullende pedagogische beoordeling nodig voordat volledige naleving van de stijlgids kan worden geclaimd.

## Status van issues en pull requests

De alleen-lezen query van 2026-12-13 leverde drie open issues, geen open pull requests en geen issues die in de voorgaande 90 dagen waren gesloten. Bij alle drie open issues ontbraken labels en toegewezen personen; #7 had meer dan 60 dagen geen activiteit. De aanbevelingen hieronder zijn geen GitHub-acties.

| Issue | Deel / taal | Categorie | Ernst | Status | Duplicaat / upstream | Aanbevolen actie |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API-wijziging | Hoog | Bevestigd aan de hand van `origin/main`: de gemelde 0.x-afhankelijkheid en imports zijn nog aanwezig. De vernieuwingsbranch migreert de voorbeelden. | — | Beoordeel de migratie voordat je besluit of je het issue sluit. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Installatie / Windows ARM64 | Hardware / installatieprogramma | Hoog | De oorspronkelijke installatiefout is niet opnieuw opgetreden op ARM64. De gemelde releaseasset gaf HTTP 200 als antwoord op een HEAD-verzoek. | Gerelateerd aan #30; onderliggende gelijkwaardigheid niet bevestigd. | Vraag om een nieuw ARM64-installatieresultaat voordat je een besluit neemt. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Installatie / Windows x64 | Installatieprogramma | Hoog | De oorspronkelijke schermafbeelding toont een 404. De gemelde releaseasset gaf HTTP 200 als antwoord op een HEAD-verzoek; er is geen nieuwe installatiepoging gedaan. | Gerelateerd aan #29; andere architectuur. | Vraag om een nieuw x64-installatieresultaat voordat je een besluit neemt. |

| PR | Titel | Type | CI | Conflicten | Risico | Aanbevolen actie |
|---|---|---|---|---|---|---|
| — | Geen open pull requests gevonden | — | — | — | — | Geen actie. |

Er zijn geen labels, opmerkingen, sluitingen of merges uitgevoerd. De issuestatussen hierboven zijn een momentopname, geen uitputtende reproductie.

## Bevindingen over inhoud en validatie

| ID | Gebied | Bevinding | Categorie | Ernst | Besluit / bewijs | Gekoppeld issue |
|---|---|---|---|---|---|---|
| C1 | Deel 8 / alle tracks | Judge-uitvoer kon Python laten crashen of stilzwijgend een standaardscore opleveren. | Defect voorbeeld | Gemiddeld | Parsing hersteld en gerichte Python- en JavaScript-tests toegevoegd. Uitvoeringen met het standaardmodel en één herhaling voltooiden beide scorecards in alle drie de tracks; eerdere uitvoeringen met een kleiner model stopten bij ongeldige judge-uitvoer. C# vertoonde variatie per geval in de herhaling; bredere reproduceerbaarheid is niet geverifieerd. | — |
| C2 | Deel 10 | De gekoppelde Olive-repository met recepten gaf HTTP 404 als antwoord. | Defecte link | Laag | De link vervangen door bereikbare Olive-documentatie; de huidige Microsoft Learn-handleiding linkt nog steeds naar de niet-beschikbare repository. Een upstreammelding is een kandidaat, maar is niet ingediend. | — |
| C3 | NPU-validatiescript | Het script gebruikte een hardgecodeerd lokaal checkoutpad en beweerde historische resultaten over apparaten, versies en uitvoering. | Script | Gemiddeld | De paden en rapportage hersteld, een buildpreflight toegevoegd en logindicatoren als niet-conclusief aangeduid. De daadwerkelijke NPU-uitvoering is nog steeds geblokkeerd. | — |
| C4 | C# / hoofdproject | Agent Framework 1.29.0 was niet beschikbaar via de geconfigureerde pakketbron. | Beschikbaarheid van afhankelijkheden | Hoog | Stabiele versie 1.28.0 geselecteerd; het daadwerkelijke project is hersteld en gebouwd, en een kopie met een gecachet model heeft de complete en streaming-aanroepen van Agent Framework uitgevoerd. Latere releases en uitvoeringen met het standaardmodel zijn niet geverifieerd. | — |
| C5 | JavaScript / alle voorbeelden en capstone | SDK-installaties met scripts uitgeschakeld bevatten niet hun volledige native runtime-payloads. | Omgeving / SDK-installatie | Hoog | De overeenkomende native payloads afzonderlijk in een tijdelijke omgeving hersteld; het opstarten van SDK 2.5.0 en geselecteerde uitvoeringen met gecachete modellen slaagden. De standaardinstallatie en overige voorbeelden zijn niet geverifieerd. | — |
| C6 | Installatie / Windows | Voor ARM64 en x64 zijn 404-fouten bij installatieprogramma's gemeld. | Model / runtime-installatie | Hoog | Beide historische asset-URL's gaven HTTP 200 als antwoord op HEAD-verzoeken; pakketinstallatie en uitvoering op ARM64 zijn niet opnieuw getest. | #29, #30 |
| C7 | Deel 12 / JavaScript | De webserver zocht de gedeelde UI onder `src` in plaats van onder de capstone-root, waardoor statische verzoeken 404 opleverden. | Defecte app | Gemiddeld | Het relatieve UI-pad gecorrigeerd; een geïsoleerde server leverde de bijbehorende HTML- en JavaScript-bestanden. | — |
| C8 | Deel 9 / audiogenerator | Het script meldde dat het met succes was voltooid, zelfs wanneer een WAV-bestand ontbrak of leeg was. | Defect script | Gemiddeld | Een fout gegenereerd bij ontbrekende of lege uitvoer, de engine bij fouten gestopt en gerichte tests toegevoegd. | — |
| C9 | Deel 9 / JavaScript | Een korte transcriptie leverde leesbare tekst op, maar meldde geen audioduur met SDK 1.2.4 en 2.5.0. | SDK / API-gedrag | Laag | Vergelijk de duurmetadata met het huidige SDK-contract voordat je een upstreammelding overweegt. | — |
| C10 | Delen 7 en 12 / Python | Revisiemeldingen waren tuples en de uiteindelijke evaluatiearrays misten regeleindes, waardoor NDJSON-framing kapotging; bovendien ontbraken de voltooiingsgebeurtenissen van de laatste revisie. | Defecte app | Gemiddeld | Framing en uiteindelijke statusgebeurtenissen hersteld; gerichte tests omvatten acceptatie, twee revisies en het gesimuleerde HTTP-antwoord. Een live uitvoering streamde geldige NDJSON, maar bereikte de editor niet binnen tien minuten. | — |
| C11 | Delen 7 en 12 / alle tracks | Ongeldige editoruitvoer werd behandeld als acceptatie, waardoor een niet-beoordeeld artikel goedgekeurd kon lijken. | Defecte app | Hoog | Ongeldige of niet-herkende beslissingen worden nu afgewezen in Python, JavaScript en beide C# applicaties; de webbackends geven een foutmelding. Gerichte offline tests omvatten elke track. | — |
| C12 | Deel 9 / JavaScript en C# | De chunkers gingen uit van een WAV-header van 44 bytes, maar bij alle zes meegeleverde opnamen begint de audiodata op byte 46. | Defect voorbeeld | Gemiddeld | RIFF-chunks parsen en PCM-frames behouden; tests tussen tracks vergelijken chunkdata byte voor byte en validatiekopieën met gecachete modellen hebben alle zes bestanden getranscribeerd. | — |
| C13 | Native JavaScript-chat | Standaard `phi-3.5-mini` genereren kon de contextcache niet toewijzen op Windows x64. | SDK / modelgedrag | Hoog | Probleemoplossingsrichtlijnen toegevoegd; met een kleinere uitvoerlimiet is geen veilige, voltooide standaardsessie aangetoond. Reproduceer en onderzoek de toewijzing van de context voordat je een upstreammelding indient. | — |
| C14 | C# / uitvoeringsproviders | De selectie van provider en model leidde tot inferentiefouten. | SDK / providerselectie | Hoog | De standaardchat en het starten van de webapp mislukten aanvankelijk nadat de CUDA-provider niet kon worden ingesteld en een TensorRT RTX-model was geselecteerd; een latere evaluatie slaagde na het instellen van de provider. De OpenVINO NPU-variant voor toolaanroepen mislukte door een niet-beschikbare experimentele runtimefunctie. Standaard-CUDA Whisper mislukte tijdens inferentie met een ontbrekende NVRTC en een cuDNN-fout. Een geïsoleerde download van de CPU-variant mislukte in alle acht kandidaatregio's, dus er is geen terugvaloptie toegevoegd. | — |
| C15 | Deel 11 / alle tracks | Het lab vroeg cursisten het antwoord met de toolresultaten te vergelijken, maar de voorbeelden toonden de geretourneerde resultaten niet. | Voorbeelduitvoer | Gemiddeld | Druk elk gesimuleerd toolresultaat af vóór het eindantwoord in alle drie de tracks. Regressietests voor Python en JavaScript slaagden, de standaarduitvoering van Python toonde het resultaat en C# slaagde voor een strikte build; live uitvoer van C# is niet geverifieerd. | — |
| C16 | Deel 11 / alle tracks | Een model kan na een toolaanroep lege antwoordtekst retourneren, terwijl de voorbeelden melden dat het proces is geslaagd of geen bruikbaar antwoord tonen. | Foutafhandeling van voorbeelden | Gemiddeld | Lege directe antwoorden of antwoorden na een toolaanroep worden nu als fouten gemeld. Gerichte Python- en JavaScript-tests omvatten beide paden, en live Qwen3-controles hebben de fout na een toolaanroep in beide tracks getest. C# slaagde voor een strikte build, maar het live antwoordpad is nog niet geverifieerd. | — |
| C17 | Deel 12 / gedeelde UI | Na een editorfout tijdens een C# revisie toonde de UI de fout, maar bleven alle vier agentbadges `done`. | Statusrapportage | Gemiddeld | Bij revisie zijn in alle tracks gebeurtenissen voor het starten van de onderzoeker toegevoegd, evenals gebeurtenissen voor het starten van de editor in de C-# en JavaScript-revisiestromen. Een deterministische JavaScript-stroom met revisie gevolgd door fout toonde de fout in Edge en liet de editorbadge achter `running`, niet `error`. Afhandeling van foutstatussen in de gedeelde UI en een geslaagde browserregressietest moeten nog worden gerealiseerd. | — |
| C18 | Deel 9 / lange audio | Standaardtranscripties van Python en JavaScript lieten aanzienlijke passages weg, hoewel ze de laatste zin bereikten. | Model / SDK-gedrag | Hoog | Een CPU-vergelijking van zes bestanden in drie tracks wees uit dat chunks van 15 seconden de score van één lang bestand verbeterden, maar die van twee andere aanzienlijk verlaagden. Chunks van 30 seconden behouden en cursistadvies toegevoegd; de oorzaak, een betrouwbare chunkstrategie en bredere pariteit zijn niet geverifieerd. | — |

Historische bekende problemen 1–3 en 5 verwijzen naar upstreammeldingen die als voltooid zijn gesloten; die sluitingen bewijzen niet dat de huidige SDK op Snapdragon-hardware is gevalideerd. Het huidige SDK 2.5.0-pakket bevat `net8.0`, `net9.0` en `netstandard2.0` assemblies. Het JavaScript Whisper-probleem is nog niet geverifieerd en heeft geen bevestigde overeenkomstige issuelink.

## Beveiligingsbeoordeling

Een vertrouwelijke, gerichte beoordeling onderzocht de vernieuwing en relevante grenzen van de repository. Daarbij is geen specifiek voor de vernieuwing misbruikbaar probleem vastgesteld. Een regex-scan van de commitpatches in de branch vond geen overeenkomsten met de geteste patronen voor privésleutels, tokens en verbindingsreeksen; binaire inhoud en niet-herkende geheimformaten zijn niet onderzocht. Bij een eerdere controle van de geschiedenis zijn 1.654 tekstblobs onderzocht, maar 611 binaire blobs en twee blobs groter dan 2 MiB overgeslagen. Geen van beide controles vervangt een speciale scan van de volledige geschiedenis op geheimen.

GitHub Advisory Database-query's omvatten 359 unieke versies uit de lokale Python-validatieomgeving en de gecachete npm- en NuGet-afhankelijkheidsgrafieken. De resultaten zijn vertrouwelijk bewaard voor beoordeling door beheerders. Dit zijn momentopnamen van opgeloste versies, geen controle van elke versie die door de manifesten is toegestaan of van alle platformspecifieke afhankelijkheden. De beveiligingsinstellingen van de repository konden niet worden vastgesteld.

## Bronnen

- [Referentie voor Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Migratiehandleiding voor Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Handleiding voor native audio van Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Handleiding voor het compileren van aangepaste modellen met Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Modelbuilder voor ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Aanbevolen vervolgstappen

1. Valideer de standaardmodellen van het hoofdproject in C# en overweeg nieuwere releases van Agent Framework nadat je de releaseopmerkingen hebt gecontroleerd.
2. Voer elk voorbeeld met een standaardmodel en alle Zava-backends uit op Windows en macOS, inclusief streaming, revisies, evaluatie, transcriptie en de kwaliteit van toolaanroepresultaten. Noteer de modelvariant en de hardware.
3. Valideer het conversie- en registratietraject van Qwen3 van begin tot eind, of vervang het door een geverifieerd, actueel recept.
4. Controleer historische bekende problemen opnieuw op de relevante hardware. Rond de afzonderlijke trajecten voor problemen, pull-aanvragen en privébeveiliging af voordat je beweert dat de hele repository is gevalideerd.
5. Voeg een modelvrije workflow voor pull-aanvragen toe op Windows en macOS die afhankelijkheden herstelt, Python compileert en lint, de gerichte Python- en JavaScript-tests uitvoert, de JavaScript-syntaxis controleert en alle drie de C# -projecten bouwt. Voeg een C# -smoketest toe.

## Actielijst voor maintainers

- **Pull-aanvragen:** In de eerdere momentopname waren geen openstaande pull-aanvragen te zien. De vernieuwde versie staat nu open als #31; beoordeel de vermelde validatiehiaten voordat je deze samenvoegt.
- **Problemen:** Vraag de melders van #29 en #30 om hun respectievelijke installaties opnieuw te proberen. Beoordeel de migratie van #7 voordat je beslist of je deze sluit. Er wordt geen sluiting of samenvoeging voorgesteld zonder bevestiging van een maintainer.
- **Upstream:** De handleiding voor aangepaste modellen op Microsoft Learn verwijst naar een niet-beschikbare repository met Olive-recepten. Meld die documentatielink upstream nadat je het juiste kanaal hebt bevestigd; er is geen upstream-probleem gemeld.
- **Communitygezondheid en beveiliging:** Overweeg de standaardrichtlijnen van Microsoft voor `SECURITY.md` en bijdragen/ondersteuning. De beveiligingsinstellingen van de repository zijn niet vastgesteld. Een maintainer moet controleren of Dependabot-waarschuwingen en beveiligingsupdates, geheimenscanning met pushbeveiliging en CodeQL moeten worden ingeschakeld, en deze zo nodig inschakelen.
- **Geheimen:** Er was geen speciale geheimenscan over de volledige geschiedenis beschikbaar, dus er kan geen conclusie worden getrokken over het roteren van geheimen.
- **Runtimes en modellen:** Voer de tests met standaardmodellen uit, met name de gevallen rond native JavaScript-toewijzing en C# -providerselectie; macOS- en NPU-tests zijn nog niet geverifieerd. Beoordeel nieuwere versies van Agent Framework afzonderlijk.

### Conceptmeldingen voor upstream

Dit zijn uitsluitend concepten voor upstreammeldingen. Controleer de juiste repository en reproduceer het gedrag voordat je een melding indient.

**Toewijzing van native JavaScript-context**

> **Titel:** Native chat met Phi-3.5 probeert standaard een grote toewijzing voor de contextcache
>
> Op Windows x64 heeft de JavaScript-SDK 2.5.0 van Foundry Local `Phi-3.5-mini-instruct-generic-cpu:2`geladen, maar `ChatSession.processStreamingRequest()` mislukte de toewijzing van een key-valuecache voor een context van 131.072 tokens. Met een uitvoerlimiet kon geen voltooide uitvoering worden geverifieerd. Licht toe hoe de toewijzing van de native context kan worden begrensd en of de gerapporteerde contextlengte van het model wordt verwacht.

**C# -providerbewuste modelselectie**

> **Titel:** TensorRT RTX-variant geselecteerd nadat de installatie van de CUDA-provider mislukte
>
> Op Windows x64 met de C# -SDK 2.5.0 van Foundry Local mislukte het downloaden van de CUDA-provider, terwijl andere providers werden geregistreerd. De standaard `phi-3.5-mini` zoekopdracht selecteerde een TensorRT RTX-variant, waarvan het laden vervolgens mislukte omdat `onnxruntime-genai-cuda.dll` ontbrak. Licht toe hoe toepassingen een bruikbare variant moeten kiezen nadat een deel van de providers is ingesteld.

**Documentatielink voor aangepaste modellen**

> **Titel:** Handleiding voor het compileren van aangepaste modellen verwijst naar niet-beschikbare Olive-recepten
>
> De handleiding voor het compileren van aangepaste modellen met Foundry Local verwijst naar een repository met Olive-recepten die bij controle HTTP 404 retourneerde. Bevestig de huidige locatie van de recepten en werk de link bij. De workshop verwijst als tijdelijke oplossing naar de Olive-documentatie.

**Metagegevens over de duur van audio in JavaScript**

> **Titel:** Verduidelijk de duurmetagegevens die native audiotranscriptie retourneert
>
> Bij een controle op alleen de cache op Windows x64 met de JavaScript-SDK 2.5.0 van Foundry Local en `whisper-tiny`retourneerde een kort WAV-bestand transcriptietekst, maar werd geen audioduur waargenomen. Bevestig of duurmetagegevens worden verwacht en documenteer zo ja hoe je deze kunt verkrijgen. Reproduceer dit met de huidige SDK voordat je een melding indient.

**Ontbrekende delen in lange Whisper-audio**

> **Titel:** Whisper medium kan het grootste deel van een audioverzoek van 30 seconden weglaten
>
> Op Windows x64 met Python-SDK 2.5.0 en `openai-whisper-medium-generic-cpu:4`leverde het interval van 30–60 seconden uit de `zava-full-project-walkthrough.wav` van de workshop alleen `the` op met de Engelse optie. Twee afzonderlijke verzoeken van 15 seconden voor hetzelfde interval leverden aanzienlijk meer spraak op. Ook lieten de ongewijzigde Python- en JavaScript-voorbeelden passages weg uit hun volledige uitvoer. Onderzoek wat de verwachte verzoeklengte is en of dit gedrag specifiek is voor de modelvariant of runtime. Dit is een concept; er is geen upstream-probleem gemeld.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->