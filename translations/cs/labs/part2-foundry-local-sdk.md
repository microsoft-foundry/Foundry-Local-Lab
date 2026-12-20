![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 2: Podrobný rozbor SDK Foundry Local

> **Cíl:** Pomocí SDK Foundry Local vyhledávejte a spravujte místní modely a zjistěte, kdy použít místní webovou službu.

## Přehled

V části 1 jste pomocí rozhraní příkazového řádku Foundry Local (CLI) prozkoumali modely. Stejnou práci nyní můžete provádět z aplikace pomocí sady pro vývoj softwaru (SDK). Představte si SDK jako část aplikace, která připraví model; váš chatovací kód jej pak může použít k zodpovídání otázek.

Prozkoumáte životní cyklus modelu v jazyce Python, JavaScript nebo C#. Vyberte si jeden jazyk a postupujte cvičeními vlastním tempem. Aktuální [referenční příručka SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) je závaznou referenční příručkou pro celé API.

## Výukové cíle

Na konci tohoto laboratorního cvičení budete umět:

- Vysvětlit rozdíl mezi CLI a SDK.
- Inicializovat správce a vyhledávat modely v jeho katalogu.
- Popsat rozdíl mezi stažením, načtením a uvolněním modelu.
- Vysvětlit aliasy, hardwarové varianty a poskytovatele spouštění.
- Vybrat mezi nativním odvozováním a volitelnou místní webovou službou.

---

## Požadavky

Dokončete [část 1](part1-getting-started.md). V příkladech k workshopu použijte Python 3.11–3.14, Node.js 22 nebo novější, případně SDK .NET 10. Rozsah verzí Pythonu zohledňuje také závislost Agent Framework použitou v pozdějších cvičeních.

CLI se hodí k prozkoumávání katalogu, aktuální SDK ale nevyžaduje instalaci CLI na koncovém zařízení uživatele aplikace. Pro počáteční stahování balíčků, modelů a případně poskytovatelů spouštění potřebujete přístup k internetu.

> **Poznámka:** Workshopový projekt v C# cílí na .NET 10, verzi s dlouhodobou podporou. Podpora .NET 9 skončila 10. listopadu 2026; viz [životní cyklus .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Pojem: SDK a CLI

Oba nástroje spravují místní modely, ale slouží k různým účelům. CLI používejte interaktivně; SDK použijte, když váš program potřebuje modely spravovat sám.

| Úloha | CLI | SDK |
|------|-----|-----|
| Vyhledávání modelů | `foundry model list` | Procházení katalogu správce |
| Stažení modelu | `foundry model download <alias>` | Stažení prostřednictvím objektu modelu |
| Kontrola serveru | `foundry server status` | Spuštění volitelné webové služby a zobrazení jejích adres URL |
| Spuštění odvozování | Příkazy CLI | Nativní odvozování v procesu nebo místní koncový bod kompatibilní s OpenAI |

Řídicí **rovina** připraví model: vyhledá jej, stáhne, načte a uvolní. Datová **rovina** zajišťuje odvozování: odesílání zadání a přijímání vygenerované odpovědi. Nativní odvozování nepotřebuje server HTTP; externí SDK pro odvozování používá volitelnou místní webovou službu.

---

## Laboratorní cvičení

### Cvičení 1: Instalace SDK

Použijte soubor závislostí projektu workshopu namísto kombinování kódu z různých generací SDK. V souborech ve vašem pracovním adresáři ověřte skutečně nainstalované verze.

<details>
<summary><h3>🐍 Python</h3></summary>

V kořenovém adresáři úložiště vytvořte virtuální prostředí a aktivujte ho:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systému macOS nebo Linux použijte:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Aktuální balíček je `foundry-local-sdk`, importuje se jako `foundry_local_sdk`. Starší `foundry_local` import a inicializace pomocí konstruktoru patří ke starší SDK; viz [průvodce migrací](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

V workshopu je pomocí `package.json` pevně určena `foundry-local-sdk` verze 2.5.0. Zdrojový kód JavaScriptu v2 se nachází v [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); starší adresář `sdk/js` popisuje starší implementaci. Nekombinujte příklady z různých hlavních verzí balíčku.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Pro nový projekt používá [aktuální referenční příručka SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) následující `Microsoft.AI.Foundry.Local`. Důležitá jsou nastavení projektu specifická pro platformu, identifikátor modulu runtime a volitelné závislosti GPU pro Linux: postupujte podle této příručky a [oficiálního projektu webového serveru](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), místo abyste kopírovali starý rozsah verzí balíčku WinML. Na [stránce balíčku NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) jsou uvedeny publikované verze.

> **Poznámka:** Konfigurace projektu v oficiální ukázce může sama cílit na .NET 9. Před použitím jako základu nového projektu zkontrolujte cílovou verzi a upravte ji na podporovanou verzi frameworku; výsledek ověřte na své platformě.

</details>

### Cvičení 2: Prozkoumání katalogu

Katalog **modelů** uvádí modely dostupné v SDK; neznamená to, že jsou všechny stažené. Začněte stručným průvodcem pro svůj jazyk v [aktuální referenční příručce SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Vytvoří správce a vypíše modely, aniž by některý načetl.

| Jazyk | Inicializace a katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, potom `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, potom `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, potom `FoundryLocalManager.Instance.GetCatalogAsync()` a `ListModelsAsync()` |

Přístup k singletonu v Pythonu je součástí aktuálního API Pythonu. V JavaScriptu 2.5.0 použijte správce vráceného voláním `create()` a po dokončení jej uvolněte.

<details>
<summary><h3>🐍 Python</h3></summary>

Uložte tento příklad jako `inspect_catalog.py` do adresáře `python`a poté jej spusťte `python inspect_catalog.py` z tohoto adresáře:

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

**Očekávaný výsledek:** Zobrazí se počet a až deset aliasů. Tento výpis nestahuje žádný model. Správce se zavře, i když výpis selže.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Po instalaci závislostí workshopu vyzkoušejte tento úplný příklad v JavaScriptu 2.5.0. Uložte jej jako `inspect-catalog.mjs` do adresáře `javascript`a poté jej spusťte `node inspect-catalog.mjs`:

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

**Očekávaný výsledek:** Uvidíte počet aliasů, vybrané ID a ID i dostupná metadata variant daného aliasu. Počet a pole se liší podle zařízení a katalogu. Pokud tento alias chybí, vyberte některý z `foundry model list`. Prohlížení katalogu model nestahuje. Tento příklad odpovídá [verzovanému API modelů pro JavaScript](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) a [typům metadat](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

V souboru [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), vložte následující kód hned za `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Spusťte `dotnet run chat` z `csharp`. **Očekávaný výsledek:** Než ukázka pokračuje stažením a načtením vybraného modelu, zobrazí se počet a až deset aliasů. Tento úryvek doplňuje existující metodu, nejde o samostatný program.

</details>

Chcete-li prohlédnout metadata napříč jednotlivými větvemi, použijte `foundry model info phi-3.5-mini` a `foundry model list --variants` a nespoléhejte se na pole ze starého `FoundryModelInfo` API.

### Cvičení 3: Stažení, načtení a uvolnění

Nyní projděte cestu modelu. Mezipaměť **modelu** je úložiště na disku; načtením se vybraný model přesune do běhového prostředí pro odvozování. Uvolněním se odstraní z paměti, stažená kopie v mezipaměti se ale nesmaže.

1. Vyberte alias z `foundry model list` nebo z katalogu SDK. Objekt **alias** je krátký název, například `phi-4-mini`, `phi-3.5-mini`, nebo `qwen2.5-0.5b`.
2. Získejte objekt modelu pomocí `manager.catalog.get_model(alias)` v Pythonu, `await manager.catalog.getModel(alias)` v JavaScriptu nebo `await catalog.GetModelAsync(alias)` v C#.
3. Zkontrolujte, že vyhledávání uspělo. V případě potřeby model stáhněte a poté načtěte. Po použití jej uvolněte a ukliďte prostředky.

Úplný příklad chatu najdete v odpovídající ukázce workshopu: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)nebo [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Část 3 vás provede jeho spuštěním. Ukázky v Pythonu a JavaScriptu používají `finally` k úklidu; ukázka v C# uvolňuje model při běžném průběhu, při úpravách proto doplňte bezpečný úklid při chybě.

| Krok | Python | JavaScript | C# |
|------|--------|------------|----|
| Stažení | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Načtení | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Uvolnění | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Jde o samostatné operace s modelem získaným v kroku 2, nikoli o samostatné programy. Stažená kopie zůstane po uvolnění v mezipaměti, takže ji lze při dalším spuštění znovu použít.

Nejprve vyzkoušejte celý životní cyklus pomocí CLI; pokud alias není k dispozici, nahraďte jej jiným:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Očekávaný výsledek:** Model zůstane v seznamu uložených modelů i po uvolnění. První stažení může chvíli trvat. Tyto příkazy spravují démona CLI; aplikace SDK spravují vlastní běhové prostředí v procesu a mohou mít jiné nastavení nebo umístění mezipaměti. Nepředpokládejte, že seznam načtených modelů démona odpovídá seznamu načtených modelů aplikace SDK. Viz [referenční příručka CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Stejný životní cyklus z pohledu SDK můžete prozkoumat pomocí úplného příkladu v JavaScriptu v níže uvedeném cvičení 5. Příklad pomocí vlastního správce kontroluje modely v mezipaměti i načtené modely před operací a po ní.

> **Tip:** První stažení může trvat několik minut a zabrat značné místo na disku. Dostupnost, velikost modelů a kompatibilní hardware se mohou měnit, proto se řiďte aktuálním katalogem, nikoli neměnným seznamem. Projekt [proti proudu](https://github.com/microsoft/Foundry-Local) popisuje rodiny modelů včetně GPT-OSS, Qwen, DeepSeek, Mistral a Phi; ne každý model nebo varianta je dostupná na každém zařízení.

### Cvičení 4: Varianty a hardware

Varianta **modelu** je model připravený pro konkrétní běhové prostředí nebo zařízení. Poskytovatel **spouštění** ((EP)) propojuje odvozování s hardwarem, například procesorem, GPU nebo NPU. Alias umožňuje SDK vybrat vhodnou dostupnou variantu; nezaručuje konkrétní zařízení ani nejlepší výkon ve všech konfiguracích.

Spusťte `foundry model list --variants` a `foundry model info <alias>` a prohlédněte si dostupné možnosti. Informace o metadatech a metodách výběru specifických pro SDK najdete v příručce pro nainstalovanou verzi.

Metadata vám mohou před stažením pomoci porovnat úlohu modelu, jeho velikost, licenci a dostupné varianty. Tyto údaje ověřte v aktuálním katalogu; model vhodný pro chat nemusí být vhodný k přepisu řeči nebo volání nástrojů.

Aktuální [průvodce integrací odvozování](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) obsahuje ve svých příkladech registraci poskytovatelů spouštění. Podpora a nastavení hardwaru se liší podle platformy a verze balíčku. Nepředpokládejte, že je nutný samostatný balíček WinML nebo že je k dispozici konkrétní poskytovatel NPU: ověřte konfiguraci oficiálního projektu a dostupné poskytovatele svého zařízení.

### Cvičení 5: Nativní odvozování, nebo místní HTTP?

Nativní odvozování běží v procesu aplikace. Je dobrým výchozím bodem, když model potřebuje pouze tato aplikace. Úplné aktuální příklady pro každý jazyk najdete v [průvodci nativním chatem](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) .

Místní webová služba zpřístupňuje koncový bod REST kompatibilní s OpenAI. Použijte ji, když model potřebuje volat SDK OpenAI nebo jiný klient HTTP. Před zjištěním přidělené adresy URL službu spusťte a připojte `/v1` pro klienta OpenAI, jak je uvedeno v části 3. Dynamicky přidělený port nevyžaduje předpoklad, že je volný pevně daný port.

> **Poznámka:** SDK JavaScriptu 2.5.0 používá pro níže uvedený nativní příklad `ChatSession` . Starší přímé volání `ChatClient` je zastaralé a má odlišný formát odpovědi. Viz [průvodce nativním chatem](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Vyzkoušejte nativní streamování spolu s kontrolou životního cyklu SDK. Uložte tento úplný příklad v JavaScriptu 2.5.0 jako `native-lifecycle.mjs` do adresáře `javascript` a spusťte `node native-lifecycle.mjs`:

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

**Očekávaný výsledek:** Text přichází po částech. Po uvolnění se model již nezobrazuje jako načtený v tomto správci, ale zůstává uložený v mezipaměti. V seznamech se mohou objevit i další modely. Tento příklad nespouští webovou službu. Pokud vaše zařízení vyžaduje další nastavení poskytovatele spouštění, nahlédněte do [oficiálního průvodce integrací](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Řešení problémů:** Nativní generování může vyžadovat značné množství paměti pro mezipaměť kontextu modelu. Pokud se alokace nezdaří, zavřete jiné aplikace náročné na paměť nebo zkuste menší model, například `qwen2.5-0.5b`, změnou aliasu. Výsledky a požadavky na paměť se liší podle modelu a zařízení.

Pythonu a C## Uživatelé se mohou řídit úplnými příklady v [příručce k nativnímu chatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), a pak porovnat výsledky se svým ukázkovým příkladem HTTP z části 3.

### Cvičení 6: Kontrola verzí modelů a aktualizací katalogu

Dostupný katalog modelů se v průběhu času mění. V cvičení s katalogem JavaScriptu 2.5.0 přidejte následující kód po získání `model` a porovnejte vybranou variantu s nejnovější odpovídající verzí v katalogu:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Očekávaný výsledek:** ID se mohou shodovat, ale také lišit. Tím se kontrolují metadata katalogu SDK; nedochází tím k vynucení obnovení, stažení, načtení ani upgradu modelu. Než zvolíte jinou verzi, ověřte variantu, velikost, licenci a kompatibilitu s hardwarem. Metoda je popsána v [zdrojovém kódu verzovaného katalogu](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Staré příklady Pythonu `refresh_catalog()`, `is_model_upgradeable()`, a `upgrade_model()` příklady patří ke starému API. Než se pokusíte o explicitní obnovení nebo upgrade, podívejte se do [aktuální referenční dokumentace](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) a průvodce migrací; toto cvičení netvrdí, že existuje odpovídající veřejná operace, pokud nebylo ověřeno API.

### Cvičení 7: Porovnání modelu pro uvažování

Vyzkoušejte druhý alias chatovacího modelu dostupný na vašem zařízení. Pokud katalog nabízí `phi-4-mini-reasoning` pro váš hardware, porovnejte jej s jiným dostupným chatovacím modelem pomocí stejné matematické otázky. Karta modelu společnosti Microsoft [karta modelu](https://huggingface.co/microsoft/Phi-4-mini-reasoning) popisuje jeho zaměření na matematické uvažování.

Například po kontrole aliasů v `foundry model list`spusťte samostatně následující kód:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Očekávaný výsledek:** Porovnejte odpovědi s hodnotou 391 a sledujte dobu odezvy a délku výstupu. Modely mohou poskytnout různé nebo nesprávné odpovědi. Model pro uvažování může obsahovat značky specifické pro daný model; nepředpokládejte, že všechny modely zpřístupňují uvažování nebo používají stejné značky. Pokud alias modelu pro uvažování není dostupný, porovnejte místo toho dva dostupné chatovací modely.

Pokud model nelze najít nebo se nenačte, znovu vypište katalog a zkuste kompatibilní variantu. Než změníte nastavení hardwaru, podívejte se do [referenční příručky CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) a do referenční příručky SDK pro nainstalovanou verzi.

---

## Klíčová shrnutí

| Koncept | Co jste se naučili |
|---------|------------------|
| Katalog a mezipaměť | Dostupné modely a stažené modely jsou dva různé seznamy. |
| Životní cyklus | Vyhledat → stáhnout → načíst → použít → uvolnit. |
| Aliasy | Krátké názvy usnadňují výběr vhodné varianty dostupné pro daný hardware. |
| Nativní použití a REST | Odvozování přímo v procesu nevyžaduje webovou službu; klienti kompatibilní s OpenAI používají volitelný místní koncový bod. |
| Verze | Jednotlivé generace SDK mají různá API; používejte příklady odpovídající nainstalovanému balíčku. |

## Zdroje

- [Aktuální referenční dokumentace SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Průvodce migrací SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrace Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Nativní dokončování chatů](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Další kroky

Pokračujte na [Část 3: Použití SDK s OpenAI](part3-sdk-and-apis.md) a připojte klienta OpenAI k místnímu modelu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->