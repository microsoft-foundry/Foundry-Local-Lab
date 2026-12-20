![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Часть 11: вызов инструментов с локальными моделями

> **Цель:** Научитесь вызывать внешние функции из локальной модели (инструменты) чтобы получать данные в реальном времени, выполнять вычисления или взаимодействовать с API — и всё это конфиденциально, прямо на вашем устройстве.

## Что такое вызов инструментов?

Вызов инструментов (также называемый **вызовом функций**) позволяет языковой модели запрашивать выполнение определённых вами функций. Вместо того чтобы угадывать ответ, модель распознаёт, когда может пригодиться инструмент, и возвращает структурированный запрос, который должен выполнить ваш код. Приложение запускает функцию, отправляет результат обратно, а модель учитывает эту информацию в итоговом ответе.

![Процесс вызова инструментов](../../../images/tool-calling-flow.svg)

Этот подход необходим для создания агентов, которые умеют:

- **Получать актуальные данные** (погода, курсы акций, запросы к базам данных)
- **Выполнять точные вычисления** (математика, преобразование единиц измерения)
- **Выполнять действия** (отправлять электронные письма, создавать заявки, обновлять записи)
- **Получать доступ к частным системам** (внутренние API, файловые системы)

---

## Как работает вызов инструментов

Процесс вызова инструментов состоит из четырёх этапов:

| Этап | Что происходит |
|-------|-------------|
| **1. Определение инструментов** | Вы описываете доступные функции с помощью JSON Schema — указываете имя, описание и параметры |
| **2. Модель принимает решение** | Модель получает ваше сообщение и описания инструментов. Если инструмент может помочь, она возвращает `tool_calls` ответ вместо текстового ответа |
| **3. Локальное выполнение** | Ваш код разбирает вызов инструмента, запускает функцию и получает результат |
| **4. Итоговый ответ** | Вы отправляете результат работы инструмента обратно модели, которая формирует итоговый ответ |

> **Важно:** Модель никогда не выполняет код. Она лишь *запрашивает* вызов инструмента. Ваше приложение решает, выполнять ли этот запрос, — так вы сохраняете полный контроль.

---

## Какие модели поддерживают вызов инструментов?

Не все модели поддерживают вызов инструментов. В каталоге есть такие модели, как `qwen2.5-0.5b`, `qwen3-0.6b` и `phi-4-mini` заявленные как поддерживающие эту возможность. Доступность, возможности и размеры загрузки могут различаться в зависимости от варианта и меняться при обновлении каталога.

Проверьте модель, которую планируете использовать:

```bash
foundry model info qwen2.5-0.5b -o json
```

Найдите `supportsToolCalling` и проверьте выбранный вариант, прежде чем запускать пример. В этой лабораторной работе используется `qwen2.5-0.5b`; даже поддерживаемая модель может неожиданно вызвать инструмент или решить не вызывать его.

---

## Цели обучения

К концу этой лабораторной работы вы сможете:

- Объяснить принцип вызова инструментов и его значение для ИИ-агентов
- Определять схемы инструментов в формате вызова функций OpenAI
- Обрабатывать многоэтапный процесс вызова инструментов
- Выполнять вызовы инструментов локально и возвращать результаты модели
- Выбирать подходящую модель для сценариев с вызовом инструментов

---

## Предварительные требования

| Требование | Подробности |
|-------------|---------|
| **Интерфейс командной строки Foundry Local** | Установлен и доступен в `PATH` ([Части 1](part1-getting-started.md)) |
| **SDK Foundry Local** | Python, JavaScript или C# SDK установлен ([Часть 2](part2-foundry-local-sdk.md)) |
| **Модель с поддержкой вызова инструментов** | qwen2.5-0.5b (будет загружена автоматически) |

---

## Упражнения

### Упражнение 1 — изучение процесса вызова инструментов

Прежде чем писать код, изучите эту диаграмму последовательности:

![Диаграмма последовательности вызова инструментов](../../../images/tool-calling-sequence.svg)

**Основные наблюдения:**

1. Вы заранее определяете инструменты в виде объектов JSON Schema
2. Ответ модели содержит `tool_calls` вместо обычного содержимого
3. Каждый вызов инструмента имеет уникальный `id` на который нужно ссылаться при возврате результатов
4. Модель видит все предыдущие сообщения *а также* результаты работы инструментов при формировании итогового ответа
5. В одном ответе может быть несколько вызовов инструментов

> **Обсуждение:** Почему модель возвращает вызовы инструментов, а не выполняет функции напрямую? Какие преимущества это даёт с точки зрения безопасности?

---

### Упражнение 2 — определение схем инструментов

Инструменты определяются в стандартном формате вызова функций OpenAI. Для каждого инструмента нужны:

- **`type`**: Всегда `"function"`
- **`function.name`**: Понятное имя функции (например, `get_weather`)
- **`function.description`**: Чёткое описание — модель использует его, чтобы решить, когда вызывать инструмент
- **`function.parameters`**: Объект JSON Schema с описанием ожидаемых аргументов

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

> **Рекомендации по описанию инструментов:**
> - Будьте конкретны: «Получить текущую погоду в указанном городе» лучше, чем «Получить погоду»
> - Чётко описывайте параметры: модель читает эти описания, чтобы подставить правильные значения
> - Указывайте, какие параметры обязательны, а какие необязательны: это помогает модели понять, о чём спросить

---

### Упражнение 3 — запуск примеров вызова инструментов

В каждом примере на выбранном языке определены два инструмента (`get_weather` и `get_population`), отправляется вопрос, который может привести к вызову инструмента, локально выполняются запрошенные действия, а результат отправляется обратно для получения итогового ответа.

Инструменты в примере возвращают **имитационные данные**: погода задана в коде, а данные о населении берутся из небольшой таблицы. Эти инструменты не обращаются к погодному сервису и не получают актуальную информацию. Модель также может не использовать инструмент, вернуть пустой ответ или дать неточный итоговый ответ, поэтому сравните его с отображённым результатом работы инструмента. Запрос функции, выведенный как обычный текст, не является структурированным вызовом инструмента, и примеры его не выполняют.

<details>
<summary><strong>🐍 Python</strong></summary>

**Предварительные требования:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Запуск:**
```bash
python foundry-local-tool-calling.py
```

> **Устранение неполадок:** В Windows, если при перенаправлении вывода возникает ошибка `UnicodeEncodeError`, выполните команду `$env:PYTHONIOENCODING = "utf-8"` в PowerShell перед запуском примера.

**Ожидаемый вывод:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Разбор кода** (`python/foundry-local-tool-calling.py`):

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

**Предварительные требования:**
```bash
cd javascript
npm install
```

**Запуск:**
```bash
node foundry-local-tool-calling.mjs
```

**Ожидаемый вывод:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Разбор кода** (`javascript/foundry-local-tool-calling.mjs`):

SDK Foundry Local загружает модель и запускает локальную службу. В примере передаётся `model.id` как `modelId` вспомогательной функции, которая использует OpenAI SDK для отправки сообщений и определений инструментов:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Остальная часть примера проверяет `assistantMessage.tool_calls`, запускает каждую запрошенную локальную функцию и отправляет результаты обратно модели. Вывод зависит от модели и запуска; сравните итоговый ответ с результатом работы инструмента.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Предварительные требования:**
```bash
cd csharp
dotnet restore
```

**Запуск:**
```bash
dotnet run toolcall
```

**Ожидаемый вывод:**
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

**Разбор кода** (`csharp/ToolCalling.cs`):

C# использует вспомогательную функцию `ChatTool.CreateFunctionTool` для определения инструментов:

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

### Упражнение 4 — процесс диалога с вызовом инструментов

Крайне важно понимать структуру сообщений. Вот полный процесс с отображением `messages` массива на каждом этапе:

**Этап 1 — исходный запрос:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Этап 2 — модель отвечает с помощью tool_calls (а не содержимого):**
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

**Этап 3 — вы добавляете сообщение assistant И результат работы инструмента:**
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

**Этап 4 — модель формирует итоговый ответ с учётом результата инструмента.**

> **Важно:** Значение `tool_call_id` в сообщении инструмента должно совпадать со значением `id` из вызова инструмента. Так модель связывает результаты с запросами.

---

### Упражнение 5 — несколько вызовов инструментов

Модель может запросить несколько вызовов инструментов в одном ответе. Попробуйте изменить сообщение пользователя так, чтобы вызвать несколько инструментов:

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

Модель может вернуть два `tool_calls` — один для `get_weather` и один для `get_population`. Пример обрабатывает несколько вызовов в цикле, но модель может выбрать меньше вызовов или ответить напрямую.

> **Попробуйте:** Измените сообщение пользователя и запустите пример ещё раз. Вызывает ли модель оба инструмента?

---

### Упражнение 6 — добавление собственного инструмента

Добавьте новый инструмент в один из примеров. Например, добавьте инструмент `get_time` :

1. Определите схему инструмента:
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

2. Добавьте логику выполнения:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Добавьте инструмент в массив `tools` и проверьте его запросом: «Сколько сейчас времени в Токио?»

> **Задание:** Добавьте инструмент для выполнения вычислений, например инструмент `convert_temperature` для преобразования градусов Цельсия в градусы Фаренгейта и обратно. Проверьте его запросом: «Переведи 100°F в градусы Цельсия».

---

### Упражнение 7 — сравнение локальных клиентов для вызова инструментов

В примерах на Python и JavaScript используется OpenAI SDK с локальной REST-конечной точкой Foundry Local. SDK Foundry Local также предлагает собственный API сеансов, для которого не требуется HTTP-клиент.

Сравните цикл отправки запроса и результата инструмента в примере с примером на JavaScript в разделе [Использование вызова инструментов с Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). В обоих подходах приложение обрабатывает запрошенную функцию и возвращает её результат модели.

---

### Упражнение 8 — понимание tool_choice

Параметр `tool_choice` задаёт, как модель должна использовать инструменты:

| Значение | Поведение |
|-------|-----------|
| `"auto"` | Модель сама решает, вызывать ли инструмент (по умолчанию) |
| `"none"` | Модель не будет вызывать инструменты, даже если они предоставлены |
| `"required"` | Запросить как минимум один вызов инструмента (по возможности) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Запросить вызов указанного инструмента (по возможности) |

Попробуйте каждый вариант в примере на Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Примечание:** Поддержка зависит от модели. Варианты `"required"` и вызова функции по имени являются лишь рекомендательными, поэтому всегда проверяйте ответ на наличие вызовов инструментов, прежде чем обрабатывать его.

---

## Распространённые проблемы

| Проблема | Решение |
|---------|----------|
| Модель никогда не вызывает инструменты | Проверьте, поддерживает ли модель вызов инструментов, и попробуйте запрос, для которого необходим один из определённых инструментов. |
| `tool_call_id` несоответствие | Всегда используйте значение `id` из ответа с вызовом инструмента, а не жёстко заданное значение |
| Модель возвращает некорректный JSON в `arguments` | Небольшие модели иногда генерируют некорректный JSON. Оберните `JSON.parse()` в блок try/catch |
| Модель вызывает несуществующий инструмент | Добавьте обработчик по умолчанию в функцию `execute_tool` функции |
| Бесконечный цикл вызовов инструментов | Установите максимальное число циклов (например, 5) чтобы предотвратить бесконечные циклы |

---

## Главные выводы

1. **Вызов инструментов** позволяет моделям запрашивать выполнение функций вместо того, чтобы угадывать ответы
2. Модель **никогда не выполняет код**; приложение решает, что запускать
3. Инструменты определяются как объекты **JSON Schema** в формате вызова функций OpenAI
4. В диалоге используется **многоэтапный шаблон**: сначала user, затем assistant (tool_calls), затем tool (результаты), затем assistant (итоговый ответ)
5. Всегда проверяйте, что выбранные вами **модель и её вариант поддерживают вызов инструментов**.
6. Для отправки запросов с вызовом инструментов используйте локальную конечную точку, совместимую с OpenAI, или собственный API сеансов SDK

---

Перейдите к [части 12: создание веб-интерфейса для Zava Creative Writer](part12-zava-ui.md) и добавьте браузерный интерфейс с потоковой передачей данных в реальном времени для многоагентного конвейера.

---

[← Часть 10: пользовательские модели](part10-custom-models.md) | [Часть 12: интерфейс Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->