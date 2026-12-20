# Validointiraportti: SDK:n ja sisällön päivitys

## Rajaus ja yhteenveto

Tämä raportti kattaa englanninkielisen Foundry Local -työpajan, esimerkit ja käyttöönottoresurssit. Siinä kirjataan suoritetut tarkistukset ja alueet, joita ei voitu validoida. Automaattisesti luodut käännökset on jätetty pois.

- Päivitettiin Python-, JavaScript- ja C# SDK-esimerkkejä ja englanninkielisiä ohjeita; automaattisesti luotuja käännöksiä ei muokattu.
- Windows x64:ssä useita Python-esimerkkejä suoritettiin välimuistissa olevalla pienellä mallilla. Oletusmallin arvioinneissa kaikki kolme rataa suorittivat molemmat viiden tapauksen pisteytyslistat; Pythonin ja JavaScriptin lopulliset työkalukutsuvastaukset olivat epätarkkoja onnistuneista työkalukutsuista huolimatta.
- Pythonin regressiotestit ja JavaScriptin valepohjaiset työkalukutsutestit läpäistiin. Kaikki kolme C# -projektia läpäisivät tiukat koontiversiot, kun pääprojektiin valittiin Agent Framework 1.28.0. Eristetyissä JavaScript-ajoissa testattiin SDK:ta, työkalukutsuja ja rajattua Zava-putkea välimuistissa olevalla mallilla.
- macOS, Windows ARM64/NPU, mukautetun mallin muunto, oletusmallin kattava testaus ja koko Zavan käyttöliittymäputki ovat edelleen validoimatta.

## Testiympäristö

Havaitut suoritukset tehtiin Windows x64:ssä, Intel Core Ultra 9 285H -prosessorilla, Foundry Local CLI 0.14.0:lla, Python 3.13.14:llä ja Python SDK 2.5.0:lla. Python Agent Framework oli `1.0.0b261106`, ja OpenAI Python SDK oli 2.54.0. Asennetun työpajamanifestin sallima versioalue on laajempi; nämä ovat todellisuudessa testatut versiot.

Python SDK 2.3.1 -paketti, joka on manifestin vähimmäisversio, määrittelee Whisper-esimerkin käyttämät ääni-importit. Tämä staattinen tarkistus ei osoita, että esimerkki toimii tällä vanhemmalla versiolla.

JavaScript-tarkistuksissa käytettiin Node.js 24.24.0:aa ja OpenAI JavaScript SDK 4.104.0:aa. Alkuvaiheen ajoissa käytettiin Foundry Local JavaScript SDK 1.2.4:ää. Myöhemmissä vain välimuistia käyttävissä tarkistuksissa käytettiin SDK 2.5.0:aa sekä ONNX Runtime 1.32.0:aa ja ONNX Runtime GenAI 0.20.0:aa, jotka palautettiin erikseen istunnon väliaikaishakemistoon. C# -koontitarkistuksissa käytettiin .NET SDK 10.0.405:tä.

Aiemmissa reaaliaikaisissa Python-chat-testeissä mallin aliasta ja välimuistia ohitettiin muistissa, jotta voitiin käyttää välimuistissa olevaa `qwen2.5-0.5b` CPU-versiota. Esimerkkitiedostoissa käytetään edelleen dokumentoituja oletusaliaksia. Onnistuneissa Whisper-testeissä käytettiin `whisper-tiny`, ei esimerkin oletusarvoa `whisper-medium`; myöhemmät oletusmallilla tehdyt yritykset on kirjattu alla.

C# -reaaliaikaiset ajot käyttivät pääprojektin istuntokohtaista kopiota, jonka riippuvuudet olivat samat kuin työpajaprojektissa. Kopiossa käytettiin välimuistissa olevia `qwen2.5-0.5b` - tai `whisper-tiny` CPU-malleja, ohitettiin suoritusympäristön lataukset ja epäonnistuttiin sen sijaan, että puuttuva malli olisi ladattu. Ne eivät validoi oletusaliaksia tai muuttamatonta käynnistysmääritystä.

Tässä kopiossa `dotnet run --no-build --project <copy> -- <command>` suoritettiin onnistuneesti kohteille `chat`, `rag`, `agent`, `multi`, `toolcall` ja `whisper` (käyttäen `samples/audio/zava-customer-inquiry.wav` nimenomaisesti annettua). Komento `eval` keskeytyi virheelliseen tuomarin JSON-muotoon kuuden tuloksen jälkeen. Prosessin onnistunut päättyminen ei osoita vastausten laatua.

C# -huippuprojektin konsolisovellusta testattiin myös istuntokohtaisessa kopiossa välimuistissa olevalla pienellä mallilla, lataukset ja uudelleenyritykset poissa käytöstä sekä lyhyemmillä kehotteilla ja token-rajoilla. Putki valmistui, mutta artikkeli jäi katkonaiseksi ja sisälsi virheellisiä väitteitä. Kopio koottiin ilman SourceLink-metatietoja, koska se oli Git-työkansion ulkopuolella; varsinainen projekti oli jo läpäissyt tiukan koontitarkistuksen.

JavaScriptin reaaliaikaisissa ajoissa käytettiin eristettyjä kopioita ja paikallista kopiota kohteesta `qwen2.5-0.5b`. Huippuprojektia varten kopioissa oletusalias korvattiin tällä CPU-mallilla, edellytettiin mallin olevan jo välimuistissa, estettiin lataukset ja uudelleenyritykset sekä lyhennettiin kehotteita ja token-rajoja. Verkkokopiossa käytettiin lisäksi tilapäistä loopback-porttia. Rajattu CLI-putki toistettiin SDK 2.5.0:lla. Nämä ajot eivät osoita oletusmallin toimintaa, koko palautesilmukkaa tai vastausten kokonaislaatua.

## Sisältöluettelo

Sisältöluettelo kattaa seuratut englanninkieliset lähdetiedostot ja esittelee kohdennetut testit, ei kattavaa testipeittoa. Viimeisen commitin päivämäärät koskevat tätä haaraa. Automaattisesti luodut käännökset ja käännetyt kuvat on jätetty pois.

| Polku | Tyyppi | Kieli/suoritusympäristö | Riippuvuustiedosto | Testit | Viimeisin commit |
|---|---|---|---|---|---|
| `.gitignore` | Määritys | Sekalaisia | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentaatio | Markdown/teksti | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentaatio | Markdown/teksti | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentaatio | Markdown/teksti | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentaatio | Markdown/teksti | — | N/A | 2026-03-06 |
| `README.md` | Dokumentaatio | Markdown/teksti | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentaatio | Markdown/teksti | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/BasicChat.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/MultiAgent.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/Program.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Ei | 2026-03-11 |
| `csharp/RagPipeline.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/SingleAgent.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/ToolCalling.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Esimerkki | .NET | `csharp/csharp.csproj` | Kohdennettu | 2026-12-13 |
| `csharp/csharp.csproj` | Määritys | .NET | `csharp/csharp.csproj` | Ei | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Resurssi | Kuva | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Resurssi | Kuva | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Resurssi | Kuva | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Resurssi | Kuva | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Resurssi | Kuva | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Resurssi | Kuva | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Resurssi | Kuva | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Resurssi | Kuva | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Resurssi | Kuva | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Esimerkki | Node.js | `javascript/package.json` | Kohdennettu | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Testi | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Esimerkki | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Esimerkki | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Esimerkki | Node.js | `javascript/package.json` | Kohdennettu | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Testi | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Esimerkki | Node.js | `javascript/package.json` | Kohdennettu | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Testi | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Esimerkki | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/foundry-local.mjs` | Esimerkki | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `javascript/package.json` | Määritys | Node.js | `javascript/package.json` | Ei | 2026-12-13 |
| `labs/part1-getting-started.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Harjoitus | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Harjoitus | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Harjoitus | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Määritys | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Esimerkki | Python | `python/requirements.txt` | Kohdennettu | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Esimerkki | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/foundry-local-rag.py` | Esimerkki | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Esimerkki | Python | `python/requirements.txt` | Kohdennettu | 2026-12-13 |
| `python/foundry-local-whisper.py` | Esimerkki | Python | `python/requirements.txt` | Kohdennettu | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Esimerkki | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/foundry-local.py` | Esimerkki | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/requirements.txt` | Määritys | Python | `python/requirements.txt` | Ei | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Testi | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Testi | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Testi | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Testi | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Testi | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Testi | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Resurssi | Ääni/dokumentaatio | Katso äänen README-tiedosto | Ei | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skripti | Python | Katso äänen README-tiedosto | Kohdennettu | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Resurssi | Ääni/dokumentaatio | Katso äänen README-tiedosto | Ei | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Resurssi | Ääni/dokumentaatio | Katso äänen README-tiedosto | Ei | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Resurssi | Ääni/dokumentaatio | Katso äänen README-tiedosto | Ei | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Resurssi | Ääni/dokumentaatio | Katso äänen README-tiedosto | Ei | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Resurssi | Ääni/dokumentaatio | Katso äänen README-tiedosto | Ei | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Resurssi | Ääni/dokumentaatio | Katso äänen README-tiedosto | Ei | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Testi | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Testi | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Asetukset | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Testi | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skripti | PowerShell | — | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Sovellus | Python | `zava-creative-writer-local/src/api/requirements.txt` | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Asetukset | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Sovellus | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Asetukset | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Sovellus | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Asetukset | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Kohdennettu | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Asetukset | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Kohdennettu | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Sovellus | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ei | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Testi | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Testi | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Testi | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Testi | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Käyttöliittymä | Selain | — | Ei | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Käyttöliittymä | Selain | — | Ei | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Käyttöliittymä | Selain | — | Ei | 2026-03-11 |

Ei `.github/` hakemistoa, repositorion CI-työnkulkua, Dependabot-määritystä tai CodeQL-työnkulkua `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` eikä `CONTRIBUTING.md` löytynyt checkoutista. Repositorion asetuksia ja organisaatiotason tietoturvaominaisuuksia ei tarkistettu.

## Labran ja koodin vastaavuus

| Osio | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI-harjoitukset | CLI-harjoitukset | CLI-harjoitukset |
| 2–3: SDK ja chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Yksi agentti | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Useita agentteja | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Zava-lopputyö | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Arviointi | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Mukautetut mallit | Labrakomennot ja esimerkit koodissa | Labrakomennot ja esimerkit koodissa | Labrakomennot ja esimerkit koodissa |
| 11: Työkalukutsut | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Verkkokäyttöliittymä | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Yhteenveto | Yhteenveto | Yhteenveto | Yhteenveto |

Osio 12 käyttää samoja tiedostoja kuin `zava-creative-writer-local/ui/`. Osiossa 9 käytetään tiedostoa `samples/audio/`. Osioilla 1, 10 ja 13 ei ole omaa esimerkkitiedostoa kaikilla kielillä. Vastaavat tiedostot ovat olemassa; tämä tarkistus ei osoita, että jokainen koodiesimerkki olisi suoritettu.

## Tulokset osioittain ja kehityspoluittain

| Osio | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI:n versio-, luettelo- ja mallitietokomennot havaittiin Windowsissa. Oletusarvoista vuorovaikutteista malliajoa ei tarkistettu uudelleen. | Sama CLI. | Sama CLI. |
| 2–3: SDK ja chat | SDK:n hallinta, mallin lataus, dynaamisesti löydetty päätepiste ja suoratoistettu chat toimivat välimuistissa olleella pienellä mallilla. | SDK 2.5.0:n natiivista chat-esimerkistä tehty välimuistia käyttävä kopio suoratoisti vastauksen. Oletusaliasta ei testattu kyseisellä ajokerralla, ja vastaus sisälsi asiavirheitä. | Oletusarvoinen chat-esimerkki suoritettiin onnistuneesti palveluntarjoajan määrityksen jälkeen. |
| 4: RAG | Esimerkki suoritettiin välimuistissa olleella pienellä mallilla. Tulosteen laatua ei arvioitu järjestelmällisesti. | Rajattu kopio SDK 2.5.0:sta suoritettiin välimuistissa olleella mallilla, mutta se sisälsi asennustietoja, joita haetussa kontekstissa ei ollut. | Oletusarvoinen RAG-esimerkki suoritettiin palveluntarjoajan määrityksen jälkeen; vastauksen perusteltuutta ei arvioitu järjestelmällisesti. |
| 5–6: Agentit | Yhden ja usean agentin esimerkit suoritettiin välimuistissa olleella pienellä mallilla. Agent Frameworkin täydelliset ja suoratoistetut vastaukset havaittiin; kaksivuoroinen istunto muisti ensimmäisellä vuorolla annetun nimen. | Rajatuilla SDK 2.5.0 -kopioilla suoritettiin yhden ja usean agentin kutsut välimuistissa olleella mallilla; usean agentin tuloste katkaistiin. | Oletusarvoiset yhden ja usean agentin esimerkit suoritettiin palveluntarjoajan määrityksen jälkeen; tulosteen laatua ei arvioitu järjestelmällisesti. |
| 7: Zava-lopputyö | Valetuissa agenttitesteissä käsitellään hyväksyntää ja kahta muokkauskierrosta. Koko reaaliaikaista API-putkea ei suoritettu. | Rajattu, välimuistissa olevaa mallia käyttävä CLI-kopio suoritti tutkimuksen, tuotteen haun, kirjoittamisen ja muokkauksen SDK 2.5.0:lla. Oletusasetuksia ja muokkauskierroksia ei testattu. | Rajattu välimuistissa olevaa mallia käyttävä konsolikopio suoritti putken. Artikkeli katkaistiin ja siinä oli epätarkkuuksia; oletusasetuksia ja muokkauskierroksia ei ole varmennettu. |
| 8: Arviointi | Oletusmalli suoritti molemmat viiden tapauksen pisteytykset. Aiempi pienellä mallilla tehty ajo pysähtyi seitsemän tuloksen jälkeen tuomarin virheellisen tulosteen vuoksi. | Oletusmalli suoritti molemmat viiden tapauksen pisteytykset. Aiempi rajattu pienellä mallilla tehty ajo pysähtyi yhden tuloksen jälkeen tuomarin virheellisen tulosteen vuoksi. | Palveluntarjoajan määritys onnistui, minkä jälkeen oletusmalli suoritti molemmat viiden tapauksen pisteytykset. Aiempi välimuistissa olevaa mallia käyttänyt ajo pysähtyi kuuden tuloksen jälkeen tuomarin virheellisen tulosteen vuoksi. |
| 9: Whisper | Oletusarvoinen `whisper-medium` esimerkki palautti tekstiä kaikista kuudesta WAV-tiedostosta paloittelua käyttäen, mutta pitkästä litteroinnista puuttui sisältöä. Litteroinnin tarkkuutta kokonaisuudessaan ei arvioitu. | Oletusarvoinen `whisper-medium` esimerkki palautti tekstiä kaikista kuudesta WAV-tiedostosta paloittelua käyttäen, mutta pitkästä litteroinnista puuttui sisältöä. Litteroinnin tarkkuutta kokonaisuudessaan ei arvioitu. | CPU:ta käyttävä `whisper-medium` validointikopio litteroi kaikki kuusi tiedostoa alla olevassa vertailussa. Oletusarvoinen CUDA-versio latautui, mutta litterointi epäonnistui ensimmäisen tiedoston kohdalla, koska ajonaikaiset riippuvuudet eivät olleet käytettävissä. |
| 10: Mukautetut mallit | Qwen3:n muunnosta, rekisteröintiä ja päättelyä ei suoritettu. | Mukautetun mallin päättelyä ei suoritettu. | Mukautetun mallin päättelyä ei suoritettu. |
| 11: Työkalukutsut | Välimuistissa ollut malli pyysi `get_weather`; sen lopullinen vastaus väitti virheellisesti, että oli tapahtunut virhe. | Valepohjaiset testit kattavat työkalutuloksen sisältävän keskustelun ja suoran vastauksen. SDK 2.5.0:aa käyttävä ajo välimuistissa olleella mallilla pyysi `get_weather`, mutta sen lopullinen vastaus väitti virheellisesti, että oli tapahtunut virhe. | Validointikopio pyysi `get_weather`, mutta sen lopullinen vastaus väitti virheellisesti, että oli tapahtunut virhe. |
| 12: Verkkokäyttöliittymä | Oletusarvoinen FastAPI-ajo suoratoisti kelvollista NDJSON-dataa ja kirjoittajatekstiä Edgessä, mutta ei päässyt editoriin kymmenessä minuutissa. | Oletusarvoinen verkkokäyttöliittymän ajo suoratoisti kelvollista NDJSON-dataa ja kirjoittajatekstiä Edgessä, mutta ei päässyt editoriin kymmenessä minuutissa. | Oletusarvoinen verkkokäyttöliittymän ajo suoratoisti kelvollista NDJSON-dataa Edgessä ja pääsi editorin pyytämään muokkaukseen. Seuraava editorin vastaus oli virheellinen ja käyttöliittymä näytti virheen; kaikkien merkkien tila pysyi silti `done`. Onnistunutta valmistumista ei ole varmennettu. |

Osio 13 ja muu muuttamaton työpajasisältö eivät kuuluneet tähän kohdennettuun päivitystarkasteluun. Tila ”ei suoritettu” ei tarkoita hyväksyttyä tulosta.

### Lisätarkistuksia oletusmallilla

Nämä tarkistukset suoritettiin Windows x64:llä, ja mallien sekä suorituspalveluiden lataukset olivat käytössä. Tulokset eivät osoita, että ne pätevät muilla alustoilla tai laitteistoilla.

| Alue | Havaittu tulos |
|---|---|
| Python-chat ja RAG | Dokumentoidut `phi-3.5-mini` chat- ja RAG-esimerkit tuottivat vastauksia. Chat-tulosteen uudelleenohjaus epäonnistui aluksi Windows-konsolin merkistökoodauksen vuoksi; asetuksen `PYTHONUTF8=1` muuttaminen mahdollisti chatin suorittamisen loppuun. RAG-vastauksen laatua ei arvioitu järjestelmällisesti. |
| Python-työkalukutsut | Oletusarvoinen `qwen2.5-0.5b` esimerkki pyysi säätyökalua mutta antoi virheellisen lopullisen vastauksen. Istuntokohtainen kopio, jossa muutettiin vain kehotetta, pyysi väestötyökalua ja palautti 8,8 miljoonaa. Tulosteen uudelleenohjaus edellytti UTF-8-merkistöä. |
| Python-työkalukutsut / Qwen3 | Muistissa olevat kopiot, joissa käytettiin `qwen3-0.6b` pyysivät omien kehotteidensa mukaisesti sää- ja väestötyökaluja. Molemmat palauttivat aluksi tyhjän lopullisen vastauksen. Seuraava sääajo, jossa käytettiin päivitettyä esimerkkiä, näytti työkalun tuloksen ja päättyi nimenomaiseen tyhjää vastausta koskevaan virheeseen. |
| Python-työkalukutsut / Phi-4-mini | Muistissa oleva kopio, jossa käytettiin `phi-4-mini` ladattiin ja malli käynnistyi, mutta se palautti suoraan tekstimuotoisen JSON-funktiopyynnön rakenteisen työkalukutsun sijaan. Työkalua ei suoritettu. |
| Python-agentti ja FastAPI | Alkuperäiset oletusasetuksilla tehdyt käynnistykset epäonnistuivat luettelon siirtovirheiden jälkeen, ja niiden mukaan valittua mallia ei löytynyt. Tämä ei osoita, ettei aliaksia olisi olemassa. Myöhempi FastAPI-yritys latasi oletusmallin ja tarjosi jaetun käyttöliittymän headless Edge -selaimessa. Artikkelipyyntö palautti HTTP 200 -vastauksen ja 789 kelvollista NDJSON-tietuetta, mukaan lukien kirjoittajan virtautettua tekstiä; tutkijan ja markkinoinnin tunnisteet saavuttivat `done`, kun taas kirjoittaja pysyi tilassa `running` ja muokkaaja tilassa `waiting`. Pyyntö ei valmistunut kymmenessä minuutissa, joten arvioijan palautesilmukkaa ei voitu varmistaa. |
| Python Whisper | Ensimmäinen oletusasetuksilla tehty `whisper-medium` ajo epäonnistui luettelon siirtovirheiden jälkeen. Myöhempi suojattu uudelleenyritys latasi mallin, palautti tekstiä kaikista kuudesta WAV-tiedostosta ja päättyi onnistuneesti; pisin tiedosto jaettiin yhdeksään osaan, mutta tuloksesta puuttui huomattavia kohtia. Litteroinnin tarkkuutta kokonaisuudessaan ei arvioitu. |
| Python-arviointi | Kun ensimmäinen ajo keskeytettiin muistipaineen vuoksi, oletusarvoisella `phi-3.5-mini` suoritinmallilla tehty suojattu ajo suoritti molemmat viiden tapauksen tuloskortit loppuun. Yhdistetty perustulos oli 0,95 ja erikoistunut tulos 0,97; mallituomari antoi kaikille kymmenelle vastaukselle arvosanan 5/5. Nämä automaattiset pisteet eivät osoita vastausten laatua. |
| JavaScript-keskustelu | Oletus `phi-3.5-mini` malli ladattiin ja käynnistyi, mutta natiivin generoinnin yhteydessä ei pystytty varaamaan avainarvovälimuistia mallin 131,072 tokenin kontekstia varten. Pienemmällä tulostusrajalla tehty uusintayritys tuotti vastauksen, mutta se keskeytettiin ennen poistumisen varmistamista, kun samanaikaiset tarkistukset olivat lähes kuluttaneet käytettävissä olevan muistin. Myöhempi suojattu uusintayritys keskeytettiin, kun vapaa muisti alitti turvarajan. Rajoituksen ei ole varmistettu korjaavan ongelmaa. |
| JavaScript-arviointi | Oletus `phi-3.5-mini` malli suoritti molemmat viiden tapauksen tuloskortit loppuun. Yhdistetty perustulos oli 0,95 ja erikoistunut tulos 0,97; mallituomari antoi kaikille kymmenelle vastaukselle arvosanan 5/5. Nämä automaattiset pisteet eivät osoita vastausten laatua. |
| JavaScript-työkalukutsut | Oletus `qwen2.5-0.5b` esimerkki pyysi säätyökalua ja näytti sen simuloidun tuloksen, mutta loppuvastauksessa väitettiin virheellisesti, että tapahtui virhe. |
| JavaScript-työkalukutsut / Qwen3 | Erillisessä kopiossa muutettiin vain alias muotoon `qwen3-0.6b` pyydettiin säätyökalua ja näytettiin tulos, minkä jälkeen suoritus päättyi uuteen nimenomaiseen tyhjän vastauksen virheeseen. |
| JavaScript-työkalukutsut / Phi-4-mini | Erillisessä kopiossa muutettiin vain alias muotoon `phi-4-mini` keskeytettiin, koska mallin lataus ei valmistunut kahdeksassa minuutissa. Työkalukutsuja ei testattu. |
| JavaScript Whisper | Oletusesimerkissä käytettiin `openai-whisper-medium-generic-cpu:4`, palautettiin tekstiä kaikista kuudesta WAV-tiedostosta ja suoritus päättyi onnistuneesti. Pisin tallenne jaettiin yhdeksään osaan; tuloksesta puuttui kohtia, eikä litteroinnin tarkkuutta kokonaisuudessaan arvioitu. |
| JavaScript-verkkosovellus | Oletustaustajärjestelmä epäonnistui aluksi luettelon siirtovirheiden jälkeen; uudelleenyritys latasi oletusarvoisen CPU-mallin ja tarjosi jaetun käyttöliittymän headless Edge -selaimessa. Artikkelipyyntö palautti HTTP 200 -vastauksen ja 724 kelvollista NDJSON-tietuetta, mukaan lukien kirjoittajan virtautettua tekstiä; tutkijan ja markkinoinnin tunnisteet saavuttivat `done`, kun taas kirjoittaja pysyi tilassa `running` ja muokkaaja tilassa `waiting`. Pyyntö ei valmistunut kymmenessä minuutissa, joten arvioijan palautesilmukkaa ei voitu varmistaa. |
| C# -keskustelu, RAG ja agentit | Keskustelun alkuasetukset epäonnistuivat, kun SDK valitsi TensorRT RTX -mallin CUDA-toimittajan latauksen epäonnistuttua. Toimittajan onnistuneen asennuksen jälkeen muuttamattomat `chat`, `rag`, `agent` - ja `multi` komennot suoritettiin loppuun tilassa `phi-3.5-mini-instruct-trtrtx-gpu:2`. Tulosten laatua ei pisteytetty järjestelmällisesti. |
| C# -verkkosovellus | Ensimmäisessä ajossa valittiin TensorRT RTX -muunnelma CUDA-toimittajan latauksen epäonnistuttua; mallin lataus epäonnistui, koska CUDA-kirjasto puuttui. Myöhempi uudelleenyritys sai toimittajan asennuksen valmiiksi ja tarjosi käyttöliittymän headless Edge -selaimessa. Artikkelipyyntö palautti HTTP 200 -vastauksen ja 3 016 kelvollista NDJSON-tietuetta. Muokkaaja pyysi korjausta, minkä jälkeen tutkimus ja kirjoittaminen suoritettiin uudelleen, mutta seuraava muokkaajan vastaus oli virheellinen ja käyttöliittymä näytti virheen, vaikka kaikki neljä tunnistetta pysyivät tilassa `done`. |
| C# -työkalukutsut | Myöhemmässä ajossa suoritusympäristön määrityksen ilmoitettiin onnistuneen, ja oletus `qwen2.5-0.5b` ladattiin, mutta valittu OpenVINO NPU -muunnelma ei käynnistynyt, koska kokeellinen ONNX Runtime -toiminto ei ollut käytettävissä. Työkalukutsuun ja sen loppuvastaukseen ei päästy. |
| C# -arviointi | Kun suoritusympäristön määrityksen ilmoitettiin onnistuneen, oletus `phi-3.5-mini-instruct-trtrtx-gpu:2` malli suoritti molemmat viiden tapauksen tuloskortit loppuun. Yhdistetty perustulos oli 0,93 ja erikoistunut tulos 0,94; mallituomari antoi kaikille kymmenelle vastaukselle arvosanan 5/5. Nämä automaattiset pisteet eivät osoita vastausten laatua. |
| C# -Whisper | Oletusmallin `whisper-medium` lataus ja `openai-whisper-medium-cuda-gpu:3` käynnistys onnistuivat toimittajan asennuksen jälkeen. Litterointi epäonnistui ensimmäisellä WAV-tiedostolla: suoritusympäristö ilmoitti, että `nvrtc64_120_0.dll` puuttui, ja ilmoitti cuDNN Flash Attention -graafin virheestä. |
| Osa 10: Builder | `onnxruntime-genai` 0.20.0 asennettiin, mutta builder-ohjeen näyttäminen epäonnistui, koska `onnx_ir` puuttui. Builderin edellyttämien pakettien asentaminen määritetystä pakettivarastosta aiheutti TLS-aikakatkaisuja ja paketin eheystarkistuksen virheen. Yksi myöhempi uudelleenyritys epäonnistui jälleen eheystarkistuksessa; sitä ei ohitettu. Hugging Face -mallimääritys oli tavoitettavissa, mutta muunnosta, välimuistin rekisteröintiä ja päättelyä ei suoritettu. |

### Osa 9: pitkän äänen jatkotarkastelu

Alkuperäisistä oletusasetuksilla tehdyistä Python- ja JavaScript-ajoista puuttui molemmista huomattavia kohtia `zava-full-project-walkthrough.wav` vaikka loppulause tulostui. Erillisessä, rajatussa Python SDK 2.5.0 -tarkistuksessa käytettiin samaa `openai-whisper-medium-generic-cpu:4` mallimuunnelmaa ja englannin kielen asetusta tallenteen 30–60 sekunnin osuudella. Se palautti vain `the`. Kun sama aikaväli jaettiin kahdeksi 15 sekunnin pyynnöksi, tulokseen sisältyi huomattavasti enemmän generaattorin viitetekstin sanamuodoista. Tämä yksittäinen osuus ei osoittanut mitään luotettavaa osan pituutta.

Ennen myöhempää A/B-ajoa vertailussa määriteltiin **järjestettyjen sanojen osumaksi** pienimmän yhteisen osajonon pituus pienaakkosin kirjoitettujen ASCII-aakkosnumeeristen sanatokenien joukossa jaettuna viitetokenien määrällä `samples/audio/generate_samples.py`. Mittarissa ei huomioida kirjainkokoa eikä välimerkkejä, mutta siinä ei normalisoida puhuttuja numeroita tai tuotenimiä; se mittaa sanojen päällekkäisyyttä, ei merkitystä tai faktatarkkuutta. Siirtyminen 15 sekuntiin edellytti vähintään 0,05:n parannusta painottamattomassa kuuden tiedoston keskiarvossa kummassakin suoritetussa polussa, eikä yksikään tiedosto saanut heikentyä yli 0,02. Nämä ovat käytännöllisiä seulontakriteerejä, eivät tilastollisia takuita.

Python-, JavaScript- ja C# -esimerkkien istuntokohtaiset kopiot käsittelivät kuusi mukana toimitettua WAV-tiedostoa Windows x64 -järjestelmässä SDK 2.5.0:lla, englannin kielellä ja `openai-whisper-medium-generic-cpu:4`-asetuksella, kerran 30 sekunnin osilla ja kerran 15 sekunnin osilla. Kopioissa käytettiin istuntokohtaista mallivälimuistia; C# valitsi nimenomaisesti CPU-muunnelman ja ohitti toimittajien lataukset. Sen 15 sekunnin eräajossa päästiin viimeiseen tiedostoon ennen kuin viiden minuutin aikaraja keskeytti suorituksen; tiedosto käsiteltiin loppuun erikseen uudessa istunnossa samalla mallilla ja osapituudella. Pyöristetyt osumatarkkuudet olivat samat kaikissa kolmessa polussa:

| Tallenne | 30 sekuntia | 15 sekuntia |
|---|---:|---:|
| Asiakastiedustelu | 1.000 | 1.000 |
| Koko projektin esittely | 0.717 | 0.752 |
| Tuotearvostelu | 0.926 | 0.543 |
| Projektin suunnittelu | 0.876 | 0.570 |
| Tukipuhelu | 0.988 | 0.988 |
| Työpajan valmistelu | 0.940 | 0.933 |
| **Painottamaton keskiarvo** | **0.908** | **0.798** |

Lyhyemmät osat paransivat pitkän tiedoston tulosta, mutta heikensivät sitä huomattavasti kahden muun tiedoston kohdalla, joten ennalta määritelty seulontakriteeri ei täyttynyt ja esimerkeissä säilytetään 30 sekunnin osat. Nämä ovat yksittäisiä ajoja asetusta kohden yhdellä CPU-muunnelmalla, ja C# -polun viimeinen tiedosto suoritettiin erikseen; ne eivät todista yleistä vastaavuutta, tarkkuutta tai puutteiden syytä. Tarkista täydet litteroinnit tallenteita vasten.

### Osa 8: toistojen vertailu

Kummassakin polussa suoritettiin vielä yksi muuttamattoman oletusmallin arviointi peräkkäin samalla Windows x64 -koneella sekä samalla aineistolla, kehotemuunnelmilla, SDK-versioilla ja mallimuunnelmilla kuin yllä valmistuneissa ajoissa. Pythonissa ja JavaScriptissä käytettiin `Phi-3.5-mini-instruct-generic-cpu:2`-asetusta; C# käytti `phi-3.5-mini-instruct-trtrtx-gpu:2`-asetusta. Kaikki kolme toistoa valmistuivat.

Ennen toistoja tässä tarkistuksessa määriteltiin käytännölliset seulontatoleranssit näytetyille, pyöristetyille pisteille: yhdistetyissä pisteissä enintään 0,05:n absoluuttinen ero, kunkin sääntöpisteen kohdalla 0,10 ja kunkin 1–5-tuomariarvosanan kohdalla yksi piste. Yhdistettyjen pisteiden raja on viiden prosenttiyksikön seulontakriteeri; sääntöpisteiden raja sallii pienen muutoksen diskreetissä avainsanojen kattavuudessa, ja tuomariarvosanan raja sallii yhden järjestysasteikon askelen. Nämä ovat vertailua varten tehtyjä valintoja, eivät tilastollisesti määritettyjä rajoja tai laatutakuita.

| Polku | Perustason yhdistetty tulos: ensimmäinen → toisto | Erikoistason yhdistetty tulos: ensimmäinen → toisto | Tapauskohtainen vertailu |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Kaikki kymmenen sääntöpistettä, tuomariarvosanat, avainsanaosuudet ja pituustarkistukset/sekä kiellettyjen termien tarkistukset pysyivät ennallaan. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Kaikki kymmenen sääntöpistettä, tuomariarvosanat, avainsanaosuudet ja pituustarkistukset/sekä kiellettyjen termien tarkistukset pysyivät ennallaan. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Seitsemän kymmenestä sääntöpisteestä muuttui; kolme ylitti tapauskohtaisen 0,10:n toleranssin. Kaikki kymmenen tuomariarvosanaa pysyivät tasolla 5/5, ja pituustarkistukset pysyivät ennallaan. Yksi kielletyn termin tarkistus muuttui hylätystä hyväksytyksi. |

C#-polussa muuttuneet sääntöpisteet olivat perustason tapaukset 2: 0,87 → 1,00, 3: 0,93 → 0,87 ja 4: 0,87 → 1,00; erikoistason tapaukset 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 ja 4: 0,67 → 0,93. Kielletyn termin tarkistus muuttui erikoistason tapauksessa 4. Kaikki yhdistettyjen pisteiden muutokset pysyivät 0,05:n seulontarajan sisällä; C# -polun tapauskohtainen vaihtelu ylitti sääntöpisteille asetetun seulontarajan aggregoidusta tuloksesta huolimatta. Esimerkeissä ei määritellä yleistä tapauskohtaista hyväksymisrajaa.

Nämä ovat havaintoja kahdesta ajosta polkua kohden, eivät todiste yleisestä toistettavuudesta tai faktatarkkuudesta. Näytettyjen pisteiden yhtäläisyys ei osoita mallin vastausten olevan samoja.

## Tarkistukset ja rajoitukset

| Tarkistus | Tulos |
|---|---|
| `python -m unittest discover -s python/tests -v` | Viisitoista kohdennettua Python-testiä läpäistiin. Niihin sisältyivät työkalun tulosteen käsittely ja tyhjän vastauksen käsittely, äänigeneraattorin virheiden käsittely, tuomarin jäsennys, pitkien WAV-tiedostojen paloittelu, kirjoittajan virran siivous ja orkestroijan korjauspyynnön kehystys. |
| Capstone-muokkaajan regressiotarkistukset | Kaksi Python-testiä, kaksi JavaScript-testiä ja C# -testikehys kattavat hyväksytyt, korjatut ja virheelliset muokkaajan päätökset. Python- ja JavaScript-testit kattavat lisäksi virhetapahtumat alkuperäisellä ja korjauspyynnön käsittelypolulla. Molemmat C# capstone-projektit rakennettiin siten, että varoitukset käsiteltiin virheinä. |
| WAV-tiedostojen paloittelun regressiotarkistukset | Yhdeksän määritettyä eri polkujen yhteistestiä läpäistiin. Niihin sisältyivät kuuden mukana toimitetun WAV-tiedoston otsakkeet, vakiomuotoiset ja täydennetyt osat, PCM-datan tavuntarkka säilyminen sekä virheellisten syötteiden hylkääminen JavaScriptissä ja C#. Vain JavaScriptiä koskeva ajo läpäisi neljä testiä ja ohitti viisi eri polkujen yhteistestiä, kun testikehyksiä ei ollut määritetty. |
| Pythonin käännös | Kaikki 20 seurattua englanninkielistä Python-lähdetiedostoa käännettiin eristetyillä, lyhyillä tulostuspoluilla. |
| Python-verkkosovelluksen savutesti | Mock-agentteja käyttävä FastAPI-testiasiakas palautti jaetun käyttöliittymän vastaavat tiedostot ja 30 kelvollista NDJSON-tietuetta artikkelipyynnöstä, johon sisältyi kaksi korjauskierrosta. Testissä ei käytetty toimivaa mallia eikä selainta. |
| `node --test` työkalukutsu- ja arviointitesteissä | Viisi testiä läpäistiin eristetyssä SDK 2.5.0 -asennuksessa; niihin sisältyi lisätty tyhjän vastauksen regressiotesti. API-vastaukset olivat mockattuja. |
| JavaScript-riippuvuuksien tarkistukset | Kummankin JavaScript-manifestin kokeiluasennuksissa ratkesi SDK 2.5.0 sekä niissä määritellyt riippuvuusrajoitteet. Ratkaistujen riippuvuusgraafien tarkistuskyselyt eivät ilmoittaneet havaintoja; tietoturvailmoitusten lähteiden kattavuutta ei tunneta. Säilöön ei luotu lukitustiedostoja. |
| `node --check` | Kaikki 18 JavaScript-tiedostoa läpäisivät syntaksitarkistukset. Kun vastaava natiivi hyötykuorma oli palautettu kokeiluympäristöön, eristetty SDK-koetin ja valitut välimuistissa olevalla mallilla tehdyt ajot käynnistyivät onnistuneesti. |
| JavaScript-verkkosovelluksen savutesti | Eristetty kopio käynnistyi asetuksella `node --no-warnings server.mjs` ja välimuistissa olevalla mallilla. Rajattu `POST /api/article` palautti HTTP 200 -vastauksen sekä työnkulun ja kirjoittajan osittaisen tulosteen tapahtumat. Polkukorjauksen jälkeen `GET /` ja `GET /app.js` palauttivat HTTP 200 -vastauksen ja vastasivat jaetun käyttöliittymän tiedostoja; POST-pyyntöä ei toistettu. |
| `dotnet build -warnaserror` | Molempien capstone-projektien riippuvuudet palautettiin, ja projektit rakennettiin rakennusriippuvuuden päivityksen jälkeen. Pääprojekti palautettiin ja rakennettiin Agent Framework 1.28.0:lla ja OpenAI 2.15.0:lla. Versio 1.29.0 oli valittu uusimmaksi vakaaksi julkaisuksi, mutta sitä ei ollut saatavilla määritetystä lähteestä (`NU1102`); sen suorituksenaikaista toimintaa ei varmistettu. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Komento ei ilmoittanut haavoittuvia paketteja nykyisistä lähteistä. Tämä ei osoita, että lähteet sisältäisivät täydellisen neuvontatietokannan. |
| Pääprojektin yhteensopivuuskoonti | Istuntokohtainen kopio, joka koottiin osan 2 luettelolla, osan 5 keskustelulla ja osan 6 otsikkokatkelmilla käyttäen Agent Framework 1.28.0:aa. Erillinen testikehys läpäisi 12 arvioijan jäsennystapausta tätä kopiota vasten. |
| C# RID-tunnisteeton tarkistus | Windows x64:ssä istuntokohtainen projektikopio, josta `RuntimeIdentifier` ominaisuus oli poistettu, koottiin varoitusten ollessa virheitä. Sen jälkeen suoritettiin välimuistissa olevan mallin keskustelu SDK 2.5.0:lla; ARM64 ja macOS ovat edelleen varmentamatta. |
| Ruff | Python-esimerkit, testit, äänigeneraattori ja capstone-rajapinta läpäisivät `ruff check` yhdeksän löydöksen korjaamisen jälkeen. |
| Dokumentaatio | Markdown- ja HTML-paikallislinkkien, kuvaviittausten ja paikallisten ankkurien tarkistuksessa ei löytynyt virheitä 136 viittauksesta. Alustalinkin korjaamisen jälkeen 58 julkista URL-osoitetta ja niiden viittaamat ankkurit vastasivat onnistuneesti. Tarkistuksesta jätettiin pois yhdeksän paikallista esimerkkiä, kolme XML-nimiavaruuden tunnistetta ja yksi pakettipalvelun URL-osoite. Tarkistus ei kata kaikkia Markdown-linkkimuotoja eikä suorita jokaista katkelmaa. |
| Kuva- ja äänitiedostot | Kaikki 18 seurattua kuvaa jäsentyivät SVG-tiedostoiksi tai läpäisivät PNG:n CRC- ja kuvavirran tarkistukset. Kaikkien kuuden seurattavan WAV-tiedoston otsakkeet olivat luettavissa. Windowsin väliaikaisessa ympäristössä pyttsx3 2.99 tuotti kuusi WAV-tiedostoa; päivitetty komentosarja tuotti ja tarkisti erikseen yhden lyhyen WAV-tiedoston ja ohitti sen oikein toisella suorituskerralla. |
| Mermaid CLI | Juurimanifestin väliaikainen asennus ilman komentosarjoja tuotti pienen testikaavion SVG-muodossa käyttäen jo asennettua paikallista Edge-selainta. Tietovarastossa ei ole seurattuja `.mmd` lähdetiedostoja. |
| Luodut resurssit | Päivityskommitteihin ei sisältynyt käännettyjä tiedostoja, mallitiedostoja eikä luotua ääntä. |
| NPU-validointikomentosarja | `tests/validate-npu-workaround.tests.ps1` läpäisi simuloidut onnistumis- ja virhetapaukset Windows PowerShellissä ja PowerShell 7:ssä. Windows x64:ssä todellinen esitarkistus pysähtyi kohtaan `NU1102` ennen esimerkkien suorittamista; NPU-suoritusta ei todennettu. |

Ensimmäinen lohkoittamaton Python Whisper -pyyntö katkaisi 34,9 sekunnin tallenteen. Lohkoituksella 251,8 sekunnin tallenne ulottui viimeiseen lauseeseen asti. Kaikki kolme toteutusta palauttivat tekstiä kaikista kuudesta mukana toimitetusta tallenteesta käyttäen välimuistiin tallennettuja, vain validointiin tarkoitettuja `whisper-tiny` kopioita. Tämä osoittaa kattavuuden parantuneen, mutta ei todista transkription laatua kattavasti tai kielten välistä vastaavuutta. JavaScript ja C# paikantavat nyt RIFF-muoto- ja datalohkot; Python käyttää vakiomuotoista `wave` jäsennintä.

Kuuden tiedoston tarkistuksissa komennot olivat `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` ja `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopiot käyttivät mukana toimitettua WAV-hakemistoa ja välimuistissa olevaa CPU-mallia ja estivät mallien lataamisen; oletusarvoista `whisper-medium` kokoonpanoa ei testattu. JavaScript-testien koko löytöajo estyi, koska kahdesta muusta testistä puuttuivat tietovaraston riippuvuudet; kohdennetut WAV- ja editoritestit läpäistiin.

Arviointiesimerkit hyväksyvät nyt paljaan JSON-pistemäärän tai tekstin, joka ei ole JSON-muodossa mutta sisältää selvästi tunnistettavan pistemäärän, ja ilmoittavat, jos perustelut puuttuvat. Muut virheelliset arvioijan vastaukset pysäyttävät ajon oletuspistemäärän tuottamisen sijaan. Tarkistetuissa laboratorioharjoituksissa käytetään työpajan nykyistä rakennetta, ja niihin on lisätty kohdennettuja selityksiä ja varauksia. Aloittelijoille suunnatun kirjoitusohjeen kaikkia kohtia — mukaan lukien vaiheittain etenevät koodiesimerkit ja osioiden esittelyt — ei kuitenkaan noudateta johdonmukaisesti. Ennen täyden tyylinmukaisuuden väittämistä tarvitaan lisää pedagogista arviointia.

## Tehtävien ja vetopyyntöjen tila

Vain luku -kysely palautti 13.12.2026 kolme avointa tehtävää, ei avoimia vetopyyntöjä eikä edellisten 90 päivän aikana suljettuja tehtäviä. Kaikista kolmesta avoimesta tehtävästä puuttuivat tunnisteet ja vastuuhenkilöt; #tehtävä 7 ei ollut saanut toimintaa yli 60 päivään. Alla olevat suositukset eivät ole GitHub-toimintoja.

| Tehtävä | Osa / kieli | Luokka | Vakavuus | Tila | Kaksoiskappale / alkuperäinen | Suositeltu toimenpide |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/API-muutos | Korkea | Vahvistettu seuraavaa vasten: `origin/main`: ilmoitettu 0.x-riippuvuus ja tuonnit ovat edelleen olemassa. Päivityshaara siirtää esimerkit uuteen versioon. | — | Arvioi siirto ennen kuin päätät, suljetaanko tehtävä. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Asennus / Windows ARM64 | Laitteisto / asennusohjelma | Korkea | Alkuperäistä asennusvirhettä ei toistettu ARM64:llä. Ilmoitettu julkaisutiedosto palautti HEAD-pyynnölle HTTP 200 -vastauksen. | Liittyy tehtävään #30; taustalla olevaa vastaavuutta ei ole vahvistettu. | Pyydä tuoretta ARM64-asennustulosta ennen asian käsittelyä. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Asennus / Windows x64 | Asennusohjelma | Korkea | Alkuperäisessä kuvakaappauksessa näkyy 404-virhe. Ilmoitettu julkaisutiedosto palautti HEAD-pyynnölle HTTP 200 -vastauksen; uutta asennusta ei yritetty. | Liittyy tehtävään #29; arkkitehtuuri on eri. | Pyydä tuoretta x64-asennustulosta ennen asian käsittelyä. |

| Vetopyyntö | Otsikko | Tyyppi | CI | Ristiriidat | Riski | Suositeltu toimenpide |
|---|---|---|---|---|---|---|
| — | Avoimia vetopyyntöjä ei löytynyt | — | — | — | — | Ei toimenpiteitä. |

Tunnisteita, kommentteja, sulkemisia tai yhdistämisiä ei tehty. Yllä olevat tehtävien tilat ovat tilannekuva, eivät kattava toistotesti.

## Sisältöä ja validointia koskevat havainnot

| Tunnus | Alue | Havainto | Luokka | Vakavuus | Päätös / näyttö | Linkitetty tehtävä |
|---|---|---|---|---|---|---|
| C1 | Osa 8 / kaikki toteutukset | Arvioijan tuloste saattoi kaataa Pythonin tai tuottaa hiljaisesti oletuspistemäärän. | Rikkinäinen esimerkki | Keskitaso | Jäsennys korjattiin ja lisättiin kohdennetut Python- ja JavaScript-testit. Oletusmallilla suoritetut ajot ja yksi uusinta-ajo suorittivat kaikki kolme pisteytyskokonaisuutta loppuun; aiemmat pienellä mallilla tehdyt ajot pysähtyivät virheelliseen arvioijan tulosteeseen. C# osoitti tapauskohtaista vaihtelua uusinta-ajossa; laajempaa toistettavuutta ei ole varmennettu. | — |
| C2 | Osa 10 | Linkitetty Olive-reseptien tietovarasto palautti HTTP 404 -virheen. | Rikkinäinen linkki | Matala | Linkki korvattiin toimivilla Olive-ohjeilla; nykyinen Microsoft Learn -opas linkittää edelleen sivustoon, joka ei ole käytettävissä. Ilmoitus alkuperäiseen projektiin on mahdollinen, mutta sitä ei ole tehty. | — |
| C3 | NPU-validointikomentosarja | Komentosarja käytti kovakoodattua paikallisen tietovaraston polkua ja edellytti aiempia laite-, versio- ja suoritustuloksia. | Komentosarja | Keskitaso | Polut ja raportointi korjattiin, koonnin esitarkistus lisättiin ja lokien ilmaisimet merkittiin epäselviksi. Varsinainen NPU-ajo on edelleen estynyt. | — |
| C4 | C# / pääprojekti | Agent Framework 1.29.0 ei ollut saatavilla määritetystä pakettivarannosta. | Riippuvuuden saatavuus | Korkea | Valittiin vakaa versio 1.28.0; varsinainen projekti palautti riippuvuudet ja koottiin, ja välimuistissa olevan mallin kopiolla testattiin Agent Frameworkin tavalliset ja suoratoistokutsut. Myöhempiä julkaisuja ja ajoja oletusmallilla ei ole varmennettu. | — |
| C5 | JavaScript / kaikki esimerkit ja capstone | Ilman komentosarjoja tehdyt SDK-asennukset eivät sisältäneet täydellisiä natiivin suoritusympäristön hyötykuormia. | Ympäristö / SDK-asennus | Korkea | Vastaavat natiivihyötykuormat palautettiin erikseen väliaikaiseen ympäristöön; SDK 2.5.0:n käynnistys ja valitut ajot välimuistissa olevalla mallilla onnistuivat. Oletusasennusta ja muita esimerkkejä ei ole varmennettu. | — |
| C6 | Asennus / Windows | ARM64- ja x64-asennusohjelmista ilmoitettiin 404-virheitä. | Mallin / suoritusympäristön asennus | Korkea | Molemmat historialliset resurssien URL-osoitteet palauttivat HEAD-pyynnölle HTTP 200 -vastauksen; paketin asennusta ja ARM64-suoritusta ei testattu uudelleen. | #29, #30 |
| C7 | Osa 12 / JavaScript | Verkkopalvelin ratkaisi jaetun käyttöliittymän sijainnin alihakemistoksi, joka oli `src` capstone-juuren sijaan, joten staattiset pyynnöt palauttivat 404-virheen. | Rikkinäinen sovellus | Keskitaso | Suhteellinen käyttöliittymäpolku korjattiin; eristetty palvelin palautti vastaavat HTML- ja JavaScript-tiedostot. | — |
| C8 | Osa 9 / äänigeneraattori | Komentosarja ilmoitti suorituksen onnistuneen, vaikka WAV-tiedosto puuttui tai oli tyhjä. | Rikkinäinen komentosarja | Keskitaso | Puuttuvasta tai tyhjästä tulosteesta annetaan nyt virhe, moottori pysäytetään virhetilanteessa ja lisätään kohdennetut testit. | — |
| C9 | Osa 9 / JavaScript | Lyhyt transkriptio palautti luettavaa tekstiä mutta ei ilmoittanut äänen kestoa SDK-versioilla 1.2.4 ja 2.5.0. | SDK / API:n toiminta | Matala | Vertaa keston metatietoja nykyiseen SDK-sopimukseen ennen kuin harkitset ilmoituksen tekemistä alkuperäiseen projektiin. | — |
| C10 | Osat 7 ja 12 / Python | Versioilmoitukset olivat monikoita ja lopullisista arviointitaulukoista puuttuivat rivinvaihdot, mikä rikkoi NDJSON-kehystyksen; myös viimeisen version valmistumistapahtumat jäivät pois. | Rikkinäinen sovellus | Keskitaso | Kehystys ja lopputilan tapahtumat korjattiin; kohdennetut testit kattavat hyväksynnän, kaksi versiota ja näennäistetyn HTTP-vastauksen. Suorassa ajossa välittyi kelvollista NDJSON-dataa, mutta editoria ei tavoitettu kymmenessä minuutissa. | — |
| C11 | Osat 7 ja 12 / kaikki toteutukset | Virheellinen editorin tuloste tulkittiin hyväksynnäksi, jolloin tarkistamaton artikkeli saattoi näyttää hyväksytyltä. | Rikkinäinen sovellus | Korkea | Virheelliset tai tunnistamattomat päätökset hylätään Pythonissa, JavaScriptissä ja molemmissa C# sovelluksissa; verkkopalvelinten taustajärjestelmät antavat virheen. Kohdennetut offline-testit kattavat kaikki toteutukset. | — |
| C12 | Osa 9 / JavaScript ja C# | Lohkoittimet olettivat WAV-otsakkeen olevan 44 tavua, mutta kaikissa kuudessa mukana toimitetussa tallenteessa äänidata alkaa tavusta 46. | Rikkinäinen esimerkki | Keskitaso | RIFF-lohkot jäsennetään ja PCM-kehykset säilytetään; toteutusten välisissä testeissä lohkodataa verrataan tavutasolla, ja välimuistissa olevilla malleilla tehdyt validointikopiot litteroivat kaikki kuusi tiedostoa. | — |
| C13 | Natiivi JavaScript-keskustelu | Oletus `phi-3.5-mini` luonti ei saanut kohdistettua kontekstivälimuistia Windows x64:ssä. | SDK / mallin toiminta | Korkea | Vianmääritysohjeita lisättiin; pienempi tulostusraja ei osoittanut, että oletusajo päättyisi turvallisesti. Toista tilanne ja tutki kontekstin kohdistusta ennen ilmoituksen tekemistä alkuperäiseen projektiin. | — |
| C14 | C# / suoritusympäristöt | Suoritusympäristön ja mallin valinta johti päättelyvirheisiin. | SDK / suoritusympäristön valinta | Korkea | Oletusarvoinen keskustelu ja verkkopalvelimen käynnistys epäonnistuivat aluksi CUDA-suoritusympäristön määrityksen epäonnistuttua ja TensorRT RTX -mallin tultua valituksi; myöhempi arviointiajo onnistui suoritusympäristön määrityksen jälkeen. Työkalukutsujen OpenVINO NPU -muunnelma epäonnistui, koska kokeellinen suoritusaikatoiminto ei ollut käytettävissä. Oletusarvoinen CUDA Whisper epäonnistui päättelyssä, koska NVRTC puuttui ja cuDNN antoi virheen. Eristetty CPU-muunnelman lataus epäonnistui kaikilla kahdeksalla ehdokasalueella, joten vararatkaisua ei lisätty. | — |
| C15 | Osa 11 / kaikki toteutukset | Harjoitus kehotti oppijoita vertaamaan vastausta työkalujen tuloksiin, mutta esimerkit eivät näyttäneet palautettuja tuloksia. | Esimerkin tuloste | Keskitaso | Tulosta jokainen simuloitu työkalun tulos ennen lopullista vastausta kaikissa kolmessa toteutuksessa. Pythonin ja JavaScriptin tulosteregressiotestit läpäistiin, oletusarvoinen Python-ajo näytti tuloksen ja C# läpäisi tiukan koonnin; C:n# suoraa tulostetta ei ole varmennettu. | — |
| C16 | Osa 11 / kaikki toteutukset | Malli voi palauttaa tyhjän vastaustekstin työkalukutsun jälkeen, mutta esimerkit ilmoittivat prosessin onnistuneen tai eivät näyttäneet hyödyllistä vastausta. | Esimerkin virheenkäsittely | Keskitaso | Tyhjistä suorista vastauksista tai työkalukutsun jälkeisistä vastauksista ilmoitetaan virheenä. Kohdennetut Python- ja JavaScript-testit kattavat molemmat tapaukset, ja Qwen3:n suorat tarkistukset testasivat työkalukutsun jälkeisen virheen molemmissa toteutuksissa. C# läpäisi tiukan koonnin, mutta sen suoraa vastauspolkua ei ole varmennettu. | — |
| C17 | Osa 12 / jaettu käyttöliittymä | Kun editori epäonnistui C:n# version aikana, käyttöliittymä näytti virheen, mutta kaikkien neljän agentin tunniste näytti yhä `done`. | Tilanneraportointi | Keskitaso | Versiopäivityksen yhteydessä lisättiin tutkijan käynnistystapahtumat kaikkiin toteutuksiin sekä editorin käynnistystapahtumat C:n# ja JavaScriptin versionpäivityksen kulkuun. Deterministinen JavaScript-virtaa toistava versio- ja sitten virhetapaus näytti virheen Edgessä ja jätti editorin tunnisteen tilaan `running`, ei tilaan `error`. Jaetun käyttöliittymän virhetilan käsittely ja läpäisevä selaimen regressiotesti ovat edelleen tekemättä. | — |
| C18 | Osa 9 / pitkä ääni | Oletusarvoiset Python- ja JavaScript-transkriptiot jättivät pois huomattavia kohtia, vaikka ne ulottuivat viimeiseen lauseeseen asti. | Malli / SDK:n toiminta | Korkea | Kuuden tiedoston ja kolmen toteutuksen CPU-vertailussa 15 sekunnin lohkot paransivat yhden pitkän tiedoston tulosta, mutta heikensivät merkittävästi kahta muuta. 30 sekunnin lohkot pidettiin ja oppijoille lisättiin ohjeita; syytä, luotettavaa lohkoitusstrategiaa ja laajempaa vastaavuutta ei ole varmennettu. | — |

Historiallisten tunnettujen ongelmien 1–3 ja 5 linkit johtavat alkuperäisen projektin raportteihin, jotka on suljettu valmiina; sulkemiset eivät todista, että nykyinen SDK olisi validoitu Snapdragon-laitteistolla. Nykyinen SDK 2.5.0 -paketti sisältää `net8.0`, `net9.0` ja `netstandard2.0` kokoonpanot. JavaScript Whisper -ongelma on edelleen varmentamatta, eikä siihen ole vahvistettu vastaavaa ongelmalinkkiä.

## Tietoturvatarkistus

Yksityisessä ja rajatussa tarkistuksessa tutkittiin päivitystä ja tietovaraston olennaisia rajoja. Tarkistuksessa ei todettu päivitykseen liittyvää hyödynnettävissä olevaa ongelmaa. Haaran kommittien korjauksista tehty säännöllisiin lausekkeisiin perustuva haku ei löytänyt osumia testatuista yksityisen avaimen, tunnisteen ja yhteysmerkkijonon malleista; binaarisisältöä ja tunnistamattomia salaisuusmuotoja ei tarkistettu. Aiemmassa historiatarkistuksessa käytiin läpi 1 654 tekstiblobia, mutta 611 binaariblobia ja kaksi yli 2 MiB:n blobia ohitettiin. Kumpikaan tarkistus ei korvaa koko historian kattavaa, erillistä salaisuuksien tarkistusta.

GitHub Advisory Database -kyselyt kattoivat 359 erillistä versiota paikallisesta Python-validointiympäristöstä sekä välimuistiin tallennetuista npm- ja NuGet-riippuvuusgraafeista. Tulokset säilytetään yksityisesti ylläpitäjien tarkistusta varten. Nämä ovat ratkaistujen versioiden tilannekuvia, eivät kaikkien manifestien sallimien versioiden tai kaikkien alustakohtaisten riippuvuuksien tarkastus. Tietovaraston suojausasetusten tilaa ei voitu varmistaa.

## Viitteet

- [Foundry Local SDK:n viiteopas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK:n siirto-opas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Localin natiivin äänen ohjeistus](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Localin mukautetun mallin käännösopas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI -mallinrakennin](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Suositellut seuraavat vaiheet

1. Validoi pääasiallisen C# #-projektin oletusmallit ja harkitse uudempia Agent Framework -julkaisuja niiden julkaisutiedotteiden tarkistamisen jälkeen.
2. Aja jokainen oletusmalliesimerkki ja kaikki Zava-taustajärjestelmät Windowsissa ja macOS:ssä, mukaan lukien suoratoisto, revisiot, arviointi, transkriptio ja työkalukutsujen tulosten laatu. Kirjaa malliversio ja laitteisto.
3. Validoi Qwen3-muunnos- ja rekisteröintipolku päästä päähän tai korvaa se varmennetulla ajantasaisella ohjeella.
4. Tarkista historialliset tunnetut ongelmat niitä koskevalla laitteistolla. Viimeistele erilliset ongelma-, pull request- ja yksityiset tietoturvatyövirrat ennen kuin väität koko tietovaraston olevan validoitu.
5. Lisää mallivapaa pull request -työnkulku Windowsille ja macOS:lle: palauta riippuvuudet, käännä ja linttaa Python, suorita kohdennetut Python- ja JavaScript-testit, tarkista JavaScript-syntaksi ja käännä kaikki kolme C# #-projektia. Lisää C# #-savukoe.

## Ylläpitäjän toimenpideluettelo

- **Pull requestit:** Aiempi tilannekuva ei näyttänyt avoimia pull requesteja. Päivitetty versio on nyt avoinna nimellä #31; tarkista siinä luetellut validointipuutteet ennen yhdistämistä.
- **Ongelmat:** Pyydä ongelmien #29 ja #30 ilmoittajia kokeilemaan asennuksiaan uudelleen. Tarkista #7:ään liittyvä migraatio ennen kuin päätät, suljetaanko se. Sulkemista tai yhdistämistä ei ehdoteta ilman ylläpitäjän vahvistusta.
- **Ylävirta:** Microsoft Learnin mukautetun mallin opas linkittää Olive-reseptien tietovarastoon, joka ei ole käytettävissä. Ilmoita dokumentaation linkistä ylävirtaan, kun sopiva kanava on varmistettu; ylävirtaan ei ole luotu ongelmailmoitusta.
- **Yhteisön hyvinvointi ja tietoturva:** Harkitse Microsoftin vakiomuotoista `SECURITY.md` ja osallistumisen/tukiohjeistusta. Tietovaraston tietoturva-asetuksia ei ole selvitetty. Ylläpitäjän tulisi tarkistaa ja tarvittaessa ottaa käyttöön Dependabot-hälytykset ja tietoturvapäivitykset, salaisuuksien skannaus push-suojauksella sekä CodeQL.
- **Salaisuudet:** Koko historian kattavaa salaisuuksien skannausta ei ollut saatavilla, joten avainten vaihtamisesta ei voida tehdä johtopäätöksiä.
- **Suoritusympäristöt ja mallit:** Suorita oletusmallit, erityisesti natiivin JavaScriptin varaus- ja C# palveluntarjoajan valintatapaukset; macOS- ja NPU-ajot ovat edelleen varmistamatta. Arvioi uudemmat Agent Framework -versiot erikseen.

### Luonnokset ylävirtaan lähetettäviksi ilmoituksiksi

Nämä ylävirtaan lähetettävät ehdotukset ovat vasta luonnoksia. Varmista oikea tietovarasto ja toista toiminta ennen ilmoituksen tekemistä.

**Natiivin JavaScriptin kontekstin varaus**

> **Otsikko:** Phi-3.5:n natiivi keskustelu yrittää varata suuren kontekstivälimuistin
>
> Windows x64:ssä Foundry Local JavaScript SDK 2.5.0 latasi `Phi-3.5-mini-instruct-generic-cpu:2`, mutta `ChatSession.processStreamingRequest()` ei onnistunut varaamaan avain-arvovälimuistia 131 072 tokenin kontekstille. Tulosteen rajoitus ei johtanut varmennettuun suoritukseen. Selventäkää, miten natiivin kontekstin varausta voi rajoittaa ja onko mallin ilmoittama kontekstipituus odotettu.

**C# palveluntarjoajan huomioiva mallin valinta**

> **Otsikko:** TensorRT RTX -variantti valittiin CUDA-palveluntarjoajan alustuksen epäonnistuttua
>
> Windows x64:ssä, Foundry Local C# SDK 2.5.0:lla, CUDA-palveluntarjoajan lataus epäonnistui muiden palveluntarjoajien rekisteröityessä. Oletusarvoinen `phi-3.5-mini` haku valitsi TensorRT RTX -variantin, jonka lataus epäonnistui, koska `onnxruntime-genai-cuda.dll` puuttui. Selventäkää, miten sovellusten tulisi valita käyttökelpoinen variantti, kun palveluntarjoajien alustus onnistuu vain osittain.

**Mukautetun mallin dokumentaatiolinkki**

> **Otsikko:** Mukautetun mallin käännösopas linkittää Olive-resepteihin, joita ei ole saatavilla
>
> Foundry Localin mukautetun mallin käännösopas linkittää Olive-reseptien tietovarastoon, joka palautti tarkistettaessa HTTP 404 -virheen. Vahvistakaa reseptien nykyinen sijainti ja päivittäkää linkki. Työpaja linkittää Olive-dokumentaatioon väliaikaisena vaihtoehtona.

**JavaScriptin äänen keston metatiedot**

> **Otsikko:** Natiivin äänitranskription palauttamien keston metatietojen selventäminen
>
> Windows x64:n välimuistia käyttävässä tarkistuksessa, jossa käytettiin Foundry Local JavaScript SDK 2.5.0:aa ja `whisper-tiny`, lyhyestä WAV-tiedostosta palautui transkriptioteksti, mutta äänen kestoa ei havaittu. Vahvistakaa, odotetaanko kestometatietoja, ja jos odotetaan, dokumentoikaa, miten ne saa. Toistakaa ongelma nykyisellä SDK:lla ennen ilmoituksen tekemistä.

**Whisperin pitkän äänen puuttuvat osat**

> **Otsikko:** Whisper medium saattaa jättää suurimman osan 30 sekunnin äänipyynnöstä pois
>
> Windows x64:ssä Python SDK 2.5.0:lla ja `openai-whisper-medium-generic-cpu:4`, työpajan `zava-full-project-walkthrough.wav` 30–60 sekunnin osuus palautti vain `the` englanninkielisellä asetuksella. Kaksi erillistä 15 sekunnin pyyntöä samalle osuudelle palautti huomattavasti enemmän puhetta. Muuttamattomat Python- ja JavaScript-esimerkit jättivät myös kohtia pois koko tulosteestaan. Tutkikaa, mikä on odotettu pyynnön pituus ja liittyykö tämä toiminta tiettyyn mallivarianttiin tai suoritusympäristöön. Tämä on luonnos; ylävirtaan ei ole tehty ongelmailmoitusta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->