![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 2. dio: Detaljan pregled SDK-a za Foundry Local

> **Cilj:** Upotrijebite SDK za Foundry Local da biste otkrivali lokalne modele i upravljali njima te razumjeli kada upotrijebiti lokalnu web-uslugu.

## Pregled

U 1. dijelu upotrijebili ste sučelje naredbenog retka za Foundry Local (CLI) za istraživanje modela. Sada isti posao možete obavljati iz aplikacije pomoću kompleta za razvoj softvera (SDK). SDK je dio vaše aplikacije koji priprema model; vaš ga kod za razgovor zatim može upotrijebiti za odgovaranje na pitanja.

Istražit ćete životni ciklus modela u Pythonu, JavaScriptu ili C#. Odaberite jedan jezik i rješavajte vježbe vlastitim tempom. Mjerodavan izvor za cjelokupan API jest [aktualna referenca za SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .

## Ciljevi učenja

Do kraja ove radionice moći ćete:

- Objasniti razliku između CLI-ja i SDK-a.
- Inicijalizirati upravitelj i pronaći modele u njegovu katalogu.
- Opisati razliku između preuzimanja, učitavanja i rasterećivanja modela.
- Objasniti pseudonime, hardverske varijante i izvršne pružatelje.
- Odabrati između izvornog zaključivanja i neobavezne lokalne web-usluge.

---

## Preduvjeti

Dovršite [1. dio](part1-getting-started.md). Za primjere s radionice upotrijebite Python 3.11–3.14, Node.js 22 ili noviji ili .NET 10 SDK. Raspon za Python uzima u obzir i ovisnost o Agent Frameworku koja se upotrebljava u kasnijim vježbama.

CLI je koristan za istraživanje kataloga, ali aktualni SDK ne zahtijeva CLI na uređaju krajnjeg korisnika aplikacije. Potreban vam je pristup internetu za početno preuzimanje paketa, modela i, po potrebi, izvršnih pružatelja.

> **Napomena:** Radionički projekt u C# cilja na .NET 10, izdanje s dugoročnom podrškom. Podrška za .NET 9 završila je 10. studenoga 2026.; pogledajte [životni ciklus .NET-a](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Pojam: SDK i CLI

Oba alata upravljaju lokalnim modelima, ali služe različitim potrebama. CLI upotrebljavajte interaktivno, a SDK kada vaš program treba sam upravljati modelima.

| Zadatak | CLI | SDK |
|------|-----|-----|
| Otkrivanje modela | `foundry model list` | Pregledavanje kataloga upravitelja |
| Preuzimanje modela | `foundry model download <alias>` | Preuzimanje putem objekta modela |
| Pregled poslužitelja | `foundry server status` | Pokretanje neobavezne web-usluge i čitanje njezinih URL-ova |
| Pokretanje zaključivanja | Naredbe CLI-ja | Izvorno zaključivanje u procesu ili lokalna krajnja točka kompatibilna s OpenAI-jem |

U **upravljačkoj ravnini** priprema se model: otkriva se, preuzima, učitava i rasterećuje. U **podatkovnoj ravnini** obrađuje se zaključivanje: šalje se upit i prima generirani odgovor. Za izvorno zaključivanje nije potreban HTTP poslužitelj; vanjski SDK za zaključivanje upotrebljava neobaveznu lokalnu web-uslugu.

---

## Vježbe

### Vježba 1: Instaliranje SDK-a

Upotrijebite datoteku ovisnosti projekta s radionice, umjesto da kombinirate kod iz različitih generacija SDK-a. Provjerite datoteke u svojoj kopiji projekta da biste saznali koje su verzije stvarno instalirane.

<details>
<summary><h3>🐍 Python</h3></summary>

U korijenskom direktoriju repozitorija stvorite virtualno okruženje i aktivirajte ga:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

U sustavima macOS ili Linux upotrijebite:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Aktualni paket zove se `foundry-local-sdk`, a uvozi se kao `foundry_local_sdk`. Stariji `foundry_local` uvoz i pokretanje konstruktorom pripadaju zastarjelom SDK-u; pogledajte [vodič za migraciju](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Radionica `package.json` zaključava verziju `foundry-local-sdk` 2.5.0. Izvorni kod JavaScripta v2 nalazi se u [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); stariji `sdk/js` direktorij opisuje zastarjelu implementaciju. Nemojte miješati primjere iz različitih glavnih verzija paketa.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Za novi projekt [aktualna referenca za SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) upotrebljava `Microsoft.AI.Foundry.Local`. Važne su postavke projekta specifične za platformu, identifikator ciljnog okruženja i neobavezne ovisnosti za GPU u Linuxu: slijedite tu referencu i [službeni projekt web-poslužitelja](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), umjesto da kopirate zastarjeli raspon paketa WinML. Na [stranici paketa NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) navedene su objavljene verzije.

> **Napomena:** Konfiguracija projekta službenog primjera možda cilja na .NET 9. Prije nego što ga upotrijebite kao predložak za novi projekt, provjerite ciljni okvir i prilagodite ga podržanom okviru; provjerite rezultat na svojoj platformi.

</details>

### Vježba 2: Istraživanje kataloga

Katalog **navodi** modele dostupne SDK-u; to ne znači da je svaki model preuzet. Započnite kratkim vodičem za brzi početak za svoj jezik u [aktualnoj referenci za SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Njime se stvara upravitelj i navode modeli, a da se nijedan ne učitava.

| Jezik | Inicijalizacija i katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, zatim `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, zatim `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, zatim `FoundryLocalManager.Instance.GetCatalogAsync()` i `ListModelsAsync()` |

Pristup singletonu u Pythonu dio je aktualnog API-ja za Python. U JavaScriptu 2.5.0 upotrijebite upravitelj koji vraća `create()` i po dovršetku ga oslobodite.

<details>
<summary><h3>🐍 Python</h3></summary>

Spremite ovaj primjer kao `inspect_catalog.py` u `python`, a zatim ga pokrenite `python inspect_catalog.py` iz tog direktorija:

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

**Očekivani rezultat:** Prikazuju se broj i do deset pseudonima. Ovim se ispisom ne preuzima nijedan model. Upravitelj se zatvara čak i ako ispis ne uspije.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Isprobajte ovaj cjeloviti primjer za JavaScript 2.5.0 nakon instaliranja ovisnosti radionice. Spremite ga kao `inspect-catalog.mjs` u `javascript`, a zatim ga pokrenite `node inspect-catalog.mjs`:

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

**Očekivani rezultat:** Vidjet ćete broj pseudonima, odabrani ID te ID-ove i dostupne metapodatke za varijante tog pseudonima. Broj i polja ovise o uređaju i katalogu. Ako tog pseudonima nema, odaberite neki iz `foundry model list`. Pregled kataloga ne preuzima model. Ovaj primjer slijedi [verzionirani JavaScript API za modele](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) i [vrste metapodataka](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

U [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), umetnite sljedeće odmah nakon `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Pokrenite `dotnet run chat` iz `csharp`. **Očekivani rezultat:** Prije nego što se uzorak nastavi s preuzimanjem i učitavanjem odabranog modela, prikazuju se broj i do deset pseudonima. Ovaj je isječak dodatak postojećoj metodi, a ne samostalan program.

</details>

Za pregled metapodataka na različitim stazama upotrijebite `foundry model info phi-3.5-mini` i `foundry model list --variants` bez oslanjanja na polja iz starog `FoundryModelInfo` API-ja.

### Vježba 3: Preuzimanje, učitavanje i rasterećivanje

Sada pratite put modela. Predmemorija **je pohrana na disku; učitavanjem se odabrani model premješta u okruženje izvođenja radi zaključivanja. Rasterećivanjem se oslobađa memorija, no preuzeti model ne briše se iz predmemorije.** Odaberite pseudonim iz

1. ili kataloga SDK-a. Pseudonim `foundry model list` je kratki naziv, primjerice **, ili** Dohvatite objekt modela pomoću `phi-4-mini`, `phi-3.5-mini`u Pythonu, `qwen2.5-0.5b`.
2. u JavaScriptu ili `manager.catalog.get_model(alias)` u C `await manager.catalog.getModel(alias)` Provjerite je li dohvat uspio. Ako je potrebno, preuzmite model, a zatim ga učitajte. Nakon uporabe rasteretite ga i očistite resurse. `await catalog.GetModelAsync(alias)` C#.
3. Za cjelovit primjer razgovora pročitajte odgovarajući uzorak s radionice:

, ili [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs). U 3. dijelu vodi se postupak pokretanja. Uzorci za Python i JavaScript upotrebljavaju [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)za čišćenje; uzorak za C `finally` rasterećuje model u uobičajenom tijeku izvođenja, pa pri prilagodbi dodajte čišćenje koje sigurno obrađuje pogreške.# Korak

| Python | JavaScript | C | Preuzimanje# |
|------|--------|------------|----|
| Učitavanje | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Rasterećivanje | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| To su pojedinačne operacije nad modelom koji ste dohvatili u 2. koraku, a ne samostalni programi. Preuzeta kopija ostaje u predmemoriji i nakon rasterećivanja, pa je možete ponovno upotrijebiti pri sljedećem pokretanju. | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Najprije isprobajte cijeli životni ciklus pomoću CLI-ja; zamijenite pseudonim ako nije dostupan:

Očekivani rezultat

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Predmemorirani model i dalje je naveden nakon rasterećivanja. Prvo preuzimanje može potrajati. Te naredbe upravljaju demonom CLI-ja; aplikacije koje upotrebljavaju SDK upravljaju vlastitim okruženjem izvođenja u procesu i mogu imati drukčiju konfiguraciju ili lokacije predmemorije. Nemojte pretpostaviti da je popis učitanih modela demona isti kao popis učitanih modela aplikacije koja upotrebljava SDK. Pogledajte:** referencu za CLI [Za prikaz istog životnog ciklusa iz perspektive SDK-a upotrijebite cjeloviti primjer za JavaScript u 5. vježbi u nastavku. Prije i nakon operacije provjerava predmemorirane i učitane modele putem vlastitog upravitelja.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Savjet

> **Prvo preuzimanje može potrajati nekoliko minuta i zauzeti mnogo prostora na disku. Dostupnost, veličina modela i kompatibilni hardver mogu se mijenjati, stoga provjerite aktualni katalog umjesto da se oslanjate na fiksni popis. U:** uzvodnom projektu [opisane su obitelji modela, uključujući GPT-OSS, Qwen, DeepSeek, Mistral i Phi; nije svaki model ni svaka varijanta dostupna na svakom uređaju.](https://github.com/microsoft/Foundry-Local) Vježba 4: Razumijevanje varijanti i hardvera

### Varijanta

je model pripremljen za određeno okruženje izvođenja ili uređaj. Izvršni pružatelj **EP** povezuje zaključivanje s hardverom, primjerice CPU-om, GPU-om ili NPU-om. SDK može odabrati odgovarajuću dostupnu varijantu na temelju pseudonima; to ne jamči određeni uređaj ni najbolje performanse u svakoj konfiguraciji. **Pokrenite** (i) da biste pregledali dostupne mogućnosti. Za metapodatke i načine odabira specifične za SDK pogledajte referencu za instaliranu verziju.

Metapodaci vam mogu pomoći da prije preuzimanja usporedite zadatak, veličinu, licencu i dostupne varijante modela. Te pojedinosti provjerite u aktualnom katalogu; model prikladan za razgovor nije nužno prikladan za transkripciju govora ili pozivanje alata. `foundry model list --variants` Aktualni `foundry model info <alias>` vodič za integraciju zaključivanja

u primjerima uključuje registraciju izvršnog pružatelja. Podrška za hardver i postavljanje razlikuju se ovisno o platformi i verziji paketa. Nemojte pretpostavljati da postoji zaseban paket WinML ni da je prisutan određeni pružatelj za NPU: provjerite konfiguraciju službenog projekta i dostupne pružatelje na svojem uređaju.

Vježba 5: Izvorno zaključivanje ili lokalni HTTP? [Izvorno zaključivanje odvija se u procesu aplikacije. Dobar je početak kada samo toj aplikaciji treba model. Cjelovite aktualne primjere za svaki jezik nudi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) izvorni vodič za razgovor

### .

Lokalna web-usluga izlaže krajnju točku REST kompatibilnu s OpenAI-jem. Upotrijebite je kada SDK za OpenAI ili neki drugi HTTP klijent treba pozivati model. Pokrenite uslugu prije nego što pročitate URL koji joj je dodijeljen, a zatim dodajte [za klijent OpenAI, kao što je prikazano u 3. dijelu. Dinamički dodijeljen priključak izbjegava pretpostavku da je fiksni priključak slobodan.](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) Napomena

SDK za JavaScript 2.5.0 upotrebljava `/v1` za izvorni primjer u nastavku. Njegova starija izravna metoda

> **zastarjela je i ima drukčiji oblik odgovora. Pogledajte:** izvorni vodič za razgovor `ChatSession` Isprobajte izvorno strujanje i pregled životnog ciklusa SDK-a zajedno. Spremite ovaj cjeloviti primjer za JavaScript 2.5.0 kao `ChatClient` u [i pokrenite](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Očekivani rezultat `native-lifecycle.mjs` Tekst pristiže u dijelovima. Nakon rasterećivanja model se više ne prikazuje kao učitan putem ovog upravitelja, ali ostaje u predmemoriji. Na popisima se mogu pojaviti i drugi modeli. Ovaj primjer ne pokreće web-uslugu. Ako je za vaš uređaj potrebno dodatno postavljanje izvršnog pružatelja, pogledajte `javascript` službeni vodič za integraciju `node native-lifecycle.mjs`:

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

**.:** Tekst pristiže u dijelovima. Nakon rasterećivanja model se više ne prikazuje kao učitan putem ovog upravitelja, ali ostaje u predmemoriji. Na popisima se mogu pojaviti i drugi modeli. Ovaj primjer ne pokreće web-uslugu. Ako je za vaš uređaj potrebno dodatno postavljanje izvršnog pružatelja, pogledajte [službeni vodič za integraciju](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Otklanjanje poteškoća:** Izvorno generiranje može zahtijevati znatnu količinu memorije za predmemoriju konteksta modela. Ako alokacija ne uspije, zatvorite druge aplikacije koje intenzivno koriste memoriju ili isprobajte manji model, kao što je `qwen2.5-0.5b`, promjenom pseudonima. Rezultati i zahtjevi za memorijom razlikuju se ovisno o modelu i uređaju.

Python i C# polaznici mogu pratiti cjelovite primjere u [vodiču za izvorni chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), a zatim usporediti rezultate sa svojim HTTP primjerom iz 3. dijela.

### Vježba 6: Provjera verzija modela i ažuriranja kataloga

Dostupni katalog modela mijenja se s vremenom. U vježbi s katalogom JavaScript 2.5.0 dodajte sljedeće nakon dohvaćanja `model` da biste usporedili odabranu varijantu s najnovijom odgovarajućom verzijom u katalogu:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Očekivani ishod:** ID-jevi mogu biti jednaki ili različiti. Time se provjeravaju metapodaci kataloga SDK-a; ne pokreće se prisilno osvježavanje, preuzimanje, učitavanje ni nadogradnja modela. Prije odabira druge verzije provjerite varijantu, veličinu, licencu i kompatibilnost s hardverom. Metoda je opisana u [izvoru kataloga s verzijama](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Stari Python `refresh_catalog()`, `is_model_upgradeable()`, kao i `upgrade_model()` primjeri pripadaju zastarjelom API-ju. Prije pokušaja izričitog osvježavanja ili nadogradnje provjerite [aktualnu referentnu dokumentaciju](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) i vodič za migraciju za instaliranu verziju; ova vježba ne tvrdi da postoji istovjetna javna operacija bez provjerenog API-ja.

### Vježba 7: Usporedba modela za zaključivanje

Isprobajte drugi pseudonim modela za chat dostupan na vašem uređaju. Ako katalog nudi `phi-4-mini-reasoning` za vaš hardver, usporedite ga s drugim dostupnim modelom za chat koristeći isto matematičko pitanje. Microsoftova [kartica modela](https://huggingface.co/microsoft/Phi-4-mini-reasoning) opisuje njegovu usmjerenost na matematičko zaključivanje.

Na primjer, nakon provjere pseudonima u `foundry model list`, pokrenite sljedeće zasebno:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Očekivani ishod:** Usporedite odgovore s 391 i obratite pozornost na vrijeme odgovora i duljinu izlaza. Modeli mogu dati različite ili netočne odgovore. Model za zaključivanje može uključivati oznake specifične za model; nemojte pretpostaviti da svi modeli prikazuju zaključivanje ili koriste iste oznake. Ako pseudonim modela za zaključivanje nije dostupan, umjesto toga usporedite dva dostupna modela za chat.

Ako model nije pronađen ili se ne učitava, ponovno navedite katalog i isprobajte kompatibilnu varijantu. Provjerite [referentni priručnik za CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) i referentnu dokumentaciju SDK-a za instaliranu verziju prije promjene postavki hardvera.

---

## Ključne poruke

| Pojam | Što ste naučili |
|---------|------------------|
| Katalog i predmemorija | Dostupni modeli i preuzeti modeli različiti su popisi. |
| Životni ciklus | Otkrij → preuzmi → učitaj → koristi → ukloni iz memorije. |
| Pseudonimi | Kratki nazivi olakšavaju odabir dostupne hardverske varijante koja odgovara vašim potrebama. |
| Izvorno izvođenje i REST | Inferencija unutar procesa ne zahtijeva web-uslugu; klijenti kompatibilni s OpenAI-jem koriste neobaveznu lokalnu krajnju točku. |
| Verzije | Generacije SDK-a imaju različite API-je; upotrebljavajte primjere prilagođene instaliranom paketu. |

## Resursi

- [Aktualna referentna dokumentacija SDK-a](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Vodič za migraciju SDK-a](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integracija SDK-a za inferenciju](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Izvorna dovršavanja chata](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Sljedeći koraci

Nastavite na [3. dio: Korištenje SDK-a s OpenAI-jem](part3-sdk-and-apis.md) da biste povezali OpenAI klijent s lokalnim modelom.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->