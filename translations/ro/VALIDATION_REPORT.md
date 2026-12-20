# Raport de validare: reîmprospătarea SDK-ului și a conținutului

## Domeniu și rezumat

Acest raport acoperă atelierul Foundry Local în limba engleză, exemplele și resursele de implementare. Înregistrează verificările efectuate și domeniile care nu au putut fi validate. Traducerile generate sunt excluse.

- S-au actualizat Python, JavaScript și C# Exemplele SDK și documentația în limba engleză; traducerile generate nu au fost editate.
- Pe Windows x64, mai multe exemple Python au rulat cu un model mic din cache. Evaluările cu modelul implicit au completat ambele grile de evaluare cu cinci cazuri în toate cele trei direcții; răspunsurile finale Python și JavaScript la apelurile de instrumente au fost inexacte, deși apelurile de instrumente au reușit.
- Testele de regresie Python și testele JavaScript de apelare a instrumentelor bazate pe simulări au trecut. Toate cele trei proiecte C# au trecut compilările stricte după selectarea Agent Framework 1.28.0 pentru proiectul principal. Rulările JavaScript izolate au testat SDK-ul, apelarea instrumentelor și o conductă Zava cu limite definite și un model din cache.
- macOS, Windows ARM64/NPU, conversia modelelor personalizate, acoperirea completă cu modelul implicit și întreaga conductă a interfeței Zava rămân neverificate.

## Mediul de testare

Rulările reale observate au folosit Windows x64 pe un Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 și Python SDK 2.5.0. Python Agent Framework era `1.0.0b261106`, iar OpenAI Python SDK era 2.54.0. Manifestul atelierului instalat permite un interval de versiuni; acestea sunt versiunile testate efectiv.

Pachetul Python SDK 2.3.1, versiunea minimă din manifest, declară importurile audio folosite de exemplul Whisper. Această verificare statică nu demonstrează că exemplul rulează cu această versiune mai veche.

Verificările JavaScript au folosit Node.js 24.24.0 și OpenAI JavaScript SDK 4.104.0. Rulările inițiale au folosit Foundry Local JavaScript SDK 1.2.4. Verificările ulterioare limitate la cache au folosit SDK 2.5.0, cu ONNX Runtime 1.32.0 și ONNX Runtime GenAI 0.20.0 restaurate separat într-un director temporar al sesiunii. C# Verificările de compilare au folosit .NET SDK 10.0.405.

Testele anterioare de chat live Python au suprascris aliasul modelului și cache-ul în memorie pentru a utiliza varianta `qwen2.5-0.5b` CPU din cache. Fișierele exemplu păstrează aliasurile documentate ca valori implicite. Testele Whisper reușite au folosit `whisper-tiny`, nu valoarea implicită `whisper-medium`a exemplului; încercările ulterioare cu modelul implicit sunt consemnate mai jos.

Rulările live C# au folosit o copie locală pentru sesiune a proiectului principal, cu aceleași dependențe ca proiectul atelierului. Copia a folosit modele `qwen2.5-0.5b` sau `whisper-tiny` CPU din cache, a omis descărcările furnizorului de execuție și a eșuat în loc să descarce un model lipsă. Acestea nu validează aliasurile implicite sau configurația de pornire nemodificată.

În acea copie, `dotnet run --no-build --project <copy> -- <command>` s-a încheiat cu succes pentru `chat`, `rag`, `agent`, `multi`, `toolcall` și `whisper` (cu `samples/audio/zava-customer-inquiry.wav` transmise explicit). Comanda `eval` s-a oprit la un JSON de evaluare invalid după șase rezultate. Încheierea cu succes a proceselor nu demonstrează calitatea răspunsurilor.

Consola proiectului final C# a fost, de asemenea, testată într-o copie locală pentru sesiune, cu modelul mic din cache, descărcările și reîncercările dezactivate, precum și cu solicitări și limite de tokenuri mai scurte. Conducta s-a încheiat, dar articolul a fost trunchiat și conținea afirmații inexacte. Copia a fost compilată fără metadatele SourceLink, deoarece se afla în afara unei copii de lucru Git; proiectul propriu-zis trecuse deja o compilare strictă.

Rulările live JavaScript au folosit copii izolate și o copie locală a `qwen2.5-0.5b`. Pentru proiectul final, copiile au înlocuit aliasul implicit cu acel model CPU, au impus folosirea unui model deja existent în cache, au dezactivat descărcările și reîncercările și au scurtat solicitările și limitele de tokenuri. Copia web a folosit, de asemenea, un port loopback temporar. Conducta CLI cu limite definite a fost repetată cu SDK 2.5.0. Aceste rulări nu demonstrează comportamentul cu modelul implicit, bucla completă de feedback sau calitatea integrală a răspunsurilor.

## Inventar

Inventarul acoperă fișierele sursă în limba engleză urmărite și identifică teste specifice, nu o acoperire completă a testelor. Datele ultimului commit se referă la această ramură. Traducerile generate și imaginile traduse sunt excluse.

| Cale | Tip | Limbaj/mediu de execuție | Fișier de dependențe | Teste | Ultimul commit |
|---|---|---|---|---|---|
| `.gitignore` | Configurație | Diverse | — | N/A | 2026-03-10 |
| `AGENTS.md` | Documentație | Markdown/text | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Documentație | Markdown/text | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Documentație | Markdown/text | — | N/A | 2026-12-13 |
| `LICENSE` | Documentație | Markdown/text | — | N/A | 2026-03-06 |
| `README.md` | Documentație | Markdown/text | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Documentație | Markdown/text | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Nu | 2026-12-13 |
| `csharp/BasicChat.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Nu | 2026-12-13 |
| `csharp/MultiAgent.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Nu | 2026-12-13 |
| `csharp/Program.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Nu | 2026-03-11 |
| `csharp/RagPipeline.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Nu | 2026-12-13 |
| `csharp/SingleAgent.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Nu | 2026-12-13 |
| `csharp/ToolCalling.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Nu | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Exemplu | .NET | `csharp/csharp.csproj` | Specifice | 2026-12-13 |
| `csharp/csharp.csproj` | Configurație | .NET | `csharp/csharp.csproj` | Nu | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Resursă | Imagine | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Resursă | Imagine | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Resursă | Imagine | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Resursă | Imagine | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Resursă | Imagine | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Resursă | Imagine | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Resursă | Imagine | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Resursă | Imagine | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Resursă | Imagine | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Exemplu | Node.js | `javascript/package.json` | Specifice | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Exemplu | Node.js | `javascript/package.json` | Nu | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Exemplu | Node.js | `javascript/package.json` | Nu | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Exemplu | Node.js | `javascript/package.json` | Specifice | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Exemplu | Node.js | `javascript/package.json` | Specifice | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Exemplu | Node.js | `javascript/package.json` | Nu | 2026-12-13 |
| `javascript/foundry-local.mjs` | Exemplu | Node.js | `javascript/package.json` | Nu | 2026-12-13 |
| `javascript/package.json` | Configurație | Node.js | `javascript/package.json` | Nu | 2026-12-13 |
| `labs/part1-getting-started.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laborator | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laborator | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laborator | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Configurație | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Exemplu | Python | `python/requirements.txt` | Specifice | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Exemplu | Python | `python/requirements.txt` | Nu | 2026-12-13 |
| `python/foundry-local-rag.py` | Exemplu | Python | `python/requirements.txt` | Nu | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Exemplu | Python | `python/requirements.txt` | Specifice | 2026-12-13 |
| `python/foundry-local-whisper.py` | Exemplu | Python | `python/requirements.txt` | Specifice | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Exemplu | Python | `python/requirements.txt` | Nu | 2026-12-13 |
| `python/foundry-local.py` | Exemplu | Python | `python/requirements.txt` | Nu | 2026-12-13 |
| `python/requirements.txt` | Configurație | Python | `python/requirements.txt` | Nu | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Resursă | Audio/documentație | Consultați README-ul audio | Nu | 2026-03-11 |
| `samples/audio/generate_samples.py` | Script | Python | Consultați README-ul audio | Direcționat | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Resursă | Audio/documentație | Consultați README-ul audio | Nu | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Resursă | Audio/documentație | Consultați README-ul audio | Nu | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Resursă | Audio/documentație | Consultați README-ul audio | Nu | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Resursă | Audio/documentație | Consultați README-ul audio | Nu | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Resursă | Audio/documentație | Consultați README-ul audio | Nu | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Resursă | Audio/documentație | Consultați README-ul audio | Nu | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Configurație | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Script | PowerShell | — | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nu | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nu | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nu | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nu | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplicație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Configurație | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nu | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplicație | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Configurație | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nu | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplicație | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Configurație | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nu | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Direcționat | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nu | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nu | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Configurație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nu | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nu | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nu | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nu | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Direcționat | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplicație | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nu | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Interfață utilizator | Browser | — | Nu | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Interfață utilizator | Browser | — | Nu | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Interfață utilizator | Browser | — | Nu | 2026-03-11 |

Niciun `.github/` director, flux de lucru CI al depozitului, configurație Dependabot, flux de lucru CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` sau `CONTRIBUTING.md` nu a fost găsit în copia de lucru. Setările depozitului și funcțiile de securitate la nivel de organizație nu au fost verificate.

## Maparea laboratoarelor la cod

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Exerciții CLI | Exerciții CLI | Exerciții CLI |
| 2–3: SDK și chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Agent unic | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Agenți multipli | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Proiectul final Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluare | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Modele personalizate | Comenzi de laborator și exemple în linie | Comenzi de laborator și exemple în linie | Comenzi de laborator și exemple în linie |
| 11: Apelarea instrumentelor | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Interfață web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Încheiere | Rezumat | Rezumat | Rezumat |

Partea 12 folosește fișierele din `zava-creative-writer-local/ui/`. Partea 9 folosește `samples/audio/`. Părțile 1, 10 și 13 nu au un fișier exemplu dedicat pentru fiecare limbaj. Fișierele mapate există; această verificare nu confirmă că fiecare fragment de cod a fost executat.

## Rezultate pe parte și limbaj

| Parte | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Versiunea CLI, comenzile de catalog și de informații despre modele au fost observate în Windows. Rularea interactivă implicită a modelului nu a fost reverificată. | Același CLI. | Același CLI. |
| 2–3: SDK și chat | Managerul SDK, încărcarea modelului, punctul final descoperit dinamic și chatul cu răspunsuri în flux au funcționat cu modelul mic din cache. | O copie a exemplului nativ de chat din SDK 2.5.0, care folosește doar cache-ul, a transmis un răspuns în flux. Aliasul implicit nu a fost testat în acea rulare, iar răspunsul conținea erori factuale. | Exemplul implicit de chat a rulat cu succes după configurarea furnizorului. |
| 4: RAG | Exemplul a rulat cu modelul mic din cache. Calitatea rezultatului nu a fost evaluată sistematic. | O copie limitată a SDK 2.5.0 a rulat cu modelul din cache, dar a inclus detalii despre instalare care nu apăreau în contextul recuperat. | Exemplul RAG implicit a rulat după configurarea furnizorului; calitatea fundamentării nu a fost evaluată sistematic. |
| 5–6: Agenți | Exemplele cu un singur agent și cu mai mulți agenți au rulat cu modelul mic din cache. S-au observat răspunsuri complete și transmise în flux de la Agent Framework; o sesiune de două ture a reținut numele furnizat în prima tură. | Copii limitate ale SDK 2.5.0 au finalizat apelurile cu un singur agent și cu mai mulți agenți folosind modelul din cache; rezultatul pentru mai mulți agenți a fost trunchiat. | Exemplele implicite cu un singur agent și cu mai mulți agenți s-au încheiat după configurarea furnizorului; calitatea rezultatului nu a fost evaluată sistematic. |
| 7: Proiectul final Zava | Testele cu agenți simulați acoperă criteriile de acceptare și două runde de revizuire. Fluxul complet cu API live nu a fost rulat. | O copie CLI limitată, folosind modelul din cache, a finalizat cercetarea, căutarea produsului, redactarea și editarea cu SDK 2.5.0. Setările implicite și revizuirile nu au fost testate. | O copie limitată pentru consolă, folosind modelul din cache, a finalizat fluxul. Articolul a fost trunchiat și conținea inexactități; setările implicite și revizuirile rămân neverificate. |
| 8: Evaluare | Modelul implicit a finalizat ambele grile de evaluare, fiecare cu cinci cazuri. O rulare anterioară cu modelul mic s-a oprit după șapte rezultate din cauza unui rezultat invalid al evaluatorului. | Modelul implicit a finalizat ambele grile de evaluare, fiecare cu cinci cazuri. O rulare anterioară, limitată, cu modelul mic s-a oprit după un rezultat din cauza unui rezultat invalid al evaluatorului. | După configurarea reușită a furnizorului, modelul implicit a finalizat ambele grile de evaluare, fiecare cu cinci cazuri. O rulare anterioară cu modelul din cache s-a oprit după șase rezultate din cauza unui rezultat invalid al evaluatorului. |
| 9: Whisper | Implicit `whisper-medium` eșantionul a returnat text pentru toate cele șase fișiere WAV folosind segmentarea în bucăți, dar transcrierea lungă conținea omisiuni. Acuratețea completă a transcrierii nu a fost evaluată. | Implicit `whisper-medium` eșantionul a returnat text pentru toate cele șase fișiere WAV folosind segmentarea în bucăți, dar transcrierea lungă conținea omisiuni. Acuratețea completă a transcrierii nu a fost evaluată. | O copie de validare selectată pentru CPU `whisper-medium` a transcris toate cele șase fișiere în comparația de mai jos. Varianta CUDA implicită s-a încărcat, dar transcrierea a eșuat la primul fișier deoarece dependențele necesare la execuție nu erau disponibile. |
| 10: Modele personalizate | Conversia, înregistrarea și inferența pentru Qwen3 nu au fost rulate. | Inferența cu modele personalizate nu a fost rulată. | Inferența cu modele personalizate nu a fost rulată. |
| 11: Apelarea instrumentelor | Modelul din cache a solicitat `get_weather`; răspunsul final a afirmat în mod eronat că a apărut o eroare. | Testele bazate pe simulări acoperă conversația cu rezultatul instrumentului și un răspuns direct. O rulare cu modelul din cache și SDK 2.5.0 a solicitat `get_weather`, dar răspunsul final a afirmat în mod eronat că a apărut o eroare. | Copia de validare a solicitat `get_weather`, dar răspunsul final a afirmat în mod eronat că a apărut o eroare. |
| 12: Interfață web | O rulare FastAPI implicită a transmis fluxuri NDJSON valide și textul redactat în Edge, dar nu a ajuns la editor în zece minute. | O rulare web implicită a transmis fluxuri NDJSON valide și textul redactat în Edge, dar nu a ajuns la editor în zece minute. | O rulare web implicită a transmis fluxuri NDJSON valide în Edge și a ajuns la o revizuire solicitată de editor. Următorul răspuns al editorului a fost invalid, iar interfața a afișat o eroare; toate etichetele au rămas totuși `done`. Finalizarea cu succes nu este verificată. |

Partea 13 și restul conținutului nemodificat al atelierului nu au făcut parte din această revizuire concentrată. Starea „nu a fost rulat” nu reprezintă un rezultat de succes.

### Verificări suplimentare cu modelul implicit

Aceste verificări au fost rulate pe Windows x64, cu descărcările modelelor și ale furnizorilor de execuție activate. Ele nu stabilesc rezultatele pentru alte platforme sau echipamente.

| Domeniu | Rezultatul observat |
|---|---|
| Chat și RAG în Python | Documentate `phi-3.5-mini` mostrele de chat și RAG au generat răspunsuri. Inițial, redirecționarea rezultatului chatului a eșuat din cauza codificării consolei Windows; setarea `PYTHONUTF8=1` a permis finalizarea chatului. Calitatea răspunsurilor RAG nu a fost evaluată sistematic. |
| Apelarea instrumentelor în Python | Eșantionul implicit `qwen2.5-0.5b` a solicitat instrumentul meteo, dar a furnizat un răspuns final incorect. O copie cu durată limitată pentru sesiune, care modifica doar solicitarea, a apelat instrumentul pentru populație și a returnat 8,8 milioane. Redirecționarea rezultatului a necesitat UTF-8. |
| Apelarea instrumentelor în Python / Qwen3 | Copiile în memorie folosind `qwen3-0.6b` au solicitat instrumentele meteo și pentru populație pentru solicitările corespunzătoare. Ambele au returnat inițial răspunsuri finale goale. O rulare meteo ulterioară, folosind eșantionul actualizat, a afișat rezultatul instrumentului și s-a încheiat cu o eroare explicită de răspuns gol. |
| Apelarea instrumentelor Python / Phi-4-mini | O copie în memorie folosind `phi-4-mini` a descărcat și încărcat modelul, dar a returnat ca răspuns direct o solicitare textuală de funcție în format JSON, în locul unui apel structurat al instrumentului. Instrumentul nu a fost executat. |
| Agent Python și FastAPI | Pornirile inițiale cu valorile implicite au eșuat după erori de transport ale catalogului și au raportat că modelul selectat nu a fost găsit. Acest lucru nu dovedește că aliasurile nu există. O încercare ulterioară cu FastAPI a încărcat modelul implicit și a servit interfața partajată în Edge fără interfață grafică. Solicitarea articolului a returnat HTTP 200 și 789 de înregistrări NDJSON valide, inclusiv textul transmis în flux de autor; indicatorii cercetătorului și marketingului au ajuns la `done`, în timp ce cel al autorului a rămas `running` și cel al editorului `waiting`. Solicitarea nu s-a încheiat în zece minute, astfel că bucla de feedback a evaluatorului nu a fost verificată. |
| Whisper Python | Prima `whisper-medium` rulare cu valorile implicite a eșuat după erori de transport ale catalogului. O nouă încercare ulterioară, cu protecții, a descărcat modelul, a returnat text pentru toate cele șase fișiere WAV și s-a încheiat cu succes; fișierul cel mai lung a fost împărțit în nouă segmente, dar rezultatul său a omis pasaje semnificative. Acuratețea integrală a transcrierii nu a fost evaluată. |
| Evaluare Python | După oprirea unei rulări inițiale din cauza presiunii asupra memoriei, o rulare cu protecții a modelului implicit pentru `phi-3.5-mini` CPU a finalizat ambele seturi de evaluare cu câte cinci cazuri. Scorul combinat de referință a fost 0,95, iar cel specializat a fost 0,97; evaluatorul bazat pe model a acordat tuturor celor zece răspunsuri nota 5/5. Aceste scoruri automate nu demonstrează calitatea răspunsurilor. |
| Chat JavaScript | Modelul implicit `phi-3.5-mini` a fost descărcat și încărcat, dar generarea nativă a eșuat la alocarea unui cache key-value pentru contextul modelului de 131.072 de tokeni. O reîncercare cu o limită de ieșire mai mică a emis un răspuns, dar a fost oprită înainte de confirmarea încheierii sale, când verificările concurente au epuizat aproape toată memoria disponibilă. O altă reîncercare cu protecții a fost oprită când memoria liberă a scăzut sub pragul de siguranță. Nu s-a verificat că limita rezolvă problema. |
| Evaluare JavaScript | Modelul implicit `phi-3.5-mini` a finalizat ambele seturi de evaluare cu câte cinci cazuri. Scorul combinat de referință a fost 0,95, iar cel specializat a fost 0,97; evaluatorul bazat pe model a acordat tuturor celor zece răspunsuri nota 5/5. Aceste scoruri automate nu demonstrează calitatea răspunsurilor. |
| Apelarea instrumentelor JavaScript | Modelul implicit `qwen2.5-0.5b` a solicitat instrumentul meteo și a afișat rezultatul simulat, dar răspunsul final a afirmat în mod incorect că a apărut o eroare. |
| Apelarea instrumentelor JavaScript / Qwen3 | O copie izolată, în care s-a schimbat doar aliasul în `qwen3-0.6b` a solicitat instrumentul meteo și a afișat rezultatul, apoi s-a încheiat cu noua eroare explicită de răspuns gol. |
| Apelarea instrumentelor JavaScript / Phi-4-mini | O copie izolată, în care s-a schimbat doar aliasul în `phi-4-mini` a fost oprită după ce descărcarea modelului nu s-a încheiat în opt minute. Apelarea instrumentelor nu a fost testată. |
| Whisper JavaScript | Exemplul implicit a folosit `openai-whisper-medium-generic-cpu:4`, a returnat text pentru toate cele șase fișiere WAV și s-a încheiat cu succes. Înregistrarea cea mai lungă a fost împărțită în nouă segmente; rezultatul a omis pasaje, iar acuratețea integrală a transcrierii nu a fost evaluată. |
| Web JavaScript | Inițial, backendul implicit a eșuat după erori de transport ale catalogului; o nouă încercare a încărcat modelul CPU implicit și a servit interfața partajată în Edge fără interfață grafică. Solicitarea articolului a returnat HTTP 200 și 724 de înregistrări NDJSON valide, inclusiv textul transmis în flux de autor; indicatorii cercetătorului și marketingului au ajuns la `done`, în timp ce cel al autorului a rămas `running` și cel al editorului `waiting`. Solicitarea nu s-a încheiat în zece minute, astfel că bucla de feedback a evaluatorului nu a fost verificată. |
| C# chat, RAG și agenți | Configurarea inițială a chatului a eșuat când SDK-ul a selectat un model TensorRT RTX după eșecul descărcării unui furnizor CUDA. După configurarea cu succes a furnizorului, comenzile nemodificate `chat`, `rag`, `agent` și `multi` s-au încheiat cu `phi-3.5-mini-instruct-trtrtx-gpu:2`. Calitatea rezultatelor nu a fost evaluată sistematic. |
| C# web | O rulare inițială a selectat o variantă TensorRT RTX după eșecul descărcării CUDA; încărcarea modelului a eșuat deoarece lipsea biblioteca CUDA. O reîncercare ulterioară a finalizat configurarea furnizorului și a servit interfața în Edge fără interfață grafică. Solicitarea articolului a returnat HTTP 200 și 3.016 înregistrări NDJSON valide. Editorul a solicitat o revizie, ceea ce a declanșat din nou cercetarea și redactarea, dar următorul răspuns al editorului a fost invalid, iar interfața a afișat o eroare, deși toți cei patru indicatori au rămas `done`. |
| C# apelarea instrumentelor | Într-o rulare ulterioară, configurarea furnizorului de execuție a raportat succes, iar valoarea implicită `qwen2.5-0.5b` a fost descărcată, dar varianta OpenVINO NPU selectată nu s-a încărcat deoarece o funcție experimentală din ONNX Runtime nu era disponibilă. Apelul instrumentului și răspunsul său final nu au fost atinse. |
| C# evaluare | După ce configurarea furnizorului de execuție a raportat succes, modelul implicit `phi-3.5-mini-instruct-trtrtx-gpu:2` a finalizat ambele seturi de evaluare cu câte cinci cazuri. Scorul combinat de referință a fost 0,93, iar cel specializat a fost 0,94; evaluatorul bazat pe model a acordat tuturor celor zece răspunsuri nota 5/5. Aceste scoruri automate nu demonstrează calitatea răspunsurilor. |
| C# Whisper | Descărcarea și `whisper-medium` modelului implicit, precum și `openai-whisper-medium-cuda-gpu:3` încărcarea acestuia au reușit după configurarea furnizorului. Transcrierea a eșuat la primul fișier WAV: mediul de execuție a raportat că lipsește `nvrtc64_120_0.dll` și a semnalat o eroare de graf Flash Attention cu cuDNN. |
| Generatorul Part 10 | `onnxruntime-genai` 0.20.0 a fost instalat, dar comanda de ajutor a generatorului a eșuat deoarece lipsea `onnx_ir` . Instalarea cerințelor prealabile ale generatorului din sursa de pachete configurată a întâmpinat expirări TLS și o neconcordanță a integrității unui pachet. O reîncercare ulterioară a eșuat din nou la verificarea integrității; verificarea nu a fost ocolită. Configurația modelului Hugging Face era accesibilă, dar conversia, înregistrarea cache-ului și inferența nu au fost rulate. |

### Partea 9: urmărirea pentru audio lung

Rulările inițiale cu valorile implicite, în Python și JavaScript, au omis ambele pasaje semnificative din `zava-full-project-walkthrough.wav` în ciuda faptului că au afișat propoziția finală. O verificare separată, limitată, cu SDK-ul Python 2.5.0 a folosit aceeași variantă de model `openai-whisper-medium-generic-cpu:4` și opțiunea pentru limba engleză pe segmentul de 30–60 de secunde al înregistrării. A returnat doar `the`. Împărțirea aceluiași interval în două solicitări de câte 15 secunde a returnat mult mai mult din formularea din textul de referință al generatorului. Acest singur segment nu a stabilit o durată de segmentare fiabilă.

Înaintea unei rulări ulterioare A/B, comparația a definit **rata de regăsire a cuvintelor în ordine** ca fiind cea mai lungă subsecvență comună a tokenurilor de cuvinte formate din caractere alfanumerice ASCII, convertite la litere mici, împărțită la numărul de tokenuri din textul de referință din `samples/audio/generate_samples.py`. Aceasta ignoră diferențele dintre majuscule și minuscule, precum și punctuația, dar nu normalizează numerele rostite sau numele produselor; măsoară suprapunerea cuvintelor, nu sensul sau acuratețea factuală. Pentru a trece la 15 secunde, era necesară o îmbunătățire de cel puțin 0,05 a mediei neponderate pentru cele șase fișiere în fiecare pistă finalizată, fără ca vreun fișier să scadă cu mai mult de 0,02. Acestea sunt verificări practice, nu garanții statistice.

Copiile locale ale sesiunii ale exemplelor Python, JavaScript și C# au procesat cele șase fișiere WAV incluse în depozit pe Windows x64, cu SDK 2.5.0, limba engleză și `openai-whisper-medium-generic-cpu:4`, o dată cu segmente de 30 de secunde și o dată cu segmente de 15 secunde. Copiile au folosit un cache de modele local sesiunii; C# a selectat explicit varianta CPU și a omis descărcările furnizorilor. Lotul cu segmente de 15 secunde a ajuns la ultimul fișier înainte ca limita de cinci minute să îl oprească; acel fișier a fost finalizat separat, într-o sesiune nouă, cu același model și aceeași durată a segmentelor. Scorurile rotunjite de regăsire au fost identice pe cele trei piste:

| Înregistrare | 30 de secunde | 15 secunde |
|---|---:|---:|
| Solicitare a unui client | 1.000 | 1.000 |
| Prezentare completă a proiectului | 0.717 | 0.752 |
| Recenzie de produs | 0.926 | 0.543 |
| Planificarea proiectului | 0.876 | 0.570 |
| Apel de asistență | 0.988 | 0.988 |
| Configurarea atelierului | 0.940 | 0.933 |
| **Medie neponderată** | **0.908** | **0.798** |

Segmentele mai scurte au îmbunătățit scorul fișierului lung, dar l-au redus considerabil pentru alte două fișiere, astfel că verificarea predefinită nu a fost trecută, iar exemplele păstrează segmente de 30 de secunde. Acestea sunt rulări unice pentru fiecare setare, pe o singură variantă CPU, iar fișierul final C# a fost rulat separat; ele nu demonstrează o paritate generală, acuratețea sau cauza omisiunilor. Verificați transcrierile complete comparându-le cu înregistrările.

### Partea 8: comparație repetată

În fiecare pistă a fost efectuată secvențial încă o evaluare cu modelul implicit nemodificat, pe aceeași mașină Windows x64, folosind același set de date, aceleași variante de prompt, aceleași versiuni SDK și aceleași variante de model ca în rulările finalizate de mai sus. Python și JavaScript au folosit `Phi-3.5-mini-instruct-generic-cpu:2`; C# a folosit `phi-3.5-mini-instruct-trtrtx-gpu:2`. Toate cele trei repetări s-au încheiat.

Înaintea repetărilor, această verificare a definit toleranțe practice de evaluare pentru scorurile afișate și rotunjite: o diferență absolută de cel mult 0,05 pentru scorurile combinate, 0,10 pentru fiecare scor de regulă și un punct pentru fiecare scor de evaluare de la 1 la 5. Pragul combinat este o verificare de cinci puncte procentuale; pragul regulilor permite o mică variație a acoperirii discrete a cuvintelor-cheie, iar pragul evaluatorului permite o treaptă ordinală. Acestea sunt alegeri de comparație, nu limite stabilite statistic sau garanții de calitate.

| Pistă | Scor combinat de referință: prima rulare → repetare | Scor combinat specializat: prima rulare → repetare | Comparație pe caz |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Toate cele zece scoruri de reguli, scorurile evaluatorului, fracțiile de cuvinte-cheie și verificările de lungime/și de termeni interziși au fost neschimbate. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Toate cele zece scoruri de reguli, scorurile evaluatorului, fracțiile de cuvinte-cheie și verificările de lungime/și de termeni interziși au fost neschimbate. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Șapte din zece scoruri de reguli s-au modificat; trei au depășit toleranța de 0,10 pentru fiecare caz. Toate cele zece scoruri ale evaluatorului au rămas la 5/5, iar verificările de lungime au rămas neschimbate. O verificare a termenilor interziși s-a schimbat din eșec în reușită. |

Pentru C#, scorurile de reguli modificate au fost: cazurile de referință 2: 0,87 → 1,00, 3: 0,93 → 0,87 și 4: 0,87 → 1,00; cazurile specializate 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 și 4: 0,67 → 0,93. Modificarea verificării termenilor interziși a avut loc la cazul specializat 4. Toate modificările scorurilor combinate s-au încadrat în limita de 0,05; variația la nivel de caz pentru C# a depășit limita pentru scorurile de reguli, în ciuda rezultatului agregat. Exemplele nu definesc un prag general de promovare pentru fiecare caz.

Acestea sunt observații din câte două rulări pentru fiecare pistă, nu dovezi ale reproductibilității generale sau ale acurateței factuale. Scorurile afișate identice nu demonstrează că răspunsurile modelului au fost identice.

## Verificări și limitări

| Verificare | Rezultat |
|---|---|
| `python -m unittest discover -s python/tests -v` | Au trecut cincisprezece teste Python specifice, inclusiv verificări pentru rezultatul instrumentului și gestionarea răspunsurilor goale, gestionarea erorilor generatorului audio, analiza răspunsurilor evaluatorului, segmentarea fișierelor WAV lungi, curățarea fluxului autorului și delimitarea reviziilor orchestratorului. |
| Teste de regresie pentru editorul proiectului capstone | Două teste Python, două teste JavaScript și un program de testare C# verifică deciziile acceptate, revizuite și malformate ale editorului. Testele Python și JavaScript verifică, de asemenea, evenimentele de eroare pe fluxurile inițiale și de revizie. Ambele proiecte capstone C# s-au construit cu avertismentele tratate ca erori. |
| Teste de regresie pentru segmentarea WAV | Au trecut nouă teste configurate pentru toate pistele, inclusiv verificarea antetelor celor șase fișiere WAV incluse în depozit, a segmentelor canonice și cu umplutură, a păstrării PCM octet cu octet și a respingerii intrărilor malformate în JavaScript și C#. Rularea doar pentru JavaScript a trecut patru teste și a omis cinci cazuri comune tuturor pistelor când nu erau configurate programele de testare. |
| Compilarea Python | Toate cele 20 de fișiere Python cu sursă în limba engleză, urmărite în depozit, s-au compilat folosind căi de ieșire izolate și scurte. |
| Verificare rapidă a webului Python | Cu agenți simulați, un client de testare FastAPI a returnat fișierele corespunzătoare ale interfeței partajate și 30 de înregistrări NDJSON valide pentru o solicitare de articol cu două revizii. Aceasta nu a testat un model sau un browser real. |
| `node --test` pentru testele de apelare a instrumentelor și de evaluare | Cinci teste au trecut folosind o instalare izolată a SDK-ului 2.5.0, inclusiv testul de regresie adăugat pentru răspunsurile goale; răspunsurile API au fost simulate. |
| Verificări ale dependențelor JavaScript | Instalările temporare ale ambelor manifesturi JavaScript au rezolvat SDK-ul 2.5.0 și constrângerile de dependențe declarate. Interogările privind recomandările de securitate pentru ambele grafuri de dependențe rezolvate nu au raportat probleme; nu se cunoaște gradul de exhaustivitate al surselor de recomandări. Nu s-au generat fișiere de blocare în depozit. |
| `node --check` | Toate cele 18 fișiere JavaScript au trecut verificările de sintaxă. După restaurarea în mediul temporar a pachetului nativ corespunzător, o sondă izolată a SDK-ului și rulările selectate cu modele din cache au pornit cu succes. |
| Verificare rapidă a webului JavaScript | O copie izolată a pornit cu `node --no-warnings server.mjs` și cu un model din cache. O solicitare limitată `POST /api/article` a returnat 200 cu evenimente de flux pentru pipeline și autorul parțial. După remedierea căii, `GET /` și `GET /app.js` au returnat 200 și s-au potrivit cu fișierele interfeței partajate; solicitarea POST nu a fost repetată. |
| `dotnet build -warnaserror` | Ambele proiecte capstone au restaurat dependențele și s-au construit după o actualizare a dependenței de compilare. Proiectul principal a restaurat dependențele și s-a construit cu Agent Framework 1.28.0 și OpenAI 2.15.0. Versiunea 1.29.0 fusese selectată drept cea mai recentă versiune stabilă, dar nu era disponibilă din sursa configurată (`NU1102`); comportamentul său la rulare nu a fost verificat. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Comanda nu a raportat pachete vulnerabile pentru sursele actuale. Acest lucru nu demonstrează că sursele conțin o bază de date completă cu avize. |
| Compilare de compatibilitate a proiectului principal | O copie locală sesiunii, compilată cu catalogul din Partea 2, conversația din Partea 5 și fragmentele de titlu din Partea 6, folosind Agent Framework 1.28.0. Un harness separat a trecut 12 cazuri ale analizatorului de evaluare pentru această copie. |
| C# verificarea fără RID | Pe Windows x64, o copie de proiect locală sesiunii, cu proprietatea `RuntimeIdentifier` eliminată, s-a compilat cu avertismentele tratate ca erori. Apoi a rulat chatul cu modelul din cache și SDK 2.5.0; ARM64 și macOS rămân neverificate. |
| Ruff | Mostrele, testele, generatorul audio și API-ul proiectului final în Python au trecut `ruff check` după remedierea a nouă constatări. |
| Documentație | Verificarea legăturilor locale Markdown și HTML, a referințelor la imagini și a ancorelor locale nu a găsit nicio problemă în cele 136 de referințe. După remedierea legăturii platformei, 58 de URL-uri publice și ancorele la care făceau trimitere au răspuns cu succes. Au fost excluse nouă exemple locale, trei identificatori de spațiu de nume XML și un URL de serviciu de pachete. Verificarea nu acoperă toate formatele de legături Markdown și nu execută fiecare fragment de cod. |
| Resurse de imagine și audio | Toate cele 18 imagini urmărite au fost analizate ca SVG sau au trecut verificările CRC PNG și ale fluxului de imagine. Toate cele șase fișiere WAV urmărite aveau antete lizibile. O rulare de probă pe Windows a generat șase fișiere WAV cu pyttsx3 2.99; scriptul actualizat a generat și verificat separat un fișier WAV scurt și l-a omis corect la a doua rulare. |
| Mermaid CLI | O instalare de probă a manifestului rădăcină, cu scripturile dezactivate, a redat o diagramă de test mică în SVG folosind un browser Edge local existent. Repository-ul nu conține fișiere sursă urmărite. `.mmd` fișiere sursă. |
| Resurse generate | În commiturile de actualizare nu au fost incluse fișiere traduse, resurse de model sau fișiere audio generate. |
| Script de validare NPU | `tests/validate-npu-workaround.tests.ps1` a trecut cu simularea cazurilor de succes și eșec în Windows PowerShell și PowerShell 7. Pe Windows x64, verificarea preliminară reală s-a oprit la `NU1102` înainte de a rula mostrele; executarea pe NPU nu a fost confirmată. |

Prima solicitare Whisper în Python, fără fragmentare, a trunchiat o înregistrare de 34,9 secunde. Cu fragmentarea activată, o înregistrare de 251,8 secunde a ajuns până la ultima propoziție. Toate cele trei piste au returnat text pentru toate cele șase înregistrări incluse, folosind copii de validare cu acces exclusiv la cache. Aceasta este o dovadă a unei acoperiri îmbunătățite, nu un test complet al calității transcrierii sau al parității între limbi. JavaScript și C `whisper-tiny` localizează acum blocurile RIFF de format și de date; Python folosește analizatorul standard# localizează acum blocurile RIFF de format și de date; Python folosește analizatorul standard `wave` de analiză.

Pentru verificările celor șase fișiere, comenzile au fost `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` și `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Copiile au folosit directorul WAV inclus și modelul CPU din cache și au refuzat descărcările de modele; configurația implicită nu a fost testată. `whisper-medium` Rularea completă de descoperire a testelor JavaScript a fost blocată de dependențe lipsă din două alte teste; testele țintite pentru WAV și editor au trecut.

Mostrele de evaluare acceptă acum un scor JSON simplu sau un scor identificabil explicit în text non-JSON și raportează când lipsește raționamentul. Alte răspunsuri nevalide ale evaluatorului opresc rularea, în loc să genereze un scor implicit. Laboratoarele revizuite folosesc structura existentă a atelierului și adaugă explicații și precizări țintite, însă lista completă de verificare pentru redactarea materialelor destinate începătorilor — inclusiv exemple de cod progresive și introduceri de secțiune — nu este respectată uniform. Este necesară o revizie pedagogică suplimentară înainte de a afirma că stilul este pe deplin respectat.

## Starea issue-urilor și a pull request-urilor

Interogarea doar pentru citire din 2026-12-13 a returnat trei issue-uri deschise, niciun pull request deschis și niciun issue închis în ultimele 90 de zile. Niciunul dintre cele trei issue-uri deschise nu avea etichete sau persoane atribuite; #7 nu avusese nicio activitate de peste 60 de zile. Recomandările de mai jos nu sunt acțiuni GitHub.

| Issue | Partea / limbă | Categorie | Severitate | Stare | Duplicat / în amonte | Acțiune recomandată |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK Python | SDK/Modificare API | Ridicată | Confirmat în raport cu `origin/main`: dependența raportată 0.x și importurile sunt încă prezente. Ramura de actualizare migrează mostrele. | — | Revizuiți migrarea înainte de a decide dacă îl închideți. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalare / Windows ARM64 | Hardware / program de instalare | Ridicată | Eșecul inițial al instalării nu a fost reprodus pe ARM64. Resursa de lansare raportată a returnat HTTP 200 la o solicitare HEAD. | În legătură cu #30; echivalența de fond nu este confirmată. | Solicitați un rezultat nou al instalării pe ARM64 înainte de a lua o decizie. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalare / Windows x64 | Program de instalare | Ridicată | Captura de ecran inițială arată un 404. Resursa de lansare raportată a returnat HTTP 200 la o solicitare HEAD; nu s-a încercat o instalare nouă. | În legătură cu #29; arhitectura diferă. | Solicitați un rezultat nou al instalării pe x64 înainte de a lua o decizie. |

| PR | Titlu | Tip | CI | Conflicte | Risc | Acțiune recomandată |
|---|---|---|---|---|---|---|
| — | Nu au fost găsite pull request-uri deschise | — | — | — | — | Nicio acțiune. |

Nu au fost efectuate modificări la etichete, comentarii, închideri sau îmbinări. Stările issue-urilor de mai sus reprezintă o captură de moment, nu o reproducere exhaustivă.

## Constatări privind conținutul și validarea

| ID | Domeniu | Constatare | Categorie | Severitate | Decizie / dovezi | Issue asociat |
|---|---|---|---|---|---|---|
| C1 | Partea 8 / toate pistele | Rezultatul evaluatorului putea bloca Python sau putea produce în tăcere un scor implicit. | Mostră defectă | Medie | S-a reparat analiza și s-au adăugat teste Python și JavaScript specifice. Rulările cu modelul implicit și o repetare au încheiat ambele fișe de evaluare în toate cele trei piste; rulările anterioare cu un model mic s-au oprit din cauza unui rezultat de evaluare nevalid. C# a prezentat variații la nivel de caz în repetare; reproductibilitatea la scară mai largă rămâne neverificată. | — |
| C2 | Partea 10 | Repository-ul Olive recipes la care trimitea legătura a returnat HTTP 404. | Legătură defectă | Scăzută | Legătura a fost înlocuită cu documentație Olive accesibilă; ghidul actual din Microsoft Learn trimite în continuare la repository-ul indisponibil. Un raport în amonte este o posibilitate, dar nu a fost depus. | — |
| C3 | Script de validare NPU | Scriptul folosea o cale locală de checkout codificată direct și afirma rezultate istorice privind dispozitivul, versiunea și execuția. | Script | Medie | Căile și raportarea au fost reparate, a fost adăugată o verificare preliminară a compilării, iar indicatorii din jurnal au fost marcați drept neconcludenți. Rularea efectivă pe NPU rămâne blocată. | — |
| C4 | C# / proiectul principal | Agent Framework 1.29.0 nu era disponibil din sursa de pachete configurată. | Disponibilitatea dependenței | Ridicată | A fost aleasă versiunea stabilă 1.28.0; proiectul propriu-zis a restaurat dependențele și s-a compilat, iar o copie cu modelul din cache a exercitat apelurile complete și de streaming din Agent Framework. Versiunile ulterioare și rulările cu modelul implicit rămân neverificate. | — |
| C5 | JavaScript / toate mostrele și proiectul final | Instalările SDK cu scripturile dezactivate nu conțineau toate componentele utile native necesare pentru execuție. | Mediu / instalarea SDK-ului | Ridicată | Componentele utile native corespunzătoare au fost restaurate separat într-un mediu de probă; pornirea SDK 2.5.0 și rulările selectate cu modelul din cache au reușit. Instalarea implicită și mostrele rămase rămân neverificate. | — |
| C6 | Instalare / Windows | Au fost raportate erori 404 pentru programele de instalare ARM64 și x64. | Model / instalarea runtime-ului | Ridicată | Ambele URL-uri istorice ale resurselor au returnat HTTP 200 la solicitările HEAD; instalarea pachetului și execuția pe ARM64 nu au fost retestate. | #29, #30 |
| C7 | Partea 12 / JavaScript | Serverul web rezolva interfața partajată sub `src` în loc de rădăcina proiectului final, astfel că solicitările pentru fișiere statice returnau 404. | Aplicație defectă | Medie | Calea relativă a interfeței a fost corectată; un server izolat a returnat fișierele HTML și JavaScript corespunzătoare. | — |
| C8 | Partea 9 / generator audio | Scriptul raporta finalizarea cu succes chiar și când un fișier WAV lipsea sau era gol. | Script defect | Medie | A fost generată o eroare pentru ieșirea lipsă sau goală, motorul este oprit în caz de eșec și au fost adăugate teste specifice. | — |
| C9 | Partea 9 / JavaScript | O transcriere scurtă a returnat text lizibil, dar nu a raportat durata audio cu SDK 1.2.4 și 2.5.0. | SDK / comportamentul API-ului | Scăzută | Comparați metadatele duratei cu contractul actual al SDK-ului înainte de a lua în considerare un raport în amonte. | — |
| C10 | Părțile 7 și 12 / Python | Notificările de revizuire erau tupluri, iar tablourile de evaluare finale nu aveau terminatori de linie, ceea ce încălca încadrarea NDJSON; în plus, evenimentele de finalizare ale ultimei revizuiri erau omise. | Aplicație defectă | Medie | Încadrarea și evenimentele de stare finală au fost reparate; testele specifice acoperă acceptarea, două revizuiri și răspunsul HTTP simulat. O rulare live a transmis NDJSON valid, dar nu a ajuns la editor în zece minute. | — |
| C11 | Părțile 7 și 12 / toate pistele | Ieșirea nevalidă a editorului era tratată drept acceptare, permițând ca un articol nerevizuit să pară aprobat. | Aplicație defectă | Ridicată | Se resping deciziile nevalide sau nerecunoscute în Python, JavaScript și ambele aplicații C# ; backendurile web emit o eroare. Testele offline specifice acoperă fiecare pistă. | — |
| C12 | Partea 9 / JavaScript și C# | Fragmentatoarele presupuneau un antet WAV de 44 de octeți, dar datele audio din toate cele șase înregistrări incluse încep de la octetul 46. | Mostră defectă | Medie | Se analizează blocurile RIFF și se păstrează cadrele PCM; testele între piste compară octet cu octet datele fragmentelor, iar copiile de validare cu modelul din cache au transcris toate cele șase fișiere. | — |
| C13 | Chat JavaScript nativ | Implicit `phi-3.5-mini` generarea nu a reușit să aloce memoria cache pentru context pe Windows x64. | SDK / comportamentul modelului | Ridicată | Au fost adăugate instrucțiuni de depanare; o limită de ieșire mai mică nu a demonstrat că o rulare implicită se poate încheia în siguranță. Reproduceți și investigați alocarea contextului înainte de a depune un raport în amonte. | — |
| C14 | C# / furnizori de execuție | Selectarea furnizorului și a modelului a dus la eșecuri de inferență. | SDK / selectarea furnizorului | Ridicată | Pornirea chatului implicit și a aplicației web a eșuat inițial după eșecul configurării furnizorului CUDA și selectarea unui model TensorRT RTX; o rulare ulterioară de evaluare a reușit după configurarea furnizorului. Varianta OpenVINO NPU cu apel de instrument a eșuat din cauza unei funcții de runtime experimentale indisponibile. Whisper CUDA implicit a eșuat în timpul inferenței, cu NVRTC lipsă și o eroare cu cuDNN. Descărcarea izolată a variantei CPU a eșuat în toate cele opt regiuni candidate, așa că nu a fost adăugată nicio alternativă. | — |
| C15 | Partea 11 / toate pistele | Laboratorul le cerea cursanților să compare răspunsul cu rezultatele instrumentelor, dar mostrele nu afișau rezultatele returnate. | Ieșirea mostrei | Medie | Se afișează fiecare rezultat simulat al instrumentului înainte de răspunsul final în toate cele trei piste. Testele de regresie pentru ieșirea Python și JavaScript au trecut, rularea Python implicită a afișat rezultatul, iar C# a trecut compilarea strictă; ieșirea live C# rămâne neverificată. | — |
| C16 | Partea 11 / toate pistele | Un model poate returna un text de răspuns gol după un apel de instrument, în timp ce mostrele raportau succesul procesului sau nu afișau niciun răspuns util. | Gestionarea erorilor din mostră | Medie | Răspunsurile directe sau cele de după apelul unui instrument, dacă sunt goale, sunt raportate drept erori. Testele specifice Python și JavaScript acoperă ambele situații, iar verificările live Qwen3 au exercitat eroarea de după apelul instrumentului în ambele piste. C# a trecut compilarea strictă, dar calea sa live de răspuns rămâne neverificată. | — |
| C17 | Partea 12 / interfață partajată | După o eroare a editorului în timpul unei revizuiri C# , interfața afișa eroarea, dar toate cele patru insigne ale agenților arătau în continuare `done`. | Raportarea stării | Medie | Au fost adăugate evenimente de pornire a cercetătorului la revizuire în toate pistele și evenimente de pornire a editorului în fluxurile de revizuire C# și JavaScript. Un flux JavaScript determinist de tip revizuire urmată de eroare, în Edge, a afișat eroarea și a lăsat insigna editorului în starea `running`, nu `error`. Gestionarea stării de eroare în interfața partajată și o regresie de browser care să treacă rămân de realizat. | — |
| C18 | Partea 9 / audio lung | Transcrierile implicite în Python și JavaScript au omis pasaje importante, deși au ajuns până la ultima propoziție. | Model / comportamentul SDK-ului | Ridicată | O comparație CPU a șase fișiere în trei piste a constatat că fragmentele de 15 secunde au îmbunătățit scorul unui fișier lung, dar l-au redus considerabil pentru alte două. Au fost păstrate fragmentele de 30 de secunde și au fost adăugate îndrumări pentru cursanți; cauza, o strategie fiabilă de fragmentare și o paritate mai amplă rămân neverificate. | — |

Issue-urile istorice cunoscute 1–3 și 5 trimit la rapoarte în amonte închise ca finalizate; aceste închideri nu demonstrează că SDK-ul actual a fost validat pe hardware Snapdragon. Pachetul actual SDK 2.5.0 include `net8.0`, `net9.0` și `netstandard2.0` asamblări. Issue-ul Whisper pentru JavaScript rămâne neverificat și nu are nicio legătură confirmată cu un issue corespunzător.

## Revizuire de securitate

O revizuire privată și concentrată a examinat actualizarea și limitele relevante ale repository-ului. Nu a stabilit existența unei probleme exploatabile specifice actualizării. O scanare regex a patch-urilor de commit din ramură nu a găsit potriviri pentru tiparele testate de chei private, tokenuri și șiruri de conexiune; conținutul binar și formatele nerecunoscute de secrete nu au fost acoperite. O verificare anterioară a istoricului a acoperit 1.654 de bloburi text, dar a omis 611 bloburi binare și două bloburi de peste 2 MiB. Niciuna dintre verificări nu înlocuiește o scanare dedicată a întregului istoric pentru secrete.

Interogările GitHub Advisory Database au acoperit 359 de versiuni distincte din mediul local de validare Python și din grafurile de dependențe npm și NuGet din cache. Rezultatele sunt păstrate în privat pentru revizuirea responsabililor de mentenanță. Acestea sunt instantanee ale versiunilor rezolvate, nu un audit al fiecărei versiuni permise de manifest sau al tuturor dependențelor specifice platformei. Configurația de securitate a repository-ului nu a putut fi stabilită.

## Referințe

- [Referință pentru Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Ghid de migrare pentru Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Ghid nativ pentru audio Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Ghid de compilare a modelelor personalizate Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Generator de modele ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Pașii următori recomandați

1. Validați modelele implicite ale principalului proiect C# și luați în considerare versiunile mai noi ale Agent Framework după ce le verificați notele de lansare.
2. Rulați fiecare exemplu cu modelul implicit și toate backendurile Zava pe Windows și macOS, inclusiv verificarea calității transmiterii în flux, a revizuirilor, evaluării, transcrierii și rezultatelor apelurilor de instrumente. Înregistrați varianta modelului și hardware-ul.
3. Validați cap-coadă conversia și calea de înregistrare Qwen3 sau înlocuiți-le cu o rețetă actuală verificată.
4. Reverificați problemele cunoscute istorice pe hardware-ul relevant. Finalizați fluxurile de lucru separate pentru probleme, solicitări de extragere și securitate privată înainte de a declara validarea la nivelul întregului depozit.
5. Adăugați un flux de lucru pentru solicitările de extragere, fără modele, pe Windows și macOS, care restaurează dependențele, compilează și verifică stilul codului Python, rulează testele Python și JavaScript vizate, verifică sintaxa JavaScript și compilează toate cele trei proiecte C# proiecte. Adăugați un test simplu C# de verificare.

## Lista de acțiuni pentru mentenanți

- **Solicitări de extragere:** Instantaneul anterior nu conținea nicio solicitare de extragere deschisă. Actualizarea este acum deschisă ca #31; examinați lacunele de validare enumerate înainte de a o îmbina.
- **Probleme:** Cereți autorilor problemelor #29 și #30 să încerce din nou instalările respective. Examinați migrarea #7 înainte de a decide dacă o închideți. Nu se propune nicio închidere sau îmbinare fără confirmarea responsabilului.
- **Proiecte din amonte:** Ghidul Microsoft Learn despre modelele personalizate trimite către un depozit de rețete Olive indisponibil. Raportați acea legătură documentației în proiectul din amonte după ce confirmați canalul potrivit; nu a fost deschisă nicio problemă în amonte.
- **Starea comunității și securitatea:** Luați în considerare recomandările standard Microsoft privind `SECURITY.md` și contribuțiile/. Setările de securitate ale depozitului nu au fost verificate. Un responsabil ar trebui să verifice și să activeze, după caz, alertele și actualizările de securitate Dependabot, scanarea secretelor cu protecția la publicare și CodeQL.
- **Secrete:** Nu a fost disponibilă o scanare dedicată a întregului istoric, așadar nu se poate trage nicio concluzie privind rotirea secretelor.
- **Medii de execuție și modele:** Finalizați testele cu modelele implicite, în special cazurile de alocare nativă JavaScript și de selectare a furnizorului C# ; testele pe macOS și NPU rămân neverificate. Evaluați separat versiunile mai noi ale Agent Framework.

### Schițe de rapoarte pentru proiecte din amonte

Aceste propuneri pentru proiecte din amonte sunt doar schițe. Confirmați depozitul potrivit și reproduceți comportamentul înainte de a le trimite.

**Alocarea contextului în JavaScript nativ**

> **Titlu:** Conversația nativă Phi-3.5 implicită încearcă o alocare mare a memoriei cache pentru context
>
> Pe Windows x64, Foundry Local JavaScript SDK 2.5.0 s-a încărcat `Phi-3.5-mini-instruct-generic-cpu:2`, dar `ChatSession.processStreamingRequest()` nu a reușit să aloce o memorie cache cheie-valoare pentru un context de 131.072 de tokeni. O limită de ieșire nu a dus la o rulare finalizată verificată. Vă rugăm să clarificați cum poate fi limitată alocarea contextului nativ și dacă lungimea de context raportată de model este cea așteptată.

**C# selectarea modelelor în funcție de furnizor**

> **Titlu:** Varianta TensorRT RTX a fost selectată după eșecul configurării furnizorului CUDA
>
> Pe Windows x64, cu Foundry Local C# SDK 2.5.0, descărcarea furnizorului CUDA a eșuat, în timp ce ceilalți furnizori s-au înregistrat. Căutarea implicită `phi-3.5-mini` a selectat o variantă TensorRT RTX, a cărei încărcare a eșuat apoi deoarece lipsea `onnxruntime-genai-cuda.dll` . Vă rugăm să clarificați cum ar trebui să aleagă aplicațiile o variantă utilizabilă după configurarea parțială a furnizorilor.

**Legătura către documentația despre modelele personalizate**

> **Titlu:** Ghidul de compilare a modelelor personalizate trimite către rețete Olive indisponibile
>
> Ghidul de compilare a modelelor personalizate Foundry Local trimite către un depozit de rețete Olive care a returnat HTTP 404 la verificare. Vă rugăm să confirmați locația actuală a rețetelor și să actualizați legătura. Atelierul trimite către documentația Olive ca alternativă temporară.

**Metadate privind durata audio în JavaScript**

> **Titlu:** Clarificați metadatele privind durata returnate de transcrierea audio nativă
>
> Într-o verificare doar din cache pe Windows x64, cu Foundry Local JavaScript SDK 2.5.0 și `whisper-tiny`, un fișier WAV scurt a returnat textul transcrierii fără să fie observată durata audio. Vă rugăm să confirmați dacă se așteaptă metadate privind durata și, dacă da, să documentați cum pot fi obținute. Reproduceți problema cu SDK-ul actual înainte de a o raporta.

**Omisii în audio lung cu Whisper**

> **Titlu:** Whisper medium poate omite cea mai mare parte a unei solicitări audio de 30 de secunde
>
> Pe Windows x64, cu Python SDK 2.5.0 și `openai-whisper-medium-generic-cpu:4`, intervalul de 30–60 de secunde din materialul atelierului `zava-full-project-walkthrough.wav` a returnat doar `the` cu opțiunea engleză. Două solicitări separate de 15 secunde pentru același interval au returnat semnificativ mai mult vorbire. De asemenea, exemplele Python și JavaScript nemodificate au omis pasaje din rezultatele complete. Vă rugăm să investigați durata de solicitare așteptată și dacă acest comportament este specific variantei modelului sau mediului de execuție. Aceasta este o schiță; nu a fost deschisă nicio problemă în amonte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->