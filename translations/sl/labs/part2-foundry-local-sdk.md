![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 2. del: Poglobljen pregled SDK-ja Foundry Local

> **Cilj:** Uporabite SDK Foundry Local za odkrivanje in upravljanje lokalnih modelov ter spoznajte, kdaj uporabiti lokalno spletno storitev.

## Pregled

V 1. delu ste za raziskovanje modelov uporabili vmesnik ukazne vrstice Foundry Local (CLI) Zdaj lahko enako delo opravite iz aplikacije z uporabo kompleta za razvoj programske opreme (SDK). SDK si predstavljajte kot del aplikacije, ki pripravi model; vaša koda za klepet ga lahko nato uporabi za odgovarjanje na vprašanja.

Raziščite življenjski cikel modela v Pythonu, JavaScriptu ali C#. Izberite en jezik in vaje opravljajte v svojem tempu. Dokumentacija [trenutnega SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) je avtoritativen vir za celoten API.

## Učni cilji

Ob koncu te praktične vaje boste znali:

- Pojasniti razliko med CLI-jem in SDK-jem.
- Inicializirati upravljalnik in poiskati modele v njegovem katalogu.
- Opisati razliko med prenosom, nalaganjem in razlaganjem modela.
- Pojasniti vzdevke, različice strojne opreme in izvajalne ponudnike.
- Izbirati med izvajanjem sklepanja v procesu in izbirno lokalno spletno storitvijo.

---

## Predpogoji

Dokončajte [1. del](part1-getting-started.md). Za primere na delavnici uporabite Python 3.11–3.14, Node.js 22 ali novejši oziroma SDK .NET 10. Razpon za Python upošteva tudi odvisnost Agent Framework, uporabljeno v poznejših vajah.

CLI je uporaben za raziskovanje kataloga, vendar trenutni SDK ne zahteva, da je CLI nameščen v napravi končnega uporabnika aplikacije. Za začetni prenos paketov, modelov in po potrebi izvajalnih ponudnikov potrebujete dostop do interneta.

> **Opomba:** Projekt C# je namenjen .NET 10, izdaji z dolgoročno podporo. Podpora za .NET 9 se je končala 10. novembra 2026; glejte [življenjski cikel .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Pojem: SDK in CLI

Obe orodji upravljata lokalne modele, vendar služita različnim potrebam. CLI uporabljajte interaktivno; SDK pa takrat, ko mora vaš program sam upravljati modele.

| Opravilo | CLI | SDK |
|------|-----|-----|
| Odkrivanje modelov | `foundry model list` | Brskanje po katalogu upravljalnika |
| Prenos modela | `foundry model download <alias>` | Prenos prek objekta modela |
| Pregled strežnika | `foundry server status` | Zagon izbirne spletne storitve in ogled njenih URL-jev |
| Izvajanje sklepanja | Ukazi CLI-ja | Izvajanje sklepanja v izvornem procesu ali lokalna končna točka, združljiva z OpenAI |

Ravnina **za upravljanje** pripravi model: odkrije, prenese, naloži in razloži ga. Ravnina **za podatke** skrbi za izvajanje sklepanja: pošiljanje poziva in prejemanje ustvarjenega odgovora. Za izvajanje sklepanja v izvornem procesu strežnik HTTP ni potreben; zunanji SDK za sklepanje pa uporablja izbirno lokalno spletno storitev.

---

## Vaje

### Vaja 1: Namestitev SDK-ja

Uporabite datoteko z odvisnostmi projekta za delavnico, namesto da bi združevali kodo iz različnih generacij SDK-ja. V datotekah v svojem delovnem izvodu preverite dejansko nameščene različice.

<details>
<summary><h3>🐍 Python</h3></summary>

V korenski mapi repozitorija ustvarite in aktivirajte navidezno okolje:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V sistemu macOS ali Linux uporabite:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Trenutni paket je `foundry-local-sdk`, uvožen kot `foundry_local_sdk`. Starejša `foundry_local` uvoz in inicializacija z ustvarjalnikom sodita v zastareli SDK; glejte [vodnik za selitev](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

V delavnici uporabljeni paket `package.json` je različice `foundry-local-sdk` 2.5.0. Izvorna koda JavaScripta v2 je v mapi [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); starejši `sdk/js` imenik opisuje zastarelo izvedbo. Ne mešajte primerov iz različnih glavnih različic paketa.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Za nov projekt [trenutna dokumentacija SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) uporablja `Microsoft.AI.Foundry.Local`. Pomembne so nastavitve projekta, specifične za platformo, identifikator izvajalnega okolja in izbirne odvisnosti za grafični procesor v Linuxu: upoštevajte to dokumentacijo in [uradni projekt spletnega strežnika](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), namesto da bi kopirali zastarel razpon različic paketa WinML. Na [strani paketa NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) so navedene objavljene različice.

> **Opomba:** Konfiguracija projekta v uradnem vzorcu je lahko še vedno namenjena za .NET 9. Preden vzorec uporabite kot osnovo za nov projekt, preverite ciljno ogrodje in ga prilagodite podprtemu ogrodju; rezultat preverite na svoji platformi.

</details>

### Vaja 2: Raziskovanje kataloga

Katalog **modelov** navaja modele, ki so na voljo SDK-ju; to ne pomeni, da je bil vsak model prenesen. Začnite s kratkim hitrim vodnikom za svoj jezik v [trenutni dokumentaciji SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Ustvari upravljalnik in izpiše modele, ne da bi katerega naložil.

| Jezik | Inicializacija in katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, nato `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, nato `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, nato `FoundryLocalManager.Instance.GetCatalogAsync()` in `ListModelsAsync()` |

Dostop do singletona v Pythonu je del trenutnega API-ja za Python. V JavaScriptu 2.5.0 uporabite upravljalnik, ki ga vrne `create()` in ga po končanem delu sprostite.

<details>
<summary><h3>🐍 Python</h3></summary>

Ta primer shranite kot `inspect_catalog.py` v `python`, nato ga zaženite `python inspect_catalog.py` iz tega imenika:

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

**Pričakovani rezultat:** Prikažeta se število in do deset vzdevkov. Ta izpis ne prenese nobenega modela. Upravljalnik se zapre tudi, če izpis spodleti.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Ko namestite odvisnosti za delavnico, preizkusite ta celoten primer v JavaScriptu 2.5.0. Shranite ga kot `inspect-catalog.mjs` v `javascript`, nato ga zaženite `node inspect-catalog.mjs`:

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

**Pričakovani rezultat:** Videli boste število vzdevkov, izbrani ID ter ID-je in razpoložljive metapodatke različic tega vzdevka. Število in polja se razlikujejo glede na napravo in katalog. Če tega vzdevka ni na voljo, izberite enega iz `foundry model list`. Pregled kataloga ne prenese modela. Ta primer sledi [različici API-ja za modele v JavaScriptu](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) in [vrstam metapodatkov](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

V datoteki [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), takoj za `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

zaženite `dotnet run chat` iz `csharp`. **Pričakovani rezultat:** Število in do deset vzdevkov se prikažejo, preden se v vzorcu nadaljuje prenos in nalaganje izbranega modela. Ta izsek je dodatek obstoječi metodi, ne samostojen program.

</details>

Za pregled metapodatkov v različnih sledovih uporabite `foundry model info phi-3.5-mini` in `foundry model list --variants` ne da bi se zanašali na polja iz starega API-ja `FoundryModelInfo` .

### Vaja 3: Prenos, nalaganje in razlaganje

Zdaj sledite poti modela. Predpomnilnik **je shramba na disku; nalaganje premakne izbrani model v izvajalno okolje za izvajanje sklepanja. Razlaganje sprosti model iz pomnilnika, vendar prenosa iz predpomnilnika ne izbriše.** Izberite vzdevek iz

1. ali kataloga SDK-ja. Vzdevek `foundry model list` je kratko ime, kot je **Vzdevek** je kratko ime, na primer `phi-4-mini`, `phi-3.5-mini`, ali `qwen2.5-0.5b`.
2. Pridobite objekt modela z uporabo `manager.catalog.get_model(alias)` v Pythonu, `await manager.catalog.getModel(alias)` v JavaScriptu ali `await catalog.GetModelAsync(alias)` v C#.
3. Preverite, ali je bil model uspešno poiskan. Po potrebi ga prenesite in nato naložite. Po uporabi ga razložite in počistite vire.

Za celoten primer klepeta preberite ustrezni vzorec z delavnice: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)ali [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). V 3. delu boste spoznali, kako ga zagnati. Vzorca za Python in JavaScript za čiščenje uporabljata `finally` ; vzorec za C# model razloži ob običajnem poteku, zato pri prilagoditvi dodajte varno čiščenje ob napakah.

| Korak | Python | JavaScript | C# |
|------|--------|------------|----|
| Prenos | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Nalaganje | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Razlaganje | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

To so posamezna opravila za model, ki ste ga pridobili v 2. koraku, ne samostojni programi. Prenesena kopija po razlaganju ostane v predpomnilniku, zato jo je mogoče uporabiti pri naslednjem zagonu.

Najprej preizkusite celoten življenjski cikel s CLI-jem; če vzdevek ni na voljo, ga zamenjajte:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Pričakovani rezultat:** Model ostane naveden v predpomnilniku tudi po razlaganju. Prvi prenos lahko traja nekaj časa. Ti ukazi upravljajo demon CLI-ja; aplikacije, ki uporabljajo SDK, upravljajo lastno izvajalno okolje v procesu in imajo lahko drugačno konfiguracijo ali lokacije predpomnilnika. Ne predpostavljajte, da je seznam naloženih modelov demona enak seznamu naloženih modelov v aplikaciji SDK. Glejte [referenco za CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Za prikaz istega življenjskega cikla v SDK-ju uporabite celoten primer za JavaScript v spodnji 5. vaji. Pred in po operaciji prek lastnega upravljalnika preveri predpomnjene in naložene modele.

> **Namig:** Prvi prenos lahko traja več minut in zahteva veliko prostora na disku. Razpoložljivost, velikost modela in združljiva strojna oprema se lahko spreminjajo, zato preverite aktualni katalog, namesto da bi se zanašali na nespremenljiv seznam. Projekt [v zgornjem toku](https://github.com/microsoft/Foundry-Local) opisuje družine modelov, med drugim GPT-OSS, Qwen, DeepSeek, Mistral in Phi; vsi modeli in različice niso na voljo na vsaki napravi.

### Vaja 4: Razumevanje različic in strojne opreme

Različica **je model, pripravljen za določeno izvajalno okolje ali napravo. Izvajalni ponudnik** poveže izvajanje sklepanja s strojno opremo, kot so CPE, GPE ali NPE. SDK lahko z vzdevkom izbere ustrezno razpoložljivo različico; to pa ne zagotavlja določene naprave ali najboljše zmogljivosti v vsaki konfiguraciji. **izvajalni ponudnik** (EP) poveže izvajanje sklepanja s strojno opremo, kot so CPE, GPE ali NPE. Vzdevek SDK-ju omogoča izbiro ustrezne razpoložljive različice; ne zagotavlja pa določene naprave ali najboljše zmogljivosti v vsaki konfiguraciji.

Zaženite `foundry model list --variants` in `foundry model info <alias>` za pregled razpoložljivih možnosti. Za metapodatke in načine izbire, specifične za SDK, glejte dokumentacijo za nameščeno različico.

Metapodatki vam lahko pred prenosom pomagajo primerjati nalogo modela, velikost, licenco in razpoložljive različice. Te podrobnosti preverite v aktualnem katalogu; model, primeren za klepet, ni nujno primeren za prepisovanje govora ali klicanje orodij.

Trenutni [vodnik za integracijo izvajanja sklepanja](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) v primerih vključuje registracijo izvajalnih ponudnikov. Podpora strojne opreme in nastavitev se razlikujeta glede na platformo in različico paketa. Ne predpostavljajte, da je potreben ločen paket WinML ali da je na voljo določen ponudnik NPE: preverite uradno konfiguracijo projekta in ponudnike, ki so na voljo v vaši napravi.

### Vaja 5: Izvajanje sklepanja v procesu ali prek lokalnega HTTP-ja?

Izvajanje sklepanja v izvornem procesu poteka znotraj procesa aplikacije. To je dobro izhodišče, če model potrebuje samo ta aplikacija. Vodnik [za izvorni klepet](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) vsebuje celovite aktualne primere za vsak jezik.

Lokalna spletna storitev ponuja končno točko REST, združljivo z OpenAI. Uporabite jo, kadar mora model priklicati SDK OpenAI ali drug odjemalec HTTP. Storitev zaženite, preden odčitate dodeljeni URL, in dodajte `/v1` za odjemalca OpenAI, kot je prikazano v 3. delu. Dinamično dodeljena vrata preprečijo predpostavko, da so določena vrata prosta.

> **Opomba:** SDK za JavaScript 2.5.0 za spodnji primer izvajanja v izvornem procesu uporablja `ChatSession` . Njegov starejši neposredni `ChatClient` je opuščen in uporablja drugačno obliko odgovora. Glejte [vodnik za izvorni klepet](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Preizkusite pretočno izvajanje v izvornem procesu in pregled življenjskega cikla SDK-ja skupaj. Ta celoten primer za JavaScript 2.5.0 shranite kot `native-lifecycle.mjs` v `javascript` in zaženite `node native-lifecycle.mjs`:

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

**Pričakovani rezultat:** Besedilo prihaja v kosih. Po razlaganju upravljalnik modela ne prikazuje več kot naloženega, vendar model ostane v predpomnilniku. Na seznamih so lahko prikazani tudi drugi modeli. Ta primer ne zažene spletne storitve. Če vaša naprava potrebuje dodatno nastavitev izvajalnega ponudnika, glejte [uradni vodnik za integracijo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Odpravljanje težav:** Ustvarjanje z izvajanjem v izvornem okolju lahko zahteva precej pomnilnika za predpomnilnik konteksta modela. Če dodelitev pomnilnika ne uspe, zaprite druge pomnilniško zahtevne aplikacije ali poskusite z manjšim modelom, na primer `qwen2.5-0.5b`, tako da spremenite vzdevek. Rezultati in zahteve glede pomnilnika se razlikujejo glede na model in napravo.

Učenci, ki uporabljajo Python in C# lahko sledijo celotnim primerom v [izvirnem vodniku za klepet](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), nato pa rezultate primerjajo s svojim vzorcem HTTP iz 3. dela.

### Vaja 6: Preverite različice modelov in posodobitve kataloga

Katalog razpoložljivih modelov se sčasoma spreminja. V vaji s katalogom JavaScript 2.5.0 dodajte naslednje po pridobitvi `model` za primerjavo izbrane različice z najnovejšo ujemajočo se različico v katalogu:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Pričakovani rezultat:** ID-ji se lahko ujemajo ali razlikujejo. S tem preverite metapodatke kataloga SDK-ja; ne sproži osvežitve, prenosa, nalaganja ali nadgradnje modela. Pred izbiro druge različice preglejte različico, velikost, licenco in združljivost s strojno opremo. Metoda je opisana v [viru kataloga z različicami](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Stari Python `refresh_catalog()`, `is_model_upgradeable()`in `upgrade_model()` primeri spadajo v zastareli API. Pred poskusom izrecne osvežitve ali nadgradnje preverite [trenutno referenco](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) in vodnik za migracijo; ta vaja ne trdi, da obstaja enakovredna javna operacija, če API ni preverjen.

### Vaja 7: Primerjajte model za sklepanje

Preizkusite drugi vzdevek klepetalnega modela, ki je na voljo v vaši napravi. Če katalog ponuja `phi-4-mini-reasoning` za vašo strojno opremo, ga primerjajte z drugim razpoložljivim klepetalnim modelom z uporabo istega matematičnega vprašanja. Microsoftova [kartica modela](https://huggingface.co/microsoft/Phi-4-mini-reasoning) opisuje njegovo osredotočenost na matematično sklepanje.

Na primer, ko preverite vzdevke v `foundry model list`, zaženite naslednje ločeno:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Pričakovani rezultat:** Primerjajte odgovore z rezultatom 391 ter opazujte čas odziva in dolžino izhoda. Modeli lahko podajo različne ali napačne odgovore. Model za sklepanje lahko vključuje oznake, značilne za ta model; ne predpostavljajte, da vsi modeli razkrivajo sklepanje ali uporabljajo iste oznake. Če vzdevek modela za sklepanje ni na voljo, namesto tega primerjajte dva razpoložljiva klepetalna modela.

Če modela ni mogoče najti ali naložiti, znova izpišite katalog in poskusite z združljivo različico. Preverite [referenco CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) in referenco SDK-ja za nameščeno različico, preden spremenite nastavitve strojne opreme.

---

## Ključne ugotovitve

| Pojem | Kaj ste se naučili |
|---------|------------------|
| Katalog in predpomnilnik | Razpoložljivi modeli in preneseni modeli so različna seznama. |
| Življenjski cikel | Odkrijte → prenesite → naložite → uporabite → razložite. |
| Vzdevki | Kratka imena pomagajo izbrati ustrezno različico za razpoložljivo strojno opremo. |
| Izvorno izvajanje in REST | Sklepanje v istem procesu ne zahteva spletne storitve; odjemalci, združljivi z OpenAI, uporabljajo neobvezno lokalno končno točko. |
| Različice | Različne generacije SDK-ja imajo različne API-je; uporabite primere, ki ustrezajo nameščenemu paketu. |

## Viri

- [Trenutna referenca SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Vodnik za migracijo SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integracija SDK-ja za sklepanje](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Dopolnjevanje izvornega klepeta](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Naslednji koraki

Nadaljujte na [3. del: Uporaba SDK-ja z OpenAI](part3-sdk-and-apis.md) za povezavo odjemalca OpenAI z lokalnim modelom.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->