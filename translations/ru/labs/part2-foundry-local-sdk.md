![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Часть 2: подробный разбор SDK Foundry Local

> **Цель:** Научиться использовать SDK Foundry Local для поиска локальных моделей и управления ими, а также понимать, когда следует использовать локальный веб-сервис.

## Обзор

В части 1 вы использовали интерфейс командной строки Foundry Local (CLI) для изучения моделей. Теперь вы можете выполнять те же задачи из приложения с помощью комплекта средств разработки программного обеспечения (SDK). Представьте, что SDK — это часть приложения, которая подготавливает модель; затем ваш код чата может использовать её для ответов на вопросы.

Вы изучите жизненный цикл модели на Python, JavaScript или C#. Выберите один язык и выполняйте упражнения в своём темпе. [Актуальная справочная документация SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) содержит полный и авторитетный справочник по API.

## Цели обучения

К концу этой лабораторной работы вы сможете:

- Объяснить разницу между CLI и SDK.
- Инициализировать диспетчер и находить модели в его каталоге.
- Описать разницу между скачиванием, загрузкой в память и выгрузкой модели.
- Объяснить, что такое псевдонимы, аппаратные варианты и провайдеры выполнения.
- Выбрать между нативным инференсом и дополнительным локальным веб-сервисом.

---

## Предварительные требования

Завершите [часть 1](part1-getting-started.md). Для примеров практикума используйте Python 3.11–3.14, Node.js 22 или более поздней версии либо .NET 10 SDK. Диапазон версий Python также учитывает зависимость Agent Framework, используемую в последующих упражнениях.

CLI удобен для изучения каталога, но для текущего SDK не требуется устанавливать CLI на устройство конечного пользователя приложения. Для первоначальной загрузки пакетов, моделей и, возможно, провайдеров выполнения потребуется доступ к интернету.

> **Примечание:** Проект практикума на C# ориентирован на .NET 10 — выпуск с долгосрочной поддержкой. Поддержка .NET 9 завершилась 10 ноября 2026 г.; см. [жизненный цикл .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Концепция: SDK и CLI

Оба инструмента управляют локальными моделями, но предназначены для разных задач. Используйте CLI для интерактивной работы, а SDK — когда программе нужно самостоятельно управлять моделями.

| Задача | CLI | SDK |
|------|-----|-----|
| Поиск моделей | `foundry model list` | Просмотр каталога диспетчера |
| Скачивание модели | `foundry model download <alias>` | Скачивание с помощью объекта модели |
| Проверка сервера | `foundry server status` | Запуск дополнительного веб-сервиса и просмотр его URL |
| Инференс | Команды CLI | Нативный инференс в процессе приложения или локальная конечная точка, совместимая с OpenAI |

Плоскость **управления** подготавливает модель: находит, скачивает, загружает в память и выгружает её. **Плоскость** данных отвечает за инференс: отправку запроса и получение сгенерированного ответа. Для нативного инференса HTTP-сервер не нужен; внешний SDK для инференса использует дополнительный локальный веб-сервис.

---

## Лабораторные упражнения

### Упражнение 1: установка SDK

Используйте файл зависимостей проекта практикума, а не объединяйте код из разных поколений SDK. Проверьте файлы в своей копии репозитория, чтобы узнать фактически установленные версии.

<details>
<summary><h3>🐍 Python</h3></summary>

В корне репозитория создайте виртуальное окружение и активируйте его:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

В macOS или Linux используйте:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Текущий пакет называется `foundry-local-sdk`, а импортируется как `foundry_local_sdk`. Старые `foundry_local` импорт и инициализация через конструктор относятся к устаревшей версии SDK; см. [руководство по миграции](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

В практикуме `package.json` зафиксирована версия `foundry-local-sdk` 2.5.0. Исходный код JavaScript v2 находится в каталоге [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); каталог `sdk/js` описывает устаревшую реализацию. Не смешивайте примеры из разных основных версий пакета.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Для нового проекта [актуальная справочная документация SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) использует `Microsoft.AI.Foundry.Local`. Важны настройки проекта для конкретной платформы, идентификатор среды выполнения и дополнительные зависимости GPU для Linux: следуйте этой документации и [официальному проекту веб-сервера](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), а не копируйте старый диапазон версий пакета WinML. На [странице пакета NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) перечислены опубликованные версии.

> **Примечание:** В конфигурации проекта официального примера может быть указана цель .NET 9. Прежде чем использовать его для нового проекта, проверьте целевую платформу и измените её на поддерживаемую; убедитесь, что результат работает на вашей платформе.

</details>

### Упражнение 2: изучение каталога

Каталог **моделей** перечисляет модели, доступные SDK; это не означает, что все они скачаны. Начните с краткого руководства для своего языка в [актуальной справочной документации SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). В нём создаётся диспетчер и выводится список моделей, при этом ни одна модель не загружается в память.

| Язык | Инициализация и каталог |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, затем `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, затем `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, затем `FoundryLocalManager.Instance.GetCatalogAsync()` и `ListModelsAsync()` |

Доступ к одиночному экземпляру в Python входит в текущий API Python. В JavaScript 2.5.0 используйте диспетчер, возвращённый вызовом `create()` , и освободите его по завершении работы.

<details>
<summary><h3>🐍 Python</h3></summary>

Сохраните этот пример как `inspect_catalog.py` в каталоге `python`, затем запустите `python inspect_catalog.py` из этого каталога:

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

**Ожидаемый результат:** Появится количество псевдонимов и до десяти из них. При выводе списка модели не скачиваются. Диспетчер закрывается, даже если при выводе списка возникает ошибка.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

После установки зависимостей практикума попробуйте этот полный пример для JavaScript 2.5.0. Сохраните его как `inspect-catalog.mjs` в каталоге `javascript`, затем запустите `node inspect-catalog.mjs`:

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

**Ожидаемый результат:** Вы увидите число псевдонимов, выбранный идентификатор, а также идентификаторы и доступные метаданные вариантов этого псевдонима. Число и поля зависят от устройства и каталога. Если такого псевдонима нет, выберите один из `foundry model list`. Просмотр каталога не скачивает модель. В этом примере используется [версионированный API моделей JavaScript](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) и [типы метаданных](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

В файле [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)вставьте следующий код сразу после `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Выполните `dotnet run chat` из `csharp`. **Ожидаемый результат:** До того как пример продолжит скачивание и загрузку выбранной модели, появится количество псевдонимов и до десяти из них. Этот фрагмент нужно добавить в существующий метод; он не является самостоятельной программой.

</details>

Для просмотра метаданных в разных сценариях используйте `foundry model info phi-3.5-mini` и `foundry model list --variants` не полагаясь на поля из старого API `FoundryModelInfo` .

### Упражнение 3: скачивание, загрузка и выгрузка

Теперь проследите путь модели. **Кэш** — это хранилище на диске; при загрузке выбранная модель помещается в среду выполнения для инференса. Выгрузка освобождает память, но не удаляет скачанную копию из кэша.

1. Выберите псевдоним из `foundry model list` или каталога SDK. **Псевдоним** — это короткое имя, например `phi-4-mini`, `phi-3.5-mini`, или `qwen2.5-0.5b`.
2. Получите объект модели с помощью `manager.catalog.get_model(alias)` в Python, `await manager.catalog.getModel(alias)` в JavaScript или `await catalog.GetModelAsync(alias)` в C#.
3. Убедитесь, что поиск завершился успешно. При необходимости скачайте модель, затем загрузите её в память. После использования выгрузите модель и освободите ресурсы.

Полный пример чата смотрите в соответствующем образце практикума: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)или [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). В части 3 вы узнаете, как его запустить. В примерах для Python и JavaScript для освобождения ресурсов используется `finally` , а пример для C# выгружает модель при обычном завершении; при адаптации добавьте обработку ошибок, обеспечивающую освобождение ресурсов.

| Этап | Python | JavaScript | C# |
|------|--------|------------|----|
| Скачать | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Загрузить | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Выгрузить | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Это отдельные операции над моделью, полученной на шаге 2, а не самостоятельные программы. После выгрузки скачанная копия остаётся в кэше, поэтому при следующем запуске её можно использовать повторно.

Сначала попробуйте пройти весь жизненный цикл с помощью CLI; замените псевдоним, если он недоступен:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Ожидаемый результат:** Скачанная модель останется в списке после выгрузки. Первое скачивание может занять некоторое время. Эти команды управляют демоном CLI; приложения SDK управляют собственной средой выполнения в процессе приложения, и их конфигурация или расположение кэша могут отличаться. Не считайте, что список загруженных моделей демона совпадает со списком моделей, загруженных приложением SDK. См. [справочник CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Чтобы посмотреть на тот же жизненный цикл с помощью SDK, используйте полный пример JavaScript в упражнении 5 ниже. Он проверяет скачанные и загруженные модели через собственный диспетчер до и после операции.

> **Совет:** Первое скачивание может занять несколько минут и потребовать значительного объёма места на диске. Доступность, размер моделей и совместимое оборудование могут меняться, поэтому проверяйте актуальный каталог, а не полагайтесь на фиксированный список. [В исходном проекте](https://github.com/microsoft/Foundry-Local) описаны семейства моделей, включая GPT-OSS, Qwen, DeepSeek, Mistral и Phi; не каждая модель или вариант доступна на любом устройстве.

### Упражнение 4: варианты и оборудование

Вариант **— это модель, подготовленная для конкретной среды выполнения или устройства.** Провайдер выполнения **(execution provider)** (EP) обеспечивает работу инференса на таком оборудовании, как CPU, GPU или NPU. SDK может выбрать подходящий доступный вариант по псевдониму; это не гарантирует использование определённого устройства или наилучшую производительность при любой конфигурации.

Запустите `foundry model list --variants` и `foundry model info <alias>` для просмотра доступных вариантов. Сведения о метаданных и методах выбора для конкретного SDK см. в документации для установленной версии.

Метаданные помогут сравнить назначение модели, её размер, лицензию и доступные варианты перед скачиванием. Проверяйте эти сведения в актуальном каталоге: модель, подходящая для чата, не обязательно подходит для распознавания речи или вызова инструментов.

В актуальном [руководстве по интеграции инференса](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) в примерах показана регистрация провайдера выполнения. Поддержка и настройка оборудования различаются в зависимости от платформы и версии пакета. Не предполагайте, что нужен отдельный пакет WinML или что на устройстве доступен конкретный провайдер NPU: проверьте конфигурацию официального проекта и доступные на вашем устройстве провайдеры.

### Упражнение 5: нативный инференс или локальный HTTP?

Нативный инференс выполняется в процессе приложения. Это удобный вариант для начала, если модель нужна только этому приложению. В [руководстве по нативному чату](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) приведены полные актуальные примеры для каждого языка.

Локальный веб-сервис предоставляет REST-конечную точку, совместимую с OpenAI. Используйте его, когда модели нужно обращаться через SDK OpenAI или другой HTTP-клиент. Запустите сервис, прежде чем читать назначенный ему URL, и добавьте `/v1` для клиента OpenAI, как показано в части 3. Динамически назначаемый порт позволяет не предполагать, что фиксированный порт свободен.

> **Примечание:** В SDK JavaScript 2.5.0 для приведённого ниже нативного примера используется `ChatSession` . Более старый прямой вызов `ChatClient` устарел и имеет другой формат ответа. См. [руководство по нативному чату](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Попробуйте одновременно потоковую передачу нативного вывода и проверку жизненного цикла через SDK. Сохраните этот полный пример для JavaScript 2.5.0 как `native-lifecycle.mjs` в каталоге `javascript` и запустите `node native-lifecycle.mjs`:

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

**Ожидаемый результат:** Текст поступает фрагментами. После выгрузки диспетчер больше не будет считать модель загруженной, но она останется в кэше. В списках могут отображаться и другие модели. Этот пример не запускает веб-сервис. Если для вашего устройства требуется дополнительная настройка провайдера выполнения, обратитесь к [официальному руководству по интеграции](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Устранение неполадок:** Для нативной генерации может потребоваться значительный объём памяти для кэша контекста модели. Если выделение памяти не удаётся, закройте другие приложения, интенсивно использующие память, или попробуйте модель меньшего размера, например `qwen2.5-0.5b`, сменив псевдоним. Результаты и требования к памяти зависят от модели и устройства.

Python и C# обучающиеся могут следовать полным примерам из [руководство по нативному чату](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), а затем сравнить результаты со своим HTTP-примером из части 3.

### Упражнение 6: проверка версий моделей и обновлений каталога

Доступный каталог моделей со временем меняется. В упражнении по каталогу JavaScript 2.5.0 добавьте следующий код после получения `model` чтобы сравнить выбранный вариант с последней подходящей версией в каталоге:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Ожидаемый результат:** Идентификаторы могут совпадать или различаться. Это позволяет проверить метаданные каталога SDK; код не принудительно обновляет каталог, не загружает и не запускает модель и не обновляет её версию. Перед выбором другой версии проверьте вариант модели, размер, лицензию и совместимость с оборудованием. Метод описан в [источник каталога с версиями](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Старые примеры для Python `refresh_catalog()`, `is_model_upgradeable()`, а также `upgrade_model()` относятся к устаревшему API. Перед попыткой явно обновить каталог или модель ознакомьтесь с [актуальной справочной документацией](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) для установленной версии и руководством по миграции; в этом практическом занятии не заявляется о наличии эквивалентной общедоступной операции без подтверждённого API.

### Упражнение 7: сравнение модели для рассуждений

Попробуйте второй псевдоним чат-модели, доступный на вашем устройстве. Если в каталоге есть `phi-4-mini-reasoning` модель, подходящая для вашего оборудования, сравните её с другой доступной чат-моделью, задав им один и тот же математический вопрос. В [карточке модели](https://huggingface.co/microsoft/Phi-4-mini-reasoning) Microsoft описывает её ориентацию на математические рассуждения.

Например, проверив доступные псевдонимы в `foundry model list`, запустите отдельно следующий код:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Ожидаемый результат:** Сравните ответы с числом 391, а также время ответа и длину вывода. Модели могут давать разные или неправильные ответы. Модель для рассуждений может использовать специфичные для неё маркеры; не следует считать, что все модели показывают ход рассуждений или используют одинаковые теги. Если псевдоним модели для рассуждений недоступен, сравните две доступные чат-модели.

Если модель не найдена или не загружается, снова выведите список каталога и попробуйте совместимый вариант. Перед изменением настроек оборудования ознакомьтесь с [справочником CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) и справочником SDK для установленной версии.

---

## Основные выводы

| Понятие | Что вы узнали |
|---------|------------------|
| Каталог и кэш | Доступные модели и загруженные модели — это разные списки. |
| Жизненный цикл | Обнаружение → загрузка → запуск → использование → выгрузка. |
| Псевдонимы | Короткие имена помогают выбрать подходящий вариант модели, совместимый с доступным оборудованием. |
| Нативный режим и REST | Для вывода в процессе не требуется веб-служба; клиенты, совместимые с OpenAI, используют необязательную локальную конечную точку. |
| Версии | В разных поколениях SDK используются разные API; выбирайте примеры для установленного пакета. |

## Ресурсы

- [Актуальная справочная документация SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Руководство по миграции SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Интеграция с Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Нативные завершения чата](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Дальнейшие шаги

Перейдите к [части 3: использование SDK с OpenAI](part3-sdk-and-apis.md) чтобы подключить клиент OpenAI к локальной модели.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->