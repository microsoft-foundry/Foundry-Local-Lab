<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Работилница Foundry Local — създаване на AI приложения на устройството

Практическа работилница за изпълнение на езикови модели на собствената ви машина и създаване на интелигентни приложения с [Foundry Local](https://foundrylocal.ai) и [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Какво представлява Foundry Local?** Foundry Local е олекотена среда за изпълнение, която ви позволява да изтегляте, управлявате и предоставяте езикови модели изцяло на собственото си устройство. Тя предоставя **API, съвместим с OpenAI** така че всеки инструмент или SDK, който поддържа OpenAI, може да се свърже — не е необходим акаунт в облака.

### 🌐 Поддръжка на множество езици

#### Поддържа се чрез GitHub Action (Автоматизирано и винаги актуално)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабски](../ar/README.md) | [Бенгалски](../bn/README.md) | [Български](./README.md) | [Бирмански (Мианмар)](../my/README.md) | [Китайски (Опростен)](../zh-CN/README.md) | [Китайски (Традиционен, Хонконг)](../zh-HK/README.md) | [Китайски (Традиционен, Макао)](../zh-MO/README.md) | [Китайски (Традиционен, Тайван)](../zh-TW/README.md) | [Хърватски](../hr/README.md) | [Чешки](../cs/README.md) | [Датски](../da/README.md) | [Нидерландски](../nl/README.md) | [Естонски](../et/README.md) | [Фински](../fi/README.md) | [Френски](../fr/README.md) | [Немски](../de/README.md) | [Гръцки](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Унгарски](../hu/README.md) | [Индонезийски](../id/README.md) | [Италиански](../it/README.md) | [Японски](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерски](../km/README.md) | [Корейски](../ko/README.md) | [Литовски](../lt/README.md) | [Малайски](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непалски](../ne/README.md) | [Нигерийски пиджин](../pcm/README.md) | [Норвежки](../no/README.md) | [Персийски (Фарси)](../fa/README.md) | [Полски](../pl/README.md) | [Португалски (Бразилия)](../pt-BR/README.md) | [Португалски (Португалия)](../pt-PT/README.md) | [Панджабски (Гурмукхи)](../pa/README.md) | [Румънски](../ro/README.md) | [Руски](../ru/README.md) | [Сръбски (Кирилица)](../sr/README.md) | [Словашки](../sk/README.md) | [Словенски](../sl/README.md) | [Испански](../es/README.md) | [Суахили](../sw/README.md) | [Шведски](../sv/README.md) | [Тагалог (Филипински)](../tl/README.md) | [Тамилски](../ta/README.md) | [Телугу](../te/README.md) | [Тайландски](../th/README.md) | [Турски](../tr/README.md) | [Украински](../uk/README.md) | [Урду](../ur/README.md) | [Виетнамски](../vi/README.md)

> **Предпочитате да клонирате локално?**
>
> Това хранилище включва преводи на над 50 езика, което значително увеличава размера на изтеглянето. За да клонирате без преводите, използвайте частично извличане:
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
> Така ще получите всичко необходимо за завършване на курса, като изтеглянето ще е значително по-бързо.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Цели на обучението

До края на тази работилница ще можете да:

| # | Цел |
|---|-----------|
| 1 | Инсталирате Foundry Local и управлявате модели с CLI |
| 2 | Овладеете API на Foundry Local SDK за програмно управление на модели |
| 3 | Свържете се с локалния сървър за инференция чрез# SDK за C |
| 4 | Създадете конвейер за генериране с допълнено извличане (RAG) който основава отговорите на вашите собствени данни |
| 5 | Създавате AI агенти с постоянни инструкции и персонажи |
| 6 | Оркестрирате работни потоци с множество агенти и цикли за обратна връзка |
| 7 | Разгледате завършващо приложение за продукционна среда — Zava Creative Writer |
| 8 | Създавате рамки за оценяване с еталонни набори от данни и оценяване от LLM като съдия |
| 9 | Транскрибирате аудио с Whisper — преобразуване на реч в текст на устройството чрез Foundry Local SDK |
| 10 | Компилирате и изпълнявате персонализирани модели или модели от Hugging Face с ONNX Runtime GenAI и Foundry Local |
| 11 | Позволите на локалните модели да извикват външни функции чрез шаблона за извикване на инструменти |
| 12 | Създадете браузърен потребителски интерфейс за Zava Creative Writer с поточно предаване в реално време |

---

## Предварителни изисквания

| Изискване | Подробности |
|-------------|---------|
| **Хардуер** | Изискванията варират според модела и доставчика на изпълнение; осигурете достатъчно памет и дисково пространство за избрания вариант. |
| **ОС** | Windows, macOS на Apple silicon или поддържана версия на Linux. Вижте [поддържаните платформи](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Инсталирайте чрез `winget install Microsoft.FoundryLocal` (Windows) или `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Вижте [справочника за CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) и [изданията](https://github.com/microsoft/Foundry-Local/releases) за подробности относно инсталирането. |
| **Среда за изпълнение на език** | **Python 3.11–3.14**, **.SDK за .NET 10**, или **Node.js 22+**, в зависимост от избрания от вас раздел |
| **Git** | За клониране на това хранилище |

---

## Първи стъпки

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Език | Бърз старт |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Части на работилницата

### Част 1: Първи стъпки с Foundry Local

**Ръководство за упражнението:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Какво представлява Foundry Local и как работи
- Инсталиране на CLI в Windows и macOS
- Разглеждане на модели — изброяване, изтегляне и изпълнение
- Разбиране на псевдонимите на моделите и динамичните портове

---

### Част 2: Подробно запознаване с Foundry Local SDK

**Ръководство за упражнението:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Защо да използвате SDK вместо CLI при разработването на приложения
- Актуални шаблони за SDK за Python, JavaScript и C#
- Управление на услугата, преглед на каталога, жизнен цикъл на моделите (изтегляне, зареждане, разтоварване)
- Шаблони за бърз старт: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Метаданни на моделите, псевдоними и избор на вариант според хардуера

---

### Част 3: SDK и API

**Ръководство за упражнението:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Свързване с Foundry Local от Python, JavaScript и C#
- Използване на Foundry Local SDK за програмно управление на услугата
- Поточно предаване на завършванията на чат чрез API, съвместим с OpenAI
- Справочник за методите на SDK за всеки език

**Примерен код:**

| Език | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Основен чат с поточно предаване |
| C# | `csharp/BasicChat.cs` | Чат с поточно предаване и .NET |
| JavaScript | `javascript/foundry-local.mjs` | Чат с поточно предаване и Node.js |

---

### Част 4: Генериране с допълнено извличане (RAG)

**Ръководство за упражнението:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Какво представлява RAG и защо е важно
- Създаване на база от знания в паметта
- Извличане чрез припокриване на ключови думи с оценяване
- Съставяне на системни подкани, основани на данни
- Изпълнение на цялостен RAG конвейер на устройството

**Примерен код:**

| Език | Файл |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Част 5: Създаване на AI агенти

**Ръководство за упражнението:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Какво представлява AI агентът (в сравнение с обикновено извикване на LLM)
- Шаблонът `ChatAgent` и Microsoft Agent Framework
- Системни инструкции, персонажи и разговори с множество ходове
- Структуриран изход (JSON) от агенти

**Примерен код:**

| Език | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Един агент с Agent Framework |
| C# | `csharp/SingleAgent.cs` | Един агент (шаблон ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Един агент (шаблон ChatAgent) |

---

### Част 6: Работни потоци с множество агенти

**Ръководство за упражнението:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Конвейери с множество агенти: изследовател → автор → редактор
- Последователна оркестрация и цикли за обратна връзка
- Споделена конфигурация и структурирано предаване на задачи
- Проектиране на собствен работен поток с множество агенти

**Примерен код:**

| Език | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Конвейер с три агента |
| C# | `csharp/MultiAgent.cs` | Конвейер с три агента |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Конвейер с три агента |

---

### Част 7: Zava Creative Writer — завършващо приложение

**Ръководство за упражнението:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Приложение с множество агенти, създадено по модел на продукционна система, с 4 специализирани агента
- Последователен конвейер с цикли за обратна връзка, управлявани от оценител
- Поточно предаване на резултата, търсене в продуктов каталог, структурирано предаване на JSON
- Пълна реализация на Python (FastAPI), JavaScript (CLI на Node.js)и C# (конзолно приложение .NET)

**Примерен код:**

| Език | Директория | Описание |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Уеб услуга FastAPI с оркестратор |
| JavaScript | `zava-creative-writer-local/src/javascript/` | CLI приложение на Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Конзолно приложение на .NET 10 |

---

### Част 8: Разработка, ръководена от оценяване

**Ръководство за упражнението:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Създаване на систематична рамка за оценяване на AI агенти с еталонни набори от данни
- Проверки, базирани на правила (дължина, покритие на ключови думи, забранени термини) + оценяване от LLM като съдия
- Сравнение на варианти на подкани един до друг с обобщени карти с оценки
- Разширява шаблона на агента Zava Editor от Част 7 до офлайн набор за тестване
- Раздели за Python, JavaScript и C# раздели

**Примерен код:**

| Език | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Рамка за оценяване |
| C# | `csharp/AgentEvaluation.cs` | Рамка за оценяване |
| JavaScript | `javascript/foundry-local-eval.mjs` | Рамка за оценяване |

---

### Част 9: Транскрибиране на глас с Whisper

**Ръководство за упражнението:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Транскрибиране на реч в текст с OpenAI Whisper, изпълняван локално
- Обработка на аудио с приоритет на поверителността — аудиото никога не напуска устройството ви
- Раздели за Python, JavaScript и C# раздели; примерът на JavaScript използва нативна `AudioSession`
- Включва примерни аудиофайлове в стила на Zava за практическо упражнение

**Примерен код:**

| Език | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Транскрибиране на глас с Whisper |
| C# | `csharp/WhisperTranscription.cs` | Транскрипция на глас с Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Транскрипция на глас с Whisper |

> **Забележка:** Примерите използват Foundry Local SDK за изтегляне и зареждане на модел Whisper, след което транскрибират чрез естествени аудио сесии или клиенти. Проверете каталога за наличните псевдоними на Whisper. Изтеглянето на модели изисква интернет достъп; изводът се изпълнява локално.

---

### Част 10: Използване на персонализирани модели или модели от Hugging Face

**Ръководство за лабораторното упражнение:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Компилиране на модели от Hugging Face в оптимизиран формат ONNX с помощта на конструктора на модели ONNX Runtime GenAI
- Компилиране според хардуера (CPU, графичен процесор NVIDIA, DirectML, WebGPU) и квантуване (int4, fp16, bf16)
- Създаване на конфигурационни файлове за шаблони за чат за Foundry Local
- Добавяне на компилирани модели към кеша на Foundry Local
- Изпълнение на персонализирани модели чрез CLI, REST API и OpenAI SDK
- Пример за справка: компилиране на Qwen/Qwen3-0.6B от начало до край

---

### Част 11: Извикване на инструменти с локални модели

**Ръководство за лабораторното упражнение:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Разрешаване на локалните модели да извикват външни функции (инструменти/извикване на функции)
- Дефиниране на схеми на инструменти във формата за извикване на функции на OpenAI
- Обработка на многоходовия поток от разговори с извикване на инструменти
- Изпълнение на извикванията на инструменти локално и връщане на резултатите към модела
- Проверка на възможностите на модела преди използване на извикване на инструменти
- Използване на клиенти, съвместими с OpenAI, за извикване на инструменти

**Примерен код:**

| Език | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Извикване на инструменти за времето/и населението |
| C# | `csharp/ToolCalling.cs` | Извикване на инструменти с .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Извикване на инструменти с клиента на OpenAI |

---

### Част 12: Създаване на уеб интерфейс за Zava Creative Writer

**Ръководство за лабораторното упражнение:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Добавяне на браузърен потребителски интерфейс към Zava Creative Writer
- Предоставяне на споделения интерфейс от Python (FastAPI), JavaScript (HTTP на Node.js), и C# (ASP.NET Core)
- Използване на Fetch API и ReadableStream в браузъра за обработка на NDJSON потоци
- Индикатори за състоянието на агента на живо и поточно предаване на текста на статията в реално време

**Код (споделен интерфейс):**

| Файл | Описание |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Оформление на страницата |
| `zava-creative-writer-local/ui/style.css` | Стилове |
| `zava-creative-writer-local/ui/app.js` | Логика за четене на потока и актуализиране на DOM |

**Добавки към бекенда:**

| Език | Файл | Описание |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Актуализиран за предоставяне на статичен интерфейс |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Нов HTTP сървър, обгръщащ оркестратора |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Нов проект за минимално API на ASP.NET Core |

---

### Част 13: Работилницата е завършена

**Ръководство за лабораторното упражнение:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Обобщение на всичко, което сте създали в рамките на всичките 12 части
- Допълнителни идеи за разширяване на приложенията ви
- Връзки към ресурси и документация

---

## Структура на проекта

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

| Ресурс | Връзка |
|----------|------|
| Уебсайт на Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Каталог с модели | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local в GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Ръководство за начало | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Справочник за Foundry Local SDK | [Microsoft Learn – справочник за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Лиценз

Този проект е лицензиран съгласно [лиценза MIT](../../LICENSE).

---

**Успех в създаването! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->