![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 7: Zava Creative Writer – Abschlussanwendung

> **Ziel:** Erkunden Sie eine Multi-Agent-Anwendung, in der vier spezialisierte Agents zusammenarbeiten, um Artikel für Zava Retail DIY mit einem lokalen Modell zu verfassen.

Dies ist das **Abschlussprojekt** des Workshops. Es vereint alles, was Sie gelernt haben – SDK-Integration (Teil 3), Abruf lokaler Daten (Teil 4), Agent-Personas (Teil 5)und Multi-Agent-Orchestrierung (Teil 6) – in einer vollständigen Anwendung, die in **Python**, **JavaScript**, und **C#**.

---

## Was Sie erkunden werden

| Konzept | Einsatz in Zava Writer |
|---------|----------------------------|
| Modellvorbereitung | Eine gemeinsame Konfiguration wählt ein lokales Modell aus, lädt es herunter und lädt es |
| RAG-ähnlicher Abruf | Der Product Agent durchsucht einen lokalen Katalog |
| Agent-Spezialisierung | 4 Agents mit unterschiedlichen System-Prompts |
| Streaming-Ausgabe | Der Writer gibt Token in Echtzeit aus |
| Strukturierte Übergaben | Researcher → JSON, Editor → JSON-Entscheidung |
| Feedbackschleifen | Der Editor kann bis zu zwei Überarbeitungen anfordern |

---

## Architektur

Der Zava Creative Writer verwendet eine **sequenzielle Pipeline mit evaluatorgesteuertem Feedback**. Alle drei Sprachimplementierungen folgen derselben Architektur:

![Architektur von Zava Creative Writer](../../../translated_images/de/part7-zava-architecture.6abd0d700b667bf6.webp)

### Die vier Agents

| Agent | Eingabe | Ausgabe | Zweck |
|-------|-------|--------|---------|
| **Researcher** | Thema + optionales Feedback | `{"web": [{url, name, description}, ...]}` | Sammelt Hintergrundinformationen mithilfe eines LLM |
| **Product Search** | Produktkontext-Zeichenfolge | Liste passender Produkte | Vom LLM generierte Suchanfragen + Stichwortsuche im lokalen Katalog |
| **Writer** | Recherche + Produkte + Auftrag + Feedback | Gestreamter Artikeltext (aufgeteilt bei `---`) | Verfasst in Echtzeit einen magazintauglichen Artikel |
| **Editor** | Artikel + Selbstfeedback des Writers | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Prüft die Qualität und löst bei Bedarf einen erneuten Versuch aus |

### Ablauf der Pipeline

1. **Researcher** erhält das Thema und erstellt strukturierte Recherchenotizen im (JSON-Format)
2. **Product Search** durchsucht den lokalen Produktkatalog anhand vom LLM generierter Suchbegriffe
3. **Writer** kombiniert Recherche + Produkte + Auftrag zu einem gestreamten Artikel und fügt nach einem `---` Trennzeichen
4. **Editor** prüft den Artikel und gibt ein JSON-Urteil zurück:
   - `"accept"` → Pipeline wird abgeschlossen
   - `"revise"` → Feedback wird an Researcher und Writer zurückgegeben (max. 2 Wiederholungsversuche)

> **Wichtig:** Der Researcher erstellt Notizen mithilfe des Modells; er durchsucht nicht das Web und überprüft keine Quellen. Prüfen Sie alle Fakten und Zitate, bevor Sie einen Artikel verwenden. Auch das Urteil des Editors wird vom Modell generiert und garantiert keine Qualität.

Gibt der Editor ungültiges JSON oder eine nicht erkannte Entscheidung zurück, meldet die Pipeline einen Fehler, anstatt den Artikel als akzeptiert zu behandeln.

---

## Voraussetzungen

- Schließen Sie [Teil 6: Multi-Agent-Workflows](part6-multi-agent-workflows.md)
- Ein unterstütztes Gerät und ausreichend Speicherplatz für das `phi-3.5-mini` Modell, das die Beispiele bei Bedarf herunterladen
- Python 3.11–3.14 für den Python-Dienst; Node.js 22 oder höher für JavaScript; oder das .NET 10 SDK für C#

---

## Übungen

### Übung 1 – Zava Creative Writer ausführen

Wählen Sie Ihre Sprache aus und führen Sie die Anwendung aus:

<details>
<summary><strong>🐍 Python – FastAPI-Webdienst</strong></summary>

Die Python-Version wird als lokaler **Webdienst** mit einer REST-API ausgeführt. Sie ist ein Workshop-Beispiel und kein für den Produktionseinsatz gehärtetes Backend.

**Einrichtung (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Einrichtung (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Ausführen:**
```bash
uvicorn main:app --reload
```

**Testen Sie die Anwendung in einem anderen Terminal (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Testen Sie die Anwendung in einem anderen Terminal (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Der Endpunkt deklariert `text/event-stream` gibt jedoch zeilengetrenntes JSON statt Server-Sent Events aus. PowerShell puffert die Antwort möglicherweise. Editor-Überarbeitungen und die abschließenden Bewertungsdatensätze erscheinen jeweils in einer eigenen JSON-Zeile.

</details>

<details>
<summary><strong>📦 JavaScript – Node.js-CLI</strong></summary>

Die JavaScript-Version wird als **CLI-Anwendung**, ausgeführt und gibt den Fortschritt der Agents sowie den Artikel direkt in der Konsole aus.

**Einrichtung:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Ausführen:**
```bash
node main.mjs
```

Sie sehen Folgendes:
1. Status des Foundry Local-Modell-Downloads und -Ladevorgangs
2. Jeder Agent wird der Reihe nach mit Statusmeldungen ausgeführt
3. Der Artikel wird in Echtzeit in die Konsole gestreamt
4. die Akzeptieren-/oder Überarbeiten-Entscheidung des Editors

</details>

<details>
<summary><strong>💜 C# – .NET-Konsolenanwendung</strong></summary>

Die C# -Version wird als **..NET-Konsolenanwendung** mit derselben Pipeline und Streaming-Ausgabe ausgeführt.

**Einrichtung:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Ausführen:**
```bash
dotnet run
```

Dasselbe Ausgabemuster wie bei der JavaScript-Version: Statusmeldungen der Agents, gestreamter Artikel und Urteil des Editors.

</details>

---

### Übung 2 – Code-Struktur untersuchen

Jede Sprachimplementierung hat dieselben logischen Komponenten. Vergleichen Sie die Strukturen:

**Python** (`src/api/`):
| Datei | Zweck |
|------|---------|
| `foundry_config.py` | Gemeinsamer Foundry Local-Manager, Modell und Client |
| `orchestrator.py` | Koordination der Pipeline mit Feedbackschleife |
| `main.py` | FastAPI-Endpunkte (`POST /api/article`) |
| `agents/researcher/researcher.py` | LLM-basierte Recherche mit JSON-Ausgabe |
| `agents/product/product.py` | Vom LLM generierte Suchanfragen + Stichwortsuche |
| `agents/writer/writer.py` | Generierung gestreamter Artikel |
| `agents/editor/editor.py` | JSON-basierte Akzeptieren-/oder Überarbeiten-Entscheidung |

**JavaScript** (`src/javascript/`):
| Datei | Zweck |
|------|---------|
| `foundryConfig.mjs` | Gemeinsame Foundry Local-Konfiguration und Downloadstatus |
| `main.mjs` | Orchestrator + CLI-Einstiegspunkt |
| `researcher.mjs` | LLM-basierter Researcher-Agent |
| `product.mjs` | LLM-Abfragegenerierung + Stichwortsuche |
| `writer.mjs` | Generierung gestreamter Artikel (asynchroner Generator) |
| `editor.mjs` | JSON-Akzeptieren-/oder Überarbeiten-Entscheidung |
| `products.mjs` | Produktkatalogdaten |

**C#** (`src/csharp/`):
| Datei | Zweck |
|------|---------|
| `Program.cs` | Vollständige Pipeline: Modellladen, Agents, Orchestrator, Feedbackschleife |
| `ZavaCreativeWriter.csproj` | .NET-10-Projekt mit Foundry Local- und OpenAI-Paketen |

> **Designhinweis:** Python legt jeden Agent in einer eigenen Datei ab/Verzeichnis (gut für größere Teams). JavaScript verwendet ein Modul pro Agent (gut für mittelgroße Projekte). C# enthält alles in einer einzigen Datei mit lokalen Funktionen (gut für eigenständige Beispiele). Wählen Sie in der Produktion das Muster, das zu den Konventionen Ihres Teams passt.

---

### Übung 3 – Gemeinsame Konfiguration nachvollziehen

Jeder Agent in der Pipeline verwendet denselben Foundry Local-Modellclient. Untersuchen Sie, wie dies in den einzelnen Sprachen eingerichtet wird:

<details>
<summary><strong>🐍 Python – foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Dieser Auszug zeigt, wie aus dem Alias ein geladenes Modell und ein lokaler HTTP-Client werden. Alle Agents importieren `client` und `model_id`; die vollständige Datei behandelt auch fehlgeschlagene Einrichtung und schließt beim Herunterfahren Client, Dienst, Modell und Manager.

</details>

<details>
<summary><strong>📦 JavaScript – foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Dieser Auszug startet den Dienst und bereitet ein Modell vor, bevor der Client erstellt wird. Alle Agents importieren `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# – Anfang von Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Die Agent-Funktionen verwenden das gemeinsame `chatClient` in derselben Datei. Das vollständige Beispiel ermittelt außerdem Ausführungsanbieter – Laufzeitkomponenten, die Hardwarebeschleunigung ermöglichen können.

</details>

> **Wichtiges Muster:** Wählen Sie ein Modell aus, laden Sie es bei Bedarf herunter und laden Sie es, bevor Sie Anforderungen senden. Das Python-Beispiel startet den Webdienst nach dem Laden; die JavaScript- und C# -Beispiele starten ihn zuerst. Jedes verwendet die dynamisch zugewiesene Dienst-URL.

---

### Übung 4 – Feedbackschleife verstehen

Die Feedbackschleife macht diese Pipeline „intelligent“ – der Editor kann Arbeit zur Überarbeitung zurückgeben. Verfolgen Sie die Logik:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Zu bedenkende Fragen:**
- Warum ist die Anzahl der Wiederholungsversuche auf 2 begrenzt? Was passiert, wenn Sie sie erhöhen?
- Warum erhält der Researcher `researchFeedback` während der Writer `editorFeedback`?
- Was würde passieren, wenn der Editor immer „überarbeiten“ zurückgäbe?

---

### Übung 5 – Einen Agent ändern

Ändern Sie das Verhalten eines Agents und beobachten Sie, wie sich dies auf die Pipeline auswirkt:

| Änderung | Was geändert werden soll |
|-------------|----------------|
| **Strengerer Editor** | Ändern Sie den System-Prompt des Editors so, dass er immer mindestens eine Überarbeitung anfordert |
| **Längere Artikel** | Ändern Sie den Prompt des Writers von „800–1000 Wörter“ in „1500–2000 Wörter“ |
| **Andere Produkte** | Fügen Sie dem Produktkatalog Produkte hinzu oder ändern Sie sie |
| **Neues Recherchethema** | Ändern Sie den Standardwert `researchContext` in ein anderes Thema |
| **Researcher mit reiner JSON-Ausgabe** | Lassen Sie den Researcher 10 statt 3–5 Elemente zurückgeben |

> **Tipp:** Da alle drei Sprachen dieselbe Architektur implementieren, können Sie dieselbe Änderung in der Sprache vornehmen, mit der Sie am vertrautesten sind.

---

### Übung 6 – Einen fünften Agent hinzufügen

Erweitern Sie die Pipeline um einen neuen Agent. Einige Ideen:

| Agent | Position in der Pipeline | Zweck |
|-------|-------------------|---------|
| **Faktenprüfer** | Nach dem Writer, vor dem Editor | Überprüft Behauptungen anhand der Recherchedaten |
| **SEO-Optimierer** | Nachdem der Editor den Artikel akzeptiert hat | Fügt eine Meta-Beschreibung, Keywords und einen Slug hinzu |
| **Illustrator** | Nachdem der Editor den Artikel akzeptiert hat | Generiert Bild-Prompts für den Artikel |
| **Übersetzer** | Nachdem der Editor den Artikel akzeptiert hat | Übersetzt den Artikel in eine andere Sprache |

**Schritte:**
1. Verfassen Sie den System-Prompt des Agents
2. Erstellen Sie die Agent-Funktion (entsprechend dem vorhandenen Muster in Ihrer Sprache)
3. Fügen Sie sie an der richtigen Stelle in den Orchestrator ein
4. Aktualisieren Sie die Ausgabe-/protokollierung, damit der Beitrag des neuen Agents sichtbar wird

---

## Zusammenspiel von Foundry Local und den Agents

Diese Anwendung verwendet gewöhnliche Chat-Aufrufe und gezielte Prompts, um spezialisierte Agents zu erstellen. Die Orchestrierung ist in der Anwendung implementiert und wird nicht von einem Agent-Framework bereitgestellt:

| Ebene | Komponente | Rolle |
|-------|-----------|------|
| **Laufzeit** | Foundry Local | Lädt das Modell herunter, verwaltet es und stellt es lokal bereit |
| **Client** | OpenAI SDK | Sendet Chat-Completions an den lokalen Endpunkt |
| **Agent** | System-Prompt + Chat-Aufruf | spezialisiertes Verhalten durch gezielte Anweisungen |
| **Orchestrator** | Pipeline-Koordinator | Verwaltet den Datenfluss, die Reihenfolge und Feedbackschleifen |

Die zentrale Erkenntnis: Dieselben allgemeinen Orchestrierungskonzepte lassen sich mit einem lokalen Endpunkt verwenden. Modellfunktionen, Ausgabequalität und unterstützte APIs können sich von einem Cloud-Dienst unterscheiden. Einen separaten Ansatz auf Framework-Basis finden Sie unter [Foundry Local mit Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Wichtigste Erkenntnisse

| Konzept | Was Sie gelernt haben |
|---------|-----------------|
| Anwendungsarchitektur | Wie Sie ein Multi-Agent-Beispiel mit gemeinsamer Konfiguration und separaten Agents strukturieren |
| Modellvorbereitung | Wie Sie ein Modell auswählen, zwischenspeichern, laden und eine Verbindung dazu herstellen |
| Agent-Spezialisierung | Jeder der 4 Agents hat gezielte Anweisungen und ein bestimmtes Ausgabeformat |
| Streaming-Generierung | Der Writer gibt Token in Echtzeit aus und ermöglicht so reaktionsschnelle Benutzeroberflächen |
| Feedbackschleifen | Durch den Editor ausgelöste Wiederholungsversuche können Überarbeitungen anfordern, doch die Ausgabe muss weiterhin geprüft werden |
| Sprachübergreifende Muster | Dieselbe Architektur funktioniert mit Python, JavaScript und C# |
| Lokale API | Foundry Local stellt einen OpenAI-kompatiblen Endpunkt für lokale Inferenz bereit |

---

## Nächster Schritt

Fahren Sie fort mit [Teil 8: Bewertungsgeleitete Entwicklung](part8-evaluation-led-development.md) um ein systematisches Bewertungsframework für Ihre Agents zu erstellen, das goldene Datensätze, regelbasierte Prüfungen und Bewertungen durch ein LLM als Richter verwendet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->