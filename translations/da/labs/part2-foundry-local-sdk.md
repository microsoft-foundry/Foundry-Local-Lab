![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 2: Dybdegående gennemgang af Foundry Local SDK

> **Formål:** Brug Foundry Local SDK til at finde og administrere lokale modeller, og forstå, hvornår du skal bruge en lokal webtjeneste.

## Oversigt

I del 1 brugte du kommandolinjegrænsefladen til Foundry Local (CLI) til at udforske modeller. Nu kan du udføre det samme arbejde fra et program ved hjælp af et softwareudviklingskit (SDK). Tænk på SDK'et som den del af dit program, der klargør en model; din chatkode kan derefter bruge den til at besvare spørgsmål.

Du udforsker modellens livscyklus i Python, JavaScript eller C#. Vælg ét sprog, og gennemfør øvelserne i dit eget tempo. Den [aktuelle SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) er den autoritative reference til den komplette API.

## Læringsmål

Ved afslutningen af denne øvelse kan du:

- Forklare forskellen mellem CLI og SDK.
- Initialisere en manager og finde modeller i dens katalog.
- Beskrive forskellen mellem at downloade, indlæse og fjerne indlæsningen af en model.
- Forklare aliasser, hardwarevarianter og eksekveringsudbydere.
- Vælge mellem native inferens og den valgfrie lokale webtjeneste.

---

## Forudsætninger

Gennemfør [Del 1](part1-getting-started.md). Brug Python 3.11–3.14, Node.js 22 eller nyere eller .NET 10 SDK til workshoppens eksempler. Python-versionerne tager også højde for Agent Framework-afhængigheden, der bruges i senere øvelser.

CLI er nyttig til at udforske kataloget, men den aktuelle SDK kræver ikke CLI på slutenheden hos programmets bruger. Du skal have internetadgang for at downloade pakker, modeller og eventuelt eksekveringsudbydere første gang.

> **Bemærk:** Workshopprojektet i C# projektet er målrettet .NET 10, en version med langsigtet support. Supporten til .NET 9 ophørte den 10. november 2026; se [.NET-livscyklussen](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Begreb: SDK og CLI

Begge værktøjer administrerer lokale modeller, men de tjener forskellige behov. Brug CLI interaktivt; brug SDK, når dit program selv skal administrere modeller.

| Opgave | CLI | SDK |
|------|-----|-----|
| Find modeller | `foundry model list` | Gennemse managerens katalog |
| Download en model | `foundry model download <alias>` | Download via et modelobjekt |
| Undersøg serveren | `foundry server status` | Start den valgfrie webtjeneste, og læs dens URL'er |
| Kør inferens | CLI-kommandoer | Native inferens i processen eller et OpenAI-kompatibelt lokalt slutpunkt |

Det **administrative plan** klargør modellen: det finder, downloader, indlæser og fjerner indlæsningen af den. Det **dataplan** håndterer inferens: afsendelse af en prompt og modtagelse af det genererede svar. Native inferens kræver ikke en HTTP-server; et eksternt inferens-SDK bruger den valgfrie lokale webtjeneste.

---

## Øvelser

### Øvelse 1: Installer SDK'et

Brug afhængighedsfilen fra workshopprojektet i stedet for at kombinere kode fra forskellige SDK-generationer. Kontrollér filerne i din checkout for at se, hvilke versioner der faktisk er installeret.

<details>
<summary><h3>🐍 Python</h3></summary>

Opret et virtuelt miljø fra lagerets rodmappe, og aktivér det:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Brug følgende på macOS eller Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Den aktuelle pakke er `foundry-local-sdk`, importeret som `foundry_local_sdk`. Den ældre `foundry_local` import og constructor-bootstrap hører til det ældre SDK; se [migrationsvejledningen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Workshopprojektets `package.json` fastlåser version `foundry-local-sdk` 2.5.0. JavaScript-kildekoden til v2 findes under [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); den ældre `sdk/js` mappe beskriver den ældre implementering. Bland ikke eksempler fra forskellige hovedversioner af pakken.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Til et nyt projekt bruger [den aktuelle SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) følgende `Microsoft.AI.Foundry.Local`. Dens platformspecifikke projektindstillinger, runtime-id og valgfrie Linux GPU-afhængigheder er vigtige: følg denne reference og [det officielle webserverprojekt](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)i stedet for at kopiere et gammelt versionsinterval for WinML-pakken. På [NuGet-pakkesiden](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) findes de publicerede versioner.

> **Bemærk:** Projektkonfigurationen i det officielle eksempel er muligvis selv målrettet .NET 9. Kontrollér målet, og tilpas det til et understøttet framework, før du bruger projektet som et nyt projekt; verificér resultatet på din platform.

</details>

### Øvelse 2: Udforsk kataloget

Et **katalog** viser modeller, der er tilgængelige for SDK'et; det betyder ikke, at alle modeller er blevet downloadet. Start med den korte hurtigstart for dit sprog i [den aktuelle SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Den opretter en manager og viser modeller uden at indlæse nogen.

| Sprog | Initialisering og katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, derefter `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, derefter `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, derefter `FoundryLocalManager.Instance.GetCatalogAsync()` og `ListModelsAsync()` |

Adgang til singletonen i Python er en del af den aktuelle Python-API. I JavaScript 2.5.0 skal du bruge manageren, der returneres af `create()` og frigøre dens ressourcer, når du er færdig.

<details>
<summary><h3>🐍 Python</h3></summary>

Gem dette eksempel som `inspect_catalog.py` i `python`, og kør derefter `python inspect_catalog.py` fra den mappe:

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

**Forventet resultat:** Antallet og op til ti aliasser vises. Denne listehandling downloader ikke nogen model. Manageren lukkes, også selvom det ikke lykkes at vise listen.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Prøv dette komplette JavaScript 2.5.0-eksempel efter installation af workshoppens afhængigheder. Gem det som `inspect-catalog.mjs` i `javascript`, og kør derefter `node inspect-catalog.mjs`:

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

**Forventet resultat:** Du kan se antallet af aliasser, det valgte id samt id'erne og tilgængelige metadata for dette alias' varianter. Antallet og felterne varierer efter enhed og katalog. Hvis det pågældende alias ikke findes, skal du vælge et fra `foundry model list`. Undersøgelse af kataloget downloader ikke modellen. Dette eksempel følger [den versionsspecifikke JavaScript-model-API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) og [metadatatyperne](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

I [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), indsæt følgende umiddelbart efter `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Kør `dotnet run chat` fra `csharp`. **Forventet resultat:** Antallet og op til ti aliasser vises, før eksemplet fortsætter med at downloade og indlæse den valgte model. Dette kodestykke er en tilføjelse til den eksisterende metode, ikke et selvstændigt program.

</details>

Hvis du vil undersøge metadata på tværs af spor, skal du bruge `foundry model info phi-3.5-mini` og `foundry model list --variants` uden at være afhængig af felter fra den gamle `FoundryModelInfo` API.

### Øvelse 3: Download, indlæs og fjern indlæsning

Følg nu modellens rejse. En **cache** er lagerplads på disken; indlæsning flytter den valgte model til runtime-miljøet, så den kan bruges til inferens. Når du fjerner indlæsningen, frigøres den fra hukommelsen, men den downloadede model slettes ikke fra cachen.

1. Vælg et alias fra `foundry model list` eller SDK-kataloget. Et **alias** er et kort navn som `phi-4-mini`, `phi-3.5-mini`, eller `qwen2.5-0.5b`.
2. Hent modelobjektet med `manager.catalog.get_model(alias)` i Python, `await manager.catalog.getModel(alias)` i JavaScript eller `await catalog.GetModelAsync(alias)` i C#.
3. Kontrollér, at opslaget lykkedes. Download modellen, hvis det er nødvendigt, og indlæs den derefter. Når du er færdig, skal du fjerne indlæsningen og rydde op i ressourcerne.

Læs det tilsvarende workshopeksempel for at se et komplet chateksempel: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), eller [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Del 3 guider dig gennem kørslen af eksemplet. Python- og JavaScript-eksemplerne bruger `finally` til oprydning; C# eksemplet fjerner indlæsningen på den normale programsti, så tilføj fejlsikker oprydning, når du tilpasser det.

| Trin | Python | JavaScript | C# |
|------|--------|------------|----|
| Download | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Indlæs | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Fjern indlæsning | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Dette er individuelle handlinger på den model, du hentede i trin 2, ikke selvstændige programmer. Den downloadede kopi forbliver i cachen, når indlæsningen er fjernet, så den kan genbruges ved en senere kørsel.

Prøv hele livscyklussen med CLI først; udskift aliaset, hvis det ikke er tilgængeligt:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Forventet resultat:** Den cachelagrede model vises stadig, efter at dens indlæsning er fjernet. Den første download kan tage tid. Disse kommandoer administrerer CLI-dæmonen; SDK-programmer administrerer deres eget runtime-miljø i processen og kan have andre konfigurationer eller cacheplaceringer. Antag ikke, at listen over indlæste modeller i dæmonen er den samme som listen over indlæste modeller i SDK-programmet. Se [CLI-referencen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Hvis du vil se den samme livscyklus fra SDK'ets perspektiv, skal du bruge det komplette JavaScript-eksempel i øvelse 5 nedenfor. Det kontrollerer cachelagrede og indlæste modeller gennem sin egen manager både før og efter handlingen.

> **Tip:** Den første download kan tage flere minutter og kræve betydelig diskplads. Tilgængelighed, modelstørrelse og kompatibel hardware kan ændre sig, så kontrollér det aktuelle katalog i stedet for at stole på en fast liste. Det [oprindelige projekt](https://github.com/microsoft/Foundry-Local) beskriver modelfamilier, herunder GPT-OSS, Qwen, DeepSeek, Mistral og Phi; ikke alle modeller eller varianter er tilgængelige på alle enheder.

### Øvelse 4: Forstå varianter og hardware

En **variant** er en model, der er forberedt til et bestemt runtime-miljø eller en bestemt enhed. En **eksekveringsudbyder** (EP) forbinder inferens med hardware såsom en CPU, GPU eller NPU. Et alias lader SDK'et vælge en egnet, tilgængelig variant; det garanterer ikke en bestemt enhed eller den bedste ydeevne i alle konfigurationer.

Kør `foundry model list --variants` og `foundry model info <alias>` for at undersøge de tilgængelige valgmuligheder. Se referencen for den installerede version for versionsspecifikke metadata- og udvælgelsesmetoder i SDK'et.

Metadata kan hjælpe dig med at sammenligne modellens opgave, størrelse, licens og tilgængelige varianter, før du downloader den. Kontrollér disse oplysninger i det aktuelle katalog; en model, der egner sig til chat, egner sig ikke nødvendigvis til talegenkendelse eller værktøjskald.

Den aktuelle [vejledning til inferensintegration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) indeholder eksempler på registrering af eksekveringsudbydere. Hardwaresupport og opsætning varierer efter platform og pakkeversion. Antag ikke, at der findes en separat WinML-pakke, eller at en bestemt NPU-udbyder er tilgængelig: kontrollér den officielle projektkonfiguration og de tilgængelige udbydere på din enhed.

### Øvelse 5: Native inferens eller lokal HTTP?

Native inferens kører i programmets proces. Det er et godt udgangspunkt, når kun det pågældende program skal bruge modellen. Den [native chatvejledning](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) indeholder komplette, aktuelle eksempler for hvert sprog.

Den lokale webtjeneste eksponerer et OpenAI-kompatibelt REST-slutpunkt. Brug den, når et OpenAI-SDK eller en anden HTTP-klient skal kalde modellen. Start tjenesten, før du læser dens tildelte URL, og tilføj `/v1` til OpenAI-klienten som vist i del 3. En dynamisk tildelt port betyder, at du ikke behøver at antage, at en bestemt port er ledig.

> **Bemærk:** JavaScript SDK 2.5.0 bruger `ChatSession` til det native eksempel nedenfor. Dets ældre direkte `ChatClient` er udfaset og har et andet svarformat. Se [den native chatvejledning](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Prøv native streaming og inspektion af SDK-livscyklussen sammen. Gem dette komplette JavaScript 2.5.0-eksempel som `native-lifecycle.mjs` i `javascript` , og kør `node native-lifecycle.mjs`:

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

**Forventet resultat:** Teksten ankommer i bidder. Når indlæsningen er fjernet, vises modellen ikke længere som indlæst af denne manager, men den er stadig cachelagret. Der vises muligvis også andre modeller på listerne. Dette eksempel starter ikke webtjenesten. Hvis din enhed kræver yderligere opsætning af eksekveringsudbydere, skal du se [den officielle integrationsvejledning](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Fejlfinding:** Native generering kan kræve betydelig hukommelse til modellens kontekstcache. Hvis allokeringen mislykkes, skal du lukke andre hukommelseskrævende programmer eller prøve en mindre model, f.eks. `qwen2.5-0.5b`, ved at ændre aliaset. Resultater og hukommelseskrav varierer efter model og enhed.

Python og C# kan kursisterne følge de komplette eksempler i [vejledningen til native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), og derefter sammenligne resultaterne med deres HTTP-eksempel fra del 3.

### Øvelse 6: Tjek modelversioner og katalogopdateringer

Det tilgængelige modelkatalog ændrer sig over tid. I katalogøvelsen til JavaScript 2.5.0 skal du tilføje følgende efter at have hentet `model` for at sammenligne den valgte variant med den nyeste matchende version i kataloget:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Forventet resultat:** ID'erne kan være ens eller forskellige. Dette tjekker SDK'ets katalogmetadata; det gennemtvinger ikke en opdatering, download, indlæsning eller opgradering af en model. Gennemgå varianten, størrelsen, licensen og hardwarekompatibiliteten, før du vælger en anden version. Metoden er dokumenteret i [kildekoden til det versionsopdelte katalog](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Den gamle Python `refresh_catalog()`, `is_model_upgradeable()`, og `upgrade_model()` eksemplerne hører til en ældre API. Tjek den installerede versions [aktuelle referencemateriale](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) og migrationsvejledning, før du forsøger en eksplicit opdatering eller opgradering; dette øvelsesforløb hævder ikke, at der findes en tilsvarende offentlig operation, uden at der er bekræftet en API til den.

### Øvelse 7: Sammenlign en ræsonneringsmodel

Prøv et andet alias til en chatmodel, som er tilgængeligt på din enhed. Hvis kataloget tilbyder `phi-4-mini-reasoning` til din hardware, kan du sammenligne den med en anden tilgængelig chatmodel ved hjælp af det samme matematikspørgsmål. Microsofts [modelkort](https://huggingface.co/microsoft/Phi-4-mini-reasoning) beskriver modellens fokus på matematisk ræsonnering.

Kør f.eks. følgende separat, efter at du har tjekket aliaserne i `foundry model list`:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Forventet resultat:** Sammenlign svarene med 391, og læg mærke til svartiden og outputlængden. Modellerne kan give forskellige eller forkerte svar. En ræsonneringsmodel kan indeholde modelspecifikke markører; antag ikke, at alle modeller viser ræsonnering eller bruger de samme tags. Hvis ræsonneringsaliaset ikke er tilgængeligt, kan du i stedet sammenligne to tilgængelige chatmodeller.

Hvis en model ikke findes eller ikke kan indlæses, skal du vise kataloget igen og prøve en kompatibel variant. Tjek [CLI-referencen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) og SDK-referencen for din installerede version, før du ændrer hardwareindstillinger.

---

## Vigtigste pointer

| Begreb | Det har du lært |
|---------|------------------|
| Katalog og cache | Tilgængelige modeller og downloadede modeller er to forskellige lister. |
| Livscyklus | Find → download → indlæs → brug → aflæs. |
| Aliaser | Korte navne gør det nemmere at vælge en passende tilgængelig hardwarevariant. |
| Native og REST | Inferens i processen kræver ikke en webtjeneste; OpenAI-kompatible klienter bruger det valgfrie lokale slutpunkt. |
| Versioner | SDK-generationer har forskellige API'er; brug eksempler, der passer til den installerede pakke. |

## Ressourcer

- [Aktuel SDK-reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-migrationsvejledning](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integration af inferens-SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chatfuldførelser](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Næste trin

Fortsæt til [Del 3: Brug af SDK'et med OpenAI](part3-sdk-and-apis.md) for at forbinde en OpenAI-klient med en lokal model.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->