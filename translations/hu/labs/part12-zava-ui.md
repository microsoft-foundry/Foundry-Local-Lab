![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 12. rész: Webes felület készítése a Zava Creative Writerhez

> **Cél:** Bővítsd böngészőalapú felülettel a Zava Creative Writert, hogy valós időben figyelhesd a többügynökös folyamat futását, az ügynökök állapotát jelző élő jelvényekkel és a folyamatosan megjelenő cikk szövegével; mindezt egyetlen helyi webszerver szolgálja ki.

A [7. részben](part7-zava-creative-writer.md) a Zava Creative Writert **parancssori alkalmazásként** (JavaScript, C#) és egy **fej nélküli API-ként** (Python). Ebben a laborban egy közös **vanilla HTML/CSS/JavaScript** felületet kapcsolsz mindegyik háttérrendszerhez, hogy a felhasználók terminál helyett böngészőn keresztül léphessenek kapcsolatba a folyamattal.

---

## Amit megtanulsz

| Célkitűzés | Leírás |
|-----------|-------------|
| Statikus fájlok kiszolgálása háttérrendszerből | HTML/CSS/JS-könyvtár csatolása az API-útvonal mellé |
| Folyamatos NDJSON-adatfolyam feldolgozása a böngészőben | A Fetch API használata a `ReadableStream` az újsorral elválasztott JSON olvasásához |
| Folyamatos üzenetek | A háttérrendszerek folyamatüzeneteinek és ismert eltéréseinek összehasonlítása |
| Fokozatos felületfrissítések | Az ügynökök állapotjelző jelvényeinek frissítése és a cikk szövegének tokenenkénti megjelenítése |
| HTTP-réteg hozzáadása egy parancssori alkalmazáshoz | A meglévő vezénylési logika becsomagolása Express-szerű szerverbe (JS) vagy ASP.NET Core minimal API (C#) |

---

## Architektúra

A felületet egyetlen statikusfájl-készlet alkotja (`index.html`, `style.css`, `app.js`) amelyet mindhárom háttérrendszer megoszt. Mindegyik háttérrendszer ugyanazt a két útvonalat teszi elérhetővé:

![A Zava felületének architektúrája — közös felület három háttérrendszerrel](../../../images/part12-architecture.svg)

| Útvonal | Metódus | Rendeltetés |
|-------|--------|---------|
| `/` | GET | A statikus felület kiszolgálása |
| `/api/article` | POST | A többügynökös folyamat futtatása és a folyamatüzenetek adatfolyamként való továbbítása |

A felület JSON-törzset küld, és a választ újsorral elválasztott JSON-ként olvassa be (NDJSON). A rendszer az objektumsorokat egy `type` mező alapján dolgozza fel a megfelelő panel frissítéséhez, a többi JSON-sort pedig figyelmen kívül hagyja:

A kérés törzse a következőket tartalmazza: `research`, `products`és `assignment` szöveges mezők. Bár a háttérrendszerek a válasz médiaformátumát erre állítják be: `text/event-stream`, nem használják a Server-Sent Events keretezését (`data:` sorokat és üres soros elválasztókat).

A Python háttérrendszer minden folyamatüzenetet és a végső kiértékelési tömböt külön JSON-sorban küldi el. Nem ellenőriztük, hogy a három háttérrendszer viselkedése azonos-e.

| Üzenettípus | Jelentés |
|-------------|---------|
| `message` | Állapotfrissítés (például: „A kutatóügynök feladatának indítása...”) |
| `researcher` | Elkészültek a kutatási eredmények |
| `marketing` | Elkészültek a termékkeresés eredményei |
| `writer` | Az író elindult vagy befejeződött (tartalmazza a `{ start: true }` vagy a `{ complete: true }`) |
| `partial` | Az író egyetlen, adatfolyamként továbbított tokenje (tartalmazza a `{ text: "..." }`) |
| `editor` | Elkészült a szerkesztő értékelése |
| `error` | Hiba történt |

![Üzenettípusok kezelése a böngészőben](../../../images/part12-message-types.svg)

![Adatfolyam-sorrend — kommunikáció a böngésző és a háttérrendszer között](../../../images/part12-streaming-sequence.svg)

---

## Előfeltételek

- Végezd el a [7. rész: Zava Creative Writer](part7-zava-creative-writer.md)
- Támogatott Foundry Local-platform: Windows 11, 24H2 verzió (26100-es build) vagy újabb, illetve macOS/vagy Linux támogatott architektúrán. A platform részleteiért lásd a [Foundry Local SDK-referenciát](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- A futtatókörnyezet ahhoz a háttérrendszerhez, amelyet használni tervezel: **Python 3.11–3.14**, **Node.js 22 vagy újabb**, vagy a **.NET 10 SDK**.
- Internet-hozzáférés és elegendő lemezterület az első futtatáshoz. Mindegyik háttérrendszer az SDK-val tölti le a modellt `phi-3.5-mini` , ha még nincs gyorsítótárazva; a Foundry Local CLI telepítése vagy a modell előzetes letöltése nem szükséges.
- Modern webböngésző (Chrome, Edge, Firefox vagy Safari)

---

## A közös felület

Mielőtt bármelyik háttérrendszer kódjához nyúlnál, szánj egy percet a felület felfedezésére, amelyet mindhárom nyelvi változat használ. A fájlok itt találhatók: `zava-creative-writer-local/ui/`:

| Fájl | Rendeltetés |
|------|---------|
| `index.html` | Oldalelrendezés: beviteli űrlap, ügynökállapot-jelvények, cikkkimeneti terület és összecsukható részletező panelek |
| `style.css` | Minimális stílus, különböző színű állapotjelző jelvényekkel (várakozás, futás, kész, hiba) |
| `app.js` | Fetch-hívás, `ReadableStream` sorolvasó és DOM-frissítési logika |

> **Tipp:** Nyisd meg a `index.html` fájlt közvetlenül a böngészőben az elrendezés előnézetéhez. Még semmi sem fog működni, mert nincs háttérrendszer, de megtekintheted a felépítést.

### Az adatfolyam-olvasó működése

A következő részlet a `app.js` fájlból darabonként olvassa be a válasz törzsét, és az újsorok mentén választja szét:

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

Minden feldolgozott üzenet a `handleMessage()`függvényhez kerül, amely a megfelelő DOM-elemet a `msg.type`alapján frissíti. A teljes függvényt a `app.js` fájlban olvasd el, hogy lásd, hogyan kezeli az adatfolyam lezárulta után megmaradó puffert.

---

## Feladatok

### 1. gyakorlat: A Python-háttérrendszer futtatása a felülettel

A Python (FastAPI) változatában már van adatfolyamot kezelő API-végpont. Csak a `ui/` könyvtárat kell statikus fájlként csatolni.

**1.1** Lépj a Python API-könyvtárba, és telepítsd a függőségeket:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Indítsd el a szervert:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Nyisd meg a böngészőben a következő címet: `http://localhost:8000`. Meg kell jelennie a Zava Creative Writer felületének három szövegmezővel és egy „Cikk létrehozása” gombbal.

**1.4** Kattints a **Cikk létrehozása** gombra az alapértelmezett értékekkel. Figyeld az ügynökök állapotának változását és a cikk szövegének megjelenését a kimeneti panelen. Ha a szerkesztő javítást kér, az író és a szerkesztő újra lefut.

Ha a szerkesztő érvénytelen JSON-t vagy fel nem ismert döntést ad vissza, a háttérrendszer hibát küld ahelyett, hogy jóváhagyottnak tekintené a cikket.

> **Hibaelhárítás:** Ha az oldal felület helyett JSON-választ jelenít meg, ellenőrizd, hogy a frissített `main.py` fájlt futtatod-e, amely csatolja a statikus fájlokat. A `/api/article` végpont továbbra is az eredeti útvonalon működik; a statikusfájl-csatolás az összes többi útvonalon a felületet szolgálja ki.

**Működése:** A frissített `main.py` egyetlen sort ad hozzá a fájl aljához:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Ez az összes fájlt statikus erőforrásként szolgálja ki a `zava-creative-writer-local/ui/` könyvtárból, a `index.html` fájlt használva alapértelmezett dokumentumként. A `/api/article` POST-útvonal a statikus csatolás előtt van regisztrálva, ezért elsőbbséget élvez.

---

### 2. gyakorlat: Webszerver hozzáadása a JavaScript-változathoz

A JavaScript-változat jelenleg parancssori alkalmazás (`main.mjs`). Egy új fájl, a `server.mjs`, ugyanazokat az ügynökmodulokat egy HTTP-szerver mögé helyezi, és kiszolgálja a közös felületet.

**2.1** Lépj a JavaScript-könyvtárba, és telepítsd a függőségeket:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Indítsd el a webszervert:

```bash
node server.mjs
```

```powershell
node server.mjs
```

A következőnek kell megjelennie:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Nyisd meg a `http://localhost:3000` fájlt a böngészőben, majd kattints a **Cikk létrehozása**. gombra. A JavaScript-háttérrendszer ugyanazt a felületet szolgálja ki; hasonlítsd össze az állapotüzeneteit a Python-háttérrendszer üzeneteivel.

**A kód áttekintése:** Nyisd meg a `server.mjs` fájlt, és figyeld meg a fontosabb megoldásokat:

- **Statikus fájlok kiszolgálása** a Node.js beépített `http`, `fs`és `path` moduljait használja, külső keretrendszer nélkül.
- **Útvonalbejárás elleni védelem** normalizálja a kért útvonalat, és ellenőrzi, hogy az a `ui/` könyvtáron belül marad-e.
- **NDJSON-adatfolyam** egy `sendLine()` segédfüggvényt használ, amely sorosítja az egyes objektumokat, eltávolítja a belső újsorokat, majd a végükhöz újsort fűz.
- **Ügynökök vezénylése** változatlanul újra felhasználja a meglévő `researcher.mjs`, `product.mjs`, `writer.mjs`és `editor.mjs` modulokat.

<details>
<summary>Fontos kódrészlet a server.mjs fájlból</summary>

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

### 3. gyakorlat: Minimal API hozzáadása a C# változathoz

A C# változat jelenleg konzolalkalmazás. Egy új projekt, a `csharp-web`, ASP.NET Core minimal API-k segítségével webszolgáltatásként teszi elérhetővé ugyanezt a folyamatot.

**3.1** Lépj a C# webes projekt könyvtárába, és állítsd vissza a csomagokat:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Indítsd el a webszervert:

```bash
dotnet run
```

```powershell
dotnet run
```

A következőnek kell megjelennie:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Nyisd meg a `http://localhost:5000` fájlt a böngészőben, majd kattints a **Cikk létrehozása**.

**gombra.:** A kód áttekintése `Program.cs` a `csharp-web` könyvtárban, és figyeld meg a következőket:

- A projektfájl a `Microsoft.NET.Sdk.Web` helyett a `Microsoft.NET.Sdk`elemet használja, amely ASP.NET Core-támogatást ad hozzá.
- A statikus fájlok kiszolgálása a `UseDefaultFiles` segítségével történik, a `UseStaticFiles` pedig a közös `ui/` könyvtárra mutat.
- A `/api/article` végpont közvetlenül a `HttpContext.Response` fájlba írja az NDJSON-sorokat, és valós idejű adatfolyamként való továbbításhoz minden sor után kiüríti a puffert.
- Az összes ügynöklogika (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) megegyezik a konzolverzióéval.

<details>
<summary>Fontos kódrészlet a csharp-web/Program.cs fájlból</summary>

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

### 4. gyakorlat: Az ügynökök állapotjelző jelvényeinek felfedezése

Most, hogy megismerted a felületet, nézd meg, hogyan frissíti az előtér az állapotjelző jelvényeket. A tényleges folyamat a háttérrendszer, a modell és az adatfolyam sikeres működésétől függ.

**4.1** Nyisd meg a `zava-creative-writer-local/ui/app.js` fájlt a szerkesztődben.

**4.2** Keresd meg a `handleMessage()` függvényt. Figyeld meg, hogyan rendeli az üzenettípusokat a DOM-frissítésekhez:

| Üzenettípus | Felületi művelet |
|-------------|-----------|
| `message` „researcher” szöveget tartalmazó | A Kutató jelvényt „Fut” állapotúra állítja |
| `researcher` | A Kutató jelvényt „Kész” állapotúra állítja, és feltölti a Kutatási eredmények panelt |
| `marketing` | A Termékkeresés jelvényt „Kész” állapotúra állítja, és feltölti a Terméktalálatok panelt |
| `writer` és `data.start` | A Szerző jelvényt „Fut” állapotúra állítja, és kiüríti a cikk kimenetét |
| `partial` | A token szövegét a cikk kimenetéhez fűzi |
| `writer` és `data.complete` | A Szerző jelvényt „Kész” állapotúra állítja |
| `editor` | A Szerkesztő jelvényt „Kész” állapotúra állítja, és feltölti a Szerkesztői visszajelzés panelt |

**4.3** Nyisd meg a cikk alatti összecsukható „Kutatási eredmények”, „Terméktalálatok” és „Szerkesztői visszajelzés” paneleket az egyes ügynökök által létrehozott nyers JSON megtekintéséhez.

---

### 5. gyakorlat: A felület testreszabása (Haladó feladat)

Próbáld ki az alábbi fejlesztések közül egyet vagy többet:

**5.1 Szószám hozzáadása.** Az író befejezése után jelenítsd meg a cikk szószámát a kimeneti panel alatt. Ezt a következőben számíthatod ki: `handleMessage` amikor `type === "writer"` és `data.complete` igaz:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Újrapróbálkozás jelzése.** Amikor a szerkesztő javítást kér, a folyamat újra lefut. Jeleníts meg egy „1. javítás” vagy „2. javítás” jelzést az állapotpanelen. Figyelj egy `message` típusra, amely „Revision” szöveget tartalmaz, majd frissíts egy új DOM-elemet.

**5.3 Sötét mód.** Adj hozzá egy váltógombot és egy `.dark` osztályt a `<body>`elemhez. A háttér, a szöveg és a panelek színeit a `style.css` fájlban írd felül egy `body.dark` választóval.

---

## Összefoglalás

| Amit elvégeztél | Hogyan |
|-------------|-----|
| A felület kiszolgálása a Python-háttérrendszerből | A `ui/` könyvtár csatolása a `StaticFiles` segítségével a FastAPI-ban |
| HTTP-szerver hozzáadása a JavaScript-változathoz | A `server.mjs` létrehozása a beépített Node.js `http` modul használatával |
| Webes API-t adtunk a C# változathoz | Létrehoztunk egy új `csharp-web` projektet ASP.NET Core minimal API-kkal |
| Folyamatos NDJSON-adatfolyamot dolgoztunk fel a böngészőben | Használtuk a `fetch()` segítségével és a `ReadableStream` használatával, valamint soronkénti JSON-elemzéssel |
| Valós időben frissítettük a felhasználói felületet | Az üzenettípusokat DOM-frissítésekhez rendeltük (jelvényekkel, szöveggel és összecsukható panelekkel) |

---

## Legfontosabb tanulságok

1. Egy **megosztott statikus frontend** bármely olyan háttérrendszerrel működhet, amely ugyanazt a streamelési protokollt használja, megerősítve az OpenAI-kompatibilis API-minta értékét.
2. **Újsorokkal elválasztott JSON (NDJSON)** egyszerű streamelési formátum, amely natívan működik a böngésző `ReadableStream` API-jával.
3. A **Python-változat** igényelte a legkevesebb módosítást, mert már rendelkezett FastAPI-végponttal; a JavaScript- és C# változatokhoz egy vékony HTTP-burkoló rétegre volt szükség.
4. Ha a felhasználói felületet **vanilla HTML-ként,/CSS-ként/és JS-ként** tartjuk meg, elkerülhetők az összeállító eszközök, a keretrendszer-függőségek és a workshop résztvevőinek okozott további bonyodalmak.
5. Ugyanazokat az ügynökmodulokat ((Researcher, Product, Writer, Editor)) módosítás nélkül használjuk újra; csak az átviteli réteg változik.

---

## További olvasnivaló

| Forrás | Hivatkozás |
|----------|------|
| MDN: Olvasható adatfolyamok használata | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI statikus fájlok | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core statikus fájlok | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON-specifikáció | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Folytatás: [13. rész: A workshop befejezése](part13-workshop-complete.md) a workshop során elkészített összes elem összefoglalásáért.

---

[← 11. rész: Eszközhívás](part11-tool-calling.md) | [13. rész: A workshop befejezése →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->