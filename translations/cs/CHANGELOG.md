# Protokol změn — Foundry Local Workshop

Níže jsou zdokumentovány všechny významné změny v tomto workshopu.

---

## Nevydáno — aktualizace SDK a workshopu

### Změněno
- Migrovány ukázky v jazycích Python, JavaScript a C# a backendy Zava na aktuální rozhraní API Foundry Local SDK, včetně konektoru Python Agent Framework a nativních zvukových relací.
- Aktualizovány předpoklady workshopu na Python 3.11–3.14, Node.js 22+ a .NET 10 a sjednoceny požadavky na verze enginu balíčků JavaScriptu.
- Aktualizovány anglické laboratorní příručky a soubor README podle aktuálních příkazů CLI, zjišťování funkcí modelu, životního cyklu SDK a registrace vlastních modelů.
- Upřesněno, které historické známé problémy je ještě třeba ověřit s aktuálními verzemi SDK a hardwarem.
- Přidána zpráva o ověření a obnovená řízená cvičení SDK a agentů.
- Skript pro ověření NPU již není závislý na konkrétním umístění repozitáře ani popisu hardwaru.
- Pro hlavní projekt C byla vybrána verze Agent Framework 1.28.0# a její verze byla uvedena v laboratorním cvičení pro jednoho agenta.
- SDK JavaScriptu bylo aktualizováno na verzi 2.5.0 a pro chat a přepis byly použity nativní relace.

### Opraveno
- Ve všech ukázkách vyhodnocení se neočekávané odpovědi posuzovatele zpracovávají jednotně, aniž by se vymýšlela výchozí skóre.
- Nedostupný odkaz na recepty Olive byl nahrazen dostupnou dokumentací Olive.
- Opravena cesta webového serveru JavaScriptu ke sdílenému uživatelskému rozhraní Zava.
- Aktualizován odkaz na informace o platformě po změně kotvy v upstreamu.
- Nově generované ukázkové soubory WAV a varianty lokálních souborů prostředí jsou ignorovány.
- Chybějící nebo prázdné vygenerované zvukové soubory se hlásí jako chyby a existující soubory se počítají samostatně.
- Vyřešeny problémy s lintem ukázek Pythonu a závěrečného projektu.
- Události revizí a závěrečného vyhodnocení závěrečného projektu v Pythonu mají správný formát NDJSON.
- Neplatná rozhodnutí editoru závěrečného projektu se odmítají, místo aby se považovala za schválení.
- Zvuk PCM ze souborů WAV s rozšířenými nebo dodatečnými bloky RIFF se zachovává v ukázkách JavaScriptu a C# pro přepis.
- Opravena část průvodce ukázkovým zvukem, délky a pokyny k jeho generování.

---

## 2026-03-11 — části 12 a 13, webové uživatelské rozhraní, přepis Whisper, oprava WinML/QNN a ověření

### Přidáno
- **Část 12: Vytvoření webového uživatelského rozhraní pro Zava Creative Writer** — nová laboratorní příručka (`labs/part12-zava-ui.md`) s cvičeními zaměřenými na streamování NDJSON, prohlížeč `ReadableStream`, živé stavové odznaky agenta a streamování textu článku v reálném čase
- **Část 13: Workshop dokončen** — nová souhrnná laboratorní příručka (`labs/part13-workshop-complete.md`) se shrnutím všech 12 částí, dalšími nápady a odkazy na zdroje
- **Frontend uživatelského rozhraní Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — sdílené rozhraní v čistém HTML/CSS/JS, které využívají všechny tři backendy
- **HTTP server JavaScriptu:** `zava-creative-writer-local/src/javascript/server.mjs` — nový HTTP server ve stylu Express, který obaluje orchestrátor a umožňuje přístup z prohlížeče
- **Backend C# ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` a `ZavaCreativeWriterWeb.csproj` — nový projekt minimal API, který obsluhuje uživatelské rozhraní a streamuje NDJSON
- **Generátor zvukových ukázek:** `samples/audio/generate_samples.py` — offline skript TTS využívající `pyttsx3` k vytvoření souborů WAV s motivy Zava pro část 9
- **Zvuková ukázka:** `samples/audio/zava-full-project-walkthrough.wav` — nová delší zvuková ukázka pro testování přepisu
- **Skript pro ověření:** `validate-npu-workaround.ps1` — automatizovaný skript PowerShellu pro ověření řešení NPU/QNN napříč všemi ukázkami C# diagramy
- **SVG diagramy Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Podpora WinML napříč platformami:** Všechny 3 soubory C# `.csproj` nyní používají podmíněné TFM a vzájemně se vylučující odkazy na balíčky, aby byla zajištěna podpora napříč platformami. Ve Windows: (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) TFM + `net9.0-windows10.0.26100` superset zahrnující zásuvný modul QNN EP `Microsoft.AI.Foundry.Local.WinML` (. V jiných než Windows:)TFM + `net9.0` základní SDK `Microsoft.AI.Foundry.Local` (. Natvrdo zadaný)RID v projektech Zava byl nahrazen automatickou detekcí. Řešení přechodné závislosti vylučuje nativní prostředky z `win-arm64` které obsahuje nefunkční odkaz win-arm64. Předchozí řešení NPU pomocí try `Microsoft.ML.OnnxRuntime.Gpu.Linux` catch bylo odstraněno ze všech 7 souborů C/.# Změněno

### Část 9
- **Whisper (Zásadní přepracování — JavaScript nyní používá vestavěné rozhraní SDK):** místo ruční inferenční procedury ONNX Runtime; aktualizovány popisy architektury, srovnávací tabulky a diagramy pipeline tak, aby odpovídaly přístupu JS `AudioClient` (`model.createAudioClient()`) a přístupu C oproti přístupu Pythonu s ONNX Runtime/Část 11# `AudioClient` Aktualizovány navigační odkazy
- **nyní odkazují na část 12:** ; přidány vykreslené diagramy SVG pro tok volání nástrojů a sekvenci (Část 10)Navigace nyní vede přes část 12, místo aby workshop končil
- **Whisper v Pythonu:** Rozšířeno o další zvukové ukázky a lepší zpracování chyb
- **Whisper v JavaScriptu (`foundry-local-whisper.py`):** Přepracováno s využitím
- **s (`foundry-local-whisper.mjs`):** místo ručních relací ONNX Runtime `model.createAudioClient()` FastAPI v Pythonu `audioClient.transcribe()` Aktualizováno tak, aby vedle API obsluhovalo i statické soubory uživatelského rozhraní
- **Konzole Zava v C (`zava-creative-writer-local/src/api/main.py`):** Řešení NPU bylo odstraněno
- **nyní jej zajišťuje balíček WinML# README.md (`zava-creative-writer-local/src/csharp/Program.cs`):** Přidána část 12 s tabulkami ukázkového kódu a doplněním backendů; přidána část 13; aktualizovány vzdělávací cíle a struktura projektu (KNOWN-ISSUES.md)
- **Odstraněn vyřešený problém:** C
- **Varianta modelu SDK NPU — nyní ji zajišťuje balíček WinML:** . Zbývající problémy byly přečíslovány na #7 (6. Aktualizovány informace o prostředí pomocí .NET SDK 10.0.104# AGENTS.md)Aktualizován strom struktury projektu o nové #1–#položky
- **; aktualizovány klíčové balíčky C:** a podrobnosti o podmíněném TFM `zava-creative-writer-local` laboratorní cvičení (`ui/`, `csharp-web/`, `server.mjs`)part2-foundry-local-sdk.md# Aktualizována
- **ukázka tak, aby zobrazovala úplný vzor pro různé platformy s podmíněným TFM, vzájemně se vylučujícími odkazy na balíčky a vysvětlující poznámkou/Ověřeno:** Všechny 3 projekty C `.csproj` se úspěšně sestaví v systému Windows ARM64

### Ukázka chatu
- : model se načte jako# prostřednictvím WinML (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) QNN — varianta NPU se načte přímo bez záložního použití CPU
- Ukázka agenta (`dotnet run chat`): proběhne od začátku do konce s vícekolovou konverzací, návratový kód 0 `phi-3.5-mini-instruct-qnn-npu:1` Foundry Local CLI v0.8.117 a SDK v0.9.0 na .NET SDK 9.0.312/2026-03-11 — Opravy kódu, úklid modelů, diagramy Mermaid a ověření
- Opraveno (`dotnet run agent`)Všech 21 ukázek kódu
- 7 v Pythonu, 7 v JavaScriptu, 7 v C

---

## Při ukončení bylo přidáno čištění, které řeší varování před únikem paměti OGA

### Známý problém
- **csharp (WhisperTranscription.cs#):** Křehká `model.unload()` / `unload_model()` / `model.UnloadAsync()` relativní cesta byla nahrazena (která prochází nadřazené adresáře a hledá #4)
- **spolehlivě/Známý problém:** csharp `AppContext.BaseDirectory` csharp.csproj `FindSamplesDirectory()` Natvrdo zadané `samples/audio` bylo nahrazeno automatickou detekcí se záložním řešením využívajícím (takže #7)
- **funguje na jakékoli platformě bez příznaku/Foundry-Local:** Změněno `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` Část 8 `$(NETCoreSdkRuntimeIdentifier)` Diagram iterační smyčky řízené vyhodnocením byl převeden z ASCII rámečku na vykreslený obrázek SVG `dotnet run` Část 10 `-r` Diagram kompilační pipeline byl převeden z ASCII šipek na vykreslený obrázek SVG ([Část 11#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Diagramy toku volání nástrojů a sekvence byly převedeny na vykreslené obrázky SVG
- **Část 10:** Oddíl „Workshop dokončen“ byl přesunut do části 11
- **závěrečné laboratorní příručky:** ; byl nahrazen odkazem „Další kroky“
- **KNOWN-ISSUES.md:** Úplné opětovné ověření všech problémů s CLI v0.8.117. Odstraněny vyřešené problémy: únik paměti OGA
- **bylo přidáno čištění:** , cesta Whisper!FindSamplesDirectory (, dlouhotrvající inference vracející HTTP 500)se nepodařilo reprodukovat,
- **omezení:** nyní fungují s (a konkrétním cílením funkce na qwen2.5-0.5b). Aktualizován problém JS Whisper — všechny soubory nyní vracejí prázdný (binární výstup)regrese z v0.9.x, závažnost zvýšena na Major (. Aktualizována [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice 4 C (RID díky řešení s automatickou detekcí a `"required"` odkaz. Zbývá 7 otevřených problémů.)javascript/foundry-local-whisper.mjs (Opraven název proměnné pro čištění)Ověřeno #Python:# — úspěšné spuštění včetně čištění [#497](https://github.com/microsoft/Foundry-Local/issues/497) JavaScript:
- **— úspěšné spuštění včetně čištění/C:** proběhne bez varování a chyb (`whisperModel` → `model`)

### cíl net9.0
- Všech 7 souborů Pythonu úspěšně projde `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` kontrolou syntaxe
- Všech 7 souborů JavaScriptu úspěšně projde `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` ověřením syntaxe
- 2026-03-10 — Část 11: Volání nástrojů, rozšíření API SDK a pokrytí modelů#: `dotnet build` Přidáno (Část 11: Volání nástrojů s lokálními modely)
- — nová laboratorní příručka `py_compile` s 8 cvičeními zaměřenými na schémata nástrojů, vícekolový průběh, více volání nástrojů, vlastní nástroje, volání nástrojů ChatClient a
- Ukázka v Pythonu `node --check` — volání nástrojů s

---

## nástroji pomocí OpenAI SDK

### Ukázka v JavaScriptu
- **— volání nástrojů pomocí nativního rozhraní SDK** Ukázka v C (`labs/part11-tool-calling.md`) — volání nástrojů pomocí `tool_choice`
- **s OpenAI C:** `python/foundry-local-tool-calling.py` SDK `get_weather`/`get_population` Část 2, cvičení 7
- **Nativní:** `javascript/foundry-local-tool-calling.mjs` JS `ChatClient` (`model.createChatClient()`)
- **a# C:** `csharp/ToolCalling.cs` jako alternativy k OpenAI SDK `ChatTool.CreateFunctionTool()` Část 2, cvičení 8# Varianty modelů a výběr hardwaru —
- **, tabulka variant NPU:** 7 modelů `ChatClient` — `model.createChatClient()` (Část 2, cvičení 9) Aktualizace modelů a katalogu — `model.GetChatClientAsync()` (Část 2, cvičení 10#) Reasoning modely —
- **s ukázkami parsování značek:** Část 3, cvičení 4 `selectVariant()`, `variants`jako alternativa k OpenAI SDK, s dokumentací vzoru zpětného volání pro streamování (AGENTS.md)
- **Přidány konvence pro kódování volání nástrojů, ChatClient a reasoning modelů:** Změněno `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Část 1:** Rozšířen katalog modelů — přidány phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo `phi-4-mini-reasoning` Část 2 `<think>` Rozšířeny referenční tabulky API — přidáno
- **Část 2:** `createChatClient` Cvičení 7–9 byla přečíslována na 10–13, aby vznikl prostor pro nová cvičení
- **Část 3:** Tabulka klíčových poznatků byla aktualizována a zahrnuje nativní ChatClient

### README.md
- **Přidána část 11 s tabulkou ukázkového kódu; přidán vzdělávací cíl:** 11; aktualizován strom struktury projektu
- **csharp:** Program.cs `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Byl přidán případ:** do směrovače CLI a aktualizován text nápovědy
- **2026-03-09 — Aktualizace SDK v0.9.0, britská angličtina a ověřovací kontrola:** Změněno
- **Všechny ukázky kódu:** Python, JavaScript, C #Aktualizovány na API Foundry Local SDK v0.9.0 — opraveno
- **chybělo/, aktualizováno:** nastavení init, opraveno zjišťování koncového bodu `toolcall` Všechny laboratorní příručky

---

## Části 1–10

### Převedeno na britskou angličtinu
- **colour, catalogue, optimised atd. (Poslední fragment.#):** Není použito `await catalog.getModel()` (Není použito `await`)Není použito `FoundryLocalManager` Není použito
- **Není použito (Není použito):** Není použito (Není použito)
- **Všechny laboratorní příručky:** Aktualizovány ukázky kódu SDK podle API v0.9.0
- **Všechny laboratorní příručky:** Aktualizovány referenční tabulky API a bloky kódu cvičení
- **Kritická oprava JavaScriptu:** Přidáno chybějící `await` v `catalog.getModel()` — vracel `Promise` nikoli `Model` objekt, což způsobovalo tichá selhání v navazujícím kódu

### Ověřeno
- Všechny ukázky v Pythonu se úspěšně spouštějí se službou Foundry Local
- Všechny ukázky v JavaScriptu se úspěšně spouštějí (Node.js 18+)
- C# projekt se sestaví a spustí na .NET 9.0 (zpětná kompatibilita s assembly SDK net8.0)
- V rámci workshopu bylo upraveno a ověřeno 29 souborů

---

## Rejstřík souborů

| Soubor | Naposledy aktualizováno | Popis |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Rozšířený katalog modelů |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nová cvičení 7–10, rozšířené tabulky API |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nové cvičení 4 (ChatClient), aktualizovaná shrnutí |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagram Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britská angličtina |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagram Mermaid, Workshop Complete přesunuto do části 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nová laboratoř, diagramy Mermaid, oddíl Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Novinka: ukázka volání nástrojů |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Novinka: ukázka volání nástrojů |
| `csharp/ToolCalling.cs` | 2026-03-10 | Novinka: ukázka volání nástrojů |
| `csharp/Program.cs` | 2026-03-10 | Přidán `toolcall` příkaz CLI |
| `README.md` | 2026-03-10 | Část 11, struktura projektu |
| `AGENTS.md` | 2026-03-10 | Konvence volání nástrojů + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Vyřešený problém odebrán #7, zbývá 6 otevřených problémů |
| `csharp/csharp.csproj` | 2026-03-11 | Multiplatformní TFM, WinML/podmíněné odkazy na základní SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Multiplatformní TFM, automatická detekce RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Multiplatformní TFM, automatická detekce RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Odebráno řešení try/catch jako náhradní řešení |
| `csharp/SingleAgent.cs` | 2026-03-11 | Odebráno řešení try/catch jako náhradní řešení |
| `csharp/MultiAgent.cs` | 2026-03-11 | Odebráno řešení try/catch jako náhradní řešení |
| `csharp/RagPipeline.cs` | 2026-03-11 | Odebráno řešení try/catch jako náhradní řešení |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Odebráno řešení try/catch jako náhradní řešení |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Multiplatformní příklad .csproj |
| `AGENTS.md` | 2026-03-11 | Aktualizovány balíčky C# a podrobnosti o TFM |
| `CHANGELOG.md` | 2026-03-11 | Tento soubor |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->