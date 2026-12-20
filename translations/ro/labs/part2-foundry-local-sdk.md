![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 2: Explorare aprofundată a SDK-ului Foundry Local

> **Obiectiv:** Folosiți SDK-ul Foundry Local pentru a descoperi și gestiona modele locale și pentru a înțelege când să folosiți un serviciu web local.

## Prezentare generală

În Partea 1 ați folosit interfața de linie de comandă Foundry Local (CLI) pentru a explora modelele. Acum puteți face același lucru dintr-o aplicație, folosind un kit de dezvoltare software (SDK). Gândiți-vă la SDK ca la componenta aplicației care pregătește un model; codul de chat îl poate folosi apoi pentru a răspunde la întrebări.

Veți explora ciclul de viață al modelului în Python, JavaScript sau C#. Alegeți un limbaj și parcurgeți exercițiile în ritmul propriu. Documentația [de referință actuală a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) este sursa autoritară pentru API-ul complet.

## Obiective de învățare

La finalul acestui laborator, veți putea:

- Explica diferența dintre CLI și SDK.
- Inițializa un manager și găsi modele în catalogul său.
- Descrie diferența dintre descărcarea, încărcarea și descărcarea din memorie a unui model.
- Explica aliasurile, variantele hardware și furnizorii de execuție.
- Alege între inferența nativă și serviciul web local opțional.

---

## Cerințe preliminare

Parcurgeți [Partea 1](part1-getting-started.md). Pentru exemplele din atelier, folosiți Python 3.11–3.14, Node.js 22 sau o versiune ulterioară ori SDK-ul .NET 10. Intervalul pentru Python ține cont și de dependența Agent Framework folosită în exercițiile ulterioare.

CLI este utilă pentru explorarea catalogului, dar SDK-ul actual nu impune prezența CLI pe dispozitivul utilizatorului final al aplicației. Este necesar accesul la internet pentru descărcările inițiale ale pachetelor și modelelor și, eventual, ale furnizorilor de execuție.

> **Notă:** Proiectul C# vizează .NET 10, o versiune cu suport pe termen lung. Suportul pentru .NET 9 s-a încheiat pe 10 noiembrie 2026; consultați [ciclul de viață .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Concept: SDK și CLI

Ambele instrumente gestionează modele locale, dar răspund unor nevoi diferite. Folosiți CLI interactiv; folosiți SDK-ul atunci când programul trebuie să gestioneze modelele.

| Sarcină | CLI | SDK |
|------|-----|-----|
| Descoperirea modelelor | `foundry model list` | Răsfoirea catalogului managerului |
| Descărcarea unui model | `foundry model download <alias>` | Descărcarea printr-un obiect model |
| Inspectarea serverului | `foundry server status` | Pornirea serviciului web opțional și citirea URL-urilor acestuia |
| Executarea inferenței | Comenzi CLI | Inferență nativă în proces sau un endpoint local compatibil cu OpenAI |

Planul de **control** pregătește modelul: îl descoperă, îl descarcă, îl încarcă și îl descarcă din memorie. Planul de **date** gestionează inferența: trimiterea unui prompt și primirea răspunsului generat. Inferența nativă nu necesită un server HTTP; un SDK de inferență extern folosește serviciul web local opțional.

---

## Exerciții de laborator

### Exercițiul 1: Instalarea SDK-ului

Folosiți fișierul de dependențe al proiectului atelierului, în loc să combinați cod din generații diferite ale SDK-ului. Verificați fișierele din copia locală a depozitului pentru a afla versiunile instalate efectiv.

<details>
<summary><h3>🐍 Python</h3></summary>

Din rădăcina depozitului, creați și activați un mediu virtual:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pe macOS sau Linux, folosiți:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Pachetul actual este `foundry-local-sdk`, importat ca `foundry_local_sdk`. Importul și inițializarea constructorului din versiunea mai veche aparțin SDK-ului moștenit; consultați `foundry_local` ghidul de migrare [📘 JavaScript](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>💜 C</h3></summary>

```bash
cd javascript
npm install
```

Fișierul `package.json` fixează versiunea `foundry-local-sdk` 2.5.0. Codul sursă JavaScript v2 se află în [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); directorul mai vechi `sdk/js` descrie implementarea moștenită. Nu combinați exemple din versiuni majore diferite ale pachetului.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Pentru un proiect nou, [documentația de referință actuală a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) folosește `Microsoft.AI.Foundry.Local`. Setările proiectului specifice platformei, identificatorul de runtime și dependențele opționale pentru GPU pe Linux sunt importante: urmați documentația de referință și [proiectul oficial al serverului web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), în loc să copiați un interval vechi de versiuni pentru pachetul WinML. Pagina [pachetului NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) listează versiunile publicate.

> **Notă:** Configurația proiectului din exemplul oficial poate viza chiar .NET 9. Verificați cadrul țintă și adaptați-l la un cadru acceptat înainte de a-l folosi pentru un proiect nou; verificați rezultatul pe platforma dvs.

</details>

### Exercițiul 2: Explorarea catalogului

Un **catalog** listează modelele disponibile pentru SDK; aceasta nu înseamnă că toate modelele au fost descărcate. Începeți cu ghidul rapid pentru limbajul dvs. din [documentația de referință actuală a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Acesta creează un manager și listează modelele fără să încarce vreunul.

| Limbaj | Inițializare și catalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, apoi `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, apoi `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, apoi `FoundryLocalManager.Instance.GetCatalogAsync()` și `ListModelsAsync()` |

Accesul singletonului Python face parte din API-ul Python actual. În JavaScript 2.5.0, folosiți managerul returnat de `create()` și eliberați resursele acestuia când ați terminat.

<details>
<summary><h3>🐍 Python</h3></summary>

Salvați acest exemplu ca `inspect_catalog.py` în `python`, apoi executați `python inspect_catalog.py` din acel director:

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

**Rezultat așteptat:** Sunt afișate numărul și până la zece aliasuri. Această listare nu descarcă niciun model. Managerul este închis chiar dacă listarea eșuează.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Încercați acest exemplu JavaScript 2.5.0 complet după instalarea dependențelor atelierului. Salvați-l ca `inspect-catalog.mjs` în `javascript`, apoi executați `node inspect-catalog.mjs`:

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

**Rezultat așteptat:** Veți vedea numărul de aliasuri, ID-ul selectat și ID-urile, precum și metadatele disponibile pentru variantele aliasului respectiv. Numărul și câmpurile diferă în funcție de dispozitiv și de catalog. Dacă aliasul respectiv lipsește, alegeți unul din `foundry model list`. Inspectarea catalogului nu descarcă modelul. Acest exemplu respectă [API-ul pentru modele JavaScript cu versiune specificată](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) și [tipurile de metadate](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

În [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), inserați următoarele imediat după `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Executați `dotnet run chat` din `csharp`. **Rezultat așteptat:** Numărul și până la zece aliasuri apar înainte ca exemplul să continue cu descărcarea și încărcarea modelului ales. Acest fragment se adaugă metodei existente; nu este un program independent.

</details>

Pentru a inspecta metadatele din diferite trasee, folosiți `foundry model info phi-3.5-mini` și `foundry model list --variants` fără să vă bazați pe câmpurile din vechiul `FoundryModelInfo` API.

### Exercițiul 3: Descărcarea, încărcarea și descărcarea din memorie

Acum urmăriți parcursul modelului. Un **cache** este spațiu de stocare pe disc; încărcarea mută modelul selectat în runtime pentru inferență. Descărcarea din memorie îl eliberează, dar nu șterge copia descărcată din cache.

1. Alegeți un alias din `foundry model list` sau din catalogul SDK-ului. Un **alias** este un nume scurt, precum `phi-4-mini`, `phi-3.5-mini`, sau `qwen2.5-0.5b`.
2. Obțineți obiectul model folosind `manager.catalog.get_model(alias)` în Python, `await manager.catalog.getModel(alias)` în JavaScript sau `await catalog.GetModelAsync(alias)` în C#.
3. Verificați dacă căutarea a reușit. Descărcați modelul dacă este necesar, apoi încărcați-l. După utilizare, descărcați-l din memorie și eliberați resursele.

Pentru un exemplu complet de chat, consultați exemplul corespunzător din atelier: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), sau [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Partea 3 vă îndrumă în executarea acestuia. Exemplele Python și JavaScript folosesc `finally` pentru eliberarea resurselor; exemplul C# descarcă modelul din memorie pe calea normală, așa că adăugați o eliberare sigură în caz de eroare când îl adaptați.

| Pas | Python | JavaScript | C# |
|------|--------|------------|----|
| Descărcare | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Încărcare | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Descărcare din memorie | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Acestea sunt operații individuale asupra modelului obținut la pasul 2, nu programe independente. Copia descărcată rămâne în cache după descărcarea din memorie, astfel încât o execuție ulterioară o poate reutiliza.

Încercați mai întâi întregul ciclu de viață cu CLI; înlocuiți aliasul dacă nu este disponibil:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Rezultat așteptat:** Modelul din cache rămâne listat după descărcarea sa din memorie. Prima descărcare poate dura. Aceste comenzi gestionează daemonul CLI; aplicațiile SDK își gestionează propriul runtime în proces și pot avea o configurație sau locații de cache diferite. Nu presupuneți că lista modelelor încărcate de daemon este și lista modelelor încărcate de aplicația SDK. Consultați [referința CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Pentru a vedea același ciclu de viață din perspectiva SDK-ului, folosiți exemplul JavaScript complet din Exercițiul 5 de mai jos. Acesta verifică modelele din cache și cele încărcate prin propriul manager, înainte și după operație.

> **Sfat:** Prima descărcare poate dura câteva minute și poate necesita mult spațiu pe disc. Disponibilitatea, dimensiunea modelelor și hardware-ul compatibil se pot schimba, așa că verificați catalogul actual, în loc să vă bazați pe o listă fixă. Proiectul [din amonte](https://github.com/microsoft/Foundry-Local) descrie familii de modele, inclusiv GPT-OSS, Qwen, DeepSeek, Mistral și Phi; nu toate modelele sau variantele sunt disponibile pe fiecare dispozitiv.

### Exercițiul 4: Înțelegerea variantelor și a hardware-ului

O **variantă** este un model pregătit pentru un anumit runtime sau dispozitiv. Un **furnizor de execuție** (EP) conectează inferența la hardware, precum un CPU, GPU sau NPU. Un alias permite SDK-ului să selecteze o variantă disponibilă potrivită; nu garantează un anumit dispozitiv sau cea mai bună performanță în toate configurațiile.

Executați `foundry model list --variants` și `foundry model info <alias>` pentru a inspecta opțiunile disponibile. Pentru metadate și metode de selecție specifice SDK-ului, consultați documentația de referință pentru versiunea instalată.

Metadatele vă pot ajuta să comparați sarcina modelului, dimensiunea, licența și variantele disponibile înainte de descărcare. Verificați aceste detalii în catalogul actual; un model potrivit pentru chat nu este neapărat potrivit pentru transcrierea vorbirii sau apelarea instrumentelor.

Ghidul actual de integrare a [inferenței](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) include în exemplele sale înregistrarea furnizorilor de execuție. Asistența hardware și configurarea diferă în funcție de platformă și versiunea pachetului. Nu presupuneți că este necesar un pachet WinML separat sau că este disponibil un anumit furnizor NPU: verificați configurația proiectului oficial și furnizorii disponibili pe dispozitivul dvs.

### Exercițiul 5: Inferență nativă sau HTTP local?

Inferența nativă rulează în procesul aplicației. Este un punct de pornire util atunci când numai aplicația respectivă are nevoie de model. Ghidul [pentru chat nativ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) oferă exemple complete și actuale pentru fiecare limbaj.

Serviciul web local expune un endpoint REST compatibil cu OpenAI. Folosiți-l atunci când un SDK OpenAI sau un alt client HTTP trebuie să apeleze modelul. Porniți serviciul înainte de a citi URL-ul alocat și adăugați `/v1` pentru clientul OpenAI, așa cum se arată în Partea 3. Un port alocat dinamic evită presupunerea că un port fix este liber.

> **Notă:** SDK-ul JavaScript 2.5.0 folosește `ChatSession` pentru exemplul nativ de mai jos. Apelul direct mai vechi `ChatClient` este învechit și are un format de răspuns diferit. Consultați [ghidul pentru chat nativ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Încercați împreună inferența nativă în flux și inspectarea ciclului de viață al SDK-ului. Salvați acest exemplu JavaScript 2.5.0 complet ca `native-lifecycle.mjs` în `javascript` și executați `node native-lifecycle.mjs`:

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

**Rezultat așteptat:** Textul sosește în fragmente. După descărcarea din memorie, modelul nu mai apare ca încărcat de acest manager, dar rămâne în cache. În liste pot apărea și alte modele. Acest exemplu nu pornește serviciul web. Dacă dispozitivul dvs. necesită configurarea suplimentară a unui furnizor de execuție, consultați [ghidul oficial de integrare](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Depanarea problemelor:** Generarea nativă poate necesita multă memorie pentru memoria cache a contextului modelului. Dacă alocarea eșuează, închideți alte aplicații care consumă multă memorie sau încercați un model mai mic, precum `qwen2.5-0.5b`, schimbând aliasul. Rezultatele și cerințele de memorie variază în funcție de model și dispozitiv.

Python și C# cursanții pot urma exemplele complete din [ghidul de chat nativ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), apoi pot compara rezultatele cu exemplul HTTP din partea 3.

### Exercițiul 6: Verificarea versiunilor modelelor și a actualizărilor catalogului

Catalogul de modele disponibile se modifică în timp. În exercițiul despre catalogul JavaScript 2.5.0, adăugați următoarele după ce obțineți `model` pentru a compara varianta selectată cu cea mai recentă versiune corespunzătoare din catalog:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Rezultatul așteptat:** ID-urile pot fi identice sau diferite. Astfel verificați metadatele catalogului din SDK; operația nu forțează reîmprospătarea, descărcarea, încărcarea sau actualizarea unui model. Înainte de a alege o altă versiune, verificați varianta, dimensiunea, licența și compatibilitatea hardware. Metoda este documentată în [sursa catalogului cu versiuni](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Vechile exemple Python `refresh_catalog()`, `is_model_upgradeable()`, iar `upgrade_model()` exemplele fac parte dintr-un API vechi. Consultați [referința actuală](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) și ghidul de migrare pentru versiunea instalată înainte de a încerca o reîmprospătare sau actualizare explicită; acest laborator nu susține că există o operație publică echivalentă fără un API verificat.

### Exercițiul 7: Compararea unui model de raționament

Încercați un al doilea alias de model de chat disponibil pe dispozitivul dvs. Dacă catalogul oferă `phi-4-mini-reasoning` pentru hardware-ul dvs., comparați-l cu un alt model de chat disponibil folosind aceeași problemă de matematică. Fișa modelului de la Microsoft [prezentarea modelului](https://huggingface.co/microsoft/Phi-4-mini-reasoning) descrie accentul pus pe raționamentul matematic.

De exemplu, după ce verificați aliasurile din `foundry model list`, rulați separat următoarele:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Rezultatul așteptat:** Comparați răspunsurile cu 391 și observați timpul de răspuns și lungimea rezultatului. Modelele pot da răspunsuri diferite sau incorecte. Un model de raționament poate include marcatori specifici modelului; nu presupuneți că toate modelele expun raționamentul sau folosesc aceleași etichete. Dacă aliasul modelului de raționament nu este disponibil, comparați în schimb două modele de chat disponibile.

Dacă un model nu este găsit sau nu se încarcă, afișați din nou catalogul și încercați o variantă compatibilă. Consultați [referința CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) și referința SDK pentru versiunea instalată înainte de a modifica setările hardware.

---

## Idei-cheie

| Concept | Ce ați învățat |
|---------|------------------|
| Catalog și cache | Modelele disponibile și cele descărcate sunt liste diferite. |
| Ciclul de viață | Descoperire → descărcare → încărcare → utilizare → descărcare din memorie. |
| Aliasuri | Numele scurte ajută la selectarea unei variante disponibile, potrivite hardware-ului. |
| Nativ și REST | Inferența în proces nu necesită un serviciu web; clienții compatibili cu OpenAI folosesc endpointul local opțional. |
| Versiuni | Generațiile SDK au API-uri diferite; folosiți exemple potrivite pentru pachetul instalat. |

## Resurse

- [Referința actuală a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Ghid de migrare a SDK-ului](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrarea SDK-ului de inferență](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Completări native de chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Pașii următori

Continuați la [Partea 3: Utilizarea SDK-ului cu OpenAI](part3-sdk-and-apis.md) pentru a conecta un client OpenAI la un model local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->