![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ផ្នែកទី 3៖ ការប្រើ Foundry Local SDK ជាមួយ OpenAI

> **គោលបំណង:** ភ្ជាប់ទៅម៉ូដែលមូលដ្ឋាន ហើយមើលការឆ្លើយតបជាបន្តបន្ទាប់។

## ទិដ្ឋភាពទូទៅ

ក្នុងផ្នែកទី 2 អ្នកបានស្វែងយល់ពីរបៀបដែល Foundry Local SDK រៀបចំម៉ូដែល។ ក្នុងលំហាត់នេះ អ្នកនឹងសួរសំណួរទៅវា តាមរយៈ session ដើម ឬ client ដែលត្រូវគ្នាជាមួយ OpenAI។

SDK គ្រប់គ្រង **ផ្ទៃបញ្ជា**: ការស្វែងរក ការទាញយក និងការផ្ទុកម៉ូដែល។ ចំណែក **ផ្ទៃទិន្នន័យ**, វិញ OpenAI client អាចផ្ញើសំណើជជែកទៅសេវាបណ្ដាញមូលដ្ឋានស្រេចចិត្ត ខណៈ session ដើមដំណើរការនៅក្នុង process។ ជ្រើសរើស Python, JavaScript ឬ C#.

![ស្ថាបត្យកម្ម SDK](../../../translated_images/km/part3-sdk-architecture.9925e51f20a277e5.webp)

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃលំហាត់នេះ អ្នកនឹងអាច៖

- រៀបចំម៉ូដែលដោយប្រើ Foundry Local SDK។
- ពណ៌នាអំពីសេវាបណ្ដាញស្រេចចិត្ត និង URL មូលដ្ឋានរបស់វា។
- ផ្ញើសំណើបញ្ចប់ការជជែកដោយប្រើ session ដើម ឬ OpenAI SDK client។
- ពន្យល់ពីភាពខុសគ្នារវាងការផ្សាយបន្តផ្ទាល់ និងការទទួលការឆ្លើយតបពេញលេញ។
- ប្រៀបធៀបការជជែកដើមនៅក្នុង process ជាមួយ HTTP ដែលត្រូវគ្នាជាមួយ OpenAI។

---

## តម្រូវការជាមុន

បញ្ចប់ [ផ្នែកទី 1](part1-getting-started.md) និង [ផ្នែកទី 2](part2-foundry-local-sdk.md). ដំឡើង Python 3.11–3.14, Node.js 22 ឬថ្មីជាងនេះ ឬ .NET 10 SDK សម្រាប់ផ្លូវដែលអ្នកជ្រើសរើស។ ជួរកំណែ Python ក៏គ្របដណ្តប់លើ dependency របស់ Agent Framework ក្នុងតម្រូវការរបស់ workshop ផងដែរ។

គម្រោង C# កំណត់គោលដៅ .NET 10។ សូមមើល [វដ្តជីវិត .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

អ្នកត្រូវការអ៊ីនធឺណិតសម្រាប់ការទាញយក package និងម៉ូដែលជាលើកដំបូង។ ភាពអាចប្រើបានរបស់ម៉ូដែល និងការគាំទ្រផ្នែករឹងមានភាពខុសគ្នា។ ប្រើ `foundry model list` ដើម្បីមើលឈ្មោះកាត់ដែលឧបករណ៍របស់អ្នកអាចប្រើបាន។

---

## លំហាត់ក្នុងមន្ទីរពិសោធន៍

### លំហាត់ទី 1៖ រៀបចំបរិស្ថានរបស់អ្នក

ប្រើឯកសារបញ្ជាក់ dependency ដែលភ្ជាប់មកជាមួយគំរូដែលអ្នកបានជ្រើសរើស។ វាជួយឱ្យ API ដែលបានដំឡើង និងគំរូប្រើជាមួយគ្នា ដោយមិនលាយ SDK ជំនាន់ផ្សេងៗ។

<details>
<summary><b>🐍 Python</b></summary>

ពីថត root របស់ឃ្លាំងកូដ បង្កើត និងបើកដំណើរការបរិស្ថាននិម្មិត៖

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

នៅលើ macOS ឬ Linux៖

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

កញ្ចប់ Foundry បច្ចុប្បន្នគឺ `foundry-local-sdk`ដែលនាំចូលជា `foundry_local_sdk`; `openai` ផ្ដល់ client។ ចំណែក `foundry_local` ការនាំចូល និង `FoundryLocalManager(alias)` ការចាប់ផ្ដើម bootstrap គឺជា API ចាស់។ សូមមើល [មគ្គុទ្ទេសក៍ផ្ទេរទៅប្រព័ន្ធថ្មី](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

គម្រោងដំឡើង `foundry-local-sdk` និង `openai`។ របស់វា `package.json` កំណត់កំណែ SDK៖ ពិនិត្យវាមុនពេលប្រើឧទាហរណ៍ពីការចេញផ្សាយផ្សេង។

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

គម្រោងនេះប្រើកញ្ចប់ Foundry Local និង OpenAI NuGet។ សម្រាប់គម្រោងថ្មី សូមប្រើ [ការកំណត់រចនាសម្ព័ន្ធគម្រោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) និងការណែនាំអំពី execution provider ជាក់លាក់តាម platform របស់វា។ ឯកសារគម្រោងចាស់ៗដែលយោងទៅ `0.9.x` កញ្ចប់ WinML គឺជាកំណែចាស់។ កុំលាយការកំណត់របស់វាជាមួយការណែនាំ SDK បច្ចុប្បន្ន ដោយមិនធ្វើការផ្ទេរទៅប្រព័ន្ធថ្មីជាមុនទេ។

</details>

### លំហាត់ទី 2៖ ដំណើរការការបញ្ចប់ការជជែកបែបស្ទ្រីម

បើកគំរូពេញលេញសម្រាប់ផ្លូវរបស់អ្នក ហើយតាមដានជំហានទាំងនេះមុនពេលដំណើរការវា៖

1. **ចាប់ផ្ដើម manager** ហើយយកម៉ូដែលតាមឈ្មោះកាត់ពីកាតាឡុករបស់វា។
2. **ទាញយក និងផ្ទុកម៉ូដែល** ដើម្បីឱ្យវារួចរាល់សម្រាប់ការសន្និដ្ឋាន។
3. **ជ្រើសរើសផ្លូវសំណើ:** Python និង C# ប្រើសេវាបណ្ដាញមូលដ្ឋាន និង OpenAI client។ JavaScript បង្កើត `ChatSession`ដើម ដូច្នេះវាមិនចាប់ផ្ដើមសេវាបណ្ដាញទេ។
4. **ផ្ញើការបញ្ចប់ការជជែក** ដោយប្រើម៉ូដែលដែលបានផ្ទុក។ បង្ហាញផ្នែកអត្ថបទនីមួយៗនៅពេលវាមកដល់ រួចសម្អាតធនធាន។

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

អាន [`foundry-local.py`](../../../python/foundry-local.py)រួចដំណើរការវាពីថត `python` ៖

```bash
python foundry-local.py
```

រកមើល `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`និង `model.download()` / `model.load()`។ បន្ទាប់ពី `manager.start_web_service()`គំរូបង្កើត OpenAI base URL ពី `manager.urls[0]`។ API key គ្រាន់តែជាតម្លៃជំនួសសម្រាប់ endpoint មូលដ្ឋាននេះ។

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

អាន [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)រួចដំណើរការវាពីថត `javascript` ៖

```bash
node foundry-local.mjs
```

តម្លៃត្រឡប់របស់ `FoundryLocalManager.create()`គឺជា manager។ គំរូទទួលបាន និងផ្ទុកម៉ូដែលតាមរយៈ `manager.catalog`រួចបង្កើត `ChatSession` និង `Request`។ របស់វា `for await` រង្វិលជុំបង្ហាញធាតុអត្ថបទពី `processStreamingRequest()`។ session ម៉ូដែល និង manager ត្រូវបានសម្អាតនៅក្នុង `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

អាន [`BasicChat.cs`](../../../csharp/BasicChat.cs)។ router របស់ឃ្លាំងកូដដំណើរការគំរូនេះពីថត `csharp` ៖

```bash
dotnet run chat
```

ធ្វើតាម `CreateAsync`ការស្វែងរកក្នុងកាតាឡុក ការទាញយក និងការផ្ទុក រួចធ្វើការហៅ OpenAI `ChatClient` ។ ឧទាហរណ៍បច្ចុប្បន្នមួយទៀត សូមមើល [ផ្លូវការ C# ឧទាហរណ៍ web-server](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

អ្នកគួរតែឃើញការឆ្លើយតបទៅនឹងសំណួរអំពីសមាមាត្រមាស។ ពាក្យពេចន៍ពិតប្រាកដអាចខុសគ្នា។ នៅពេលដំណើរការលើកដំបូង ការទាញយកម៉ូដែល ឬ execution provider អាចចំណាយពេល។ ប្រសិនបើឈ្មោះកាត់មិនអាចប្រើបាន សូមជ្រើសរើសម៉ូដែលជជែកផ្សេងទៀតពីកាតាឡុក។

> **ការដោះស្រាយបញ្ហា:** ប្រសិនបើ OpenAI client មិនអាចភ្ជាប់បាន សូមពិនិត្យថាសេវាបណ្ដាញបានចាប់ផ្ដើមមុនពេលអាន URL របស់វា ហើយ client ប្រើ URL នោះជាមួយ `/v1`។ កុំជំនួសដោយ port ដែលស្មានឡើង។ សម្រាប់ការរៀបចំបច្ចុប្បន្ន និងការចុះបញ្ជី provider សូមប្រៀបធៀបជាមួយ [ឧទាហរណ៍ការរួមបញ្ចូលផ្លូវការ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

នៅលើ Windows ប្រសិនបើលទ្ធផល Python ដែលបង្វែរទិសបង្កឱ្យមានកំហុស `UnicodeEncodeError`សូមកំណត់ `$env:PYTHONIOENCODING = "utf-8"` ក្នុង PowerShell មុនពេលដំណើរការគំរូ។ ការឆ្លើយតបរបស់ម៉ូដែលអាចមានតួអក្សរដែលមិនមាននៅក្នុង encoding លំនាំដើមរបស់ terminal។

### លំហាត់ទី 3៖ សាកល្បងជាមួយ prompt

នៅពេលគំរូរបស់អ្នកដំណើរការហើយ សូមប្ដូរអ្វីមួយម្ដង ហើយប្រៀបធៀបលទ្ធផល៖

1. ប្ដូរសំណួររបស់អ្នកប្រើ។ តើម៉ូដែលត្រូវការព័ត៌មានអ្វីខ្លះដើម្បីឆ្លើយសំណួរនោះ?
2. បន្ថែមសារប្រព័ន្ធដើម្បីពិពណ៌នាអំពីតួនាទីរបស់ assistant រួចរក្សាសំណួររបស់អ្នកប្រើដដែល។
3. សាកល្បងការបញ្ចប់ដែលមិនប្រើស្ទ្រីម៖ client ត្រឡប់ចម្លើយទាំងមូល ជំនួសឱ្យការបង្ហាញផ្នែកៗនៅពេលវាមកដល់។ សូមអនុវត្តតាម [មគ្គុទ្ទេសក៍ការរួមបញ្ចូល](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) សម្រាប់ភាសា និង SDK ដែលបានដំឡើងរបស់អ្នក។
4. ប្ដូរឈ្មោះកាត់ទៅជាម៉ូដែលជជែកផ្សេងទៀតដែលអាចប្រើបាន។ ប្រៀបធៀបល្បឿនឆ្លើយតប និងគុណភាព មិនមែនតែទំហំទាញយកប៉ុណ្ណោះទេ។

ឈ្មោះកាត់គឺជាឈ្មោះខ្លីដែលប្រើសម្រាប់ស្វែងរកក្នុងកាតាឡុក។ `model.id` សម្គាល់ variant ដែលបានជ្រើសរើស។ HTTP client ប្រើ ID នោះក្នុងសំណើរបស់វា ខណៈ session ដើមរបស់ JavaScript ត្រូវបានបង្កើតពីវត្ថុម៉ូដែល។

### លំហាត់ទី 4៖ សាកល្បងការជជែកដើម

ឧទាហរណ៍ Python និង C# ខាងលើប្រើ endpoint HTTP មូលដ្ឋាន។ ឧទាហរណ៍ JavaScript ប្រើការជជែកដើម ដែលដំណើរការនៅក្នុង process ហើយមិនតម្រូវឱ្យចាប់ផ្ដើម endpoint នោះទេ។ វាមានប្រយោជន៍នៅពេលកម្មវិធីរបស់អ្នកមិនត្រូវការ HTTP client ខាងក្រៅ។

API ខុសគ្នាទៅតាមជំនាន់ SDK។ កញ្ចប់ JavaScript 2.5.0 គាំទ្រ `ChatSession`។ ចំណែក `ChatClient` ដោយផ្ទាល់ចាស់របស់វាត្រូវបានលែងប្រើហើយ។ [មគ្គុទ្ទេសក៍ការជជែកដើម](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) បង្ហាញពី session ដើម។ ប្រើឧទាហរណ៍ពេញលេញ និងកំណែ dependency ដែលត្រូវនឹង API ដែលអ្នកជ្រើសរើស។

---

## ចំណុចសំខាន់ៗ

| គោលគំនិត | អ្វីដែលអ្នកបានរៀន |
|---------|------------------|
| ផ្ទៃបញ្ជា | Foundry Local រៀបចំ និងគ្រប់គ្រងម៉ូដែល។ |
| ផ្ទៃទិន្នន័យ | inference client ផ្ញើ prompt ហើយទទួលចម្លើយ។ |
| endpoint ថាមវន្ត | អាន URL សេវាបន្ទាប់ពីចាប់ផ្ដើម ហើយប្រើវាជាមួយ `/v1`. |
| ការស្ទ្រីម | ការឆ្លើយតបមកដល់ជាផ្នែកៗ ជំនួសឱ្យសារពេញលេញតែមួយ។ |
| ភាពឆបគ្នា | Foundry Local គាំទ្រចំណុចប្រទាក់ដែលត្រូវគ្នាជាមួយ OpenAI។ លក្ខណៈពិសេស និងម៉ូដែលនីមួយៗអាចខុសគ្នា។ |
| ការជជែកដើម | inference នៅក្នុង process គឺជាជម្រើសមួយជំនួសឱ្យ HTTP client មូលដ្ឋាន។ |

## ធនធាន

- [ឯកសារយោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [មគ្គុទ្ទេសក៍ផ្ទេរ SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [ការរួមបញ្ចូល inference ដែលត្រូវគ្នាជាមួយ OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [ការបញ្ចប់ការជជែកដើម](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ជំហានបន្ទាប់

បន្តទៅ [ផ្នែកទី 4៖ ការបង្កើតកម្មវិធី RAG](part4-rag-fundamentals.md) ដើម្បីស្វែងយល់ពីរបៀបផ្ដល់មូលដ្ឋានដល់ចម្លើយរបស់ម៉ូដែលមូលដ្ឋាន ដោយប្រើឯកសារផ្ទាល់ខ្លួនរបស់អ្នក។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->