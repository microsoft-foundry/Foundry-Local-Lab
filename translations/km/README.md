<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# សិក្ខាសាលា Foundry Local - បង្កើតកម្មវិធី AI លើឧបករណ៍ផ្ទាល់ខ្លួន

សិក្ខាសាលាអនុវត្តផ្ទាល់សម្រាប់ដំណើរការម៉ូដែលភាសានៅលើម៉ាស៊ីនផ្ទាល់ខ្លួន និងបង្កើតកម្មវិធីឆ្លាតវៃដោយប្រើ [Foundry Local](https://foundrylocal.ai) និង [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **តើ Foundry Local ជាអ្វី?** Foundry Local គឺជាកម្មវិធីដំណើរការទម្ងន់ស្រាល ដែលអនុញ្ញាតឱ្យអ្នកទាញយក គ្រប់គ្រង និងផ្តល់សេវាម៉ូដែលភាសាទាំងស្រុងនៅលើផ្នែករឹងរបស់អ្នក។ វាផ្តល់ជូន **API ដែលឆបគ្នាជាមួយ OpenAI** ដូច្នេះ ឧបករណ៍ ឬ SDK ណាមួយដែលគាំទ្រ OpenAI អាចភ្ជាប់បាន ដោយមិនត្រូវការគណនី cloud ឡើយ។

### 🌐 ការគាំទ្រច្រើនភាសា

#### គាំទ្រតាមរយៈ GitHub Action (ធ្វើបច្ចុប្បន្នភាពដោយស្វ័យប្រវត្តិ និងជានិច្ច)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[អារ៉ាប់](../ar/README.md) | [បង់ក្លាដែស](../bn/README.md) | [ប៊ុលហ្គារី](../bg/README.md) | [ភូមា (មីយ៉ាន់ម៉ា)](../my/README.md) | [ចិន (អក្សរសាមញ្ញ)](../zh-CN/README.md) | [ចិន (អក្សរបុរាណ ហុងកុង)](../zh-HK/README.md) | [ចិន (អក្សរបុរាណ ម៉ាកាវ)](../zh-MO/README.md) | [ចិន (អក្សរបុរាណ តៃវ៉ាន់)](../zh-TW/README.md) | [ក្រូអាត](../hr/README.md) | [ឆែក](../cs/README.md) | [ដាណឺម៉ាក](../da/README.md) | [ហូឡង់](../nl/README.md) | [អេស្តូនី](../et/README.md) | [ហ្វាំងឡង់](../fi/README.md) | [បារាំង](../fr/README.md) | [អាល្លឺម៉ង់](../de/README.md) | [ក្រិក](../el/README.md) | [ហេប្រឺ](../he/README.md) | [ហិណ្ឌូ](../hi/README.md) | [ហុងគ្រី](../hu/README.md) | [ឥណ្ឌូនេស៊ី](../id/README.md) | [អ៊ីតាលី](../it/README.md) | [ជប៉ុន](../ja/README.md) | [កណ្ណដា](../kn/README.md) | [ខ្មែរ](./README.md) | [កូរ៉េ](../ko/README.md) | [លីទុយអានី](../lt/README.md) | [ម៉ាឡេ](../ms/README.md) | [ម៉ាឡាយ៉ាឡាម](../ml/README.md) | [ម៉ារ៉ាធី](../mr/README.md) | [នេប៉ាល់](../ne/README.md) | [ពីដជីននីហ្សេរីយ៉ា](../pcm/README.md) | [ន័រវែស](../no/README.md) | [ពែរ្ស (ហ្វាស៊ី)](../fa/README.md) | [ប៉ូឡូញ](../pl/README.md) | [ព័រទុយហ្គាល់ (ប្រេស៊ីល)](../pt-BR/README.md) | [ព័រទុយហ្គាល់ (ព័រទុយហ្គាល់)](../pt-PT/README.md) | [ពុនចាប៊ី (អក្សរគុមុគី)](../pa/README.md) | [រ៉ូម៉ានី](../ro/README.md) | [រុស្ស៊ី](../ru/README.md) | [ស៊ែប៊ី (អក្សរស៊ីរីលិក)](../sr/README.md) | [ស្លូវ៉ាគី](../sk/README.md) | [ស្លូវេនី](../sl/README.md) | [អេស្ប៉ាញ](../es/README.md) | [ស្វាហ៊ីលី](../sw/README.md) | [ស៊ុយអែត](../sv/README.md) | [តាកាឡុក (ហ្វីលីពីណូ)](../tl/README.md) | [តាមីល](../ta/README.md) | [តេលូហ្គូ](../te/README.md) | [ថៃ](../th/README.md) | [តួកគី](../tr/README.md) | [អ៊ុយក្រែន](../uk/README.md) | [អ៊ូរឌូ](../ur/README.md) | [វៀតណាម](../vi/README.md)

> **ចូលក្លូនក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន?**
>
> ឃ្លាំងកូដនេះមានការបកប្រែជាង 50 ភាសា ដែលបង្កើនទំហំទាញយកយ៉ាងច្រើន។ ដើម្បីក្លូនដោយមិនមានការបកប្រែ សូមប្រើ sparse checkout៖
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> វិធីនេះផ្តល់ឱ្យអ្នកនូវអ្វីៗទាំងអស់ដែលត្រូវការដើម្បីបញ្ចប់វគ្គសិក្សា ដោយទាញយកបានលឿនជាងមុនច្រើន។
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃសិក្ខាសាលានេះ អ្នកនឹងអាច៖

| # | គោលបំណង |
|---|-----------|
| 1 | ដំឡើង Foundry Local និងគ្រប់គ្រងម៉ូដែលដោយប្រើ CLI |
| 2 | ស្ទាត់ជំនាញ API របស់ Foundry Local SDK សម្រាប់ការគ្រប់គ្រងម៉ូដែលតាមកម្មវិធី |
| 3 | ភ្ជាប់ទៅម៉ាស៊ីនមេ inference ក្នុងតំបន់ដោយប្រើ Python, JavaScript និង C# SDK |
| 4 | បង្កើតប្រព័ន្ធបង្កើតខ្លឹមសារដោយយកព័ត៌មានមកបន្ថែម (RAG) ដែលផ្អែកចម្លើយលើទិន្នន័យផ្ទាល់ខ្លួនរបស់អ្នក |
| 5 | បង្កើតភ្នាក់ងារ AI ដែលមានការណែនាំ និងបុគ្គលិកលក្ខណៈជាប់លាប់ |
| 6 | រៀបចំលំហូរការងារភ្នាក់ងារច្រើន ជាមួយវដ្តមតិត្រឡប់ |
| 7 | ស្វែងយល់ពីកម្មវិធី capstone កម្រិតផលិតកម្ម - Zava Creative Writer |
| 8 | បង្កើតក្របខណ្ឌវាយតម្លៃដោយប្រើសំណុំទិន្នន័យគោល និងការដាក់ពិន្ទុដោយ LLM-as-judge |
| 9 | បម្លែងសំឡេងទៅជាអត្ថបទដោយប្រើ Whisper - បម្លែងសំឡេងនិយាយទៅជាអត្ថបទនៅលើឧបករណ៍ដោយប្រើ Foundry Local SDK |
| 10 | ចងក្រង និងដំណើរការម៉ូដែលផ្ទាល់ខ្លួន ឬពី Hugging Face ដោយប្រើ ONNX Runtime GenAI និង Foundry Local |
| 11 | អនុញ្ញាតឱ្យម៉ូដែលក្នុងតំបន់ហៅមុខងារខាងក្រៅដោយប្រើលំនាំហៅឧបករណ៍ |
| 12 | បង្កើតចំណុចប្រទាក់អ្នកប្រើតាមកម្មវិធីរុករកសម្រាប់ Zava Creative Writer ជាមួយការបញ្ជូនទិន្នន័យជាបន្តបន្ទាប់តាមពេលវេលាជាក់ស្តែង |

---

## តម្រូវការជាមុន

| តម្រូវការ | ព័ត៌មានលម្អិត |
|-------------|---------|
| **ផ្នែករឹង** | តម្រូវការខុសគ្នាតាមម៉ូដែល និងអ្នកផ្តល់ការប្រតិបត្តិ; ត្រូវមានអង្គចងចាំ និងទំហំថាសគ្រប់គ្រាន់សម្រាប់ជម្រើសម៉ូដែលដែលបានជ្រើសរើស។ |
| **ប្រព័ន្ធប្រតិបត្តិការ** | Windows, macOS លើ Apple silicon ឬ Linux ដែលបានគាំទ្រ។ សូមមើល [វេទិកាដែលបានគាំទ្រ](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | ដំឡើងតាមរយៈ `winget install Microsoft.FoundryLocal` (Windows) ឬ `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). សូមមើល [ឯកសារយោង CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) និង [កំណែចេញផ្សាយ](https://github.com/microsoft/Foundry-Local/releases) សម្រាប់ព័ត៌មានលម្អិតអំពីការដំឡើង។ |
| **បរិស្ថានពេលដំណើរការភាសា** | **Python 3.11–3.14**, **.NET 10 SDK**, ឬ **Node.js 22+**, អាស្រ័យលើផ្នែកដែលអ្នកជ្រើសរើស |
| **Git** | សម្រាប់ក្លូនឃ្លាំងកូដនេះ |

---

## ចាប់ផ្តើម

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| ភាសា | ចាប់ផ្តើមរហ័ស |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## ផ្នែកនៃសិក្ខាសាលា

### ផ្នែកទី 1៖ ចាប់ផ្តើមជាមួយ Foundry Local

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- តើ Foundry Local ជាអ្វី និងដំណើរការយ៉ាងដូចម្តេច
- ដំឡើង CLI លើ Windows និង macOS
- ស្វែងយល់ពីម៉ូដែល - រាយបញ្ជី ទាញយក និងដំណើរការ
- ស្វែងយល់អំពីឈ្មោះហៅក្រៅម៉ូដែល និងច្រកថាមវន្ត

---

### ផ្នែកទី 2៖ ស្វែងយល់ស៊ីជម្រៅអំពី Foundry Local SDK

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- ហេតុអ្វីគួរប្រើ SDK ជំនួស CLI សម្រាប់ការអភិវឌ្ឍកម្មវិធី
- លំនាំ SDK បច្ចុប្បន្នសម្រាប់ Python, JavaScript និង C#
- ការគ្រប់គ្រងសេវា ការរុករកកាតាឡុក និងវដ្តជីវិតម៉ូដែល (ទាញយក ផ្ទុក និងដកចេញ)
- លំនាំចាប់ផ្តើមរហ័ស៖ Python `initialize()`JavaScript `create()`C# `CreateAsync()`
- ទិន្នន័យមេតាម៉ូដែល ឈ្មោះហៅក្រៅ និងការជ្រើសរើសជម្រើសម៉ូដែលអាស្រ័យលើផ្នែករឹង

---

### ផ្នែកទី 3៖ SDK និង API

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- ភ្ជាប់ទៅ Foundry Local ពី Python, JavaScript និង C#
- ប្រើ Foundry Local SDK ដើម្បីគ្រប់គ្រងសេវាតាមកម្មវិធី
- បញ្ជូនការបំពេញការជជែកជាបន្តបន្ទាប់តាម API ដែលឆបគ្នាជាមួយ OpenAI
- ឯកសារយោងវិធីសាស្ត្រ SDK សម្រាប់ភាសានីមួយៗ

**ឧទាហរណ៍កូដ:**

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| Python | `python/foundry-local.py` | ការជជែកជាបន្តបន្ទាប់មូលដ្ឋាន |
| C# | `csharp/BasicChat.cs` | ការជជែកជាបន្តបន្ទាប់ជាមួយ .NET |
| JavaScript | `javascript/foundry-local.mjs` | ការជជែកជាបន្តបន្ទាប់ជាមួយ Node.js |

---

### ផ្នែកទី 4៖ ការបង្កើតខ្លឹមសារដោយយកព័ត៌មានមកបន្ថែម (RAG)

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- តើ RAG ជាអ្វី ហើយហេតុអ្វីវាសំខាន់
- បង្កើតមូលដ្ឋានចំណេះដឹងក្នុងអង្គចងចាំ
- ការទាញយកដោយផ្អែកលើការត្រួតគ្នានៃពាក្យគន្លឹះជាមួយការដាក់ពិន្ទុ
- ផ្សំសេចក្ដីណែនាំប្រព័ន្ធដែលផ្អែកលើប្រភពព័ត៌មាន
- ដំណើរការបំពង់ RAG ពេញលេញនៅលើឧបករណ៍

**ឧទាហរណ៍កូដ:**

| ភាសា | ឯកសារ |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### ផ្នែកទី 5៖ បង្កើតភ្នាក់ងារ AI

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- តើភ្នាក់ងារ AI ជាអ្វី (ប្រៀបធៀបនឹងការហៅ LLM ដោយផ្ទាល់)
- លំនាំ `ChatAgent` និង Microsoft Agent Framework
- សេចក្ដីណែនាំប្រព័ន្ធ បុគ្គលិកលក្ខណៈ និងការសន្ទនាច្រើនវេន
- លទ្ធផលមានរចនាសម្ព័ន្ធ (JSON) ពីភ្នាក់ងារ

**ឧទាហរណ៍កូដ:**

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | ភ្នាក់ងារតែមួយជាមួយ Agent Framework |
| C# | `csharp/SingleAgent.cs` | ភ្នាក់ងារតែមួយ (លំនាំ ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | ភ្នាក់ងារតែមួយ (លំនាំ ChatAgent) |

---

### ផ្នែកទី 6៖ លំហូរការងារភ្នាក់ងារច្រើន

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- បំពង់ភ្នាក់ងារច្រើន៖ អ្នកស្រាវជ្រាវ → អ្នកនិពន្ធ → អ្នកកែសម្រួល
- ការរៀបចំលំដាប់ និងវដ្តមតិត្រឡប់
- ការកំណត់រចនាសម្ព័ន្ធរួម និងការប្រគល់ការងារដែលមានរចនាសម្ព័ន្ធ
- រចនាលំហូរការងារភ្នាក់ងារច្រើនដោយខ្លួនឯង

**ឧទាហរណ៍កូដ:**

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | បំពង់ការងារភ្នាក់ងារបី |
| C# | `csharp/MultiAgent.cs` | បំពង់ការងារភ្នាក់ងារបី |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | បំពង់ការងារភ្នាក់ងារបី |

---

### ផ្នែកទី 7៖ Zava Creative Writer - កម្មវិធី Capstone

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- កម្មវិធីភ្នាក់ងារច្រើនកម្រិតផលិតកម្ម ដែលមានភ្នាក់ងារឯកទេសចំនួន 4
- បំពង់ការងារតាមលំដាប់ជាមួយវដ្តមតិត្រឡប់ដែលជំរុញដោយអ្នកវាយតម្លៃ
- លទ្ធផលបន្តបន្ទាប់ ការស្វែងរកកាតាឡុកផលិតផល និងការប្រគល់ទិន្នន័យ JSON ដែលមានរចនាសម្ព័ន្ធ
- ការអនុវត្តពេញលេញក្នុង Python (FastAPI)JavaScript (CLI របស់ Node.js)និង C# (កម្មវិធីកុងសូល .NET)

**ឧទាហរណ៍កូដ:**

| ភាសា | ថតឯកសារ | ការពិពណ៌នា |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | សេវាគេហទំព័រ FastAPI ជាមួយអ្នករៀបចំលំហូរការងារ |
| JavaScript | `zava-creative-writer-local/src/javascript/` | កម្មវិធី CLI របស់ Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | កម្មវិធីកុងសូល .NET 10 |

---

### ផ្នែកទី 8៖ ការអភិវឌ្ឍន៍ដឹកនាំដោយការវាយតម្លៃ

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- បង្កើតក្របខណ្ឌវាយតម្លៃជាប្រព័ន្ធសម្រាប់ភ្នាក់ងារ AI ដោយប្រើសំណុំទិន្នន័យគោល
- ការត្រួតពិនិត្យផ្អែកលើច្បាប់ (ប្រវែង ការគ្របដណ្ដប់ពាក្យគន្លឹះ និងពាក្យហាមឃាត់) + ការដាក់ពិន្ទុដោយ LLM-as-judge
- ការប្រៀបធៀបជម្រើសសេចក្ដីណែនាំពីរជាមួយតារាងពិន្ទុសរុប
- ពង្រីកលំនាំភ្នាក់ងារ Zava Editor ពីផ្នែកទី 7 ទៅជាសំណុំតេស្តក្រៅបណ្ដាញ
- Python, JavaScript និង C# ផ្នែក

**ឧទាហរណ៍កូដ:**

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | ក្របខណ្ឌវាយតម្លៃ |
| C# | `csharp/AgentEvaluation.cs` | ក្របខណ្ឌវាយតម្លៃ |
| JavaScript | `javascript/foundry-local-eval.mjs` | ក្របខណ្ឌវាយតម្លៃ |

---

### ផ្នែកទី 9៖ បម្លែងសំឡេងទៅជាអត្ថបទដោយប្រើ Whisper

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- បម្លែងសំឡេងនិយាយទៅជាអត្ថបទដោយប្រើ OpenAI Whisper ដែលដំណើរការក្នុងតំបន់
- ដំណើរការសំឡេងផ្តោតលើឯកជនភាព - សំឡេងមិនចាកចេញពីឧបករណ៍របស់អ្នកឡើយ
- Python, JavaScript និង C# ផ្នែក; គំរូ JavaScript ប្រើ `AudioSession`
- រួមបញ្ចូលឯកសារសំឡេងគំរូដែលមានប្រធានបទ Zava សម្រាប់ការអនុវត្តផ្ទាល់

**ឧទាហរណ៍កូដ:**

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | ការបម្លែងសំឡេងនិយាយទៅជាអត្ថបទដោយប្រើ Whisper |
| C# | `csharp/WhisperTranscription.cs` | ការបម្លែងសំឡេងនិយាយជា​អត្ថបទដោយ Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | ការបម្លែងសំឡេងនិយាយជា​អត្ថបទដោយ Whisper |

> **ចំណាំ:** ឧទាហរណ៍ទាំងនេះប្រើ Foundry Local SDK ដើម្បីទាញយក និងផ្ទុកម៉ូដែល Whisper បន្ទាប់មកបម្លែងសំឡេងនិយាយជា​អត្ថបទដោយប្រើសម័យសំឡេងដើម ឬកម្មវិធីអតិថិជន។ ពិនិត្យកាតាឡុក ដើម្បីមើលឈ្មោះកាត់ Whisper ដែលមាន។ ការទាញយកម៉ូដែលត្រូវការការតភ្ជាប់អ៊ីនធឺណិត ប៉ុន្តែការសន្និដ្ឋានដំណើរការនៅមូលដ្ឋាន។

---

### ផ្នែកទី 10៖ ការប្រើម៉ូដែលផ្ទាល់ខ្លួន ឬម៉ូដែល Hugging Face

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- ចងក្រងម៉ូដែល Hugging Face ទៅជាទម្រង់ ONNX ដែលបានបង្កើនប្រសិទ្ធភាព ដោយប្រើឧបករណ៍បង្កើតម៉ូដែល ONNX Runtime GenAI
- ការចងក្រងជាក់លាក់តាមផ្នែករឹង (CPU, NVIDIA GPU, DirectML, WebGPU) និងការបង្រួមបរិមាណ (int4, fp16, bf16)
- បង្កើតឯកសារកំណត់រចនាសម្ព័ន្ធ chat-template សម្រាប់ Foundry Local
- បន្ថែមម៉ូដែលដែលបានចងក្រងទៅក្នុងឃ្លាំងសម្ងាត់របស់ Foundry Local
- ដំណើរការម៉ូដែលផ្ទាល់ខ្លួនតាមរយៈ CLI, REST API និង OpenAI SDK
- ឧទាហរណ៍យោង៖ ការចងក្រង Qwen/Qwen3-0.6B ពីដើមដល់ចប់

---

### ផ្នែកទី 11៖ ការហៅឧបករណ៍ដោយប្រើម៉ូដែលមូលដ្ឋាន

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- អនុញ្ញាតឱ្យម៉ូដែលមូលដ្ឋានហៅមុខងារខាងក្រៅ (ឧបករណ៍/ការហៅមុខងារ)
- កំណត់ស្គីម៉ាឧបករណ៍ដោយប្រើទម្រង់ហៅមុខងាររបស់ OpenAI
- គ្រប់គ្រងលំហូរសន្ទនាហៅឧបករណ៍ច្រើនជុំ
- ប្រតិបត្តិការហៅឧបករណ៍នៅមូលដ្ឋាន ហើយបញ្ជូនលទ្ធផលត្រឡប់ទៅម៉ូដែល
- ពិនិត្យសមត្ថភាពម៉ូដែល មុនពេលប្រើការហៅឧបករណ៍
- ប្រើកម្មវិធីអតិថិជនដែលឆបគ្នាជាមួយ OpenAI សម្រាប់ការហៅឧបករណ៍

**ឧទាហរណ៍កូដ:**

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | ការហៅឧបករណ៍អាកាសធាតុ និង/ឧបករណ៍ប្រជាជន |
| C# | `csharp/ToolCalling.cs` | ការហៅឧបករណ៍ជាមួយ .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | ការហៅឧបករណ៍ជាមួយកម្មវិធីអតិថិជន OpenAI |

---

### ផ្នែកទី 12៖ ការបង្កើតចំណុចប្រទាក់អ្នកប្រើបណ្ដាញសម្រាប់ Zava Creative Writer

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- បន្ថែមផ្នែកខាងមុខដែលដំណើរការតាមកម្មវិធីរុករកទៅ Zava Creative Writer
- បម្រើចំណុចប្រទាក់អ្នកប្រើរួមពី Python (FastAPI), JavaScript (Node.js HTTP)និង C# (ASP.NET Core)
- ប្រើប្រាស់ NDJSON បន្តបន្ទាប់ក្នុងកម្មវិធីរុករក ដោយប្រើ Fetch API និង ReadableStream
- ផ្លាកស្ថានភាពភ្នាក់ងារផ្ទាល់ និងការផ្សាយអត្ថបទអត្ថបទតាមពេលជាក់ស្តែង

**កូដ (ចំណុចប្រទាក់អ្នកប្រើរួម):**

| ឯកសារ | ការពិពណ៌នា |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | ប្លង់ទំព័រ |
| `zava-creative-writer-local/ui/style.css` | ការកំណត់រចនាប័ទ្ម |
| `zava-creative-writer-local/ui/app.js` | កម្មវិធីអានស្ទ្រីម និងតក្កវិធីធ្វើបច្ចុប្បន្នភាព DOM |

**ការបន្ថែមផ្នែកខាងក្រោយ:**

| ភាសា | ឯកសារ | ការពិពណ៌នា |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | បានធ្វើបច្ចុប្បន្នភាព ដើម្បីបម្រើចំណុចប្រទាក់អ្នកប្រើឋិតិវន្ត |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | ម៉ាស៊ីនមេ HTTP ថ្មីដែលរុំព័ទ្ធ orchestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | គម្រោង minimal API ថ្មីរបស់ ASP.NET Core |

---

### ផ្នែកទី 13៖ បញ្ចប់សិក្ខាសាលា

**មគ្គុទ្ទេសក៍មន្ទីរពិសោធន៍:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- សេចក្តីសង្ខេបអំពីអ្វីៗទាំងអស់ដែលអ្នកបានបង្កើតនៅក្នុងផ្នែកទាំង 12
- គំនិតបន្ថែមសម្រាប់ពង្រីកកម្មវិធីរបស់អ្នក
- តំណភ្ជាប់ទៅកាន់ធនធាន និងឯកសារណែនាំ

---

## រចនាសម្ព័ន្ធគម្រោង

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## ធនធាន

| ធនធាន | តំណភ្ជាប់ |
|----------|------|
| គេហទំព័រ Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| កាតាឡុកម៉ូដែល | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub របស់ Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| មគ្គុទ្ទេសក៍ចាប់ផ្តើម | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| ឯកសារយោង Foundry Local SDK | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## អាជ្ញាបណ្ណ

គម្រោងនេះត្រូវបានផ្ដល់អាជ្ញាបណ្ណក្រោម [អាជ្ញាបណ្ណ MIT](../../LICENSE).

---

**សូមរីករាយក្នុងការបង្កើត! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->