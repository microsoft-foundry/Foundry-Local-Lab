# Zpráva o ověření: aktualizace SDK a obsahu

## Rozsah a shrnutí

Tato zpráva se týká workshopu Foundry Local v angličtině, ukázek a prostředků pro nasazení. Zaznamenává provedené kontroly a oblasti, které nebylo možné ověřit. Vygenerované překlady jsou vyloučeny.

- Aktualizovány ukázky SDK pro Python, JavaScript a C# a pokyny v angličtině; vygenerované překlady nebyly upravovány.
- V systému Windows x64 se podařilo spustit několik ukázek Pythonu s malým modelem v mezipaměti. Vyhodnocení s výchozím modelem dokončila obě pětibodové hodnoticí sady ve všech třech stopách; závěrečné odpovědi Pythonu a JavaScriptu s voláním nástrojů byly nepřesné, přestože volání nástrojů proběhla úspěšně.
- Regresní testy Pythonu a testy volání nástrojů JavaScriptu založené na mock objektech prošly. Všechny tři projekty C# prošly přísným sestavením po výběru Agent Framework 1.28.0 pro hlavní projekt. Izolovaná spuštění JavaScriptu ověřila SDK, volání nástrojů a omezenou pipeline Zava s modelem v mezipaměti.
- macOS, Windows ARM64/NPU, konverze vlastních modelů, úplné pokrytí výchozího modelu a kompletní pipeline uživatelského rozhraní Zava zůstávají neověřené.

## Testovací prostředí

Pozorovaná živá spuštění probíhala ve Windows x64 na procesoru Intel Core Ultra 9 285H, s Foundry Local CLI 0.14.0, Pythonem 3.13.14 a Python SDK 2.5.0. Python Agent Framework měl verzi `1.0.0b261106`, a OpenAI Python SDK mělo verzi 2.54.0. Manifest workshopu povoluje rozsah verzí; toto jsou verze skutečně testované.

Balíček wheel Python SDK 2.3.1, což je minimální verze uvedená v manifestu, deklaruje importy audia používané ukázkou Whisper. Tato statická kontrola nepotvrzuje, že ukázka běží s touto starší verzí.

Kontroly JavaScriptu používaly Node.js 24.24.0 a OpenAI JavaScript SDK 4.104.0. Při počátečních spuštěních se používalo Foundry Local JavaScript SDK 1.2.4. Pozdější kontroly pouze s využitím mezipaměti používaly SDK 2.5.0 s ONNX Runtime 1.32.0 a ONNX Runtime GenAI 0.20.0 obnovenými samostatně v dočasném úložišti relace. Kontroly sestavení C# používaly .NET SDK 10.0.405.

Při dřívějších živých testech chatu v Pythonu se přepsal alias modelu a mezipaměť v paměti, aby se použila varianta `qwen2.5-0.5b` CPU uložená v mezipaměti. V ukázkových souborech zůstávají výchozí zdokumentované aliasy. Úspěšné testy Whisper používaly `whisper-tiny`, nikoli výchozí variantu ukázky `whisper-medium`; pozdější pokusy s výchozím modelem jsou zaznamenány níže.

Živá spuštění C# používala místní kopii hlavního projektu v rámci relace se stejnými závislostmi jako projekt workshopu. Tato kopie používala modely `qwen2.5-0.5b` nebo `whisper-tiny` CPU uložené v mezipaměti, vynechávala stahování poskytovatelů provádění a při chybějícím modelu skončila chybou místo jeho stažení. Neověřují výchozí aliasy ani nezměněnou konfiguraci při spuštění.

V této kopii `dotnet run --no-build --project <copy> -- <command>` se úspěšně dokončilo pro `chat`, `rag`, `agent`, `multi`, `toolcall` a `whisper` (s `samples/audio/zava-customer-inquiry.wav` explicitně předaným). Příkaz `eval` se zastavil kvůli neplatnému JSON hodnotitele po šesti výsledcích. Úspěšné ukončení procesu nepotvrzuje kvalitu odpovědí.

Konzolová aplikace závěrečného projektu v C# byla také spuštěna v místní kopii v rámci relace s malým modelem z mezipaměti, s vypnutým stahováním a opakovanými pokusy a se zkrácenými výzvami a limity tokenů. Pipeline se dokončila, ale článek byl zkrácen a obsahoval nepřesná tvrzení. Kopie byla sestavena bez metadat SourceLink, protože se nacházela mimo repozitář Git; skutečný projekt už dříve úspěšně prošel přísným sestavením.

Živá spuštění JavaScriptu používala izolované kopie a místní kopii `qwen2.5-0.5b`. U závěrečného projektu kopie nahradily výchozí alias tímto modelem CPU, vyžadovaly model již uložený v mezipaměti, vypnuly stahování a opakované pokusy a zkrátily výzvy a limity tokenů. Webová kopie používala také dočasný port loopback. Omezená pipeline CLI se opakovala s SDK 2.5.0. Tato spuštění nepotvrzují chování výchozího modelu, úplnou smyčku zpětné vazby ani celkovou kvalitu odpovědí.

## Inventář

Inventář pokrývá sledované soubory v angličtině a uvádí cílené testy, nikoli komplexní pokrytí testy. Data posledních commitů se vztahují k této větvi. Vygenerované překlady a přeložené obrázky jsou vyloučeny.

| Cesta | Typ | Jazyk/runtime | Soubor závislostí | Testy | Poslední commit |
|---|---|---|---|---|---|
| `.gitignore` | Konfigurace | Různé | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentace | Markdown/text | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentace | Markdown/text | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentace | Markdown/text | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentace | Markdown/text | — | N/A | 2026-03-06 |
| `README.md` | Dokumentace | Markdown/text | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentace | Markdown/text | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/BasicChat.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/MultiAgent.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/Program.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Ne | 2026-03-11 |
| `csharp/RagPipeline.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/SingleAgent.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/ToolCalling.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Ukázka | .NET | `csharp/csharp.csproj` | Cílené | 2026-12-13 |
| `csharp/csharp.csproj` | Konfigurace | .NET | `csharp/csharp.csproj` | Ne | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Prostředek | Obrázek | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Prostředek | Obrázek | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Prostředek | Obrázek | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Prostředek | Obrázek | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Prostředek | Obrázek | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Prostředek | Obrázek | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Prostředek | Obrázek | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Prostředek | Obrázek | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Prostředek | Obrázek | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Ukázka | Node.js | `javascript/package.json` | Cílené | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Ukázka | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Ukázka | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Ukázka | Node.js | `javascript/package.json` | Cílené | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Ukázka | Node.js | `javascript/package.json` | Cílené | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Ukázka | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/foundry-local.mjs` | Ukázka | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `javascript/package.json` | Konfigurace | Node.js | `javascript/package.json` | Ne | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratoř | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratoř | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratoř | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Konfigurace | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Ukázka | Python | `python/requirements.txt` | Cílené | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Ukázka | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-rag.py` | Ukázka | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Ukázka | Python | `python/requirements.txt` | Cílené | 2026-12-13 |
| `python/foundry-local-whisper.py` | Ukázka | Python | `python/requirements.txt` | Cílené | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Ukázka | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/foundry-local.py` | Ukázka | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/requirements.txt` | Konfigurace | Python | `python/requirements.txt` | Ne | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Zdroj | Zvuk/dokumentace | Viz README k audionahrávkám | Ne | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skript | Python | Viz README k audionahrávkám | Cílené | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Zdroj | Zvuk/dokumentace | Viz README k audionahrávkám | Ne | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Zdroj | Zvuk/dokumentace | Viz README k audionahrávkám | Ne | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Zdroj | Zvuk/dokumentace | Viz README k audionahrávkám | Ne | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Zdroj | Zvuk/dokumentace | Viz README k audionahrávkám | Ne | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Zdroj | Zvuk/dokumentace | Viz README k audionahrávkám | Ne | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Zdroj | Zvuk/dokumentace | Viz README k audionahrávkám | Ne | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfigurace | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skript | PowerShell | — | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplikace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfigurace | Python | `zava-creative-writer-local/src/api/requirements.txt` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplikace | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfigurace | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplikace | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfigurace | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Cílené | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfigurace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Cílené | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplikace | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Ne | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Uživatelské rozhraní | Prohlížeč | — | Ne | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Uživatelské rozhraní | Prohlížeč | — | Ne | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Uživatelské rozhraní | Prohlížeč | — | Ne | 2026-03-11 |

Žádný `.github/` adresář, CI workflow repozitáře, konfigurace Dependabotu ani workflow CodeQL `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` ani `CONTRIBUTING.md` nebyly v checkoutu nalezeny. Nastavení repozitáře a bezpečnostní funkce na úrovni organizace nebyly ověřeny.

## Mapování lekcí na kód

| Část | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Cvičení CLI | Cvičení CLI | Cvičení CLI |
| 2–3: SDK a chat | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Jeden agent | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Více agentů | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Závěrečný projekt Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Vyhodnocení | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Vlastní modely | Příkazy lekcí a vložené příklady | Příkazy lekcí a vložené příklady | Příkazy lekcí a vložené příklady |
| 11: Volání nástrojů | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Webové uživatelské rozhraní | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Závěr | Souhrn | Souhrn | Souhrn |

Část 12 sdílí soubory v `zava-creative-writer-local/ui/`. Část 9 používá `samples/audio/`. Části 1, 10 a 13 nemají vyhrazený ukázkový soubor v každém jazyce. Namapované soubory existují; tato kontrola nepotvrzuje, že byl spuštěn každý úryvek kódu.

## Výsledky podle části a jazykové větve

| Část | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Byly ověřeny příkazy verze CLI, katalogu a informací o modelu ve Windows. Výchozí spuštění interaktivního modelu nebylo znovu ověřeno. | Stejné CLI. | Stejné CLI. |
| 2–3: SDK a chat | Správce SDK, načtení modelu, dynamicky zjištěný koncový bod a streamovaný chat fungovaly s uloženým modelem malé velikosti. | Kopie nativní chatovací ukázky SDK 2.5.0 spuštěná pouze s daty z mezipaměti streamovala odpověď. Výchozí alias nebyl v tomto běhu testován a odpověď obsahovala faktické chyby. | Výchozí chatovací ukázka se po nastavení poskytovatele úspěšně spustila. |
| 4: RAG | Ukázka se spustila s uloženým modelem malé velikosti. Kvalita výstupu nebyla systematicky hodnocena. | Omezená kopie SDK 2.5.0 se spustila s modelem z mezipaměti, ale zahrnula podrobnosti o instalaci, které v načteném kontextu nebyly. | Výchozí ukázka RAG se po nastavení poskytovatele spustila; kvalita ukotvení v kontextu nebyla systematicky hodnocena. |
| 5–6: Agenti | Ukázky jednoho agenta i více agentů se spustily s uloženým modelem malé velikosti. Byly pozorovány úplné a streamované odpovědi Agent Framework; dvoukolová relace si zapamatovala jméno uvedené v prvním kole. | Omezené kopie SDK 2.5.0 dokončily volání jednoho agenta i více agentů s modelem z mezipaměti; výstup více agentů byl zkrácen. | Výchozí ukázky jednoho agenta i více agentů se po nastavení poskytovatele dokončily; kvalita výstupu nebyla systematicky hodnocena. |
| 7: Závěrečný projekt Zava | Testy agentů s mock objekty pokrývají přijetí a dvě kola revizí. Celý živý proces přes API nebyl spuštěn. | Omezená kopie CLI s modelem z mezipaměti dokončila průzkum, vyhledání produktu, psaní a úpravy pomocí SDK 2.5.0. Výchozí nastavení a revize nebyly ověřeny. | Omezená konzolová kopie s modelem z mezipaměti dokončila proces. Článek byl zkrácen a obsahoval nepřesnosti; výchozí nastavení a revize zůstávají neověřené. |
| 8: Vyhodnocení | Výchozí model dokončil oba hodnoticí přehledy s pěti případy. Dřívější běh s modelem malé velikosti se zastavil po sedmi výsledcích kvůli neplatnému výstupu hodnotitele. | Výchozí model dokončil oba hodnoticí přehledy s pěti případy. Předchozí omezený běh s modelem malé velikosti se zastavil po jednom výsledku kvůli neplatnému výstupu hodnotitele. | Po úspěšném nastavení poskytovatele dokončil výchozí model oba hodnoticí přehledy s pěti případy. Předchozí běh s modelem z mezipaměti se zastavil po šesti výsledcích kvůli neplatnému výstupu hodnotitele. |
| 9: Whisper | Výchozí `whisper-medium` ukázka vrátila text pro všech šest souborů WAV s dělením na úseky, ale dlouhý přepis obsahoval vynechávky. Přesnost úplného přepisu nebyla posouzena. | Výchozí `whisper-medium` ukázka vrátila text pro všech šest souborů WAV s dělením na úseky, ale dlouhý přepis obsahoval vynechávky. Přesnost úplného přepisu nebyla posouzena. | Kopie vybraná pro CPU `whisper-medium` v níže uvedeném porovnání přepsala všech šest souborů. Výchozí varianta CUDA se načetla, ale přepis prvního souboru selhal, protože nebyly dostupné závislosti běhového prostředí. |
| 10: Vlastní modely | Převod, registrace a odvozování pomocí Qwen3 nebyly spuštěny. | Odvozování pomocí vlastního modelu nebylo spuštěno. | Odvozování pomocí vlastního modelu nebylo spuštěno. |
| 11: Volání nástrojů | Model z mezipaměti požádal o `get_weather`; jeho závěrečná odpověď nesprávně tvrdila, že došlo k chybě. | Testy založené na mock objektech pokrývají konverzaci s výsledkem nástroje i přímou odpověď. Běh SDK 2.5.0 s modelem z mezipaměti požádal o `get_weather`, ale jeho závěrečná odpověď nesprávně tvrdila, že došlo k chybě. | Ověřovací kopie požádala o `get_weather`, ale její závěrečná odpověď nesprávně tvrdila, že došlo k chybě. |
| 12: Webové uživatelské rozhraní | Výchozí běh FastAPI streamoval v Edge platné NDJSON a text autora, ale během deseti minut se nedostal k editoru. | Výchozí webový běh streamoval v Edge platné NDJSON a text autora, ale během deseti minut se nedostal k editoru. | Výchozí webový běh streamoval v Edge platné NDJSON a dospěl k revizi vyžádané editorem. Následující odpověď editora byla neplatná a uživatelské rozhraní zobrazilo chybu; všechny odznaky přesto zůstaly `done`. Úspěšné dokončení není ověřeno. |

Část 13 a zbývající nezměněný obsah workshopu nebyly součástí této cílené revize. Stav „nespuštěno“ neznamená úspěšný výsledek.

### Další kontroly s výchozím modelem

Tyto kontroly proběhly ve Windows x64 s povoleným stahováním modelů a poskytovatelů provádění. Výsledky na jiných platformách ani hardwaru tím nejsou potvrzeny.

| Oblast | Zjištěný výsledek |
|---|---|
| Chat a RAG v Pythonu | Zdokumentované `phi-3.5-mini` ukázky chatu a RAG vygenerovaly odpovědi. Přesměrovaný výstup chatu zpočátku selhával kvůli kódování konzole Windows; nastavení `PYTHONUTF8=1` umožnilo dokončení chatu. Kvalita odpovědí RAG nebyla systematicky hodnocena. |
| Volání nástrojů v Pythonu | Výchozí `qwen2.5-0.5b` ukázka požádala o nástroj pro počasí, ale poskytla nesprávnou závěrečnou odpověď. Kopie omezená na relaci, ve které se změnil pouze prompt, požádala o nástroj pro počet obyvatel a vrátila 8,8 milionu. Přesměrovaný výstup vyžadoval UTF-8. |
| Volání nástrojů v Pythonu / Qwen3 | Kopie pracující v paměti, které používaly `qwen3-0.6b` požádaly v příslušných promptech o nástroje pro počasí a počet obyvatel. Obě zpočátku vrátily prázdné závěrečné odpovědi. Následný běh s počasím a aktualizovanou ukázkou zobrazil výsledek nástroje a skončil s výslovnou chybou prázdné odpovědi. |
| Volání nástrojů v Pythonu / Phi-4-mini | Kopie v paměti vytvořená pomocí `phi-4-mini` stáhla a načetla model, ale jako přímou odpověď vrátila textový požadavek funkce JSON namísto strukturovaného volání nástroje. Nástroj nebyl spuštěn. |
| Agent Pythonu a FastAPI | Po počátečních chybách při přenosu katalogu selhalo spuštění s výchozím nastavením a bylo oznámeno, že vybraný model nebyl nalezen. To není důkaz, že aliasy neexistují. Pozdější opakovaný pokus FastAPI načetl výchozí model a v bezhlavém Edge zpřístupnil sdílené uživatelské rozhraní. Požadavek na článek vrátil HTTP 200 a 789 platných záznamů NDJSON včetně streamovaného textu autora; odznaky výzkumníka a marketingu dosáhly `done`, zatímco autor zůstal na `running` a editor na `waiting`. Požadavek nebyl dokončen do deseti minut, takže zpětnovazební smyčka hodnotitele nebyla ověřena. |
| Whisper v Pythonu | První výchozí `whisper-medium` běh selhal po chybách při přenosu katalogu. Pozdější opakovaný pokus s ochrannými kontrolami stáhl model, vrátil text pro všech šest souborů WAV a úspěšně skončil; nejdelší soubor byl rozdělen do devíti částí, ale ve výstupu chyběly podstatné pasáže. Úplná přesnost přepisu nebyla posouzena. |
| Vyhodnocení v Pythonu | Po zastavení prvního běhu kvůli nedostatku paměti dokončil opakovaný běh s ochrannými kontrolami a výchozím modelem `phi-3.5-mini` CPU obě hodnoticí tabulky s pěti případy. Celkové výchozí skóre bylo 0,95 a specializované 0,97; hodnoticí model udělil všem deseti odpovědím/5. Tato automatická skóre nedokládají kvalitu odpovědí. |
| Chat v JavaScriptu | Výchozí `phi-3.5-mini` model se stáhl a načetl, ale nativní generování selhalo při alokaci mezipaměti klíč-hodnota pro kontext modelu o 131 072 tokenech. Opakovaný pokus s nižším limitem výstupu vytvořil odpověď, ale byl zastaven dříve, než se potvrdilo jeho ukončení, protože souběžné kontroly téměř vyčerpaly dostupnou paměť. Další opakovaný pokus s ochrannými kontrolami byl zastaven, když volná paměť klesla pod bezpečnostní limit. Není ověřeno, že tento limit problém řeší. |
| Vyhodnocení v JavaScriptu | Výchozí `phi-3.5-mini` model dokončil obě hodnoticí tabulky s pěti případy. Celkové výchozí skóre bylo 0,95 a specializované 0,97; hodnoticí model udělil všem deseti odpovědím/5. Tato automatická skóre nedokládají kvalitu odpovědí. |
| Volání nástrojů v JavaScriptu | Výchozí `qwen2.5-0.5b` ukázka požádala o nástroj počasí a zobrazila jeho simulovaný výsledek, ale závěrečná odpověď chybně tvrdila, že došlo k chybě. |
| Volání nástrojů v JavaScriptu / Qwen3 | Izolovaná kopie, která měnila pouze alias na `qwen3-0.6b` požádala o nástroj počasí a zobrazila výsledek, poté skončila s novou explicitní chybou prázdné odpovědi. |
| Volání nástrojů v JavaScriptu / Phi-4-mini | Izolovaná kopie, která měnila pouze alias na `phi-4-mini` byla zastavena poté, co stahování modelu nebylo dokončeno do osmi minut. Volání nástrojů nebylo testováno. |
| Whisper v JavaScriptu | Výchozí ukázka používala `openai-whisper-medium-generic-cpu:4`, vrátila text pro všech šest souborů WAV a úspěšně skončila. Nejdelší nahrávka byla rozdělena do devíti částí; ve výstupu chyběly pasáže a úplná přesnost přepisu nebyla posouzena. |
| Web v JavaScriptu | Výchozí backend nejprve selhal po chybách při přenosu katalogu; opakovaný pokus načetl výchozí model CPU a v bezhlavém Edge zpřístupnil sdílené uživatelské rozhraní. Požadavek na článek vrátil HTTP 200 a 724 platných záznamů NDJSON včetně streamovaného textu autora; odznaky výzkumníka a marketingu dosáhly `done`, zatímco autor zůstal na `running` a editor na `waiting`. Požadavek nebyl dokončen do deseti minut, takže zpětnovazební smyčka hodnotitele nebyla ověřena. |
| C# chat, RAG a agenti | Počáteční nastavení chatu selhalo, když SDK po chybě při stahování poskytovatele CUDA vybralo model TensorRT RTX. Po úspěšném nastavení poskytovatele byly nezměněné příkazy `chat`, `rag`, `agent` a `multi` úspěšně dokončeny s `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kvalita výstupu nebyla systematicky hodnocena. |
| C# web | Při prvním běhu byla po selhání stahování poskytovatele CUDA vybrána varianta TensorRT RTX; načtení modelu selhalo, protože chyběla knihovna CUDA. Pozdější opakovaný pokus dokončil nastavení poskytovatele a v bezhlavém Edge zpřístupnil uživatelské rozhraní. Požadavek na článek vrátil HTTP 200 a 3 016 platných záznamů NDJSON. Editor požádal o úpravu, čímž se znovu spustil výzkum i psaní, ale další odpověď editoru byla neplatná a uživatelské rozhraní zobrazilo chybu, zatímco všechny čtyři odznaky zůstaly na `done`. |
| C# volání nástrojů | Při pozdějším běhu bylo nastavení poskytovatele pro provádění označeno jako úspěšné a výchozí `qwen2.5-0.5b` se stáhl, ale vybranou variantu OpenVINO NPU se nepodařilo načíst, protože nebyla dostupná experimentální funkce ONNX Runtime. K volání nástroje ani jeho závěrečné odpovědi nedošlo. |
| C# vyhodnocení | Po oznámení úspěšného nastavení poskytovatele pro provádění výchozí `phi-3.5-mini-instruct-trtrtx-gpu:2` model dokončil obě hodnoticí tabulky s pěti případy. Celkové výchozí skóre bylo 0,93 a specializované 0,94; hodnoticí model udělil všem deseti odpovědím/5. Tato automatická skóre nedokládají kvalitu odpovědí. |
| C# Whisper | Výchozí `whisper-medium` stahování a `openai-whisper-medium-cuda-gpu:3` načtení proběhlo po nastavení poskytovatele úspěšně. Přepis selhal u prvního souboru WAV: běhové prostředí oznámilo, že chybí `nvrtc64_120_0.dll` a došlo k chybě grafu cuDNN Flash Attention. |
| Kompilátor Part 10 | `onnxruntime-genai` verze 0.20.0 se nainstalovala, ale příkaz nápovědy kompilátoru selhal, protože chybělo `onnx_ir` . Instalace předpokladů kompilátoru z nakonfigurovaného zdroje balíčků narazila na časové limity TLS a nesoulad kontrolního součtu balíčku. Další opakovaný pokus opět selhal při kontrole integrity; tato kontrola nebyla obejita. Konfigurace modelu Hugging Face byla dostupná, ale převod, registrace mezipaměti ani inferenční běh nebyly provedeny. |

### Část 9: následná kontrola dlouhého zvuku

V původních bězích s výchozím nastavením vynechaly Python i JavaScript podstatné pasáže z `zava-full-project-walkthrough.wav` přestože vytiskly závěrečnou větu. V samostatné omezené kontrole SDK Pythonu 2.5.0 byla na úseku nahrávky dlouhém 30–60 sekund použita stejná varianta modelu `openai-whisper-medium-generic-cpu:4` a anglická volba. Výsledkem bylo pouze `the`. Rozdělení téhož intervalu na dva požadavky po 15 sekundách vrátilo mnohem více formulací obsažených v referenčním textu generátoru. Tento jediný úsek neurčil spolehlivou délku části.

Před následným během A/B stanovilo porovnání **podíl shodných slov v pořadí** jako délku nejdelší společné podposloupnosti tokenů slov tvořených malými písmeny ASCII a alfanumerickými znaky vydělenou počtem tokenů v referenčním textu v `samples/audio/generate_samples.py`. Ignoruje velikost písmen a interpunkci, ale nenormalizuje mluvená čísla ani názvy produktů; měří překryv slov, nikoli význam nebo faktickou přesnost. Změna na 15 sekund vyžadovala zlepšení alespoň o 0,05 v neváženém průměru šesti souborů v každé dokončené větvi, přičemž u žádného souboru nesmělo dojít ke zhoršení o více než 0,02. Jde o praktické orientační kontroly, nikoli statistické záruky.

Kopie vzorků pro Python, JavaScript a C vytvořené pro aktuální relaci# zpracovaly šest dodaných souborů WAV v systému Windows x64 se SDK 2.5.0, angličtinou a `openai-whisper-medium-generic-cpu:4`, jednou s 30sekundovými a jednou s 15sekundovými částmi. Kopie používaly mezipaměť modelu vytvořenou pro aktuální relaci; varianta C# výslovně vybrala variantu CPU a přeskočila stahování poskytovatelů. Dávka s 15sekundovými částmi ve variantě C dosáhla posledního souboru, než ji zastavila pětiminutová pojistka; tento soubor byl samostatně dokončen v nové relaci se stejným modelem a délkou částí. Zaokrouhlená skóre shody byla ve všech třech větvích totožná:

| Nahrávka | 30 sekund | 15 sekund |
|---|---:|---:|
| Dotaz zákazníka | 1.000 | 1.000 |
| Úplný průchod projektem | 0.717 | 0.752 |
| Recenze produktu | 0.926 | 0.543 |
| Plánování projektu | 0.876 | 0.570 |
| Hovor na podporu | 0.988 | 0.988 |
| Příprava workshopu | 0.940 | 0.933 |
| **Nevážený průměr** | **0.908** | **0.798** |

Kratší části zlepšily skóre dlouhého souboru, ale u dvou dalších ho výrazně snížily, takže předem stanovená kontrola nebyla splněna a vzorky nadále používají 30sekundové části. Jde o jednotlivé běhy pro každé nastavení na jediné variantě CPU, přičemž soubor C# byl spuštěn samostatně; výsledky nedokládají obecnou srovnatelnost, přesnost ani příčinu vynechaných pasáží. Porovnejte úplné přepisy s jejich nahrávkami.

### Část 8: opakované porovnání

V každé větvi proběhlo jedno další vyhodnocení s nezměněným výchozím modelem, postupně na stejném počítači se systémem Windows x64 a se stejnou datovou sadou, variantami promptů, verzemi SDK a variantami modelu jako v dokončených bězích výše. Python a JavaScript používaly `Phi-3.5-mini-instruct-generic-cpu:2`; C# používalo `phi-3.5-mini-instruct-trtrtx-gpu:2`. Všechny tři opakované běhy byly dokončeny.

Před opakovanými běhy tato kontrola stanovila praktické tolerance pro porovnání zobrazených zaokrouhlených skóre: absolutní rozdíl nejvýše 0,05 u celkových skóre, 0,10 u každého skóre pravidla a jeden bod u každého hodnoticího skóre na stupnici 1–5. Limit pro celkové skóre představuje kontrolu s tolerancí pěti procentních bodů; limit pro skóre pravidel připouští malou změnu diskrétního pokrytí klíčových slov a limit pro hodnocení připouští jeden ordinální stupeň. Jde o zvolené podmínky porovnání, nikoli statisticky stanovené meze nebo záruky kvality.

| Větev | Celkové výchozí skóre: první běh → opakovaný běh | Celkové specializované skóre: první běh → opakovaný běh | Porovnání jednotlivých případů |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Všech deset skóre pravidel, hodnoticích skóre, podílů klíčových slov a kontrol délky/a zakázaných výrazů zůstalo beze změny. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Všech deset skóre pravidel, hodnoticích skóre, podílů klíčových slov a kontrol délky/a zakázaných výrazů zůstalo beze změny. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Změnilo se sedm z deseti skóre pravidel; tři překročila toleranci 0,10 pro jednotlivý případ. Všech deset hodnoticích skóre zůstalo na hodnotě/5 a kontroly délky se nezměnily. Jedna kontrola zakázaných výrazů se změnila z neúspěšné na úspěšnou. |

U varianty C#se změnila tato skóre pravidel: výchozí případy 2: 0,87 → 1,00, 3: 0,93 → 0,87 a 4: 0,87 → 1,00; specializované případy 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 a 4: 0,67 → 0,93. Ke změně kontroly zakázaných výrazů došlo u specializovaného případu 4. Všechny změny celkového skóre zůstaly v rámci limitu 0,05; varianta C# přesto u jednotlivých případů překročila stanovený limit pro skóre pravidel, navzdory souhrnnému výsledku. Vzorky nestanovují celkový limit úspěšnosti pro jednotlivé případy.

Jde o pozorování ze dvou běhů v každé větvi, nikoli o důkaz obecné reprodukovatelnosti nebo faktické přesnosti. Totožná zobrazená skóre nedokládají, že odpovědi modelu byly totožné.

## Kontroly a omezení

| Kontrola | Výsledek |
|---|---|
| `python -m unittest discover -s python/tests -v` | Úspěšně prošlo patnáct cílených testů Pythonu, včetně výstupu s výsledkem nástroje a zpracování prázdné odpovědi, ošetření chyb generátoru zvuku, parsování hodnotitele, dělení dlouhých souborů WAV, úklidu streamu autora a formátování revizí orchestrátoru. |
| Regresní kontroly editoru projektu Capstone | Dva testy Pythonu, dva testy JavaScriptu a testovací přípravek C# pokrývají přijatá, upravená i chybně formátovaná rozhodnutí editoru. Testy Pythonu a JavaScriptu pokrývají také chybové události při úvodním běhu i revizích. Oba projekty Capstone v C# se sestavily s chybami považovanými za chyby sestavení. |
| Regresní kontroly dělení souborů WAV | Úspěšně prošlo devět nakonfigurovaných testů napříč větvemi, včetně hlaviček šesti dodaných souborů WAV, kanonických i doplněných částí, zachování dat PCM bajt po bajtu a odmítání chybného vstupu v JavaScriptu a C#. Samostatný běh JavaScriptu prošel čtyřmi testy a přeskočil pět testů napříč větvemi, protože nebyly nakonfigurovány testovací přípravky. |
| Kompilace Pythonu | Všech 20 sledovaných souborů Pythonu s anglickým zdrojovým textem se zkompilovalo při použití izolovaných krátkých výstupních cest. |
| Kontrola webové aplikace Pythonu | S klientem FastAPI pro testování a napodobenými agenty byly vráceny odpovídající soubory sdíleného uživatelského rozhraní a 30 platných záznamů NDJSON pro požadavek na článek se dvěma revizemi. Tím se netestoval živý model ani prohlížeč. |
| `node --test` u testů volání nástrojů a vyhodnocení | Pět testů úspěšně prošlo proti izolované instalaci SDK 2.5.0, včetně přidaného regresního testu prázdné odpovědi; odpovědi API byly simulované. |
| Kontroly závislostí JavaScriptu | Zkušební instalace obou manifestů JavaScriptu vyřešily závislost na SDK 2.5.0 a dodržely deklarovaná omezení závislostí. Dotazy na bezpečnostní upozornění pro oba vyřešené grafy závislostí nic nenahlásily; úplnost zdroje upozornění není známa. V repozitáři nebyly vytvořeny žádné soubory zámku závislostí. |
| `node --check` | Všech 18 souborů JavaScriptu úspěšně prošlo kontrolami syntaxe. Po obnovení odpovídající nativní části do zkušebního prostředí se úspěšně spustila izolovaná sonda SDK i vybrané běhy s modely v mezipaměti. |
| Kontrola webové aplikace JavaScriptu | Izolovaná kopie se spustila s `node --no-warnings server.mjs` a modelem v mezipaměti. Omezený `POST /api/article` vrátil 200 s událostmi pipeline a částečného textu autora. Po opravě cesty `GET /` a `GET /app.js` vrátily 200 a odpovídaly souborům sdíleného uživatelského rozhraní; požadavek POST nebyl zopakován. |
| `dotnet build -warnaserror` | Oba projekty Capstone se po aktualizaci závislostí sestavení úspěšně obnovily a sestavily. Hlavní projekt se obnovil a sestavil s Agent Framework 1.28.0 a OpenAI 2.15.0. Verze 1.29.0 byla vybrána jako nejnovější stabilní vydání, ale z nakonfigurovaného zdroje nebyla dostupná (`NU1102`); její chování za běhu nebylo ověřeno. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Příkaz při použití aktuálních zdrojů neohlásil žádné zranitelné balíčky. To však nedokazuje, že zdroje obsahují úplnou databázi bezpečnostních upozornění. |
| Sestavení kompatibility hlavního projektu | Kopie pro danou relaci sestavená s katalogem z části 2, konverzací z části 5 a ukázkami nadpisů z části 6 pomocí Agent Framework 1.28.0. Samostatný testovací program úspěšně prošel 12 případy analyzátoru hodnocení proti této kopii. |
| C# kontrola bez RID | Ve Windows x64 se kopie projektu pro danou relaci, ze které byla odebrána vlastnost `RuntimeIdentifier` , sestavila s chybami považovanými za varování. Poté spustila chat s modelem v mezipaměti pomocí SDK 2.5.0; ARM64 a macOS zůstávají neověřené. |
| Ruff | Ukázky Pythonu, testy, generátor zvuku a závěrečné API úspěšně prošly `ruff check` po vyřešení devíti zjištěných problémů. |
| Dokumentace | Kontrola místních odkazů v Markdownu a HTML, odkazů na obrázky a místních kotev nenalezla žádné chyby mezi 136 odkazy. Po opravě odkazu na platformu úspěšně odpovídalo 58 veřejných URL i jejich cílové kotvy. Devět místních ukázek, tři identifikátory jmenných prostorů XML a jedna URL služby balíčků byly vynechány. Kontrola nepokrývá všechny formáty odkazů v Markdownu ani nespouští všechny úryvky kódu. |
| Obrazové a zvukové soubory | Všech 18 sledovaných obrázků se podařilo analyzovat jako SVG nebo prošly kontrolami CRC PNG a datového proudu obrázku. Všech šest sledovaných souborů WAV mělo čitelné hlavičky. Testovací běh ve Windows vygeneroval šest souborů WAV pomocí pyttsx3 2.99; aktualizovaný skript samostatně vygeneroval a zkontroloval jeden krátký soubor WAV a při druhém spuštění jej správně přeskočil. |
| Mermaid CLI | Testovací instalace kořenového manifestu se zakázanými skripty vykreslila malý testovací diagram do SVG pomocí již nainstalovaného místního prohlížeče Edge. Úložiště neobsahuje sledované `.mmd` zdrojové soubory. |
| Vygenerované prostředky | V aktualizačních revizích nebyly zahrnuty žádné přeložené soubory, modelové prostředky ani vygenerovaný zvuk. |
| Validační skript NPU | `tests/validate-npu-workaround.tests.ps1` prošel simulovanými případy úspěchu a selhání ve Windows PowerShell i PowerShellu 7. Ve Windows x64 skončila skutečná předběžná kontrola na `NU1102` ještě před spuštěním ukázek; spuštění na NPU nebylo ověřeno. |

První nečleněný požadavek Python Whisper ořízl 34,9sekundovou nahrávku. Při použití segmentace se u 251,8sekundové nahrávky podařilo dosáhnout až k závěrečné větě. Všechny tři platformy vrátily text pro všech šest dodaných nahrávek pomocí validačních kopií, které používaly pouze mezipaměť. `whisper-tiny` To svědčí o lepším pokrytí, nikoli o úplném testu kvality přepisu nebo shody napříč jazyky. JavaScript a C# nyní vyhledávají bloky formátu RIFF a dat; Python používá standardní `wave` analyzátor.

U kontrol se šesti soubory byly použity příkazy `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` a `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopie používaly dodaný adresář WAV a model CPU uložený v mezipaměti a odmítaly stahování modelů; výchozí konfiguraci netestovaly. `whisper-medium` Úplné vyhledání testů JavaScriptu bylo zablokováno chybějícími závislostmi v checkoutu ve dvou dalších testech; cílené testy WAV a editoru prošly.

Ukázky vyhodnocování nyní přijímají samostatné skóre ve formátu JSON nebo skóre, které lze jednoznačně rozpoznat v textu mimo JSON, a hlásí, když chybí zdůvodnění. Jiné neplatné odpovědi hodnotitele běh zastaví, místo aby se vygenerovalo výchozí skóre. Prostudované laboratorní úlohy používají stávající strukturu workshopu a doplňují cílená vysvětlení a upozornění, ale úplný kontrolní seznam pro psaní výukových materiálů pro začátečníky – včetně postupných ukázek kódu a úvodů k oddílům – není uplatněn jednotně. Než bude možné tvrdit, že je plně dodržen styl, je třeba další pedagogické posouzení.

## Stav issue a pull requestů

Dotaz pouze pro čtení ze dne 2026-12-13 vrátil tři otevřená issue, žádné otevřené pull requesty a žádné issue uzavřené během předchozích 90 dnů. Všechna tři otevřená issue neměla štítky ani přiřazené osoby; issue #7 nebylo aktivní déle než 60 dní. Níže uvedená doporučení nepředstavují akce na GitHubu.

| Issue | Část / jazyk | Kategorie | Závažnost | Stav | Duplicitní / proti proudu | Doporučená akce |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Změna API | Vysoká | Potvrzeno u `origin/main`: nahlášená závislost a importy 0.x přetrvávají. V aktualizační větvi jsou ukázky převedeny na novou verzi. | — | Před rozhodnutím o uzavření zkontrolovat migraci. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalace / Windows ARM64 | Hardware / instalátor | Vysoká | Původní selhání instalace se na ARM64 nepodařilo reprodukovat. Nahlášený prostředek vydání vrátil při požadavku HEAD stav HTTP 200. | Související s #30; shoda příčiny nebyla potvrzena. | Před rozhodnutím požádat o aktuální výsledek instalace na ARM64. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalace / Windows x64 | Instalátor | Vysoká | Původní snímek obrazovky ukazuje chybu 404. Nahlášený prostředek vydání vrátil při požadavku HEAD stav HTTP 200; nová instalace nebyla vyzkoušena. | Související s #29; architektura se liší. | Před rozhodnutím požádat o aktuální výsledek instalace na x64. |

| PR | Název | Typ | CI | Konflikty | Riziko | Doporučená akce |
|---|---|---|---|---|---|---|
| — | Nebyly vráceny žádné otevřené pull requesty | — | — | — | — | Bez akce. |

Nebyly provedeny žádné změny štítků, komentářů, uzavření ani sloučení. Výše uvedený stav issue je pouze snímkem, nikoli úplnou reprodukcí.

## Zjištění k obsahu a validaci

| ID | Oblast | Zjištění | Kategorie | Závažnost | Rozhodnutí / důkazy | Propojené issue |
|---|---|---|---|---|---|---|
| C1 | Část 8 / všechny platformy | Výstup hodnotitele mohl způsobit pád Pythonu nebo nepozorovaně vytvořit výchozí skóre. | Nefunkční ukázka | Střední | Bylo opraveno zpracování a přidány cílené testy pro Python a JavaScript. Spuštění s výchozím modelem a jedno opakované spuštění dokončily obě hodnoticí sady ve všech třech platformách; dřívější spuštění s menším modelem skončila kvůli neplatnému výstupu hodnotitele. C# při opakování vykázalo odchylky mezi jednotlivými případy; širší reprodukovatelnost zůstává neověřená. | — |
| C2 | Část 10 | Odkazované úložiště receptů Olive vracelo chybu HTTP 404. | Nefunkční odkaz | Nízká | Odkaz byl nahrazen dostupnou dokumentací Olive; aktuální příručka Microsoft Learn stále odkazuje na nedostupné úložiště. Nahlášení problému projektu upstream je možné, ale zatím nebylo podáno. | — |
| C3 | Validační skript NPU | Skript používal natvrdo zadanou místní cestu k checkoutu a ověřoval historické výsledky zařízení, verze a spuštění. | Skript | Střední | Cesty a hlášení byly opraveny, byla přidána předběžná kontrola sestavení a ukazatele v protokolu byly označeny jako neprůkazné. Skutečné spuštění NPU je stále zablokováno. | — |
| C4 | C# / hlavní projekt | Agent Framework 1.29.0 nebyl dostupný z nakonfigurovaného zdroje balíčků. | Dostupnost závislosti | Vysoká | Byla zvolena stabilní verze 1.28.0; skutečný projekt obnovil závislosti a sestavil se a kopie s modelem uloženým v mezipaměti otestovala úplná volání i streamovací volání Agent Framework. Pozdější verze a spuštění s výchozím modelem zůstávají neověřené. | — |
| C5 | JavaScript / všechny ukázky a závěrečný projekt | Instalace SDK se zakázanými skripty neobsahovaly úplné nativní runtime komponenty. | Prostředí / Instalace SDK | Vysoká | Odpovídající nativní komponenty byly samostatně obnoveny v testovacím prostředí; spuštění SDK 2.5.0 a vybrané běhy s modelem uloženým v mezipaměti uspěly. Výchozí instalace a zbývající ukázky nejsou ověřeny. | — |
| C6 | Instalace / Windows | Byly nahlášeny chyby 404 u instalátorů pro ARM64 a x64. | Model / instalace runtime | Vysoká | Obě historické URL prostředků vrátily při požadavku HEAD stav HTTP 200; instalace balíčku a spuštění na ARM64 nebyly znovu testovány. | #29, #30 |
| C7 | Část 12 / JavaScript | Webový server namapoval sdílené uživatelské rozhraní do cesty pod `src` místo do kořenového adresáře závěrečného projektu, takže statické požadavky vracely chybu 404. | Nefunkční aplikace | Střední | Relativní cesta k uživatelskému rozhraní byla opravena; izolovaný server vrátil odpovídající soubory HTML a JavaScriptu. | — |
| C8 | Část 9 / generátor zvuku | Skript hlásil úspěšné dokončení, i když soubor WAV chyběl nebo byl prázdný. | Nefunkční skript | Střední | Při chybějícím nebo prázdném výstupu se nyní vyvolá chyba, při selhání se zastaví modul a byly přidány cílené testy. | — |
| C9 | Část 9 / JavaScript | Krátký přepis vrátil čitelný text, ale neuváděl délku zvuku při použití SDK 1.2.4 a 2.5.0. | SDK / chování API | Nízká | Před zvážením nahlášení problému projektu upstream porovnat metadata délky s aktuální specifikací SDK. | — |
| C10 | Části 7 a 12 / Python | Oznámení o revizi byla n-tice a konečná pole vyhodnocení postrádala ukončovací znaky řádků, což narušovalo rámování NDJSON; chyběly také události dokončení poslední revize. | Nefunkční aplikace | Střední | Rámování a závěrečné stavové události byly opraveny; cílené testy pokrývají přijetí, dvě revize a simulovanou odpověď HTTP. Živý běh streamoval platné NDJSON, ale během deseti minut nedospěl k editoru. | — |
| C11 | Části 7 a 12 / všechny platformy | Neplatný výstup editoru byl považován za přijetí, takže mohl být neschválený článek označen jako schválený. | Nefunkční aplikace | Vysoká | V Pythonu, JavaScriptu a obou aplikacích C se nyní odmítají neplatná nebo nerozpoznaná rozhodnutí# ; webové backendy vracejí chybu. Cílené offline testy pokrývají každou platformu. | — |
| C12 | Část 9 / JavaScript a C# | Segmentační funkce předpokládaly hlavičku WAV o délce 44 bajtů, ale ve všech šesti dodaných nahrávkách začínají zvuková data na bajtu 46. | Nefunkční ukázka | Střední | Analyzují se bloky RIFF a zachovávají se snímky PCM; meziplatformní testy porovnávají data segmentů bajt po bajtu a validační kopie s modelem uloženým v mezipaměti přepsaly všech šest souborů. | — |
| C13 | Nativní chat JavaScriptu | Výchozí `phi-3.5-mini` generování nedokázalo ve Windows x64 alokovat mezipaměť kontextu. | SDK / chování modelu | Vysoká | Byly přidány pokyny k řešení potíží; nižší limit výstupu nepotvrdil bezpečné dokončené spuštění s výchozím nastavením. Před nahlášením problému upstream reprodukovat a prošetřit alokaci kontextu. | — |
| C14 | C# / poskytovatelé spouštění | Výběr poskytovatele a modelu vedl k chybám inference. | SDK / výběr poskytovatele | Vysoká | Výchozí chat a spuštění webové aplikace nejprve selhaly po chybě při nastavení poskytovatele CUDA a výběru modelu TensorRT RTX; pozdější běh vyhodnocení uspěl po nastavení poskytovatele. Varianta volání nástrojů s OpenVINO NPU selhala kvůli nedostupné funkci experimentálního runtime. Výchozí CUDA Whisper selhal při inferenci s chybějícím NVRTC a chybou cuDNN. Izolované stažení varianty CPU selhalo ve všech osmi kandidátních oblastech, takže nebyla přidána žádná záložní možnost. | — |
| C15 | Část 11 / všechny platformy | Laboratorní úloha instruovala účastníky, aby porovnali odpověď s výsledky nástrojů, ale ukázky vrácené výsledky nezobrazovaly. | Výstup ukázky | Střední | Ve všech třech platformách se před závěrečnou odpovědí tiskne každý simulovaný výsledek nástroje. Regresní testy výstupu Pythonu a JavaScriptu prošly, výchozí běh Pythonu výsledek zobrazil a C# prošlo přísnou kontrolou sestavení; živý výstup C# zůstává neověřený. | — |
| C16 | Část 11 / všechny platformy | Model může po volání nástroje vrátit prázdný text odpovědi, přesto ukázky hlásily úspěšné dokončení procesu nebo nezobrazily žádnou užitečnou odpověď. | Zpracování chyb v ukázce | Střední | Prázdné přímé odpovědi i prázdné odpovědi po použití nástroje se nyní hlásí jako chyby. Cílené testy Pythonu a JavaScriptu pokrývají obě cesty a živé kontroly Qwen3 ověřily chybu po použití nástroje v obou platformách. C# prošlo přísnou kontrolou sestavení, ale jeho živá cesta odpovědi zůstává neověřená. | — |
| C17 | Část 12 / sdílené uživatelské rozhraní | Po selhání editoru během# revize zobrazovalo uživatelské rozhraní chybu, ale všechny čtyři odznaky agentů stále ukazovaly `done`. | Hlášení stavu | Střední | Při revizi byly ve všech platformách přidány události zahájení práce výzkumníka a v postupech revize pro C# a JavaScript události zahájení práce editoru. Deterministický stream JavaScriptu, který provedl revizi a následně vyvolal chybu, zobrazil v Edge chybu a ponechal odznak editoru ve stavu `running`, nikoli `error`. Zpracování chybového stavu ve sdíleném uživatelském rozhraní a úspěšný regresní test v prohlížeči ještě nejsou dokončeny. | — |
| C18 | Část 9 / dlouhý zvuk | Výchozí přepisy v Pythonu a JavaScriptu vynechávaly podstatné pasáže, přestože dosáhly závěrečné věty. | Model / chování SDK | Vysoká | Porovnání šesti souborů na třech platformách s procesorem CPU ukázalo, že 15sekundové segmenty zlepšily skóre u jednoho dlouhého souboru, ale výrazně ho snížily u dvou dalších. Zachovaly se 30sekundové segmenty a doplnily pokyny pro účastníky; příčina, spolehlivá strategie segmentace i širší shoda zůstávají neověřené. | — |

Historická známá issue 1–3 a 5 odkazují na hlášení upstream uzavřená jako dokončená; jejich uzavření nedokazuje, že bylo aktuální SDK ověřeno na hardwaru Snapdragon. Aktuální balíček SDK 2.5.0 obsahuje `net8.0`, `net9.0` a `netstandard2.0` sestavení. Problém Whisperu v JavaScriptu zůstává neověřený a není potvrzen odkaz na odpovídající issue.

## Bezpečnostní kontrola

Byla provedena soukromá, cílená kontrola aktualizace a příslušných hranic úložiště. Nebyl zjištěn problém specifický pro aktualizaci, který by bylo možné zneužít. Regulární výraz prohledávající opravy revizí ve větvi nenašel žádnou shodu s testovanými vzory soukromých klíčů, tokenů a připojovacích řetězců; binární obsah a nerozpoznané formáty tajných údajů nebyly pokryty. Dřívější kontrola historie zahrnovala 1 654 textových objektů, ale vynechala 611 binárních objektů a dva objekty větší než 2 MiB. Ani jedna kontrola nenahrazuje specializované skenování celé historie kvůli tajným údajům.

Dotazy do databáze GitHub Advisory Database pokryly 359 různých verzí z místního validačního prostředí Pythonu a grafů závislostí npm a NuGet uložených v mezipaměti. Výsledky jsou soukromě uchovány k posouzení správci. Jde o snímky vyřešených verzí, nikoli o audit všech verzí povolených manifesty nebo všech závislostí specifických pro danou platformu. Nastavení zabezpečení úložiště nebylo možné zjistit.

## Reference

- [Referenční příručka Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Průvodce migrací Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Pokyny k nativnímu zvuku Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Průvodce kompilací vlastních modelů Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Tvůrce modelů ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Doporučené další kroky

1. Ověřte hlavní C# výchozí modely projektu a po prostudování poznámek k vydání zvažte novější verze Agent Framework.
2. Spusťte každý ukázkový příklad s výchozím modelem a všechny backendy Zava ve Windows i macOS, včetně streamování, revizí, vyhodnocování, přepisu a kvality výsledků volání nástrojů. Zaznamenejte variantu modelu a hardware.
3. Ověřte celý postup převodu a registrace Qwen3, nebo jej nahraďte ověřeným aktuálním postupem.
4. Znovu prověřte historické známé problémy na příslušném hardwaru. Než budete tvrdit, že bylo ověřeno celé úložiště, dokončete samostatné pracovní postupy pro problém, pull request a soukromé zabezpečení.
5. Přidejte pracovní postup pull requestů bez závislosti na modelu pro Windows a macOS, který obnoví závislosti, zkompiluje a zkontroluje Python, spustí cílené testy Pythonu a JavaScriptu, ověří syntaxi JavaScriptu a sestaví všechny tři projekty C# projekty# ověřovací test.

## Seznam úkolů správce úložiště

- **Pull requesty:** V dřívějším snímku nebyly nalezeny žádné otevřené pull requesty. Aktualizace je nyní otevřena jako #31; před sloučením zkontrolujte uvedené nedostatky v ověření.
- **Problémy:** Požádejte oznamovatele problémů #29 a #30, aby znovu vyzkoušeli příslušné instalace. Před rozhodnutím o uzavření zkontrolujte migraci #7. Bez potvrzení správce úložiště se nenavrhuje žádné uzavření ani sloučení.
- **Upstream:** Průvodce vlastními modely na webu Microsoft Learn odkazuje na nedostupné úložiště receptů Olive. Po potvrzení vhodného kanálu nahlaste tento dokumentační odkaz upstreamu; žádný upstreamový problém nebyl založen.
- **Stav komunity a zabezpečení:** Zvažte standardní pokyny Microsoftu pro `SECURITY.md` a příspěvky do projektu/a podporu. Nastavení zabezpečení úložiště nebylo ověřeno. Správce by měl ověřit a případně povolit upozornění a aktualizace zabezpečení Dependabot, skenování tajných údajů s ochranou při odesílání a CodeQL.
- **Tajné údaje:** Nebyl k dispozici specializovaný sken celé historie, takže nelze vyvodit žádný závěr ohledně rotace.
- **Běhová prostředí a modely:** Dokončete běhy s výchozími modely, zejména případy nativní alokace v JavaScriptu a výběru poskytovatele C# ; běhy v macOS a na NPU zůstávají neověřené. Novější verze Agent Framework posuzujte samostatně.

### Návrhy upstreamových hlášení

Následující kandidátní hlášení upstreamu jsou pouze návrhy. Před jejich podáním ověřte správné úložiště a zopakujte dané chování.

**Alokace kontextu v nativním JavaScriptu**

> **Název:** Nativní chat Phi-3.5 ve výchozím nastavení zkouší alokovat velkou mezipaměť kontextu
>
> Ve Windows x64 načetl JavaScriptové SDK Foundry Local 2.5.0 `Phi-3.5-mini-instruct-generic-cpu:2`, ale `ChatSession.processStreamingRequest()` se nepodařilo alokovat mezipaměť klíč-hodnota pro kontext o 131 072 tokenech. Limit výstupu nevedl k ověřenému dokončení běhu. Upřesněte prosím, jak omezit alokaci nativního kontextu a zda se očekává nahlášená délka kontextu modelu.

**C# výběr modelu s ohledem na poskytovatele**

> **Název:** Po selhání nastavení poskytovatele CUDA byla vybrána varianta TensorRT RTX
>
> Ve Windows x64 s Foundry Local C# SDK 2.5.0 se nepodařilo stáhnout poskytovatele CUDA, zatímco ostatní poskytovatelé se zaregistrovali. Výchozí vyhledávání `phi-3.5-mini` vybralo variantu TensorRT RTX, jejíž načtení následně selhalo, protože chyběl `onnxruntime-genai-cuda.dll` . Upřesněte prosím, jak mají aplikace po částečném nastavení poskytovatelů zvolit použitelnou variantu.

**Odkaz v dokumentaci k vlastním modelům**

> **Název:** Průvodce kompilací vlastních modelů odkazuje na nedostupné recepty Olive
>
> Průvodce kompilací vlastních modelů Foundry Local odkazuje na úložiště receptů Olive, které při kontrole vracelo chybu HTTP 404. Potvrďte prosím aktuální umístění receptů a aktualizujte odkaz. Workshop dočasně odkazuje na dokumentaci Olive.

**Metadata délky zvuku v JavaScriptu**

> **Název:** Upřesněte metadata délky vracená nativním přepisem zvuku
>
> Při kontrole pouze z mezipaměti ve Windows x64 s JavaScriptovým SDK Foundry Local 2.5.0 a `whisper-tiny`vrátil krátký soubor WAV text přepisu, ale nebyla zaznamenána délka zvuku. Potvrďte prosím, zda se metadata délky očekávají, a pokud ano, popište, jak je získat. Před podáním hlášení zopakujte test s aktuálním SDK.

**Vynechávání částí dlouhého zvuku ve Whisperu**

> **Název:** Whisper medium může vynechat většinu 30sekundového zvukového požadavku
>
> Ve Windows x64 s Python SDK 2.5.0 a `openai-whisper-medium-generic-cpu:4`vrátila část workshopu v intervalu 30–60 sekund `zava-full-project-walkthrough.wav` pouze `the` při použití možnosti angličtiny. Dva samostatné 15sekundové požadavky na stejný interval vrátily podstatně více řeči. Nezměněné ukázkové příklady v Pythonu i JavaScriptu také vynechaly pasáže v úplných výstupech. Prošetřete prosím očekávanou délku požadavku a to, zda toto chování souvisí s konkrétní variantou modelu nebo běhovým prostředím. Jde o návrh; žádný upstreamový problém nebyl založen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->