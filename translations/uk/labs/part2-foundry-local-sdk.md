![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Частина 2: детальний огляд Foundry Local SDK

> **Мета:** Використати Foundry Local SDK для пошуку локальних моделей і керування ними, а також зрозуміти, коли варто використовувати локальну вебслужбу.

## Огляд

У частині 1 ви використовували інтерфейс командного рядка Foundry Local (CLI) для ознайомлення з моделями. Тепер ви можете виконувати ті самі дії з програми за допомогою набору засобів розробки програмного забезпечення (SDK). Уявіть, що SDK — це частина вашої програми, яка готує модель; потім ваш код для чату може використовувати її, щоб відповідати на запитання.

Ви ознайомитеся з життєвим циклом моделі на Python, JavaScript або C#. Виберіть одну мову й виконуйте вправи у власному темпі. Для повного опису API використовуйте [актуальну довідку SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .

## Навчальні цілі

Після завершення цієї лабораторної роботи ви зможете:

- Пояснити різницю між CLI та SDK.
- Ініціалізувати менеджер і знаходити моделі в його каталозі.
- Описати різницю між завантаженням на диск, завантаженням у пам’ять і вивантаженням моделі.
- Пояснити псевдоніми, апаратні варіанти та постачальників виконання.
- Вибирати між нативним інференсом і додатковою локальною вебслужбою.

---

## Передумови

Завершіть [частину 1](part1-getting-started.md). Для прикладів майстерні використовуйте Python 3.11–3.14, Node.js 22 або новішої версії чи .NET 10 SDK. Діапазон версій Python також враховує залежність Agent Framework, що використовується в пізніших вправах.

CLI корисний для ознайомлення з каталогом, але для роботи поточного SDK на пристрої кінцевого користувача програми CLI не потрібен. Для початкового завантаження пакетів, моделей і, можливо, постачальників виконання потрібен доступ до інтернету.

> **Примітка:** Проєкт майстерні для C# орієнтований на .NET 10 — випуск із довгостроковою підтримкою. Підтримка .NET 9 завершилася 10 листопада 2026 року; див. [життєвий цикл .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Поняття: SDK і CLI

Обидва інструменти керують локальними моделями, але слугують для різних потреб. Використовуйте CLI для інтерактивної роботи, а SDK — коли програмі потрібно самостійно керувати моделями.

| Завдання | CLI | SDK |
|------|-----|-----|
| Пошук моделей | `foundry model list` | Перегляд каталогу менеджера |
| Завантаження моделі | `foundry model download <alias>` | Завантаження через об’єкт моделі |
| Перевірка сервера | `foundry server status` | Запуск додаткової вебслужби й перегляд її URL-адрес |
| Виконання інференсу | Команди CLI | Нативний інференс у процесі або локальна кінцева точка, сумісна з OpenAI |

Рівень **керування** готує модель: знаходить, завантажує на диск, завантажує в пам’ять і вивантажує її. Рівень **обробки даних** виконує інференс: надсилає запит і отримує згенеровану відповідь. Для нативного інференсу HTTP-сервер не потрібен; зовнішній SDK для інференсу використовує додаткову локальну вебслужбу.

---

## Лабораторні вправи

### Вправа 1: інсталяція SDK

Використовуйте файл залежностей проєкту майстерні, а не поєднуйте код із різних поколінь SDK. Перевірте файли у своїй копії репозиторію, щоб дізнатися, які версії фактично встановлено.

<details>
<summary><h3>🐍 Python</h3></summary>

У кореневому каталозі репозиторію створіть віртуальне середовище й активуйте його:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

У macOS або Linux виконайте:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Поточний пакет має назву `foundry-local-sdk`, а імпортується як `foundry_local_sdk`. Старий спосіб імпорту та ініціалізації через конструктор належать до застарілого SDK; див. `foundry_local` посібник із міграції [📘 JavaScript](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

У майстерні `package.json` зафіксовано версію `foundry-local-sdk` 2.5.0. Вихідний код JavaScript v2 розташований у [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); у старішому `sdk/js` каталозі описано застарілу реалізацію. Не поєднуйте приклади з різних основних версій пакета.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Для нового проєкту в [актуальній довідці SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) використовується `Microsoft.AI.Foundry.Local`. Важливі параметри проєкту для конкретної платформи, ідентифікатор середовища виконання та додаткові залежності GPU для Linux: дотримуйтеся цієї довідки й [офіційного проєкту вебсервера](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), а не копіюйте старий діапазон версій пакета WinML. На [сторінці пакета NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) наведено опубліковані версії.

> **Примітка:** У конфігурації проєкту офіційного прикладу може бути вказано цільову платформу .NET 9. Перш ніж використовувати його як основу нового проєкту, перевірте цільову платформу й адаптуйте її до версії з підтримкою; перевірте результат на своїй платформі.

</details>

### Вправа 2: ознайомлення з каталогом

Каталог **моделей** містить моделі, доступні для SDK; це не означає, що кожну з них уже завантажено на пристрій. Почніть із короткого посібника для своєї мови в [актуальній довідці SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). У ньому створюється менеджер і виводиться список моделей без завантаження жодної з них у пам’ять.

| Мова | Ініціалізація та каталог |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, потім `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, потім `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, потім `FoundryLocalManager.Instance.GetCatalogAsync()` і `ListModelsAsync()` |

Доступ до singleton-об’єкта в Python є частиною поточного API Python. У JavaScript 2.5.0 використовуйте менеджер, який повертає `create()` , і звільніть його ресурси після завершення роботи.

<details>
<summary><h3>🐍 Python</h3></summary>

Збережіть цей приклад у файлі `inspect_catalog.py` у каталозі `python`, а потім запустіть `python inspect_catalog.py` із цього каталогу:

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

**Очікуваний результат:** З’являться кількість і до десяти псевдонімів. Під час такого перегляду жодна модель не завантажується на пристрій. Менеджер буде закрито, навіть якщо під час виведення списку станеться помилка.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Після встановлення залежностей майстерні спробуйте цей повний приклад для JavaScript 2.5.0. Збережіть його у файлі `inspect-catalog.mjs` у каталозі `javascript`, а потім запустіть `node inspect-catalog.mjs`:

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

**Очікуваний результат:** Ви побачите кількість псевдонімів, вибраний ідентифікатор, а також ідентифікатори й доступні метадані варіантів цього псевдоніма. Кількість і поля залежать від пристрою та каталогу. Якщо цього псевдоніма немає, виберіть інший із `foundry model list`. Перегляд каталогу не завантажує модель на пристрій. У цьому прикладі використовується [версійований API моделей JavaScript](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) і [типи метаданих](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

У [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)вставте наведений нижче код одразу після `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Запустіть `dotnet run chat` із `csharp`. **Очікуваний результат:** Перш ніж приклад продовжить завантаження на пристрій і в пам’ять вибраної моделі, з’являться кількість і до десяти псевдонімів. Цей фрагмент потрібно додати до наявного методу; це не окрема програма.

</details>

Щоб переглянути метадані різних типів, використовуйте `foundry model info phi-3.5-mini` і `foundry model list --variants` не покладаючись на поля зі старого `FoundryModelInfo` API.

### Вправа 3: завантаження на диск, завантаження в пам’ять і вивантаження

Тепер простежте шлях моделі. Кеш **— це сховище на диску; завантаження в пам’ять переміщує вибрану модель до середовища виконання для інференсу. Вивантаження звільняє пам’ять, але не видаляє завантажену копію з кешу.** Виберіть псевдонім із

1. або каталогу SDK. Псевдонім `foundry model list` — це коротка назва, наприклад **; або** Отримайте об’єкт моделі за допомогою `phi-4-mini`, `phi-3.5-mini`у Python, `qwen2.5-0.5b`.
2. у JavaScript або `manager.catalog.get_model(alias)` у C `await manager.catalog.getModel(alias)` Перевірте, чи вдалося отримати об’єкт. За потреби завантажте модель на диск, а потім у пам’ять. Після використання вивантажте її та очистьте ресурси. `await catalog.GetModelAsync(alias)` Щоб ознайомитися з повним прикладом чату, прочитайте відповідний зразок із майстерні:#.
3. , або

. У частині 3 ви виконаєте цей приклад. У зразках для Python і JavaScript для очищення використовується [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs); зразок для C [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)вивантажує модель за звичайного завершення роботи, тому під час адаптації додайте безпечне оброблення помилок і очищення ресурсів. `finally` Крок# Python

| JavaScript | C | Завантаження на диск | Завантаження в пам’ять# |
|------|--------|------------|----|
| Вивантаження | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Це окремі операції над моделлю, яку ви отримали на кроці 2, а не самостійні програми. Після вивантаження завантажена копія залишається в кеші, тож під час наступного запуску її можна використати повторно. | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Спочатку спробуйте виконати повний життєвий цикл за допомогою CLI; якщо псевдонім недоступний, замініть його: | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Очікуваний результат

Кешована модель і далі відображається у списку після вивантаження. Перше завантаження на пристрій може тривати певний час. Ці команди керують фоновою службою CLI; програми SDK керують власним середовищем виконання в процесі й можуть мати іншу конфігурацію або розташування кешу. Не припускайте, що список завантажених моделей у фоновій службі збігається зі списком завантажених моделей у програмі SDK. Див.

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**довідку CLI:** Щоб побачити той самий життєвий цикл через SDK, скористайтеся повним прикладом JavaScript із вправи 5 нижче. До й після операції він перевіряє кешовані та завантажені моделі за допомогою власного менеджера. [Порада](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Перше завантаження на пристрій може тривати кілька хвилин і потребувати значного обсягу дискового простору. Доступність, розмір моделей і сумісність із обладнанням можуть змінюватися, тому перевіряйте актуальний каталог, а не покладайтеся на незмінний список. У

> **проєкті вище за течією:** описано сімейства моделей, зокрема GPT-OSS, Qwen, DeepSeek, Mistral і Phi; не кожна модель або варіант доступні на кожному пристрої. [Вправа 4: варіанти й обладнання](https://github.com/microsoft/Foundry-Local) Варіант

### — це модель, підготовлена для певного середовища виконання або пристрою. Постачальник виконання

(EP) **з’єднує інференс з обладнанням, як-от CPU, GPU або NPU. SDK може вибрати відповідний доступний варіант за псевдонімом; це не гарантує використання певного пристрою чи найкращої продуктивності в кожній конфігурації.** Виконайте **і** (для перегляду доступних варіантів. Щоб дізнатися про метадані й методи вибору, специфічні для SDK, зверніться до довідки для встановленої версії.) Метадані допоможуть порівняти завдання моделі, її розмір, ліцензію та доступні варіанти перед завантаженням на пристрій. Перевіряйте ці відомості в актуальному каталозі: модель, придатна для чату, не обов’язково підходить для транскрибування мовлення чи виклику інструментів.

Актуальний `foundry model list --variants` посібник з інтеграції інференсу `foundry model info <alias>` містить приклади реєстрації постачальників виконання. Підтримка й налаштування обладнання відрізняються залежно від платформи та версії пакета. Не припускайте, що потрібен окремий пакет WinML або що доступний певний постачальник NPU: перевірте офіційну конфігурацію проєкту й доступних постачальників на своєму пристрої.

Вправа 5: нативний інференс чи локальний HTTP?

Нативний інференс виконується в процесі програми. Це зручний варіант для початку, коли модель потрібна лише цій програмі. У [посібнику з нативного чату](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) наведено повні актуальні приклади для кожної мови.

### Локальна вебслужба надає REST-кінцеву точку, сумісну з OpenAI. Використовуйте її, коли для виклику моделі потрібен OpenAI SDK або інший HTTP-клієнт. Перш ніж читати призначену їй URL-адресу, запустіть службу, а для клієнта OpenAI додайте

як показано в частині 3. Динамічно призначений порт позбавляє потреби припускати, що фіксований порт вільний. [Примітка](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) У JavaScript SDK 2.5.0 для наведеного нижче нативного прикладу використовується

. Старіший прямий `/v1` застарів і має інший формат відповіді. Див.

> **посібник з нативного чату:** Спробуйте поєднати потокову передачу нативного інференсу з перевіркою життєвого циклу через SDK. Збережіть цей повний приклад для JavaScript 2.5.0 у файлі `ChatSession` у каталозі `ChatClient` і запустіть [Очікуваний результат](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Текст надходить частинами. Після вивантаження модель більше не відображається як завантажена в пам’ять цим менеджером, але залишається в кеші. У списках можуть також відображатися інші моделі. У цьому прикладі вебслужба не запускається. Якщо для вашого пристрою потрібне додаткове налаштування постачальника виконання, зверніться до `native-lifecycle.mjs` офіційного посібника з інтеграції `javascript` . `node native-lifecycle.mjs`:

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

**Очікуваний результат:** Текст надходить частинами. Після вивантаження модель більше не відображається як завантажена в пам’ять цим менеджером, але залишається в кеші. У списках можуть також відображатися інші моделі. У цьому прикладі вебслужба не запускається. Якщо для вашого пристрою потрібне додаткове налаштування постачальника виконання, зверніться до [офіційного посібника з інтеграції](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Усунення несправностей:** Для нативної генерації може знадобитися значний обсяг пам’яті для кешу контексту моделі. Якщо виділення пам’яті не вдається, закрийте інші програми, що інтенсивно використовують пам’ять, або спробуйте меншу модель, наприклад `qwen2.5-0.5b`, змінивши псевдонім. Результати й вимоги до пам’яті залежать від моделі та пристрою.

Python і C# Учні можуть переглянути повні приклади в [посібнику з нативного чату](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), а потім порівняти результати зі зразком HTTP із частини 3.

### Вправа 6: перевірка версій моделей і оновлень каталогу

Доступний каталог моделей змінюється з часом. У вправі з каталогом JavaScript 2.5.0 додайте наведене нижче після отримання `model` щоб порівняти вибраний варіант із найновішою відповідною версією в каталозі:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Очікуваний результат:** Ідентифікатори можуть збігатися або відрізнятися. Це перевіряє метадані каталогу SDK; воно не запускає примусове оновлення, завантаження, завантаження в пам’ять чи оновлення версії моделі. Перш ніж вибирати іншу версію, перевірте її варіант, розмір, ліцензію та сумісність з обладнанням. Метод описано в [версійному джерелі каталогу](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Старі приклади Python `refresh_catalog()`, `is_model_upgradeable()`, а `upgrade_model()` належать до застарілого API. Перш ніж намагатися виконати явне оновлення чи оновити версію, перевірте [актуальну довідку](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) та посібник із міграції для встановленої версії; у цій практичній роботі не стверджується, що існує еквівалентна загальнодоступна операція, якщо її API не перевірено.

### Вправа 7: порівняння моделі для міркувань

Спробуйте другий псевдонім чат-моделі, доступний на вашому пристрої. Якщо каталог пропонує `phi-4-mini-reasoning` для вашого обладнання, порівняйте її з іншою доступною чат-моделлю, використовуючи те саме математичне запитання. У картці моделі Microsoft [описано](https://huggingface.co/microsoft/Phi-4-mini-reasoning) її призначеність для математичних міркувань.

Наприклад, перевіривши псевдоніми в `foundry model list`, запустіть наведене нижче окремо:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Очікуваний результат:** Порівняйте відповіді з 391 і зверніть увагу на час відгуку та довжину виводу. Моделі можуть давати різні або неправильні відповіді. Модель для міркувань може містити специфічні для неї маркери; не припускайте, що всі моделі надають доступ до міркувань або використовують однакові теги. Якщо псевдонім моделі для міркувань недоступний, порівняйте натомість дві доступні чат-моделі.

Якщо модель не знайдено або не вдається завантажити її в пам’ять, знову виведіть список каталогу й спробуйте сумісний варіант. Перегляньте [довідку CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) і довідку SDK для встановленої версії, перш ніж змінювати налаштування обладнання.

---

## Основні висновки

| Поняття | Що ви дізналися |
|---------|------------------|
| Каталог і кеш | Доступні моделі та завантажені моделі — це різні списки. |
| Життєвий цикл | Виявити → завантажити → завантажити в пам’ять → використовувати → вивантажити з пам’яті. |
| Псевдоніми | Короткі назви допомагають вибрати відповідний доступний варіант для обладнання. |
| Нативний режим і REST | Для логічного виведення в межах процесу вебслужба не потрібна; клієнти, сумісні з OpenAI, використовують необов’язкову локальну кінцеву точку. |
| Версії | У різних поколіннях SDK використовуються різні API; беріть приклади, що відповідають установленому пакету. |

## Ресурси

- [Актуальна довідка SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Посібник із міграції SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Інтеграція SDK для логічного виведення](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Нативні чат-завершення](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Наступні кроки

Перейдіть до [Частини 3: використання SDK з OpenAI](part3-sdk-and-apis.md) щоб підключити клієнт OpenAI до локальної моделі.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->