![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Част 2: Подробен преглед на Foundry Local SDK

> **Цел:** Използвайте Foundry Local SDK, за да откривате и управлявате локални модели и да разберете кога да използвате локална уеб услуга.

## Общ преглед

В част 1 използвахте интерфейса на командния ред на Foundry Local (CLI) за да разгледате моделите. Сега можете да свършите същото от приложение, като използвате комплект за разработка на софтуер (SDK). Мислете за SDK като за частта от приложението ви, която подготвя модел; след това кодът ви за чат може да го използва, за да отговаря на въпроси.

Ще разгледате жизнения цикъл на модела с Python, JavaScript или C#. Изберете един език и изпълнявайте упражненията със собствено темпо. Актуалната [справка за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) е авторитетният източник за пълния API.

## Цели на обучението

В края на тази лабораторна работа ще можете да:

- Обяснявате разликата между CLI и SDK.
- Инициализирате мениджър и намирате модели в каталога му.
- Описвате разликата между изтегляне, зареждане и разтоварване на модел.
- Обяснявате псевдонимите, хардуерните варианти и доставчиците на изпълнение.
- Избирате между собствено изпълнение на извод и незадължителната локална уеб услуга.

---

## Предварителни изисквания

Завършете [Част 1](part1-getting-started.md). За примерите в уъркшопа използвайте Python 3.11–3.14, Node.js 22 или по-нова версия, или .NET 10 SDK. Обхватът за Python включва и зависимостта Agent Framework, използвана в по-късните упражнения.

CLI е полезен за разглеждане на каталога, но актуалният SDK не изисква CLI на крайното устройство на потребителя на приложението. За първоначалното изтегляне на пакети, модели и евентуално доставчици на изпълнение е необходим достъп до интернет.

> **Забележка:** Проектът на уъркшопа на C# е предназначен за .NET 10 — версия с дългосрочна поддръжка. Поддръжката на .NET 9 приключи на 10 ноември 2026 г.; вижте [жизнения цикъл на .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Понятие: SDK и CLI

И двата инструмента управляват локални модели, но служат за различни цели. Използвайте CLI интерактивно, а SDK — когато програмата ви трябва сама да управлява модели.

| Задача | CLI | SDK |
|------|-----|-----|
| Откриване на модели | `foundry model list` | Преглед на каталога на мениджъра |
| Изтегляне на модел | `foundry model download <alias>` | Изтегляне чрез обект на модел |
| Проверка на сървъра | `foundry server status` | Стартиране на незадължителната уеб услуга и прочитане на URL адресите ѝ |
| Изпълнение на извод | Команди на CLI | Собствено изпълнение в процеса или локална крайна точка, съвместима с OpenAI |

Контролният **слой** подготвя модела: открива го, изтегля го, зарежда го и го разтоварва. Слоят **за обработка на данни** изпълнява извода: изпраща подкана и получава генерирания отговор. За собствено изпълнение на извод не е необходим HTTP сървър; външен SDK за извод използва незадължителната локална уеб услуга.

---

## Лабораторни упражнения

### Упражнение 1: Инсталиране на SDK

Използвайте файла с зависимости на проекта за уъркшопа, вместо да комбинирате код от различни поколения на SDK. Проверете файловете във вашето копие, за да установите действително инсталираните версии.

<details>
<summary><h3>🐍 Python</h3></summary>

От корена на хранилището създайте виртуална среда и я активирайте:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS или Linux използвайте:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Актуалният пакет е `foundry-local-sdk`, импортиран като `foundry_local_sdk`. По-старите `foundry_local` импорт и инициализация чрез конструктор принадлежат към наследения SDK; вижте [ръководството за миграция](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Версията в уъркшопа `package.json` фиксира `foundry-local-sdk` 2.5.0. Изходният код на JavaScript v2 е в [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); по-старата `sdk/js` директория описва наследената реализация. Не смесвайте примери от различни основни версии на пакета.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

За нов проект [актуалната справка за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) използва `Microsoft.AI.Foundry.Local`. Важни са специфичните за платформата настройки на проекта, идентификаторът на средата за изпълнение и незадължителните зависимости за GPU в Linux: следвайте тази справка и [официалния проект на уеб сървъра](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), вместо да копирате стар диапазон от версии на WinML пакет. Страницата на пакета в [NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) съдържа публикуваните версии.

> **Забележка:** Конфигурацията на проекта в официалния пример може да е предназначена за .NET 9. Проверете целевата версия и я адаптирайте към поддържана платформа, преди да използвате проекта за нов проект; проверете резултата на вашата платформа.

</details>

### Упражнение 2: Разглеждане на каталога

Един **каталог** показва моделите, налични за SDK; това не означава, че всеки модел е изтеглен. Започнете с краткото ръководство за бърз старт за вашия език в [актуалната справка за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). То създава мениджър и извежда списък с моделите, без да зарежда нито един от тях.

| Език | Инициализация и каталог |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, след това `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, след това `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, след това `FoundryLocalManager.Instance.GetCatalogAsync()` и `ListModelsAsync()` |

Достъпът до единичния екземпляр в Python е част от актуалния API на Python. В JavaScript 2.5.0 използвайте мениджъра, върнат от `create()` и го освободете, когато приключите.

<details>
<summary><h3>🐍 Python</h3></summary>

Запишете този пример като `inspect_catalog.py` в `python`, след което го изпълнете `python inspect_catalog.py` от тази директория:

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

**Очакван резултат:** Показват се броят и до десет псевдонима. Този списък не изтегля модели. Мениджърът се затваря дори ако извеждането на списъка се провали.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

След като инсталирате зависимостите на уъркшопа, опитайте този завършен пример за JavaScript 2.5.0. Запишете го като `inspect-catalog.mjs` в `javascript`, след което го изпълнете `node inspect-catalog.mjs`:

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

**Очакван резултат:** Ще видите броя на псевдонимите, избрания идентификатор, както и идентификаторите и наличните метаданни за вариантите на този псевдоним. Броят и полетата зависят от устройството и каталога. Ако този псевдоним липсва, изберете друг от `foundry model list`. Разглеждането на каталога не изтегля модела. Този пример следва [версионирания API за модели в JavaScript](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) и [типовете метаданни](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

В [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), вмъкнете следното непосредствено след `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Изпълнете `dotnet run chat` от `csharp`. **Очакван резултат:** Броят и до десет псевдонима се показват, преди примерът да продължи с изтегляне и зареждане на избрания модел. Този фрагмент се добавя към съществуващия метод и не е самостоятелна програма.

</details>

За да проверите метаданните в различните направления, използвайте `foundry model info phi-3.5-mini` и `foundry model list --variants` без да разчитате на полета от стария `FoundryModelInfo` API.

### Упражнение 3: Изтегляне, зареждане и разтоварване

Сега проследете пътя на модела. Един **кеш** е място за съхранение на диска; при зареждане избраният модел се премества в средата за изпълнение, за да се използва за извод. Разтоварването го освобождава от паметта, но не изтрива изтегленото копие от кеша.

1. Изберете псевдоним от `foundry model list` или от каталога на SDK. Един **псевдоним** е кратко име, например `phi-4-mini`, `phi-3.5-mini`, или `qwen2.5-0.5b`.
2. Получете обекта на модела чрез `manager.catalog.get_model(alias)` в Python, `await manager.catalog.getModel(alias)` в JavaScript или `await catalog.GetModelAsync(alias)` в C#.
3. Проверете дали търсенето е успешно. При нужда изтеглете модела, след което го заредете. След употреба го разтоварете и освободете ресурсите.

За пълен пример за чат прочетете съответния пример от уъркшопа: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), или [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Част 3 ще ви преведе през изпълнението му. Примерите за Python и JavaScript използват `finally` за почистване; примерът за C# разтоварва модела при нормално изпълнение, затова добавете надеждно обработване на грешки и почистване, когато го адаптирате.

| Стъпка | Python | JavaScript | C# |
|------|--------|------------|----|
| Изтегляне | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Зареждане | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Разтоварване | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Това са отделни операции с модела, получен в стъпка 2, а не самостоятелни програми. Изтегленото копие остава в кеша и след разтоварването, така че при следващо изпълнение може да се използва отново.

Първо изпробвайте целия жизнен цикъл с CLI; ако псевдонимът не е наличен, заменете го:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Очакван резултат:** Кешираният модел остава в списъка и след разтоварването му. Първото изтегляне може да отнеме време. Тези команди управляват демона на CLI; приложенията със SDK управляват собствената си среда за изпълнение в процеса и може да имат различна конфигурация или местоположение на кеша. Не приемайте, че списъкът със заредени модели на демона е същият като списъкът със заредени модели на приложението със SDK. Вижте [справката за CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

За да проследите същия жизнен цикъл чрез SDK, използвайте пълния пример за JavaScript в Упражнение 5 по-долу. Той проверява кешираните и заредените модели чрез собствения си мениджър преди и след операцията.

> **Съвет:** Първото изтегляне може да отнеме няколко минути и да изисква значително място на диска. Наличността, размерът на моделите и съвместимият хардуер може да се променят, затова проверявайте актуалния каталог, вместо да разчитате на фиксиран списък. В [проекта нагоре по веригата](https://github.com/microsoft/Foundry-Local) са описани семейства модели, включително GPT-OSS, Qwen, DeepSeek, Mistral и Phi; не всеки модел или вариант е наличен на всяко устройство.

### Упражнение 4: Запознаване с вариантите и хардуера

Един **вариант** е модел, подготвен за конкретна среда за изпълнение или устройство. Един **доставчик на изпълнение** ((EP)) свързва извода с хардуер като CPU, GPU или NPU. Псевдонимът позволява на SDK да избере подходящ наличен вариант; той не гарантира конкретно устройство или най-добра производителност при всяка конфигурация.

Изпълнете `foundry model list --variants` и `foundry model info <alias>` за да проверите наличните възможности. За метаданни и методи за избор, специфични за SDK, вижте справката за инсталираната версия.

Метаданните могат да ви помогнат да сравните задачата, размера, лиценза и наличните варианти на модела, преди да го изтеглите. Проверявайте тези данни в актуалния каталог; модел, подходящ за чат, не е непременно подходящ за транскрипция на реч или извикване на инструменти.

Актуалното [ръководство за интеграция на извода](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) включва регистрация на доставчици на изпълнение в примерите си. Поддръжката и настройката на хардуера се различават според платформата и версията на пакета. Не приемайте, че е необходим отделен пакет WinML или че е наличен конкретен доставчик за NPU: проверете официалната конфигурация на проекта и наличните доставчици на вашето устройство.

### Упражнение 5: Собствено изпълнение на извод или локален HTTP?

Собственото изпълнение на извод се извършва в процеса на приложението. То е добра отправна точка, когато само това приложение трябва да използва модела. В [ръководството за собствен чат](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) са дадени пълни актуални примери за всеки език.

Локалната уеб услуга предоставя REST крайна точка, съвместима с OpenAI. Използвайте я, когато SDK на OpenAI или друг HTTP клиент трябва да извика модела. Стартирайте услугата, преди да прочетете назначения ѝ URL адрес, и добавете `/v1` за OpenAI клиента, както е показано в част 3. Динамично зададеният порт предотвратява предположението, че фиксиран порт е свободен.

> **Забележка:** JavaScript SDK 2.5.0 използва `ChatSession` за примера със собствено изпълнение по-долу. По-старият пряк `ChatClient` е отхвърлен и има различен формат на отговора. Вижте [ръководството за собствен чат](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Опитайте заедно поточно предаване при собствено изпълнение на извода и проверка на жизнения цикъл чрез SDK. Запишете този завършен пример за JavaScript 2.5.0 като `native-lifecycle.mjs` в `javascript` и го изпълнете `node native-lifecycle.mjs`:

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

**Очакван резултат:** Текстът пристига на части. След разтоварването моделът вече не фигурира като зареден от този мениджър, но остава кеширан. В списъците може да се показват и други модели. Този пример не стартира уеб услугата. Ако устройството ви изисква допълнителна настройка на доставчик на изпълнение, вижте [официалното ръководство за интеграция](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Отстраняване на неизправности:** Нативното генериране може да изисква значително количество памет за кеша на контекста на модела. Ако заделянето на памет е неуспешно, затворете други приложения, които използват много памет, или опитайте по-малък модел, например `qwen2.5-0.5b`, като промените псевдонима. Резултатите и изискванията за памет варират според модела и устройството.

Python и C# обучаващите се могат да проследят пълните примери в [ръководството за нативен чат](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), а след това да сравнят резултатите с HTTP примера си от част 3.

### Упражнение 6: Проверка на версиите на моделите и актуализациите на каталога

Каталогът с налични модели се променя с времето. В упражнението за каталога в JavaScript 2.5.0 добавете следното, след като получите `model` за да сравните избрания вариант с най-новата съответстваща версия в каталога:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Очакван резултат:** Идентификаторите може да съвпадат или да се различават. Така се проверяват метаданните за каталога на SDK; това не задейства принудително обновяване, изтегляне, зареждане или надстройване на модел. Преди да изберете друга версия, проверете варианта, размера, лиценза и съвместимостта с хардуера. Методът е описан в [изходния код на версионирания каталог](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Старите примери за Python `refresh_catalog()`, `is_model_upgradeable()`, както и `upgrade_model()` примерите са за остарял API. Преди да опитате изрично обновяване или надстройване, проверете [актуалната документация](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) за инсталираната версия и ръководството за миграция; тази лабораторна работа не твърди, че съществува еквивалентна публична операция без потвърден API.

### Упражнение 7: Сравнение на модел за разсъждение

Опитайте втори псевдоним на чат модел, наличен на устройството ви. Ако каталогът предлага `phi-4-mini-reasoning` за вашия хардуер, сравнете го с друг наличен чат модел, като използвате същия математически въпрос. Картата на модела на Microsoft [картата на модела](https://huggingface.co/microsoft/Phi-4-mini-reasoning) описва фокуса му върху математическите разсъждения.

Например, след като проверите псевдонимите в `foundry model list`, изпълнете следното отделно:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Очакван резултат:** Сравнете отговорите с 391 и наблюдавайте времето за отговор и дължината на изхода. Моделите може да дадат различни или неправилни отговори. Модел за разсъждение може да включва специфични за модела маркери; не приемайте, че всички модели разкриват разсъжденията си или използват едни и същи маркери. Ако псевдонимът на модела за разсъждение не е наличен, сравнете два налични чат модела.

Ако даден модел не бъде намерен или не се зареди, изведете отново списъка с каталога и опитайте съвместим вариант. Проверете [справочника за CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) и справочника за SDK за инсталираната от вас версия, преди да променяте хардуерните настройки.

---

## Основни изводи

| Понятие | Какво научихте |
|---------|------------------|
| Каталог и кеш | Списъците с налични модели и изтеглени модели са различни. |
| Жизнен цикъл | Откриване → изтегляне → зареждане → използване → разтоварване. |
| Псевдоними | Кратките имена помагат да изберете подходящ наличен вариант за хардуера. |
| Нативен режим и REST | Извеждането на заключения в процеса не изисква уеб услуга; клиентите, съвместими с OpenAI, използват незадължителната локална крайна точка. |
| Версии | Различните поколения на SDK имат различни API; използвайте примери, съответстващи на инсталирания пакет. |

## Ресурси

- [Актуална документация за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Ръководство за миграция на SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Интеграция с Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Нативни чат допълвания](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Следващи стъпки

Продължете към [Част 3: Използване на SDK с OpenAI](part3-sdk-and-apis.md) за да свържете клиент на OpenAI с локален модел.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->