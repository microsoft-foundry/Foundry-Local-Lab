![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 2: Ein tiefer Einblick in das Foundry Local SDK

> **Ziel:** Verwenden Sie das Foundry Local SDK, um lokale Modelle zu entdecken und zu verwalten und zu verstehen, wann ein lokaler Webdienst eingesetzt werden sollte.

## Überblick

In Teil 1 haben Sie die Befehlszeilenschnittstelle von Foundry Local verwendet (CLI) um Modelle zu erkunden. Nun können Sie dieselben Aufgaben in einer Anwendung mit einem Software Development Kit erledigen (SDK). Betrachten Sie das SDK als den Teil Ihrer Anwendung, der ein Modell vorbereitet. Ihr Chat-Code kann es dann zum Beantworten von Fragen verwenden.

Sie erkunden den Modelllebenszyklus in Python, JavaScript oder C#. Wählen Sie eine Sprache und bearbeiten Sie die Übungen in Ihrem eigenen Tempo. Die [aktuelle SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ist die maßgebliche Referenz für die vollständige API.

## Lernziele

Am Ende dieses Labs können Sie:

- den Unterschied zwischen CLI und SDK erklären.
- einen Manager initialisieren und Modelle in seinem Katalog finden.
- den Unterschied zwischen Herunterladen, Laden und Entladen eines Modells beschreiben.
- Aliase, Hardwarevarianten und Ausführungsanbieter erklären.
- zwischen nativer Inferenz und dem optionalen lokalen Webdienst wählen.

---

## Voraussetzungen

Schließen Sie [Teil 1](part1-getting-started.md)ab. Verwenden Sie für die Workshop-Beispiele Python 3.11–3.14, Node.js 22 oder höher oder das .NET 10 SDK. Der Python-Versionsbereich berücksichtigt auch die in späteren Übungen verwendete Abhängigkeit Agent Framework.

Die CLI eignet sich zum Erkunden des Katalogs, aber das aktuelle SDK erfordert nicht, dass die CLI auf dem Endgerät eines Anwendungsbenutzers installiert ist. Für anfängliche Downloads von Paketen, Modellen und gegebenenfalls Ausführungsanbietern benötigen Sie Internetzugang.

> **Hinweis:** Das C# -Projekt des Workshops zielt auf .NET 10 ab, eine Version mit langfristigem Support. Der Support für .NET 9 endete am 10. November 2026. Siehe den [.NET-Lebenszyklus](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Konzept: SDK und CLI

Beide Tools verwalten lokale Modelle, dienen aber unterschiedlichen Anforderungen. Verwenden Sie die CLI interaktiv und das SDK, wenn Ihr Programm Modelle selbst verwalten muss.

| Aufgabe | CLI | SDK |
|------|-----|-----|
| Modelle entdecken | `foundry model list` | Den Katalog des Managers durchsuchen |
| Ein Modell herunterladen | `foundry model download <alias>` | Über ein Modellobjekt herunterladen |
| Den Server untersuchen | `foundry server status` | Den optionalen Webdienst starten und seine URLs auslesen |
| Inferenz ausführen | CLI-Befehle | Native Inferenz im selben Prozess oder ein OpenAI-kompatibler lokaler Endpunkt |

Die **Steuerungsebene** bereitet das Modell vor: Sie entdeckt, lädt herunter, lädt und entlädt es. Die **Datenebene** führt die Inferenz aus: Sie sendet eine Eingabeaufforderung und empfängt die generierte Antwort. Für native Inferenz wird kein HTTP-Server benötigt; ein externes Inferenz-SDK verwendet den optionalen lokalen Webdienst.

---

## Laborübungen

### Übung 1: SDK installieren

Verwenden Sie die Abhängigkeitsdatei des Workshop-Projekts, statt Code aus verschiedenen SDK-Generationen zu kombinieren. Prüfen Sie die Dateien in Ihrem Checkout auf die tatsächlich installierten Versionen.

<details>
<summary><h3>🐍 Python</h3></summary>

Erstellen und aktivieren Sie im Stammverzeichnis des Repositorys eine virtuelle Umgebung:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Verwenden Sie unter macOS oder Linux Folgendes:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Das aktuelle Paket heißt `foundry-local-sdk`und wird importiert als `foundry_local_sdk`. Der ältere `foundry_local` Import und Konstruktor zum Bootstrap gehören zum veralteten SDK. Siehe den [Migrationsleitfaden](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Die Version des Workshops `package.json` legt `foundry-local-sdk` 2.5.0 fest. Der JavaScript-v2-Quellcode befindet sich unter [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); das ältere `sdk/js` Verzeichnis beschreibt die veraltete Implementierung. Vermischen Sie keine Beispiele verschiedener Hauptversionen des Pakets.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Für ein neues Projekt verwendet die [aktuelle SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) den `Microsoft.AI.Foundry.Local`. Die plattformspezifischen Projekteinstellungen, die Runtime-Kennung und die optionalen Linux-GPU-Abhängigkeiten sind wichtig: Folgen Sie dieser Referenz und dem [offiziellen Webserver-Projekt](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), statt einen veralteten WinML-Paketbereich zu übernehmen. Auf der [NuGet-Paketseite](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) sind veröffentlichte Versionen aufgeführt.

> **Hinweis:** Die Projektkonfiguration des offiziellen Beispiels zielt möglicherweise selbst auf .NET 9 ab. Prüfen Sie das Ziel-Framework und passen Sie es vor der Verwendung als neues Projekt an ein unterstütztes Framework an. Überprüfen Sie das Ergebnis auf Ihrer Plattform.

</details>

### Übung 2: Katalog erkunden

Ein **Katalog** listet die für das SDK verfügbaren Modelle auf. Das bedeutet nicht, dass jedes Modell heruntergeladen wurde. Beginnen Sie mit dem kurzen Schnellstart für Ihre Sprache in der [aktuellen SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Er erstellt einen Manager und listet Modelle auf, ohne eines zu laden.

| Sprache | Initialisierung und Katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, dann `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, dann `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, dann `FoundryLocalManager.Instance.GetCatalogAsync()` und `ListModelsAsync()` |

Der Zugriff auf das Python-Singleton gehört zur aktuellen Python-API. Verwenden Sie in JavaScript 2.5.0 den Manager, der von `create()` zurückgegeben wird, und geben Sie ihn anschließend frei.

<details>
<summary><h3>🐍 Python</h3></summary>

Speichern Sie dieses Beispiel als `inspect_catalog.py` in `python`und führen Sie es anschließend `python inspect_catalog.py` aus diesem Verzeichnis aus:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Erwartetes Ergebnis:** Die Anzahl und bis zu zehn Aliase werden angezeigt. Durch diese Auflistung wird kein Modell heruntergeladen. Der Manager wird auch dann geschlossen, wenn beim Auflisten ein Fehler auftritt.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Probieren Sie nach der Installation der Workshop-Abhängigkeiten dieses vollständige JavaScript-2.5.0-Beispiel aus. Speichern Sie es als `inspect-catalog.mjs` in `javascript`und führen Sie es anschließend aus: `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Erwartetes Ergebnis:** Sie sehen die Anzahl der Aliase, die ausgewählte ID sowie die IDs und verfügbaren Metadaten der Varianten dieses Alias. Anzahl und Felder variieren je nach Gerät und Katalog. Falls dieser Alias nicht verfügbar ist, wählen Sie einen aus `foundry model list`. Die Untersuchung des Katalogs lädt das Modell nicht herunter. Dieses Beispiel folgt der [versionierten JavaScript-Modell-API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) und den [Metadatentypen](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Fügen Sie in [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)Folgendes direkt nach `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

ein. Führen Sie `dotnet run chat` aus `csharp`. **Erwartetes Ergebnis:** Die Anzahl und bis zu zehn Aliase werden angezeigt, bevor das Beispiel das ausgewählte Modell herunterlädt und lädt. Dieser Ausschnitt ergänzt die vorhandene Methode und ist kein eigenständiges Programm.

</details>

Um Metadaten über mehrere Tracks hinweg zu untersuchen, verwenden Sie `foundry model info phi-3.5-mini` und `foundry model list --variants` ohne sich auf Felder aus der alten `FoundryModelInfo` API zu stützen.

### Übung 3: Herunterladen, Laden und Entladen

Verfolgen Sie nun den Weg des Modells. Ein **Cache** ist ein Speicher auf der Festplatte. Beim Laden wird das ausgewählte Modell zur Inferenz in die Laufzeit geladen. Durch das Entladen wird es aus dem Arbeitsspeicher freigegeben, der zwischengespeicherte Download jedoch nicht gelöscht.

1. Wählen Sie einen Alias aus `foundry model list` oder dem SDK-Katalog. Ein **Alias** ist ein Kurzname wie `phi-4-mini`, `phi-3.5-mini`oder `qwen2.5-0.5b`.
2. Rufen Sie das Modellobjekt ab mit `manager.catalog.get_model(alias)` in Python, `await manager.catalog.getModel(alias)` in JavaScript oder `await catalog.GetModelAsync(alias)` in C#.
3. Prüfen Sie, ob die Suche erfolgreich war. Laden Sie das Modell bei Bedarf herunter und laden Sie es anschließend. Entladen Sie es nach der Verwendung und bereinigen Sie die Ressourcen.

Ein vollständiges Chat-Beispiel finden Sie im passenden Workshop-Beispiel: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)oder [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Teil 3 führt Sie durch die Ausführung. Die Python- und JavaScript-Beispiele verwenden `finally` zur Bereinigung; das C# -Beispiel entlädt das Modell regulär. Ergänzen Sie beim Anpassen des Beispiels eine fehlergeschützte Bereinigung.

| Schritt | Python | JavaScript | C# |
|------|--------|------------|----|
| Herunterladen | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Laden | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Entladen | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Dies sind einzelne Vorgänge für das in Schritt 2 abgerufene Modell und keine eigenständigen Programme. Die heruntergeladene Kopie bleibt nach dem Entladen im Cache, sodass sie bei einem späteren Durchlauf wiederverwendet werden kann.

Probieren Sie zuerst den vollständigen Lebenszyklus mit der CLI aus. Ersetzen Sie den Alias, falls er nicht verfügbar ist:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Erwartetes Ergebnis:** Das zwischengespeicherte Modell wird auch nach dem Entladen weiterhin aufgeführt. Der erste Download kann einige Zeit dauern. Diese Befehle verwalten den Daemon der CLI; SDK-Anwendungen verwalten ihre eigene Laufzeit im selben Prozess und können andere Konfigurationen oder Cache-Speicherorte verwenden. Gehen Sie nicht davon aus, dass die Liste der geladenen Modelle des Daemons mit der Liste der in der SDK-Anwendung geladenen Modelle übereinstimmt. Siehe die [CLI-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Verwenden Sie für die Darstellung desselben Lebenszyklus im SDK das vollständige JavaScript-Beispiel in Übung 5 weiter unten. Es prüft mit seinem eigenen Manager die zwischengespeicherten und geladenen Modelle vor und nach dem Vorgang.

> **Tipp:** Ein erster Download kann mehrere Minuten dauern und viel Speicherplatz beanspruchen. Verfügbarkeit, Modellgröße und kompatible Hardware können sich ändern. Prüfen Sie daher den aktuellen Katalog, statt sich auf eine feste Liste zu verlassen. Das [Upstream-Projekt](https://github.com/microsoft/Foundry-Local) beschreibt Modellfamilien wie GPT-OSS, Qwen, DeepSeek, Mistral und Phi. Nicht jedes Modell und jede Variante ist auf jedem Gerät verfügbar.

### Übung 4: Varianten und Hardware verstehen

Eine **Variante** ist ein für eine bestimmte Laufzeit oder ein bestimmtes Gerät vorbereitetes Modell. Ein **Ausführungsanbieter** ((EP)) bindet die Inferenz an Hardware wie eine CPU, GPU oder NPU an. Das SDK kann mithilfe eines Alias eine geeignete verfügbare Variante auswählen. Dies garantiert jedoch weder ein bestimmtes Gerät noch die beste Leistung in jeder Konfiguration.

Führen Sie `foundry model list --variants` und `foundry model info <alias>` aus, um die verfügbaren Optionen zu prüfen. Informationen zu SDK-spezifischen Metadaten und Auswahlmethoden finden Sie in der Referenz für die installierte Version.

Mithilfe von Metadaten können Sie vor dem Herunterladen die Aufgabe, Größe, Lizenz und verfügbaren Varianten des Modells vergleichen. Prüfen Sie diese Angaben im aktuellen Katalog. Ein für Chats geeignetes Modell ist nicht unbedingt auch für Sprachtranskription oder Tool-Aufrufe geeignet.

Der aktuelle [Leitfaden zur Inferenzintegration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) enthält in seinen Beispielen die Registrierung von Ausführungsanbietern. Hardwareunterstützung und Einrichtung unterscheiden sich je nach Plattform und Paketversion. Gehen Sie weder von einem separaten WinML-Paket noch davon aus, dass ein bestimmter NPU-Anbieter vorhanden ist: Prüfen Sie die offizielle Projektkonfiguration und die auf Ihrem Gerät verfügbaren Anbieter.

### Übung 5: Native Inferenz oder lokales HTTP?

Bei der nativen Inferenz wird das Modell im Anwendungsprozess ausgeführt. Das ist ein guter Ausgangspunkt, wenn nur diese Anwendung das Modell benötigt. Der [Leitfaden für natives Chatten](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) enthält vollständige, aktuelle Beispiele für jede Sprache.

Der lokale Webdienst stellt einen OpenAI-kompatiblen REST-Endpunkt bereit. Verwenden Sie ihn, wenn ein OpenAI SDK oder ein anderer HTTP-Client das Modell aufrufen muss. Starten Sie den Dienst, bevor Sie die ihm zugewiesene URL auslesen, und hängen Sie für den OpenAI-Client `/v1` an, wie in Teil 3 gezeigt. Ein dynamisch zugewiesener Port verhindert, dass Sie davon ausgehen müssen, ein bestimmter Port sei frei.

> **Hinweis:** Das JavaScript SDK 2.5.0 verwendet `ChatSession` für das folgende native Beispiel. Das ältere direkte `ChatClient` ist veraltet und hat ein anderes Antwortformat. Siehe den [Leitfaden für natives Chatten](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Probieren Sie natives Streaming und die Untersuchung des SDK-Lebenszyklus gemeinsam aus. Speichern Sie dieses vollständige JavaScript-2.5.0-Beispiel als `native-lifecycle.mjs` in `javascript` und führen Sie es aus: `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Erwartetes Ergebnis:** Der Text wird in Abschnitten ausgegeben. Nach dem Entladen wird das Modell von diesem Manager nicht mehr als geladen aufgeführt, bleibt aber zwischengespeichert. In den Listen können auch andere Modelle erscheinen. Dieses Beispiel startet den Webdienst nicht. Falls Ihr Gerät zusätzliche Einrichtung von Ausführungsanbietern benötigt, konsultieren Sie den [offiziellen Integrationsleitfaden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Fehlerbehebung:** Für die native Generierung kann der Kontextcache des Modells beträchtlichen Speicher benötigen. Wenn die Speicherzuweisung fehlschlägt, schließen Sie andere speicherintensive Anwendungen oder probieren Sie ein kleineres Modell aus, z. B. `qwen2.5-0.5b`, indem Sie den Alias ändern. Ergebnisse und Speicherbedarf unterscheiden sich je nach Modell und Gerät.

Python und C# Lernende können den vollständigen Beispielen in der [Anleitung für native Chats](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)folgen und anschließend die Ergebnisse mit ihrem HTTP-Beispiel aus Teil 3 vergleichen.

### Übung 6: Modellversionen und Katalogaktualisierungen prüfen

Der verfügbare Modellkatalog ändert sich im Laufe der Zeit. Fügen Sie in der Katalogübung für JavaScript 2.5.0 nach dem Abruf von `model` Folgendes hinzu, um die ausgewählte Variante mit der neuesten passenden Version im Katalog zu vergleichen:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Erwartetes Ergebnis:** Die IDs können übereinstimmen oder voneinander abweichen. Damit werden die Katalogmetadaten des SDK geprüft; es wird keine Aktualisierung erzwungen und kein Modell heruntergeladen, geladen oder aktualisiert. Prüfen Sie Variante, Größe, Lizenz und Hardwarekompatibilität, bevor Sie eine andere Version auswählen. Die Methode ist in der [versionsgebundenen Katalogquelle](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Die alten Python- `refresh_catalog()`, `is_model_upgradeable()`, und `upgrade_model()` Beispiele gehören zu einer veralteten API. Prüfen Sie die [aktuelle Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) und den Migrationsleitfaden für die installierte Version, bevor Sie eine explizite Aktualisierung versuchen. In diesem Lab wird keine gleichwertige öffentliche Funktion behauptet, sofern keine verifizierte API vorliegt.

### Übung 7: Ein Reasoning-Modell vergleichen

Probieren Sie einen zweiten Chatmodell-Alias aus, der auf Ihrem Gerät verfügbar ist. Wenn der Katalog `phi-4-mini-reasoning` für Ihre Hardware anbietet, vergleichen Sie ihn anhand derselben Matheaufgabe mit einem anderen verfügbaren Chatmodell. Die [Modellkarte](https://huggingface.co/microsoft/Phi-4-mini-reasoning) von Microsoft beschreibt den Schwerpunkt auf mathematischem Schlussfolgern.

Prüfen Sie beispielsweise die Aliase in `foundry model list`und führen Sie anschließend Folgendes separat aus:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Erwartetes Ergebnis:** Vergleichen Sie die Antworten mit 391 und beobachten Sie Antwortzeit und Ausgabelänge. Die Modelle können unterschiedliche oder falsche Antworten liefern. Ein Reasoning-Modell kann modellspezifische Marker enthalten. Gehen Sie nicht davon aus, dass alle Modelle Reasoning offenlegen oder dieselben Tags verwenden. Falls der Reasoning-Alias nicht verfügbar ist, vergleichen Sie stattdessen zwei verfügbare Chatmodelle.

Wenn ein Modell nicht gefunden wird oder sich nicht laden lässt, listen Sie den Katalog erneut auf und probieren Sie eine kompatible Variante aus. Lesen Sie die [CLI-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) und die SDK-Referenz für Ihre installierte Version, bevor Sie Hardwareeinstellungen ändern.

---

## Wichtigste Erkenntnisse

| Konzept | Das haben Sie gelernt |
|---------|------------------|
| Katalog und Cache | Verfügbare Modelle und heruntergeladene Modelle sind unterschiedliche Listen. |
| Lebenszyklus | Ermitteln → herunterladen → laden → verwenden → entladen. |
| Aliase | Kurznamen erleichtern die Auswahl einer geeigneten, verfügbaren Hardwarevariante. |
| Nativ und REST | In-Prozess-Inferenz benötigt keinen Webdienst; OpenAI-kompatible Clients verwenden den optionalen lokalen Endpunkt. |
| Versionen | SDK-Generationen haben unterschiedliche APIs. Verwenden Sie Beispiele, die zu Ihrem installierten Paket passen. |

## Ressourcen

- [Aktuelle SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-Migrationsleitfaden](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integration des Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native Chatvervollständigungen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Nächste Schritte

Fahren Sie fort mit [Teil 3: Das SDK mit OpenAI verwenden](part3-sdk-and-apis.md) um einen OpenAI-Client mit einem lokalen Modell zu verbinden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->