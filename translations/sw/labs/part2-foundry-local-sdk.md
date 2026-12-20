![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 2: Uchambuzi wa Kina wa SDK ya Foundry Local

> **Lengo:** Tumia SDK ya Foundry Local kugundua na kudhibiti modeli za ndani, na uelewe wakati wa kutumia huduma ya wavuti ya ndani.

## Muhtasari

Katika Sehemu ya 1 ulitumia kiolesura cha mstari wa amri cha Foundry Local (CLI) kuchunguza modeli. Sasa unaweza kufanya kazi hiyo hiyo kutoka kwenye programu ukitumia kifurushi cha ukuzaji programu (SDK). Ichukulie SDK kama sehemu ya programu yako inayotayarisha modeli; kisha msimbo wako wa mazungumzo unaweza kuitumia kujibu maswali.

Utachunguza mzunguko wa maisha wa modeli kwa kutumia Python, JavaScript au C#. Chagua lugha moja na fanya mazoezi kwa kasi yako mwenyewe. [Rejeleo la sasa la SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ndilo rejeleo rasmi la API nzima.

## Malengo ya Kujifunza

Mwisho wa maabara hii utaweza:

- Kueleza tofauti kati ya CLI na SDK.
- Kuanzisha meneja na kupata modeli katika katalogi yake.
- Kueleza tofauti kati ya kupakua, kupakia na kushusha modeli.
- Kueleza majina bandia, matoleo ya maunzi na watoa huduma za utekelezaji.
- Kuchagua kati ya uelekezaji wa hitimisho wa ndani na huduma ya hiari ya wavuti ya ndani.

---

## Mahitaji ya Awali

Kamilisha [Sehemu ya 1](part1-getting-started.md). Kwa mifano ya warsha, tumia Python 3.11–3.14, Node.js 22 au toleo jipya zaidi, au SDK ya .NET 10. Wigo wa matoleo ya Python pia unazingatia utegemezi wa Agent Framework unaotumika katika mazoezi yajayo.

CLI ni muhimu kwa kuchunguza katalogi, lakini SDK ya sasa haihitaji CLI kwenye kifaa cha mtumiaji wa mwisho cha programu. Unahitaji ufikiaji wa intaneti ili kupakua vifurushi, modeli na, ikiwezekana, watoa huduma za utekelezaji kwa mara ya kwanza.

> **Dokezo:** Mradi wa warsha wa C# unalenga .NET 10, toleo lenye usaidizi wa muda mrefu. Usaidizi wa .NET 9 uliisha tarehe 10 Novemba 2026; tazama [mzunguko wa maisha wa .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Dhana: SDK na CLI

Zana zote mbili hudhibiti modeli za ndani, lakini zinakidhi mahitaji tofauti. Tumia CLI kwa maingiliano; tumia SDK wakati programu yako inahitaji kujidhibiti modeli.

| Kazi | CLI | SDK |
|------|-----|-----|
| Kugundua modeli | `foundry model list` | Kuvinjari katalogi ya meneja |
| Kupakua modeli | `foundry model download <alias>` | Kupakua kupitia kifaa cha modeli |
| Kukagua seva | `foundry server status` | Kuanzisha huduma ya hiari ya wavuti na kusoma URL zake |
| Kuendesha uelekezaji wa hitimisho | Amri za CLI | Uelekezaji wa hitimisho wa ndani ya mchakato, au kituo cha mwisho cha ndani kinachooana na OpenAI |

Eneo la **udhibiti** hutayarisha modeli: huitafuta, huipakua, huipakia na kuishusha. Eneo la **data** hushughulikia uelekezaji wa hitimisho: kutuma kidokezo na kupokea jibu lililozalishwa. Uelekezaji wa hitimisho wa ndani hauhitaji seva ya HTTP; SDK ya nje ya uelekezaji wa hitimisho hutumia huduma ya hiari ya wavuti ya ndani.

---

## Mazoezi ya Maabara

### Zoezi la 1: Kusakinisha SDK

Tumia faili ya utegemezi ya mradi wa warsha badala ya kuchanganya msimbo kutoka vizazi tofauti vya SDK. Kagua faili katika nakala yako ya hazina ili kuona matoleo yaliyosakinishwa kwa hakika.

<details>
<summary><h3>🐍 Python</h3></summary>

Kutoka kwenye mzizi wa hazina, tengeneza mazingira pepe na uyaamilishe:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS au Linux, tumia:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Kifurushi cha sasa ni `foundry-local-sdk`, kinachoingizwa kama `foundry_local_sdk`. Uingizaji na uanzishaji wa zamani wa kijenzi ni wa SDK iliyopitwa na wakati; tazama `foundry_local` mwongozo wa uhamishaji [📘 JavaScript](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Warsha `package.json` imebana toleo kuwa `foundry-local-sdk` 2.5.0. Msimbo chanzo wa JavaScript v2 uko chini ya [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); saraka ya zamani ya `sdk/js` inaeleza utekelezaji uliopitwa na wakati. Usichanganye mifano ya matoleo makuu tofauti ya kifurushi.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Kwa mradi mpya, [rejeleo la sasa la SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) linatumia `Microsoft.AI.Foundry.Local`. Mipangilio ya mradi mahususi kwa jukwaa, kitambulisho cha wakati wa utekelezaji na vitegemezi vya hiari vya GPU ya Linux ni muhimu: fuata rejeleo hilo na [mradi rasmi wa seva ya wavuti](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), badala ya kunakili masafa ya zamani ya kifurushi cha WinML. [Ukurasa wa kifurushi cha NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) unaorodhesha matoleo yaliyotolewa.

> **Dokezo:** Usanidi wa mradi wa mfano rasmi unaweza kulenga .NET 9. Kagua toleo linalolengwa na uubadilishe utumie mfumo unaoungwa mkono kabla ya kuutumia kama mradi mpya; thibitisha matokeo kwenye jukwaa lako.

</details>

### Zoezi la 2: Kuchunguza Katalogi

Katalogi **huorodhesha modeli zinazopatikana kwa SDK; haimaanishi kwamba kila modeli imepakuliwa. Anza na mwongozo mfupi wa kuanza haraka wa lugha yako katika** rejeleo la sasa la SDK [. Huunda meneja na kuorodhesha modeli bila kupakia yoyote.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)Lugha

| Uanzishaji na katalogi | Python |
|----------|------------------------------|
| , kisha | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`JavaScript `FoundryLocalManager.instance.catalog.list_models()` |
| , kisha | `const manager = FoundryLocalManager.create({ appName: "app-name" })`C `await manager.catalog.getModels()` |
| , kisha# | `CreateAsync(config, logger)`na `FoundryLocalManager.Instance.GetCatalogAsync()` Ufikiaji wa singleton wa Python ni sehemu ya API ya sasa ya Python. Katika JavaScript 2.5.0, tumia meneja unaorejeshwa na `ListModelsAsync()` |

na uufunge unapomaliza. `create()` 🐍 Python

<details>
<summary><h3>Hifadhi mfano huu kama</h3></summary>

katika `inspect_catalog.py` , kisha uendeshe `python`kutoka kwenye saraka hiyo: `python inspect_catalog.py` Matokeo yanayotarajiwa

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

**Idadi na hadi majina bandia kumi yataonekana. Hakuna modeli inayopakuliwa kwa kuorodhesha hivi. Meneja hufungwa hata kama kuorodhesha kutashindwa.:** 📘 JavaScript

</details>

<details>
<summary><h3>Jaribu mfano huu kamili wa JavaScript 2.5.0 baada ya kusakinisha vitegemezi vya warsha. Uhifadhi kama</h3></summary>

katika `inspect-catalog.mjs` , kisha uendeshe `javascript`Matokeo yanayotarajiwa `node inspect-catalog.mjs`:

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

**Utaona idadi ya majina bandia, kitambulisho kilichochaguliwa, na vitambulisho pamoja na metadata inayopatikana ya matoleo ya jina hilo bandia. Idadi na sehemu za taarifa hutofautiana kulingana na kifaa na katalogi. Ikiwa jina hilo bandia halipo, chagua mojawapo kutoka:** . Kukagua katalogi hakupakui modeli. Mfano huu unafuata `foundry model list`API ya modeli ya JavaScript yenye matoleo [na](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) aina za metadata [💜 C](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>Katika#</h3></summary>

, weka yafuatayo mara tu baada ya [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)Endesha `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

kutoka `dotnet run chat` Matokeo yanayotarajiwa `csharp`. **Idadi na hadi majina bandia kumi yataonekana kabla ya mfano kuendelea kupakua na kupakia modeli uliyochagua. Kipande hiki kinaongezwa kwenye mbinu iliyopo; si programu inayojitegemea.:** Ili kukagua metadata katika nyimbo mbalimbali, tumia

</details>

na `foundry model info phi-3.5-mini` bila kutegemea sehemu kutoka API ya zamani ya `foundry model list --variants` . `FoundryModelInfo` Zoezi la 3: Kupakua, Kupakia na Kushusha

### Sasa fuatilia safari ya modeli. Akiba

ni hifadhi iliyo kwenye diski; kupakia huhamisha modeli iliyochaguliwa hadi kwenye mazingira ya utekelezaji kwa ajili ya uelekezaji wa hitimisho. Kuishusha huiondoa kwenye kumbukumbu lakini hakufuti nakala iliyopakuliwa kwenye akiba. **Chagua jina bandia kutoka** au katalogi ya SDK. Jina bandia

1. ni jina fupi kama vile `foundry model list` , au **Pata kifaa cha modeli ukitumia** katika Python, `phi-4-mini`, `phi-3.5-mini`katika JavaScript, au `qwen2.5-0.5b`.
2. katika C `manager.catalog.get_model(alias)` Hakikisha kwamba utafutaji umefanikiwa. Pakua modeli ikiwa inahitajika, kisha ipakie. Baada ya kuitumia, ishushe na usafishe rasilimali. `await manager.catalog.getModel(alias)` Kwa mfano kamili wa mazungumzo, soma mfano wa warsha unaolingana: `await catalog.GetModelAsync(alias)` , au#.
3. . Sehemu ya 3 inakuongoza jinsi ya kuuendesha. Mifano ya Python na JavaScript hutumia

kusafisha; mfano wa C [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)huishusha modeli katika njia yake ya kawaida, kwa hivyo ongeza usafishaji unaoshughulikia hitilafu unapoubadilisha. [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)Hatua `finally` Python# JavaScript

| C | Pakua | Pakia | Shusha# |
|------|--------|------------|----|
| Hizi ni shughuli mahususi zinazofanywa kwenye modeli uliyopata katika hatua ya 2, si programu zinazojitegemea. Nakala iliyopakuliwa hubaki kwenye akiba baada ya kuishusha, kwa hivyo unaweza kuitumia tena utakapoendesha baadaye. | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Jaribu mzunguko kamili wa maisha ukitumia CLI kwanza; badilisha jina bandia ikiwa halipatikani: | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Matokeo yanayotarajiwa | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Modeli iliyohifadhiwa kwenye akiba bado inaorodheshwa baada ya kushushwa. Upakuaji wa kwanza unaweza kuchukua muda. Amri hizi hudhibiti daemon ya CLI; programu za SDK hudhibiti mazingira yao ya utekelezaji ya ndani ya mchakato na zinaweza kuwa na usanidi au maeneo ya akiba tofauti. Usidhani kwamba orodha ya modeli zilizopakiwa ya daemon ndiyo orodha ya modeli zilizopakiwa ya programu ya SDK. Tazama

rejeleo la CLI

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Ili kuona mzunguko huo wa maisha kupitia SDK, tumia mfano kamili wa JavaScript katika Zoezi la 5 hapa chini. Hukagua modeli zilizo kwenye akiba na zilizopakiwa kupitia meneja wake kabla na baada ya operesheni.:** Dokezo [Upakuaji wa kwanza unaweza kuchukua dakika kadhaa na kutumia nafasi kubwa ya diski. Upatikanaji, ukubwa wa modeli na maunzi yanayooana vinaweza kubadilika, kwa hivyo kagua katalogi ya sasa badala ya kutegemea orodha isiyobadilika. Mradi wa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

chanzo cha juu

> **unaeleza familia za modeli zikiwemo GPT-OSS, Qwen, DeepSeek, Mistral na Phi; si kila modeli au toleo lake linalopatikana kwenye kila kifaa.:** Zoezi la 4: Kuelewa Matoleo na Maunzi [Toleo](https://github.com/microsoft/Foundry-Local) ni modeli iliyoandaliwa kwa mazingira ya utekelezaji au kifaa mahususi. Mtoa huduma wa utekelezaji

### EP

huunganisha uelekezaji wa hitimisho na maunzi kama vile CPU, GPU au NPU. Jina bandia huruhusu SDK kuchagua toleo linalofaa kati ya yale yanayopatikana; halihakikishi kifaa fulani au utendaji bora zaidi katika kila usanidi. **Endesha** na **ili kukagua chaguo zinazopatikana. Kwa metadata na mbinu za uteuzi mahususi za SDK, angalia rejeleo la toleo lililosakinishwa.** (Metadata inaweza kukusaidia kulinganisha kazi ya modeli, ukubwa, leseni na matoleo yanayopatikana kabla ya kuipakua. Kagua maelezo haya kwenye katalogi ya sasa; modeli inayofaa kwa mazungumzo si lazima ifae kwa unukuzi wa sauti au kuita zana.) Mwongozo wa sasa wa

muunganisho wa uelekezaji wa hitimisho `foundry model list --variants` unajumuisha usajili wa watoa huduma za utekelezaji katika mifano yake. Usaidizi wa maunzi na usanidi hutofautiana kulingana na jukwaa na toleo la kifurushi. Usidhani kwamba kuna kifurushi tofauti cha WinML au kwamba mtoa huduma fulani wa NPU yupo: kagua usanidi rasmi wa mradi na watoa huduma wanaopatikana kwenye kifaa chako. `foundry model info <alias>` Zoezi la 5: Uelekezaji wa Hitimisho wa Ndani au HTTP ya Ndani?

Uelekezaji wa hitimisho wa ndani huendeshwa katika mchakato wa programu. Ni mwanzo mzuri wakati programu hiyo pekee ndiyo inahitaji modeli. Mwongozo wa

mazungumzo ya ndani [una mifano kamili ya sasa kwa kila lugha.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) Huduma ya wavuti ya ndani hufichua kituo cha mwisho cha REST kinachooana na OpenAI. Itumie wakati SDK ya OpenAI au mteja mwingine wa HTTP anahitaji kuita modeli. Anzisha huduma kabla ya kusoma URL iliyopewa, na uongeze

### kwa mteja wa OpenAI kama inavyoonyeshwa katika Sehemu ya 3. Lango linalotolewa kiotomatiki huepusha kudhani kwamba lango maalum halitumiki.

Dokezo [SDK ya JavaScript 2.5.0 hutumia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) kwa mfano wa ndani ulio hapa chini. Njia yake ya zamani ya moja kwa moja

imepitwa na wakati na ina muundo tofauti wa jibu. Tazama `/v1` mwongozo wa mazungumzo ya ndani

> **Jaribu utiririshaji wa ndani pamoja na ukaguzi wa mzunguko wa maisha wa SDK. Hifadhi mfano huu kamili wa JavaScript 2.5.0 kama:** katika `ChatSession` na uendeshe `ChatClient` Matokeo yanayotarajiwa [Maandishi huwasili kwa vipande. Baada ya kushusha modeli, haionekani tena kama modeli iliyopakiwa na meneja huyu, lakini bado iko kwenye akiba. Modeli nyingine zinaweza pia kuonekana kwenye orodha. Mfano huu hauanzishi huduma ya wavuti. Ikiwa kifaa chako kinahitaji usanidi wa ziada wa mtoa huduma wa utekelezaji, tazama](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

mwongozo rasmi wa muunganisho `native-lifecycle.mjs` . `javascript` . `node native-lifecycle.mjs`:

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

**.:** . [.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Utatuzi wa matatizo:** Uzalishaji asilia unaweza kuhitaji kumbukumbu nyingi kwa akiba ya muktadha wa modeli. Ikiwa ugawaji wa kumbukumbu hautafaulu, funga programu nyingine zinazotumia kumbukumbu nyingi au ujaribu modeli ndogo zaidi, kama vile `qwen2.5-0.5b`, kwa kubadilisha jina la utani. Matokeo na mahitaji ya kumbukumbu hutofautiana kulingana na modeli na kifaa.

Python na C# wanafunzi wanaweza kufuata mifano kamili katika [mwongozo wa mazungumzo asilia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), kisha kulinganisha matokeo na mfano wao wa HTTP wa Sehemu ya 3.

### Zoezi la 6: Angalia Matoleo ya Modeli na Masasisho ya Katalogi

Katalogi ya modeli zinazopatikana hubadilika kadiri muda unavyopita. Katika zoezi la katalogi la JavaScript 2.5.0, ongeza yafuatayo baada ya kupata `model` ili kulinganisha toleo lililochaguliwa na toleo la hivi karibuni linalolingana kwenye katalogi:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Matokeo yanayotarajiwa:** Vitambulisho vinaweza kulingana au kutofautiana. Hili hukagua metadata ya katalogi ya SDK; halilazimishi kuonyesha upya, kupakua, kupakia, au kusasisha modeli. Kagua toleo, ukubwa, leseni na uoanifu wa maunzi kabla ya kuchagua toleo tofauti. Mbinu hii imeandikwa katika [chanzo cha katalogi chenye matoleo](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Python ya zamani `refresh_catalog()`, `is_model_upgradeable()`na `upgrade_model()` mifano ni ya API iliyopitwa na wakati. Angalia marejeleo ya sasa ya toleo lililosakinishwa na mwongozo wa uhamishaji kabla ya kujaribu kuonyesha upya au kusasisha moja kwa moja; maabara hii haidai kuwa kuna operesheni ya umma inayolingana bila API iliyothibitishwa. [marejeleo ya sasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) na mwongozo wa uhamishaji kabla ya kujaribu kuonyesha upya au kusasisha moja kwa moja; maabara hii haidai kuwa kuna operesheni ya umma inayolingana bila API iliyothibitishwa.

### Zoezi la 7: Linganisha Modeli ya Ufikiri

Jaribu jina la utani la pili la modeli ya mazungumzo linalopatikana kwenye kifaa chako. Ikiwa katalogi inatoa `phi-4-mini-reasoning` kwa maunzi yako, ilinganishe na modeli nyingine ya mazungumzo inayopatikana kwa kutumia swali lilelile la hesabu. Kadi ya modeli ya Microsoft [kadi ya modeli](https://huggingface.co/microsoft/Phi-4-mini-reasoning) inaeleza kuwa inalenga fikra za kihisabati.

Kwa mfano, baada ya kuangalia majina ya utani katika `foundry model list`, endesha yafuatayo kando:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Matokeo yanayotarajiwa:** Linganisha majibu na 391 na uangalie muda wa kujibu na urefu wa matokeo. Modeli zinaweza kutoa majibu tofauti au yasiyo sahihi. Modeli ya ufikiri inaweza kujumuisha alama mahususi za modeli; usidhani modeli zote huonyesha ufikiri au hutumia lebo zilezile. Ikiwa jina la utani la modeli ya ufikiri halipatikani, linganisha modeli mbili za mazungumzo zinazopatikana badala yake.

Ikiwa modeli haipatikani au haipakii, orodhesha katalogi tena na ujaribu toleo linalooana. Angalia [marejeleo ya CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) na marejeleo ya SDK ya toleo ulilosakinisha kabla ya kubadilisha mipangilio ya maunzi.

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Ulichojifunza |
|---------|------------------|
| Katalogi na akiba | Modeli zinazopatikana na modeli zilizopakuliwa ni orodha tofauti. |
| Mzunguko wa maisha | Gundua → pakua → pakia → tumia → ondoa. |
| Majina ya utani | Majina mafupi husaidia kuchagua toleo linalofaa la maunzi miongoni mwa yanayopatikana. |
| Asilia na REST | Uendeshaji wa ukisiaji ndani ya mchakato hauhitaji huduma ya wavuti; wateja wanaooana na OpenAI hutumia kituo cha hiari cha ndani. |
| Matoleo | Vizazi tofauti vya SDK vina API tofauti; tumia mifano inayolingana na kifurushi ulichosakinisha. |

## Nyenzo

- [Marejeleo ya sasa ya SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Mwongozo wa uhamishaji wa SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Muunganisho wa Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Ukamilishaji wa mazungumzo asilia](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Hatua Zinazofuata

Endelea hadi [Sehemu ya 3: Kutumia SDK na OpenAI](part3-sdk-and-apis.md) ili kuunganisha mteja wa OpenAI na modeli ya ndani.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->