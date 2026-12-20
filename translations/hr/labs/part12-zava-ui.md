![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 12. dio: Izrada web-sučelja za Zava Creative Writer

> **Cilj:** Dodajte web-sučelju Zava Creative Writer sučelje koje se prikazuje u pregledniku kako biste mogli pratiti izvođenje višestrukog agentskog procesa u stvarnom vremenu, uz značke statusa agenata uživo i tekst članka koji se postupno prikazuje, a sve se poslužuje s jednog lokalnog web-poslužitelja.

U [7. dijelu](part7-zava-creative-writer.md) istražili ste Zava Creative Writer kao **CLI aplikaciju** (JavaScript, C#) i kao **API bez grafičkog sučelja** (Python). U ovoj ćete vježbi povezati zajedničko **HTML/CSS/JavaScript sučelje** sa svakim pozadinskim sustavom kako bi korisnici mogli komunicirati s procesom putem preglednika umjesto terminala.

---

## Što ćete naučiti

| Cilj | Opis |
|-----------|-------------|
| Posluživanje statičkih datoteka iz pozadinskog sustava | Povezati HTML/CSS/i JS direktorij uz API rutu |
| Obrada NDJSON-a u streamu u pregledniku | Upotrijebiti Fetch API s `ReadableStream` za čitanje JSON-a razdvojenog znakom novog retka |
| Poruke u streamu | Usporediti poruke o napretku pozadinskih sustava i njihove poznate razlike |
| Postupna ažuriranja sučelja | Ažurirati značke statusa agenata i prikazivati tekst članka token po token |
| Dodavanje HTTP sloja CLI aplikaciji | Obuhvatiti postojeću logiku orkestracije poslužiteljem nalik Expressu (JS) ili minimalnim API-jem ASP.NET Core (C##) |

---

## Arhitektura

Sučelje čini skup statičkih datoteka (`index.html`, `style.css`, `app.js`) koje dijele sva tri pozadinska sustava. Svaki pozadinski sustav izlaže iste dvije rute:

![Arhitektura Zava UI-ja — zajedničko sučelje s tri pozadinska sustava](../../../images/part12-architecture.svg)

| Ruta | Metoda | Namjena |
|-------|--------|---------|
| `/` | GET | Poslužuje statičko sučelje |
| `/api/article` | POST | Pokreće višestruki agentski proces i šalje poruke o napretku u streamu |

Sučelje šalje JSON tijelo zahtjeva i čita odgovor kao JSON razdvojen znakom novog retka (NDJSON). Obrađuje retke objekata koji sadrže polje `type` za ažuriranje odgovarajućeg panela, a ostale JSON retke zanemaruje:

Tijelo zahtjeva sadrži polja `research`, `products`i `assignment` . Iako pozadinski sustavi postavljaju vrstu medija odgovora na `text/event-stream`, ne koriste uokvirivanje Server-Sent Events (`data:` retke i razdjelnike praznih redaka).

Pozadinski sustav Python šalje svaku poruku o napretku i konačni niz rezultata evaluacije u zasebnom JSON retku. Nije potvrđeno da se sva tri pozadinska sustava ponašaju jednako.

| Vrsta poruke | Značenje |
|-------------|---------|
| `message` | Ažuriranje statusa (npr. „Pokreće se zadatak agenta istraživača...”) |
| `researcher` | Rezultati istraživanja su spremni |
| `marketing` | Rezultati pretraživanja proizvoda su spremni |
| `writer` | Pisac je započeo ili završio rad (sadrži `{ start: true }` ili `{ complete: true }`) |
| `partial` | Jedan token pisca prenesen u streamu (sadrži `{ text: "..." }`) |
| `editor` | Presuda urednika je spremna |
| `error` | Došlo je do pogreške |

![Usmjeravanje vrsta poruka u pregledniku](../../../images/part12-message-types.svg)

![Redoslijed slanja u streamu — komunikacija preglednika s pozadinskim sustavom](../../../images/part12-streaming-sequence.svg)

---

## Preduvjeti

- Dovršite [7. dio: Zava Creative Writer](part7-zava-creative-writer.md)
- Podržana platforma za Foundry Local: Windows 11, verzija 24H2 (međuverzija 26100) ili novija, ili macOS/Linux na podržanoj arhitekturi. Pojedinosti o platformama potražite u [referentnom priručniku za Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .
- Okruženje za izvođenje pozadinskog sustava koji namjeravate pokrenuti: **Python 3.11–3.14**, **Node.js 22 ili noviji**, ili **.NET 10 SDK**.
- Pristup internetu i dovoljno prostora na disku za prvo pokretanje. Svaki pozadinski sustav koristi SDK za preuzimanje `phi-3.5-mini` ako već nije u predmemoriji; nije potrebno instalirati Foundry Local CLI ni unaprijed preuzeti model.
- Moderan web-preglednik (Chrome, Edge, Firefox ili Safari)

---

## Zajedničko sučelje

Prije nego što promijenite kôd pozadinskog sustava, istražite sučelje koje će se koristiti u svim trima jezičnim stazama. Datoteke se nalaze u `zava-creative-writer-local/ui/`:

| Datoteka | Namjena |
|------|---------|
| `index.html` | Raspored stranice: obrazac za unos, značke statusa agenata, područje izlaza članka i sklopivi paneli s pojedinostima |
| `style.css` | Minimalno oblikovanje s bojama znački statusa (na čekanju, u tijeku, dovršeno, pogreška) |
| `app.js` | poziv Fetch, `ReadableStream` čitač redaka i logika ažuriranja DOM-a |

> **Savjet:** Otvorite `index.html` izravno u pregledniku da biste vidjeli pretpregled rasporeda. Zasad ništa neće raditi jer nema pozadinskog sustava, ali možete vidjeti strukturu.

### Kako funkcionira čitač toka

Sljedeći isječak iz `app.js` čita tijelo odgovora dio po dio i razdvaja ga na granicama novih redaka:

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

Svaka raščlanjena poruka prosljeđuje se funkciji `handleMessage()`, koja ažurira odgovarajući element DOM-a na temelju `msg.type`. Pročitajte cijelu funkciju u `app.js` da biste vidjeli kako obrađuje preostali međuspremnik nakon završetka toka.

---

## Vježbe

### Vježba 1: Pokretanje pozadinskog sustava Python sa sučeljem

Varijanta u Pythonu (FastAPI) već ima krajnju točku API-ja za prijenos u streamu. Jedina je promjena povezivanje `ui/` mape kao statičkih datoteka.

**1.1** Otvorite direktorij Python API-ja i instalirajte ovisnosti:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Pokrenite poslužitelj:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Otvorite preglednik na adresi `http://localhost:8000`. Trebali biste vidjeti sučelje Zava Creative Writer s trima tekstnim poljima i gumbom „Generiraj članak”.

**1.4** Kliknite **Generiraj članak** uz zadane vrijednosti. Pratite promjene statusa agenata i tekst članka na izlaznom panelu. Ako urednik zatraži izmjenu, pisac i urednik ponovno će se pokrenuti.

Ako urednik vrati nevažeći JSON ili neprepoznatu odluku, pozadinski sustav šalje pogrešku umjesto da pretpostavi kako je članak odobren.

> **Otklanjanje poteškoća:** Ako se na stranici prikazuje JSON odgovor umjesto sučelja, provjerite pokrećete li ažurirani `main.py` koji povezuje statičke datoteke. Krajnja točka `/api/article` i dalje je dostupna na izvornoj putanji; povezivanje statičkih datoteka poslužuje sučelje na svim ostalim rutama.

**Kako to funkcionira:** Ažurirani `main.py` dodaje jedan redak na dno:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Tako se svaka datoteka iz `zava-creative-writer-local/ui/` poslužuje kao statička datoteka, a `index.html` se koristi kao zadani dokument. Ruta `/api/article` POST registrira se prije povezivanja statičkih datoteka pa ima prednost.

---

### Vježba 2: Dodavanje web-poslužitelja varijanti JavaScript

Varijanta JavaScript trenutačno je CLI aplikacija (`main.mjs`). Nova datoteka `server.mjs`, obuhvaća iste module agenata HTTP poslužiteljem i poslužuje zajedničko sučelje.

**2.1** Otvorite direktorij JavaScript i instalirajte ovisnosti:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Pokrenite web-poslužitelj:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Trebali biste vidjeti:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Otvorite `http://localhost:3000` u pregledniku i kliknite **Generiraj članak**. Pozadinski sustav JavaScript poslužuje isto sučelje; usporedite njegove poruke o statusu s onima iz pozadinskog sustava Python.

**Proučite kôd:** Otvorite `server.mjs` i obratite pozornost na glavne obrasce:

- **Posluživanje statičkih datoteka** koristi ugrađene module Node.js `http`, `fs`, i `path` module bez potrebe za vanjskim okvirom.
- **Zaštita od prolaska kroz putanje** normalizira traženu putanju i provjerava ostaje li unutar direktorija `ui/` .
- **NDJSON u streamu** koristi pomoćnu funkciju `sendLine()` koja serijalizira svaki objekt, uklanja unutarnje nove retke i dodaje završni novi redak.
- **Orkestracija agenata** ponovno upotrebljava postojeće module `researcher.mjs`, `product.mjs`, `writer.mjs`, i `editor.mjs` bez izmjena.

<details>
<summary>Ključni isječak iz server.mjs</summary>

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

### Vježba 3: Dodavanje minimalnog API-ja varijanti C# varijanta

Varijanta C# trenutačno je konzolna aplikacija. Novi projekt `csharp-web`, koristi minimalne API-je ASP.NET Core za izlaganje istog procesa kao web-usluge.

**3.1** Dođite do web-projekta za C# i vratite pakete:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Pokrenite web-poslužitelj:

```bash
dotnet run
```

```powershell
dotnet run
```

Trebali biste vidjeti:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Otvorite `http://localhost:5000` u pregledniku i kliknite **Generiraj članak**.

**Proučite kôd:** Otvorite `Program.cs` u direktoriju `csharp-web` i obratite pozornost na sljedeće:

- Datoteka projekta koristi `Microsoft.NET.Sdk.Web` umjesto `Microsoft.NET.Sdk`, čime se dodaje podrška za ASP.NET Core.
- Statičke datoteke poslužuju se putem `UseDefaultFiles` i `UseStaticFiles` usmjerene na zajednički direktorij `ui/` .
- Krajnja točka `/api/article` izravno zapisuje NDJSON retke u `HttpContext.Response` i prazni međuspremnik nakon svakog retka radi prijenosa u stvarnom vremenu.
- Sva logika agenata (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) ista je kao u konzolnoj verziji.

<details>
<summary>Ključni isječak iz csharp-web/Program.cs</summary>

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

### Vježba 4: Istraživanje znački statusa agenata

Sad kad ste istražili sučelje, pogledajte kako ono ažurira značke statusa. Stvarni napredak ovisi o uspješnom dovršetku pozadinskog sustava, modela i toka.

**4.1** Otvorite `zava-creative-writer-local/ui/app.js` u uređivaču.

**4.2** Pronađite funkciju `handleMessage()` . Obratite pozornost na to kako preslikava vrste poruka u ažuriranja DOM-a:

| Vrsta poruke | Radnja u sučelju |
|-------------|-----------|
| `message` koja sadrži „researcher” | Postavlja značku istraživača na „U tijeku” |
| `researcher` | Postavlja značku istraživača na „Dovršeno” i popunjava panel s rezultatima istraživanja |
| `marketing` | Postavlja značku pretraživanja proizvoda na „Dovršeno” i popunjava panel s pronađenim proizvodima |
| `writer` s `data.start` | Postavlja značku pisca na „U tijeku” i briše izlaz članka |
| `partial` | Dodaje tekst tokena na izlaz članka |
| `writer` s `data.complete` | Postavlja značku pisca na „Dovršeno” |
| `editor` | Postavlja značku urednika na „Dovršeno” i popunjava panel s povratnim informacijama urednika |

**4.3** Otvorite sklopive panele „Rezultati istraživanja”, „Pronađeni proizvodi” i „Povratne informacije urednika” ispod članka kako biste pregledali sirovi JSON koji je proizveo svaki agent.

---

### Vježba 5: Prilagodba sučelja (Dodatni izazov)

Isprobajte jedno ili više sljedećih poboljšanja:

**5.1 Dodajte broj riječi.** Nakon što pisac završi, prikažite broj riječi članka ispod izlaznog panela. Možete ga izračunati u `handleMessage` kada su `type === "writer"` i `data.complete` istiniti:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Dodajte pokazatelj ponovnog pokušaja.** Kad urednik zatraži izmjenu, proces se ponovno pokreće. Prikažite natpis „Izmjena 1” ili „Izmjena 2” na panelu statusa. Osluškujte vrstu `message` koja sadrži „Revision” i ažurirajte novi element DOM-a.

**5.3 Tamni način rada.** Dodajte gumb za prebacivanje i klasu `.dark` elementu `<body>`. Nadjačajte boje pozadine, teksta i panela u `style.css` pomoću selektora `body.dark` .

---

## Sažetak

| Što ste napravili | Kako |
|-------------|-----|
| Poslužili sučelje iz pozadinskog sustava Python | Povezali mapu `ui/` pomoću `StaticFiles` u FastAPI-ju |
| Dodali HTTP poslužitelj varijanti JavaScript | Izradili `server.mjs` pomoću ugrađenog modula Node.js `http` modula |
| Dodali smo web API za C# varijantu | Izradili smo novi `csharp-web` projekt s minimalnim API-jima ASP.NET Core |
| Obradili smo NDJSON tok u pregledniku | Upotrijebili smo `fetch()` s `ReadableStream` i raščlambom JSON-a redak po redak |
| Ažurirali smo korisničko sučelje u stvarnom vremenu | Preslikali smo vrste poruka u ažuriranja DOM-a (bedževe, tekst i sklopive panele) |

---

## Ključne napomene

1. Zajedničko **sučelje za web** može raditi s bilo kojom pozadinskom uslugom koja koristi isti protokol za streaming, čime se potvrđuje vrijednost obrasca API-ja kompatibilnog s OpenAI-jem.
2. **JSON razdvojen novim redovima (NDJSON)** jednostavan je format za streaming koji izvorno podržava preglednik `ReadableStream` API.
3. Varijanta **Python** zahtijevala je najmanje izmjena jer već ima krajnju točku FastAPI; varijante JavaScript i C# zahtijevale su tanki HTTP omotač.
4. Zadržavanje korisničkog sučelja na **čistom HTML/CSS/JS-u** izbjegava alate za izgradnju, ovisnosti o radnim okvirima i dodatnu složenost za polaznike radionice.
5. Isti moduli agenata (Researcher, Product, Writer, Editor) ponovno se upotrebljavaju bez izmjena; mijenja se samo prijenosni sloj.

---

## Dodatno štivo

| Resurs | Poveznica |
|----------|------|
| MDN: Upotreba čitljivih tokova | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Statičke datoteke FastAPI-ja | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Statičke datoteke ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Specifikacija NDJSON-a | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Nastavite na [13. dio: Radionica je završena](part13-workshop-complete.md) za sažetak svega što ste izradili tijekom ove radionice.

---

[← 11. dio: Pozivanje alata](part11-tool-calling.md) | [13. dio: Radionica je završena →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->