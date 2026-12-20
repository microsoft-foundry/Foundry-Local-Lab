![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Часть 7: Zava Creative Writer — итоговое приложение

> **Цель:** Изучить многокомпонентное приложение, в котором четыре специализированных агента совместно создают статьи для Zava Retail DIY с помощью локальной модели.

Это **итоговая лабораторная работа** семинара. В ней объединено всё, что вы изучили: интеграция с SDK (часть 3), поиск по локальным данным (часть 4), персоны агентов (часть 5)и оркестрация нескольких агентов (часть 6) — в полноценное приложение, доступное на **Python**, **JavaScript**, и **C#**.

---

## Что предстоит изучить

| Концепция | Где используется в Zava Writer |
|---------|----------------------------|
| Подготовка модели | Общая конфигурация выбирает, загружает и запускает локальную модель |
| Поиск в стиле RAG | Агент продуктов ищет в локальном каталоге |
| Специализация агентов | 4 агента с разными системными подсказками |
| Потоковая выдача | Writer выдаёт токены в реальном времени |
| Структурированная передача данных | Researcher → JSON, Editor → решение в формате JSON |
| Циклы обратной связи | Editor может запросить до двух исправлений |

---

## Архитектура

В Zava Creative Writer используется **последовательный конвейер с обратной связью, управляемой оценщиком**. Во всех трёх реализациях на разных языках используется одна архитектура:

![Архитектура Zava Creative Writer](../../../translated_images/ru/part7-zava-architecture.6abd0d700b667bf6.webp)

### Четыре агента

| Агент | Входные данные | Выходные данные | Назначение |
|-------|-------|--------|---------|
| **Researcher** | Тема + необязательная обратная связь | `{"web": [{url, name, description}, ...]}` | Собирает справочную информацию с помощью LLM |
| **Product Search** | Контекстная строка о продуктах | Список подходящих продуктов | Запросы, созданные LLM, + поиск по ключевым словам в локальном каталоге |
| **Writer** | Исследование + продукты + задание + обратная связь | Текст статьи в потоке (разделённый по `---`) | В реальном времени создаёт статью журнального качества |
| **Editor** | Статья + самооценка автора | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Проверяет качество и при необходимости запускает повторную попытку |

### Ход конвейера

1. **Researcher** получает тему и создаёт структурированные заметки об исследовании в формате (JSON)
2. **Product Search** выполняет поиск в локальном каталоге продуктов по поисковым запросам, созданным LLM
3. **Writer** объединяет исследование, продукты и задание в потоковую статью, добавляя самооценку после `---` разделителя
4. **Editor** проверяет статью и возвращает вердикт в формате JSON:
   - `"accept"` → конвейер завершает работу
   - `"revise"` → обратная связь передаётся Researcher и Writer (не более 2 повторных попыток)

> **Важно:** Researcher создаёт заметки с помощью модели; он не ищет информацию в интернете и не проверяет источники. Перед использованием статьи проверьте все факты и цитаты. Вердикт Editor также создаётся моделью и не гарантирует качество.

Если Editor возвращает неверный JSON или нераспознанное решение, конвейер сообщает об ошибке, а не принимает статью.

---

## Предварительные требования

- Пройдите [часть 6: Рабочие процессы с несколькими агентами](part6-multi-agent-workflows.md)
- Поддерживаемое устройство и достаточно свободного места на диске для `phi-3.5-mini` модели, которую примеры при необходимости загружают
- Python 3.11–3.14 для службы на Python; Node.js 22 или новее для JavaScript; либо .NET 10 SDK для C##

---

## Упражнения

### Упражнение 1 — Запуск Zava Creative Writer

Выберите язык и запустите приложение:

<details>
<summary><strong>🐍 Python — веб-служба FastAPI</strong></summary>

Версия на Python работает как локальная **веб-служба** с REST API. Это пример для семинара, а не серверная часть, усиленная для промышленной эксплуатации.

**Настройка (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Настройка (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Запуск:**
```bash
uvicorn main:app --reload
```

**Проверьте работу из другого терминала (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Проверьте работу из другого терминала (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

В объявлении конечной точки указано `text/event-stream` но она выдаёт JSON, разделённый переводами строк, а не события Server-Sent Events. PowerShell может буферизовать ответ. Исправления Editor и итоговые записи оценки выводятся каждая на отдельной строке JSON.

</details>

<details>
<summary><strong>📦 JavaScript — интерфейс командной строки Node.js</strong></summary>

Версия на JavaScript работает как **приложение командной строки**, и выводит ход работы агентов и статью непосредственно в консоль.

**Настройка:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Запуск:**
```bash
node main.mjs
```

Вы увидите:
1. состояние загрузки и запуска модели Foundry Local
2. последовательное выполнение каждого агента с сообщениями о состоянии
3. статью, передаваемую в консоль потоком в реальном времени
4. решение Editor: принять/или исправить

</details>

<details>
<summary><strong>💜 C# — консольное приложение .NET</strong></summary>

Версия на C# работает как **.консольное приложение .NET** с тем же конвейером и потоковой выдачей.

**Настройка:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Запуск:**
```bash
dotnet run
```

Такая же схема вывода, как в версии на JavaScript: сообщения о состоянии агентов, статья в потоке и вердикт Editor.

</details>

---

### Упражнение 2 — Изучение структуры кода

Реализации на каждом языке состоят из одних и тех же логических компонентов. Сравните структуры:

**Python** (`src/api/`):
| Файл | Назначение |
|------|---------|
| `foundry_config.py` | Общий менеджер Foundry Local, модель и клиент |
| `orchestrator.py` | Координация конвейера с циклом обратной связи |
| `main.py` | Конечные точки FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Исследование на основе LLM с выводом JSON |
| `agents/product/product.py` | Запросы, созданные LLM, + поиск по ключевым словам |
| `agents/writer/writer.py` | Потоковая генерация статьи |
| `agents/editor/editor.py` | Решение принять/или исправить в формате JSON |

**JavaScript** (`src/javascript/`):
| Файл | Назначение |
|------|---------|
| `foundryConfig.mjs` | Общая конфигурация Foundry Local и состояние загрузки |
| `main.mjs` | Оркестратор + точка входа CLI |
| `researcher.mjs` | Агент-исследователь на основе LLM |
| `product.mjs` | Создание запросов с помощью LLM + поиск по ключевым словам |
| `writer.mjs` | Потоковая генерация статьи (асинхронный генератор) |
| `editor.mjs` | решение принять в формате JSON/или исправить |
| `products.mjs` | Данные каталога продуктов |

**C#** (`src/csharp/`):
| Файл | Назначение |
|------|---------|
| `Program.cs` | Полный конвейер: загрузка модели, агенты, оркестратор, цикл обратной связи |
| `ZavaCreativeWriter.csproj` | Проект .NET 10 с пакетами Foundry Local и OpenAI |

> **Примечание о проектировании:** В Python для каждого агента используется отдельный файл/каталог (подходит для больших команд). В JavaScript для каждого агента используется отдельный модуль (подходит для проектов среднего размера). C# собирает всё в одном файле с локальными функциями (подходит для автономных примеров). В промышленной среде выбирайте подход, соответствующий принятым в вашей команде соглашениям.

---

### Упражнение 3 — Изучение общей конфигурации

Все агенты конвейера используют общий клиент модели Foundry Local. Изучите настройку на каждом языке:

<details>
<summary><strong>🐍 Python — foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

В этом фрагменте показано, как псевдоним преобразуется в загруженную модель и локальный HTTP-клиент. Все агенты импортируют `client` и `model_id`; полный файл также обрабатывает ошибки настройки и закрывает клиент, службу, модель и менеджер при завершении работы.

</details>

<details>
<summary><strong>📦 JavaScript — foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

В этом фрагменте запускается служба и подготавливается модель перед созданием клиента. Все агенты импортируют `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# — начало Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Функции агентов используют общий `chatClient` в том же файле. Полный пример также обнаруживает поставщиков выполнения — компоненты среды выполнения, которые могут включить аппаратное ускорение.

</details>

> **Ключевой шаблон:** Выберите модель, при необходимости загрузите её и запустите перед отправкой запросов. Пример на Python запускает веб-службу после загрузки; в примерах на JavaScript и C# службы запускаются сначала. В каждом случае используется динамически назначенный URL службы.

---

### Упражнение 4 — Понимание цикла обратной связи

Цикл обратной связи делает этот конвейер «умным»: Editor может отправить работу на доработку. Проследите за логикой:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Вопросы для размышления:**
- Почему число повторных попыток равно 2? Что произойдёт, если его увеличить?
- Почему Researcher получает `researchFeedback` а Writer получает `editorFeedback`?
- Что произойдёт, если Editor всегда будет отвечать «исправить»?

---

### Упражнение 5 — Изменение агента

Попробуйте изменить поведение одного агента и посмотрите, как это повлияет на конвейер:

| Изменение | Что изменить |
|-------------|----------------|
| **Более строгий Editor** | Измените системную подсказку Editor так, чтобы он всегда запрашивал хотя бы одно исправление |
| **Более длинные статьи** | Измените подсказку Writer с «800–1000 слов» на «1500–2000 слов» |
| **Другие продукты** | Добавьте продукты в каталог или измените существующие |
| **Новая тема исследования** | Измените значение по умолчанию `researchContext` на другую тему |
| **Researcher, выдающий только JSON** | Настройте Researcher так, чтобы он возвращал 10 элементов вместо 3–5 |

> **Совет:** Поскольку во всех трёх языках используется одна архитектура, вы можете внести одно и то же изменение на языке, с которым вам удобнее работать.

---

### Упражнение 6 — Добавление пятого агента

Расширьте конвейер, добавив нового агента. Вот несколько идей:

| Агент | Место в конвейере | Назначение |
|-------|-------------------|---------|
| **Fact-Checker** | После Writer, перед Editor | Проверяет утверждения по данным исследования |
| **SEO Optimiser** | После того, как Editor примет статью | Добавляет метаописание, ключевые слова и слаг |
| **Illustrator** | После того, как Editor примет статью | Создаёт запросы для генерации изображений к статье |
| **Translator** | После того, как Editor примет статью | Переводит статью на другой язык |

**Этапы:**
1. Напишите системную подсказку агента
2. Создайте функцию агента (в соответствии с существующим шаблоном на вашем языке)
3. Вставьте его в оркестратор в нужном месте
4. Обновите вывод/журнала, чтобы отображался вклад нового агента

---

## Как Foundry Local и агенты работают вместе

В этом приложении используются обычные вызовы чата и специализированные подсказки для создания узкоспециализированных агентов. Оркестрация реализована в приложении, а не предоставлена фреймворком для агентов:

| Уровень | Компонент | Роль |
|-------|-----------|------|
| **Среда выполнения** | Foundry Local | Загружает, управляет и обслуживает модель локально |
| **Клиент** | OpenAI SDK | Отправляет запросы на получение завершений чата локальной конечной точке |
| **Агент** | Системная подсказка + вызов чата | специализированное поведение благодаря точным инструкциям |
| **Оркестратор** | Координатор конвейера | Управляет потоком данных, последовательностью действий и циклами обратной связи |

Главный вывод: те же общие принципы оркестрации можно применять с локальной конечной точкой. Возможности модели, качество результатов и поддерживаемые API могут отличаться от облачной службы. Пример отдельного подхода на основе фреймворка см. в разделе [Foundry Local с Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Основные выводы

| Концепция | Что вы узнали |
|---------|-----------------|
| Архитектура приложения | Как структурировать пример с несколькими агентами, общей конфигурацией и отдельными агентами |
| Подготовка модели | Как выбрать, кэшировать, загрузить модель и подключиться к ней |
| Специализация агентов | У каждого из 4 агентов есть специализированные инструкции и определённый формат вывода |
| Потоковая генерация | Writer выдаёт токены в реальном времени, обеспечивая отзывчивость интерфейса |
| Циклы обратной связи | Повторная попытка по запросу Editor позволяет исправлять результат, но его всё равно нужно проверять |
| Межъязыковые шаблоны | Одна и та же архитектура работает на Python, JavaScript и C# |
| Локальный API | Foundry Local предоставляет совместимую с OpenAI конечную точку для локального инференса |

---

## Следующий шаг

Перейдите к [части 8: Разработка на основе оценки](part8-evaluation-led-development.md) и создайте систематическую структуру оценки агентов с использованием эталонных наборов данных, проверок на основе правил и оценки LLM в роли судьи.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->