![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 6: Multi-Agenten-Workflows

> **Ziel:** Spezialisierte Agenten zu einem lokalen, sequenziellen Workflow verbinden und verstehen, wie Informationen zwischen ihnen weitergegeben werden.

## Warum mehrere Agenten?

In Teil 5 hast du einem Agenten eine Rolle zugewiesen. Ein Multi-Agenten-Workflow unterteilt eine größere Aufgabe in kleinere Rollen: Ein Agent erstellt beispielsweise Notizen, ein anderer schreibt einen Entwurf und ein dritter prüft ihn.

Durch diese Trennung lässt sich jeder Schritt leichter überprüfen, die Ergebnisse werden dadurch jedoch nicht automatisch korrekt. Jeder Agent kann Fehler wiederholen oder neue einführen. Überprüfe wichtige Aussagen daher anhand zuverlässiger Quellen.

![Multi-Agenten-Workflow](../../../translated_images/de/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Muster | Beschreibung |
|---------|-------------|
| Sequenziell | Die Ausgabe eines Schritts wird zur Eingabe des nächsten. |
| Feedbackschleife | Das Feedback eines Evaluators löst eine Überarbeitung aus, die einer Abbruchbedingung unterliegt. |
| Gemeinsames Modell | Die Agenten verwenden dasselbe lokale Modell oder denselben Endpunkt, aber unterschiedliche Anweisungen. Dadurch werden ihre Gesprächsverläufe nicht automatisch gemeinsam genutzt. |
| Strukturierte Übergabe | Eine validierte Struktur, etwa ein JSON-Objekt, kann die Verarbeitung der Ausgaben erleichtern. |

---

## Übungen

### Übung 1 – Die Multi-Agenten-Pipeline ausführen

Die Beispiele verwenden die Abfolge Researcher → Writer → Editor. Wähle eine Sprache und führe das vollständige Beispiel aus dem Stammverzeichnis des Repositorys aus. Das erstmalige Herunterladen des Modells und des Ausführungsproviders kann einige Zeit dauern.

<details>
<summary><strong>🐍 Python</strong></summary>

Richte mit Python 3.11–3.14 die Workshop-Umgebung ein:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Unter macOS oder Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Lies [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Es erstellt drei Agent Framework `Agent` -Objekte, die ein `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Lies [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Es verwendet drei Instanzen der selbst geschriebenen Beispiel- `ChatAgent`Implementierung, nicht Microsoft Agent Framework. Die Instanzen verwenden gemeinsam einen OpenAI-Client, der auf den lokalen Dienst verweist; dieser Multi-Agenten-Wrapper speichert keinen Gesprächsverlauf.

Verwende Node.js 22 oder höher, wie in den Workshop- `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Lies [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Es verwendet `AsAIAgent()` , um mit einem lokalen OpenAI-Chatclient drei Agent Framework-Agenten zu erstellen. Das Projekt zielt auf .NET 10 ab.

</details>

**Erwartetes Ergebnis:** Das Programm gibt Recherchenotizen, einen Entwurf und ein redaktionelles Urteil aus. Im Python-Beispiel wird `phi-4-mini`verwendet; die JavaScript- und C-# Beispiele verwenden `phi-3.5-mini`. Ausgabe und Modellverfügbarkeit können variieren. Wähle bei Bedarf einen anderen verfügbaren Chat-Alias.

### Übung 2 – Die Übergaben nachverfolgen

Finde diese drei Aufrufe in deinem Beispiel und verfolge den Datenfluss:

1. Der **Researcher** erhält das Thema und erstellt Notizen.
2. Der **Writer** erhält diese Notizen und verfasst einen Artikelentwurf.
3. Der **Editor** erhält sowohl die Notizen als auch den Entwurf und gibt ein Urteil ab.

In Python und JavaScript erfolgen die Übergaben über das Ergebnis des vorherigen Aufrufs: `.text`; C-# fügt die zurückgegebenen Antwortobjekte in die nächste Eingabeaufforderung ein. Der Code ruft jeden Agenten ausdrücklich der Reihe nach auf. Obwohl Python und C# Agent Framework- **Agenten**, verwenden, erstellt keines dieser drei Beispiele einen Agent Framework-Workflow: Die Reihenfolge wird im Anwendungscode festgelegt.

**Erwartetes Ergebnis:** Du kannst genau benennen, welchen Text jeder Agent erhält. Der Researcher verfügt in diesen Beispielen über kein Websuchtool: Seine „Recherche“ wird aus dem vorhandenen Wissen des Modells generiert und basiert nicht auf überprüften Belegen. Der Editor kann den Entwurf mit den Notizen vergleichen, aber nicht unabhängig feststellen, ob die Notizen zutreffen.

> **Tipp:** Ein Urteil wie `ACCEPT` oder `REVISE` ist hier lediglich generierter Text. Die Beispiele geben es aus, analysieren es jedoch nicht, wiederholen den Vorgang nicht und setzen keine Veröffentlichungsregeln durch.

### Übung 3 – Einen vierten Agenten hinzufügen

Erweitere eine Kopie deines ausgewählten Beispiels um einen Headline Writer, der nach dem Aufruf des Editors ausgeführt wird. Weise ihn an, drei unterschiedliche Überschriften vorzuschlagen, und übergib ihm den Entwurf. Verwende dasselbe Konstruktionsmuster wie bei den vorhandenen Agenten: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`oder C# `chatClient.AsAIAgent(...)`.

Füge das passende Beispiel nach der Ausgabe des Urteils des Editors, aber vor der Bereinigung ein. Diese Snippets verwenden die bereits in den Beispielen erstellten Variablen; es handelt sich nicht um eigenständige Programme.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Füge das Snippet in den vorhandenen `try` -Block ein, damit der Client weiterhin geöffnet ist.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Erwartetes Ergebnis:** Der neue Schritt gibt Vorschläge für Überschriften aus, die auf dem Entwurf basieren. In der vorhandenen Abfolge wird dieser Schritt unabhängig vom Urteil des Editors ausgeführt. Wenn er nur bei Zustimmung ausgeführt werden soll, musst du diese Entscheidung ausdrücklich implementieren und validieren, statt davon auszugehen, dass ein textuelles Urteil zuverlässig ist.

Du könntest stattdessen einen „Faktenprüfer“ hinzufügen, der Aussagen mit bereitgestellten Notizen vergleicht. Bezeichne ihn als **Konsistenzprüfer** sofern er keinen Zugriff auf unabhängige, vertrauenswürdige Quellen hat.

### Übung 4 – Einen Workflow entwerfen

Wähle einen Anwendungsbereich und beschreibe vor dem Schreiben des Codes die Ein- und Ausgaben der einzelnen Rollen:

| Anwendungsbereich | Beispielabfolge |
|--------|------------------|
| Code-Review | Analysierer → Prüfer → Zusammenfasser |
| Kundensupport | Klassifizierer → Antwortender → Qualitätsprüfer |
| Bildung | Quiz-Ersteller → Beantworter → Bewerter |
| Datenanalyse | Interpretierer → Analyst → Berichterstatter |

1. Lege drei Rollen und ihre Anweisungen fest.
2. Entscheide, welche Informationen an die einzelnen Schritte weitergegeben werden und was geschieht, wenn eine Antwort fehlt.
3. Implementiere eine sequenzielle Version anhand des Beispiels für deine Sprache.
4. Füge optional eine Überarbeitungsschleife mit einer maximalen Anzahl von Versuchen und einem klaren Ergebnis für den Fall hinzu, dass das Limit erreicht wird.

**Erwartetes Ergebnis:** Du kannst die Reihenfolge der Aufrufe, den Kontext für die einzelnen Rollen und den Zeitpunkt erklären, an dem der Workflow endet. Eine Feedbackschleife hinzuzufügen ist eine Erweiterung und keine Funktion, die bereits im Beispiel enthalten ist.

---

## Orchestrierungsmuster

### Sequenzielle Pipeline

![Sequenzielle Pipeline](../../../translated_images/de/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

In einer sequenziellen Pipeline wird jede Phase nach der vorherigen ausgeführt. Das Debuggen ist unkompliziert, weil du jede Übergabe überprüfen kannst.

### Feedbackschleife

![Feedbackschleife](../../../translated_images/de/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Ein Prüfer kann einen weiteren Versuch anfordern. Implementiere eine ausdrückliche Entscheidung, eine Versuchsbegrenzung und eine Fehlerbehandlung; das Urteil eines Modells allein ist kein zuverlässiger Kontrollmechanismus.

### Gemeinsamer Kontext

![Gemeinsamer Kontext](../../../translated_images/de/part6-shared-context.63704188ab4995e4.webp)

Ein gemeinsamer Client oder ein gemeinsames Modell spart Einrichtungsaufwand, sorgt aber nicht selbst dafür, dass der Gesprächsverlauf gemeinsam genutzt wird. In den Beispielen werden Notizen und Entwurf ausdrücklich in den Eingabeaufforderungen übergeben. Für größere Pipelines [bietet die sequenzielle Orchestrierung mit Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) Workflow-Builder; die Übergabe des Gesprächsverlaufs unterscheidet sich von den hier handgeschriebenen Eingabeaufforderungen. Sieh daher in der Anleitung nach, statt von einem identischen Verhalten auszugehen.

---

## Wichtigste Erkenntnisse

| Konzept | Was du gelernt hast |
|---------|-----------------|
| Spezialisierung | Anweisungen weisen jedem Agenten eine eigene Rolle zu. |
| Übergaben | Anwendungscode gibt ausgewählte Ausgaben an nachfolgende Schritte weiter. |
| Orchestrierung | Die Beispiele rufen Agenten sequenziell auf; sie verwenden keinen Workflow-Builder eines Frameworks. |
| Überprüfung | Generierte Recherchen und redaktionelle Urteile müssen unabhängig überprüft werden. |
| Feedback | Wiederholungen und Abbruchbedingungen müssen ausdrücklich implementiert werden. |

## Ressourcen

- [Foundry Local-Integration für Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI-Integration für Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sequenzielle Orchestrierung](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Nächste Schritte

Fahre fort mit [Teil 7: Zava Creative Writer](part7-zava-creative-writer.md) , um eine umfangreichere Multi-Agenten-Anwendung kennenzulernen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->