# កំណត់ហេតុនៃការផ្លាស់ប្តូរ — Foundry Local Workshop

ការផ្លាស់ប្តូរសំខាន់ៗទាំងអស់ចំពោះសិក្ខាសាលានេះ ត្រូវបានកត់ត្រាខាងក្រោម។

---

## មិនទាន់ចេញផ្សាយ — ការធ្វើបច្ចុប្បន្នភាព SDK និងសិក្ខាសាលា

### បានផ្លាស់ប្តូរ
- បានផ្ទេរ Python, JavaScript និង C# គំរូ និង backend របស់ Zava ទៅប្រើ API របស់ Foundry Local SDK បច្ចុប្បន្ន រួមទាំង connector របស់ Python Agent Framework និង native audio sessions។
- បានធ្វើបច្ចុប្បន្នភាពតម្រូវការជាមុនរបស់សិក្ខាសាលាទៅជា Python 3.11–3.14, Node.js 22+ និង .NET 10 ព្រមទាំងធ្វើឱ្យតម្រូវការកំណែ engine របស់ JavaScript package ស្របគ្នា។
- បានកែសម្រួលសៀវភៅណែនាំមន្ទីរពិសោធន៍ជាភាសាអង់គ្លេស និង README ឱ្យស្របនឹងពាក្យបញ្ជា CLI បច្ចុប្បន្ន ការរកឃើញសមត្ថភាពម៉ូដែល វដ្តជីវិត SDK និងការចុះបញ្ជីម៉ូដែលផ្ទាល់ខ្លួន។
- បានបញ្ជាក់ឱ្យច្បាស់ថា បញ្ហាដែលគេដឹងពីមុនណាខ្លះនៅតែត្រូវការផ្ទៀងផ្ទាត់ជាមួយកំណែ SDK និង hardware បច្ចុប្បន្ន។
- បានបន្ថែមរបាយការណ៍ផ្ទៀងផ្ទាត់ និងស្ដារលំហាត់ SDK និង agent ដែលមានការណែនាំជាជំហានៗ។
- បានធ្វើឱ្យស្គ្រីបផ្ទៀងផ្ទាត់ NPU មិនពឹងផ្អែកលើ checkout ឬការពិពណ៌នា hardware ជាក់លាក់ណាមួយ។
- បានជ្រើសរើស Agent Framework 1.28.0 សម្រាប់គម្រោង C# ចម្បង ហើយបានកត់ចំណាំកំណែនៅក្នុងមន្ទីរពិសោធន៍ single-agent។
- បានធ្វើបច្ចុប្បន្នភាព JavaScript SDK ទៅ 2.5.0 ហើយប្រើ native sessions សម្រាប់ chat និង transcription។

### បានកែ
- ដោះស្រាយចម្លើយមិនបានរំពឹងទុកពី judge ឱ្យមានភាពស៊ីសង្វាក់គ្នានៅគ្រប់គំរូវាយតម្លៃ ដោយមិនបង្កើតពិន្ទុលំនាំដើមឡើយ។
- បានជំនួសតំណ Olive recipes ដែលមិនអាចប្រើបាន ដោយតំណទៅឯកសារ Olive ដែលអាចចូលបាន។
- បានកែផ្លូវរបស់ web server JavaScript ទៅកាន់ Zava UI ដែលចែករំលែក។
- បានធ្វើបច្ចុប្បន្នភាពតំណព័ត៌មាន platform បន្ទាប់ពី anchor ខាង upstream ត្រូវបានប្ដូរ។
- មិនរាប់បញ្ចូលឯកសារ WAV គំរូដែលទើបបង្កើត និងឯកសារបរិស្ថានមូលដ្ឋានដែលមានទម្រង់ខុសៗគ្នា។
- រាយការណ៍ឯកសារអូឌីយ៉ូដែលបានបង្កើតបាត់ ឬទទេជាកំហុស ហើយរាប់ឯកសារដែលមានដោយឡែក។
- ដោះស្រាយការរកឃើញ lint នៅក្នុងគំរូ Python និង capstone។
- រក្សាព្រឹត្តិការណ៍ revision និងការវាយតម្លៃចុងក្រោយរបស់ Python capstone ឱ្យមានទម្រង់ NDJSON ត្រឹមត្រូវ។
- បដិសេធការសម្រេចរបស់ capstone editor ដែលមិនត្រឹមត្រូវ ជំនួសឱ្យចាត់ទុកវាថាជាការទទួលយក។
- រក្សាទុកអូឌីយ៉ូ PCM ពីឯកសារ WAV ដែលមាន RIFF chunks បន្ថែម ឬមានទំហំបន្ថែម នៅក្នុងគំរូ JavaScript និង C# សម្រាប់ transcription។
- កែផ្នែកលេខ មាតិកាអំពីរយៈពេល និងសេចក្ដីណែនាំបង្កើត នៅក្នុងមគ្គុទ្ទេសក៍អូឌីយ៉ូគំរូ។

---

## 2026-03-11 — ផ្នែក 12 និង 13, Web UI, ការសរសេរ Whisper ឡើងវិញ, WinML/ការកែ QNN និងការផ្ទៀងផ្ទាត់

### បានបន្ថែម
- **ផ្នែក 12៖ ការបង្កើត Web UI សម្រាប់ Zava Creative Writer** — មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍ថ្មី (`labs/part12-zava-ui.md`) ដែលមានលំហាត់អំពី NDJSON streaming, browser `ReadableStream`ការបង្ហាញស្ថានភាព agent ផ្ទាល់ និងការបញ្ជូនអត្ថបទអត្ថបទក្នុងពេលជាក់ស្ដែង
- **ផ្នែក 13៖ បញ្ចប់សិក្ខាសាលា** — មន្ទីរពិសោធន៍សង្ខេបថ្មី (`labs/part13-workshop-complete.md`) ដែលមានការរំលឹកផ្នែកទាំង 12 គំនិតបន្ថែម និងតំណធនធាន
- **ផ្នែកខាងមុខរបស់ Zava UI:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — HTML សាមញ្ញដែលចែករំលែក/CSS/JS browser interface ដែល backend ទាំងបីប្រើ
- **JavaScript HTTP server:** `zava-creative-writer-local/src/javascript/server.mjs` — HTTP server រចនាបថ Express ថ្មី ដែលរុំ orchestrator ដើម្បីឱ្យអាចចូលប្រើតាម browser
- **C# backend ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` និង `ZavaCreativeWriterWeb.csproj` — គម្រោង minimal API ថ្មី ដែលផ្ដល់ UI និងបញ្ជូន NDJSON ជាបន្តបន្ទាប់
- **កម្មវិធីបង្កើតគំរូអូឌីយ៉ូ:** `samples/audio/generate_samples.py` — ស្គ្រីប TTS ក្រៅបណ្ដាញ ដោយប្រើ `pyttsx3` ដើម្បីបង្កើតឯកសារ WAV តាមប្រធានបទ Zava សម្រាប់ផ្នែក 9
- **គំរូអូឌីយ៉ូ:** `samples/audio/zava-full-project-walkthrough.wav` — គំរូអូឌីយ៉ូថ្មីដែលមានរយៈពេលវែងជាងមុន សម្រាប់សាកល្បង transcription
- **ស្គ្រីបផ្ទៀងផ្ទាត់:** `validate-npu-workaround.ps1` — ស្គ្រីប PowerShell ស្វ័យប្រវត្តិ ដើម្បីផ្ទៀងផ្ទាត់ NPU/ដំណោះស្រាយបណ្ដោះអាសន្ន QNN នៅគ្រប់គំរូ C# ទាំងអស់
- **ឯកសារ SVG គំនូសតាង Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **ការគាំទ្រ WinML ឆ្លង platform:** ឯកសារ C ទាំង 3# `.csproj` ឥឡូវប្រើ (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) TFM តាមលក្ខខណ្ឌ និង package references ដែលមិនអាចប្រើរួមគ្នា ដើម្បីគាំទ្រឆ្លង platform។ នៅលើ Windows៖ `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset ដែលរួមមាន QNN EP plugin)។ នៅលើ platform មិនមែន Windows៖ `net9.0` TFM + `Microsoft.AI.Foundry.Local` (base SDK)។ `win-arm64` RID ដែលបាន hardcode នៅក្នុងគម្រោង Zava ត្រូវបានជំនួសដោយការរកឃើញស្វ័យប្រវត្តិ។ ដំណោះស្រាយបណ្ដោះអាសន្នសម្រាប់ transitive dependency មិនរាប់បញ្ចូល native assets ពី `Microsoft.ML.OnnxRuntime.Gpu.Linux` ដែលមានសេចក្ដីយោង win-arm64 ខូច។ ដំណោះស្រាយបណ្ដោះអាសន្ន try/catch សម្រាប់ NPU មុននេះ ត្រូវបានដកចេញពីឯកសារ C ទាំង 7# ។

### បានផ្លាស់ប្តូរ
- **ផ្នែក 9 (Whisper):** បានសរសេរឡើងវិញយ៉ាងច្រើន — ឥឡូវ JavaScript ប្រើ `AudioClient` (`model.createAudioClient()`) ដែលភ្ជាប់មកជាមួយ SDK ជំនួសឱ្យការអនុវត្ត ONNX Runtime ដោយដៃ; បានធ្វើបច្ចុប្បន្នភាពការពិពណ៌នាស្ថាបត្យកម្ម តារាងប្រៀបធៀប និងគំនូសតាង pipeline ឱ្យបង្ហាញពីវិធីសាស្ត្រ JS/និង C# `AudioClient` ប្រៀបធៀបនឹងវិធីសាស្ត្រ Python ONNX Runtime
- **ផ្នែក 11:** បានធ្វើបច្ចុប្បន្នភាពតំណរុករក (ឥឡូវចង្អុលទៅផ្នែក 12); បានបន្ថែមគំនូសតាង SVG ដែលបានបង្ហាញ សម្រាប់លំហូរ tool-calling និងលំដាប់ប្រតិបត្តិការ
- **ផ្នែក 10:** បានធ្វើបច្ចុប្បន្នភាពការរុករកឱ្យបន្តទៅផ្នែក 12 ជំនួសឱ្យបញ្ចប់សិក្ខាសាលា
- **Python Whisper (`foundry-local-whisper.py`):** បានពង្រីកដោយបន្ថែមគំរូអូឌីយ៉ូ និងកែលម្អការដោះស្រាយកំហុស
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** បានសរសេរឡើងវិញឱ្យប្រើ `model.createAudioClient()` ជាមួយ `audioClient.transcribe()` ជំនួសឱ្យ ONNX Runtime sessions ដោយដៃ
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** បានធ្វើបច្ចុប្បន្នភាពឱ្យផ្ដល់ឯកសារ UI ឋិតិវន្តជាមួយ API
- **Zava C# console (`zava-creative-writer-local/src/csharp/Program.cs`):** បានដកដំណោះស្រាយបណ្ដោះអាសន្នសម្រាប់ NPU ចេញ (ឥឡូវត្រូវបានគ្រប់គ្រងដោយ WinML package)
- **README.md:** បានបន្ថែមផ្នែក 12 ដែលមានតារាងគំរូកូដ និងការបន្ថែម backend; បានបន្ថែមផ្នែក 13; បានធ្វើបច្ចុប្បន្នភាពគោលបំណងសិក្សា និងរចនាសម្ព័ន្ធគម្រោង
- **KNOWN-ISSUES.md:** បានដកបញ្ហា Issue ដែលដោះស្រាយរួចចេញ #7 (C# SDK NPU Model Variant — ឥឡូវត្រូវបានគ្រប់គ្រងដោយ WinML package)។ បានរៀបលេខបញ្ហាដែលនៅសល់ឡើងវិញទៅជា #1–#6។ បានធ្វើបច្ចុប្បន្នភាពព័ត៌មានបរិស្ថានជាមួយ .NET SDK 10.0.104
- **AGENTS.md:** បានធ្វើបច្ចុប្បន្នភាពមែកធាងរចនាសម្ព័ន្ធគម្រោងជាមួយធាតុ `zava-creative-writer-local` ថ្មីៗ (`ui/`, `csharp-web/`, `server.mjs`); បានធ្វើបច្ចុប្បន្នភាព package សំខាន់ៗរបស់ C# និងព័ត៌មានលម្អិត TFM តាមលក្ខខណ្ឌ
- **មន្ទីរពិសោធន៍/part2-foundry-local-sdk.md:** បានធ្វើបច្ចុប្បន្នភាព `.csproj` ឧទាហរណ៍ ដើម្បីបង្ហាញលំនាំឆ្លង platform ពេញលេញ ដោយប្រើ TFM តាមលក្ខខណ្ឌ package references ដែលមិនអាចប្រើរួមគ្នា និងកំណត់ចំណាំពន្យល់

### បានផ្ទៀងផ្ទាត់
- គម្រោង C ទាំង 3# ទាំងអស់ (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) សាងសង់បានជោគជ័យលើ Windows ARM64
- គំរូ Chat (`dotnet run chat`)៖ ម៉ូដែលផ្ទុកជា `phi-3.5-mini-instruct-qnn-npu:1` តាមរយៈ WinML/QNN — វ៉ារ្យ៉ង់ NPU ផ្ទុកដោយផ្ទាល់ ដោយមិនប្ដូរទៅប្រើ CPU
- គំរូ Agent (`dotnet run agent`)៖ ដំណើរការពីដើមដល់ចប់ជាមួយការសន្ទនាច្រើនជុំ និង exit code 0
- Foundry Local CLI v0.8.117 និង SDK v0.9.0 លើ .NET SDK 9.0.312

---

## 2026-03-11 — ការកែតម្រូវកូដ ការសម្អាតម៉ូដែល គំនូសតាង Mermaid និងការផ្ទៀងផ្ទាត់

### បានកែ
- **គំរូកូដទាំង 21 (Python 7, JavaScript 7, C 7#):** បានបន្ថែម `model.unload()` / `unload_model()` / `model.UnloadAsync()` ការសម្អាតពេលចេញ ដើម្បីដោះស្រាយការព្រមានអំពី OGA memory leak (បញ្ហាដែលគេដឹង #4)
- **csharp/WhisperTranscription.cs:** បានជំនួស `AppContext.BaseDirectory` ផ្លូវ relative ដែលងាយខូច ដោយ `FindSamplesDirectory()` ដែលដើរឡើងតាមថត ដើម្បីស្វែងរក `samples/audio` បានយ៉ាងជឿទុកចិត្ត (បញ្ហាដែលគេដឹង #7)
- **csharp/csharp.csproj:** បានជំនួស `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` ដែលបាន hardcode ដោយ fallback រកឃើញស្វ័យប្រវត្តិ ដោយប្រើ `$(NETCoreSdkRuntimeIdentifier)` ដូច្នេះ `dotnet run` ដំណើរការបានលើគ្រប់ platform ដោយមិនចាំបាច់មាន `-r` flag ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### បានផ្លាស់ប្តូរ
- **ផ្នែក 8:** បានបម្លែង eval-driven iteration loop ពីគំនូសតាងប្រអប់ ASCII ទៅជារូបភាព SVG ដែលបានបង្ហាញ
- **ផ្នែក 10:** បានបម្លែងគំនូសតាង compilation pipeline ពីព្រួញ ASCII ទៅជារូបភាព SVG ដែលបានបង្ហាញ
- **ផ្នែក 11:** បានបម្លែងគំនូសតាងលំហូរ និងលំដាប់ប្រតិបត្តិការរបស់ tool-calling ទៅជារូបភាព SVG ដែលបានបង្ហាញ
- **ផ្នែក 10:** បានផ្លាស់ទីផ្នែក «បញ្ចប់សិក្ខាសាលា!» (ទៅមន្ទីរពិសោធន៍ចុងក្រោយ); បានជំនួសដោយតំណ «ជំហានបន្ទាប់»
- **KNOWN-ISSUES.md:** បានផ្ទៀងផ្ទាត់បញ្ហាទាំងអស់ឡើងវិញយ៉ាងពេញលេញធៀបនឹង CLI v0.8.117។ បានដកបញ្ហាដែលដោះស្រាយរួច៖ OGA Memory Leak (បានបន្ថែមការសម្អាត)ផ្លូវ Whisper (FindSamplesDirectory)HTTP 500 ក្នុងអំឡុងពេល inference បន្ត (មិនអាចធ្វើឱ្យកើតឡើងវិញបាន, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice ដែនកំណត់ (ឥឡូវដំណើរការជាមួយ `"required"` និងការកំណត់គោលដៅ function ជាក់លាក់លើ qwen2.5-0.5b)។ បានធ្វើបច្ចុប្បន្នភាពបញ្ហា JS Whisper — ឥឡូវឯកសារទាំងអស់ត្រឡប់លទ្ធផលទទេ/ជាទិន្នន័យ binary (ជាការធ្លាក់ចុះពី v0.9.x ហើយកម្រិតធ្ងន់ធ្ងរត្រូវបានលើកទៅ Major)។ បានធ្វើបច្ចុប្បន្នភាព #C 4# RID ជាមួយដំណោះស្រាយបណ្ដោះអាសន្នសម្រាប់ការរកឃើញស្វ័យប្រវត្តិ និង [#497](https://github.com/microsoft/Foundry-Local/issues/497) តំណ។ នៅសល់បញ្ហាបើកចំហ 7។
- **javascript/foundry-local-whisper.mjs:** បានកែឈ្មោះអថេរសម្អាត (`whisperModel` → `model`)

### បានផ្ទៀងផ្ទាត់
- Python៖ `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — ដំណើរការបានជោគជ័យជាមួយការសម្អាត
- JavaScript៖ `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — ដំណើរការបានជោគជ័យជាមួយការសម្អាត
- C#: `dotnet build` ជោគជ័យ ដោយគ្មានការព្រមាន 0 និងកំហុស 0 (គោលដៅ net9.0)
- ឯកសារ Python ទាំង 7 ឆ្លងកាត់ `py_compile` ការត្រួតពិនិត្យ syntax
- ឯកសារ JavaScript ទាំង 7 ឆ្លងកាត់ `node --check` ការផ្ទៀងផ្ទាត់ syntax

---

## 2026-03-10 — ផ្នែក 11៖ Tool Calling, ការពង្រីក SDK API និងការគ្របដណ្ដប់ម៉ូដែល

### បានបន្ថែម
- **ផ្នែក 11៖ Tool Calling ជាមួយ Local Models** — មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍ថ្មី (`labs/part11-tool-calling.md`) ដែលមានលំហាត់ 8 អំពី tool schemas លំហូរច្រើនជុំ ការហៅ tool ច្រើន custom tools ការហៅ tool តាម ChatClient និង `tool_choice`
- **គំរូ Python:** `python/foundry-local-tool-calling.py` — ការហៅ tool ជាមួយ `get_weather`/`get_population` tools ដោយប្រើ OpenAI SDK
- **គំរូ JavaScript:** `javascript/foundry-local-tool-calling.mjs` — ការហៅ tool ដោយប្រើ `ChatClient` (`model.createChatClient()`)
- **C# គំរូ:** `csharp/ToolCalling.cs` — ការហៅ tool ដោយប្រើ `ChatTool.CreateFunctionTool()` ជាមួយ OpenAI C# SDK
- **ផ្នែក 2 លំហាត់ 7:** ដើម `ChatClient` — `model.createChatClient()` (JS) និង `model.GetChatClientAsync()` (C#) ជាជម្រើសជំនួស OpenAI SDK
- **ផ្នែក 2 លំហាត់ 8:** វ៉ារ្យ៉ង់ម៉ូដែល និងការជ្រើសរើស hardware — `selectVariant()`, `variants`, តារាងវ៉ារ្យ៉ង់ NPU (ម៉ូដែល 7)
- **ផ្នែក 2 លំហាត់ 9:** ការដំឡើងកំណែម៉ូដែល និងការធ្វើឱ្យកាតាឡុកស្រស់ — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **ផ្នែក 2 លំហាត់ 10:** ម៉ូដែល reasoning — `phi-4-mini-reasoning` ជាមួយ `<think>` ឧទាហរណ៍ parsing tag
- **ផ្នែក 3 លំហាត់ 4:** `createChatClient` ជាជម្រើសជំនួស OpenAI SDK ជាមួយឯកសារពន្យល់អំពីលំនាំ streaming callback
- **AGENTS.md:** បានបន្ថែមក្បួនសរសេរកូដសម្រាប់ Tool Calling, ChatClient និង Reasoning Models

### បានផ្លាស់ប្តូរ
- **ផ្នែក 1:** បានពង្រីកកាតាឡុកម៉ូដែល — បានបន្ថែម phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **ផ្នែក 2:** បានពង្រីកតារាងឯកសារយោង API — បានបន្ថែម `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **ផ្នែក 2:** បានរៀបលេខលំហាត់ 7-9 ឡើងវិញទៅជា 10-13 ដើម្បីដាក់បញ្ចូលលំហាត់ថ្មី
- **ផ្នែក 3:** បានធ្វើបច្ចុប្បន្នភាពតារាង Key Takeaways ដើម្បីរួមបញ្ចូល ChatClient ដើម
- **README.md:** បានបន្ថែមផ្នែក 11 ដែលមានតារាងគំរូកូដ; បានបន្ថែមគោលបំណងសិក្សា #11; បានធ្វើបច្ចុប្បន្នភាពមែកធាងរចនាសម្ព័ន្ធគម្រោង
- **csharp/Program.cs:** បានបន្ថែម `toolcall` case ទៅ CLI router និងធ្វើបច្ចុប្បន្នភាពអត្ថបទជំនួយ

---

## 2026-03-09 — ការធ្វើបច្ចុប្បន្នភាព SDK v0.9.0 ភាសាអង់គ្លេសបែបអង់គ្លេស និងការផ្ទៀងផ្ទាត់

### បានផ្លាស់ប្តូរ
- **គំរូកូដទាំងអស់ (Python, JavaScript, C#):** បានធ្វើបច្ចុប្បន្នភាពទៅ API របស់ Foundry Local SDK v0.9.0 — បានកែ `await catalog.getModel()` (ដែលបាត់ `await`)បានធ្វើបច្ចុប្បន្នភាព `FoundryLocalManager` លំនាំ init និងបានកែការរកឃើញ endpoint
- **មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍ទាំងអស់ (ផ្នែក 1-10):** បានបម្លែងទៅជាភាសាអង់គ្លេសបែបអង់គ្លេស (colour, catalogue, optimised ជាដើម)
- **មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍ទាំងអស់:** បានធ្វើបច្ចុប្បន្នភាពឧទាហរណ៍កូដ SDK ឱ្យត្រូវនឹង API របស់ v0.9.0
- **មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍ទាំងអស់:** បានធ្វើបច្ចុប្បន្នភាពតារាងឯកសារយោង API និងប្លុកកូដលំហាត់
- **ការកែសម្រួលសំខាន់សម្រាប់ JavaScript:** បានបន្ថែមអ្វីដែលខ្វះ `await` លើ `catalog.getModel()` — បានត្រឡប់ជា `Promise` មិនមែនជា `Model` វត្ថុ ដែលបណ្ដាលឱ្យមានការបរាជ័យស្ងាត់នៅដំណាក់កាលបន្ទាប់

### បានផ្ទៀងផ្ទាត់
- គំរូ Python ទាំងអស់ដំណើរការដោយជោគជ័យជាមួយសេវា Foundry Local
- គំរូ JavaScript ទាំងអស់ដំណើរការដោយជោគជ័យ (Node.js 18 ឡើងទៅ)
- C# គម្រោងបង្កើត និងដំណើរការលើ .NET 9.0 (ភាពឆបគ្នាទៅមុខពី assembly SDK net8.0)
- បានកែប្រែ និងផ្ទៀងផ្ទាត់ឯកសារចំនួន 29 នៅទូទាំងសិក្ខាសាលា

---

## លិបិក្រមឯកសារ

| ឯកសារ | ធ្វើបច្ចុប្បន្នភាពចុងក្រោយ | ការពិពណ៌នា |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | បានពង្រីកកាតាឡុកម៉ូដែល |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | លំហាត់ថ្មី 7-10 និងតារាង API ដែលបានពង្រីក |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | លំហាត់ទី 4 ថ្មី (ChatClient)បានធ្វើបច្ចុប្បន្នភាពចំណុចសំខាន់ៗ |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + អង់គ្លេសបែបអង់គ្លេស |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + អង់គ្លេសបែបអង់គ្លេស |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + អង់គ្លេសបែបអង់គ្លេស |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + អង់គ្លេសបែបអង់គ្លេស |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | ដ្យាក្រាម Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + អង់គ្លេសបែបអង់គ្លេស |
| `labs/part10-custom-models.md` | 2026-03-11 | ដ្យាក្រាម Mermaid និងបានផ្លាស់ទី «សិក្ខាសាលាបានបញ្ចប់» ទៅផ្នែកទី 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | មន្ទីរពិសោធន៍ថ្មី ដ្យាក្រាម Mermaid និងផ្នែក «សិក្ខាសាលាបានបញ្ចប់» |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | ថ្មី៖ គំរូហៅឧបករណ៍ |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | ថ្មី៖ គំរូហៅឧបករណ៍ |
| `csharp/ToolCalling.cs` | 2026-03-10 | ថ្មី៖ គំរូហៅឧបករណ៍ |
| `csharp/Program.cs` | 2026-03-10 | បានបន្ថែម `toolcall` ពាក្យបញ្ជា CLI |
| `README.md` | 2026-03-10 | ផ្នែកទី 11 រចនាសម្ព័ន្ធគម្រោង |
| `AGENTS.md` | 2026-03-10 | ការហៅឧបករណ៍ + អនុសញ្ញា ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | បានដក Issue ដែលបានដោះស្រាយចេញ #7 នៅសល់ 6 Issue ដែលបើក |
| `csharp/csharp.csproj` | 2026-03-11 | TFM ឆ្លងវេទិកា, WinML/ឯកសារយោង SDK មូលដ្ឋានតាមលក្ខខណ្ឌ |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM ឆ្លងវេទិកា និងរកឃើញ RID ដោយស្វ័យប្រវត្តិ |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM ឆ្លងវេទិកា និងរកឃើញ RID ដោយស្វ័យប្រវត្តិ |
| `csharp/BasicChat.cs` | 2026-03-11 | បានដកការសាកល្បង NPU/វិធីដោះស្រាយបណ្ដោះអាសន្នដោយ catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | បានដកការសាកល្បង NPU/វិធីដោះស្រាយបណ្ដោះអាសន្នដោយ catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | បានដកការសាកល្បង NPU/វិធីដោះស្រាយបណ្ដោះអាសន្នដោយ catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | បានដកការសាកល្បង NPU/វិធីដោះស្រាយបណ្ដោះអាសន្នដោយ catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | បានដកការសាកល្បង NPU/វិធីដោះស្រាយបណ្ដោះអាសន្នដោយ catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | ឧទាហរណ៍ .csproj ឆ្លងវេទិកា |
| `AGENTS.md` | 2026-03-11 | បានធ្វើបច្ចុប្បន្នភាព C# កញ្ចប់ និងព័ត៌មានលម្អិត TFM |
| `CHANGELOG.md` | 2026-03-11 | ឯកសារនេះ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->