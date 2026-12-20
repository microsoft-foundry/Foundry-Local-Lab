![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 11: Verktygsanrop med lokala modeller

> **Mål:** Aktivera din lokala modell så att den kan anropa externa funktioner (verktyg) så att den kan hämta data i realtid, utföra beräkningar eller interagera med API:er – allt körs privat på din enhet.

## Vad är verktygsanrop?

Verktygsanrop (även kallat **funktionsanrop**) låter en språkmodell begära körning av funktioner som du definierar. I stället för att gissa ett svar känner modellen igen när ett verktyg kan vara till hjälp och returnerar en strukturerad begäran som din kod kan utföra. Programmet kör funktionen, skickar tillbaka resultatet och modellen använder informationen i sitt slutliga svar.

![Flöde för verktygsanrop](../../../images/tool-calling-flow.svg)

Det här mönstret är avgörande för att bygga agenter som kan:

- **Hämta aktuell data** (väder, aktiekurser, databasfrågor)
- **Utföra exakta beräkningar** (matematik, enhetsomvandlingar)
- **Utföra åtgärder** (skicka e-post, skapa ärenden, uppdatera poster)
- **Få åtkomst till privata system** (interna API:er, filsystem)

---

## Så fungerar verktygsanrop

Flödet för verktygsanrop består av fyra steg:

| Steg | Vad händer |
|-------|-------------|
| **1. Definiera verktyg** | Du beskriver tillgängliga funktioner med JSON Schema – namn, beskrivning och parametrar |
| **2. Modellen fattar beslut** | Modellen får ditt meddelande tillsammans med verktygsdefinitionerna. Om ett verktyg kan vara till hjälp returnerar den ett `tool_calls` svar i stället för ett textsvar |
| **3. Kör lokalt** | Din kod tolkar verktygsanropet, kör funktionen och samlar in resultatet |
| **4. Slutligt svar** | Du skickar verktygsresultatet tillbaka till modellen, som genererar sitt slutliga svar |

> **Viktig poäng:** Modellen kör aldrig kod. Den *begär bara* att ett verktyg ska anropas. Ditt program avgör om begäran ska följas – det gör att du har full kontroll.

---

## Vilka modeller stöder verktygsanrop?

Alla modeller stöder inte verktygsanrop. Katalogen innehåller modeller som `qwen2.5-0.5b`, `qwen3-0.6b` och `phi-4-mini` som uppger att de stöder den här funktionen. Tillgänglighet, funktioner och hämtningsstorlekar kan variera mellan varianter och ändras när katalogen uppdateras.

Kontrollera modellen du planerar att använda:

```bash
foundry model info qwen2.5-0.5b -o json
```

Leta efter `supportsToolCalling` och granska den valda varianten innan du kör ett exempel. Den här laborationen använder `qwen2.5-0.5b`; även en modell som stöds kan generera ett oväntat verktygsanrop eller välja att inte göra något anrop.

---

## Lärandemål

När du har slutfört den här laborationen kan du:

- Förklara mönstret för verktygsanrop och varför det är viktigt för AI-agenter
- Definiera verktygsscheman med OpenAI:s format för funktionsanrop
- Hantera konversationsflödet med flera turer för verktygsanrop
- Köra verktygsanrop lokalt och returnera resultaten till modellen
- Välja rätt modell för scenarier med verktygsanrop

---

## Förkunskaper

| Krav | Information |
|-------------|---------|
| **Foundry Local CLI** | Installerat och på din `PATH` ([Del 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript eller C# SDK installerat ([Del 2](part2-foundry-local-sdk.md)) |
| **En modell för verktygsanrop** | qwen2.5-0.5b (hämtas automatiskt) |

---

## Övningar

### Övning 1 – Förstå flödet för verktygsanrop

Studera det här sekvensdiagrammet innan du skriver kod:

![Sekvensdiagram för verktygsanrop](../../../images/tool-calling-sequence.svg)

**Viktiga observationer:**

1. Du definierar verktygen i förväg som JSON Schema-objekt
2. Modellens svar innehåller `tool_calls` i stället för vanligt innehåll
3. Varje verktygsanrop har ett unikt `id` som du måste hänvisa till när du returnerar resultat
4. Modellen ser alla tidigare meddelanden *samt* verktygsresultaten när den genererar det slutliga svaret
5. Flera verktygsanrop kan ske i ett enda svar

> **Diskussion:** Varför returnerar modellen verktygsanrop i stället för att köra funktioner direkt? Vilka säkerhetsfördelar ger detta?

---

### Övning 2 – Definiera verktygsscheman

Verktyg definieras med OpenAI:s standardformat för funktionsanrop. Varje verktyg behöver:

- **`type`**: Alltid `"function"`
- **`function.name`**: Ett beskrivande funktionsnamn (t.ex. `get_weather`)
- **`function.description`**: En tydlig beskrivning – modellen använder den för att avgöra när verktyget ska anropas
- **`function.parameters`**: Ett JSON Schema-objekt som beskriver de förväntade argumenten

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

> **Bästa praxis för verktygsbeskrivningar:**
> - Var specifik: ”Hämta aktuellt väder för en viss stad” är bättre än ”Hämta väder”
> - Beskriv parametrarna tydligt: modellen läser beskrivningarna för att fylla i rätt värden
> - Ange vilka parametrar som är obligatoriska respektive valfria – det hjälper modellen att avgöra vad den ska fråga efter

---

### Övning 3 – Kör exemplen på verktygsanrop

Varje språkexempel definierar två verktyg (`get_weather` och `get_population`), skickar en fråga som kan utlösa användning av verktyg, kör eventuella begärda verktyg lokalt och skickar tillbaka resultatet för ett slutligt svar.

Exempelverktygen returnerar **simulerade data**: vädret är hårdkodat och befolkningsvärdena hämtas från en liten uppslagstabell. De kontaktar inte någon vädertjänst och hämtar inte aktuell information. Modellen kan också avstå från att använda ett verktyg, returnera ett tomt svar eller ge ett felaktigt slutligt svar, så jämför svaret med det visade verktygsresultatet. En funktionsbegäran som skrivs ut som vanlig text är inte ett strukturerat verktygsanrop och körs inte av exemplen.

<details>
<summary><strong>🐍 Python</strong></summary>

**Förkunskaper:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Kör:**
```bash
python foundry-local-tool-calling.py
```

> **Felsökning:** I Windows, om omdirigerad utdata ger felet `UnicodeEncodeError`, kör `$env:PYTHONIOENCODING = "utf-8"` i PowerShell innan du startar exemplet.

**Förväntad utdata:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodgenomgång** (`python/foundry-local-tool-calling.py`):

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

**Förkunskaper:**
```bash
cd javascript
npm install
```

**Kör:**
```bash
node foundry-local-tool-calling.mjs
```

**Förväntad utdata:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodgenomgång** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK läser in modellen och startar den lokala tjänsten. Exemplet skickar `model.id` som `modelId` till en hjälpfunktion, som använder OpenAI SDK för att skicka meddelandena och verktygsdefinitionerna:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Resten av exemplet kontrollerar `assistantMessage.tool_calls`, kör varje begärd lokal funktion och skickar tillbaka resultaten till modellen. Utdata varierar beroende på modell och körning; kontrollera det slutliga svaret mot verktygsresultatet.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Förkunskaper:**
```bash
cd csharp
dotnet restore
```

**Kör:**
```bash
dotnet run toolcall
```

**Förväntad utdata:**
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

**Kodgenomgång** (`csharp/ToolCalling.cs`):

C# använder hjälpfunktionen `ChatTool.CreateFunctionTool` för att definiera verktyg:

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

### Övning 4 – Konversationsflödet för verktygsanrop

Det är avgörande att förstå meddelandestrukturen. Här är hela flödet, med `messages` -matrisen i varje steg:

**Steg 1 – Inledande begäran:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Steg 2 – Modellen svarar med tool_calls (inte innehåll):**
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

**Steg 3 – Du lägger till assistentmeddelandet OCH verktygsresultatet:**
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

**Steg 4 – Modellen genererar det slutliga svaret med hjälp av verktygsresultatet.**

> **Viktigt:** Värdet `tool_call_id` i verktygsmeddelandet måste matcha värdet `id` från verktygsanropet. På så sätt kopplar modellen resultaten till begärandena.

---

### Övning 5 – Flera verktygsanrop

En modell kan begära flera verktygsanrop i ett enda svar. Prova att ändra användarmeddelandet så att det utlöser flera anrop:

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

Modellen kan returnera två `tool_calls` – ett för `get_weather` och ett för `get_population`. Exemplet hanterar flera anrop genom att loopa igenom dem, men modellen kan välja att göra färre anrop eller svara direkt.

> **Prova själv:** Ändra användarmeddelandet och kör exemplet igen. Anropar modellen båda verktygen?

---

### Övning 6 – Lägg till ett eget verktyg

Utöka ett av exemplen med ett nytt verktyg. Du kan till exempel lägga till ett `get_time` -verktyg:

1. Definiera verktygsschemat:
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

2. Lägg till körningslogiken:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Lägg till verktyget i `tools` -matrisen och testa med: ”Vad är klockan i Tokyo?”

> **Utmaning:** Lägg till ett verktyg som utför en beräkning, till exempel ett `convert_temperature` som konverterar mellan Celsius och Fahrenheit. Testa med: ”Konvertera 100 °F till Celsius.”

---

### Övning 7 – Jämför lokala klienter för verktygsanrop

Python- och JavaScript-exemplen använder OpenAI SDK tillsammans med Foundry Locals lokala REST-slutpunkt. Foundry Local SDK erbjuder också ett inbyggt sessions-API som inte kräver någon HTTP-klient.

Jämför exempelbegäran och loopen för verktygsresultat med JavaScript-exemplet i [Använd verktygsanrop med Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). I båda tillvägagångssätten hanterar programmet den begärda funktionen och returnerar resultatet till modellen.

---

### Övning 8 – Förstå tool_choice

Parametern `tool_choice` anger hur modellen ska använda verktyg:

| Värde | Beteende |
|-------|-----------|
| `"auto"` | Modellen avgör om ett verktyg ska anropas (standard) |
| `"none"` | Modellen anropar inga verktyg, även om sådana har angetts |
| `"required"` | Begär minst ett verktygsanrop (bästa möjliga försök) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Begär det namngivna verktyget (bästa möjliga försök) |

Prova varje alternativ i Python-exemplet:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Obs!:** Stödet varierar mellan modeller. Alternativen `"required"` och namngiven funktion är bästa möjliga försök, så kontrollera alltid svaret efter verktygsanrop innan du bearbetar dem.

---

## Vanliga fallgropar

| Problem | Lösning |
|---------|----------|
| Modellen anropar aldrig verktyg | Kontrollera att modellen stöder verktygsanrop och prova en fråga som kräver ett av de definierade verktygen. |
| `tool_call_id` felmatchning | Använd alltid `id` från verktygsanropssvaret, inte ett hårdkodat värde |
| Modellen returnerar felaktig JSON i `arguments` | Mindre modeller genererar ibland ogiltig JSON. Omslut `JSON.parse()` i ett try/catch |
| Modellen anropar ett verktyg som inte finns | Lägg till en standardhanterare i din `execute_tool` funktion |
| Oändlig loop av verktygsanrop | Ange ett maximalt antal omgångar (t.ex. 5) för att förhindra att loopen fortsätter okontrollerat |

---

## Viktigaste slutsatserna

1. **Verktygsanrop** låter modeller begära att funktioner körs i stället för att gissa svar
2. Modellen **kör aldrig kod**; programmet avgör vad som ska köras
3. Verktyg definieras som **JSON Schema** -objekt enligt OpenAI:s format för funktionsanrop
4. Konversationen följer ett **mönster med flera turer**: användare, sedan assistent (tool_calls), sedan verktyg (resultat), sedan assistentens (slutliga svar)
5. Kontrollera alltid att din valda **modell och variant stöder verktygsanrop**.
6. Använd en OpenAI-kompatibel lokal slutpunkt eller SDK:ns inbyggda sessions-API för att skicka begäranden om verktygsanrop

---

Fortsätt till [Del 12: Skapa ett webbgränssnitt för Zava Creative Writer](part12-zava-ui.md) för att lägga till ett webbläsarbaserat gränssnitt med strömning i realtid för den fleragentsbaserade pipelinen.

---

[← Del 10: Anpassade modeller](part10-custom-models.md) | [Del 12: Zava Writer-gränssnitt →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->