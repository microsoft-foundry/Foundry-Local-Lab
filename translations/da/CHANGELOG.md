# Ændringslog — Foundry Local Workshop

Alle bemærkelsesværdige ændringer i denne workshop er dokumenteret nedenfor.

---

## Ikke udgivet — opdatering af SDK og workshop

### Ændret
- Migrerede Python-, JavaScript- og C# -eksemplerne og Zava-backends til de aktuelle Foundry Local SDK-API'er, herunder Python Agent Framework-forbindelsen og indbyggede lydsessioner.
- Opdaterede forudsætningerne for workshoppen til Python 3.11–3.14, Node.js 22+ og .NET 10 og tilpassede JavaScript-pakkens krav til engine-version.
- Opdaterede de engelske øvelsesvejledninger og README med aktuelle CLI-kommandoer, opdagelse af modelmuligheder, SDK-livscyklus og registrering af brugerdefinerede modeller.
- Præciserede, hvilke historiske kendte problemer der stadig skal valideres med aktuelle SDK-versioner og aktuel hardware.
- Tilføjede en valideringsrapport og genskabte guidede SDK- og agentøvelser.
- Gjorde NPU-valideringsscriptet uafhængigt af et bestemt checkout og en bestemt hardwarebeskrivelse.
- Valgte Agent Framework 1.28.0 til hovedprojektet i C# og noterede versionen i øvelsen om enkeltagenten.
- Opdaterede JavaScript SDK til 2.5.0 og brugte indbyggede sessioner til chat og transskription.

### Rettet
- Håndter uventede dommersvar ensartet på tværs af evaluerings-eksemplerne uden at opfinde standardscorer.
- Erstattede et utilgængeligt link til Olive-opskrifter med et fungerende link til Olive-dokumentationen.
- Rettede JavaScript-webserverens sti til den delte Zava-brugerflade.
- Opdaterede linket til platformoplysningerne, efter at ankeret i upstream-projektet blev ændret.
- Ignorer nyligt genererede WAV-eksempelfiler og lokale varianter af miljøfiler.
- Rapportér manglende eller tomme genererede lydfiler som fejl, og tæl eksisterende filer separat.
- Afhjælp lint-resultater i Python-eksemplerne og capstone-projektet.
- Sørg for, at revisions- og endelige evalueringshændelser i Python-capstone-projektet formateres korrekt som NDJSON.
- Afvis ugyldige beslutninger fra capstone-editoren i stedet for at behandle dem som accept.
- Bevar PCM-lyd fra WAV-filer med udvidede eller ekstra RIFF-chunks i JavaScript- og C# -transskriptionseksemplerne.
- Ret delnummeret, varighederne og genereringsvejledningen i lydguiden til eksemplerne.

---

## 2026-03-11 — Del 12 og 13, webbrugerflade, omskrivning af Whisper, WinML/QNN-rettelse og validering

### Tilføjet
- **Del 12: Opbygning af en webbrugerflade til Zava Creative Writer** — ny øvelsesvejledning (`labs/part12-zava-ui.md`) med øvelser om streaming af NDJSON, browserbaserede `ReadableStream`, live-statusmærker for agenter og streaming af artikeltekst i realtid
- **Del 13: Workshoppen er afsluttet** — ny opsummerende øvelse (`labs/part13-workshop-complete.md`) med en gennemgang af alle 12 dele, idéer til videre arbejde og links til ressourcer
- **Zava-brugerflade:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — delt, almindelig HTML-/CSS-/JS-browsergrænseflade, som alle tre backends bruger
- **JavaScript-HTTP-server:** `zava-creative-writer-local/src/javascript/server.mjs` — ny Express-lignende HTTP-server, der omslutter orkestratoren for at give adgang via browser
- **C# ASP.NET Core-backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` og `ZavaCreativeWriterWeb.csproj` — nyt minimal API-projekt, der leverer brugerfladen og streamer NDJSON
- **Generator til lydeksempler:** `samples/audio/generate_samples.py` — offline-TTS-script, der bruger `pyttsx3` til at generere WAV-filer med Zava-tema til del 9
- **Lydeksempel:** `samples/audio/zava-full-project-walkthrough.wav` — nyt, længere lydeksempel til test af transskription
- **Valideringsscript:** `validate-npu-workaround.ps1` — automatiseret PowerShell-script til validering af NPU-/QNN-løsningen på tværs af alle C# -eksempler
- **Mermaid-diagrammer som SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML-understøttelse på tværs af platforme:** Alle tre C# `.csproj` -filer (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) bruger nu betinget TFM og gensidigt udelukkende pakkehenvisninger for understøttelse på tværs af platforme. På Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset, der omfatter QNN EP-plugin). På andre platforme end Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (grundlæggende SDK). Den hardkodede `win-arm64` RID i Zava-projekter blev erstattet med automatisk registrering. En løsning på en transitiv afhængighed udelukker native assets fra `Microsoft.ML.OnnxRuntime.Gpu.Linux` som har en ødelagt win-arm64-reference. Den tidligere NPU-løsning med try/catch er fjernet fra alle syv C# -filer.

### Ændret
- **Del 9 (Whisper):** Større omskrivning — JavaScript bruger nu SDK'ets indbyggede `AudioClient` (`model.createAudioClient()`) i stedet for manuel ONNX Runtime-inferens; arkitekturbeskrivelser, sammenligningstabeller og pipeline-diagrammer er opdateret, så de afspejler JS-/C# `AudioClient` -tilgangen sammenlignet med Python-tilgangen med ONNX Runtime
- **Del 11:** Opdaterede navigationslinks (peger nu på del 12); tilføjede gengivne SVG-diagrammer over værktøjskaldsflow og sekvens
- **Del 10:** Opdaterede navigationen, så den går via del 12 i stedet for at afslutte workshoppen
- **Python Whisper (`foundry-local-whisper.py`):** Udvidet med flere lydeksempler og forbedret fejlhåndtering
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Omskrevet til at bruge `model.createAudioClient()` med `audioClient.transcribe()` i stedet for manuelle ONNX Runtime-sessioner
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Opdateret til at levere statiske UI-filer sammen med API'et
- **Zava C# -konsol (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU-løsningen fjernet (håndteres nu af WinML-pakken)
- **README.md:** Tilføjede afsnit om del 12 med tabeller over kodeeksempler og backendtilføjelser; tilføjede afsnit om del 13; opdaterede læringsmål og projektstruktur
- **KNOWN-ISSUES.md:** Fjernede løst problem #7 (C# SDK NPU-modelvariant — håndteres nu af WinML-pakken). Nummererede de resterende problemer om til #1–#6. Opdaterede miljøoplysningerne med .NET SDK 10.0.104
- **AGENTS.md:** Opdaterede projektstrukturtræet med nye `zava-creative-writer-local` poster (`ui/`, `csharp-web/`, `server.mjs`); opdaterede C# -nøglepakker og oplysninger om betinget TFM
- **øvelser/part2-foundry-local-sdk.md:** Opdaterede `.csproj` eksemplet, så det viser det fulde mønster på tværs af platforme med betinget TFM, gensidigt udelukkende pakkehenvisninger og en forklarende note

### Valideret
- Alle tre C# -projekter (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) bygges korrekt på Windows ARM64
- Chateksempel (`dotnet run chat`): modellen indlæses som `phi-3.5-mini-instruct-qnn-npu:1` via WinML/QNN — NPU-varianten indlæses direkte uden CPU-fallback
- Agenteksempel (`dotnet run agent`): kører fra start til slut med en samtale over flere ture, afslutningskode 0
- Foundry Local CLI v0.8.117 og SDK v0.9.0 på .NET SDK 9.0.312

---

## 2026-03-11 — Koderettelser, oprydning i modeller, Mermaid-diagrammer og validering

### Rettet
- **Alle 21 kodeeksempler (7 Python-, 7 JavaScript- og 7 C#):** Tilføjede `model.unload()` / `unload_model()` / `model.UnloadAsync()` oprydning ved afslutning for at afhjælpe advarsler om OGA-hukommelseslækager (Kendt problem #4)
- **csharp/WhisperTranscription.cs:** Erstattede skrøbelig `AppContext.BaseDirectory` relativ sti med `FindSamplesDirectory()` som går op gennem mapperne for at finde `samples/audio` pålideligt (Kendt problem #7)
- **csharp/csharp.csproj:** Erstattede hardkodet `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` med automatisk registrering som fallback ved hjælp af `$(NETCoreSdkRuntimeIdentifier)` så `dotnet run` fungerer på alle platforme uden `-r` flag ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Ændret
- **Del 8:** Konverterede den evalueringsdrevne iterationsløkke fra et ASCII-boksdiagram til et gengivet SVG-billede
- **Del 10:** Konverterede kompileringspipeline-diagrammet fra ASCII-pile til et gengivet SVG-billede
- **Del 11:** Konverterede diagrammerne over værktøjskaldsflow og sekvens til gengivne SVG-billeder
- **Del 10:** Flyttede afsnittet "Workshoppen er afsluttet!" til del 11 (det sidste øvelsesforløb); erstattede det med linket "Næste trin"
- **KNOWN-ISSUES.md:** Fuld genvalidering af alle problemer i forhold til CLI v0.8.117. Fjernede løste problemer: OGA-hukommelseslækage (oprydning tilføjet), Whisper-sti (FindSamplesDirectory), HTTP 500 ved vedvarende inferens (kunne ikke reproduceres, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice begrænsninger (fungerer nu med `"required"` og specifik funktionsmålretning på qwen2.5-0.5b). Opdaterede problemet med JS Whisper — nu returnerer alle filer tomt/binært output (regression fra v0.9.x, alvorligheden hævet til Major). Opdaterede #fire C# RID med løsning via automatisk registrering og [#497](https://github.com/microsoft/Foundry-Local/issues/497) link. Der er stadig syv åbne problemer.
- **javascript/foundry-local-whisper.mjs:** Rettede navnet på oprydningsvariablen (`whisperModel` → `model`)

### Valideret
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — køres korrekt med oprydning
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — køres korrekt med oprydning
- C#: `dotnet build` lykkes med 0 advarsler og 0 fejl (net9.0-mål)
- Alle syv Python-filer består `py_compile` syntakstjek
- Alle syv JavaScript-filer består `node --check` syntaksvalidering

---

## 2026-03-10 — Del 11: Værktøjskald, udvidelse af SDK-API og modeldækning

### Tilføjet
- **Del 11: Værktøjskald med lokale modeller** — ny øvelsesvejledning (`labs/part11-tool-calling.md`) med otte øvelser om værktøjsskemaer, flow over flere ture, flere værktøjskald, brugerdefinerede værktøjer, værktøjskald med ChatClient og `tool_choice`
- **Python-eksempel:** `python/foundry-local-tool-calling.py` — værktøjskald med `get_weather`/`get_population` værktøjer ved hjælp af OpenAI SDK
- **JavaScript-eksempel:** `javascript/foundry-local-tool-calling.mjs` — værktøjskald ved hjælp af SDK'ets indbyggede `ChatClient` (`model.createChatClient()`)
- **C# -eksempel:** `csharp/ToolCalling.cs` — værktøjskald ved hjælp af `ChatTool.CreateFunctionTool()` med OpenAI C# SDK
- **Del 2, øvelse 7:** Indbygget `ChatClient` — `model.createChatClient()` (JS) og `model.GetChatClientAsync()` (C#) som alternativer til OpenAI SDK
- **Del 2, øvelse 8:** Modelvarianter og valg af hardware — `selectVariant()`, `variants`, tabel over NPU-varianter (7 modeller)
- **Del 2, øvelse 9:** Modelopgraderinger og opdatering af kataloget — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Del 2, øvelse 10:** Reasoning-modeller — `phi-4-mini-reasoning` med `<think>` eksempler på parsing af tags
- **Del 3, øvelse 4:** `createChatClient` som alternativ til OpenAI SDK med dokumentation af mønsteret for streaming-callbacks
- **AGENTS.md:** Tilføjede kodningskonventioner for værktøjskald, ChatClient og reasoning-modeller

### Ændret
- **Del 1:** Udvidede modelkataloget — tilføjede phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Del 2:** Udvidede API-referencetabellerne — tilføjede `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Del 2:** Omnummererede øvelse 7-9 → 10-13 for at få plads til de nye øvelser
- **Del 3:** Opdaterede tabellen med de vigtigste pointer, så den omfatter indbygget ChatClient
- **README.md:** Tilføjede afsnit om del 11 med tabel over kodeeksempler; tilføjede læringsmål #11; opdaterede projektstrukturtræet
- **csharp/Program.cs:** Tilføjede `toolcall` case til CLI-routeren og opdaterede hjælpeteksten

---

## 2026-03-09 — Opdatering til SDK v0.9.0, britisk engelsk og valideringsrunde

### Ændret
- **Alle kodeeksempler (Python, JavaScript, C#):** Opdateret til Foundry Local SDK v0.9.0 API — rettede `await catalog.getModel()` (manglede `await`), opdaterede `FoundryLocalManager` init-mønstre og rettede endpoint-opdagelse
- **Alle øvelsesvejledninger (del 1-10):** Konverteret til britisk engelsk (colour, catalogue, optimised osv.)
- **Alle labvejledninger:** Opdaterede SDK-kodeeksempler, så de stemmer overens med API-overfladen i v0.9.0
- **Alle labvejledninger:** Opdaterede API-referencetabeller og kodeblokke til øvelser
- **Kritisk JavaScript-rettelse:** Tilføjede manglende `await` på `catalog.getModel()` — returnerede et `Promise` ikke et `Model` objekt, hvilket forårsagede skjulte fejl efterfølgende

### Valideret
- Alle Python-eksempler kører korrekt mod Foundry Local-tjenesten
- Alle JavaScript-eksempler kører korrekt (Node.js 18+)
- C# projektet kompileres og kører på .NET 9.0 (fremadkompatibel fra net8.0 SDK-samlingen)
- 29 filer ændret og valideret på tværs af workshoppen

---

## Filindeks

| Fil | Senest opdateret | Beskrivelse |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Udvidet modelkatalog |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nye øvelser 7-10, udvidede API-tabeller |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Ny øvelse 4 (ChatClient), opdaterede hovedpointer |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid-diagram |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + britisk engelsk |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid-diagram, Workshop Complete flyttet til del 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nyt lab, Mermaid-diagrammer, afsnit om Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Ny: eksempel på værktøjskald |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Ny: eksempel på værktøjskald |
| `csharp/ToolCalling.cs` | 2026-03-10 | Ny: eksempel på værktøjskald |
| `csharp/Program.cs` | 2026-03-10 | Tilføjede `toolcall` CLI-kommando |
| `README.md` | 2026-03-10 | Del 11, projektstruktur |
| `AGENTS.md` | 2026-03-10 | Værktøjskald + ChatClient-konventioner |
| `KNOWN-ISSUES.md` | 2026-03-11 | Fjernede løst problem #7, 6 åbne problemer tilbage |
| `csharp/csharp.csproj` | 2026-03-11 | Tværplatforms-TFM, WinML/betingede referencer til basis-SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Tværplatforms-TFM, automatisk registrering af RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Tværplatforms-TFM, automatisk registrering af RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Fjernede NPU try/catch-løsning |
| `csharp/SingleAgent.cs` | 2026-03-11 | Fjernede NPU try/catch-løsning |
| `csharp/MultiAgent.cs` | 2026-03-11 | Fjernede NPU try/catch-løsning |
| `csharp/RagPipeline.cs` | 2026-03-11 | Fjernede NPU try/catch-løsning |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Fjernede NPU try/catch-løsning |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Eksempel på tværplatforms-.csproj |
| `AGENTS.md` | 2026-03-11 | Opdaterede C# #-pakker og TFM-oplysninger |
| `CHANGELOG.md` | 2026-03-11 | Denne fil |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->