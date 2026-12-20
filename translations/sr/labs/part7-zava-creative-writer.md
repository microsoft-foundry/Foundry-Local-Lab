![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Део 7: Завршна апликација Zava Creative Writer

> **Циљ:** Истражите апликацију са више агената у којој четири специјализована агента сарађују на писању чланака за Zava Retail DIY користећи локални модел.

Ово је **завршна лабораторијска вежба** радионице. Обједињује све што сте научили — интеграцију SDK-а (Део 3), преузимање података са локалних извора (Део 4), персоне агената (Део 5), и оркестрацију више агената (Део 6) — у комплетну апликацију доступну у **Python-у**, **JavaScript-у**, и **C#-у#**.

---

## Шта ћете истражити

| Концепт | Где се користи у Zava Writer-у |
|---------|----------------------------|
| Припрема модела | Заједничка конфигурација бира, преузима и учитава локални модел |
| Преузимање у стилу RAG-а | Агент за производе претражује локални каталог |
| Специјализација агената | 4 агента са различитим системским упутствима |
| Стримовање излаза | Писац емитује токене у реалном времену |
| Структуриране предаје | Истраживач → JSON, уредник → JSON одлука |
| Петље повратних информација | Уредник може да затражи до две ревизије |

---

## Архитектура

Zava Creative Writer користи **секвенцијални процес са повратним информацијама које покреће евалуатор**. Све три језичке имплементације прате исту архитектуру:

![Архитектура Zava Creative Writer-а](../../../translated_images/sr/part7-zava-architecture.6abd0d700b667bf6.webp)

### Четири агента

| Агент | Улаз | Излаз | Намена |
|-------|-------|--------|---------|
| **Истраживач** | Тема + опционалне повратне информације | `{"web": [{url, name, description}, ...]}` | Прикупља основне информације помоћу LLM-а |
| **Претрага производа** | Низ са контекстом о производима | Листа одговарајућих производа | Упити које генерише LLM + претрага по кључним речима у локалном каталогу |
| **Писац** | Истраживање + производи + задатак + повратне информације | Текст чланка који се стримује (подељен на месту `---`) | У реалном времену пише чланак квалитета часописног |
| **Уредник** | Чланак + писчеве повратне информације о сопственом раду | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Оцењује квалитет и покреће поновни покушај ако је потребно |

### Ток процеса

1. **Истраживач** прима тему и припрема структуриране истраживачке белешке у формату (JSON)
2. **Претрага производа** претражује локални каталог производа помоћу појмова за претрагу које генерише LLM
3. **Писац** обједињује истраживање + производе + задатак у чланак који се стримује, а затим додаје повратне информације о сопственом раду после `---` разделника
4. **Уредник** прегледа чланак и враћа JSON оцену:
   - `"accept"` → процес је завршен
   - `"revise"` → повратне информације се шаљу назад Истраживачу и Писцу (највише 2 поновна покушаја)

> **Важно:** Истраживач генерише белешке помоћу модела; не претражује веб нити проверава изворе. Проверите све чињенице и цитате пре употребе чланка. И оцена уредника је генерисана моделом и не гарантује квалитет.

Ако уредник врати неважећи JSON или непознату одлуку, процес пријављује грешку уместо да чланак сматра прихваћеним.

---

## Предуслови

- Завршите [Део 6: Токови рада са више агената](part6-multi-agent-workflows.md)
- Подржан уређај и довољно простора на диску за `phi-3.5-mini` модел, који примери преузимају ако је потребно
- Python 3.11–3.14 за Python сервис; Node.js 22 или новији за JavaScript; или .NET 10 SDK за C##

---

## Вежбе

### Вежба 1 — Покретање Zava Creative Writer-а

Изаберите језик и покрените апликацију:

<details>
<summary><strong>🐍 Python — FastAPI веб-сервис</strong></summary>

Python верзија ради као локални **веб-сервис** са REST API-јем. Ово је пример за радионицу, а не бекенд ојачан за продукциону употребу.

**Подешавање (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Подешавање (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Покретање:**
```bash
uvicorn main:app --reload
```

**Тестирајте из другог терминала (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Тестирајте из другог терминала (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Крајња тачка декларише `text/event-stream` али емитује JSON раздвојен новим редовима, а не Server-Sent Events. PowerShell може да баферује одговор. Ревизије уредника и коначни записи евалуације појављују се сваки у засебном JSON реду.

</details>

<details>
<summary><strong>📦 JavaScript — Node.js CLI</strong></summary>

JavaScript верзија ради као **CLI апликација**, и исписује напредак агената и чланак директно у конзолу.

**Подешавање:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Покретање:**
```bash
node main.mjs
```

Видећете:
1. Статус преузимања и учитавања модела Foundry Local
2. Сваки агент се извршава редом, уз статусне поруке
3. Чланак се стримује у конзолу у реалном времену
4. Одлуку уредника — прихватити/или ревидирати

</details>

<details>
<summary><strong>💜 C# — .NET конзолна апликација</strong></summary>

Верзија C# ради као **.NET конзолна апликација** са истим процесом и стримованим излазом.

**Подешавање:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Покретање:**
```bash
dotnet run
```

Исти образац излаза као у JavaScript верзији — статусне поруке агената, чланак који се стримује и оцена уредника.

</details>

---

### Вежба 2 — Проучите структуру кода

Имплементације на свим језицима имају исте логичке компоненте. Упоредите њихову структуру:

**Python** (`src/api/`):
| Датотека | Намена |
|------|---------|
| `foundry_config.py` | Заједнички менаџер Foundry Local-а, модел и клијент |
| `orchestrator.py` | Координација процеса са петљом повратних информација |
| `main.py` | FastAPI крајње тачке (`POST /api/article`) |
| `agents/researcher/researcher.py` | Истраживање засновано на LLM-у са JSON излазом |
| `agents/product/product.py` | Упити које генерише LLM + претрага по кључним речима |
| `agents/writer/writer.py` | Генерисање чланка у току |
| `agents/editor/editor.py` | JSON одлука о прихватању/или ревизији |

**JavaScript** (`src/javascript/`):
| Датотека | Намена |
|------|---------|
| `foundryConfig.mjs` | Заједничка конфигурација Foundry Local-а и статус преузимања |
| `main.mjs` | Оркестратор + улазна тачка CLI-ја |
| `researcher.mjs` | Истраживачки агент заснован на LLM-у |
| `product.mjs` | Генерисање упита помоћу LLM-а + претрага по кључним речима |
| `writer.mjs` | Генерисање чланка у току (асинхрони генератор) |
| `editor.mjs` | JSON одлука о прихватању/или ревизији |
| `products.mjs` | Подаци каталога производа |

**C#** (`src/csharp/`):
| Датотека | Намена |
|------|---------|
| `Program.cs` | Комплетан процес: учитавање модела, агенти, оркестратор, петља повратних информација |
| `ZavaCreativeWriter.csproj` | .NET 10 пројекат са пакетима Foundry Local и OpenAI |

> **Напомена о дизајну:** Python смешта сваког агента у засебну датотеку/директоријуму (погодно за веће тимове). JavaScript користи по један модул за сваког агента (погодно за пројекте средње величине). C# смешта све у једну датотеку са локалним функцијама (погодно за самосталне примере). У продукцији изаберите образац који одговара конвенцијама вашег тима.

---

### Вежба 3 — Пратите заједничку конфигурацију

Сви агенти у процесу деле један клијент модела Foundry Local. Проучите како се он подешава у сваком језику:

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

Овај исечак показује како се псеудоним претвара у учитани модел и локални HTTP клијент. Сви агенти увозе `client` и `model_id`; цела датотека обухвата и обраду неуспешног подешавања, а приликом гашења затвара клијента, сервис, модел и менаџер.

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

Овај исечак покреће сервис и припрема модел пре креирања клијента. Сви агенти увозе `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# — почетак датотеке Program.cs</strong></summary>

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

Функције агената користе заједнички `chatClient` у истој датотеци. Комплетан пример открива и добављаче извршавања, односно компоненте током рада које могу да омогуће хардверско убрзање.

</details>

> **Кључни образац:** Изаберите модел, преузмите га ако је потребно и учитајте га пре слања захтева. Python пример покреће веб-сервис након учитавања; JavaScript и C# примери га прво покрећу. Сваки користи URL сервиса додељен динамички.

---

### Вежба 4 — Разумите петљу повратних информација

Петља повратних информација чини овај процес „паметним“ — уредник може да врати задатак на ревизију. Пратите логику:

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

**Питања за разматрање:**
- Зашто је ограничење броја поновних покушаја постављено на 2? Шта се дешава ако га повећате?
- Зашто Истраживач добија `researchFeedback` а Писац добија `editorFeedback`?
- Шта би се десило ако би уредник увек рекао „ревидирај“?

---

### Вежба 5 — Измените агента

Покушајте да промените понашање једног агента и посматрајте утицај на процес:

| Измена | Шта променити |
|-------------|----------------|
| **Строжи уредник** | Измените системско упутство уредника тако да увек затражи бар једну ревизију |
| **Дужи чланци** | Промените упутство писцу са „800–1000 речи“ на „1500–2000 речи“ |
| **Други производи** | Додајте или измените производе у каталогу производа |
| **Нова тема истраживања** | Промените подразумевану `researchContext` у другу тему |
| **Истраживач који враћа само JSON** | Подесите Истраживача да враћа 10 ставки уместо 3–5 |

> **Савет:** Пошто све три имплементације користе исту архитектуру, исту измену можете направити у језику који вам највише одговара.

---

### Вежба 6 — Додајте петог агента

Проширите процес новим агентом. Неколико идеја:

| Агент | Место у процесу | Намена |
|-------|-------------------|---------|
| **Провера чињеница** | После Писца, пре Уредника | Проверава тврдње на основу истраживачких података |
| **SEO оптимизатор** | Након што Уредник прихвати чланак | Додаје метаопис, кључне речи и slug |
| **Илустратор** | Након што Уредник прихвати чланак | Генерише упутства за слике у чланку |
| **Преводилац** | Након што Уредник прихвати чланак | Преводи чланак на други језик |

**Кораци:**
1. Напишите системско упутство агента
2. Направите функцију агента (пратећи постојећи образац у свом језику)
3. Уметните га у оркестратор на одговарајућем месту
4. Ажурирајте евидентирање/излаза тако да приказује допринос новог агента

---

## Како Foundry Local и агенти раде заједно

Ова апликација користи уобичајене позиве за ћаскање и циљана упутства за креирање специјализованих агената. Оркестрација је написана у самој апликацији, а не обезбеђује је оквир за агенте:

| Слој | Компонента | Улога |
|-------|-----------|------|
| **Окружење за извршавање** | Foundry Local | Преузима, управља и локално опслужује модел |
| **Клијент** | OpenAI SDK | Шаље довршавања ћаскања локалној крајњој тачки |
| **Агент** | Системско упутство + позив за ћаскање | специјализовано понашање кроз циљана упутства |
| **Оркестратор** | Координатор процеса | Управља протоком података, редоследом и петљама повратних информација |

Кључни увид: исте опште идеје оркестрације могу се користити са локалном крајњом тачком. Могућности модела, квалитет излаза и подржани API-ји могу се разликовати од услуге у облаку. За посебан приступ заснован на оквиру погледајте [Foundry Local са Microsoft Agent Framework-ом](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Кључне поуке

| Концепт | Шта сте научили |
|---------|-----------------|
| Архитектура апликације | Како да структурирате пример са више агената, заједничком конфигурацијом и засебним агентима |
| Припрема модела | Како да изаберете, кеширате и учитате модел и повежете се са њим |
| Специјализација агената | Сваки од 4 агента има циљана упутства и одређени формат излаза |
| Генерисање у току | Писац емитује токене у реалном времену, што омогућава брзе корисничке интерфејсе |
| Петље повратних информација | Поновни покушај на захтев Уредника може да затражи ревизије, али излаз и даље треба прегледати |
| Обрасци за више језика | Иста архитектура функционише у Python-у, JavaScript-у и C# |
| Локални API | Foundry Local обезбеђује крајњу тачку компатибилну са OpenAI-јем за локално закључивање |

---

## Следећи корак

Наставите на [Део 8: Развој вођен евалуацијом](part8-evaluation-led-development.md) да бисте изградили систематски оквир за евалуацију агената користећи златне скупове података, провере засноване на правилима и оцењивање помоћу LLM-а као судије.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->