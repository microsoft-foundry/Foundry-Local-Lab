![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 2: Diepgaande verkenning van de Foundry Local SDK

> **Doel:** Gebruik de Foundry Local SDK om lokale modellen te ontdekken en te beheren, en om te begrijpen wanneer je een lokale webservice gebruikt.

## Overzicht

In deel 1 heb je de opdrachtregelinterface van Foundry Local gebruikt (CLI) om modellen te verkennen. Nu kun je hetzelfde doen vanuit een toepassing met behulp van een softwareontwikkelingskit (SDK). Zie de SDK als het onderdeel van je toepassing dat een model voorbereidt; je chatcode kan het vervolgens gebruiken om vragen te beantwoorden.

Je verkent de levenscyclus van modellen in Python, JavaScript of C#. Kies één taal en doorloop de oefeningen in je eigen tempo. De [huidige SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) is de gezaghebbende referentie voor de volledige API.

## Leerdoelen

Na afloop van dit lab kun je:

- Het verschil tussen de CLI en de SDK uitleggen.
- Een manager initialiseren en modellen in de catalogus vinden.
- Het verschil beschrijven tussen het downloaden, laden en ontladen van een model.
- Aliassen, hardwarevarianten en uitvoeringsproviders uitleggen.
- Kiezen tussen native inferentie en de optionele lokale webservice.

---

## Vereisten

Voltooi [Deel 1](part1-getting-started.md). Gebruik voor de workshopvoorbeelden Python 3.11–3.14, Node.js 22 of hoger, of de .NET 10 SDK. Het Python-versiebereik houdt ook rekening met de afhankelijkheid van Agent Framework die in latere oefeningen wordt gebruikt.

De CLI is handig om de catalogus te verkennen, maar voor de huidige SDK is de CLI niet nodig op het apparaat van een eindgebruiker van de toepassing. Je hebt internettoegang nodig om in eerste instantie pakketten, modellen en mogelijk uitvoeringsproviders te downloaden.

> **Opmerking:** Het C# project is gericht op .NET 10, een release met langdurige ondersteuning. De ondersteuning voor .NET 9 eindigde op 10 november 2026; zie de [.NET-levenscyclus](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Concept: SDK en CLI

Beide hulpprogramma's beheren lokale modellen, maar dienen verschillende doelen. Gebruik de CLI interactief; gebruik de SDK wanneer je programma zelf modellen moet beheren.

| Taak | CLI | SDK |
|------|-----|-----|
| Modellen ontdekken | `foundry model list` | De catalogus van de manager doorbladeren |
| Een model downloaden | `foundry model download <alias>` | Downloaden via een modelobject |
| De server inspecteren | `foundry server status` | De optionele webservice starten en de URL's ervan bekijken |
| Inferentie uitvoeren | CLI-opdrachten | Native inferentie in hetzelfde proces of een OpenAI-compatibel lokaal eindpunt |

Het **besturingsvlak** bereidt het model voor: het ontdekt, downloadt, laadt en ontlaadt het. Het **gegevensvlak** verwerkt inferentie: een prompt verzenden en het gegenereerde antwoord ontvangen. Voor native inferentie is geen HTTP-server nodig; een externe inferentie-SDK gebruikt de optionele lokale webservice.

---

## Lab-oefeningen

### Oefening 1: De SDK installeren

Gebruik het afhankelijkheidsbestand van het workshopproject, in plaats van code uit verschillende SDK-generaties te combineren. Controleer de bestanden in je checkout om te zien welke versies daadwerkelijk zijn geïnstalleerd.

<details>
<summary><h3>🐍 Python</h3></summary>

Maak vanuit de hoofdmap van de repository een virtuele omgeving en activeer deze:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Gebruik op macOS of Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

, `foundry-local-sdk`, geïmporteerd als `foundry_local_sdk`. De oudere `foundry_local` import en constructor-bootstrapping horen bij de verouderde SDK; zie de [migratiehandleiding](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

De `package.json` van de workshop legt versie `foundry-local-sdk` vast. De JavaScript-broncode van v2 staat in [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); de oudere `sdk/js` map beschrijft de verouderde implementatie. Combineer geen voorbeelden uit verschillende hoofdversies van pakketten.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Voor een nieuw project gebruikt de [huidige SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) de versie `Microsoft.AI.Foundry.Local`. De platformspecifieke projectinstellingen, runtime-id en optionele Linux-GPU-afhankelijkheden zijn van belang: volg die referentie en het [officiële webserverproject](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), in plaats van een verouderd WinML-pakketbereik over te nemen. De [NuGet-pakketpagina](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) vermeldt gepubliceerde versies.

> **Opmerking:** De projectconfiguratie van het officiële voorbeeld is mogelijk zelf gericht op .NET 9. Controleer het doelplatform en pas dit aan naar een ondersteund framework voordat je het als nieuw project gebruikt; verifieer het resultaat op jouw platform.

</details>

### Oefening 2: De catalogus verkennen

Een **catalogus** vermeldt modellen die beschikbaar zijn voor de SDK; dat betekent niet dat elk model is gedownload. Begin met de korte snelstart voor jouw taal in de [huidige SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Hiermee maak je een manager aan en geef je modellen weer zonder er een te laden.

| Taal | Initialisatie en catalogus |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, daarna `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, daarna `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, daarna `FoundryLocalManager.Instance.GetCatalogAsync()` en `ListModelsAsync()` |

Toegang tot de Python-singleton maakt deel uit van de huidige Python-API. Gebruik in JavaScript 2.5.0 de manager die wordt geretourneerd door `create()` en ruim deze op wanneer je klaar bent.

<details>
<summary><h3>🐍 Python</h3></summary>

Sla dit voorbeeld op als `inspect_catalog.py` in `python`, en voer het daarna uit `python inspect_catalog.py` vanuit die map:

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

**Verwacht resultaat:** Het aantal en maximaal tien aliassen worden weergegeven. Deze lijstweergave downloadt geen model. De manager wordt gesloten, ook als het weergeven van de lijst mislukt.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Probeer dit complete JavaScript 2.5.0-voorbeeld nadat je de workshopafhankelijkheden hebt geïnstalleerd. Sla het op als `inspect-catalog.mjs` in `javascript`, en voer het daarna uit `node inspect-catalog.mjs`:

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

**Verwacht resultaat:** Je ziet het aantal aliassen, de geselecteerde ID en de ID's en beschikbare metagegevens van de varianten van die alias. Het aantal en de velden verschillen per apparaat en catalogus. Als die alias ontbreekt, kies er dan een uit `foundry model list`. De catalogus inspecteren downloadt het model niet. Dit voorbeeld volgt de [versiegerichte JavaScript-model-API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) en de [metadattypen](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Voeg in [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)het volgende direct na `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

uit `dotnet run chat` vanuit `csharp`. **Verwacht resultaat:** Het aantal en maximaal tien aliassen worden weergegeven voordat het voorbeeld verdergaat met het downloaden en laden van het gekozen model. Dit fragment is een aanvulling op de bestaande methode, geen zelfstandig programma.

</details>

Gebruik voor het inspecteren van metagegevens in verschillende trajecten `foundry model info phi-3.5-mini` en `foundry model list --variants` zonder afhankelijk te zijn van velden uit de oude `FoundryModelInfo` API.

### Oefening 3: Downloaden, laden en ontladen

Volg nu de reis van het model. Een **cache** is opslag op schijf; bij het laden wordt het geselecteerde model naar de runtime verplaatst voor inferentie. Door het model te ontladen, wordt het uit het geheugen vrijgegeven, maar de gedownloade versie in de cache wordt niet verwijderd.

1. Kies een alias uit `foundry model list` of de SDK-catalogus. Een **alias** is een korte naam, zoals `phi-4-mini`, `phi-3.5-mini`, of `qwen2.5-0.5b`.
2. Haal het modelobject op met `manager.catalog.get_model(alias)` in Python, `await manager.catalog.getModel(alias)` in JavaScript of `await catalog.GetModelAsync(alias)` in C#.
3. Controleer of het opzoeken is gelukt. Download het model indien nodig en laad het daarna. Ontlaad het na gebruik en ruim de resources op.

Lees voor een compleet chatvoorbeeld het bijbehorende workshopvoorbeeld: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), of [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Deel 3 begeleidt je bij het uitvoeren ervan. De Python- en JavaScript-voorbeelden gebruiken `finally` voor het opruimen; het C# voorbeeld ontlaadt het model bij een normaal verloop, dus voeg foutbestendige opruiming toe wanneer je het aanpast.

| Stap | Python | JavaScript | C# |
|------|--------|------------|----|
| Downloaden | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Laden | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Ontladen | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Dit zijn afzonderlijke bewerkingen op het model dat je in stap 2 hebt opgehaald, geen zelfstandige programma's. De gedownloade kopie blijft na het ontladen in de cache staan, zodat een volgende uitvoering deze opnieuw kan gebruiken.

Probeer eerst de volledige levenscyclus met de CLI; vervang de alias als deze niet beschikbaar is:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Verwacht resultaat:** Het model blijft in de cache staan nadat het is ontladen. De eerste download kan enige tijd duren. Deze opdrachten beheren de daemon van de CLI; SDK-toepassingen beheren hun eigen runtime in het proces en kunnen een andere configuratie of cachelocatie hebben. Ga er niet van uit dat de lijst met geladen modellen van de daemon overeenkomt met die van de SDK-toepassing. Zie de [CLI-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Gebruik voor een SDK-weergave van dezelfde levenscyclus het complete JavaScript-voorbeeld in Oefening 5 hieronder. Dit controleert via de eigen manager op modellen in de cache en geladen modellen, vóór en na de bewerking.

> **Tip:** Een eerste download kan enkele minuten duren en veel schijfruimte in beslag nemen. Beschikbaarheid, modelgrootte en compatibele hardware kunnen veranderen, dus raadpleeg de actuele catalogus in plaats van op een vaste lijst te vertrouwen. Het [bovenliggende project](https://github.com/microsoft/Foundry-Local) beschrijft modelfamilies zoals GPT-OSS, Qwen, DeepSeek, Mistral en Phi; niet elk model of elke variant is op elk apparaat beschikbaar.

### Oefening 4: Variants en hardware begrijpen

Een **variant** is een model dat is voorbereid voor een bepaalde runtime of een bepaald apparaat. Een **uitvoeringsprovider** (EP) verbindt inferentie met hardware zoals een CPU, GPU of NPU. Met een alias kan de SDK een geschikte beschikbare variant selecteren; dit garandeert niet dat een bepaald apparaat wordt gebruikt of dat de prestaties in elke configuratie optimaal zijn.

Voer `foundry model list --variants` en `foundry model info <alias>` uit om de beschikbare opties te bekijken. Raadpleeg voor SDK-specifieke metagegevens en selectiemethoden de referentie voor de geïnstalleerde versie.

Metagegevens kunnen je helpen de taak, grootte, licentie en beschikbare varianten van het model te vergelijken voordat je het downloadt. Controleer deze gegevens in de actuele catalogus; een model dat geschikt is voor chat, is niet per se geschikt voor spraaktranscriptie of het aanroepen van tools.

De huidige [handleiding voor inferentie-integratie](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) bevat voorbeelden waarin uitvoeringsproviders worden geregistreerd. Hardwareondersteuning en installatie verschillen per platform en pakketversie. Ga er niet van uit dat er een afzonderlijk WinML-pakket is of dat een specifieke NPU-provider aanwezig is: controleer de officiële projectconfiguratie en de beschikbare providers op je apparaat.

### Oefening 5: Native inferentie of lokale HTTP?

Native inferentie wordt uitgevoerd in het proces van de toepassing. Dit is een goed startpunt wanneer alleen die toepassing het model nodig heeft. De [handleiding voor native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) bevat complete, actuele voorbeelden voor elke taal.

De lokale webservice stelt een OpenAI-compatibel REST-eindpunt beschikbaar. Gebruik deze wanneer een OpenAI-SDK of een andere HTTP-client het model moet aanroepen. Start de service voordat je de toegewezen URL opvraagt en voeg `/v1` toe voor de OpenAI-client, zoals getoond in deel 3. Een dynamisch toegewezen poort voorkomt dat je ervan uitgaat dat een vaste poort vrij is.

> **Opmerking:** JavaScript SDK 2.5.0 gebruikt `ChatSession` voor het onderstaande native voorbeeld. De oudere directe `ChatClient` is verouderd en heeft een ander antwoordformaat. Zie de [handleiding voor native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Probeer native streaming en SDK-inspectie van de levenscyclus samen. Sla dit complete JavaScript 2.5.0-voorbeeld op als `native-lifecycle.mjs` in `javascript` en voer het uit `node native-lifecycle.mjs`:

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

**Verwacht resultaat:** Tekst komt in delen binnen. Na het ontladen wordt het model niet langer weergegeven als geladen door deze manager, maar blijft het in de cache staan. Mogelijk verschijnen er ook andere modellen in de lijsten. Dit voorbeeld start de webservice niet. Als je apparaat aanvullende configuratie van uitvoeringsproviders nodig heeft, raadpleeg dan de [officiële integratiehandleiding](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Problemen oplossen:** Voor native generatie kan veel geheugen nodig zijn voor de contextcache van het model. Als de toewijzing mislukt, sluit dan andere geheugenintensieve toepassingen of probeer een kleiner model, zoals `qwen2.5-0.5b`, door de alias te wijzigen. Resultaten en geheugenvereisten verschillen per model en apparaat.

Python en C# cursisten kunnen de volledige voorbeelden in de [native chatgids](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), en vervolgens de resultaten vergelijken met hun HTTP-voorbeeld uit deel 3.

### Oefening 6: modelversies en catalogusupdates controleren

De beschikbare modelcatalogus verandert in de loop der tijd. Voeg in de catalogusoefening voor JavaScript 2.5.0 het volgende toe nadat je `model` hebt opgehaald, om de geselecteerde variant te vergelijken met de meest recente overeenkomende versie in de catalogus:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Verwacht resultaat:** De ID's kunnen overeenkomen of verschillen. Hiermee worden de catalogusmetadata van de SDK gecontroleerd; er wordt geen vernieuwing, download, laadactie of upgrade afgedwongen. Bekijk de variant, grootte, licentie en hardwarecompatibiliteit voordat je een andere versie kiest. De methode wordt beschreven in de [broncode van de versiecatalogus](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

De oude Python- `refresh_catalog()`, `is_model_upgradeable()`, en `upgrade_model()` voorbeelden horen bij een verouderde API. Raadpleeg de [actuele referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) en migratiegids voor de geïnstalleerde versie voordat je een expliciete vernieuwing of upgrade probeert; in deze workshop wordt geen gelijkwaardige openbare bewerking geclaimd zonder een geverifieerde API.

### Oefening 7: een redeneermodel vergelijken

Probeer een tweede alias voor een chatmodel dat beschikbaar is op je apparaat. Als de catalogus `phi-4-mini-reasoning` voor jouw hardware aanbiedt, vergelijk het dan met een ander beschikbaar chatmodel aan de hand van dezelfde wiskundevraag. De [modelkaart van Microsoft](https://huggingface.co/microsoft/Phi-4-mini-reasoning) beschrijft de focus op wiskundig redeneren.

Controleer bijvoorbeeld de aliassen in `foundry model list`en voer vervolgens het volgende afzonderlijk uit:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Verwacht resultaat:** Vergelijk de antwoorden met 391 en let op de responstijd en uitvoerlengte. De modellen kunnen verschillende of onjuiste antwoorden geven. Een redeneermodel kan modelspecifieke markeringen bevatten; ga er niet van uit dat alle modellen redeneringen beschikbaar maken of dezelfde tags gebruiken. Als de redeneeralias niet beschikbaar is, vergelijk dan twee beschikbare chatmodellen.

Als een model niet wordt gevonden of niet wordt geladen, geef de catalogus dan opnieuw weer en probeer een compatibele variant. Raadpleeg de [CLI-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) en de SDK-referentie voor je geïnstalleerde versie voordat je hardware-instellingen wijzigt.

---

## Belangrijkste inzichten

| Concept | Wat je hebt geleerd |
|---------|------------------|
| Catalogus en cache | Beschikbare modellen en gedownloade modellen zijn verschillende lijsten. |
| Levenscyclus | Ontdekken → downloaden → laden → gebruiken → ontladen. |
| Aliassen | Korte namen helpen bij het kiezen van een geschikte beschikbare hardwarevariant. |
| Native en REST | Inferentie in het proces vereist geen webservice; OpenAI-compatibele clients gebruiken het optionele lokale eindpunt. |
| Versies | SDK-generaties hebben verschillende API's; gebruik voorbeelden die aansluiten bij je geïnstalleerde pakket. |

## Bronnen

- [Actuele SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-migratiegids](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integratie van de Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chatvoltooiingen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Volgende stappen

Ga verder naar [Deel 3: de SDK gebruiken met OpenAI](part3-sdk-and-apis.md) om een OpenAI-client met een lokaal model te verbinden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->