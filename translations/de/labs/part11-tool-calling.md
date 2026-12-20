![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Teil 11: Tool-Aufrufe mit lokalen Modellen

> **Ziel:** Aktiviere dein lokales Modell, damit es externe Funktionen aufrufen kann (Tools) und so Echtzeitdaten abrufen, Berechnungen durchführen oder mit APIs interagieren kann – alles privat auf deinem Gerät.

## Was sind Tool-Aufrufe?

Tool-Aufrufe (auch bekannt als **Funktionsaufrufe**) ermöglichen es einem Sprachmodell, die Ausführung von Funktionen anzufordern, die du definierst. Anstatt eine Antwort zu erraten, erkennt das Modell, wann ein Tool hilfreich wäre, und gibt eine strukturierte Anfrage zurück, die dein Code ausführen kann. Deine Anwendung führt die Funktion aus, sendet das Ergebnis zurück, und das Modell bezieht diese Informationen in seine endgültige Antwort ein.

![Ablauf eines Tool-Aufrufs](../../../images/tool-calling-flow.svg)

Dieses Muster ist für die Entwicklung von Agenten unverzichtbar, die Folgendes können:

- **Aktuelle Daten abrufen** (Wetter, Aktienkurse, Datenbankabfragen)
- **Präzise Berechnungen durchführen** (Mathematik, Einheitenumrechnungen)
- **Aktionen ausführen** (E-Mails senden, Tickets erstellen, Einträge aktualisieren)
- **Auf private Systeme zugreifen** (interne APIs, Dateisysteme)

---

## So funktionieren Tool-Aufrufe

Der Ablauf eines Tool-Aufrufs umfasst vier Phasen:

| Phase | Was passiert |
|-------|-------------|
| **1. Tools definieren** | Du beschreibst verfügbare Funktionen mithilfe von JSON Schema – Name, Beschreibung und Parameter |
| **2. Das Modell entscheidet** | Das Modell erhält deine Nachricht sowie die Tool-Definitionen. Wenn ein Tool hilfreich wäre, gibt es eine `tool_calls` Antwort statt einer Textantwort |
| **3. Lokal ausführen** | Dein Code verarbeitet den Tool-Aufruf, führt die Funktion aus und erfasst das Ergebnis |
| **4. Endgültige Antwort** | Du sendest das Tool-Ergebnis an das Modell zurück, das daraufhin seine endgültige Antwort erstellt |

> **Wichtiger Punkt:** Das Modell führt niemals Code aus. Es *fordert lediglich an,* dass ein Tool aufgerufen wird. Deine Anwendung entscheidet, ob sie dieser Anfrage nachkommt – so behältst du die volle Kontrolle.

---

## Welche Modelle unterstützen Tool-Aufrufe?

Nicht jedes Modell unterstützt Tool-Aufrufe. Der Katalog enthält Modelle wie `qwen2.5-0.5b`, `qwen3-0.6b` und `phi-4-mini` die diese Funktion unterstützen. Verfügbarkeit, Funktionen und Downloadgrößen können je nach Variante variieren und sich ändern, wenn der Katalog aktualisiert wird.

Prüfe das Modell, das du verwenden möchtest:

```bash
foundry model info qwen2.5-0.5b -o json
```

Achte auf `supportsToolCalling` und prüfe die ausgewählte Variante, bevor du ein Beispiel ausführst. In diesem Lab wird `qwen2.5-0.5b`verwendet; auch ein unterstütztes Modell kann einen unerwarteten Tool-Aufruf erzeugen oder auf einen Aufruf verzichten.

---

## Lernziele

Am Ende dieses Labs kannst du:

- das Muster der Tool-Aufrufe und seine Bedeutung für KI-Agenten erklären
- Tool-Schemas im OpenAI-Format für Funktionsaufrufe definieren
- den mehrstufigen Ablauf einer Unterhaltung mit Tool-Aufrufen handhaben
- Tool-Aufrufe lokal ausführen und Ergebnisse an das Modell zurückgeben
- das passende Modell für Szenarien mit Tool-Aufrufen auswählen

---

## Voraussetzungen

| Anforderung | Details |
|-------------|---------|
| **Foundry Local CLI** | Installiert und auf deinem `PATH` ([Teil 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript oder C# SDK installiert ([Teil 2](part2-foundry-local-sdk.md)) |
| **Ein Modell mit Tool-Aufruf-Unterstützung** | qwen2.5-0.5b (wird automatisch heruntergeladen) |

---

## Übungen

### Übung 1 — Den Ablauf eines Tool-Aufrufs verstehen

Sieh dir zunächst dieses Sequenzdiagramm an, bevor du Code schreibst:

![Sequenzdiagramm eines Tool-Aufrufs](../../../images/tool-calling-sequence.svg)

**Wichtige Beobachtungen:**

1. Du definierst die Tools im Voraus als JSON-Schema-Objekte
2. Die Antwort des Modells enthält `tool_calls` statt regulärer Inhalte
3. Jeder Tool-Aufruf hat eine eindeutige `id` auf die du dich beziehen musst, wenn du Ergebnisse zurückgibst
4. Das Modell sieht alle vorherigen Nachrichten *sowie* die Tool-Ergebnisse, wenn es die endgültige Antwort generiert
5. Eine einzelne Antwort kann mehrere Tool-Aufrufe enthalten

> **Diskussion:** Warum gibt das Modell Tool-Aufrufe zurück, anstatt Funktionen direkt auszuführen? Welche Sicherheitsvorteile bietet das?

---

### Übung 2 — Tool-Schemas definieren

Tools werden im standardisierten OpenAI-Format für Funktionsaufrufe definiert. Jedes Tool benötigt:

- **`type`**: immer `"function"`
- **`function.name`**: Einen aussagekräftigen Funktionsnamen (z. B. `get_weather`)
- **`function.description`**: Eine klare Beschreibung – anhand dieser entscheidet das Modell, wann das Tool aufgerufen wird
- **`function.parameters`**: Ein JSON-Schema-Objekt, das die erwarteten Argumente beschreibt

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Bewährte Vorgehensweisen für Tool-Beschreibungen:**
> - Sei konkret: „Das aktuelle Wetter für eine bestimmte Stadt abrufen“ ist besser als „Wetter abrufen“
> - Beschreibe Parameter klar: Das Modell liest diese Beschreibungen, um die passenden Werte einzusetzen
> - Kennzeichne erforderliche und optionale Parameter – das hilft dem Modell zu entscheiden, wonach es fragen soll

---

### Übung 3 — Beispiele für Tool-Aufrufe ausführen

Jedes Sprachbeispiel definiert zwei Tools (`get_weather` und `get_population`), sendet eine Frage, die möglicherweise einen Tool-Aufruf auslöst, führt angeforderte Tools lokal aus und sendet das Ergebnis für eine endgültige Antwort zurück.

Die Beispiel-Tools geben **simulierte Daten zurück**: Das Wetter ist fest codiert, und die Bevölkerungswerte stammen aus einer kleinen Nachschlagetabelle. Die Beispiele kontaktieren keinen Wetterdienst und rufen keine Live-Informationen ab. Ein Modell kann außerdem auf die Verwendung eines Tools verzichten, eine leere Antwort zurückgeben oder eine ungenaue endgültige Antwort geben. Vergleiche seine Antwort daher mit dem angezeigten Tool-Ergebnis. Eine als gewöhnlicher Text ausgegebene Funktionsanfrage ist kein strukturierter Tool-Aufruf und wird von den Beispielen nicht ausgeführt.

<details>
<summary><strong>🐍 Python</strong></summary>

**Voraussetzungen:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Ausführen:**
```bash
python foundry-local-tool-calling.py
```

> **Fehlerbehebung:** Unter Windows kannst du, falls eine umgeleitete Ausgabe einen Fehler auslöst, `UnicodeEncodeError`ausführen `$env:PYTHONIOENCODING = "utf-8"` in PowerShell, bevor du das Beispiel startest.

**Erwartete Ausgabe:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Code-Erklärung** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Voraussetzungen:**
```bash
cd javascript
npm install
```

**Ausführen:**
```bash
node foundry-local-tool-calling.mjs
```

**Erwartete Ausgabe:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Code-Erklärung** (`javascript/foundry-local-tool-calling.mjs`):

Das Foundry Local SDK lädt das Modell und startet den lokalen Dienst. Das Beispiel übergibt `model.id` als `modelId` an eine Hilfsfunktion, die das OpenAI SDK verwendet, um die Nachrichten und Tool-Definitionen zu senden:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Im übrigen Beispiel wird `assistantMessage.tool_calls`geprüft, jede angeforderte lokale Funktion ausgeführt und die Ergebnisse werden an das Modell zurückgesendet. Die Ausgabe hängt vom Modell und vom jeweiligen Durchlauf ab; prüfe die endgültige Antwort anhand des Tool-Ergebnisses.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Voraussetzungen:**
```bash
cd csharp
dotnet restore
```

**Ausführen:**
```bash
dotnet run toolcall
```

**Erwartete Ausgabe:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Code-Erklärung** (`csharp/ToolCalling.cs`):

C# verwendet den `ChatTool.CreateFunctionTool` Hilfsfunktion zum Definieren von Tools:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Übung 4 — Der Ablauf einer Unterhaltung mit Tool-Aufrufen

Es ist entscheidend, die Nachrichtenstruktur zu verstehen. Hier ist der vollständige Ablauf mit dem `messages` Array in jeder Phase:

**Phase 1 — Erste Anfrage:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Phase 2 — Das Modell antwortet mit tool_calls (und nicht mit Inhalten):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Phase 3 — Du fügst die Assistentennachricht UND das Tool-Ergebnis hinzu:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Phase 4 — Das Modell erstellt die endgültige Antwort anhand des Tool-Ergebnisses.**

> **Wichtig:** Das `tool_call_id` in der Tool-Nachricht muss mit dem `id` des Tool-Aufrufs übereinstimmen. So ordnet das Modell Ergebnisse den Anfragen zu.

---

### Übung 5 — Mehrere Tool-Aufrufe

Ein Modell kann in einer einzelnen Antwort mehrere Tool-Aufrufe anfordern. Ändere die Nutzernachricht, um mehrere Aufrufe auszulösen:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Das Modell kann zwei `tool_calls` zurückgeben – einen für `get_weather` und einen für `get_population`. Das Beispiel verarbeitet mehrere Aufrufe, indem es sie der Reihe nach durchläuft. Das Modell könnte aber auch weniger Aufrufe ausführen oder direkt antworten.

> **Probiere es aus:** Ändere die Nutzernachricht und führe das Beispiel erneut aus. Ruft das Modell beide Tools auf?

---

### Übung 6 — Eigenes Tool hinzufügen

Erweitere eines der Beispiele um ein neues Tool. Füge zum Beispiel ein `get_time` Tool hinzu:

1. Definiere das Tool-Schema:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Füge die Ausführungslogik hinzu:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Füge das Tool zum `tools` Array hinzu und teste mit: „Wie spät ist es in Tokio?“

> **Herausforderung:** Füge ein Tool hinzu, das eine Berechnung durchführt, z. B. eines, `convert_temperature` das zwischen Celsius und Fahrenheit umrechnet. Teste es mit: „Rechne 100 °F in Celsius um.“

---

### Übung 7 — Lokale Clients für Tool-Aufrufe vergleichen

Die Python- und JavaScript-Beispiele verwenden das OpenAI SDK mit dem lokalen REST-Endpunkt von Foundry Local. Das Foundry Local SDK bietet außerdem eine native Sitzungs-API, für die kein HTTP-Client erforderlich ist.

Vergleiche die Anfrage- und Tool-Ergebnisschleife des Beispiels mit dem JavaScript-Beispiel unter [Tool-Aufrufe mit Foundry Local verwenden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Bei beiden Ansätzen verarbeitet deine Anwendung die angeforderte Funktion und gibt ihr Ergebnis an das Modell zurück.

---

### Übung 8 — Verständnis von tool_choice

Der Parameter `tool_choice` legt fest, wie das Modell Tools verwenden soll:

| Wert | Verhalten |
|-------|-----------|
| `"auto"` | Das Modell entscheidet, ob ein Tool aufgerufen wird (Standard) |
| `"none"` | Das Modell ruft keine Tools auf, selbst wenn welche bereitgestellt wurden |
| `"required"` | Mindestens einen Tool-Aufruf anfordern (nach Möglichkeit) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Das angegebene Tool anfordern (nach Möglichkeit) |

Probiere jede Option im Python-Beispiel aus:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Hinweis:** Die Unterstützung variiert je nach Modell. Die Optionen `"required"` und „benannte Funktion“ werden nach Möglichkeit umgesetzt. Prüfe daher immer, ob die Antwort Tool-Aufrufe enthält, bevor du sie verarbeitest.

---

## Häufige Fallstricke

| Problem | Lösung |
|---------|----------|
| Das Modell ruft niemals Tools auf | Prüfe, ob das Modell Tool-Aufrufe unterstützt, und versuche es mit einer Eingabeaufforderung, die eines der definierten Tools erfordert. |
| `tool_call_id` stimmt nicht überein | Verwende immer die `id` aus der Tool-Aufruf-Antwort und keinen fest codierten Wert |
| Das Modell gibt fehlerhaftes JSON in `arguments` | zurück. Kleinere Modelle erzeugen gelegentlich ungültiges JSON. Verwende einen try `JSON.parse()` catch/Block |
| Das Modell ruft ein nicht vorhandenes Tool auf | Füge in deiner `execute_tool` Funktion |
| Eine Endlosschleife bei Tool-Aufrufen | Lege eine maximale Anzahl von Durchläufen fest (z. B. 5) um Endlosschleifen zu verhindern |

---

## Wichtigste Erkenntnisse

1. **Tool-Aufrufe** ermöglichen es Modellen, die Ausführung von Funktionen anzufordern, anstatt Antworten zu erraten
2. Das Modell **führt niemals Code aus**; deine Anwendung entscheidet, was ausgeführt wird
3. Tools werden als **JSON-Schema** -Objekte im OpenAI-Format für Funktionsaufrufe definiert
4. Die Unterhaltung folgt einem **mehrstufigen Muster**: Nutzer, dann Assistent (tool_calls), dann Tool (Ergebnisse), dann Assistent (endgültige Antwort)
5. Prüfe immer, ob dein ausgewähltes **Modell und deine Variante Tool-Aufrufe unterstützen**.
6. Verwende einen OpenAI-kompatiblen lokalen Endpunkt oder die native Sitzungs-API des SDK, um Anfragen für Tool-Aufrufe zu senden

---

Weiter zu [Teil 12: Eine Web-UI für den Zava Creative Writer erstellen](part12-zava-ui.md) und ergänze die Multi-Agenten-Pipeline um eine browserbasierte Benutzeroberfläche mit Echtzeit-Streaming.

---

[← Teil 10: Benutzerdefinierte Modelle](part10-custom-models.md) | [Teil 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->