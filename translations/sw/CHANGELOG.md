# Changelog — Warsha ya Foundry Local

Mabadiliko yote muhimu ya warsha hii yameandikwa hapa chini.

---

## Haijatolewa — uboreshaji wa SDK na warsha

### Yaliyobadilishwa
- Imehamisha Python, JavaScript na C# sampuli na backend za Zava kwenye API za sasa za Foundry Local SDK, ikijumuisha kiunganishi cha Python Agent Framework na vipindi asilia vya sauti.
- Imesasisha masharti ya awali ya warsha kuwa Python 3.11–3.14, Node.js 22+ na .NET 10, na kulinganisha mahitaji ya injini ya kifurushi cha JavaScript.
- Imesasisha miongozo ya maabara ya Kiingereza na README kwa amri za sasa za CLI, ugunduzi wa uwezo wa modeli, mzunguko wa maisha wa SDK na usajili wa modeli maalum.
- Imefafanua ni masuala gani ya zamani yanayojulikana bado yanahitaji kuthibitishwa kwa matoleo ya sasa ya SDK na maunzi.
- Imeongeza ripoti ya uthibitishaji na kurejesha mazoezi ya SDK na mawakala yanayoongozwa.
- Imefanya hati ya uthibitishaji wa NPU isitegemee checkout au maelezo ya maunzi mahususi.
- Imechagua Agent Framework 1.28.0 kwa mradi mkuu wa C# na kutaja toleo hilo katika maabara ya wakala mmoja.
- Imesasisha JavaScript SDK hadi 2.5.0 na kutumia vipindi asilia kwa gumzo na unukuzi.

### Imerekebishwa
- Hushughulikia majibu yasiyotarajiwa ya judge kwa uthabiti katika sampuli zote za tathmini bila kubuni alama chaguomsingi.
- Imebadilisha kiungo kisichopatikana cha mapishi ya Olive na kuweka kiungo kinachofikika cha nyaraka za Olive.
- Imerekebisha njia ya seva ya wavuti ya JavaScript kuelekea UI ya pamoja ya Zava.
- Imesasisha kiungo cha maelezo ya jukwaa baada ya nanga ya upstream kubadilika.
- Hupuuza faili mpya za sampuli za WAV zinazozalishwa na matoleo tofauti ya faili za mazingira za ndani.
- Hutoa hitilafu kwa faili za sauti zilizozalishwa ambazo hazipo au hazina maudhui, na huhesabu faili zilizopo kando.
- Imesuluhisha matokeo ya lint ya sampuli za Python na capstone.
- Huhakikisha matukio ya marekebisho ya capstone ya Python na tathmini ya mwisho yameumbizwa ipasavyo kama NDJSON.
- Hukataa maamuzi batili ya mhariri wa capstone badala ya kuyachukulia kama idhini.
- Huhifadhi sauti ya PCM kutoka faili za WAV zenye vipande vya RIFF vilivyopanuliwa au vya ziada katika sampuli za JavaScript na C# za unukuzi.
- Imerekebisha nambari ya sehemu, muda na maagizo ya utengenezaji katika mwongozo wa sauti wa sampuli.

---

## 2026-03-11 — Sehemu ya 12 na 13, UI ya Wavuti, Uandishi Upya wa Whisper, WinML/Marekebisho ya QNN na Uthibitishaji

### Imeongezwa
- **Sehemu ya 12: Kuunda UI ya Wavuti kwa Zava Creative Writer** — mwongozo mpya wa maabara (`labs/part12-zava-ui.md`) wenye mazoezi yanayohusu NDJSON ya mtiririko, kivinjari `ReadableStream`, beji za hali ya wakala za moja kwa moja, na utiririshaji wa wakati halisi wa maandishi ya makala
- **Sehemu ya 13: Warsha Imekamilika** — muhtasari mpya wa maabara (`labs/part13-workshop-complete.md`) wenye muhtasari wa sehemu zote 12, mawazo zaidi na viungo vya nyenzo
- **Kiolesura cha mbele cha Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — HTML ya kawaida ya pamoja/CSS/Kiolesura cha kivinjari cha JS kinachotumiwa na backend zote tatu
- **Seva ya HTTP ya JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — seva mpya ya HTTP ya mtindo wa Express inayofunika orchestrator ili kuruhusu ufikiaji kupitia kivinjari
- **Backend ya C# ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` na `ZavaCreativeWriterWeb.csproj` — mradi mpya wa API ndogo unaotoa UI na kutiririsha NDJSON
- **Jenereta ya sampuli za sauti:** `samples/audio/generate_samples.py` — hati ya TTS ya nje ya mtandao inayotumia `pyttsx3` kutengeneza faili za WAV zenye mandhari ya Zava kwa Sehemu ya 9
- **Sampuli ya sauti:** `samples/audio/zava-full-project-walkthrough.wav` — sampuli mpya ndefu ya sauti kwa majaribio ya unukuzi
- **Hati ya uthibitishaji:** `validate-npu-workaround.ps1` — hati otomatiki ya PowerShell ya kuthibitisha marekebisho ya NPU/QNN katika sampuli zote za C# SVG za michoro ya Mermaid
- **Usaidizi wa WinML kwenye mifumo mbalimbali:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Faili zote 3 za C:** sasa zinatumia TFM ya masharti na marejeo ya vifurushi yasiyoweza kutumika kwa pamoja ili kusaidia mifumo mbalimbali. Kwenye Windows:# `.csproj` TFM + (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) superset inayojumuisha programu-jalizi ya QNN EP `net9.0-windows10.0.26100` . Kwenye mifumo isiyo ya Windows: `Microsoft.AI.Foundry.Local.WinML` (TFM +)SDK ya msingi `net9.0` . RID iliyowekwa moja kwa moja `Microsoft.AI.Foundry.Local` (katika miradi ya Zava imebadilishwa na ugunduzi wa kiotomatiki. Marekebisho ya utegemezi wa kupitisha yanaondoa vipengee asilia kutoka)ambayo ina marejeo yaliyoharibika ya win-arm64. Marekebisho ya awali ya NPU ya try `win-arm64` catch yameondolewa katika faili zote 7 za C `Microsoft.ML.OnnxRuntime.Gpu.Linux` faili./Yaliyobadilishwa# Sehemu ya 9

### Whisper
- **Uandishi upya mkubwa — JavaScript sasa inatumia (iliyojengewa ndani ya SDK badala ya makisio ya ONNX Runtime ya mkono; maelezo ya usanifu, majedwali ya ulinganisho na michoro ya mchakato yamesasishwa ili kuonyesha JS):** na `AudioClient` (`model.createAudioClient()`) mtazamo dhidi ya mtazamo wa Python ONNX Runtime/Sehemu ya 11# `AudioClient` Viungo vya urambazaji vilivyosasishwa
- **sasa vinaelekeza kwenye Sehemu ya 12:** ; SVG zilizochorwa za mtiririko wa kuita zana na mfuatano zimeongezwa (Sehemu ya 10)Urambazaji umesasishwa kuelekeza kupitia Sehemu ya 12 badala ya kumaliza warsha
- **Python Whisper:** Imepanuliwa kwa sampuli za ziada za sauti na ushughulikiaji bora wa hitilafu
- **JavaScript Whisper (`foundry-local-whisper.py`):** Imeandikwa upya ili kutumia
- **pamoja na (`foundry-local-whisper.mjs`):** badala ya vipindi vya ONNX Runtime vya mkono `model.createAudioClient()` Python FastAPI `audioClient.transcribe()` Imesasishwa ili kutoa faili tuli za UI pamoja na API
- **Dashibodi ya Zava ya C (`zava-creative-writer-local/src/api/main.py`):** Marekebisho ya NPU yameondolewa
- **sasa yanashughulikiwa na kifurushi cha WinML# README.md (`zava-creative-writer-local/src/csharp/Program.cs`):** Sehemu ya Sehemu ya 12 imeongezwa pamoja na majedwali ya sampuli za msimbo na nyongeza za backend; Sehemu ya 13 imeongezwa; malengo ya kujifunza na muundo wa mradi vimesasishwa (KNOWN-ISSUES.md)
- **Suala lililotatuliwa limeondolewa:** Suala la SDK ya C
- **Lahaja ya Modeli ya NPU — sasa inashughulikiwa na kifurushi cha WinML:** . Masuala yaliyosalia yamepewa nambari upya hadi #7 (6. Maelezo ya mazingira yamesasishwa kwa .NET SDK 10.0.104# AGENTS.md)Muundo wa mradi umesasishwa kwa vipengee vipya vya #1–#; vifurushi muhimu vya C
- **maabara:** part2-foundry-local-sdk.md `zava-creative-writer-local` kilichosasishwa (`ui/`, `csharp-web/`, `server.mjs`)mfano ili kuonyesha muundo kamili wa mifumo mbalimbali wenye TFM ya masharti, marejeo ya vifurushi yasiyoweza kutumika pamoja, na dokezo la ufafanuzi# ; vifurushi muhimu vya C
- **Imethibitishwa/Miradi yote 3 ya C:** imeundwa kwa mafanikio kwenye Windows ARM64 `.csproj` Sampuli ya gumzo

### : modeli hupakiwa kama
- kupitia WinML# QNN — lahaja ya NPU hupakiwa moja kwa moja bila kurejea CPU (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) Sampuli ya wakala
- : hufanya kazi mwanzo hadi mwisho kwa mazungumzo ya zamu nyingi, msimbo wa kutoka 0 (`dotnet run chat`)Foundry Local CLI v0.8.117 na SDK v0.9.0 kwenye .NET SDK 9.0.312 `phi-3.5-mini-instruct-qnn-npu:1` 2026-03-11 — Marekebisho ya Msimbo, Usafishaji wa Modeli, Michoro ya Mermaid na Uthibitishaji/Imerekebishwa
- Sampuli zote 21 za msimbo (`dotnet run agent`)Python 7, JavaScript 7, C 7
- Usafishaji ulioongezwa

---

## unapotoka ili kutatua maonyo ya uvujaji wa kumbukumbu ya OGA

### Suala Linalojulikana
- **csharp (WhisperTranscription.cs#):** Njia dhaifu ya `model.unload()` / `unload_model()` / `model.UnloadAsync()` kijamaa imebadilishwa na (inayopanda kupitia saraka kutafuta #4)
- **kwa uhakika/Suala Linalojulikana:** csharp `AppContext.BaseDirectory` csharp.csproj `FindSamplesDirectory()` Thamani ya `samples/audio` iliyowekwa moja kwa moja imebadilishwa na ugunduzi wa kiotomatiki unaorejea kwenye (ili #7)
- **ifanye kazi kwenye jukwaa lolote bila bendera ya/Foundry-Local:** Yaliyobadilishwa `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` Sehemu ya 8 `$(NETCoreSdkRuntimeIdentifier)` Mzunguko wa urudiaji unaoendeshwa na tathmini umebadilishwa kutoka mchoro wa kisanduku cha ASCII hadi picha ya SVG iliyochorwa `dotnet run` Sehemu ya 10 `-r` Mchoro wa mchakato wa usanidi umebadilishwa kutoka mishale ya ASCII hadi picha ya SVG iliyochorwa ([Sehemu ya 11#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Michoro ya mtiririko wa kuita zana na mfuatano imebadilishwa kuwa picha za SVG zilizochorwa
- **Sehemu ya 10:** Sehemu ya "Warsha Imekamilika
- **" imehamishwa hadi Sehemu ya 11:** maabara ya mwisho
- **; imebadilishwa na kiungo cha "Hatua Zinazofuata":** KNOWN-ISSUES.md
- **Uthibitishaji kamili upya wa masuala yote dhidi ya CLI v0.8.117. Yaliyotatuliwa yameondolewa: Uvujaji wa Kumbukumbu ya OGA:** usafishaji umeongezwa!, njia ya Whisper (FindSamplesDirectory), hitilafu ya HTTP 500 wakati wa makisio endelevu
- **haikuweza kurudiwa,:** vikwazo (sasa hufanya kazi na)na uelekezaji mahususi wa utendaji kwenye qwen2.5-0.5b (. Suala la JS Whisper limesasishwa — sasa faili zote hurejesha tupu)matokeo ya jozi (regression kutoka v0.9.x, ukali umeinuliwa hadi Mkuu [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice . Imesasishwa (RID 4 za C `"required"` pamoja na marekebisho ya ugunduzi wa kiotomatiki na)kiungo. Masuala 7 yaliyo wazi yamesalia./javascript (foundry-local-whisper.mjs)Jina la kigezo cha usafishaji limerekebishwa #Imethibitishwa# Python: [#497](https://github.com/microsoft/Foundry-Local/issues/497) — imeendeshwa kwa mafanikio pamoja na usafishaji
- **JavaScript:/— imeendeshwa kwa mafanikio pamoja na usafishaji:** C (`whisperModel` → `model`)

### imefaulu ikiwa na maonyo 0 na hitilafu 0
- lengwa la net9.0 `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` Faili zote 7 za Python zimefaulu
- ukaguzi wa sintaksia `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` Faili zote 7 za JavaScript zimefaulu
- uthibitishaji wa sintaksia#: `dotnet build` 2026-03-10 — Sehemu ya 11: Kuita Zana, Upanuzi wa API ya SDK na Wigo wa Modeli (Imeongezwa)
- Sehemu ya 11: Kuita Zana kwa Modeli za Ndani `py_compile` — mwongozo mpya wa maabara
- wenye mazoezi 8 yanayohusu skima za zana, mtiririko wa zamu nyingi, miito mingi ya zana, zana maalum, kuita zana kwa ChatClient, na `node --check` Sampuli ya Python

---

## — kuita zana kwa kutumia

### zana kwa kutumia OpenAI SDK
- **Sampuli ya JavaScript** — kuita zana kwa kutumia asili ya SDK (`labs/part11-tool-calling.md`) Sampuli ya C `tool_choice`
- **— kuita zana kwa kutumia:** `python/foundry-local-tool-calling.py` pamoja na OpenAI C `get_weather`/`get_population` SDK
- **Sehemu ya 2, Zoezi la 7:** `javascript/foundry-local-tool-calling.mjs` Asilia `ChatClient` (`model.createChatClient()`)
- **JS# na:** `csharp/ToolCalling.cs` C `ChatTool.CreateFunctionTool()` kama mbadala wa OpenAI SDK# Sehemu ya 2, Zoezi la 8
- **Lahaja za modeli na uteuzi wa maunzi —:** , jedwali la lahaja za NPU `ChatClient` — `model.createChatClient()` (modeli 7) Sehemu ya 2, Zoezi la 9 `model.GetChatClientAsync()` (Uboreshaji wa modeli na usasishaji wa katalogi —#) Sehemu ya 2, Zoezi la 10
- **Modeli za kufikiri —:** pamoja na `selectVariant()`, `variants`mifano ya uchanganuzi wa lebo (Sehemu ya 3, Zoezi la 4)
- **kama mbadala wa OpenAI SDK, pamoja na nyaraka za muundo wa callback ya utiririshaji:** AGENTS.md `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Mikataba ya uandishi wa msimbo ya Kuita Zana, ChatClient na Modeli za Kufikiri imeongezwa:** Yaliyobadilishwa `phi-4-mini-reasoning` Sehemu ya 1 `<think>` Katalogi ya modeli imepanuliwa — phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b na whisper-large-v3-turbo zimeongezwa
- **Sehemu ya 2:** `createChatClient` Majedwali ya marejeo ya API yamepanuliwa — yameongezwa
- **Sehemu ya 2:** Mazoezi 7–9 yamepewa nambari mpya, 10–13, ili kutosheleza mazoezi mapya

### Sehemu ya 3
- **Jedwali la Mambo Muhimu ya Kukumbuka limesasishwa ili kujumuisha ChatClient asilia:** README.md
- **Sehemu ya 11 imeongezwa pamoja na jedwali la sampuli za msimbo; lengo la kujifunza limeongezwa:** 11; muundo wa mti wa mradi umesasishwa `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **csharp:** Program.cs
- **imeongezwa:** kesi kwenye kipanga njia cha CLI na maandishi ya usaidizi yamesasishwa
- **2026-03-09 — Sasisho la SDK v0.9.0, Kiingereza cha Uingereza na Mzunguko wa Uthibitishaji:** Yaliyobadilishwa #Sampuli zote za msimbo
- **Python, JavaScript, C/Zimesasishwa hadi API ya Foundry Local SDK v0.9.0 — imerekebishwa:** haikuwepo `toolcall` , imesasishwa

---

## miundo ya init, ugunduzi wa endpoint umerekebishwa

### Miongozo yote ya maabara
- **Sehemu za 1–10 (Imebadilishwa kuwa Kiingereza cha Uingereza#):** rangi, katalogi, iliyoboreshwa, n.k. `await catalog.getModel()` (Rangi `await`)katalogi `FoundryLocalManager` imeboreshwa
- **n.k. (Python):** JavaScript (C)
- **Miongozo yote ya maabara:** Mifano ya msimbo wa SDK imesasishwa ili ilingane na API ya v0.9.0
- **Miongozo yote ya maabara:** Majedwali ya marejeleo ya API na vizuizi vya msimbo wa mazoezi vimesasishwa
- **Marekebisho muhimu ya JavaScript:** Imeongeza `await` kwenye `catalog.getModel()` — ilirejesha `Promise` si `Model` objekti, na kusababisha hitilafu zisizoonekana katika hatua zinazofuata

### Imethibitishwa
- Sampuli zote za Python zinafanya kazi kwa mafanikio dhidi ya huduma ya Foundry Local
- Sampuli zote za JavaScript zinafanya kazi kwa mafanikio (Node.js 18+)
- C# mradi hujengwa na kufanya kazi kwenye .NET 9.0 (uoanifu wa mbele kutoka kwenye assembly ya SDK ya net8.0)
- Faili 29 zimefanyiwa marekebisho na kuthibitishwa katika warsha nzima

---

## Faharasa ya Faili

| Faili | Ilisasishwa Mara ya Mwisho | Maelezo |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Katalogi ya modeli imepanuliwa |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Mazoezi mapya ya 7–10, majedwali ya API yaliyopanuliwa |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Zoezi Jipya la 4 (ChatClient), mambo muhimu yaliyosasishwa |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + Kiingereza cha Uingereza |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + Kiingereza cha Uingereza |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + Kiingereza cha Uingereza |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + Kiingereza cha Uingereza |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mchoro wa Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + Kiingereza cha Uingereza |
| `labs/part10-custom-models.md` | 2026-03-11 | Mchoro wa Mermaid, sehemu ya Kukamilika kwa Warsha imehamishiwa Sehemu ya 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Maabara mpya, michoro ya Mermaid, sehemu ya Kukamilika kwa Warsha |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Mpya: sampuli ya kuita zana |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Mpya: sampuli ya kuita zana |
| `csharp/ToolCalling.cs` | 2026-03-10 | Mpya: sampuli ya kuita zana |
| `csharp/Program.cs` | 2026-03-10 | Imeongeza `toolcall` amri ya CLI |
| `README.md` | 2026-03-10 | Sehemu ya 11, muundo wa mradi |
| `AGENTS.md` | 2026-03-10 | Ulinganifu wa kuita zana + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Tatizo lililotatuliwa limeondolewa #7, masuala 6 yaliyo wazi yamesalia |
| `csharp/csharp.csproj` | 2026-03-11 | TFM ya mifumo mbalimbali, WinML/marejeleo ya masharti ya base SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM ya mifumo mbalimbali, RID hutambuliwa kiotomatiki |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM ya mifumo mbalimbali, RID hutambuliwa kiotomatiki |
| `csharp/BasicChat.cs` | 2026-03-11 | Jaribio la NPU limeondolewa/mbinu ya muda ya catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Jaribio la NPU limeondolewa/mbinu ya muda ya catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Jaribio la NPU limeondolewa/mbinu ya muda ya catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Jaribio la NPU limeondolewa/mbinu ya muda ya catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Jaribio la NPU limeondolewa/mbinu ya muda ya catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Mfano wa .csproj wa mifumo mbalimbali |
| `AGENTS.md` | 2026-03-11 | C iliyosasishwa# maelezo ya vifurushi na TFM |
| `CHANGELOG.md` | 2026-03-11 | Faili hii |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->