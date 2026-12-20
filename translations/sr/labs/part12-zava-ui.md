![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Део 12: Израда веб корисничког интерфејса за Zava Creative Writer

> **Циљ:** Додајте веб интерфејс заснован на прегледачу за Zava Creative Writer како бисте могли да пратите извршавање вишечланог агентског процеса у реалном времену, уз значке статуса агената уживо и текст чланка који се постепено приказује, а све то се испоручује са једног локалног веб сервера.

У [Делу 7](part7-zava-creative-writer.md) истражили сте Zava Creative Writer као **CLI апликацију** (JavaScript, C#) и као **API без корисничког интерфејса** (Python). У овој вежби повезаћете заједнички предњи део направљен помоћу **vanilla HTML/CSS/JavaScript** са сваким позадинским системом како би корисници могли да комуницирају са процесом у прегледачу уместо преко терминала.

---

## Шта ћете научити

| Циљ | Опис |
|-----------|-------------|
| Послуживање статичких датотека из позадинског система | Постављање директоријума HTML/CSS/и JS поред API путање |
| Обрада NDJSON стрима у прегледачу | Коришћење Fetch API-ја са `ReadableStream` за читање JSON података раздвојених новим редовима |
| Поруке које се преносе стримом | Поређење порука о напретку у позадинским системима и њихових познатих разлика |
| Постепено ажурирање корисничког интерфејса | Ажурирање значки статуса агената и пренос текста чланка токен по токен |
| Додавање HTTP слоја CLI апликацији | Обавијање постојеће логике оркестратора сервером у стилу Express-а (JS) или ASP.NET Core минималним API-јем (C#) |

---

## Архитектура

Кориснички интерфејс је скуп статичких датотека (`index.html`, `style.css`, `app.js`) које деле сва три позадинска система. Сваки систем излаже исте две путање:

![Архитектура Zava UI-ја — заједнички предњи део са три позадинска система](../../../images/part12-architecture.svg)

| Путања | Метод | Намена |
|-------|--------|---------|
| `/` | GET | Послужује статички кориснички интерфејс |
| `/api/article` | POST | Покреће вишечлани агентски процес и преноси поруке о напретку |

Предњи део шаље JSON тело и чита одговор као JSON податке раздвојене новим редовима (NDJSON). Обрађује линије са објектима које садрже поље `type` за ажурирање одговарајућег панела, а остале JSON линије занемарује:

Тело захтева садржи поља `research`, `products`, и `assignment` . Иако позадински системи постављају тип медија одговора на `text/event-stream`, не користе форматирање Server-Sent Events-а (`data:` линије и раздвајаче празним редовима).

Python позадински систем шаље сваку поруку о напретку и завршни низ резултата процене у засебној JSON линији. Није проверено да ли се сва три позадинска система понашају истоветно.

| Тип поруке | Значење |
|-------------|---------|
| `message` | Ажурирање статуса (нпр. „Покреће се задатак истраживачког агента...“) |
| `researcher` | Резултати истраживања су спремни |
| `marketing` | Резултати претраге производа су спремни |
| `writer` | Писац је започео или завршио рад (садржи `{ start: true }` или `{ complete: true }`) |
| `partial` | Један токен који се преноси стримом од агента Writer (садржи `{ text: "..." }`) |
| `editor` | Оцена уредника је спремна |
| `error` | Дошло је до грешке |

![Усмеравање типова порука у прегледачу](../../../images/part12-message-types.svg)

![Редослед преноса — комуникација између прегледача и позадинског система](../../../images/part12-streaming-sequence.svg)

---

## Предуслови

- Завршите [Део 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Подржана платформа за Foundry Local: Windows 11, верзија 24H2 (верзија 26100) или новија, или macOS/Linux на подржаној архитектури. Погледајте [референцу за Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) за детаље о платформама.
- Окружење за извршавање позадинског система који планирате да покренете: **Python 3.11–3.14**, **Node.js 22 или новији**, или **.NET 10 SDK**.
- Приступ интернету и довољно простора на диску за прво покретање. Сваки позадински систем користи SDK за преузимање `phi-3.5-mini` ако већ није у кешу; није потребно инсталирати Foundry Local CLI нити унапред преузимати модел.
- Савремени веб прегледач (Chrome, Edge, Firefox или Safari)

---

## Заједнички кориснички интерфејс

Пре него што измените код било ког позадинског система, истражите предњи део који ће користити све три језичке верзије. Датотеке се налазе у `zava-creative-writer-local/ui/`:

| Датотека | Намена |
|------|---------|
| `index.html` | Распоред странице: образац за унос, значке статуса агената, област за приказ резултата и склопиви панели са детаљима |
| `style.css` | Минимално стилизовање са бојама за различита стања статусних значки (на чекању, у току, завршено, грешка) |
| `app.js` | Позив Fetch API-ја, `ReadableStream` читач линија и логика ажурирања DOM-а |

> **Савет:** Отворите `index.html` директно у прегледачу да бисте видели преглед распореда. Још ништа неће радити јер не постоји позадински систем, али можете да видите структуру.

### Како читач стрима функционише

Следећи исечак из `app.js` чита тело одговора део по део и раздваја га на местима где се налазе нови редови:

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

Свака рашчлањена порука прослеђује се функцији `handleMessage()`, која ажурира одговарајући DOM елемент на основу поља `msg.type`. Погледајте целу функцију у `app.js` да бисте видели како обрађује преостали бафер након завршетка стрима.

---

## Вежбе

### Вежба 1: Покрените Python позадински систем са корисничким интерфејсом

Python верзија (FastAPI) већ има API крајњу тачку за пренос стрима. Једина измена је постављање директоријума `ui/` као директоријума статичких датотека.

**1.1** Идите у директоријум Python API-ја и инсталирајте зависности:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Покрените сервер:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Отворите прегледач на адреси `http://localhost:8000`. Требало би да видите кориснички интерфејс Zava Creative Writer са три текстуална поља и дугметом „Generate Article“.

**1.4** Кликните на **Generate Article** са подразумеваним вредностима. Пратите промене статуса агената и приказивање текста чланка у излазном панелу. Ако уредник затражи измену, писац и уредник ће поново радити.

Ако уредник врати неисправан JSON или непознату одлуку, позадински систем шаље грешку уместо да претпостави да је чланак одобрен.

> **Решавање проблема:** Ако страница приказује JSON одговор уместо корисничког интерфејса, проверите да ли покрећете ажурирани `main.py` који поставља статичке датотеке. Крајња тачка `/api/article` и даље ради на својој првобитној путањи; постављање статичких датотека послужује кориснички интерфејс на свим осталим путањама.

**Како функционише:** Ажурирани `main.py` додаје једну линију на дну:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Ово послужује сваку датотеку из `zava-creative-writer-local/ui/` као статичку датотеку, при чему је `index.html` подразумевани документ. Путања `/api/article` POST региструје се пре постављања статичких датотека, па има предност.

---

### Вежба 2: Додајте веб сервер JavaScript верзији

JavaScript верзија је тренутно CLI апликација (`main.mjs`). Нова датотека, `server.mjs`, обавија исте агентске модуле HTTP сервером и послужује заједнички кориснички интерфејс.

**2.1** Идите у JavaScript директоријум и инсталирајте зависности:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Покрените веб сервер:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Требало би да видите:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Отворите `http://localhost:3000` у прегледачу и кликните на **Generate Article**. JavaScript позадински систем послужује исти кориснички интерфејс; упоредите његове статусне поруке са онима у Python позадинском систему.

**Проучите код:** Отворите `server.mjs` и обратите пажњу на кључне обрасце:

- **Послуживање статичких датотека** користи уграђене функције Node.js-а `http`, `fs`, и `path` модуле без потребе за спољним оквиром.
- **Заштита од преласка изван путање** нормализује тражену путању и проверава да ли остаје унутар директоријума `ui/` .
- **NDJSON стриминг** користи помоћну функцију `sendLine()` која серијализује сваки објекат, уклања унутрашње нове редове и додаје нови ред на крају.
- **Оркестрација агената** поново користи постојеће модуле `researcher.mjs`, `product.mjs`, `writer.mjs`, и `editor.mjs` без измена.

<details>
<summary>Кључни исечак из server.mjs</summary>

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

### Вежба 3: Додајте минимални API C# верзији

C# верзија је тренутно конзолна апликација. Нови пројекат, `csharp-web`, користи ASP.NET Core минималне API-је да изложи исти процес као веб услугу.

**3.1** Идите у C# веб пројекат и вратите пакете:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Покрените веб сервер:

```bash
dotnet run
```

```powershell
dotnet run
```

Требало би да видите:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Отворите `http://localhost:5000` у прегледачу и кликните на **Generate Article**.

**Проучите код:** Отворите `Program.cs` у директоријуму `csharp-web` и обратите пажњу на следеће:

- Датотека пројекта користи `Microsoft.NET.Sdk.Web` уместо `Microsoft.NET.Sdk`, што додаје подршку за ASP.NET Core.
- Статичке датотеке се послужују преко `UseDefaultFiles` а `UseStaticFiles` упућују на заједнички директоријум `ui/` .
- Крајња тачка `/api/article` уписује NDJSON линије директно у `HttpContext.Response` и испира бафер после сваке линије ради стриминга у реалном времену.
- Сва логика агената (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) иста је као у конзолној верзији.

<details>
<summary>Кључни исечак из csharp-web/Program.cs</summary>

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

### Вежба 4: Истражите значке статуса агената

Сада када сте истражили кориснички интерфејс, погледајте како предњи део ажурира статусне значке. Стварни напредак зависи од тога да ли се позадински систем и модел успешно извршавају и да ли се стрим успешно завршава.

**4.1** Отворите `zava-creative-writer-local/ui/app.js` у уређивачу.

**4.2** Пронађите функцију `handleMessage()` . Обратите пажњу на то како она повезује типове порука са ажурирањима DOM-а:

| Тип поруке | Радња у корисничком интерфејсу |
|-------------|-----------|
| `message` која садржи „researcher“ | Поставља статусну значку Researcher на „Running“ |
| `researcher` | Поставља статусну значку Researcher на „Done“ и попуњава панел Research Results |
| `marketing` | Поставља статусну значку Product Search на „Done“ и попуњава панел Product Matches |
| `writer` са `data.start` | Поставља статусну значку Writer на „Running“ и празни излаз за чланак |
| `partial` | Додаје текст токена у излаз за чланак |
| `writer` са `data.complete` | Поставља статусну значку Writer на „Done“ |
| `editor` | Поставља статусну значку Editor на „Done“ и попуњава панел Editor Feedback |

**4.3** Отворите склопиве панеле „Research Results“, „Product Matches“ и „Editor Feedback“ испод чланка да бисте прегледали необрађени JSON који је произвео сваки агент.

---

### Вежба 5: Прилагодите кориснички интерфејс (Изазов)

Испробајте једно или више ових побољшања:

**5.1 Додајте број речи.** Након што Writer заврши, прикажите број речи у чланку испод излазног панела. Можете га израчунати у `handleMessage` када су `type === "writer"` и `data.complete` тачни:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Додајте индикатор поновног покушаја.** Када Editor затражи измену, процес се поново покреће. Прикажите у статусном панелу ознаку „Revision 1“ или „Revision 2“. Ослушкујте поруку `message` чији тип садржи „Revision“ и ажурирајте нови DOM елемент.

**5.3 Тамни режим.** Додајте дугме за пребацивање и класу `.dark` у `<body>`. Замените боје позадине, текста и панела у `style.css` помоћу селектора `body.dark` .

---

## Резиме

| Шта сте урадили | Како |
|-------------|-----|
| Послужили сте кориснички интерфејс из Python позадинског система | Поставили сте директоријум `ui/` помоћу `StaticFiles` у FastAPI-ју |
| Додали сте HTTP сервер JavaScript верзији | Направили сте `server.mjs` помоћу уграђеног модула Node.js-а `http` модул |
| Додат је веб API за C# варијанту | Направљен је нови `csharp-web` пројекат са минималним API-јима ASP.NET Core |
| Стримујући NDJSON обрађен је у прегледачу | Коришћен је `fetch()` са `ReadableStream` и рашчлањивање JSON-а ред по ред |
| Кориснички интерфејс ажуриран је у реалном времену | Типови порука мапирани су на DOM ажурирања (ознаке, текст и склопиви панели) |

---

## Кључни закључци

1. Заједнички **статички фронтенд** може да ради са било којом позадинском услугом која користи исти протокол за стримовање, што додатно потврђује вредност обрасца API-ја компатибилног са OpenAI-јем.
2. **JSON раздвојен новим редовима (NDJSON)** је једноставан формат за стримовање који изворно функционише са API-јем прегледача `ReadableStream` API.
3. Варијанта **за Python** је захтевала најмање измена јер је већ имала крајњу тачку FastAPI; варијантама за JavaScript и C# био је потребан танак HTTP омотач.
4. Ако се кориснички интерфејс задржи као **обичног HTML-а/CSS-а/JS-а** избегавају се алати за изградњу, зависности од оквира и додатна сложеност за полазнике радионице.
5. Исти модули агената (Researcher, Product, Writer, Editor) поново се користе без измена; мења се само транспортни слој.

---

## Додатна литература

| Ресурс | Веза |
|----------|------|
| MDN: Коришћење читљивих токова | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Статичке датотеке FastAPI-ја | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Статичке датотеке ASP.NET Core-а | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Спецификација NDJSON-а | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Наставите на [Део 13: Радионица је завршена](part13-workshop-complete.md) да бисте видели сажетак свега што сте направили током ове радионице.

---

[← Део 11: Позивање алата](part11-tool-calling.md) | [Део 13: Радионица је завршена →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Изјава о одрицању одговорности**:
Овај документ је преведен коришћењем услуге за аутоматски превод [Co-op Translator](https://github.com/Azure/co-op-translator). Иако тежимо тачности, имајте у виду да аутоматски преводи могу садржати грешке или нетачности. Оригинални документ на његовом изворном језику треба сматрати ауторитативним извором. За критичне информације препоручује се професионални људски превод. Нисмо одговорни за било каква неспоразума или погрешна тумачења која произилазе из коришћења овог превода.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->