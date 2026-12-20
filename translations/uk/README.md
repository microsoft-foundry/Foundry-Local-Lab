<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Майстерня Foundry Local — створення ШІ-застосунків на пристрої

Практична майстерня з запуску мовних моделей на власному комп’ютері та створення інтелектуальних застосунків за допомогою [Foundry Local](https://foundrylocal.ai) і [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Що таке Foundry Local?** Foundry Local — це легке середовище виконання, яке дає змогу завантажувати, керувати та обслуговувати мовні моделі повністю на вашому обладнанні. Воно надає **сумісний з OpenAI API** тому будь-який інструмент або SDK, що працює з OpenAI, може підключитися — хмарний обліковий запис не потрібен.

### 🌐 Підтримка багатьох мов

#### Підтримується через GitHub Action (Автоматично й завжди актуально)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабська](../ar/README.md) | [Бенгальська](../bn/README.md) | [Болгарська](../bg/README.md) | [Бірманська (М’янма)](../my/README.md) | [Китайська (Спрощена)](../zh-CN/README.md) | [Китайська (Традиційна, Гонконг)](../zh-HK/README.md) | [Китайська (Традиційна, Макао)](../zh-MO/README.md) | [Китайська (Традиційна, Тайвань)](../zh-TW/README.md) | [Хорватська](../hr/README.md) | [Чеська](../cs/README.md) | [Данська](../da/README.md) | [Нідерландська](../nl/README.md) | [Естонська](../et/README.md) | [Фінська](../fi/README.md) | [Французька](../fr/README.md) | [Німецька](../de/README.md) | [Грецька](../el/README.md) | [Іврит](../he/README.md) | [Гінді](../hi/README.md) | [Угорська](../hu/README.md) | [Індонезійська](../id/README.md) | [Італійська](../it/README.md) | [Японська](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерська](../km/README.md) | [Корейська](../ko/README.md) | [Литовська](../lt/README.md) | [Малайська](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхі](../mr/README.md) | [Непальська](../ne/README.md) | [Нігерійський піджин](../pcm/README.md) | [Норвезька](../no/README.md) | [Перська (Фарсі)](../fa/README.md) | [Польська](../pl/README.md) | [Португальська (Бразилія)](../pt-BR/README.md) | [Португальська (Португалія)](../pt-PT/README.md) | [Панджабі (Гурмукхі)](../pa/README.md) | [Румунська](../ro/README.md) | [Російська](../ru/README.md) | [Сербська (Кирилиця)](../sr/README.md) | [Словацька](../sk/README.md) | [Словенська](../sl/README.md) | [Іспанська](../es/README.md) | [Суахілі](../sw/README.md) | [Шведська](../sv/README.md) | [Тагальська (Філіппінська)](../tl/README.md) | [Тамільська](../ta/README.md) | [Телугу](../te/README.md) | [Тайська](../th/README.md) | [Турецька](../tr/README.md) | [Українська](./README.md) | [Урду](../ur/README.md) | [В’єтнамська](../vi/README.md)

> **Бажаєте клонувати локально?**
>
> Цей репозиторій містить переклади понад 50 мовами, що значно збільшує розмір завантаження. Щоб клонувати репозиторій без перекладів, скористайтеся вибірковим отриманням (sparse checkout):
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Так ви отримаєте все необхідне для проходження курсу, завантаживши значно швидше.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Навчальні цілі

Після завершення цієї майстерні ви зможете:

| # | Ціль |
|---|-----------|
| 1 | Установлювати Foundry Local і керувати моделями за допомогою CLI |
| 2 | Досконало володіти API Foundry Local SDK для програмного керування моделями |
| 3 | Підключатися до локального сервера інференсу за допомогою Python, JavaScript і C# SDK |
| 4 | Створювати конвеєр генерації з доповненням пошуком (RAG) із прив’язкою відповідей до власних даних |
| 5 | Створювати ШІ-агентів зі сталими інструкціями та персонами |
| 6 | Оркеструвати робочі процеси з кількома агентами та циклами зворотного зв’язку |
| 7 | Ознайомитися з підсумковим застосунком виробничого рівня — Zava Creative Writer |
| 8 | Створювати платформи оцінювання з еталонними наборами даних і оцінюванням LLM-суддею |
| 9 | Транскрибувати аудіо за допомогою Whisper — перетворювати мовлення на текст на пристрої за допомогою Foundry Local SDK |
| 10 | Компілювати й запускати власні моделі або моделі Hugging Face за допомогою ONNX Runtime GenAI та Foundry Local |
| 11 | Давати локальним моделям змогу викликати зовнішні функції за допомогою шаблону виклику інструментів |
| 12 | Створювати інтерфейс на основі браузера для Zava Creative Writer із потоковою передачею в реальному часі |

---

## Попередні вимоги

| Вимога | Докладно |
|-------------|---------|
| **Обладнання** | Вимоги залежать від моделі та постачальника виконання; переконайтеся, що для вибраного варіанта вистачає пам’яті й місця на диску. |
| **ОС** | Windows, macOS на Apple silicon або підтримуваний Linux. Див. [підтримувані платформи](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Установіть через `winget install Microsoft.FoundryLocal` (Windows) або `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Докладніше про встановлення див. у [довіднику CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) та [випусках](https://github.com/microsoft/Foundry-Local/releases) . |
| **Середовище виконання мови** | **Python 3.11–3.14**, **.NET 10 SDK**, або **Node.js 22+**, залежно від вибраного вами напряму |
| **Git** | Для клонування цього репозиторію |

---

## Початок роботи

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Мова | Швидкий старт |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Частини майстерні

### Частина 1: Початок роботи з Foundry Local

**Посібник до лабораторної роботи:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Що таке Foundry Local і як він працює
- Установлення CLI у Windows і macOS
- Огляд моделей — перегляд списку, завантаження, запуск
- Розуміння псевдонімів моделей і динамічних портів

---

### Частина 2: Поглиблене вивчення Foundry Local SDK

**Посібник до лабораторної роботи:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Навіщо використовувати SDK замість CLI для розробки застосунків
- Актуальні шаблони SDK для Python, JavaScript і C#
- Керування службою, перегляд каталогу, життєвий цикл моделі (завантаження, завантаження в пам’ять, вивантаження)
- Шаблони швидкого старту: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Метадані моделей, псевдоніми та вибір варіантів залежно від обладнання

---

### Частина 3: SDK та API

**Посібник до лабораторної роботи:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Підключення до Foundry Local із Python, JavaScript і C#
- Програмне керування службою за допомогою Foundry Local SDK
- Потокова передача завершень чату через сумісний з OpenAI API
- Довідник методів SDK для кожної мови

**Приклади коду:**

| Мова | Файл | Опис |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Базовий потоковий чат |
| C# | `csharp/BasicChat.cs` | Потоковий чат із .NET |
| JavaScript | `javascript/foundry-local.mjs` | Потоковий чат із Node.js |

---

### Частина 4: Генерація з доповненням пошуком (RAG)

**Посібник до лабораторної роботи:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Що таке RAG і чому це важливо
- Створення бази знань у пам’яті
- Пошук за збігом ключових слів із підрахунком балів
- Формування системних підказок із прив’язкою до джерел
- Запуск повного конвеєра RAG на пристрої

**Приклади коду:**

| Мова | Файл |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Частина 5: Створення ШІ-агентів

**Посібник до лабораторної роботи:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Що таке ШІ-агент (порівняно із прямим викликом LLM)
- Шаблон `ChatAgent` та Microsoft Agent Framework
- Системні інструкції, персони та багатокрокові розмови
- Структурований вивід (JSON) від агентів

**Приклади коду:**

| Мова | Файл | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Один агент з Agent Framework |
| C# | `csharp/SingleAgent.cs` | Один агент (Шаблон ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Один агент (Шаблон ChatAgent) |

---

### Частина 6: Робочі процеси з кількома агентами

**Посібник до лабораторної роботи:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Конвеєри з кількома агентами: дослідник → автор → редактор
- Послідовна оркестрація та цикли зворотного зв’язку
- Спільна конфігурація та структурована передача даних
- Проєктування власного робочого процесу з кількома агентами

**Приклади коду:**

| Мова | Файл | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Конвеєр із трьома агентами |
| C# | `csharp/MultiAgent.cs` | Конвеєр із трьома агентами |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Конвеєр із трьома агентами |

---

### Частина 7: Zava Creative Writer — підсумковий застосунок

**Посібник до лабораторної роботи:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Застосунок виробничого стилю з кількома агентами та 4 спеціалізованими агентами
- Послідовний конвеєр із циклами зворотного зв’язку, керованими оцінювачем
- Потокове виведення, пошук у каталозі продуктів, структурована передача даних у JSON
- Повна реалізація на Python (FastAPI), JavaScript (CLI Node.js)і C# (консольний застосунок .NET)

**Приклади коду:**

| Мова | Каталог | Опис |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Вебслужба FastAPI з оркестратором |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Консольний застосунок Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Консольний застосунок .NET 10 |

---

### Частина 8: Розробка з орієнтацією на оцінювання

**Посібник до лабораторної роботи:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Створення систематичної платформи оцінювання ШІ-агентів за допомогою еталонних наборів даних
- Перевірки на основі правил (довжина, охоплення ключових слів, заборонені терміни) + оцінювання LLM-суддею
- Порівняння варіантів підказок поруч із підсумковими таблицями оцінок
- Розширює шаблон агента-редактора Zava з частини 7 до автономного набору тестів
- напрями Python, JavaScript і C# відстеження

**Приклади коду:**

| Мова | Файл | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Платформа оцінювання |
| C# | `csharp/AgentEvaluation.cs` | Платформа оцінювання |
| JavaScript | `javascript/foundry-local-eval.mjs` | Платформа оцінювання |

---

### Частина 9: Транскрибування голосу за допомогою Whisper

**Посібник до лабораторної роботи:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Транскрибування мовлення в текст за допомогою локально запущеного OpenAI Whisper
- Обробка аудіо з пріоритетом конфіденційності — аудіо ніколи не залишає ваш пристрій
- напрями Python, JavaScript і C# ; у прикладі JavaScript використовується власний `AudioSession`
- Містить зразки аудіофайлів у стилі Zava для практичних вправ

**Приклади коду:**

| Мова | Файл | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Транскрибування голосу за допомогою Whisper |
| C# | `csharp/WhisperTranscription.cs` | Транскрибування голосу за допомогою Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Транскрибування голосу за допомогою Whisper |

> **Примітка:** У прикладах використовується Foundry Local SDK для завантаження моделі Whisper і її завантаження в пам’ять, а потім транскрибування за допомогою власних аудіосесій або клієнтів. Перевірте каталог, щоб дізнатися про доступні псевдоніми Whisper. Для завантаження моделей потрібен доступ до інтернету; висновок виконується локально.

---

### Частина 10: використання власних моделей або моделей Hugging Face

**Посібник до лабораторної роботи:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Компіляція моделей Hugging Face в оптимізований формат ONNX за допомогою засобу побудови моделей ONNX Runtime GenAI
- Компіляція для конкретного обладнання (CPU, графічний процесор NVIDIA, DirectML, WebGPU) і квантування (int4, fp16, bf16)
- Створення файлів конфігурації шаблонів чату для Foundry Local
- Додавання скомпільованих моделей до кешу Foundry Local
- Запуск власних моделей за допомогою CLI, REST API та OpenAI SDK
- Довідковий приклад: компіляція Qwen/Qwen3-0.6B від початку до кінця

---

### Частина 11: виклик інструментів за допомогою локальних моделей

**Посібник до лабораторної роботи:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Налаштування локальних моделей для виклику зовнішніх функцій (інструментів/виклику функцій)
- Визначення схем інструментів у форматі виклику функцій OpenAI
- Обробка багатоетапного перебігу розмови з викликом інструментів
- Виконання викликів інструментів локально та повернення результатів моделі
- Перевірка можливостей моделі перед використанням виклику інструментів
- Використання клієнтів, сумісних з OpenAI, для виклику інструментів

**Приклади коду:**

| Мова | Файл | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Виклик інструментів прогнозу погоди/і чисельності населення |
| C# | `csharp/ToolCalling.cs` | Виклик інструментів за допомогою .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Виклик інструментів за допомогою клієнта OpenAI |

---

### Частина 12: створення вебінтерфейсу для Zava Creative Writer

**Посібник до лабораторної роботи:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Додайте до Zava Creative Writer інтерфейс для браузера
- Обслуговування спільного інтерфейсу користувача з Python (FastAPI), JavaScript (Node.js HTTP), і C# (ASP.NET Core)
- Отримання потокового NDJSON у браузері за допомогою Fetch API та ReadableStream
- Індикатори стану агента в реальному часі та потокове передавання тексту статті

**Коду (спільного інтерфейсу користувача):**

| Файл | Опис |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Макет сторінки |
| `zava-creative-writer-local/ui/style.css` | Стилізація |
| `zava-creative-writer-local/ui/app.js` | Обробник потоку та логіка оновлення DOM |

**Доповнення серверної частини:**

| Мова | Файл | Опис |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Оновлено для обслуговування статичного інтерфейсу користувача |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Новий HTTP-сервер, що обгортає оркестратор |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Новий проєкт мінімального API ASP.NET Core |

---

### Частина 13: завершення майстерні

**Посібник до лабораторної роботи:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Підсумок усього, що ви створили в усіх 12 частинах
- Ідеї для подальшого розширення ваших застосунків
- Посилання на ресурси й документацію

---

## Структура проєкту

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Ресурси

| Ресурс | Посилання |
|----------|------|
| Вебсайт Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Каталог моделей | [foundrylocal.ai/моделі](https://www.foundrylocal.ai/models) |
| GitHub Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Посібник із початку роботи | [Microsoft Learn — Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Довідник Foundry Local SDK | [Microsoft Learn — довідник SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn — Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Ліцензія

Цей проєкт поширюється за умовами [ліцензії MIT](../../LICENSE).

---

**Успіхів у створенні! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->