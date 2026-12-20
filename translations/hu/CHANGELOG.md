# Változásnapló — Foundry Local Workshop

Az alábbiakban dokumentáljuk a workshop összes jelentős változását.

---

## Kiadatlan — az SDK és a workshop frissítése

### Módosítva
- A Python-, JavaScript- és C# mintákat és Zava-háttérrendszereket átállítottuk az aktuális Foundry Local SDK API-kra, beleértve a Python Agent Framework-összekötőt és a natív hangmunkameneteket.
- A workshop előfeltételeit frissítettük: Python 3.11–3.14, Node.js 22+ és .NET 10; a JavaScript-csomagok motorverzió-követelményeit is összehangoltuk.
- Frissítettük az angol nyelvű laborgyakorlatok útmutatóit és a README-t az aktuális CLI-parancsok, modellképességek felderítése, SDK-életciklus és egyéni modellregisztráció szerint.
- Tisztáztuk, mely korábbi ismert problémákat kell még ellenőrizni az aktuális SDK-verziókkal és hardverrel.
- Validációs jelentést adtunk hozzá, és visszaállítottuk az irányított SDK- és ügynökgyakorlatokat.
- Az NPU-validációs szkriptet függetlenné tettük az adott munkapéldánytól és a hardverleírástól.
- Az Agent Framework 1.28.0-s verzióját választottuk a fő C# projekthez, és feltüntettük a verziót az együgynökös laborban.
- A JavaScript SDK-t 2.5.0-ra frissítettük, és a csevegéshez, valamint az átíráshoz natív munkameneteket használtunk.

### Javítva
- Az értékelési mintákban egységesen kezeljük a váratlan bírói válaszokat, alapértelmezett pontszámok kitalálása nélkül.
- Az Olive nem elérhető receptgyűjteményére mutató hivatkozást elérhető Olive-dokumentációra cseréltük.
- Javítottuk a JavaScript-webkiszolgáló útvonalát a megosztott Zava UI-hoz.
- Frissítettük a platforminformációkra mutató hivatkozást, miután a forrásoldalon megváltozott a horgonyszöveg.
- Figyelmen kívül hagyjuk az újonnan létrehozott WAV-mintafájlokat és a helyi környezetifájl-változatokat.
- Hibaként jelezzük a hiányzó vagy üres, generált hangfájlokat, és külön számoljuk a meglévő fájlokat.
- Kijavítottuk a Python-minták és a záróprojekt lintelési problémáit.
- A Python záróprojektjének revíziós és végső értékelési eseményeit megfelelően NDJSON-ként keretezzük.
- Elutasítjuk az érvénytelen szerkesztői döntéseket a záróprojektben, ahelyett hogy elfogadásként kezelnénk őket.
- Megőrizzük a kiterjesztett vagy további RIFF-chunkokat tartalmazó WAV-fájlok PCM-hangját a JavaScript- és C# átírási mintákban.
- Javítottuk a hangminták útmutatójának részszámát, időtartamait és a generálási utasításokat.

---

## 2026-03-11 — 12. és 13. rész, webes felület, Whisper-átírás, WinML/QNN-javítás és validáció

### Hozzáadva
- **12. rész: Webes felület készítése a Zava Creative Writerhez** — új laborútmutató (`labs/part12-zava-ui.md`) gyakorlatokkal az NDJSON-adatfolyam, a böngésző `ReadableStream`események, az ügynök élő állapotjelzői és a cikk szövegének valós idejű adatfolyama témájában
- **13. rész: A workshop befejezése** — új összefoglaló labor (`labs/part13-workshop-complete.md`) az összes 12 rész áttekintésével, további ötletekkel és forráshivatkozásokkal
- **Zava UI kezelőfelület:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — megosztott, sima HTML-/CSS-/JS-böngészőfelület, amelyet mindhárom háttérrendszer használ
- **JavaScript HTTP-kiszolgáló:** `zava-creative-writer-local/src/javascript/server.mjs` — új, Express-stílusú HTTP-kiszolgáló, amely a böngészős eléréshez burkolja be a vezénylőt
- **C# ASP.NET Core-háttérrendszer:** `zava-creative-writer-local/src/csharp-web/Program.cs` és `ZavaCreativeWriterWeb.csproj` — új minimal API-projekt, amely kiszolgálja a felületet és streameli az NDJSON-t
- **Hangmintagenerátor:** `samples/audio/generate_samples.py` — offline TTS-szkript, amely a `pyttsx3` segítségével Zava-témájú WAV-fájlokat hoz létre a 9. részhez
- **Hangminta:** `samples/audio/zava-full-project-walkthrough.wav` — új, hosszabb hangminta az átírás teszteléséhez
- **Validációs szkript:** `validate-npu-workaround.ps1` — automatizált PowerShell-szkript az NPU/QNN-megkerülő megoldásának validálására az összes C# mintában
- **Mermaid-diagramok SVG-változatai:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML-platformközi támogatás:** Mindhárom C# `.csproj` fájl (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) most feltételes TFM-et és egymást kizáró csomaghivatkozásokat használ a platformközi támogatáshoz. Windows rendszeren: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (QNN EP beépülő modult is tartalmazó bővített csomag). Nem Windows rendszeren: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (alap SDK). A Zava-projektekbe beégetett `win-arm64` RID helyére automatikus felismerés került. Egy tranzitív függőségi megkerülő megoldás kizárja a natív eszközöket a `Microsoft.ML.OnnxRuntime.Gpu.Linux` csomagból, amely hibás win-arm64-hivatkozást tartalmaz. A korábbi try/catch NPU-megkerülő megoldást eltávolítottuk mind a 7 C# fájlból.

### Módosítva
- **9. rész (Whisper):** Jelentős átdolgozás — a JavaScript mostantól az SDK beépített `AudioClient` (`model.createAudioClient()`) funkcióját használja a kézi ONNX Runtime-következtetés helyett; frissítettük az architektúra leírásait, az összehasonlító táblázatokat és a folyamatábrákat, hogy tükrözzék a JS/C# `AudioClient` megközelítését a Python ONNX Runtime-megközelítésével szemben
- **11. rész:** Frissítettük a navigációs hivatkozásokat (mostantól a 12. részre mutatnak); megjelenített SVG-diagramokat adtunk hozzá az eszközhívási folyamathoz és a szekvenciához
- **10. rész:** Frissítettük a navigációt: mostantól a 12. részre vezet, nem a workshop végére
- **Python Whisper (`foundry-local-whisper.py`):** További hangmintákkal és továbbfejlesztett hibakezeléssel bővítve
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Átírva, hogy a `model.createAudioClient()` használja `audioClient.transcribe()` a kézi ONNX Runtime-munkamenetek helyett
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Úgy frissítettük, hogy az API mellett statikus UI-fájlokat is kiszolgáljon
- **Zava C# konzol (`zava-creative-writer-local/src/csharp/Program.cs`):** Eltávolítottuk az NPU-megkerülő megoldást (mostantól a WinML-csomag kezeli)
- **README.md:** Hozzáadtuk a 12. rész szakaszát kódmintatáblázatokkal és a háttérrendszer bővítéseivel; hozzáadtuk a 13. rész szakaszát; frissítettük a tanulási célokat és a projektstruktúrát
- **KNOWN-ISSUES.md:** Eltávolítottuk a megoldott 1. problémát #7 (C# SDK NPU-modellváltozat — mostantól a WinML-csomag kezeli). A fennmaradó problémákat átszámoztuk #1–#6-ra. Frissítettük a környezeti adatokat a .NET SDK 10.0.104 verzióval
- **AGENTS.md:** Frissítettük a projektstruktúra-fát az új `zava-creative-writer-local` bejegyzésekkel (`ui/`, `csharp-web/`, `server.mjs`); frissítettük a C# kulcscsomagjait és a feltételes TFM adatait
- **laborok/part2-foundry-local-sdk.md:** Frissítettük a `.csproj` példát, hogy bemutassa a teljes platformközi mintát feltételes TFM-mel, egymást kizáró csomaghivatkozásokkal és magyarázó megjegyzéssel

### Validálva
- Mindhárom C# projekt (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) sikeresen lefordul Windows ARM64 rendszeren
- Csevegési minta (`dotnet run chat`): a modell betöltődik `phi-3.5-mini-instruct-qnn-npu:1` WinML-en keresztül/QNN — az NPU-változat közvetlenül, CPU-ra való visszaesés nélkül töltődik be
- Ügynökminta (`dotnet run agent`): végigfut többfordulós beszélgetéssel, 0-s kilépési kóddal
- Foundry Local CLI v0.8.117 és SDK v0.9.0 .NET SDK 9.0.312 alatt

---

## 2026-03-11 — Kódjavítások, modellek rendbetétele, Mermaid-diagramok és validáció

### Javítva
- **Mind a 21 kódminta (7 Python-, 7 JavaScript- és 7 C#):** Kilépéskor hozzáadtuk a takarítást az OGA memóriaszivárgására figyelmeztető üzenetek megszüntetéséhez `model.unload()` / `unload_model()` / `model.UnloadAsync()` Ismert probléma (csharp #4)
- **WhisperTranscription.cs/A sérülékeny:** relatív elérési utat lecseréltük egy `AppContext.BaseDirectory` könyvtárakon felfelé haladó megoldásra, amely megkeresi a `FindSamplesDirectory()` megbízható `samples/audio` Ismert probléma (csharp #7)
- **csharp.csproj/A beégetett:** helyére automatikus felismerésen alapuló tartalékmegoldás került, amely a `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` használja, így a `$(NETCoreSdkRuntimeIdentifier)` bármilyen platformon működik a `dotnet run` jelző `-r` nélkül ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Módosítva
- **8. rész:** Az értékelésvezérelt iterációs ciklus ASCII-dobozdiagramját megjelenített SVG-képre cseréltük
- **10. rész:** A fordítási folyamat ASCII-nyilas diagramját megjelenített SVG-képre cseréltük
- **11. rész:** Az eszközhívási folyamat és szekvencia diagramjait megjelenített SVG-képekre cseréltük
- **10. rész:** A „Workshop befejezése”!szakaszt áthelyeztük a 11. részbe (az utolsó laborba); helyette „Következő lépések” hivatkozást adtunk hozzá
- **KNOWN-ISSUES.md:** Az összes probléma teljes újbóli validálása a CLI v0.8.117-tel. Eltávolítva a megoldottak: OGA memóriaszivárgás (a takarítás hozzáadva), Whisper-útvonal (FindSamplesDirectory), tartós HTTP 500-as következtetési hiba (nem reprodukálható, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice korlátozások (mostantól működik a `"required"` és a qwen2.5-0.5b konkrét függvénycélzásával). Frissítettük a JS Whisper-problémát — mostantól minden fájl üres/bináris kimenetet ad (v0.9.x-es regresszió, a súlyosságát Major értékre emeltük). Frissítettük a #4 C# RID-jét automatikus felismerésen alapuló megkerülő megoldással, és hozzáadtuk a [#497](https://github.com/microsoft/Foundry-Local/issues/497) hivatkozást. 7 nyitott probléma maradt.
- **javascript/foundry-local-whisper.mjs:** Javítottuk a takarítási változó nevét (`whisperModel` → `model`)

### Validálva
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — sikeresen futott, takarítással
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — sikeresen futott, takarítással
- A C#: `dotnet build` figyelmeztetés és hiba nélkül sikeres (net9.0 célkeretrendszer)
- Mind a 7 Python-fájl átmegy a `py_compile` szintaxis-ellenőrzésen
- Mind a 7 JavaScript-fájl átmegy a `node --check` szintaxisvalidáción

---

## 2026-03-10 — 11. rész: Eszközhívás, az SDK API-jának bővítése és modelllefedettség

### Hozzáadva
- **11. rész: Eszközhívás helyi modellekkel** — új laborútmutató (`labs/part11-tool-calling.md`) 8 gyakorlattal: eszközsémák, többfordulós folyamat, több eszközhívás, egyéni eszközök, ChatClient-eszközhívás és `tool_choice`
- **Python-minta:** `python/foundry-local-tool-calling.py` — eszközhívás `get_weather`/`get_population` eszközökkel, az OpenAI SDK használatával
- **JavaScript-minta:** `javascript/foundry-local-tool-calling.mjs` — eszközhívás az SDK natív `ChatClient` (`model.createChatClient()`)
- **C# mintája:** `csharp/ToolCalling.cs` — eszközhívás a `ChatTool.CreateFunctionTool()` OpenAI C# SDK használatával
- **2. rész, 7. gyakorlat:** Natív `ChatClient` — `model.createChatClient()` (JS-) és `model.GetChatClientAsync()` (C#) az OpenAI SDK alternatíváiként
- **2. rész, 8. gyakorlat:** Modellváltozatok és hardverkiválasztás — `selectVariant()`, `variants`, NPU-változatok táblázata (7 modell)
- **2. rész, 9. gyakorlat:** Modellfrissítések és katalógusfrissítés — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **2. rész, 10. gyakorlat:** Gondolkodó modellek — `phi-4-mini-reasoning` -val/-vel `<think>` címkeelemzési példák
- **3. rész, 4. gyakorlat:** `createChatClient` az OpenAI SDK alternatívájaként, dokumentációval az adatfolyam-visszahívási mintához
- **AGENTS.md:** Hozzáadtuk az eszközhívásra, a ChatClientre és a gondolkodó modellekre vonatkozó kódolási konvenciókat

### Módosítva
- **1. rész:** Bővített modellkatalógus — hozzáadva: phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **2. rész:** Bővített API-referenciatáblázatok — hozzáadva: `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **2. rész:** A gyakorlatokat átszámoztuk: 7–9 → 10–13, hogy helyet adjunk az új gyakorlatoknak
- **3. rész:** Frissítettük a legfontosabb tanulságok táblázatát a natív ChatClienttel
- **README.md:** Hozzáadtuk a 11. rész szakaszát kódmintatáblázattal; hozzáadtuk a tanulási célt #11; frissítettük a projektstruktúra-fát
- **csharp/Program.cs:** Hozzáadtunk egy `toolcall` esetet a CLI-útválasztóhoz, és frissítettük a súgószöveget

---

## 2026-03-09 — SDK v0.9.0-frissítés, brit angol és validációs kör

### Módosítva
- **Az összes kódminta (Python, JavaScript, C#):** A Foundry Local SDK v0.9.0 API-jára frissítve — javítottuk, hogy a `await catalog.getModel()` (hiányzott `await`), frissítettük a `FoundryLocalManager` inicializálási mintákat, javítottuk a végpontok felderítését
- **Az összes laborútmutató (1–10. rész):** Brit angolra átírva (colour, catalogue, optimised stb.)
- **Összes laborútmutató:** Az SDK-kódpéldák frissítve a v0.9.0 API-felületéhez
- **Összes laborútmutató:** Az API-referenciatáblázatok és a feladatok kódblokkjai frissítve
- **JavaScript kritikus javítás:** Hozzáadva a hiányzó `await` az `catalog.getModel()` — egy `Promise` nem `Model` objektumot adott vissza, ami csendes hibákat okozott a további feldolgozásban

### Ellenőrizve
- Minden Python-minta sikeresen fut a Foundry Local szolgáltatással
- Minden JavaScript-minta sikeresen fut (Node.js 18+)
- C# projekt létrejön és fut .NET 9.0 alatt (a net8.0 SDK-összeállítás előre kompatibilis)
- 29 fájl módosítva és ellenőrizve a workshopon belül

---

## Fájlindex

| Fájl | Utolsó frissítés | Leírás |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Bővített modellkatalógus |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Új 7–10. feladatok, kibővített API-táblázatok |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Új 4. feladat (ChatClient), frissített tanulságok |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + brit angol |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + brit angol |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + brit angol |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + brit angol |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid-diagram |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + brit angol |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid-diagram, a Workshop Complete a 11. részbe került |
| `labs/part11-tool-calling.md` | 2026-03-11 | Új labor, Mermaid-diagramok, Workshop Complete szakasz |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Új: eszközhívási minta |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Új: eszközhívási minta |
| `csharp/ToolCalling.cs` | 2026-03-10 | Új: eszközhívási minta |
| `csharp/Program.cs` | 2026-03-10 | Hozzáadva `toolcall` CLI-parancs |
| `README.md` | 2026-03-10 | 11. rész, projektstruktúra |
| `AGENTS.md` | 2026-03-10 | Eszközhívás + ChatClient-konvenciók |
| `KNOWN-ISSUES.md` | 2026-03-11 | A megoldott Issue eltávolítva #7, még 6 nyitott issue maradt |
| `csharp/csharp.csproj` | 2026-03-11 | Platformfüggetlen TFM, WinML/az alap SDK feltételes hivatkozásai |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Platformfüggetlen TFM, RID automatikus észlelése |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Platformfüggetlen TFM, RID automatikus észlelése |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try eltávolítva/catch kerülőmegoldás |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try eltávolítva/catch kerülőmegoldás |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try eltávolítva/catch kerülőmegoldás |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try eltávolítva/catch kerülőmegoldás |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try eltávolítva/catch kerülőmegoldás |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Platformfüggetlen .csproj-példa |
| `AGENTS.md` | 2026-03-11 | Frissített C# csomag- és TFM-részletek |
| `CHANGELOG.md` | 2026-03-11 | Ez a fájl |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->