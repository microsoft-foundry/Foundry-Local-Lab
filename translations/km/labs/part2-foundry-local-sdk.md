![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ផ្នែកទី 2៖ ស្វែងយល់ស៊ីជម្រៅអំពី Foundry Local SDK

> **គោលដៅ:** ប្រើ Foundry Local SDK ដើម្បីស្វែងរក និងគ្រប់គ្រងម៉ូដែលមូលដ្ឋាន ហើយយល់ថាពេលណាគួរប្រើសេវាបណ្ដាញមូលដ្ឋាន។

## ទិដ្ឋភាពទូទៅ

នៅក្នុងផ្នែកទី 1 អ្នកបានប្រើចំណុចប្រទាក់បន្ទាត់ពាក្យបញ្ជា Foundry Local (CLI) ដើម្បីរុករកម៉ូដែល។ ឥឡូវនេះ អ្នកអាចធ្វើការងារដូចគ្នាពីក្នុងកម្មវិធី ដោយប្រើឧបករណ៍អភិវឌ្ឍន៍កម្មវិធី (SDK)។ គិតថា SDK ជាផ្នែកនៃកម្មវិធីរបស់អ្នកដែលរៀបចំម៉ូដែល; បន្ទាប់មក កូដជជែករបស់អ្នកអាចប្រើវាដើម្បីឆ្លើយសំណួរ។

អ្នកនឹងស្វែងយល់ពីវដ្តជីវិតរបស់ម៉ូដែលដោយប្រើ Python, JavaScript ឬ C#។ ជ្រើសរើសភាសាមួយ ហើយធ្វើលំហាត់តាមល្បឿនរបស់អ្នក។ [ឯកសារយោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) គឺជាឯកសារយោងដែលមានសុពលភាពជាផ្លូវការសម្រាប់ API ទាំងមូល។

## គោលបំណងសិក្សា

នៅចុងបញ្ចប់នៃមន្ទីរពិសោធន៍នេះ អ្នកនឹងអាច៖

- ពន្យល់ពីភាពខុសគ្នារវាង CLI និង SDK។
- ចាប់ផ្ដើមកម្មវិធីគ្រប់គ្រង និងស្វែងរកម៉ូដែលក្នុងកាតាឡុករបស់វា។
- ពណ៌នាពីភាពខុសគ្នារវាងការទាញយក ការផ្ទុក និងការដកម៉ូដែលចេញពីការផ្ទុក។
- ពន្យល់អំពីឈ្មោះកាត់ វ៉ារ្យ៉ង់ផ្នែករឹង និងអ្នកផ្ដល់សេវាប្រតិបត្តិ។
- ជ្រើសរើសរវាងការសន្និដ្ឋានដោយផ្ទាល់ និងសេវាបណ្ដាញមូលដ្ឋានដែលអាចជ្រើសប្រើបាន។

---

## តម្រូវការជាមុន

បញ្ចប់ [ផ្នែកទី 1](part1-getting-started.md)។ សម្រាប់ឧទាហរណ៍ក្នុងសិក្ខាសាលា សូមប្រើ Python 3.11–3.14, Node.js 22 ឬថ្មីជាងនេះ ឬ .NET 10 SDK។ ជួរកំណែរបស់ Python ក៏គិតបញ្ចូលភាពអាស្រ័យ Agent Framework ដែលប្រើក្នុងលំហាត់បន្ទាប់ៗផងដែរ។

CLI មានប្រយោជន៍សម្រាប់រុករកកាតាឡុក ប៉ុន្តែ SDK បច្ចុប្បន្នមិនតម្រូវឱ្យមាន CLI នៅលើឧបករណ៍អ្នកប្រើចុងក្រោយរបស់កម្មវិធីទេ។ អ្នកត្រូវការអ៊ីនធឺណិតសម្រាប់ការទាញយកដំបូងនៃកញ្ចប់ ម៉ូដែល និងអាចរួមទាំងអ្នកផ្ដល់សេវាប្រតិបត្តិផងដែរ។

> **ចំណាំ:** គម្រោង C# របស់សិក្ខាសាលាកំណត់គោលដៅ .NET 10 ដែលជាកំណែគាំទ្ររយៈពេលវែង។ ការគាំទ្រ .NET 9 បានបញ្ចប់នៅថ្ងៃទី 10 ខែវិច្ឆិកា ឆ្នាំ 2026; សូមមើល [វដ្តជីវិត .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## គោលគំនិត៖ SDK និង CLI

ឧបករណ៍ទាំងពីរគ្រប់គ្រងម៉ូដែលមូលដ្ឋាន ប៉ុន្តែបំពេញតម្រូវការខុសៗគ្នា។ ប្រើ CLI ដោយផ្ទាល់; ប្រើ SDK នៅពេលកម្មវិធីរបស់អ្នកត្រូវគ្រប់គ្រងម៉ូដែលដោយខ្លួនឯង។

| កិច្ចការ | CLI | SDK |
|------|-----|-----|
| ស្វែងរកម៉ូដែល | `foundry model list` | រុករកកាតាឡុករបស់កម្មវិធីគ្រប់គ្រង |
| ទាញយកម៉ូដែល | `foundry model download <alias>` | ទាញយកតាមរយៈវត្ថុម៉ូដែល |
| ពិនិត្យមើលសេវាម៉ាស៊ីនមេ | `foundry server status` | ចាប់ផ្ដើមសេវាបណ្ដាញជាជម្រើស និងអាន URL របស់វា |
| ដំណើរការការសន្និដ្ឋាន | ពាក្យបញ្ជា CLI | ការសន្និដ្ឋានដំណើរការផ្ទាល់ក្នុងកម្មវិធី ឬចំណុចបញ្ចប់មូលដ្ឋានដែលត្រូវគ្នានឹង OpenAI |

ផ្នែក **ផ្ទៃគ្រប់គ្រង** រៀបចំម៉ូដែល៖ ស្វែងរក ទាញយក ផ្ទុក និងដកវាចេញពីការផ្ទុក។ ផ្នែក **ផ្ទៃទិន្នន័យ** គ្រប់គ្រងការសន្និដ្ឋាន៖ ផ្ញើប្រអប់បញ្ចូល និងទទួលចម្លើយដែលបានបង្កើត។ ការសន្និដ្ឋានដោយផ្ទាល់មិនត្រូវការម៉ាស៊ីនមេ HTTP ទេ; SDK សន្និដ្ឋានខាងក្រៅប្រើសេវាបណ្ដាញមូលដ្ឋានដែលអាចជ្រើសប្រើបាន។

---

## លំហាត់ក្នុងមន្ទីរពិសោធន៍

### លំហាត់ទី 1៖ ដំឡើង SDK

ប្រើឯកសារភាពអាស្រ័យរបស់គម្រោងសិក្ខាសាលា ជំនួសឱ្យការបញ្ចូលកូដពី SDK ជំនាន់ផ្សេងៗគ្នាចូលគ្នា។ ពិនិត្យឯកសារនៅក្នុង checkout របស់អ្នក ដើម្បីដឹងកំណែដែលបានដំឡើងពិតប្រាកដ។

<details>
<summary><h3>🐍 Python</h3></summary>

ពីថត root របស់ឃ្លាំង បង្កើតបរិស្ថាននិម្មិត ហើយធ្វើឱ្យវាសកម្ម៖

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

នៅលើ macOS ឬ Linux សូមប្រើ៖

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

កញ្ចប់បច្ចុប្បន្នគឺ `foundry-local-sdk`ដែលត្រូវបាននាំចូលជា `foundry_local_sdk`។ ការនាំចូល និងចាប់ផ្ដើមកម្មវិធីបង្កើតចាស់ `foundry_local` ជាផ្នែកនៃ SDK ចាស់; សូមមើល [មគ្គុទ្ទេសក៍ផ្លាស់ប្ដូរ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

របស់សិក្ខាសាលា `package.json` កំណត់កំណែ `foundry-local-sdk` ជា 2.5.0។ កូដប្រភព JavaScript v2 ស្ថិតនៅក្រោម [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); ចំណែកឯ `sdk/js` ថតនោះពិពណ៌នាអំពីការអនុវត្តចាស់។ កុំលាយឧទាហរណ៍ពីកំណែ major ផ្សេងៗគ្នារបស់កញ្ចប់។

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

សម្រាប់គម្រោងថ្មី ឯកសារ [ឯកសារយោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ប្រើ `Microsoft.AI.Foundry.Local`។ ការកំណត់គម្រោងជាក់លាក់តាមវេទិកា runtime identifier និងភាពអាស្រ័យ GPU សម្រាប់ Linux ដែលអាចជ្រើសប្រើបាន គឺសំខាន់៖ សូមធ្វើតាមឯកសារយោងនោះ និង [គម្រោង web-server ផ្លូវការ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)ជាជាងចម្លងជួរកំណែ WinML ចាស់។ [ទំព័រកញ្ចប់ NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) រាយបញ្ជីកំណែដែលបានចេញផ្សាយ។

> **ចំណាំ:** ការកំណត់គម្រោងក្នុងគំរូផ្លូវការអាចកំណត់គោលដៅ .NET 9 ដោយខ្លួនឯង។ ពិនិត្យគោលដៅរបស់វា ហើយកែសម្រួលទៅជាក្របខណ្ឌដែលនៅមានការគាំទ្រ មុននឹងប្រើវាជាគម្រោងថ្មី; ផ្ទៀងផ្ទាត់លទ្ធផលនៅលើវេទិការបស់អ្នក។

</details>

### លំហាត់ទី 2៖ រុករកកាតាឡុក

ក **កាតាឡុក** រាយបញ្ជីម៉ូដែលដែលមានសម្រាប់ SDK; នេះមិនមានន័យថាម៉ូដែលទាំងអស់ត្រូវបានទាញយករួចហើយទេ។ ចាប់ផ្ដើមដោយមើលមគ្គុទ្ទេសក៍ចាប់ផ្ដើមរហ័សខ្លីសម្រាប់ភាសារបស់អ្នកនៅក្នុង [ឯកសារយោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)។ វាបង្កើតកម្មវិធីគ្រប់គ្រង និងរាយបញ្ជីម៉ូដែលដោយមិនផ្ទុកម៉ូដែលណាមួយទេ។

| ភាសា | ការចាប់ផ្ដើម និងកាតាឡុក |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`បន្ទាប់មក `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`បន្ទាប់មក `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`បន្ទាប់មក `FoundryLocalManager.Instance.GetCatalogAsync()` និង `ListModelsAsync()` |

ការចូលប្រើ singleton របស់ Python គឺជាផ្នែកមួយនៃ Python API បច្ចុប្បន្ន។ ក្នុង JavaScript 2.5.0 សូមប្រើកម្មវិធីគ្រប់គ្រងដែលត្រឡប់មកពី `create()` ហើយបិទវានៅពេលប្រើរួច។

<details>
<summary><h3>🐍 Python</h3></summary>

រក្សាទុកឧទាហរណ៍នេះជា `inspect_catalog.py` ក្នុង `python`បន្ទាប់មកដំណើរការ `python inspect_catalog.py` ពីថតនោះ៖

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**លទ្ធផលដែលរំពឹងទុក:** ចំនួន និងឈ្មោះកាត់រហូតដល់ដប់នឹងបង្ហាញ។ ការរាយបញ្ជីនេះមិនទាញយកម៉ូដែលណាមួយទេ។ កម្មវិធីគ្រប់គ្រងត្រូវបានបិទ ទោះបីការរាយបញ្ជីបរាជ័យក៏ដោយ។

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

សាកល្បងឧទាហរណ៍ JavaScript 2.5.0 ពេញលេញនេះ បន្ទាប់ពីដំឡើងភាពអាស្រ័យរបស់សិក្ខាសាលា។ រក្សាទុកវាជា `inspect-catalog.mjs` ក្នុង `javascript`បន្ទាប់មកដំណើរការ `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**លទ្ធផលដែលរំពឹងទុក:** អ្នកនឹងឃើញចំនួនឈ្មោះកាត់ ID ដែលបានជ្រើសរើស ព្រមទាំង ID និងទិន្នន័យមេតាដែលមានសម្រាប់វ៉ារ្យ៉ង់របស់ឈ្មោះកាត់នោះ។ ចំនួន និងវាលអាចប្រែប្រួលទៅតាមឧបករណ៍ និងកាតាឡុក។ ប្រសិនបើគ្មានឈ្មោះកាត់នោះទេ សូមជ្រើសរើសមួយពី `foundry model list`។ ការពិនិត្យកាតាឡុកមិនទាញយកម៉ូដែលទេ។ ឧទាហរណ៍នេះអនុវត្តតាម [API ម៉ូដែល JavaScript ដែលបានកំណត់កំណែ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) និង [ប្រភេទទិន្នន័យមេតា](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

នៅក្នុង [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)បញ្ចូលកូដខាងក្រោមភ្លាមៗបន្ទាប់ពី `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

ដំណើរការ `dotnet run chat` ពី `csharp`. **លទ្ធផលដែលរំពឹងទុក:** ចំនួន និងឈ្មោះកាត់រហូតដល់ដប់នឹងបង្ហាញ មុនពេលគំរូបន្តទាញយក និងផ្ទុកម៉ូដែលដែលបានជ្រើសរើស។ កូដខ្លីនេះជាការបន្ថែមទៅលើមេថតដែលមានស្រាប់ មិនមែនជាកម្មវិធីឯករាជ្យទេ។

</details>

ដើម្បីពិនិត្យទិន្នន័យមេតាតាមដានផ្សេងៗ សូមប្រើ `foundry model info phi-3.5-mini` និង `foundry model list --variants` ដោយមិនពឹងផ្អែកលើវាលពី `FoundryModelInfo` API ចាស់។

### លំហាត់ទី 3៖ ទាញយក ផ្ទុក និងដកចេញពីការផ្ទុក

ឥឡូវនេះ សូមតាមដានដំណើររបស់ម៉ូដែល។ **ឃ្លាំងសម្ងាត់** គឺជាទំហំផ្ទុកនៅលើថាស; ការផ្ទុកនាំម៉ូដែលដែលបានជ្រើសរើសចូលទៅក្នុង runtime សម្រាប់ការសន្និដ្ឋាន។ ការដកចេញពីការផ្ទុកបញ្ចេញវាចេញពីអង្គចងចាំ ប៉ុន្តែមិនលុបការទាញយកដែលមានក្នុងឃ្លាំងសម្ងាត់ទេ។

1. ជ្រើសរើសឈ្មោះកាត់ពី `foundry model list` ឬកាតាឡុក SDK។ **ឈ្មោះកាត់** គឺជាឈ្មោះខ្លី ដូចជា `phi-4-mini`, `phi-3.5-mini`ឬ `qwen2.5-0.5b`.
2. ទទួលវត្ថុម៉ូដែលដោយប្រើ `manager.catalog.get_model(alias)` ក្នុង Python, `await manager.catalog.getModel(alias)` ក្នុង JavaScript ឬ `await catalog.GetModelAsync(alias)` ក្នុង C#.
3. ពិនិត្យថាការស្វែងរកបានជោគជ័យ។ បើចាំបាច់ សូមទាញយក រួចផ្ទុកវា។ បន្ទាប់ពីប្រើរួច សូមដកវាចេញពីការផ្ទុក និងសម្អាតធនធាន។

សម្រាប់ឧទាហរណ៍ជជែកពេញលេញ សូមអានគំរូសិក្ខាសាលាដែលត្រូវនឹងភាសា៖ [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)ឬ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)។ ផ្នែកទី 3 នឹងណែនាំអ្នកអំពីរបៀបដំណើរការវា។ គំរូ Python និង JavaScript ប្រើ `finally` សម្រាប់សម្អាតធនធាន; គំរូ C# ដកម៉ូដែលចេញពីការផ្ទុកនៅក្នុងដំណើរការធម្មតារបស់វា ដូច្នេះសូមបន្ថែមការសម្អាតដែលមានសុវត្ថិភាពពេលមានកំហុស នៅពេលកែសម្រួលវា។

| ជំហាន | Python | JavaScript | C# |
|------|--------|------------|----|
| ទាញយក | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| ផ្ទុក | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| ដកចេញពីការផ្ទុក | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ទាំងនេះជាប្រតិបត្តិការដាច់ដោយឡែកលើម៉ូដែលដែលអ្នកបានទទួលនៅជំហានទី 2 មិនមែនជាកម្មវិធីឯករាជ្យទេ។ ច្បាប់ចម្លងដែលបានទាញយកនៅតែមានក្នុងឃ្លាំងសម្ងាត់ បន្ទាប់ពីដកចេញពីការផ្ទុក ដូច្នេះការដំណើរការលើកក្រោយអាចប្រើវាឡើងវិញបាន។

សាកល្បងវដ្តជីវិតពេញលេញដោយប្រើ CLI ជាមុន; ប្ដូរឈ្មោះកាត់ ប្រសិនបើរកមិនឃើញ៖

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**លទ្ធផលដែលរំពឹងទុក:** ម៉ូដែលក្នុងឃ្លាំងសម្ងាត់នៅតែត្រូវបានរាយបញ្ជី បន្ទាប់ពីវាត្រូវបានដកចេញពីការផ្ទុក។ ការទាញយកលើកដំបូងអាចចំណាយពេល។ ពាក្យបញ្ជាទាំងនេះគ្រប់គ្រង daemon របស់ CLI; កម្មវិធី SDK គ្រប់គ្រង runtime ដែលដំណើរការក្នុងកម្មវិធីរបស់ខ្លួន ហើយអាចមានការកំណត់រចនាសម្ព័ន្ធ ឬទីតាំងឃ្លាំងសម្ងាត់ខុសគ្នា។ កុំសន្មតថាបញ្ជីម៉ូដែលដែលបានផ្ទុករបស់ daemon គឺដូចគ្នានឹងបញ្ជីម៉ូដែលដែលកម្មវិធី SDK បានផ្ទុកនោះទេ។ សូមមើល [ឯកសារយោង CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

ដើម្បីមើលវដ្តជីវិតដូចគ្នាតាមរយៈ SDK សូមប្រើឧទាហរណ៍ JavaScript ពេញលេញនៅក្នុងលំហាត់ទី 5 ខាងក្រោម។ វាពិនិត្យម៉ូដែលក្នុងឃ្លាំងសម្ងាត់ និងម៉ូដែលដែលបានផ្ទុក តាមរយៈកម្មវិធីគ្រប់គ្រងផ្ទាល់ខ្លួន មុន និងក្រោយប្រតិបត្តិការ។

> **គន្លឹះ:** ការទាញយកលើកដំបូងអាចចំណាយពេលច្រើននាទី និងទំហំថាសច្រើន។ ភាពអាចរកបាន ទំហំម៉ូដែល និងផ្នែករឹងដែលត្រូវគ្នា អាចប្រែប្រួល ដូច្នេះសូមពិនិត្យកាតាឡុកបច្ចុប្បន្ន ជាជាងពឹងផ្អែកលើបញ្ជីថេរ។ [គម្រោងដើម](https://github.com/microsoft/Foundry-Local) ពិពណ៌នាអំពីក្រុមម៉ូដែល រួមមាន GPT-OSS, Qwen, DeepSeek, Mistral និង Phi; មិនមែនគ្រប់ម៉ូដែល ឬវ៉ារ្យ៉ង់ទាំងអស់អាចប្រើបាននៅលើគ្រប់ឧបករណ៍នោះទេ។

### លំហាត់ទី 4៖ យល់ពីវ៉ារ្យ៉ង់ និងផ្នែករឹង

វ៉ារ្យ៉ង់ **គឺជាម៉ូដែលដែលបានរៀបចំសម្រាប់ runtime ឬឧបករណ៍ជាក់លាក់មួយ។** អ្នកផ្ដល់សេវាប្រតិបត្តិ **ភ្ជាប់ការសន្និដ្ឋានទៅនឹងផ្នែករឹង ដូចជា CPU, GPU ឬ NPU។ ឈ្មោះកាត់អនុញ្ញាតឱ្យ SDK ជ្រើសរើសវ៉ារ្យ៉ង់ដែលសមស្របពីក្នុងចំណោមវ៉ារ្យ៉ង់ដែលមាន; ប៉ុន្តែវាមិនធានាថានឹងប្រើឧបករណ៍ជាក់លាក់ ឬទទួលបានប្រសិទ្ធភាពល្អបំផុតក្នុងគ្រប់ការកំណត់រចនាសម្ព័ន្ធទេ។** (EP) ភ្ជាប់ការសន្និដ្ឋានទៅនឹងផ្នែករឹង ដូចជា CPU, GPU ឬ NPU។ ឈ្មោះកាត់អនុញ្ញាតឱ្យ SDK ជ្រើសរើសវ៉ារ្យ៉ង់ដែលសមស្របពីក្នុងចំណោមវ៉ារ្យ៉ង់ដែលមាន; ប៉ុន្តែវាមិនធានាថានឹងប្រើឧបករណ៍ជាក់លាក់ ឬទទួលបានប្រសិទ្ធភាពល្អបំផុតក្នុងគ្រប់ការកំណត់រចនាសម្ព័ន្ធទេ។

ដំណើរការ `foundry model list --variants` និង `foundry model info <alias>` ដើម្បីពិនិត្យជម្រើសដែលមាន។ សម្រាប់ទិន្នន័យមេតា និងវិធីសាស្ត្រជ្រើសរើសជាក់លាក់របស់ SDK សូមពិគ្រោះឯកសារយោងដែលត្រូវនឹងកំណែដែលបានដំឡើង។

ទិន្នន័យមេតាអាចជួយអ្នកប្រៀបធៀបភារកិច្ច ទំហំ អាជ្ញាបណ្ណ និងវ៉ារ្យ៉ង់ដែលមានរបស់ម៉ូដែល មុនពេលទាញយក។ សូមពិនិត្យព័ត៌មានលម្អិតទាំងនេះនៅក្នុងកាតាឡុកបច្ចុប្បន្ន; ម៉ូដែលដែលសមស្របសម្រាប់ការជជែក មិនចាំបាច់សមស្របសម្រាប់ការបម្លែងសំឡេងទៅជាអក្សរ ឬការហៅឧបករណ៍ទេ។

បច្ចុប្បន្ន [មគ្គុទ្ទេសក៍សមាហរណកម្មការសន្និដ្ឋាន](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) រួមបញ្ចូលការចុះឈ្មោះអ្នកផ្ដល់សេវាប្រតិបត្តិនៅក្នុងឧទាហរណ៍របស់វា។ ការគាំទ្រផ្នែករឹង និងការដំឡើងខុសគ្នាតាមវេទិកា និងកំណែកញ្ចប់។ កុំសន្មតថាមានកញ្ចប់ WinML ដាច់ដោយឡែក ឬថាមានអ្នកផ្ដល់សេវា NPU ជាក់លាក់ណាមួយទេ៖ សូមពិនិត្យការកំណត់រចនាសម្ព័ន្ធគម្រោងផ្លូវការ និងអ្នកផ្ដល់សេវាដែលមាននៅលើឧបករណ៍របស់អ្នក។

### លំហាត់ទី 5៖ ការសន្និដ្ឋានដោយផ្ទាល់ ឬ HTTP មូលដ្ឋាន?

ការសន្និដ្ឋានដោយផ្ទាល់ដំណើរការក្នុងដំណើរការរបស់កម្មវិធី។ វាជាចំណុចចាប់ផ្ដើមដ៏មានប្រយោជន៍ នៅពេលមានតែកម្មវិធីនោះប៉ុណ្ណោះដែលត្រូវការម៉ូដែល។ [មគ្គុទ្ទេសក៍ការជជែកដោយផ្ទាល់](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ផ្ដល់ឧទាហរណ៍បច្ចុប្បន្នពេញលេញសម្រាប់ភាសានីមួយៗ។

សេវាបណ្ដាញមូលដ្ឋានបង្ហាញចំណុចបញ្ចប់ REST ដែលត្រូវគ្នានឹង OpenAI។ ប្រើវានៅពេល OpenAI SDK ឬកម្មវិធី HTTP ផ្សេងទៀតត្រូវការហៅទៅម៉ូដែល។ ចាប់ផ្ដើមសេវានោះ មុនពេលអាន URL ដែលបានកំណត់ឱ្យវា ហើយបន្ថែម `/v1` សម្រាប់ម៉ាស៊ីនភ្ញៀវ OpenAI ដូចដែលបានបង្ហាញនៅក្នុងផ្នែកទី 3។ ច្រកដែលកំណត់ដោយស្វ័យប្រវត្តិ ជួយជៀសវាងការសន្មតថាច្រកថេរមួយអាចប្រើបាន។

> **ចំណាំ:** JavaScript SDK 2.5.0 ប្រើ `ChatSession` សម្រាប់ឧទាហរណ៍ការសន្និដ្ឋានដោយផ្ទាល់ខាងក្រោម។ ការហៅ `ChatClient` ដោយផ្ទាល់ចាស់របស់វា ត្រូវបានលែងណែនាំ និងមានទម្រង់ចម្លើយខុសគ្នា។ សូមមើល [មគ្គុទ្ទេសក៍ការជជែកដោយផ្ទាល់](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

សាកល្បងការផ្សាយលទ្ធផលដោយផ្ទាល់ និងការត្រួតពិនិត្យវដ្តជីវិត SDK ជាមួយគ្នា។ រក្សាទុកឧទាហរណ៍ JavaScript 2.5.0 ពេញលេញនេះជា `native-lifecycle.mjs` ក្នុង `javascript` ហើយដំណើរការ `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**លទ្ធផលដែលរំពឹងទុក:** អត្ថបទនឹងបង្ហាញជាផ្នែកៗ។ បន្ទាប់ពីដកចេញពីការផ្ទុក ម៉ូដែលនឹងលែងបង្ហាញថាបានផ្ទុកដោយកម្មវិធីគ្រប់គ្រងនេះទៀត ប៉ុន្តែនៅតែមានក្នុងឃ្លាំងសម្ងាត់។ ម៉ូដែលផ្សេងទៀតក៏អាចបង្ហាញក្នុងបញ្ជីដែរ។ ឧទាហរណ៍នេះមិនចាប់ផ្ដើមសេវាបណ្ដាញទេ។ ប្រសិនបើឧបករណ៍របស់អ្នកត្រូវការការកំណត់អ្នកផ្ដល់សេវាប្រតិបត្តិបន្ថែម សូមពិគ្រោះ [មគ្គុទ្ទេសក៍សមាហរណកម្មផ្លូវការ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **ការដោះស្រាយបញ្ហា:** ការបង្កើតដោយ Native អាចត្រូវការអង្គចងចាំច្រើនសម្រាប់ឃ្លាំងសម្ងាត់បរិបទរបស់ម៉ូដែល។ ប្រសិនបើការបែងចែកអង្គចងចាំបរាជ័យ សូមបិទកម្មវិធីផ្សេងៗដែលប្រើអង្គចងចាំច្រើន ឬសាកល្បងម៉ូដែលតូចជាង ដូចជា `qwen2.5-0.5b`ដោយប្តូរ alias។ លទ្ធផល និងតម្រូវការអង្គចងចាំខុសៗគ្នាទៅតាមម៉ូដែល និងឧបករណ៍។

Python និង C# អ្នកសិក្សាអាចអនុវត្តតាមឧទាហរណ៍ពេញលេញនៅក្នុង [មគ្គុទ្ទេសក៍ Native Chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)បន្ទាប់មកប្រៀបធៀបលទ្ធផលជាមួយឧទាហរណ៍ HTTP នៅផ្នែកទី 3។

### លំហាត់ទី 6៖ ពិនិត្យកំណែម៉ូដែល និងការធ្វើបច្ចុប្បន្នភាពកាតាឡុក

កាតាឡុកម៉ូដែលដែលមានអាចផ្លាស់ប្តូរតាមពេលវេលា។ ក្នុងលំហាត់កាតាឡុក JavaScript 2.5.0 សូមបន្ថែមខាងក្រោម បន្ទាប់ពីទទួលបាន `model` ដើម្បីប្រៀបធៀបវ៉ារ្យ៉ង់ដែលបានជ្រើសជាមួយកំណែចុងក្រោយបំផុតដែលត្រូវគ្នានៅក្នុងកាតាឡុក៖

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**លទ្ធផលរំពឹងទុក:** ID អាចដូចគ្នា ឬខុសគ្នា។ វាពិនិត្យមេតាទិន្នន័យកាតាឡុករបស់ SDK ប៉ុណ្ណោះ មិនបង្ខំឱ្យធ្វើការធ្វើឱ្យស្រស់ ទាញយក ផ្ទុក ឬដំឡើងកំណែម៉ូដែលទេ។ សូមពិនិត្យវ៉ារ្យ៉ង់ ទំហំ អាជ្ញាបណ្ណ និងភាពត្រូវគ្នាជាមួយផ្នែករឹង មុននឹងជ្រើសរើសកំណែផ្សេង។ វិធីសាស្ត្រនេះមានឯកសារពន្យល់នៅក្នុង [ប្រភពកាតាឡុកតាមកំណែ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

ឧទាហរណ៍ Python ចាស់ `refresh_catalog()`, `is_model_upgradeable()`និង `upgrade_model()` ជាឧទាហរណ៍ដែលប្រើ API ចាស់។ សូមពិនិត្យ [ឯកសារយោងបច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) និងមគ្គុទ្ទេសក៍ផ្ទេរប្រព័ន្ធ មុននឹងព្យាយាមធ្វើការធ្វើឱ្យស្រស់ ឬដំឡើងកំណែដោយច្បាស់លាស់។ មន្ទីរពិសោធន៍នេះមិនអះអាងថាមានប្រតិបត្តិការសាធារណៈសមមូលទេ ប្រសិនបើគ្មាន API ដែលបានផ្ទៀងផ្ទាត់។

### លំហាត់ទី 7៖ ប្រៀបធៀបម៉ូដែលសម្រាប់ការគិតវែកញែក

សាកល្បង alias ម៉ូដែលជជែកទីពីរដែលមាននៅលើឧបករណ៍របស់អ្នក។ ប្រសិនបើកាតាឡុកផ្តល់ជូន `phi-4-mini-reasoning` សម្រាប់ផ្នែករឹងរបស់អ្នក សូមប្រៀបធៀបវាជាមួយម៉ូដែលជជែកផ្សេងទៀតដែលមាន ដោយប្រើសំណួរគណិតវិទ្យាដូចគ្នា។ [កាតម៉ូដែល](https://huggingface.co/microsoft/Phi-4-mini-reasoning) របស់ Microsoft ពន្យល់អំពីការផ្តោតរបស់វាលើការគិតវែកញែកផ្នែកគណិតវិទ្យា។

ឧទាហរណ៍ បន្ទាប់ពីពិនិត្យ alias នៅក្នុង `foundry model list`សូមដំណើរការដូចខាងក្រោមដោយឡែកពីគ្នា៖

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**លទ្ធផលរំពឹងទុក:** ប្រៀបធៀបចម្លើយជាមួយ 391 ហើយសង្កេតមើលពេលវេលាឆ្លើយតប និងប្រវែងលទ្ធផល។ ម៉ូដែលអាចផ្តល់ចម្លើយខុសគ្នា ឬមិនត្រឹមត្រូវ។ ម៉ូដែលសម្រាប់ការគិតវែកញែកអាចមានសញ្ញាសម្គាល់ជាក់លាក់របស់ម៉ូដែល។ កុំសន្មតថាម៉ូដែលទាំងអស់បង្ហាញដំណើរការគិតវែកញែក ឬប្រើ tag ដូចគ្នានោះទេ។ ប្រសិនបើ alias សម្រាប់ការគិតវែកញែកមិនមាន សូមប្រៀបធៀបម៉ូដែលជជែកពីរដែលមានជំនួសវិញ។

ប្រសិនបើរកមិនឃើញម៉ូដែល ឬមិនអាចផ្ទុកវាបាន សូមរាយបញ្ជីកាតាឡុកម្តងទៀត ហើយសាកល្បងវ៉ារ្យ៉ង់ដែលត្រូវគ្នា។ សូមពិនិត្យ [ឯកសារយោង CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) និងឯកសារយោង SDK សម្រាប់កំណែដែលបានដំឡើង មុននឹងប្តូរការកំណត់ផ្នែករឹង។

---

## ចំណុចសំខាន់ៗដែលត្រូវចងចាំ

| គោលគំនិត | អ្វីដែលអ្នកបានរៀន |
|---------|------------------|
| កាតាឡុក និងឃ្លាំងសម្ងាត់ | ម៉ូដែលដែលមាន និងម៉ូដែលដែលបានទាញយក គឺជាបញ្ជីពីរផ្សេងគ្នា។ |
| វដ្តដំណើរការ | ស្វែងរក → ទាញយក → ផ្ទុក → ប្រើ → ដកចេញពីការផ្ទុក។ |
| Alias | ឈ្មោះខ្លីជួយជ្រើសរើសវ៉ារ្យ៉ង់ផ្នែករឹងដែលសមស្រប និងមាន។ |
| Native និង REST | ការសន្និដ្ឋានក្នុងដំណើរការមិនត្រូវការសេវាបណ្ដាញទេ។ កម្មវិធីអតិថិជនដែលត្រូវគ្នានឹង OpenAI ប្រើ endpoint មូលដ្ឋានដែលអាចជ្រើសរើសបាន។ |
| កំណែ | ជំនាន់ SDK នីមួយៗមាន API ខុសៗគ្នា។ សូមប្រើឧទាហរណ៍ដែលត្រូវនឹងកញ្ចប់ដែលអ្នកបានដំឡើង។ |

## ធនធាន

- [ឯកសារយោង SDK បច្ចុប្បន្ន](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [មគ្គុទ្ទេសក៍ផ្ទេរប្រព័ន្ធ SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [ការរួមបញ្ចូល Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [ការបំពេញការជជែក Native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ជំហានបន្ទាប់

បន្តទៅ [ផ្នែកទី 3៖ ការប្រើ SDK ជាមួយ OpenAI](part3-sdk-and-apis.md) ដើម្បីភ្ជាប់កម្មវិធីអតិថិជន OpenAI ទៅនឹងម៉ូដែលមូលដ្ឋាន។

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->