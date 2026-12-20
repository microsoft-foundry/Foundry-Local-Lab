# Záznam zmien — Foundry Local Workshop

Všetky významné zmeny v tomto workshope sú zdokumentované nižšie.

---

## Nevydané — aktualizácia SDK a workshopu

### Zmenené
- Migrovali sa ukážky pre Python, JavaScript a C# a backendy Zava na aktuálne rozhrania API Foundry Local SDK vrátane konektora Python Agent Framework a natívnych zvukových relácií.
- Aktualizovali sa predpoklady workshopu na Python 3.11–3.14, Node.js 22+ a .NET 10 a zosúladili sa požiadavky na verzie JavaScriptových balíkov.
- Aktualizovali sa anglické laboratórne príručky a súbor README podľa aktuálnych príkazov CLI, zisťovania schopností modelov, životného cyklu SDK a registrácie vlastných modelov.
- Spresnilo sa, ktoré historické známe problémy ešte treba overiť s aktuálnymi verziami SDK a hardvérom.
- Pridaná správa o validácii a obnovené vedené cvičenia pre SDK a agentov.
- Validačný skript pre NPU sa upravil tak, aby nezávisel od konkrétnej kópie zdrojového kódu ani opisu hardvéru.
- Pre hlavný projekt C# sa vybrala verzia Agent Framework 1.28.0 a verzia sa uviedla v laboratórnej úlohe pre jedného agenta.
- JavaScript SDK sa aktualizovalo na verziu 2.5.0 a na chat aj prepis sa použili natívne relácie.

### Opravené
- Vo všetkých ukážkach vyhodnocovania sa teraz neočakávané odpovede hodnotiteľa spracúvajú jednotne bez vymýšľania predvolených skóre.
- Nefunkčný odkaz na recepty Olive sa nahradil funkčným odkazom na dokumentáciu Olive.
- Opravil sa odkaz na zdieľané používateľské rozhranie Zava vo webovom serveri JavaScript.
- Aktualizoval sa odkaz na informácie o platforme po zmene kotvy v nadradenom projekte.
- Ignorujú sa novovytvorené ukážkové súbory WAV a varianty lokálnych súborov prostredia.
- Chýbajúce alebo prázdne vygenerované zvukové súbory sa teraz hlásia ako chyby a existujúce súbory sa počítajú samostatne.
- Opravili sa zistenia nástroja lint v ukážkach Pythonu a záverečnom projekte.
- Udalosti revízie a záverečného vyhodnotenia v záverečnom projekte Pythonu sa správne zapisujú vo formáte NDJSON.
- Neplatné rozhodnutia editora záverečného projektu sa teraz odmietajú namiesto toho, aby sa považovali za schválenie.
- Zachováva sa zvuk PCM zo súborov WAV s rozšírenými alebo dodatočnými blokmi RIFF v ukážkach JavaScriptu a C# na prepis.
- Opravil sa poradový diel, trvania a pokyny na generovanie v príručke k ukážkovému zvuku.

---

## 2026-03-11 — Časti 12 a 13, webové používateľské rozhranie, prepis Whisper, oprava WinML/QNN a validácia

### Pridané
- **Časť 12: Vytvorenie webového používateľského rozhrania pre Zava Creative Writer** — nová laboratórna príručka (`labs/part12-zava-ui.md`) s cvičeniami zameranými na streamovanie NDJSON, prehliadač `ReadableStream`a živé odznaky stavu agenta a streamovanie textu článku v reálnom čase
- **Časť 13: Workshop je dokončený** — nová súhrnná laboratórna úloha (`labs/part13-workshop-complete.md`) so zhrnutím všetkých 12 častí, ďalšími nápadmi a odkazmi na zdroje
- **Používateľské rozhranie Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — zdieľané rozhranie HTML/CSS/JS v prehliadači, ktoré využívajú všetky tri backendy
- **HTTP server JavaScriptu:** `zava-creative-writer-local/src/javascript/server.mjs` — nový HTTP server v štýle Express, ktorý obaľuje orchestrátor a sprístupňuje ho cez prehliadač
- **Backend ASP.NET Core v C# ASP.NET Core backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` a `ZavaCreativeWriterWeb.csproj` — nový projekt minimálneho rozhrania API, ktorý poskytuje používateľské rozhranie a streamuje NDJSON
- **Generátor zvukových ukážok:** `samples/audio/generate_samples.py` — offline skript TTS využívajúci `pyttsx3` na generovanie súborov WAV s motívom Zava pre časť 9
- **Zvuková ukážka:** `samples/audio/zava-full-project-walkthrough.wav` — nová dlhšia zvuková ukážka na testovanie prepisu
- **Validačný skript:** `validate-npu-workaround.ps1` — automatizovaný skript PowerShell na overenie riešenia pre NPU/QNN vo všetkých ukážkach C# Mermaid diagramy SVG
- **Diagramy Mermaid SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Podpora WinML naprieč platformami:** Všetky tri súbory C# `.csproj` súbory (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) teraz používajú podmienené TFM a vzájomne sa vylučujúce odkazy na balíky na zaistenie podpory naprieč platformami. V systéme Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (nadmnožina, ktorá obsahuje doplnok QNN EP). V systémoch mimo Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (základné SDK). Natvrdo zadané `win-arm64` RID v projektoch Zava sa nahradilo automatickým zisťovaním. Riešenie závislosti prostredníctvom prechodnej závislosti vylučuje natívne prostriedky z `Microsoft.ML.OnnxRuntime.Gpu.Linux` ktoré obsahuje nefunkčný odkaz win-arm64. Predchádzajúce riešenie NPU s try/catch sa odstránilo zo všetkých 7 súborov C# súborov.

### Zmenené
- **Časť 9 (Whisper):** Výrazne prepracované — JavaScript teraz používa vstavané rozhranie SDK `AudioClient` (`model.createAudioClient()`) namiesto manuálneho odvodzovania pomocou ONNX Runtime; aktualizovali sa opisy architektúry, porovnávacie tabuľky a diagramy postupov tak, aby odrážali prístup JS/C# `AudioClient` v porovnaní s prístupom Pythonu využívajúcim ONNX Runtime
- **Časť 11:** Aktualizovali sa navigačné odkazy (teraz smeruje na časť 12); pridané vykreslené diagramy SVG pre tok volania nástrojov a sekvenciu
- **Časť 10:** Navigácia sa aktualizovala tak, aby viedla cez časť 12 namiesto ukončenia workshopu
- **Whisper v Pythone (`foundry-local-whisper.py`):** Rozšírené o ďalšie zvukové ukážky a lepšie spracovanie chýb
- **Whisper v JavaScripte (`foundry-local-whisper.mjs`):** Prepracované na používanie `model.createAudioClient()` s `audioClient.transcribe()` namiesto manuálnych relácií ONNX Runtime
- **FastAPI v Pythone (`zava-creative-writer-local/src/api/main.py`):** Aktualizované tak, aby popri rozhraní API poskytovalo aj statické súbory používateľského rozhrania
- **Konzola Zava v C# konzola (`zava-creative-writer-local/src/csharp/Program.cs`):** Odstránilo sa riešenie pre NPU (teraz ho zabezpečuje balík WinML)
- **README.md:** Pridaná časť 12 s tabuľkami ukážok kódu a doplneniami backendov; pridaná časť 13; aktualizované ciele vzdelávania a štruktúra projektu
- **KNOWN-ISSUES.md:** Odstránený vyriešený problém #7 (C# Variant modelu SDK pre NPU — teraz ho zabezpečuje balík WinML). Zostávajúce problémy boli prečíslované na #1–#6. Aktualizované informácie o prostredí s .NET SDK 10.0.104
- **AGENTS.md:** Aktualizovaný strom štruktúry projektu o nové `zava-creative-writer-local` záznamy (`ui/`, `csharp-web/`, `server.mjs`); aktualizované kľúčové balíky C# laboratórne úlohy
- **laboratórne úlohy/part2-foundry-local-sdk.md:** Aktualizovaná `.csproj` ukážka znázorňujúca úplný vzor naprieč platformami s podmieneným TFM, vzájomne sa vylučujúcimi odkazmi na balíky a vysvetľujúcou poznámkou

### Overené
- Všetky tri projekty C# projekty (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) sa úspešne zostavia v systéme Windows ARM64
- Ukážka chatu (`dotnet run chat`): model sa načíta ako `phi-3.5-mini-instruct-qnn-npu:1` prostredníctvom WinML/QNN — variant pre NPU sa načíta priamo bez záložného použitia CPU
- Ukážka agenta (`dotnet run agent`): funguje od začiatku do konca pri viacnásobnej konverzácii, s ukončovacím kódom 0
- Foundry Local CLI v0.8.117 a SDK v0.9.0 v .NET SDK 9.0.312

---

## 2026-03-11 — Opravy kódu, čistenie modelov, diagramy Mermaid a validácia

### Opravené
- **Všetkých 21 ukážok kódu (7 v Pythone, 7 v JavaScripte, 7 v C#):** Pridané `model.unload()` / `unload_model()` / `model.UnloadAsync()` čistenie pri ukončení na odstránenie upozornení na únik pamäte OGA (Známy problém #4)
- **csharp/WhisperTranscription.cs:** Krehká relatívna cesta `AppContext.BaseDirectory` sa nahradila cestou `FindSamplesDirectory()` ktorá prehľadáva nadradené adresáre a vyhľadáva `samples/audio` spoľahlivo (Známy problém #7)
- **csharp/csharp.csproj:** Natvrdo zadaná hodnota `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` sa nahradila automatickým zisťovaním so záložným riešením pomocou `$(NETCoreSdkRuntimeIdentifier)` aby `dotnet run` fungovalo na akejkoľvek platforme bez príznaku `-r` príznak ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Zmenené
- **Časť 8:** Diagram iteračného cyklu riadeného vyhodnocovaním sa zmenil z ASCII rámčeka na vykreslený obrázok SVG
- **Časť 10:** Diagram kompilácie sa zmenil z ASCII šípok na vykreslený obrázok SVG
- **Časť 11:** Diagramy toku volania nástrojov a sekvencie sa zmenili na vykreslené obrázky SVG
- **Časť 10:** Sekcia „Workshop je dokončený!“ sa presunula do časti 11 (záverečnej laboratórnej úlohy); nahradila sa odkazom „Ďalšie kroky“
- **KNOWN-ISSUES.md:** Všetky problémy sa znova overili v porovnaní s CLI v0.8.117. Odstránené vyriešené problémy: Únik pamäte OGA (pridané čistenie), cesta Whisper (FindSamplesDirectory), dlhodobé odvodzovanie s HTTP 500 (sa nepodarilo reprodukovať, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice obmedzenia (teraz funguje s `"required"` a konkrétnym cielením funkcií na qwen2.5-0.5b). Problém s Whisper v JS bol aktualizovaný — všetky súbory teraz vracajú prázdny/binárny výstup (regresia z v0.9.x, závažnosť zvýšená na úroveň Major). Aktualizované #4 súbory C# RID s riešením prostredníctvom automatického zisťovania a [#497](https://github.com/microsoft/Foundry-Local/issues/497) odkaz. Zostáva 7 otvorených problémov.
- **javascript/foundry-local-whisper.mjs:** Opravil sa názov premennej čistenia (`whisperModel` → `model`)

### Overené
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — úspešne sa spustí s čistením
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — úspešne sa spustí s čistením
- C#: `dotnet build` sa úspešne zostaví bez upozornení a chýb (cieľ net9.0)
- Všetkých 7 súborov Pythonu prejde `py_compile` kontrolou syntaxe
- Všetkých 7 súborov JavaScriptu prejde `node --check` overením syntaxe

---

## 2026-03-10 — Časť 11: Volanie nástrojov, rozšírenie API SDK a pokrytie modelov

### Pridané
- **Časť 11: Volanie nástrojov s lokálnymi modelmi** — nová laboratórna príručka (`labs/part11-tool-calling.md`) s 8 cvičeniami zameranými na schémy nástrojov, viacnásobné volania, viacero volaní nástrojov, vlastné nástroje, volanie nástrojov ChatClient a `tool_choice`
- **ukážka v Pythone:** `python/foundry-local-tool-calling.py` — volanie nástrojov s `get_weather`/`get_population` nástrojmi pomocou OpenAI SDK
- **ukážka v JavaScripte:** `javascript/foundry-local-tool-calling.mjs` — volanie nástrojov pomocou natívneho rozhrania SDK `ChatClient` (`model.createChatClient()`)
- **ukážka v C# ukážka:** `csharp/ToolCalling.cs` — volanie nástrojov pomocou `ChatTool.CreateFunctionTool()` s OpenAI C# SDK
- **Časť 2, cvičenie 7:** Natívne `ChatClient` — `model.createChatClient()` (JS) a `model.GetChatClientAsync()` (C#) ako alternatívy k OpenAI SDK
- **Časť 2, cvičenie 8:** Varianty modelov a výber hardvéru — `selectVariant()`, `variants`, tabuľka variantov pre NPU (7 modelov)
- **Časť 2, cvičenie 9:** Aktualizácie modelov a katalógu — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Časť 2, cvičenie 10:** Modely uvažovania — `phi-4-mini-reasoning` s `<think>` príkladmi analýzy značiek
- **Časť 3, cvičenie 4:** `createChatClient` ako alternatíva k OpenAI SDK, s dokumentáciou vzoru spätného volania na streamovanie
- **AGENTS.md:** Pridané konvencie kódovania pre volanie nástrojov, ChatClient a modely uvažovania

### Zmenené
- **Časť 1:** Rozšírený katalóg modelov — pridané phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Časť 2:** Rozšírené referenčné tabuľky API — pridané `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Časť 2:** Cvičenia 7–9 boli prečíslované na 10–13, aby sa uvoľnilo miesto pre nové cvičenia
- **Časť 3:** Aktualizovaná tabuľka kľúčových poznatkov, ktorá teraz zahŕňa natívny ChatClient
- **README.md:** Pridaná časť 11 s tabuľkou ukážok kódu; pridaný cieľ vzdelávania #11; aktualizovaný strom štruktúry projektu
- **csharp/Program.cs:** Pridaný prípad `toolcall` do smerovača CLI a aktualizovaný text pomocníka

---

## 2026-03-09 — Aktualizácia SDK v0.9.0, britská angličtina a validačná kontrola

### Zmenené
- **Všetky ukážky kódu (Python, JavaScript, C#):** Aktualizované na API Foundry Local SDK v0.9.0 — opravené `await catalog.getModel()` (chýbalo `await`), aktualizované `FoundryLocalManager` vzory init, opravené zisťovanie koncového bodu
- **Všetky laboratórne príručky (Časti 1–10):** Prevedené do britskej angličtiny (colour, catalogue, optimised atď.)
- **Všetky laboratórne príručky:** Aktualizované príklady kódu SDK tak, aby zodpovedali rozhraniu API verzie v0.9.0
- **Všetky laboratórne príručky:** Aktualizované tabuľky referenčného rozhrania API a bloky kódu cvičení
- **Kritická oprava JavaScriptu:** Pridaný chýbajúci `await` v `catalog.getModel()` — vracal `Promise` objekt `Model` namiesto objektu, čo spôsobovalo tiché zlyhania v nadväzujúcich častiach

### Overené
- Všetky ukážky v jazyku Python sa úspešne spúšťajú so službou Foundry Local
- Všetky ukážky v jazyku JavaScript sa úspešne spúšťajú (Node.js 18+)
- C# projekt sa zostaví a spustí v prostredí .NET 9.0 (dopredná kompatibilita zo zostavenia SDK pre net8.0)
- V rámci workshopu bolo upravených a overených 29 súborov

---

## Register súborov

| Súbor | Posledná aktualizácia | Popis |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Rozšírený katalóg modelov |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nové cvičenia 7 – 10, rozšírené tabuľky rozhrania API |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nové cvičenie 4 (ChatClient), aktualizované závery |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagram Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagram Mermaid, časť Workshop Complete presunutá do časti 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nové laboratórne cvičenie, diagramy Mermaid, sekcia Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nová ukážka volania nástrojov |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nová ukážka volania nástrojov |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nová ukážka volania nástrojov |
| `csharp/Program.cs` | 2026-03-10 | Pridaný `toolcall` príkaz CLI |
| `README.md` | 2026-03-10 | Časť 11, štruktúra projektu |
| `AGENTS.md` | 2026-03-10 | Konvencie pre volanie nástrojov a ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Odstránený vyriešený problém #7, zostáva 6 otvorených problémov |
| `csharp/csharp.csproj` | 2026-03-11 | Multiplatformové TFM, WinML/podmienené odkazy na základné SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Multiplatformové TFM, automatické zistenie RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Multiplatformové TFM, automatické zistenie RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Odstránené skúšanie NPU/náhradné riešenie s catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Odstránené skúšanie NPU/náhradné riešenie s catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Odstránené skúšanie NPU/náhradné riešenie s catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Odstránené skúšanie NPU/náhradné riešenie s catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Odstránené skúšanie NPU/náhradné riešenie s catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Príklad multiplatformového súboru .csproj |
| `AGENTS.md` | 2026-03-11 | Aktualizované balíky C# a podrobnosti o TFM |
| `CHANGELOG.md` | 2026-03-11 | Tento súbor |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->