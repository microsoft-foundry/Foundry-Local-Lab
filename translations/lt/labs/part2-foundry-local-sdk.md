![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 2 dalis: išsami pažintis su Foundry Local SDK

> **Tikslas:** Naudoti Foundry Local SDK vietiniams modeliams aptikti ir valdyti bei suprasti, kada naudoti vietinę žiniatinklio paslaugą.

## Apžvalga

1 dalyje naudojote „Foundry Local“ komandų eilutės sąsają (CLI) modeliams tyrinėti. Dabar tą patį galite atlikti programoje naudodami programinės įrangos kūrimo rinkinį (SDK). Įsivaizduokite, kad SDK yra jūsų programos dalis, parengianti modelį; tada jūsų pokalbio kodas gali jį naudoti atsakymams į klausimus.

Išnagrinėsite modelio gyvavimo ciklą naudodami Python, JavaScript arba C##. Pasirinkite vieną kalbą ir atlikite pratimus savo tempu. [dabartinė SDK nuoroda](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) yra autoritetingas išsamios API aprašas.

## Mokymosi tikslai

Baigę šį praktinį darbą galėsite:

- Paaiškinti CLI ir SDK skirtumą.
- Inicializuoti tvarkytuvę ir rasti modelių jos kataloge.
- Apibūdinti atsisiuntimo, įkėlimo ir modelio iškėlimo skirtumus.
- Paaiškinti pseudonimus, aparatinės įrangos variantus ir vykdymo teikėjus.
- Pasirinkti savąją išvadų vykdymo sąsają arba pasirenkamą vietinę žiniatinklio paslaugą.

---

## Būtinosios sąlygos

Užbaikite [1 dalį](part1-getting-started.md). Dirbtuvės pavyzdžiams naudokite Python 3.11–3.14, Node.js 22 arba naujesnę versiją arba .NET 10 SDK. Python versijų intervale taip pat atsižvelgiama į vėlesniuose pratimuose naudojamą Agent Framework priklausomybę.

CLI naudinga katalogui tyrinėti, tačiau dabartiniam SDK nereikia, kad CLI būtų įdiegta programos galutinio naudotojo įrenginyje. Pradiniams paketų, modelių ir galbūt vykdymo teikėjų atsisiuntimams reikalinga interneto prieiga.

> **Pastaba:** Dirbtuvių C# projektas skirtas .NET 10 – ilgalaikio palaikymo leidimui. .NET 9 palaikymas baigėsi 2026 m. lapkričio 10 d.; žr. [.NET gyvavimo ciklą](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Sąvoka: SDK ir CLI

Abu įrankiai valdo vietinius modelius, tačiau skirti skirtingiems poreikiams. CLI naudokite interaktyviai, o SDK – kai programa turi pati valdyti modelius.

| Užduotis | CLI | SDK |
|------|-----|-----|
| Aptikti modelius | `foundry model list` | Naršyti tvarkytuvės katalogą |
| Atsisiųsti modelį | `foundry model download <alias>` | Atsisiųsti per modelio objektą |
| Tikrinti serverį | `foundry server status` | Paleisti pasirenkamą žiniatinklio paslaugą ir perskaityti jos URL adresus |
| Vykdyti išvadas | CLI komandos | Savasis vykdymas programos procese arba su OpenAI suderinamas vietinis galinis punktas |

Valdymo **plokštuma** parengia modelį: jį aptinka, atsisiunčia, įkelia ir iškelia. **Duomenų** plokštuma vykdo išvadas: siunčia raginimą ir gauna sugeneruotą atsakymą. Savosioms išvadoms HTTP serverio nereikia; išorinė išvadų SDK naudoja pasirenkamą vietinę žiniatinklio paslaugą.

---

## Praktiniai pratimai

### 1 pratimas: įdiekite SDK

Naudokite dirbtuvių projekto priklausomybių failą, o ne derinkite skirtingų SDK kartų kodą. Patikrinkite savo projekto failus, kad sužinotumėte, kurios versijos iš tikrųjų įdiegtos.

<details>
<summary><h3>🐍 Python</h3></summary>

Iš saugyklos šakninio katalogo sukurkite virtualiąją aplinką ir ją aktyvinkite:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS arba Linux naudokite:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Dabartinis paketas yra `foundry-local-sdk`importuojamas kaip `foundry_local_sdk`Senasis `foundry_local` importavimas ir konstruktoriaus inicializavimas priklauso pasenusiai SDK versijai; žr. [migravimo vadovą](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Dirbtuvių `package.json` versijų failas nurodo `foundry-local-sdk` 2.5.0. v2 JavaScript šaltinio kodas yra kataloge [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); senesniame `sdk/js` kataloge aprašytas pasenęs įgyvendinimas. Nemaišykite skirtingų pagrindinių paketų versijų pavyzdžių.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Naujame projekte [dabartinėje SDK nuorodoje](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) naudojama `Microsoft.AI.Foundry.Local`. Svarbūs platformai būdingi projekto parametrai, vykdymo aplinkos identifikatorius ir pasirenkamos Linux GPU priklausomybės: vadovaukitės šia nuoroda ir [oficialiu žiniatinklio serverio projektu](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), užuot kopijavę seną WinML paketo versijų intervalą. [NuGet paketo puslapyje](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) pateikiamos išleistos versijos.

> **Pastaba:** Oficialaus pavyzdžio projekto konfigūracijoje gali būti nurodyta .NET 9 versija. Prieš naudodami jį kaip naują projektą, patikrinkite nurodytą tikslinę versiją ir pritaikykite ją palaikomai sistemai; rezultatą patikrinkite savo platformoje.

</details>

### 2 pratimas: tyrinėkite katalogą

Modelių **kataloge** pateikiami SDK prieinami modeliai; tai nereiškia, kad visi jie atsisiųsti. Pradėkite nuo trumpo savo kalbos sparčiojo darbo pradžios vadovo, esančio [dabartinėje SDK nuorodoje](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Jame sukuriama tvarkytuvė ir išvardijami modeliai jų neįkeliant.

| Kalba | Inicializavimas ir katalogas |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, tada `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, tada `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, tada `FoundryLocalManager.Instance.GetCatalogAsync()` ir `ListModelsAsync()` |

Vienintelės egzemplioriaus prieiga Python kalba yra dabartinės Python API dalis. JavaScript 2.5.0 versijoje naudokite grąžinamą tvarkytuvę `create()` ir baigę ją atlaisvinkite.

<details>
<summary><h3>🐍 Python</h3></summary>

Išsaugokite šį pavyzdį kaip `inspect_catalog.py` kataloge `python`, tada paleiskite `python inspect_catalog.py` iš to katalogo:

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

**Tikėtinas rezultatas:** Bus parodytas skaičius ir iki dešimties pseudonimų. Šis sąrašas modelių neatsisiunčia. Tvarkytuvė uždaroma net jei išvardijimas nepavyksta.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Įdiegę dirbtuvių priklausomybes, išbandykite šį visą JavaScript 2.5.0 pavyzdį. Išsaugokite jį kaip `inspect-catalog.mjs` kataloge `javascript`, tada paleiskite `node inspect-catalog.mjs`:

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

**Tikėtinas rezultatas:** Matysite pseudonimų skaičių, pasirinktą ID, taip pat to pseudonimo variantų ID ir galimus metaduomenis. Skaičius ir laukai priklauso nuo įrenginio ir katalogo. Jei tokio pseudonimo nėra, pasirinkite kurį nors iš `foundry model list`. Katalogo tikrinimas modelio neatsisiunčia. Šiame pavyzdyje naudojama [versijuota JavaScript modelių API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) ir [metaduomenų tipai](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Faile [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)įterpkite šį kodą iškart po `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Paleiskite `dotnet run chat` iš `csharp`. **Tikėtinas rezultatas:** Prieš pavyzdžiui tęsiant pasirinkto modelio atsisiuntimą ir įkėlimą, bus parodytas skaičius ir iki dešimties pseudonimų. Šis fragmentas papildomas prie esamo metodo, tai nėra atskira programa.

</details>

Norėdami tikrinti metaduomenis tarp versijų, naudokite `foundry model info phi-3.5-mini` ir `foundry model list --variants` nesiremkite senosios `FoundryModelInfo` API laukais.

### 3 pratimas: atsisiųskite, įkelkite ir iškelkite

Dabar sekite modelio kelią. **Talpykla** yra saugykla diske; įkeliant pasirinktas modelis perkeliamas į vykdymo aplinką, kad būtų galima vykdyti išvadas. Iškėlus jis atlaisvinamas iš atminties, bet atsisiųstas modelis talpykloje neištrinamas.

1. Pasirinkite pseudonimą iš `foundry model list` arba SDK katalogo. **Pseudonimas** yra trumpas pavadinimas, pavyzdžiui, `phi-4-mini`, `phi-3.5-mini`, arba `qwen2.5-0.5b`.
2. Gaukite modelio objektą naudodami `manager.catalog.get_model(alias)` Python kalboje, `await manager.catalog.getModel(alias)` JavaScript kalboje arba `await catalog.GetModelAsync(alias)` C kalboje#.
3. Patikrinkite, ar paieška pavyko. Jei reikia, atsisiųskite, tada įkelkite modelį. Panaudoję jį iškelkite ir atlaisvinkite išteklius.

Visą pokalbio pavyzdį rasite atitinkamame dirbtuvių pavyzdyje: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), arba [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). 3 dalyje aprašoma, kaip jį paleisti. Python ir JavaScript pavyzdžiuose ištekliams atlaisvinti naudojama `finally` ; C# pavyzdys įprastame vykdymo kelyje iškelia modelį, todėl pritaikydami jį pridėkite nuo klaidų apsaugantį išteklių atlaisvinimą.

| Veiksmas | Python | JavaScript | C# |
|------|--------|------------|----|
| Atsisiųsti | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Įkelti | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Iškelti | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Tai atskiros 2 veiksme gauto modelio operacijos, o ne savarankiškos programos. Atsisiųsta kopija lieka talpykloje ir po iškėlimo, todėl ją galima naudoti vėliau.

Pirmiausia išbandykite visą gyvavimo ciklą naudodami CLI; jei pseudonimo nėra, pakeiskite jį kitu:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Tikėtinas rezultatas:** Iškeltas modelis lieka matomas talpykloje. Pirmasis atsisiuntimas gali užtrukti. Šios komandos valdo CLI demoną; SDK programos valdo savo vykdymo aplinką pačiame procese, o jų konfigūracija ir talpyklos vietos gali skirtis. Nemanykite, kad demono įkeltų modelių sąrašas sutampa su SDK programos įkeltų modelių sąrašu. Žr. [CLI nuorodą](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Norėdami pamatyti tą patį gyvavimo ciklą per SDK, naudokite visą JavaScript pavyzdį, pateiktą toliau 5 pratime. Prieš operaciją ir po jos jis tikrina talpykloje esančius ir įkeltus modelius naudodamas savo tvarkytuvę.

> **Patarimas:** Pirmasis atsisiuntimas gali trukti kelias minutes ir užimti daug vietos diske. Prieinamumas, modelio dydis ir suderinama aparatinė įranga gali keistis, todėl tikrinkite tiesiogiai atnaujinamą katalogą, o ne remkitės nekintamu sąrašu. [Pirminiame projekte](https://github.com/microsoft/Foundry-Local) aprašomos modelių šeimos, įskaitant GPT-OSS, Qwen, DeepSeek, Mistral ir Phi; ne kiekvienas modelis ar variantas prieinamas visuose įrenginiuose.

### 4 pratimas: supraskite variantus ir aparatinę įrangą

Modelio **variantas** yra konkrečiai vykdymo aplinkai arba įrenginiui parengtas modelis. **Vykdymo teikėjas** ((EP)) susieja išvadų vykdymą su aparatine įranga, pavyzdžiui, CPU, GPU arba NPU. SDK gali pasirinkti tinkamą prieinamą variantą pagal pseudonimą; tai negarantuoja konkretaus įrenginio ar geriausio našumo kiekvienoje konfigūracijoje.

Paleiskite `foundry model list --variants` ir `foundry model info <alias>` kad peržiūrėtumėte galimus pasirinkimus. SDK būdingus metaduomenis ir pasirinkimo metodus rasite įdiegtos versijos dokumentacijoje.

Metaduomenys gali padėti prieš atsisiunčiant palyginti modelio užduotį, dydį, licenciją ir prieinamus variantus. Šią informaciją tikrinkite tiesiogiai atnaujinamame kataloge; pokalbiams tinkamas modelis nebūtinai tinka kalbai transkribuoti ar įrankiams iškviesti.

Dabartiniame [išvadų integravimo vadove](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) pavyzdžiuose pateikiama vykdymo teikėjų registracija. Aparatinės įrangos palaikymas ir sąranka priklauso nuo platformos ir paketo versijos. Nemanykite, kad reikalingas atskiras WinML paketas arba kad yra konkretus NPU teikėjas: patikrinkite oficialią projekto konfigūraciją ir jūsų įrenginyje prieinamus teikėjus.

### 5 pratimas: savasis išvadų vykdymas ar vietinis HTTP?

Savasis išvadų vykdymas vyksta programos procese. Tai geras pradinis pasirinkimas, kai modelio reikia tik tai programai. [Savųjų pokalbių vadove](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) pateikiami išsamūs dabartiniai pavyzdžiai visoms kalboms.

Vietinė žiniatinklio paslauga atveria su OpenAI suderinamą REST galinį punktą. Naudokite ją, kai OpenAI SDK ar kitam HTTP klientui reikia iškviesti modelį. Prieš skaitydami priskirtą URL, paleiskite paslaugą ir pridėkite `/v1` OpenAI klientui, kaip parodyta 3 dalyje. Dinamiškai priskiriamas prievadas leidžia išvengti prielaidos, kad fiksuotas prievadas yra laisvas.

> **Pastaba:** JavaScript SDK 2.5.0 savųjų pavyzdžių vykdymui naudoja `ChatSession` . Senesnis tiesioginis `ChatClient` nebenaudojamas ir pateikia kitokio formato atsakymą. Žr. [savųjų pokalbių vadovą](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Išbandykite savąjį srautų apdorojimą ir SDK gyvavimo ciklo tikrinimą kartu. Išsaugokite šį visą JavaScript 2.5.0 pavyzdį kaip `native-lifecycle.mjs` kataloge `javascript` ir paleiskite `node native-lifecycle.mjs`:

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

**Tikėtinas rezultatas:** Tekstas pateikiamas dalimis. Iškėlus modelį, ši tvarkytuvė jo nebelaiko įkelto, tačiau jis lieka talpykloje. Sąrašuose gali būti ir kitų modelių. Šiame pavyzdyje žiniatinklio paslauga nepaleidžiama. Jei jūsų įrenginiui reikia papildomos vykdymo teikėjo sąrankos, žr. [oficialų integravimo vadovą](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Trikčių šalinimas:** Norint generuoti naudojant savąją aplinką, modelio konteksto talpyklai gali prireikti daug atminties. Jei atminties skirti nepavyksta, uždarykite kitas daug atminties naudojančias programas arba pabandykite mažesnį modelį, pavyzdžiui, `qwen2.5-0.5b`, pakeisdami pseudonimą. Rezultatai ir atminties poreikis skiriasi priklausomai nuo modelio ir įrenginio.

Python ir C# besimokantieji gali sekti visus pavyzdžius, pateiktus [savosios aplinkos pokalbių vadove](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), tada palyginti rezultatus su 3 dalies HTTP pavyzdžiu.

### 6 pratimas. Patikrinkite modelių versijas ir katalogo atnaujinimus

Galimų modelių katalogas laikui bėgant keičiasi. Atlikdami JavaScript 2.5.0 katalogo pratimą, gavę `model` pridėkite toliau pateiktą kodą, kad palygintumėte pasirinktą variantą su naujausia kataloge esančia atitinkančia versija:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Tikėtinas rezultatas:** ID gali sutapti arba skirtis. Taip patikrinami SDK katalogo metaduomenys; tai nepriverčia atnaujinti katalogo, atsisiųsti, įkelti ar atnaujinti modelio. Prieš pasirinkdami kitą versiją, patikrinkite varianto aparatinės įrangos suderinamumą, dydį ir licenciją. Metodas aprašytas [versijuotame katalogo šaltinyje](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Seni Python `refresh_catalog()`, `is_model_upgradeable()`, taip pat `upgrade_model()` pavyzdžiai naudoja pasenusią API. Prieš bandydami aiškiai atnaujinti katalogą ar modelį, peržiūrėkite įdiegtos versijos [dabartinę dokumentaciją](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ir perkėlimo vadovą; šioje praktinėje užduotyje neteigiama, kad yra lygiavertė vieša operacija, jei jos API nepatikrinta.

### 7 pratimas. Palyginkite samprotavimo modelį

Išbandykite antrą jūsų įrenginyje prieinamą pokalbių modelio pseudonimą. Jei kataloge siūlomas `phi-4-mini-reasoning` jūsų aparatinei įrangai, palyginkite jį su kitu prieinamu pokalbių modeliu, užduodami tą patį matematikos klausimą. „Microsoft“ [modelio kortelėje](https://huggingface.co/microsoft/Phi-4-mini-reasoning) aprašytas jo dėmesys matematiniam samprotavimui.

Pavyzdžiui, patikrinę pseudonimus, pateiktus `foundry model list`, atskirai paleiskite toliau pateiktą kodą:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Tikėtinas rezultatas:** Palyginkite atsakymus su 391 ir stebėkite atsakymo laiką bei išvesties ilgį. Modeliai gali pateikti skirtingus arba neteisingus atsakymus. Samprotavimo modelyje gali būti konkrečiam modeliui būdingų žymeklių; nemanykite, kad visi modeliai atskleidžia samprotavimo eigą arba naudoja tas pačias žymas. Jei samprotavimo modelio pseudonimas nepasiekiamas, palyginkite du kitus prieinamus pokalbių modelius.

Jei modelis nerandamas arba jo nepavyksta įkelti, dar kartą išvardykite katalogą ir pabandykite suderinamą variantą. Peržiūrėkite [CLI žinyną](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ir įdiegtos versijos SDK žinyną, prieš keisdami aparatinės įrangos nuostatas.

---

## Svarbiausios išvados

| Sąvoka | Ką sužinojote |
|---------|------------------|
| Katalogas ir talpykla | Galimi modeliai ir atsisiųsti modeliai yra skirtingi sąrašai. |
| Gyvavimo ciklas | Rasti → atsisiųsti → įkelti → naudoti → iškelti. |
| Pseudonimai | Trumpi pavadinimai padeda pasirinkti tinkamą, aparatinei įrangai pritaikytą variantą. |
| Savoji aplinka ir REST | Išvadoms vykdyti tame pačiame procese nereikia žiniatinklio tarnybos; su „OpenAI“ suderinami klientai naudoja pasirenkamą vietinį galinį punktą. |
| Versijos | Skirtingos SDK kartos turi skirtingas API; naudokite pavyzdžius, pritaikytus įdiegtam paketui. |

## Ištekliai

- [Dabartinis SDK žinynas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK perkėlimo vadovas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Išvadų SDK integravimas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Savieji pokalbių užbaigimai](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Tolesni veiksmai

Tęskite [3 dalis. SDK naudojimas su „OpenAI“](part3-sdk-and-apis.md) ir prijunkite „OpenAI“ klientą prie vietinio modelio.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->