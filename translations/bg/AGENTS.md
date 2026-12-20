# Инструкции за кодиращия агент

Този файл предоставя контекст за AI агенти за кодиране (GitHub Copilot, Copilot Workspace, Codex и др.) които работят в това хранилище.

## Общ преглед на проекта

Това е **практическа работилница** за създаване на AI приложения с [Foundry Local](https://foundrylocal.ai) — олекотена среда за изпълнение, която изтегля, управлява и обслужва езикови модели изцяло на устройството чрез API, съвместим с OpenAI. Работилницата включва инструкции за лабораторните упражнения стъпка по стъпка и изпълними примерни програми на Python, JavaScript и C#.

## Структура на хранилището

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

## Езици и подробности за рамките

### Python
- **Местоположение:** `python/`, `zava-creative-writer-local/src/api/`
- **Зависимости:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Основни пакети:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Поддържан диапазон за работилницата:** Python 3.11–3.14 (Изискване за конектора на Agent Framework)
- **Изпълнение:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Местоположение:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Зависимости:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Основни пакети:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** И двата манифеста на JavaScript фиксират версията на `foundry-local-sdk` 2.5.0.
- **Модулна система:** ES модули (`.mjs` файловете, `"type": "module"`)
- **Минимална версия:** Node.js 22+
- **Изпълнение:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Местоположение:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Файлове на проекта:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Основни пакети:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Целева платформа:** .NET 10.0 (условен TFM: `net10.0-windows10.0.26100` в Windows, `net10.0` на други места)
- **Изпълнение:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Конвенции за кодиране

### Общи положения
- Всички примерни програми са **самостоятелни примери в един файл** — без споделени помощни библиотеки или абстракции.
- Всеки пример се изпълнява самостоятелно след инсталиране на собствените му зависимости.
- API ключовете са очевидно фалшиви заместители, например `"foundry-local"` или `"not-required"`.
- Откривайте динамичния URL адрес на локалната услуга по време на изпълнение (`manager.urls[0]` на Python и JavaScript), след което добавете `/v1` за OpenAI клиента.
- Foundry Local SDK управлява стартирането на услугата и откриването на крайна точка; предпочитайте шаблоните на SDK пред твърдо зададените портове.

### Python
- Използвайте `openai` SDK с `OpenAI(base_url=..., api_key="not-required")`.
- Инициализирайте `FoundryLocalManager` с `Configuration` от `foundry_local_sdk`след което използвайте `FoundryLocalManager.instance` за жизнения цикъл, управляван от SDK.
- Поточно предаване: итерирайте през `stream` обект с `for chunk in stream:`.
- В примерните файлове няма анотации на типове (за да останат примерите кратки за участниците в работилницата).

### JavaScript
- Синтаксис на ES модулите: `import ... from "..."`.
- Създайте мениджъра с `FoundryLocalManager.create({ appName })`, след което извлечете и заредете модел чрез `manager.catalog`.
- За вграден чат използвайте `ChatSession`, `Request` и `Item`; обработвайте `processStreamingRequest()` с `for await` и освободете сесията и мениджъра.
- Примерът с Whisper използва `AudioSession` и `Item.audioFromUri()`; проверете върнатия `speechResult` текст.
- За HTTP примери, съвместими с OpenAI, стартирайте уеб услугата и използвайте `OpenAI` от `"openai"` с открития URL адрес.
- На най-горно ниво `await` се използва навсякъде.

### C#
- Включени са Nullable и implicit usings; .NET 10.
- Използвайте `FoundryLocalManager.CreateAsync()` и `manager.StartWebServiceAsync()` за жизнения цикъл, управляван от SDK.
- Поточно предаване: `CompleteChatStreaming()` с `foreach (var update in completionUpdates)`.
- Основният `csharp/Program.cs` е CLI маршрутизатор, който препраща към статични `RunAsync()` методи.

### Извикване на инструменти
- Поддръжката на извикване на инструменти се различава според модела и варианта; проверявайте актуалните метаданни в каталога.
- Схемите на инструментите следват JSON формата за извикване на функции на OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Разговорът следва шаблон с множество ходове: потребител → асистент (tool_calls) → инструмент (резултати) → асистент (окончателен отговор).
- Полето `tool_call_id` в съобщенията с резултати от инструменти трябва да съвпада с полето `id` от извикването на инструмент на модела.
- Примерите използват клиенти, съвместими с OpenAI; C# дефинира инструменти с `ChatTool.CreateFunctionTool()`.

### Клиенти на вградения SDK
- JavaScript SDK 2.5.0 поддържа вградени `ChatSession` и `AudioSession`. Остарелите директни `ChatClient` и `AudioClient` са оттеглени; `completeStreamingChat()` връща асинхронен итерируем обект.
- Примерът за извикване на инструменти в JavaScript запазва HTTP, съвместим с OpenAI, тъй като директната `ChatClient` проверка на съобщенията отхвърля извикванията на инструменти от асистента с null съдържание.
- Вградените API се различават според версията на SDK; използвайте примери от [актуалната справка за SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) за инсталирания пакет.

### Модели за разсъждение
- Маркери за разсъждение са специфични за модела. Проверете документацията на избрания модел, преди да ги анализирате.

## Ръководства за лабораторните упражнения

Файловете на лабораторните упражнения се намират в `labs/` във формат Markdown. Структурата им е последователна:
- Изображение на логото в горния колонтитул
- Заглавие и каре с целта
- Общ преглед, учебни цели, предварителни изисквания
- Раздели с обяснение на концепции и диаграми
- Номерирани упражнения с кодови блокове и очакван изход
- Обобщаваща таблица, основни изводи, допълнителна литература
- Връзка за навигация към следващата част

При редактиране на съдържанието на лабораторните упражнения:
- Запазвайте съществуващия стил на форматиране в Markdown и йерархията на разделите.
- За кодовите блокове трябва да е посочен езикът (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- За командите в обвивката предоставяйте варианти за bash и PowerShell, когато операционната система има значение.
- Използвайте `> **Note:**`, `> **Tip:**`, а също и `> **Troubleshooting:**` стилове за карета.
- Таблиците използват `| Header | Header |` формат с вертикални черти.

## Команди за компилация и тестване

| Действие | Команда |
|--------|---------|
| **Примери на Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Примери на JS** | `cd javascript && npm install && node <script>.mjs` |
| **Примери на C# #** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (уеб)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (уеб)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI на Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Генериране на диаграми** | `npx mmdc -i <input>.mmd -o <output>.svg` (изисква root `npm install`) |

## Външни зависимости

- **CLI на Foundry Local** се използва за упражненията с CLI (`winget install Microsoft.FoundryLocal` или `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Незадължителната **уеб услуга на Foundry Local** предоставя REST API, съвместим с OpenAI, на динамичен порт.
- За изпълнението на примерите не са необходими облачни услуги, API ключове или абонаменти за Azure.
- Част 10 (персонализирани модели) изисква допълнително `onnxruntime-genai` и изтегля теглата на модела от Hugging Face.

## Файлове, които не бива да се добавят към системата за контрол на версиите

Файлът `.gitignore` трябва да изключва (и го прави за повечето):
- `.venv/` — виртуални среди на Python
- `node_modules/` — npm зависимости
- `models/` — компилиран изход на ONNX модел (големи двоични файлове, генерирани в Част 10)
- `cache_dir/` — кеш с изтеглени модели на Hugging Face
- `.olive-cache/` — работна директория на Microsoft Olive
- `samples/audio/*.wav` — генерирани аудиопримери (генерирани отново чрез `python samples/audio/generate_samples.py`)
- Стандартни артефакти за компилация на Python (`__pycache__/`, `*.egg-info/`, `dist/`, и др.)

## Лиценз

MIT — вижте `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->