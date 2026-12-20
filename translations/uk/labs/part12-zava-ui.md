![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Частина 12: Створення вебінтерфейсу для Zava Creative Writer

> **Мета:** Додати вебінтерфейс для Zava Creative Writer, щоб ви могли спостерігати за роботою багатокомпонентного конвеєра в реальному часі: зі значками стану агентів і потоковим виведенням тексту статті. Усе це обслуговуватиметься одним локальним вебсервером.

У [частині 7](part7-zava-creative-writer.md) ви дослідили Zava Creative Writer як **застосунок CLI** (JavaScript, C#) і як **API без інтерфейсу** (Python). У цій лабораторній роботі ви під’єднаєте спільний **звичайний HTML/CSS/JavaScript** інтерфейс до кожного бекенду, щоб користувачі могли взаємодіяти з конвеєром через браузер, а не термінал.

---

## Чого ви навчитеся

| Мета | Опис |
|-----------|-------------|
| Роздавати статичні файли з бекенду | Підключити каталог HTML/CSS/і JS поруч із маршрутом API |
| Обробляти потоковий NDJSON у браузері | Використовувати Fetch API з `ReadableStream` для читання JSON, розділеного символами нового рядка |
| Потокові повідомлення | Порівняти повідомлення про перебіг роботи в різних бекендах і відомі відмінності між ними |
| Поступове оновлення інтерфейсу | Оновлювати значки стану агентів і передавати текст статті токен за токеном |
| Додати HTTP-рівень до застосунку CLI | Обгорнути наявну логіку оркестратора сервером у стилі Express (JS) або мінімальним API ASP.NET Core (C#) |

---

## Архітектура

Інтерфейс складається з одного набору статичних файлів (`index.html`, `style.css`, `app.js`) спільного для всіх трьох бекендів. Кожен бекенд надає ті самі два маршрути:

![Архітектура інтерфейсу Zava — спільний фронтенд із трьома бекендами](../../../images/part12-architecture.svg)

| Маршрут | Метод | Призначення |
|-------|--------|---------|
| `/` | GET | Обслуговує статичний інтерфейс |
| `/api/article` | POST | Запускає багатокомпонентний конвеєр і передає повідомлення про перебіг роботи |

Фронтенд надсилає тіло запиту у форматі JSON і читає відповідь як JSON, розділений символами нового рядка (NDJSON). Він обробляє рядки з об’єктами, які містять поле `type` для оновлення відповідної панелі, і пропускає інші рядки JSON:

Тіло запиту містить поля `research`, `products`і `assignment` . Хоча бекенди задають для відповіді тип медіаданих `text/event-stream`, вони не використовують форматування Server-Sent Events (`data:` рядками та роздільниками порожніх рядків).

Бекенд Python виводить кожне повідомлення про перебіг роботи й фінальний масив оцінювання в окремому рядку JSON. Не підтверджено, що всі три бекенди працюють однаково.

| Тип повідомлення | Значення |
|-------------|---------|
| `message` | Оновлення стану (наприклад, «Запускається завдання агента-дослідника...») |
| `researcher` | Результати дослідження готові |
| `marketing` | Результати пошуку товарів готові |
| `writer` | Автор почав або завершив роботу (містить `{ start: true }` або `{ complete: true }`) |
| `partial` | Один токен, переданий у потоці від автора (містить `{ text: "..." }`) |
| `editor` | Рішення редактора готове |
| `error` | Сталася помилка |

![Маршрутизація типів повідомлень у браузері](../../../images/part12-message-types.svg)

![Послідовність потокової передачі — зв’язок браузера з бекендом](../../../images/part12-streaming-sequence.svg)

---

## Попередні вимоги

- Виконайте [частину 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Підтримувана платформа Foundry Local: Windows 11, версія 24H2 (збірка 26100) або новіша, або macOS/Linux на підтримуваній архітектурі. Докладніше дивіться в [довіднику SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) з інформацією про платформи.
- Середовище виконання для бекенду, який ви плануєте використовувати: **Python 3.11–3.14**, **Node.js 22 або новіша версія**, або **.SDK .NET 10**.
- Доступ до Інтернету й достатньо місця на диску для першого запуску. Кожен бекенд використовує SDK для завантаження `phi-3.5-mini` якщо його ще не кешовано; встановлювати CLI Foundry Local або завантажувати модель заздалегідь не потрібно.
- Сучасний веббраузер (Chrome, Edge, Firefox або Safari)

---

## Спільний інтерфейс

Перш ніж змінювати код бекенду, ознайомтеся з фронтендом, який використовуватиметься в усіх трьох мовних версіях. Файли містяться в `zava-creative-writer-local/ui/`:

| Файл | Призначення |
|------|---------|
| `index.html` | Макет сторінки: форма введення, значки стану агентів, область виведення статті, розгортні панелі з подробицями |
| `style.css` | Мінімальне оформлення зі зміною кольорів значків стану (очікування, виконання, завершено, помилка) |
| `app.js` | Виклик Fetch, `ReadableStream` зчитування рядків і логіка оновлення DOM |

> **Порада:** Відкрийте `index.html` безпосередньо у браузері, щоб переглянути макет. Поки що нічого не працюватиме, оскільки бекенду ще немає, але ви зможете побачити структуру.

### Як працює зчитувач потоку

Наведений нижче фрагмент із `app.js` зчитує тіло відповіді частина за частиною та розбиває його за межами рядків:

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

Кожне розібране повідомлення передається до `handleMessage()`, яка оновлює відповідний елемент DOM залежно від `msg.type`. Перегляньте всю функцію у `app.js` щоб дізнатися, як вона обробляє залишок буфера після завершення потоку.

---

## Вправи

### Вправа 1: Запуск бекенду Python з інтерфейсом

Варіант Python із (FastAPI) вже має кінцеву точку потокового API. Потрібно лише підключити папку `ui/` як статичні файли.

**1.1** Перейдіть до каталогу API Python та встановіть залежності:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Запустіть сервер:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Відкрийте у браузері адресу `http://localhost:8000`. Має з’явитися інтерфейс Zava Creative Writer із трьома текстовими полями та кнопкою «Згенерувати статтю».

**1.4** Натисніть **«Згенерувати статтю»** зі значеннями за замовчуванням. Спостерігайте за змінами стану агентів і появою тексту статті на панелі виведення. Якщо редактор запросить правки, автор і редактор запустяться знову.

Якщо редактор поверне некоректний JSON або невідоме рішення, бекенд надішле помилку, а не вважатиме статтю схваленою.

> **Усунення несправностей:** Якщо замість інтерфейсу відображається відповідь JSON, переконайтеся, що ви використовуєте оновлений файл `main.py` який підключає статичні файли. Кінцева точка `/api/article` і далі працює за початковим шляхом; монтування статичних файлів обслуговує інтерфейс за всіма іншими маршрутами.

**Як це працює:** Оновлений файл `main.py` додає один рядок унизу:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Це обслуговує кожен файл із `zava-creative-writer-local/ui/` як статичний ресурс, а `index.html` використовується як документ за замовчуванням. Маршрут `/api/article` POST реєструється перед монтуванням статичних файлів, тому має пріоритет.

---

### Вправа 2: Додавання вебсервера до варіанта JavaScript

Зараз варіант JavaScript є застосунком CLI (`main.mjs`). Новий файл `server.mjs`обгортає ті самі модулі агентів HTTP-сервером і обслуговує спільний інтерфейс.

**2.1** Перейдіть до каталогу JavaScript та встановіть залежності:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Запустіть вебсервер:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Має з’явитися:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Відкрийте `http://localhost:3000` у браузері та натисніть **«Згенерувати статтю»**. Бекенд JavaScript обслуговує той самий інтерфейс; порівняйте його повідомлення про стан із повідомленнями бекенду Python.

**Ознайомтеся з кодом:** Відкрийте `server.mjs` і зверніть увагу на ключові шаблони:

- **Обслуговування статичних файлів** використовує вбудовані засоби Node.js `http`, `fs`, а також модулі `path` без потреби в зовнішньому фреймворку.
- **Захист від обходу шляхів** нормалізує запитаний шлях і перевіряє, що він залишається в межах `ui/` каталогу.
- **Потокова передача NDJSON** використовує допоміжну функцію `sendLine()` яка серіалізує кожен об’єкт, вилучає внутрішні символи нового рядка й додає символ нового рядка в кінці.
- **Оркестрація агентів** повторно використовує наявні модулі `researcher.mjs`, `product.mjs`, `writer.mjs`і `editor.mjs` без змін.

<details>
<summary>Ключовий фрагмент із server.mjs</summary>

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

### Вправа 3: Додавання мінімального API до варіанта C# #

Варіант C# зараз є консольним застосунком. Новий проєкт `csharp-web`використовує мінімальні API ASP.NET Core, щоб надати доступ до того самого конвеєра як до вебслужби.

**3.1** Перейдіть до вебпроєкту C# і відновіть пакети:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Запустіть вебсервер:

```bash
dotnet run
```

```powershell
dotnet run
```

Має з’явитися:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Відкрийте `http://localhost:5000` у браузері та натисніть **«Згенерувати статтю».**.

**Ознайомтеся з кодом:** Відкрийте `Program.cs` у `csharp-web` каталозі та зверніть увагу на таке:

- У файлі проєкту використовується `Microsoft.NET.Sdk.Web` замість `Microsoft.NET.Sdk`, що додає підтримку ASP.NET Core.
- Статичні файли обслуговуються через `UseDefaultFiles` і `UseStaticFiles` спрямовані на спільний `ui/` каталог.
- Кінцева точка `/api/article` записує рядки NDJSON безпосередньо в `HttpContext.Response` і виконує скидання буфера після кожного рядка для потокової передачі в реальному часі.
- Уся логіка агентів (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) така сама, як у консольній версії.

<details>
<summary>Ключовий фрагмент із csharp-web/Program.cs</summary>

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

### Вправа 4: Дослідження значків стану агентів

Тепер, ознайомившись з інтерфейсом, подивіться, як фронтенд оновлює значки стану. Фактичний перебіг роботи залежить від успішного завершення бекенду, моделі та потоку.

**4.1** Відкрийте `zava-creative-writer-local/ui/app.js` у редакторі.

**4.2** Знайдіть функцію `handleMessage()` . Зверніть увагу, як вона пов’язує типи повідомлень з оновленнями DOM:

| Тип повідомлення | Дія інтерфейсу |
|-------------|-----------|
| `message` що містить «researcher» | Установлює для значка дослідника стан «Виконується» |
| `researcher` | Установлює для значка дослідника стан «Завершено» та заповнює панель результатів дослідження |
| `marketing` | Установлює для значка пошуку товарів стан «Завершено» та заповнює панель відповідних товарів |
| `writer` із `data.start` | Установлює для значка автора стан «Виконується» та очищує виведення статті |
| `partial` | Додає текст токена до виведення статті |
| `writer` із `data.complete` | Установлює для значка автора стан «Завершено» |
| `editor` | Установлює для значка редактора стан «Завершено» та заповнює панель відгуку редактора |

**4.3** Відкрийте розгортні панелі «Результати дослідження», «Відповідні товари» та «Відгук редактора» під статтею, щоб переглянути необроблений JSON, створений кожним агентом.

---

### Вправа 5: Налаштування інтерфейсу (Додатково)

Спробуйте одне або кілька з цих удосконалень:

**5.1 Додайте підрахунок слів.** Після завершення роботи автора показуйте під областю виведення кількість слів у статті. Обчислити її можна в `handleMessage` коли `type === "writer"` і `data.complete` має значення true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Додайте індикатор повторної спроби.** Коли редактор запитує правки, конвеєр запускається знову. Покажіть на панелі стану банер «Правка 1» або «Правка 2». Відстежуйте тип `message` що містить «Revision», і оновлюйте новий елемент DOM.

**5.3 Темний режим.** Додайте кнопку перемикання та клас `.dark` до `<body>`. Змініть кольори тла, тексту й панелей у `style.css` за допомогою селектора `body.dark` .

---

## Підсумок

| Що ви зробили | Як |
|-------------|-----|
| Обслуговували інтерфейс із бекенду Python | Підключили папку `ui/` за допомогою `StaticFiles` у FastAPI |
| Додали HTTP-сервер до варіанта JavaScript | Створили `server.mjs` за допомогою вбудованого модуля Node.js `http` модуль |
| Додано веб-API до C# варіанта | Створено новий `csharp-web` проєкт із мінімальними API ASP.NET Core |
| Потокові дані NDJSON обробляються у браузері | Використано `fetch()` з `ReadableStream` і построковим розбором JSON |
| Інтерфейс оновлюється в реальному часі | Типи повідомлень зіставлено з оновленнями DOM (значками, текстом, згортними панелями) |

---

## Основні висновки

1. Спільний **статичний фронтенд** може працювати з будь-яким бекендом, що підтримує той самий потоковий протокол, що підтверджує цінність шаблону API, сумісного з OpenAI.
2. **JSON із роздільниками-символами нового рядка (NDJSON)** — це простий потоковий формат, який нативно підтримується браузером `ReadableStream` API.
3. Варіант на **Python** вимагав найменше змін, оскільки вже мав кінцеву точку FastAPI; варіанти на JavaScript і C# потребували тонкої HTTP-обгортки.
4. Інтерфейс, реалізований за допомогою **чистих HTML/CSS/JS** не потребує інструментів збирання, залежностей від фреймворків і додаткової складності для учасників воркшопу.
5. Ті самі модулі агентів (Дослідник, фахівець із продукту, автор, редактор) використовуються повторно без змін; змінюється лише транспортний рівень.

---

## Додаткові матеріали

| Ресурс | Посилання |
|----------|------|
| MDN: Використання потоків для читання | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Статичні файли FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Статичні файли ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Специфікація NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Перейдіть до [Частина 13: Воркшоп завершено](part13-workshop-complete.md) щоб переглянути підсумок усього, що ви створили під час цього воркшопу.

---

[← Частина 11: Виклик інструментів](part11-tool-calling.md) | [Частина 13: Воркшоп завершено →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->