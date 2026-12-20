![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 2. rész: A Foundry Local SDK részletes bemutatása

> **Cél:** A Foundry Local SDK használata helyi modellek felderítésére és kezelésére, valamint annak megértése, mikor érdemes helyi webszolgáltatást használni.

## Áttekintés

Az 1. részben a Foundry Local parancssori felületét használtad (CLI) a modellek felfedezésére. Most ugyanezt egy alkalmazásból is elvégezheted egy szoftverfejlesztői készlet (SDK)segítségével. Az SDK-ra úgy gondolj, mint az alkalmazásod azon részére, amely előkészíti a modellt; a csevegőkódod ezután felhasználhatja a kérdések megválaszolására.

A modell életciklusát Pythonban, JavaScriptben vagy C## nyelven vizsgálod meg. Válassz egy nyelvet, és a saját tempódban végezd el a gyakorlatokat. A [aktuális SDK-referencia](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) az API teljes körű, mérvadó dokumentációja.

## Tanulási célok

A labor végére képes leszel:

- Elmagyarázni a CLI és az SDK közötti különbséget.
- Inicializálni egy kezelőt, és modelleket keresni a katalógusában.
- Ismertetni a modell letöltése, betöltése és kirakása közötti különbséget.
- Elmagyarázni az aliasokat, a hardverváltozatokat és a végrehajtási szolgáltatókat.
- Választani a natív következtetés és az opcionális helyi webszolgáltatás között.

---

## Előfeltételek

Végezd el az [1. részt](part1-getting-started.md). A workshop példáihoz Python 3.11–3.14-et, Node.js 22-es vagy újabb verzióját, illetve a .NET 10 SDK-t használd. A Python-verziótartomány figyelembe veszi a későbbi gyakorlatokban használt Agent Framework függőséget is.

A CLI hasznos a katalógus felfedezéséhez, de a jelenlegi SDK nem igényli, hogy az alkalmazás végfelhasználójának eszközén is telepítve legyen a CLI. Az első csomag-, modell- és esetleg végrehajtásiszolgáltató-letöltésekhez internetkapcsolat szükséges.

> **Megjegyzés:** A workshop C# projektje a .NET 10-et célozza meg, amely hosszú távú támogatású kiadás. A .NET 9 támogatása 2026. november 10-én véget ért; lásd a [.NET életciklusát](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Alapfogalom: SDK és CLI

Mindkét eszköz kezeli a helyi modelleket, de eltérő igényeket szolgál ki. Interaktív használathoz válaszd a CLI-t; ha a programodnak magának kell kezelnie a modelleket, használd az SDK-t.

| Feladat | CLI | SDK |
|------|-----|-----|
| Modellek felderítése | `foundry model list` | A kezelő katalógusának böngészése |
| Modell letöltése | `foundry model download <alias>` | Letöltés egy modellobjektumon keresztül |
| A kiszolgáló vizsgálata | `foundry server status` | Az opcionális webszolgáltatás indítása és URL-címeinek megtekintése |
| Következtetés futtatása | CLI-parancsok | Natív, folyamaton belüli következtetés vagy OpenAI-kompatibilis helyi végpont |

A **vezérlősík** készíti elő a modellt: felderíti, letölti, betölti és kirakja. Az **adatsík** kezeli a következtetést: elküldi a promptot, és fogadja a generált választ. A natív következtetéshez nincs szükség HTTP-kiszolgálóra; külső következtetési SDK esetén az opcionális helyi webszolgáltatást kell használni.

---

## Laborfeladatok

### 1. gyakorlat: Az SDK telepítése

A workshop projektjének függőségi fájlját használd, és ne keverd különböző SDK-generációk kódját. Ellenőrizd a saját projektpéldányodban, hogy ténylegesen mely verziók vannak telepítve.

<details>
<summary><h3>🐍 Python</h3></summary>

A virtuáliskörnyezet létrehozásához és aktiválásához a repository gyökérkönyvtárából futtasd a következő parancsokat:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS vagy Linux rendszeren használd a következőt:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

A jelenlegi csomag neve `foundry-local-sdk`, importálása pedig így történik: `foundry_local_sdk`. A régi `foundry_local` import és konstruktoros inicializálás az örökölt SDK-hoz tartozik; lásd a [migrációs útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

A workshop `package.json` rögzíti a `foundry-local-sdk` 2.5.0-s verziót. A v2-es JavaScript-forrás a [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)alatt található; a régebbi `sdk/js` könyvtár az örökölt megvalósítást ismerteti. Ne keverd a különböző főverziójú csomagok példáit.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Új projekt esetén az [aktuális SDK-referencia](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) a következőt használja: `Microsoft.AI.Foundry.Local`. Fontosak a platformfüggő projektbeállítások, a futásidejű azonosító és az opcionális Linux GPU-függőségek: kövesd ezt a referenciát és a [hivatalos webkiszolgáló-projektet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)a régi WinML-csomagverziók másolása helyett. A [NuGet-csomag oldala](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) felsorolja a közzétett verziókat.

> **Megjegyzés:** A hivatalos minta projektkonfigurációja akár .NET 9-et is megcélozhat. Új projektként való használat előtt ellenőrizd a célverziót, és állítsd át egy támogatott keretrendszerre; az eredményt ellenőrizd a saját platformodon.

</details>

### 2. gyakorlat: A katalógus felfedezése

A **katalógus** az SDK számára elérhető modelleket sorolja fel; ez nem jelenti azt, hogy minden modell le van töltve. Kezdd a nyelvedhez tartozó rövid, gyors útmutatóval az [aktuális SDK-referenciában](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Ez létrehoz egy kezelőt, majd felsorolja a modelleket anélkül, hogy bármelyiket betöltené.

| Nyelv | Inicializálás és katalógus |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, majd `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, végül `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`#, majd `FoundryLocalManager.Instance.GetCatalogAsync()` és `ListModelsAsync()` |

A Python singleton elérése a jelenlegi Python API része. JavaScript 2.5.0-ban használd a visszaadott kezelőt: `create()` , és a munka végeztével szabadítsd fel.

<details>
<summary><h3>🐍 Python</h3></summary>

Mentsd ezt a példát `inspect_catalog.py` néven a `python`könyvtárba, majd futtasd `python inspect_catalog.py` ebből a könyvtárból:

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

**Várható eredmény:** Megjelenik a darabszám és legfeljebb tíz alias. A lista megjelenítése nem tölti le a modelleket. A kezelő akkor is bezárul, ha a listázás sikertelen.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Próbáld ki ezt a teljes JavaScript 2.5.0-s példát a workshop függőségeinek telepítése után. Mentsd `inspect-catalog.mjs` néven a `javascript`könyvtárba, majd futtasd `node inspect-catalog.mjs`:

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

**Várható eredmény:** Látni fogod az aliasok számát, a kiválasztott azonosítót, valamint az adott alias változatainak azonosítóit és elérhető metaadatait. A szám és a mezők eszközönként és katalógusonként eltérnek. Ha ez az alias nem szerepel, válassz egyet a `foundry model list`listából. A katalógus vizsgálata nem tölti le a modellt. Ez a példa a [verziózott JavaScript-modell API-t](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) és a [metaadattípusokat](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

helyen [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)közvetlenül a következő után illeszd be az alábbiakat: `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Futtasd `dotnet run chat` a `csharp`. **Várható eredmény:** A minta folytatása előtt megjelenik a darabszám és legfeljebb tíz alias, majd a kiválasztott modell letöltődik és betöltődik. Ez a kódrészlet a meglévő metódus kiegészítése, nem önálló program.

</details>

A metaadatok különböző nyomvonalak közötti vizsgálatához használd a `foundry model info phi-3.5-mini` és a `foundry model list --variants` metódust, ne a régi `FoundryModelInfo` API mezőire támaszkodj.

### 3. gyakorlat: Letöltés, betöltés és kirakás

Most kövesd végig a modell útját. A **gyorsítótár** lemezen tárolt adatokat jelent; a betöltés a kiválasztott modellt a következtetés futtatásához szükséges futtatókörnyezetbe helyezi. A kirakás felszabadítja a memóriát, de nem törli a gyorsítótárban lévő letöltést.

1. Válassz egy aliast innen: `foundry model list` vagy az SDK katalógusából. Az **alias** olyan rövid név, mint például `phi-4-mini`, `phi-3.5-mini`, vagy `qwen2.5-0.5b`.
2. Szerezd be a modellobjektumot ezzel: `manager.catalog.get_model(alias)` Pythonban, `await manager.catalog.getModel(alias)` JavaScriptben vagy `await catalog.GetModelAsync(alias)` C#.
3. Ellenőrizd, hogy a keresés sikeres volt-e. Szükség esetén töltsd le, majd töltsd be a modellt. Használat után rakd ki, és szabadítsd fel az erőforrásokat.

Teljes csevegési példáért olvasd el a megfelelő workshopmintát: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)vagy [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). A 3. rész végigvezet a futtatásán. A Python- és JavaScript-minta `finally` használja az erőforrások felszabadításához; a C# minta a normál futási útvonalon kirakja a modellt, ezért az adaptálásakor gondoskodj hibabiztos erőforrás-felszabadításról.

| Lépés | Python | JavaScript | C# |
|------|--------|------------|----|
| Letöltés | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Betöltés | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Kirakás | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Ezek egyedi műveletek a 2. lépésben beszerzett modellen, nem önálló programok. A letöltött példány a modell kirakása után is a gyorsítótárban marad, így egy későbbi futtatás újra felhasználhatja.

Először próbáld ki a teljes életciklust a CLI-vel; ha az alias nem érhető el, cseréld le:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Várható eredmény:** A gyorsítótárban lévő modell a kirakása után is szerepel a listán. Az első letöltés időbe telhet. Ezek a parancsok a CLI démonját kezelik; az SDK-alkalmazások a saját folyamaton belüli futtatókörnyezetüket kezelik, és eltérő konfigurációt vagy gyorsítótárhelyet használhatnak. Ne feltételezd, hogy a démon betöltöttmodell-listája megegyezik az SDK-alkalmazás betöltöttmodell-listájával. Lásd a [CLI-referenciát](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Ha ugyanezt az életciklust az SDK-val szeretnéd megvizsgálni, használd az alábbi 5. gyakorlat teljes JavaScript-példáját. A saját kezelőjén keresztül ellenőrzi a gyorsítótárban lévő és betöltött modelleket a művelet előtt és után.

> **Tipp:** Az első letöltés több percig is tarthat, és jelentős lemezterületet igényelhet. Az elérhetőség, a modellméret és a kompatibilis hardver változhat, ezért ne egy rögzített listára hagyatkozz, hanem ellenőrizd az aktuális katalógust. A [upstream projekt](https://github.com/microsoft/Foundry-Local) olyan modellcsaládokat ismertet, mint a GPT-OSS, a Qwen, a DeepSeek, a Mistral és a Phi; nem minden modell vagy változat érhető el minden eszközön.

### 4. gyakorlat: Változatok és hardver megismerése

A **változat** egy adott futtatókörnyezethez vagy eszközhöz előkészített modell. A **végrehajtási szolgáltató** ((EP)) a következtetést olyan hardverhez kapcsolja, mint a CPU, a GPU vagy az NPU. Az alias lehetővé teszi, hogy az SDK kiválasszon egy megfelelő, elérhető változatot; ez nem garantálja, hogy minden konfigurációban egy adott eszközt használ, vagy a legjobb teljesítményt nyújtja.

Futtasd a `foundry model list --variants` és a `foundry model info <alias>` parancsot az elérhető lehetőségek megtekintéséhez. Az SDK-specifikus metaadatokról és kiválasztási metódusokról a telepített verzió referenciájában tájékozódj.

A metaadatok segíthetnek összehasonlítani a modell feladatát, méretét, licencét és elérhető változatait letöltés előtt. Ezeket az adatokat az aktuális katalógusban ellenőrizd; a csevegésre alkalmas modell nem feltétlenül alkalmas beszédátírásra vagy eszközhívásra.

A jelenlegi [következtetési integrációs útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) példái tartalmazzák a végrehajtási szolgáltatók regisztrálását. A hardvertámogatás és a beállítás platformonként és csomagverziónként eltér. Ne feltételezd, hogy külön WinML-csomagra van szükség, vagy hogy egy adott NPU-szolgáltató rendelkezésre áll: ellenőrizd a hivatalos projektkonfigurációt és az eszközödön elérhető szolgáltatókat.

### 5. gyakorlat: Natív következtetés vagy helyi HTTP?

A natív következtetés az alkalmazás folyamatában fut. Jó kiindulópont, ha csak annak az alkalmazásnak van szüksége a modellre. A [natív csevegési útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) mindegyik nyelvhez teljes, aktuális példákat tartalmaz.

A helyi webszolgáltatás OpenAI-kompatibilis REST-végpontot biztosít. Akkor használd, ha egy OpenAI SDK-nak vagy más HTTP-kliensnek kell meghívnia a modellt. Indítsd el a szolgáltatást, mielőtt lekérdezed a hozzárendelt URL-címét, és fűzd hozzá a `/v1` útvonalat az OpenAI-klienshez, ahogy a 3. részben látható. A dinamikusan kiosztott porttal elkerülhető annak feltételezése, hogy egy adott rögzített port szabad.

> **Megjegyzés:** A JavaScript SDK 2.5.0 a natív példában ezt használja: `ChatSession` . A régebbi, közvetlen `ChatClient` elavult, és eltérő válaszformátumot használ. Lásd a [natív csevegési útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Próbáld ki együtt a natív adatfolyamot és az SDK életciklusának vizsgálatát. Mentsd ezt a teljes JavaScript 2.5.0-s példát `native-lifecycle.mjs` néven a `javascript` könyvtárba, majd futtasd `node native-lifecycle.mjs`:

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

**Várható eredmény:** A szöveg darabokban érkezik. A modell kirakása után már nem jelenik meg betöltöttként ennél a kezelőnél, de továbbra is a gyorsítótárban marad. Más modellek is megjelenhetnek a listákban. Ez a példa nem indítja el a webszolgáltatást. Ha az eszközöd további végrehajtásiszolgáltató-beállítást igényel, tekintsd meg a [hivatalos integrációs útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Hibaelhárítás:** A natív generálás jelentős memóriát igényelhet a modell kontextus-gyorsítótárához. Ha a memória lefoglalása nem sikerül, zárj be más, sok memóriát használó alkalmazásokat, vagy próbálj ki egy kisebb modellt, például `qwen2.5-0.5b`, az alias módosításával. Az eredmények és a memóriaigény modellenként és eszközönként eltérő.

Python és C# a tanulók végigkövethetik a teljes példákat a [natív csevegési útmutatóban](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), majd összehasonlíthatják az eredményeket a 3. rész HTTP-példájával.

### 6. gyakorlat: Modellverziók és katalógusfrissítések ellenőrzése

Az elérhető modellek katalógusa idővel változik. A JavaScript 2.5.0-s katalógusgyakorlatában a következőket add hozzá, miután lekérted `model` azért, hogy összehasonlítsd a kiválasztott változatot a katalógus legújabb, megfelelő verziójával:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Várt eredmény:** Az azonosítók megegyezhetnek vagy eltérhetnek. Ez az SDK katalógus-metaadatait ellenőrzi; nem kényszeríti ki a frissítést, a letöltést, a betöltést vagy a modell frissítését. Mielőtt másik verziót választanál, ellenőrizd a változatot, a méretet, a licencet és a hardverrel való kompatibilitást. A metódus dokumentációja a [verziózott katalógus forrásában](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

A régi Python `refresh_catalog()`, `is_model_upgradeable()`, valamint a `upgrade_model()` példák egy elavult API-hoz tartoznak. Explicit frissítés vagy verzióváltás megkísérlése előtt ellenőrizd a telepített verzióhoz tartozó [aktuális referenciát](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) és migrációs útmutatót; ez a gyakorlat nem állítja, hogy létezik ezzel egyenértékű nyilvános művelet ellenőrzött API nélkül.

### 7. gyakorlat: Gondolkodó modell összehasonlítása

Próbálj ki egy második, az eszközödön elérhető csevegőmodell-aliast. Ha a katalógus felkínálja a `phi-4-mini-reasoning` hardveredhez megfelelő változatot, hasonlítsd össze egy másik elérhető csevegőmodellel, ugyanazt a matematikai kérdést használva. A Microsoft [modellkártyája](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ismerteti, hogy a modell a matematikai gondolkodásra összpontosít.

Például, miután ellenőrizted az aliasokat itt: `foundry model list`, futtasd külön az alábbiakat:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Várt eredmény:** Hasonlítsd össze a válaszokat a 391-gyel, és figyeld meg a válaszidőt, valamint a kimenet hosszát. A modellek eltérő vagy helytelen válaszokat adhatnak. Egy gondolkodó modell modellspecifikus jelölőket is tartalmazhat; ne feltételezd, hogy minden modell megjeleníti a gondolatmenetet, vagy ugyanazokat a címkéket használja. Ha a gondolkodó modell aliasa nem érhető el, inkább hasonlíts össze két elérhető csevegőmodellt.

Ha egy modell nem található vagy nem töltődik be, listázd újra a katalógust, és próbálj ki egy kompatibilis változatot. Mielőtt módosítanád a hardverbeállításokat, ellenőrizd a [parancssori felület referenciáját](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) és a telepített verziódhoz tartozó SDK-referenciát.

---

## Fontos tudnivalók

| Fogalom | A tanultak |
|---------|------------------|
| Katalógus és gyorsítótár | Az elérhető modellek és a letöltött modellek külön listák. |
| Életciklus | Felfedezés → letöltés → betöltés → használat → eltávolítás a memóriából. |
| Aliások | A rövid nevek megkönnyítik a megfelelő, elérhető hardverváltozat kiválasztását. |
| Natív és REST | A folyamaton belüli következtetéshez nincs szükség webszolgáltatásra; az OpenAI-kompatibilis kliensek használhatják az opcionális helyi végpontot. |
| Verziók | Az SDK különböző generációi eltérő API-kat használnak; a telepített csomagodhoz illő példákat használd. |

## Források

- [Aktuális SDK-referencia](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-migrációs útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Következtetési SDK-integráció](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natív csevegési kiegészítések](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Következő lépések

Folytasd ezzel: [3. rész: Az SDK használata az OpenAI-val](part3-sdk-and-apis.md) egy OpenAI-kliens helyi modellhez csatlakoztatásához.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->