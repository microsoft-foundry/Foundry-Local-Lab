![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Parte 12: creare un'interfaccia web per Zava Creative Writer

> **Obiettivo:** Aggiungere un'interfaccia front-end basata su browser a Zava Creative Writer, così da poter osservare la pipeline multi-agente in tempo reale, con badge di stato degli agenti aggiornati in tempo reale e testo dell'articolo trasmesso in streaming, il tutto servito da un unico server web locale.

Nella [Parte 7](part7-zava-creative-writer.md) hai esplorato Zava Creative Writer come **applicazione CLI** (JavaScript, C#) e come **API headless** (Python). In questo laboratorio collegherai un'interfaccia front-end condivisa in **HTML puro/CSS/JavaScript** a ciascun backend, così che gli utenti possano interagire con la pipeline tramite un browser anziché da un terminale.

---

## Cosa imparerai

| Obiettivo | Descrizione |
|-----------|-------------|
| Servire file statici da un backend | Montare una directory HTML/CSS/JS accanto alla route API |
| Elaborare NDJSON in streaming nel browser | Usare l'API Fetch con `ReadableStream` per leggere JSON delimitato da nuove righe |
| Messaggi in streaming | Confrontare i messaggi di avanzamento dei backend e le differenze note |
| Aggiornamenti progressivi dell'interfaccia | Aggiornare i badge di stato degli agenti e trasmettere il testo dell'articolo token per token |
| Aggiungere un livello HTTP a un'applicazione CLI | Racchiudere la logica dell'orchestratore esistente in un server in stile Express (JS) o API minimalista ASP.NET Core (C#) |

---

## Architettura

L'interfaccia è costituita da un unico insieme di file statici (`index.html`, `style.css`, `app.js`) condiviso da tutti e tre i backend. Ogni backend espone le stesse due route:

![Architettura dell'interfaccia Zava: front-end condiviso con tre backend](../../../images/part12-architecture.svg)

| Route | Metodo | Scopo |
|-------|--------|---------|
| `/` | GET | Serve l'interfaccia statica |
| `/api/article` | POST | Esegue la pipeline multi-agente e trasmette i messaggi di avanzamento in streaming |

Il front-end invia un corpo JSON e legge la risposta come JSON delimitato da nuove righe (NDJSON). Elabora le righe degli oggetti con un campo `type` per aggiornare il pannello corretto e ignora le altre righe JSON:

Il corpo della richiesta contiene `research`, `products`e `assignment` campi stringa. Sebbene i backend impostino il tipo di contenuto della risposta su `text/event-stream`, non usano il framing Server-Sent Events (`data:` righe e delimitatori di righe vuote).

Il backend Python emette ogni messaggio di avanzamento e l'array di valutazione finale su una riga JSON distinta. Non è stato verificato che i tre backend si comportino in modo identico.

| Tipo di messaggio | Significato |
|-------------|---------|
| `message` | Aggiornamento dello stato (ad es. «Avvio dell'attività dell'agente ricercatore...») |
| `researcher` | I risultati della ricerca sono pronti |
| `marketing` | I risultati della ricerca prodotti sono pronti |
| `writer` | Writer avviato o terminato (contiene `{ start: true }` oppure `{ complete: true }`) |
| `partial` | Un singolo token trasmesso in streaming da Writer (contiene `{ text: "..." }`) |
| `editor` | Il verdetto di Editor è pronto |
| `error` | Si è verificato un errore |

![Instradamento dei tipi di messaggio nel browser](../../../images/part12-message-types.svg)

![Sequenza di streaming: comunicazione tra browser e backend](../../../images/part12-streaming-sequence.svg)

---

## Prerequisiti

- Completa [Parte 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Una piattaforma Foundry Local supportata: Windows 11, versione 24H2 (build 26100) o successiva, oppure macOS/Linux su un'architettura supportata. Consulta il [riferimento SDK di Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) per i dettagli sulle piattaforme.
- Il runtime per il backend che intendi eseguire: **Python 3.11–3.14**, **Node.js 22 o versione successiva**, oppure l' **.SDK .NET 10**.
- Accesso a Internet e spazio su disco sufficiente per la prima esecuzione. Ogni backend usa l'SDK per scaricare `phi-3.5-mini` se non è già nella cache; non è necessario installare la CLI di Foundry Local né scaricare in anticipo il modello.
- Un browser web moderno (Chrome, Edge, Firefox o Safari)

---

## L'interfaccia condivisa

Prima di modificare il codice di qualsiasi backend, dedica un momento a esplorare l'interfaccia front-end che verrà usata da tutti e tre i percorsi linguistici. I file si trovano in `zava-creative-writer-local/ui/`:

| File | Scopo |
|------|---------|
| `index.html` | Layout della pagina: modulo di input, badge di stato degli agenti, area di output dell'articolo, pannelli di dettaglio espandibili |
| `style.css` | Stile essenziale con stati cromatici per i badge di stato (in attesa, in esecuzione, completato, errore) |
| `app.js` | Chiamata Fetch, `ReadableStream` lettore di righe e logica di aggiornamento del DOM |

> **Suggerimento:** Apri `index.html` direttamente nel browser per visualizzare un'anteprima del layout. Per ora non funzionerà nulla perché non c'è un backend, ma potrai vedere la struttura.

### Come funziona il lettore dello stream

Il seguente estratto da `app.js` legge il corpo della risposta a blocchi e lo suddivide in corrispondenza delle nuove righe:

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

Ogni messaggio analizzato viene inviato a `handleMessage()`, che aggiorna l'elemento DOM pertinente in base a `msg.type`. Leggi la funzione completa in `app.js` per vedere come gestisce il buffer rimanente al termine dello stream.

---

## Esercizi

### Esercizio 1: eseguire il backend Python con l'interfaccia

La variante Python (FastAPI) include già un endpoint API per lo streaming. L'unica modifica consiste nel montare la `ui/` cartella come file statici.

**1.1** Vai alla directory dell'API Python e installa le dipendenze:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Avvia il server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Apri il browser all'indirizzo `http://localhost:8000`. Dovresti vedere l'interfaccia di Zava Creative Writer con tre campi di testo e un pulsante «Genera articolo».

**1.4** Fai clic su **Genera articolo** usando i valori predefiniti. Osserva i cambiamenti di stato degli agenti e il testo dell'articolo nel pannello di output. Se Editor richiede una revisione, Writer ed Editor vengono eseguiti di nuovo.

Se Editor restituisce JSON non valido o una decisione non riconosciuta, il backend invia un errore invece di presumere che l'articolo sia stato approvato.

> **Risoluzione dei problemi:** Se la pagina mostra una risposta JSON invece dell'interfaccia, assicurati di eseguire la versione aggiornata di `main.py` che monta i file statici. L'endpoint `/api/article` continua a funzionare sul percorso originale; il montaggio dei file statici serve l'interfaccia su tutte le altre route.

**Come funziona:** La versione aggiornata di `main.py` aggiunge una sola riga in fondo:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

In questo modo, ogni file di `zava-creative-writer-local/ui/` viene servito come risorsa statica, con `index.html` come documento predefinito. La route `/api/article` POST viene registrata prima del montaggio dei file statici, quindi ha la precedenza.

---

### Esercizio 2: aggiungere un server web alla variante JavaScript

La variante JavaScript è attualmente un'applicazione CLI (`main.mjs`). Un nuovo file, `server.mjs`, racchiude gli stessi moduli degli agenti dietro un server HTTP e serve l'interfaccia condivisa.

**2.1** Vai alla directory JavaScript e installa le dipendenze:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Avvia il server web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Dovresti vedere:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Apri `http://localhost:3000` nel browser e fai clic su **Genera articolo**. Il backend JavaScript serve la stessa interfaccia; confronta i suoi messaggi di stato con quelli del backend Python.

**Esamina il codice:** Apri `server.mjs` e annota i principali schemi:

- **Servizio di file statici** usa le funzionalità integrate di Node.js `http`, `fs`e i moduli `path` senza richiedere framework esterni.
- **Protezione contro gli attacchi di path traversal** normalizza il percorso richiesto e verifica che rimanga all'interno della directory `ui/` .
- **Streaming NDJSON** usa un helper `sendLine()` che serializza ciascun oggetto, rimuove le nuove righe interne e aggiunge una nuova riga finale.
- **Orchestrazione degli agenti** riutilizza i moduli esistenti `researcher.mjs`, `product.mjs`, `writer.mjs`e `editor.mjs` senza modificarli.

<details>
<summary>Estratto chiave da server.mjs</summary>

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

### Esercizio 3: aggiungere una Minimal API alla variante# C

La variante# C è attualmente un'applicazione console. Un nuovo progetto, `csharp-web`, usa le Minimal API di ASP.NET Core per esporre la stessa pipeline come servizio web.

**3.1** Vai al progetto web# C e ripristina i pacchetti:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Avvia il server web:

```bash
dotnet run
```

```powershell
dotnet run
```

Dovresti vedere:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Apri `http://localhost:5000` nel browser e fai clic su **Genera articolo**.

**Esamina il codice:** Apri `Program.cs` nella directory `csharp-web` e annota:

- Il file di progetto usa `Microsoft.NET.Sdk.Web` invece di `Microsoft.NET.Sdk`, che aggiunge il supporto per ASP.NET Core.
- I file statici vengono serviti tramite `UseDefaultFiles` e `UseStaticFiles` è puntato alla directory condivisa `ui/` .
- L'endpoint `/api/article` scrive le righe NDJSON direttamente in `HttpContext.Response` ed esegue il flush dopo ogni riga per lo streaming in tempo reale.
- Tutta la logica degli agenti (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) è identica a quella della versione console.

<details>
<summary>Estratto chiave da csharp-web/Program.cs</summary>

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

### Esercizio 4: esplorare i badge di stato degli agenti

Ora che hai esplorato l'interfaccia, osserva come il front-end aggiorna i badge di stato. L'avanzamento effettivo dipende dal corretto completamento del backend, del modello e dello stream.

**4.1** Apri `zava-creative-writer-local/ui/app.js` nell'editor.

**4.2** Trova la funzione `handleMessage()` . Nota come associa i tipi di messaggio agli aggiornamenti del DOM:

| Tipo di messaggio | Azione dell'interfaccia |
|-------------|-----------|
| `message` che contiene «researcher» | Imposta il badge Researcher su «In esecuzione» |
| `researcher` | Imposta il badge Researcher su «Completato» e riempie il pannello dei risultati della ricerca |
| `marketing` | Imposta il badge Product Search su «Completato» e riempie il pannello delle corrispondenze dei prodotti |
| `writer` con `data.start` | Imposta il badge Writer su «In esecuzione» e svuota l'output dell'articolo |
| `partial` | Aggiunge il testo del token all'output dell'articolo |
| `writer` con `data.complete` | Imposta il badge Writer su «Completato» |
| `editor` | Imposta il badge Editor su «Completato» e riempie il pannello dei commenti di Editor |

**4.3** Apri i pannelli espandibili «Risultati della ricerca», «Corrispondenze dei prodotti» e «Commenti di Editor» sotto l'articolo per esaminare il JSON grezzo prodotto da ciascun agente.

---

### Esercizio 5: personalizzare l'interfaccia (Facoltativo)

Prova a realizzare uno o più di questi miglioramenti:

**5.1 Aggiungere il conteggio delle parole.** Al termine del lavoro di Writer, visualizza il conteggio delle parole dell'articolo sotto il pannello di output. Puoi calcolarlo in `handleMessage` quando `type === "writer"` e `data.complete` è vero:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Aggiungere un indicatore di revisione.** Quando Editor richiede una revisione, la pipeline viene eseguita di nuovo. Mostra un banner «Revisione 1» o «Revisione 2» nel pannello di stato. Ascolta un tipo `message` che contiene «Revision» e aggiorna un nuovo elemento DOM.

**5.3 Modalità scura.** Aggiungi un pulsante di attivazione e una classe `.dark` alla `<body>`. Sovrascrivi i colori dello sfondo, del testo e dei pannelli in `style.css` con un selettore `body.dark` .

---

## Riepilogo

| Attività svolta | Come |
|-------------|-----|
| Servita l'interfaccia dal backend Python | Montata la cartella `ui/` con `StaticFiles` in FastAPI |
| Aggiunto un server HTTP alla variante JavaScript | Creato `server.mjs` usando il modulo integrato di Node.js `http` .module |
| Aggiunta un'API web alla variante C# variante | Creato un nuovo `csharp-web` progetto con le API minimali di ASP.NET Core |
| Consumato NDJSON in streaming nel browser | Usato `fetch()` con `ReadableStream` e analisi JSON riga per riga |
| Aggiornata l'interfaccia utente in tempo reale | Associati i tipi di messaggio agli aggiornamenti del DOM (badge, testo, pannelli comprimibili) |

---

## Punti chiave

1. Un **frontend statico condiviso** può funzionare con qualsiasi backend che supporti lo stesso protocollo di streaming, confermando il valore del modello di API compatibile con OpenAI.
2. **JSON delimitato da nuove righe (NDJSON)** è un formato di streaming semplice che funziona nativamente con l'API del browser `ReadableStream` .
3. La **variante Python** richiedeva le modifiche minori perché disponeva già di un endpoint FastAPI; le varianti JavaScript e C# richiedevano un sottile wrapper HTTP.
4. Mantenere l'interfaccia utente in **HTML semplice/CSS/JS** evita strumenti di compilazione, dipendenze da framework e complessità aggiuntive per chi partecipa al workshop.
5. Gli stessi moduli dell'agente (Ricercatore, Product, Redattore, Revisore) vengono riutilizzati senza modifiche; cambia solo il livello di trasporto.

---

## Approfondimenti

| Risorsa | Link |
|----------|------|
| MDN: Uso degli stream leggibili | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| File statici FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| File statici ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Specifica NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Passa a [Parte 13: Workshop completato](part13-workshop-complete.md) per un riepilogo di tutto ciò che hai realizzato durante questo workshop.

---

[← Parte 11: Chiamata degli strumenti](part11-tool-calling.md) | [Parte 13: Workshop completato →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->