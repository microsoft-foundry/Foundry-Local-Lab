# Érvényesítési jelentés: SDK- és tartalomfrissítés

## Hatókör és összefoglaló

Ez a jelentés az angol forrású Foundry Local-műhelyt, -mintákat és -telepítési erőforrásokat foglalja össze. Rögzíti az elvégzett ellenőrzéseket és azokat a területeket, amelyeket nem sikerült érvényesíteni. A létrehozott fordítások nem tartoznak bele.

- Frissítve: a Python-, JavaScript- és C# SDK-példák és angol nyelvű útmutató; a létrehozott fordításokat nem módosítottuk.
- Windows x64 rendszeren több Python-példa futott egy gyorsítótárazott, kis méretű modellel. Az alapértelmezett modellel végzett értékelések mindhárom sávban teljesítették az öt esetből álló pontozólapokat; a Python- és JavaScript-eszközhívás végső válaszai pontatlanok voltak, noha az eszközhívások sikeresek voltak.
- A Python regressziós tesztjei és a JavaScript mock-alapú eszközhívási tesztjei sikeresek voltak. Mindhárom C# projekt szigorú buildje sikeres volt, miután a fő projekthez az Agent Framework 1.28.0 verziót választottuk. Az elkülönített JavaScript-futtatások a gyorsítótárazott modellel az SDK-t, az eszközhívást és egy korlátozott Zava-folyamatot próbáltak ki.
- macOS, Windows ARM64/A macOS, a Windows ARM64, az NPU, az egyéni modell konvertálása, az alapértelmezett modell teljes körű lefedettsége és a teljes Zava felhasználói felületi folyamat továbbra sem ellenőrzött.

## Tesztkörnyezet

A megfigyelt éles futtatások Windows x64 rendszeren, Intel Core Ultra 9 285H processzoron, Foundry Local CLI 0.14.0, Python 3.13.14 és Python SDK 2.5.0 használatával történtek. A Python Agent Framework verziója `1.0.0b261106`, az OpenAI Python SDK-é pedig 2.54.0 volt. A telepített műhelyjegyzék verziótartományt engedélyez; ezek a ténylegesen tesztelt verziók.

A Python SDK 2.3.1-es wheelje, amely a jegyzékben megadott minimum, tartalmazza a Whisper-minta által használt audioimportokat. Ez a statikus ellenőrzés nem bizonyítja, hogy a minta ezzel a régebbi verzióval is fut.

A JavaScript-ellenőrzések Node.js 24.24.0 és OpenAI JavaScript SDK 4.104.0 használatával történtek. A kezdeti futtatások a Foundry Local JavaScript SDK 1.2.4-et használták. A későbbi, csak gyorsítótárat használó ellenőrzések külön, a munkamenet ideiglenes könyvtárába visszaállított ONNX Runtime 1.32.0 és ONNX Runtime GenAI 0.20.0 mellett az SDK 2.5.0-t használták. A C# buildellenőrzések a .NET SDK 10.0.405 verzióját használták.

A korábbi, éles Python-csevegési tesztek a modellaliast és a gyorsítótárat memóriában felülbírálták, hogy a gyorsítótárazott `qwen2.5-0.5b` CPU-változatot használják. A mintafájlokban továbbra is a dokumentált aliasok az alapértelmezettek. A sikeres Whisper-tesztek ezt használták: `whisper-tiny`, nem a minta alapértelmezett értékét `whisper-medium`; a későbbi, alapértelmezett modellel végzett próbálkozásokat alább rögzítjük.

A C# éles futtatások a fő projekt munkamenet-helyi másolatát használták, a műhelyprojektével megegyező függőségekkel. Ez a másolat gyorsítótárazott `qwen2.5-0.5b` vagy `whisper-tiny` CPU-modelleket használt, kihagyta a végrehajtási szolgáltatók letöltését, és egy hiányzó modell letöltése helyett hibával leállt. Ezek nem érvényesítik sem az alapértelmezett aliasokat, sem a módosítatlan indítási konfigurációt.

Ezen a másolaton a `dotnet run --no-build --project <copy> -- <command>` sikeresen befejeződött a következőhöz: `chat`, `rag`, `agent`, `multi`, `toolcall` és `whisper` (a következővel: `samples/audio/zava-customer-inquiry.wav` kifejezetten átadva). A `eval` parancs hat eredmény után érvénytelen bírói JSON miatt leállt. A folyamat sikeres kilépése nem bizonyítja a válaszok minőségét.

A C# záró konzolos feladatot is kipróbáltuk egy munkamenet-helyi másolatban a gyorsítótárazott, kis méretű modellel, letiltott letöltésekkel és újrapróbálkozásokkal, valamint rövidebb promptokkal és tokenkorlátokkal. A folyamat lefutott, de a cikk csonka volt és pontatlan állításokat tartalmazott. A másolat SourceLink-metaadatok nélkül készült, mivel nem Git-munkakönyvtárban volt; a tényleges projekt már sikeresen átment a szigorú builden.

A JavaScript éles futtatásai elkülönített másolatokat és a következő helyi másolatát használták: `qwen2.5-0.5b`. A záró feladathoz a másolatok az alapértelmezett aliast erre a CPU-modellre cserélték, csak már gyorsítótárazott modellt fogadtak el, letiltották a letöltéseket és az újrapróbálkozásokat, valamint rövidebb promptokat és tokenkorlátokat használtak. A webes másolat egy ideiglenes loopback-portot is használt. A korlátozott CLI-folyamatot megismételtük az SDK 2.5.0-val. Ezek a futtatások nem bizonyítják az alapértelmezett modellek viselkedését, a teljes visszajelzési ciklust vagy a válaszok teljes körű minőségét.

## Leltár

A leltár az angol forrású, követett fájlokat tartalmazza, és a célzott teszteket azonosítja, nem pedig a tesztlefedettség teljességét. Az utolsó commit dátumai erre az ágra vonatkoznak. A létrehozott fordítások és a lefordított képek nem szerepelnek benne.

| Elérési út | Típus | Nyelv/futtatókörnyezet | Függőségi fájl | Tesztek | Utolsó commit |
|---|---|---|---|---|---|
| `.gitignore` | Konfiguráció | Vegyes | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentáció | Markdown/szöveg | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentáció | Markdown/szöveg | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentáció | Markdown/szöveg | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentáció | Markdown/szöveg | — | N/A | 2026-03-06 |
| `README.md` | Dokumentáció | Markdown/szöveg | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentáció | Markdown/szöveg | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Minta | .NET | `csharp/csharp.csproj` | Nem | 2026-12-13 |
| `csharp/BasicChat.cs` | Minta | .NET | `csharp/csharp.csproj` | Nem | 2026-12-13 |
| `csharp/MultiAgent.cs` | Minta | .NET | `csharp/csharp.csproj` | Nem | 2026-12-13 |
| `csharp/Program.cs` | Minta | .NET | `csharp/csharp.csproj` | Nem | 2026-03-11 |
| `csharp/RagPipeline.cs` | Minta | .NET | `csharp/csharp.csproj` | Nem | 2026-12-13 |
| `csharp/SingleAgent.cs` | Minta | .NET | `csharp/csharp.csproj` | Nem | 2026-12-13 |
| `csharp/ToolCalling.cs` | Minta | .NET | `csharp/csharp.csproj` | Nem | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Minta | .NET | `csharp/csharp.csproj` | Célzott | 2026-12-13 |
| `csharp/csharp.csproj` | Konfiguráció | .NET | `csharp/csharp.csproj` | Nem | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Erőforrás | Kép | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Erőforrás | Kép | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Erőforrás | Kép | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Erőforrás | Kép | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Erőforrás | Kép | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Erőforrás | Kép | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Erőforrás | Kép | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Erőforrás | Kép | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Erőforrás | Kép | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Minta | Node.js | `javascript/package.json` | Célzott | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Teszt | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Minta | Node.js | `javascript/package.json` | Nem | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Minta | Node.js | `javascript/package.json` | Nem | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Minta | Node.js | `javascript/package.json` | Célzott | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Teszt | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Minta | Node.js | `javascript/package.json` | Célzott | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Teszt | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Minta | Node.js | `javascript/package.json` | Nem | 2026-12-13 |
| `javascript/foundry-local.mjs` | Minta | Node.js | `javascript/package.json` | Nem | 2026-12-13 |
| `javascript/package.json` | Konfiguráció | Node.js | `javascript/package.json` | Nem | 2026-12-13 |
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
| `package.json` | Konfiguráció | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Minta | Python | `python/requirements.txt` | Célzott | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Minta | Python | `python/requirements.txt` | Nem | 2026-12-13 |
| `python/foundry-local-rag.py` | Minta | Python | `python/requirements.txt` | Nem | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Minta | Python | `python/requirements.txt` | Célzott | 2026-12-13 |
| `python/foundry-local-whisper.py` | Minta | Python | `python/requirements.txt` | Célzott | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Minta | Python | `python/requirements.txt` | Nem | 2026-12-13 |
| `python/foundry-local.py` | Minta | Python | `python/requirements.txt` | Nem | 2026-12-13 |
| `python/requirements.txt` | Konfiguráció | Python | `python/requirements.txt` | Nem | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Teszt | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Teszt | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Teszt | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Teszt | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Teszt | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Teszt | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Erőforrás | Hang/dokumentáció | Lásd a hanggal kapcsolatos README-fájlt | Nem | 2026-03-11 |
| `samples/audio/generate_samples.py` | Szkript | Python | Lásd a hanggal kapcsolatos README-fájlt | Célzott | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Erőforrás | Hang/dokumentáció | Lásd a hanggal kapcsolatos README-fájlt | Nem | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Erőforrás | Hang/dokumentáció | Lásd a hanggal kapcsolatos README-fájlt | Nem | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Erőforrás | Hang/dokumentáció | Lásd a hanggal kapcsolatos README-fájlt | Nem | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Erőforrás | Hang/dokumentáció | Lásd a hanggal kapcsolatos README-fájlt | Nem | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Erőforrás | Hang/dokumentáció | Lásd a hanggal kapcsolatos README-fájlt | Nem | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Erőforrás | Hang/dokumentáció | Lásd a hanggal kapcsolatos README-fájlt | Nem | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Teszt | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Teszt | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfiguráció | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Teszt | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Szkript | PowerShell | — | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nem | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nem | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nem | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nem | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Alkalmazás | Python | `zava-creative-writer-local/src/api/requirements.txt` | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfiguráció | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nem | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Alkalmazás | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfiguráció | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nem | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Alkalmazás | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfiguráció | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nem | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Célzott | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nem | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nem | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfiguráció | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nem | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nem | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nem | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nem | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Célzott | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Alkalmazás | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nem | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Teszt | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Teszt | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Teszt | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Teszt | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Felhasználói felület | Böngésző | — | Nem | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Felhasználói felület | Böngésző | — | Nem | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Felhasználói felület | Böngésző | — | Nem | 2026-03-11 |

A checkoutban nem található `.github/` könyvtár, repository CI workflow, Dependabot-konfiguráció, CodeQL workflow, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` vagy `CONTRIBUTING.md` más ilyen elem. A repository beállításait és a szervezeti szintű biztonsági funkciókat nem ellenőriztük.

## Laborfeladatok és kódok megfeleltetése

| Rész | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-gyakorlatok | CLI-gyakorlatok | CLI-gyakorlatok |
| 2–3: SDK és csevegés | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Egyetlen ügynök | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Többügynökös rendszer | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava záróprojekt | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Értékelés | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Egyéni modellek | Laborparancsok és beágyazott példák | Laborparancsok és beágyazott példák | Laborparancsok és beágyazott példák |
| 11: Eszközhívás | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Webes felhasználói felület | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Összegzés | Összefoglaló | Összefoglaló | Összefoglaló |

A 12. rész a fájlokat itt osztja meg: `zava-creative-writer-local/ui/`A 9. rész ezt használja: `samples/audio/`. Az 1., 10. és 13. részhez nincs minden nyelven külön mintafájl. A megfeleltetett fájlok léteznek; ez az ellenőrzés nem bizonyítja, hogy minden kódrészletet futtattak.

## Eredmények részenként és tanulási útvonalanként

| Rész | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | A CLI verzióját, katalógusát és modellinformációs parancsait Windows rendszeren ellenőriztük. Az alapértelmezett interaktív modellfuttatást nem ellenőriztük újra. | Ugyanaz a CLI. | Ugyanaz a CLI. |
| 2–3: SDK és csevegés | Az SDK-kezelő, a modellbetöltés, a dinamikusan felderített végpont és a streamelt csevegés a gyorsítótárazott kis modellel működött. | Az SDK 2.5.0 natív csevegési mintájának csak a gyorsítótárat használó másolata streamelt választ. Az alapértelmezett aliast ebben a futtatásban nem teszteltük, és a válasz tényszerű hibákat tartalmazott. | Az alapértelmezett csevegési minta sikeresen lefutott a szolgáltató beállítása után. |
| 4: RAG | A minta a gyorsítótárazott kis modellel futott. A kimenet minőségét nem pontoztuk szisztematikusan. | Az SDK 2.5.0 korlátozott másolata a gyorsítótárazott modellel futott, de a lekért kontextusban nem szereplő telepítési részleteket is tartalmazott. | Az alapértelmezett RAG-minta a szolgáltató beállítása után lefutott; a megalapozottság minőségét nem pontoztuk szisztematikusan. |
| 5–6: Ügynökök | Az együgynökös és többügynökös minták a gyorsítótárazott kis modellel futottak. Megfigyeltük az Agent Framework teljes válaszait és streamelt válaszait; egy kétfordulós munkamenet felidézte az első fordulóban megadott nevet. | Az SDK 2.5.0 korlátozott másolatai a gyorsítótárazott modellel befejezték az együgynökös és többügynökös hívásokat; a többügynökös kimenet csonkolva volt. | Az alapértelmezett együgynökös és többügynökös minták a szolgáltató beállítása után befejeződtek; a kimenet minőségét nem pontoztuk szisztematikusan. |
| 7: Zava záróprojekt | A szimulált ügynökökkel végzett tesztek lefedik az elfogadást és a két javítási kört. A teljes, éles API-folyamatot nem futtattuk. | A gyorsítótárazott modellel futtatott, korlátozott CLI-másolat elvégezte a kutatást, a termékkeresést, az írást és a szerkesztést az SDK 2.5.0-val. Az alapértelmezett beállításokat és a javításokat nem teszteltük. | A gyorsítótárazott modellel futtatott, korlátozott konzolminta elvégezte a folyamatot. A cikk csonkolva volt és pontatlanságokat tartalmazott; az alapértelmezett beállításokat és a javításokat nem ellenőriztük. |
| 8: Értékelés | Az alapértelmezett modell mindkét ötesetes pontozólapot kitöltötte. Egy korábbi, kis modellel végzett futtatás érvénytelen bírói kimenet miatt hét eredmény után leállt. | Az alapértelmezett modell mindkét ötesetes pontozólapot kitöltötte. Egy korábbi, korlátozott kis modellel végzett futtatás érvénytelen bírói kimenet miatt egy eredmény után leállt. | A szolgáltató beállításának sikeres befejezése után az alapértelmezett modell mindkét ötesetes pontozólapot kitöltötte. Egy korábbi, gyorsítótárazott modellel végzett futtatás érvénytelen bírói kimenet miatt hat eredmény után leállt. |
| 9: Whisper | Az alapértelmezett `whisper-medium` minta mind a hat WAV-fájlból szöveget adott vissza darabolással, de a hosszú átiratból részek hiányoztak. A teljes átirat pontosságát nem értékeltük. | Az alapértelmezett `whisper-medium` minta mind a hat WAV-fájlból szöveget adott vissza darabolással, de a hosszú átiratból részek hiányoztak. A teljes átirat pontosságát nem értékeltük. | A CPU-t használó `whisper-medium` ellenőrző másolat mind a hat fájlt átírta az alábbi összehasonlításban. Az alapértelmezett CUDA-változat betöltődött, de az átírás az első fájlnál meghiúsult, mert nem álltak rendelkezésre a futtatókörnyezeti függőségek. |
| 10: Egyéni modellek | A Qwen3 átalakítását, regisztrálását és következtetését nem futtattuk. | Egyéni modellel végzett következtetést nem futtattunk. | Egyéni modellel végzett következtetést nem futtattunk. |
| 11: Eszközhívás | A gyorsítótárazott modell ezt kérte: `get_weather`; a végső válasz azonban tévesen hibát állított. | A szimulált eszközöket használó tesztek lefedik az eszköz eredményét tartalmazó beszélgetést és a közvetlen választ. Az SDK 2.5.0 gyorsítótárazott modellel végzett futtatása ezt kérte: `get_weather`, de a végső válasz tévesen hibát állított. | Az ellenőrző másolat ezt kérte: `get_weather`, de a végső válasz tévesen hibát állított. |
| 12: Webes felhasználói felület | Az alapértelmezett FastAPI-futtatás érvényes NDJSON-t és írói szöveget streamelt az Edge-ben, de tíz percen belül nem jutott el a szerkesztőig. | Az alapértelmezett webes futtatás érvényes NDJSON-t és írói szöveget streamelt az Edge-ben, de tíz percen belül nem jutott el a szerkesztőig. | Az alapértelmezett webes futtatás érvényes NDJSON-t streamelt az Edge-ben, és eljutott a szerkesztő által kért javításig. A következő szerkesztői válasz érvénytelen volt, és a felhasználói felület hibát jelzett; ennek ellenére minden jelvény változatlanul `done`maradt. A sikeres befejezés nem igazolt. |

A 13. rész és a fennmaradó, módosítatlan műhelytartalom kívül esett ezen a célzott frissítési felülvizsgálaton. A „nem futtatva” állapot nem jelent sikeres eredményt.

### További ellenőrzések az alapértelmezett modellel

Ezeket az ellenőrzéseket Windows x64 rendszeren végeztük, engedélyezve a modell- és végrehajtásszolgáltató-letöltéseket. Az eredmények nem igazolhatók más platformokon vagy hardveren.

| Terület | Megfigyelt eredmény |
|---|---|
| Python-csevegés és RAG | A dokumentált `phi-3.5-mini` csevegési és RAG-minták válaszokat adtak. Az átirányított csevegési kimenet kezdetben meghiúsult a Windows-konzol kódolása miatt; a beállítás módosítása erre: `PYTHONUTF8=1` lehetővé tette a csevegés befejezését. A RAG-válasz minőségét nem értékeltük szisztematikusan. |
| Python-eszközhívás | Az alapértelmezett `qwen2.5-0.5b` minta időjárási eszközt kért, de helytelen végső választ adott. Egy munkamenethez kötött másolat, amelyben csak a promptot módosítottuk, a népességre vonatkozó eszközt kérte, és 8,8 milliót adott vissza. Az átirányított kimenethez UTF-8 kellett. |
| Python-eszközhívás / Qwen3 | A következőket használó memóriabeli másolatok: `qwen3-0.6b` a megfelelő promptokhoz az időjárási és a népességi eszközöket kérték. Mindkettő kezdetben üres végső választ adott. Egy későbbi, frissített mintával végzett időjárási futtatás megjelenítette az eszköz eredményét, majd kifejezett, üres válaszra utaló hibával lépett ki. |
| Python-eszközhívás / Phi-4-mini | A memóriában tárolt másolat a(z) `phi-4-mini` használatával letöltötte és betöltötte a modellt, de közvetlen válaszként strukturált eszközhívás helyett szöveges JSON-függvénykérést adott vissza. Az eszköz nem futott le. |
| Python-ügynök és FastAPI | A kezdeti alapértelmezett indítások a katalógus átviteli hibái után meghiúsultak, és azt jelezték, hogy a kiválasztott modell nem található. Ez nem bizonyítja, hogy az aliasok nem léteznek. Egy későbbi FastAPI-újrapróbálkozás betöltötte az alapértelmezett modellt, és kiszolgálta a közös felhasználói felületet headless Edge-ben. A cikkre irányuló kérés HTTP 200 választ és 789 érvényes NDJSON-rekordot adott vissza, beleértve a streamelt írói szöveget; a kutatói és marketingjelvény elérte a `done`értéket, míg az íróé `running` és a szerkesztőé `waiting`maradt. A kérés tíz percen belül nem fejeződött be, ezért az értékelő visszacsatolási hurkot nem ellenőriztük. |
| Python Whisper | Az első alapértelmezett `whisper-medium` futtatás a katalógus átviteli hibái után meghiúsult. Egy későbbi, védett újrapróbálkozás letöltötte a modellt, mind a hat WAV-fájlhoz szöveget adott vissza, és sikeresen kilépett; a leghosszabb fájlt kilenc részre bontotta, de a kimenetéből jelentős szakaszok hiányoztak. A teljes átirat pontosságát nem értékeltük. |
| Python-értékelés | Miután egy kezdeti futtatást leállítottunk a memóriaterhelés miatt, az alapértelmezett `phi-3.5-mini` CPU-modell védett futtatása befejezte mindkét, öt esetből álló pontozólapot. Az alapérték-összpontszám 0,95, a specializálté 0,97 volt; a modellbíró mind a tíz választ 5/5-re értékelte. Ezek az automatikus pontszámok nem bizonyítják a válaszok minőségét. |
| JavaScript-csevegés | Az alapértelmezett `phi-3.5-mini` modell letöltődött és betöltődött, de a natív generálás nem tudott kulcs-érték gyorsítótárat lefoglalni a modell 131 072 tokenes kontextusához. Egy kisebb kimeneti korláttal végzett újrapróbálkozás választ adott, de a kilépés megerősítése előtt leállítottuk, amikor a párhuzamos ellenőrzések majdnem kimerítették a rendelkezésre álló memóriát. Egy további, védett újrapróbálkozást leállítottunk, amikor a szabad memória a biztonsági küszöb alá csökkent. Nem igazoltuk, hogy a korlát megoldást jelent. |
| JavaScript-értékelés | Az alapértelmezett `phi-3.5-mini` modell befejezte mindkét, öt esetből álló pontozólapot. Az alapérték-összpontszám 0,95, a specializálté 0,97 volt; a modellbíró mind a tíz választ 5/5-re értékelte. Ezek az automatikus pontszámok nem bizonyítják a válaszok minőségét. |
| JavaScript-eszközhívás | Az alapértelmezett `qwen2.5-0.5b` minta az időjárás-eszközt kérte, és megjelenítette annak szimulált eredményét, de a végső válasz tévesen hibát állított. |
| JavaScript-eszközhívás / Qwen3 | Egy elszigetelt másolat, amelyben csak az aliast erre változtattuk: `qwen3-0.6b` kérte az időjárás-eszközt, megjelenítette az eredményt, majd kilépett az új, kifejezetten üres választ jelző hibával. |
| JavaScript-eszközhívás / Phi-4-mini | Egy elszigetelt másolat, amelyben csak az aliast erre változtattuk: `phi-4-mini` leállt, miután a modell letöltése nem fejeződött be nyolc percen belül. Az eszközhívást nem teszteltük. |
| JavaScript Whisper | Az alapértelmezett minta a(z) `openai-whisper-medium-generic-cpu:4`használatával mind a hat WAV-fájlhoz szöveget adott vissza, és sikeresen kilépett. A leghosszabb felvételt kilenc részre bontotta; kimenetéből részek hiányoztak, a teljes átirat pontosságát pedig nem értékeltük. |
| JavaScript-web | Az alapértelmezett háttérrendszer kezdetben a katalógus átviteli hibái után meghiúsult; egy újrapróbálkozás betöltötte az alapértelmezett CPU-modellt, és kiszolgálta a közös felhasználói felületet headless Edge-ben. A cikkre irányuló kérés HTTP 200 választ és 724 érvényes NDJSON-rekordot adott vissza, beleértve a streamelt írói szöveget; a kutatói és marketingjelvény elérte a `done`értéket, míg az íróé `running` és a szerkesztőé `waiting`maradt. A kérés tíz percen belül nem fejeződött be, ezért az értékelő visszacsatolási hurkot nem ellenőriztük. |
| C# csevegés, RAG és ügynökök | A kezdeti csevegési beállítás meghiúsult, amikor az SDK egy TensorRT RTX-modellt választott a CUDA-szolgáltató letöltésének hibája után. A szolgáltató sikeres beállítását követően a módosítatlan `chat`, `rag`, `agent` és `multi` parancsok befejeződtek a következővel: `phi-3.5-mini-instruct-trtrtx-gpu:2`. A kimenet minőségét nem pontoztuk módszeresen. |
| C# web | Egy kezdeti futtatás a CUDA-szolgáltató letöltésének hibája után egy TensorRT RTX-változatot választott; a modellbetöltés a hiányzó CUDA-könyvtár miatt meghiúsult. Egy későbbi újrapróbálkozás befejezte a szolgáltató beállítását, és kiszolgálta a felhasználói felületet headless Edge-ben. A cikkre irányuló kérés HTTP 200 választ és 3016 érvényes NDJSON-rekordot adott vissza. A szerkesztő módosítást kért, ami újraindította a kutatást és az írást, de a következő szerkesztői válasz érvénytelen volt, és a felhasználói felület hibát jelzett, miközben mind a négy jelvény `done`. |
| C# eszközhívás | Egy későbbi futtatásnál a végrehajtási szolgáltató beállítása sikeresnek bizonyult, és az alapértelmezett `qwen2.5-0.5b` letöltődött, de a kiválasztott OpenVINO NPU-változat nem töltődött be, mert egy kísérleti ONNX Runtime-függvény nem volt elérhető. Az eszközhívásig és a végső válaszig nem jutott el. |
| C# értékelés | Miután a végrehajtási szolgáltató beállítása sikeresnek bizonyult, az alapértelmezett `phi-3.5-mini-instruct-trtrtx-gpu:2` modell befejezte mindkét, öt esetből álló pontozólapot. Az alapérték-összpontszám 0,93, a specializálté 0,94 volt; a modellbíró mind a tíz választ 5/5-re értékelte. Ezek az automatikus pontszámok nem bizonyítják a válaszok minőségét. |
| C# Whisper | Az alapértelmezett `whisper-medium` letöltése és `openai-whisper-medium-cuda-gpu:3` betöltése sikeres volt a szolgáltató beállítása után. Az átírás az első WAV-fájlnál meghiúsult: a futtatókörnyezet a következőt jelezte: `nvrtc64_120_0.dll` hiányzik, valamint cuDNN Flash Attention gráfhiba történt. |
| 10. rész – builder | `onnxruntime-genai` A 0.20.0 települt, de a builder súgója nem működött, mert a(z) `onnx_ir` hiányzott. A builder előfeltételeinek telepítése a beállított csomagforrásból TLS-időtúllépésekbe és csomagintegritási eltérésbe ütközött. Egy későbbi újrapróbálkozás ismét megbukott az integritás-ellenőrzésen; ezt nem kerültük meg. A Hugging Face modellkonfigurációja elérhető volt, de konverziót, gyorsítótár-regisztrációt és következtetést nem futtattunk. |

### 9. rész – hosszú hangfelvételek utóellenőrzése

Az eredeti alapértelmezett Python- és JavaScript-futtatásokból egyaránt jelentős részek hiányoztak `zava-full-project-walkthrough.wav` annak ellenére, hogy kiírták a zárómondatot. Egy külön, korlátozott Python SDK 2.5.0-s ellenőrzés a felvétel 30–60 másodperces szakaszán ugyanazt a(z) `openai-whisper-medium-generic-cpu:4` modellváltozatot és angol nyelvi beállítást használta. Csak ennyit adott vissza: `the`. Ugyanezen intervallum két, 15 másodperces kérésre bontása a generátor referencia-szövegéből sokkal többet adott vissza. Ez az egyetlen szakasz nem igazolt megbízható darabméretet.

Egy későbbi A/B-futtatás előtt az összehasonlítás a következőt határozta meg: **rendezett szó-visszahívás** a kisbetűs ASCII alfanumerikus szótokének leghosszabb közös részsorozata osztva a referencia tokéneinek számával `samples/audio/generate_samples.py`értékben. Ez figyelmen kívül hagyja a kis- és nagybetűket, valamint az írásjeleket, de nem normalizálja a kimondott számokat és termékneveket; a szóátfedést méri, nem a jelentést vagy a tényszerű pontosságot. A 15 másodpercre váltáshoz minden befejezett futási szálban legalább 0,05-ös javulás kellett a hat fájl súlyozatlan átlagában, és egyetlen fájl sem csökkenhetett 0,02-nél többel. Ezek gyakorlati szűrőfeltételek, nem statisztikai garanciák.

A Python-, JavaScript- és C# minták munkamenet-helyi másolatai a hat, verziókezelésben lévő WAV-fájlt dolgozták fel Windows x64-en, SDK 2.5.0-val, angol beállítással és `openai-whisper-medium-generic-cpu:4`: egyszer 30 másodperces, egyszer pedig 15 másodperces darabokkal. A másolatok munkamenet-helyi modell-gyorsítótárat használtak; a C# kifejezetten a CPU-változatot választotta, és kihagyta a szolgáltatóletöltéseket. A 15 másodperces C-köteg az utolsó fájlig jutott, mielőtt az ötperces korlát leállította; ez a fájl külön, új munkamenetben is lefutott ugyanazzal a modellel és darabmérettel. A kerekített visszahívási pontszámok mindhárom futási szálban azonosak voltak:

| Felvétel | 30 másodperc | 15 másodperc |
|---|---:|---:|
| Ügyfélmegkeresés | 1.000 | 1.000 |
| Teljes projektbemutató | 0.717 | 0.752 |
| Termékértékelés | 0.926 | 0.543 |
| Projekttervezés | 0.876 | 0.570 |
| Támogatási hívás | 0.988 | 0.988 |
| Műhely előkészítése | 0.940 | 0.933 |
| **Súlyozatlan átlag** | **0.908** | **0.798** |

A rövidebb darabok javították a hosszú fájl pontszámát, de két másik fájlét jelentősen rontották, ezért az előre meghatározott szűrési feltétel nem teljesült, és a minták 30 másodperces darabokat használnak. Ezek beállításonként és egyetlen CPU-változaton végzett egyszeri futtatások, a C# utolsó fájlját külön futtattuk; nem bizonyítják az általános egyenértékűséget, pontosságot vagy a kihagyások okát. Hasonlítsa össze a teljes átiratokat a felvételeikkel.

### 8. rész – ismételt összehasonlítás

Mindegyik futási szálban további egy, módosítatlan alapértelmezett modellértékelést futtattunk sorban, ugyanazon a Windows x64-es gépen, ugyanazzal az adatkészlettel, promptváltozatokkal, SDK-verziókkal és modellváltozatokkal, mint a fenti befejezett futtatásokban. A Python és a JavaScript a következőt használta: `Phi-3.5-mini-instruct-generic-cpu:2`; a C# ezt használta: `phi-3.5-mini-instruct-trtrtx-gpu:2`. Mindhárom ismétlés befejeződött.

Az ismétlések előtt ez az ellenőrzés gyakorlati szűrési tűréshatárokat határozott meg a megjelenített, kerekített pontszámokra: legfeljebb 0,05 abszolút eltérés az összpontszámoknál, 0,10 minden szabálypontszámnál, valamint egy pont minden 1–5-ös bírói pontszámnál. Az összpontszám küszöbe öt százalékpontos szűrési határ; a szabálypontszám küszöbe figyelembe veszi a diszkrét kulcsszó-lefedettség kis változását, a bírói küszöb pedig egy ordinális lépést enged. Ezek összehasonlítási döntések, nem statisztikailag megállapított határok vagy minőségi garanciák.

| Futási szál | Alapérték-összpontszám: első → ismétlés | Specializált összpontszám: első → ismétlés | Esetenkénti összehasonlítás |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Mind a tíz szabálypontszám, bírói pontszám, kulcsszóarány és hossz/tiltott kifejezésre vonatkozó ellenőrzés változatlan maradt. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Mind a tíz szabálypontszám, bírói pontszám, kulcsszóarány és hossz/tiltott kifejezésre vonatkozó ellenőrzés változatlan maradt. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Tízből hét szabálypontszám változott; három esetben meghaladta a 0,10-es eseti tűréshatárt. Mind a tíz bírói pontszám 5/5 maradt, a hosszellenőrzések pedig változatlanok voltak. Egy tiltott kifejezésre vonatkozó ellenőrzés sikertelenről sikeresre változott. |

A C#esetében a megváltozott szabálypontszámok a következők voltak: 2. alapérték-eset: 0,87 → 1,00; 3.: 0,93 → 0,87; 4.: 0,87 → 1,00; specializált 1. eset: 1,00 → 0,93; 2.: 1,00 → 0,93; 3.: 0,87 → 0,93; 4.: 0,67 → 0,93. A tiltott kifejezésre vonatkozó változás a 4. specializált esetben történt. Az összpontszámok minden változása a 0,05-ös szűrési határon belül maradt; a C# esetszintű ingadozása ennek ellenére meghaladta a szabálypontszámra vonatkozó szűrési határt. A minták nem határoznak meg általános, esetszintű megfelelési küszöböt.

Ezek két futtatásból származó megfigyelések futási szálanként, nem bizonyítják az általános reprodukálhatóságot vagy a tényszerű pontosságot. A megjelenített azonos pontszámok nem bizonyítják, hogy a modell válaszai is azonosak.

## Ellenőrzések és korlátozások

| Ellenőrzés | Eredmény |
|---|---|
| `python -m unittest discover -s python/tests -v` | Tizenöt célzott Python-teszt sikeres volt, többek között az eszközeredmény kimenetének és az üres válasz kezelésének, a hanggenerátor hibakezelésének, a bírói válasz feldolgozásának, a hosszú WAV-fájlok darabolásának, az írói stream lezárásának és a koordinátor módosítási keretezésének tesztje. |
| Capstone-szerkesztő regressziós ellenőrzései | Két Python-teszt, két JavaScript-teszt és egy C# tesztkeret ellenőrzi az elfogadott, módosított és hibás szerkesztői döntéseket. A Python- és JavaScript-tesztek a kezdeti és a módosítási útvonalon fellépő hibás eseményeket is ellenőrzik. Mindkét C# capstone-projekt figyelmeztetéseket hibaként kezelve készült el. |
| WAV-darabolási regressziós ellenőrzések | Kilenc, több futási szálra kiterjedő konfigurált teszt sikeres volt, köztük a hat verziókezelésben lévő WAV-fejléc, a kanonikus és kitöltött darabok, a bájtról bájtra történő PCM-megőrzés és a hibás bemenetek elutasításának ellenőrzése JavaScriptben és C#-ben. A kizárólag JavaScriptet futtató ellenőrzés négy tesztet teljesített, és kihagyott öt, több futási szálra kiterjedő esetet, amikor a tesztkeretek nem voltak konfigurálva. |
| Python-fordítás | Mind a 20 nyomon követett angol forrásfájlt lefordítottuk elkülönített, rövid kimeneti elérési utakkal. |
| Python-webes füstteszt | Szimulált ügynökökkel egy FastAPI-tesztkliens visszaadta a megfelelő közös felhasználói felületi fájlokat és 30 érvényes NDJSON-rekordot egy két módosítást tartalmazó cikkkérésre. Ez nem tesztelt élő modellt vagy böngészőt. |
| `node --test` az eszközhívási és értékelési teszteken | Öt teszt sikeresen lefutott egy elkülönített SDK 2.5.0-telepítésen, beleértve a hozzáadott üresválasz-regressziót; az API-válaszok szimuláltak voltak. |
| JavaScript-függőségellenőrzések | Mindkét JavaScript-manifeszt próbatelepítése feloldotta az SDK 2.5.0-t és a deklarált függőségi korlátozásokat. A feloldott függőségi gráfokra vonatkozó tanácsadói lekérdezések nem jeleztek találatot; a tanácsadói források teljessége ismeretlen. Nem jöttek létre tárolói zárolófájlok. |
| `node --check` | Mind a 18 JavaScript-fájl sikeresen átment a szintaktikai ellenőrzésen. Miután a megfelelő natív csomagot visszaállítottuk a próbakörnyezetbe, egy elkülönített SDK-próba és kiválasztott, gyorsítótárazott modellekkel végzett futtatások sikeresen elindultak. |
| JavaScript-webes füstteszt | Egy elkülönített másolat elindult a következővel: `node --no-warnings server.mjs` és egy gyorsítótárazott modellel. Egy korlátozott `POST /api/article` 200-as választ adott vissza folyamat- és részleges írói eseményekkel. Az elérési út javítása után a(z) `GET /` és a(z) `GET /app.js` 200-as választ adtak vissza, és megegyeztek a közös felhasználói felületi fájlokkal; a POST-kérést nem ismételtük meg. |
| `dotnet build -warnaserror` | Mindkét capstone-projekt függőségei visszaálltak, és a projektek lefordultak egy buildfüggőség-frissítés után. A fő projekt a Agent Framework 1.28.0 és OpenAI 2.15.0 verziókkal állt helyre és készült el. Az 1.29.0 verziót választottuk legújabb stabil kiadásként, de nem volt elérhető a beállított forrásból (`NU1102`); futásidejű viselkedését nem ellenőriztük. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Az aktuális források alapján a parancs nem jelzett sebezhető csomagokat. Ez nem bizonyítja, hogy a források teljes tanácsadási adatbázist tartalmaznak. |
| A főprojekt kompatibilitási buildje | A Part 2 katalógusával, a Part 5 beszélgetésével és a Part 6 címsor-részleteivel, valamint az Agent Framework 1.28.0-val készített, munkamenethez kötött másolat. Egy külön tesztkeret 12 értékelő-parseresetet sikeresen lefuttatott ezen a másolaton. |
| C# RID nélküli ellenőrzés | Windows x64 rendszeren egy munkamenethez kötött projektmásolat, amelyből eltávolították a `RuntimeIdentifier` tulajdonságot, figyelmeztetéseket hibaként kezelve lefordult. Ezután a gyorsítótárazott modellel futtatott csevegést az SDK 2.5.0-val; az ARM64 és a macOS ellenőrzése még nem történt meg. |
| Ruff | A Python-példák, tesztek, hanggenerátor és capstone API sikeresen lefutottak `ruff check` kilenc hiba kijavítása után. |
| Dokumentáció | A Markdown- és HTML-helyi hivatkozások, kép-hivatkozások és helyi horgonyok ellenőrzése során a 136 hivatkozás között nem találtunk hibát. A platformra mutató hivatkozás javítása után 58 nyilvános URL és a rájuk hivatkozott horgonyok sikeresen válaszoltak. Kilenc helyi példa, három XML-névtér-azonosító és egy csomagszolgáltatási URL kimaradt az ellenőrzésből. Az ellenőrzés nem terjed ki minden Markdown-hivatkozási formátumra, és nem futtat le minden kódrészletet. |
| Kép- és hangfájlok | Mind a 18 nyomon követett kép SVG-ként feldolgozható volt, vagy átment a PNG CRC- és képadatfolyam-ellenőrzéseken. Mind a hat nyomon követett WAV-fájl fejléce olvasható volt. Egy Windowsos ideiglenes futtatás hat WAV-fájlt generált a pyttsx3 2.99-cel; a frissített szkript külön létrehozott és ellenőrzött egy rövid WAV-fájlt, majd a második futtatáskor helyesen kihagyta azt. |
| Mermaid CLI | A gyökérmanifest ideiglenes, szkriptek nélküli telepítése egy meglévő helyi Edge böngésző használatával egy kis tesztábrát SVG-be renderelt. A repóban nincs nyomon követett `.mmd` forrásfájl. |
| Generált fájlok | A frissítési commitok nem tartalmaztak lefordított fájlokat, modellfájlokat vagy generált hangot. |
| NPU-ellenőrző szkript | `tests/validate-npu-workaround.tests.ps1` Windows PowerShellben és PowerShell 7-ben szimulált sikeres és sikertelen esetekkel sikeresen lefutott. Windows x64 rendszeren az előzetes ellenőrzés ténylegesen leállt ennél: `NU1102` a minták futtatása előtt; az NPU-n történő végrehajtás nem igazolt. |

Az első, darabolás nélküli Python Whisper-kérés csonkolta a 34,9 másodperces felvételt. Darabolással egy 251,8 másodperces felvétel eljutott az utolsó mondatig. Mindhárom sáv mind a hat mellékelt felvételhez szöveget adott vissza, csak a gyorsítótárazott `whisper-tiny` ellenőrzési másolatokat használva. Ez a lefedettség javulását bizonyítja, nem pedig a teljes átírási minőség vagy a nyelvek közötti paritás igazolását. A JavaScript és a C# most már megkeresi a RIFF formátum- és adatdarabokat; a Python a szabványos `wave` parsert használja.

A hat fájlos ellenőrzésekhez a következő parancsokat használtuk: `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` és `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. A másolatok a mellékelt WAV-könyvtárat és a gyorsítótárazott CPU-modellt használták, és megtagadták a modell letöltését; az alapértelmezett `whisper-medium` konfigurációt nem tesztelték. A teljes JavaScript-tesztfelderítést két másik teszt hiányzó checkout-függőségei megakadályozták; a célzott WAV- és szerkesztőtesztek sikeresen lefutottak.

Az értékelési minták mostantól elfogadnak önálló JSON-pontszámot, illetve nem JSON-szövegben egyértelműen azonosítható pontszámot is, és jelzik, ha hiányzik az indoklás. Az egyéb érvénytelen értékelői válaszok alapértelmezett pontszám létrehozása helyett leállítják a futást. Az áttekintett laborok a meglévő workshopstruktúrát használják, és célzott magyarázatokkal, illetve fenntartásokkal egészültek ki, de a teljes kezdőbarát írási ellenőrzőlista – beleértve a fokozatosan felépített kódpéldákat és a szakaszbevezetőket – nem teljesül következetesen. A teljes stílusmegfelelőség kijelentése előtt további pedagógiai felülvizsgálat szükséges.

## Issue- és pull request-állapot

A 2026-12-13-i, csak olvasási célú lekérdezés három nyitott issue-t, egyetlen nyitott pull requestet sem, valamint az előző 90 napban lezárt issue-t sem talált. Mindhárom nyitott issue-hoz nem volt címke vagy felelős rendelve; a #7-es issue-nél több mint 60 napja nem történt aktivitás. Az alábbi javaslatok nem GitHub-műveletek.

| Issue | Rész / nyelv | Kategória | Súlyosság | Állapot | Duplikátum / felsőbb szintű | Javasolt intézkedés |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API-módosítás | Magas | Megerősítve a következővel: `origin/main`: a jelentett 0.x függőség és az importok továbbra is megvannak. A frissítési ág átállítja a mintákat. | — | A lezárásról szóló döntés előtt tekintsék át az átállást. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Telepítés / Windows ARM64 | Hardver / telepítő | Magas | Az eredeti telepítési hiba ARM64-en nem volt reprodukálható. A jelentésben szereplő kiadási eszközre irányuló HEAD-kérés HTTP 200 választ adott. | Kapcsolódik a következőhöz: #30; az alapul szolgáló azonosság nem megerősített. | Az állapot meghatározása előtt kérjenek friss ARM64-es telepítési eredményt. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Telepítés / Windows x64 | Telepítő | Magas | Az eredeti képernyőkép 404-es hibát mutat. A jelentésben szereplő kiadási eszközre irányuló HEAD-kérés HTTP 200 választ adott; új telepítési kísérlet nem történt. | Kapcsolódik a következőhöz: #29; az architektúra eltér. | Az állapot meghatározása előtt kérjenek friss x64-es telepítési eredményt. |

| PR | Cím | Típus | CI | Ütközések | Kockázat | Javasolt intézkedés |
|---|---|---|---|---|---|---|
| — | Nem találtunk nyitott pull requestet | — | — | — | — | Nincs teendő. |

Nem történt címkézés, hozzászólás, lezárás vagy összevonás. A fenti issue-állapotok pillanatfelvételt mutatnak, nem teljes körű rekonstrukciót.

## Tartalmi és ellenőrzési megállapítások

| Azonosító | Terület | Megállapítás | Kategória | Súlyosság | Döntés / bizonyíték | Kapcsolódó issue |
|---|---|---|---|---|---|---|
| C1 | 8. rész / minden sáv | Az értékelő kimenete összeomlaszthatta a Pythont, vagy észrevétlenül alapértelmezett pontszámot eredményezhetett. | Hibás minta | Közepes | Javítottuk a feldolgozást, és célzott Python- és JavaScript-teszteket adtunk hozzá. Az alapértelmezett modellel futtatott tesztek és egy ismétlés mindhárom sávban mindkét pontozólapot végigfuttatta; a korábbi, kisebb modellel végzett futtatások érvénytelen értékelői kimenet miatt leálltak. A C# az ismétlésben esetszintű eltéréseket mutatott; a szélesebb körű reprodukálhatóság továbbra sem igazolt. | — |
| C2 | 10. rész | A hivatkozott Olive-receptek repó HTTP 404-es hibával válaszolt. | Hibás hivatkozás | Alacsony | A hivatkozást elérhető Olive-dokumentációra cseréltük; az aktuális Microsoft Learn-útmutató továbbra is az elérhetetlen repóra hivatkozik. Felsőbb szintű jelentés benyújtása lehetséges, de még nem történt meg. | — |
| C3 | NPU-ellenőrző szkript | A szkript rögzített, helyi checkout-útvonalat használt, és korábbi eszköz-, verzió- és végrehajtási eredményeket ellenőrzött. | Szkript | Közepes | Javítottuk az útvonalakat és a jelentéstételt, előzetes buildellenőrzést adtunk hozzá, és a naplójelzőket nem meggyőzőként jelöltük meg. A tényleges NPU-futtatás továbbra is blokkolva van. | — |
| C4 | C# / főprojekt | Az Agent Framework 1.29.0 nem volt elérhető a beállított csomagforrásból. | Függőség elérhetősége | Magas | A stabil 1.28.0-s verziót választottuk; a tényleges projekt visszaállítása és buildje sikerült, a gyorsítótárazott modellt használó másolat pedig kipróbálta az Agent Framework teljes és streamelési hívásait. A későbbi kiadások és az alapértelmezett modellel végzett futtatások továbbra sem igazoltak. | — |
| C5 | JavaScript / minden minta és a capstone | A szkriptek nélkül telepített SDK-k nem tartalmazták a teljes natív futtatókörnyezet-csomagjukat. | Környezet / SDK-telepítés | Magas | A megfelelő natív csomagokat külön állítottuk vissza egy ideiglenes környezetben; az SDK 2.5.0 indulása és a kiválasztott, gyorsítótárazott modellel végzett futtatások sikeresek voltak. Az alapértelmezett telepítés és a többi minta továbbra sem igazolt. | — |
| C6 | Telepítés / Windows | ARM64-hez és x64-hez tartozó telepítői 404-es hibákról érkezett jelentés. | Modell / futtatókörnyezet-telepítés | Magas | Mindkét korábbi eszköz-URL HTTP 200 választ adott HEAD-kérésre; a csomag telepítését és az ARM64-es végrehajtást nem teszteltük újra. | #29, #30 |
| C7 | 12. rész / JavaScript | A webkiszolgáló a közös felhasználói felületet a `src` alá oldotta fel a capstone gyökérkönyvtára helyett, ezért a statikus kérések 404-es hibával tértek vissza. | Hibás alkalmazás | Közepes | Javítottuk a felhasználói felület relatív útvonalát; egy elkülönített szerver a megfelelő HTML- és JavaScript-fájlokat adta vissza. | — |
| C8 | 9. rész / hanggenerátor | A szkript akkor is sikeres befejezést jelzett, ha egy WAV-fájl hiányzott vagy üres volt. | Hibás szkript | Közepes | Hibát váltottunk ki hiányzó vagy üres kimenet esetén, sikertelenségkor leállítottuk a motort, és célzott teszteket adtunk hozzá. | — |
| C9 | 9. rész / JavaScript | Rövid átírás olvasható szöveget adott vissza, de nem jelzett hangidőtartamot az SDK 1.2.4-es és 2.5.0-s verziójával. | SDK / API-viselkedés | Alacsony | Felsőbb szintű jelentés megfontolása előtt hasonlítsák össze az időtartam-metaadatokat az aktuális SDK-szerződéssel. | — |
| C10 | 7. és 12. rész / Python | A módosítási értesítések tuple-ök voltak, a végső kiértékelési tömbökből pedig hiányoztak a sorvégi lezárók, ami megszakította az NDJSON-keretezést; az utolsó módosítás befejezési eseményei is kimaradtak. | Hibás alkalmazás | Közepes | Javítottuk a keretezést és a végső állapotjelző eseményeket; a célzott tesztek lefedik az elfogadást, két módosítást és a szimulált HTTP-választ. Egy élő futtatás érvényes NDJSON-adatot streamelt, de tíz percen belül nem jutott el a szerkesztőig. | — |
| C11 | 7. és 12. rész / minden sáv | Az érvénytelen szerkesztői kimenetet elfogadásként kezelték, így egy felül nem vizsgált cikk jóváhagyottnak tűnhetett. | Hibás alkalmazás | Magas | Érvénytelen vagy fel nem ismert döntések elutasítása Pythonban, JavaScriptben és mindkét C# alkalmazásban; a webes háttérrendszerek hibát jeleznek. A célzott, offline tesztek mindegyik sávot lefedik. | — |
| C12 | 9. rész / JavaScript és C# | A darabolók 44 bájtos WAV-fejlécet feltételeztek, miközben mind a hat mellékelt felvétel hangadatai a 46. bájtnál kezdődnek. | Hibás minta | Közepes | A RIFF-darabok feldolgozása és a PCM-képkockák megőrzése; a sávok közötti tesztek bájtról bájtra összehasonlítják a darabok adatait, a gyorsítótárazott modellt használó ellenőrzési másolatok pedig mind a hat fájlt átírták. | — |
| C13 | Natív JavaScript-csevegés | Alapértelmezett `phi-3.5-mini` generáláskor nem sikerült lefoglalni a kontextus-gyorsítótárat Windows x64 rendszeren. | SDK / modellviselkedés | Magas | Hibaelhárítási útmutatást adtunk hozzá; a kisebb kimeneti korlát nem igazolta a biztonságos és sikeresen befejeződő alapértelmezett futtatást. Felsőbb szintű jelentés benyújtása előtt reprodukálni és kivizsgálni kell a kontextus lefoglalásának problémáját. | — |
| C14 | C# / végrehajtási szolgáltatók | A szolgáltató- és modellválasztás következtében következtetési hibák léptek fel. | SDK / szolgáltató kiválasztása | Magas | Az alapértelmezett csevegés és a webes indítás kezdetben meghiúsult a CUDA-szolgáltató beállításának hibája és egy TensorRT RTX-modell kiválasztása után; egy későbbi kiértékelési futtatás sikerült a szolgáltató beállítása után. Az eszközhívás OpenVINO NPU-változata meghiúsult, mert nem volt elérhető egy kísérleti futtatókörnyezeti függvény. Az alapértelmezett CUDA Whisper következtetés közben NVRTC-hiány és cuDNN-hiba miatt meghiúsult. Egy elkülönített CPU-változat letöltése mind a nyolc lehetséges régióban meghiúsult, ezért nem adtunk hozzá tartalék megoldást. | — |
| C15 | 11. rész / minden sáv | A labor arra utasította a tanulókat, hogy hasonlítsák össze a választ az eszközök eredményeivel, a minták azonban nem jelenítették meg a visszaadott eredményeket. | Mintakimenet | Közepes | Mindhárom sávban minden szimulált eszközeredmény kiírása a végső válasz előtt. A Python- és JavaScript-kimenetek regressziós tesztjei sikeresek voltak, az alapértelmezett Python-futtatás megjelenítette az eredményt, a C# szigorú buildje sikeres volt; a C# élő kimenete továbbra sem igazolt. | — |
| C16 | 11. rész / minden sáv | Az eszközhívás után a modell üres válaszszöveget adhatott vissza, miközben a minták sikeres folyamatot jeleztek, vagy nem jelenítettek meg használható választ. | Minták hibakezelése | Közepes | Az üres, közvetlen vagy eszközhívás utáni válaszokat hibaként kell jelezni. A célzott Python- és JavaScript-tesztek mindkét útvonalat lefedik, az élő Qwen3-ellenőrzések pedig mindkét sávban kipróbálták az eszközhívás utáni hibát. A C# szigorú buildje sikeres volt, de az élő válaszútvonala továbbra sem igazolt. | — |
| C17 | 12. rész / közös felhasználói felület | A szerkesztő egy C# módosítása közben fellépő hiba után a felhasználói felület megjelenítette a hibát, de mind a négy ügynök jelvénye továbbra is ezt mutatta: `done`. | Állapotjelzés | Közepes | Kutatóindítási eseményeket adtunk hozzá a módosításokhoz minden sávban, valamint szerkesztőindítási eseményeket a C# és a JavaScript módosítási folyamataihoz. Az Edge-ben futtatott, determinisztikus JavaScript-módosítás-majd-hiba adatfolyam megjelenítette a hibát, a szerkesztő jelvényét pedig a következő állapotban hagyta: `running`, nem pedig `error`. A közös felhasználói felület hibás állapotának kezelése és egy sikeres böngészős regressziós teszt még hátravan. | — |
| C18 | 9. rész / hosszú hanganyag | Az alapértelmezett Python- és JavaScript-átiratok jelentős részeket hagytak ki annak ellenére, hogy eljutottak az utolsó mondatig. | Modell / SDK-viselkedés | Magas | A hat fájlt és három sávot összehasonlító CPU-tesztben a 15 másodperces darabolás javította az egyik hosszú fájl pontszámát, de két másikét jelentősen rontotta. Megtartottuk a 30 másodperces darabolást, és útmutatást adtunk a tanulóknak; az ok, a megbízható darabolási stratégia és a szélesebb körű paritás továbbra sem igazolt. | — |

Az 1–3. és az 5. számú korábbi ismert hibák felsőbb szintű jelentésekre mutatnak, amelyeket lezártak és befejezettként jelöltek; ezek a lezárások nem bizonyítják, hogy az aktuális SDK-t Snapdragon hardveren ellenőrizték. Az aktuális SDK 2.5.0-s csomagja tartalmazza a `net8.0`, `net9.0` és `netstandard2.0` assembly-ket. A JavaScript Whisper-probléma továbbra sem igazolt, és nincs hozzá megerősített, megfelelő issue-hivatkozás.

## Biztonsági felülvizsgálat

Egy szűk körű, bizalmas felülvizsgálat vizsgálta a frissítést és a repó kapcsolódó határait. Nem állapított meg a frissítéssel kapcsolatban kihasználható problémát. Az ág commitjainak javításain végzett regexkeresés nem talált egyezést a vizsgált privátkulcs-, token- és kapcsolati karakterlánc-mintákra; a bináris tartalom és a fel nem ismert titokformátumok nem tartoztak az ellenőrzés hatókörébe. Egy korábbi előzményvizsgálat 1654 szöveges blobot fedett le, de kihagyott 611 bináris blobot és két, 2 MiB-nál nagyobb blobot. Egyik ellenőrzés sem helyettesíti a teljes előzményt átfogó, célzott titokvizsgálatot.

A GitHub Advisory Database lekérdezései 359 különböző verzióra terjedtek ki a helyi Python-ellenőrzési környezetből, valamint a gyorsítótárazott npm- és NuGet-függőségi gráfokból. Az eredményeket bizalmasan megőriztük a karbantartók általi felülvizsgálathoz. Ezek a feloldott verziók pillanatfelvételei, nem pedig a manifestek által megengedett összes verzió vagy az összes platformspecifikus függőség auditja. A repó biztonsági beállításait nem sikerült megállapítani.

## Hivatkozások

- [Foundry Local SDK-referencia](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK átállási útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [A Foundry Local natív hangfunkcióira vonatkozó útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Útmutató egyéni modellek fordításához a Foundry Localban](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI modellkészítő](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Javasolt következő lépések

1. Ellenőrizd a fő C# # projekt alapértelmezett modelljeit, és fontold meg az Agent Framework újabb kiadásait a kiadási megjegyzések áttekintése után.
2. Futtass minden alapértelmezettmodell-példát és minden Zava-háttérprogramot Windowson és macOS-en, beleértve a streamelést, a revíziókat, az értékelést, az átírást és az eszközhívások eredményének minőségét. Jegyezd fel a modellváltozatot és a hardvert.
3. Ellenőrizd végponttól végpontig a Qwen3 konverziós és regisztrációs folyamatát, vagy cseréld le egy igazolt, aktuális eljárásra.
4. Ellenőrizd újra a korábban ismert problémákat az érintett hardvereken. A teljes tárolóra kiterjedő validálás állítása előtt zárd le külön a problémákkal, pull requestekkel és privát biztonsági feladatokkal kapcsolatos munkafolyamatokat.
5. Adj hozzá egy modell nélküli pull request-munkafolyamatot Windowshoz és macOS-hez, amely visszaállítja a függőségeket, lefordítja és linteli a Pythont, futtatja a célzott Python- és JavaScript-teszteket, ellenőrzi a JavaScript szintaxisát, és lefordítja mindhárom C# projektet. Adj hozzá egy C# smoke tesztet.

## Karbantartói teendőlista

- **Pull requestek:** A korábbi pillanatkép nem mutatott nyitott pull requesteket. A frissítés most nyitottként szerepel: #31; egyesítés előtt tekintsd át a felsorolt validálási hiányosságokat.
- **Problémák:** Kérd meg a #29-es és a #30-as probléma bejelentőit, hogy próbálják újra a megfelelő telepítéseket. Tekintsd át a #7-es migrációt, mielőtt eldöntenéd, hogy lezárod-e. Karbantartói jóváhagyás nélkül nem javasolt sem lezárás, sem egyesítés.
- **Upstream:** A Microsoft Learn egyéni modellekről szóló útmutatója egy nem elérhető Olive-receptek tárolóra mutat. A megfelelő csatorna megerősítése után jelentsd a dokumentációs hivatkozás problémáját upstream. Upstream hibajelentés nem készült.
- **Közösségi állapot és biztonság:** Fontold meg a szabványos Microsoft `SECURITY.md` és közreműködői/támogatási útmutatást. A tároló biztonsági beállításait nem sikerült megállapítani. Egy karbantartónak ellenőriznie kell, és szükség szerint engedélyeznie kell a Dependabot-riasztásokat és biztonsági frissítéseket, a titokkeresést push protectionnel, valamint a CodeQL-t.
- **Titkok:** Nem állt rendelkezésre teljes előzményre kiterjedő, célzott titokkeresés, ezért a titkok cseréjéről nem vonható le következtetés.
- **Futtatókörnyezetek és modellek:** Végezd el az alapértelmezett modellek futtatását, különösen a natív JavaScript-allokációs és C# szolgáltatóválasztási eseteket; a macOS-es és NPU-s futtatásokat még nem ellenőriztük. Az Agent Framework újabb verzióit külön értékeld.

### Tervezetek upstream hibajelentésekhez

Ezek a lehetséges upstream hibajelentések egyelőre csak tervezetek. Beküldés előtt erősítsd meg a megfelelő tárolót, és reprodukáld a viselkedést.

**Natív JavaScript-kontextus-allokáció**

> **Cím:** Az alapértelmezett Phi-3.5 natív csevegés nagy kontextusgyorsítótár-allokációt kísérel meg
>
> Windows x64-en a Foundry Local JavaScript SDK 2.5.0 betöltötte `Phi-3.5-mini-instruct-generic-cpu:2`-t, de `ChatSession.processStreamingRequest()` nem sikerült lefoglalnia egy kulcs-érték gyorsítótárat egy 131 072 tokenes kontextushoz. A kimeneti korlát nem eredményezett igazoltan befejezett futást. Kérjük, pontosítsák, hogyan korlátozható a natív kontextusallokáció, és hogy a modell által jelzett kontextushossz elvárt-e.

**C# szolgáltatót figyelembe vevő modellválasztás**

> **Cím:** A CUDA-szolgáltató beállításának sikertelensége után a TensorRT RTX-változat lett kiválasztva
>
> Windows x64-en, a Foundry Local C# SDK 2.5.0-val a CUDA-szolgáltató letöltése sikertelen volt, miközben a többi szolgáltató regisztrálása sikerült. Az alapértelmezett `phi-3.5-mini` keresés egy TensorRT RTX-változatot választott ki, amelynek betöltése ezután azért hiúsult meg, mert hiányzott a `onnxruntime-genai-cuda.dll` . Kérjük, pontosítsák, hogyan válasszanak az alkalmazások használható változatot részleges szolgáltatóbeállítás után.

**Hivatkozás az egyéni modellek dokumentációjában**

> **Cím:** Az egyéni modellek fordításáról szóló útmutató egy nem elérhető Olive-receptekre mutat
>
> A Foundry Local egyéni modellek fordításáról szóló útmutatója egy Olive-receptek tárolóra mutat, amely az ellenőrzéskor HTTP 404-es hibát adott vissza. Kérjük, erősítsék meg a receptek aktuális helyét, és frissítsék a hivatkozást. A workshop átmeneti alternatívaként az Olive dokumentációjára mutat.

**JavaScript-hang időtartamának metaadatai**

> **Cím:** A natív hangátírás által visszaadott időtartam-metaadatok pontosítása
>
> Windows x64-en, a Foundry Local JavaScript SDK 2.5.0-val végzett, csak a gyorsítótárat használó ellenőrzés során és a `whisper-tiny`használatával egy rövid WAV-fájl átírt szöveget adott vissza, de megfigyelhető hangidőtartamot nem. Kérjük, erősítsék meg, hogy várható-e időtartam-metaadat, és ha igen, dokumentálják, hogyan szerezhető meg. Hibajelentés beküldése előtt reprodukáld a problémát az aktuális SDK-val.

**A Whisper hosszú hanganyagokból kihagy részeket**

> **Cím:** A Whisper medium kihagyhatja egy 30 másodperces hangkérés nagy részét
>
> Windows x64-en, a Python SDK 2.5.0-val és a `openai-whisper-medium-generic-cpu:4`használatával a workshop `zava-full-project-walkthrough.wav` 30–60 másodperc közötti szakaszára csak ezt adta vissza: `the` az angol beállítással. Ugyanarra a szakaszra két külön, 15 másodperces kérés lényegesen több beszédet adott vissza. A módosítatlan Python- és JavaScript-példák teljes kimenetéből is hiányoztak részek. Kérjük, vizsgálják meg, mekkora kérési hossz várható, és hogy ez a viselkedés a modellváltozatra vagy a futtatókörnyezetre jellemző-e. Ez csak tervezet; upstream hibajelentés nem készült.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->