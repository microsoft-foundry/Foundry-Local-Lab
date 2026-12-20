![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 2: Fördjupning i Foundry Local SDK

> **Mål:** Använd Foundry Local SDK för att hitta och hantera lokala modeller och förstå när du ska använda en lokal webbtjänst.

## Översikt

I del 1 använde du kommandoradsgränssnittet för Foundry Local (CLI) för att utforska modeller. Nu kan du göra samma sak från ett program med hjälp av ett programvaruutvecklingspaket (SDK). Se SDK:t som den del av programmet som förbereder en modell; därefter kan chattkoden använda den för att besvara frågor.

Du utforskar modellens livscykel i Python, JavaScript eller C#. Välj ett språk och gör övningarna i din egen takt. Den [aktuella SDK-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) är den auktoritativa referensen för hela API:et.

## Lärandemål

När labben är klar kan du:

- Förklara skillnaden mellan CLI och SDK.
- Initiera en hanterare och hitta modeller i dess katalog.
- Beskriva skillnaden mellan att hämta, läsa in och läsa ur en modell.
- Förklara alias, maskinvarianter och körningsleverantörer.
- Välja mellan inbyggd inferens och den valfria lokala webbtjänsten.

---

## Förkunskaper

Slutför [Del 1](part1-getting-started.md). Använd Python 3.11–3.14, Node.js 22 eller senare eller .NET 10 SDK för workshopens exempel. Python-versionerna tar också hänsyn till beroendet Agent Framework som används i senare övningar.

CLI är användbart för att utforska katalogen, men det aktuella SDK:t kräver inte CLI på slutanvändarens enhet. Du behöver internetåtkomst för att först hämta paket, modeller och eventuellt körningsleverantörer.

> **Obs:** Workshopprojektet i C# riktar sig till .NET 10, en version med långsiktig support. Supporten för .NET 9 upphörde den 10 november 2026; se [.NET-livscykeln](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Begrepp: SDK och CLI

Båda verktygen hanterar lokala modeller, men de fyller olika behov. Använd CLI interaktivt och SDK när programmet självt behöver hantera modeller.

| Uppgift | CLI | SDK |
|------|-----|-----|
| Hitta modeller | `foundry model list` | Bläddra i hanterarens katalog |
| Hämta en modell | `foundry model download <alias>` | Hämta via ett modellobjekt |
| Granska servern | `foundry server status` | Starta den valfria webbtjänsten och läs av dess URL:er |
| Köra inferens | CLI-kommandon | Inbyggd inferens i processen eller en lokal OpenAI-kompatibel slutpunkt |

Det **styrande planet** förbereder modellen: det hittar, hämtar, läser in och läser ur den. Det **dataplanet** hanterar inferens: skickar en prompt och tar emot det genererade svaret. Inbyggd inferens behöver ingen HTTP-server; ett externt inferens-SDK använder den valfria lokala webbtjänsten.

---

## Labövningar

### Övning 1: Installera SDK:t

Använd beroendefilen i workshopprojektet i stället för att blanda kod från olika SDK-generationer. Kontrollera filerna i din checkout för att se vilka versioner som faktiskt är installerade.

<details>
<summary><h3>🐍 Python</h3></summary>

Skapa en virtuell miljö från rotkatalogen i kodförrådet och aktivera den:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Använd följande på macOS eller Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Det aktuella paketet heter `foundry-local-sdk`, och importeras som `foundry_local_sdk`. Den äldre `foundry_local` importen och initieringen i konstruktorn tillhör det äldre SDK:t; se [migreringsguiden](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Workshopens `package.json` låser versionen till `foundry-local-sdk` 2.5.0. JavaScript-källkoden för v2 finns under [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); den äldre `sdk/js` katalogen beskriver den äldre implementeringen. Blanda inte exempel från olika större paketversioner.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

För ett nytt projekt använder den [aktuella SDK-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) sig av `Microsoft.AI.Foundry.Local`. De plattformsspecifika projektinställningarna, körningsidentifieraren och valfria Linux-GPU-beroendena spelar roll: följ den referensen och [det officiella webbserverprojektet](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)i stället för att kopiera ett gammalt WinML-paketversionsintervall. På [NuGet-paketsidan](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) finns publicerade versioner.

> **Obs:** Projektkonfigurationen i det officiella exemplet kan i sig rikta sig till .NET 9. Kontrollera målet och anpassa det till ett ramverk som stöds innan du använder exemplet som grund för ett nytt projekt; verifiera resultatet på din plattform.

</details>

### Övning 2: Utforska katalogen

En **katalog** listar modeller som är tillgängliga för SDK:t; det betyder inte att alla modeller har hämtats. Börja med snabbstarten för ditt språk i den [aktuella SDK-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Den skapar en hanterare och listar modeller utan att läsa in någon.

| Språk | Initiering och katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, sedan `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, sedan `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, sedan `FoundryLocalManager.Instance.GetCatalogAsync()` och `ListModelsAsync()` |

Åtkomst till singleton-objektet i Python ingår i det aktuella Python-API:et. I JavaScript 2.5.0 använder du hanteraren som returneras av `create()` och frigör den när du är klar.

<details>
<summary><h3>🐍 Python</h3></summary>

Spara det här exemplet som `inspect_catalog.py` i `python`, kör sedan `python inspect_catalog.py` från den katalogen:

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

**Förväntat resultat:** Antalet och upp till tio alias visas. Ingen modell hämtas när listan skapas. Hanteraren stängs även om det inte går att skapa listan.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Prova det här kompletta JavaScript 2.5.0-exemplet efter att du har installerat workshopens beroenden. Spara det som `inspect-catalog.mjs` i `javascript`, kör sedan `node inspect-catalog.mjs`:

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

**Förväntat resultat:** Du ser antalet alias, det valda ID:t samt ID:n och tillgängliga metadata för det aliasets varianter. Antalet och fälten varierar beroende på enhet och katalog. Om aliaset saknas väljer du ett från `foundry model list`. Granskning av katalogen hämtar inte modellen. Exemplet följer [den versionsspecifika JavaScript-modellens API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) och [metadatatyperna](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

I [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)infogar du följande direkt efter `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Kör `dotnet run chat` från `csharp`. **Förväntat resultat:** Antalet och upp till tio alias visas innan exemplet fortsätter med att hämta och läsa in den valda modellen. Kodsnutten är ett tillägg till den befintliga metoden, inte ett fristående program.

</details>

Om du vill granska metadata för olika spår använder du `foundry model info phi-3.5-mini` och `foundry model list --variants` utan att förlita dig på fält från det äldre `FoundryModelInfo` API:et.

### Övning 3: Hämta, läsa in och läsa ur

Följ nu modellens resa. En **cache** är lagring på disk; när modellen läses in flyttas den valda modellen till körningsmiljön för inferens. När den läses ur frigörs minnet, men den hämtade kopian i cachen tas inte bort.

1. Välj ett alias från `foundry model list` eller SDK-katalogen. Ett **alias** är ett kort namn, till exempel `phi-4-mini`, `phi-3.5-mini`, eller `qwen2.5-0.5b`.
2. Hämta modellobjektet med `manager.catalog.get_model(alias)` i Python, `await manager.catalog.getModel(alias)` i JavaScript eller `await catalog.GetModelAsync(alias)` i C#.
3. Kontrollera att sökningen lyckades. Hämta modellen vid behov och läs sedan in den. Läs ur den och rensa resurserna när du är klar.

Läs motsvarande workshopexempel för ett komplett chattexempel: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), eller [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Del 3 vägleder dig genom körningen. Python- och JavaScript-exemplen använder `finally` för att rensa upp; C# exemplet läser ur modellen vid normal körning, så lägg till felsäker rensning när du anpassar det.

| Steg | Python | JavaScript | C# |
|------|--------|------------|----|
| Hämta | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Läs in | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Läs ur | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Det här är enskilda åtgärder på modellen du hämtade i steg 2, inte fristående program. Den hämtade kopian ligger kvar i cachen efter att modellen har lästs ur, så den kan återanvändas vid en senare körning.

Prova hela livscykeln med CLI först; byt alias om det inte är tillgängligt:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Förväntat resultat:** Den cachelagrade modellen finns kvar i listan efter att den har lästs ur. Den första hämtningen kan ta tid. Kommandona hanterar CLI-daemonen; SDK-program hanterar sin egen körningsmiljö i processen och kan ha andra konfigurationer eller cacheplatser. Utgå inte från att listan över inlästa modeller i daemonen är samma lista som i SDK-programmet. Se [CLI-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Om du vill se samma livscykel ur SDK:ts perspektiv använder du det kompletta JavaScript-exemplet i övning 5 nedan. Det kontrollerar cachelagrade och inlästa modeller via sin egen hanterare före och efter åtgärden.

> **Tips:** Den första hämtningen kan ta flera minuter och kräva mycket diskutrymme. Tillgänglighet, modellstorlek och kompatibel maskinvara kan ändras, så kontrollera den aktuella katalogen i stället för att förlita dig på en fast lista. Det [uppströmsprojektet](https://github.com/microsoft/Foundry-Local) beskriver modellfamiljer som GPT-OSS, Qwen, DeepSeek, Mistral och Phi; alla modeller och varianter är inte tillgängliga på alla enheter.

### Övning 4: Förstå varianter och maskinvara

En **variant** är en modell som har förberetts för en viss körningsmiljö eller enhet. En **körningsleverantör** (EP) kopplar inferensen till maskinvara som en processor, GPU eller NPU. Med ett alias kan SDK:t välja en lämplig tillgänglig variant; det garanterar inte en viss enhet eller bästa prestanda i alla konfigurationer.

Kör `foundry model list --variants` och `foundry model info <alias>` för att granska tillgängliga alternativ. Läs referensen för den installerade versionen om du vill veta mer om SDK-specifika metadata och urvalsmetoder.

Metadata kan hjälpa dig att jämföra modellens uppgift, storlek, licens och tillgängliga varianter innan du hämtar den. Kontrollera uppgifterna i den aktuella katalogen; en modell som lämpar sig för chatt passar inte nödvändigtvis för taltranskribering eller verktygsanrop.

Den aktuella [integrationsguiden för inferens](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) innehåller exempel på registrering av körningsleverantörer. Maskinvarustöd och konfiguration varierar mellan plattformar och paketversioner. Utgå inte från att ett separat WinML-paket behövs eller att en viss NPU-leverantör finns; kontrollera den officiella projektkonfigurationen och vilka leverantörer som finns tillgängliga på din enhet.

### Övning 5: Inbyggd inferens eller lokal HTTP?

Inbyggd inferens körs i programmets process. Det är en bra utgångspunkt när bara det programmet behöver modellen. Den [inbyggda chattguiden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) innehåller kompletta, aktuella exempel för varje språk.

Den lokala webbtjänsten exponerar en OpenAI-kompatibel REST-slutpunkt. Använd den när ett OpenAI-SDK eller en annan HTTP-klient behöver anropa modellen. Starta tjänsten innan du läser av den tilldelade URL:en och lägg till `/v1` för OpenAI-klienten enligt anvisningarna i del 3. En dynamiskt tilldelad port gör att du slipper anta att en fast port är ledig.

> **Obs:** JavaScript SDK 2.5.0 använder `ChatSession` i det inbyggda exemplet nedan. Dess äldre direkta `ChatClient` är föråldrat och har ett annat svarsformat. Se [den inbyggda chattguiden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Prova inbyggd strömning och granskning av SDK-livscykeln tillsammans. Spara det här kompletta JavaScript 2.5.0-exemplet som `native-lifecycle.mjs` i `javascript` och kör `node native-lifecycle.mjs`:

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

**Förväntat resultat:** Texten kommer i delar. Efter att modellen har lästs ur visas den inte längre som inläst av den här hanteraren, men den finns kvar i cachen. Andra modeller kan också förekomma i listorna. Exemplet startar inte webbtjänsten. Om enheten behöver ytterligare konfiguration av körningsleverantörer läser du [den officiella integrationsguiden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Felsökning:** Inbyggd generering kan kräva mycket minne för modellens kontextcache. Om allokeringen misslyckas stänger du andra minneskrävande program eller provar en mindre modell, till exempel `qwen2.5-0.5b`, genom att ändra aliaset. Resultat och minneskrav varierar beroende på modell och enhet.

Python och C# elever kan följa de fullständiga exemplen i [guiden för native-chatt](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), och sedan jämföra resultaten med sitt HTTP-exempel från del 3.

### Övning 6: Kontrollera modellversioner och kataloguppdateringar

Den tillgängliga modellkatalogen förändras över tid. I katalogövningen för JavaScript 2.5.0 lägger du till följande efter att ha hämtat `model` för att jämföra den valda varianten med den senaste matchande versionen i katalogen:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Förväntat resultat:** ID:n kan vara samma eller olika. Detta kontrollerar SDK:ts katalogmetadata; det tvingar inte fram en uppdatering, nedladdning, inläsning eller uppgradering av en modell. Granska varianten, storleken, licensen och maskinvarukompatibiliteten innan du väljer en annan version. Metoden dokumenteras i [den versionshanterade katalogkällan](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Den gamla Python-versionens `refresh_catalog()`, `is_model_upgradeable()`, och `upgrade_model()` exempel hör till ett äldre API. Kontrollera den [aktuella referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) och migreringsguiden för den installerade versionen innan du försöker göra en uttrycklig uppdatering eller uppgradering. Den här laborationen hävdar inte att det finns någon motsvarande offentlig funktion utan ett verifierat API.

### Övning 7: Jämför en resonemangsmodell

Prova ett andra alias för en chattmodell som finns tillgänglig på din enhet. Om katalogen erbjuder `phi-4-mini-reasoning` för din maskinvara jämför du den med en annan tillgänglig chattmodell med samma matematikfråga. Microsofts [modellkort](https://huggingface.co/microsoft/Phi-4-mini-reasoning) beskriver dess inriktning på matematiskt resonemang.

När du till exempel har kontrollerat aliasen i `foundry model list`kör du följande separat:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Förväntat resultat:** Jämför svaren med 391 och notera svarstiden och utdatalängden. Modellerna kan ge olika eller felaktiga svar. En resonemangsmodell kan innehålla modellspecifika markörer; anta inte att alla modeller visar resonemang eller använder samma taggar. Om resonemangsaliaset inte är tillgängligt jämför du i stället två tillgängliga chattmodeller.

Om en modell inte hittas eller inte kan läsas in listar du katalogen igen och provar en kompatibel variant. Kontrollera [CLI-referensen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) och SDK-referensen för den installerade versionen innan du ändrar maskinvaruinställningar.

---

## Viktiga slutsatser

| Begrepp | Vad du har lärt dig |
|---------|------------------|
| Katalog och cache | Tillgängliga modeller och nedladdade modeller är två olika listor. |
| Livscykel | Identifiera → ladda ned → läs in → använd → läs ut. |
| Alias | Korta namn gör det enklare att välja en lämplig tillgänglig variant för maskinvaran. |
| Native och REST | Inferens i processen kräver ingen webbtjänst; OpenAI-kompatibla klienter använder den valfria lokala slutpunkten. |
| Versioner | Olika SDK-generationer har olika API:er; använd exempel som passar det installerade paketet. |

## Resurser

- [Aktuell SDK-referens](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-migreringsguide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrering av Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native-chattkompletteringar](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Nästa steg

Fortsätt till [Del 3: Använda SDK:t med OpenAI](part3-sdk-and-apis.md) för att ansluta en OpenAI-klient till en lokal modell.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->