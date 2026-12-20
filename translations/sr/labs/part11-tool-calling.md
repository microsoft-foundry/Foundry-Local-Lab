![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Део 11: Позивање алата помоћу локалних модела

> **Циљ:** Омогућите локалном моделу да позива спољне функције (алате) како би могао да преузима податке у реалном времену, обавља прорачуне или комуницира са API-јима — све то приватно, на вашем уређају.

## Шта је позивање алата?

Позивање алата (познато и као **позивање функција**) омогућава језичком моделу да затражи извршавање функција које дефинишете. Уместо да нагађа одговор, модел препознаје када би алат био користан и враћа структурирани захтев који ваш код треба да изврши. Апликација покреће функцију, шаље резултат назад, а модел уноси те информације у свој коначни одговор.

![Ток позивања алата](../../../images/tool-calling-flow.svg)

Овај образац је неопходан за прављење агената који могу да:

- **Преузимају актуелне податке** (временску прогнозу, цене акција, податке из базе)
- **Обављају прецизне прорачуне** (математику, конверзије јединица)
- **Предузимају радње** (шаљу имејлове, креирају тикете, ажурирају записе)
- **Приступају приватним системима** (интерним API-јима, системима датотека)

---

## Како функционише позивање алата

Ток позивања алата састоји се од четири корака:

| Корак | Шта се дешава |
|-------|-------------|
| **1. Дефинисање алата** | Доступне функције описујете помоћу JSON Schema — називом, описом и параметрима |
| **2. Модел одлучује** | Модел прима вашу поруку и дефиниције алата. Ако би алат био користан, враћа `tool_calls` одговор уместо текстуалног одговора |
| **3. Локално извршавање** | Ваш код обрађује позив алата, покреће функцију и прикупља резултат |
| **4. Коначни одговор** | Шаљете резултат алата назад моделу, који генерише коначни одговор |

> **Кључна напомена:** Модел никада не извршава код. Он само *тражи* да се алат позове. Ваша апликација одлучује да ли ће испунити тај захтев — тако задржавате потпуну контролу.

---

## Који модели подржавају позивање алата?

Не подржава сваки модел позивање алата. Каталог садржи моделе као што су `qwen2.5-0.5b`, `qwen3-0.6b` и `phi-4-mini` који наводе ову могућност. Доступност, могућности и величине преузимања могу да се разликују у зависности од варијанте и да се мењају ажурирањем каталога.

Проверите модел који планирате да користите:

```bash
foundry model info qwen2.5-0.5b -o json
```

Потражите `supportsToolCalling` и проверите изабрану варијанту пре покретања примера. У овој вежби користи се `qwen2.5-0.5b`; чак и подржани модел може да генерише неочекивани позив алата или да одлучи да га не позове.

---

## Циљеви учења

На крају ове вежбе моћи ћете да:

- Објасните образац позивања алата и његов значај за AI агенте
- Дефинишете шеме алата у формату OpenAI за позивање функција
- Обрадите вишекорачни ток разговора при позивању алата
- Локално извршавате позиве алата и враћате резултате моделу
- Изаберете одговарајући модел за сценарије позивања алата

---

## Предуслови

| Захтев | Детаљи |
|-------------|---------|
| **Foundry Local CLI** | Инсталиран и ваш `PATH` ([Део 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript или C# SDK инсталиран ([Део 2](part2-foundry-local-sdk.md)) |
| **Модел који подржава позивање алата** | qwen2.5-0.5b (аутоматски ће бити преузет) |

---

## Вежбе

### Вежба 1 — Разумевање тока позивања алата

Пре него што напишете код, проучите овај дијаграм секвенце:

![Дијаграм секвенце позивања алата](../../../images/tool-calling-sequence.svg)

**Кључна запажања:**

1. Алати се унапред дефинишу као објекти JSON Schema
2. Одговор модела садржи `tool_calls` уместо уобичајеног садржаја
3. Сваки позив алата има јединствени `id` који морате да наведете приликом враћања резултата
4. Модел види све претходне поруке *као и* резултате алата приликом генерисања коначног одговора
5. У једном одговору може бити више позива алата

> **Дискусија:** Зашто модел враћа позиве алата уместо да директно извршава функције? Које безбедносне предности то пружа?

---

### Вежба 2 — Дефинисање шема алата

Алати се дефинишу у стандардном формату OpenAI за позивање функција. Сваки алат захтева:

- **`type`**: Увек `"function"`
- **`function.name`**: Описно име функције (нпр. `get_weather`)
- **`function.description`**: Јасан опис — модел га користи да одлучи када да позове алат
- **`function.parameters`**: JSON Schema објекат који описује очекиване аргументе

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Најбоље праксе за описе алата:**
> - Будите прецизни: „Прибави тренутну временску прогнозу за дати град“ боље је него „Прибави временску прогнозу“
> - Јасно опишите параметре: модел чита ове описе да би унео одговарајуће вредности
> - Означите обавезне и опционалне параметре — то помаже моделу да одлучи шта треба да пита

---

### Вежба 3 — Покретање примера позивања алата

Сваки пример наводи два алата (`get_weather` и `get_population`), шаље питање које може да покрене употребу алата, локално извршава сваки затражени алат и шаље резултат назад за коначни одговор.

Примери алата враћају **симулиране податке**: временска прогноза је унапред задата, а вредности броја становника преузимају се из мале табеле. Они не контактирају метеоролошку службу нити преузимају актуелне информације. Модел такође може да одлучи да не користи алат, да врати празан одговор или да пружи нетачан коначни одговор, па упоредите његов одговор са приказаним резултатом алата. Захтев за функцију исписан као обичан текст није структурирани позив алата и примери га не извршавају.

<details>
<summary><strong>🐍 Python</strong></summary>

**Предуслови:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Покретање:**
```bash
python foundry-local-tool-calling.py
```

> **Решавање проблема:** У оперативном систему Windows, ако преусмерени излаз изазове грешку `UnicodeEncodeError`, покрените `$env:PYTHONIOENCODING = "utf-8"` у PowerShell-у пре него што покренете пример.

**Очекивани излаз:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Објашњење кода** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Предуслови:**
```bash
cd javascript
npm install
```

**Покретање:**
```bash
node foundry-local-tool-calling.mjs
```

**Очекивани излаз:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Објашњење кода** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK учитава модел и покреће локалну услугу. Пример прослеђује `model.id` као `modelId` помоћној функцији, која користи OpenAI SDK за слање порука и дефиниција алата:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

У остатку примера проверава се `assistantMessage.tool_calls`, покреће се свака затражена локална функција и резултати се шаљу назад моделу. Излаз зависи од модела и покретања; проверите коначни одговор упоређујући га са резултатом алата.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Предуслови:**
```bash
cd csharp
dotnet restore
```

**Покретање:**
```bash
dotnet run toolcall
```

**Очекивани излаз:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Објашњење кода** (`csharp/ToolCalling.cs`):

C# користи помоћну функцију `ChatTool.CreateFunctionTool` за дефинисање алата:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Вежба 4 — Ток разговора при позивању алата

Разумевање структуре порука је од кључне важности. Ево целог тока, који приказује низ `messages` у сваком кораку:

**Корак 1 — Почетни захтев:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Корак 2 — Модел одговара са tool_calls (а не садржајем):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Корак 3 — Додајете поруку асистента И резултат алата:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Корак 4 — Модел генерише коначни одговор користећи резултат алата.**

> **Важно:** Вредност `tool_call_id` у поруци алата мора да се подудара са вредношћу `id` из позива алата. Тако модел повезује резултате са захтевима.

---

### Вежба 5 — Више позива алата

Модел може да затражи више позива алата у једном одговору. Покушајте да измените корисничку поруку тако да покрене више позива:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Модел може да врати два `tool_calls` — један за `get_weather` и један за `get_population`. Пример обрађује више позива тако што пролази кроз њих у петљи, али модел може да изабере мањи број позива или да одговори директно.

> **Испробајте:** Измените корисничку поруку и поново покрените пример. Да ли модел позива оба алата?

---

### Вежба 6 — Додавање сопственог алата

Проширите један од примера новим алатом. На пример, додајте алат за `get_time` :

1. Дефинишите шему алата:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Додајте логику извршавања:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Додајте алат у низ `tools` и испробајте питање: „Колико је сати у Токију?“

> **Изазов:** Додајте алат који обавља прорачун, на пример алат `convert_temperature` који претвара температуре између Целзијуса и Фаренхајта. Испробајте га са питањем: „Претвори 100°F у Целзијусе.“

---

### Вежба 7 — Поређење локалних клијената за позивање алата

Примери за Python и JavaScript користе OpenAI SDK са локалном REST крајњом тачком услуге Foundry Local. Foundry Local SDK нуди и изворни API сесија за који није потребан HTTP клијент.

Упоредите петљу за захтеве и резултате алата у примеру са JavaScript примером у одељку [Коришћење позивања алата са Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). У оба приступа ваша апликација обрађује затражену функцију и враћа резултат моделу.

---

### Вежба 8 — Разумевање параметра tool_choice

Параметар `tool_choice` одређује како модел треба да користи алате:

| Вредност | Понашање |
|-------|-----------|
| `"auto"` | Модел одлучује да ли ће позвати алат (подразумевано) |
| `"none"` | Модел неће позвати ниједан алат, чак и ако су му понуђени |
| `"required"` | Захтева бар један позив алата (уз најбољи могући напор) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Захтева наведени алат (уз најбољи могући напор) |

Испробајте сваку опцију у примеру за Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Напомена:** Подршка се разликује од модела до модела. Опције `"required"` и именоване функције имају најбољи могући напор, па увек проверите да ли одговор садржи позиве алата пре него што их обрадите.

---

## Чести проблеми

| Проблем | Решење |
|---------|----------|
| Модел никада не позива алате | Проверите да ли модел подржава позивање алата и испробајте упит за који је потребан један од дефинисаних алата. |
| `tool_call_id` неподударање | Увек користите вредност `id` из одговора на позив алата, а не унапред задату вредност |
| Модел враћа неисправан JSON у `arguments` | Мањи модели понекад генеришу неважећи JSON. Обухватите `JSON.parse()` са try/catch |
| Модел позива непостојећи алат | Додајте подразумевани обрађивач у функцију `execute_tool` функцију |
| Бесконачна петља позивања алата | Ограничите максимални број кругова (нпр. 5) да бисте спречили неконтролисане петље |

---

## Кључне поуке

1. **Позивање алата** омогућава моделима да затраже извршавање функција уместо да нагађају одговоре
2. Модел **никада не извршава код**; ваша апликација одлучује шта ће се покренути
3. Алати се дефинишу као објекти **JSON Schema** који прате формат OpenAI за позивање функција
4. Разговор користи образац са **више корака**: корисник, затим асистент (tool_calls), затим алат (резултати), па асистентов (коначни одговор)
5. Увек проверите да ли изабрани **модел и варијанта подржавају позивање алата**.
6. За слање захтева за позивање алата користите локалну крајњу тачку компатибилну са OpenAI-јем или изворни API сесија SDK-а

---

Наставите на [Део 12: Израда веб-корисничког интерфејса за Zava Creative Writer](part12-zava-ui.md) да бисте додали предњи део заснован на прегледачу у вишеструки ток агената, са стримингом у реалном времену.

---

[← Део 10: Прилагођени модели](part10-custom-models.md) | [Део 12: Кориснички интерфејс за Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->