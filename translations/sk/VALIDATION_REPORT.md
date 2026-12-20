# Správa o validácii: obnovenie SDK a obsahu

## Rozsah a zhrnutie

Táto správa sa týka workshopu Foundry Local v anglickom zdroji, ukážok a zdrojov na nasadenie. Zaznamenáva dokončené kontroly a oblasti, ktoré sa nepodarilo validovať. Vygenerované preklady sú vylúčené.

- Aktualizovali sa ukážky pre Python, JavaScript a C# a pokyny v angličtine; vygenerované preklady sa neupravovali.
- V systéme Windows x64 sa spustilo niekoľko ukážok v jazyku Python s malým modelom uloženým vo vyrovnávacej pamäti. Vyhodnotenia s predvoleným modelom úspešne dokončili obe päťprípadové hodnotiace sady vo všetkých troch stopách; záverečné odpovede v jazykoch Python a JavaScript s volaním nástrojov boli nepresné napriek úspešnému volaniu nástrojov.
- Regresné testy v jazyku Python a testy volania nástrojov v JavaScripte založené na simuláciách prešli. Všetky tri projekty v C# prešli prísnym zostavením po výbere Agent Framework 1.28.0 pre hlavný projekt. Samostatné spustenia JavaScriptu otestovali SDK, volanie nástrojov a obmedzený kanál Zava s modelom uloženým vo vyrovnávacej pamäti.
- macOS, Windows ARM64/NPU, konverzia vlastného modelu, úplné pokrytie predvoleným modelom a celý kanál používateľského rozhrania Zava zostávajú neoverené.

## Testovacie prostredie

Pozorované živé spustenia používali systém Windows x64 s procesorom Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 a Python SDK 2.5.0. Python Agent Framework bol `1.0.0b261106`, a OpenAI Python SDK bol vo verzii 2.54.0. Nainštalovaný manifest workshopu povoľuje rozsah verzií; toto sú skutočne testované verzie.

Koliesko Python SDK 2.3.1, čo je minimálna verzia uvedená v manifeste, deklaruje importy zvuku použité v ukážke Whisper. Táto statická kontrola nepotvrdzuje, že ukážka funguje aj s touto staršou verziou.

Kontroly JavaScriptu používali Node.js 24.24.0 a OpenAI JavaScript SDK 4.104.0. Pri úvodných spusteniach sa používalo Foundry Local JavaScript SDK 1.2.4. Pri neskorších kontrolách iba s vyrovnávacou pamäťou sa používalo SDK 2.5.0 s ONNX Runtime 1.32.0 a ONNX Runtime GenAI 0.20.0 obnovenými samostatne v dočasnom priestore relácie. Kontroly zostavenia v C# používali .NET SDK 10.0.405.

Pri skorších živých testoch chatu v jazyku Python sa v pamäti prepísal alias modelu a vyrovnávacia pamäť, aby sa použila uložená verzia `qwen2.5-0.5b` CPU. Predvolené aliasy v súboroch ukážok zodpovedajú zdokumentovaným hodnotám. Úspešné testy Whisper používali `whisper-tiny`, nie predvolený model ukážky `whisper-medium`; neskoršie pokusy s predvoleným modelom sú zaznamenané nižšie.

Živé spustenia v C# používali lokálnu kópiu hlavného projektu relácie s rovnakými závislosťami ako projekt workshopu. V tejto kópii sa používali modely uložené vo vyrovnávacej pamäti `qwen2.5-0.5b` alebo `whisper-tiny` CPU, preskakovali sa sťahovania poskytovateľov vykonávania a pri chýbajúcom modeli sa spustenie ukončilo namiesto jeho stiahnutia. Tieto spustenia neoverujú predvolené aliasy ani neupravenú konfiguráciu pri spustení.

V tejto kópii sa `dotnet run --no-build --project <copy> -- <command>` úspešne dokončilo pre `chat`, `rag`, `agent`, `multi`, `toolcall` a `whisper` (s `samples/audio/zava-customer-inquiry.wav` bolo výslovne odovzdané). Príkaz `eval` sa zastavil pri neplatnom JSON hodnotiteľa po šiestich výsledkoch. Úspešné ukončenie procesu nepotvrdzuje kvalitu odpovedí.

Konzolová aplikácia záverečného projektu v C# bola tiež spustená v lokálnej kópii relácie s malým modelom uloženým vo vyrovnávacej pamäti, vypnutými sťahovaniami a opakovaniami a kratšími výzvami a limitmi tokenov. Kanál sa dokončil, ale článok bol skrátený a obsahoval nepresné tvrdenia. Kópia bola zostavená bez metadát SourceLink, pretože sa nachádzala mimo pokladnice Git; skutočný projekt už predtým úspešne prešiel prísnym zostavením.

Živé spustenia JavaScriptu používali izolované kópie a lokálnu kópiu `qwen2.5-0.5b`. V prípade záverečného projektu tieto kópie nahradili predvolený alias týmto modelom CPU, vyžadovali model už uložený vo vyrovnávacej pamäti, zakázali sťahovanie a opakovania a skrátili výzvy a limity tokenov. Webová kópia používala aj dočasný port loopback. Obmedzený kanál CLI sa zopakoval s SDK 2.5.0. Tieto spustenia nepotvrdzujú správanie s predvoleným modelom, úplnú spätnoväzbovú slučku ani celkovú kvalitu odpovedí.

## Inventár

Inventár zahŕňa sledované súbory v anglickom zdroji a uvádza cielené testy, nie komplexné pokrytie testami. Dátumy posledného potvrdenia sa vzťahujú na túto vetvu. Vygenerované preklady a preložené obrázky sú vylúčené.

| Cesta | Typ | Jazyk/runtime | Súbor závislostí | Testy | Posledné potvrdenie |
|---|---|---|---|---|---|
| `.gitignore` | Konfigurácia | Rôzne | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentácia | Markdown/text | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentácia | Markdown/text | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentácia | Markdown/text | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentácia | Markdown/text | — | N/A | 2026-03-06 |
| `README.md` | Dokumentácia | Markdown/text | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentácia | Markdown/text | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/BasicChat.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/MultiAgent.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/Program.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Nie | 2026-03-11 |
| `csharp/RagPipeline.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/SingleAgent.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/ToolCalling.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Ukážka | .NET | `csharp/csharp.csproj` | Cielené | 2026-12-13 |
| `csharp/csharp.csproj` | Konfigurácia | .NET | `csharp/csharp.csproj` | Nie | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Zdroj | Obrázok | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Zdroj | Obrázok | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Zdroj | Obrázok | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Zdroj | Obrázok | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Zdroj | Obrázok | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Zdroj | Obrázok | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Zdroj | Obrázok | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Zdroj | Obrázok | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Zdroj | Obrázok | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Ukážka | Node.js | `javascript/package.json` | Cielené | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Ukážka | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Ukážka | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Ukážka | Node.js | `javascript/package.json` | Cielené | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Ukážka | Node.js | `javascript/package.json` | Cielené | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Ukážka | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/foundry-local.mjs` | Ukážka | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `javascript/package.json` | Konfigurácia | Node.js | `javascript/package.json` | Nie | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratórna úloha | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratórna úloha | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratórna úloha | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Konfigurácia | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Ukážka | Python | `python/requirements.txt` | Cielené | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Ukážka | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/foundry-local-rag.py` | Ukážka | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Ukážka | Python | `python/requirements.txt` | Cielené | 2026-12-13 |
| `python/foundry-local-whisper.py` | Ukážka | Python | `python/requirements.txt` | Cielené | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Ukážka | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/foundry-local.py` | Ukážka | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/requirements.txt` | Konfigurácia | Python | `python/requirements.txt` | Nie | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Zdroj | Audio/docs | Pozri README k audiu | Nie | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skript | Python | Pozri README k audiu | Zamerané | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Zdroj | Audio/docs | Pozri README k audiu | Nie | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Zdroj | Audio/docs | Pozri README k audiu | Nie | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Zdroj | Audio/docs | Pozri README k audiu | Nie | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Zdroj | Audio/docs | Pozri README k audiu | Nie | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Zdroj | Audio/docs | Pozri README k audiu | Nie | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Zdroj | Audio/docs | Pozri README k audiu | Nie | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfigurácia | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skript | PowerShell | — | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplikácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfigurácia | Python | `zava-creative-writer-local/src/api/requirements.txt` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplikácia | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfigurácia | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplikácia | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfigurácia | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Zamerané | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfigurácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Zamerané | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplikácia | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Nie | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Používateľské rozhranie | Prehliadač | — | Nie | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Používateľské rozhranie | Prehliadač | — | Nie | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Používateľské rozhranie | Prehliadač | — | Nie | 2026-03-11 |

Nebolo nájdené `.github/` adresár, CI workflow repozitára ani konfigurácia Dependabotu či workflow CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` ani `CONTRIBUTING.md` sa nenašli v checkout-e. Nastavenia repozitára a bezpečnostné funkcie na úrovni organizácie neboli overené.

## Prepojenie laboratórnych cvičení s kódom

| Časť | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Cvičenia CLI | Cvičenia CLI | Cvičenia CLI |
| 2–3: SDK a chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Jeden agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Viac agentov | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Záverečný projekt Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Vyhodnocovanie | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Vlastné modely | Príkazy cvičení a príklady priamo v texte | Príkazy cvičení a príklady priamo v texte | Príkazy cvičení a príklady priamo v texte |
| 11: Volanie nástrojov | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Webové používateľské rozhranie | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Zhrnutie | Zhrnutie | Zhrnutie | Zhrnutie |

Časť 12 používa súbory z `zava-creative-writer-local/ui/`. Časť 9 používa `samples/audio/`. Časti 1, 10 a 13 nemajú samostatný ukážkový súbor pre každý jazyk. Mapované súbory existujú; táto kontrola nepotvrdzuje, že sa spustil každý úryvok.

## Výsledky podľa časti a jazykovej vetvy

| Časť | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Príkazy CLI na zobrazenie verzie, katalógu a informácií o modeloch boli overené vo Windowse. Predvolené interaktívne spustenie modelu sa opätovne nekontrolovalo. | Rovnaké CLI. | Rovnaké CLI. |
| 2–3: SDK a chat | Spustili sa správca SDK, načítanie modelu, dynamicky zistený koncový bod a chat so streamovanými odpoveďami, a to s malým modelom uloženým vo vyrovnávacej pamäti. | Kópia natívnej ukážky chatu SDK 2.5.0, upravená tak, aby používala iba vyrovnávaciu pamäť, streamovala odpoveď. Predvolený alias sa v tomto spustení netestoval a odpoveď obsahovala faktické chyby. | Predvolená ukážka chatu sa po nastavení poskytovateľa úspešne spustila. |
| 4: RAG | Ukážka sa spustila s malým modelom uloženým vo vyrovnávacej pamäti. Kvalita výstupu sa systematicky nehodnotila. | Obmedzená kópia SDK 2.5.0 sa spustila s modelom uloženým vo vyrovnávacej pamäti, ale obsahovala podrobnosti o inštalácii, ktoré sa v získanom kontexte nenachádzali. | Predvolená ukážka RAG sa po nastavení poskytovateľa spustila; kvalita ukotvenia sa systematicky nehodnotila. |
| 5–6: Agenti | Ukážky jedného agenta aj viacerých agentov sa spustili s malým modelom uloženým vo vyrovnávacej pamäti. Pozorovali sa úplné aj streamované odpovede Agent Framework; dvojťahová relácia si zapamätala meno zadané v prvom ťahu. | Obmedzené kópie SDK 2.5.0 dokončili volania jedného agenta aj viacerých agentov s modelom uloženým vo vyrovnávacej pamäti; výstup viacerých agentov bol skrátený. | Predvolené ukážky jedného agenta aj viacerých agentov sa po nastavení poskytovateľa dokončili; kvalita výstupu sa systematicky nehodnotila. |
| 7: Záverečný projekt Zava | Testy agentov s mockmi pokrývajú akceptáciu a dve kolá revízií. Celý živý kanál API sa nespustil. | Obmedzená kópia CLI s modelom uloženým vo vyrovnávacej pamäti dokončila výskum, vyhľadanie produktu, písanie aj úpravy pomocou SDK 2.5.0. Predvolené nastavenia a revízie sa netestovali. | Obmedzená konzolová kópia s modelom uloženým vo vyrovnávacej pamäti dokončila celý postup. Článok bol skrátený a obsahoval nepresnosti; predvolené nastavenia a revízie zostávajú neoverené. |
| 8: Vyhodnocovanie | Predvolený model dokončil obe päťprípadové hodnotiace tabuľky. Skoršie spustenie s malým modelom sa zastavilo po siedmich výsledkoch pre neplatný výstup hodnotiteľa. | Predvolený model dokončil obe päťprípadové hodnotiace tabuľky. Predchádzajúce obmedzené spustenie s malým modelom sa zastavilo po jednom výsledku pre neplatný výstup hodnotiteľa. | Po úspešnom nastavení poskytovateľa predvolený model dokončil obe päťprípadové hodnotiace tabuľky. Predchádzajúce spustenie s modelom uloženým vo vyrovnávacej pamäti sa zastavilo po šiestich výsledkoch pre neplatný výstup hodnotiteľa. |
| 9: Whisper | Predvolená `whisper-medium` ukážka vrátila text zo všetkých šiestich súborov WAV s použitím segmentácie, no v dlhom prepise chýbali niektoré časti. Presnosť celého prepisu sa nehodnotila. | Predvolená `whisper-medium` ukážka vrátila text zo všetkých šiestich súborov WAV s použitím segmentácie, no v dlhom prepise chýbali niektoré časti. Presnosť celého prepisu sa nehodnotila. | Verzia na overenie s vybraným procesorom CPU `whisper-medium` prepísala všetkých šesť súborov v porovnaní nižšie. Predvolená verzia CUDA sa načítala, ale prepis prvého súboru zlyhal, pretože neboli dostupné závislosti runtime. |
| 10: Vlastné modely | Konverzia, registrácia a inferencia modelu Qwen3 sa nespustili. | Inferencia vlastného modelu sa nespustila. | Inferencia vlastného modelu sa nespustila. |
| 11: Volanie nástrojov | Model uložený vo vyrovnávacej pamäti si vyžiadal `get_weather`; v konečnej odpovedi však nesprávne tvrdil, že došlo k chybe. | Testy založené na mockoch pokrývajú konverzáciu s výsledkom nástroja aj priamu odpoveď. Spustenie pomocou SDK 2.5.0 s modelom uloženým vo vyrovnávacej pamäti si vyžiadalo `get_weather`, ale v konečnej odpovedi nesprávne tvrdilo, že došlo k chybe. | Overovacia kópia si vyžiadala `get_weather`, ale v konečnej odpovedi nesprávne tvrdila, že došlo k chybe. |
| 12: Webové používateľské rozhranie | Predvolené spustenie FastAPI streamovalo v Edge platný NDJSON a text autora, ale do desiatich minút neprešlo do editora. | Predvolené webové spustenie streamovalo v Edge platný NDJSON a text autora, ale do desiatich minút neprešlo do editora. | Predvolené webové spustenie streamovalo v Edge platný NDJSON a dospelo k revízii vyžiadanej editorom. Ďalšia odpoveď editora bola neplatná a používateľské rozhranie zobrazilo chybu; všetky odznaky však zostali `done`. Úspešné dokončenie nie je overené. |

Časť 13 a zvyšný neupravený obsah workshopu neboli súčasťou tejto cielenej kontroly aktualizácie. Stav „nespustené“ neznamená úspešný výsledok.

### Ďalšie kontroly s predvoleným modelom

Tieto kontroly prebehli vo Windowse x64 so zapnutým sťahovaním modelov a poskytovateľov vykonávania. Výsledky pre iné platformy alebo hardvér z nich nemožno vyvodiť.

| Oblasť | Pozorovaný výsledok |
|---|---|
| Chat a RAG v Pythone | Zdokumentované `phi-3.5-mini` ukážky chatu a RAG vrátili odpovede. Presmerovaný výstup chatu spočiatku zlyhával pre kódovanie konzoly Windows; nastavenie `PYTHONUTF8=1` umožnilo dokončiť chat. Kvalita odpovedí RAG sa systematicky nehodnotila. |
| Volanie nástrojov v Pythone | Predvolená `qwen2.5-0.5b` ukážka si vyžiadala nástroj na získanie počasia, ale poskytla nesprávnu konečnú odpoveď. Kópia používaná iba v rámci relácie, v ktorej sa zmenila len výzva, si vyžiadala nástroj na získanie počtu obyvateľov a vrátila 8,8 milióna. Presmerovaný výstup vyžadoval UTF-8. |
| Volanie nástrojov v Pythone / Qwen3 | Kópie v pamäti používajúce `qwen3-0.6b` si v príslušných výzvach vyžiadali nástroje na získanie počasia a počtu obyvateľov. Obe spočiatku vrátili prázdne konečné odpovede. Následné spustenie pre počasie s aktualizovanou ukážkou zobrazilo výsledok nástroja a skončilo s výslovnou chybou prázdnej odpovede. |
| Volanie nástrojov v Pythone / Phi-4-mini | Kópia v pamäti pomocou `phi-4-mini` stiahla a načítala model, ale namiesto štruktúrovaného volania nástroja vrátila ako priamu odpoveď textovú požiadavku na funkciu vo formáte JSON. Nástroj sa nevykonal. |
| Python agent a FastAPI | Počiatočné spustenia s predvolenými nastaveniami zlyhali po chybách prenosu katalógu a oznámili, že vybraný model sa nenašiel. To nedokazuje, že aliasy neexistujú. Pri neskoršom opakovaní cez FastAPI sa predvolený model načítal a zdieľané používateľské rozhranie sa zobrazilo v bezhlavom Edge. Požiadavka na článok vrátila HTTP 200 a 789 platných záznamov NDJSON vrátane streamovaného textu autora; odznaky výskumníka a marketingu dosiahli `done`, zatiaľ čo autor zostal `running` a editor `waiting`. Požiadavka sa nedokončila do desiatich minút, preto sa spätnoväzbová slučka evaluátora neoverila. |
| Python Whisper | Prvé predvolené `whisper-medium` spustenie zlyhalo po chybách prenosu katalógu. Neskoršie opakovanie s ochrannými podmienkami stiahlo model, vrátilo text pre všetkých šesť súborov WAV a úspešne sa ukončilo; najdlhší súbor sa rozdelil na deväť častí, no vo výstupe chýbali podstatné pasáže. Presnosť celého prepisu sa nehodnotila. |
| Evaluácia v Pythone | Po zastavení prvého spustenia pre nedostatok pamäte dokončilo spustenie predvoleného `phi-3.5-mini` modelu CPU s ochrannými podmienkami obe hodnotiace sady po piatich prípadoch. Kombinované základné skóre bolo 0,95 a špecializované 0,97; modelový hodnotiteľ udelil všetkým desiatim odpovediam známku 5/5. Tieto automatické skóre nedokazujú kvalitu odpovedí. |
| Chat v JavaScripte | Predvolený `phi-3.5-mini` model sa stiahol a načítal, ale natívne generovanie zlyhalo pri alokácii vyrovnávacej pamäte kľúč-hodnota pre kontext modelu s dĺžkou 131 072 tokenov. Opakovanie s nižším limitom výstupu vytvorilo odpoveď, no zastavilo sa skôr, než sa potvrdilo jeho ukončenie, keďže súbežné kontroly takmer vyčerpali dostupnú pamäť. Ďalšie opakovanie s ochrannými podmienkami sa zastavilo, keď voľná pamäť klesla pod bezpečnostný limit. Nie je overené, že limit problém vyriešil. |
| Evaluácia v JavaScripte | Predvolený `phi-3.5-mini` model dokončil obe hodnotiace sady po piatich prípadoch. Kombinované základné skóre bolo 0,95 a špecializované 0,97; modelový hodnotiteľ udelil všetkým desiatim odpovediam známku 5/5. Tieto automatické skóre nedokazujú kvalitu odpovedí. |
| Volanie nástrojov v JavaScripte | Predvolená `qwen2.5-0.5b` ukážka požiadala o nástroj počasia a zobrazila jeho simulovaný výsledok, ale záverečná odpoveď nesprávne tvrdila, že nastala chyba. |
| Volanie nástrojov v JavaScripte / Qwen3 | Izolovaná kópia, v ktorej sa zmenil iba alias na `qwen3-0.6b` požiadala o nástroj počasia a zobrazila výsledok, potom sa ukončila s novou explicitnou chybou prázdnej odpovede. |
| Volanie nástrojov v JavaScripte / Phi-4-mini | Izolovaná kópia, v ktorej sa zmenil iba alias na `phi-4-mini` sa zastavila, keďže sťahovanie modelu sa nedokončilo do ôsmich minút. Volanie nástrojov sa netestovalo. |
| JavaScript Whisper | Predvolená ukážka používala `openai-whisper-medium-generic-cpu:4`, vrátila text pre všetkých šesť súborov WAV a úspešne sa ukončila. Najdlhšia nahrávka sa rozdelila na deväť častí; vo výstupe chýbali pasáže a presnosť celého prepisu sa nehodnotila. |
| Web v JavaScripte | Predvolený backend spočiatku zlyhal po chybách prenosu katalógu; pri opakovaní sa načítal predvolený model CPU a zdieľané používateľské rozhranie sa zobrazilo v bezhlavom Edge. Požiadavka na článok vrátila HTTP 200 a 724 platných záznamov NDJSON vrátane streamovaného textu autora; odznaky výskumníka a marketingu dosiahli `done`, zatiaľ čo autor zostal `running` a editor `waiting`. Požiadavka sa nedokončila do desiatich minút, preto sa spätnoväzbová slučka evaluátora neoverila. |
| C# chat, RAG a agenti | Počiatočné nastavenie chatu zlyhalo, keď SDK po zlyhaní sťahovania poskytovateľa CUDA vybralo model TensorRT RTX. Po úspešnom nastavení poskytovateľa sa neupravené príkazy `chat`, `rag`, `agent` a `multi` dokončili s `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kvalita výstupu sa systematicky nebodovala. |
| C# web | Počiatočné spustenie vybralo variant TensorRT RTX po zlyhaní sťahovania poskytovateľa CUDA; načítanie modelu zlyhalo, pretože chýbala knižnica CUDA. Pri neskoršom opakovaní sa nastavenie poskytovateľa dokončilo a používateľské rozhranie sa zobrazilo v bezhlavom Edge. Požiadavka na článok vrátila HTTP 200 a 3 016 platných záznamov NDJSON. Editor požiadal o revíziu, čím sa zopakoval výskum aj písanie, no ďalšia odpoveď editora bola neplatná a používateľské rozhranie zobrazilo chybu, zatiaľ čo všetky štyri odznaky zostali `done`. |
| C# volanie nástrojov | Pri neskoršom spustení sa nastavenie poskytovateľa vykonávania označilo za úspešné a predvolený `qwen2.5-0.5b` sa stiahol, ale vybraný variant OpenVINO NPU sa nepodarilo načítať, pretože experimentálna funkcia ONNX Runtime nebola dostupná. K volaniu nástroja ani jeho záverečnej odpovedi nedošlo. |
| C# evaluácia | Po úspešnom nastavení poskytovateľa vykonávania predvolený `phi-3.5-mini-instruct-trtrtx-gpu:2` model dokončil obe hodnotiace sady po piatich prípadoch. Kombinované základné skóre bolo 0,93 a špecializované 0,94; modelový hodnotiteľ udelil všetkým desiatim odpovediam známku 5/5. Tieto automatické skóre nedokazujú kvalitu odpovedí. |
| C# Whisper | Predvolený `whisper-medium` stiahnutie a `openai-whisper-medium-cuda-gpu:3` načítanie prebehli úspešne po nastavení poskytovateľa. Prepis zlyhal pri prvom súbore WAV: runtime oznámil, že chýba `nvrtc64_120_0.dll` a že nastala chyba grafu Flash Attention v cuDNN. |
| Zostavenie v časti 10 | `onnxruntime-genai` verzia 0.20.0 sa nainštalovala, ale pomocník zostavenia zlyhal, pretože chýbal `onnx_ir` . Inštalácia predpokladov zostavenia z nakonfigurovaného zdroja balíkov narazila na časové limity TLS a nesúlad integrity balíka. Jeden z následných pokusov opäť zlyhal pri kontrole integrity; táto kontrola sa neobišla. Konfigurácia modelu Hugging Face bola dostupná, ale konverzia, registrácia vyrovnávacej pamäte ani inferencia sa nespustili. |

### Následná kontrola dlhého zvuku v časti 9

V pôvodných spusteniach s predvolenými nastaveniami v Pythone aj JavaScripte chýbali podstatné pasáže z `zava-full-project-walkthrough.wav` napriek tomu, že sa vytlačila posledná veta. V samostatnej ohraničenej kontrole Python SDK 2.5.0 sa použil rovnaký variant modelu `openai-whisper-medium-generic-cpu:4` a anglická voľba pre úsek nahrávky v trvaní 30 až 60 sekúnd. Vrátilo sa iba `the`. Rozdelením toho istého úseku na dve požiadavky po 15 sekundách sa vrátila oveľa väčšia časť formulácií z referenčného textu generátora. Tento jediný úsek neurčil spoľahlivú dĺžku častí.

Pred následným A/B spustením porovnania sa definovalo **poradie slov podľa miery pokrytia** ako dĺžka najdlhšej spoločnej podpostupnosti malých ASCII alfanumerických tokenov slov vydelená počtom referenčných tokenov v `samples/audio/generate_samples.py`. Táto metrika ignoruje veľkosť písmen a interpunkciu, no nenormalizuje hovorené čísla ani názvy produktov; meria prekryv slov, nie význam ani faktickú presnosť. Zmena na 15 sekúnd si vyžadovala zlepšenie neváženej priemernej hodnoty pre šesť súborov aspoň o 0,05 v každej dokončenej testovacej vetve, pričom pri žiadnom súbore nesmelo dôjsť k poklesu o viac než 0,02. Ide o praktické kontroly, nie o štatistické záruky.

Kópie vzoriek Pythonu, JavaScriptu a C# v rámci jednej relácie spracovali šesť WAV súborov v úložisku vo Windows x64 s SDK 2.5.0, angličtinou a `openai-whisper-medium-generic-cpu:4`, raz s 30-sekundovými a raz s 15-sekundovými časťami. Kópie používali vyrovnávaciu pamäť modelu v rámci relácie; vzorka C# explicitne vybrala variant CPU a preskočila sťahovanie poskytovateľov. Dávka s 15-sekundovými časťami dosiahla posledný súbor ešte predtým, ako ju zastavila päťminútová ochranná lehota; tento súbor sa dokončil samostatne v novej relácii s rovnakým modelom a dĺžkou častí. Zaokrúhlené skóre pokrytia bolo vo všetkých troch testovacích vetvách rovnaké:

| Nahrávka | 30 sekúnd | 15 sekúnd |
|---|---:|---:|
| Dopyt zákazníka | 1.000 | 1.000 |
| Úplný prehľad projektu | 0.717 | 0.752 |
| Recenzia produktu | 0.926 | 0.543 |
| Plánovanie projektu | 0.876 | 0.570 |
| Hovor na podporu | 0.988 | 0.988 |
| Príprava workshopu | 0.940 | 0.933 |
| **Nevážený priemer** | **0.908** | **0.798** |

Kratšie časti zlepšili skóre dlhého súboru, ale pri dvoch ďalších ho výrazne znížili, takže vopred stanovená kontrola neprešla a vo vzorkách zostali 30-sekundové časti. Ide o jednotlivé spustenia pre každé nastavenie na jednom variante CPU; súbor C# sa spustil samostatne ako posledný. Tieto výsledky nedokazujú všeobecnú paritu, presnosť ani príčinu vynechaných pasáží. Skontrolujte úplné prepisy oproti nahrávkam.

### Opakované porovnanie v časti 8

V každej testovacej vetve sa postupne spustila ešte jedna evaluácia s neupraveným predvoleným modelom na tom istom počítači so systémom Windows x64, s rovnakým súborom údajov, variantmi pokynov, verziami SDK a variantmi modelov ako pri vyššie uvedených dokončených spusteniach. Python a JavaScript používali `Phi-3.5-mini-instruct-generic-cpu:2`; C# používalo `phi-3.5-mini-instruct-trtrtx-gpu:2`. Všetky tri opakované spustenia sa dokončili.

Pred opakovanými spusteniami táto kontrola stanovila praktické tolerancie pre zobrazené zaokrúhlené skóre: absolútny rozdiel najviac 0,05 pri kombinovaných skóre, 0,10 pri každom skóre pravidiel a jeden bod pri každom hodnotení na stupnici 1 až 5. Limit pre kombinované skóre predstavuje kontrolu rozdielu päť percentuálnych bodov; limit pre pravidlá pripúšťa malú zmenu v diskrétnom pokrytí kľúčových slov a limit pre hodnotenie umožňuje posun o jeden poradový stupeň. Ide o zvolené porovnávacie kritériá, nie o štatisticky stanovené hranice ani záruky kvality.

| Testovacia vetva | Kombinované základné skóre: prvé → opakované | Kombinované špecializované skóre: prvé → opakované | Porovnanie jednotlivých prípadov |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Všetkých desať skóre pravidiel, hodnotení, podielov kľúčových slov a dĺžok/kontrol na zakázané výrazy zostalo nezmenených. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Všetkých desať skóre pravidiel, hodnotení, podielov kľúčových slov a dĺžok/kontrol na zakázané výrazy zostalo nezmenených. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Zmenilo sa sedem z desiatich skóre pravidiel; tri prekročili toleranciu 0,10 pre jednotlivý prípad. Všetkých desať hodnotení zostalo 5/5 a kontroly dĺžky sa nezmenili. Jedna kontrola zakázaných výrazov sa zmenila z neúspešnej na úspešnú. |

Pri C#sa zmenili tieto skóre pravidiel: základné prípady 2: 0,87 → 1,00, 3: 0,93 → 0,87 a 4: 0,87 → 1,00; špecializované prípady 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 a 4: 0,67 → 0,93. Zmena kontroly zakázaných výrazov nastala v špecializovanom prípade 4. Všetky zmeny kombinovaného skóre sa zmestili do limitu 0,05; pri C# variabilita skóre jednotlivých prípadov prekročila stanovený limit pre skóre pravidiel napriek agregovanému výsledku. Vzorky neurčujú celkový limit úspešnosti pre jednotlivé prípady.

Ide o pozorovania z dvoch spustení v každej testovacej vetve, nie o dôkaz všeobecnej reprodukovateľnosti ani faktickej presnosti. Rovnaké zobrazené skóre neznamenajú, že odpovede modelu boli rovnaké.

## Kontroly a obmedzenia

| Kontrola | Výsledok |
|---|---|
| `python -m unittest discover -s python/tests -v` | Pätnásť cielených testov v Pythone prešlo vrátane výstupu výsledku nástroja a spracovania prázdnej odpovede, spracovania chyby generátora zvuku, parsovania hodnotiteľa, delenia dlhých súborov WAV na časti, čistenia streamu autora a rámcovania revízie orchestrátorom. |
| Regresné kontroly editora v capstone projektoch | Dva testy v Pythone, dva testy v JavaScripte a jeden testovací rámec v C# pokrývajú prijaté, revidované a chybne formátované rozhodnutia editora. Testy v Pythone a JavaScripte pokrývajú aj chybové udalosti pri úvodnom pokuse a pri revízii. Oba capstone projekty v C# sa zostavili s upozorneniami považovanými za chyby. |
| Regresné kontroly delenia WAV na časti | Prešlo deväť nakonfigurovaných testov naprieč testovacími vetvami vrátane hlavičiek šiestich súborov WAV v úložisku, kanonických a doplnených častí, zachovania PCM bajt po bajte a odmietnutia nesprávneho vstupu v JavaScripte a C#. Samostatné spustenie JavaScriptu prešlo štyrmi testami a preskočilo päť spoločných prípadov, keď neboli nakonfigurované testovacie rámce. |
| Kompilácia Pythonu | Všetkých 20 sledovaných zdrojových súborov Pythonu v angličtine sa skompilovalo pomocou izolovaných krátkych výstupných ciest. |
| Rýchla kontrola webu v Pythone | Pri použití simulovaných agentov testovací klient FastAPI vrátil zodpovedajúce súbory zdieľaného používateľského rozhrania a 30 platných záznamov NDJSON pre požiadavku na článok s dvoma revíziami. Táto kontrola nepoužila živý model ani prehliadač. |
| `node --test` v testoch volania nástrojov a evaluácie | Päť testov prešlo pri použití izolovanej inštalácie SDK 2.5.0 vrátane pridaného regresného testu prázdnej odpovede; odpovede API boli simulované. |
| Kontroly závislostí JavaScriptu | Dočasné inštalácie oboch manifestov JavaScriptu vyriešili závislosť od SDK 2.5.0 a deklarované obmedzenia závislostí. Kontroly upozornení pre oba vyriešené grafy nehlásili žiadne nálezy; úplnosť zdrojov upozornení nie je známa. V úložisku sa nevygenerovali žiadne súbory lockfile. |
| `node --check` | Všetkých 18 súborov JavaScriptu prešlo kontrolou syntaxe. Po obnovení zodpovedajúceho natívneho obsahu do dočasného prostredia sa izolovaná kontrola SDK a vybrané spustenia s modelom vo vyrovnávacej pamäti úspešne spustili. |
| Rýchla kontrola webu v JavaScripte | Izolovaná kópia sa spustila s `node --no-warnings server.mjs` a modelom vo vyrovnávacej pamäti. Ohraničená požiadavka `POST /api/article` vrátila stav 200 s udalosťami pipeline a čiastočného textu autora. Po oprave cesty `GET /` a `GET /app.js` vrátili stav 200 a zhodovali sa so súbormi zdieľaného používateľského rozhrania; požiadavka POST sa neopakovala. |
| `dotnet build -warnaserror` | Oba capstone projekty obnovili závislosti a zostavili sa po aktualizácii závislosti zostavenia. Hlavný projekt obnovil závislosti a zostavil sa s Agent Framework 1.28.0 a OpenAI 2.15.0. Verzia 1.29.0 bola vybraná ako najnovšie stabilné vydanie, ale v nakonfigurovanom zdroji nebola dostupná (`NU1102`); jej správanie počas behu sa neoverilo. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Príkaz podľa aktuálnych zdrojov nehlásil žiadne zraniteľné balíky. To však nepotvrdzuje, že zdroje obsahujú úplnú databázu bezpečnostných upozornení. |
| Zostavenie kompatibility hlavného projektu | Lokálna kópia relácie zostavená s katalógom z časti 2, konverzáciou z časti 5 a ukážkami titulkov z časti 6 pomocou Agent Framework 1.28.0. Samostatný testovací rámec úspešne otestoval 12 prípadov analyzátora hodnotení proti tejto kópii. |
| C# kontrola bez RID | V systéme Windows x64 sa lokálna kópia projektu relácie bez vlastnosti `RuntimeIdentifier` zostavila s upozorneniami považovanými za chyby. Potom spustila chat s modelom z vyrovnávacej pamäte pomocou SDK 2.5.0; ARM64 a macOS zostávajú neoverené. |
| Ruff | Ukážky Pythonu, testy, generátor zvuku a záverečný projekt API prešli `ruff check` po vyriešení deviatich zistení. |
| Dokumentácia | Kontrola lokálnych odkazov v Markdown a HTML, odkazov na obrázky a lokálnych kotiev nenašla žiadne chyby v 136 odkazoch. Po oprave odkazu na platformu úspešne odpovedalo 58 verejných URL adries a ich referencované kotvy. Deväť lokálnych príkladov, tri identifikátory menného priestoru XML a jedna URL adresa služby balíkov boli vylúčené. Kontrola nepokrýva všetky formáty odkazov Markdown ani nespúšťa každú ukážku. |
| Obrázkové a zvukové súbory | Všetkých 18 sledovaných obrázkov sa podarilo analyzovať ako SVG alebo prešli kontrolami CRC a obrazového toku PNG. Všetkých šesť sledovaných súborov WAV malo čitateľné hlavičky. Dočasné spustenie v systéme Windows vygenerovalo šesť súborov WAV pomocou pyttsx3 2.99; aktualizovaný skript samostatne vygeneroval a skontroloval jeden krátky súbor WAV a pri druhom spustení ho správne preskočil. |
| Mermaid CLI | Dočasná inštalácia koreňového manifestu so zakázanými skriptmi vykreslila malý testovací diagram do SVG pomocou už nainštalovaného miestneho prehliadača Edge. V úložisku nie sú sledované žiadne `.mmd` zdrojové súbory. |
| Vygenerované súbory | Do obnovovacích revízií neboli zahrnuté preložené súbory, súbory modelov ani vygenerovaný zvuk. |
| Validačný skript NPU | `tests/validate-npu-workaround.tests.ps1` prešiel so simulovanými prípadmi úspechu a zlyhania v prostrediach Windows PowerShell a PowerShell 7. V systéme Windows x64 sa skutočná predbežná kontrola zastavila pri `NU1102` ešte pred spustením ukážok; spustenie NPU nebolo potvrdené. |

Prvá nečlenená požiadavka Whisperu v Pythone skrátila 34,9-sekundovú nahrávku. Pri použití častí dosiahla 251,8-sekundová nahrávka svoju záverečnú vetu. Všetky tri jazykové verzie vrátili text pre všetkých šesť pribalených nahrávok pomocou validačných kópií, ktoré používali iba vyrovnávaciu pamäť. `whisper-tiny` Je to dôkaz lepšieho pokrytia, nie úplný test kvality prepisu ani zhody medzi jazykovými verziami. JavaScript a C# teraz vyhľadávajú bloky formátu a údajov RIFF; Python používa štandardný `wave` analyzátor.

Pri kontrolách so šiestimi súbormi sa použili príkazy `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` a `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kópie používali pribalený adresár WAV a model CPU z vyrovnávacej pamäte a odmietali sťahovanie modelov; predvolenú `whisper-medium` konfiguráciu netestovali. Úplné zisťovanie testov JavaScriptu zablokovali chýbajúce závislosti v dvoch ďalších testoch; cielené testy WAV a editora prešli.

Ukážky hodnotenia teraz akceptujú samostatné skóre JSON alebo skóre v texte mimo JSON, ak je možné ho jednoznačne identifikovať, a upozorňujú na chýbajúce zdôvodnenie. Ostatné neplatné odpovede hodnotiteľa zastavia spustenie namiesto vygenerovania predvoleného skóre. Preskúmané laboratórne cvičenia používajú existujúcu štruktúru workshopu a dopĺňajú cielené vysvetlenia a upozornenia, no úplný kontrolný zoznam pre písanie pre začiatočníkov – vrátane postupných príkladov kódu a úvodov k jednotlivým častiam – nie je dôsledne splnený. Pred tvrdením o úplnom súlade so štýlom je potrebná ďalšia pedagogická kontrola.

## Stav problémov a požiadaviek na začlenenie

Dotaz iba na čítanie z 2026-12-13 vrátil tri otvorené problémy, žiadne otvorené požiadavky na začlenenie a žiadne problémy uzavreté za predchádzajúcich 90 dní. Všetky tri otvorené problémy nemali štítky ani priradených riešiteľov; #7 nebol aktívny viac ako 60 dní. Nižšie uvedené odporúčania nepredstavujú akcie na GitHube.

| Problém | Časť / jazyk | Kategória | Závažnosť | Stav | Duplicitné / v nadradenom projekte | Odporúčaná akcia |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Zmena API | Vysoká | Potvrdené oproti `origin/main`: nahlásená závislosť a importy verzie 0.x stále pretrvávajú. Vetva obnovenia migruje ukážky. | — | Pred rozhodnutím o uzavretí skontrolujte migráciu. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Inštalácia / Windows ARM64 | Hardvér / inštalátor | Vysoká | Pôvodné zlyhanie inštalácie sa na ARM64 nepodarilo zopakovať. Nahlásený súbor vydania vrátil pri požiadavke HEAD stav HTTP 200. | Súvisí s #30; zhoda príčiny nebola potvrdená. | Pred rozhodnutím si vyžiadajte aktuálny výsledok inštalácie na ARM64. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Inštalácia / Windows x64 | Inštalátor | Vysoká | Pôvodná snímka obrazovky zobrazuje chybu 404. Nahlásený súbor vydania vrátil pri požiadavke HEAD stav HTTP 200; nová inštalácia sa nevykonala. | Súvisí s #29; architektúra sa líši. | Pred rozhodnutím si vyžiadajte aktuálny výsledok inštalácie na x64. |

| PR | Názov | Typ | CI | Konflikty | Riziko | Odporúčaná akcia |
|---|---|---|---|---|---|---|
| — | Nenašli sa žiadne otvorené požiadavky na začlenenie | — | — | — | — | Bez akcie. |

Nevykonali sa žiadne úpravy štítkov, komentárov, uzavretí ani zlúčení. Vyššie uvedené stavy problémov sú momentkou, nie úplnou reprodukciou.

## Zistenia týkajúce sa obsahu a overovania

| ID | Oblasť | Zistenie | Kategória | Závažnosť | Rozhodnutie / dôkazy | Prepojený problém |
|---|---|---|---|---|---|---|
| C1 | Časť 8 / všetky jazykové verzie | Výstup hodnotiteľa mohol spôsobiť pád Pythonu alebo potichu vytvoriť predvolené skóre. | Nefunkčná ukážka | Stredná | Opravené parsovanie a doplnené cielené testy pre Python a JavaScript. Spustenia s predvoleným modelom a jedno opakovanie úspešne dokončili obe hodnotiace tabuľky vo všetkých troch jazykových verziách; predchádzajúce spustenia s malým modelom sa zastavili pre neplatný výstup hodnotiteľa. C# pri opakovaní vykázalo rozdiely na úrovni jednotlivých prípadov; širšia reprodukovateľnosť zostáva neoverená. | — |
| C2 | Časť 10 | Prepojené úložisko receptov Olive vrátilo HTTP 404. | Nefunkčný odkaz | Nízka | Odkaz bol nahradený dostupnou dokumentáciou Olive; aktuálna príručka Microsoft Learn stále odkazuje na nedostupné úložisko. Nahlásenie v nadradenom projekte je možnosť, ale nebolo podané. | — |
| C3 | Validačný skript NPU | Skript používal natvrdo zadanú lokálnu cestu k úložisku a overoval historické výsledky týkajúce sa zariadenia, verzie a spustenia. | Skript | Stredná | Cesty a vykazovanie boli opravené, pridaná bola predbežná kontrola zostavenia a indikátory v protokole boli označené ako nepresvedčivé. Skutočné spustenie NPU je stále zablokované. | — |
| C4 | C# / hlavný projekt | Agent Framework 1.29.0 nebol dostupný z nakonfigurovaného zdroja balíkov. | Dostupnosť závislosti | Vysoká | Bola zvolená stabilná verzia 1.28.0; skutočný projekt obnovil závislosti a zostavil sa, kópia s modelom z vyrovnávacej pamäte otestovala úplné aj streamovacie volania Agent Framework. Neskoršie vydania a spustenia s predvoleným modelom zostávajú neoverené. | — |
| C5 | JavaScript / všetky ukážky a záverečný projekt | Inštalácie SDK so zakázanými skriptmi neobsahovali úplné balíky natívneho prostredia. | Prostredie / Inštalácia SDK | Vysoká | Zodpovedajúce natívne súbory sa obnovili samostatne v dočasnom prostredí; spustenie SDK 2.5.0 a vybrané behy s modelom z vyrovnávacej pamäte uspeli. Predvolená inštalácia a zostávajúce ukážky zostávajú neoverené. | — |
| C6 | Inštalácia / Windows | Boli nahlásené chyby 404 inštalátora pre ARM64 a x64. | Model / inštalácia runtime | Vysoká | Obe historické URL adresy súborov vrátili pri požiadavke HEAD stav HTTP 200; inštalácia balíka a spustenie na ARM64 sa opätovne netestovali. | #29, #30 |
| C7 | Časť 12 / JavaScript | Webový server vyhľadával zdieľané používateľské rozhranie pod adresou `src` namiesto koreňového adresára záverečného projektu, preto statické požiadavky vracali chybu 404. | Nefunkčná aplikácia | Stredná | Relatívna cesta k používateľskému rozhraniu bola opravená; izolovaný server vrátil zodpovedajúce súbory HTML a JavaScript. | — |
| C8 | Časť 9 / generátor zvuku | Skript hlásil úspešné dokončenie aj vtedy, keď súbor WAV chýbal alebo bol prázdny. | Nefunkčný skript | Stredná | Pri chýbajúcom alebo prázdnom výstupe sa teraz vyvolá chyba, pri zlyhaní sa zastaví engine a doplnili sa cielené testy. | — |
| C9 | Časť 9 / JavaScript | Pri SDK 1.2.4 a 2.5.0 vrátil krátky prepis čitateľný text, ale neuviedol trvanie zvuku. | SDK / Správanie API | Nízka | Pred zvážením nahlásenia v nadradenom projekte porovnajte metadáta trvania s aktuálnou zmluvou SDK. | — |
| C10 | Časti 7 a 12 / Python | Oznámenia o revíziách boli n-tice a v záverečných poliach hodnotenia chýbali ukončovacie znaky riadkov, čo narúšalo rámcovanie NDJSON; vynechané boli aj udalosti dokončenia poslednej revízie. | Nefunkčná aplikácia | Stredná | Opravené rámcovanie a udalosti konečného stavu; cielené testy pokrývajú prijatie, dve revízie a simulovanú odpoveď HTTP. Živý beh streamoval platný NDJSON, ale do desiatich minút sa nedostal k editoru. | — |
| C11 | Časti 7 a 12 / všetky jazykové verzie | Neplatný výstup editora sa považoval za prijatie, takže neskontrolovaný článok mohol byť označený ako schválený. | Nefunkčná aplikácia | Vysoká | V Python-e, JavaScripte a oboch aplikáciách C sa teraz odmietajú neplatné alebo nerozpoznané rozhodnutia# ; webové backendy hlásia chybu. Cielené offline testy pokrývajú každú jazykovú verziu. | — |
| C12 | Časť 9 / JavaScript a C# | Rozdeľovače na časti predpokladali 44-bajtovú hlavičku WAV, ale vo všetkých šiestich pribalených nahrávkach sa zvukové údaje začínajú na bajte 46. | Nefunkčná ukážka | Stredná | Analyzujú sa bloky RIFF a zachovávajú snímky PCM; medzijazykové testy porovnávajú údaje jednotlivých častí bajt po bajte a validačné kópie s modelom z vyrovnávacej pamäte prepísali všetkých šesť súborov. | — |
| C13 | Natívny chat JavaScriptu | Predvolené `phi-3.5-mini` generovanie nedokázalo v systéme Windows x64 prideliť vyrovnávaciu pamäť kontextu. | SDK / správanie modelu | Vysoká | Doplnené pokyny na riešenie problémov; zníženie limitu výstupu nepotvrdilo bezpečný a dokončený predvolený beh. Pred nahlásením chyby v nadradenom projekte zopakujte a preskúmajte prideľovanie kontextu. | — |
| C14 | C# / poskytovatelia vykonávania | Výber poskytovateľa a modelu viedol k zlyhaniam inferencie. | SDK / výber poskytovateľa | Vysoká | Predvolený chat a spustenie webovej aplikácie spočiatku zlyhali po zlyhaní nastavenia poskytovateľa CUDA a výbere modelu TensorRT RTX; neskoršie spustenie hodnotenia uspelo po nastavení poskytovateľa. Variant OpenVINO NPU s volaním nástroja zlyhal pre nedostupnú experimentálnu funkciu runtime. Predvolený Whisper CUDA zlyhal počas inferencie pre chýbajúci NVRTC a chybu cuDNN. Izolované stiahnutie variantu CPU zlyhalo vo všetkých ôsmich kandidátskych oblastiach, preto sa nepridala žiadna záložná možnosť. | — |
| C15 | Časť 11 / všetky jazykové verzie | Laboratórne cvičenie inštruovalo študentov porovnať odpoveď s výsledkami nástrojov, ale ukážky vrátené výsledky nezobrazovali. | Výstup ukážky | Stredná | Pred záverečnou odpoveďou sa teraz vo všetkých troch jazykových verziách vypisuje každý simulovaný výsledok nástroja. Regresné testy výstupu Pythonu a JavaScriptu prešli, predvolené spustenie Pythonu zobrazilo výsledok a C# prešlo prísne zostavenie; živý výstup C# zostáva neoverený. | — |
| C16 | Časť 11 / všetky jazykové verzie | Model môže po volaní nástroja vrátiť prázdny text odpovede, pričom ukážky hlásili úspešné dokončenie procesu alebo nezobrazili žiadnu užitočnú odpoveď. | Ošetrenie chýb v ukážke | Stredná | Pri priamych odpovediach alebo odpovediach po použití nástroja sa teraz prázdny obsah hlási ako chyba. Cielené testy Pythonu a JavaScriptu pokrývajú obe cesty a živé kontroly Qwen3 otestovali chybu po použití nástroja v oboch jazykových verziách. C# prešlo prísne zostavenie, ale jeho živá cesta odpovede zostáva neoverená. | — |
| C17 | Časť 12 / zdieľané používateľské rozhranie | Po zlyhaní editora počas revízie v C# používateľské rozhranie zobrazilo chybu, ale všetky štyri odznaky agentov stále uvádzali stav `done`. | Hlásenie stavu | Stredná | Pri revízii boli vo všetkých jazykových verziách pridané udalosti spustenia výskumníka a v postupoch revízie C# a JavaScriptu aj udalosti spustenia editora. Deterministický stream JavaScriptu v Edge, ktorý vykonal revíziu a potom vyvolal chybu, zobrazil chybu a ponechal odznak editora `running`, nie v stave `error`. Ošetrenie chybového stavu v zdieľanom používateľskom rozhraní a úspešná regresná kontrola v prehliadači stále chýbajú. | — |
| C18 | Časť 9 / dlhý zvukový záznam | Predvolené prepisy Pythonu a JavaScriptu vynechali podstatné pasáže napriek tomu, že dosiahli záverečnú vetu. | Model / Správanie SDK | Vysoká | Porovnanie CPU na šiestich súboroch a v troch jazykových verziách zistilo, že 15-sekundové časti zlepšili skóre jedného dlhého súboru, ale pri dvoch ďalších ho výrazne znížili. Zachované boli 30-sekundové časti a doplnené pokyny pre študentov; príčina, spoľahlivá stratégia delenia na časti a širšia zhoda zostávajú neoverené. | — |

Historické známe problémy 1–3 a 5 odkazujú na hlásenia v nadradenom projekte uzavreté ako dokončené; tieto uzavretia nedokazujú, že aktuálne SDK bolo overené na hardvéri Snapdragon. Aktuálny balík SDK 2.5.0 obsahuje `net8.0`, `net9.0` a `netstandard2.0` zostavy. Problém Whisperu v JavaScripte zostáva neoverený a nie je potvrdený žiadny zodpovedajúci odkaz na problém.

## Bezpečnostná kontrola

Súkromná, cielená kontrola preskúmala obnovu a súvisiace hranice úložiska. Nezistila zneužiteľný problém špecifický pre obnovu. Regulárny výraz použitý na skenovanie opráv vetvy nenašiel žiadne zhody s testovanými vzormi súkromných kľúčov, tokenov a pripájacích reťazcov; binárny obsah a nerozpoznané formáty tajných údajov neboli pokryté. Predchádzajúca kontrola histórie pokryla 1 654 textových objektov, ale vynechala 611 binárnych objektov a dva objekty väčšie ako 2 MiB. Ani jedna kontrola nenahrádza špecializované skenovanie celej histórie na prítomnosť tajných údajov.

Dotazy do databázy GitHub Advisory Database pokrývali 359 jedinečných verzií z lokálneho validačného prostredia Pythonu a z grafov závislostí npm a NuGet uložených vo vyrovnávacej pamäti. Výsledky sa uchovávajú súkromne na kontrolu správcami. Ide o momentky vyriešených verzií, nie o audit všetkých verzií povolených manifestmi ani všetkých závislostí špecifických pre platformy. Bezpečnostné nastavenia úložiska sa nepodarilo zistiť.

## Referencie

- [Referenčná príručka Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Príručka migrácie Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Natívny zvuk vo Foundry Local: pokyny](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Sprievodca kompiláciou vlastných modelov pre Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Zostavovač modelov ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Odporúčané ďalšie kroky

1. Overte predvolené modely hlavného projektu C# a zvážte novšie vydania Agent Framework po prečítaní ich poznámok k vydaniu.
2. Spustite každú ukážku s predvoleným modelom a všetky backendy Zava v systémoch Windows a macOS vrátane streamovania, revízií, vyhodnocovania, prepisu a kvality výsledkov volaní nástrojov. Zaznamenajte variant modelu a hardvér.
3. Overte celý postup konverzie a registrácie Qwen3 alebo ho nahraďte overeným aktuálnym postupom.
4. Znovu skontrolujte historické známe problémy na príslušnom hardvéri. Pred tvrdením, že bolo overené celé úložisko, dokončite samostatné pracovné postupy pre problémy, žiadosti o stiahnutie a súkromnú bezpečnostnú prácu.
5. Pridajte pracovný postup žiadosti o stiahnutie nezávislý od modelov pre Windows a macOS, ktorý obnoví závislosti, skompiluje a skontroluje Python, spustí cielené testy Pythonu a JavaScriptu, skontroluje syntax JavaScriptu a zostaví všetky tri projekty C# projekty. Pridajte test dymu C# test.

## Zoznam úloh správcov

- **Žiadosti o stiahnutie:** Predchádzajúci stav neuvádzal žiadne otvorené žiadosti o stiahnutie. Aktualizácia je teraz otvorená ako #31; pred zlúčením skontrolujte uvedené medzery v overení.
- **Problémy:** Požiadajte autorov hlásení #29 a #30, aby zopakovali príslušné inštalácie. Pred rozhodnutím o zatvorení skontrolujte migráciu #7. Bez potvrdenia správcu sa nenavrhuje zatvorenie ani zlúčenie.
- **Nadradený projekt:** Sprievodca vlastnými modelmi v Microsoft Learn odkazuje na nedostupné úložisko receptov Olive. Po potvrdení vhodného kanála nahláste tento odkaz v dokumentácii nadradenému projektu; žiadny problém v nadradenom projekte nebol vytvorený.
- **Stav komunity a zabezpečenie:** Zvážte štandardné pokyny spoločnosti Microsoft `SECURITY.md` a pokyny pre prispievateľov/týkajúce sa podpory. Nastavenia zabezpečenia úložiska neboli overené. Správca by mal podľa potreby skontrolovať a povoliť upozornenia a aktualizácie zabezpečenia Dependabot, skenovanie tajných údajov s ochranou pri odosielaní a CodeQL.
- **Tajné údaje:** Nebolo k dispozícii vyhradené skenovanie celej histórie, preto nemožno vyvodiť záver o potrebe rotácie.
- **Behové prostredia a modely:** Dokončite spustenia s predvoleným modelom, najmä prípady natívnej alokácie v JavaScripte a výberu poskytovateľa v C# ; spustenia v macOS a na NPU zostávajú neoverené. Verzie Agent Framework posúďte samostatne.

### Návrhy hlásení pre nadradené projekty

Tieto návrhy hlásení pre nadradené projekty sú len koncepty. Pred podaním potvrďte správne úložisko a zopakujte dané správanie.

**Alokácia kontextu v natívnom JavaScripte**

> **Názov:** Predvolený natívny chat Phi-3.5 sa pokúša o veľkú alokáciu vyrovnávacej pamäte kontextu
>
> V systéme Windows x64 sa načítal Foundry Local JavaScript SDK 2.5.0 `Phi-3.5-mini-instruct-generic-cpu:2`, ale `ChatSession.processStreamingRequest()` alokácia vyrovnávacej pamäte kľúč-hodnota pre kontext s dĺžkou 131 072 tokenov zlyhala. Limit výstupu neviedol k overenému dokončenému spusteniu. Objasnite, ako obmedziť natívnu alokáciu kontextu a či sa očakáva nahlásená dĺžka kontextu modelu.

**Výber modelu s ohľadom na poskytovateľa# C**

> **Názov:** Variant TensorRT RTX sa vybral po zlyhaní nastavenia poskytovateľa CUDA
>
> V systéme Windows x64 s Foundry Local C# SDK 2.5.0 zlyhalo stiahnutie poskytovateľa CUDA, zatiaľ čo ostatní poskytovatelia sa zaregistrovali. Predvolené `phi-3.5-mini` vyhľadávanie vybralo variant TensorRT RTX, ktorého načítanie následne zlyhalo, pretože `onnxruntime-genai-cuda.dll` chýbal. Objasnite, ako majú aplikácie vybrať použiteľný variant po čiastočnom nastavení poskytovateľov.

**Odkaz v dokumentácii k vlastným modelom**

> **Názov:** Sprievodca kompiláciou vlastných modelov odkazuje na nedostupné recepty Olive
>
> Sprievodca kompiláciou vlastných modelov pre Foundry Local odkazuje na úložisko receptov Olive, ktoré pri kontrole vrátilo HTTP 404. Potvrďte aktuálne umiestnenie receptov a aktualizujte odkaz. Workshop ako dočasnú alternatívu odkazuje na dokumentáciu Olive.

**Metadáta trvania zvuku v JavaScripte**

> **Názov:** Objasnite metadáta trvania vrátené pri natívnom prepise zvuku
>
> Pri kontrole iba vyrovnávacej pamäte v systéme Windows x64 s Foundry Local JavaScript SDK 2.5.0 a `whisper-tiny`krátky súbor WAV vrátil text prepisu bez zistiteľného trvania zvuku. Potvrďte, či sa očakávajú metadáta trvania, a ak áno, zdokumentujte, ako ich získať. Pred podaním zopakujte test s aktuálnou súpravou SDK.

**Vynechávanie častí dlhého zvuku vo Whisper**

> **Názov:** Whisper medium môže vynechať väčšinu 30-sekundovej zvukovej požiadavky
>
> V systéme Windows x64 s Python SDK 2.5.0 a `openai-whisper-medium-generic-cpu:4`, úsek 30–60 sekúnd z ukážky workshopu `zava-full-project-walkthrough.wav` vrátil iba `the` pri použití anglickej možnosti. Dve samostatné 15-sekundové požiadavky na ten istý úsek vrátili podstatne viac reči. Neupravené ukážky v Pythone a JavaScripte tiež vo svojich úplných výstupoch vynechali pasáže. Preskúmajte očakávanú dĺžku požiadavky a to, či toto správanie súvisí s variantom modelu alebo behovým prostredím. Toto je návrh; žiadny problém v nadradenom projekte nebol vytvorený.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->