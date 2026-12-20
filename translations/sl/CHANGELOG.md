# Dnevnik sprememb — Foundry Local Workshop

Vse pomembne spremembe te delavnice so dokumentirane spodaj.

---

## Neobjavljeno — osvežitev SDK-ja in delavnice

### Spremenjeno
- Migrirani so bili vzorci Python, JavaScript in C# ter zaledni sistemi Zava na trenutne API-je SDK-ja Foundry Local, vključno s povezovalnikom Python Agent Framework in izvornimi zvočnimi sejami.
- Posodobljeni so bili predpogoji delavnice na Python 3.11–3.14, Node.js 22+ in .NET 10; zahteve za izvajalnik paketa JavaScript so bile usklajene.
- Osvežena so bila angleška navodila za laboratorijske vaje in README z aktualnimi ukazi CLI, odkrivanjem zmožnosti modelov, življenjskim ciklom SDK-ja in registracijo modelov po meri.
- Pojasnjeno je bilo, katere zgodovinske znane težave je treba še preveriti z aktualnimi različicami SDK-ja in strojno opremo.
- Dodano je bilo poročilo o preverjanju, obnovljene pa so bile vodene vaje za SDK in agente.
- Skripta za preverjanje NPU-ja ni več odvisna od določene kopije repozitorija ali opisa strojne opreme.
- Za glavni projekt C# je bila izbrana različica Agent Framework 1.28.0, ta različica pa je navedena v laboratorijski vaji za enega agenta.
- SDK JavaScript je bil posodobljen na 2.5.0, za klepet in prepisovanje pa se uporabljajo izvorne seje.

### Popravljeno
- V vseh vzorcih za vrednotenje je zagotovljena dosledna obravnava nepričakovanih odgovorov ocenjevalnika brez izmišljanja privzetih ocen.
- Povezava do nedostopnih receptov Olive je bila zamenjana z delujočo povezavo do dokumentacije Olive.
- Popravljena je bila pot do skupnega uporabniškega vmesnika Zava v spletnem strežniku JavaScript.
- Povezava do informacij o platformi je bila posodobljena, ker se je spremenilo sidro v izvornem viru.
- Na novo ustvarjene vzorčne datoteke WAV in različice lokalnih datotek okolja so zdaj prezrte.
- Manjkajoče ali prazne ustvarjene zvočne datoteke so zdaj prijavljene kot napake, obstoječe datoteke pa se štejejo ločeno.
- Odpravljene so bile napake lint v vzorcih Python in zaključnem projektu.
- Dogodki za revizije zaključnega projekta Python in končno vrednotenje so ustrezno oblikovani kot NDJSON.
- Neveljavne odločitve urejevalnika zaključnega projekta so zavrnjene, namesto da bi bile obravnavane kot sprejem.
- Zvok PCM iz datotek WAV z razširjenimi ali dodatnimi bloki RIFF se ohrani v vzorcih JavaScript in C# za prepisovanje.
- Popravljeni so številka dela, trajanja in navodila za ustvarjanje v vodniku po vzorčnih zvočnih datotekah.

---

## 2026-03-11 — 12. in 13. del, spletni uporabniški vmesnik, prenova Whisper, WinML/popravek QNN in preverjanje

### Dodano
- **12. del: Izdelava spletnega uporabniškega vmesnika za Zava Creative Writer** — nov vodnik za laboratorijsko vajo (`labs/part12-zava-ui.md`) z vajami o pretakanju NDJSON, brskalniku `ReadableStream`, sprotnih značkah stanja agenta in sprotnem pretakanju besedila članka
- **13. del: Delavnica je zaključena** — nov povzetek laboratorijskih vaj (`labs/part13-workshop-complete.md`) s povzetkom vseh 12 delov, nadaljnjimi zamislimi in povezavami do virov
- **uporabniški vmesnik Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — skupni vmesnik HTML/CSS/JS, ki ga uporabljajo vsi trije zaledni sistemi
- **Spletni strežnik JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — nov spletni strežnik v slogu Express, ki ovija orkestrator za dostop prek brskalnika
- **zaledni sistem ASP.NET Core za C# zaledni sistem ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` in `ZavaCreativeWriterWeb.csproj` — nov projekt minimalnega API-ja, ki ponuja uporabniški vmesnik in pretaka NDJSON
- **Ustvarjalnik zvočnih vzorcev:** `samples/audio/generate_samples.py` — skripta za TTS brez povezave, ki uporablja `pyttsx3` za ustvarjanje datotek WAV z motivi Zava za 9. del
- **Zvočni vzorec:** `samples/audio/zava-full-project-walkthrough.wav` — nov daljši zvočni vzorec za preizkušanje prepisovanja
- **Skripta za preverjanje:** `validate-npu-workaround.ps1` — samodejna skripta PowerShell za preverjanje rešitve za NPU/QNN v vseh vzorcih C# vzorcih
- **Datoteke SVG z diagrami Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Podpora za več platform v WinML:** Vse tri datoteke C# `.csproj` datoteke (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) zdaj uporabljajo pogojni TFM in medsebojno izključujoče se sklice na pakete za podporo več platformam. V sistemu Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (nadmnožica, ki vključuje vtičnik QNN EP). V sistemih, ki niso Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (osnovni SDK). Trdo kodirani `win-arm64` RID v projektih Zava je bil zamenjan s samodejnim zaznavanjem. Zaobidena je bila prehodna odvisnost, ki izključuje izvorna sredstva iz `Microsoft.ML.OnnxRuntime.Gpu.Linux` ki vsebuje napačen sklic na win-arm64. Prejšnja rešitev NPU s try/catch je bila odstranjena iz vseh sedmih datotek C# datotek.

### Spremenjeno
- **9. del (Whisper):** Obsežna prenova — JavaScript zdaj uporablja vgrajeno funkcijo SDK-ja `AudioClient` (`model.createAudioClient()`) namesto ročnega sklepanja z ONNX Runtime; opisi arhitekture, primerjalne tabele in diagrami cevovoda so bili posodobljeni tako, da odražajo pristop JS/C# `AudioClient` v primerjavi s pristopom Python ONNX Runtime
- **11. del:** Posodobljene so navigacijske povezave (zdaj vodijo na 12. del); dodani so bili izrisani diagrami SVG za potek klicanja orodij in zaporedje
- **10. del:** Navigacija je posodobljena tako, da vodi prek 12. dela, namesto da bi se delavnica tam končala
- **Python Whisper (`foundry-local-whisper.py`):** Razširjen z dodatnimi zvočnimi vzorci in izboljšano obravnavo napak
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Prenovljen za uporabo `model.createAudioClient()` z `audioClient.transcribe()` namesto ročnih sej ONNX Runtime
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Posodobljen za ponujanje statičnih datotek uporabniškega vmesnika poleg API-ja
- **Konzola Zava C# konzola (`zava-creative-writer-local/src/csharp/Program.cs`):** Odstranjena je bila rešitev za NPU (zdaj je to urejeno s paketom WinML)
- **README.md:** Dodano je poglavje za 12. del s tabelami vzorčnih kod in dodatki za zaledne sisteme; dodano je poglavje za 13. del; posodobljeni so učni cilji in struktura projekta
- **KNOWN-ISSUES.md:** Odpravljena težava Issue #7 (C# različica modela SDK za NPU — zdaj je to urejeno s paketom WinML). Preostale težave so bile preštevilčene na #1–#6. Podrobnosti okolja so bile posodobljene z .NET SDK 10.0.104
- **AGENTS.md:** Drevo strukture projekta je bilo posodobljeno z novimi vnosi `zava-creative-writer-local` vnosi (`ui/`, `csharp-web/`, `server.mjs`); posodobljeni so bili ključni paketi C# ter podrobnosti o pogojnem TFM
- **laboratorijske vaje/part2-foundry-local-sdk.md:** Posodobljen je bil `.csproj` primer, ki zdaj prikazuje celoten vzorec za več platform s pogojnim TFM, medsebojno izključujočimi se sklici na pakete in pojasnjevalno opombo

### Preverjeno
- Vsi trije projekti C# projekti (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) se uspešno zgradijo v sistemu Windows ARM64
- Vzorec klepeta (`dotnet run chat`): model se naloži kot `phi-3.5-mini-instruct-qnn-npu:1` prek WinML/QNN — različica za NPU se naloži neposredno brez nadomestnega izvajanja na CPE
- Vzorec agenta (`dotnet run agent`): deluje od začetka do konca z večizmenjalnim pogovorom, izhodna koda 0
- Foundry Local CLI v0.8.117 in SDK v0.9.0 v okolju .NET SDK 9.0.312

---

## 2026-03-11 — popravki kode, čiščenje modelov, diagrami Mermaid in preverjanje

### Popravljeno
- **Vseh 21 vzorcev kode (7 Python, 7 JavaScript, 7 C#):** Dodano je bilo `model.unload()` / `unload_model()` / `model.UnloadAsync()` čiščenje ob izhodu za odpravo opozoril o uhajanju pomnilnika OGA (Znana težava #4)
- **csharp/WhisperTranscription.cs:** Krhka `AppContext.BaseDirectory` relativna pot je bila zamenjana s potjo `FindSamplesDirectory()` ki se vzpenja po imenikih in poišče `samples/audio` zanesljivo (Znana težava #7)
- **csharp/csharp.csproj:** Trdo kodirani `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` je bil zamenjan z nadomestnim samodejnim zaznavanjem, ki uporablja `$(NETCoreSdkRuntimeIdentifier)` tako da `dotnet run` deluje na kateri koli platformi brez zastavice `-r` zastavice ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Spremenjeno
- **8. del:** Zanka ponavljanja na podlagi evalvacije je bila pretvorjena iz diagrama z okviri ASCII v izrisano sliko SVG
- **10. del:** Diagram cevovoda za prevajanje je bil pretvorjen iz puščic ASCII v izrisano sliko SVG
- **11. del:** Diagrami poteka klicanja orodij in zaporedja so bili pretvorjeni v izrisane slike SVG
- **10. del:** Razdelek »Delavnica je zaključena!« je bil prestavljen v 11. del (zadnjo laboratorijsko vajo); nadomeščen je bil s povezavo »Naslednji koraki«
- **KNOWN-ISSUES.md:** Vse težave so bile znova preverjene glede na CLI v0.8.117. Odpravljene težave so bile odstranjene: uhajanje pomnilnika OGA (dodano je bilo čiščenje), pot Whisper (FindSamplesDirectory), dolgotrajno izvajanje sklepanja HTTP 500 (ni bilo mogoče ponoviti, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice omejitve (zdaj deluje z `"required"` in izrecno izbiro funkcije v qwen2.5-0.5b). Težava JS Whisper je bila posodobljena — vse datoteke zdaj vračajo prazen/binarni izhod (regresija iz v0.9.x, resnost je bila zvišana na »visoka«). Posodobljen #4 C# RID z rešitvijo za samodejno zaznavanje in [#497](https://github.com/microsoft/Foundry-Local/issues/497) povezava. Ostaja 7 odprtih težav.
- **javascript/foundry-local-whisper.mjs:** Popravljeno je bilo ime spremenljivke za čiščenje (`whisperModel` → `model`)

### Preverjeno
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — uspešno zagnan s čiščenjem
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — uspešno zagnan s čiščenjem
- C#: `dotnet build` se uspešno izvede brez opozoril in napak (cilj net9.0)
- Vseh 7 datotek Python uspešno prestane `py_compile` preverjanje sintakse
- Vseh 7 datotek JavaScript uspešno prestane `node --check` preverjanje sintakse

---

## 2026-03-10 — 11. del: klicanje orodij, razširitev API-ja SDK-ja in pokritost modelov

### Dodano
- **11. del: Klicanje orodij z lokalnimi modeli** — nov vodnik za laboratorijsko vajo (`labs/part11-tool-calling.md`) z osmimi vajami o shemah orodij, večizmenjalnem poteku, večkratnih klicih orodij, orodjih po meri, klicanju orodij ChatClient in `tool_choice`
- **vzorec Python:** `python/foundry-local-tool-calling.py` — klicanje orodij z uporabo `get_weather`/`get_population` orodij z OpenAI SDK
- **vzorec JavaScript:** `javascript/foundry-local-tool-calling.mjs` — klicanje orodij z uporabo izvornega `ChatClient` (`model.createChatClient()`)
- **vzorca C# vzorca:** `csharp/ToolCalling.cs` — klicanje orodij z uporabo `ChatTool.CreateFunctionTool()` z OpenAI C# SDK
- **2. del, vaja 7:** Izvorna `ChatClient` — `model.createChatClient()` (JS) in `model.GetChatClientAsync()` (C#) kot alternativi za OpenAI SDK
- **2. del, vaja 8:** Različice modelov in izbira strojne opreme — `selectVariant()`, `variants`, tabela različic za NPU (7 modelov)
- **2. del, vaja 9:** Nadgradnje modelov in osvežitev kataloga — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **2. del, vaja 10:** Modeli za sklepanje — `phi-4-mini-reasoning` z `<think>` primeri razčlenjevanja oznak
- **3. del, vaja 4:** `createChatClient` kot alternativa za OpenAI SDK, z dokumentacijo vzorca povratnega klica za pretakanje
- **AGENTS.md:** Dodane so bile konvencije kodiranja za klicanje orodij, ChatClient in modele za sklepanje

### Spremenjeno
- **1. del:** Razširjen katalog modelov — dodani phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **2. del:** Razširjene referenčne tabele API-ja — dodani `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **2. del:** Vaje 7–9 so bile preštevilčene v 10–13, da so se lahko dodale nove vaje
- **3. del:** Tabela ključnih ugotovitev je bila posodobljena in vključuje izvorni ChatClient
- **README.md:** Dodano je poglavje za 11. del s tabelo vzorčne kode; dodan je učni cilj #11; posodobljeno je drevo strukture projekta
- **csharp/Program.cs:** Dodan je bil primer `toolcall` v usmerjevalnik CLI, posodobljeno pa je bilo tudi besedilo pomoči

---

## 2026-03-09 — posodobitev SDK-ja v0.9.0, britanska angleščina in preverjanje

### Spremenjeno
- **Vsi vzorci kode (Python, JavaScript, C#):** Posodobljeno na API Foundry Local SDK v0.9.0 — popravljeno `await catalog.getModel()` (ni bilo vključeno `await`), posodobljeno `FoundryLocalManager` začetne vzorce, popravljeno odkrivanje končne točke
- **Vsi vodniki za laboratorijske vaje (deli 1–10):** Pretvorjeno v britansko angleščino (colour, catalogue, optimised itd.)
- **Vsi laboratorijski vodiči:** Posodobljeni primeri kode SDK, da ustrezajo API-ju v0.9.0
- **Vsi laboratorijski vodiči:** Posodobljene referenčne tabele API-ja in kodni bloki vaj
- **Kritični popravek JavaScripta:** Dodano manjkajoče `await` v `catalog.getModel()` — vrnilo je `Promise` ne pa `Model` objekt, kar je povzročalo tihe napake v nadaljnjih korakih

### Preverjeno
- Vsi vzorci Python se uspešno izvajajo z lokalno storitvijo Foundry
- Vsi vzorci JavaScript se uspešno izvajajo (Node.js 18+)
- C# projekt se gradi in izvaja v .NET 9.0 (združljivost za naprej s sklopom SDK za net8.0)
- 29 datotek je bilo spremenjenih in preverjenih v celotni delavnici

---

## Kazalo datotek

| Datoteka | Zadnja posodobitev | Opis |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Razširjen katalog modelov |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nove vaje 7–10, razširjene tabele API-ja |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nova vaja 4 (ChatClient), posodobljeni povzetki |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britanska angleščina |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britanska angleščina |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britanska angleščina |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britanska angleščina |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagram Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britanska angleščina |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagram Mermaid, »Delavnica zaključena« premaknjeno v 11. del |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nov laboratorij, diagrami Mermaid, razdelek »Delavnica zaključena« |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Novo: vzorec klicanja orodij |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Novo: vzorec klicanja orodij |
| `csharp/ToolCalling.cs` | 2026-03-10 | Novo: vzorec klicanja orodij |
| `csharp/Program.cs` | 2026-03-10 | Dodana `toolcall` ukaz CLI |
| `README.md` | 2026-03-10 | 11. del, struktura projekta |
| `AGENTS.md` | 2026-03-10 | Klicanje orodij + konvencije ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Odstranjena odpravljena težava #7, ostaja 6 odprtih težav |
| `csharp/csharp.csproj` | 2026-03-11 | Večplatformski TFM, WinML/pogojne reference osnovnega SDK-ja |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Večplatformski TFM, samodejno zaznavanje RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Večplatformski TFM, samodejno zaznavanje RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Odstranjena rešitev z NPU/try-catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Odstranjena rešitev z NPU/try-catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Odstranjena rešitev z NPU/try-catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Odstranjena rešitev z NPU/try-catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Odstranjena rešitev z NPU/try-catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Večplatformski primer .csproj |
| `AGENTS.md` | 2026-03-11 | Posodobljen C# paketi in podrobnosti TFM |
| `CHANGELOG.md` | 2026-03-11 | Ta datoteka |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->