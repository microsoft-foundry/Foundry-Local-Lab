![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 12: Construirea unei interfețe web pentru Zava Creative Writer

> **Obiectiv:** Adăugați o interfață frontală în browser la Zava Creative Writer, astfel încât să puteți urmări în timp real rularea pipeline-ului cu mai mulți agenți, cu insigne de stare actualizate în direct pentru agenți și textul articolului transmis în flux, toate oferite de un singur server web local.

În [Partea 7](part7-zava-creative-writer.md) ați explorat Zava Creative Writer ca **aplicație CLI** (JavaScript, C#) și ca **API fără interfață grafică** (Python). În acest laborator veți conecta o interfață frontală comună, realizată cu **HTML simplu/CSS/JavaScript** la fiecare backend, astfel încât utilizatorii să poată interacționa cu pipeline-ul printr-un browser, nu printr-un terminal.

---

## Ce veți învăța

| Obiectiv | Descriere |
|-----------|-------------|
| Servirea fișierelor statice dintr-un backend | Montați un director HTML/CSS/JS alături de ruta API |
| Consumați NDJSON transmis în flux în browser | Folosiți Fetch API cu `ReadableStream` pentru a citi JSON delimitat de caractere de linie nouă |
| Mesaje transmise în flux | Comparați mesajele de progres ale backendurilor și diferențele cunoscute dintre ele |
| Actualizări progresive ale interfeței | Actualizați insignele de stare ale agenților și transmiteți textul articolului token cu token |
| Adăugarea unui nivel HTTP la o aplicație CLI | Încapsulați logica existentă a orchestratorului într-un server de tip Express (JS) sau un API minimal ASP.NET Core (C#) |

---

## Arhitectură

Interfața este alcătuită dintr-un singur set de fișiere statice (`index.html`, `style.css`, `app.js`) comun tuturor celor trei backenduri. Fiecare backend expune aceleași două rute:

![Arhitectura interfeței Zava — interfață frontală comună cu trei backenduri](../../../images/part12-architecture.svg)

| Rută | Metodă | Scop |
|-------|--------|---------|
| `/` | GET | Oferă interfața statică |
| `/api/article` | POST | Rulează pipeline-ul cu mai mulți agenți și transmite în flux mesajele de progres |

Interfața frontală trimite un corp JSON și citește răspunsul ca JSON delimitat de caractere de linie nouă (NDJSON). Procesează liniile cu obiecte care conțin un câmp `type` pentru a actualiza panoul corespunzător și ignoră celelalte linii JSON:

Corpul cererii conține câmpurile `research`, `products`și `assignment` . Deși backendurile setează tipul media al răspunsului la `text/event-stream`, acestea nu folosesc încadrarea evenimentelor trimise de server (`data:` linii și delimitatori de linii goale).

Backendul Python emite fiecare mesaj de progres și tabloul final de evaluare pe propria linie JSON. Nu s-a verificat dacă cele trei backenduri se comportă identic.

| Tipul mesajului | Semnificație |
|-------------|---------|
| `message` | Actualizare de stare (de exemplu, „Se pornește sarcina agentului de cercetare...”) |
| `researcher` | Rezultatele cercetării sunt gata |
| `marketing` | Rezultatele căutării de produse sunt gata |
| `writer` | Scriitorul a început sau a terminat (conține `{ start: true }` sau `{ complete: true }`) |
| `partial` | Un singur token transmis în flux de către Scriitor (conține `{ text: "..." }`) |
| `editor` | Verdictul Editorului este gata |
| `error` | A apărut o eroare |

![Rutarea tipurilor de mesaje în browser](../../../images/part12-message-types.svg)

![Secvența de transmitere în flux — comunicarea dintre browser și backend](../../../images/part12-streaming-sequence.svg)

---

## Cerințe preliminare

- Finalizați [Partea 7: Zava Creative Writer](part7-zava-creative-writer.md)
- O platformă Foundry Local acceptată: Windows 11, versiunea 24H2 (build 26100) sau o versiune ulterioară, ori macOS/Linux pe o arhitectură acceptată. Consultați [referința SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pentru detalii despre platforme.
- Mediul de execuție pentru backendul pe care intenționați să-l rulați: **Python 3.11–3.14**, **Node.js 22 sau o versiune ulterioară**, sau **.SDK-ul .NET 10**.
- Acces la internet și suficient spațiu pe disc pentru prima rulare. Fiecare backend folosește SDK-ul pentru a descărca `phi-3.5-mini` dacă nu se află deja în memoria cache; nu este necesară instalarea CLI-ului Foundry Local sau predescărcarea modelului.
- Un browser web modern (Chrome, Edge, Firefox sau Safari)

---

## Interfața comună

Înainte de a modifica vreun cod de backend, explorați interfața frontală pe care o vor folosi toate cele trei variante lingvistice. Fișierele se află în `zava-creative-writer-local/ui/`:

| Fișier | Scop |
|------|---------|
| `index.html` | Aspectul paginii: formular de introducere, insigne de stare pentru agenți, zonă de afișare a articolului, panouri de detalii restrângibile |
| `style.css` | Stilizare minimă cu stări de culoare pentru insignele de stare (în așteptare, în curs, finalizat, eroare) |
| `app.js` | Apelul Fetch, `ReadableStream` cititorul de linii și logica de actualizare a DOM-ului |

> **Sfat:** Deschideți `index.html` direct în browser pentru a previzualiza aspectul. Nimic nu va funcționa încă, deoarece nu există un backend, dar puteți vedea structura.

### Cum funcționează cititorul fluxului

Următorul fragment din `app.js` citește corpul răspunsului fragment cu fragment și îl separă la caracterele de linie nouă:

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

Fiecare mesaj analizat este distribuit către `handleMessage()`, care actualizează elementul DOM relevant pe baza `msg.type`. Consultați funcția completă din `app.js` pentru a vedea cum gestionează restul tamponului după încheierea fluxului.

---

## Exerciții

### Exercițiul 1: Rularea backendului Python cu interfața

Varianta Python (FastAPI) are deja un punct final API de transmitere în flux. Singura modificare constă în montarea directorului `ui/` ca fișiere statice.

**1.1** Navigați la directorul API Python și instalați dependențele:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Porniți serverul:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Deschideți în browser `http://localhost:8000`. Ar trebui să vedeți interfața Zava Creative Writer, cu trei câmpuri text și un buton „Generate Article”.

**1.4** Faceți clic pe **Generate Article** folosind valorile implicite. Urmăriți schimbările stării agenților și textul articolului în panoul de ieșire. Dacă editorul solicită o revizie, Scriitorul și Editorul rulează din nou.

Dacă Editorul returnează un JSON nevalid sau o decizie nerecunoscută, backendul trimite o eroare în loc să presupună că articolul este aprobat.

> **Depanare:** Dacă pagina afișează un răspuns JSON în locul interfeței, asigurați-vă că rulați versiunea actualizată a `main.py` care montează fișierele statice. Punctul final `/api/article` funcționează în continuare pe calea sa inițială; montarea fișierelor statice oferă interfața pe toate celelalte rute.

**Cum funcționează:** Versiunea actualizată a `main.py` adaugă o singură linie la final:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Aceasta servește fiecare fișier din `zava-creative-writer-local/ui/` ca resursă statică, folosind `index.html` ca document implicit. Ruta `/api/article` POST este înregistrată înaintea montării statice, deci are prioritate.

---

### Exercițiul 2: Adăugarea unui server web la varianta JavaScript

Varianta JavaScript este în prezent o aplicație CLI (`main.mjs`). Un fișier nou, `server.mjs`, încapsulează aceleași module de agenți în spatele unui server HTTP și servește interfața comună.

**2.1** Navigați la directorul JavaScript și instalați dependențele:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Porniți serverul web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Ar trebui să vedeți:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Deschideți `http://localhost:3000` în browser și faceți clic pe **Generate Article**. Backendul JavaScript oferă aceeași interfață; comparați mesajele de stare cu cele ale backendului Python.

**Studiați codul:** Deschideți `server.mjs` și observați tiparele esențiale:

- **Servirea fișierelor statice** folosește modulele încorporate în Node.js `http`, `fs`și `path` fără a necesita un cadru extern.
- **Protecție împotriva traversării căilor** normalizează calea solicitată și verifică dacă aceasta rămâne în interiorul directorului `ui/` .
- **Transmitere în flux NDJSON** folosește un ajutor `sendLine()` care serializează fiecare obiect, elimină caracterele interne de linie nouă și adaugă un caracter de linie nouă la final.
- **Orchestrarea agenților** reutilizează modulele existente `researcher.mjs`, `product.mjs`, `writer.mjs`și `editor.mjs` fără modificări.

<details>
<summary>Fragment esențial din server.mjs</summary>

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

### Exercițiul 3: Adăugarea unui API minimal la varianta C# #

Varianta C# este în prezent o aplicație de consolă. Un proiect nou, `csharp-web`, folosește API-urile minimale ASP.NET Core pentru a expune același pipeline ca serviciu web.

**3.1** Navigați la proiectul web C# și restaurați pachetele:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Rulați serverul web:

```bash
dotnet run
```

```powershell
dotnet run
```

Ar trebui să vedeți:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Deschideți `http://localhost:5000` în browser și faceți clic pe **Generate Article**.

**Studiați codul:** Deschideți `Program.cs` din directorul `csharp-web` și observați următoarele:

- Fișierul proiectului folosește `Microsoft.NET.Sdk.Web` în loc de `Microsoft.NET.Sdk`, ceea ce adaugă suport pentru ASP.NET Core.
- Fișierele statice sunt servite prin `UseDefaultFiles` iar `UseStaticFiles` indică spre directorul comun `ui/` .
- Punctul final `/api/article` scrie liniile NDJSON direct în `HttpContext.Response` și golește tamponul după fiecare linie pentru transmitere în flux în timp real.
- Toată logica agenților (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) este aceeași ca în versiunea pentru consolă.

<details>
<summary>Fragment esențial din csharp-web/Program.cs</summary>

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

### Exercițiul 4: Explorați insignele de stare ale agenților

Acum că ați explorat interfața, vedeți cum actualizează interfața frontală insignele de stare. Progresul efectiv depinde de finalizarea cu succes a backendului, a modelului și a fluxului.

**4.1** Deschideți `zava-creative-writer-local/ui/app.js` în editorul dvs.

**4.2** Găsiți funcția `handleMessage()` . Observați cum asociază tipurile de mesaje cu actualizările DOM-ului:

| Tipul mesajului | Acțiunea interfeței |
|-------------|-----------|
| `message` care conține „researcher” | Setează insigna Cercetătorului la „În curs” |
| `researcher` | Setează insigna Cercetătorului la „Finalizat” și completează panoul Rezultatele cercetării |
| `marketing` | Setează insigna Căutare produse la „Finalizat” și completează panoul Produse potrivite |
| `writer` cu `data.start` | Setează insigna Scriitorului la „În curs” și golește rezultatul articolului |
| `partial` | Adaugă textul tokenului la rezultatul articolului |
| `writer` cu `data.complete` | Setează insigna Scriitorului la „Finalizat” |
| `editor` | Setează insigna Editorului la „Finalizat” și completează panoul Feedbackul Editorului |

**4.3** Deschideți panourile restrângibile „Rezultatele cercetării”, „Produse potrivite” și „Feedbackul Editorului” de sub articol pentru a inspecta JSON-ul brut produs de fiecare agent.

---

### Exercițiul 5: Personalizarea interfeței (Opțional)

Încercați una sau mai multe dintre aceste îmbunătățiri:

**5.1 Adăugarea unui contor de cuvinte.** După ce Scriitorul termină, afișați numărul de cuvinte al articolului sub panoul de ieșire. Puteți calcula acest număr în `handleMessage` atunci când `type === "writer"` și `data.complete` este true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Adăugarea unui indicator de revizie.** Când Editorul solicită o revizie, pipeline-ul rulează din nou. Afișați un banner „Revizia 1” sau „Revizia 2” în panoul de stare. Ascultați un mesaj de tip `message` care conține „Revision” și actualizați un element DOM nou.

**5.3 Mod întunecat.** Adăugați un buton de comutare și o clasă `.dark` în `<body>`. Suprascrieți culorile de fundal, text și panou în `style.css` cu un selector `body.dark` .

---

## Rezumat

| Ce ați făcut | Cum |
|-------------|-----|
| Ați servit interfața din backendul Python | Ați montat directorul `ui/` cu `StaticFiles` în FastAPI |
| Ați adăugat un server HTTP la varianta JavaScript | Ați creat `server.mjs` folosind modulul încorporat în Node.js `http` . |
| A fost adăugat un API web pentru varianta C# variantă | A fost creat un proiect nou `csharp-web` cu API-uri minimale ASP.NET Core |
| S-a consumat NDJSON în flux în browser | S-a folosit `fetch()` cu `ReadableStream` și analizarea JSON linie cu linie |
| Interfața a fost actualizată în timp real | Tipurile de mesaje au fost mapate la actualizări DOM (insigne, text, panouri pliabile) |

---

## Concluzii esențiale

1. Un **front-end static partajat** poate funcționa cu orice backend care folosește același protocol de transmitere în flux, demonstrând valoarea tiparului de API compatibil cu OpenAI.
2. **JSON delimitat prin newline (NDJSON)** este un format de transmitere în flux simplu, care funcționează nativ cu API-ul `ReadableStream` browserului.
3. Varianta **Python** a necesitat cele mai puține modificări, deoarece avea deja un endpoint FastAPI; variantele JavaScript și C# au necesitat un wrapper HTTP simplu.
4. Păstrarea interfeței ca **HTML simplu/CSS/JS** evită instrumentele de compilare, dependențele de frameworkuri și complexitatea suplimentară pentru participanții la atelier.
5. Aceleași module agent (Researcher, Product, Writer, Editor) sunt reutilizate fără modificări; se schimbă doar stratul de transport.

---

## Lecturi suplimentare

| Resursă | Link |
|----------|------|
| MDN: Utilizarea fluxurilor lizibile | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Fișiere statice FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Fișiere statice ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Specificația NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Continuați la [Partea 13: Atelierul s-a încheiat](part13-workshop-complete.md) pentru un rezumat al tuturor lucrurilor pe care le-ați construit pe parcursul acestui atelier.

---

[← Partea 11: Apelarea instrumentelor](part11-tool-calling.md) | [Partea 13: Atelierul s-a încheiat →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->