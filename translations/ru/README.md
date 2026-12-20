<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Мастерская Foundry Local — создание ИИ-приложений на устройстве

Практическая мастерская по запуску языковых моделей на собственном компьютере и созданию интеллектуальных приложений с помощью [Foundry Local](https://foundrylocal.ai) и [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Что такое Foundry Local?** Foundry Local — это облегчённая среда выполнения, позволяющая загружать, управлять языковыми моделями и предоставлять к ним доступ целиком на вашем оборудовании. Она предоставляет **совместимый с OpenAI API** поэтому к ней может подключиться любой инструмент или SDK, поддерживающий OpenAI — учётная запись в облаке не требуется.

### 🌐 Поддержка нескольких языков

#### Поддерживается с помощью GitHub Action (Автоматически и всегда актуально)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арабский](../ar/README.md) | [Бенгальский](../bn/README.md) | [Болгарский](../bg/README.md) | [Бирманский (Мьянма)](../my/README.md) | [Китайский (Упрощённый)](../zh-CN/README.md) | [Китайский (Традиционный, Гонконг)](../zh-HK/README.md) | [Китайский (Традиционный, Макао)](../zh-MO/README.md) | [Китайский (Традиционный, Тайвань)](../zh-TW/README.md) | [Хорватский](../hr/README.md) | [Чешский](../cs/README.md) | [Датский](../da/README.md) | [Нидерландский](../nl/README.md) | [Эстонский](../et/README.md) | [Финский](../fi/README.md) | [Французский](../fr/README.md) | [Немецкий](../de/README.md) | [Греческий](../el/README.md) | [Иврит](../he/README.md) | [Хинди](../hi/README.md) | [Венгерский](../hu/README.md) | [Индонезийский](../id/README.md) | [Итальянский](../it/README.md) | [Японский](../ja/README.md) | [Каннада](../kn/README.md) | [Кхмерский](../km/README.md) | [Корейский](../ko/README.md) | [Литовский](../lt/README.md) | [Малайский](../ms/README.md) | [Малаялам](../ml/README.md) | [Маратхи](../mr/README.md) | [Непальский](../ne/README.md) | [Нигерийский пиджин](../pcm/README.md) | [Норвежский](../no/README.md) | [Персидский (Фарси)](../fa/README.md) | [Польский](../pl/README.md) | [Португальский (Бразилия)](../pt-BR/README.md) | [Португальский (Португалия)](../pt-PT/README.md) | [Панджаби (Гурмукхи)](../pa/README.md) | [Румынский](../ro/README.md) | [Русский](./README.md) | [Сербский (Кириллица)](../sr/README.md) | [Словацкий](../sk/README.md) | [Словенский](../sl/README.md) | [Испанский](../es/README.md) | [Суахили](../sw/README.md) | [Шведский](../sv/README.md) | [Тагальский (Филиппинский)](../tl/README.md) | [Тамильский](../ta/README.md) | [Телугу](../te/README.md) | [Тайский](../th/README.md) | [Турецкий](../tr/README.md) | [Украинский](../uk/README.md) | [Урду](../ur/README.md) | [Вьетнамский](../vi/README.md)

> **Предпочитаете клонировать репозиторий локально??**
>
> В этом репозитории есть переводы на более чем 50 языков, что значительно увеличивает размер загрузки. Чтобы клонировать репозиторий без переводов, используйте выборочную загрузку:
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
> Так вы получите всё необходимое для прохождения курса и значительно ускорите загрузку.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Цели обучения

По окончании этой мастерской вы сможете:

| # | Цель |
|---|-----------|
| 1 | Установить Foundry Local и управлять моделями с помощью CLI |
| 2 | Освоить API Foundry Local SDK для программного управления моделями |
| 3 | Подключиться к локальному серверу инференса с помощью Python, JavaScript и C# SDK |
| 4 | Создать конвейер генерации с дополненной выборкой (RAG) который формирует ответы на основе ваших данных |
| 5 | Создавать ИИ-агентов с постоянными инструкциями и персонами |
| 6 | Оркестрировать рабочие процессы с несколькими агентами и циклами обратной связи |
| 7 | Изучить итоговое приложение производственного уровня — Zava Creative Writer |
| 8 | Создавать системы оценки с эталонными наборами данных и оцениванием LLM в роли судьи |
| 9 | Транскрибировать аудио с помощью Whisper — распознавание речи на устройстве через Foundry Local SDK |
| 10 | Компилировать и запускать собственные модели или модели Hugging Face с помощью ONNX Runtime GenAI и Foundry Local |
| 11 | Настраивать локальные модели для вызова внешних функций по шаблону вызова инструментов |
| 12 | Создавать браузерный интерфейс для Zava Creative Writer с потоковой передачей данных в реальном времени |

---

## Предварительные требования

| Требование | Подробности |
|-------------|---------|
| **Оборудование** | Требования зависят от модели и поставщика выполнения; убедитесь, что для выбранного варианта достаточно памяти и места на диске. |
| **ОС** | Windows, macOS на Apple silicon или поддерживаемый вариант Linux. См. [поддерживаемые платформы](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Установка через `winget install Microsoft.FoundryLocal` (Windows) или `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Подробности об установке см. в [справочнике CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) и [выпусках](https://github.com/microsoft/Foundry-Local/releases) . |
| **Среда выполнения языка** | **Python 3.11–3.14**, **.NET 10 SDK**, или **Node.js 22+**, в зависимости от выбранного направления |
| **Git** | Для клонирования этого репозитория |

---

## Начало работы

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Язык | Быстрый старт |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Части мастерской

### Часть 1. Начало работы с Foundry Local

**Руководство к лабораторной работе:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Что такое Foundry Local и как он работает
- Установка CLI в Windows и macOS
- Изучение моделей: просмотр списка, загрузка и запуск
- Понимание псевдонимов моделей и динамических портов

---

### Часть 2. Подробное изучение Foundry Local SDK

**Руководство к лабораторной работе:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Почему для разработки приложений стоит использовать SDK, а не CLI
- Актуальные шаблоны SDK для Python, JavaScript и C#
- Управление службой, просмотр каталога, жизненный цикл моделей (загрузка, выгрузка)
- Шаблоны быстрого старта: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Метаданные моделей, псевдонимы и выбор варианта в зависимости от оборудования

---

### Часть 3. SDK и API

**Руководство к лабораторной работе:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Подключение к Foundry Local из Python, JavaScript и C#
- Использование Foundry Local SDK для программного управления службой
- Потоковая передача завершений чата через API, совместимый с OpenAI
- Справочник методов SDK для каждого языка

**Примеры кода:**

| Язык | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Базовый потоковый чат |
| C# | `csharp/BasicChat.cs` | Потоковый чат с .NET |
| JavaScript | `javascript/foundry-local.mjs` | Потоковый чат с Node.js |

---

### Часть 4. Генерация с дополненной выборкой (RAG)

**Руководство к лабораторной работе:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Что такое RAG и почему это важно
- Создание базы знаний в памяти
- Поиск по совпадению ключевых слов с оцениванием
- Составление системных запросов, опирающихся на источники
- Запуск полного конвейера RAG на устройстве

**Примеры кода:**

| Язык | Файл |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Часть 5. Создание ИИ-агентов

**Руководство к лабораторной работе:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Что такое ИИ-агент (по сравнению с простым вызовом LLM)
- Шаблон `ChatAgent` и Microsoft Agent Framework
- Системные инструкции, персоны и многоходовые диалоги
- Структурированный вывод (JSON) от агентов

**Примеры кода:**

| Язык | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Один агент с Agent Framework |
| C# | `csharp/SingleAgent.cs` | Один агент (шаблон ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Один агент (шаблон ChatAgent) |

---

### Часть 6. Рабочие процессы с несколькими агентами

**Руководство к лабораторной работе:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Конвейеры с несколькими агентами: исследователь → автор → редактор
- Последовательная оркестрация и циклы обратной связи
- Общая конфигурация и структурированная передача данных
- Проектирование собственного рабочего процесса с несколькими агентами

**Примеры кода:**

| Язык | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Конвейер из трёх агентов |
| C# | `csharp/MultiAgent.cs` | Конвейер из трёх агентов |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Конвейер из трёх агентов |

---

### Часть 7. Zava Creative Writer — итоговое приложение

**Руководство к лабораторной работе:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Приложение с несколькими агентами производственного уровня и четырьмя специализированными агентами
- Последовательный конвейер с циклами обратной связи на основе оценивания
- Потоковый вывод, поиск по каталогу продуктов, структурированная передача данных в JSON
- Полная реализация на Python (FastAPI), JavaScript (CLI Node.js)и C# (консольное приложение .NET)

**Примеры кода:**

| Язык | Каталог | Описание |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Веб-служба FastAPI с оркестратором |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Консольное приложение Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Консольное приложение .NET 10 |

---

### Часть 8. Разработка с опорой на оценивание

**Руководство к лабораторной работе:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Создание системной платформы оценки ИИ-агентов с использованием эталонных наборов данных
- Проверки на основе правил (длина, охват ключевых слов, запрещённые термины) + оценивание LLM в роли судьи
- Сравнение вариантов запросов бок о бок с итоговыми сводками оценок
- Расширение шаблона агента Zava Editor из части 7 до автономного набора тестов
- направления Python, JavaScript и C# разработки

**Примеры кода:**

| Язык | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Система оценки |
| C# | `csharp/AgentEvaluation.cs` | Система оценки |
| JavaScript | `javascript/foundry-local-eval.mjs` | Система оценки |

---

### Часть 9. Транскрибация речи с Whisper

**Руководство к лабораторной работе:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Преобразование речи в текст с помощью локально запущенной OpenAI Whisper
- Обработка аудио с приоритетом конфиденциальности — аудио не покидает ваше устройство
- направления Python, JavaScript и C# разработки; в примере на JavaScript используется нативный `AudioSession`
- Включает примеры аудиофайлов в стиле Zava для практических занятий

**Примеры кода:**

| Язык | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Транскрибация речи с Whisper |
| C# | `csharp/WhisperTranscription.cs` | Транскрибирование речи с помощью Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Транскрибирование речи с помощью Whisper |

> **Примечание:** В примерах используется Foundry Local SDK для загрузки модели Whisper, а затем выполняется транскрибирование с помощью локальных аудиосессий или клиентов. Доступные псевдонимы Whisper можно найти в каталоге. Для загрузки моделей требуется подключение к интернету; вывод выполняется локально.

---

### Часть 10: Использование пользовательских моделей или моделей Hugging Face

**Руководство к лабораторной работе:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Компиляция моделей Hugging Face в оптимизированный формат ONNX с помощью конструктора моделей ONNX Runtime GenAI
- Компиляция с учетом оборудования (CPU, графический процессор NVIDIA, DirectML, WebGPU) и квантование (int4, fp16, bf16)
- Создание файлов конфигурации шаблонов чата для Foundry Local
- Добавление скомпилированных моделей в кэш Foundry Local
- Запуск пользовательских моделей через CLI, REST API и OpenAI SDK
- Пример: компиляция Qwen/Полный цикл работы с Qwen3-0.6B

---

### Часть 11: Вызов инструментов с локальными моделями

**Руководство к лабораторной работе:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Включение возможности вызова внешних функций локальными моделями (инструментов/вызова функций)
- Определение схем инструментов в формате вызова функций OpenAI
- Обработка многошагового диалога с вызовом инструментов
- Локальное выполнение вызовов инструментов и передача результатов модели
- Проверка возможностей модели перед использованием вызова инструментов
- Использование совместимых с OpenAI клиентов для вызова инструментов

**Примеры кода:**

| Язык | Файл | Описание |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Вызов инструментов для работы с погодой/и демографическими данными |
| C# | `csharp/ToolCalling.cs` | Вызов инструментов с .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Вызов инструментов с клиентом OpenAI |

---

### Часть 12: Создание веб-интерфейса для Zava Creative Writer

**Руководство к лабораторной работе:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Добавление браузерного интерфейса к Zava Creative Writer
- Раздача общего пользовательского интерфейса с помощью Python (FastAPI), JavaScript (Node.js HTTP)и C# (ASP.NET Core)
- Чтение потоковых данных NDJSON в браузере с помощью Fetch API и ReadableStream
- Индикаторы состояния агента и потоковая передача текста статьи в реальном времени

**Код (общий пользовательский интерфейс):**

| Файл | Описание |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Макет страницы |
| `zava-creative-writer-local/ui/style.css` | Стилизация |
| `zava-creative-writer-local/ui/app.js` | Чтение потока и обновление DOM |

**Изменения серверной части:**

| Язык | Файл | Описание |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Обновлен для раздачи статического пользовательского интерфейса |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Новый HTTP-сервер, оборачивающий оркестратор |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Новый проект минимального API ASP.NET Core |

---

### Часть 13: Завершение практикума

**Руководство к лабораторной работе:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Обзор всего, что вы создали за все 12 частей
- Дополнительные идеи по расширению ваших приложений
- Ссылки на ресурсы и документацию

---

## Структура проекта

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

## Ресурсы

| Ресурс | Ссылка |
|----------|------|
| Веб-сайт Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Каталог моделей | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local на GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Руководство по началу работы | [Microsoft Learn — Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Справочник по Foundry Local SDK | [Microsoft Learn — справочник по SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn — Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Лицензия

Этот проект распространяется по лицензии [MIT](../../LICENSE).

---

**Удачи в разработке! 🚀! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->