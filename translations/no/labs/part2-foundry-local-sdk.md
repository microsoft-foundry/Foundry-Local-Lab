![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 2: Fordypning i Foundry Local SDK

> **Mål:** Bruk Foundry Local SDK til å finne og administrere lokale modeller, og forstå når du bør bruke en lokal nettjeneste.

## Oversikt

I del 1 brukte du Foundry Locals kommandolinjegrensesnitt (CLI) til å utforske modeller. Nå kan du gjøre det samme fra et program ved hjelp av et programvareutviklingssett (SDK). Tenk på SDK-et som delen av programmet som klargjør en modell; chattekoden kan deretter bruke den til å svare på spørsmål.

Du skal utforske modellens livssyklus i Python, JavaScript eller C#. Velg ett språk og gjør øvelsene i ditt eget tempo. Den [gjeldende SDK-referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) er den autoritative referansen for hele API-et.

## Læringsmål

Når du er ferdig med denne laben, kan du:

- Forklare forskjellen mellom CLI og SDK.
- Initialisere en manager og finne modeller i katalogen.
- Beskrive forskjellen mellom å laste ned, laste inn og laste ut en modell.
- Forklare aliaser, maskinvarevarianter og kjøringsleverandører.
- Velge mellom innebygd inferens og den valgfrie lokale nettjenesten.

---

## Forutsetninger

Fullfør [del 1](part1-getting-started.md). For eksemplene i workshopen bruker du Python 3.11–3.14, Node.js 22 eller nyere, eller .NET 10 SDK. Python-versjonsintervallet tar også hensyn til avhengigheten Agent Framework, som brukes i senere øvelser.

CLI er nyttig for å utforske katalogen, men dagens SDK krever ikke CLI på sluttbrukerens enhet. Du trenger internettilgang for nedlasting av pakker, modeller og eventuelt kjøringsleverandører første gang.

> **Merk:** Workshopprosjektet i C# er rettet mot .NET 10, en versjon med langsiktig støtte. Støtten for .NET 9 opphørte 10. november 2026; se [livssyklusen for .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Konsept: SDK og CLI

Begge verktøyene administrerer lokale modeller, men dekker ulike behov. Bruk CLI interaktivt; bruk SDK når programmet selv må administrere modeller.

| Oppgave | CLI | SDK |
|------|-----|-----|
| Finne modeller | `foundry model list` | Bla gjennom katalogen til manageren |
| Laste ned en modell | `foundry model download <alias>` | Laste ned via et modellobjekt |
| Undersøke serveren | `foundry server status` | Starte den valgfrie nettjenesten og lese URL-ene dens |
| Kjøre inferens | CLI-kommandoer | Innebygd inferens i prosessen eller et lokalt endepunkt som er kompatibelt med OpenAI |

Den **styrende delen** klargjør modellen: den finner, laster ned, laster inn og laster ut modellen. Den **databehandlende delen** håndterer inferens: sender en ledetekst og mottar det genererte svaret. Innebygd inferens trenger ikke en HTTP-server; et eksternt inferens-SDK bruker den valgfrie lokale nettjenesten.

---

## Labøvelser

### Øvelse 1: Installer SDK-et

Bruk avhengighetsfilen til workshopprosjektet i stedet for å kombinere kode fra ulike SDK-generasjoner. Se gjennom filene i arbeidskopien for å finne versjonene som faktisk er installert.

<details>
<summary><h3>🐍 Python</h3></summary>

Opprett et virtuelt miljø fra rotmappen i repositoriet, og aktiver det:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Bruk følgende på macOS eller Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Den gjeldende pakken heter `foundry-local-sdk`, og importeres som `foundry_local_sdk`. Den eldre `foundry_local` importen og oppstarten via konstruktøren tilhører det gamle SDK-et; se [migreringsveiledningen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Workshopens `package.json` låser versjon `foundry-local-sdk` 2.5.0. JavaScript-kildekoden for v2 ligger under [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); den eldre `sdk/js` mappen beskriver den gamle implementasjonen. Ikke bland eksempler fra ulike hovedversjoner av pakken.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

For et nytt prosjekt bruker den [gjeldende SDK-referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) uses `Microsoft.AI.Foundry.Local`. De plattformspesifikke prosjektinnstillingene, kjøretidsidentifikatoren og valgfrie Linux-GPU-avhengighetene er viktige: følg denne referansen og [det offisielle nettjenesteprosjektet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)i stedet for å kopiere et gammelt versjonsintervall for WinML-pakken. På [NuGet-pakkesiden](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) finner du publiserte versjoner.

> **Merk:** Prosjektkonfigurasjonen i det offisielle eksemplet kan være rettet mot .NET 9. Kontroller målrammeverket og tilpass det til et støttet rammeverk før du bruker eksemplet i et nytt prosjekt; verifiser resultatet på plattformen din.

</details>

### Øvelse 2: Utforsk katalogen

En **katalog** viser modeller som er tilgjengelige for SDK-et; det betyr ikke at alle modellene er lastet ned. Begynn med den korte hurtigstarten for språket ditt i [gjeldende SDK-referanse](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Den oppretter en manager og viser modellene uten å laste inn noen.

| Språk | Initialisering og katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, deretter `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, deretter `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, deretter `FoundryLocalManager.Instance.GetCatalogAsync()` og `ListModelsAsync()` |

Tilgang til singleton-objektet i Python er en del av det gjeldende Python-API-et. I JavaScript 2.5.0 bruker du manageren som returneres av `create()` og frigjør den når du er ferdig.

<details>
<summary><h3>🐍 Python</h3></summary>

Lagre dette eksemplet som `inspect_catalog.py` i `python`, og kjør det deretter `python inspect_catalog.py` fra den mappen:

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

**Forventet resultat:** Antallet og opptil ti aliaser vises. Denne opplistingen laster ikke ned noen modell. Manageren lukkes selv om opplistingen mislykkes.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Prøv dette komplette JavaScript 2.5.0-eksemplet etter at du har installert workshopavhengighetene. Lagre det som `inspect-catalog.mjs` i `javascript`, og kjør det deretter `node inspect-catalog.mjs`:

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

**Forventet resultat:** Du ser antallet aliaser, den valgte ID-en samt ID-ene og tilgjengelige metadataene for variantene til dette aliaset. Antallet og feltene varierer etter enhet og katalog. Hvis aliaset ikke finnes, velger du et fra `foundry model list`. Undersøkelse av katalogen laster ikke ned modellen. Dette eksemplet følger [JavaScript-modell-API-et for denne versjonen](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) og [metadatatyper](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

I [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), setter du inn følgende rett etter `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Kjør `dotnet run chat` fra `csharp`. **Forventet resultat:** Antallet og opptil ti aliaser vises før eksemplet fortsetter med å laste ned og laste inn den valgte modellen. Dette utdraget skal legges til den eksisterende metoden; det er ikke et frittstående program.

</details>

Bruk `foundry model info phi-3.5-mini` til å undersøke metadata på tvers av spor `foundry model list --variants` uten å være avhengig av felt fra det gamle `FoundryModelInfo` API-et.

### Øvelse 3: Last ned, last inn og last ut

Følg nå modellens livsløp. En **hurtigbuffer** er lagring på disk; innlasting flytter den valgte modellen til kjøretidsmiljøet for inferens. Når du laster den ut, frigjøres minnet den bruker, men den nedlastede modellen i hurtigbufferen slettes ikke.

1. Velg et alias fra `foundry model list` eller SDK-katalogen. Et **alias** er et kort navn, for eksempel `phi-4-mini`, `phi-3.5-mini`, eller `qwen2.5-0.5b`.
2. Hent modellobjektet med `manager.catalog.get_model(alias)` i Python, `await manager.catalog.getModel(alias)` i JavaScript eller `await catalog.GetModelAsync(alias)` i C#.
3. Kontroller at oppslaget lyktes. Last ned modellen hvis det trengs, og last den deretter inn. Når du er ferdig, laster du den ut og rydder opp i ressursene.

Les det tilsvarende workshopeksemplet for en komplett chat: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), eller [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Del 3 viser deg hvordan du kjører det. Python- og JavaScript-eksemplene bruker `finally` til opprydding; C# -eksemplet laster ut modellen ved normal avslutning, så legg til feilsikker opprydding hvis du tilpasser det.

| Trinn | Python | JavaScript | C# |
|------|--------|------------|----|
| Last ned | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Last inn | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Last ut | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Dette er enkeltoperasjoner på modellen du hentet i trinn 2, ikke frittstående programmer. Den nedlastede kopien blir værende i hurtigbufferen etter at du har lastet den ut, slik at en senere kjøring kan bruke den på nytt.

Prøv hele livssyklusen med CLI først; bytt ut aliaset hvis det ikke er tilgjengelig:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Forventet resultat:** Den bufrede modellen vises fortsatt etter at den er lastet ut. Den første nedlastingen kan ta tid. Disse kommandoene administrerer CLI-demonen; SDK-programmer administrerer sitt eget kjøretidsmiljø i prosessen og kan ha en annen konfigurasjon eller plassering av hurtigbufferen. Ikke gå ut fra at listen over innlastede modeller i demonen tilsvarer listen over innlastede modeller i SDK-programmet. Se [CLI-referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Bruk det komplette JavaScript-eksemplet i øvelse 5 nedenfor for å se den samme livssyklusen fra SDK-et. Før og etter operasjonen kontrollerer det bufrede og innlastede modeller gjennom sin egen manager.

> **Tips:** Den første nedlastingen kan ta flere minutter og kreve betydelig diskplass. Tilgjengelighet, modellstørrelse og kompatibel maskinvare kan endres, så sjekk den oppdaterte katalogen i stedet for å stole på en fast liste. Det [oppstrømsprosjektet](https://github.com/microsoft/Foundry-Local) beskriver modellfamilier som GPT-OSS, Qwen, DeepSeek, Mistral og Phi; ikke alle modeller eller varianter er tilgjengelige på alle enheter.

### Øvelse 4: Forstå varianter og maskinvare

En **variant** er en modell som er klargjort for et bestemt kjøretidsmiljø eller en bestemt enhet. En **kjøringsleverandør** (EP) kobler inferens til maskinvare som CPU, GPU eller NPU. Et alias lar SDK-et velge en passende, tilgjengelig variant; det garanterer ikke en bestemt enhet eller best mulig ytelse i alle konfigurasjoner.

Kjør `foundry model list --variants` og `foundry model info <alias>` for å undersøke de tilgjengelige alternativene. Se referansen for den installerte versjonen for SDK-spesifikke metadata og metoder for valg.

Metadata kan hjelpe deg med å sammenligne modellens oppgave, størrelse, lisens og tilgjengelige varianter før nedlasting. Kontroller disse opplysningene i den oppdaterte katalogen; en modell som passer til chat, passer ikke nødvendigvis til tale-til-tekst eller verktøykall.

Den gjeldende [veiledningen for inferensintegrasjon](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) har eksempler på registrering av kjøringsleverandører. Maskinvarestøtte og oppsett varierer etter plattform og pakkeversjon. Ikke gå ut fra at du trenger en separat WinML-pakke, eller at en bestemt NPU-leverandør er tilgjengelig: kontroller den offisielle prosjektkonfigurasjonen og hvilke leverandører enheten din har tilgjengelig.

### Øvelse 5: Innebygd inferens eller lokal HTTP?

Innebygd inferens kjører i programmets prosess. Det er et godt utgangspunkt når bare dette programmet trenger modellen. Den [veiledningen for innebygd chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) inneholder komplette, oppdaterte eksempler for hvert språk.

Den lokale nettjenesten eksponerer et REST-endepunkt som er kompatibelt med OpenAI. Bruk den når et OpenAI-SDK eller en annen HTTP-klient må kalle modellen. Start tjenesten før du leser den tilordnede URL-en, og legg til `/v1` for OpenAI-klienten, som vist i del 3. En dynamisk tilordnet port gjør at du slipper å anta at en fast port er ledig.

> **Merk:** JavaScript SDK 2.5.0 bruker `ChatSession` for det innebygde eksemplet nedenfor. Den eldre direkte `ChatClient` er foreldet og har et annet svarformat. Se [veiledningen for innebygd chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Prøv innebygd strømming og inspeksjon av SDK-livssyklusen sammen. Lagre dette komplette JavaScript 2.5.0-eksemplet som `native-lifecycle.mjs` i `javascript` og kjør `node native-lifecycle.mjs`:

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

**Forventet resultat:** Teksten kommer i deler. Etter utlasting vises ikke modellen lenger som innlastet av denne manageren, men den er fortsatt bufret. Andre modeller kan også vises i listene. Dette eksemplet starter ikke nettjenesten. Hvis enheten din trenger ekstra oppsett av kjøringsleverandører, kan du se [den offisielle integrasjonsveiledningen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Feilsøking:** Native-generering kan kreve mye minne til modellens kontekstbuffer. Hvis minneallokeringen mislykkes, lukker du andre minnekrevende programmer eller prøver en mindre modell, for eksempel `qwen2.5-0.5b`, ved å endre aliaset. Resultater og minnekrav varierer mellom modeller og enheter.

Python og C# kan følge de fullstendige eksemplene i [veiledningen for native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), og deretter sammenligne resultatene med HTTP-eksemplet fra del 3.

### Øvelse 6: Sjekk modellversjoner og katalogoppdateringer

Den tilgjengelige modellkatalogen endres over tid. I katalogøvelsen for JavaScript 2.5.0 legger du til følgende etter at du har hentet `model` for å sammenligne den valgte varianten med den nyeste samsvarende versjonen i katalogen:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Forventet resultat:** ID-ene kan være like eller forskjellige. Dette sjekker katalogmetadataene til SDK-en; det tvinger ikke fram en oppdatering, nedlasting, innlasting eller oppgradering av en modell. Se gjennom varianten, størrelsen, lisensen og maskinvarekompatibiliteten før du velger en annen versjon. Metoden er dokumentert i [den versjonerte katalogkilden](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Den gamle Python `refresh_catalog()`, `is_model_upgradeable()`, og `upgrade_model()` eksemplene tilhører et eldre API. Sjekk [den gjeldende referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) og migreringsveiledningen for den installerte versjonen før du prøver en eksplisitt oppdatering eller oppgradering. Denne øvelsen hevder ikke at det finnes en tilsvarende offentlig operasjon uten et verifisert API.

### Øvelse 7: Sammenlign en resonneringsmodell

Prøv et annet alias for en chatmodell som er tilgjengelig på enheten din. Hvis katalogen tilbyr `phi-4-mini-reasoning` for maskinvaren din, kan du sammenligne den med en annen tilgjengelig chatmodell ved hjelp av det samme mattespørsmålet. Microsofts [modellkort](https://huggingface.co/microsoft/Phi-4-mini-reasoning) beskriver fokuset på matematisk resonnering.

Etter at du for eksempel har sjekket aliasene i `foundry model list`, kjører du følgende separat:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Forventet resultat:** Sammenlign svarene med 391, og se på responstid og svarlengde. Modellene kan gi ulike eller feilaktige svar. En resonneringsmodell kan inkludere modellspesifikke markører. Ikke anta at alle modeller viser resonnering eller bruker de samme taggene. Hvis resonneringsaliaset ikke er tilgjengelig, kan du sammenligne to tilgjengelige chatmodeller i stedet.

Hvis en modell ikke blir funnet eller ikke kan lastes inn, viser du katalogen på nytt og prøver en kompatibel variant. Sjekk [CLI-referansen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) og SDK-referansen for den installerte versjonen før du endrer maskinvareinnstillingene.

---

## Viktig å huske

| Konsept | Dette har du lært |
|---------|------------------|
| Katalog og hurtigbuffer | Tilgjengelige modeller og nedlastede modeller er to forskjellige lister. |
| Livssyklus | Oppdag → last ned → last inn → bruk → last ut. |
| Aliaser | Korte navn gjør det enklere å velge en tilgjengelig maskinvarevariant som passer. |
| Native og REST | Inferens i prosessen krever ingen webtjeneste; OpenAI-kompatible klienter bruker det valgfrie lokale endepunktet. |
| Versjoner | Ulike SDK-generasjoner har forskjellige API-er. Bruk eksempler som passer til den installerte pakken. |

## Ressurser

- [Gjeldende SDK-referanse](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Migreringsveiledning for SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrering av inferens-SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chat-fullføringer](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Neste steg

Fortsett til [Del 3: Bruk av SDK-en med OpenAI](part3-sdk-and-apis.md) for å koble en OpenAI-klient til en lokal modell.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->