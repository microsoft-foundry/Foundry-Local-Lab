![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 12: Erstellen einer Web-UI für den Zava Creative Writer

> **Ziel:** Fügen Sie dem Zava Creative Writer ein browserbasiertes Frontend hinzu, damit Sie die Ausführung der Multi-Agenten-Pipeline in Echtzeit verfolgen können – mit Live-Statusanzeigen für Agenten und gestreamtem Artikeltext, alles bereitgestellt von einem einzigen lokalen Webserver.

In [Teil 7](part7-zava-creative-writer.md) haben Sie den Zava Creative Writer als **CLI-Anwendung** (JavaScript, C#) und als **Headless-API** (Python)kennengelernt. In diesem Lab verbinden Sie ein gemeinsames Frontend aus **reinem HTML/CSS/JavaScript** mit jedem Backend, damit Benutzer über einen Browser statt über ein Terminal mit der Pipeline interagieren können.

---

## Das lernen Sie

| Ziel | Beschreibung |
|-----------|-------------|
| Statische Dateien von einem Backend bereitstellen | Ein HTML-/CSS-/und JS-Verzeichnis neben Ihrer API-Route einbinden |
| Streaming-NDJSON im Browser verarbeiten | Die Fetch API mit `ReadableStream` verwenden, um zeilengetrenntes JSON zu lesen |
| Nachrichten streamen | Die Fortschrittsmeldungen der Backends und ihre bekannten Unterschiede vergleichen |
| Schrittweise UI-Aktualisierungen | Statusanzeigen der Agenten aktualisieren und Artikeltext Token für Token streamen |
| Einer CLI-Anwendung eine HTTP-Ebene hinzufügen | Vorhandene Orchestrator-Logik in einen Server im Express-Stil einbinden (JS) oder eine minimale ASP.NET-Core-API (C#) |

---

## Architektur

Die UI besteht aus einem einzigen Satz statischer Dateien (`index.html`, `style.css`, `app.js`) der von allen drei Backends gemeinsam genutzt wird. Jedes Backend stellt dieselben zwei Routen bereit:

![Zava-UI-Architektur – gemeinsames Frontend mit drei Backends](../../../images/part12-architecture.svg)

| Route | Methode | Zweck |
|-------|--------|---------|
| `/` | GET | Stellt die statische UI bereit |
| `/api/article` | POST | Führt die Multi-Agenten-Pipeline aus und streamt Fortschrittsmeldungen |

Das Frontend sendet einen JSON-Body und liest die Antwort als zeilengetrenntes JSON (NDJSON). Es verarbeitet Objektzeilen mit einem `type` Feld, um das richtige Panel zu aktualisieren, und ignoriert andere JSON-Zeilen:

Der Request-Body enthält `research`, `products`, und `assignment` String-Felder. Obwohl die Backends den Antwortmedientyp auf `text/event-stream`setzen, verwenden sie kein Server-Sent-Events-Framing (`data:` Zeilen und Trennzeichen aus Leerzeilen).

Das Python-Backend gibt jede Fortschrittsmeldung und das abschließende Auswertungsarray in einer eigenen JSON-Zeile aus. Es wurde nicht überprüft, ob sich die drei Backends identisch verhalten.

| Nachrichtentyp | Bedeutung |
|-------------|---------|
| `message` | Statusaktualisierung (z. B. „Forschungsagent-Aufgabe wird gestartet …“) |
| `researcher` | Forschungsergebnisse sind bereit |
| `marketing` | Produktsuchergebnisse sind bereit |
| `writer` | Writer gestartet oder abgeschlossen (enthält `{ start: true }` oder `{ complete: true }`) |
| `partial` | Ein einzelnes gestreamtes Token des Writers (enthält `{ text: "..." }`) |
| `editor` | Bewertung des Editors ist bereit |
| `error` | Ein Fehler ist aufgetreten |

![Nachrichtentyp-Routing im Browser](../../../images/part12-message-types.svg)

![Streaming-Ablauf – Kommunikation zwischen Browser und Backend](../../../images/part12-streaming-sequence.svg)

---

## Voraussetzungen

- Abschluss von [Teil 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Eine unterstützte Foundry-Local-Plattform: Windows 11, Version 24H2 (Build 26100) oder höher oder macOS/Linux auf einer unterstützten Architektur. Weitere Informationen finden Sie in der [Foundry-Local-SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) zu den Plattformen.
- Die Laufzeitumgebung für das Backend, das Sie ausführen möchten: **Python 3.11–3.14**, **Node.js 22 oder höher**, oder das **.NET-10-SDK**.
- Internetzugang und ausreichend Speicherplatz für den ersten Start. Jedes Backend verwendet das SDK, um `phi-3.5-mini` herunterzuladen, falls es nicht bereits im Cache vorhanden ist. Die Installation der Foundry-Local-CLI oder das vorherige Herunterladen des Modells ist nicht erforderlich.
- Ein moderner Webbrowser (Chrome, Edge, Firefox oder Safari)

---

## Die gemeinsame UI

Bevor Sie Backend-Code ändern, nehmen Sie sich einen Moment Zeit, um das Frontend kennenzulernen, das in allen drei Sprachvarianten verwendet wird. Die Dateien befinden sich in `zava-creative-writer-local/ui/`:

| Datei | Zweck |
|------|---------|
| `index.html` | Seitenlayout: Eingabeformular, Statusanzeigen der Agenten, Artikelausgabebereich und einklappbare Detailbereiche |
| `style.css` | Minimales Styling mit farbigen Statusanzeigen (wartend, laufend, fertig, Fehler) |
| `app.js` | Fetch-Aufruf, `ReadableStream` Zeilenleser und DOM-Aktualisierungslogik |

> **Tipp:** Öffnen Sie `index.html` direkt in Ihrem Browser, um eine Vorschau des Layouts anzuzeigen. Noch funktioniert nichts, da es kein Backend gibt, aber Sie können sich die Struktur ansehen.

### Funktionsweise des Stream-Readers

Der folgende Auszug aus `app.js` liest den Antwort-Body stückweise und teilt ihn an Zeilengrenzen auf:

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

Jede geparste Nachricht wird an `handleMessage()`weitergeleitet, das anhand von `msg.type`das entsprechende DOM-Element aktualisiert. Lesen Sie die vollständige Funktion in `app.js` um zu sehen, wie der verbleibende Puffer nach Ende des Streams verarbeitet wird.

---

## Übungen

### Übung 1: Python-Backend mit der UI ausführen

Die Python-Variante mit (FastAPI) verfügt bereits über einen Streaming-API-Endpunkt. Die einzige Änderung besteht darin, den `ui/` Ordner als statische Dateien einzubinden.

**1.1** Wechseln Sie zum Python-API-Verzeichnis und installieren Sie die Abhängigkeiten:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Starten Sie den Server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Öffnen Sie in Ihrem Browser `http://localhost:8000`. Sie sollten die Zava-Creative-Writer-UI mit drei Textfeldern und einer Schaltfläche „Artikel generieren“ sehen.

**1.4** Klicken Sie auf **Artikel generieren** mit den Standardwerten. Beobachten Sie die Statusänderungen der Agenten und den Artikeltext im Ausgabebereich. Wenn der Editor eine Überarbeitung anfordert, werden Writer und Editor erneut ausgeführt.

Wenn der Editor ungültiges JSON oder eine nicht erkannte Entscheidung zurückgibt, sendet das Backend einen Fehler, statt anzunehmen, dass der Artikel freigegeben wurde.

> **Fehlerbehebung:** Wenn auf der Seite statt der UI eine JSON-Antwort angezeigt wird, vergewissern Sie sich, dass Sie die aktualisierte `main.py` ausführen, die die statischen Dateien einbindet. Der `/api/article` Endpunkt ist weiterhin unter seinem ursprünglichen Pfad verfügbar; der Mount für statische Dateien stellt die UI auf allen anderen Routen bereit.

**Funktionsweise:** Die aktualisierte `main.py` fügt am Ende eine einzelne Zeile hinzu:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Dadurch wird jede Datei aus `zava-creative-writer-local/ui/` als statische Ressource bereitgestellt, wobei `index.html` als Standarddokument dient. Die `/api/article` POST-Route wird vor dem Mount der statischen Dateien registriert und hat daher Vorrang.

---

### Übung 2: Dem JavaScript-Backend einen Webserver hinzufügen

Die JavaScript-Variante ist derzeit eine CLI-Anwendung (`main.mjs`). Eine neue Datei, `server.mjs`, bindet dieselben Agentenmodule hinter einem HTTP-Server ein und stellt die gemeinsame UI bereit.

**2.1** Wechseln Sie zum JavaScript-Verzeichnis und installieren Sie die Abhängigkeiten:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Starten Sie den Webserver:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Sie sollten Folgendes sehen:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Öffnen Sie `http://localhost:3000` in Ihrem Browser und klicken Sie auf **Artikel generieren**. Das JavaScript-Backend stellt dieselbe UI bereit. Vergleichen Sie seine Statusmeldungen mit denen des Python-Backends.

**Sehen Sie sich den Code an:** Öffnen Sie `server.mjs` und beachten Sie die wichtigsten Muster:

- **Bereitstellung statischer Dateien** verwendet die integrierten Node.js- `http`, `fs`und `path` Module, ohne dass ein externes Framework erforderlich ist.
- **Schutz vor Pfad-Traversal** normalisiert den angeforderten Pfad und prüft, ob er innerhalb des `ui/` Verzeichnisses bleibt.
- **NDJSON-Streaming** verwendet eine `sendLine()` Hilfsfunktion, die jedes Objekt serialisiert, interne Zeilenumbrüche entfernt und einen abschließenden Zeilenumbruch anhängt.
- **Agentenorchestrierung** verwendet die vorhandenen `researcher.mjs`, `product.mjs`, `writer.mjs`und `editor.mjs` Module unverändert wieder.

<details>
<summary>Wichtiger Codeauszug aus server.mjs</summary>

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

### Übung 3: Eine Minimal-API zur C# -Variante hinzufügen

Die C# -Variante ist derzeit eine Konsolenanwendung. Ein neues Projekt, `csharp-web`, verwendet ASP.NET-Core-Minimal-APIs, um dieselbe Pipeline als Webdienst bereitzustellen.

**3.1** Wechseln Sie zum C# -Webprojekt und stellen Sie die Pakete wieder her:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Führen Sie den Webserver aus:

```bash
dotnet run
```

```powershell
dotnet run
```

Sie sollten Folgendes sehen:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Öffnen Sie `http://localhost:5000` in Ihrem Browser und klicken Sie auf **Artikel generieren**.

**Sehen Sie sich den Code an:** Öffnen Sie `Program.cs` im `csharp-web` Verzeichnis und beachten Sie Folgendes:

- Die Projektdatei verwendet `Microsoft.NET.Sdk.Web` anstelle von `Microsoft.NET.Sdk`, wodurch ASP.NET Core-Unterstützung hinzugefügt wird.
- Statische Dateien werden über `UseDefaultFiles` bereitgestellt und `UseStaticFiles` verweisen auf das gemeinsame `ui/` Verzeichnis.
- Der `/api/article` Endpunkt schreibt NDJSON-Zeilen direkt in `HttpContext.Response` und leert den Puffer nach jeder Zeile, um Echtzeit-Streaming zu ermöglichen.
- Die gesamte Agentenlogik (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) ist dieselbe wie in der Konsolenversion.

<details>
<summary>Wichtiger Codeauszug aus csharp-web/Program.cs</summary>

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

### Übung 4: Statusanzeigen der Agenten untersuchen

Nachdem Sie sich mit der UI vertraut gemacht haben, sehen Sie sich an, wie das Frontend die Statusanzeigen aktualisiert. Der tatsächliche Fortschritt hängt davon ab, ob Backend, Modell und Stream erfolgreich abgeschlossen werden.

**4.1** Öffnen Sie `zava-creative-writer-local/ui/app.js` in Ihrem Editor.

**4.2** Suchen Sie die `handleMessage()` Funktion. Beachten Sie, wie sie Nachrichtentypen DOM-Aktualisierungen zuordnet:

| Nachrichtentyp | UI-Aktion |
|-------------|-----------|
| `message` mit „researcher“ | Setzt die Statusanzeige für Researcher auf „Läuft“ |
| `researcher` | Setzt die Statusanzeige für Researcher auf „Fertig“ und füllt den Bereich „Forschungsergebnisse“ |
| `marketing` | Setzt die Statusanzeige für Product Search auf „Fertig“ und füllt den Bereich „Produktübereinstimmungen“ |
| `writer` mit `data.start` | Setzt die Statusanzeige für Writer auf „Läuft“ und leert die Artikelausgabe |
| `partial` | Fügt den Token-Text an die Artikelausgabe an |
| `writer` mit `data.complete` | Setzt die Statusanzeige für Writer auf „Fertig“ |
| `editor` | Setzt die Statusanzeige für Editor auf „Fertig“ und füllt den Bereich „Editor-Feedback“ |

**4.3** Öffnen Sie die einklappbaren Bereiche „Forschungsergebnisse“, „Produktübereinstimmungen“ und „Editor-Feedback“ unter dem Artikel, um das von den einzelnen Agenten erzeugte Roh-JSON zu untersuchen.

---

### Übung 5: UI anpassen (Zusatzaufgabe)

Probieren Sie eine oder mehrere dieser Erweiterungen aus:

**5.1 Wortanzahl hinzufügen.** Zeigen Sie nach Abschluss des Writers unter dem Ausgabebereich die Wortanzahl des Artikels an. Sie können sie in `handleMessage` berechnen, wenn `type === "writer"` und `data.complete` wahr ist:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Überarbeitungsanzeige hinzufügen.** Wenn der Editor eine Überarbeitung anfordert, wird die Pipeline erneut ausgeführt. Zeigen Sie im Statusbereich ein Banner „Überarbeitung 1“ oder „Überarbeitung 2“ an. Reagieren Sie auf einen `message` Typ, der „Revision“ enthält, und aktualisieren Sie ein neues DOM-Element.

**5.3 Dunkelmodus.** Fügen Sie eine Umschaltfläche und eine `.dark` Klasse zu `<body>`hinzu. Überschreiben Sie Hintergrund-, Text- und Panel-Farben in `style.css` mit einem `body.dark` Selektor.

---

## Zusammenfassung

| Ihre Aufgabe | Vorgehensweise |
|-------------|-----|
| UI über das Python-Backend bereitgestellt | Den `ui/` Ordner mit `StaticFiles` in FastAPI eingebunden |
| Dem JavaScript-Backend einen HTTP-Server hinzugefügt | Erstellt `server.mjs` unter Verwendung des integrierten Node.js- `http` Moduls |
| Web-API zur C# Variante hinzugefügt | Ein neues `csharp-web` Projekt mit ASP.NET Core-Minimal-APIs |
| NDJSON-Streaming im Browser verwendet | Verwendete `fetch()` mit `ReadableStream` und zeilenweiser JSON-Analyse |
| Benutzeroberfläche in Echtzeit aktualisiert | Nachrichtentypen DOM-Aktualisierungen zugeordnet (Badges, Text und einklappbare Bereiche) |

---

## Wichtigste Erkenntnisse

1. Eine **gemeinsame statische Frontend-Oberfläche** kann mit jedem Backend verwendet werden, das dasselbe Streaming-Protokoll unterstützt, und unterstreicht damit den Wert des OpenAI-kompatiblen API-Musters.
2. **Zeilengetrenntes JSON (NDJSON)** ist ein unkompliziertes Streaming-Format, das nativ mit der Browser `ReadableStream` -API funktioniert.
3. Die **Python-Variante** erforderte die wenigsten Änderungen, da sie bereits über einen FastAPI-Endpunkt verfügte; die JavaScript- und C# Varianten benötigten einen schlanken HTTP-Wrapper.
4. Die Benutzeroberfläche als **Vanilla-HTML/-CSS/-JS** beizubehalten, vermeidet Build-Tools, Framework-Abhängigkeiten und zusätzliche Komplexität für Workshop-Teilnehmende.
5. Dieselben Agentenmodule (Researcher, Product, Writer, Editor) werden unverändert wiederverwendet; nur die Transportschicht ändert sich.

---

## Weiterführende Literatur

| Ressource | Link |
|----------|------|
| MDN: Readable Streams verwenden | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Statische Dateien in FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Statische Dateien in ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| NDJSON-Spezifikation | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Weiter mit [Teil 13: Workshop abgeschlossen](part13-workshop-complete.md) für eine Zusammenfassung aller Inhalte, die Sie in diesem Workshop erstellt haben.

---

[← Teil 11: Tool-Aufrufe](part11-tool-calling.md) | [Teil 13: Workshop abgeschlossen →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->