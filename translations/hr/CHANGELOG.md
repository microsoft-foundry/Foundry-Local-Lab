# Zapisnik promjena — Foundry Local Workshop

U nastavku su dokumentirane sve značajne promjene u ovoj radionici.

---

## Nadolazeće — osvježavanje SDK-a i radionice

### Promijenjeno
- Migrirani Python, JavaScript i C# primjeri i pozadinski sustavi Zava na aktualne API-jeve Foundry Local SDK-a, uključujući poveznik Python Agent Framework i izvorne audio sesije.
- Ažurirani preduvjeti za radionicu na Python 3.11–3.14, Node.js 22+ i .NET 10 te usklađeni zahtjevi za verzije pogona JavaScript paketa.
- Osvježeni vodiči za laboratorijske vježbe na engleskom i README kako bi odgovarali aktualnim naredbama CLI-ja, otkrivanju mogućnosti modela, životnom ciklusu SDK-a i registraciji prilagođenih modela.
- Pojašnjeno je koje povijesne poznate probleme još treba provjeriti s aktualnim verzijama SDK-a i hardverom.
- Dodano izvješće o provjeri i vraćene vođene vježbe za SDK i agente.
- Skripta za provjeru NPU-a više ne ovisi o određenom odjavljivanju ni opisu hardvera.
- Za glavni projekt C odabran je Agent Framework 1.28.0# i navedena je njegova verzija u laboratorijskoj vježbi za jednog agenta.
- JavaScript SDK ažuriran je na verziju 2.5.0, a za razgovor i transkripciju upotrijebljene su izvorne sesije.

### Ispravljeno
- Neočekivani odgovori suca dosljedno se obrađuju u svim primjerima evaluacije, bez izmišljanja zadanih rezultata.
- Nedostupna poveznica na Olive recepte zamijenjena je dostupnom dokumentacijom za Olive.
- Ispravljena je putanja JavaScript web-poslužitelja do zajedničkog korisničkog sučelja Zava.
- Ažurirana je poveznica na informacije o platformi nakon promjene sidra u izvornom projektu.
- Zanemaruju se novostvorene WAV datoteke uzoraka i lokalne varijante datoteka okruženja.
- Nedostajuće ili prazne generirane audio datoteke prijavljuju se kao pogreške, a postojeće se zasebno broje.
- Riješeni su nalazi lint alata u Python primjerima i završnom projektu.
- Događaji revizije i završne evaluacije završnog Python projekta ispravno su uokvireni kao NDJSON.
- Nevažeće odluke uređivača završnog projekta odbacuju se umjesto da se tretiraju kao prihvaćanje.
- PCM zvuk iz WAV datoteka sa svim proširenim ili dodatnim RIFF blokovima čuva se u JavaScript i C# primjerima transkripcije.
- Ispravljeni su broj dijela, trajanja i upute za generiranje u vodiču za audio uzorke.

---

## 2026-03-11 — dijelovi 12 i 13, web-sučelje, preinaka Whispera, ispravak WinML/i QNN-a te provjera

### Dodano
- **Dio 12: Izrada web-sučelja za Zava Creative Writer** — novi vodič za laboratorijsku vježbu (`labs/part12-zava-ui.md`) s vježbama koje obuhvaćaju strujanje NDJSON-a, preglednik `ReadableStream`, značke stanja agenta uživo i strujanje teksta članka u stvarnom vremenu
- **Dio 13: Završetak radionice** — novi sažeti laboratorijski vodič (`labs/part13-workshop-complete.md`) s pregledom svih 12 dijelova, dodatnim idejama i poveznicama na resurse
- **Sučelje Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — zajedničko sučelje preglednika izrađeno u običnom HTML-u/CSS-u/i JS-u, koje koriste sva tri pozadinska sustava
- **HTTP poslužitelj za JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — novi HTTP poslužitelj u stilu Expressa koji obuhvaća orkestrator radi pristupa putem preglednika
- **C# pozadinski sustav ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` i `ZavaCreativeWriterWeb.csproj` — novi projekt minimalnog API-ja koji poslužuje sučelje i struji NDJSON
- **Generator audio uzoraka:** `samples/audio/generate_samples.py` — izvanmrežna TTS skripta koja koristi `pyttsx3` za generiranje WAV datoteka s temom Zava za 9. dio
- **Audio uzorak:** `samples/audio/zava-full-project-walkthrough.wav` — novi dulji audio uzorak za testiranje transkripcije
- **Skripta za provjeru:** `validate-npu-workaround.ps1` — automatizirana PowerShell skripta za provjeru zaobilaznog rješenja NPU-a/QNN u svim C# uzorcima
- **SVG dijagrami Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Podrška za WinML na više platformi:** Sve 3 C# `.csproj` datoteke (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) sada koriste uvjetni TFM i međusobno isključive reference paketa za podršku na više platformi. U sustavu Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (nadskup koji uključuje dodatak QNN EP). U sustavima koji nisu Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (osnovni SDK). Tvrdo kodirani `win-arm64` RID u projektima Zava zamijenjen je automatskim otkrivanjem. Zaobilazno rješenje za tranzitivnu ovisnost isključuje izvorne resurse iz `Microsoft.ML.OnnxRuntime.Gpu.Linux` koji ima neispravnu referencu win-arm64. Prethodno zaobilazno rješenje NPU-a try/catch uklonjeno je iz svih 7 C# datoteka.

### Promijenjeno
- **Dio 9 (Whisper):** Temeljito prerađeno — JavaScript sada koristi ugrađeni SDK-ov `AudioClient` (`model.createAudioClient()`) umjesto ručnog zaključivanja ONNX Runtimea; ažurirani su opisi arhitekture, usporedne tablice i dijagrami postupka kako bi odražavali pristup JS-a/i C-a# `AudioClient` nasuprot pristupu Python ONNX Runtimea
- **Dio 11:** Ažurirane navigacijske poveznice (sada vode na 12. dio); dodani su prikazani SVG dijagrami tijeka pozivanja alata i slijeda
- **Dio 10:** Navigacija je ažurirana tako da vodi kroz 12. dio umjesto da završava radionicu
- **Python Whisper (`foundry-local-whisper.py`):** Proširen dodatnim audio uzorcima i poboljšanom obradom pogrešaka
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Prerađen tako da koristi `model.createAudioClient()` s `audioClient.transcribe()` umjesto ručnih sesija ONNX Runtimea
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Ažuriran za posluživanje statičkih datoteka sučelja uz API
- **Zava C# konzola (`zava-creative-writer-local/src/csharp/Program.cs`):** Zaobilazno rješenje NPU-a uklonjeno (sada ga obrađuje paket WinML)
- **README.md:** Dodani odjeljak za 12. dio s tablicama primjera koda i dopunama pozadinskih sustava; dodan odjeljak za 13. dio; ažurirani ciljevi učenja i struktura projekta
- **KNOWN-ISSUES.md:** Uklonjen riješeni problem #7 (C# Varijanta modela SDK-a za NPU — sada je obrađuje paket WinML). Preostali problemi ponovno su numerirani od #1–#6. Ažurirani su podaci o okruženju s .NET SDK-om 10.0.104
- **AGENTS.md:** Ažurirano stablo strukture projekta novim `zava-creative-writer-local` unosima (`ui/`, `csharp-web/`, `server.mjs`); ažurirani ključni paketi za C# i pojedinosti o uvjetnom TFM-u
- **laboratorijske vježbe/part2-foundry-local-sdk.md:** Ažuriran `.csproj` primjer koji prikazuje cjelovit obrazac za više platformi s uvjetnim TFM-om, međusobno isključivim referencama paketa i objašnjenjem

### Provjereno
- Sva 3 C# projekta (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) uspješno se izgrađuju u sustavu Windows ARM64
- Primjer razgovora (`dotnet run chat`): model se učitava kao `phi-3.5-mini-instruct-qnn-npu:1` putem WinML-a/QNN — varijanta za NPU učitava se izravno bez povratka na CPU
- Primjer agenta (`dotnet run agent`): radi od početka do kraja s višekružnim razgovorom, izlazni kod 0
- Foundry Local CLI v0.8.117 i SDK v0.9.0 na .NET SDK-u 9.0.312

---

## 2026-03-11 — Ispravci koda, čišćenje modela, dijagrami Mermaid i provjera

### Ispravljeno
- **Svih 21 primjer koda (7 Python, 7 JavaScript, 7 C#):** Dodano `model.unload()` / `unload_model()` / `model.UnloadAsync()` čišćenje pri izlasku radi uklanjanja upozorenja o propuštanju memorije OGA (Poznati problem #4)
- **csharp/WhisperTranscription.cs:** Krhka `AppContext.BaseDirectory` relativna putanja zamijenjena je s `FindSamplesDirectory()` koja prolazi prema gore kroz direktorije kako bi pronašla `samples/audio` pouzdano (Poznati problem #7)
- **csharp/csharp.csproj:** Tvrdo kodirani `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` zamijenjen je automatskim otkrivanjem uz rezervno rješenje koje koristi `$(NETCoreSdkRuntimeIdentifier)` kako bi `dotnet run` radio na bilo kojoj platformi bez `-r` zastavice ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Promijenjeno
- **Dio 8:** Dijagram ciklusa iteracija vođenih evaluacijom pretvoren je iz ASCII okvira u prikazanu SVG sliku
- **Dio 10:** Dijagram postupka kompilacije pretvoren je iz ASCII strelica u prikazanu SVG sliku
- **Dio 11:** Dijagrami tijeka pozivanja alata i slijeda pretvoreni su u prikazane SVG slike
- **Dio 10:** Odjeljak „Završetak radionice!” premješten je u 11. dio (završnu laboratorijsku vježbu); zamijenjen poveznicom „Sljedeći koraci”
- **KNOWN-ISSUES.md:** Ponovno su provjereni svi problemi u odnosu na CLI v0.8.117. Uklonjeni su riješeni problemi: propuštanje memorije OGA (dodano čišćenje), putanja Whispera (FindSamplesDirectory), dugotrajno zaključivanje s HTTP 500 (nije se moglo ponoviti, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice ograničenja (sada radi s `"required"` i preciznim odabirom funkcije na qwen2.5-0.5b). Ažuriran problem JS Whispera — sve datoteke sada vraćaju prazan/binarni izlaz (regresija od v0.9.x, ozbiljnost povećana na visoku). Ažuriran #RID za 4 C# s automatskim otkrivanjem kao zaobilaznim rješenjem i [#497](https://github.com/microsoft/Foundry-Local/issues/497) poveznica. Preostalo je 7 otvorenih problema.
- **javascript/foundry-local-whisper.mjs:** Ispravljeno ime varijable za čišćenje (`whisperModel` → `model`)

### Provjereno
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — uspješno se pokreće uz čišćenje
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — uspješno se pokreće uz čišćenje
- C#: `dotnet build` uspješno se izgrađuje bez upozorenja i pogrešaka (ciljni okvir net9.0)
- Svih 7 Python datoteka prolazi `py_compile` provjeru sintakse
- Svih 7 JavaScript datoteka prolazi `node --check` provjeru sintakse

---

## 2026-03-10 — 11. dio: pozivanje alata, proširenje API-ja SDK-a i pokrivenost modela

### Dodano
- **11. dio: Pozivanje alata s lokalnim modelima** — novi vodič za laboratorijsku vježbu (`labs/part11-tool-calling.md`) s 8 vježbi koje obuhvaćaju sheme alata, višekružni tijek, višestruka pozivanja alata, prilagođene alate, pozivanje alata ChatClienta i `tool_choice`
- **Python primjer:** `python/foundry-local-tool-calling.py` — pozivanje alata s `get_weather`/`get_population` alatima putem OpenAI SDK-a
- **JavaScript primjer:** `javascript/foundry-local-tool-calling.mjs` — pozivanje alata pomoću izvornih mogućnosti SDK-a `ChatClient` (`model.createChatClient()`)
- **C# primjer:** `csharp/ToolCalling.cs` — pozivanje alata pomoću `ChatTool.CreateFunctionTool()` OpenAI C# SDK-a
- **2. dio, 7. vježba:** Izvorni `ChatClient` — `model.createChatClient()` (JS) i `model.GetChatClientAsync()` (C#) kao alternative OpenAI SDK-u
- **2. dio, 8. vježba:** Varijante modela i odabir hardvera — `selectVariant()`, `variants`, tablica varijanti za NPU (7 modela)
- **2. dio, 9. vježba:** Nadogradnje modela i osvježavanje kataloga — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **2. dio, 10. vježba:** Modeli zaključivanja — `phi-4-mini-reasoning` s `<think>` primjerima raščlambe oznaka
- **3. dio, 4. vježba:** `createChatClient` kao alternativa OpenAI SDK-u, uz dokumentaciju obrasca povratnog poziva za strujanje
- **AGENTS.md:** Dodane su konvencije kodiranja za pozivanje alata, ChatClient i modele zaključivanja

### Promijenjeno
- **1. dio:** Proširen katalog modela — dodani phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **2. dio:** Proširene referentne tablice API-ja — dodani `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **2. dio:** Vježbe su prenumerirane s 7–9 na 10–13 radi novih vježbi
- **3. dio:** Tablica ključnih zaključaka ažurirana je tako da uključuje izvorni ChatClient
- **README.md:** Dodan odjeljak za 11. dio s tablicom primjera koda; dodan cilj učenja #11; ažurirano stablo strukture projekta
- **csharp/Program.cs:** Dodana je `toolcall` grana usmjerivaču CLI-ja, a ažuriran je i tekst pomoći

---

## 2026-03-09 — ažuriranje SDK-a v0.9.0, britanski engleski i provjera valjanosti

### Promijenjeno
- **Svi primjeri koda (Python, JavaScript, C#):** Ažurirano na API Foundry Local SDK-a v0.9.0 — ispravljeno `await catalog.getModel()` (nedostajalo je `await`), ažurirano `FoundryLocalManager` obrasci init, ispravljeno otkrivanje krajnje točke
- **Svi vodiči za laboratorijske vježbe (dijelovi 1–10):** Prerađeno na britanski engleski (colour, catalogue, optimised itd.)
- **Svi laboratorijski vodiči:** Ažurirani primjeri koda za SDK kako bi odgovarali API-ju verzije v0.9.0
- **Svi laboratorijski vodiči:** Ažurirane tablice API-ja i blokovi koda za vježbe
- **Važan popravak za JavaScript:** Dodano nedostajuće `await` na `catalog.getModel()` — vratilo je objekt `Promise` a ne `Model` objekt, što je uzrokovalo tihe pogreške u daljnjoj obradi

### Provjereno
- Svi primjeri za Python uspješno se izvode uz uslugu Foundry Local
- Svi primjeri za JavaScript uspješno se izvode (Node.js 18+)
- C# projekt se izgrađuje i izvodi na .NET 9.0 (kompatibilnost unaprijed iz sklopa SDK-a za net8.0)
- 29 datoteka izmijenjeno je i provjereno u cijeloj radionici

---

## Kazalo datoteka

| Datoteka | Datum posljednjeg ažuriranja | Opis |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Proširen katalog modela |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nove vježbe 7–10, proširene tablice API-ja |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nova vježba 4 (ChatClient), ažurirani zaključci |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britanski engleski |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britanski engleski |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britanski engleski |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britanski engleski |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Dijagram Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britanski engleski |
| `labs/part10-custom-models.md` | 2026-03-11 | Dijagram Mermaid, Workshop Complete premješten u 11. dio |
| `labs/part11-tool-calling.md` | 2026-03-11 | Novi laboratorij, dijagrami Mermaid, odjeljak Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Novo: primjer pozivanja alata |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Novo: primjer pozivanja alata |
| `csharp/ToolCalling.cs` | 2026-03-10 | Novo: primjer pozivanja alata |
| `csharp/Program.cs` | 2026-03-10 | Dodana naredba `toolcall` CLI-ja |
| `README.md` | 2026-03-10 | 11. dio, struktura projekta |
| `AGENTS.md` | 2026-03-10 | Pozivanje alata + konvencije ChatClienta |
| `KNOWN-ISSUES.md` | 2026-03-11 | Uklonjen riješeni problem #7, preostalo je 6 otvorenih problema |
| `csharp/csharp.csproj` | 2026-03-11 | Međuplatformski TFM, WinML/uvjetne reference osnovnog SDK-a |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Međuplatformski TFM, automatsko otkrivanje RID-a |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Međuplatformski TFM, automatsko otkrivanje RID-a |
| `csharp/BasicChat.cs` | 2026-03-11 | Uklonjeno zaobilazno rješenje s try/i catch za NPU |
| `csharp/SingleAgent.cs` | 2026-03-11 | Uklonjeno zaobilazno rješenje s try/i catch za NPU |
| `csharp/MultiAgent.cs` | 2026-03-11 | Uklonjeno zaobilazno rješenje s try/i catch za NPU |
| `csharp/RagPipeline.cs` | 2026-03-11 | Uklonjeno zaobilazno rješenje s try/i catch za NPU |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Uklonjeno zaobilazno rješenje s try/i catch za NPU |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Međuplatformski primjer .csproj |
| `AGENTS.md` | 2026-03-11 | Ažurirani C# paketi i pojedinosti o TFM-u |
| `CHANGELOG.md` | 2026-03-11 | Ova datoteka |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->