![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Част 7: Zava Creative Writer — заключително приложение

> **Цел:** Запознайте се с приложение с множество агенти, в което четири специализирани агента си сътрудничат, за да създават статии за Zava Retail DIY с помощта на локален модел.

Това е **заключителната лабораторна работа** на работилницата. Тя обединява всичко, което научихте — интегриране на SDK (Част 3), извличане на данни от локални източници (Част 4), персони на агенти (Част 5)и оркестрация на множество агенти (Част 6) — в цялостно приложение, налично на **Python**, **JavaScript**, и **C#**.

---

## Какво ще разгледате

| Понятие | Къде в Zava Writer |
|---------|----------------------------|
| Подготовка на модела | Споделена конфигурация избира, изтегля и зарежда локален модел |
| Извличане в стил RAG | Агентът за продукти търси в локален каталог |
| Специализация на агентите | 4 агента с различни системни подкани |
| Поточно извеждане | Writer генерира токени в реално време |
| Структурирани предавания | Researcher → JSON, Editor → решение в JSON |
| Цикли на обратна връзка | Editor може да поиска до две преработки |

---

## Архитектура

Zava Creative Writer използва **последователен конвейер с обратна връзка, задействана от оценител**. И трите езикови реализации следват една и съща архитектура:

![Архитектура на Zava Creative Writer](../../../translated_images/bg/part7-zava-architecture.6abd0d700b667bf6.webp)

### Четирите агента

| Агент | Вход | Изход | Предназначение |
|-------|-------|--------|---------|
| **Researcher** | Тема + незадължителна обратна връзка | `{"web": [{url, name, description}, ...]}` | Събира основна информация чрез LLM |
| **Product Search** | Контекст за продуктите | Списък със съвпадащи продукти | Заявки, генерирани от LLM, + търсене по ключови думи в локален каталог |
| **Writer** | Проучване + продукти + задание + обратна връзка | Поточно генериран текст на статията (разделен при `---`) | Създава статия с качество на списание в реално време |
| **Editor** | Статия + самообратна връзка от Writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Оценява качеството и задейства нов опит, ако е необходимо |

### Поток на конвейера

1. **Researcher** получава темата и създава структурирани бележки от проучването (JSON)
2. **Product Search** търси в локалния каталог с продукти, като използва думи за търсене, генерирани от LLM
3. **Writer** съчетава проучването + продуктите + заданието в статия, генерирана поточно, и добавя самообратна връзка след `---` разделител
4. **Editor** преглежда статията и връща присъда в JSON:
   - `"accept"` → конвейерът приключва
   - `"revise"` → обратната връзка се изпраща обратно към Researcher и Writer (максимум 2 повторни опита)

> **Важно:** Researcher генерира бележки с помощта на модела; той не търси в уеб или не проверява източници. Проверете всички факти и цитати, преди да използвате статия. Присъдата на Editor също се генерира от модел и не гарантира качество.

Ако Editor върне невалиден JSON или неразпознато решение, конвейерът съобщава за грешка, вместо да третира статията като одобрена.

---

## Предварителни условия

- Завършете [Част 6: Работни потоци с множество агенти](part6-multi-agent-workflows.md)
- Поддържано устройство и достатъчно място на диска за `phi-3.5-mini` модела, който примерите изтеглят, ако е необходимо
- Python 3.11–3.14 за услугата на Python; Node.js 22 или по-нова версия за JavaScript; или .NET 10 SDK за C#

---

## Упражнения

### Упражнение 1 — Стартирайте Zava Creative Writer

Изберете език и стартирайте приложението:

<details>
<summary><strong>🐍 Python — уеб услуга FastAPI</strong></summary>

Версията на Python работи като локална **уеб услуга** с REST API. Това е пример за работилница, а не подсилена за производство бекенд система.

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

**Стартиране:**
```bash
uvicorn main:app --reload
```

**Тествайте го от друг терминал (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Тествайте го от друг терминал (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Крайната точка декларира `text/event-stream` но извежда JSON, разделен с нови редове, а не Server-Sent Events. PowerShell може да буферира отговора. Редакциите на Editor и окончателните записи от оценяването се появяват всяка на отделен JSON ред.

</details>

<details>
<summary><strong>📦 JavaScript — CLI на Node.js</strong></summary>

Версията на JavaScript работи като **CLI приложение**, и отпечатва напредъка на агентите и статията директно в конзолата.

**Настройка:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Стартиране:**
```bash
node main.mjs
```

Ще видите:
1. Състоянието на изтегляне и зареждане на модела Foundry Local
2. Всеки агент се изпълнява последователно със съобщения за състоянието
3. Статията се генерира поточно в конзолата в реално време
4. решението на Editor — одобряване или/преработване

</details>

<details>
<summary><strong>💜 C# — конзолно приложение на .NET</strong></summary>

Версията на C# работи като **..NET конзолно приложение** със същия конвейер и поточно извеждане.

**Настройка:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Стартиране:**
```bash
dotnet run
```

Същият модел на изход като при JavaScript — съобщения за състоянието на агентите, статия, генерирана поточно, и присъда на Editor.

</details>

---

### Упражнение 2 — Разгледайте структурата на кода

Всяка езикова реализация има едни и същи логически компоненти. Сравнете структурите:

**Python** (`src/api/`):
| Файл | Предназначение |
|------|---------|
| `foundry_config.py` | Споделен мениджър на Foundry Local, модел и клиент |
| `orchestrator.py` | Координация на конвейера с цикъл на обратна връзка |
| `main.py` | Крайни точки на FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Проучване, базирано на LLM, с изход в JSON |
| `agents/product/product.py` | Заявки, генерирани от LLM, + търсене по ключови думи |
| `agents/writer/writer.py` | Поточно генериране на статии |
| `agents/editor/editor.py` | Решение за одобряване/или преработване на база JSON |

**JavaScript** (`src/javascript/`):
| Файл | Предназначение |
|------|---------|
| `foundryConfig.mjs` | Споделена конфигурация на Foundry Local и състояние на изтеглянето |
| `main.mjs` | Оркестратор + входна точка за CLI |
| `researcher.mjs` | Агент за проучване, базиран на LLM |
| `product.mjs` | Генериране на заявки от LLM + търсене по ключови думи |
| `writer.mjs` | Поточно генериране на статии (асинхронен генератор) |
| `editor.mjs` | Одобряване в JSON/или решение за преработване |
| `products.mjs` | Данни за продуктовия каталог |

**C#** (`src/csharp/`):
| Файл | Предназначение |
|------|---------|
| `Program.cs` | Цялостен конвейер: зареждане на модела, агенти, оркестратор, цикъл на обратна връзка |
| `ZavaCreativeWriter.csproj` | Проект за .NET 10 с пакети Foundry Local + OpenAI |

> **Бележка за дизайна:** Python разполага всеки агент в отделен файл/папка (подходящо за по-големи екипи). JavaScript използва по един модул за всеки агент (подходящо за проекти със среден размер). C# помества всичко в един файл с локални функции (подходящо за самостоятелни примери). В производство изберете модела, който съответства на установените практики на екипа ви.

---

### Упражнение 3 — Проследете споделената конфигурация

Всеки агент в конвейера използва един и същ клиент за модела Foundry Local. Разгледайте как се настройва той на всеки език:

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

Този откъс показва как псевдонимът се превръща в зареден модел и локален HTTP клиент. Всички агенти импортират `client` и `model_id`; пълният файл обработва и неуспешната настройка и затваря клиента, услугата, модела и мениджъра при изключване.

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

Този откъс стартира услугата и подготвя модел, преди да създаде клиента. Всички агенти импортират `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# — началото на Program.cs</strong></summary>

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

Функциите на агентите използват споделения `chatClient` в същия файл. Пълният пример открива и доставчиците на изпълнение — компоненти по време на изпълнение, които могат да осигурят хардуерно ускорение.

</details>

> **Основен принцип:** Изберете модел, изтеглете го, ако е необходимо, и го заредете, преди да изпратите заявки. Примерът на Python стартира уеб услугата след зареждането; примерите на JavaScript и C# я стартират първо. Всеки от тях използва динамично зададения URL адрес на услугата.

---

### Упражнение 4 — Разберете цикъла на обратна връзка

Цикълът на обратна връзка прави този конвейер „интелигентен“ — Editor може да върне работата за преработка. Проследете логиката:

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

**Въпроси за обсъждане:**
- Защо ограничението за повторни опити е 2? Какво ще стане, ако го увеличите?
- Защо Researcher получава `researchFeedback` а Writer получава `editorFeedback`?
- Какво ще стане, ако Editor винаги каже „преработи“?

---

### Упражнение 5 — Променете агент

Опитайте да промените поведението на един агент и наблюдавайте как това се отразява на конвейера:

| Промяна | Какво да промените |
|-------------|----------------|
| **По-строг Editor** | Променете системната подкана на Editor така, че той винаги да иска поне една преработка |
| **По-дълги статии** | Променете подканата на Writer от „800-1000 думи“ на „1500-2000 думи“ |
| **Различни продукти** | Добавете или променете продукти в продуктовия каталог |
| **Нова тема за проучване** | Променете стойността по подразбиране `researchContext` на друга тема |
| **Researcher, който връща само JSON** | Накарайте Researcher да връща 10 елемента вместо 3-5 |

> **Съвет:** Тъй като и трите езика реализират една и съща архитектура, можете да направите една и съща промяна на езика, с който се чувствате най-уверени.

---

### Упражнение 6 — Добавете пети агент

Разширете конвейера с нов агент. Ето няколко идеи:

| Агент | Място в конвейера | Предназначение |
|-------|-------------------|---------|
| **Проверка на факти** | След Writer, преди Editor | Проверява твърденията спрямо данните от проучването |
| **SEO оптимизатор** | След като Editor одобри | Добавя метаописание, ключови думи и кратък адрес |
| **Илюстратор** | След като Editor одобри | Генерира подкани за изображения към статията |
| **Преводач** | След като Editor одобри | Превежда статията на друг език |

**Стъпки:**
1. Напишете системната подкана на агента
2. Създайте функцията на агента (следвайки съществуващия модел на езика си)
3. Вмъкнете го в оркестратора на подходящото място
4. Актуализирайте/изходното регистриране, за да показва приноса на новия агент

---

## Как Foundry Local и агентите работят заедно

Това приложение използва обикновени чат заявки и целенасочени подкани за създаване на специализирани агенти. Оркестрацията е реализирана в приложението, а не се предоставя от рамка за агенти:

| Слой | Компонент | Роля |
|-------|-----------|------|
| **Среда за изпълнение** | Foundry Local | Изтегля, управлява и предоставя модела локално |
| **Клиент** | OpenAI SDK | Изпраща заявки за чат довършвания до локалната крайна точка |
| **Агент** | Системна подкана + чат заявка | специализирано поведение чрез целенасочени инструкции |
| **Оркестратор** | Координатор на конвейера | Управлява потока от данни, последователността и циклите на обратна връзка |

Основният извод: същите общи идеи за оркестрация могат да се използват с локална крайна точка. Възможностите на модела, качеството на изхода и поддържаните API могат да се различават от тези на облачна услуга. За отделен подход, базиран на рамка, вижте [Foundry Local с Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Основни изводи

| Понятие | Какво научихте |
|---------|-----------------|
| Архитектура на приложението | Как да структурирате пример с множество агенти и споделена конфигурация и отделни агенти |
| Подготовка на модела | Как да изберете, кеширате и заредите модел и да се свържете с него |
| Специализация на агентите | Всеки от 4-те агента има целенасочени инструкции и конкретен изходен формат |
| Поточно генериране | Writer генерира токени в реално време, което позволява отзивчиви потребителски интерфейси |
| Цикли на обратна връзка | Повторният опит, задействан от Editor, може да поиска преработки, но резултатът все пак трябва да бъде прегледан |
| Модели за различни езици | Една и съща архитектура работи на Python, JavaScript и C# |
| Локален API | Foundry Local предоставя съвместима с OpenAI крайна точка за локално изпълнение на извод |

---

## Следваща стъпка

Продължете към [Част 8: Разработка, водена от оценяване](part8-evaluation-led-development.md) за да изградите систематична рамка за оценяване на агентите си с помощта на златни набори от данни, проверки, базирани на правила, и оценяване от LLM като съдия.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->