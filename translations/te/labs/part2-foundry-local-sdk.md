![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# భాగం 2: Foundry Local SDK లోతైన పరిశీలన

> **లక్ష్యం:** Foundry Local SDKను ఉపయోగించి స్థానిక మోడళ్లను కనుగొని నిర్వహించడం, అలాగే స్థానిక వెబ్ సేవను ఎప్పుడు ఉపయోగించాలో అర్థం చేసుకోవడం.

## సారాంశం

భాగం 1లో మీరు Foundry Local కమాండ్-లైన్ ఇంటర్‌ఫేస్‌ను ఉపయోగించి (CLI) తో మోడళ్లను అన్వేషించారు. ఇప్పుడు సాఫ్ట్‌వేర్ డెవలప్‌మెంట్ కిట్‌ను ఉపయోగించి అప్లికేషన్ నుంచే అదే పనిని చేయవచ్చు (SDK). మీ అప్లికేషన్‌లో మోడల్‌ను సిద్ధం చేసే భాగంగా SDKను భావించండి; ఆ తర్వాత మీ చాట్ కోడ్ దాన్ని ఉపయోగించి ప్రశ్నలకు సమాధానాలు ఇవ్వగలదు.

మీరు Python, JavaScript లేదా Cలో మోడల్ జీవితచక్రాన్ని అన్వేషిస్తారు#. ఒక భాషను ఎంచుకుని, మీకు అనువైన వేగంతో వ్యాయామాలను చేయండి. పూర్తి APIకి అధికారిక ఆధారం [ప్రస్తుత SDK రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .

## నేర్చుకునే లక్ష్యాలు

ఈ ప్రయోగశాల ముగిసేసరికి మీరు చేయగలిగేవి:

- CLIకి, SDKకి మధ్య తేడాను వివరించడం.
- మేనేజర్‌ను ప్రారంభించి, దాని కేటలాగ్‌లో మోడళ్లను కనుగొనడం.
- మోడల్‌ను డౌన్‌లోడ్ చేయడం, లోడ్ చేయడం, అన్‌లోడ్ చేయడం మధ్య తేడాను వివరించడం.
- అలియాస్‌లు, హార్డ్‌వేర్ వేరియంట్లు, ఎగ్జిక్యూషన్ ప్రొవైడర్లను వివరించడం.
- నేటివ్ ఇన్‌ఫరెన్స్, ఐచ్ఛిక స్థానిక వెబ్ సేవ—వీటిలో దేనిని ఎంచుకోవాలో నిర్ణయించడం.

---

## ముందస్తు అవసరాలు

పూర్తి చేయండి [భాగం 1](part1-getting-started.md). వర్క్‌షాప్ ఉదాహరణల కోసం Python 3.11–3.14, Node.js 22 లేదా తదుపరి వెర్షన్, లేదా .NET 10 SDKను ఉపయోగించండి. తదుపరి వ్యాయామాల్లో ఉపయోగించే Agent Framework డిపెండెన్సీని కూడా Python వెర్షన్ పరిధి పరిగణనలోకి తీసుకుంటుంది.

కేటలాగ్‌ను అన్వేషించడానికి CLI ఉపయోగకరంగా ఉంటుంది; అయితే ప్రస్తుత SDKకి అప్లికేషన్‌ను ఉపయోగించే తుది వినియోగదారుడి పరికరంలో CLI అవసరం లేదు. మొదటిసారి ప్యాకేజీలు, మోడళ్లు, అవసరమైతే ఎగ్జిక్యూషన్ ప్రొవైడర్లను డౌన్‌లోడ్ చేయడానికి ఇంటర్నెట్ యాక్సెస్ అవసరం.

> **గమనిక:** వర్క్‌షాప్ C# ప్రాజెక్ట్ .NET 10ను లక్ష్యంగా చేసుకుంది; ఇది దీర్ఘకాలిక మద్దతు విడుదల. .NET 9కు మద్దతు 2026 నవంబర్ 10న ముగిసింది; చూడండి [.NET జీవితచక్రం](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## భావన: SDK మరియు CLI

రెండు సాధనాలూ స్థానిక మోడళ్లను నిర్వహిస్తాయి, కానీ వాటి అవసరాలు వేర్వేరు. పరస్పర చర్యల కోసం CLIని ఉపయోగించండి; మీ ప్రోగ్రామ్ మోడళ్లను స్వయంగా నిర్వహించాల్సినప్పుడు SDKని ఉపయోగించండి.

| పని | CLI | SDK |
|------|-----|-----|
| మోడళ్లను కనుగొనడం | `foundry model list` | మేనేజర్ కేటలాగ్‌ను బ్రౌజ్ చేయడం |
| మోడల్‌ను డౌన్‌లోడ్ చేయడం | `foundry model download <alias>` | మోడల్ ఆబ్జెక్ట్ ద్వారా డౌన్‌లోడ్ చేయడం |
| సర్వర్‌ను పరిశీలించడం | `foundry server status` | ఐచ్ఛిక వెబ్ సేవను ప్రారంభించి దాని URLలను చదవడం |
| ఇన్‌ఫరెన్స్ అమలు చేయడం | CLI కమాండ్‌లు | ప్రాసెస్‌లోనే నేటివ్ ఇన్‌ఫరెన్స్ లేదా OpenAI-అనుకూల స్థానిక ఎండ్‌పాయింట్ |

మోడల్‌ను సిద్ధం చేసేది **కంట్రోల్ ప్లేన్** : ఇది మోడల్‌ను కనుగొంటుంది, డౌన్‌లోడ్ చేస్తుంది, లోడ్ చేస్తుంది, అన్‌లోడ్ చేస్తుంది. ఇన్‌ఫరెన్స్‌ను నిర్వహించేది **డేటా ప్లేన్** : ప్రాంప్ట్ పంపడం, రూపొందించిన ప్రతిస్పందనను స్వీకరించడం. నేటివ్ ఇన్‌ఫరెన్స్‌కు HTTP సర్వర్ అవసరం లేదు; బాహ్య ఇన్‌ఫరెన్స్ SDK ఐచ్ఛిక స్థానిక వెబ్ సేవను ఉపయోగిస్తుంది.

---

## ప్రయోగశాల వ్యాయామాలు

### వ్యాయామం 1: SDKను ఇన్‌స్టాల్ చేయండి

వేర్వేరు SDK తరాల కోడ్‌ను కలపకుండా, వర్క్‌షాప్ ప్రాజెక్ట్ డిపెండెన్సీ ఫైల్‌ను ఉపయోగించండి. ఇన్‌స్టాల్ చేసిన వెర్షన్‌లను తెలుసుకోవడానికి మీ చెక్‌అవుట్‌లోని ఫైళ్లను పరిశీలించండి.

<details>
<summary><h3>🐍 Python</h3></summary>

రిపోజిటరీ రూట్ నుంచి వర్చువల్ ఎన్విరాన్‌మెంట్‌ను సృష్టించి సక్రియం చేయండి:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS లేదా Linuxలో, దీన్ని ఉపయోగించండి:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

ప్రస్తుత ప్యాకేజీ `foundry-local-sdk`గా దిగుమతి అవుతుంది `foundry_local_sdk`. పాత `foundry_local` దిగుమతి, కన్‌స్ట్రక్టర్ బూట్‌స్ట్రాప్ పాత SDKకి చెందినవి; చూడండి [మైగ్రేషన్ గైడ్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

వర్క్‌షాప్‌లోని `package.json` వెర్షన్‌ను నిర్దేశిస్తుంది `foundry-local-sdk` 2.5.0. v2 JavaScript సోర్స్ ఇక్కడ ఉంది [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); పాత `sdk/js` డైరెక్టరీలో పాత ఇంప్లిమెంటేషన్ వివరాలు ఉన్నాయి. వేర్వేరు ప్రధాన ప్యాకేజీ వెర్షన్‌ల ఉదాహరణలను కలపవద్దు.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

కొత్త ప్రాజెక్ట్ కోసం [ప్రస్తుత SDK రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ఉపయోగిస్తుంది `Microsoft.AI.Foundry.Local`. ప్లాట్‌ఫారమ్‌కు ప్రత్యేకమైన ప్రాజెక్ట్ సెట్టింగ్‌లు, రన్‌టైమ్ ఐడెంటిఫయర్, ఐచ్ఛిక Linux GPU డిపెండెన్సీలు ముఖ్యమైనవి: ఆ రిఫరెన్స్‌ను, అలాగే [అధికారిక వెబ్-సర్వర్ ప్రాజెక్ట్](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)ను అనుసరించండి; పాత WinML ప్యాకేజీ పరిధిని కాపీ చేయవద్దు. వెర్షన్‌లను [NuGet ప్యాకేజీ పేజీ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) జాబితా చేస్తుంది.

> **గమనిక:** అధికారిక నమూనా ప్రాజెక్ట్ కాన్ఫిగరేషన్ కూడా .NET 9ను లక్ష్యంగా చేసుకుని ఉండవచ్చు. కొత్త ప్రాజెక్ట్‌గా ఉపయోగించే ముందు దాని టార్గెట్‌ను తనిఖీ చేసి, మద్దతు ఉన్న ఫ్రేమ్‌వర్క్‌కు అనుగుణంగా మార్చండి; మీ ప్లాట్‌ఫారమ్‌లో ఫలితాన్ని ధృవీకరించండి.

</details>

### వ్యాయామం 2: కేటలాగ్‌ను అన్వేషించండి

ఒక **కేటలాగ్** SDKకి అందుబాటులో ఉన్న మోడళ్లను జాబితా చేస్తుంది; అంటే ప్రతి మోడల్ డౌన్‌లోడ్ అయిందని కాదు. మీ భాషకు సంబంధించిన చిన్న క్విక్‌స్టార్ట్‌తో ప్రారంభించండి [ప్రస్తుత SDK రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)లో. ఇది మోడల్‌ను లోడ్ చేయకుండానే మేనేజర్‌ను సృష్టించి మోడళ్లను జాబితా చేస్తుంది.

| భాష | ప్రారంభించడం మరియు కేటలాగ్ |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`తర్వాత `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`తర్వాత `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`తర్వాత `FoundryLocalManager.Instance.GetCatalogAsync()` మరియు `ListModelsAsync()` |

Python సింగిల్‌టన్ యాక్సెస్ ప్రస్తుత Python APIలో భాగం. JavaScript 2.5.0లో, దీని ద్వారా అందిన మేనేజర్‌ను ఉపయోగించండి `create()` మరియు పని పూర్తయ్యాక దాన్ని డిస్పోజ్ చేయండి.

<details>
<summary><h3>🐍 Python</h3></summary>

ఈ ఉదాహరణను ఇలా సేవ్ చేయండి `inspect_catalog.py` లో `python`, ఆపై అమలు చేయండి `python inspect_catalog.py` ఆ డైరెక్టరీ నుంచి:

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

**ఆశించిన ఫలితం:** మొత్తం సంఖ్య, గరిష్ఠంగా పది అలియాస్‌లు కనిపిస్తాయి. ఈ జాబితా ద్వారా ఏ మోడల్ కూడా డౌన్‌లోడ్ కాదు. జాబితా చేయడంలో విఫలమైనా మేనేజర్ మూసివేయబడుతుంది.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

వర్క్‌షాప్ డిపెండెన్సీలను ఇన్‌స్టాల్ చేసిన తర్వాత, ఈ పూర్తి JavaScript 2.5.0 ఉదాహరణను ప్రయత్నించండి. దీన్ని ఇలా సేవ్ చేయండి `inspect-catalog.mjs` లో `javascript`, ఆపై అమలు చేయండి `node inspect-catalog.mjs`:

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

**ఆశించిన ఫలితం:** అలియాస్‌ల సంఖ్య, ఎంచుకున్న ID, అలాగే ఆ అలియాస్ వేరియంట్‌ల IDలు మరియు అందుబాటులో ఉన్న మెటాడేటా కనిపిస్తాయి. సంఖ్య, ఫీల్డ్‌లు పరికరం, కేటలాగ్‌ను బట్టి మారతాయి. ఆ అలియాస్ లేకపోతే, ఇక్కడి నుంచి మరొకదాన్ని ఎంచుకోండి `foundry model list`. కేటలాగ్‌ను పరిశీలించడం వల్ల మోడల్ డౌన్‌లోడ్ కాదు. ఈ ఉదాహరణ [వెర్షన్ చేయబడిన JavaScript మోడల్ API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) మరియు [మెటాడేటా రకాలు](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

లో [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), తర్వాత వెంటనే కింది భాగాన్ని చొప్పించండి `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

అమలు చేయండి `dotnet run chat` నుంచి `csharp`. **ఆశించిన ఫలితం:** నమూనా ఎంచుకున్న మోడల్‌ను డౌన్‌లోడ్ చేసి లోడ్ చేయడానికి ముందు మొత్తం సంఖ్య, గరిష్ఠంగా పది అలియాస్‌లు కనిపిస్తాయి. ఈ స్నిపెట్ ఇప్పటికే ఉన్న మెథడ్‌కు జోడించాల్సింది; ఇది స్వతంత్ర ప్రోగ్రామ్ కాదు.

</details>

ట్రాక్‌లలోని మెటాడేటాను పరిశీలించడానికి, ఉపయోగించండి `foundry model info phi-3.5-mini` మరియు `foundry model list --variants` పాత `FoundryModelInfo` APIలోని ఫీల్డ్‌లపై ఆధారపడకుండా.

### వ్యాయామం 3: డౌన్‌లోడ్ చేయడం, లోడ్ చేయడం, అన్‌లోడ్ చేయడం

ఇప్పుడు మోడల్ ప్రయాణాన్ని అనుసరించండి. ఒక **క్యాష్** అనేది డిస్క్‌లోని నిల్వ; లోడ్ చేయడం వల్ల ఎంచుకున్న మోడల్ ఇన్‌ఫరెన్స్ కోసం రన్‌టైమ్‌లోకి వస్తుంది. అన్‌లోడ్ చేయడం వల్ల అది మెమరీ నుంచి విడుదల అవుతుంది, కానీ క్యాష్‌లోని డౌన్‌లోడ్ తొలగిపోదు.

1. దీని నుంచి ఒక అలియాస్‌ను ఎంచుకోండి `foundry model list` లేదా SDK కేటలాగ్ నుంచి. ఒక **అలియాస్** అనేది ఇలాంటి సంక్షిప్త పేరు `phi-4-mini`, `phi-3.5-mini`లేదా `qwen2.5-0.5b`.
2. దీనితో మోడల్ ఆబ్జెక్ట్‌ను పొందండి `manager.catalog.get_model(alias)` Pythonలో, `await manager.catalog.getModel(alias)` JavaScriptలో, లేదా `await catalog.GetModelAsync(alias)` Cలో#.
3. అది విజయవంతంగా లభించిందో లేదో తనిఖీ చేయండి. అవసరమైతే డౌన్‌లోడ్ చేసి, ఆపై లోడ్ చేయండి. ఉపయోగించిన తర్వాత అన్‌లోడ్ చేసి, వనరులను శుభ్రపరచండి.

పూర్తి చాట్ ఉదాహరణ కోసం, సరిపోలే వర్క్‌షాప్ నమూనాను చదవండి: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)లేదా [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). దాన్ని అమలు చేయడం గురించి భాగం 3లో మార్గనిర్దేశం ఉంటుంది. Python, JavaScript నమూనాలు శుభ్రపరచడానికి `finally` ను ఉపయోగిస్తాయి; C# నమూనా సాధారణ మార్గంలో అన్‌లోడ్ చేస్తుంది, కాబట్టి దానికి అనుగుణంగా మార్చేటప్పుడు లోపాల సమయంలోనూ సురక్షితంగా శుభ్రపరిచే విధానాన్ని జోడించండి.

| దశ | Python | JavaScript | C# |
|------|--------|------------|----|
| డౌన్‌లోడ్ | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| లోడ్ | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| అన్‌లోడ్ | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ఇవి దశ 2లో మీరు పొందిన మోడల్‌పై చేసే విడివిడి ఆపరేషన్‌లు; స్వతంత్ర ప్రోగ్రామ్‌లు కావు. అన్‌లోడ్ చేసిన తర్వాత కూడా డౌన్‌లోడ్ చేసిన కాపీ క్యాష్‌లో ఉంటుంది, కాబట్టి తర్వాతి రన్‌లో దాన్ని మళ్లీ ఉపయోగించవచ్చు.

ముందుగా CLIతో పూర్తి జీవితచక్రాన్ని ప్రయత్నించండి; అందుబాటులో లేకపోతే అలియాస్‌ను మార్చండి:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**ఆశించిన ఫలితం:** అన్‌లోడ్ చేసిన తర్వాత కూడా క్యాష్‌లోని మోడల్ జాబితాలో ఉంటుంది. మొదటి డౌన్‌లోడ్‌కు సమయం పట్టవచ్చు. ఈ కమాండ్‌లు CLI డీమన్‌ను నిర్వహిస్తాయి; SDK అప్లికేషన్‌లు తమ స్వంత ఇన్-ప్రాసెస్ రన్‌టైమ్‌ను నిర్వహిస్తాయి, వాటి కాన్ఫిగరేషన్ లేదా క్యాష్ స్థానాలు భిన్నంగా ఉండవచ్చు. డీమన్‌లో లోడ్ చేసిన మోడళ్ల జాబితానే SDK అప్లికేషన్‌లో లోడ్ చేసిన మోడళ్ల జాబితా అని అనుకోకండి. చూడండి [CLI రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

అదే జీవితచక్రాన్ని SDKలో చూడటానికి, దిగువ వ్యాయామం 5లోని పూర్తి JavaScript ఉదాహరణను ఉపయోగించండి. ఆపరేషన్‌కు ముందు, తర్వాత తన స్వంత మేనేజర్ ద్వారా క్యాష్ చేసిన, లోడ్ చేసిన మోడళ్లను ఇది తనిఖీ చేస్తుంది.

> **చిట్కా:** మొదటి డౌన్‌లోడ్‌కు కొన్ని నిమిషాలు, గణనీయమైన డిస్క్ స్థలం పట్టవచ్చు. లభ్యత, మోడల్ పరిమాణం, అనుకూల హార్డ్‌వేర్ మారవచ్చు; కాబట్టి స్థిర జాబితాపై ఆధారపడకుండా తాజా కేటలాగ్‌ను తనిఖీ చేయండి. ఈ [అప్‌స్ట్రీమ్ ప్రాజెక్ట్](https://github.com/microsoft/Foundry-Local) GPT-OSS, Qwen, DeepSeek, Mistral, Phi వంటి మోడల్ కుటుంబాలను వివరిస్తుంది; ప్రతి పరికరంలో ప్రతి మోడల్ లేదా వేరియంట్ అందుబాటులో ఉండదు.

### వ్యాయామం 4: వేరియంట్‌లు, హార్డ్‌వేర్‌ను అర్థం చేసుకోండి

ఒక **వేరియంట్** అనేది నిర్దిష్ట రన్‌టైమ్ లేదా పరికరం కోసం సిద్ధం చేసిన మోడల్. ఒక **ఎగ్జిక్యూషన్ ప్రొవైడర్** (EP) ఇన్‌ఫరెన్స్‌ను CPU, GPU లేదా NPU వంటి హార్డ్‌వేర్‌కు అనుసంధానిస్తుంది. అందుబాటులో ఉన్న అనుకూల వేరియంట్‌ను SDK ఎంచుకునేలా అలియాస్ సహాయపడుతుంది; అయితే ప్రతి కాన్ఫిగరేషన్‌లో నిర్దిష్ట పరికరమే ఎంచుకోబడుతుందని లేదా అత్యుత్తమ పనితీరు వస్తుందని హామీ ఇవ్వదు.

అమలు చేయండి `foundry model list --variants` మరియు `foundry model info <alias>` అందుబాటులో ఉన్న ఎంపికలను పరిశీలించడానికి. SDK-నిర్దిష్ట మెటాడేటా, ఎంపిక పద్ధతుల కోసం ఇన్‌స్టాల్ చేసిన వెర్షన్‌కు సంబంధించిన రిఫరెన్స్‌ను చూడండి.

డౌన్‌లోడ్ చేయడానికి ముందు మోడల్ పని, పరిమాణం, లైసెన్స్, అందుబాటులో ఉన్న వేరియంట్‌లను పోల్చడానికి మెటాడేటా సహాయపడుతుంది. ఈ వివరాలను తాజా కేటలాగ్‌లో తనిఖీ చేయండి; చాట్‌కు సరిపోయే మోడల్ ప్రసంగ లిప్యంతరీకరణకు లేదా టూల్ కాలింగ్‌కు తప్పనిసరిగా సరిపోతుందని చెప్పలేం.

ప్రస్తుత [ఇన్‌ఫరెన్స్ ఇంటిగ్రేషన్ గైడ్](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) ఉదాహరణల్లో ఎగ్జిక్యూషన్ ప్రొవైడర్ నమోదు కూడా ఉంది. హార్డ్‌వేర్ మద్దతు, సెటప్ ప్లాట్‌ఫారమ్‌, ప్యాకేజీ వెర్షన్‌ను బట్టి మారుతాయి. ప్రత్యేక WinML ప్యాకేజీ ఉందని లేదా నిర్దిష్ట NPU ప్రొవైడర్ అందుబాటులో ఉందని అనుకోకండి: అధికారిక ప్రాజెక్ట్ కాన్ఫిగరేషన్, మీ పరికరంలో అందుబాటులో ఉన్న ప్రొవైడర్లను తనిఖీ చేయండి.

### వ్యాయామం 5: నేటివ్ ఇన్‌ఫరెన్స్ లేదా స్థానిక HTTP?

నేటివ్ ఇన్‌ఫరెన్స్ అప్లికేషన్ ప్రాసెస్‌లోనే నడుస్తుంది. మోడల్‌ను ఆ అప్లికేషన్ మాత్రమే ఉపయోగించాల్సినప్పుడు ఇది మంచి ప్రారంభ మార్గం. ప్రతి భాషకు పూర్తి, ప్రస్తుత ఉదాహరణలు [నేటివ్ చాట్ గైడ్](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) లో ఉన్నాయి.

స్థానిక వెబ్ సేవ OpenAI-అనుకూల REST ఎండ్‌పాయింట్‌ను అందిస్తుంది. OpenAI SDK లేదా మరొక HTTP క్లయింట్ మోడల్‌ను పిలవాల్సినప్పుడు దీన్ని ఉపయోగించండి. సేవకు కేటాయించిన URLను చదవడానికి ముందు దాన్ని ప్రారంభించండి; ఆపై భాగం 3లో చూపిన విధంగా OpenAI క్లయింట్ కోసం `/v1` ను జోడించండి. డైనమిక్‌గా కేటాయించే పోర్ట్, స్థిర పోర్ట్ ఖాళీగా ఉందని ముందే ఊహించకుండా చేస్తుంది.

> **గమనిక:** JavaScript SDK 2.5.0, దిగువ నేటివ్ ఉదాహరణ కోసం `ChatSession` ను ఉపయోగిస్తుంది. దాని పాత ప్రత్యక్ష `ChatClient` తొలగించబడినది; దాని ప్రతిస్పందన ఫార్మాట్ కూడా భిన్నంగా ఉంటుంది. చూడండి [నేటివ్ చాట్ గైడ్](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

నేటివ్ స్ట్రీమింగ్, SDK జీవితచక్ర పరిశీలనను కలిపి ప్రయత్నించండి. ఈ పూర్తి JavaScript 2.5.0 ఉదాహరణను ఇలా సేవ్ చేయండి `native-lifecycle.mjs` లో `javascript` మరియు అమలు చేయండి `node native-lifecycle.mjs`:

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

**ఆశించిన ఫలితం:** వచనం ముక్కలుగా వస్తుంది. అన్‌లోడ్ చేసిన తర్వాత ఈ మేనేజర్‌లో మోడల్ లోడ్ అయినట్లుగా కనిపించదు, కానీ క్యాష్‌లో మాత్రం ఉంటుంది. జాబితాల్లో ఇతర మోడళ్లు కూడా కనిపించవచ్చు. ఈ ఉదాహరణ వెబ్ సేవను ప్రారంభించదు. మీ పరికరానికి అదనపు ఎగ్జిక్యూషన్ ప్రొవైడర్ సెటప్ అవసరమైతే, చూడండి [అధికారిక ఇంటిగ్రేషన్ గైడ్](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **సమస్యల పరిష్కారం:** నేటివ్ జనరేషన్‌కు మోడల్ కాంటెక్స్ట్ క్యాష్ కోసం గణనీయమైన మెమరీ అవసరం కావచ్చు. కేటాయింపు విఫలమైతే, మెమరీని ఎక్కువగా ఉపయోగించే ఇతర అప్లికేషన్‌లను మూసివేయండి లేదా చిన్న మోడల్‌ను ప్రయత్నించండి, ఉదాహరణకు `qwen2.5-0.5b`, అలియాస్‌ను మార్చడం ద్వారా. ఫలితాలు, మెమరీ అవసరాలు మోడల్ మరియు పరికరాన్ని బట్టి మారుతాయి.

Python మరియు C# నేర్చుకునేవారు పూర్తి ఉదాహరణలను [నేటివ్ చాట్ గైడ్](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)లో అనుసరించి, ఫలితాలను తమ పార్ట్ 3 HTTP నమూనాతో పోల్చవచ్చు.

### వ్యాయామం 6: మోడల్ సంస్కరణలు మరియు కేటలాగ్ నవీకరణలను తనిఖీ చేయండి

అందుబాటులో ఉన్న మోడల్ కేటలాగ్ కాలక్రమేణా మారుతుంది. JavaScript 2.5.0 కేటలాగ్ వ్యాయామంలో, `model` ను పొందిన తర్వాత, ఎంచుకున్న వేరియంట్‌ను కేటలాగ్‌లోని తాజా సరిపోలే సంస్కరణతో పోల్చడానికి ఈ క్రింది కోడ్‌ను జోడించండి:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**ఆశించిన ఫలితం:** IDలు సరిపోవచ్చు లేదా వేరుగా ఉండవచ్చు. ఇది SDK కేటలాగ్ మెటాడేటాను తనిఖీ చేస్తుంది; రిఫ్రెష్ చేయడం, డౌన్‌లోడ్ చేయడం, లోడ్ చేయడం లేదా మోడల్‌ను అప్‌గ్రేడ్ చేయడం బలవంతం చేయదు. వేరే సంస్కరణను ఎంచుకునే ముందు వేరియంట్, పరిమాణం, లైసెన్స్ మరియు హార్డ్‌వేర్ అనుకూలతను పరిశీలించండి. ఈ మెథడ్ గురించి [సంస్కరణతో కూడిన కేటలాగ్ సోర్స్](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

పాత Python `refresh_catalog()`, `is_model_upgradeable()`, మరియు `upgrade_model()` ఉదాహరణలు పాత APIకి చెందినవి. స్పష్టమైన రిఫ్రెష్ లేదా అప్‌గ్రేడ్ చేయడానికి ప్రయత్నించే ముందు ఇన్‌స్టాల్ చేసిన సంస్కరణకు సంబంధించిన [ప్రస్తుత రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) మరియు మైగ్రేషన్ గైడ్‌ను చూడండి; ధృవీకరించిన API లేకుండా సమానమైన పబ్లిక్ ఆపరేషన్ ఉందని ఈ ల్యాబ్ చెప్పడం లేదు.

### వ్యాయామం 7: రీజనింగ్ మోడల్‌ను పోల్చండి

మీ పరికరంలో అందుబాటులో ఉన్న రెండవ చాట్-మోడల్ అలియాస్‌ను ప్రయత్నించండి. కేటలాగ్‌లో `phi-4-mini-reasoning` మీ హార్డ్‌వేర్‌కు ఉంటే, అదే గణిత ప్రశ్నను ఉపయోగించి దాన్ని అందుబాటులో ఉన్న మరో చాట్ మోడల్‌తో పోల్చండి. Microsoft యొక్క [మోడల్ కార్డ్](https://huggingface.co/microsoft/Phi-4-mini-reasoning) గణిత తర్కంపై దాని దృష్టిని వివరిస్తుంది.

ఉదాహరణకు, `foundry model list`లోని అలియాస్‌లను తనిఖీ చేసిన తర్వాత, ఈ క్రింది కోడ్‌ను విడిగా అమలు చేయండి:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**ఆశించిన ఫలితం:** సమాధానాలను 391తో పోల్చి, ప్రతిస్పందన సమయం మరియు అవుట్‌పుట్ పొడవును గమనించండి. మోడల్‌లు వేర్వేరు లేదా తప్పు సమాధానాలు ఇవ్వవచ్చు. రీజనింగ్ మోడల్‌లో మోడల్‌కు ప్రత్యేకమైన మార్కర్‌లు ఉండవచ్చు; అన్ని మోడల్‌లు రీజనింగ్‌ను చూపిస్తాయని లేదా ఒకే ట్యాగ్‌లను ఉపయోగిస్తాయని అనుకోకండి. రీజనింగ్ అలియాస్ అందుబాటులో లేకపోతే, బదులుగా అందుబాటులో ఉన్న రెండు చాట్ మోడల్‌లను పోల్చండి.

మోడల్ కనుగొనబడకపోతే లేదా లోడ్ కాకపోతే, కేటలాగ్‌ను మళ్లీ జాబితా చేసి, అనుకూల వేరియంట్‌ను ప్రయత్నించండి. హార్డ్‌వేర్ సెట్టింగ్‌లను మార్చే ముందు [CLI రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) మరియు ఇన్‌స్టాల్ చేసిన సంస్కరణకు సంబంధించిన SDK రిఫరెన్స్‌ను చూడండి.

---

## ముఖ్యాంశాలు

| భావన | మీరు నేర్చుకున్నది |
|---------|------------------|
| కేటలాగ్ మరియు క్యాష్ | అందుబాటులో ఉన్న మోడల్‌లు, డౌన్‌లోడ్ చేసిన మోడల్‌లు వేర్వేరు జాబితాలు. |
| లైఫ్‌సైకిల్ | కనుగొనండి → డౌన్‌లోడ్ చేయండి → లోడ్ చేయండి → ఉపయోగించండి → అన్‌లోడ్ చేయండి. |
| అలియాస్‌లు | సంక్షిప్త పేర్లు, అందుబాటులో ఉన్న అనుకూల హార్డ్‌వేర్ వేరియంట్‌ను ఎంచుకోవడంలో సహాయపడతాయి. |
| నేటివ్ మరియు REST | ప్రాసెస్‌లోనే జరిగే ఇన్‌ఫరెన్స్‌కు వెబ్ సర్వీస్ అవసరం లేదు; OpenAI-అనుకూల క్లయింట్‌లు ఐచ్ఛిక స్థానిక ఎండ్‌పాయింట్‌ను ఉపయోగిస్తాయి. |
| సంస్కరణలు | SDK తరాల మధ్య APIలు వేర్వేరుగా ఉంటాయి; మీరు ఇన్‌స్టాల్ చేసిన ప్యాకేజీకి సరిపోలే ఉదాహరణలను ఉపయోగించండి. |

## వనరులు

- [ప్రస్తుత SDK రిఫరెన్స్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK మైగ్రేషన్ గైడ్](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [ఇన్‌ఫరెన్స్ SDK ఇంటిగ్రేషన్](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [నేటివ్ చాట్ కంప్లీషన్‌లు](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## తదుపరి దశలు

కొనసాగించండి: [పార్ట్ 3: OpenAIతో SDKని ఉపయోగించడం](part3-sdk-and-apis.md) స్థానిక మోడల్‌కు OpenAI క్లయింట్‌ను కనెక్ట్ చేయడానికి.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->