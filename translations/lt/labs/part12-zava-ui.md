![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 12 dalis. „Zava Creative Writer“ žiniatinklio sąsajos kūrimas

> **Tikslas:** Pridėkite „Zava Creative Writer“ naršyklės sąsają, kad galėtumėte realiuoju laiku stebėti kelių agentų konvejerio veikimą: matyti tiesiogines agentų būsenų žymas ir srautiniu būdu gaunamą straipsnio tekstą. Visa tai teiks vienas vietinis žiniatinklio serveris.

7 dalyje [7 dalyje](part7-zava-creative-writer.md) išbandėte „Zava Creative Writer“ kaip **CLI programą** („JavaScript“, „C“#) ir kaip **galinę API** („Python“). Šioje praktinėje užduotyje prie kiekvienos galinės dalies prijungsite bendrą **vanilla HTML/CSS/JavaScript** sąsają, kad naudotojai galėtų sąveikauti su konvejeriu naršyklėje, o ne terminale.

---

## Ko išmoksite

| Tikslas | Aprašas |
|-----------|-------------|
| Teikti statinius failus iš galinės dalies | Prijungti HTML/CSS/JS katalogą greta API maršruto |
| Naršyklėje apdoroti srautinius NDJSON duomenis | Naudoti Fetch API su `ReadableStream` eilutėmis atskirtam JSON nuskaityti |
| Srautiniai pranešimai | Palyginti galinių dalių eigos pranešimus ir žinomus jų skirtumus |
| Palaipsniui atnaujinama sąsaja | Atnaujinti agentų būsenų žymas ir srautiniu būdu rodyti straipsnio tekstą po vieną žetoną |
| Pridėti HTTP sluoksnį CLI programai | Esamą orkestravimo logiką apgaubti „Express“ tipo serveriu (JS) arba ASP.NET Core minimalia API (C#) |

---

## Architektūra

Sąsają sudaro vienas statinių failų rinkinys (`index.html`, `style.css`, `app.js`) kurį bendrai naudoja visos trys galinės dalys. Kiekviena jų teikia tuos pačius du maršrutus:

![„Zava“ sąsajos architektūra — bendra sąsaja su trimis galinėmis dalimis](../../../images/part12-architecture.svg)

| Maršrutas | Metodas | Paskirtis |
|-------|--------|---------|
| `/` | GET | Teikia statinę sąsają |
| `/api/article` | POST | Vykdo kelių agentų konvejerį ir srautiniu būdu siunčia eigos pranešimus |

Sąsaja siunčia JSON turinį ir nuskaito atsakymą kaip eilutėmis atskirtą JSON (NDJSON). Ji apdoroja objektų eilutes, kuriose yra `type` laukas, kad atnaujintų atitinkamą skydelį, o kitas JSON eilutes ignoruoja:

Užklausos turinyje yra `research`, `products`, taip pat `assignment` eilutės laukai. Nors galinės dalys nustato atsakymo medijos tipą į `text/event-stream`, jos nenaudoja „Server-Sent Events“ formatavimo (`data:` eilučių ir tuščių eilučių skirtukų).

„Python“ galinė dalis kiekvieną eigos pranešimą ir galutinį vertinimo masyvą pateikia atskiroje JSON eilutėje. Nėra patikrinta, ar visos trys galinės dalys veikia identiškai.

| Pranešimo tipas | Reikšmė |
|-------------|---------|
| `message` | Būsenos naujinys (pvz., „Pradedama tyrėjo agento užduotis...“) |
| `researcher` | Tyrimo rezultatai paruošti |
| `marketing` | Produktų paieškos rezultatai paruošti |
| `writer` | Rašytojas pradėjo arba baigė darbą (turi `{ start: true }` arba `{ complete: true }`) |
| `partial` | Vienas srautiniu būdu gautas rašytojo žetonas (turi `{ text: "..." }`) |
| `editor` | Redaktoriaus verdiktas paruoštas |
| `error` | Įvyko klaida |

![Pranešimų tipų maršrutizavimas naršyklėje](../../../images/part12-message-types.svg)

![Srautinio perdavimo seka — naršyklės ir galinės dalies ryšys](../../../images/part12-streaming-sequence.svg)

---

## Būtinosios sąlygos

- Užbaikite [7 dalį: „Zava Creative Writer“](part7-zava-creative-writer.md)
- Palaikoma „Foundry Local“ platforma: „Windows 11“, 24H2 versija (26100 komponavimo versija) arba naujesnė, arba „macOS“/„Linux“ palaikomoje architektūroje. Žr. [„Foundry Local“ SDK nuorodą](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) platformų informacijai.
- Planuojamos naudoti galinės dalies vykdymo aplinka: **„Python“ 3.11–3.14**, **„Node.js“ 22 arba naujesnė versija**, arba **..NET 10 SDK**.
- Interneto prieiga ir pakankamai vietos diske pirmajam paleidimui. Kiekviena galinė dalis naudoja SDK, kad atsisiųstų `phi-3.5-mini` jei jo dar nėra podėlyje; „Foundry Local“ CLI įdiegti ar iš anksto atsisiųsti modelio nereikia.
- Šiuolaikinė žiniatinklio naršyklė („Chrome“, „Edge“, „Firefox“ arba „Safari“)

---

## Bendra sąsaja

Prieš keisdami bet kurios galinės dalies kodą, skirkite akimirką išnagrinėti sąsają, kurią naudos visos trys kalbų versijos. Failai yra kataloge `zava-creative-writer-local/ui/`:

| Failas | Paskirtis |
|------|---------|
| `index.html` | Puslapio išdėstymas: įvesties forma, agentų būsenų žymos, straipsnio išvesties sritis ir suskleidžiami išsamios informacijos skydeliai |
| `style.css` | Minimalūs stiliai su spalvinėmis būsenų žymomis (laukiama, vykdoma, baigta, klaida) |
| `app.js` | Fetch iškvietimas, `ReadableStream` eilučių skaitymo ir DOM atnaujinimo logika |

> **Patarimas:** Atidarykite `index.html` tiesiogiai naršyklėje, kad peržiūrėtumėte išdėstymą. Kol kas niekas neveiks, nes nėra galinės dalies, tačiau galėsite pamatyti struktūrą.

### Kaip veikia srauto skaitytuvas

Ši ištrauka iš `app.js` skaito atsakymo turinį po vieną dalį ir skaidydama pagal eilučių skirtukus:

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

Kiekvienas išanalizuotas pranešimas perduodamas į `handleMessage()`, kuri atnaujina atitinkamą DOM elementą pagal `msg.type`. Peržiūrėkite visą funkciją faile `app.js` ir sužinokite, kaip ji apdoroja likusį buferį pasibaigus srautui.

---

## Praktinės užduotys

### 1 užduotis: paleiskite „Python“ galinę dalį su sąsaja

„Python“ („FastAPI“) variantas jau turi srautinį API galinį tašką. Reikia tik prijungti `ui/` katalogą kaip statinių failų katalogą.

**1.1** Pereikite į „Python“ API katalogą ir įdiekite priklausomybes:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Paleiskite serverį:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Naršyklėje atidarykite adresą `http://localhost:8000`. Turėtumėte matyti „Zava Creative Writer“ sąsają su trimis teksto laukais ir mygtuku „Generate Article“.

**1.4** Spustelėkite **Generate Article** naudodami numatytąsias reikšmes. Stebėkite agentų būsenų pokyčius ir straipsnio tekstą išvesties skydelyje. Jei redaktorius paprašo pataisyti, rašytojas ir redaktorius paleidžiami dar kartą.

Jei redaktorius grąžina netinkamą JSON arba neatpažįstamą sprendimą, galinė dalis siunčia klaidą, užuot nusprendusi, kad straipsnis patvirtintas.

> **Trikčių šalinimas:** Jei puslapyje rodomas JSON atsakymas, o ne sąsaja, įsitikinkite, kad naudojate atnaujintą `main.py` , kuri prijungia statinius failus. `/api/article` galinis taškas tebėra pasiekiamas pradiniu adresu; statinių failų prijungimas teikia sąsają visais kitais maršrutais.

**Kaip tai veikia:** Atnaujintame faile `main.py` apačioje pridėta viena eilutė:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Taip visi failai iš `zava-creative-writer-local/ui/` teikiami kaip statiniai ištekliai, o `index.html` nustatytas kaip numatytasis dokumentas. Maršrutas `/api/article` POST užregistruojamas prieš prijungiant statinius failus, todėl jam suteikiamas prioritetas.

---

### 2 užduotis: pridėkite žiniatinklio serverį prie „JavaScript“ varianto

Šiuo metu „JavaScript“ variantas yra CLI programa (`main.mjs`). Naujas failas `server.mjs`apgaubia tuos pačius agentų modulius HTTP serveriu ir teikia bendrą sąsają.

**2.1** Pereikite į „JavaScript“ katalogą ir įdiekite priklausomybes:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Paleiskite žiniatinklio serverį:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Turėtumėte matyti:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Atidarykite `http://localhost:3000` naršyklėje ir spustelėkite **Generate Article**. „JavaScript“ galinė dalis teikia tą pačią sąsają; palyginkite jos būsenų pranešimus su „Python“ galinės dalies pranešimais.

**Išnagrinėkite kodą:** Atidarykite `server.mjs` ir atkreipkite dėmesį į pagrindinius šablonus:

- **Statinių failų teikimas** naudoja integruotus „Node.js“ modulius `http`, `fs`, taip pat `path` modulius, todėl nereikia išorinių karkasų.
- **Apsauga nuo kelio perėjimo atakų** normalizuoja prašomą kelią ir patikrina, ar jis lieka `ui/` kataloge.
- **NDJSON srautinis perdavimas** naudoja `sendLine()` pagalbinę funkciją, kuri serializuoja kiekvieną objektą, pašalina vidinius eilučių skirtukus ir pabaigoje prideda naujos eilutės simbolį.
- **Agentų orkestravimas** pakartotinai naudoja esamus `researcher.mjs`, `product.mjs`, `writer.mjs`, taip pat `editor.mjs` modulius jų nekeičiant.

<details>
<summary>Pagrindinė ištrauka iš server.mjs</summary>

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

### 3 užduotis: pridėkite minimalią API prie „C“# varianto

„C“# variantas šiuo metu yra konsolinė programa. Naujas projektas `csharp-web`naudoja ASP.NET Core minimalias API, kad tas pats konvejeris būtų pateiktas kaip žiniatinklio tarnyba.

**3.1** Pereikite į „C“# žiniatinklio projektą ir atkurkite paketus:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Paleiskite žiniatinklio serverį:

```bash
dotnet run
```

```powershell
dotnet run
```

Turėtumėte matyti:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Atidarykite `http://localhost:5000` naršyklėje ir spustelėkite **Generate Article**.

**Išnagrinėkite kodą:** Atidarykite `Program.cs` kataloge ir atkreipkite dėmesį į tai: `csharp-web` Projekto faile naudojama

- vietoj `Microsoft.NET.Sdk.Web` ; tai prideda ASP.NET Core palaikymą. `Microsoft.NET.Sdk`Statiniai failai teikiami naudojant
- ir `UseDefaultFiles` nukreipiami į bendrą `UseStaticFiles` katalogą. `ui/` Galinis taškas
- tiesiogiai įrašo NDJSON eilutes į `/api/article` ir po kiekvienos eilutės išsiunčia duomenis, kad srautinis perdavimas vyktų realiuoju laiku. `HttpContext.Response` Visa agentų logika
- yra tokia pati kaip konsolinėje versijoje. (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) Pagrindinė ištrauka iš csharp-web

<details>
<summary>Program.cs/3 užduotis: pridėkite minimalią API prie „C“ varianto</summary>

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

### 4 užduotis: išnagrinėkite agentų būsenų žymas

Dabar, kai jau išnagrinėjote sąsają, pažiūrėkite, kaip priekinė dalis atnaujina būsenų žymas. Tikroji eigos informacija priklauso nuo sėkmingo galinės dalies, modelio ir srauto veikimo.

**4.1** Atidarykite `zava-creative-writer-local/ui/app.js` savo redaktoriuje.

**4.2** Raskite `handleMessage()` funkciją. Atkreipkite dėmesį, kaip ji susieja pranešimų tipus su DOM atnaujinimais:

| Pranešimo tipas | Sąsajos veiksmas |
|-------------|-----------|
| `message` su „researcher“ | Nustato tyrėjo žymos būseną į „Vykdoma“ |
| `researcher` | Nustato tyrėjo žymos būseną į „Baigta“ ir užpildo tyrimo rezultatų skydelį |
| `marketing` | Nustato produktų paieškos žymos būseną į „Baigta“ ir užpildo rastų produktų skydelį |
| `writer` su `data.start` | Nustato rašytojo žymos būseną į „Vykdoma“ ir išvalo straipsnio išvestį |
| `partial` | Prideda žetono tekstą prie straipsnio išvesties |
| `writer` su `data.complete` | Nustato rašytojo žymos būseną į „Baigta“ |
| `editor` | Nustato redaktoriaus žymos būseną į „Baigta“ ir užpildo redaktoriaus atsiliepimų skydelį |

**4.3** Atverkite po straipsniu esančius suskleidžiamus skydelius „Tyrimo rezultatai“, „Rasti produktai“ ir „Redaktoriaus atsiliepimai“, kad peržiūrėtumėte kiekvieno agento sugeneruotą neapdorotą JSON.

---

### 5 užduotis: pritaikykite sąsają (Papildoma užduotis)

Išbandykite vieną ar kelis iš šių patobulinimų:

**5.1 Pridėkite žodžių skaitiklį.** Kai rašytojas baigs darbą, po išvesties skydeliu parodykite straipsnio žodžių skaičių. Jį galite apskaičiuoti faile `handleMessage` kai `type === "writer"` ir `data.complete` yra true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Pridėkite taisymo indikatorių.** Kai redaktorius paprašo pataisyti, konvejeris paleidžiamas iš naujo. Būsenų skydelyje parodykite pranešimą „1 pataisymas“ arba „2 pataisymas“. Stebėkite `message` tipą, kuriame yra „Revision“, ir atnaujinkite naują DOM elementą.

**5.3 Tamsusis režimas.** Pridėkite perjungimo mygtuką ir `.dark` klasę prie `<body>`. Faile `style.css` spalvų parinkikliu `body.dark` pakeiskite fono, teksto ir skydelių spalvas.

---

## Santrauka

| Ką atlikote | Kaip |
|-------------|-----|
| Teikėte sąsają iš „Python“ galinės dalies | Prijungėte `ui/` katalogą naudodami `StaticFiles` „FastAPI“ |
| Pridėjote HTTP serverį prie „JavaScript“ varianto | Sukūrėte `server.mjs` naudodami integruotą „Node.js“ `http` modulį |
| Pridėta žiniatinklio API prie C# varianto | Sukurtas naujas `csharp-web` projektas su ASP.NET Core minimaliomis API |
| Naršyklėje apdorotas srautinis NDJSON | Naudota `fetch()` su `ReadableStream` ir JSON analizavimas eilutė po eilutės |
| Sąsaja atnaujinta realiuoju laiku | Pranešimų tipai susieti su DOM atnaujinimais (ženkleliais, tekstu ir suskleidžiamais skydeliais) |

---

## Svarbiausios įžvalgos

1. Bendra **statinė sąsaja** gali veikti su bet kokia vidine sistema, palaikančia tą patį srautinį protokolą, taip dar kartą patvirtindama su OpenAI suderinamos API modelio vertę.
2. **Eilučių skirtukais atskirtas JSON (NDJSON)** yra paprastas srautinis formatas, kurį naršyklės API palaiko tiesiogiai. `ReadableStream` API.
3. Mažiausiai pakeitimų reikėjo **Python variantui** nes jis jau turėjo FastAPI galinį tašką; JavaScript ir C# variantams reikėjo plono HTTP apvalkalo.
4. Palikus sąsają kaip **gryną HTML/CSS/JS** nereikia kūrimo įrankių, karkasų priklausomybių ar papildomo sudėtingumo, kuris apsunkintų dirbtuvių dalyvių mokymąsi.
5. Tie patys agentų moduliai (Tyrėjas, Produktas, Rašytojas, Redaktorius) naudojami be pakeitimų; keičiasi tik duomenų perdavimo sluoksnis.

---

## Papildoma informacija

| Išteklius | Nuoroda |
|----------|------|
| MDN: skaitomųjų srautų naudojimas | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| FastAPI statiniai failai | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| ASP.NET Core statiniai failai | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON specifikacija | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Pereikite prie [13 dalis: dirbtuvės baigtos](part13-workshop-complete.md) ir susipažinkite su visko, ką sukūrėte per šias dirbtuves, santrauka.

---

[← 11 dalis: įrankių iškvietimas](part11-tool-calling.md) | [13 dalis: dirbtuvės baigtos →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->