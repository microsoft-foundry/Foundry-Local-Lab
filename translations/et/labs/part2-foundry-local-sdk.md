![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 2&#46; osa&#58; Foundry Locali SDK põhjalik ülevaade

> **Eesmärk:** Kasuta Foundry Locali SDK&#45;d kohalike mudelite leidmiseks ja haldamiseks ning saa aru, millal kasutada kohalikku veebiteenust&#46;

## Ülevaade

1&#46; osas kasutasid mudelite uurimiseks Foundry Locali käsurealiidest (CLI&#45;d) Nüüd saad sama teha rakenduses, kasutades tarkvaraarenduskomplekti (SDK&#45;d)&#46; Mõtle SDK&#45;st kui oma rakenduse osast, mis mudeli ette valmistab; seejärel saab vestluskood seda küsimustele vastamiseks kasutada&#46;

Uurid mudeli elutsüklit Pythonis, JavaScriptis või C#&#46; Vali üks keel ja tee harjutusi omas tempos&#46; Täieliku API autoriteetseks viiteallikaks on [praegune SDK viitedokumentatsioon](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) &#46;

## Õpieesmärgid

Laboritöö lõpuks oskad&#58;

- Selgitada CLI ja SDK erinevust&#46;
- Initsialiseerida halduri ja leida mudeleid selle kataloogist&#46;
- Kirjeldada allalaadimise, laadimise ja mudeli mälust eemaldamise erinevust&#46;
- Selgitada aliaseid, riistvaravariante ja käitusaja pakkujaid&#46;
- Valida natiivse järeldamise ja valikulise kohaliku veebiteenuse vahel&#46;

---

## Eeltingimused

Läbi [1&#46; osa](part1-getting-started.md)&#46; Töötoa näidete jaoks kasuta Pythonit 3&#46;11–3&#46;14, Node&#46;js&#45;i 22 või uuemat versiooni või &#46;NET 10 SDK&#45;d&#46; Pythoni versioonivahemik arvestab ka Agent Frameworki sõltuvusega, mida kasutatakse hilisemates harjutustes&#46;

CLI on kataloogi uurimiseks kasulik, kuid praegune SDK ei nõua rakenduse lõppkasutaja seadmesse CLI paigaldamist&#46; Esialgsete pakettide, mudelite ja võimalike käitusaja pakkujate allalaadimiseks on vaja internetiühendust&#46;

> **Märkus:** Töötoa C# projekt kasutab sihtplatvormina pikaajalise toega &#46;NET 10 versiooni&#46; &#46;NET 9 tugi lõppes 10&#46; novembril 2026; vaata [&#46;NET&#45;i elutsükkel](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Mõiste&#58; SDK ja CLI

Mõlemad tööriistad haldavad kohalikke mudeleid, kuid vastavad erinevatele vajadustele&#46; Kasuta CLI&#45;d interaktiivselt; kasuta SDK&#45;d siis, kui programm peab mudeleid ise haldama&#46;

| Ülesanne | CLI | SDK |
|------|-----|-----|
| Mudelite leidmine | `foundry model list` | Sirvi halduri kataloogi |
| Mudeli allalaadimine | `foundry model download <alias>` | Laadi alla mudeliobjekti kaudu |
| Serveri uurimine | `foundry server status` | Käivita valikuline veebiteenus ja vaata selle URL&#45;e |
| Järeldamine | CLI käsud | Natiivne protsessisisene järeldamine või OpenAI&#45;ga ühilduv kohalik lõpp&#45;punkt |

Juhtkiht **juhtkiht** valmistab mudeli ette&#58; leiab, laadib alla, laadib mällu ja eemaldab mälust&#46; Andmekiht **andmekiht** tegeleb järeldamisega&#58; saadab päringu ja võtab vastu genereeritud vastuse&#46; Natiivne järeldamine ei vaja HTTP&#45;serverit; väline järeldamise SDK kasutab valikulist kohalikku veebiteenust&#46;

---

## Laboritöö harjutused

### Harjutus 1&#58; SDK paigaldamine

Kasuta töötoa projekti sõltuvuste faili, selle asemel et kombineerida eri SDK põlvkondade koodi&#46; Kontrolli oma checkout&#39;i faile, et näha, millised versioonid on tegelikult paigaldatud&#46;

<details>
<summary><h3>🐍 Python</h3></summary>

Loo hoidla juurkaustas virtuaalkeskkond ja aktiveeri see&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS&#45;is või Linuxis kasuta&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Praeguse paketi nimi on `foundry-local-sdk`, impordi see nimega `foundry_local_sdk`&#46; Vanem `foundry_local` impordi ja konstruktori abil alglaadimine kuuluvad pärand&#45;SDK&#45;sse; vaata [migratsioonijuhendit](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Töötoa `package.json` lukustab versiooni `foundry-local-sdk` 2&#46;5&#46;0&#46; JavaScripti v2 lähtekood asub kataloogis [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); vanem `sdk/js` kataloog kirjeldab pärandteostust&#46; Ära sega eri põhiversioonide näiteid&#46;

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Uue projekti puhul kasutab [praegune SDK viitedokumentatsioon](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) seda `Microsoft.AI.Foundry.Local`&#46; Olulised on platvormipõhised projektisätted, käitusaja identifikaator ja valikulised Linuxi GPU&#45;sõltuvused&#58; järgi seda viitedokumentatsiooni ja [ametlikku veebiserveri projekti](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), selle asemel et kopeerida vana WinML&#45;i pakettide versioonivahemikku&#46; Lehel [NuGeti paketi leht](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) on avaldatud versioonid loetletud&#46;

> **Märkus:** Ametliku näidisprojekti konfiguratsioon võib ise kasutada sihtplatvormina &#46;NET 9&#46; Enne selle kasutamist uue projekti alusena kontrolli sihtversiooni ja kohanda see toetatud raamistikule; kontrolli tulemust oma platvormil&#46;

</details>

### Harjutus 2&#58; kataloogi uurimine

Kataloog **kataloog** loetleb SDK&#45;le kättesaadavad mudelid; see ei tähenda, et iga mudel oleks alla laaditud&#46; Alusta oma keele lühikesest kiirkäivitusjuhendist [praeguses SDK viitedokumentatsioonis](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)&#46; See loob halduri ja loetleb mudelid ühtki neist mällu laadimata&#46;

| Keel | Initsialiseerimine ja kataloog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, seejärel `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, seejärel `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, seejärel `FoundryLocalManager.Instance.GetCatalogAsync()` ja `ListModelsAsync()` |

Pythoni singletoni kasutamine kuulub praeguse Pythoni API juurde&#46; JavaScripti versioonis 2&#46;5&#46;0 kasuta haldurit, mille tagastab `create()` ja vabasta see, kui oled lõpetanud&#46;

<details>
<summary><h3>🐍 Python</h3></summary>

Salvesta see näide nimega `inspect_catalog.py` asukohas `python`, seejärel käivita `python inspect_catalog.py` sellest kataloogist&#58;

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

**Oodatav tulemus:** Kuvatakse kirjete arv ja kuni kümme aliast&#46; See loendamine ei laadi ühtegi mudelit alla&#46; Haldur suletakse ka siis, kui loendamine nurjub&#46;

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Proovi seda täielikku JavaScripti 2&#46;5&#46;0 näidet pärast töötoa sõltuvuste paigaldamist&#46; Salvesta see nimega `inspect-catalog.mjs` asukohas `javascript`, seejärel käivita `node inspect-catalog.mjs`:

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

**Oodatav tulemus:** Näed aliase arvu, valitud ID&#45;d ning selle aliase variantide ID&#45;sid ja saadaolevaid metaandmeid&#46; Arv ja väljad sõltuvad seadmest ja kataloogist&#46; Kui seda aliast pole, vali üks kataloogist `foundry model list`&#46; Kataloogi uurimine ei laadi mudelit alla&#46; See näide järgib [versioonitud JavaScripti mudeli API&#45;t](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) ja [metaandmete tüüpe](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Asukohas [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)lisa järgmine kood vahetult pärast `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Käivita `dotnet run chat` asukohast `csharp`. **Oodatav tulemus:** Enne seda, kui näide jätkab valitud mudeli allalaadimise ja mällu laadimisega, kuvatakse kirjete arv ja kuni kümme aliast&#46; See koodilõik täiendab olemasolevat meetodit ega ole iseseisev programm&#46;

</details>

Metaandmete uurimiseks eri radade lõikes kasuta `foundry model info phi-3.5-mini` ja `foundry model list --variants` ning ära toetu vana `FoundryModelInfo` API väljadele&#46;

### Harjutus 3&#58; allalaadimine, mällu laadimine ja mälust eemaldamine

Jälgi nüüd mudeli teekonda&#46; Vahemälu **vahemälu** on kettal asuv salvestusruum; laadimisel viiakse valitud mudel käituskeskkonda järeldamise jaoks&#46; Mälust eemaldamine vabastab selle mälust, kuid ei kustuta vahemällu salvestatud allalaaditud mudelit&#46;

1. Vali alias kataloogist `foundry model list` või SDK kataloogist&#46; Alias **alias** on lühike nimi, näiteks `phi-4-mini`, `phi-3.5-mini`või `qwen2.5-0.5b`.
2. Hangi mudeliobjekt, kasutades `manager.catalog.get_model(alias)` Pythonis, `await manager.catalog.getModel(alias)` JavaScriptis või `await catalog.GetModelAsync(alias)` C#.
3. Kontrolli, kas otsing õnnestus&#46; Vajaduse korral laadi mudel alla ja seejärel mällu&#46; Pärast kasutamist eemalda see mälust ning vabasta ressursid&#46;

Täieliku vestlusnäite leiad vastava keele töötoa näidete hulgast&#58; [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)või [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)&#46; 3&#46; osas juhendatakse selle käivitamist&#46; Pythoni ja JavaScripti näited kasutavad ressursside vabastamiseks `finally` ; C# näide eemaldab mudeli tavapärase käivituse korral mälust, seega lisa selle kohandamisel tõrkekindel ressursside vabastamine&#46;

| Samm | Python | JavaScript | C# |
|------|--------|------------|----|
| Allalaadimine | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Mällu laadimine | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Mälust eemaldamine | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Need on eraldi toimingud 2&#46; sammus hangitud mudeliga, mitte iseseisvad programmid&#46; Allalaaditud koopia jääb pärast mälust eemaldamist vahemällu, nii et hilisem käivitus saab seda uuesti kasutada&#46;

Proovi esmalt kogu elutsüklit CLI&#45;ga; kui alias pole saadaval, asenda see teisega&#58;

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Oodatav tulemus:** Vahemällu salvestatud mudel kuvatakse loendis ka pärast mälust eemaldamist&#46; Esimene allalaadimine võib võtta aega&#46; Need käsud haldavad CLI deemonit; SDK rakendused haldavad oma protsessisisest käituskeskkonda ning nende konfiguratsioon või vahemälu asukoht võib olla teistsugune&#46; Ära eelda, et deemoni mällu laaditud mudelite loend on sama mis SDK rakenduse oma&#46; Vaata [CLI viitedokumentatsiooni](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Sama elutsükli vaatamiseks SDK kaudu kasuta allpool 5&#46; harjutuses olevat täielikku JavaScripti näidet&#46; See kontrollib enne ja pärast toimingut omaenda halduri kaudu vahemällu salvestatud ja mällu laaditud mudeleid&#46;

> **Nõuanne:** Esimene allalaadimine võib võtta mitu minutit ja nõuda palju kettaruumi&#46; Saadavus, mudeli suurus ja ühilduv riistvara võivad muutuda, seega kontrolli fikseeritud loendile toetumise asemel ajakohast kataloogi&#46; [Ülesvoolu projekt](https://github.com/microsoft/Foundry-Local) kirjeldab mudeliperesid, sealhulgas GPT&#45;OSS&#45;i, Qwenit, DeepSeeki, Mistrali ja Phid; kõik mudelid ja variandid pole igas seadmes saadaval&#46;

### Harjutus 4&#58; variantide ja riistvara mõistmine

Variant **variant** on konkreetse käituskeskkonna või seadme jaoks ette valmistatud mudel&#46; Käitusaja pakkuja **käitusaja pakkuja** (EP) seob järeldamise riistvaraga, näiteks protsessori, GPU või NPU&#45;ga&#46; SDK saab aliase abil valida sobiva saadaoleva variandi; see ei taga konkreetse seadme kasutamist ega parimat jõudlust igas konfiguratsioonis&#46;

Käivita `foundry model list --variants` ja `foundry model info <alias>` saadaolevate valikute uurimiseks&#46; SDK&#45;põhiste metaandmete ja valikumeetodite kohta vaata paigaldatud versiooni viitedokumentatsiooni&#46;

Metaandmed aitavad enne allalaadimist võrrelda mudeli ülesannet, suurust, litsentsi ja saadaolevaid variante&#46; Kontrolli üksikasju ajakohasest kataloogist; vestluseks sobiv mudel ei pruugi sobida kõne transkribeerimiseks ega tööriistade kasutamiseks&#46;

Praegune [järeldamise integratsiooni juhend](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) sisaldab näidetes käitusaja pakkuja registreerimist&#46; Riistvara tugi ja seadistamine erinevad platvormiti ning paketiversiooniti&#46; Ära eelda eraldi WinML&#45;i paketi olemasolu ega seda, et konkreetne NPU pakkuja on saadaval&#58; kontrolli ametlikku projekti konfiguratsiooni ja seadmes saadaolevaid pakkujaid&#46;

### Harjutus 5&#58; natiivne järeldamine või kohalik HTTP?

Natiivne järeldamine töötab rakenduse protsessis&#46; See on hea lähtekoht siis, kui mudelit vajab ainult see rakendus&#46; Iga keele täielikud ja ajakohased näited leiad [natiivse vestluse juhendist](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) &#46;

Kohalik veebiteenus pakub OpenAI&#45;ga ühilduvat REST&#45;lõpp&#45;punkti&#46; Kasuta seda siis, kui mudelit peab kutsuma OpenAI SDK või mõni muu HTTP&#45;klient&#46; Käivita teenus enne sellele määratud URL&#45;i vaatamist ja lisa `/v1` OpenAI kliendi jaoks, nagu näidatud 3&#46; osas&#46; Dünaamiliselt määratav port väldib eeldust, et kindel port on vaba&#46;

> **Märkus:** JavaScripti SDK 2&#46;5&#46;0 kasutab alltoodud natiivses näites `ChatSession` &#46; Vanem otsene `ChatClient` on aegunud ja selle vastusevorming on teistsugune&#46; Vaata [natiivse vestluse juhendit](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Proovi koos natiivset voogedastust ja SDK elutsükli kontrollimist&#46; Salvesta see täielik JavaScripti 2&#46;5&#46;0 näide nimega `native-lifecycle.mjs` asukohas `javascript` ja käivita `node native-lifecycle.mjs`:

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

**Oodatav tulemus:** Tekst saabub osade kaupa&#46; Pärast mälust eemaldamist ei kuvata mudelit enam selle halduri mällu laaditud mudelite seas, kuid see jääb vahemällu&#46; Loendites võivad olla ka teised mudelid&#46; See näide ei käivita veebiteenust&#46; Kui sinu seade vajab täiendavat käitusaja pakkuja seadistamist, vaata [ametlikku integratsioonijuhendit](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Tõrkeotsing:** Natiivne genereerimine võib mudeli konteksti vahemälu jaoks nõuda märkimisväärselt palju mälu. Kui mälu eraldamine ebaõnnestub, sulgege teised palju mälu kasutavad rakendused või proovige väiksemat mudelit, näiteks `qwen2.5-0.5b`, muutes aliast. Tulemused ja mälunõuded sõltuvad mudelist ja seadmest.

Python ja C# õppijad saavad järgida täielikke näiteid [natiivse vestluse juhendist](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)ning seejärel võrrelda tulemusi 3. osa HTTP-näitega.

### Harjutus 6: mudeliversioonide ja kataloogi värskenduste kontrollimine

Saadaolev mudelikataloog muutub aja jooksul. JavaScripti 2.5.0 kataloogi harjutuses lisage pärast hankimist `model` et võrrelda valitud varianti kataloogi uusima sobiva versiooniga:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Oodatav tulemus:** ID-d võivad ühtida või erineda. See kontrollib SDK kataloogi metaandmeid; see ei sunni kataloogi värskendama, mudelit alla laadima, laadima ega uuendama. Enne teise versiooni valimist vaadake üle variant, suurus, litsents ja riistvaraga ühilduvus. Meetodit kirjeldatakse [versioonitud kataloogi lähtekoodis](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Vana Pythoni `refresh_catalog()`, `is_model_upgradeable()`ja `upgrade_model()` näited kuuluvad pärand-API-sse. Kontrollige installitud versiooni [kehtivat viidet](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ja migratsioonijuhendit enne selgesõnalise värskendamise või uuendamise proovimist; see labor ei väida, et samaväärne avalik toiming on olemas, kui selle API-t pole kontrollitud.

### Harjutus 7: võrdle arutlusmudelit

Proovige teist vestlusmudeli aliast, mis on teie seadmes saadaval. Kui kataloog pakub mudelit `phi-4-mini-reasoning` teie riistvara jaoks, võrrelge seda sama matemaatikaülesande abil mõne teise saadaoleva vestlusmudeliga. Microsofti [mudelikaart](https://huggingface.co/microsoft/Phi-4-mini-reasoning) kirjeldab selle keskendumist matemaatilisele arutlusele.

Näiteks pärast aliaste kontrollimist `foundry model list`käivitage järgmine eraldi:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Oodatav tulemus:** Võrrelge vastuseid arvuga 391 ning jälgige vastamisaega ja väljundi pikkust. Mudelid võivad anda erinevaid või valesid vastuseid. Arutlusmudel võib kasutada mudelipõhiseid markereid; ärge eeldage, et kõik mudelid avaldavad arutluskäigu või kasutavad samu silte. Kui arutlusmudeli alias pole saadaval, võrrelge selle asemel kahte saadaolevat vestlusmudelit.

Kui mudelit ei leita või see ei laadi, kuvage kataloog uuesti ja proovige ühilduvat varianti. Vaadake [CLI viidet](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ja SDK viidet oma installitud versiooni kohta enne riistvarasätete muutmist.

---

## Peamised järeldused

| Mõiste | Mida õppisite |
|---------|------------------|
| Kataloog ja vahemälu | Saadaolevad mudelid ja allalaaditud mudelid on erinevad loendid. |
| Elutsükkel | Avasta → laadi alla → laadi → kasuta → eemalda mälust. |
| Aliased | Lühinimed aitavad valida sobiva saadaoleva riistvaravariandi. |
| Natiivne ja REST | Protsessisisene inferents ei vaja veebiteenust; OpenAI-ga ühilduvad kliendid kasutavad valikulist kohalikku lõpp-punkti. |
| Versioonid | SDK põlvkondadel on erinevad API-d; kasutage näiteid, mis vastavad teie installitud paketile. |

## Ressursid

- [Kehtiv SDK viide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK migratsioonijuhend](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Inferentsi SDK integratsioon](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natiivsed vestluse lõpetamised](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Järgmised sammud

Jätkake [3. osa: SDK kasutamine OpenAI-ga](part3-sdk-and-apis.md) et ühendada OpenAI klient kohaliku mudeliga.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->