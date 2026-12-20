![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Част 12: Създаване на уеб интерфейс за Zava Creative Writer

> **Цел:** Добавете уеб интерфейс в браузъра към Zava Creative Writer, за да можете да наблюдавате изпълнението на многоагентния конвейер в реално време, с индикатори за състоянието на агентите и поточно предаване на текста на статията, като всичко се обслужва от един локален уеб сървър.

В [част 7](part7-zava-creative-writer.md) разгледахте Zava Creative Writer като **CLI приложение** (JavaScript, C#) и като **API без графичен интерфейс** (Python). В това упражнение ще свържете общ **HTML/CSS/JavaScript** интерфейс към всеки бекенд, така че потребителите да могат да работят с конвейера през браузър, а не през терминал.

---

## Какво ще научите

| Цел | Описание |
|-----------|-------------|
| Обслужване на статични файлове от бекенд | Монтиране на директория с HTML/CSS/и JS до маршрута на API |
| Обработка на поточно предаван NDJSON в браузъра | Използване на Fetch API с `ReadableStream` за четене на JSON, разделен с нови редове |
| Поточно предавани съобщения | Сравнение на съобщенията за напредъка и известните различия между бекендите |
| Постепенно обновяване на потребителския интерфейс | Обновяване на индикаторите за състоянието на агентите и поточно предаване на текста на статията токен по токен |
| Добавяне на HTTP слой към CLI приложение | Обвиване на съществуващата логика на оркестратора в сървър в стил Express (JS) или минимален API на ASP.NET Core (C#) |

---

## Архитектура

Потребителският интерфейс представлява един набор от статични файлове (`index.html`, `style.css`, `app.js`) които се споделят от трите бекенда. Всеки бекенд предоставя едни и същи два маршрута:

![Архитектура на потребителския интерфейс на Zava — общ интерфейс с три бекенда](../../../images/part12-architecture.svg)

| Маршрут | Метод | Предназначение |
|-------|--------|---------|
| `/` | GET | Обслужва статичния потребителски интерфейс |
| `/api/article` | POST | Изпълнява многоагентния конвейер и предава поточно съобщенията за напредъка |

Интерфейсът изпраща JSON тяло на заявката и чете отговора като JSON, разделен с нови редове (NDJSON). Той обработва редовете с обекти, съдържащи поле `type` за обновяване на съответния панел, и игнорира останалите JSON редове:

Тялото на заявката съдържа `research`, `products`, и `assignment` низови полета. Въпреки че бекендите задават типа на медията на отговора като `text/event-stream`, те не използват форматиране от типа Server-Sent Events (`data:` редове и разделители с празен ред).

Бекендът на Python изпраща всяко съобщение за напредъка и крайния масив с оценки на отделен JSON ред. Не е проверено дали трите бекенда се държат идентично.

| Тип съобщение | Значение |
|-------------|---------|
| `message` | Актуализация на състоянието (напр. „Стартиране на задачата на агента изследовател...“) |
| `researcher` | Резултатите от проучването са готови |
| `marketing` | Резултатите от търсенето на продукти са готови |
| `writer` | Писателят е започнал или приключил (съдържа `{ start: true }` или `{ complete: true }`) |
| `partial` | Един поточно предаван токен от Писателя (съдържа `{ text: "..." }`) |
| `editor` | Оценката на Редактора е готова |
| `error` | Нещо се обърка |

![Маршрутизиране на типовете съобщения в браузъра](../../../images/part12-message-types.svg)

![Последователност на поточното предаване — комуникация между браузъра и бекенда](../../../images/part12-streaming-sequence.svg)

---

## Предварителни изисквания

- Завършете [част 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Поддържана платформа за Foundry Local: Windows 11, версия 24H2 (компилация 26100) или по-нова, или macOS/Linux на поддържана архитектура. Вижте [справочника за Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) за подробности относно платформите.
- Средата за изпълнение на бекенда, който планирате да използвате: **Python 3.11–3.14**, **Node.js 22 или по-нова версия**, или **.SDK за .NET 10**.
- Достъп до интернет и достатъчно дисково пространство за първото изпълнение. Всеки бекенд използва SDK, за да изтегли `phi-3.5-mini` ако все още не е кеширан; не е необходимо да инсталирате CLI на Foundry Local или предварително да изтеглите модела.
- Съвременен уеб браузър (Chrome, Edge, Firefox или Safari)

---

## Общият потребителски интерфейс

Преди да променяте кода на който и да е бекенд, отделете малко време да разгледате интерфейса, който ще използват и трите езикови варианта. Файловете се намират в `zava-creative-writer-local/ui/`:

| Файл | Предназначение |
|------|---------|
| `index.html` | Оформление на страницата: формуляр за въвеждане, индикатори за състоянието на агентите, област за извеждане на статията и сгъваеми панели с подробности |
| `style.css` | Минималистичен стил с цветови състояния за индикаторите (изчакване, изпълнява се, готово, грешка) |
| `app.js` | Извикване на Fetch, `ReadableStream` читател на редове и логика за обновяване на DOM |

> **Съвет:** Отворете `index.html` директно в браузъра, за да прегледате оформлението. Все още нищо няма да работи, защото няма бекенд, но ще можете да видите структурата.

### Как работи читателят на потока

Следният откъс от `app.js` чете тялото на отговора на части и разделя съдържанието при новите редове:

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

Всяко анализирано съобщение се изпраща към `handleMessage()`, който обновява съответния елемент на DOM въз основа на `msg.type`. Прочетете цялата функция в `app.js` за да видите как тя обработва останалата част от буфера след края на потока.

---

## Упражнения

### Упражнение 1: Стартиране на бекенда на Python с интерфейса

Вариантът на Python (FastAPI) вече разполага с крайна точка за поточно предаване на API. Единствената промяна е монтирането на папката `ui/` като статични файлове.

**1.1** Отидете в директорията на Python API и инсталирайте зависимостите:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Стартирайте сървъра:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Отворете в браузъра си `http://localhost:8000`. Ще видите интерфейса на Zava Creative Writer с три текстови полета и бутон „Generate Article“.

**1.4** Щракнете върху **Generate Article** със стойностите по подразбиране. Наблюдавайте промените в състоянието на агентите и текста на статията в панела за изход. Ако редакторът поиска редакция, писателят и редакторът ще се изпълнят отново.

Ако редакторът върне невалиден JSON или неразпознато решение, бекендът изпраща грешка, вместо да приема, че статията е одобрена.

> **Отстраняване на проблеми:** Ако страницата показва JSON отговор вместо интерфейса, уверете се, че използвате обновения `main.py` който монтира статичните файлове. Крайната точка `/api/article` продължава да работи по първоначалния си път; монтирането на статичните файлове обслужва интерфейса при всички останали маршрути.

**Как работи:** Обновеният `main.py` добавя един ред в долната част:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Така всеки файл от `zava-creative-writer-local/ui/` се обслужва като статичен ресурс, като `index.html` е документът по подразбиране. Маршрутът `/api/article` POST е регистриран преди монтирането на статичните файлове и затова има приоритет.

---

### Упражнение 2: Добавяне на уеб сървър към варианта на JavaScript

Вариантът на JavaScript в момента е CLI приложение (`main.mjs`). Нов файл, `server.mjs`, обгръща същите модули на агентите в HTTP сървър и обслужва общия интерфейс.

**2.1** Отидете в директорията на JavaScript и инсталирайте зависимостите:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Стартирайте уеб сървъра:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Трябва да видите:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Отворете `http://localhost:3000` в браузъра си и щракнете върху **Generate Article**. Бекендът на JavaScript обслужва същия интерфейс; сравнете съобщенията за състоянието му с тези на бекенда на Python.

**Разгледайте кода:** Отворете `server.mjs` и обърнете внимание на основните подходи:

- **Обслужване на статични файлове** използва вградените в Node.js `http`, `fs`, както и `path` модули, без да е необходима външна рамка.
- **Защита от обход на пътища** нормализира заявения път и проверява дали той остава в рамките на директорията `ui/` .
- **Поточно предаване на NDJSON** използва помощна функция `sendLine()` която сериализира всеки обект, премахва вътрешните нови редове и добавя нов ред в края.
- **Оркестриране на агентите** използва повторно съществуващите модули `researcher.mjs`, `product.mjs`, `writer.mjs`, и `editor.mjs` без промени.

<details>
<summary>Основен откъс от server.mjs</summary>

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

### Упражнение 3: Добавяне на минимален API към варианта на C# вариант

Вариантът на C# в момента е конзолно приложение. Нов проект, `csharp-web`, използва минималните API на ASP.NET Core, за да предостави същия конвейер като уеб услуга.

**3.1** Отидете в уеб проекта на C# и възстановете пакетите:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Стартирайте уеб сървъра:

```bash
dotnet run
```

```powershell
dotnet run
```

Трябва да видите:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Отворете `http://localhost:5000` в браузъра си и щракнете върху **Generate Article**.

**Разгледайте кода:** Отворете `Program.cs` в директорията `csharp-web` и обърнете внимание на следното:

- Файлът на проекта използва `Microsoft.NET.Sdk.Web` вместо `Microsoft.NET.Sdk`, което добавя поддръжка за ASP.NET Core.
- Статичните файлове се обслужват чрез `UseDefaultFiles` и `UseStaticFiles` насочени към общата директория `ui/` .
- Крайната точка `/api/article` записва редове NDJSON директно в `HttpContext.Response` и изпълнява flush след всеки ред за поточно предаване в реално време.
- Цялата логика на агентите (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) е същата като във версията за конзола.

<details>
<summary>Основен откъс от csharp-web/Program.cs</summary>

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

### Упражнение 4: Разглеждане на индикаторите за състоянието на агентите

След като разгледахте интерфейса, вижте как той обновява индикаторите за състоянието. Реалният напредък зависи от това дали бекендът, моделът и потокът се изпълняват успешно.

**4.1** Отворете `zava-creative-writer-local/ui/app.js` в редактора си.

**4.2** Намерете функцията `handleMessage()` . Обърнете внимание как тя преобразува типовете съобщения в обновявания на DOM:

| Тип съобщение | Действие в интерфейса |
|-------------|-----------|
| `message` съдържащо „researcher“ | Задава състоянието на индикатора на Изследователя на „Изпълнява се“ |
| `researcher` | Задава състоянието на индикатора на Изследователя на „Готово“ и попълва панела с резултатите от проучването |
| `marketing` | Задава състоянието на индикатора за търсене на продукти на „Готово“ и попълва панела с подходящите продукти |
| `writer` с `data.start` | Задава състоянието на индикатора на Писателя на „Изпълнява се“ и изчиства изхода на статията |
| `partial` | Добавя текста на токена към изхода на статията |
| `writer` с `data.complete` | Задава състоянието на индикатора на Писателя на „Готово“ |
| `editor` | Задава състоянието на индикатора на Редактора на „Готово“ и попълва панела с обратната връзка от Редактора |

**4.3** Отворете сгъваемите панели „Резултати от проучването“, „Подходящи продукти“ и „Обратна връзка от редактора“ под статията, за да проверите необработения JSON, генериран от всеки агент.

---

### Упражнение 5: Персонализиране на интерфейса (Предизвикателство)

Опитайте едно или повече от следните подобрения:

**5.1 Добавяне на брояч на думите.** След като Писателят приключи, покажете броя на думите в статията под панела за изход. Можете да го изчислите в `handleMessage` когато `type === "writer"` и `data.complete` е истина:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Добавяне на индикатор за повторен опит.** Когато Редакторът поиска редакция, конвейерът се изпълнява отново. Показвайте банер „Редакция 1“ или „Редакция 2“ в панела за състоянието. Следете за тип `message` съдържащ „Revision“ и обновете нов DOM елемент.

**5.3 Тъмен режим.** Добавете бутон за превключване и клас `.dark` към `<body>`. Задайте различни цветове за фона, текста и панелите в `style.css` със селектор `body.dark` .

---

## Обобщение

| Какво направихте | Как |
|-------------|-----|
| Обслужихте интерфейса от бекенда на Python | Монтирахте папката `ui/` с `StaticFiles` в FastAPI |
| Добавихте HTTP сървър към варианта на JavaScript | Създадохте `server.mjs` с помощта на вградения модул на Node.js `http` module |
| Добавен е уеб API към C# варианта | Създаден е нов `csharp-web` проект с минимални API на ASP.NET Core |
| Поточно NDJSON се обработва в браузъра | Използван е `fetch()` с `ReadableStream` и анализ на JSON ред по ред |
| Потребителският интерфейс се актуализира в реално време | Типовете съобщения се свързват с актуализации на DOM елементи (значки, текст, свиваеми панели) |

---

## Основни изводи

1. Един **споделен статичен интерфейс** може да работи с всеки бекенд, който използва същия протокол за поточно предаване, което подчертава стойността на модела за API, съвместим с OpenAI.
2. **JSON с разделители нов ред (NDJSON)** е прост формат за поточно предаване, който се поддържа нативно от браузърния `ReadableStream` API.
3. Вариантът на **Python** изискваше най-малко промени, тъй като вече имаше крайна точка на FastAPI; вариантите на JavaScript и C# изискваха тънък HTTP обвиващ слой.
4. Запазването на интерфейса като **обикновен HTML/CSS/JS** премахва необходимостта от инструменти за изграждане, зависимости от рамки и допълнителна сложност за участниците в работилницата.
5. Същите модули на агента (Изследовател, Продуктов специалист, Автор, Редактор) се използват повторно без промени; променя се само транспортният слой.

---

## Допълнителни материали

| Ресурс | Връзка |
|----------|------|
| MDN: Използване на потоци за четене | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Статични файлове във FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Статични файлове в ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Спецификация на NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Продължете към [Част 13: Работилницата е завършена](part13-workshop-complete.md) за обобщение на всичко, което сте създали по време на тази работилница.

---

[← Част 11: Извикване на инструменти](part11-tool-calling.md) | [Част 13: Работилницата е завършена →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Отказ от отговорност**:
Този документ е преведен с помощта на AI преводачески услуга [Co-op Translator](https://github.com/Azure/co-op-translator). Въпреки че се стремим към точност, моля имайте предвид, че автоматизираните преводи могат да съдържат грешки или неточности. Оригиналният документ на неговия роден език трябва да се счита за авторитетен източник. За критична информация се препоръчва професионален човешки превод. Ние не носим отговорност за каквито и да е недоразумения или неправилни тълкувания, произтичащи от използването на този превод.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->