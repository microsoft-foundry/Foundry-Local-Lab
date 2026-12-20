# Muudatuste logi — Foundry Local Workshop

Allpool on dokumenteeritud kõik selle töötoa märkimisväärsed muudatused.

---

## Avaldamata — SDK ja töötoa värskendus

### Muudetud
- Python, JavaScripti ja C# näidised ning Zava taustaprogrammid viidi üle praegustele Foundry Local SDK API-dele, sealhulgas Python Agent Frameworki ühendusmoodulile ja natiivsetele heliseanssidele.
- Töötoa eeltingimusi värskendati: Python 3.11–3.14, Node.js 22+ ja .NET 10; JavaScripti paketi mootori nõuded viidi vastavusse.
- Ingliskeelsed laborijuhendid ja README värskendati, et need kajastaksid praeguseid CLI-käske, mudelite võimaluste tuvastamist, SDK elutsüklit ja kohandatud mudelite registreerimist.
- Täpsustati, millised varasemad teadaolevad probleemid vajavad praeguste SDK versioonide ja riistvaraga veel valideerimist.
- Lisati valideerimisaruanne ning taastati juhendatud SDK ja agendi harjutused.
- NPU valideerimisskript muudeti konkreetse väljavõtte ja riistvarakirjelduse suhtes sõltumatuks.
- Peamise C# projekti jaoks valiti Agent Framework 1.28.0 ja versioon märgiti ühe agendi laborijuhendis.
- JavaScripti SDK uuendati versioonile 2.5.0 ning vestluse ja transkriptsiooni jaoks kasutati natiivseid seansse.

### Parandatud
- Ootamatuid kohtuniku vastuseid käsitletakse kõigis hindamisnäidistes ühtmoodi, ilma vaikeskoore välja mõtlemata.
- Kättesaamatu Olive'i retseptide link asendati toimiva Olive'i dokumentatsiooni lingiga.
- Parandati JavaScripti veebiserveri tee ühise Zava kasutajaliideseni.
- Platvormi teabe linki värskendati pärast seda, kui ülesvoolu ankur muutus.
- Eiratakse äsja loodud näidis-WAV-faile ja kohalike keskkonnafailide variante.
- Puuduvatest või tühjadest loodud helifailidest teatatakse vigadena ning olemasolevaid faile loendatakse eraldi.
- Lahendati Pythoni näidiste ja lõputöö lintimise leiud.
- Pythoni lõputöö redaktsiooni- ja lõpliku hindamise sündmused vormistatakse korrektselt NDJSON-ina.
- Lõputöö redaktori vigased otsused lükatakse tagasi, mitte ei käsitleta neid heakskiiduna.
- JavaScripti ja C# transkriptsiooninäidistes säilitatakse WAV-failide PCM-heli ka siis, kui neis on laiendatud või täiendavaid RIFF-tükke.
- Parandati näidisheli juhendis osa number, kestused ja genereerimisjuhised.

---

## 2026-03-11 — osad 12 ja 13, veebiliides, Whisperi ümberkirjutus, WinML-i/QNN-i parandus ja valideerimine

### Lisatud
- **12. osa: Zava Creative Writeri veebiliidese loomine** — uus laborijuhend (`labs/part12-zava-ui.md`) harjutustega, mis käsitlevad NDJSON-i voogedastust, brauseri `ReadableStream`põhiseid agentide reaalaja olekumärke ja artikli teksti reaalajas voogedastust
- **13. osa: töötuba on läbitud** — uus kokkuvõttev laborijuhend (`labs/part13-workshop-complete.md`) kõigi 12 osa ülevaate, lisaideede ja ressursilinkidega
- **Zava kasutajaliidese kasutajapoolne osa:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — jagatud puhas HTML-/CSS-/JS-brauseriliides, mida kasutavad kõik kolm taustaprogrammi
- **JavaScripti HTTP-server:** `zava-creative-writer-local/src/javascript/server.mjs` — uus Expressi-laadne HTTP-server, mis pakendab orkestreerija brauseripõhiseks kasutuseks
- **C# ASP.NET Core'i taustaprogramm:** `zava-creative-writer-local/src/csharp-web/Program.cs` ja `ZavaCreativeWriterWeb.csproj` — uus minimaalne API-projekt, mis pakub kasutajaliidest ja voogedastab NDJSON-i
- **Helinäidiste generaator:** `samples/audio/generate_samples.py` — võrguühenduseta TTS-skript, mis kasutab `pyttsx3` Zava-teemaliste WAV-failide loomiseks 9. osa jaoks
- **Helinäidis:** `samples/audio/zava-full-project-walkthrough.wav` — uus pikem helinäidis transkriptsiooni katsetamiseks
- **Valideerimisskript:** `validate-npu-workaround.ps1` — automatiseeritud PowerShelli skript NPU/QNN-i lahenduse valideerimiseks kõigis C# näidistes
- **Mermaidi diagrammide SVG-failid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML-i platvormideülene tugi:** Kõik kolm C# `.csproj` faili (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) kasutavad nüüd platvormideülese toe jaoks tingimuslikku TFM-i ja vastastikku välistavaid paketiviiteid. Windowsis: `net9.0-windows10.0.26100` TFM ja `Microsoft.AI.Foundry.Local.WinML` (QNN EP pistikprogrammi sisaldav komplekt). Mitte-Windowsi platvormidel: `net9.0` TFM ja `Microsoft.AI.Foundry.Local` (põhi-SDK). Zava projektides olnud kõvakodeeritud `win-arm64` RID asendati automaattuvastusega. Transitiivse sõltuvuse lahendus välistab omavararessursid paketist `Microsoft.ML.OnnxRuntime.Gpu.Linux` , millel on vigane win-arm64 viide. Kõigist seitsmest C/failist eemaldati varasem NPU try# catch-lahendus.

### Muudetud
- **9. osa (Whisper):** Kirjutati põhjalikult ümber — JavaScript kasutab nüüd SDK sisseehitatud `AudioClient` (`model.createAudioClient()`) funktsiooni käsitsi ONNX Runtime'i järeldamise asemel; arhitektuurikirjeldused, võrdlustabelid ja töövoo diagrammid ajakohastati, et need kajastaksid JavaScripti/ja C# `AudioClient` lähenemist võrreldes Pythoni ONNX Runtime'i lähenemisega
- **11. osa:** Navigeerimislingid värskendati (viitavad nüüd 12. osale); lisati tööriistakutse voo ja jadadiagrammide SVG-renderdused
- **10. osa:** Navigeerimist värskendati nii, et see suunab nüüd 12. osasse, mitte ei lõpeta töötuba
- **Pythoni Whisper (`foundry-local-whisper.py`):** Täiendati täiendavate helinäidiste ja parema veakäsitlusega
- **JavaScripti Whisper (`foundry-local-whisper.mjs`):** Kirjutati ümber, et kasutada `model.createAudioClient()` koos `audioClient.transcribe()` käsitsi loodud ONNX Runtime'i seansside asemel
- **Pythoni FastAPI (`zava-creative-writer-local/src/api/main.py`):** Värskendati nii, et see pakuks API kõrval ka staatilisi kasutajaliidese faile
- **Zava C# konsool (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU lahendus eemaldati (nüüd käsitleb seda WinML-i pakett)
- **README.md:** Lisati 12. osa jaotised koodinäidiste tabelite ja taustaprogrammi täiendustega; lisati 13. osa jaotis; värskendati õpieesmärke ja projekti struktuuri
- **KNOWN-ISSUES.md:** Lahendatud probleem eemaldati: #7 (C# SDK NPU mudelivariant — nüüd käsitleb seda WinML-i pakett). Ülejäänud probleemid nummerdati ümber alates #1–#6. Keskkonna üksikasju värskendati, lisades .NET SDK 10.0.104
- **AGENTS.md:** Projekti struktuuri puu värskendati uute `zava-creative-writer-local` kirjetega (`ui/`, `csharp-web/`, `server.mjs`); värskendati C# võtmepakette ja tingimusliku TFM-i üksikasju
- **laborijuhendid/part2-foundry-local-sdk.md:** Värskendati `.csproj` näidet, et see näitaks täielikku platvormideülest mustrit tingimusliku TFM-i, vastastikku välistavate paketiviidete ja selgitava märkusega

### Valideeritud
- Kõik kolm C# projekti (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) ehitatakse Windows ARM64-s edukalt
- Vestlusnäidis (`dotnet run chat`): mudel laaditakse kui `phi-3.5-mini-instruct-qnn-npu:1` WinML-i kaudu/QNN — NPU variant laaditakse otse, ilma CPU-le tagasipöördumiseta
- Agendinäidis (`dotnet run agent`): töötab algusest lõpuni mitme vooruga vestluses, väljumiskood 0
- Foundry Local CLI v0.8.117 ja SDK v0.9.0 .NET SDK 9.0.312-ga

---

## 2026-03-11 — koodiparandused, mudelite korrastus, Mermaidi diagrammid ja valideerimine

### Parandatud
- **Kõik 21 koodinäidist (7 Pythoni, 7 JavaScripti, 7 C#):** Lisati `model.unload()` / `unload_model()` / `model.UnloadAsync()` OGA mälulekke hoiatuste lahendamiseks sulgemisel puhastamine (Teadaolev probleem #4)
- **csharp/WhisperTranscription.cs:** Hapra `AppContext.BaseDirectory` suhtelise tee asemel kasutusele võeti `FindSamplesDirectory()` kataloogi ülespoole liikuv otsing, et leida `samples/audio` usaldusväärselt (Teadaolev probleem #7)
- **csharp/csharp.csproj:** Kõvakodeeritud `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` asendati automaattuvastuse varuvariandiga, kasutades `$(NETCoreSdkRuntimeIdentifier)` nii et `dotnet run` töötab mis tahes platvormil ilma `-r` liputa ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Muudetud
- **8. osa:** Hindamisel põhineva iteratsioonitsükli ASCII-kastdiagramm asendati renderdatud SVG-pildiga
- **10. osa:** Kompileerimise töövoo ASCII-noolediagramm asendati renderdatud SVG-pildiga
- **11. osa:** Tööriistakutse voo ja jadadiagrammid asendati renderdatud SVG-piltidega
- **10. osa:** Jaotis „Töötuba on läbitud!” viidi 11. osasse (viimasesse laborijuhendisse); see asendati lingiga „Järgmised sammud”
- **KNOWN-ISSUES.md:** Kõik probleemid valideeriti CLI v0.8.117-ga täielikult uuesti. Eemaldati lahendatud probleemid: OGA mäluleke (puhastus lisatud), Whisperi tee (FindSamplesDirectory), HTTP 500 püsiva järeldamise korral (ei õnnestunud korrata, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice piirangud (töötab nüüd koos `"required"` ja funktsiooni sihtimisega mudelis qwen2.5-0.5b). JavaScripti Whisperi probleemi värskendati — nüüd tagastavad kõik failid tühja/binaarväljundi (regressiooni v0.9.x-ist; raskusaste tõsteti tasemele Major). Värskendati #nelja C# RID-i automaattuvastuse lahendusega ja [#497](https://github.com/microsoft/Foundry-Local/issues/497) lingiga. Avatuks jääb 7 probleemi.
- **javascript/foundry-local-whisper.mjs:** Puhastusmuutuja nimi parandati (`whisperModel` → `model`)

### Valideeritud
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — käivitub edukalt ja puhastab ressursid
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — käivitub edukalt ja puhastab ressursid
- C#: `dotnet build` õnnestub: 0 hoiatust, 0 viga (net9.0 sihtversioon)
- Kõik 7 Pythoni faili läbivad `py_compile` süntaksikontrolli
- Kõik 7 JavaScripti faili läbivad `node --check` süntaksi valideerimise

---

## 2026-03-10 — 11. osa: tööriistakutsed, SDK API laiendus ja mudelite katvus

### Lisatud
- **11. osa: tööriistakutsed kohalike mudelitega** — uus laborijuhend (`labs/part11-tool-calling.md`) 8 harjutusega, mis käsitlevad tööriistade skeeme, mitme vooruga voogu, mitut tööriistakutset, kohandatud tööriistu, ChatClienti tööriistakutseid ja `tool_choice`
- **Pythoni näidis:** `python/foundry-local-tool-calling.py` — tööriistakutsed `get_weather`/`get_population` tööriistadega OpenAI SDK abil
- **JavaScripti näidis:** `javascript/foundry-local-tool-calling.mjs` — tööriistakutsed SDK natiivse `ChatClient` (`model.createChatClient()`)
- **C# näidis:** `csharp/ToolCalling.cs` — tööriistakutsed `ChatTool.CreateFunctionTool()` OpenAI C# SDK abil
- **2. osa, harjutus 7:** Natiivne `ChatClient` — `model.createChatClient()` (JS) ja `model.GetChatClientAsync()` (C#) OpenAI SDK alternatiividena
- **2. osa, harjutus 8:** Mudelite variandid ja riistvara valik — `selectVariant()`, `variants`, NPU variantide tabel (7 mudelit)
- **2. osa, harjutus 9:** Mudelite uuendused ja kataloogi värskendamine — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **2. osa, harjutus 10:** Arutlusmudelid — `phi-4-mini-reasoning` koos `<think>` märgendite parsimise näidetega
- **3. osa, harjutus 4:** `createChatClient` OpenAI SDK alternatiivina, voogedastuse tagasihelistuse mustri dokumentatsiooniga
- **AGENTS.md:** Lisati tööriistakutsete, ChatClienti ja arutlusmudelite kodeerimistavad

### Muudetud
- **1. osa:** Mudelite kataloogi laiendati — lisati phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **2. osa:** API viitetabeleid laiendati — lisati `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **2. osa:** Harjutused 7–9 nummerdati ümber 10–13-ks, et uutele harjutustele ruumi teha
- **3. osa:** Peamiste kokkuvõtete tabelit värskendati, lisades natiivse ChatClienti
- **README.md:** Lisati 11. osa jaotis koodinäidete tabeliga; lisati õpieesmärk #11; värskendati projekti struktuuri puud
- **csharp/Program.cs:** Lisati `toolcall` juht CLI ruuterisse ja värskendati abiteksti

---

## 2026-03-09 — SDK v0.9.0 uuendus, Briti inglise keel ja valideerimisvoor

### Muudetud
- **Kõik koodinäidised (Python, JavaScript, C#):** Värskendati Foundry Local SDK v0.9.0 API-le — parandati `await catalog.getModel()` (puudus `await`), värskendati `FoundryLocalManager` init-mustreid ja parandati lõpp-punkti tuvastus
- **Kõik laborijuhendid (osad 1–10):** teisendati Briti inglise keelele (colour, catalogue, optimised jne.)
- **Kõik laborijuhendid:** SDK koodinäited uuendatud vastavaks v0.9.0 API-pinnaga
- **Kõik laborijuhendid:** API viitetabelid ja harjutuste koodiplokid uuendatud
- **JavaScripti kriitiline parandus:** Lisati puuduv `await` parameetrile `catalog.getModel()` — tagastas `Promise` mitte `Model` objekti, põhjustades allavoolus vaikseid tõrkeid

### Valideeritud
- Kõik Pythoni näited töötavad edukalt Foundry Locali teenusega
- Kõik JavaScripti näited töötavad edukalt (Node.js 18+)
- C# projekt kompileerub ja töötab .NET 9.0 peal (net8.0 SDK koostuga edasiühilduv)
- Töötoa 29 faili muudeti ja valideeriti

---

## Failide register

| Fail | Viimati uuendatud | Kirjeldus |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Laiendatud mudelite kataloog |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Uued harjutused 7–10, laiendatud API-tabelid |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Uus harjutus 4 (ChatClient), põhipunktid uuendatud |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + briti inglise keel |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + briti inglise keel |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + briti inglise keel |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + briti inglise keel |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaidi diagramm |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + briti inglise keel |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaidi diagramm, „Töötuba läbitud” viidud 11. ossa |
| `labs/part11-tool-calling.md` | 2026-03-11 | Uus labor, Mermaidi diagrammid, jaotis „Töötuba läbitud” |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Uus: tööriistakutse näidis |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Uus: tööriistakutse näidis |
| `csharp/ToolCalling.cs` | 2026-03-10 | Uus: tööriistakutse näidis |
| `csharp/Program.cs` | 2026-03-10 | Lisati `toolcall` CLI-käsk |
| `README.md` | 2026-03-10 | 11. osa, projekti struktuur |
| `AGENTS.md` | 2026-03-10 | Tööriistakutsed + ChatClienti kokkulepped |
| `KNOWN-ISSUES.md` | 2026-03-11 | Lahendatud probleem eemaldati #7, alles on 6 avatud probleemi |
| `csharp/csharp.csproj` | 2026-03-11 | Platvormideülene TFM, WinML/baas-SDK tingimuslikud viited |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Platvormideülene TFM, RID tuvastatakse automaatselt |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Platvormideülene TFM, RID tuvastatakse automaatselt |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU try/catch-lahendus eemaldati |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU try/catch-lahendus eemaldati |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU try/catch-lahendus eemaldati |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU try/catch-lahendus eemaldati |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU try/catch-lahendus eemaldati |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Platvormideülene .csproj näide |
| `AGENTS.md` | 2026-03-11 | Uuendati C# pakettide ja TFM-i üksikasju |
| `CHANGELOG.md` | 2026-03-11 | See fail |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->