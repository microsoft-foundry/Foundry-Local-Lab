![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 11: Toolaanroepen met lokale modellen

> **Doel:** Je lokale model externe functies laten aanroepen (tools) zodat het realtimegegevens kan ophalen, berekeningen kan uitvoeren of met API's kan communiceren — allemaal privé op je apparaat.

## Wat is toolaanroepen?

Toolaanroepen (ook bekend als **functieaanroepen**) stelt een taalmodel in staat om de uitvoering aan te vragen van functies die jij definieert. In plaats van een antwoord te raden, herkent het model wanneer een tool van pas kan komen en geeft het een gestructureerd verzoek terug dat je code kan uitvoeren. Je toepassing voert de functie uit, stuurt het resultaat terug en het model verwerkt die informatie in zijn uiteindelijke antwoord.

![Stroom van toolaanroepen](../../../images/tool-calling-flow.svg)

Dit patroon is essentieel voor het bouwen van agents die het volgende kunnen:

- **Livegegevens opzoeken** (weer, aandelenkoersen, databasequery's)
- **Nauwkeurige berekeningen uitvoeren** (wiskunde, eenheden omrekenen)
- **Acties uitvoeren** (e-mails versturen, tickets aanmaken, gegevens bijwerken)
- **Toegang krijgen tot privésystemen** (interne API's, bestandssystemen)

---

## Hoe werken toolaanroepen?

De stroom van toolaanroepen bestaat uit vier stappen:

| Stap | Wat gebeurt er |
|-------|-------------|
| **1. Tools definiëren** | Je beschrijft beschikbare functies met JSON Schema — naam, beschrijving en parameters |
| **2. Het model beslist** | Het model ontvangt je bericht en de tooldefinities. Als een tool van pas kan komen, geeft het een `tool_calls` antwoord terug in plaats van een tekstueel antwoord |
| **3. Lokaal uitvoeren** | Je code verwerkt de toolaanroep, voert de functie uit en verzamelt het resultaat |
| **4. Uiteindelijke antwoord** | Je stuurt het toolresultaat terug naar het model, dat vervolgens zijn uiteindelijke antwoord geeft |

> **Belangrijk:** Het model voert nooit code uit. Het *vraagt alleen* om een tool aan te roepen. Je toepassing beslist of dat verzoek wordt ingewilligd — zo houd je de volledige controle.

---

## Welke modellen ondersteunen toolaanroepen?

Niet elk model ondersteunt toolaanroepen. De catalogus bevat modellen zoals `qwen2.5-0.5b`, `qwen3-0.6b` en `phi-4-mini` die deze mogelijkheid aangeven. Beschikbaarheid, mogelijkheden en downloadgroottes kunnen per variant verschillen en veranderen wanneer de catalogus wordt bijgewerkt.

Controleer het model dat je wilt gebruiken:

```bash
foundry model info qwen2.5-0.5b -o json
```

Zoek naar `supportsToolCalling` en controleer de geselecteerde variant voordat je een voorbeeld uitvoert. In dit practicum gebruiken we `qwen2.5-0.5b`; zelfs een ondersteund model kan een onverwachte toolaanroep doen of besluiten geen tool aan te roepen.

---

## Leerdoelen

Aan het einde van dit practicum kun je:

- Het patroon van toolaanroepen uitleggen en aangeven waarom dit belangrijk is voor AI-agents
- Toolschema's definiëren met de OpenAI-indeling voor functieaanroepen
- De conversatiestroom met meerdere beurten voor toolaanroepen afhandelen
- Toolaanroepen lokaal uitvoeren en resultaten terugsturen naar het model
- Het juiste model kiezen voor scenario's met toolaanroepen

---

## Vereisten

| Vereiste | Details |
|-------------|---------|
| **Foundry Local CLI** | Geïnstalleerd en op je `PATH` ([Deel 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript of C# SDK geïnstalleerd ([Deel 2](part2-foundry-local-sdk.md)) |
| **Een model dat toolaanroepen ondersteunt** | qwen2.5-0.5b (wordt automatisch gedownload) |

---

## Oefeningen

### Oefening 1 — De stroom van toolaanroepen begrijpen

Bekijk dit sequentiediagram voordat je code schrijft:

![Sequentiediagram van toolaanroepen](../../../images/tool-calling-sequence.svg)

**Belangrijke observaties:**

1. Je definieert vooraf de tools als JSON Schema-objecten
2. Het antwoord van het model bevat `tool_calls` in plaats van gewone inhoud
3. Elke toolaanroep heeft een unieke `id` waar je naar moet verwijzen wanneer je resultaten terugstuurt
4. Het model ziet alle voorgaande berichten *plus* de toolresultaten bij het genereren van het uiteindelijke antwoord
5. Eén antwoord kan meerdere toolaanroepen bevatten

> **Bespreking:** Waarom geeft het model toolaanroepen terug in plaats van functies rechtstreeks uit te voeren? Welke beveiligingsvoordelen biedt dit?

---

### Oefening 2 — Toolschema's definiëren

Tools worden gedefinieerd met de standaardindeling van OpenAI voor functieaanroepen. Elke tool heeft het volgende nodig:

- **`type`**: Altijd `"function"`
- **`function.name`**: Een beschrijvende functienaam (bijv. `get_weather`)
- **`function.description`**: Een duidelijke beschrijving — het model gebruikt deze om te bepalen wanneer de tool moet worden aangeroepen
- **`function.parameters`**: Een JSON Schema-object dat de verwachte argumenten beschrijft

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

> **Aanbevolen werkwijzen voor toolbeschrijvingen:**
> - Wees specifiek: "Haal het huidige weer op voor een bepaalde stad" is beter dan "Haal het weer op"
> - Beschrijf parameters duidelijk: het model leest deze beschrijvingen om de juiste waarden in te vullen
> - Geef aan welke parameters verplicht en welke optioneel zijn — dit helpt het model bepalen waarover het vragen moet stellen

---

### Oefening 3 — Voorbeelden van toolaanroepen uitvoeren

Elk taalvoorbeeld definieert twee tools (`get_weather` en `get_population`), stuurt een vraag die mogelijk een toolaanroep uitlokt, voert aangevraagde tools lokaal uit en stuurt het resultaat terug voor een uiteindelijk antwoord.

De voorbeeldtools geven **gesimuleerde gegevens**: terug: het weer is vast ingesteld en bevolkingsaantallen komen uit een kleine opzoektabel. Ze maken geen verbinding met een weerdienst en halen geen live informatie op. Een model kan ook besluiten geen tool te gebruiken, een leeg antwoord geven of een onnauwkeurig eindantwoord geven. Vergelijk het antwoord daarom met het getoonde toolresultaat. Een functieaanvraag die als gewone tekst wordt weergegeven, is geen gestructureerde toolaanroep en wordt niet door de voorbeelden uitgevoerd.

<details>
<summary><strong>🐍 Python</strong></summary>

**Vereisten:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Uitvoeren:**
```bash
python foundry-local-tool-calling.py
```

> **Probleemoplossing:** Voer op Windows, als omgeleide uitvoer een fout veroorzaakt `UnicodeEncodeError`, uit `$env:PYTHONIOENCODING = "utf-8"` in PowerShell voordat je het voorbeeld start.

**Verwachte uitvoer:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Code uitgelegd** (`python/foundry-local-tool-calling.py`):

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

**Vereisten:**
```bash
cd javascript
npm install
```

**Uitvoeren:**
```bash
node foundry-local-tool-calling.mjs
```

**Verwachte uitvoer:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Code uitgelegd** (`javascript/foundry-local-tool-calling.mjs`):

De Foundry Local SDK laadt het model en start de lokale service. Het voorbeeld geeft `model.id` als `modelId` door aan een hulpfunctie, die de OpenAI SDK gebruikt om de berichten en tooldefinities te versturen:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

De rest van het voorbeeld controleert `assistantMessage.tool_calls`, voert elke aangevraagde lokale functie uit en stuurt de resultaten terug naar het model. De uitvoer verschilt per model en uitvoering; controleer het uiteindelijke antwoord aan de hand van het toolresultaat.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Vereisten:**
```bash
cd csharp
dotnet restore
```

**Uitvoeren:**
```bash
dotnet run toolcall
```

**Verwachte uitvoer:**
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

**Code uitgelegd** (`csharp/ToolCalling.cs`):

C# gebruikt de `ChatTool.CreateFunctionTool` hulpfunctie om tools te definiëren:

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

### Oefening 4 — De conversatiestroom voor toolaanroepen

Inzicht in de berichtstructuur is essentieel. Hier is de volledige stroom, met de `messages` array in elke stap:

**Stap 1 — Eerste verzoek:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Stap 2 — Het model antwoordt met tool_calls (geen inhoud):**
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

**Stap 3 — Je voegt het assistentbericht EN het toolresultaat toe:**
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

**Stap 4 — Het model geeft het uiteindelijke antwoord met behulp van het toolresultaat.**

> **Belangrijk:** De `tool_call_id` in het toolbericht moet overeenkomen met de `id` van de toolaanroep. Zo koppelt het model resultaten aan verzoeken.

---

### Oefening 5 — Meerdere toolaanroepen

Een model kan in één antwoord meerdere toolaanroepen aanvragen. Probeer het gebruikersbericht te wijzigen zodat meerdere aanroepen worden uitgelokt:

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

Het model kan twee `tool_calls` teruggeven — één voor `get_weather` en één voor `get_population`. Het voorbeeld verwerkt meerdere aanroepen door ze te doorlopen, maar het model kan ook minder aanroepen doen of rechtstreeks antwoorden.

> **Probeer het:** Wijzig het gebruikersbericht en voer het voorbeeld opnieuw uit. Roept het model beide tools aan?

---

### Oefening 6 — Je eigen tool toevoegen

Breid een van de voorbeelden uit met een nieuwe tool. Voeg bijvoorbeeld een `get_time` tool toe:

1. Definieer het toolschema:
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

2. Voeg de uitvoeringslogica toe:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Voeg de tool toe aan de `tools` array en test met: "Hoe laat is het in Tokio?"

> **Uitdaging:** Voeg een tool toe die een berekening uitvoert, bijvoorbeeld een tool `convert_temperature` die Celsius naar Fahrenheit en omgekeerd omrekent. Test met: "Reken 100°F om naar Celsius."

---

### Oefening 7 — Lokale clients voor toolaanroepen vergelijken

De Python- en JavaScript-voorbeelden gebruiken de OpenAI SDK met het lokale REST-eindpunt van Foundry Local. De Foundry Local SDK biedt ook een native sessie-API waarvoor geen HTTP-client nodig is.

Vergelijk de verzoek- en toolresultaatlus van het voorbeeld met het JavaScript-voorbeeld in [Toolaanroepen gebruiken met Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). In beide benaderingen handelt je toepassing de aangevraagde functie af en geeft het resultaat terug aan het model.

---

### Oefening 8 — Inzicht in tool_choice

De parameter `tool_choice` geeft aan hoe het model tools moet gebruiken:

| Waarde | Gedrag |
|-------|-----------|
| `"auto"` | Het model beslist of het een tool aanroept (standaard) |
| `"none"` | Het model roept geen tools aan, zelfs niet als die zijn opgegeven |
| `"required"` | Vraag ten minste één toolaanroep aan (beste poging) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Vraag de opgegeven tool aan (beste poging) |

Probeer elke optie in het Python-voorbeeld:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Opmerking:** Ondersteuning verschilt per model. De opties `"required"` en voor een benoemde functie zijn verzoeken op basis van een beste poging. Controleer daarom altijd op toolaanroepen voordat je het antwoord verwerkt.

---

## Veelvoorkomende problemen

| Probleem | Oplossing |
|---------|----------|
| Het model roept nooit tools aan | Controleer of het model toolaanroepen ondersteunt en probeer een prompt waarvoor een van de gedefinieerde tools nodig is. |
| `tool_call_id` komt niet overeen | Gebruik altijd de `id` uit het antwoord op de toolaanroep, niet een hardgecodeerde waarde |
| Het model geeft ongeldige JSON terug in `arguments` | Kleinere modellen produceren soms ongeldige JSON. Plaats `JSON.parse()` in een try/catch |
| Het model roept een niet-bestaande tool aan | Voeg een standaardafhandeling toe aan je `execute_tool` functie |
| Oneindige lus van toolaanroepen | Stel een maximumaantal rondes in (bijv. 5) om onbeperkte lussen te voorkomen |

---

## Belangrijkste punten

1. **Met toolaanroepen** kunnen modellen om uitvoering van functies vragen in plaats van antwoorden te raden
2. Het model **voert nooit code uit**; je toepassing beslist wat er wordt uitgevoerd
3. Tools worden gedefinieerd als **JSON Schema** -objecten volgens de OpenAI-indeling voor functieaanroepen
4. De conversatie volgt een **patroon met meerdere beurten**: gebruiker, dan assistent (tool_calls), dan tool (resultaten), dan het uiteindelijke antwoord (van de assistent)
5. Controleer altijd of het gekozen **model en de variant toolaanroepen ondersteunen**.
6. Gebruik een lokaal eindpunt dat compatibel is met OpenAI of de native sessie-API van de SDK om verzoeken voor toolaanroepen te versturen

---

Ga verder naar [Deel 12: Een webinterface bouwen voor Zava Creative Writer](part12-zava-ui.md) om een browsergebaseerde front-end met realtime streaming toe te voegen aan de pijplijn met meerdere agents.

---

[← Deel 10: Aangepaste modellen](part10-custom-models.md) | [Deel 12: Zava Writer-interface →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->