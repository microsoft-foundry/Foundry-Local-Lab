# Wijzigingslog — Foundry Local Workshop

Alle opmerkelijke wijzigingen in deze workshop worden hieronder gedocumenteerd.

---

## Niet uitgebracht — SDK- en workshopupdate

### Gewijzigd
- De Python-, JavaScript- en C# voorbeelden en Zava-backends gemigreerd naar de huidige Foundry Local SDK-API's, waaronder de Python Agent Framework-connector en native audiosessies.
- De vereisten voor de workshop bijgewerkt naar Python 3.11–3.14, Node.js 22+ en .NET 10, en de enginevereisten van het JavaScript-pakket hierop afgestemd.
- De Engelstalige labhandleidingen en README bijgewerkt met actuele CLI-opdrachten, modelmogelijkheden, de SDK-levenscyclus en registratie van aangepaste modellen.
- Verduidelijkt welke historische bekende problemen nog moeten worden gevalideerd met actuele SDK-versies en hardware.
- Een validatierapport toegevoegd en begeleide SDK- en agentoefeningen hersteld.
- Het NPU-validatiescript onafhankelijk gemaakt van een specifieke checkout en hardwarebeschrijving.
- Agent Framework 1.28.0 geselecteerd voor het hoofdproject in C# en de versie vermeld in het lab voor één agent.
- De JavaScript-SDK bijgewerkt naar 2.5.0 en native sessies gebruikt voor chat en transcriptie.

### Opgelost
- Onverwachte beoordelingen in alle evaluatievoorbeelden consistent afgehandeld, zonder standaardscores te verzinnen.
- Een niet-beschikbare link naar Olive-recepten vervangen door de bereikbare Olive-documentatie.
- Het pad naar de gedeelde Zava-interface in de JavaScript-webserver gecorrigeerd.
- De platforminformatielink bijgewerkt nadat het bovenliggende anker was gewijzigd.
- Nieuw gegenereerde voorbeeld-WAV-bestanden en varianten van lokale omgevingsbestanden genegeerd.
- Ontbrekende of lege gegenereerde audiobestanden als fouten gemeld en bestaande bestanden afzonderlijk geteld.
- Lintproblemen in Python-voorbeelden en de capstone opgelost.
- Revisie- en eindevaluatiegebeurtenissen in de Python-capstone correct als NDJSON ingekaderd.
- Ongeldige beslissingen van de capstone-editor afgewezen in plaats van ze als acceptatie te behandelen.
- PCM-audio uit WAV-bestanden met uitgebreide of extra RIFF-blokken behouden in de JavaScript- en C# transcriptievoorbeelden.
- Het deelnummer, de duur en de generatie-instructies in de audiovoorbeeldhandleiding gecorrigeerd.

---

## 2026-03-11 — Deel 12 en 13, webinterface, Whisper-herschrijving, WinML/QNN-correctie en validatie

### Toegevoegd
- **Deel 12: Een webinterface bouwen voor de Zava Creative Writer** — nieuwe labhandleiding (`labs/part12-zava-ui.md`) met oefeningen over streaming-NDJSON, browser `ReadableStream`, live statusbadges voor agents en realtime streaming van artikeltekst
- **Deel 13: Workshop afgerond** — nieuwe samenvattende labhandleiding (`labs/part13-workshop-complete.md`) met een overzicht van alle 12 delen, vervolgideeën en links naar bronnen
- **Zava-interfacefrontend:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — gedeelde vanilla HTML/CSS/JS-browserinterface die door alle drie de backends wordt gebruikt
- **JavaScript HTTP-server:** `zava-creative-writer-local/src/javascript/server.mjs` — nieuwe HTTP-server in Express-stijl die de orchestrator omhult voor toegang via de browser
- **C# ASP.NET Core-backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` en `ZavaCreativeWriterWeb.csproj` — nieuw minimal API-project dat de interface aanbiedt en NDJSON streamt
- **Generator voor audiovoorbeelden:** `samples/audio/generate_samples.py` — offline TTS-script dat `pyttsx3` gebruikt om WAV-bestanden in Zava-thema te genereren voor deel 9
- **Audiovoorbeeld:** `samples/audio/zava-full-project-walkthrough.wav` — nieuw langer audiovoorbeeld voor het testen van transcriptie
- **Validatiescript:** `validate-npu-workaround.ps1` — geautomatiseerd PowerShell-script om de NPU-/QNN-oplossing voor alle C# voorbeelden te valideren
- **Mermaid-diagrammen als SVG:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Platformonafhankelijke ondersteuning voor WinML:** Alle 3 C# `.csproj` bestanden (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) gebruiken nu voorwaardelijke TFM's en elkaar uitsluitende pakketverwijzingen voor platformonafhankelijke ondersteuning. Op Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset met de QNN EP-plug-in). Op niet-Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (basis-SDK). De hardgecodeerde `win-arm64` RID in Zava-projecten is vervangen door automatische detectie. Een oplossing voor een transitieve afhankelijkheid sluit native assets uit van `Microsoft.ML.OnnxRuntime.Gpu.Linux` die een onjuiste win-arm64-verwijzing heeft. De eerdere NPU-oplossing met try/catch is verwijderd uit alle 7 C# bestanden.

### Gewijzigd
- **Deel 9 (Whisper):** Grondig herschreven — JavaScript gebruikt nu de ingebouwde `AudioClient` (`model.createAudioClient()`) van de SDK in plaats van handmatige ONNX Runtime-inferentie; architectuurbeschrijvingen, vergelijkingstabellen en pijplijndiagrammen bijgewerkt zodat ze de JS/C# `AudioClient` -benadering tegenover de Python-benadering met ONNX Runtime weergeven
- **Deel 11:** Navigatielinks bijgewerkt (verwijst nu naar deel 12); SVG-diagrammen voor de toolaanroepstroom en sequentie toegevoegd
- **Deel 10:** Navigatie bijgewerkt zodat deze via deel 12 loopt in plaats van de workshop te beëindigen
- **Python Whisper (`foundry-local-whisper.py`):** Uitgebreid met extra audiovoorbeelden en verbeterde foutafhandeling
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Herschreven om `model.createAudioClient()` te gebruiken `audioClient.transcribe()` in plaats van handmatige ONNX Runtime-sessies
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Aangepast om naast de API ook statische interfacebestanden aan te bieden
- **Zava C# console (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU-oplossing verwijderd (wordt nu afgehandeld door het WinML-pakket)
- **README.md:** Een sectie over deel 12 met tabellen van codevoorbeelden en backendtoevoegingen toegevoegd; een sectie over deel 13 toegevoegd; leerdoelen en projectstructuur bijgewerkt
- **KNOWN-ISSUES.md:** Opgelost probleem #7 (C# SDK-NPU-modelvariant verwijderd — wordt nu afgehandeld door het WinML-pakket). Resterende problemen hernummerd naar #1–#6. Omgevingsgegevens bijgewerkt met .NET SDK 10.0.104
- **AGENTS.md:** Projectstructuur bijgewerkt met nieuwe `zava-creative-writer-local` vermeldingen (`ui/`, `csharp-web/`, `server.mjs`); belangrijke C# -pakketten en details over voorwaardelijke TFM bijgewerkt
- **labs/part2-foundry-local-sdk.md:** Bijgewerkt `.csproj` voorbeeld toont nu het volledige platformonafhankelijke patroon met voorwaardelijke TFM, elkaar uitsluitende pakketverwijzingen en een toelichting

### Gevalideerd
- Alle 3 C# projecten (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) bouwen zonder problemen op Windows ARM64
- Chatvoorbeeld (`dotnet run chat`): model wordt geladen als `phi-3.5-mini-instruct-qnn-npu:1` via WinML/QNN — NPU-variant wordt rechtstreeks geladen zonder terugval op CPU
- Agentvoorbeeld (`dotnet run agent`): werkt end-to-end met een gesprek met meerdere beurten, afsluitcode 0
- Foundry Local CLI v0.8.117 en SDK v0.9.0 op .NET SDK 9.0.312

---

## 2026-03-11 — Codecorrecties, modelopschoning, Mermaid-diagrammen en validatie

### Opgelost
- **Alle 21 codevoorbeelden (7 Python-, 7 JavaScript- en 7 C#):** Opruiming `model.unload()` / `unload_model()` / `model.UnloadAsync()` bij afsluiten toegevoegd om OGA-waarschuwingen voor geheugenlekken op te lossen (Bekend probleem #4)
- **csharp/WhisperTranscription.cs:** Kwetsbaar `AppContext.BaseDirectory` relatief pad vervangen door `FindSamplesDirectory()` dat omhoog door mappen loopt om te vinden `samples/audio` op betrouwbare wijze (Bekend probleem #7)
- **csharp/csharp.csproj:** Hardgecodeerde `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` vervangen door automatische detectie met terugvaloptie via `$(NETCoreSdkRuntimeIdentifier)` zodat `dotnet run` op elk platform werkt zonder de `-r` vlag ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Gewijzigd
- **Deel 8:** De iteratielus op basis van evaluaties omgezet van een ASCII-kaderdiagram naar een gerenderde SVG-afbeelding
- **Deel 10:** Het compilatiepijplijndiagram omgezet van ASCII-pijlen naar een gerenderde SVG-afbeelding
- **Deel 11:** Diagrammen voor de toolaanroepstroom en sequentie omgezet naar gerenderde SVG-afbeeldingen
- **Deel 10:** De sectie "Workshop afgerond!" verplaatst naar deel 11 (het laatste lab); vervangen door een link naar "Volgende stappen"
- **KNOWN-ISSUES.md:** Alle problemen volledig opnieuw gevalideerd met CLI v0.8.117. Opgelost en verwijderd: OGA-geheugenlek (opruiming toegevoegd), Whisper-pad (FindSamplesDirectory), aanhoudende HTTP 500 tijdens inferentie (niet reproduceerbaar, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice beperkingen (werkt nu met `"required"` en specifieke functieselectie op qwen2.5-0.5b). Probleem met JS Whisper bijgewerkt — alle bestanden leveren nu lege/binaire uitvoer (regressie sinds v0.9.x, ernst verhoogd naar Major). Bijgewerkt #4 C# RID met oplossing voor automatische detectie en [#497](https://github.com/microsoft/Foundry-Local/issues/497) link. Er blijven 7 openstaande problemen over.
- **javascript/foundry-local-whisper.mjs:** Naam van opruimvariabele gecorrigeerd (`whisperModel` → `model`)

### Gevalideerd
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — wordt succesvol uitgevoerd met opruiming
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — wordt succesvol uitgevoerd met opruiming
- C#: `dotnet build` slaagt met 0 waarschuwingen en 0 fouten (net9.0-doel)
- Alle 7 Python-bestanden slagen voor de `py_compile` syntaxiscontrole
- Alle 7 JavaScript-bestanden slagen voor de `node --check` syntaxisvalidatie

---

## 2026-03-10 — Deel 11: Toolaanroepen, uitbreiding van de SDK-API en modeldekking

### Toegevoegd
- **Deel 11: Toolaanroepen met lokale modellen** — nieuwe labhandleiding (`labs/part11-tool-calling.md`) met 8 oefeningen over toolschema's, stromen met meerdere beurten, meerdere toolaanroepen, aangepaste tools, toolaanroepen met ChatClient en `tool_choice`
- **Python-voorbeeld:** `python/foundry-local-tool-calling.py` — toolaanroepen met `get_weather`/`get_population` tools via de OpenAI-SDK
- **JavaScript-voorbeeld:** `javascript/foundry-local-tool-calling.mjs` — toolaanroepen met de native `ChatClient` (`model.createChatClient()`)
- **C# voorbeeld:** `csharp/ToolCalling.cs` — toolaanroepen met `ChatTool.CreateFunctionTool()` met de OpenAI C# SDK
- **Deel 2, oefening 7:** Native `ChatClient` — `model.createChatClient()` (JS) en `model.GetChatClientAsync()` (C#) als alternatieven voor de OpenAI-SDK
- **Deel 2, oefening 8:** Modelvarianten en hardwareselectie — `selectVariant()`, `variants`, tabel met NPU-varianten (7 modellen)
- **Deel 2, oefening 9:** Modelupgrades en catalogusvernieuwing — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Deel 2, oefening 10:** Redeneringsmodellen — `phi-4-mini-reasoning` met `<think>` voorbeelden van tagparsering
- **Deel 3, oefening 4:** `createChatClient` als alternatief voor de OpenAI-SDK, met documentatie over het patroon van streaming-callbacks
- **AGENTS.md:** Conventies voor het coderen met toolaanroepen, ChatClient en redeneringsmodellen toegevoegd

### Gewijzigd
- **Deel 1:** Modelcatalogus uitgebreid — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b en whisper-large-v3-turbo toegevoegd
- **Deel 2:** API-referentietabellen uitgebreid — toegevoegd `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Deel 2:** Oefeningen 7-9 hernummerd naar 10-13 om plaats te maken voor nieuwe oefeningen
- **Deel 3:** Tabel met belangrijkste inzichten bijgewerkt met native ChatClient
- **README.md:** Sectie over deel 11 met tabel van codevoorbeelden toegevoegd; leerdoel #11; projectstructuur bijgewerkt
- **csharp/Program.cs:** Toegevoegd `toolcall` case aan de CLI-router en helptekst bijgewerkt

---

## 2026-03-09 — Update naar SDK v0.9.0, Brits Engels en validatieronde

### Gewijzigd
- **Alle codevoorbeelden (Python, JavaScript, C#):** Bijgewerkt naar de Foundry Local SDK v0.9.0-API — opgelost: `await catalog.getModel()` (ontbrak `await`), bijgewerkt `FoundryLocalManager` initialisatiepatronen, detectie van endpoints gecorrigeerd
- **Alle labhandleidingen (Delen 1-10):** Omgezet naar Brits Engels (colour, catalogue, optimised, enz.)
- **Alle labhandleidingen:** SDK-codevoorbeelden bijgewerkt zodat ze overeenkomen met het API-oppervlak van v0.9.0
- **Alle labhandleidingen:** API-referentietabellen en codeblokken van oefeningen bijgewerkt
- **Kritieke JavaScript-fix:** Ontbrekende `await` op `catalog.getModel()` — retourneerde een `Promise` geen `Model` object, wat downstream tot stilzwijgende fouten leidde

### Gevalideerd
- Alle Python-voorbeelden worden succesvol uitgevoerd met de Foundry Local-service
- Alle JavaScript-voorbeelden worden succesvol uitgevoerd (Node.js 18+)
- C# project wordt gebouwd en uitgevoerd op .NET 9.0 (voorwaartse compatibiliteit met de net8.0 SDK-assembly)
- 29 bestanden aangepast en gevalideerd in de workshop

---

## Bestandsindex

| Bestand | Laatst bijgewerkt | Beschrijving |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Uitgebreide modelcatalogus |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Nieuwe oefeningen 7-10, uitgebreide API-tabellen |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Nieuwe oefening 4 (ChatClient), bijgewerkte belangrijkste punten |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + Brits-Engels |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + Brits-Engels |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + Brits-Engels |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + Brits-Engels |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid-diagram |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + Brits-Engels |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid-diagram, Workshop Complete verplaatst naar deel 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Nieuw lab, Mermaid-diagrammen, sectie Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Nieuw: voorbeeld voor toolaanroepen |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Nieuw: voorbeeld voor toolaanroepen |
| `csharp/ToolCalling.cs` | 2026-03-10 | Nieuw: voorbeeld voor toolaanroepen |
| `csharp/Program.cs` | 2026-03-10 | Toegevoegd `toolcall` CLI-opdracht |
| `README.md` | 2026-03-10 | Deel 11, projectstructuur |
| `AGENTS.md` | 2026-03-10 | Conventies voor toolaanroepen + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Opgeloste issue verwijderd #7, er zijn nog 6 openstaande issues |
| `csharp/csharp.csproj` | 2026-03-11 | Platformoverschrijdende TFM, WinML/voorwaardelijke verwijzingen naar de basis-SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Platformoverschrijdende TFM, RID automatisch detecteren |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Platformoverschrijdende TFM, RID automatisch detecteren |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU-try verwijderd/catch-workaround |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU-try verwijderd/catch-workaround |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU-try verwijderd/catch-workaround |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU-try verwijderd/catch-workaround |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU-try verwijderd/catch-workaround |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Platformoverschrijdend .csproj-voorbeeld |
| `AGENTS.md` | 2026-03-11 | Bijgewerkte C# packages en TFM-details |
| `CHANGELOG.md` | 2026-03-11 | Dit bestand |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->