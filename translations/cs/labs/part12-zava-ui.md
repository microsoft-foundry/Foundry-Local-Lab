![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 12: Tvorba webového rozhraní pro Zava Creative Writer

> **Cíl:** Přidat do Zava Creative Writeru front-end v prohlížeči, abyste mohli sledovat běh víceagentního procesu v reálném čase, včetně živých odznaků stavu agentů a postupně zobrazovaného textu článku, vše obsluhované jediným místním webovým serverem.

V [části 7](part7-zava-creative-writer.md) jste prozkoumali Zava Creative Writer jako **aplikaci CLI** (JavaScriptu, C#) a jako **bezhlavé API** (Pythonu). V tomto cvičení propojíte sdílený front-end vytvořený pomocí **čistého HTML/CSS/JavaScriptu** s každým back-endem, aby uživatelé mohli s procesem pracovat v prohlížeči místo v terminálu.

---

## Co se naučíte

| Cíl | Popis |
|-----------|-------------|
| Obsluhovat statické soubory z back-endu | Připojit adresář s HTML/CSS/a JS vedle trasy API |
| Zpracovávat streamované NDJSON v prohlížeči | Použít Fetch API s `ReadableStream` ke čtení JSON odděleného znaky nového řádku |
| Streamované zprávy | Porovnat zprávy o průběhu jednotlivých back-endů a známé rozdíly mezi nimi |
| Postupné aktualizace UI | Aktualizovat odznaky stavu agentů a streamovat text článku token po tokenu |
| Přidat vrstvu HTTP do aplikace CLI | Zabalit stávající logiku orchestrace do serveru ve stylu Express (JS) nebo minimalistického rozhraní API ASP.NET Core (C#) |

---

## Architektura

Uživatelské rozhraní tvoří jedna sada statických souborů (`index.html`, `style.css`, `app.js`) sdílená všemi třemi back-endy. Každý back-end zpřístupňuje stejné dvě trasy:

![Architektura UI Zava — sdílený front-end se třemi back-endy](../../../images/part12-architecture.svg)

| Trasa | Metoda | Účel |
|-------|--------|---------|
| `/` | GET | Zpřístupňuje statické UI |
| `/api/article` | POST | Spouští víceagentní proces a streamuje zprávy o průběhu |

Front-end odesílá tělo požadavku ve formátu JSON a čte odpověď jako JSON oddělený znaky nového řádku (NDJSON). Zpracovává řádky s objekty obsahujícími pole `type` a aktualizuje správný panel; ostatní řádky JSON ignoruje:

Tělo požadavku obsahuje `research`, `products`, a také `assignment` řetězcová pole. Ačkoli back-endy nastavují typ média odpovědi na `text/event-stream`, nepoužívají formátování Server-Sent Events (`data:` řádky a oddělovače prázdného řádku).

Pythonový back-end vypisuje každou zprávu o průběhu a závěrečné pole hodnocení na vlastní řádek JSON. Nebylo ověřeno, že se všechny tři back-endy chovají totožně.

| Typ zprávy | Význam |
|-------------|---------|
| `message` | Aktualizace stavu (např. „Spouští se úloha výzkumného agenta...“) |
| `researcher` | Výsledky výzkumu jsou připraveny |
| `marketing` | Výsledky hledání produktů jsou připraveny |
| `writer` | Spisovatel začal nebo skončil (obsahuje `{ start: true }` nebo `{ complete: true }`) |
| `partial` | Jeden streamovaný token od agenta Writer (obsahuje `{ text: "..." }`) |
| `editor` | Verdikt editora je připraven |
| `error` | Došlo k chybě |

![Směrování podle typu zprávy v prohlížeči](../../../images/part12-message-types.svg)

![Průběh streamování — komunikace mezi prohlížečem a back-endem](../../../images/part12-streaming-sequence.svg)

---

## Předpoklady

- Dokončete [část 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Podporovaná platforma Foundry Local: Windows 11, verze 24H2 (sestavení 26100) nebo novější, případně macOS/Linux na podporované architektuře. Podrobnosti o platformách najdete v [referenční příručce SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- Prostředí pro back-end, který chcete spustit: **Python 3.11–3.14**, **Node.js 22 nebo novější**, nebo **.SDK .NET 10**.
- Přístup k internetu a dostatek místa na disku pro první spuštění. Každý back-end používá SDK ke stažení `phi-3.5-mini` , pokud ještě není v mezipaměti; instalace CLI Foundry Local ani předběžné stažení modelu nejsou nutné.
- Moderní webový prohlížeč (Chrome, Edge, Firefox nebo Safari)

---

## Sdílené UI

Než začnete upravovat kód některého z back-endů, chvíli prozkoumejte front-end, který budou používat všechny tři jazykové varianty. Soubory se nacházejí v `zava-creative-writer-local/ui/`:

| Soubor | Účel |
|------|---------|
| `index.html` | Rozvržení stránky: vstupní formulář, odznaky stavu agentů, oblast výstupu článku a sbalitelné panely s podrobnostmi |
| `style.css` | Základní stylování s barevnými stavy odznaků (čekání, běží, hotovo, chyba) |
| `app.js` | Volání Fetch, `ReadableStream` čtečka řádků a logika aktualizace DOM |

> **Tip:** Otevřete `index.html` přímo v prohlížeči a zobrazte si náhled rozvržení. Zatím nic fungovat nebude, protože není k dispozici back-end, ale můžete si prohlédnout strukturu.

### Jak funguje čtečka streamu

Následující ukázka z `app.js` čte tělo odpovědi po částech a rozděluje ho na hranicích řádků:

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

Každá parsovaná zpráva se předává funkci `handleMessage()`, která aktualizuje příslušný prvek DOM podle `msg.type`. V celé funkci v `app.js` se podívejte, jak po ukončení streamu zpracovává zbývající vyrovnávací paměť.

---

## Cvičení

### Cvičení 1: Spuštění Pythonového back-endu s UI

Pythonová (varianta FastAPI) už obsahuje koncový bod streamovacího API. Jedinou změnou je připojení složky `ui/` jako statických souborů.

**1.1** Přejděte do adresáře Pythonového API a nainstalujte závislosti:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Spusťte server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Otevřete v prohlížeči adresu `http://localhost:8000`. Mělo by se zobrazit UI Zava Creative Writer se třemi textovými poli a tlačítkem „Generate Article“.

**1.4** Klikněte na **Generate Article** s výchozími hodnotami. Sledujte změny stavu agentů a text článku ve výstupním panelu. Pokud editor požádá o úpravu, spisovatel a editor spustí další běh.

Pokud editor vrátí neplatný JSON nebo nerozpoznané rozhodnutí, back-end odešle chybu, místo aby předpokládal, že je článek schválen.

> **Řešení potíží:** Pokud se místo UI zobrazí odpověď JSON, ujistěte se, že používáte aktualizovaný `main.py` který připojuje statické soubory. Koncový bod `/api/article` funguje i nadále na původní cestě; připojení statických souborů obsluhuje UI na všech ostatních trasách.

**Jak to funguje:** Aktualizovaný `main.py` přidává na konec jediný řádek:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Ten obsluhuje každý soubor z `zava-creative-writer-local/ui/` jako statický prostředek, přičemž `index.html` slouží jako výchozí dokument. Trasa `/api/article` POST je zaregistrována před připojením statických souborů, takže má přednost.

---

### Cvičení 2: Přidání webového serveru do varianty JavaScript

Varianta JavaScriptu je nyní aplikací CLI (`main.mjs`). Nový soubor `server.mjs`, zpřístupňuje stejné moduly agentů prostřednictvím serveru HTTP a obsluhuje sdílené UI.

**2.1** Přejděte do adresáře JavaScriptu a nainstalujte závislosti:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Spusťte webový server:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Mělo by se zobrazit:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Otevřete `http://localhost:3000` v prohlížeči a klikněte na **Generate Article**. Back-end JavaScriptu obsluhuje stejné UI; porovnejte jeho stavové zprávy s Pythonovým back-endem.

**Prostudujte kód:** Otevřete `server.mjs` a všimněte si těchto důležitých vzorů:

- **Obsluha statických souborů** používá vestavěné moduly Node.js `http`, `fs`, a `path` bez nutnosti externího frameworku.
- **Ochrana před průchodem cestou** normalizuje požadovanou cestu a ověřuje, že zůstává v rámci adresáře `ui/` .
- **Streamování NDJSON** používá pomocnou funkci `sendLine()` která serializuje každý objekt, odstraňuje interní nové řádky a přidává na konec nový řádek.
- **Orchestrace agentů** znovu používá stávající moduly `researcher.mjs`, `product.mjs`, `writer.mjs`, a `editor.mjs` beze změn.

<details>
<summary>Klíčová ukázka ze souboru server.mjs</summary>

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

### Cvičení 3: Přidání minimalistického API do varianty C# #

Varianta C# je nyní konzolovou aplikací. Nový projekt `csharp-web`, zpřístupňuje stejný proces jako webovou službu pomocí minimalistických API ASP.NET Core.

**3.1** Přejděte do webového projektu C# a obnovte balíčky:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Spusťte webový server:

```bash
dotnet run
```

```powershell
dotnet run
```

Mělo by se zobrazit:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Otevřete `http://localhost:5000` v prohlížeči a klikněte na **Generate Article**.

**Prostudujte kód:** Otevřete `Program.cs` v adresáři `csharp-web` a všimněte si:

- Soubor projektu používá `Microsoft.NET.Sdk.Web` místo `Microsoft.NET.Sdk`, čímž přidává podporu ASP.NET Core.
- Statické soubory se obsluhují prostřednictvím `UseDefaultFiles` a `UseStaticFiles` odkazují na sdílený adresář `ui/` .
- Koncový bod `/api/article` zapisuje řádky NDJSON přímo do `HttpContext.Response` a po každém řádku provádí vyprázdnění vyrovnávací paměti, aby streamování probíhalo v reálném čase.
- Veškerá logika agentů (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) je stejná jako v konzolové verzi.

<details>
<summary>Klíčová ukázka z projektu csharp-web/Program.cs</summary>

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

### Cvičení 4: Prozkoumání odznaků stavu agentů

Nyní, když jste prozkoumali UI, podívejte se, jak front-end aktualizuje odznaky stavu. Skutečný průběh závisí na tom, zda back-end a model úspěšně dokončí práci a zda se úspěšně dokončí stream.

**4.1** Otevřete `zava-creative-writer-local/ui/app.js` v editoru.

**4.2** Najděte funkci `handleMessage()` . Všimněte si, jak mapuje typy zpráv na aktualizace DOM:

| Typ zprávy | Akce v UI |
|-------------|-----------|
| `message` obsahující „researcher“ | Nastaví odznak Researcher na „Running“ |
| `researcher` | Nastaví odznak Researcher na „Done“ a vyplní panel Research Results |
| `marketing` | Nastaví odznak Product Search na „Done“ a vyplní panel Product Matches |
| `writer` s `data.start` | Nastaví odznak Writer na „Running“ a vymaže výstup článku |
| `partial` | Připojí text tokenu k výstupu článku |
| `writer` s `data.complete` | Nastaví odznak Writer na „Done“ |
| `editor` | Nastaví odznak Editor na „Done“ a vyplní panel Editor Feedback |

**4.3** Pod článkem otevřete sbalitelné panely „Research Results“, „Product Matches“ a „Editor Feedback“ a prohlédněte si nezpracovaný JSON vytvořený jednotlivými agenty.

---

### Cvičení 5: Úprava UI (Rozšiřující úkol)

Vyzkoušejte jedno nebo více z těchto vylepšení:

**5.1 Přidání počtu slov.** Po dokončení práce agenta Writer zobrazte pod výstupním panelem počet slov článku. Můžete ho vypočítat v `handleMessage` když `type === "writer"` a `data.complete` mají hodnotu true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Přidání indikátoru opakování.** Když editor požádá o úpravu, proces se spustí znovu. Zobrazte v panelu stavu banner „Revision 1“ nebo „Revision 2“. Sledujte zprávu `message` typu obsahující „Revision“ a aktualizujte nový prvek DOM.

**5.3 Tmavý režim.** Přidejte přepínací tlačítko a třídu `.dark` do `<body>`. Přepište barvy pozadí, textu a panelů v `style.css` pomocí selektoru `body.dark` .

---

## Shrnutí

| Co jste udělali | Jak |
|-------------|-----|
| Zpřístupnili UI z Pythonového back-endu | Připojili složku `ui/` pomocí `StaticFiles` ve FastAPI jako statické soubory |
| Přidali HTTP server do varianty JavaScript | Vytvořili `server.mjs` pomocí vestavěného modulu Node.js `http` modul |
| Přidáno webové API k C# variantě | Vytvořen nový `csharp-web` projekt s minimálními rozhraními API ASP.NET Core |
| Spotřebovávání streamovaného NDJSON v prohlížeči | Použito `fetch()` s `ReadableStream` a parsování JSONu po jednotlivých řádcích |
| Aktualizace uživatelského rozhraní v reálném čase | Mapování typů zpráv na aktualizace DOM (odznaky, text, sbalitelné panely) |

---

## Klíčové poznatky

1. Sdílený **statický frontend** může fungovat s jakýmkoli backendem, který používá stejný streamovací protokol, což potvrzuje hodnotu vzoru API kompatibilního s OpenAI.
2. **JSON oddělený novými řádky (NDJSON)** je přímočarý streamovací formát, který nativně funguje v prohlížečovém `ReadableStream` API.
3. Varianta **v Pythonu** vyžadovala nejméně změn, protože již měla endpoint FastAPI; varianty JavaScriptu a C# vyžadovaly tenkou vrstvu HTTP.
4. Ponechání uživatelského rozhraní jako **čistého HTML/CSS/JS** eliminuje potřebu nástrojů pro sestavení, závislostí na frameworku a další složitosti pro účastníky workshopu.
5. Stejné moduly agentů (Researcher, Product, Writer, Editor) se znovu používají beze změn; mění se pouze transportní vrstva.

---

## Další četba

| Zdroj | Odkaz |
|----------|------|
| MDN: Použití čitelných streamů | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Statické soubory FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Statické soubory ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Specifikace NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Pokračujte na [část 13: Workshop dokončen](part13-workshop-complete.md) kde najdete shrnutí všeho, co jste během tohoto workshopu vytvořili.

---

[← Část 11: Volání nástrojů](part11-tool-calling.md) | [Část 13: Workshop dokončen →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->