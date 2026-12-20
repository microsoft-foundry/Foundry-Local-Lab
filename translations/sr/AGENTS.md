# Упутства за агента за програмирање

Ова датотека пружа контекст за AI агенте за програмирање (GitHub Copilot, Copilot Workspace, Codex итд.) који раде у овом репозиторијуму.

## Преглед пројекта

Ово је **практична радионица** за прављење AI апликација помоћу алатке [Foundry Local](https://foundrylocal.ai) — лаганог окружења за извршавање које преузима, управља језичким моделима и опслужује их у потпуности на уређају преко API-ја компатибилног са OpenAI-јем. Радионица садржи детаљна упутства за лабораторијске вежбе и примере кода који се могу покренути у Python-у, JavaScript-у и C-у.#.

## Структура репозиторијума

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

## Детаљи о језицима и оквирима

### Python
- **Локација:** `python/`, `zava-creative-writer-local/src/api/`
- **Зависности:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Кључни пакети:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Подржани распон верзија за радионицу:** Python 3.11–3.14 (захтев за Agent Framework конектор)
- **Покретање:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Локација:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Зависности:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Кључни пакети:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** У оба JavaScript манифеста је фиксирана верзија `foundry-local-sdk` 2.5.0.
- **Систем модула:** ES модули (`.mjs` датотеке, `"type": "module"`)
- **Минимална верзија:** Node.js 22+
- **Покретање:** `cd javascript && npm install && node foundry-local.mjs`

### C##
- **Локација:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Датотеке пројекта:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Кључни пакети:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Циљна платформа:** .NET 10.0 (условни TFM: `net10.0-windows10.0.26100` у Windows-у, `net10.0` другде)
- **Покретање:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Конвенције програмирања

### Опште
- Сви примери кода су **самостални примери у једној датотеци** — нема заједничких библиотека помоћних функција нити апстракција.
- Сваки пример може да се покрене засебно након инсталирања сопствених зависности.
- API кључеви су очигледно лажне заменске вредности, као што су `"foundry-local"` или `"not-required"`.
- Откријте динамички URL локалне услуге током извршавања (`manager.urls[0]` у Python-у и JavaScript-у), а затим додајте `/v1` за OpenAI клијент.
- Foundry Local SDK управља покретањем услуге и откривањем крајње тачке; дајте предност обрасцима SDK-а уместо портовима уписаним директно у код.

### Python
- Користите `openai` SDK са `OpenAI(base_url=..., api_key="not-required")`.
- Иницијализујте `FoundryLocalManager` помоћу `Configuration` из `foundry_local_sdk`, а затим користите `FoundryLocalManager.instance` за животни циклус којим управља SDK.
- Стримовање: пролазите кроз `stream` објекат са `for chunk in stream:`.
- Узорци не садрже анотације типова (како би били сажетији за полазнике радионице).

### JavaScript
- Синтакса ES модула: `import ... from "..."`.
- Направите менаџер помоћу `FoundryLocalManager.create({ appName })`, а затим преузмите и учитајте модел преко `manager.catalog`.
- За изворни ћаскајући интерфејс користите `ChatSession`, `Request` и `Item`; обрађујте `processStreamingRequest()` помоћу `for await` и ослободите ресурсе сесије и менаџера.
- Пример за Whisper користи `AudioSession` и `Item.audioFromUri()`; проверите враћени `speechResult` текст.
- За HTTP примере компатибилне са OpenAI-јем, покрените веб-услугу и користите `OpenAI` из `"openai"` са откривеним URL-ом.
- На највишем нивоу `await` се користи у целом пројекту.

### C##
- Омогућене су nullable референце и имплицитни using-и; .NET 10.
- Користите `FoundryLocalManager.CreateAsync()` и `manager.StartWebServiceAsync()` за животни циклус којим управља SDK.
- Стримовање: `CompleteChatStreaming()` помоћу `foreach (var update in completionUpdates)`.
- Главни `csharp/Program.cs` је CLI рутер који преусмерава позиве на статичке `RunAsync()` методе.

### Позивање алата
- Подршка за позивање алата разликује се у зависности од модела и варијанте; проверите тренутне метаподатке каталога.
- Шеме алата прате JSON формат за позивање функција OpenAI-ја (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Разговор користи образац са више потеза: корисник → асистент (tool_calls) → алат (резултати) → асистент (коначни одговор).
- Вредност `tool_call_id` у порукама са резултатима алата мора да се подудара са вредношћу `id` из позива алата модела.
- Примери користе клијенте компатибилне са OpenAI-јем; C## дефинише алате помоћу `ChatTool.CreateFunctionTool()`.

### Клијенти изворног SDK-а
- JavaScript SDK 2.5.0 подржава изворне `ChatSession` и `AudioSession`. Застарели директни `ChatClient` и `AudioClient` су застарели; `completeStreamingChat()` враћа асинхрони итерабилни објекат.
- JavaScript пример за позивање алата и даље користи HTTP компатибилан са OpenAI-јем, јер директна `ChatClient` провера ваљаности поруке одбија позиве алата асистента са null садржајем.
- Изворни API-ји се разликују у зависности од верзије SDK-а; користите примере из [актуелне референце SDK-а](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) за инсталирани пакет.

### Модели за закључивање
- Ознаке закључивања зависе од модела. Проверите документацију изабраног модела пре него што их обрађујете.

## Упутства за лабораторијске вежбе

Датотеке лабораторијских вежби налазе се у директоријуму `labs/` у формату Markdown. Имају доследну структуру:
- Слика логотипа у заглављу
- Позивни оквир са насловом и циљем
- Преглед, циљеви учења, предуслови
- Одељци са објашњењем концепата и дијаграмима
- Нумерисане вежбе са блоковима кода и очекиваним излазом
- Табела са резимеом, кључни закључци, додатна литература
- Веза за навигацију до следећег дела

Приликом уређивања садржаја лабораторијских вежби:
- Задржите постојећи стил обликовања Markdown-а и хијерархију одељака.
- У блоковима кода мора бити наведен језик (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Када је оперативни систем битан, наведите и bash и PowerShell варијанте наредби љуске.
- Користите `> **Note:**`, `> **Tip:**`, као и `> **Troubleshooting:**` стилове позивних оквира.
- Табеле користе `| Header | Header |` формат са усправним цртама.

## Наредбе за изградњу и тестирање

| Радња | Наредба |
|--------|---------|
| **Python примери** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS примери** | `cd javascript && npm install && node <script>.mjs` |
| **C## примери** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (веб)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C##** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C## (веб)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Генерисање дијаграма** | `npx mmdc -i <input>.mmd -o <output>.svg` (захтева root привилегије `npm install`) |

## Спољне зависности

- **Foundry Local CLI** се користи за CLI вежбе (`winget install Microsoft.FoundryLocal` или `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Опционална компонента SDK-а **веб-услуга Foundry Local** излаже REST API компатибилан са OpenAI-јем на динамичком порту.
- За покретање било ког примера нису потребне услуге у облаку, API кључеви нити Azure претплате.
- Део 10 (прилагођени модели) додатно захтева `onnxruntime-genai` и преузима тежине модела са Hugging Face-а.

## Датотеке које не треба уносити у репозиторијум

Датотека `.gitignore` треба да искључује (и то чини за већину):
- `.venv/` — Python виртуелна окружења
- `node_modules/` — npm зависности
- `models/` — компајлирани ONNX излаз модела (велике бинарне датотеке које генерише Део 10)
- `cache_dir/` — кеш преузетих модела са Hugging Face-а
- `.olive-cache/` — радни директоријум Microsoft Olive-а
- `samples/audio/*.wav` — генерисани аудио узорци (који се поново генеришу помоћу `python samples/audio/generate_samples.py`)
- Стандардни артефакти изградње за Python (`__pycache__/`, `*.egg-info/`, `dist/`, итд.)

## Лиценца

MIT — погледајте `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->