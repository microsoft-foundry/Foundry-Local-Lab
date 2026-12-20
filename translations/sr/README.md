<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Радионица Foundry Local — прављење AI апликација на уређају

Практична радионица о покретању језичких модела на сопственом рачунару и прављењу интелигентних апликација помоћу [Foundry Local](https://foundrylocal.ai) и [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Шта је Foundry Local?** Foundry Local је лагано окружење за извршавање које вам омогућава да преузимате, управљате и опслужујете језичке моделе у потпуности на сопственом хардверу. Нуди API компатибилан са **OpenAI-јем** тако да сваки алат или SDK који подржава OpenAI може да се повеже — није потребан налог за облак.

### 🌐 Подршка за више језика

#### Подржано путем GitHub Action-а (Аутоматизовано и увек ажурно)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Арапски](../ar/README.md) | [Бенгалски](../bn/README.md) | [Бугарски](../bg/README.md) | [Бурмански (Мјанмарски)](../my/README.md) | [Кинески (Поједностављени)](../zh-CN/README.md) | [Кинески (Традиционални, Хонгконг)](../zh-HK/README.md) | [Кинески (Традиционални, Макао)](../zh-MO/README.md) | [Кинески (Традиционални, Тајван)](../zh-TW/README.md) | [Хрватски](../hr/README.md) | [Чешки](../cs/README.md) | [Дански](../da/README.md) | [Холандски](../nl/README.md) | [Естонски](../et/README.md) | [Фински](../fi/README.md) | [Француски](../fr/README.md) | [Немачки](../de/README.md) | [Грчки](../el/README.md) | [Хебрејски](../he/README.md) | [Хинди](../hi/README.md) | [Мађарски](../hu/README.md) | [Индонежански](../id/README.md) | [Италијански](../it/README.md) | [Јапански](../ja/README.md) | [Канада](../kn/README.md) | [Кмерски](../km/README.md) | [Корејски](../ko/README.md) | [Литвански](../lt/README.md) | [Малајски](../ms/README.md) | [Малајалам](../ml/README.md) | [Марати](../mr/README.md) | [Непалски](../ne/README.md) | [Нигеријски пиџин](../pcm/README.md) | [Норвешки](../no/README.md) | [Персијски (Фарси)](../fa/README.md) | [Пољски](../pl/README.md) | [Португалски (Бразил)](../pt-BR/README.md) | [Португалски (Португал)](../pt-PT/README.md) | [Панџапски (Гурмуки)](../pa/README.md) | [Румунски](../ro/README.md) | [Руски](../ru/README.md) | [Српски (Ћирилица)](./README.md) | [Словачки](../sk/README.md) | [Словеначки](../sl/README.md) | [Шпански](../es/README.md) | [Свахили](../sw/README.md) | [Шведски](../sv/README.md) | [Тагалошки (Филипински)](../tl/README.md) | [Тамилски](../ta/README.md) | [Телугу](../te/README.md) | [Тајландски](../th/README.md) | [Турски](../tr/README.md) | [Украјински](../uk/README.md) | [Урду](../ur/README.md) | [Вијетнамски](../vi/README.md)

> **Желите да клонирате локално??**
>
> Ово складиште садржи преводе на више од 50 језика, што знатно повећава величину преузимања. Да бисте клонирали без превода, користите sparse checkout:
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
> Тако ћете добити све што вам је потребно за завршетак курса, уз знатно брже преузимање.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Циљеви учења

До краја ове радионице моћи ћете да:

| # | Циљ |
|---|-----------|
| 1 | Инсталирате Foundry Local и управљате моделима помоћу CLI-ја |
| 2 | Овладате Foundry Local SDK API-јем за програмско управљање моделима |
| 3 | Повежете се са локалним сервером за инференцију помоћу Python, JavaScript и C# SDK-ова |
| 4 | Направите процес генерисања са проширеним проналажењем (RAG) који утемељује одговоре у вашим подацима |
| 5 | Направите AI агенте са трајним упутствима и персонама |
| 6 | Оркестрирате токове рада са више агената и повратним спрегама |
| 7 | Истражите завршну апликацију намењену продукцији — Zava Creative Writer |
| 8 | Направите оквире за евалуацију са референтним скуповима података и оцењивањем помоћу LLM-а као судије |
| 9 | Транскрибујете аудио помоћу Whisper-а — претварање говора у текст на уређају помоћу Foundry Local SDK-а |
| 10 | Компилирате и покрећете прилагођене моделе или моделе са Hugging Face-а помоћу ONNX Runtime GenAI и Foundry Local |
| 11 | Омогућите локалним моделима да позивају спољне функције помоћу обрасца позивања алата |
| 12 | Направите кориснички интерфејс заснован на прегледачу за Zava Creative Writer са стримовањем у реалном времену |

---

## Предуслови

| Услов | Детаљи |
|-------------|---------|
| **Хардвер** | Захтеви зависе од модела и добављача извршавања; обезбедите довољно меморије и простора на диску за изабрану варијанту. |
| **Оперативни систем** | Windows, macOS на Apple silicon-у или подржани Linux. Погледајте [подржане платформе](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Инсталирајте путем `winget install Microsoft.FoundryLocal` (Windows-а) или `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS-а). Детаље о инсталацији потражите у [CLI референци](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) и [издањима](https://github.com/microsoft/Foundry-Local/releases) . |
| **Окружење за извршавање језика** | **Python 3.11–3.14**, **.NET 10 SDK**, или **Node.js 22+**, у зависности од изабраног програма |
| **Git** | За клонирање овог складишта |

---

## Први кораци

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Језик | Брзи почетак |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Делови радионице

### 1. део: Први кораци са Foundry Local-ом

**Водич за лабораторијску вежбу:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Шта је Foundry Local и како функционише
- Инсталирање CLI-ја у Windows-у и macOS-у
- Истраживање модела — прегледање, преузимање, покретање
- Разумевање псеудонима модела и динамичких портова

---

### 2. део: Детаљно упознавање са Foundry Local SDK-ом

**Водич за лабораторијску вежбу:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Зашто за развој апликација користити SDK уместо CLI-ја
- Актуелни обрасци за SDK у Python-у, JavaScript-у и C-у#
- Управљање услугом, прегледање каталога, животни циклус модела (преузимање, учитавање, отпремање)
- Обрасци за брзи почетак: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Метаподаци модела, псеудоними и избор варијанте у зависности од хардвера

---

### 3. део: SDK-ови и API-ји

**Водич за лабораторијску вежбу:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Повезивање са Foundry Local-ом из Python-а, JavaScript-а и C-а#
- Коришћење Foundry Local SDK-а за програмско управљање услугом
- Стримовање довршавања ћаскања путем API-ја компатибилног са OpenAI-јем
- Референца метода SDK-а за сваки језик

**Примери кода:**

| Језик | Датотека | Опис |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Основно стримовање ћаскања |
| C# | `csharp/BasicChat.cs` | Стримовање ћаскања са .NET-ом |
| JavaScript | `javascript/foundry-local.mjs` | Стримовање ћаскања са Node.js-ом |

---

### 4. део: Генерисање са проширеним проналажењем (RAG)

**Водич за лабораторијску вежбу:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Шта је RAG и зашто је важан
- Изградња базе знања у меморији
- Проналажење помоћу преклапања кључних речи и оцењивање
- Састављање системских упутстава утемељених у подацима
- Покретање потпуног RAG процеса на уређају

**Примери кода:**

| Језик | Датотека |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### 5. део: Изградња AI агената

**Водич за лабораторијску вежбу:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Шта је AI агент (у поређењу са директним позивом LLM-а)
- Образац `ChatAgent` и Microsoft Agent Framework
- Системска упутства, персоне и разговори у више потеза
- Структурисани излаз (JSON) агената

**Примери кода:**

| Језик | Датотека | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Један агент са Agent Framework-ом |
| C# | `csharp/SingleAgent.cs` | Један агент (образац ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Један агент (образац ChatAgent) |

---

### 6. део: Токови рада са више агената

**Водич за лабораторијску вежбу:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Процеси са више агената: истраживач → писац → уредник
- Секвенцијална оркестрација и повратне спреге
- Заједничка конфигурација и структурисана предаја задатака
- Осмишљавање сопственог тока рада са више агената

**Примери кода:**

| Језик | Датотека | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Процес са три агента |
| C# | `csharp/MultiAgent.cs` | Процес са три агента |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Процес са три агента |

---

### 7. део: Zava Creative Writer — завршна апликација

**Водич за лабораторијску вежбу:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Апликација у продукцијском стилу са 4 специјализована агента
- Секвенцијални процес са повратним спрегама вођеним евалуатором
- Стримовани излаз, претрага каталога производа, структурисана JSON предаја задатака
- Комплетна имплементација у Python-у (FastAPI), JavaScript (Node.js CLI)и C# (конзолна апликација за .NET)

**Примери кода:**

| Језик | Директоријум | Опис |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Веб-услуга FastAPI са оркестратором |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI апликација |
| C# | `zava-creative-writer-local/src/csharp/` | конзолна апликација за .NET 10 |

---

### 8. део: Развој вођен евалуацијом

**Водич за лабораторијску вежбу:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Направите систематски оквир за евалуацију AI агената користећи референтне скупове података
- Провере засноване на правилима (дужина, покривеност кључним речима, забрањени појмови) + оцењивање помоћу LLM-а као судије
- Поређење варијанти упутстава једну поред друге, са збирним картицама резултата
- Проширује образац Zava Editor агента из 7. дела у офлајн пакет за тестирање
- Python, JavaScript и C# програми

**Примери кода:**

| Језик | Датотека | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Оквир за евалуацију |
| C# | `csharp/AgentEvaluation.cs` | Оквир за евалуацију |
| JavaScript | `javascript/foundry-local-eval.mjs` | Оквир за евалуацију |

---

### 9. део: Транскрипција говора помоћу Whisper-а

**Водич за лабораторијску вежбу:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Транскрипција говора у текст помоћу OpenAI Whisper-а који се покреће локално
- Обрада аудио-записа уз приоритет приватности — аудио никада не напушта ваш уређај
- Python, JavaScript и C# програми; JavaScript пример користи изворни `AudioSession`
- Садржи примере аудио-датотека са темом Zava за практичне вежбе

**Примери кода:**

| Језик | Датотека | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Транскрипција говора помоћу Whisper-а |
| C# | `csharp/WhisperTranscription.cs` | Транскрипција говора помоћу Whisper-а |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Транскрипција говора помоћу Whisper-а |

> **Напомена:** Примери користе Foundry Local SDK за преузимање и учитавање Whisper модела, а затим транскрибују помоћу изворних аудио сесија или клијената. Проверите каталог да бисте видели доступне Whisper алијасе. За преузимање модела потребан је приступ интернету; закључивање се извршава локално.

---

### Део 10: Коришћење прилагођених модела или модела са Hugging Face-а

**Лабораторијско упутство:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Компилирање модела са Hugging Face-а у оптимизовани ONNX формат помоћу алатке за израду модела ONNX Runtime GenAI
- Компилација специфична за хардвер (CPU, NVIDIA GPU, DirectML, WebGPU) и квантизација (int4, fp16, bf16)
- Креирање конфигурационих датотека шаблона чата за Foundry Local
- Додавање компилираних модела у кеш Foundry Local-а
- Покретање прилагођених модела преко CLI-ја, REST API-ја и OpenAI SDK-а
- Референтни пример: компилирање модела Qwen/Qwen3-0.6B од почетка до краја

---

### Део 11: Позивање алата помоћу локалних модела

**Лабораторијско упутство:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Омогућите локалним моделима да позивају спољне функције (алата/позивања функција)
- Дефинишите шеме алата у формату за позивање функција OpenAI-ја
- Обрадите ток разговора са вишеструким позивањем алата
- Извршавајте позиве алата локално и враћајте резултате моделу
- Проверите могућности модела пре употребе позивања алата
- Користите клијенте компатибилне са OpenAI-јем за позивање алата

**Примери кода:**

| Језик | Датотека | Опис |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Позивање алата за временску прогнозу/алатима за становништво |
| C# | `csharp/ToolCalling.cs` | Позивање алата помоћу .NET-а |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Позивање алата помоћу OpenAI клијента |

---

### Део 12: Израда веб корисничког интерфејса за Zava Creative Writer

**Лабораторијско упутство:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Додајте фронтенд заснован на прегледачу у Zava Creative Writer
- Послужите дељени кориснички интерфејс из Python-а (FastAPI), JavaScript (Node.js HTTP), и C# (ASP.NET Core)
- У прегледачу обрађујте NDJSON ток помоћу Fetch API-ја и ReadableStream-а
- Ознаке статуса агента уживо и стримовање текста чланка у реалном времену

**Код (дељени кориснички интерфејс):**

| Датотека | Опис |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Распоред странице |
| `zava-creative-writer-local/ui/style.css` | Стилизовање |
| `zava-creative-writer-local/ui/app.js` | Логика за читање тока и ажурирање DOM-а |

**Додатне могућности позадинског дела:**

| Језик | Датотека | Опис |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Ажурирано да послужује статички кориснички интерфејс |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Нови HTTP сервер који обухвата оркестратор |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Нови ASP.NET Core пројекат са минималним API-јем |

---

### Део 13: Радионица је завршена

**Лабораторијско упутство:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Преглед свега што сте направили у свих 12 делова
- Додатне идеје за проширивање ваших апликација
- Везе до ресурса и документације

---

## Структура пројекта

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

| Ресурс | Веза |
|----------|------|
| Веб-сајт Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Каталог модела | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local на GitHub-у | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Водич за почетак | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Референца за Foundry Local SDK | [Microsoft Learn - SDK Reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Лиценца

Овај пројекат је лиценциран под [MIT лиценцом](../../LICENSE).

---

**Срећно са израдом!! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->