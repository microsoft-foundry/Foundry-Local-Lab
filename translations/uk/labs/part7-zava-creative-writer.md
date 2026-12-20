![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Частина 7: Zava Creative Writer — підсумковий застосунок

> **Мета:** Ознайомтеся із застосунком на основі кількох агентів, у якому чотири спеціалізовані агенти спільно створюють статті для Zava Retail DIY за допомогою локальної моделі.

Це **підсумкова лабораторна робота** семінару. У ній об’єднано все, чого ви навчилися: інтеграцію SDK (у частині 3), пошук у локальних даних (у частині 4), персоналії агентів (у частині 5)та оркестрацію кількох агентів (у частині 6) — у повноцінний застосунок, доступний для **Python**, **JavaScript**, і **C#**.

---

## Що ви дослідите

| Поняття | Де це реалізовано у Zava Writer |
|---------|----------------------------|
| Підготовка моделі | Спільна конфігурація вибирає, завантажує та запускає локальну модель |
| Пошук у стилі RAG | Агент продуктів шукає в локальному каталозі |
| Спеціалізація агентів | 4 агенти з різними системними підказками |
| Потокове виведення | Writer видає токени в реальному часі |
| Структуроване передавання даних | Researcher → JSON, Editor → рішення у форматі JSON |
| Цикли зворотного зв’язку | Editor може запросити до двох повторних спроб |

---

## Архітектура

Zava Creative Writer використовує **послідовний конвеєр зі зворотним зв’язком на основі оцінювання**. Усі три мовні реалізації мають однакову архітектуру:

![Архітектура Zava Creative Writer](../../../translated_images/uk/part7-zava-architecture.6abd0d700b667bf6.webp)

### Чотири агенти

| Агент | Вхідні дані | Результат | Призначення |
|-------|-------|--------|---------|
| **Researcher** | Тема + необов’язковий відгук | `{"web": [{url, name, description}, ...]}` | Збирає довідкову інформацію за допомогою LLM |
| **Product Search** | Контекстний рядок із даними про продукти | Список відповідних продуктів | Запити, згенеровані LLM, + пошук за ключовими словами в локальному каталозі |
| **Writer** | Дослідження + продукти + завдання + відгук | Потоковий текст статті (розділений на фрагменти за `---`) | У реальному часі створює статтю журнальної якості |
| **Editor** | Стаття + відгук Writer про власну роботу | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Перевіряє якість і за потреби запускає повторну спробу |

### Потік виконання

1. **Researcher** отримує тему й створює структуровані нотатки з дослідження (JSON)
2. **Product Search** шукає в локальному каталозі продуктів за пошуковими термінами, згенерованими LLM
3. **Writer** об’єднує дослідження + продукти + завдання в потокову статтю, додаючи відгук про власну роботу після `---` роздільника
4. **Editor** перевіряє статтю та повертає вердикт у форматі JSON:
   - `"accept"` → конвеєр завершується
   - `"revise"` → відгук повертається Researcher і Writer (максимум 2 повторні спроби)

> **Важливо:** Researcher генерує нотатки за допомогою моделі; він не шукає інформацію в інтернеті й не перевіряє джерела. Перш ніж використовувати статтю, перевірте всі факти та цитати. Вердикт Editor також генерується моделлю і не гарантує якості.

Якщо Editor повертає недійсний JSON або нерозпізнане рішення, конвеєр повідомляє про помилку, а не приймає статтю.

---

## Попередні вимоги

- Пройдіть [частину 6: робочі процеси з кількома агентами](part6-multi-agent-workflows.md)
- Підтримуваний пристрій і достатньо місця на диску для `phi-3.5-mini` моделі, яку приклади за потреби завантажують
- Python 3.11–3.14 для служби Python; Node.js 22 або новішої версії для JavaScript; або .NET 10 SDK для C#

---

## Вправи

### Вправа 1 — Запустіть Zava Creative Writer

Виберіть мову та запустіть застосунок:

<details>
<summary><strong>🐍 Python — вебслужба FastAPI</strong></summary>

Версія Python працює як локальна **вебслужба** із REST API. Це приклад для семінару, а не серверна частина, захищена для промислового використання.

**Налаштування (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Налаштування (Windows PowerShell):**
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

**Перевірте роботу з іншого термінала (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Перевірте роботу з іншого термінала (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Кінцева точка оголошує `text/event-stream` але передає дані у форматі JSON з розділенням рядками, а не як Server-Sent Events. PowerShell може буферизувати відповідь. Повторні спроби Editor і остаточні записи оцінювання з’являються кожен в окремому рядку JSON.

</details>

<details>
<summary><strong>📦 JavaScript — інтерфейс командного рядка Node.js</strong></summary>

Версія JavaScript працює як **застосунок CLI**, і виводить перебіг роботи агентів та саму статтю безпосередньо в консоль.

**Налаштування:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Запуск:**
```bash
node main.mjs
```

Ви побачите:
1. стан завантаження та запуску моделі Foundry Local
2. послідовне виконання кожного агента з повідомленнями про стан
3. потокове виведення статті в консоль у реальному часі
4. рішення Editor — прийняти/чи переглянути

</details>

<details>
<summary><strong>💜 C# — консольний застосунок .NET</strong></summary>

Версія C# працює як консольний застосунок **..NET** із тим самим конвеєром і потоковим виведенням.

**Налаштування:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Запуск:**
```bash
dotnet run
```

Такий самий формат виведення, як у версії JavaScript: повідомлення про стан агентів, потокове виведення статті та вердикт Editor.

</details>

---

### Вправа 2 — Вивчіть структуру коду

Реалізації кожною мовою мають однакові логічні компоненти. Порівняйте структури:

**Python** (`src/api/`):
| Файл | Призначення |
|------|---------|
| `foundry_config.py` | Спільний менеджер Foundry Local, модель і клієнт |
| `orchestrator.py` | Координація конвеєра з циклом зворотного зв’язку |
| `main.py` | Кінцеві точки FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Дослідження на основі LLM із результатом у форматі JSON |
| `agents/product/product.py` | Запити, згенеровані LLM, + пошук за ключовими словами |
| `agents/writer/writer.py` | Потокове створення статті |
| `agents/editor/editor.py` | Рішення «прийняти»/чи «переглянути» у форматі JSON |

**JavaScript** (`src/javascript/`):
| Файл | Призначення |
|------|---------|
| `foundryConfig.mjs` | Спільна конфігурація Foundry Local і стан завантаження |
| `main.mjs` | Оркестратор + точка входу CLI |
| `researcher.mjs` | Агент дослідження на основі LLM |
| `product.mjs` | Генерування запитів LLM + пошук за ключовими словами |
| `writer.mjs` | Потокове створення статті (асинхронний генератор) |
| `editor.mjs` | Рішення «прийняти» у форматі JSON/чи «переглянути» |
| `products.mjs` | Дані каталогу продуктів |

**C#** (`src/csharp/`):
| Файл | Призначення |
|------|---------|
| `Program.cs` | Повний конвеєр: завантаження моделі, агенти, оркестратор, цикл зворотного зв’язку |
| `ZavaCreativeWriter.csproj` | Проєкт .NET 10 із пакетами Foundry Local і OpenAI |

> **Примітка щодо проєктування:** У Python кожен агент міститься у власному файлі/каталозі (підходить для великих команд). У JavaScript для кожного агента використовується окремий модуль (підходить для проєктів середнього розміру). У C# усе міститься в одному файлі з локальними функціями (підходить для автономних прикладів). У промисловій розробці вибирайте підхід, що відповідає правилам вашої команди.

---

### Вправа 3 — Простежте спільну конфігурацію

Усі агенти конвеєра використовують спільний клієнт моделі Foundry Local. Дізнайтеся, як це налаштовано в кожній мові:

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

У цьому фрагменті показано, як псевдонім перетворюється на завантажену модель і локальний HTTP-клієнт. Усі агенти імпортують `client` і `model_id`; повний файл також обробляє помилки налаштування та закриває клієнт, службу, модель і менеджер під час завершення роботи.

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

У цьому фрагменті запускається служба й готується модель перед створенням клієнта. Усі агенти імпортують `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# — початок Program.cs</strong></summary>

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

Функції агентів використовують спільний `chatClient` у тому самому файлі. У повному прикладі також виявляються постачальники виконання — компоненти середовища виконання, які можуть забезпечити апаратне прискорення.

</details>

> **Ключовий підхід:** Виберіть модель, за потреби завантажте її та запустіть перед надсиланням запитів. У прикладі Python вебслужба запускається після завантаження; у прикладах JavaScript і C# вона запускається спочатку. У кожному прикладі використовується динамічно призначена URL-адреса служби.

---

### Вправа 4 — Зрозумійте цикл зворотного зв’язку

Цикл зворотного зв’язку робить цей конвеєр «розумним»: Editor може повертати роботу на доопрацювання. Простежте логіку:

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

**Запитання для розгляду:**
- Чому ліміт повторних спроб дорівнює 2? Що станеться, якщо його збільшити?
- Чому Researcher отримує `researchFeedback` а Writer отримує `editorFeedback`?
- Що станеться, якщо Editor завжди відповідатиме «переглянути»?

---

### Вправа 5 — Змініть агента

Спробуйте змінити поведінку одного агента й подивіться, як це вплине на конвеєр:

| Зміна | Що змінити |
|-------------|----------------|
| **Суворіший редактор** | Змініть системну підказку Editor, щоб він завжди запитував принаймні одне доопрацювання |
| **Довші статті** | Змініть підказку Writer з «800–1000 слів» на «1500–2000 слів» |
| **Інші продукти** | Додайте продукти до каталогу або змініть наявні |
| **Нова тема дослідження** | Змініть значення за замовчуванням `researchContext` на іншу тему |
| **Researcher, що повертає лише JSON** | Налаштуйте Researcher на повернення 10 елементів замість 3–5 |

> **Порада:** Оскільки всі три мовні реалізації мають однакову архітектуру, ви можете внести однакову зміну будь-якою мовою, якою вам зручніше користуватися.

---

### Вправа 6 — Додайте п’ятого агента

Розширте конвеєр, додавши нового агента. Ось кілька ідей:

| Агент | Місце в конвеєрі | Призначення |
|-------|-------------------|---------|
| **Перевірка фактів** | Після Writer, перед Editor | Перевіряє твердження за даними дослідження |
| **SEO-оптимізатор** | Після того, як Editor прийме статтю | Додає метаопис, ключові слова та URL-ідентифікатор |
| **Ілюстратор** | Після того, як Editor прийме статтю | Створює підказки для зображень до статті |
| **Перекладач** | Після того, як Editor прийме статтю | Перекладає статтю іншою мовою |

**Кроки:**
1. Напишіть системну підказку агента
2. Створіть функцію агента (за зразком наявної реалізації у вибраній мові)
3. Вставте його в оркестратор у потрібному місці
4. Оновіть журналювання/щоб відобразити внесок нового агента

---

## Як Foundry Local і агенти працюють разом

Цей застосунок використовує звичайні виклики чату й цільові підказки для створення спеціалізованих агентів. Оркестрацію реалізовано в застосунку, а не за допомогою платформи агентів:

| Рівень | Компонент | Роль |
|-------|-----------|------|
| **Середовище виконання** | Foundry Local | Завантажує, керує та обслуговує модель локально |
| **Клієнт** | OpenAI SDK | Надсилає запити на завершення чату до локальної кінцевої точки |
| **Агент** | Системна підказка + виклик чату | спеціалізована поведінка завдяки цільовим інструкціям |
| **Оркестратор** | Координатор конвеєра | Керує потоком даних, послідовністю виконання та циклами зворотного зв’язку |

Головний висновок: ті самі загальні принципи оркестрації можна застосовувати з локальною кінцевою точкою. Можливості моделі, якість результатів і підтримувані API можуть відрізнятися від хмарної служби. Окремий підхід на основі платформи описано в матеріалі [Foundry Local із Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Ключові висновки

| Поняття | Чого ви навчилися |
|---------|-----------------|
| Архітектура застосунку | Як побудувати приклад із кількома агентами, спільною конфігурацією та окремими агентами |
| Підготовка моделі | Як вибрати модель, зберегти її в кеші, запустити та під’єднатися до неї |
| Спеціалізація агентів | Кожен із 4 агентів має цільові інструкції та визначений формат результату |
| Потокова генерація | Writer видає токени в реальному часі, забезпечуючи чутливий інтерфейс користувача |
| Цикли зворотного зв’язку | Повторна спроба за запитом Editor може спричинити доопрацювання, але результати все одно потрібно перевіряти |
| Підходи для різних мов | Однакова архітектура працює в Python, JavaScript і C# |
| Локальний API | Foundry Local надає сумісну з OpenAI кінцеву точку для локального виконання моделі |

---

## Наступний крок

Перейдіть до [частини 8: розробка на основі оцінювання](part8-evaluation-led-development.md) щоб створити систематичну платформу оцінювання для ваших агентів із золотими наборами даних, перевірками на основі правил і оцінюванням за допомогою LLM-судді.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->