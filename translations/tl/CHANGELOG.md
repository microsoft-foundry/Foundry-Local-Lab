# Talaan ng mga pagbabago — Foundry Local Workshop

Nakadokumento sa ibaba ang lahat ng mahahalagang pagbabago sa workshop na ito.

---

## Hindi pa inilalabas — Pag-refresh ng SDK at workshop

### Mga binago
- Inilipat ang mga# sample at backend ng Zava sa kasalukuyang mga API ng Foundry Local SDK, kabilang ang connector ng Python Agent Framework at mga native na audio session.
- In-update ang mga kinakailangan ng workshop sa Python 3.11–3.14, Node.js 22+ at .NET 10, at itinugma ang mga kinakailangan sa engine ng JavaScript package.
- In-update ang mga gabay sa English lab at README para sa kasalukuyang mga CLI command, pagtuklas ng kakayahan ng modelo, lifecycle ng SDK at pagpaparehistro ng custom na modelo.
- Nilinaw kung aling mga dating kilalang isyu ang kailangan pa ring patunayan gamit ang kasalukuyang mga bersyon ng SDK at hardware.
- Nagdagdag ng ulat sa validation at ibinalik ang mga ginabayang pagsasanay sa SDK at agent.
- Ginawang hindi nakadepende ang NPU validation script sa partikular na checkout at paglalarawan ng hardware.
- Pinili ang Agent Framework 1.28.0 para sa pangunahing proyekto ng C# at itinala ang bersyon sa lab para sa iisang agent.
- In-update ang JavaScript SDK sa 2.5.0 at gumamit ng mga native na session para sa chat at transcription.

### Mga inayos
- Pare-parehong pangasiwaan ang mga hindi inaasahang tugon ng judge sa lahat ng evaluation sample nang hindi nag-iimbento ng mga default na score.
- Pinalitan ng naaabot na dokumentasyon ng Olive ang link sa mga recipe ng Olive na hindi na available.
- Itinama ang path ng JavaScript web server papunta sa nakabahaging Zava UI.
- In-update ang link sa impormasyon ng platform matapos magbago ang upstream anchor.
- Huwag isama ang mga bagong nalikhang sample WAV file at mga variant ng lokal na environment file.
- Iulat bilang mga error ang nawawala o walang lamang nalikhang audio file, at magkahiwalay na bilangin ang mga umiiral na file.
- Inayos ang mga lint finding sa Python sample at capstone.
- Panatilihing nasa wastong format na NDJSON ang mga revision event at panghuling evaluation event ng Python capstone.
- Tanggihan ang mga di-wastong pasya ng capstone editor sa halip na ituring ang mga ito bilang pagtanggap.
- Panatilihin ang PCM audio mula sa mga WAV file na may pinalawig o karagdagang RIFF chunk sa JavaScript at C# transcription sample.
- Itinama ang part number, mga tagal at tagubilin sa paggawa sa gabay ng sample audio.

---

## 2026-03-11 — Bahagi 12 at 13, Web UI, Muling Pagsulat ng Whisper, WinML/Pag-aayos sa QNN at Validation

### Idinagdag
- **Bahagi 12: Pagbuo ng Web UI para sa Zava Creative Writer** — bagong gabay sa lab (`labs/part12-zava-ui.md`) na may mga pagsasanay tungkol sa streaming NDJSON, browser `ReadableStream`, mga live na badge ng status ng agent, at real-time na streaming ng teksto ng artikulo
- **Bahagi 13: Kumpleto na ang Workshop** — bagong buod na lab (`labs/part13-workshop-complete.md`) na may pagbabalik-aral sa lahat ng 12 bahagi, mga karagdagang ideya at mga link sa mga mapagkukunan
- **Front end ng Zava UI:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — nakabahaging vanilla HTML/CSS/JS browser interface na ginagamit ng tatlong backend
- **JavaScript HTTP server:** `zava-creative-writer-local/src/javascript/server.mjs` — bagong HTTP server na gaya ng Express, na bumabalot sa orchestrator para magamit ito sa browser
- **C# ASP.NET Core backend:** `zava-creative-writer-local/src/csharp-web/Program.cs` at `ZavaCreativeWriterWeb.csproj` — bagong minimal API project na naghahatid ng UI at nag-i-stream ng NDJSON
- **Generator ng audio sample:** `samples/audio/generate_samples.py` — offline na TTS script na gumagamit ng `pyttsx3` para gumawa ng mga WAV file na may temang Zava para sa Bahagi 9
- **Audio sample:** `samples/audio/zava-full-project-walkthrough.wav` — bagong mas mahabang audio sample para sa pagsubok ng transcription
- **Validation script:** `validate-npu-workaround.ps1` — awtomatikong PowerShell script para patunayan ang NPU/pag-aayos sa QNN sa lahat ng C# sample
- **Mga SVG ng Mermaid diagram:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Suporta sa WinML sa iba't ibang platform:** Lahat ng 3 C# `.csproj` file (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) ay gumagamit na ngayon ng conditional TFM at magkakahiwalay na package reference para sa suporta sa iba't ibang platform. Sa Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset na may QNN EP plugin). Sa mga hindi Windows na sistema: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (base SDK). Pinalitan ng awtomatikong pagtukoy ang naka-hardcode na `win-arm64` RID sa mga proyekto ng Zava. Isinama ang workaround sa transitive dependency upang ibukod ang mga native asset mula sa `Microsoft.ML.OnnxRuntime.Gpu.Linux` na may sirang win-arm64 reference. Inalis ang dating try/catch na workaround sa NPU mula sa lahat ng 7 C# file.

### Mga binago
- **Bahagi 9 (Whisper):** Malaking pagsulat muli — ginagamit na ngayon ng JavaScript ang built-in ng SDK na `AudioClient` (`model.createAudioClient()`) sa halip na manu-manong ONNX Runtime inference; in-update ang mga paglalarawan ng arkitektura, talahanayan ng paghahambing at pipeline diagram para ipakita ang paraan ng JS/C# `AudioClient` kumpara sa paraan ng Python ONNX Runtime
- **Bahagi 11:** In-update ang mga link sa nabigasyon (ngayon ay tumuturo sa Bahagi 12); nagdagdag ng mga na-render na SVG diagram para sa daloy ng tool-calling at sequence
- **Bahagi 10:** In-update ang nabigasyon para dumaan sa Bahagi 12 sa halip na magtapos ang workshop
- **Python Whisper (`foundry-local-whisper.py`):** Pinalawak gamit ang karagdagang mga audio sample at pinahusay na pangangasiwa ng error
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Muling isinulat upang gamitin ang `model.createAudioClient()` kasama ang `audioClient.transcribe()` sa halip na mga manu-manong ONNX Runtime session
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** In-update upang maghatid ng mga static UI file kasabay ng API
- **Zava C# console (`zava-creative-writer-local/src/csharp/Program.cs`):** Inalis ang workaround sa NPU (ngayon ay pinangangasiwaan na ng WinML package)
- **README.md:** Nagdagdag ng seksiyon para sa Bahagi 12 na may mga talahanayan ng code sample at mga dagdag sa backend; nagdagdag ng seksiyon para sa Bahagi 13; in-update ang mga layunin sa pagkatuto at istruktura ng proyekto
- **KNOWN-ISSUES.md:** Inalis ang nalutas nang Isyu #7 (C# Variant ng Modelo ng SDK NPU — pinangangasiwaan na ngayon ng WinML package). Muling binigyan ng numero ang natitirang mga isyu bilang #1–#6. In-update ang mga detalye ng environment gamit ang .NET SDK 10.0.104
- **AGENTS.md:** In-update ang puno ng istruktura ng proyekto gamit ang mga bagong `zava-creative-writer-local` entry (`ui/`, `csharp-web/`, `server.mjs`); in-update ang mga pangunahing package ng C# at mga detalye ng conditional TFM
- **mga lab/part2-foundry-local-sdk.md:** In-update ang `.csproj` halimbawa upang ipakita ang buong pattern para sa iba't ibang platform na may conditional TFM, magkakahiwalay na package reference at paliwanag na tala

### Napatunayan
- Lahat ng 3 C# proyekto (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) ay matagumpay na nabubuo sa Windows ARM64
- Chat sample (`dotnet run chat`): naglo-load ang modelo bilang `phi-3.5-mini-instruct-qnn-npu:1` sa pamamagitan ng WinML/QNN — direktang naglo-load ang variant ng NPU nang walang CPU fallback
- Agent sample (`dotnet run agent`): tumatakbo mula simula hanggang wakas gamit ang multi-turn na pag-uusap, exit code 0
- Foundry Local CLI v0.8.117 at SDK v0.9.0 sa .NET SDK 9.0.312

---

## 2026-03-11 — Mga Pag-aayos sa Code, Paglilinis ng Modelo, Mermaid Diagram at Validation

### Inayos
- **Lahat ng 21 code sample (7 Python, 7 JavaScript, 7 C#):** Nagdagdag ng `model.unload()` / `unload_model()` / `model.UnloadAsync()` paglilinis sa paglabas upang malutas ang mga babala tungkol sa memory leak ng OGA (Kilalang Isyu #4)
- **csharp/WhisperTranscription.cs:** Pinalitan ang marupok na `AppContext.BaseDirectory` relative path ng `FindSamplesDirectory()` na umaakyat sa mga direktoryo upang hanapin ang `samples/audio` nang maaasahan (Kilalang Isyu #7)
- **csharp/csharp.csproj:** Pinalitan ang naka-hardcode na `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` ng fallback na awtomatikong pagtukoy gamit ang `$(NETCoreSdkRuntimeIdentifier)` upang `dotnet run` gumana sa anumang platform nang walang `-r` flag ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Mga binago
- **Bahagi 8:** Pinalitan ang diagram na ASCII box ng loop ng iteration na batay sa eval at ginawang na-render na SVG image
- **Bahagi 10:** Pinalitan ang diagram na ASCII arrow ng compilation pipeline at ginawang na-render na SVG image
- **Bahagi 11:** Ginawang mga na-render na SVG image ang mga diagram ng daloy ng tool-calling at sequence
- **Bahagi 10:** Inilipat ang seksiyong "Kumpleto na ang Workshop!" sa Bahagi 11 (ang panghuling lab); pinalitan ito ng link na "Mga Susunod na Hakbang"
- **KNOWN-ISSUES.md:** Muling sinuri nang buo ang lahat ng isyu gamit ang CLI v0.8.117. Inalis ang mga nalutas na isyu: Memory Leak ng OGA (idinagdag ang paglilinis), path ng Whisper (FindSamplesDirectory), tuloy-tuloy na HTTP 500 sa inference (hindi naulit, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice mga limitasyon (gumagana na ngayon sa `"required"` at tiyak na pagpili ng function sa qwen2.5-0.5b). In-update ang isyu sa JS Whisper — walang laman na ang ibinabalik ng lahat ng file/binary output (regression mula sa v0.9.x, itinaas ang kalubhaan sa Major). In-update ang #4 C# RID gamit ang workaround na awtomatikong tumutukoy at [#497](https://github.com/microsoft/Foundry-Local/issues/497) link. May natitira pang 7 bukas na isyu.
- **javascript/foundry-local-whisper.mjs:** Itinama ang pangalan ng variable para sa paglilinis (`whisperModel` → `model`)

### Napatunayan
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — matagumpay na tumatakbo kasabay ng paglilinis
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — matagumpay na tumatakbo kasabay ng paglilinis
- C#: `dotnet build` matagumpay na tumatakbo nang may 0 babala at 0 error (target na net9.0)
- Pumapasa sa syntax check ang lahat ng 7 Python file `py_compile` pagsusuri ng syntax
- Pumapasa sa validation ng syntax ang lahat ng 7 JavaScript file `node --check` validation ng syntax

---

## 2026-03-10 — Bahagi 11: Tool Calling, Pagpapalawak ng SDK API at Saklaw ng mga Modelo

### Idinagdag
- **Bahagi 11: Tool Calling gamit ang mga Lokal na Modelo** — bagong gabay sa lab (`labs/part11-tool-calling.md`) na may 8 pagsasanay tungkol sa mga schema ng tool, daloy na multi-turn, maraming tool call, mga custom na tool, tool calling ng ChatClient at `tool_choice`
- **Python sample:** `python/foundry-local-tool-calling.py` — tool calling gamit ang `get_weather`/`get_population` mga tool sa pamamagitan ng OpenAI SDK
- **JavaScript sample:** `javascript/foundry-local-tool-calling.mjs` — tool calling gamit ang native na `ChatClient` (`model.createChatClient()`)
- **C# sample:** `csharp/ToolCalling.cs` — tool calling gamit ang `ChatTool.CreateFunctionTool()` OpenAI C# SDK
- **Bahagi 2, Pagsasanay 7:** Native na `ChatClient` — `model.createChatClient()` (JS) at `model.GetChatClientAsync()` (C#) bilang mga alternatibo sa OpenAI SDK
- **Bahagi 2, Pagsasanay 8:** Mga variant ng modelo at pagpili ng hardware — `selectVariant()`, `variants`, talahanayan ng variant ng NPU (7 modelo)
- **Bahagi 2, Pagsasanay 9:** Mga pag-upgrade ng modelo at pag-refresh ng katalogo — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Bahagi 2, Pagsasanay 10:** Mga reasoning model — `phi-4-mini-reasoning` na may `<think>` mga halimbawa ng pag-parse ng tag
- **Bahagi 3, Pagsasanay 4:** `createChatClient` bilang alternatibo sa OpenAI SDK, na may dokumentasyon ng pattern ng streaming callback
- **AGENTS.md:** Idinagdag ang mga kumbensiyon sa coding para sa Tool Calling, ChatClient at Reasoning Models

### Mga binago
- **Bahagi 1:** Pinalawak ang katalogo ng modelo — idinagdag ang phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Bahagi 2:** Pinalawak ang mga talahanayan ng sanggunian ng API — idinagdag ang `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Bahagi 2:** Muling binigyan ng numero ang mga pagsasanay 7–9 bilang 10–13 upang bigyang-daan ang mga bagong pagsasanay
- **Bahagi 3:** In-update ang talahanayan ng Mahahalagang Aral upang isama ang native na ChatClient
- **README.md:** Nagdagdag ng seksiyon para sa Bahagi 11 na may talahanayan ng code sample; nagdagdag ng layunin sa pagkatuto #11; in-update ang puno ng istruktura ng proyekto
- **csharp/Program.cs:** Idinagdag ang `toolcall` case sa CLI router at in-update ang tekstong pantulong

---

## 2026-03-09 — Pag-update sa SDK v0.9.0, British English at Validation

### Mga binago
- **Lahat ng code sample (Python, JavaScript, C#):** In-update upang gamitin ang API ng Foundry Local SDK v0.9.0 — inayos ang `await catalog.getModel()` (nawawala `await`), in-update ang `FoundryLocalManager` mga pattern ng init, inayos ang pagtuklas ng endpoint
- **Lahat ng gabay sa lab (Mga Bahagi 1–10):** Ginawang British English (colour, catalogue, optimised, atbp.)
- **Lahat ng gabay sa lab:** In-update ang mga halimbawa ng SDK code upang tumugma sa API ng v0.9.0
- **Lahat ng gabay sa lab:** In-update ang mga talahanayan ng sanggunian sa API at mga bloke ng code ng pagsasanay
- **Kritikal na pag-aayos sa JavaScript:** Idinagdag ang nawawalang `await` sa `catalog.getModel()` — nagbalik ng `Promise` hindi isang `Model` object, na nagdulot ng mga hindi napansing pagkabigo sa mga kasunod na hakbang

### Napatunayan
- Matagumpay na tumatakbo ang lahat ng halimbawa sa Python laban sa serbisyo ng Foundry Local
- Matagumpay na tumatakbo ang lahat ng halimbawa sa JavaScript (Node.js 18 pataas)
- C# na project ay binubuo at tumatakbo sa .NET 9.0 (paurong na katugma ng assembly ng SDK na net8.0)
- Binago at sinuri ang 29 na file sa buong workshop

---

## Indeks ng mga File

| File | Huling Na-update | Paglalarawan |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Pinalawak na katalogo ng modelo |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Mga bagong pagsasanay 7–10, pinalawak na mga talahanayan ng API |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Bagong Pagsasanay 4 (ChatClient), in-update ang mga pangunahing punto |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + Ingles Britaniko |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + Ingles Britaniko |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + Ingles Britaniko |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + Ingles Britaniko |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diyagramang Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + Ingles Britaniko |
| `labs/part10-custom-models.md` | 2026-03-11 | Diyagramang Mermaid, inilipat ang Workshop Complete sa Bahagi 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Bagong lab, mga diyagramang Mermaid, seksyong Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Bago: halimbawa ng pagtawag sa tool |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Bago: halimbawa ng pagtawag sa tool |
| `csharp/ToolCalling.cs` | 2026-03-10 | Bago: halimbawa ng pagtawag sa tool |
| `csharp/Program.cs` | 2026-03-10 | Idinagdag ang `toolcall` CLI command |
| `README.md` | 2026-03-10 | Bahagi 11, istruktura ng proyekto |
| `AGENTS.md` | 2026-03-10 | Mga kumbensiyon sa pagtawag sa tool + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Inalis ang nalutas nang Isyu #7, 6 na bukas na isyu ang natitira |
| `csharp/csharp.csproj` | 2026-03-11 | Cross-platform na TFM, WinML/mga kondisyunal na sanggunian ng base SDK |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Cross-platform na TFM, awtomatikong pagtukoy sa RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Cross-platform na TFM, awtomatikong pagtukoy sa RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Inalis ang workaround na try/catch para sa NPU |
| `csharp/SingleAgent.cs` | 2026-03-11 | Inalis ang workaround na try/catch para sa NPU |
| `csharp/MultiAgent.cs` | 2026-03-11 | Inalis ang workaround na try/catch para sa NPU |
| `csharp/RagPipeline.cs` | 2026-03-11 | Inalis ang workaround na try/catch para sa NPU |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Inalis ang workaround na try/catch para sa NPU |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Halimbawa ng cross-platform na .csproj |
| `AGENTS.md` | 2026-03-11 | In-update ang mga package at detalye ng# C at TFM |
| `CHANGELOG.md` | 2026-03-11 | Ang file na ito |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->