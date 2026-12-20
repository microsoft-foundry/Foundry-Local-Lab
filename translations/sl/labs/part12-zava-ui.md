![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 12. del: Izdelava spletnega uporabniškega vmesnika za Zava Creative Writer

> **Cilj:** Dodajte spletni uporabniški vmesnik za Zava Creative Writer, da boste lahko v realnem času spremljali izvajanje večagentnega cevovoda, z značkami stanja agentov v živo in sprotnim prikazom besedila članka, vse pa bo na voljo prek enega lokalnega spletnega strežnika.

V [7. delu](part7-zava-creative-writer.md) ste raziskali Zava Creative Writer kot **aplikacijo CLI** (JavaScript, C#) in **API brez uporabniškega vmesnika** (Python). V tej vaji boste povezali skupni **osnovni HTML/CSS/JavaScript** uporabniški vmesnik z vsakim zaledjem, tako da bodo uporabniki lahko s cevovodom komunicirali prek brskalnika namesto prek terminala.

---

## Kaj se boste naučili

| Cilj | Opis |
|-----------|-------------|
| Streženje statičnih datotek iz zaledja | Priklop imenika HTML/CSS/JS ob poti API-ja |
| Obdelava pretočnega NDJSON-a v brskalniku | Uporaba Fetch API-ja z `ReadableStream` za branje JSON-a, ločenega z znaki za novo vrstico |
| Pretočna sporočila | Primerjava sporočil o napredku zaledij in njihovih znanih razlik |
| Postopne posodobitve uporabniškega vmesnika | Posodabljanje značk stanja agentov in sprotni prikaz besedila članka, žeton za žetonom |
| Dodajanje plasti HTTP aplikaciji CLI | Ovijanje obstoječe logike orkestratorja v strežnik v slogu Express (JS) ali minimalni API ASP.NET Core (C#) |

---

## Arhitektura

Uporabniški vmesnik je en nabor statičnih datotek (`index.html`, `style.css`, `app.js`) ki si ga delijo vsa tri zaledja. Vsako zaledje izpostavi isti dve poti:

![Arhitektura uporabniškega vmesnika Zava — skupni uporabniški vmesnik s tremi zaledji](../../../images/part12-architecture.svg)

| Pot | Metoda | Namen |
|-------|--------|---------|
| `/` | GET | Streže statični uporabniški vmesnik |
| `/api/article` | POST | Zažene večagentni cevovod in pretočno pošilja sporočila o napredku |

Uporabniški vmesnik pošlje telo JSON in odgovor bere kot JSON, ločen z znaki za novo vrstico (NDJSON). Obdeluje vrstice objektov s poljem `type` za posodobitev ustrezne plošče, druge vrstice JSON pa prezre:

Telo zahteve vsebuje `research`, `products`, in `assignment` besedilna polja. Čeprav zaledja nastavijo vrsto predstavnosti odgovora na `text/event-stream`, ne uporabljajo oblikovanja dogodkov Server-Sent Events (`data:` vrstice in ločila praznih vrstic).

Zaledje Python pošlje vsako sporočilo o napredku in končno polje z oceno v svoji vrstici JSON. Delovanje vseh treh zaledij ni bilo preverjeno kot enako.

| Vrsta sporočila | Pomen |
|-------------|---------|
| `message` | Posodobitev stanja (npr. »Začenjanje opravila raziskovalnega agenta ...«) |
| `researcher` | Rezultati raziskave so pripravljeni |
| `marketing` | Rezultati iskanja izdelkov so pripravljeni |
| `writer` | Pisec je začel ali končal (vsebuje `{ start: true }` ali `{ complete: true }`) |
| `partial` | En sam pretočni žeton pisca (vsebuje `{ text: "..." }`) |
| `editor` | Odločitev urednika je pripravljena |
| `error` | Prišlo je do napake |

![Usmerjanje sporočil po vrsti v brskalniku](../../../images/part12-message-types.svg)

![Zaporedje pretakanja — komunikacija med brskalnikom in zaledjem](../../../images/part12-streaming-sequence.svg)

---

## Predpogoji

- Dokončajte [7. del: Zava Creative Writer](part7-zava-creative-writer.md)
- Podprta platforma Foundry Local: Windows 11, različica 24H2 (gradnja 26100) ali novejša oziroma macOS/Linux na podprti arhitekturi. Glejte [referenco SDK-ja Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) za podrobnosti o platformah.
- Izvajalno okolje za zaledje, ki ga nameravate zagnati: **Python 3.11–3.14**, **Node.js 22 ali novejši**, ali **.SDK .NET 10**.
- Dostop do interneta in dovolj prostora na disku za prvi zagon. Vsako zaledje uporablja SDK za prenos `phi-3.5-mini` če še ni v predpomnilniku; namestitev vmesnika CLI Foundry Local ali predhodni prenos modela nista potrebna.
- Sodoben spletni brskalnik (Chrome, Edge, Firefox ali Safari)

---

## Skupni uporabniški vmesnik

Preden posežete v kodo katerega koli zaledja, si vzemite trenutek in raziščite uporabniški vmesnik, ki ga bodo uporabljale vse tri jezikovne različice. Datoteke so v `zava-creative-writer-local/ui/`:

| Datoteka | Namen |
|------|---------|
| `index.html` | Postavitev strani: obrazec za vnos, značke stanja agentov, območje za izpis članka in zložljive podrobnostne plošče |
| `style.css` | Osnovno oblikovanje z barvnimi stanji značk (čakanje, izvajanje, dokončano, napaka) |
| `app.js` | klic Fetch, `ReadableStream` bralnik vrstic in logika posodabljanja DOM-a |

> **Namig:** Odprite `index.html` neposredno v brskalniku za predogled postavitve. Za zdaj še nič ne bo delovalo, ker ni zaledja, vendar si lahko ogledate strukturo.

### Delovanje bralnika toka

Naslednji odlomek iz `app.js` bere telo odgovora po kosih in ga razdeli na mestih znakov za novo vrstico:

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

Vsako razčlenjeno sporočilo se posreduje funkciji `handleMessage()`, ki posodobi ustrezen element DOM-a glede na `msg.type`. Oglejte si celotno funkcijo v `app.js` in preverite, kako obravnava preostali medpomnilnik po koncu toka.

---

## Vaje

### Vaja 1: Zagon zaledja Python z uporabniškim vmesnikom

Različica Python (FastAPI) že ima pretočno končno točko API-ja. Edina sprememba je priklop mape `ui/` kot statičnih datotek.

**1.1** Pomaknite se do imenika API-ja Python in namestite odvisnosti:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Zaženite strežnik:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** V brskalniku odprite `http://localhost:8000`. Prikazati bi se moral uporabniški vmesnik Zava Creative Writer s tremi besedilnimi polji in gumbom »Ustvari članek«.

**1.4** Kliknite **Ustvari članek** s privzetimi vrednostmi. Opazujte spremembe stanja agentov in besedilo članka na izhodni plošči. Če urednik zahteva popravke, se pisec in urednik znova zaženeta.

Če urednik vrne neveljaven JSON ali neprepoznano odločitev, zaledje pošlje napako, namesto da bi domnevalo, da je članek odobren.

> **Odpravljanje težav:** Če se namesto uporabniškega vmesnika prikaže odgovor JSON, preverite, ali uporabljate posodobljeno datoteko `main.py` ki priklopi statične datoteke. Končna točka `/api/article` še vedno deluje na prvotni poti; priklop statičnih datotek streže uporabniški vmesnik na vseh drugih poteh.

**Kako deluje:** Posodobljena datoteka `main.py` na dno doda eno samo vrstico:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

S tem se vsaka datoteka iz `zava-creative-writer-local/ui/` streže kot statično sredstvo, pri čemer je `index.html` privzeti dokument. Pot `/api/article` POST je registrirana pred priklopom statičnih datotek, zato ima prednost.

---

### Vaja 2: Dodajanje spletnega strežnika različici JavaScript

Različica JavaScript je trenutno aplikacija CLI (`main.mjs`). Nova datoteka `server.mjs`, iste module agentov ovije v strežnik HTTP in streže skupni uporabniški vmesnik.

**2.1** Pomaknite se do imenika JavaScript in namestite odvisnosti:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Zaženite spletni strežnik:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Prikazati bi se moralo:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Odprite `http://localhost:3000` v brskalniku in kliknite **Ustvari članek**. Zaledje JavaScript streže isti uporabniški vmesnik; primerjajte njegova sporočila o stanju s sporočili zaledja Python.

**Preučite kodo:** Odprite `server.mjs` in bodite pozorni na ključne vzorce:

- **Streženje statičnih datotek** uporablja vgrajena orodja Node.js `http`, `fs`, in `path` module brez potrebe po zunanjem ogrodju.
- **Zaščita pred prečkanjem poti** normalizira zahtevano pot in preveri, ali ostane znotraj imenika `ui/` .
- **Pretakanje NDJSON** uporablja pomožno funkcijo `sendLine()` ki serializira vsak objekt, odstrani notranje znake za novo vrstico in doda končni znak za novo vrstico.
- **Orkestracija agentov** znova uporablja obstoječe module `researcher.mjs`, `product.mjs`, `writer.mjs`, in `editor.mjs` nespremenjene.

<details>
<summary>Ključni odlomek iz datoteke server.mjs</summary>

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

### Vaja 3: Dodajanje minimalnega API-ja v C# različico

Različica C# je trenutno konzolna aplikacija. Nov projekt `csharp-web`, uporablja minimalne API-je ASP.NET Core za izpostavitev istega cevovoda kot spletne storitve.

**3.1** Pomaknite se do spletnega projekta C# in obnovite pakete:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Zaženite spletni strežnik:

```bash
dotnet run
```

```powershell
dotnet run
```

Prikazati bi se moralo:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Odprite `http://localhost:5000` v brskalniku in kliknite **Ustvari članek**.

**Preučite kodo:** Odprite `Program.cs` v imeniku `csharp-web` in bodite pozorni na naslednje:

- Projektna datoteka uporablja `Microsoft.NET.Sdk.Web` namesto `Microsoft.NET.Sdk`, kar doda podporo za ASP.NET Core.
- Statične datoteke se strežejo prek `UseDefaultFiles` in `UseStaticFiles` kažeta na skupni imenik `ui/` .
- Končna točka `/api/article` zapisuje vrstice NDJSON neposredno v `HttpContext.Response` in po vsaki vrstici izprazni medpomnilnik za sprotno pretakanje.
- Vsa logika agentov (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) je enaka kot v konzolni različici.

<details>
<summary>Ključni odlomek iz projekta csharp-web/Program.cs</summary>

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

### Vaja 4: Raziskovanje značk stanja agentov

Zdaj, ko ste raziskali uporabniški vmesnik, si oglejte, kako sprednji del posodablja značke stanja. Dejanski napredek je odvisen od uspešnega delovanja zaledja, modela in toka.

**4.1** Odprite `zava-creative-writer-local/ui/app.js` v urejevalniku.

**4.2** Poiščite funkcijo `handleMessage()` . Opazujte, kako preslika vrste sporočil v posodobitve DOM-a:

| Vrsta sporočila | Dejanje v uporabniškem vmesniku |
|-------------|-----------|
| `message` ki vsebuje »researcher« | Nastavi značko raziskovalca na »V teku« |
| `researcher` | Nastavi značko raziskovalca na »Dokončano« in izpolni ploščo z rezultati raziskave |
| `marketing` | Nastavi značko iskanja izdelkov na »Dokončano« in izpolni ploščo z zadetki izdelkov |
| `writer` z `data.start` | Nastavi značko pisca na »V teku« in izprazni izhod članka |
| `partial` | Doda besedilo žetona na izhod članka |
| `writer` z `data.complete` | Nastavi značko pisca na »Dokončano« |
| `editor` | Nastavi značko urednika na »Dokončano« in izpolni ploščo s povratnimi informacijami urednika |

**4.3** Pod člankom odprite zložljive plošče »Rezultati raziskave«, »Zadetki izdelkov« in »Povratne informacije urednika« ter preglejte surovi JSON, ki ga je ustvaril posamezni agent.

---

### Vaja 5: Prilagajanje uporabniškega vmesnika (Dodatni izziv)

Preizkusite eno ali več naslednjih izboljšav:

**5.1 Dodajanje števila besed.** Ko pisec konča, pod izhodno ploščo prikažite število besed v članku. Izračunate ga lahko v `handleMessage` ko `type === "writer"` in `data.complete` sta true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Dodajanje kazalnika ponovnega poskusa.** Ko urednik zahteva popravek, se cevovod znova zažene. Na plošči stanja prikažite pasico »Popravek 1« ali »Popravek 2«. Poslušajte za vrsto `message` ki vsebuje »Revision«, in posodobite nov element DOM-a.

**5.3 Temni način.** Dodajte preklopni gumb in razred `.dark` za `<body>`. V datoteki `style.css` prepišite barve ozadja, besedila in plošč z izbirnikom `body.dark` .

---

## Povzetek

| Kaj ste naredili | Kako |
|-------------|-----|
| Uporabniški vmesnik ste ponudili prek zaledja Python | Mapo `ui/` ste priklopili z `StaticFiles` v FastAPI |
| Različici JavaScript ste dodali strežnik HTTP | Ustvarili ste `server.mjs` z uporabo vgrajenega modula Node.js `http` modul |
| Dodali smo spletni API za C# izvedenko | Ustvarili smo nov `csharp-web` projekt z minimalnimi API-ji ASP.NET Core |
| V brskalniku smo uporabili pretočni NDJSON | Uporabili `fetch()` z `ReadableStream` in razčlenjevanjem JSON-a po posameznih vrsticah |
| Uporabniški vmesnik smo posodabljali sproti | Vrste sporočil smo preslikali v posodobitve DOM-a (značke, besedilo, zložljive plošče) |

---

## Ključne ugotovitve

1. Skupno **statično uporabniško ogrodje** lahko deluje s katerim koli zalednim sistemom, ki uporablja isti pretočni protokol, kar potrjuje vrednost vzorca API-ja, združljivega z OpenAI.
2. **JSON, ločen z znaki za novo vrstico (NDJSON)** je preprost pretočni format, ki ga brskalnikov `ReadableStream` API podpira neposredno.
3. Različica **za Python** je zahtevala najmanj sprememb, saj je že imela končno točko FastAPI; različici JavaScript in C# sta potrebovali tanek ovoj HTTP.
4. Če uporabniški vmesnik ohranimo kot **čisti HTML/CSS/JS** se izognemo orodjem za gradnjo, odvisnostim od ogrodij in dodatni zapletenosti za udeležence delavnice.
5. Isti moduli agentov (Raziskovalec, Produkt, Pisec, Urednik) se ponovno uporabijo brez sprememb; spremeni se samo transportna plast.

---

## Dodatno branje

| Vir | Povezava |
|----------|------|
| MDN: Uporaba berljivih tokov | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Statične datoteke FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Statične datoteke ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Specifikacija NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Nadaljujte na [13. del: Delavnica je zaključena](part13-workshop-complete.md) za povzetek vsega, kar ste ustvarili na tej delavnici.

---

[← 11. del: Klicanje orodij](part11-tool-calling.md) | [13. del: Delavnica je zaključena →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->