![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 3: Verwenden des Foundry Local SDK mit OpenAI

> **Ziel:** Eine Verbindung zu einem lokalen Modell herstellen und eine Streamingantwort beobachten.

## Übersicht

In Teil 2 haben Sie erfahren, wie das Foundry Local SDK ein Modell vorbereitet. In diesem Lab stellen Sie dem Modell eine Frage über eine native Sitzung oder einen OpenAI-kompatiblen Client.

Das SDK verwaltet die **Steuerungsebene**: – das Auffinden, Herunterladen und Laden des Modells. Für die **Datenebene**, kann ein OpenAI-Client eine Chat-Anfrage an den optionalen lokalen Webdienst senden, während eine native Sitzung im selben Prozess ausgeführt wird. Wählen Sie Python, JavaScript oder C#.

![SDK-Architektur](../../../translated_images/de/part3-sdk-architecture.9925e51f20a277e5.webp)

## Lernziele

Am Ende dieses Labs können Sie:

- Ein Modell mit dem Foundry Local SDK vorbereiten.
- Den optionalen Webdienst und seine lokale URL beschreiben.
- Eine Chat-Completions-Anfrage mit einer nativen Sitzung oder einem OpenAI-SDK-Client senden.
- Erklären, wie sich Streaming vom Empfang einer vollständigen Antwort unterscheidet.
- Nativen Chat im selben Prozess mit OpenAI-kompatiblem HTTP vergleichen.

---

## Voraussetzungen

Absolvieren Sie [Teil 1](part1-getting-started.md) und [Teil 2](part2-foundry-local-sdk.md). Installieren Sie Python 3.11–3.14, Node.js 22 oder höher oder das .NET 10 SDK für den gewählten Lernpfad. Der Python-Versionsbereich deckt auch die Agent-Framework-Abhängigkeit in den Workshop-Anforderungen ab.

Das C# -Projekt zielt auf .NET 10 ab. Weitere Informationen finden Sie unter [.NET-Lebenszyklus](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Für das erstmalige Herunterladen der Pakete und Modelle benötigen Sie Internetzugang. Modellverfügbarkeit und Hardwareunterstützung variieren. Verwenden Sie `foundry model list` um die für Ihr Gerät verfügbaren Aliase anzuzeigen.

---

## Lab-Übungen

### Übung 1: Entwicklungsumgebung einrichten

Verwenden Sie das Abhängigkeitsmanifest, das zu Ihrem gewählten Beispiel gehört. So bleiben die installierte API und das Beispiel aufeinander abgestimmt, anstatt SDK-Generationen zu vermischen.

<details>
<summary><b>🐍 Python</b></summary>

Erstellen und aktivieren Sie im Stammverzeichnis des Repositorys eine virtuelle Umgebung:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Unter macOS oder Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Das aktuelle Foundry-Paket heißt `foundry-local-sdk`, importiert wird es als `foundry_local_sdk`; `openai` stellt den Client bereit. Der alte `foundry_local` -Import und `FoundryLocalManager(alias)` -Bootstrap sind veraltete APIs. Siehe den [Migrationsleitfaden](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Das Projekt installiert `foundry-local-sdk` und `openai`. Die Datei `package.json` bestimmt die SDK-Version: Überprüfen Sie sie, bevor Sie ein Beispiel aus einer anderen Version verwenden.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Das Projekt verwendet Foundry Local- und OpenAI-NuGet-Pakete. Verwenden Sie für ein neues Projekt die [aktuelle SDK-Projektkonfiguration](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) und die plattformspezifischen Hinweise zu Ausführungsanbietern. Ältere Projektdateien, die auf das `0.9.x` WinML-Paket verweisen, sind veraltet. Kombinieren Sie deren Einstellungen nicht ohne Migration mit aktuellen SDK-Anweisungen.

</details>

### Übung 2: Eine Streaming-Chat-Completions-Anfrage ausführen

Öffnen Sie das vollständige Beispiel für Ihren Lernpfad und verfolgen Sie vor der Ausführung diese Schritte:

1. **Initialisieren Sie den Manager** und rufen Sie anhand eines Alias ein Modell aus dessen Katalog ab.
2. **Laden Sie das Modell herunter und laden Sie es** damit es für die Inferenz bereit ist.
3. **Wählen Sie den Anfragepfad:** Python und C# verwenden den lokalen Webdienst und einen OpenAI-Client. JavaScript erstellt eine native `ChatSession`, daher wird der Webdienst nicht gestartet.
4. **Senden Sie eine Chat-Completions-Anfrage** mit dem geladenen Modell. Geben Sie jeden Textabschnitt aus, sobald er eintrifft, und räumen Sie anschließend auf.

<details>
<summary><b>🐍 Python – <code>python/foundry-local.py</code></b></summary>

Lesen Sie [`foundry-local.py`](../../../python/foundry-local.py)und führen Sie die Datei anschließend im `python` Verzeichnis aus:

```bash
python foundry-local.py
```

Achten Sie auf `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, `model.download()` / `model.load()`und `manager.start_web_service()`. Anschließend erstellt das Beispiel die OpenAI-Basis-URL anhand von `manager.urls[0]`. Der API-Schlüssel ist ein Platzhalter für diesen lokalen Endpunkt.

</details>

<details>
<summary><b>📘 JavaScript – <code>javascript/foundry-local.mjs</code></b></summary>

Lesen Sie [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)und führen Sie die Datei anschließend im `javascript` Verzeichnis aus:

```bash
node foundry-local.mjs
```

Der Manager ist der Rückgabewert von `FoundryLocalManager.create()`. Das Beispiel ruft ein Modell über `manager.catalog`ab und lädt es. Anschließend erstellt es ein `ChatSession` und ein `Request`. Die `for await` -Schleife gibt Textelemente aus `processStreamingRequest()`. Sitzung, Modell und Manager werden in `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Lesen Sie [`BasicChat.cs`](../../../csharp/BasicChat.cs). Der Router des Repositorys führt dieses Beispiel im `csharp` Verzeichnis aus:

```bash
dotnet run chat
```

Folgen Sie `CreateAsync`, der Katalogsuche sowie dem Herunterladen und Laden; anschließend folgt der OpenAI `ChatClient` -Aufruf. Ein weiteres aktuelles Beispiel finden Sie im [offiziellen C# Webserver-Beispiel](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Sie sollten eine Antwort auf eine Frage zum Goldenen Schnitt erhalten. Der genaue Wortlaut variiert. Beim ersten Durchlauf kann das Herunterladen eines Modells oder von Ausführungsanbietern einige Zeit dauern. Wenn ein Alias nicht verfügbar ist, wählen Sie ein anderes Chatmodell aus dem Katalog.

> **Fehlerbehebung:** Wenn der OpenAI-Client keine Verbindung herstellen kann, prüfen Sie, ob der Webdienst gestartet wurde, bevor seine URL ausgelesen wurde, und ob der Client diese URL mit `/v1`verwendet. Verwenden Sie keinen geratenen Port. Vergleichen Sie die [offiziellen Integrationsbeispiele](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Wenn unter Windows bei der umgeleiteten Python-Ausgabe ein `UnicodeEncodeError`ausgelöst wird, setzen Sie in PowerShell vor der Ausführung des Beispiels `$env:PYTHONIOENCODING = "utf-8"` . Modellantworten können Zeichen enthalten, die nicht zur Standardkodierung des Terminals gehören.

### Übung 3: Mit Prompts experimentieren

Sobald Ihr Beispiel läuft, ändern Sie jeweils eine Sache und vergleichen Sie die Ergebnisse:

1. Ändern Sie die Frage des Benutzers. Welche Informationen benötigt das Modell, um sie zu beantworten?
2. Fügen Sie eine Systemnachricht hinzu, die die Rolle des Assistenten beschreibt, und lassen Sie die Benutzerfrage unverändert.
3. Testen Sie eine nicht gestreamte Completion: Der Client gibt die vollständige Antwort zurück, statt die Abschnitte bei ihrem Eintreffen auszugeben. Folgen Sie dem [Integrationsleitfaden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) für Ihre Sprache und das installierte SDK.
4. Ändern Sie den Alias in den eines anderen verfügbaren Chatmodells. Vergleichen Sie Antwortzeit und Qualität, nicht nur die Downloadgröße.

Ein Alias ist der Kurzname für die Suche im Katalog; `model.id` bezeichnet die ausgewählte Variante. HTTP-Clients verwenden diese ID in ihren Anfragen, während die native JavaScript-Sitzung anhand des Modellobjekts erstellt wird.

### Übung 4: Nativen Chat ausprobieren

Die oben gezeigten Python- und C# -Beispiele verwenden einen lokalen HTTP-Endpunkt. Das JavaScript-Beispiel verwendet nativen Chat, der im selben Prozess ausgeführt wird und keinen Start dieses Endpunkts erfordert. Das ist nützlich, wenn Ihre Anwendung keinen externen HTTP-Client benötigt.

Die APIs unterscheiden sich je nach SDK-Generation. Das JavaScript-Paket 2.5.0 unterstützt `ChatSession`. Die ältere direkte `ChatClient` ist veraltet. Der [Leitfaden für nativen Chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) veranschaulicht native Sitzungen. Verwenden Sie das vollständige Beispiel und die Abhängigkeitsversionen, die zur ausgewählten API gehören.

---

## Wichtigste Erkenntnisse

| Konzept | Erkenntnis |
|---------|------------------|
| Steuerungsebene | Foundry Local bereitet das Modell vor und verwaltet es. |
| Datenebene | Der Inferenzclient sendet einen Prompt und empfängt eine Antwort. |
| Dynamischer Endpunkt | Lesen Sie die Dienst-URL nach dem Start aus und verwenden Sie sie mit `/v1`. |
| Streaming | Eine Antwort trifft abschnittsweise statt als vollständige Nachricht ein. |
| Kompatibilität | Foundry Local unterstützt OpenAI-kompatible Schnittstellen. Einzelne Funktionen und Modelle können sich unterscheiden. |
| Nativer Chat | Inferenz im selben Prozess ist eine Alternative zu einem lokalen HTTP-Client. |

## Ressourcen

- [Aktuelle SDK-Referenz](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-Migrationsleitfaden](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-kompatible Inferenzintegration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native Chat-Completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Nächste Schritte

Fahren Sie fort mit [Teil 4: Erstellen einer RAG-Anwendung](part4-rag-fundamentals.md) um zu erfahren, wie Sie die Antworten eines lokalen Modells mit Ihren eigenen Dokumenten fundieren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->