![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 12: Vytvorenie webového používateľského rozhrania pre Zava Creative Writer

> **Cieľ:** Pridajte do aplikácie Zava Creative Writer webové rozhranie, aby ste mohli v reálnom čase sledovať priebeh viacagentového procesu, živé stavové odznaky agentov a postupne zobrazovaný text článku, pričom všetko bude obsluhovať jeden lokálny webový server.

V [Časti 7](part7-zava-creative-writer.md) ste preskúmali aplikáciu Zava Creative Writer ako **aplikáciu CLI** (JavaScript, C#) a **API bez grafického rozhrania** (Python). V tomto laboratórnom cvičení prepojíte spoločné **čisté HTML/CSS/JavaScript** rozhranie s každým backendom, aby používatelia mohli s procesom pracovať cez prehliadač namiesto terminálu.

---

## Čo sa naučíte

| Cieľ | Opis |
|-----------|-------------|
| Poskytovať statické súbory z backendu | Pripojte adresár HTML/CSS/a JS vedľa trasy API |
| Spracúvať streamované NDJSON v prehliadači | Použiť rozhranie Fetch API s `ReadableStream` na čítanie JSON-u oddeleného znakmi nového riadka |
| Streamované správy | Porovnať správy o priebehu jednotlivých backendov a ich známe rozdiely |
| Postupné aktualizácie používateľského rozhrania | Aktualizovať stavové odznaky agentov a streamovať text článku po jednotlivých tokenoch |
| Pridať do aplikácie CLI vrstvu HTTP | Zabaliť existujúcu logiku orchestrátora do servera v štýle Express (JS) alebo minimalistického rozhrania API ASP.NET Core (C#) |

---

## Architektúra

Používateľské rozhranie tvorí jedna sada statických súborov (`index.html`, `style.css`, `app.js`) spoločná pre všetky tri backendy. Každý backend poskytuje rovnaké dve trasy:

![Architektúra Zava UI — spoločné používateľské rozhranie s tromi backendmi](../../../images/part12-architecture.svg)

| Trasa | Metóda | Účel |
|-------|--------|---------|
| `/` | GET | Poskytuje statické používateľské rozhranie |
| `/api/article` | POST | Spustí viacagentový proces a streamuje správy o jeho priebehu |

Používateľské rozhranie odošle telo požiadavky vo formáte JSON a číta odpoveď ako JSON oddelený znakmi nového riadka (NDJSON). Spracúva riadky s objektmi, ktoré obsahujú `type` pole na aktualizáciu správneho panela, a ostatné riadky JSON ignoruje:

Telo požiadavky obsahuje `research`, `products`a `assignment` reťazcové polia. Hoci backendy nastavia typ média odpovede na `text/event-stream`, nepoužívajú formátovanie Server-Sent Events (`data:` riadky a oddeľovače prázdnych riadkov).

Backend Pythonu odosiela každú správu o priebehu a konečné pole vyhodnotenia na samostatnom riadku JSON. Nie je overené, že všetky tri backendy sa správajú rovnako.

| Typ správy | Význam |
|-------------|---------|
| `message` | Aktualizácia stavu (napr. „Spúšťa sa úloha výskumného agenta...“) |
| `researcher` | Výsledky výskumu sú pripravené |
| `marketing` | Výsledky vyhľadávania produktov sú pripravené |
| `writer` | Spisovateľ sa spustil alebo dokončil (obsahuje `{ start: true }` alebo `{ complete: true }`) |
| `partial` | Jeden streamovaný token od spisovateľa (obsahuje `{ text: "..." }`) |
| `editor` | Verdikt editora je pripravený |
| `error` | Vyskytla sa chyba |

![Smerovanie typov správ v prehliadači](../../../images/part12-message-types.svg)

![Postupnosť streamovania — komunikácia medzi prehliadačom a backendom](../../../images/part12-streaming-sequence.svg)

---

## Predpoklady

- Dokončite [Časť 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Podporovaná platforma Foundry Local: Windows 11, verzia 24H2 (zostava 26100) alebo novšia, prípadne macOS/Linux na podporovanej architektúre. Pozrite si [referenčnú príručku Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) s podrobnosťami o platformách.
- Runtime pre backend, ktorý plánujete spustiť: **Python 3.11–3.14**, **Node.js 22 alebo novší**, alebo **.SDK .NET 10**.
- Prístup na internet a dostatok miesta na disku pri prvom spustení. Každý backend používa SDK na stiahnutie `phi-3.5-mini` , ak ešte nie je uložený vo vyrovnávacej pamäti; nie je potrebné inštalovať Foundry Local CLI ani vopred sťahovať model.
- Moderný webový prehliadač (Chrome, Edge, Firefox alebo Safari)

---

## Spoločné používateľské rozhranie

Skôr než začnete upravovať kód backendu, prezrite si používateľské rozhranie, ktoré budú používať všetky tri jazykové varianty. Súbory sa nachádzajú v `zava-creative-writer-local/ui/`:

| Súbor | Účel |
|------|---------|
| `index.html` | Rozloženie stránky: vstupný formulár, stavové odznaky agentov, oblasť výstupu článku a rozbaľovacie panely s podrobnosťami |
| `style.css` | Jednoduché štýlovanie so stavmi farebných odznakov (čakanie, spustené, dokončené, chyba) |
| `app.js` | Volanie Fetch, `ReadableStream` čítačka riadkov a logika aktualizácie DOM |

> **Tip:** Otvorte `index.html` priamo v prehliadači a prezrite si rozloženie. Zatiaľ nebude nič fungovať, pretože nemáte backend, ale môžete si pozrieť štruktúru.

### Ako funguje čítačka streamu

Nasledujúca ukážka z `app.js` číta telo odpovede po častiach a rozdeľuje ho na hraniciach riadkov:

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

Každá analyzovaná správa sa odošle funkcii `handleMessage()`, ktorá aktualizuje príslušný prvok DOM podľa `msg.type`. V úplnej funkcii v `app.js` zistíte, ako po skončení streamu spracúva zvyšnú časť vyrovnávacej pamäte.

---

## Cvičenia

### Cvičenie 1: Spustenie backendu Pythonu s používateľským rozhraním

Variant Pythonu (FastAPI) už obsahuje streamovaný koncový bod API. Jedinou zmenou je pripojenie priečinka `ui/` ako statických súborov.

**1.1** Prejdite do adresára API pre Python a nainštalujte závislosti:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Spustite server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Otvorte v prehliadači adresu `http://localhost:8000`. Zobrazí sa používateľské rozhranie Zava Creative Writer s tromi textovými poľami a tlačidlom „Generate Article“.

**1.4** Kliknite na **Generate Article** s predvolenými hodnotami. Sledujte zmeny stavov agentov a text článku vo výstupnom paneli. Ak editor požiada o úpravu, spisovateľ a editor sa spustia znova.

Ak editor vráti neplatný JSON alebo nerozpoznané rozhodnutie, backend odošle chybu namiesto predpokladu, že článok bol schválený.

> **Riešenie problémov:** Ak sa na stránke zobrazuje odpoveď JSON namiesto používateľského rozhrania, skontrolujte, či používate aktualizovaný `main.py` s pripojenými statickými súbormi. Koncový bod `/api/article` naďalej funguje na svojej pôvodnej ceste; pripojenie statických súborov poskytuje používateľské rozhranie na všetkých ostatných trasách.

**Ako to funguje:** Aktualizovaný `main.py` pridáva na koniec jeden riadok:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Týmto sa všetky súbory z `zava-creative-writer-local/ui/` poskytujú ako statické zdroje, pričom `index.html` je predvoleným dokumentom. Trasa `/api/article` POST sa zaregistruje pred pripojením statických súborov, takže má prednosť.

---

### Cvičenie 2: Pridanie webového servera do variantu JavaScript

Variant JavaScript je momentálne aplikácia CLI (`main.mjs`). Nový súbor `server.mjs`, sprístupňuje tie isté agentové moduly cez server HTTP a poskytuje spoločné používateľské rozhranie.

**2.1** Prejdite do adresára JavaScript a nainštalujte závislosti:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Spustite webový server:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Mala by sa zobraziť správa:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Otvorte `http://localhost:3000` v prehliadači a kliknite na **Generate Article**. Backend JavaScriptu poskytuje rovnaké používateľské rozhranie; porovnajte jeho stavové správy so správami backendu Pythonu.

**Preskúmajte kód:** Otvorte `server.mjs` a všimnite si kľúčové postupy:

- **Poskytovanie statických súborov** používa vstavané moduly Node.js `http`, `fs`a `path` bez potreby externého frameworku.
- **Ochrana pred prechodom mimo adresára** normalizuje požadovanú cestu a overuje, či zostáva v rámci adresára `ui/` .
- **Streamovanie NDJSON** používa pomocnú funkciu `sendLine()` ktorá serializuje každý objekt, odstráni interné znaky nového riadka a pridá na koniec znak nového riadka.
- **Orchestrácia agentov** opätovne používa existujúce moduly `researcher.mjs`, `product.mjs`, `writer.mjs`a `editor.mjs` bez zmien.

<details>
<summary>Kľúčová ukážka zo súboru server.mjs</summary>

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

### Cvičenie 3: Pridanie minimalistického rozhrania API do variantu C# C

Variant C# je momentálne konzolová aplikácia. Nový projekt `csharp-web`, používa minimalistické rozhrania API ASP.NET Core na sprístupnenie rovnakého procesu ako webovej služby.

**3.1** Prejdite do webového projektu C# a obnovte balíky:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Spustite webový server:

```bash
dotnet run
```

```powershell
dotnet run
```

Mala by sa zobraziť správa:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Otvorte `http://localhost:5000` v prehliadači a kliknite na **Generate Article**.

**Preskúmajte kód:** Otvorte `Program.cs` v adresári `csharp-web` a všimnite si:

- Súbor projektu používa `Microsoft.NET.Sdk.Web` namiesto `Microsoft.NET.Sdk`, čím pridáva podporu ASP.NET Core.
- Statické súbory sa poskytujú cez `UseDefaultFiles` a `UseStaticFiles` sú nasmerované na spoločný adresár `ui/` .
- Koncový bod `/api/article` zapisuje riadky NDJSON priamo do `HttpContext.Response` a po každom riadku vykoná flush na zabezpečenie streamovania v reálnom čase.
- Všetka logika agentov (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) je rovnaká ako v konzolovej verzii.

<details>
<summary>Kľúčová ukážka zo súboru csharp-web/Program.cs</summary>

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

### Cvičenie 4: Preskúmanie stavových odznakov agentov

Teraz, keď ste preskúmali používateľské rozhranie, pozrite sa, ako sa v ňom aktualizujú stavové odznaky. Skutočný priebeh závisí od úspešného dokončenia backendu, modelu a streamu.

**4.1** Otvorte `zava-creative-writer-local/ui/app.js` vo svojom editore.

**4.2** Nájdite funkciu `handleMessage()` . Všimnite si, ako mapuje typy správ na aktualizácie DOM:

| Typ správy | Akcia v používateľskom rozhraní |
|-------------|-----------|
| `message` obsahujúca „researcher“ | Nastaví odznak výskumníka na „Spustený“ |
| `researcher` | Nastaví odznak výskumníka na „Dokončený“ a vyplní panel Výsledky výskumu |
| `marketing` | Nastaví odznak vyhľadávania produktov na „Dokončený“ a vyplní panel Nájd ené produkty |
| `writer` s `data.start` | Nastaví odznak spisovateľa na „Spustený“ a vymaže výstup článku |
| `partial` | Pridá text tokenu do výstupu článku |
| `writer` s `data.complete` | Nastaví odznak spisovateľa na „Dokončený“ |
| `editor` | Nastaví odznak editora na „Dokončený“ a vyplní panel Spätná väzba editora |

**4.3** Otvorte pod článkom rozbaľovacie panely „Výsledky výskumu“, „Nájdené produkty“ a „Spätná väzba editora“ a prezrite si nespracovaný JSON vytvorený jednotlivými agentmi.

---

### Cvičenie 5: Prispôsobenie používateľského rozhrania (Rozširujúce cvičenie)

Vyskúšajte jedno alebo viac z týchto vylepšení:

**5.1 Pridanie počtu slov.** Po dokončení práce spisovateľa zobrazte pod výstupným panelom počet slov v článku. Môžete ho vypočítať v `handleMessage` keď `type === "writer"` a `data.complete` je pravdivé:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Pridanie indikátora opakovania.** Keď editor požiada o úpravu, proces sa spustí znova. Zobrazte na paneli stavu banner „Úprava 1“ alebo „Úprava 2“. Zachytávajte správy typu `message` obsahujúce „Revision“ a aktualizujte nový prvok DOM.

**5.3 Tmavý režim.** Pridajte prepínacie tlačidlo a triedu `.dark` do `<body>`. Prepíšte farby pozadia, textu a panelov v `style.css` pomocou selektora `body.dark` .

---

## Zhrnutie

| Čo ste urobili | Ako |
|-------------|-----|
| Poskytli ste používateľské rozhranie z backendu Pythonu | Pripojili ste priečinok `ui/` pomocou `StaticFiles` v FastAPI |
| Pridali ste variantu JavaScript server HTTP | Vytvorili ste `server.mjs` pomocou vstavaného modulu Node.js `http` modul |
| Pridanie webového API do C# variantu | Vytvorený nový `csharp-web` projekt s minimálnymi rozhraniami API ASP.NET Core |
| Spracovanie streamovaného NDJSON v prehliadači | Použilo `fetch()` s `ReadableStream` a parsovaním JSON po jednotlivých riadkoch |
| Aktualizácia používateľského rozhrania v reálnom čase | Mapovanie typov správ na aktualizácie DOM (odznaky, text, rozbaľovacie panely) |

---

## Kľúčové poznatky

1. Zdieľané **statické používateľské rozhranie** môže fungovať s akýmkoľvek backendom, ktorý používa rovnaký streamovací protokol, čo potvrdzuje prínos vzoru API kompatibilného s OpenAI.
2. **JSON oddelený znakmi nového riadka (NDJSON)** je jednoduchý streamovací formát, ktorý natívne funguje s rozhraním API prehliadača `ReadableStream` API.
3. Variant **Python** vyžadoval najmenej zmien, pretože už mal koncový bod FastAPI; varianty JavaScriptu a C# potrebovali tenkú HTTP vrstvu.
4. Ponechanie používateľského rozhrania v podobe **čistého HTML/CSS/JS** eliminuje potrebu nástrojov na zostavovanie, závislostí od frameworkov a ďalšej zložitosti pre účastníkov workshopu.
5. Rovnaké moduly agentov (Výskumník, Produkt, Autor, Redaktor) sa opätovne používajú bez úprav; mení sa iba transportná vrstva.

---

## Ďalšie čítanie

| Zdroj | Odkaz |
|----------|------|
| MDN: Používanie čitateľných streamov | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Statické súbory vo FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Statické súbory v ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Špecifikácia NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Pokračujte na [Časť 13: Workshop dokončený](part13-workshop-complete.md) kde nájdete súhrn všetkého, čo ste počas tohto workshopu vytvorili.

---

[← Časť 11: Volanie nástrojov](part11-tool-calling.md) | [Časť 13: Workshop dokončený →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->