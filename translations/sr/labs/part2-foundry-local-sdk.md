![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Део 2: Детаљан преглед SDK-а за Foundry Local

> **Циљ:** Користите Foundry Local SDK за откривање и управљање локалним моделима и сазнајте када треба користити локалну веб-услугу.

## Преглед

У 1. делу сте користили интерфејс командне линије Foundry Local (CLI) да бисте истражили моделе. Сада исти посао можете обављати из апликације помоћу комплета за развој софтвера (SDK). SDK је део апликације који припрема модел; ваш код за ћаскање затим може да га користи за одговарање на питања.

Истражићете животни циклус модела у језику Python, JavaScript или C#. Изаберите један језик и радите вежбе својим темпом. [Актуелна референца за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) је меродаван извор за комплетан API.

## Циљеви учења

До краја ове лабораторијске вежбе моћи ћете да:

- Објасните разлику између CLI-ја и SDK-а.
- Иницијализујете менаџер и пронађете моделе у његовом каталогу.
- Опишете разлику између преузимања, учитавања и уклањања модела из меморије.
- Објасните алијасе, хардверске варијанте и добављаче извршавања.
- Изаберете између изворног закључивања и опционе локалне веб-услуге.

---

## Предуслови

Завршите [1. део](part1-getting-started.md). За примере на радионици користите Python 3.11–3.14, Node.js 22 или новији, односно .NET 10 SDK. Опсег верзија за Python обухвата и зависност Agent Framework која се користи у каснијим вежбама.

CLI је користан за истраживање каталога, али за актуелни SDK није потребан CLI на крајњем уређају корисника апликације. За почетно преузимање пакета, модела и, потенцијално, добављача извршавања потребан вам је приступ интернету.

> **Напомена:** Пројекат радионице на језику C# циља на .NET 10, издање са дугорочном подршком. Подршка за .NET 9 завршена је 10. новембра 2026; погледајте [животни циклус .NET-а](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Појам: SDK и CLI

Оба алата управљају локалним моделима, али служе различитим потребама. Користите CLI интерактивно, а SDK када ваш програм треба сам да управља моделима.

| Задатак | CLI | SDK |
|------|-----|-----|
| Откривање модела | `foundry model list` | Преглед каталога менаџера |
| Преузимање модела | `foundry model download <alias>` | Преузимање преко објекта модела |
| Преглед сервера | `foundry server status` | Покретање опционе веб-услуге и преглед њених URL адреса |
| Извршавање закључивања | CLI команде | Изворно закључивање унутар процеса или локална крајња тачка компатибилна са OpenAI-јем |

Раван **управљања** припрема модел: открива га, преузима, учитава и уклања из меморије. Раван **података** обавља закључивање: слање упита и пријем генерисаног одговора. За изворно закључивање није потребан HTTP сервер; спољни SDK за закључивање користи опциону локалну веб-услугу.

---

## Лабораторијске вежбе

### Вежба 1: Инсталирање SDK-а

Користите датотеку зависности пројекта радионице уместо спајања кода из различитих генерација SDK-а. Проверите датотеке у својој радној копији да бисте утврдили које су верзије заиста инсталиране.

<details>
<summary><h3>🐍 Python</h3></summary>

У корену спремишта направите виртуелно окружење и активирајте га:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

На macOS-у или Linux-у користите:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Актуелни пакет је `foundry-local-sdk`, а увози се као `foundry_local_sdk`. Старији `foundry_local` увоз и покретање преко конструктора припадају застарелом SDK-у; погледајте [водич за миграцију](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

У радионици се користи `package.json` верзија `foundry-local-sdk` 2.5.0. Изворни код за JavaScript v2 налази се у [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); старији `sdk/js` директоријум описује застарелу имплементацију. Немојте мешати примере из различитих главних верзија пакета.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

За нови пројекат, [актуелна референца за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) користи `Microsoft.AI.Foundry.Local`. Важни су подешавања пројекта специфична за платформу, идентификатор извршног окружења и опционе Linux зависности за GPU: пратите ту референцу и [званични пројекат веб-сервера](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)уместо да копирате застарели опсег верзија WinML пакета. На [страници NuGet пакета](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) наведене су објављене верзије.

> **Напомена:** Конфигурација пројекта званичног примера можда и сама циља на .NET 9. Проверите циљну верзију и прилагодите је подржаном оквиру пре употребе у новом пројекту; проверите резултат на својој платформи.

</details>

### Вежба 2: Истраживање каталога

Каталог **модела** наводи моделе доступне SDK-у; то не значи да је сваки модел преузет. Започните кратким водичем за брзи почетак на свом језику у [актуелној референци за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Он прави менаџер и приказује моделе без учитавања.

| Језик | Иницијализација и каталог |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, затим `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, па `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, па `FoundryLocalManager.Instance.GetCatalogAsync()` и `ListModelsAsync()` |

Приступ преко једног примерка у Python-у део је актуелног Python API-ја. У JavaScript 2.5.0 користите менаџер који враћа `create()` и ослободите га када завршите.

<details>
<summary><h3>🐍 Python</h3></summary>

Сачувајте овај пример као `inspect_catalog.py` у `python`, а затим га покрените `python inspect_catalog.py` из тог директоријума:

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

**Очекивани резултат:** Приказују се број и до десет алијаса. Овим исписом се не преузима ниједан модел. Менаџер се затвара чак и ако испис не успе.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Испробајте овај комплетан пример за JavaScript 2.5.0 након инсталирања зависности радионице. Сачувајте га као `inspect-catalog.mjs` у `javascript`, а затим покрените `node inspect-catalog.mjs`:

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

**Очекивани резултат:** Видећете број алијаса, изабрани ID и ID-ове и доступне метаподатке варијанти тог алијаса. Број и поља зависе од уређаја и каталога. Ако тај алијас није доступан, изаберите неки из `foundry model list`. Прегледом каталога модел се не преузима. Овај пример прати [верзионисани API за JavaScript моделе](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) и [типове метаподатака](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

У [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), уметните следеће одмах после `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Покрените `dotnet run chat` из `csharp`. **Очекивани резултат:** Број и до десет алијаса приказују се пре него што пример настави са преузимањем и учитавањем изабраног модела. Овај исечак се додаје постојећој методи и није самосталан програм.

</details>

За преглед метаподатака кроз различите токове користите `foundry model info phi-3.5-mini` и `foundry model list --variants` без ослањања на поља из старог `FoundryModelInfo` API-ја.

### Вежба 3: Преузимање, учитавање и уклањање из меморије

Сада пратите пут модела. Кеш **представља** складиште на диску; учитавањем се изабрани модел преноси у извршно окружење ради закључивања. Уклањање из меморије ослобађа модел из меморије, али не брише преузету копију из кеша.

1. Изаберите алијас из `foundry model list` или каталога SDK-а. Алијас **је** кратак назив као што је `phi-4-mini`, `phi-3.5-mini`, или `qwen2.5-0.5b`.
2. Преузмите објекат модела помоћу `manager.catalog.get_model(alias)` у Python-у, `await manager.catalog.getModel(alias)` у JavaScript-у или `await catalog.GetModelAsync(alias)` у C#.
3. Проверите да ли је претрага успела. Ако је потребно, преузмите модел, а затим га учитајте. После употребе уклоните га из меморије и очистите ресурсе.

Комплетан пример ћаскања потражите у одговарајућем примеру радионице: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)или [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). У 3. делу водићемо вас кроз његово покретање. Примери за Python и JavaScript користе `finally` за чишћење ресурса; пример за C# уклања модел из меморије у уобичајеном току извршавања, па додајте чишћење које безбедно обрађује грешке када га прилагођавате.

| Корак | Python | JavaScript | C# |
|------|--------|------------|----|
| Преузимање | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Учитавање | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Уклањање из меморије | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Ово су појединачне операције над моделом који сте прибавили у 2. кораку, а не самостални програми. Преузета копија остаје у кешу и након уклањања из меморије, тако да се може поново користити при следећем покретању.

Прво испробајте цео животни циклус преко CLI-ја; замените алијас ако није доступан:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Очекивани резултат:** Кеширани модел остаје на списку након уклањања из меморије. Прво преузимање може потрајати. Ове команде управљају демоном CLI-ја; SDK апликације управљају сопственим извршним окружењем унутар процеса и могу имати другачија подешавања или локације кеша. Немојте претпоставити да је списак учитаних модела демона исти као списак учитаних модела SDK апликације. Погледајте [референцу за CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Да бисте исти животни циклус прегледали из SDK-а, употребите комплетан пример за JavaScript у 5. вежби испод. Он преко сопственог менаџера проверава кеширане и учитане моделе пре и после операције.

> **Савет:** Прво преузимање може потрајати неколико минута и заузети знатан простор на диску. Доступност, величина модела и компатибилан хардвер могу се мењати, зато проверите актуелни каталог уместо да се ослањате на непроменљив списак. На [пројекту узводно](https://github.com/microsoft/Foundry-Local) описане су породице модела, укључујући GPT-OSS, Qwen, DeepSeek, Mistral и Phi; нису сви модели и варијанте доступни на сваком уређају.

### Вежба 4: Разумевање варијанти и хардвера

Варијанта **је** модел припремљен за одређено извршно окружење или уређај. Добављач **извршавања** ((EP)) повезује закључивање са хардвером као што су CPU, GPU или NPU. SDK може да изабере одговарајућу доступну варијанту на основу алијаса; то не гарантује одређени уређај нити најбоље перформансе у свакој конфигурацији.

Покрените `foundry model list --variants` и `foundry model info <alias>` да бисте прегледали доступне опције. За метаподатке и методе избора специфичне за SDK погледајте референцу за инсталирану верзију.

Метаподаци вам могу помоћи да упоредите намену модела, величину, лиценцу и доступне варијанте пре преузимања. Проверите ове податке у актуелном каталогу; модел погодан за ћаскање није нужно погодан за транскрипцију говора или позивање алата.

Актуелни [водич за интеграцију закључивања](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) у примерима обухвата регистрацију добављача извршавања. Подршка и подешавање хардвера разликују се у зависности од платформе и верзије пакета. Немојте претпоставити да је потребан посебан WinML пакет или да је одређени NPU добављач присутан: проверите конфигурацију званичног пројекта и добављаче доступне на вашем уређају.

### Вежба 5: Изворно закључивање или локални HTTP?

Изворно закључивање се извршава у процесу апликације. Добар је почетни избор када је модел потребан само тој апликацији. Водич за [изворно ћаскање](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) садржи актуелне комплетне примере за сваки језик.

Локална веб-услуга обезбеђује REST крајњу тачку компатибилну са OpenAI-јем. Користите је када OpenAI SDK или други HTTP клијент треба да позове модел. Покрените услугу пре него што прочитате додељену URL адресу, а затим додајте `/v1` за OpenAI клијент, као што је приказано у 3. делу. Динамички додељен порт спречава претпоставку да је фиксни порт слободан.

> **Напомена:** JavaScript SDK 2.5.0 користи `ChatSession` за доњи изворни пример. Његов старији директни `ChatClient` је застарео и има другачији формат одговора. Погледајте [водич за изворно ћаскање](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Испробајте изворно стримовање и преглед животног циклуса SDK-а заједно. Сачувајте овај комплетан пример за JavaScript 2.5.0 као `native-lifecycle.mjs` у `javascript` и покрените `node native-lifecycle.mjs`:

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

**Очекивани резултат:** Текст пристиже у деловима. Након уклањања из меморије, модел се више не појављује као учитан код овог менаџера, али остаје кеширан. На списковима се могу појавити и други модели. Овај пример не покреће веб-услугу. Ако је вашем уређају потребно додатно подешавање добављача извршавања, погледајте [званични водич за интеграцију](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Решавање проблема:** Изворно генерисање може да захтева знатну количину меморије за кеш контекста модела. Ако додела меморије не успе, затворите друге апликације које захтевају много меморије или испробајте мањи модел, као што је `qwen2.5-0.5b`, променом алијаса. Резултати и захтеви за меморијом разликују се у зависности од модела и уређаја.

Python и C# Полазници могу да прате комплетне примере у [водичу за изворни ћаскање](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), а затим да упореде резултате са својим HTTP примером из 3. дела.

### Вежба 6: Провера верзија модела и ажурирања каталога

Каталог доступних модела се временом мења. У вежби са каталогом за JavaScript 2.5.0 додајте следеће након што добијете `model` да бисте упоредили изабрану варијанту са најновијом верзијом у каталогу која се подудара:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Очекивани исход:** ИД-ови могу да се подударају или разликују. Овим се проверавају метаподаци каталога SDK-а; не покреће се принудно освежавање, преузимање, учитавање нити надоградња модела. Пре избора друге верзије проверите варијанту, величину, лиценцу и компатибилност са хардвером. Метода је описана у [изворном коду верзионисаног каталога](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Стари примери за Python `refresh_catalog()`, `is_model_upgradeable()`, као и `upgrade_model()` примери застарелог API-ја. Пре покушаја експлицитног освежавања или надоградње, погледајте [актуелну референцу](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) и водич за миграцију за инсталирану верзију; ова лабораторијска вежба не тврди да постоји еквивалентна јавна операција без провереног API-ја.

### Вежба 7: Поређење модела за резоновање

Испробајте други алијас модела за ћаскање који је доступан на вашем уређају. Ако каталог нуди `phi-4-mini-reasoning` за ваш хардвер, упоредите га са другим доступним моделом за ћаскање користећи исти математички задатак. На Microsoft-овој [картици модела](https://huggingface.co/microsoft/Phi-4-mini-reasoning) описано је његово усмерење на математичко резоновање.

На пример, након провере алијаса у `foundry model list`, покрените следеће засебно:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Очекивани исход:** Упоредите одговоре са 391 и обратите пажњу на време одзива и дужину излаза. Модели могу да дају различите или нетачне одговоре. Модел за резоновање може да садржи маркере специфичне за модел; немојте претпостављати да сви модели приказују резоновање или користе исте ознаке. Ако алијас за резоновање није доступан, уместо тога упоредите два доступна модела за ћаскање.

Ако модел није пронађен или не може да се учита, поново излистајте каталог и испробајте компатибилну варијанту. Проверите [референцу за CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) и референцу SDK-а за инсталирану верзију пре промене хардверских подешавања.

---

## Кључне поуке

| Појам | Шта сте научили |
|---------|------------------|
| Каталог и кеш | Доступни модели и преузети модели су различити спискови. |
| Животни циклус | Откривање → преузимање → учитавање → коришћење → ослобађање. |
| Алијаси | Кратки називи олакшавају избор одговарајуће доступне варијанте за хардвер. |
| Изворни режим и REST | Закључивање унутар процеса не захтева веб услугу; клијенти компатибилни са OpenAI-јем користе опциону локалну крајњу тачку. |
| Верзије | Генерације SDK-а имају различите API-је; користите примере прилагођене инсталираном пакету. |

## Ресурси

- [Актуелна референца SDK-а](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Водич за миграцију SDK-а](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Интеграција Inference SDK-а](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Изворно довршавање ћаскања](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Следећи кораци

Наставите на [3. део: Коришћење SDK-а са OpenAI-јем](part3-sdk-and-apis.md) да бисте повезали OpenAI клијент са локалним моделом.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->