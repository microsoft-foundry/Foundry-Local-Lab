![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 2: Podrobný pohľad na SDK Foundry Local

> **Cieľ:** Použite SDK Foundry Local na vyhľadávanie a správu lokálnych modelov a zistite, kedy použiť lokálnu webovú službu.

## Prehľad

V 1. časti ste pomocou rozhrania príkazového riadka Foundry Local (CLI) preskúmali modely. Teraz môžete rovnakú prácu vykonávať z aplikácie pomocou súpravy nástrojov na vývoj softvéru (SDK). SDK si predstavte ako súčasť aplikácie, ktorá pripraví model; váš chatovací kód ho potom môže použiť na zodpovedanie otázok.

Preskúmate životný cyklus modelu v jazykoch Python, JavaScript alebo C#. Vyberte si jeden jazyk a cvičenia absolvujte vlastným tempom. Autoritatívnym zdrojom úplného API je [aktuálna referencia SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .

## Ciele vzdelávania

Na konci tohto laboratória budete vedieť:

- Vysvetliť rozdiel medzi CLI a SDK.
- Inicializovať správcu a vyhľadávať modely v jeho katalógu.
- Opísať rozdiel medzi stiahnutím, načítaním a uvoľnením modelu.
- Vysvetliť aliasy, hardvérové varianty a poskytovateľov vykonávania.
- Vybrať si medzi natívnym odvodením a voliteľnou lokálnou webovou službou.

---

## Požiadavky

Dokončite [1. časť](part1-getting-started.md). V príkladoch workshopu použite Python 3.11–3.14, Node.js 22 alebo novší, prípadne SDK .NET 10. Rozsah verzií Pythonu zohľadňuje aj závislosť Agent Framework použitú v neskorších cvičeniach.

CLI je užitočné na preskúmanie katalógu, ale aktuálne SDK nevyžaduje, aby bolo CLI nainštalované na zariadení koncového používateľa aplikácie. Na počiatočné sťahovanie balíkov, modelov a prípadne poskytovateľov vykonávania potrebujete prístup na internet.

> **Poznámka:** Projekt workshopu C# je zameraný na .NET 10, verziu s dlhodobou podporou. Podpora .NET 9 sa skončila 10. novembra 2026; pozrite si [životný cyklus .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Koncept: SDK a CLI

Oba nástroje spravujú lokálne modely, ale slúžia na rôzne účely. CLI používajte interaktívne; SDK použite vtedy, keď váš program potrebuje spravovať modely samostatne.

| Úloha | CLI | SDK |
|------|-----|-----|
| Vyhľadávanie modelov | `foundry model list` | Prehliadanie katalógu správcu |
| Stiahnutie modelu | `foundry model download <alias>` | Stiahnutie prostredníctvom objektu modelu |
| Kontrola servera | `foundry server status` | Spustenie voliteľnej webovej služby a zobrazenie jej URL adries |
| Spustenie odvodenia | Príkazy CLI | Natívne odvodenie v procese alebo lokálny koncový bod kompatibilný s OpenAI |

Riadiaca **rovina** pripravuje model: vyhľadáva ho, sťahuje, načítava a uvoľňuje. Dátová **rovina** zabezpečuje odvodenie: odoslanie výzvy a prijatie vygenerovanej odpovede. Natívne odvodenie nevyžaduje HTTP server; externé SDK na odvodenie používa voliteľnú lokálnu webovú službu.

---

## Laboratórne cvičenia

### Cvičenie 1: Inštalácia SDK

Použite súbor so závislosťami projektu workshopu namiesto kombinovania kódu z rôznych generácií SDK. Skontrolujte súbory vo svojej pracovnej kópii a zistite, ktoré verzie sú skutočne nainštalované.

<details>
<summary><h3>🐍 Python</h3></summary>

V koreňovom priečinku úložiska vytvorte virtuálne prostredie a aktivujte ho:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS alebo Linux použite:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Aktuálny balík je `foundry-local-sdk`, importovaný ako `foundry_local_sdk`. Starší `foundry_local` import a inicializácia konštruktora patria k zastaranému SDK; pozrite si [príručku na migráciu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

V workshope sú `package.json` pripnuté `foundry-local-sdk` na verziu 2.5.0. Zdrojový kód JavaScriptu v2 sa nachádza v [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); starší `sdk/js` adresár opisuje zastaranú implementáciu. Nekombinujte príklady z rôznych hlavných verzií balíka.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

V novom projekte [aktuálna referencia SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) používa `Microsoft.AI.Foundry.Local`. Dôležité sú nastavenia projektu špecifické pre platformu, identifikátor runtime a voliteľné závislosti GPU pre Linux: postupujte podľa tejto referencie a [oficiálneho projektu webového servera](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), nie podľa starého rozsahu verzií balíka WinML. Na [stránke balíka NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) sú uvedené vydané verzie.

> **Poznámka:** Konfigurácia projektu v oficiálnej ukážke môže byť sama zacielená na .NET 9. Pred použitím ako základu nového projektu skontrolujte cieľovú verziu a prispôsobte ju podporovanému frameworku; výsledok overte na svojej platforme.

</details>

### Cvičenie 2: Preskúmanie katalógu

K **atalógu** obsahuje modely dostupné pre SDK; neznamená to, že každý model už bol stiahnutý. Začnite stručným rýchlym úvodom pre svoj jazyk v [aktuálnej referencii SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Vytvorí správcu a vypíše modely bez toho, aby niektorý načítal.

| Jazyk | Inicializácia a katalóg |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, potom `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, potom `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, potom `FoundryLocalManager.Instance.GetCatalogAsync()` a `ListModelsAsync()` |

Prístup k jedinej inštancii v Pythone je súčasťou aktuálneho rozhrania Python API. V JavaScripte 2.5.0 použite správcu vráteného volaním `create()` a po dokončení ho uvoľnite.

<details>
<summary><h3>🐍 Python</h3></summary>

Uložte tento príklad ako `inspect_catalog.py` v `python`, potom ho spustite z tohto adresára: `python inspect_catalog.py` Očakávaný výsledok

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

**Počet a najviac desať aliasov sa zobrazia. Tento výpis nestiahne žiadny model. Správca sa zatvorí aj v prípade, že výpis zlyhá.:** 📘 JavaScript

</details>

<details>
<summary><h3>Vyskúšajte tento kompletný príklad v JavaScripte 2.5.0 po nainštalovaní závislostí workshopu. Uložte ho ako</h3></summary>

v `inspect-catalog.mjs` , potom ho spustite `javascript`Očakávaný výsledok `node inspect-catalog.mjs`:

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

**Zobrazí sa počet aliasov, vybraté ID a ID a dostupné metadáta variantov daného aliasu. Počet a polia sa líšia podľa zariadenia a katalógu. Ak alias chýba, vyberte si niektorý z:** . Kontrola katalógu model nestiahne. Tento príklad vychádza z `foundry model list`verziovaného API modelov JavaScriptu [a](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) typov metadát [💜 C](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>V#</h3></summary>

vložte nasledujúci kód hneď za [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)Spustite `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

z `dotnet run chat` Očakávaný výsledok `csharp`. **Počet a najviac desať aliasov sa zobrazia ešte predtým, než ukážka pokračuje stiahnutím a načítaním vybratého modelu. Tento úryvok dopĺňa existujúcu metódu; nejde o samostatný program.:** Ak chcete skontrolovať metadáta naprieč jednotlivými jazykmi, použite

</details>

a `foundry model info phi-3.5-mini` bez spoliehania sa na polia zo starého `foundry model list --variants` API. `FoundryModelInfo` Cvičenie 3: Stiahnutie, načítanie a uvoľnenie

### Teraz sledujte cestu modelu. „

Vyrovnávacia pamäť **“ je úložisko na disku; načítaním sa vybratý model presunie do runtime prostredia, kde sa použije na odvodenie. Uvoľnením sa odstráni z pamäte, ale stiahnutý model vo vyrovnávacej pamäti zostane.** Vyberte alias z

1. alebo z katalógu SDK. „ `foundry model list` Alias **“ je krátky názov, napríklad** , alebo `phi-4-mini`, `phi-3.5-mini`Získajte objekt modelu pomocou `qwen2.5-0.5b`.
2. v Pythone, `manager.catalog.get_model(alias)` v JavaScripte alebo `await manager.catalog.getModel(alias)` v C `await catalog.GetModelAsync(alias)` Overte, či bolo vyhľadanie úspešné. V prípade potreby model stiahnite a potom načítajte. Po použití ho uvoľnite a vyčistite zdroje.#.
3. Úplný príklad chatu nájdete v zodpovedajúcej ukážke workshopu:

, alebo [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs). V 3. časti sa dozviete, ako ho spustiť. Ukážky v Pythone a JavaScripte používajú [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)na vyčistenie zdrojov; ukážka v C `finally` uvoľňuje model pri bežnom priebehu, preto pri jej úprave doplňte ošetrenie chýb a vyčistenie zdrojov.# Krok

| Python | JavaScript | C | Stiahnuť# |
|------|--------|------------|----|
| Načítať | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Uvoľniť | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Ide o jednotlivé operácie s modelom, ktorý ste získali v kroku 2, nie o samostatné programy. Stiahnutá kópia zostane po uvoľnení vo vyrovnávacej pamäti, takže ju pri ďalšom spustení možno znova použiť. | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Najprv vyskúšajte celý životný cyklus pomocou CLI; ak alias nie je dostupný, nahraďte ho iným:

Očakávaný výsledok

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Model zostane uvedený vo výpise aj po uvoľnení z vyrovnávacej pamäte. Prvé stiahnutie môže chvíľu trvať. Tieto príkazy spravujú démona CLI; aplikácie SDK spravujú vlastný runtime v procese a môžu mať inú konfiguráciu alebo umiestnenie vyrovnávacej pamäte. Nepredpokladajte, že zoznam načítaných modelov démona zodpovedá zoznamu modelov načítaných aplikáciou SDK. Pozrite si:** referenciu CLI [Ak chcete zobraziť rovnaký životný cyklus pomocou SDK, použite úplný príklad v JavaScripte z cvičenia 5 nižšie. Pred operáciou a po nej kontroluje modely vo vyrovnávacej pamäti a načítané modely prostredníctvom vlastného správcu.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Tip

> **Prvé stiahnutie môže trvať niekoľko minút a zabrať veľa miesta na disku. Dostupnosť, veľkosť modelov a kompatibilný hardvér sa môžu meniť, preto si aktuálne informácie overte v živom katalógu a nespoliehajte sa na nemenný zoznam. Projekt:** na nadradenom úložisku [opisuje rodiny modelov vrátane GPT-OSS, Qwen, DeepSeek, Mistral a Phi; nie každý model či variant je dostupný na každom zariadení.](https://github.com/microsoft/Foundry-Local) Cvičenie 4: Varianty a hardvér

### „

Variant **“ je model pripravený pre konkrétny runtime alebo zariadenie. „** Poskytovateľ vykonávania **“ (** () prepája odvodenie s hardvérom, napríklad s CPU, GPU alebo NPU. SDK môže na základe aliasu vybrať vhodný dostupný variant; to však nezaručuje použitie konkrétneho zariadenia ani najlepší výkon v každej konfigurácii.) Spustením

a `foundry model list --variants` si prezrite dostupné možnosti. Informácie o metadátach a metódach výberu špecifických pre SDK nájdete v referencii k nainštalovanej verzii. `foundry model info <alias>` Metadáta vám môžu pred stiahnutím pomôcť porovnať úlohu modelu, jeho veľkosť, licenciu a dostupné varianty. Tieto údaje si overte v živom katalógu; model vhodný na chat nemusí byť vhodný na prepis reči alebo volanie nástrojov.

Aktuálna

príručka integrácie odvodenia [obsahuje vo svojich príkladoch registráciu poskytovateľov vykonávania. Podpora hardvéru a jeho nastavenie sa líšia podľa platformy a verzie balíka. Nepredpokladajte, že je potrebný samostatný balík WinML alebo že je k dispozícii konkrétny poskytovateľ NPU: skontrolujte konfiguráciu oficiálneho projektu a poskytovateľov dostupných vo vašom zariadení.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) Cvičenie 5: Natívne odvodenie alebo lokálne HTTP?

### Natívne odvodenie beží v procese aplikácie. Je vhodným začiatkom, ak model potrebuje iba táto aplikácia. Úplné aktuálne príklady pre každý jazyk obsahuje

príručka natívneho chatu [.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) Lokálna webová služba sprístupňuje koncový bod REST kompatibilný s OpenAI. Použite ju, keď model potrebuje volať SDK OpenAI alebo iný HTTP klient. Pred načítaním priradenej adresy URL spustite službu a pridajte

pre klienta OpenAI, ako je znázornené v 3. časti. Dynamicky priradený port predchádza predpokladu, že pevne stanovený port je voľný. `/v1` Poznámka

> **JavaScript SDK 2.5.0 používa:** v nasledujúcom príklade natívneho odvodenia. Jeho staršie priame `ChatSession` je zastarané a má iný formát odpovede. Pozrite si `ChatClient` príručku natívneho chatu [Vyskúšajte spolu natívne streamovanie a kontrolu životného cyklu SDK. Uložte tento kompletný príklad v JavaScripte 2.5.0 ako](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

v `native-lifecycle.mjs` a spustite `javascript` Očakávaný výsledok `node native-lifecycle.mjs`:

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

**Text prichádza po častiach. Po uvoľnení sa model už nezobrazuje ako načítaný týmto správcom, ale vo vyrovnávacej pamäti zostáva. Vo výpisoch sa môžu zobraziť aj ďalšie modely. Tento príklad nespúšťa webovú službu. Ak vaše zariadenie vyžaduje dodatočné nastavenie poskytovateľa vykonávania, pozrite si:** oficiálnu príručku integrácie [.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Riešenie problémov:** Natívne generovanie môže vyžadovať značné množstvo pamäte na vyrovnávaciu pamäť kontextu modelu. Ak alokácia zlyhá, zatvorte ostatné aplikácie náročné na pamäť alebo skúste menší model, napríklad `qwen2.5-0.5b`, zmenou aliasu. Výsledky a požiadavky na pamäť sa líšia podľa modelu a zariadenia.

Používatelia Pythonu a C# môžu postupovať podľa úplných príkladov v [natívnej príručke pre chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), potom porovnať výsledky so svojou HTTP ukážkou z 3. časti.

### Cvičenie 6: Kontrola verzií modelov a aktualizácií katalógu

Dostupný katalóg modelov sa časom mení. V cvičení s katalógom JavaScriptu 2.5.0 pridajte nasledujúci kód po získaní `model` na porovnanie vybranej varianty s najnovšou zodpovedajúcou verziou v katalógu:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Očakávaný výsledok:** ID sa môžu zhodovať alebo líšiť. Týmto sa kontrolujú metadáta katalógu SDK; nevynucuje sa obnovenie, stiahnutie, načítanie ani aktualizácia modelu. Pred výberom inej verzie skontrolujte variant, veľkosť, licenciu a kompatibilitu hardvéru. Metóda je zdokumentovaná v [zdrojovom kóde katalógu s verziami](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Staré príklady Pythonu `refresh_catalog()`, `is_model_upgradeable()`, a `upgrade_model()` príklady patria k zastaranému API. Pred pokusom o explicitné obnovenie alebo aktualizáciu si pozrite [aktuálnu referenciu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) a príručku na migráciu; pred pokusom o explicitné obnovenie alebo aktualizáciu si ich pozrite. Toto laboratórne cvičenie netvrdí, že existuje zodpovedajúca verejná operácia, ak nebolo overené API.

### Cvičenie 7: Porovnanie modelu na uvažovanie

Vyskúšajte druhý alias chatovacieho modelu dostupný vo vašom zariadení. Ak katalóg ponúka `phi-4-mini-reasoning` pre váš hardvér, porovnajte ho s iným dostupným chatovacím modelom pomocou rovnakej matematickej úlohy. Karta modelu od spoločnosti Microsoft [karta modelu](https://huggingface.co/microsoft/Phi-4-mini-reasoning) opisuje jeho zameranie na matematické uvažovanie.

Napríklad po kontrole aliasov v `foundry model list`, spustite nasledujúce príkazy samostatne:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Očakávaný výsledok:** Porovnajte odpovede s hodnotou 391 a sledujte čas odozvy a dĺžku výstupu. Modely môžu poskytnúť rôzne alebo nesprávne odpovede. Model na uvažovanie môže obsahovať špecifické značky; nepredpokladajte, že všetky modely zverejňujú uvažovanie alebo používajú rovnaké značky. Ak alias modelu na uvažovanie nie je dostupný, porovnajte namiesto toho dva dostupné chatovacie modely.

Ak sa model nenájde alebo sa nenačíta, znova vypíšte katalóg a skúste kompatibilný variant. Skontrolujte [referenciu CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) a referenciu SDK pre nainštalovanú verziu pred zmenou nastavení hardvéru.

---

## Kľúčové poznatky

| Pojem | Čo ste sa naučili |
|---------|------------------|
| Katalóg a vyrovnávacia pamäť | Dostupné modely a stiahnuté modely sú dva odlišné zoznamy. |
| Životný cyklus | Zistiť → stiahnuť → načítať → použiť → uvoľniť. |
| Aliasy | Krátke názvy pomáhajú vybrať vhodný dostupný variant pre hardvér. |
| Natívne a REST | Inferencia v procese nevyžaduje webovú službu; klienti kompatibilní s OpenAI používajú voliteľný lokálny koncový bod. |
| Verzie | Generácie SDK majú rôzne API; používajte príklady zodpovedajúce nainštalovanému balíku. |

## Zdroje

- [Aktuálna referencia SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Sprievodca migráciou SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrácia Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natívne dokončovanie chatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Ďalšie kroky

Pokračujte na [Časť 3: Používanie SDK s OpenAI](part3-sdk-and-apis.md) na pripojenie klienta OpenAI k lokálnemu modelu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->