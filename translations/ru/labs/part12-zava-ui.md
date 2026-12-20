![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Часть 12. Создание веб-интерфейса для Zava Creative Writer

> **Цель:** Добавить браузерный интерфейс для Zava Creative Writer, чтобы наблюдать за работой конвейера из нескольких агентов в реальном времени: видеть статусы агентов и потоковый текст статьи. Всё это обслуживается одним локальным веб-сервером.

В [части 7](part7-zava-creative-writer.md) вы изучили Zava Creative Writer как **приложение CLI** (JavaScript, C##) и как **API без пользовательского интерфейса** (Python). В этой лабораторной работе вы подключите общий **интерфейс на чистом HTML/CSS/и JavaScript** к каждой серверной части, чтобы пользователи могли взаимодействовать с конвейером через браузер, а не терминал.

---

## Чему вы научитесь

| Задача | Описание |
|-----------|-------------|
| Обслуживание статических файлов серверной частью | Подключить каталог HTML/CSS/и JS рядом с маршрутом API |
| Обработка потокового NDJSON в браузере | Использование Fetch API с `ReadableStream` для чтения JSON, разделённого символами новой строки |
| Потоковые сообщения | Сравнение сообщений о ходе выполнения и известных различий серверных частей |
| Постепенное обновление интерфейса | Обновление значков статуса агентов и потоковое отображение текста статьи по токенам |
| Добавление HTTP-слоя в приложение CLI | Обёртывание существующей логики оркестратора в сервер в стиле Express (JS) или минимальный API ASP.NET Core (C##) |

---

## Архитектура

Интерфейс — это один набор статических файлов (`index.html`, `style.css`, `app.js`) общий для всех трёх серверных частей. Каждая серверная часть предоставляет два одинаковых маршрута:

![Архитектура интерфейса Zava — общий интерфейс для трёх серверных частей](../../../images/part12-architecture.svg)

| Маршрут | Метод | Назначение |
|-------|--------|---------|
| `/` | GET | Обслуживает статический интерфейс |
| `/api/article` | POST | Запускает конвейер из нескольких агентов и передаёт поток сообщений о ходе выполнения |

Интерфейс отправляет тело JSON-запроса и читает ответ как JSON, разделённый символами новой строки (NDJSON). Он обрабатывает строки с объектами, содержащими поле `type` , чтобы обновить соответствующую панель, и игнорирует остальные строки JSON:

Тело запроса содержит поля `research`, `products`и `assignment` . Хотя серверные части задают тип содержимого ответа как `text/event-stream`, они не используют форматирование событий Server-Sent Events (`data:` строки и разделители в виде пустых строк).

Серверная часть Python выводит каждое сообщение о ходе выполнения и итоговый массив оценок в отдельной строке JSON. Не проверено, что все три серверные части ведут себя одинаково.

| Тип сообщения | Значение |
|-------------|---------|
| `message` | Обновление статуса (например, «Запуск задачи агента-исследователя...») |
| `researcher` | Результаты исследования готовы |
| `marketing` | Результаты поиска продуктов готовы |
| `writer` | Автор начал работу или завершил её (содержит `{ start: true }` или `{ complete: true }`) |
| `partial` | Один потоковый токен от автора (содержит `{ text: "..." }`) |
| `editor` | Вердикт редактора готов |
| `error` | Что-то пошло не так |

![Маршрутизация типов сообщений в браузере](../../../images/part12-message-types.svg)

![Последовательность потоковой передачи — взаимодействие браузера с серверной частью](../../../images/part12-streaming-sequence.svg)

---

## Предварительные требования

- Пройдите [часть 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Поддерживаемая платформа Foundry Local: Windows 11, версия 24H2 (сборка 26100) или более поздняя либо macOS/Linux на поддерживаемой архитектуре. Подробности о платформах см. в [справочнике SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- Среда выполнения для серверной части, которую вы планируете запустить: **Python 3.11–3.14**, **Node.js 22 или более поздней версии**, или **.SDK .NET 10**.
- Доступ к Интернету и достаточно свободного места на диске для первого запуска. Каждая серверная часть использует SDK для загрузки `phi-3.5-mini` , если модель ещё не сохранена в кэше; устанавливать Foundry Local CLI или заранее загружать модель не нужно.
- Современный веб-браузер (Chrome, Edge, Firefox или Safari)

---

## Общий интерфейс

Прежде чем вносить изменения в код серверных частей, изучите интерфейс, который будут использовать все три языковые версии. Файлы находятся в `zava-creative-writer-local/ui/`:

| Файл | Назначение |
|------|---------|
| `index.html` | Макет страницы: форма ввода, значки статуса агентов, область вывода статьи и сворачиваемые панели с подробностями |
| `style.css` | Минимальное оформление и цвета значков статуса (ожидание, выполнение, готово, ошибка) |
| `app.js` | Вызов Fetch, `ReadableStream` чтение строк и логика обновления DOM |

> **Совет:** Откройте `index.html` прямо в браузере, чтобы посмотреть макет. Пока ничего не будет работать, потому что серверной части нет, но вы сможете увидеть структуру.

### Как работает средство чтения потока

Следующий фрагмент из файла `app.js` читает тело ответа фрагмент за фрагментом и разделяет его по символам новой строки:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Каждое обработанное сообщение передаётся в `handleMessage()`, которая обновляет соответствующий элемент DOM на основе `msg.type`. Изучите функцию целиком в файле `app.js` , чтобы понять, как после завершения потока она обрабатывает оставшийся буфер.

---

## Упражнения

### Упражнение 1. Запуск серверной части Python с интерфейсом

Вариант на Python с (FastAPI) уже содержит конечную точку потокового API. Нужно лишь подключить папку `ui/` как папку статических файлов.

**1.1** Перейдите в каталог API Python и установите зависимости:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Запустите сервер:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Откройте в браузере адрес `http://localhost:8000`. Вы увидите интерфейс Zava Creative Writer с тремя текстовыми полями и кнопкой «Создать статью».

**1.4** Нажмите **«Создать статью»** с параметрами по умолчанию. Следите за изменениями статусов агентов и появлением текста статьи в панели вывода. Если редактор запросит исправления, автор и редактор запустятся снова.

Если редактор вернёт недопустимый JSON или неизвестное решение, серверная часть отправит ошибку, а не будет считать статью одобренной.

> **Устранение неполадок:** Если вместо интерфейса на странице отображается ответ JSON, убедитесь, что запущена обновлённая версия `main.py` , которая подключает статические файлы. Конечная точка `/api/article` по-прежнему доступна по исходному пути; подключение статических файлов обслуживает интерфейс по всем остальным маршрутам.

**Как это работает:** Обновлённый файл `main.py` добавляет в конец одну строку:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Это позволяет обслуживать все файлы из `zava-creative-writer-local/ui/` как статические ресурсы, используя `index.html` в качестве документа по умолчанию. Маршрут `/api/article` POST регистрируется перед подключением статических файлов, поэтому он имеет приоритет.

---

### Упражнение 2. Добавление веб-сервера в вариант на JavaScript

Вариант на JavaScript сейчас представляет собой приложение CLI (`main.mjs`). Новый файл `server.mjs`помещает те же модули агентов за HTTP-сервер и обслуживает общий интерфейс.

**2.1** Перейдите в каталог JavaScript и установите зависимости:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Запустите веб-сервер:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Должно появиться сообщение:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Откройте `http://localhost:3000` в браузере и нажмите **«Создать статью»**. Серверная часть JavaScript обслуживает тот же интерфейс; сравните её сообщения о статусе с сообщениями серверной части Python.

**Изучите код:** Откройте `server.mjs` и обратите внимание на основные приёмы:

- **Обслуживание статических файлов** использует встроенные средства Node.js `http`, `fs`и `path` модули, не требуя внешней платформы.
- **Защита от обхода путей** нормализует запрошенный путь и проверяет, что он остаётся внутри каталога `ui/` .
- **Потоковая передача NDJSON** использует вспомогательную функцию `sendLine()` , которая сериализует каждый объект, удаляет внутренние символы новой строки и добавляет завершающий символ новой строки.
- **Оркестрация агентов** повторно использует существующие модули `researcher.mjs`, `product.mjs`, `writer.mjs`, и `editor.mjs` без изменений.

<details>
<summary>Основной фрагмент из server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Упражнение 3. Добавление минимального API в вариант на C## Вариант

Вариант на C## сейчас представляет собой консольное приложение. Новый проект `csharp-web`использует минимальные API ASP.NET Core, чтобы предоставить тот же конвейер в виде веб-службы.

**3.1** Перейдите в веб-проект на C## и восстановите пакеты:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Запустите веб-сервер:

```bash
dotnet run
```

```powershell
dotnet run
```

Должно появиться сообщение:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Откройте `http://localhost:5000` в браузере и нажмите **«Создать статью».**.

**Изучите код:** Откройте `Program.cs` в каталоге `csharp-web` и обратите внимание на следующее:

- В файле проекта используется `Microsoft.NET.Sdk.Web` вместо `Microsoft.NET.Sdk`, что добавляет поддержку ASP.NET Core.
- Статические файлы обслуживаются через `UseDefaultFiles` и `UseStaticFiles` направлены на общий каталог `ui/` .
- Конечная точка `/api/article` записывает строки NDJSON непосредственно в `HttpContext.Response` и выполняет сброс буфера после каждой строки для потоковой передачи в реальном времени.
- Вся логика агентов (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) та же, что и в консольной версии.

<details>
<summary>Основной фрагмент из csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Упражнение 4. Изучение значков статуса агентов

Изучив интерфейс, посмотрите, как он обновляет значки статуса. Фактический ход выполнения зависит от успешной работы серверной части, модели и потока.

**4.1** Откройте `zava-creative-writer-local/ui/app.js` в редакторе.

**4.2** Найдите функцию `handleMessage()` . Обратите внимание, как в ней сопоставляются типы сообщений и обновления DOM:

| Тип сообщения | Действие в интерфейсе |
|-------------|-----------|
| `message` содержащий «researcher» | Устанавливает статус агента-исследователя на «Выполняется» |
| `researcher` | Устанавливает статус агента-исследователя на «Готово» и заполняет панель результатов исследования |
| `marketing` | Устанавливает статус поиска продуктов на «Готово» и заполняет панель найденных продуктов |
| `writer` с `data.start` | Устанавливает статус автора на «Выполняется» и очищает область вывода статьи |
| `partial` | Добавляет текст токена в область вывода статьи |
| `writer` с `data.complete` | Устанавливает статус автора на «Готово» |
| `editor` | Устанавливает статус редактора на «Готово» и заполняет панель отзывов редактора |

**4.3** Откройте расположенные под статьёй сворачиваемые панели «Результаты исследования», «Найденные продукты» и «Отзывы редактора», чтобы просмотреть необработанный JSON, созданный каждым агентом.

---

### Упражнение 5. Настройка интерфейса (Дополнительное задание)

Попробуйте реализовать одно или несколько улучшений:

**5.1 Добавьте подсчёт слов.** После завершения работы автора отобразите под панелью вывода количество слов в статье. Его можно вычислить в `handleMessage` при условии, что `type === "writer"` и `data.complete` равно true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Добавьте индикатор повторной попытки.** Когда редактор запрашивает исправление, конвейер запускается снова. Отобразите на панели статуса баннер «Исправление 1» или «Исправление 2». Отслеживайте тип `message` со словом «Revision» и обновляйте новый элемент DOM.

**5.3 Тёмная тема.** Добавьте кнопку-переключатель и класс `.dark` для элемента `<body>`. Переопределите цвета фона, текста и панелей в `style.css` с помощью селектора `body.dark` .

---

## Итоги

| Что вы сделали | Как |
|-------------|-----|
| Обслужили интерфейс через серверную часть Python | Подключили папку `ui/` с помощью `StaticFiles` в FastAPI |
| Добавили HTTP-сервер в вариант на JavaScript | Создали `server.mjs` с помощью встроенного модуля `http` Node.js |
| Добавлен веб-API для C# варианта | Создан новый `csharp-web` проект с минимальными API ASP.NET Core |
| Потоковый NDJSON использовался в браузере | Использовали `fetch()` с `ReadableStream` и построчным разбором JSON |
| Интерфейс обновлялся в реальном времени | Типы сообщений сопоставлялись с обновлениями DOM (значками, текстом и сворачиваемыми панелями) |

---

## Основные выводы

1. Общий **статический фронтенд** может работать с любым бэкендом, использующим тот же потоковый протокол, что подтверждает ценность подхода с API, совместимым с OpenAI.
2. **JSON с разделителями-символами новой строки (NDJSON)** — это простой потоковый формат, который нативно поддерживается браузерным `ReadableStream` API.
3. Вариант **Python** потребовал меньше всего изменений, поскольку у него уже был эндпоинт FastAPI; для вариантов JavaScript и C# потребовалась тонкая HTTP-обёртка.
4. Сохранение интерфейса в виде **обычного HTML/CSS/JS** позволяет избежать инструментов сборки, зависимостей от фреймворков и лишней сложности для участников практикума.
5. Те же модули агентов (Исследователь, специалист по продукту, автор, редактор) используются без изменений; меняется только транспортный уровень.

---

## Дополнительные материалы

| Ресурс | Ссылка |
|----------|------|
| MDN: Работа с потоками для чтения | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Статические файлы FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Статические файлы ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Спецификация NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Перейдите к [Часть 13: Завершение практикума](part13-workshop-complete.md) , чтобы ознакомиться с обзором всего, что вы создали в ходе этого практикума.

---

[← Часть 11: Вызов инструментов](part11-tool-calling.md) | [Часть 13: Завершение практикума →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от ответственности**:
Этот документ был переведен с использованием сервиса машинного перевода [Co-op Translator](https://github.com/Azure/co-op-translator). Несмотря на наши усилия по обеспечению точности, имейте в виду, что автоматический перевод может содержать ошибки или неточности. Оригинальный документ на его исходном языке следует считать авторитетным источником. Для получения критически важной информации рекомендуется обратиться к профессиональному человеческому переводу. Мы не несем ответственности за любые недоразумения или неправильные толкования, возникшие в результате использования этого перевода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->