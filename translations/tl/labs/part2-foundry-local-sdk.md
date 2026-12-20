![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 2: Masusing Pag-aaral sa Foundry Local SDK

> **Layunin:** Gamitin ang Foundry Local SDK para tumuklas at mamahala ng mga lokal na modelo, at alamin kung kailan gagamit ng lokal na web service.

## Pangkalahatang-ideya

Sa Bahagi 1, ginamit mo ang command-line interface ng Foundry Local (CLI) para tuklasin ang mga modelo. Ngayon, magagawa mo rin ang mga iyon mula sa isang application gamit ang software development kit (SDK). Isipin ang SDK bilang bahagi ng application mo na naghahanda ng modelo; magagamit ito ng chat code mo para sagutin ang mga tanong.

Susuriin mo ang lifecycle ng modelo sa Python, JavaScript, o C#. Pumili ng isang wika at gawin ang mga pagsasanay sa sarili mong bilis. Ang [kasalukuyang sanggunian sa SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ang opisyal na sanggunian para sa kumpletong API.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng lab na ito, magagawa mong:

- Ipaliwanag ang pagkakaiba ng CLI at SDK.
- Mag-initialize ng manager at maghanap ng mga modelo sa katalogo nito.
- Ilarawan ang pagkakaiba ng pag-download, pag-load, at pag-unload ng modelo.
- Ipaliwanag ang mga alias, variant ng hardware, at execution provider.
- Pumili sa pagitan ng native inference at ng opsyonal na lokal na web service.

---

## Mga Kinakailangan

Kumpletuhin ang [Bahagi 1](part1-getting-started.md). Para sa mga halimbawa sa workshop, gamitin ang Python 3.11–3.14, Node.js 22 o mas bago, o ang .NET 10 SDK. Isinasaalang-alang din ng saklaw ng bersyon ng Python ang dependency na Agent Framework na gagamitin sa mga susunod na pagsasanay.

Kapaki-pakinabang ang CLI sa pagtuklas sa katalogo, pero hindi kailangan ng kasalukuyang SDK ang CLI sa end-user device ng isang application. Kailangan mo ng internet access para sa paunang pag-download ng package, modelo, at posibleng execution provider.

> **Tandaan:** Ang C# project ay naka-target sa .NET 10, isang release na may pangmatagalang suporta. Natapos ang suporta sa .NET 9 noong 10 Nobyembre 2026; tingnan ang [lifecycle ng .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Konsepto: SDK at CLI

Namamahala ng mga lokal na modelo ang dalawang tool, pero magkaiba ang mga pangangailangan nila. Gamitin ang CLI nang interactive; gamitin ang SDK kapag kailangang mamahala ng mga modelo ang mismong programa mo.

| Gawain | CLI | SDK |
|------|-----|-----|
| Tumuklas ng mga modelo | `foundry model list` | Tingnan ang katalogo ng manager |
| Mag-download ng modelo | `foundry model download <alias>` | Mag-download gamit ang isang model object |
| Siyasatin ang server | `foundry server status` | Simulan ang opsyonal na web service at basahin ang mga URL nito |
| Magpatakbo ng inference | Mga command ng CLI | Native inference na tumatakbo sa proseso o lokal na endpoint na tugma sa OpenAI |

Inihahanda ng **control plane** ang modelo: tinutuklas, dina-download, nilo-load, at inaalis nito ang pagkakakarga rito. Pinangangasiwaan naman ng **data plane** ang inference: pagpapadala ng prompt at pagtanggap ng nabuong sagot. Hindi kailangan ng HTTP server para sa native inference; gumagamit naman ng opsyonal na lokal na web service ang panlabas na inference SDK.

---

## Mga Pagsasanay sa Lab

### Pagsasanay 1: I-install ang SDK

Gamitin ang dependency file ng proyekto ng workshop sa halip na pagsamahin ang code mula sa magkakaibang henerasyon ng SDK. Tingnan ang mga file sa checkout mo para malaman ang aktuwal na naka-install na mga bersyon.

<details>
<summary><h3>🐍 Python</h3></summary>

Mula sa root ng repository, gumawa ng virtual environment at i-activate ito:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sa macOS o Linux, gamitin ang:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Ang kasalukuyang package ay `foundry-local-sdk`, at ini-import ito bilang `foundry_local_sdk`. Para naman sa legacy SDK ang dating pag-import at constructor bootstrap; tingnan ang `foundry_local` pag-import at constructor bootstrap ay para sa legacy SDK; tingnan ang [gabay sa paglipat](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Ang `package.json` workshop ay nagtatakda ng `foundry-local-sdk` 2.5.0. Nasa [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)ang source ng JavaScript v2; inilalarawan naman ng mas lumang `sdk/js` directory ang legacy implementation. Huwag paghaluin ang mga halimbawa mula sa magkakaibang pangunahing bersyon ng package.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Para sa bagong proyekto, ginagamit ng [kasalukuyang sanggunian sa SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ang `Microsoft.AI.Foundry.Local`Mahalaga ang mga setting ng proyekto para sa partikular na platform, runtime identifier, at opsyonal na dependency ng GPU sa Linux: sundin ang sangguniang ito at ang [opisyal na proyekto ng web server](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), sa halip na kumopya ng lumang saklaw ng WinML package. Inililista ng [pahina ng NuGet package](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) ang mga nailathalang bersyon.

> **Tandaan:** Maaaring .NET 9 ang target ng configuration ng proyekto sa opisyal na sample. Suriin ang target nito at iangkop ito sa sinusuportahang framework bago gamitin bilang bagong proyekto; tiyakin sa platform mo na gumagana ang resulta.

</details>

### Pagsasanay 2: Siyasatin ang Katalogo

Inililista ng **katalogo** ang mga modelong available sa SDK; hindi ibig sabihin nito na na-download na ang bawat modelo. Magsimula sa maikling quickstart para sa wika mo sa [kasalukuyang sanggunian sa SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Gumagawa ito ng manager at naglilista ng mga modelo nang hindi naglo-load ng anuman.

| Wika | Pag-initialize at katalogo |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, pagkatapos `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, pagkatapos `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, pagkatapos `FoundryLocalManager.Instance.GetCatalogAsync()` at `ListModelsAsync()` |

Bahagi ng kasalukuyang Python API ang singleton access sa Python. Sa JavaScript 2.5.0, gamitin ang manager na ibinabalik ng `create()` at i-dispose ito kapag tapos na.

<details>
<summary><h3>🐍 Python</h3></summary>

I-save ang halimbawang ito bilang `inspect_catalog.py` sa `python`, pagkatapos ay patakbuhin ang `python inspect_catalog.py` mula sa direktoryong iyon:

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

**Inaasahang resulta:** Lalabas ang bilang at hanggang sampung alias. Walang modelong nada-download sa pamamagitan ng paglilista. Isinasara ang manager kahit pumalya ang paglilista.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Subukan ang kumpletong halimbawang ito sa JavaScript 2.5.0 pagkatapos i-install ang mga dependency ng workshop. I-save ito bilang `inspect-catalog.mjs` sa `javascript`, pagkatapos ay patakbuhin ang `node inspect-catalog.mjs`:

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

**Inaasahang resulta:** Makikita mo ang bilang ng mga alias, ang napiling ID, at ang mga ID at available na metadata ng mga variant ng alias na iyon. Nag-iiba ang bilang at mga field depende sa device at katalogo. Kung wala ang alias na iyon, pumili ng isa mula sa `foundry model list`. Hindi nada-download ang modelo sa pamamagitan ng pagsisiyasat sa katalogo. Sinusunod ng halimbawang ito ang [API ng mga modelo sa JavaScript na nakaayon sa bersyon](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) at ang [mga uri ng metadata](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Sa [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), ilagay ang sumusunod kaagad pagkatapos ng `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Patakbuhin ang `dotnet run chat` mula sa `csharp`. **Inaasahang resulta:** Lalabas ang bilang at hanggang sampung alias bago magpatuloy ang sample sa pag-download at pag-load ng napiling modelo. Karagdagan ito sa kasalukuyang method, hindi isang standalone na programa.

</details>

Para siyasatin ang metadata sa iba't ibang track, gamitin ang `foundry model info phi-3.5-mini` at `foundry model list --variants` nang hindi umaasa sa mga field mula sa lumang `FoundryModelInfo` API.

### Pagsasanay 3: Mag-download, Mag-load, at Mag-unload

Ngayon, sundan ang proseso ng modelo. Ang **cache** ay imbakan sa disk; inililipat ng pag-load ang napiling modelo sa runtime para sa inference. Inaalis ng pag-unload ang modelo sa memorya pero hindi nito binubura ang na-download na kopya sa cache.

1. Pumili ng alias mula sa `foundry model list` o sa katalogo ng SDK. Ang **alias** ay maikling pangalan gaya ng `phi-4-mini`, `phi-3.5-mini`, o `qwen2.5-0.5b`.
2. Kunin ang model object gamit ang `manager.catalog.get_model(alias)` sa Python, `await manager.catalog.getModel(alias)` sa JavaScript, o `await catalog.GetModelAsync(alias)` sa C#.
3. Tiyaking matagumpay ang paghahanap. I-download ang modelo kung kinakailangan, pagkatapos ay i-load ito. Pagkatapos gamitin, i-unload ito at linisin ang mga resource.

Para sa kumpletong halimbawa ng chat, basahin ang katugmang sample ng workshop: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), o [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Gagabayan ka ng Bahagi 3 sa pagpapatakbo nito. Ginagamit ng mga Python at JavaScript sample ang `finally` para sa paglilinis; nag-a-unload ang C# sample sa normal na daloy nito, kaya magdagdag ng ligtas na paglilinis kapag iniangkop mo ito para makahawak ng mga error.

| Hakbang | Python | JavaScript | C# |
|------|--------|------------|----|
| I-download | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| I-load | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| I-unload | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Mga indibidwal na operasyon ang mga ito sa modelong nakuha mo sa hakbang 2, hindi mga standalone na programa. Nananatili sa cache ang na-download na kopya pagkatapos itong i-unload, kaya magagamit ito muli sa susunod na pagtakbo.

Subukan muna ang buong lifecycle gamit ang CLI; palitan ang alias kung hindi ito available:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Inaasahang resulta:** Nananatiling nakalista ang naka-cache na modelo pagkatapos itong i-unload. Maaaring matagalan ang unang pag-download. Pinamamahalaan ng mga command na ito ang daemon ng CLI; ang mga SDK application naman ang namamahala sa sarili nilang runtime sa loob ng proseso at maaaring iba ang configuration o lokasyon ng cache. Huwag ipagpalagay na magkapareho ang listahan ng mga naka-load na modelo ng daemon at ng SDK application. Tingnan ang [sanggunian sa CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Para makita ang lifecycle mula sa SDK, gamitin ang kumpletong halimbawa sa JavaScript sa Pagsasanay 5 sa ibaba. Sinusuri nito ang mga naka-cache at naka-load na modelo sa pamamagitan ng sarili nitong manager bago at pagkatapos ng operasyon.

> **Tip:** Maaaring tumagal nang ilang minuto at mangailangan ng malaking espasyo sa disk ang unang pag-download. Maaaring magbago ang availability, laki ng modelo, at katugmang hardware, kaya tingnan ang kasalukuyang katalogo sa halip na umasa sa nakapirming listahan. Inilalarawan ng [proyektong upstream](https://github.com/microsoft/Foundry-Local) ang mga pamilya ng modelo, kabilang ang GPT-OSS, Qwen, DeepSeek, Mistral, at Phi; hindi available ang bawat modelo o variant sa lahat ng device.

### Pagsasanay 4: Unawain ang mga Variant at Hardware

Ang **variant** ay modelong inihanda para sa partikular na runtime o device. Iniuugnay ng **execution provider** ((EP)) ang inference sa hardware gaya ng CPU, GPU, o NPU. Hinahayaan ng alias ang SDK na pumili ng angkop na available na variant; hindi nito ginagarantiyang gagamit ito ng partikular na device o magbibigay ng pinakamahusay na performance sa bawat configuration.

Patakbuhin ang `foundry model list --variants` at `foundry model info <alias>` para siyasatin ang mga available na pagpipilian. Para sa metadata at mga paraan ng pagpili na partikular sa SDK, sumangguni sa dokumentasyon para sa naka-install na bersyon.

Makakatulong ang metadata para paghambingin ang gawain, laki, lisensya, at mga available na variant ng modelo bago ito i-download. Suriin ang mga detalyeng ito sa kasalukuyang katalogo; hindi nangangahulugang angkop sa speech transcription o pagtawag ng tool ang modelong angkop sa chat.

Kasama sa kasalukuyang [gabay sa integrasyon ng inference](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) ang pagpaparehistro ng execution provider sa mga halimbawa nito. Nagkakaiba ang suporta at pag-setup ng hardware ayon sa platform at bersyon ng package. Huwag ipagpalagay na kailangan ang hiwalay na WinML package o naroon ang partikular na NPU provider: tingnan ang opisyal na configuration ng proyekto at ang mga provider na available sa device mo.

### Pagsasanay 5: Native Inference o Lokal na HTTP?

Tumatakbo ang native inference sa proseso ng application. Magandang panimula ito kapag ang application lang na iyon ang nangangailangan ng modelo. Nagbibigay ang [gabay sa native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ng kumpletong kasalukuyang halimbawa para sa bawat wika.

Nagbibigay ang lokal na web service ng REST endpoint na tugma sa OpenAI. Gamitin ito kapag kailangang tumawag sa modelo ang isang OpenAI SDK o ibang HTTP client. Simulan ang service bago basahin ang nakatalagang URL nito, at idagdag ang `/v1` para sa OpenAI client gaya ng ipinakita sa Bahagi 3. Iniiwasan ng port na itinalaga nang dynamic ang pag-aakalang walang gumagamit sa nakapirming port.

> **Tandaan:** Gumagamit ang JavaScript SDK 2.5.0 ng `ChatSession` para sa native na halimbawang nasa ibaba. Hindi na ginagamit ang mas lumang direktang `ChatClient` at iba ang format ng tugon nito. Tingnan ang [gabay sa native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Subukan nang magkasama ang native streaming at pagsisiyasat sa lifecycle ng SDK. I-save ang kumpletong halimbawang ito sa JavaScript 2.5.0 bilang `native-lifecycle.mjs` sa `javascript` at patakbuhin ang `node native-lifecycle.mjs`:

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

**Inaasahang resulta:** Dumarating nang paisa-isa ang mga tipak ng teksto. Pagkatapos mag-unload, hindi na lumalabas ang modelo bilang naka-load sa manager na ito, pero nananatili ito sa cache. Maaaring lumabas din sa mga listahan ang ibang mga modelo. Hindi sinisimulan ng halimbawang ito ang web service. Kung kailangan ng device mo ng karagdagang pag-setup ng execution provider, sumangguni sa [opisyal na gabay sa integrasyon](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Pag-troubleshoot:** Maaaring mangailangan ng malaking memory ang native generation para sa context cache ng modelo. Kung mabigo ang paglalaan ng memory, isara ang iba pang mga application na maraming ginagamit na memory o sumubok ng mas maliit na modelo, gaya ng `qwen2.5-0.5b`, sa pamamagitan ng pagpapalit ng alias. Nag-iiba ang mga resulta at kinakailangang memory depende sa modelo at device.

Maaaring sundan ng mga nag-aaral ng Python at C# ang kumpletong mga halimbawa sa [gabay sa native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), pagkatapos ay ihambing ang mga resulta sa HTTP sample nila sa Part 3.

### Ehersisyo 6: Suriin ang mga Bersyon ng Modelo at mga Update sa Catalog

Nagbabago sa paglipas ng panahon ang catalog ng mga modelong magagamit. Sa ehersisyo sa catalog ng JavaScript 2.5.0, idagdag ang sumusunod pagkatapos makuha ang `model` upang ihambing ang napiling variant sa pinakabagong katugmang bersyon sa catalog:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Inaasahang resulta:** Maaaring magkapareho o magkaiba ang mga ID. Sinusuri nito ang metadata ng catalog ng SDK; hindi nito pinipilit ang pag-refresh, pag-download, pag-load, o pag-upgrade ng modelo. Suriin ang variant, laki, lisensya, at pagiging tugma sa hardware bago pumili ng ibang bersyon. Nakadokumento ang method sa [source ng naka-bersyong catalog](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Ang lumang Python `refresh_catalog()`, `is_model_upgradeable()`, at `upgrade_model()` mga halimbawa ay para sa legacy API. Tingnan ang [kasalukuyang sanggunian](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) at gabay sa paglilipat ng bersyon bago subukang magsagawa ng tahasang pag-refresh o pag-upgrade; hindi sinasabi ng lab na may katumbas na pampublikong operasyon kung walang napatunayang API.

### Ehersisyo 7: Ihambing ang isang Reasoning Model

Subukan ang pangalawang alias ng chat model na magagamit sa device mo. Kung nag-aalok ang catalog ng `phi-4-mini-reasoning` para sa hardware mo, ihambing ito sa isa pang magagamit na chat model gamit ang parehong tanong sa matematika. Inilalarawan sa [model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ng Microsoft ang pagtutuon nito sa mathematical reasoning.

Halimbawa, pagkatapos tingnan ang mga alias sa `foundry model list`, patakbuhin nang hiwalay ang sumusunod:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Inaasahang resulta:** Ihambing ang mga sagot sa 391 at tingnan ang tagal ng pagtugon at haba ng output. Maaaring magkaiba o mali ang mga sagot ng mga modelo. Maaaring may mga marker na partikular sa modelo ang isang reasoning model; huwag ipagpalagay na lahat ng modelo ay nagpapakita ng reasoning o gumagamit ng magkaparehong tag. Kung hindi available ang reasoning alias, ihambing na lang ang dalawang magagamit na chat model.

Kung hindi makita o hindi ma-load ang isang modelo, ilista muli ang catalog at sumubok ng katugmang variant. Tingnan ang [sanggunian ng CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) at ang sanggunian ng SDK para sa naka-install mong bersyon bago baguhin ang mga setting ng hardware.

---

## Mahahalagang Punto

| Konsepto | Mga Natutuhan Mo |
|---------|------------------|
| Catalog at cache | Magkaiba ang listahan ng mga modelong magagamit at ng mga na-download na modelo. |
| Lifecycle | Tuklasin → i-download → i-load → gamitin → i-unload. |
| Mga Alias | Nakakatulong ang maiikling pangalan sa pagpili ng angkop na variant para sa magagamit na hardware. |
| Native at REST | Hindi nangangailangan ng web service ang inference na tumatakbo sa proseso; gumagamit ang mga client na tugma sa OpenAI ng opsyonal na lokal na endpoint. |
| Mga Bersyon | Magkakaiba ang mga API sa bawat henerasyon ng SDK; gumamit ng mga halimbawang akma sa naka-install mong package. |

## Mga Mapagkukunan

- [Kasalukuyang sanggunian ng SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Gabay sa paglilipat ng bersyon ng SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrasyon ng Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Mga native na pagkumpleto ng chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Mga Susunod na Hakbang

Magpatuloy sa [Part 3: Paggamit ng SDK sa OpenAI](part3-sdk-and-apis.md) para ikonekta ang isang OpenAI client sa isang lokal na modelo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->