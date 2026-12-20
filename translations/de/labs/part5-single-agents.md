![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 5: KI-Agenten mit dem Agent Framework erstellen

> **Ziel:** Erstellen Sie einen Agenten mit Anweisungen und einer festgelegten Rolle, der von einem lokalen Foundry Local-Modell unterstützt wird.

## Was ist ein KI-Agent?

In Teil 3 haben Sie einem Modell einen Prompt gesendet. Ein Agent ergänzt dieses Modell um Anweisungen und eine Möglichkeit, Aufgaben auszuführen: Sie können ihn beispielsweise bitten, als hilfreicher Code-Reviewer zu agieren. Einige Agenten können auch Tools verwenden oder den Gesprächsverlauf beibehalten, aber diese Funktionen müssen konfiguriert werden; das Wort „Agent“ allein garantiert sie nicht.

In diesem Lab führen Sie einen Agenten aus, ändern seine Rolle und untersuchen, wie sich Kontext zwischen Gesprächsrunden übertragen lässt. Das Modell generiert weiterhin die Antwort; überprüfen Sie daher wichtige Ergebnisse.

![ChatAgent-Muster](../../../translated_images/de/part5-agent-pattern.36289d1421169525.webp)

## Das Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) bietet Agentenabstraktionen für verschiedene Modellanbieter. Python verwendet die Foundry Local-Integration. C# # umschließt einen generischen OpenAI-kompatiblen Chat-Client, der auf den lokalen Dienst verweist; im [Integrationsleitfaden für Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) wird derzeit kein nativer .NET-Anbieter aufgeführt. Das JavaScript-Beispiel implementiert stattdessen einen kleinen **selbst geschriebenen** `ChatAgent` Wrapper um den OpenAI-Client; es handelt sich nicht um eine Integration des Agent Frameworks.

| Konzept | In diesem Workshop |
|---------|------------------|
| Client | Verbindet den Agenten mit einem lokalen Modell. |
| Anweisungen | Beschreiben die Rolle und das gewünschte Verhalten. |
| Ausführen | Sendet eine Aufgabe und empfängt eine Antwort. |
| Sitzung oder Verlauf | Übernimmt vorherige Gesprächsrunden, wenn sie ausdrücklich wiederverwendet werden. |

---

## Übungen

### Übung 1 – Das Agentenmuster verstehen

Ein Agent kombiniert einen Modell-Client mit Anweisungen und einem Aufruf. Anweisungen unterscheiden sich von der Benutzernachricht: Sie beschreiben die dauerhafte Rolle des Agenten, während die Benutzernachricht ihm eine Aufgabe für diesen Aufruf gibt.

Stellen Sie sich einen Code-Reviewer vor. Seine Anweisungen könnten ihn um konstruktives Feedback bitten; die Nachricht eines Benutzers enthält den zu überprüfenden Code. Wie könnte sich die Antwort ändern, wenn die Anweisungen stattdessen um eine kurze Zusammenfassung bäten?

### Übung 2 – Das Einzelagentenbeispiel ausführen

Wählen Sie eine Sprache aus. Beim ersten Durchlauf werden möglicherweise ein Modell und Ausführungsanbieter heruntergeladen. Planen Sie daher ausreichend Zeit und Speicherplatz ein. Die Beispiele verwenden unterschiedliche Aliase: Python verwendet `phi-4-mini`; JavaScript und C# # verwenden `phi-3.5-mini`. Wenn ein Alias nicht verfügbar ist, wählen Sie ein kompatibles Chatmodell aus `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Verwenden Sie Python 3.11–3.14. Richten Sie die Workshop-Umgebung vom Repository-Stammverzeichnis aus ein:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Unter macOS oder Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Lesen Sie [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Es importiert `Agent` aus `agent_framework` und `FoundryLocalClient` aus `agent_framework.foundry`, erstellt `FoundryLocalClient(model=alias)`und übergibt es an `Agent(client=client, ...)`. Es gibt `result.text`aus und verwendet anschließend `agent.run(..., stream=True)` für eine gestreamte Antwort. Der Client bereitet das Modell und den lokalen HTTP-Dienst vor; das Beispiel schließt beim Beenden den Client und den Manager. Weitere Informationen finden Sie im [offiziellen Foundry Local-Integrationsleitfaden](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Verwenden Sie Node.js 22 oder höher. Lesen Sie [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` gibt den Manager zurück, der den Webdienst startet. Das Beispiel lädt das Modell und erstellt einen OpenAI-Client mithilfe der ermittelten URL sowie `/v1`. Die eigene `ChatAgent` sendet die Anweisungen, den gespeicherten Verlauf und die Benutzernachricht; sie speichert jede Gesprächsrunde in einem Array im Arbeitsspeicher.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Lesen Sie [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)Client, der auf die ermittelte URL verweist. `ChatClient` verpackt diesen Client als Agent des Agent Frameworks und `AsAIAgent()` gibt eine Antwort zurück; `AIAgent`. `RunAsync()` liefert Aktualisierungen. Das Projekt zielt auf .NET 10 ab und verweist auf `RunStreamingAsync()` 1.28.0. Für neuere Versionen sehen Sie in den `Microsoft.Agents.AI.OpenAI` Versionshinweisen zum Agent Framework [und der](https://github.com/microsoft/agent-framework/releases) offiziellen OpenAI-Integration [nach.](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Erwartetes Ergebnis:** Python und C# # geben einen vollständigen Witz und eine gestreamte Antwort aus. Das JavaScript-Beispiel gibt eine vollständige Antwort aus. Der Wortlaut variiert je nach Modell und Ausführung.

> **Fehlerbehebung:** Wenn das Modell nicht gefunden wird oder sich nicht laden lässt, prüfen Sie die verfügbaren Aliase und die Hardware in den Teilen 1–2. Überprüfen Sie die Abhängigkeitsversionen im Manifest des ausgewählten Projekts, statt Beispiele älterer SDKs zu mischen.

### Übung 3 – Die Persona ändern

Anweisungen helfen dabei, die Antwort eines Agenten zu gestalten. Probieren Sie eine der folgenden Rollen aus, indem Sie den `instructions` Text im ausgewählten Beispiel ersetzen:

| Persona | Beispielanweisungen |
|---------|----------------------|
| Code-Reviewer | „Gib konstruktives Feedback zu Lesbarkeit und Korrektheit.“ |
| Reiseführer | „Schlage Aktivitäten für Besucher vor und erkläre jede Auswahl kurz.“ |
| Sokratischer Tutor | „Leite Lernende mit Fragen an, statt sofort die Antwort zu geben.“ |
| Technischer Redakteur | „Erkläre technische Konzepte verständlich und füge ein kurzes Beispiel hinzu.“ |

1. Ändern Sie den Benutzer-Prompt passend zur Rolle.
2. Führen Sie das Beispiel erneut aus und vergleichen Sie die Antwort mit dem Original.
3. Formulieren Sie die Anweisungen genauer und probieren Sie es noch einmal.

**Erwartetes Ergebnis:** Die Antwort sollte die neue Rolle widerspiegeln, doch Anweisungen garantieren keine korrekte oder regelkonforme Ausgabe.

### Übung 4 – Kontext zwischen Gesprächsrunden übertragen

Die Anweisungen eines Agenten bedeuten nicht automatisch, dass unabhängige Aufrufe ein Gespräch gemeinsam nutzen. Eine **Sitzung** enthält den Kontext eines Gesprächs; verwenden Sie sie für beide Aufrufe erneut. Die Python- und C# #-Einzelagentenbeispiele dieses Workshops übergeben keine gemeinsame Sitzung. Daher sollten ihre zwei Aufrufe nicht als Demonstration von Gedächtnis dargestellt werden. Ändern Sie für diese Übung die Anweisungen des Agenten in „Du bist ein hilfreicher Assistent“, bevor Sie die Aufrufe ersetzen.

Fügen Sie im Python-Beispiel nach dem Erstellen von `agent`die nicht gestreamten und gestreamten Demonstrationsblöcke innerhalb von `try` durch Folgendes:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Fügen Sie im C# #-Beispiel nach dem Erstellen von `joker`Folgendes ein und ersetzen Sie den Code ab `var prompt` bis zur gestreamten Ausgabe:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Dies sind Ergänzungen innerhalb der vorhandenen Beispielmethoden, keine eigenständigen Dateien. Im JavaScript-Beispiel für einen einzelnen Agenten wird `this.history`bereits beibehalten. Ersetzen Sie den vorhandenen `agent.run()` Aufruf und die Ausgabeanweisung vor der Bereinigung durch Folgendes:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Beide Aufrufe verwenden dieselbe Agenteninstanz. Ihr Verlauf befindet sich nur im Arbeitsspeicher und geht verloren, wenn der Prozess endet.

**Erwartetes Ergebnis:** Die zweite Antwort kann den Namen aus der ersten Gesprächsrunde verwenden. Falls nicht, überprüfen Sie die Nachrichten oder die Sitzung und versuchen Sie es erneut; generierte Antworten sind nicht deterministisch. Weitere Informationen finden Sie unter [Gespräche und Gedächtnis im Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Übung 5 – Strukturierte Ausgabe anfordern

Bitten Sie den Agenten, ein JSON-Objekt mit den Feldern `sentiment` und `summary` für einen kurzen Satz zurückzugeben. Die folgende Python-Übung baut auf dem vorhandenen Einzelagentenbeispiel auf: Fügen Sie `import json` bei den Imports hinzu, ändern Sie die Anweisungen des Agenten in `Return only JSON with string fields sentiment and summary.`und ersetzen Sie die Demonstrationsaufrufe innerhalb von `try` durch Folgendes:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

Wenden Sie in JavaScript oder C## dieselbe Änderung an den Anweisungen an und verwenden Sie den zurückgegebenen Text des Beispiels mit `JSON.parse` bzw. `System.Text.Json.JsonDocument.Parse`. Behandeln Sie Parsingfehler und prüfen Sie vor der Verwendung, ob beide Felder vorhanden sind und Zeichenfolgen enthalten. Führen Sie das Beispiel mehrmals aus und vergleichen Sie bei fehlgeschlagener Validierung die unverarbeiteten Antworten.

**Erwartetes Ergebnis:** Sie erhalten möglicherweise ein brauchbares JSON-Objekt, aber Anweisungen allein erzwingen kein Schema und garantieren keine gültige Antwort. Betrachten Sie die vom Modell selbst angegebene Konfidenz niemals als kalibrierte Wahrscheinlichkeit. Informationen zu unterstützten Optionen für strukturierte Ausgaben finden Sie im [Leitfaden für strukturierte Ausgaben im Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Wichtigste Erkenntnisse

| Konzept | Das haben Sie gelernt |
|---------|-----------------|
| Rolle | Anweisungen leiten das Verhalten, garantieren es aber nicht. |
| Framework und eigener Code | Python und C# # verwenden das Agent Framework; JavaScript implementiert einen eigenen Wrapper. |
| Gespräch | Verwenden Sie eine Sitzung erneut oder behalten Sie den Verlauf explizit bei, um den Kontext zu übertragen. |
| Strukturierte Ausgabe | Parsen und validieren Sie die Modellausgabe, auch wenn JSON angefordert wurde. |
| Lokale Ausführung | Foundry Local führt das Modell auf dem Gerät aus; für anfängliche Downloads ist eine Internetverbindung erforderlich. |

## Nächste Schritte

Fahren Sie mit [Teil 6: Multi-Agenten-Workflows](part6-multi-agent-workflows.md) fort, um spezialisierte Agenten zu einer Pipeline zu verbinden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->