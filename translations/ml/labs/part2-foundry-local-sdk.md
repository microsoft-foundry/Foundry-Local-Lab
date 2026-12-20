![ഫൗണ്ട്രി ലോക്കൽ](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ഭാഗം 2: ഫൗണ്ട്രി ലോക്കൽ SDK ആഴത്തിൽ അറിയുക

> **ലക്ഷ്യം:** പ്രാദേശിക മോഡലുകൾ കണ്ടെത്താനും നിയന്ത്രിക്കാനും Foundry Local SDK ഉപയോഗിക്കുക; പ്രാദേശിക വെബ് സേവനം എപ്പോൾ ഉപയോഗിക്കണമെന്ന് മനസ്സിലാക്കുക.

## അവലോകനം

ഭാഗം 1-ൽ നിങ്ങൾ Foundry Local കമാൻഡ്-ലൈൻ ഇന്റർഫേസ് ഉപയോഗിച്ചു (CLI) മോഡലുകൾ പരിശോധിക്കാൻ. ഇപ്പോൾ ഒരു സോഫ്റ്റ്‌വെയർ ഡെവലപ്‌മെന്റ് കിറ്റ് ഉപയോഗിച്ച് ആപ്ലിക്കേഷനിൽനിന്നും അതേ പ്രവർത്തനങ്ങൾ ചെയ്യാം (SDK). നിങ്ങളുടെ ആപ്ലിക്കേഷനിലെ മോഡലിനെ തയ്യാറാക്കുന്ന ഭാഗമായാണ് SDK-യെ കരുതുക; തുടർന്ന് നിങ്ങളുടെ ചാറ്റ് കോഡിന് ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകാൻ അത് ഉപയോഗിക്കാം.

Python, JavaScript, അല്ലെങ്കിൽ C-യിൽ മോഡൽ ലൈഫ്‌സൈക്കിൾ നിങ്ങൾ പരിശോധിക്കും#. ഒരു ഭാഷ തിരഞ്ഞെടുക്കുക, നിങ്ങളുടെ വേഗത്തിൽ അഭ്യാസങ്ങൾ ചെയ്യുക. സമ്പൂർണ്ണ API-യുടെ ആധികാരിക റഫറൻസാണ് [നിലവിലെ SDK റഫറൻസ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .

## പഠന ലക്ഷ്യങ്ങൾ

ഈ ലാബിന്റെ അവസാനം നിങ്ങൾക്ക് ഇവ ചെയ്യാനാകും:

- CLI-യും SDK-യും തമ്മിലുള്ള വ്യത്യാസം വിശദീകരിക്കുക.
- ഒരു മാനേജർ ആരംഭിച്ച് അതിന്റെ കാറ്റലോഗിൽ മോഡലുകൾ കണ്ടെത്തുക.
- ഒരു മോഡൽ ഡൗൺലോഡ് ചെയ്യുന്നതും ലോഡ് ചെയ്യുന്നതും അൺലോഡ് ചെയ്യുന്നതും തമ്മിലുള്ള വ്യത്യാസം വിവരിക്കുക.
- അലിയാസുകൾ, ഹാർഡ്‌വെയർ വേരിയന്റുകൾ, എക്സിക്യൂഷൻ പ്രൊവൈഡറുകൾ എന്നിവ വിശദീകരിക്കുക.
- നേറ്റീവ് ഇൻഫറൻസും ഐച്ഛിക പ്രാദേശിക വെബ് സേവനവും തമ്മിൽ തിരഞ്ഞെടുക്കുക.

---

## മുൻവ്യവസ്ഥകൾ

പൂർത്തിയാക്കുക [ഭാഗം 1](part1-getting-started.md). വർക്ക്‌ഷോപ്പിലെ ഉദാഹരണങ്ങൾക്ക് Python 3.11–3.14, Node.js 22 അല്ലെങ്കിൽ അതിന് ശേഷമുള്ള പതിപ്പ്, അല്ലെങ്കിൽ .NET 10 SDK ഉപയോഗിക്കുക. പിന്നീടുള്ള അഭ്യാസങ്ങളിൽ ഉപയോഗിക്കുന്ന Agent Framework ഡിപൻഡൻസിയും കണക്കിലെടുത്താണ് Python പതിപ്പ് പരിധി നിശ്ചയിച്ചിരിക്കുന്നത്.

കാറ്റലോഗ് പരിശോധിക്കാൻ CLI പ്രയോജനകരമാണ്, എന്നാൽ ആപ്ലിക്കേഷന്റെ അന്തിമ ഉപയോക്താവിന്റെ ഉപകരണത്തിൽ CLI ഉണ്ടായിരിക്കണമെന്ന് നിലവിലെ SDK ആവശ്യപ്പെടുന്നില്ല. പ്രാരംഭ പാക്കേജ്, മോഡൽ, ആവശ്യമെങ്കിൽ എക്സിക്യൂഷൻ പ്രൊവൈഡർ ഡൗൺലോഡുകൾക്ക് ഇന്റർനെറ്റ് ആക്‌സസ് ആവശ്യമാണ്.

> **കുറിപ്പ്:** വർക്ക്‌ഷോപ്പിലെ C# പ്രോജക്റ്റ് ദീർഘകാല പിന്തുണയുള്ള പതിപ്പായ .NET 10-നെ ലക്ഷ്യമിടുന്നു. .NET 9-ന്റെ പിന്തുണ 2026 നവംബർ 10-ന് അവസാനിച്ചു; കാണുക [.NET ലൈഫ്‌സൈക്കിൾ](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## ആശയം: SDK-യും CLI-യും

രണ്ട് ഉപകരണങ്ങളും പ്രാദേശിക മോഡലുകൾ നിയന്ത്രിക്കുന്നു, എന്നാൽ വ്യത്യസ്ത ആവശ്യങ്ങൾക്കായാണ് അവ. ഇടപെടലോടെ പ്രവർത്തിക്കാൻ CLI ഉപയോഗിക്കുക; നിങ്ങളുടെ പ്രോഗ്രാമിന് മോഡലുകൾ സ്വയം നിയന്ത്രിക്കേണ്ടപ്പോൾ SDK ഉപയോഗിക്കുക.

| പ്രവർത്തനം | CLI | SDK |
|------|-----|-----|
| മോഡലുകൾ കണ്ടെത്തുക | `foundry model list` | മാനേജറിന്റെ കാറ്റലോഗ് പരിശോധിക്കുക |
| ഒരു മോഡൽ ഡൗൺലോഡ് ചെയ്യുക | `foundry model download <alias>` | ഒരു മോഡൽ ഒബ്ജക്റ്റിലൂടെ ഡൗൺലോഡ് ചെയ്യുക |
| സെർവർ പരിശോധിക്കുക | `foundry server status` | ഐച്ഛിക വെബ് സേവനം ആരംഭിച്ച് അതിന്റെ URL-കൾ വായിക്കുക |
| ഇൻഫറൻസ് നടത്തുക | CLI കമാൻഡുകൾ | നേറ്റീവ് ഇൻ-പ്രോസസ് ഇൻഫറൻസ് അല്ലെങ്കിൽ OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന പ്രാദേശിക എൻഡ്‌പോയിന്റ് |

മോഡലിനെ തയ്യാറാക്കുന്നത് **കൺട്രോൾ പ്ലെയിനാണ്** : അത് കണ്ടെത്തുകയും ഡൗൺലോഡ് ചെയ്യുകയും ലോഡ് ചെയ്യുകയും അൺലോഡ് ചെയ്യുകയും ചെയ്യുന്നു. ഇൻഫറൻസ് കൈകാര്യം ചെയ്യുന്നത് **ഡാറ്റ പ്ലെയിനാണ്** : പ്രോംപ്റ്റ് അയച്ച് സൃഷ്ടിച്ച മറുപടി സ്വീകരിക്കുന്നത്. നേറ്റീവ് ഇൻഫറൻസിന് HTTP സെർവർ ആവശ്യമില്ല; ഒരു ബാഹ്യ ഇൻഫറൻസ് SDK ഐച്ഛിക പ്രാദേശിക വെബ് സേവനം ഉപയോഗിക്കുന്നു.

---

## ലാബ് അഭ്യാസങ്ങൾ

### അഭ്യാസം 1: SDK ഇൻസ്റ്റാൾ ചെയ്യുക

വ്യത്യസ്ത SDK തലമുറകളിലെ കോഡ് കൂട്ടിക്കലർത്തുന്നതിനുപകരം വർക്ക്‌ഷോപ്പ് പ്രോജക്റ്റിന്റെ ഡിപൻഡൻസി ഫയൽ ഉപയോഗിക്കുക. യഥാർത്ഥത്തിൽ ഇൻസ്റ്റാൾ ചെയ്ത പതിപ്പുകൾക്കായി നിങ്ങളുടെ ചെക്ക്ഔട്ടിലെ ഫയലുകൾ പരിശോധിക്കുക.

<details>
<summary><h3>🐍 Python</h3></summary>

റിപ്പോസിറ്ററി റൂട്ടിൽനിന്ന് ഒരു വെർച്വൽ എൻവയോൺമെന്റ് സൃഷ്ടിച്ച് സജീവമാക്കുക:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS അല്ലെങ്കിൽ Linux-ൽ, ഇത് ഉപയോഗിക്കുക:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

നിലവിലെ പാക്കേജ് `foundry-local-sdk`ആയി ഇംപോർട്ട് ചെയ്യുന്നു `foundry_local_sdk`. പഴയ `foundry_local` ഇംപോർട്ടും കൺസ്ട്രക്റ്റർ ബൂട്ട്സ്ട്രാപ്പും ലെഗസി SDK-യുടേതാണ്; കാണുക [മൈഗ്രേഷൻ ഗൈഡ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

വർക്ക്‌ഷോപ്പിലെ `package.json` 2.5.0 പതിപ്പ് പിൻ ചെയ്യുന്നു `foundry-local-sdk` . v2 JavaScript സോഴ്‌സ് ഇവിടെയാണ് [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); പഴയ `sdk/js` ഡയറക്ടറി ലെഗസി ഇംപ്ലിമെന്റേഷനെ വിവരിക്കുന്നു. വ്യത്യസ്ത മേജർ പാക്കേജ് പതിപ്പുകളിലെ ഉദാഹരണങ്ങൾ കൂട്ടിക്കലർത്തരുത്.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

പുതിയ പ്രോജക്റ്റിനായി [നിലവിലെ SDK റഫറൻസ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ഉപയോഗിക്കുന്നത് `Microsoft.AI.Foundry.Local`ആണ്. പ്ലാറ്റ്‌ഫോം-നിർദ്ദിഷ്ട പ്രോജക്റ്റ് ക്രമീകരണങ്ങൾ, റൺടൈം ഐഡന്റിഫയർ, ഐച്ഛിക Linux GPU ഡിപൻഡൻസികൾ എന്നിവ പ്രധാനമാണ്: ആ റഫറൻസും [ഔദ്യോഗിക വെബ്-സെർവർ പ്രോജക്റ്റും](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)പിന്തുടരുക; പഴയ WinML പാക്കേജ് പരിധി പകർത്തരുത്. പതിപ്പുകൾ പ്രസിദ്ധീകരിച്ചിട്ടുള്ളത് [NuGet പാക്കേജ് പേജിൽ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) കാണാം.

> **കുറിപ്പ്:** ഔദ്യോഗിക സാമ്പിളിന്റെ പ്രോജക്റ്റ് കോൺഫിഗറേഷൻ തന്നെ .NET 9-നെ ലക്ഷ്യമിടുന്നുണ്ടാകാം. പുതിയ പ്രോജക്റ്റായി ഉപയോഗിക്കുന്നതിന് മുമ്പ് അതിന്റെ ലക്ഷ്യ പതിപ്പ് പരിശോധിച്ച് പിന്തുണയുള്ള ഫ്രെയിംവർക്കിലേക്ക് മാറ്റുക; നിങ്ങളുടെ പ്ലാറ്റ്‌ഫോമിൽ ഫലം പരിശോധിക്കുക.

</details>

### അഭ്യാസം 2: കാറ്റലോഗ് പരിശോധിക്കുക

ഒരു **കാറ്റലോഗ്** SDK-യ്ക്ക് ലഭ്യമായ മോഡലുകൾ പട്ടികപ്പെടുത്തുന്നു; അതിനർത്ഥം എല്ലാ മോഡലുകളും ഡൗൺലോഡ് ചെയ്തിട്ടുണ്ട് എന്നല്ല. നിങ്ങളുടെ ഭാഷയ്ക്കുള്ള ചെറിയ ക്വിക്ക്സ്റ്റാർട്ടിൽ തുടങ്ങുക [നിലവിലെ SDK റഫറൻസിൽ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). മോഡൽ ലോഡ് ചെയ്യാതെതന്നെ അത് ഒരു മാനേജർ സൃഷ്ടിക്കുകയും മോഡലുകൾ പട്ടികപ്പെടുത്തുകയും ചെയ്യുന്നു.

| ഭാഷ | ആരംഭിക്കലും കാറ്റലോഗും |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`തുടർന്ന് `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`തുടർന്ന് `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`തുടർന്ന് `FoundryLocalManager.Instance.GetCatalogAsync()` കൂടാതെ `ListModelsAsync()` |

Python സിംഗിൾട്ടൺ ആക്‌സസ് നിലവിലെ Python API-യുടെ ഭാഗമാണ്. JavaScript 2.5.0-ൽ, ഇതിൽനിന്ന് ലഭിക്കുന്ന മാനേജർ ഉപയോഗിക്കുക `create()` ; ഉപയോഗം കഴിഞ്ഞാൽ അത് ഡിസ്പോസ് ചെയ്യുക.

<details>
<summary><h3>🐍 Python</h3></summary>

ഈ ഉദാഹരണം ഇതായി സംരക്ഷിക്കുക `inspect_catalog.py` ൽ `python`തുടർന്ന് പ്രവർത്തിപ്പിക്കുക `python inspect_catalog.py` ആ ഡയറക്ടറിയിൽനിന്ന്:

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

**പ്രതീക്ഷിക്കുന്ന ഫലം:** എണ്ണവും പരമാവധി പത്ത് അലിയാസുകളും കാണിക്കും. ഈ പട്ടികപ്പെടുത്തൽ മൂലം മോഡൽ ഡൗൺലോഡ് ചെയ്യില്ല. പട്ടികപ്പെടുത്തൽ പരാജയപ്പെട്ടാലും മാനേജർ അടയ്ക്കപ്പെടും.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

വർക്ക്‌ഷോപ്പിന്റെ ഡിപൻഡൻസികൾ ഇൻസ്റ്റാൾ ചെയ്തശേഷം, ഈ പൂർണ്ണ JavaScript 2.5.0 ഉദാഹരണം പരീക്ഷിക്കുക. ഇത് ഇതായി സംരക്ഷിക്കുക `inspect-catalog.mjs` ൽ `javascript`തുടർന്ന് പ്രവർത്തിപ്പിക്കുക `node inspect-catalog.mjs`:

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

**പ്രതീക്ഷിക്കുന്ന ഫലം:** അലിയാസുകളുടെ എണ്ണം, തിരഞ്ഞെടുത്ത ID, ആ അലിയാസിന്റെ വേരിയന്റുകൾക്കുള്ള ID-കളും ലഭ്യമായ മെറ്റാഡാറ്റയും കാണാം. എണ്ണവും ഫീൽഡുകളും ഉപകരണത്തിനും കാറ്റലോഗിനും അനുസരിച്ച് മാറും. ആ അലിയാസ് ലഭ്യമല്ലെങ്കിൽ, ഇതിൽനിന്ന് ഒന്ന് തിരഞ്ഞെടുക്കുക `foundry model list`. കാറ്റലോഗ് പരിശോധിക്കുന്നത് മോഡൽ ഡൗൺലോഡ് ചെയ്യില്ല. ഈ ഉദാഹരണം പിന്തുടരുന്നത് [പതിപ്പനുസരിച്ചുള്ള JavaScript മോഡൽ API-യും](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) കൂടാതെ [മെറ്റാഡാറ്റ തരങ്ങളുമാണ്](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

ൽ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), താഴെക്കൊടുത്തിരിക്കുന്നത് ഉടൻ പിന്നാലെ ചേർക്കുക `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

പ്രവർത്തിപ്പിക്കുക `dotnet run chat` ഇതിൽനിന്ന് `csharp`. **പ്രതീക്ഷിക്കുന്ന ഫലം:** സാമ്പിൾ തിരഞ്ഞെടുത്ത മോഡൽ ഡൗൺലോഡ് ചെയ്ത് ലോഡ് ചെയ്യുന്നത് തുടരുന്നതിന് മുമ്പ് എണ്ണവും പരമാവധി പത്ത് അലിയാസുകളും കാണിക്കും. ഈ സ്നിപ്പെറ്റ് നിലവിലുള്ള മെത്തഡിലേക്കുള്ള കൂട്ടിച്ചേർക്കലാണ്, ഒറ്റയ്ക്ക് പ്രവർത്തിക്കുന്ന പ്രോഗ്രാമല്ല.

</details>

വ്യത്യസ്ത ട്രാക്കുകളിലുടനീളമുള്ള മെറ്റാഡാറ്റ പരിശോധിക്കാൻ, ഉപയോഗിക്കുക `foundry model info phi-3.5-mini` കൂടാതെ `foundry model list --variants` പഴയ `FoundryModelInfo` API-യിലെ ഫീൽഡുകളെ ആശ്രയിക്കാതെ.

### അഭ്യാസം 3: ഡൗൺലോഡ് ചെയ്യുക, ലോഡ് ചെയ്യുക, അൺലോഡ് ചെയ്യുക

ഇപ്പോൾ മോഡലിന്റെ യാത്ര പിന്തുടരുക. ഒരു **കാഷെ** ഡിസ്കിലെ സംഭരണമാണ്; ലോഡ് ചെയ്യുമ്പോൾ തിരഞ്ഞെടുത്ത മോഡൽ ഇൻഫറൻസിനായി റൺടൈമിലേക്ക് മാറ്റുന്നു. അൺലോഡ് ചെയ്യുന്നത് മോഡലിനെ മെമ്മറിയിൽനിന്ന് ഒഴിവാക്കും, പക്ഷേ കാഷെയിലുള്ള ഡൗൺലോഡ് ഇല്ലാതാക്കില്ല.

1. ഇതിൽനിന്ന് ഒരു അലിയാസ് തിരഞ്ഞെടുക്കുക `foundry model list` അല്ലെങ്കിൽ SDK കാറ്റലോഗിൽനിന്ന്. ഒരു **അലിയാസ്** എന്നത് ചുരുക്കപ്പേരാണ്; ഉദാഹരണത്തിന് `phi-4-mini`, `phi-3.5-mini`, അല്ലെങ്കിൽ `qwen2.5-0.5b`.
2. ഇതുപയോഗിച്ച് മോഡൽ ഒബ്ജക്റ്റ് നേടുക `manager.catalog.get_model(alias)` Python-ൽ, `await manager.catalog.getModel(alias)` JavaScript-ൽ, അല്ലെങ്കിൽ `await catalog.GetModelAsync(alias)` C-യിൽ#.
3. തിരച്ചിൽ വിജയിച്ചെന്ന് ഉറപ്പാക്കുക. ആവശ്യമെങ്കിൽ ഡൗൺലോഡ് ചെയ്തശേഷം ലോഡ് ചെയ്യുക. ഉപയോഗം കഴിഞ്ഞാൽ അത് അൺലോഡ് ചെയ്ത് വിഭവങ്ങൾ വൃത്തിയാക്കുക.

പൂർണ്ണമായ ചാറ്റ് ഉദാഹരണത്തിന്, അനുയോജ്യമായ വർക്ക്‌ഷോപ്പ് സാമ്പിൾ വായിക്കുക: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)അല്ലെങ്കിൽ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). ഭാഗം 3 അത് പ്രവർത്തിപ്പിക്കുന്നതിലേക്ക് നിങ്ങളെ നയിക്കും. Python, JavaScript സാമ്പിളുകൾ വൃത്തിയാക്കാൻ `finally` ഉപയോഗിക്കുന്നു; C# സാമ്പിൾ സാധാരണ പാതയിൽ അൺലോഡ് ചെയ്യുന്നു, അതിനാൽ അതിൽ മാറ്റം വരുത്തുമ്പോൾ പിശക്-സുരക്ഷിതമായ ക്ലീൻഅപ്പ് ചേർക്കുക.

| ഘട്ടം | Python | JavaScript | C# |
|------|--------|------------|----|
| ഡൗൺലോഡ് ചെയ്യുക | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| ലോഡ് ചെയ്യുക | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| അൺലോഡ് ചെയ്യുക | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ഇവ ഘട്ടം 2-ൽ നേടിയ മോഡലിലെ വ്യക്തിഗത പ്രവർത്തനങ്ങളാണ്, ഒറ്റയ്ക്ക് പ്രവർത്തിക്കുന്ന പ്രോഗ്രാമുകളല്ല. അൺലോഡ് ചെയ്തതിനുശേഷവും ഡൗൺലോഡ് ചെയ്ത പകർപ്പ് കാഷെയിൽ തുടരും, അതിനാൽ പിന്നീടുള്ള പ്രവർത്തനത്തിൽ അത് വീണ്ടും ഉപയോഗിക്കാം.

ആദ്യം CLI ഉപയോഗിച്ച് പൂർണ്ണ ലൈഫ്‌സൈക്കിൾ പരീക്ഷിക്കുക; ലഭ്യമല്ലെങ്കിൽ അലിയാസ് മാറ്റുക:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**പ്രതീക്ഷിക്കുന്ന ഫലം:** അൺലോഡ് ചെയ്തതിനുശേഷവും കാഷ് ചെയ്ത മോഡൽ പട്ടികയിൽ തുടരും. ആദ്യ ഡൗൺലോഡിന് സമയമെടുത്തേക്കാം. ഈ കമാൻഡുകൾ CLI-യുടെ ഡീമൺ നിയന്ത്രിക്കുന്നു; SDK ആപ്ലിക്കേഷനുകൾ സ്വന്തം ഇൻ-പ്രോസസ് റൺടൈം നിയന്ത്രിക്കുന്നു, അവയ്ക്ക് വ്യത്യസ്ത കോൺഫിഗറേഷനോ കാഷ് സ്ഥാനങ്ങളോ ഉണ്ടായേക്കാം. ഡീമണിൽ ലോഡ് ചെയ്ത മോഡലുകളുടെ പട്ടിക SDK ആപ്ലിക്കേഷനിൽ ലോഡ് ചെയ്തവയുടെ പട്ടികയാണെന്ന് കരുതരുത്. കാണുക [CLI റഫറൻസ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

അതേ ലൈഫ്‌സൈക്കിളിന്റെ SDK കാഴ്ചയ്ക്കായി, താഴെയുള്ള അഭ്യാസം 5-ലെ പൂർണ്ണ JavaScript ഉദാഹരണം ഉപയോഗിക്കുക. പ്രവർത്തനത്തിന് മുമ്പും ശേഷവും സ്വന്തം മാനേജറിലൂടെ കാഷ് ചെയ്തതും ലോഡ് ചെയ്തതുമായ മോഡലുകൾ ഇത് പരിശോധിക്കുന്നു.

> **നുറുങ്ങ്:** ആദ്യ ഡൗൺലോഡിന് നിരവധി മിനിറ്റും ഗണ്യമായ ഡിസ്ക് സ്ഥലവും വേണ്ടിവന്നേക്കാം. ലഭ്യത, മോഡൽ വലുപ്പം, അനുയോജ്യമായ ഹാർഡ്‌വെയർ എന്നിവ മാറാം; അതിനാൽ സ്ഥിരമായ പട്ടികയെ ആശ്രയിക്കാതെ തത്സമയ കാറ്റലോഗ് പരിശോധിക്കുക. പിന്തുണയ്ക്കുന്ന [അപ്‌സ്ട്രീം പ്രോജക്റ്റ്](https://github.com/microsoft/Foundry-Local) മോഡൽ കുടുംബങ്ങളിൽ GPT-OSS, Qwen, DeepSeek, Mistral, Phi എന്നിവയെ വിവരിക്കുന്നു; എല്ലാ മോഡലുകളും വേരിയന്റുകളും എല്ലാ ഉപകരണങ്ങളിലും ലഭ്യമല്ല.

### അഭ്യാസം 4: വേരിയന്റുകളും ഹാർഡ്‌വെയറും മനസ്സിലാക്കുക

ഒരു **വേരിയന്റ്** എന്നത് ഒരു നിർദ്ദിഷ്ട റൺടൈമിനോ ഉപകരണത്തിനോ വേണ്ടി തയ്യാറാക്കിയ മോഡലാണ്. ഒരു **എക്സിക്യൂഷൻ പ്രൊവൈഡർ** ((EP)) ഇൻഫറൻസിനെ CPU, GPU, NPU പോലുള്ള ഹാർഡ്‌വെയറുമായി ബന്ധിപ്പിക്കുന്നു. അനുയോജ്യമായ ലഭ്യമായ വേരിയന്റ് SDK-യ്ക്ക് തിരഞ്ഞെടുക്കാൻ ഒരു അലിയാസ് അനുവദിക്കുന്നു; എന്നാൽ എല്ലാ ക്രമീകരണങ്ങളിലും ഒരു പ്രത്യേക ഉപകരണം തിരഞ്ഞെടുക്കുമെന്നോ മികച്ച പ്രകടനം നൽകുമെന്നോ ഉറപ്പില്ല.

പ്രവർത്തിപ്പിക്കുക `foundry model list --variants` കൂടാതെ `foundry model info <alias>` ലഭ്യമായ ഓപ്ഷനുകൾ പരിശോധിക്കാൻ. SDK-നിർദ്ദിഷ്ട മെറ്റാഡാറ്റയ്ക്കും തിരഞ്ഞെടുക്കൽ രീതികൾക്കും, ഇൻസ്റ്റാൾ ചെയ്ത പതിപ്പിന്റെ റഫറൻസ് പരിശോധിക്കുക.

ഡൗൺലോഡ് ചെയ്യുന്നതിന് മുമ്പ് മോഡലിന്റെ ടാസ്‌ക്, വലുപ്പം, ലൈസൻസ്, ലഭ്യമായ വേരിയന്റുകൾ എന്നിവ താരതമ്യം ചെയ്യാൻ മെറ്റാഡാറ്റ സഹായിക്കും. തത്സമയ കാറ്റലോഗിൽ ഈ വിശദാംശങ്ങൾ പരിശോധിക്കുക; ചാറ്റിന് അനുയോജ്യമായ മോഡൽ സംഭാഷണ ട്രാൻസ്ക്രിപ്ഷനോ ടൂൾ കോളിങ്ങിനോ അനുയോജ്യമാകണമെന്നില്ല.

നിലവിലെ [ഇൻഫറൻസ് ഇന്റഗ്രേഷൻ ഗൈഡ്](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) അതിന്റെ ഉദാഹരണങ്ങളിൽ എക്സിക്യൂഷൻ പ്രൊവൈഡർ രജിസ്ട്രേഷൻ ഉൾക്കൊള്ളുന്നു. ഹാർഡ്‌വെയർ പിന്തുണയും സജ്ജീകരണവും പ്ലാറ്റ്‌ഫോമിനും പാക്കേജ് പതിപ്പിനും അനുസരിച്ച് വ്യത്യാസപ്പെടും. വേറൊരു WinML പാക്കേജ് ഉണ്ടെന്നോ, നിർദ്ദിഷ്ട NPU പ്രൊവൈഡർ ലഭ്യമാണെന്നോ കരുതരുത്: ഔദ്യോഗിക പ്രോജക്റ്റ് കോൺഫിഗറേഷനും നിങ്ങളുടെ ഉപകരണത്തിൽ ലഭ്യമായ പ്രൊവൈഡറുകളും പരിശോധിക്കുക.

### അഭ്യാസം 5: നേറ്റീവ് ഇൻഫറൻസോ പ്രാദേശിക HTTP-യോ?

നേറ്റീവ് ഇൻഫറൻസ് ആപ്ലിക്കേഷൻ പ്രോസസിൽ പ്രവർത്തിക്കുന്നു. ആ ആപ്ലിക്കേഷന് മാത്രമേ മോഡൽ ആവശ്യമുള്ളൂവെങ്കിൽ ഇതൊരു നല്ല തുടക്കമാണ്. ഓരോ ഭാഷയ്ക്കുമുള്ള പൂർണ്ണവും നിലവിലുള്ളതുമായ ഉദാഹരണങ്ങൾ [നേറ്റീവ് ചാറ്റ് ഗൈഡിൽ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ലഭ്യമാണ്.

പ്രാദേശിക വെബ് സേവനം OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന REST എൻഡ്‌പോയിന്റ് നൽകുന്നു. OpenAI SDK-ക്കോ മറ്റൊരു HTTP ക്ലയന്റിനോ മോഡലിനെ വിളിക്കേണ്ടപ്പോൾ ഇത് ഉപയോഗിക്കുക. നിശ്ചയിച്ച URL വായിക്കുന്നതിന് മുമ്പ് സേവനം ആരംഭിക്കുക; തുടർന്ന് ചേർക്കുക `/v1` ഭാഗം 3-ൽ കാണിച്ചിരിക്കുന്നതുപോലെ OpenAI ക്ലയന്റിനായി. ഡൈനാമിക്കായി നിശ്ചയിക്കുന്ന പോർട്ട്, ഒരു സ്ഥിരം പോർട്ട് ഒഴിവാണെന്ന് കരുതേണ്ട സാഹചര്യം ഒഴിവാക്കുന്നു.

> **കുറിപ്പ്:** JavaScript SDK 2.5.0 നേറ്റീവ് ഉദാഹരണത്തിന് താഴെക്കൊടുത്തിരിക്കുന്നത് ഉപയോഗിക്കുന്നു `ChatSession` . അതിന്റെ പഴയ നേരിട്ടുള്ള `ChatClient` നിലവിലെ രീതി ഒഴിവാക്കേണ്ടതാണ്; അതിന് വ്യത്യസ്ത പ്രതികരണ ഫോർമാറ്റുമുണ്ട്. കാണുക [നേറ്റീവ് ചാറ്റ് ഗൈഡ്](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

നേറ്റീവ് സ്ട്രീമിങ്ങും SDK ലൈഫ്‌സൈക്കിൾ പരിശോധനയും ഒരുമിച്ച് പരീക്ഷിക്കുക. ഈ പൂർണ്ണ JavaScript 2.5.0 ഉദാഹരണം ഇതായി സംരക്ഷിക്കുക `native-lifecycle.mjs` ൽ `javascript` തുടർന്ന് പ്രവർത്തിപ്പിക്കുക `node native-lifecycle.mjs`:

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

**പ്രതീക്ഷിക്കുന്ന ഫലം:** ടെക്സ്റ്റ് ഭാഗങ്ങളായി ലഭിക്കുന്നു. അൺലോഡ് ചെയ്തശേഷം ഈ മാനേജർ ലോഡ് ചെയ്തതായി മോഡൽ കാണിക്കില്ല, പക്ഷേ അത് കാഷെയിൽ തുടരും. പട്ടികകളിൽ മറ്റ് മോഡലുകളും പ്രത്യക്ഷപ്പെട്ടേക്കാം. ഈ ഉദാഹരണം വെബ് സേവനം ആരംഭിക്കുന്നില്ല. നിങ്ങളുടെ ഉപകരണത്തിന് അധിക എക്സിക്യൂഷൻ പ്രൊവൈഡർ സജ്ജീകരണം ആവശ്യമാണെങ്കിൽ, പരിശോധിക്കുക [ഔദ്യോഗിക ഇന്റഗ്രേഷൻ ഗൈഡ്](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **പ്രശ്നപരിഹാരം:** മോഡലിന്റെ കോൺടെക്സ്റ്റ് കാഷെയ്ക്ക് നേറ്റീവ് ജനറേഷനിൽ ഗണ്യമായ മെമ്മറി ആവശ്യമായി വന്നേക്കാം. മെമ്മറി അനുവദിക്കൽ പരാജയപ്പെട്ടാൽ, കൂടുതൽ മെമ്മറി ഉപയോഗിക്കുന്ന മറ്റ് ആപ്ലിക്കേഷനുകൾ അടയ്ക്കുകയോ ഇതുപോലുള്ള ചെറിയ മോഡൽ പരീക്ഷിക്കുകയോ ചെയ്യുക `qwen2.5-0.5b`; അപരനാമം മാറ്റിയാണ് ഇത് ചെയ്യേണ്ടത്. ഫലങ്ങളും മെമ്മറി ആവശ്യകതകളും മോഡലിനും ഉപകരണത്തിനും അനുസരിച്ച് വ്യത്യാസപ്പെടും.

Python-ഉം C-യും പഠിക്കുന്നവർക്ക്# പൂർണ്ണമായ ഉദാഹരണങ്ങൾ പിന്തുടർന്ന് [നേറ്റീവ് ചാറ്റ് ഗൈഡിലെ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)ഫലങ്ങൾ ഭാഗം 3-ലെ HTTP മാതൃകയുമായി താരതമ്യം ചെയ്യാം.

### അഭ്യാസം 6: മോഡൽ പതിപ്പുകളും കാറ്റലോഗ് അപ്‌ഡേറ്റുകളും പരിശോധിക്കുക

ലഭ്യമായ മോഡലുകളുടെ കാറ്റലോഗ് കാലക്രമേണ മാറുന്നു. JavaScript 2.5.0-ലെ കാറ്റലോഗ് അഭ്യാസത്തിൽ, ലഭിച്ചതിന് ശേഷം താഴെപ്പറയുന്നവ ചേർക്കുക `model` തിരഞ്ഞെടുത്ത വകഭേദത്തെ കാറ്റലോഗിലെ ഏറ്റവും പുതിയ പൊരുത്തപ്പെടുന്ന പതിപ്പുമായി താരതമ്യം ചെയ്യാൻ:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**പ്രതീക്ഷിക്കുന്ന ഫലം:** ID-കൾ പൊരുത്തപ്പെടുകയോ വ്യത്യസ്തമാകുകയോ ചെയ്യാം. ഇത് SDK-യുടെ കാറ്റലോഗ് മെറ്റാഡാറ്റ പരിശോധിക്കുന്നതാണ്; റിഫ്രഷ് ചെയ്യാനോ ഡൗൺലോഡ് ചെയ്യാനോ ലോഡ് ചെയ്യാനോ മോഡൽ അപ്‌ഗ്രേഡ് ചെയ്യാനോ ഇത് നിർബന്ധിക്കുന്നില്ല. മറ്റൊരു പതിപ്പ് തിരഞ്ഞെടുക്കുന്നതിന് മുമ്പ് വകഭേദം, വലുപ്പം, ലൈസൻസ്, ഹാർഡ്‌വെയർ അനുയോജ്യത എന്നിവ പരിശോധിക്കുക. ഈ രീതി രേഖപ്പെടുത്തിയിരിക്കുന്നത് [പതിപ്പനുസരിച്ചുള്ള കാറ്റലോഗ് സോഴ്‌സിലാണ്](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

പഴയ Python `refresh_catalog()`, `is_model_upgradeable()`ഉം `upgrade_model()` ഉദാഹരണങ്ങളും പഴയ API-യിലേതാണ്. വ്യക്തമായ റിഫ്രഷോ അപ്‌ഗ്രേഡോ നടത്താൻ ശ്രമിക്കുന്നതിന് മുമ്പ് ഇൻസ്റ്റാൾ ചെയ്ത പതിപ്പിന്റെ [നിലവിലെ റഫറൻസും](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) മൈഗ്രേഷൻ ഗൈഡും പരിശോധിക്കുക; സ്ഥിരീകരിച്ച API ഇല്ലാതെ ഇതിന് തുല്യമായ ഒരു പൊതുപ്രവർത്തനം ഉണ്ടെന്ന് ഈ ലാബ് അവകാശപ്പെടുന്നില്ല.

### അഭ്യാസം 7: റീസണിങ് മോഡൽ താരതമ്യം ചെയ്യുക

നിങ്ങളുടെ ഉപകരണത്തിൽ ലഭ്യമായ രണ്ടാമത്തെ ചാറ്റ്-മോഡൽ അപരനാമം പരീക്ഷിക്കുക. നിങ്ങളുടെ ഹാർഡ്‌വെയറിന് കാറ്റലോഗിൽ `phi-4-mini-reasoning` ലഭ്യമാണെങ്കിൽ, അതേ ഗണിതചോദ്യമുപയോഗിച്ച് മറ്റൊരു ലഭ്യമായ ചാറ്റ് മോഡലുമായി താരതമ്യം ചെയ്യുക. Microsoft-ന്റെ [മോഡൽ കാർഡ്](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ഗണിതശാസ്ത്രപരമായ യുക്തിചിന്തയിൽ അതിന്റെ ശ്രദ്ധ വിവരിക്കുന്നു.

ഉദാഹരണത്തിന്, `foundry model list`ലെ അപരനാമങ്ങൾ പരിശോധിച്ച ശേഷം, താഴെപ്പറയുന്നവ പ്രത്യേകം പ്രവർത്തിപ്പിക്കുക:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**പ്രതീക്ഷിക്കുന്ന ഫലം:** ഉത്തരങ്ങൾ 391-മായി താരതമ്യം ചെയ്ത് പ്രതികരണസമയവും ഔട്ട്‌പുട്ടിന്റെ ദൈർഘ്യവും നിരീക്ഷിക്കുക. മോഡലുകൾ വ്യത്യസ്തമോ തെറ്റായതോ ആയ ഉത്തരങ്ങൾ നൽകിയേക്കാം. ഒരു റീസണിങ് മോഡലിൽ അതിന് മാത്രമായുള്ള മാർക്കറുകൾ ഉൾപ്പെട്ടേക്കാം; എല്ലാ മോഡലുകളും റീസണിങ് വെളിപ്പെടുത്തുമെന്നോ ഒരേ ടാഗുകൾ ഉപയോഗിക്കുമെന്നോ കരുതരുത്. റീസണിങ് അപരനാമം ലഭ്യമല്ലെങ്കിൽ, പകരം ലഭ്യമായ രണ്ട് ചാറ്റ് മോഡലുകൾ താരതമ്യം ചെയ്യുക.

ഒരു മോഡൽ കണ്ടെത്താനായില്ലെങ്കിലോ ലോഡ് ചെയ്യാനായില്ലെങ്കിലോ, കാറ്റലോഗ് വീണ്ടും പട്ടികപ്പെടുത്തി അനുയോജ്യമായൊരു വകഭേദം പരീക്ഷിക്കുക. ഹാർഡ്‌വെയർ ക്രമീകരണങ്ങൾ മാറ്റുന്നതിന് മുമ്പ് [CLI റഫറൻസും](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ഇൻസ്റ്റാൾ ചെയ്ത പതിപ്പിനുള്ള SDK റഫറൻസും പരിശോധിക്കുക.

---

## പ്രധാന കാര്യങ്ങൾ

| ആശയം | നിങ്ങൾ പഠിച്ചത് |
|---------|------------------|
| കാറ്റലോഗും കാഷെയും | ലഭ്യമായ മോഡലുകളും ഡൗൺലോഡ് ചെയ്ത മോഡലുകളും വ്യത്യസ്ത പട്ടികകളാണ്. |
| ജീവിതചക്രം | കണ്ടെത്തുക → ഡൗൺലോഡ് ചെയ്യുക → ലോഡ് ചെയ്യുക → ഉപയോഗിക്കുക → അൺലോഡ് ചെയ്യുക. |
| അപരനാമങ്ങൾ | ഹ്രസ്വനാമങ്ങൾ അനുയോജ്യമായ, ലഭ്യമായ ഹാർഡ്‌വെയർ വകഭേദം തിരഞ്ഞെടുക്കാൻ സഹായിക്കുന്നു. |
| നേറ്റീവും REST-ഉം | പ്രക്രിയയ്ക്കുള്ളിലെ ഇൻഫറൻസിന് വെബ് സേവനം ആവശ്യമില്ല; OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന ക്ലയന്റുകൾക്ക് ഐച്ഛികമായ പ്രാദേശിക എൻഡ്‌പോയിന്റ് ഉപയോഗിക്കാം. |
| പതിപ്പുകൾ | SDK തലമുറകളിൽ API-കൾ വ്യത്യസ്തമാണ്; ഇൻസ്റ്റാൾ ചെയ്ത പാക്കേജിനൊത്ത ഉദാഹരണങ്ങൾ ഉപയോഗിക്കുക. |

## വിഭവങ്ങൾ

- [നിലവിലെ SDK റഫറൻസ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK മൈഗ്രേഷൻ ഗൈഡ്](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [ഇൻഫറൻസ് SDK സംയോജനം](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [നേറ്റീവ് ചാറ്റ് പൂർത്തീകരണങ്ങൾ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## അടുത്ത ഘട്ടങ്ങൾ

തുടരുക: [ഭാഗം 3: OpenAI-ക്കൊപ്പം SDK ഉപയോഗിക്കൽ](part3-sdk-and-apis.md) ഒരു OpenAI ക്ലയന്റിനെ പ്രാദേശിക മോഡലുമായി ബന്ധിപ്പിക്കാൻ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->