# Инструкции для ИИ-агентов, занимающихся программированием

Этот файл содержит контекст для ИИ-агентов, занимающихся программированием (GitHub Copilot, Copilot Workspace, Codex и т. д.) работающих в этом репозитории.

## Обзор проекта

Это **практический семинар** по созданию приложений ИИ с помощью [Foundry Local](https://foundrylocal.ai) — облегчённой среды выполнения, которая загружает, управляет и запускает языковые модели целиком на устройстве через API, совместимый с OpenAI. Семинар включает пошаговые лабораторные руководства и исполняемые примеры кода на Python, JavaScript и C#.

## Структура репозитория

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Сведения о языках и фреймворках

### Python
- **Расположение:** `python/`, `zava-creative-writer-local/src/api/`
- **Зависимости:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Основные пакеты:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Поддерживаемый диапазон версий для семинара:** Python 3.11–3.14 (Требование к коннектору Agent Framework)
- **Запуск:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Расположение:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Зависимости:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Основные пакеты:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** В обоих манифестах JavaScript зафиксирована версия `foundry-local-sdk` 2.5.0.
- **Система модулей:** Модули ES (`.mjs` файлах, `"type": "module"`)
- **Минимальная версия:** Node.js 22+
- **Запуск:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Расположение:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Файлы проекта:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Основные пакеты:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Целевая платформа:** .NET 10.0 (условный TFM: `net10.0-windows10.0.26100` в Windows, `net10.0` в остальных случаях)
- **Запуск:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Соглашения по написанию кода

### Общие положения
- Все примеры кода — это **самодостаточные примеры в одном файле** — без общих библиотек утилит и абстракций.
- Каждый пример запускается независимо после установки необходимых для него зависимостей.
- В примерах явно используются заведомо фиктивные заполнители для API-ключей, например `"foundry-local"` или `"not-required"`.
- Определяйте динамический URL локальной службы во время выполнения (`manager.urls[0]` в Python и JavaScript), а затем добавляйте `/v1` для клиента OpenAI.
- SDK Foundry Local отвечает за запуск службы и обнаружение конечной точки; отдавайте предпочтение шаблонам SDK, а не жёстко заданным портам.

### Python
- Используйте `openai` SDK с `OpenAI(base_url=..., api_key="not-required")`.
- Инициализируйте `FoundryLocalManager` с помощью `Configuration` из `foundry_local_sdk`, затем используйте `FoundryLocalManager.instance` для управления жизненным циклом средствами SDK.
- Для потоковой передачи перебирайте `stream` объект с помощью `for chunk in stream:`.
- В файлах примеров нет аннотаций типов (чтобы примеры оставались понятными участникам семинара).

### JavaScript
- Синтаксис модулей ES: `import ... from "..."`.
- Создайте менеджер с помощью `FoundryLocalManager.create({ appName })`, затем получите и загрузите модель через `manager.catalog`.
- Для нативного чата используйте `ChatSession`, `Request` и `Item`; обрабатывайте `processStreamingRequest()` с помощью `for await` и освобождайте ресурсы сеанса и менеджера.
- В примере Whisper используются `AudioSession` и `Item.audioFromUri()`; изучите возвращаемый `speechResult` текст.
- Для примеров HTTP, совместимых с OpenAI, запустите веб-службу и используйте `OpenAI` из `"openai"` с обнаруженным URL.
- На верхнем уровне `await` используется повсеместно.

### C#
- Включены nullable-ссылочные типы, неявные директивы using, .NET 10.
- Используйте `FoundryLocalManager.CreateAsync()` и `manager.StartWebServiceAsync()` для управления жизненным циклом средствами SDK.
- Потоковая передача: `CompleteChatStreaming()` с помощью `foreach (var update in completionUpdates)`.
- Основной `csharp/Program.cs` — это маршрутизатор CLI, который направляет запросы к статическим `RunAsync()` методам.

### Вызов инструментов
- Поддержка вызова инструментов зависит от модели и её варианта; проверяйте актуальные метаданные каталога.
- Схемы инструментов соответствуют формату JSON для вызова функций OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Диалог строится по многошаговому шаблону: пользователь → ассистент (tool_calls) → инструмент (результаты) → ассистент (окончательный ответ).
- Поле `tool_call_id` в сообщениях с результатами инструментов должно совпадать с полем `id` из вызова инструмента модели.
- В примерах используются клиенты, совместимые с OpenAI; C# определяет инструменты с помощью `ChatTool.CreateFunctionTool()`.

### Клиенты нативного SDK
- SDK JavaScript 2.5.0 поддерживает нативные `ChatSession` и `AudioSession`. Устаревшие прямые вызовы `ChatClient` и `AudioClient` не рекомендуются; `completeStreamingChat()` возвращает асинхронный итерируемый объект.
- В примере вызова инструментов на JavaScript сохранён HTTP, совместимый с OpenAI, поскольку прямая `ChatClient` проверка сообщений отклоняет вызовы инструментов ассистентом с нулевым содержимым.
- Нативные API различаются в зависимости от версии SDK; используйте примеры из [актуальной справочной документации SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) для установленного пакета.

### Модели с рассуждениями
- Маркеры рассуждений зависят от модели. Перед их обработкой изучите документацию выбранной модели.

## Лабораторные руководства

Файлы лабораторных работ находятся в `labs/` в формате Markdown. В них используется единая структура:
- Изображение с логотипом в заголовке
- Заголовок и блок с целью
- Обзор, учебные цели, предварительные требования
- Разделы с объяснением концепций и диаграммами
- Пронумерованные упражнения с блоками кода и ожидаемым выводом
- Сводная таблица, основные выводы, дополнительные материалы
- Ссылка для перехода к следующей части

При редактировании материалов лабораторных работ:
- Соблюдайте существующий стиль форматирования Markdown и иерархию разделов.
- Для блоков кода необходимо указывать язык (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Если команды оболочки зависят от ОС, приводите варианты и для bash, и для PowerShell.
- Используйте `> **Note:**`, `> **Tip:**`, а также `> **Troubleshooting:**` стили блоков с выделением.
- Таблицы оформляются в `| Header | Header |` формате с вертикальными чертами.

## Команды сборки и тестирования

| Действие | Команда |
|--------|---------|
| **Примеры Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Примеры JS** | `cd javascript && npm install && node <script>.mjs` |
| **Примеры на C# #** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (для веб-версии)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (для веб-версии)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Создание диаграмм** | `npx mmdc -i <input>.mmd -o <output>.svg` (требует прав root `npm install`) |

## Внешние зависимости

- **CLI Foundry Local** используется в упражнениях по работе с CLI (`winget install Microsoft.FoundryLocal` или `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Необязательная **веб-служба Foundry Local** предоставляет REST API, совместимый с OpenAI, на динамическом порту.
- Для запуска любых примеров не требуются облачные службы, API-ключи или подписки Azure.
- Часть 10 (пользовательские модели) дополнительно требует `onnxruntime-genai` и загружает веса моделей с Hugging Face.

## Файлы, которые не следует добавлять в систему контроля версий

Файл `.gitignore` должен исключать (и исключает в большинстве случаев):
- `.venv/` — виртуальные среды Python
- `node_modules/` — зависимости npm
- `models/` — скомпилированные выходные данные модели ONNX (крупные двоичные файлы, созданные в части 10)
- `cache_dir/` — кэш загруженных моделей Hugging Face
- `.olive-cache/` — рабочий каталог Microsoft Olive
- `samples/audio/*.wav` — созданные аудиопримеры (повторно создаются с помощью `python samples/audio/generate_samples.py`)
- Стандартные артефакты сборки Python (`__pycache__/`, `*.egg-info/`, `dist/`, и т. д.)

## Лицензия

MIT — см. `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->