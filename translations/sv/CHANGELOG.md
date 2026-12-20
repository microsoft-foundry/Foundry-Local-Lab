# Ändringslogg — Foundry Local Workshop

Alla anmärkningsvärda ändringar i den här workshopen dokumenteras nedan.

---

## Ej släppt — uppdatering av SDK och workshop

### Ändrat
- Migrerade Python-, JavaScript- och C# exemplen och Zava-backendlösningarna till aktuella Foundry Local SDK-API:er, inklusive Python Agent Framework-anslutningen och inbyggda ljudsessioner.
- Uppdaterade förutsättningarna för workshopen till Python 3.11–3.14, Node.js 22+ och .NET 10, och anpassade kraven på JavaScript-paketens motorversion.
- Uppdaterade de engelska labbguiderna och README för aktuella CLI-kommandon, identifiering av modellfunktioner, SDK-livscykel och registrering av anpassade modeller.
- Förtydligade vilka historiska kända problem som fortfarande behöver valideras med aktuella SDK-versioner och aktuell maskinvara.
- Lade till en valideringsrapport och återställde guidade SDK- och agentövningar.
- Gjorde NPU-valideringsskriptet oberoende av en viss checkout och maskinvarubeskrivning.
- Valde Agent Framework 1.28.0 för huvudprojektet i C# och noterade versionen i labben för enskilda agenter.
- Uppdaterade JavaScript SDK till 2.5.0 och använde inbyggda sessioner för chatt och transkribering.

### Åtgärdat
- Hantera oväntade domarsvar konsekvent i utvärderingsexemplen utan att hitta på standardpoäng.
- Ersatte en otillgänglig länk till Olive-recept med den fungerande Olive-dokumentationen.
- Korrigerade JavaScript-webbserverns sökväg till det delade Zava-gränssnittet.
- Uppdaterade länken till plattformsinformationen efter att ankaret ändrats uppströms.
- Ignorera nyskapade WAV-exempelfiler och varianter av lokala miljöfiler.
- Rapportera saknade eller tomma genererade ljudfiler som fel och räkna befintliga filer separat.
- Åtgärdade lint-resultat i Python-exemplen och capstone-projektet.
- Se till att Python-capstone-projektets revisions- och slututvärderingshändelser formateras korrekt som NDJSON.
- Avvisa ogiltiga redigeringsbeslut i capstone-projektet i stället för att behandla dem som godkännanden.
- Bevara PCM-ljud från WAV-filer med utökade eller extra RIFF-segment i JavaScript- och C# transkriberingsexemplen.
- Korrigerade ljudexempelguidens delnummer, längder och instruktioner för generering.

---

## 2026-03-11 — Del 12 och 13, webbgränssnitt, Whisper-omskrivning, WinML/QNN-korrigering och validering

### Tillagt
- **Del 12: Skapa ett webbgränssnitt för Zava Creative Writer** — ny labbguide (`labs/part12-zava-ui.md`) med övningar om strömmande NDJSON, webbläsarbaserade `ReadableStream`märken för agentstatus i realtid och strömning av artikeltext i realtid
- **Del 13: Workshopen är slutförd** — ny sammanfattande labb (`labs/part13-workshop-complete.md`) med en sammanfattning av alla 12 delar, fler idéer och länkar till resurser
- **Zava-gränssnittets frontend:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — delat gränssnitt i vanlig HTML/CSS/JS-webbläsargränssnitt som används av alla tre backendlösningarna
- **JavaScript HTTP-server:** `zava-creative-writer-local/src/javascript/server.mjs` — ny HTTP-server i Express-stil som omsluter orkestreraren för webbläsarbaserad åtkomst
- **C# ASP.NET Core-backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` och `ZavaCreativeWriterWeb.csproj` — nytt minimalt API-projekt som visar gränssnittet och strömmar NDJSON
- **Ljudexempelgenerator:** `samples/audio/generate_samples.py` — offline-TTS-skript som använder `pyttsx3` för att generera Zava-tematiserade WAV-filer för del 9
- **Ljudexempel:** `samples/audio/zava-full-project-walkthrough.wav` — nytt längre ljudexempel för transkriberingstester
- **Valideringsskript:** `validate-npu-workaround.ps1` — automatiserat PowerShell-skript för att validera NPU-/QNN-lösningen för alla C# exempel
- **Mermaid-diagram i SVG-format:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML-stöd för flera plattformar:** Alla tre C# `.csproj` filer (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) använder nu villkorad TFM och ömsesidigt uteslutande paketreferenser för stöd på flera plattformar. I Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset som inkluderar QNN EP-pluginen). I andra operativsystem än Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (bas-SDK). Den hårdkodade `win-arm64` RID:en i Zava-projekten ersattes med automatisk identifiering. En lösning för ett transitivt beroende utesluter inbyggda tillgångar från `Microsoft.ML.OnnxRuntime.Gpu.Linux` som har en trasig win-arm64-referens. Den tidigare NPU-lösningen med try/catch har tagits bort från alla 7 C# filer.

### Ändrat
- **Del 9 (Whisper):** Stor omskrivning — JavaScript använder nu SDK:ns inbyggda `AudioClient` (`model.createAudioClient()`) i stället för manuell ONNX Runtime-inferens; arkitekturbeskrivningar, jämförelsetabeller och pipelinediagram uppdaterades för att återspegla JS-/C# `AudioClient` tillvägagångssättet jämfört med Python-tillvägagångssättet med ONNX Runtime
- **Del 11:** Uppdaterade navigeringslänkar (pekar nu på del 12); lade till renderade SVG-diagram för verktygsanropsflöde och sekvens
- **Del 10:** Uppdaterade navigeringen så att den leder via del 12 i stället för att avsluta workshopen
- **Python Whisper (`foundry-local-whisper.py`):** Utökades med fler ljudexempel och förbättrad felhantering
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Skrevs om för att använda `model.createAudioClient()` med `audioClient.transcribe()` i stället för manuella ONNX Runtime-sessioner
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Uppdaterades för att visa statiska gränssnittsfiler tillsammans med API:et
- **Zava C# konsol (`zava-creative-writer-local/src/csharp/Program.cs`):** Tog bort NPU-lösningen (hanteras nu av WinML-paketet)
- **README.md:** Lade till ett avsnitt om del 12 med tabeller över kodexempel och backendtillägg; lade till ett avsnitt om del 13; uppdaterade lärandemål och projektstruktur
- **KNOWN-ISSUES.md:** Tog bort löst problem #7 (C# SDK-variant av NPU-modell — hanteras nu av WinML-paketet). Numrerade om återstående problem till #1–#6. Uppdaterade miljöinformation med .NET SDK 10.0.104
- **AGENTS.md:** Uppdaterade trädet över projektstrukturen med nya `zava-creative-writer-local` poster (`ui/`, `csharp-web/`, `server.mjs`); uppdaterade viktiga C# paket och information om villkorad TFM
- **labbguider/part2-foundry-local-sdk.md:** Uppdaterade `.csproj` exemplet så att det visar hela mönstret för flera plattformar med villkorad TFM, ömsesidigt uteslutande paketreferenser och en förklarande notering

### Validerat
- Alla tre C# projekt (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) byggs utan problem på Windows ARM64
- Chatt-exempel (`dotnet run chat`): modellen läses in som `phi-3.5-mini-instruct-qnn-npu:1` via WinML/QNN — NPU-varianten läses in direkt utan CPU-reservlösning
- Agentexempel (`dotnet run agent`): körs från början till slut med en konversation i flera turer, avslutningskod 0
- Foundry Local CLI v0.8.117 och SDK v0.9.0 på .NET SDK 9.0.312

---

## 2026-03-11 — Kodkorrigeringar, modellrensning, Mermaid-diagram och validering

### Åtgärdat
- **Alla 21 kodexempel (7 Python, 7 JavaScript, 7 C#):** Lade till `model.unload()` / `unload_model()` / `model.UnloadAsync()` rensning vid avslut för att lösa varningar om OGA-minnesläckor (Känt problem #4)
- **csharp/WhisperTranscription.cs:** Ersatte den bräckliga `AppContext.BaseDirectory` relativa sökvägen med `FindSamplesDirectory()` som går uppåt genom katalogerna för att hitta `samples/audio` på ett tillförlitligt sätt (Känt problem #7)
- **csharp/csharp.csproj:** Ersatte hårdkodad `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` med automatisk identifiering som reservlösning via `$(NETCoreSdkRuntimeIdentifier)` så att `dotnet run` fungerar på alla plattformar utan `-r` flagga ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Ändrat
- **Del 8:** Konverterade den utvärderingsdrivna iterationsloopen från ett ASCII-rutdiagram till en renderad SVG-bild
- **Del 10:** Konverterade kompileringspipelinediagrammet från ASCII-pilar till en renderad SVG-bild
- **Del 11:** Konverterade diagrammen över verktygsanropsflöde och sekvens till renderade SVG-bilder
- **Del 10:** Flyttade avsnittet ”Workshopen är slutförd!” till del 11 (det sista labbet); ersatte det med länken ”Nästa steg”
- **KNOWN-ISSUES.md:** Fullständig omvalidering av alla problem mot CLI v0.8.117. Tog bort lösta problem: OGA-minnesläcka (rensning har lagts till), Whisper-sökväg (FindSamplesDirectory), HTTP 500 vid långvarig inferens (kunde inte återskapas, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice begränsningar (fungerar nu med `"required"` och riktad funktionsanvändning för qwen2.5-0.5b). Uppdaterade JS Whisper-problemet — alla filer returnerar nu tom/binärutdata (regression från v0.9.x, allvarlighetsgraden höjd till Major). Uppdaterade #4 C# RID med en lösning för automatisk identifiering och [#497](https://github.com/microsoft/Foundry-Local/issues/497) länk. 7 öppna problem återstår.
- **javascript/foundry-local-whisper.mjs:** Korrigerade namnet på rensningsvariabeln (`whisperModel` → `model`)

### Validerat
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — körs utan problem med rensning
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — körs utan problem med rensning
- C#: `dotnet build` lyckas med 0 varningar och 0 fel (net9.0-målet)
- Alla 7 Python-filer klarar `py_compile` syntaxkontrollen
- Alla 7 JavaScript-filer klarar `node --check` syntaxvalideringen

---

## 2026-03-10 — Del 11: Verktygsanrop, utökat SDK-API och modellstöd

### Tillagt
- **Del 11: Verktygsanrop med lokala modeller** — ny labbguide (`labs/part11-tool-calling.md`) med 8 övningar om verktygsscheman, flöden med flera turer, flera verktygsanrop, anpassade verktyg, verktygsanrop med ChatClient och `tool_choice`
- **Python-exempel:** `python/foundry-local-tool-calling.py` — verktygsanrop med `get_weather`/`get_population` verktyg via OpenAI SDK
- **JavaScript-exempel:** `javascript/foundry-local-tool-calling.mjs` — verktygsanrop med SDK:ns inbyggda `ChatClient` (`model.createChatClient()`)
- **C# exempel:** `csharp/ToolCalling.cs` — verktygsanrop med `ChatTool.CreateFunctionTool()` med OpenAI C# SDK
- **Del 2, övning 7:** Inbyggd `ChatClient` — `model.createChatClient()` (JS) och `model.GetChatClientAsync()` (C#) som alternativ till OpenAI SDK
- **Del 2, övning 8:** Modellvarianter och maskinvaruval — `selectVariant()`, `variants`, tabell över NPU-varianter (7 modeller)
- **Del 2, övning 9:** Modelluppgraderingar och uppdaterad katalog — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Del 2, övning 10:** Resonerande modeller — `phi-4-mini-reasoning` med `<think>` exempel på taggtolkning
- **Del 3, övning 4:** `createChatClient` som alternativ till OpenAI SDK, med dokumentation av mönster för strömningsåteranrop
- **AGENTS.md:** Lade till kodkonventioner för verktygsanrop, ChatClient och resonerande modeller

### Ändrat
- **Del 1:** Utökad modellkatalog — lade till phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Del 2:** Utökade API-referenstabeller — lade till `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Del 2:** Numrerade om övningarna 7–9 → 10–13 för att ge plats åt nya övningar
- **Del 3:** Uppdaterade tabellen med viktiga lärdomar så att den omfattar inbyggda ChatClient
- **README.md:** Lade till ett avsnitt om del 11 med en tabell över kodexempel; lade till lärandemål #11; uppdaterade trädet över projektstrukturen
- **csharp/Program.cs:** Lade till `toolcall` fall i CLI-routern och uppdaterade hjälptexten

---

## 2026-03-09 — Uppdatering till SDK v0.9.0, brittisk engelska och valideringsgenomgång

### Ändrat
- **Alla kodexempel (Python, JavaScript, C#):** Uppdaterades till Foundry Local SDK v0.9.0 API — korrigerade `await catalog.getModel()` (saknades `await`), uppdaterade `FoundryLocalManager` init-mönster och korrigerade endpoint-identifieringen
- **Alla labbguider (Delarna 1–10):** Konverterades till brittisk engelska (colour, catalogue, optimised med mera.)
- **Alla labbguider:** Uppdaterade SDK-kodexempel så att de stämmer med API-ytan i v0.9.0
- **Alla labbguider:** Uppdaterade API-referenstabeller och kodblock i övningarna
- **Kritisk JavaScript-korrigering:** Lade till saknad `await` på `catalog.getModel()` — returnerade ett `Promise` inte ett `Model` objekt, vilket orsakade tysta fel längre fram

### Validerat
- Alla Python-exempel körs utan problem mot Foundry Local-tjänsten
- Alla JavaScript-exempel körs utan problem (Node.js 18+)
- C# projektet byggs och körs på .NET 9.0 (framåtkompatibelt med SDK-sammansättningen från net8.0)
- 29 filer ändrade och validerade i hela workshopen

---

## Filförteckning

| Fil | Senast uppdaterad | Beskrivning |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Utökad modellkatalog |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nya övningar 7–10, utökade API-tabeller |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Ny övning 4 (ChatClient), uppdaterade viktigaste lärdomar |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + brittisk engelska |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + brittisk engelska |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + brittisk engelska |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + brittisk engelska |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid-diagram |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + brittisk engelska |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid-diagram, flyttade Workshop Complete till del 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nytt labb, Mermaid-diagram, avsnittet Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nytt: exempel på verktygsanrop |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nytt: exempel på verktygsanrop |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nytt: exempel på verktygsanrop |
| `csharp/Program.cs` | 2026-03-10 | Lade till `toolcall` CLI-kommando |
| `README.md` | 2026-03-10 | Del 11, projektstruktur |
| `AGENTS.md` | 2026-03-10 | Verktygsanrop + ChatClient-konventioner |
| `KNOWN-ISSUES.md` | 2026-03-11 | Tog bort löst ärende #7, 6 öppna ärenden återstår |
| `csharp/csharp.csproj` | 2026-03-11 | Plattformsoberoende TFM, WinML/villkorliga referenser till bas-SDK:n |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Plattformsoberoende TFM, automatisk identifiering av RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Plattformsoberoende TFM, automatisk identifiering av RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Tog bort NPU-försök/workaround med catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Tog bort NPU-försök/workaround med catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Tog bort NPU-försök/workaround med catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Tog bort NPU-försök/workaround med catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Tog bort NPU-försök/workaround med catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Exempel på plattformsoberoende .csproj |
| `AGENTS.md` | 2026-03-11 | Uppdaterade C# paket- och TFM-information |
| `CHANGELOG.md` | 2026-03-11 | Den här filen |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->