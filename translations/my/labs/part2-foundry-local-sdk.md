![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# အပိုင်း ၂៖ Foundry Local SDK ကို အသေးစိတ်လေ့လာခြင်း

> **ရည်မှန်းချက်:** Foundry Local SDK ကို အသုံးပြုပြီး စက်တွင်းမော်ဒယ်များကို ရှာဖွေ၊ စီမံခန့်ခွဲနိုင်ရန်နှင့် စက်တွင်းဝဘ်ဝန်ဆောင်မှုကို မည်သည့်အချိန်တွင် အသုံးပြုသင့်သည်ကို နားလည်ရန်။

## ခြုံငုံသုံးသပ်ချက်

အပိုင်း ၁ တွင် Foundry Local command-line interface ကို အသုံးပြုပြီး (CLI) မှတစ်ဆင့် မော်ဒယ်များကို စူးစမ်းလေ့လာခဲ့သည်။ ယခုအခါ software development kit ကို အသုံးပြု၍ အက်ပလီကေးရှင်းတစ်ခုမှ အလားတူလုပ်ဆောင်နိုင်သည် (SDK)ဖြစ်သည်။ SDK ကို သင့်အက်ပလီကေးရှင်းရှိ မော်ဒယ်ကို ပြင်ဆင်ပေးသည့် အစိတ်အပိုင်းဟု ယူဆနိုင်သည်။ ထို့နောက် သင့် chat ကုဒ်က ၎င်းကို အသုံးပြုပြီး မေးခွန်းများကို ဖြေနိုင်သည်။

Python၊ JavaScript သို့မဟုတ် C တွင် မော်ဒယ်၏ ဘဝစက်ဝန်းကို လေ့လာမည်#ဖြစ်သည်။ ဘာသာစကားတစ်ခုကို ရွေးချယ်ပြီး လေ့ကျင့်ခန်းများကို မိမိအဆင်ပြေသည့် အရှိန်ဖြင့် လုပ်ဆောင်ပါ။ [လက်ရှိ SDK ရည်ညွှန်းစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) သည် API အပြည့်အစုံအတွက် အတည်ပြုရမည့် ရည်ညွှန်းစာတမ်းဖြစ်သည်။

## သင်ယူရမည့် ရည်မှန်းချက်များ

ဤလက်တွေ့ခန်းအဆုံးတွင် သင်သည် အောက်ပါတို့ကို လုပ်ဆောင်နိုင်မည်ဖြစ်သည်။

- CLI နှင့် SDK တို့၏ ကွာခြားချက်ကို ရှင်းပြနိုင်ခြင်း။
- မန်နေဂျာတစ်ခုကို စတင်ပြင်ဆင်ပြီး ၎င်း၏ ကတ်တလောက်ထဲရှိ မော်ဒယ်များကို ရှာဖွေနိုင်ခြင်း။
- မော်ဒယ်တစ်ခုကို ဒေါင်းလုဒ်လုပ်ခြင်း၊ တင်ခြင်းနှင့် ပြန်ဖြုတ်ခြင်းတို့၏ ကွာခြားချက်ကို ဖော်ပြနိုင်ခြင်း။
- အမည်အစားထိုးများ၊ ဟာ့ဒ်ဝဲမျိုးကွဲများနှင့် လုပ်ဆောင်မှု ပံ့ပိုးပေးသူများကို ရှင်းပြနိုင်ခြင်း။
- မူရင်း inference နှင့် ရွေးချယ်နိုင်သော စက်တွင်းဝဘ်ဝန်ဆောင်မှုတို့အနက် ရွေးချယ်နိုင်ခြင်း။

---

## ကြိုတင်လိုအပ်ချက်များ

ပြီးစီးအောင်လုပ်ပါ [အပိုင်း ၁](part1-getting-started.md)။ အလုပ်ရုံနမူနာများအတွက် Python 3.11–3.14၊ Node.js 22 နှင့်အထက် သို့မဟုတ် .NET 10 SDK ကို အသုံးပြုပါ။ Python ဗားရှင်းအပိုင်းအခြားတွင် နောက်ပိုင်းလေ့ကျင့်ခန်းများ၌ အသုံးပြုသည့် Agent Framework မှီခိုမှုကိုလည်း ထည့်သွင်းစဉ်းစားထားသည်။

CLI သည် ကတ်တလောက်ကို စူးစမ်းလေ့လာရာတွင် အသုံးဝင်သော်လည်း လက်ရှိ SDK အတွက် အက်ပလီကေးရှင်း၏ နောက်ဆုံးအသုံးပြုသူစက်တွင် CLI ရှိရန် မလိုအပ်ပါ။ ပက်ကေ့ချ်များ၊ မော်ဒယ်များနှင့် လိုအပ်လာနိုင်သည့် လုပ်ဆောင်မှုပံ့ပိုးပေးသူများကို ပထမဆုံးအကြိမ် ဒေါင်းလုဒ်လုပ်ရန် အင်တာနက်အသုံးပြုခွင့် လိုအပ်သည်။

> **မှတ်ချက်:** အလုပ်ရုံ C# ပရောဂျက်သည် ရေရှည်ပံ့ပိုးမှုဗားရှင်းဖြစ်သော .NET 10 ကို ရည်မှန်းထားသည်။ .NET 9 ၏ ပံ့ပိုးမှုသည် ၂၀၂၆ ခုနှစ် နိုဝင်ဘာလ ၁၀ ရက်တွင် ကုန်ဆုံးခဲ့သည်။ အသေးစိတ်ကို [.NET lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## အယူအဆ៖ SDK နှင့် CLI

ကိရိယာနှစ်မျိုးစလုံးက စက်တွင်းမော်ဒယ်များကို စီမံခန့်ခွဲသော်လည်း လိုအပ်ချက်မတူညီပါ။ CLI ကို အပြန်အလှန်အသုံးပြု၍ စူးစမ်းလေ့လာရန် သုံးပါ။ သင့်ပရိုဂရမ်က မော်ဒယ်များကို ကိုယ်တိုင်စီမံရန် လိုအပ်သောအခါ SDK ကို သုံးပါ။

| လုပ်ဆောင်ချက် | CLI | SDK |
|------|-----|-----|
| မော်ဒယ်များကို ရှာဖွေခြင်း | `foundry model list` | မန်နေဂျာ၏ ကတ်တလောက်ကို ကြည့်ရှုခြင်း |
| မော်ဒယ်တစ်ခုကို ဒေါင်းလုဒ်လုပ်ခြင်း | `foundry model download <alias>` | မော်ဒယ်အရာဝတ္ထုမှတစ်ဆင့် ဒေါင်းလုဒ်လုပ်ခြင်း |
| ဆာဗာကို စစ်ဆေးခြင်း | `foundry server status` | ရွေးချယ်နိုင်သော ဝဘ်ဝန်ဆောင်မှုကို စတင်ပြီး ၎င်း၏ URL များကို ဖတ်ခြင်း |
| inference လုပ်ဆောင်ခြင်း | CLI ညွှန်ကြားချက်များ | မူရင်း in-process inference သို့မဟုတ် OpenAI နှင့် ကိုက်ညီသော စက်တွင်း endpoint |

က **ထိန်းချုပ်မှုအလွှာ** သည် မော်ဒယ်ကို ပြင်ဆင်ပေးသည်။ ၎င်းသည် မော်ဒယ်ကို ရှာဖွေ၊ ဒေါင်းလုဒ်လုပ်၊ တင်ပြီး ပြန်ဖြုတ်ပေးသည်။ **ဒေတာအလွှာ** သည် inference ကို ကိုင်တွယ်သည်။ prompt တစ်ခု ပေးပို့ပြီး ထုတ်ပေးလာသည့် တုံ့ပြန်ချက်ကို လက်ခံရယူခြင်းဖြစ်သည်။ မူရင်း inference အတွက် HTTP ဆာဗာ မလိုအပ်ပါ။ ပြင်ပ inference SDK တစ်ခုက ရွေးချယ်နိုင်သော စက်တွင်းဝဘ်ဝန်ဆောင်မှုကို အသုံးပြုသည်။

---

## လက်တွေ့ခန်း လေ့ကျင့်ခန်းများ

### လေ့ကျင့်ခန်း ၁៖ SDK ကို ထည့်သွင်းခြင်း

မတူညီသော SDK မျိုးဆက်များမှ ကုဒ်များကို ပေါင်းစပ်မည့်အစား အလုပ်ရုံပရောဂျက်၏ မှီခိုမှုဖိုင်ကို အသုံးပြုပါ။ အမှန်တကယ်ထည့်သွင်းထားသော ဗားရှင်းများကို သိရှိရန် သင့် checkout ရှိ ဖိုင်များကို စစ်ဆေးပါ။

<details>
<summary><h3>🐍 Python</h3></summary>

repository root မှ virtual environment တစ်ခုဖန်တီးပြီး အသက်သွင်းပါ။

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS သို့မဟုတ် Linux တွင် အောက်ပါတို့ကို အသုံးပြုပါ။

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

လက်ရှိပက်ကေ့ချ်မှာ `foundry-local-sdk`ဖြစ်ပြီး၊ ၎င်းကို import လုပ်ရာတွင် `foundry_local_sdk`ဟု ခေါ်သည်။ ယခင် `foundry_local` import နှင့် constructor ဖြင့် စတင်ပြင်ဆင်ပုံသည် ယခင် SDK အတွက်ဖြစ်သည်။ [ပြောင်းရွှေ့မှုလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

အလုပ်ရုံ၏ `package.json` သည် `foundry-local-sdk` 2.5.0 ကို သတ်မှတ်ထားသည်။ v2 JavaScript source ကို [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)တွင် တွေ့နိုင်သည်။ ယခင် `sdk/js` လမ်းညွှန်တွင် ယခင် implementation ကို ဖော်ပြထားသည်။ ပက်ကေ့ချ် major version မတူညီသော နမူနာများကို ရောနှောမသုံးပါနှင့်။

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

ပရောဂျက်အသစ်တစ်ခုအတွက် [လက်ရှိ SDK ရည်ညွှန်းစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) တွင် `Microsoft.AI.Foundry.Local`ကို အသုံးပြုထားသည်။ ၎င်း၏ ပလက်ဖောင်းအလိုက် project settings၊ runtime identifier နှင့် ရွေးချယ်နိုင်သော Linux GPU မှီခိုမှုများသည် အရေးကြီးသည်။ ထိုရည်ညွှန်းစာတမ်းနှင့် [တရားဝင် web-server ပရောဂျက်](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)ကို လိုက်နာပါ။ WinML ပက်ကေ့ချ်အဟောင်း၏ ဗားရှင်းအပိုင်းအခြားကို ကူးယူမသုံးပါနှင့်။ [NuGet ပက်ကေ့ချ်စာမျက်နှာ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) တွင် ထုတ်ဝေထားသော ဗားရှင်းများကို ဖော်ပြထားသည်။

> **မှတ်ချက်:** တရားဝင်နမူနာ၏ ပရောဂျက်ဖွဲ့စည်းပုံသည် .NET 9 ကို ရည်မှန်းထားနိုင်သည်။ ပရောဂျက်အသစ်အဖြစ် အသုံးမပြုမီ ၎င်း၏ target ကို စစ်ဆေးပြီး ပံ့ပိုးမှုရှိသော framework သို့ ပြင်ဆင်ပါ။ ရလဒ်ကို သင့်ပလက်ဖောင်းတွင် စမ်းသပ်အတည်ပြုပါ။

</details>

### လေ့ကျင့်ခန်း ၂៖ ကတ်တလောက်ကို စူးစမ်းလေ့လာခြင်း

တစ်ခု **ကတ်တလောက်** တွင် SDK အတွက် ရရှိနိုင်သော မော်ဒယ်များကို စာရင်းပြုစုထားသည်။ စာရင်းထဲရှိ မော်ဒယ်တိုင်းကို ဒေါင်းလုဒ်လုပ်ထားပြီးဖြစ်သည်ဟု မဆိုလိုပါ။ သင့်ဘာသာစကားအတွက် အတိုချုံး quickstart ကို [လက်ရှိ SDK ရည်ညွှန်းစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)တွင် စတင်ကြည့်ပါ။ ၎င်းသည် မန်နေဂျာတစ်ခု ဖန်တီးပြီး မော်ဒယ်တစ်ခုမျှ မတင်ဘဲ မော်ဒယ်များကို စာရင်းပြုစုသည်။

| ဘာသာစကား | စတင်ပြင်ဆင်ခြင်းနှင့် ကတ်တလောက် |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`ပြီးနောက် `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`ပြီးနောက် `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`ပြီးနောက် `FoundryLocalManager.Instance.GetCatalogAsync()` ပြီးနောက် `ListModelsAsync()` |

Python singleton ကို ရယူသုံးစွဲခြင်းသည် လက်ရှိ Python API ၏ အစိတ်အပိုင်းဖြစ်သည်။ JavaScript 2.5.0 တွင် `create()` မှ ပြန်ပေးသော မန်နေဂျာကို အသုံးပြုပြီး ပြီးဆုံးသည့်အခါ ၎င်းကို dispose လုပ်ပါ။

<details>
<summary><h3>🐍 Python</h3></summary>

ဤနမူနာကို `inspect_catalog.py` တွင် `python`အဖြစ် သိမ်းဆည်းပြီး၊ ထို့နောက် `python inspect_catalog.py` ထိုလမ်းညွှန်မှ လုပ်ဆောင်ပါ။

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

**မျှော်မှန်းရလဒ်:** အရေအတွက်နှင့် အမည်အစားထိုးများထဲမှ ဆယ်ခုအထိ ပေါ်လာမည်။ ဤစာရင်းပြုစုမှုကြောင့် မော်ဒယ်တစ်ခုမျှ ဒေါင်းလုဒ်လုပ်မည်မဟုတ်ပါ။ စာရင်းပြုစုမှု မအောင်မြင်သော်လည်း မန်နေဂျာကို ပိတ်သိမ်းမည်။

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

အလုပ်ရုံ မှီခိုမှုများကို ထည့်သွင်းပြီးနောက် ဤပြည့်စုံသော JavaScript 2.5.0 နမူနာကို စမ်းကြည့်ပါ။ ၎င်းကို `inspect-catalog.mjs` တွင် `javascript`အဖြစ် သိမ်းဆည်းပြီး၊ ထို့နောက် `node inspect-catalog.mjs`:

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

**မျှော်မှန်းရလဒ်:** အမည်အစားထိုး အရေအတွက်၊ ရွေးချယ်ထားသော ID နှင့် ထိုအမည်အစားထိုး၏ မျိုးကွဲများအတွက် ID များနှင့် ရရှိနိုင်သော metadata ကို မြင်ရမည်။ အရေအတွက်နှင့် အကွက်များသည် စက်နှင့် ကတ်တလောက်အလိုက် ကွဲပြားနိုင်သည်။ ထိုအမည်အစားထိုး မရှိပါက `foundry model list`ထဲမှ တစ်ခုကို ရွေးပါ။ ကတ်တလောက်ကို စစ်ဆေးခြင်းကြောင့် မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်မည်မဟုတ်ပါ။ ဤနမူနာသည် [ဗားရှင်းသတ်မှတ်ထားသော JavaScript model API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) နှင့် [metadata အမျိုးအစားများ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

တွင် [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)အောက်ပါတို့ကို `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

ပြီးနောက် ချက်ချင်းထည့်ပါ။ `dotnet run chat` မှ လုပ်ဆောင်ပါ။ `csharp`. **မျှော်မှန်းရလဒ်:** နမူနာသည် ရွေးချယ်ထားသော မော်ဒယ်ကို ဒေါင်းလုဒ်လုပ်ပြီး တင်ရန် ဆက်လက်မလုပ်ဆောင်မီ အရေအတွက်နှင့် အမည်အစားထိုးများထဲမှ ဆယ်ခုအထိ ပေါ်လာမည်။ ဤအတိုအထွာသည် ရှိပြီးသား method တွင် ထည့်သွင်းရန်ဖြစ်ပြီး သီးခြားပရိုဂရမ်တစ်ခု မဟုတ်ပါ။

</details>

track အမျိုးမျိုးရှိ metadata ကို စစ်ဆေးရန် `foundry model info phi-3.5-mini` နှင့် `foundry model list --variants` ယခင် `FoundryModelInfo` API မှ အကွက်များကို အားမကိုးဘဲ အသုံးပြုပါ။

### လေ့ကျင့်ခန်း ၃៖ ဒေါင်းလုဒ်လုပ်ခြင်း၊ တင်ခြင်းနှင့် ပြန်ဖြုတ်ခြင်း

ယခု မော်ဒယ်၏ လုပ်ဆောင်မှုအဆင့်ဆင့်ကို လိုက်ကြည့်ပါ။ **ကက်ရှ်** သည် disk ပေါ်ရှိ သိုလှောင်မှုဖြစ်သည်။ တင်ခြင်းသည် ရွေးချယ်ထားသော မော်ဒယ်ကို inference အတွက် runtime ထဲသို့ ရွှေ့ပေးသည်။ ပြန်ဖြုတ်ခြင်းသည် ၎င်းကို memory မှ လွှတ်ပေးသော်လည်း ကက်ရှ်ထဲရှိ ဒေါင်းလုဒ်ကို မဖျက်ပါ။

1. အမည်အစားထိုးတစ်ခုကို `foundry model list` သို့မဟုတ် SDK ကတ်တလောက်မှ ရွေးပါ။ **အမည်အစားထိုး** ဆိုသည်မှာ `phi-4-mini`, `phi-3.5-mini`ကဲ့သို့သော အတိုကောက်အမည်တစ်ခုဖြစ်သည်။ `qwen2.5-0.5b`.
2. မော်ဒယ်အရာဝတ္ထုကို ရယူရန် `manager.catalog.get_model(alias)` ကို Python တွင်၊ `await manager.catalog.getModel(alias)` ကို JavaScript တွင် သို့မဟုတ် `await catalog.GetModelAsync(alias)` ကို C တွင် အသုံးပြုပါ။#.
3. ရှာဖွေမှု အောင်မြင်ကြောင်း စစ်ဆေးပါ။ လိုအပ်ပါက ဒေါင်းလုဒ်လုပ်ပြီး တင်ပါ။ အသုံးပြုပြီးနောက် ပြန်ဖြုတ်ကာ အရင်းအမြစ်များကို ရှင်းလင်းပါ။

ပြည့်စုံသော chat နမူနာအတွက် သက်ဆိုင်ရာ အလုပ်ရုံနမူနာကို ဖတ်ပါ။ [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)သို့မဟုတ် [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)။ အပိုင်း ၃ တွင် ၎င်းကို လုပ်ဆောင်ပုံကို လမ်းညွှန်ထားသည်။ Python နှင့် JavaScript နမူနာများသည် ရှင်းလင်းရန် `finally` ကို အသုံးပြုသည်။ C# နမူနာသည် ပုံမှန်လုပ်ဆောင်မှုလမ်းကြောင်းတွင် ပြန်ဖြုတ်ပေးသည်။ ထို့ကြောင့် ၎င်းကို ပြင်ဆင်အသုံးပြုရာတွင် အမှားဖြစ်သည့်အခါပါ အရင်းအမြစ်များကို ဘေးကင်းစွာ ရှင်းလင်းပါ။

| အဆင့် | Python | JavaScript | C# |
|------|--------|------------|----|
| ဒေါင်းလုဒ်လုပ်ရန် | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| တင်ရန် | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| ပြန်ဖြုတ်ရန် | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ဤအရာများသည် အဆင့် ၂ တွင် ရယူထားသော မော်ဒယ်ပေါ်တွင် တစ်ခုချင်းလုပ်ဆောင်ရသည့် လုပ်ဆောင်ချက်များဖြစ်ပြီး သီးခြားပရိုဂရမ်များ မဟုတ်ပါ။ ပြန်ဖြုတ်ပြီးနောက် ဒေါင်းလုဒ်လုပ်ထားသော မိတ္တူသည် ကက်ရှ်ထဲတွင် ကျန်ရှိနေသဖြင့် နောက်တစ်ကြိမ်လုပ်ဆောင်ရာတွင် ပြန်သုံးနိုင်သည်။

အရင်ဆုံး CLI ဖြင့် ဘဝစက်ဝန်းအပြည့်ကို စမ်းကြည့်ပါ။ မရရှိနိုင်ပါက အမည်အစားထိုးကို ပြောင်းပါ။

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**မျှော်မှန်းရလဒ်:** မော်ဒယ်ကို ပြန်ဖြုတ်ပြီးနောက်လည်း ကက်ရှ်ထဲရှိ မော်ဒယ်များစာရင်းတွင် ဆက်လက်ပေါ်နေမည်။ ပထမဆုံးအကြိမ် ဒေါင်းလုဒ်လုပ်ခြင်းသည် အချိန်ကြာနိုင်သည်။ ဤညွှန်ကြားချက်များသည် CLI ၏ daemon ကို စီမံသည်။ SDK အက်ပလီကေးရှင်းများသည် ၎င်းတို့၏ in-process runtime ကို ကိုယ်တိုင်စီမံပြီး ဖွဲ့စည်းပုံ သို့မဟုတ် ကက်ရှ်တည်နေရာ မတူနိုင်သည်။ daemon ၏ တင်ထားသောမော်ဒယ်စာရင်းသည် SDK အက်ပလီကေးရှင်း၏ တင်ထားသောမော်ဒယ်စာရင်းနှင့် တူသည်ဟု မယူဆပါနှင့်။ အသေးစိတ်ကို [CLI ရည်ညွှန်းစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

တွင် ကြည့်ပါ။ အလားတူ ဘဝစက်ဝန်းကို SDK ဘက်မှ ကြည့်ရန် အောက်ပါ လေ့ကျင့်ခန်း ၅ ရှိ ပြည့်စုံသော JavaScript နမူနာကို အသုံးပြုပါ။ လုပ်ဆောင်မှုမတိုင်မီနှင့် ပြီးနောက် ၎င်း၏ကိုယ်ပိုင် မန်နေဂျာမှတစ်ဆင့် ကက်ရှ်ထဲရှိ မော်ဒယ်များနှင့် တင်ထားသော မော်ဒယ်များကို စစ်ဆေးသည်။

> **အကြံပြုချက်:** ပထမဆုံးအကြိမ် ဒေါင်းလုဒ်လုပ်ရာတွင် မိနစ်အတော်ကြာနိုင်ပြီး disk နေရာအများအပြား လိုအပ်နိုင်သည်။ ရရှိနိုင်မှု၊ မော်ဒယ်အရွယ်အစားနှင့် ကိုက်ညီသော ဟာ့ဒ်ဝဲများသည် ပြောင်းလဲနိုင်သဖြင့် သတ်မှတ်စာရင်းတစ်ခုကိုသာ အားကိုးမည့်အစား လက်ရှိကတ်တလောက်ကို စစ်ဆေးပါ။ [မူရင်းပရောဂျက်](https://github.com/microsoft/Foundry-Local) တွင် GPT-OSS၊ Qwen၊ DeepSeek၊ Mistral နှင့် Phi အပါအဝင် မော်ဒယ်မိသားစုများကို ဖော်ပြထားသည်။ မော်ဒယ် သို့မဟုတ် မျိုးကွဲအားလုံးကို စက်တိုင်းတွင် ရရှိနိုင်သည်မဟုတ်ပါ။

### လေ့ကျင့်ခန်း ၄៖ မျိုးကွဲများနှင့် ဟာ့ဒ်ဝဲကို နားလည်ခြင်း

တစ်ခု **မျိုးကွဲ** သည် သီးခြား runtime သို့မဟုတ် စက်တစ်ခုအတွက် ပြင်ဆင်ထားသော မော်ဒယ်ဖြစ်သည်။ **လုပ်ဆောင်မှု ပံ့ပိုးပေးသူ** (EP) သည် inference ကို CPU၊ GPU သို့မဟုတ် NPU ကဲ့သို့သော ဟာ့ဒ်ဝဲနှင့် ချိတ်ဆက်ပေးသည်။ အမည်အစားထိုးတစ်ခုက သင့်လျော်ပြီး ရရှိနိုင်သော မျိုးကွဲကို SDK က ရွေးချယ်နိုင်စေသည်။ သို့သော် သတ်မှတ်ထားသော စက်ကို အသုံးပြုမည် သို့မဟုတ် ဖွဲ့စည်းပုံတိုင်းတွင် အကောင်းဆုံးစွမ်းဆောင်ရည်ရမည်ဟု အာမမခံပါ။

ကို လုပ်ဆောင်ပြီး `foundry model list --variants` နှင့် `foundry model info <alias>` ကို အသုံးပြုကာ ရရှိနိုင်သော ရွေးချယ်စရာများကို စစ်ဆေးပါ။ SDK သီးသန့် metadata နှင့် ရွေးချယ်မှုနည်းလမ်းများအတွက် ထည့်သွင်းထားသော ဗားရှင်း၏ ရည်ညွှန်းစာတမ်းကို ကြည့်ပါ။

ဒေါင်းလုဒ်မလုပ်မီ မော်ဒယ်၏ လုပ်ငန်းတာဝန်၊ အရွယ်အစား၊ လိုင်စင်နှင့် ရရှိနိုင်သော မျိုးကွဲများကို နှိုင်းယှဉ်ရန် metadata က အထောက်အကူပြုနိုင်သည်။ ဤအသေးစိတ်များကို လက်ရှိကတ်တလောက်တွင် စစ်ဆေးပါ။ chat အတွက် သင့်လျော်သော မော်ဒယ်သည် အသံမှတ်တမ်းပြောင်းခြင်း သို့မဟုတ် tool ခေါ်ယူခြင်းအတွက် မဖြစ်မနေ သင့်လျော်သည်မဟုတ်ပါ။

လက်ရှိ [inference ပေါင်းစည်းမှုလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) တွင် ၎င်း၏နမူနာများ၌ လုပ်ဆောင်မှု ပံ့ပိုးပေးသူ မှတ်ပုံတင်ခြင်း ပါဝင်သည်။ ဟာ့ဒ်ဝဲပံ့ပိုးမှုနှင့် စနစ်ထည့်သွင်းပုံသည် ပလက်ဖောင်းနှင့် ပက်ကေ့ချ်ဗားရှင်းအလိုက် ကွဲပြားသည်။ WinML ပက်ကေ့ချ် သီးခြားတစ်ခု လိုအပ်သည်ဟု သို့မဟုတ် NPU ပံ့ပိုးပေးသူတစ်ခု သေချာပေါက် ရှိသည်ဟု မယူဆပါနှင့်။ တရားဝင်ပရောဂျက်ဖွဲ့စည်းပုံနှင့် သင့်စက်တွင် ရရှိနိုင်သော ပံ့ပိုးပေးသူများကို စစ်ဆေးပါ။

### လေ့ကျင့်ခန်း ၅៖ မူရင်း inference သို့မဟုတ် စက်တွင်း HTTP?

မူရင်း inference သည် အက်ပလီကေးရှင်းလုပ်ငန်းစဉ်အတွင်းတွင် လုပ်ဆောင်သည်။ အက်ပလီကေးရှင်းတစ်ခုတည်းကသာ မော်ဒယ်ကို လိုအပ်သည့်အခါ စတင်အသုံးပြုရန် သင့်လျော်သည်။ [မူရင်း chat လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) တွင် ဘာသာစကားတစ်ခုစီအတွက် လက်ရှိအသုံးပြုနိုင်သော နမူနာအပြည့်အစုံ ပါရှိသည်။

စက်တွင်းဝဘ်ဝန်ဆောင်မှုသည် OpenAI နှင့် ကိုက်ညီသော REST endpoint ကို ဖော်ထုတ်ပေးသည်။ OpenAI SDK သို့မဟုတ် အခြား HTTP client တစ်ခုက မော်ဒယ်ကို ခေါ်ဆိုရန် လိုအပ်သည့်အခါ ၎င်းကို အသုံးပြုပါ။ သတ်မှတ်ပေးထားသော URL ကို မဖတ်မီ ဝန်ဆောင်မှုကို စတင်ပြီး `/v1` အပိုင်း ၃ တွင် ပြထားသည့်အတိုင်း OpenAI client အတွက် ထည့်ပါ။ အလိုအလျောက်သတ်မှတ်ပေးသော port သည် သတ်မှတ်ထားသော port တစ်ခု လွတ်နေမည်ဟု ယူဆခြင်းကို ရှောင်ရှားနိုင်သည်။

> **မှတ်ချက်:** JavaScript SDK 2.5.0 သည် အောက်ပါ မူရင်းနမူနာအတွက် `ChatSession` ကို အသုံးပြုသည်။ ၎င်း၏ ယခင်တိုက်ရိုက် `ChatClient` ကို အသုံးပြုမှုမှ ရပ်ဆိုင်းထားပြီး တုံ့ပြန်မှုပုံစံလည်း မတူပါ။ [မူရင်း chat လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

တွင် ကြည့်ပါ။ မူရင်း streaming နှင့် SDK ဘဝစက်ဝန်းစစ်ဆေးမှုကို အတူတကွ စမ်းကြည့်ပါ။ ဤပြည့်စုံသော JavaScript 2.5.0 နမူနာကို `native-lifecycle.mjs` တွင် `javascript` အဖြစ် သိမ်းဆည်းပြီး လုပ်ဆောင်ပါ။ `node native-lifecycle.mjs`:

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

**မျှော်မှန်းရလဒ်:** စာသားသည် အပိုင်းလိုက် ရောက်လာမည်။ ပြန်ဖြုတ်ပြီးနောက် မော်ဒယ်ကို ဤမန်နေဂျာက တင်ထားသော မော်ဒယ်အဖြစ် မပြတော့သော်လည်း ကက်ရှ်ထဲတွင် ဆက်လက်ရှိနေမည်။ စာရင်းများတွင် အခြားမော်ဒယ်များလည်း ပေါ်လာနိုင်သည်။ ဤနမူနာသည် ဝဘ်ဝန်ဆောင်မှုကို မစတင်ပါ။ သင့်စက်တွင် လုပ်ဆောင်မှုပံ့ပိုးပေးသူများအတွက် ထပ်မံစနစ်ထည့်သွင်းရန် လိုအပ်ပါက [တရားဝင် ပေါင်းစည်းမှုလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **ပြဿနာဖြေရှင်းခြင်း:** မူရင်းပုံစံဖြင့် ထုတ်လုပ်ရာတွင် မော်ဒယ်၏ context cache အတွက် များပြားသော memory လိုအပ်နိုင်သည်။ ခွဲဝေသတ်မှတ်မှု မအောင်မြင်ပါက memory အများအပြားသုံးသည့် အခြားအက်ပ်များကို ပိတ်ပါ၊ သို့မဟုတ် ဥပမာ `qwen2.5-0.5b`ကဲ့သို့ ပိုသေးငယ်သော မော်ဒယ်ကို alias ပြောင်းခြင်းဖြင့် စမ်းကြည့်ပါ။ ရလဒ်များနှင့် memory လိုအပ်ချက်များသည် မော်ဒယ်နှင့် စက်ပစ္စည်းအလိုက် ကွဲပြားသည်။

Python နှင့် C# သင်ယူသူများသည် [မူရင်း chat လမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)ရှိ ပြည့်စုံသော ဥပမာများကို လိုက်လုပ်ပြီး ရလဒ်များကို အပိုင်း ၃ ရှိ HTTP နမူနာနှင့် နှိုင်းယှဉ်နိုင်သည်။

### လေ့ကျင့်ခန်း ၆: မော်ဒယ်ဗားရှင်းများနှင့် ကတ်တလောက်အပ်ဒိတ်များကို စစ်ဆေးခြင်း

ရရှိနိုင်သော မော်ဒယ်ကတ်တလောက်သည် အချိန်နှင့်အမျှ ပြောင်းလဲသည်။ JavaScript 2.5.0 ကတ်တလောက်လေ့ကျင့်ခန်းတွင် `model` ကို ရယူပြီးနောက် ရွေးချယ်ထားသော မူကွဲကို ကတ်တလောက်ရှိ နောက်ဆုံးကိုက်ညီသည့်ဗားရှင်းနှင့် နှိုင်းယှဉ်ရန် အောက်ပါတို့ကို ထည့်ပါ။

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**မျှော်မှန်းရလဒ်:** ID များသည် ကိုက်ညီနိုင်သလို ကွဲပြားနိုင်သည်။ ဤလုပ်ဆောင်ချက်သည် SDK ၏ ကတ်တလောက် metadata ကို စစ်ဆေးခြင်းဖြစ်ပြီး မော်ဒယ်ကို အတင်းအကျပ် ပြန်လည်ရယူခြင်း၊ ဒေါင်းလုဒ်လုပ်ခြင်း၊ တင်ခြင်း သို့မဟုတ် အဆင့်မြှင့်ခြင်း မဟုတ်ပါ။ အခြားဗားရှင်းကို မရွေးချယ်မီ မူကွဲ၊ အရွယ်အစား၊ လိုင်စင်နှင့် ဟာ့ဒ်ဝဲကိုက်ညီမှုတို့ကို ပြန်လည်စစ်ဆေးပါ။ ဤနည်းလမ်းကို [ဗားရှင်းအလိုက် ကတ်တလောက်ရင်းမြစ်](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Python အဟောင်း `refresh_catalog()`, `is_model_upgradeable()`နှင့် `upgrade_model()` ဥပမာများသည် ယခင် API အတွက် ဖြစ်သည်။ အတိအကျ ပြန်လည်ရယူခြင်း သို့မဟုတ် အဆင့်မြှင့်တင်ခြင်း မလုပ်မီ ထည့်သွင်းထားသော ဗားရှင်း၏ [လက်ရှိ ကိုးကားစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) နှင့် ရွှေ့ပြောင်းခြင်းလမ်းညွှန်ကို စစ်ဆေးပါ။ အတည်ပြုထားသော API မရှိဘဲ တူညီသည့် အများသုံးလုပ်ဆောင်ချက် ရှိသည်ဟု ဤလက်တွေ့သင်ခန်းစာက မဆိုလိုပါ။

### လေ့ကျင့်ခန်း ၇: ဆင်ခြင်တွေးခေါ်မှု မော်ဒယ်တစ်ခုကို နှိုင်းယှဉ်ခြင်း

သင့်စက်တွင် ရရှိနိုင်သော ဒုတိယ chat-model alias တစ်ခုကို စမ်းကြည့်ပါ။ ကတ်တလောက်တွင် `phi-4-mini-reasoning` ကို သင့်ဟာ့ဒ်ဝဲအတွက် ရရှိနိုင်ပါက တူညီသော သင်္ချာမေးခွန်းကို အသုံးပြုပြီး အခြားရနိုင်သည့် chat model တစ်ခုနှင့် နှိုင်းယှဉ်ပါ။ Microsoft ၏ [မော်ဒယ်အချက်အလက်စာမျက်နှာ](https://huggingface.co/microsoft/Phi-4-mini-reasoning) တွင် သင်္ချာဆိုင်ရာ ဆင်ခြင်တွေးခေါ်မှုအပေါ် အာရုံစိုက်ထားကြောင်း ဖော်ပြထားသည်။

ဥပမာ၊ `foundry model list`ရှိ alias များကို စစ်ဆေးပြီးနောက် အောက်ပါတို့ကို သီးခြားစီ လုပ်ဆောင်ပါ။

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**မျှော်မှန်းရလဒ်:** အဖြေများကို 391 နှင့် နှိုင်းယှဉ်ပြီး တုံ့ပြန်ချိန်နှင့် ထုတ်ပေးသည့်စာသားအရှည်ကို လေ့လာပါ။ မော်ဒယ်များသည် မတူညီသော သို့မဟုတ် မမှန်ကန်သော အဖြေများကို ပေးနိုင်သည်။ ဆင်ခြင်တွေးခေါ်မှု မော်ဒယ်တစ်ခုတွင် မော်ဒယ်အလိုက် သီးသန့် marker များ ပါဝင်နိုင်သည်။ မော်ဒယ်အားလုံးက ဆင်ခြင်တွေးခေါ်မှုကို ဖော်ပြသည် သို့မဟုတ် တူညီသော tag များကို အသုံးပြုသည်ဟု မယူဆပါနှင့်။ ဆင်ခြင်တွေးခေါ်မှု alias မရရှိပါက ရရှိနိုင်သော chat model နှစ်ခုကိုသာ နှိုင်းယှဉ်ပါ။

မော်ဒယ်ကို ရှာမတွေ့ပါက သို့မဟုတ် တင်၍မရပါက ကတ်တလောက်ကို ထပ်မံစာရင်းပြုစုပြီး ကိုက်ညီသည့် မူကွဲတစ်ခုကို စမ်းကြည့်ပါ။ [CLI ကိုးကားစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) နှင့် သင့်ထည့်သွင်းထားသော ဗားရှင်းအတွက် SDK ကိုးကားစာတမ်းတို့ကို စစ်ဆေးပြီးမှ ဟာ့ဒ်ဝဲဆက်တင်များကို ပြောင်းလဲပါ။

---

## အဓိက သင်ခန်းစာများ

| အယူအဆ | သင်ယူခဲ့သည့်အရာ |
|---------|------------------|
| ကတ်တလောက်နှင့် cache | ရရှိနိုင်သော မော်ဒယ်များနှင့် ဒေါင်းလုဒ်လုပ်ထားသော မော်ဒယ်များသည် စာရင်းမတူပါ။ |
| ဘဝစက်ဝန်း | ရှာဖွေပါ → ဒေါင်းလုဒ်လုပ်ပါ → တင်ပါ → အသုံးပြုပါ → ဖြုတ်ချပါ။ |
| Alias များ | အတိုကောက်အမည်များက သင့်လျော်ပြီး ရရှိနိုင်သော ဟာ့ဒ်ဝဲမူကွဲကို ရွေးချယ်ရန် ကူညီပေးသည်။ |
| မူရင်းပုံစံနှင့် REST | လုပ်ငန်းစဉ်အတွင်း တိုက်ရိုက် inference လုပ်ရန် ဝဘ်ဝန်ဆောင်မှု မလိုအပ်ပါ။ OpenAI နှင့် ကိုက်ညီသည့် client များသည် ရွေးချယ်နိုင်သော ဒေသတွင်း endpoint ကို အသုံးပြုသည်။ |
| ဗားရှင်းများ | SDK မျိုးဆက်များတွင် API မတူညီကြသည်။ ထည့်သွင်းထားသော package ဗားရှင်းနှင့် ကိုက်ညီသည့် ဥပမာများကို အသုံးပြုပါ။ |

## အရင်းအမြစ်များ

- [လက်ရှိ SDK ကိုးကားစာတမ်း](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK ရွှေ့ပြောင်းခြင်းလမ်းညွှန်](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Inference SDK ပေါင်းစည်းအသုံးပြုမှု](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [မူရင်း chat completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## နောက်တစ်ဆင့်

ဆက်လက်၍ [အပိုင်း ၃: SDK ကို OpenAI နှင့် အသုံးပြုခြင်း](part3-sdk-and-apis.md) OpenAI client ကို ဒေသတွင်းမော်ဒယ်နှင့် ချိတ်ဆက်ရန်။

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ပြောကြားချက်**
ဤစာတမ်းကို AI ဘာသာပြန်ဝန်ဆောင်မှု [Co-op Translator](https://github.com/Azure/co-op-translator) အသုံးပြု၍ ဘာသာပြန်ထားပါသည်။ ကျွန်ုပ်တို့သည် တိကျမှန်ကန်မှုအတွက် ကြိုးပမ်းနေသော်လည်း၊ စက်ကိရိယာဘာသာပြန်ခြင်းများတွင် အမှားများ သို့မဟုတ် မှားယွင်းချက်များ ပါဝင်နိုင်ကြောင်း သတိပြုပါရန် လိုအပ်ပါသည်။ မူလစာတမ်းကို မူရင်းဘာသာဖြင့်သာ ယုံကြည်စိတ်ချရသော အချက်အလက်အဖြစ် သတ်မှတ်သင့်သည်။ အရေးကြီးသည့် သတင်းအချက်အလက်များအတွက် ပရော်ဖက်ရှင်နယ် လူသားဘာသာပြန်သူဝန်ဆောင်မှုကို အကြံပြုပါသည်။ ဤဘာသာပြန်ချက်ကို အသုံးပြုခြင်းမှ ဖြစ်ပေါ်လာသော နားလည်မှုကွာခြားမှုများ သို့မဟုတ် မမှန်ကန်သော အသုံးပြုမှုများအတွက် ကျွန်ုပ်တို့ တာဝန်မခံပါ။
<!-- CO-OP TRANSLATOR DISCLAIMER END -->