# Інструкції для агентів програмування

Цей файл містить контекст для AI-агентів програмування (GitHub Copilot, Copilot Workspace, Codex тощо) які працюють у цьому репозиторії.

## Огляд проєкту

Це **практичний воркшоп** зі створення застосунків ШІ за допомогою [Foundry Local](https://foundrylocal.ai) — легкого середовища виконання, яке завантажує, керує та запускає мовні моделі повністю на пристрої через API, сумісний з OpenAI. Воркшоп містить покрокові лабораторні посібники та виконувані зразки коду мовами Python, JavaScript і C#.

## Структура репозиторію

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

## Відомості про мови та фреймворки

### Python
- **Розташування:** `python/`, `zava-creative-writer-local/src/api/`
- **Залежності:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Основні пакети:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Діапазон версій, що підтримуються воркшопом:** Python 3.11–3.14 (Вимога до конектора Agent Framework)
- **Запуск:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Розташування:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Залежності:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Основні пакети:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** В обох маніфестах JavaScript зафіксовано версію `foundry-local-sdk` 2.5.0.
- **Система модулів:** ES-модулі (`.mjs` файлах, `"type": "module"`)
- **Мінімальна версія:** Node.js 22+
- **Запуск:** `cd javascript && npm install && node foundry-local.mjs`

### C##
- **Розташування:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Файли проєкту:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Основні пакети:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Цільова платформа:** .NET 10.0 (умовний TFM: `net10.0-windows10.0.26100` у Windows, `net10.0` в інших системах)
- **Запуск:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Правила написання коду

### Загальні положення
- Усі зразки коду — це **самодостатні приклади в одному файлі** — без спільних допоміжних бібліотек чи абстракцій.
- Кожен зразок запускається незалежно після встановлення власних залежностей.
- Ключі API — явно фальшиві заповнювачі, наприклад `"foundry-local"` або `"not-required"`.
- Дізнавайтеся URL динамічної локальної служби під час виконання (`manager.urls[0]` у Python і JavaScript), а потім додавайте `/v1` для клієнта OpenAI.
- SDK Foundry Local керує запуском служби та пошуком кінцевої точки; надавайте перевагу підходам із SDK, а не жорстко заданим портам.

### Python
- Використовуйте `openai` SDK із `OpenAI(base_url=..., api_key="not-required")`.
- Ініціалізуйте `FoundryLocalManager` за допомогою `Configuration` з `foundry_local_sdk`, а потім використовуйте `FoundryLocalManager.instance` для життєвого циклу, яким керує SDK.
- Для потокової передачі перебирайте `stream` об’єкт із `for chunk in stream:`.
- У файлах зі зразками немає анотацій типів (щоб приклади залишалися зрозумілими для учасників воркшопу).

### JavaScript
- Синтаксис ES-модулів: `import ... from "..."`.
- Створіть менеджер за допомогою `FoundryLocalManager.create({ appName })`, а потім отримайте й завантажте модель через `manager.catalog`.
- Для нативного чату використовуйте `ChatSession`, `Request` і `Item`; обробляйте `processStreamingRequest()` за допомогою `for await` і звільніть ресурси сеансу та менеджера.
- У зразку Whisper використовуються `AudioSession` і `Item.audioFromUri()`; перегляньте повернений `speechResult` текст.
- Для зразків HTTP, сумісних з OpenAI, запустіть вебслужбу та використовуйте `OpenAI` з `"openai"` із виявленою URL-адресою.
- На верхньому рівні `await` використовується в усьому коді.

### C##
- Увімкнено nullable, неявні директиви using, .NET 10.
- Використовуйте `FoundryLocalManager.CreateAsync()` і `manager.StartWebServiceAsync()` для життєвого циклу, яким керує SDK.
- Потокова передача: `CompleteChatStreaming()` за допомогою `foreach (var update in completionUpdates)`.
- Основний `csharp/Program.cs` — це маршрутизатор CLI, який спрямовує виконання до статичних `RunAsync()` методів.

### Виклик інструментів
- Підтримка виклику інструментів залежить від моделі та її варіанта; перевіряйте актуальні метадані каталогу.
- Схеми інструментів відповідають формату JSON для виклику функцій OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- У розмові використовується багатокрокова схема: користувач → асистент (tool_calls) → інструмент (результати) → асистент (остаточна відповідь).
- Значення `tool_call_id` у повідомленнях із результатами інструментів мають збігатися зі значеннями `id` з виклику інструмента моделлю.
- У зразках використовуються клієнти, сумісні з OpenAI; у C## інструменти визначаються за допомогою `ChatTool.CreateFunctionTool()`.

### Клієнти нативного SDK
- SDK JavaScript 2.5.0 підтримує нативні `ChatSession` і `AudioSession`. Його застарілі прямі `ChatClient` і `AudioClient` не рекомендовано використовувати; `completeStreamingChat()` повертає асинхронний ітерований об’єкт.
- У зразку виклику інструментів JavaScript залишено HTTP, сумісний з OpenAI, оскільки пряма `ChatClient` перевірка повідомлень відхиляє виклики інструментів асистентом із null-вмістом.
- Нативні API відрізняються залежно від версії SDK; використовуйте приклади з [актуальної документації SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) для встановленого пакета.

### Моделі міркування
- Маркери міркувань залежать від моделі. Перш ніж їх аналізувати, перегляньте документацію вибраної моделі.

## Лабораторні посібники

Файли лабораторних робіт розміщені в `labs/` у форматі Markdown. Вони мають однакову структуру:
- Зображення логотипа в заголовку
- Назва та блок із метою
- Огляд, навчальні цілі, попередні вимоги
- Розділи з поясненням концепцій і діаграмами
- Нумеровані вправи з блоками коду та очікуваним результатом
- Підсумкова таблиця, основні висновки, додаткові матеріали
- Посилання для переходу до наступної частини

Під час редагування матеріалів лабораторних робіт:
- Дотримуйтеся наявного стилю форматування Markdown і ієрархії розділів.
- У блоках коду потрібно вказувати мову (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Якщо це залежить від ОС, додавайте варіанти команд оболонки для bash і PowerShell.
- Використовуйте `> **Note:**`, `> **Tip:**`, а також `> **Troubleshooting:**` стилі блоків-виносок.
- У таблицях використовується `| Header | Header |` формат із вертикальними рисками.

## Команди збирання та тестування

| Дія | Команда |
|--------|---------|
| **Зразки Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Зразки JS** | `cd javascript && npm install && node <script>.mjs` |
| **Зразки# зразків** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Python Zava** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **JS Zava** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **JS Zava (веб)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **C# Zava#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **C# Zava# (веб)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Створити діаграми** | `npx mmdc -i <input>.mmd -o <output>.svg` (потрібен root `npm install`) |

## Зовнішні залежності

- **CLI Foundry Local** використовується у вправах із CLI (`winget install Microsoft.FoundryLocal` або `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Необов’язкова **вебслужба Foundry Local** надає REST API, сумісний з OpenAI, через динамічний порт.
- Для запуску будь-якого зразка не потрібні хмарні служби, ключі API чи підписки Azure.
- Частина 10 (власні моделі) додатково потребує `onnxruntime-genai` та завантажує ваги моделі з Hugging Face.

## Файли, які не слід фіксувати в системі контролю версій

У файлі `.gitignore` мають бути виключені (і так відбувається для більшості):
- `.venv/` — віртуальні середовища Python
- `node_modules/` — залежності npm
- `models/` — скомпільовані результати ONNX-моделі (великі двійкові файли, створені в частині 10)
- `cache_dir/` — кеш завантажень моделей Hugging Face
- `.olive-cache/` — робоча директорія Microsoft Olive
- `samples/audio/*.wav` — згенеровані аудіозразки (створюються повторно за допомогою `python samples/audio/generate_samples.py`)
- Стандартні артефакти збирання Python (`__pycache__/`, `*.egg-info/`, `dist/`, тощо.)

## Ліцензія

MIT — див. `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->