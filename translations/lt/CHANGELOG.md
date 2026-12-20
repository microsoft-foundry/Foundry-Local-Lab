# Pakeitimų žurnalas — „Foundry Local Workshop“

Toliau dokumentuojami visi svarbūs šio praktinio seminaro pakeitimai.

---

## Dar neišleista — SDK ir praktinio seminaro atnaujinimas

### Pakeista
- Perkelti Python, JavaScript ir C# pavyzdžiai bei „Zava“ vidinės sistemos į dabartines „Foundry Local SDK“ API, įskaitant „Python Agent Framework“ jungtį ir vietines garso sesijas.
- Atnaujinti praktinio seminaro reikalavimai: Python 3.11–3.14, Node.js 22+ ir .NET 10; suderinti „JavaScript“ paketo „engine“ reikalavimai.
- Atnaujinti praktinių darbų vadovai anglų kalba ir README, kad atitiktų dabartines CLI komandas, modelių galimybių aptikimą, SDK gyvavimo ciklą ir pasirinktinių modelių registravimą.
- Patikslinta, kurias istorines žinomas problemas dar reikia patikrinti naudojant dabartines SDK versijas ir aparatinę įrangą.
- Pridėta patvirtinimo ataskaita ir atkurtos nuoseklios SDK bei agentų užduotys.
- NPU patvirtinimo scenarijus nepriklauso nuo konkrečios saugyklos kopijos ir aparatinės įrangos aprašo.
- Pagrindiniam C pasirinkta „Agent Framework“ 1.28.0# projektui; versija nurodyta vieno agento praktiniame darbe.
- „JavaScript“ SDK atnaujintas iki 2.5.0; pokalbiams ir transkripcijai naudojamos vietinės sesijos.

### Ištaisyta
- Visuose vertinimo pavyzdžiuose vienodai apdorojami netikėti vertintojo atsakymai, neišgalvojant numatytųjų balų.
- Nebeveikiančios nuorodos į „Olive“ receptus pakeistos pasiekiama „Olive“ dokumentacija.
- Pataisytas „JavaScript“ žiniatinklio serverio kelias į bendrą „Zava“ vartotojo sąsają.
- Atnaujinta platformos informacijos nuoroda, pasikeitus pradinei nuorodos žymai.
- Nepaisoma naujai sugeneruotų pavyzdinių WAV failų ir vietinių aplinkos failų variantų.
- Trūkstami arba tušti sugeneruoti garso failai pateikiami kaip klaidos, o esami failai skaičiuojami atskirai.
- Ištaisytos Python pavyzdžių ir baigiamojo praktinio darbo lint klaidos.
- Python baigiamojo praktinio darbo taisymo ir galutinio vertinimo įvykiai tinkamai pateikiami NDJSON formatu.
- Atmetami netinkami baigiamojo praktinio darbo rengyklės sprendimai, užuot laikant juos patvirtinimu.
- „JavaScript“ ir C# transkripcijos pavyzdžiuose išsaugomas WAV failų PCM garsas, jei juose yra išplėstinių arba papildomų RIFF blokų.
- Pataisytas garso pavyzdžių vadovo dalies numeris, trukmės ir generavimo instrukcijos.

---

## 2026-03-11 — 12 ir 13 dalys, žiniatinklio sąsaja, „Whisper“ perrašymas, „WinML“/QNN pataisa ir patvirtinimas

### Pridėta
- **12 dalis. „Zava Creative Writer“ žiniatinklio sąsajos kūrimas** — naujas praktinio darbo vadovas (`labs/part12-zava-ui.md`) su NDJSON srautinio perdavimo, naršyklės `ReadableStream`tiesioginių agento būsenos ženklelių ir realiojo laiko straipsnio teksto srautinio perdavimo pratimais
- **13 dalis. Praktinis seminaras baigtas** — nauja apibendrinamoji praktinio darbo dalis (`labs/part13-workshop-complete.md`) su visų 12 dalių apžvalga, tolesnių idėjų ir išteklių nuorodomis
- **„Zava“ vartotojo sąsajos priekinė dalis:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — bendra paprasta HTML/CSS/JS naršyklės sąsaja, kuria naudojasi visos trys vidinės sistemos
- **„JavaScript“ HTTP serveris:** `zava-creative-writer-local/src/javascript/server.mjs` — naujas „Express“ tipo HTTP serveris, apgaubiantis orkestratorių, kad jį būtų galima pasiekti naršyklėje
- **C# „ASP.NET Core“ vidinė sistema:** `zava-creative-writer-local/src/csharp-web/Program.cs` ir `ZavaCreativeWriterWeb.csproj` — naujas minimalios API projektas, teikiantis vartotojo sąsają ir srautiniu būdu perduodantis NDJSON
- **Garso pavyzdžių generatorius:** `samples/audio/generate_samples.py` — neprisijungus veikiantis TTS scenarijus, naudojantis `pyttsx3` „Zava“ tematikos WAV failams generuoti 9 daliai
- **Garso pavyzdys:** `samples/audio/zava-full-project-walkthrough.wav` — naujas ilgesnis garso pavyzdys transkripcijai išbandyti
- **Patvirtinimo scenarijus:** `validate-npu-workaround.ps1` — automatinis „PowerShell“ scenarijus, skirtas NPU/QNN sprendimui apeiti visus C# pavyzdžius
- **„Mermaid“ diagramų SVG failai:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **„WinML“ kelių platformų palaikymas:** Visuose 3 C# `.csproj` failuose (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) dabar naudojamos sąlyginės TFM reikšmės ir viena kitą išskiriančios paketų nuorodos, kad būtų palaikomos kelios platformos. „Windows“ sistemoje: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset paketas, kuriame yra QNN EP papildinys). Ne „Windows“ sistemose: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (bazinis SDK). „Zava“ projektuose užkoduotas `win-arm64` RID pakeistas automatiniu aptikimu. Taikant priklausomybės sprendimo aplinkkelį išskiriami vietiniai ištekliai iš `Microsoft.ML.OnnxRuntime.Gpu.Linux` paketo, kuriame yra neveikianti win-arm64 nuoroda. Ankstesnis NPU sprendimas naudojant try/catch pašalintas iš visų 7 C# failų.

### Pakeista
- **9 dalis („Whisper“):** Iš esmės perrašyta — dabar „JavaScript“ naudoja SDK integruotą `AudioClient` (`model.createAudioClient()`) vietoje rankinio „ONNX Runtime“ išvadų vykdymo; atnaujinti architektūros aprašai, palyginimo lentelės ir konvejerio diagramos, kad atspindėtų JS/C# `AudioClient` metodą, palyginti su Python „ONNX Runtime“ metodu
- **11 dalis:** Atnaujintos naršymo nuorodos (dabar nukreipia į 12 dalį); pridėtos sugeneruotos įrankių iškvietimo srauto ir sekos SVG diagramos
- **10 dalis:** Atnaujinta navigacija, kad vietoj praktinio seminaro pabaigos būtų nukreipiama į 12 dalį
- **Python „Whisper“ (`foundry-local-whisper.py`):** Išplėsta papildomais garso pavyzdžiais ir patobulintu klaidų apdorojimu
- **„JavaScript Whisper“ (`foundry-local-whisper.mjs`):** Perrašyta naudoti `model.createAudioClient()` su `audioClient.transcribe()` vietoje rankinių „ONNX Runtime“ sesijų
- **Python „FastAPI“ (`zava-creative-writer-local/src/api/main.py`):** Atnaujinta, kad greta API pateiktų ir statinius vartotojo sąsajos failus
- **„Zava“ C# konsolė (`zava-creative-writer-local/src/csharp/Program.cs`):** Pašalintas NPU sprendimas (dabar tai tvarko „WinML“ paketas)
- **README.md:** Pridėtas 12 dalies skyrius su kodų pavyzdžių lentelėmis ir vidinių sistemų papildymais; pridėtas 13 dalies skyrius; atnaujinti mokymosi tikslai ir projekto struktūra
- **KNOWN-ISSUES.md:** Pašalinta išspręsta problema #7 (C# SDK NPU modelio variantas — dabar tai tvarko „WinML“ paketas). Likusios problemos pernumeruotos į #1–#6. Atnaujinta aplinkos informacija: .NET SDK 10.0.104
- **AGENTS.md:** Atnaujintas projekto struktūros medis, įtraukiant naujus `zava-creative-writer-local` įrašus (`ui/`, `csharp-web/`, `server.mjs`); atnaujinti pagrindiniai C# paketai ir sąlyginės TFM detalės
- **praktiniai darbai/part2-foundry-local-sdk.md:** Atnaujintas `.csproj` pavyzdys, kad parodytų visą kelių platformų šabloną su sąlygine TFM, viena kitą išskiriančiomis paketų nuorodomis ir paaiškinamąja pastaba

### Patvirtinta
- Visi 3 C# projektai (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) sėkmingai kompiliuojami „Windows ARM64“ sistemoje
- Pokalbio pavyzdys (`dotnet run chat`): modelis įkeliamas kaip `phi-3.5-mini-instruct-qnn-npu:1` per „WinML“/QNN — NPU variantas įkeliamas tiesiogiai, nenaudojant atsarginio CPU
- Agento pavyzdys (`dotnet run agent`): veikia nuo pradžios iki pabaigos su kelių ėjimų pokalbiu, išėjimo kodas 0
- „Foundry Local CLI“ v0.8.117 ir SDK v0.9.0 su .NET SDK 9.0.312

---

## 2026-03-11 — kodo pataisos, modelių tvarkymas, „Mermaid“ diagramos ir patvirtinimas

### Ištaisyta
- **Visi 21 kodo pavyzdžiai (7 Python, 7 JavaScript, 7 C#):** Pridėtas `model.unload()` / `unload_model()` / `model.UnloadAsync()` išvalymas išeinant, siekiant pašalinti OGA atminties nutekėjimo įspėjimus (Žinoma problema #4)
- **csharp/WhisperTranscription.cs:** Trapus `AppContext.BaseDirectory` santykinis kelias pakeistas į `FindSamplesDirectory()` kuris kyla aukštyn katalogų medžiu, kad surastų `samples/audio` patikimai (Žinoma problema #7)
- **csharp/csharp.csproj:** Užkoduota reikšmė `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` pakeista automatiniu aptikimu su atsargine parinktimi, naudojant `$(NETCoreSdkRuntimeIdentifier)` kad `dotnet run` veiktų bet kurioje platformoje be `-r` žymos ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Pakeista
- **8 dalis:** ASCII langelių diagrama paremtas vertinimo iteracijų ciklas pakeistas sugeneruotu SVG vaizdu
- **10 dalis:** ASCII rodyklių kompiliavimo konvejerio diagrama pakeista sugeneruotu SVG vaizdu
- **11 dalis:** Įrankių iškvietimo srauto ir sekos diagramos pakeistos sugeneruotais SVG vaizdais
- **10 dalis:** Skyrius „Praktinis seminaras baigtas!“ perkeltas į 11 dalį (paskutinį praktinį darbą); vietoj jo pridėta nuoroda „Tolesni žingsniai“
- **KNOWN-ISSUES.md:** Visos problemos pakartotinai patikrintos naudojant CLI v0.8.117. Pašalintos išspręstos problemos: OGA atminties nutekėjimas (pridėtas išvalymas), „Whisper“ kelias (FindSamplesDirectory), ilgalaikis HTTP 500 vykdant išvadas (nepavyko atkartoti, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice apribojimai (dabar veikia su `"required"` ir konkretaus funkcionalumo parinkimu naudojant qwen2.5-0.5b). Atnaujinta JS „Whisper“ problema — dabar visi failai grąžina tuščią/dvejetainę išvestį (nuo v0.9.x atsiradęs regresijos atvejis, sunkumas padidintas iki „Major“). Atnaujintas #4 C# RID naudojant automatinio aptikimo sprendimą ir [#497](https://github.com/microsoft/Foundry-Local/issues/497) nuoroda. Liko 7 atviros problemos.
- **javascript/foundry-local-whisper.mjs:** Pataisytas išvalymo kintamojo pavadinimas (`whisperModel` → `model`)

### Patvirtinta
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — sėkmingai vykdomi su išvalymu
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — sėkmingai vykdomi su išvalymu
- C#: `dotnet build` sėkmingai vykdomas, 0 įspėjimų, 0 klaidų (net9.0 paskirties platforma)
- Visi 7 Python failai pereina `py_compile` sintaksės patikrą
- Visi 7 JavaScript failai pereina `node --check` sintaksės patikrą

---

## 2026-03-10 — 11 dalis: įrankių iškvietimas, SDK API išplėtimas ir modelių aprėptis

### Pridėta
- **11 dalis. Įrankių iškvietimas naudojant vietinius modelius** — naujas praktinio darbo vadovas (`labs/part11-tool-calling.md`) su 8 užduotimis apie įrankių schemas, kelių ėjimų eigą, kelis įrankių iškvietimus, pasirinktinius įrankius, „ChatClient“ įrankių iškvietimą ir `tool_choice`
- **Python pavyzdys:** `python/foundry-local-tool-calling.py` — įrankių iškvietimas naudojant `get_weather`/`get_population` įrankius per „OpenAI SDK“
- **JavaScript pavyzdys:** `javascript/foundry-local-tool-calling.mjs` — įrankių iškvietimas naudojant SDK savąjį `ChatClient` (`model.createChatClient()`)
- **C# pavyzdys:** `csharp/ToolCalling.cs` — įrankių iškvietimas naudojant `ChatTool.CreateFunctionTool()` su „OpenAI C“# SDK
- **2 dalies 7 užduotis:** Savasis `ChatClient` — `model.createChatClient()` (JS) ir `model.GetChatClientAsync()` (C#) kaip „OpenAI SDK“ alternatyvos
- **2 dalies 8 užduotis:** Modelių variantai ir aparatinės įrangos parinkimas — `selectVariant()`, `variants`, NPU variantų lentelė (7 modeliai)
- **2 dalies 9 užduotis:** Modelių naujiniai ir katalogo atnaujinimas — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **2 dalies 10 užduotis:** Samprotavimo modeliai — `phi-4-mini-reasoning` su `<think>` žymų analizės pavyzdžiais
- **3 dalies 4 užduotis:** `createChatClient` kaip „OpenAI SDK“ alternatyva, su srautinio perdavimo atgalinio iškvietimo šablono dokumentacija
- **AGENTS.md:** Pridėtos įrankių iškvietimo, „ChatClient“ ir samprotavimo modelių programavimo taisyklės

### Pakeista
- **1 dalis:** Išplėstas modelių katalogas — pridėti phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **2 dalis:** Išplėstos API nuorodų lentelės — pridėta `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **2 dalis:** Pratimai 7–9 pernumeruoti į 10–13, kad tilptų nauji pratimai
- **3 dalis:** Atnaujinta pagrindinių išvadų lentelė, įtraukiant savąjį „ChatClient“
- **README.md:** Pridėtas 11 dalies skyrius su kodų pavyzdžių lentele; pridėtas mokymosi tikslas #11; atnaujintas projekto struktūros medis
- **csharp/Program.cs:** Pridėtas `toolcall` atvejis CLI maršrutizatoriuje ir atnaujintas pagalbos tekstas

---

## 2026-03-09 — SDK v0.9.0 naujinimas, britų anglų kalba ir patvirtinimo etapas

### Pakeista
- **Visi kodų pavyzdžiai (Python, JavaScript, C#):** Atnaujinta pagal „Foundry Local SDK“ v0.9.0 API — pataisyta `await catalog.getModel()` (trūko `await`), atnaujinta `FoundryLocalManager` inicijavimo šablonai, pataisytas galinio taško aptikimas
- **Visi praktinių darbų vadovai (1–10 dalys):** Pritaikyta britų anglų kalbai (colour, catalogue, optimised ir kt.)
- **Visi laboratorijų vadovai:** Atnaujinti SDK kodo pavyzdžiai, kad atitiktų v0.9.0 API paviršių
- **Visi laboratorijų vadovai:** Atnaujintos API nuorodų lentelės ir pratimų kodo blokai
- **Kritinis JavaScript pataisymas:** Pridėtas trūkstamas `await` objekte `catalog.getModel()` — grąžino `Promise` o ne `Model` objektą, todėl tolesniuose etapuose klaidos įvyko tyliai

### Patvirtinta
- Visi Python pavyzdžiai sėkmingai veikia su Foundry Local paslauga
- Visi JavaScript pavyzdžiai sėkmingai veikia (Node.js 18+)
- C# projektas kompiliuojamas ir veikia su .NET 9.0 (suderinama pirmyn su net8.0 SDK rinkiniu)
- 29 failai pakeisti ir patikrinti visame praktiniame seminare

---

## Failų rodyklė

| Failas | Paskutinį kartą atnaujinta | Aprašymas |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Išplėstas modelių katalogas |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nauji 7–10 pratimai, išplėstos API lentelės |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Naujas 4 pratimas (ChatClient), atnaujintos pagrindinės išvados |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britų anglų kalba |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britų anglų kalba |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britų anglų kalba |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britų anglų kalba |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid diagrama |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britų anglų kalba |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid diagrama, skiltis „Seminaras baigtas“ perkelta į 11 dalį |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nauja laboratorija, Mermaid diagramos, skiltis „Seminaras baigtas“ |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Naujas: įrankių iškvietimo pavyzdys |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Naujas: įrankių iškvietimo pavyzdys |
| `csharp/ToolCalling.cs` | 2026-03-10 | Naujas: įrankių iškvietimo pavyzdys |
| `csharp/Program.cs` | 2026-03-10 | Pridėta `toolcall` CLI komanda |
| `README.md` | 2026-03-10 | 11 dalis, projekto struktūra |
| `AGENTS.md` | 2026-03-10 | Įrankių iškvietimo ir ChatClient konvencijos |
| `KNOWN-ISSUES.md` | 2026-03-11 | Pašalinta išspręsta problema #7, liko 6 neišspręstos problemos |
| `csharp/csharp.csproj` | 2026-03-11 | Tarpplatforminis TFM, WinML/bazinio SDK sąlyginės nuorodos |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Tarpplatforminis TFM, automatinis RID aptikimas |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Tarpplatforminis TFM, automatinis RID aptikimas |
| `csharp/BasicChat.cs` | 2026-03-11 | Pašalintas NPU try/catch apėjimo sprendimas |
| `csharp/SingleAgent.cs` | 2026-03-11 | Pašalintas NPU try/catch apėjimo sprendimas |
| `csharp/MultiAgent.cs` | 2026-03-11 | Pašalintas NPU try/catch apėjimo sprendimas |
| `csharp/RagPipeline.cs` | 2026-03-11 | Pašalintas NPU try/catch apėjimo sprendimas |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Pašalintas NPU try/catch apėjimo sprendimas |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Tarpplatforminis .csproj pavyzdys |
| `AGENTS.md` | 2026-03-11 | Atnaujinti C# paketų ir TFM informacija |
| `CHANGELOG.md` | 2026-03-11 | Šis failas |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->