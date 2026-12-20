![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 11: Værktøjskald med lokale modeller

> **Mål:** Gør det muligt for din lokale model at kalde eksterne funktioner (værktøjer) så den kan hente data i realtid, udføre beregninger eller interagere med API'er — alt sammen privat på din enhed.

## Hvad er værktøjskald?

Værktøjskald (også kendt som **funktionskald**) lader en sprogmodel anmode om udførelse af funktioner, du definerer. I stedet for at gætte på et svar genkender modellen, hvornår et værktøj kan være nyttigt, og returnerer en struktureret anmodning, som din kode kan udføre. Din applikation kører funktionen, sender resultatet tilbage, og modellen indarbejder oplysningerne i sit endelige svar.

![Værktøjskaldsforløb](../../../images/tool-calling-flow.svg)

Dette mønster er afgørende for at bygge agenter, der kan:

- **Slå aktuelle data op** (vejr, aktiekurser, databaseforespørgsler)
- **Udføre præcise beregninger** (matematik, enhedsomregninger)
- **Udføre handlinger** (sende e-mails, oprette sager, opdatere poster)
- **Få adgang til private systemer** (interne API'er, filsystemer)

---

## Sådan fungerer værktøjskald

Værktøjskaldsforløbet har fire trin:

| Trin | Hvad sker der |
|-------|-------------|
| **1. Definer værktøjer** | Du beskriver tilgængelige funktioner ved hjælp af JSON Schema — navn, beskrivelse og parametre |
| **2. Modellen beslutter** | Modellen modtager din meddelelse plus værktøjsdefinitionerne. Hvis et værktøj kan være nyttigt, returnerer den et `tool_calls` svar i stedet for et tekstsvar |
| **3. Udfør lokalt** | Din kode fortolker værktøjskaldet, kører funktionen og indsamler resultatet |
| **4. Endeligt svar** | Du sender værktøjsresultatet tilbage til modellen, som genererer sit endelige svar |

> **Vigtigt:** Modellen udfører aldrig kode. Den *anmoder* kun om at få kaldt et værktøj. Din applikation beslutter, om anmodningen skal efterkommes — så du bevarer den fulde kontrol.

---

## Hvilke modeller understøtter værktøjskald?

Ikke alle modeller understøtter værktøjskald. Kataloget indeholder modeller som `qwen2.5-0.5b`, `qwen3-0.6b` og `phi-4-mini` der angiver, at de understøtter denne funktion. Tilgængelighed, funktioner og downloadstørrelser kan variere mellem varianter og ændres, når kataloget opdateres.

Kontrollér den model, du planlægger at bruge:

```bash
foundry model info qwen2.5-0.5b -o json
```

Se efter `supportsToolCalling` og undersøg den valgte variant, før du kører et eksempel. Dette laboratorie bruger `qwen2.5-0.5b`; en understøttet model kan stadig generere et uventet værktøjskald eller vælge ikke at kalde et værktøj.

---

## Læringsmål

Når du er færdig med dette laboratorie, kan du:

- Forklare mønstret for værktøjskald, og hvorfor det er vigtigt for AI-agenter
- Definere værktøjsskemaer ved hjælp af OpenAI-formatet til funktionskald
- Håndtere samtaleforløbet med værktøjskald over flere ture
- Udføre værktøjskald lokalt og returnere resultater til modellen
- Vælge den rigtige model til scenarier med værktøjskald

---

## Forudsætninger

| Krav | Detaljer |
|-------------|---------|
| **Foundry Local CLI** | Installeret og på din `PATH` ([Del 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript eller C# SDK installeret ([Del 2](part2-foundry-local-sdk.md)) |
| **En model til værktøjskald** | qwen2.5-0.5b (downloades automatisk) |

---

## Øvelser

### Øvelse 1 — Forstå værktøjskaldsforløbet

Studér dette sekvensdiagram, før du skriver kode:

![Sekvensdiagram for værktøjskald](../../../images/tool-calling-sequence.svg)

**Vigtige observationer:**

1. Du definerer værktøjerne på forhånd som JSON Schema-objekter
2. Modellens svar indeholder `tool_calls` i stedet for almindeligt indhold
3. Hvert værktøjskald har et unikt `id` som du skal referere til, når du returnerer resultater
4. Modellen ser alle tidligere meddelelser *samt* værktøjsresultaterne, når den genererer det endelige svar
5. Flere værktøjskald kan forekomme i ét enkelt svar

> **Diskussion:** Hvorfor returnerer modellen værktøjskald i stedet for selv at udføre funktioner? Hvilke sikkerhedsmæssige fordele giver det?

---

### Øvelse 2 — Definér værktøjsskemaer

Værktøjer defineres ved hjælp af standardformatet fra OpenAI til funktionskald. Hvert værktøj skal have:

- **`type`**: Altid `"function"`
- **`function.name`**: Et beskrivende funktionsnavn (f.eks. `get_weather`)
- **`function.description`**: En tydelig beskrivelse — modellen bruger den til at beslutte, hvornår værktøjet skal kaldes
- **`function.parameters`**: Et JSON Schema-objekt, der beskriver de forventede argumenter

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

> **Bedste praksis for værktøjsbeskrivelser:**
> - Vær specifik: "Hent det aktuelle vejr for en given by" er bedre end "Hent vejret"
> - Beskriv parametrene tydeligt: Modellen læser beskrivelserne for at udfylde de rigtige værdier
> - Markér obligatoriske og valgfrie parametre — det hjælper modellen med at beslutte, hvad den skal spørge om

---

### Øvelse 3 — Kør eksemplerne på værktøjskald

Hvert sprog­eksempel definerer to værktøjer (`get_weather` og `get_population`), sender et spørgsmål, der kan udløse brug af værktøjer, udfører eventuelle anmodede værktøjer lokalt og sender resultatet tilbage for at få et endeligt svar.

Eksempelværktøjerne returnerer **simulerede data**: vejret er hardkodet, og befolkningstallene kommer fra en lille opslagstabel. De kontakter ikke en vejrtjeneste eller henter aktuelle oplysninger. En model kan også vælge ikke at bruge et værktøj, returnere et tomt svar eller give et unøjagtigt endeligt svar, så sammenlign dens svar med det viste værktøjsresultat. En funktionsanmodning, der udskrives som almindelig tekst, er ikke et struktureret værktøjskald og udføres ikke af eksemplerne.

<details>
<summary><strong>🐍 Python</strong></summary>

**Forudsætninger:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Kør:**
```bash
python foundry-local-tool-calling.py
```

> **Fejlfinding:** Hvis omdirigeret output på Windows udløser `UnicodeEncodeError`, skal du køre `$env:PYTHONIOENCODING = "utf-8"` i PowerShell, før du starter eksemplet.

**Forventet output:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Gennemgang af koden** (`python/foundry-local-tool-calling.py`):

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

**Forudsætninger:**
```bash
cd javascript
npm install
```

**Kør:**
```bash
node foundry-local-tool-calling.mjs
```

**Forventet output:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Gennemgang af koden** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK indlæser modellen og starter den lokale tjeneste. Eksemplet sender `model.id` som `modelId` til en hjælpefunktion, der bruger OpenAI SDK til at sende meddelelserne og værktøjsdefinitionerne:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Resten af eksemplet kontrollerer `assistantMessage.tool_calls`, kører hver anmodet lokal funktion og sender resultaterne tilbage til modellen. Outputtet varierer efter model og kørsel; kontrollér det endelige svar i forhold til værktøjsresultatet.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Forudsætninger:**
```bash
cd csharp
dotnet restore
```

**Kør:**
```bash
dotnet run toolcall
```

**Forventet output:**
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

**Gennemgang af koden** (`csharp/ToolCalling.cs`):

C# bruger `ChatTool.CreateFunctionTool` hjælpefunktionen til at definere værktøjer:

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

### Øvelse 4 — Samtaleforløbet for værktøjskald

Det er afgørende at forstå meddelelsesstrukturen. Her er hele forløbet, der viser `messages` arrayet på hvert trin:

**Trin 1 — Indledende anmodning:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Trin 2 — Modellen svarer med tool_calls (ikke indhold):**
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

**Trin 3 — Du tilføjer assistentmeddelelsen OG værktøjsresultatet:**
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

**Trin 4 — Modellen genererer det endelige svar ud fra værktøjsresultatet.**

> **Vigtigt:** Værdien `tool_call_id` i værktøjsmeddelelsen skal svare til værdien `id` fra værktøjskaldet. Sådan knytter modellen resultater til anmodninger.

---

### Øvelse 5 — Flere værktøjskald

En model kan anmode om flere værktøjskald i ét enkelt svar. Prøv at ændre brugermeddelelsen, så den udløser flere kald:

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

Modellen kan returnere to `tool_calls` — ét for `get_weather` og ét for `get_population`. Eksemplet håndterer flere kald ved at gennemløbe dem, men modellen kan vælge færre kald eller svare direkte.

> **Prøv det:** Redigér brugermeddelelsen, og kør eksemplet igen. Kalder modellen begge værktøjer?

---

### Øvelse 6 — Tilføj dit eget værktøj

Udvid et af eksemplerne med et nyt værktøj. Du kan f.eks. tilføje et `get_time` værktøj:

1. Definér værktøjsskemaet:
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

2. Tilføj udførelseslogikken:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Føj værktøjet til `tools` arrayet, og test med: "Hvad er klokken i Tokyo?"

> **Udfordring:** Tilføj et værktøj, der udfører en beregning, f.eks. `convert_temperature` der omregner mellem Celsius og Fahrenheit. Test det med: "Omregn 100°F til Celsius."

---

### Øvelse 7 — Sammenlign lokale klienter til værktøjskald

Python- og JavaScript-eksemplerne bruger OpenAI SDK sammen med Foundry Locals lokale REST-endepunkt. Foundry Local SDK tilbyder også en indbygget sessions-API, der ikke kræver en HTTP-klient.

Sammenlign eksemplets anmodnings- og værktøjsresultatloop med JavaScript-eksemplet i [Brug værktøjskald med Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). I begge tilgange håndterer din applikation den anmodede funktion og returnerer dens resultat til modellen.

---

### Øvelse 8 — Forstå tool_choice

Parameteren `tool_choice` angiver, hvordan modellen skal bruge værktøjer:

| Værdi | Adfærd |
|-------|-----------|
| `"auto"` | Modellen beslutter, om et værktøj skal kaldes (standard) |
| `"none"` | Modellen kalder ingen værktøjer, selv hvis de er angivet |
| `"required"` | Anmod om mindst ét værktøjskald (så vidt muligt) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Anmod om det navngivne værktøj (så vidt muligt) |

Prøv hver indstilling i Python-eksemplet:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Bemærk:** Understøttelsen varierer efter model. Valgene `"required"` og navngivet funktion er forsøg efter bedste evne, så kontrollér altid svaret for værktøjskald, før du behandler dem.

---

## Almindelige faldgruber

| Problem | Løsning |
|---------|----------|
| Modellen kalder aldrig værktøjer | Kontrollér, om modellen understøtter værktøjskald, og prøv en prompt, der kræver et af de definerede værktøjer. |
| `tool_call_id` uoverensstemmelse | Brug altid `id` fra værktøjskaldets svar, ikke en hardkodet værdi |
| Modellen returnerer fejlformateret JSON i `arguments` | Mindre modeller genererer af og til ugyldig JSON. Omslut `JSON.parse()` i en try/catch |
| Modellen kalder et værktøj, der ikke findes | Tilføj en standardhåndtering i din `execute_tool` funktion |
| Uendelig løkke af værktøjskald | Angiv et maksimalt antal runder (f.eks. 5) for at forhindre løbsk gentagelse |

---

## Vigtigste pointer

1. **Værktøjskald** lader modeller anmode om funktionsudførelse i stedet for at gætte på svar
2. Modellen **udfører aldrig kode**; din applikation bestemmer, hvad der skal køres
3. Værktøjer defineres som **JSON Schema-** objekter, der følger OpenAI-formatet til funktionskald
4. Samtalen følger et **mønster med flere ture**: bruger, derefter assistent (tool_calls), derefter værktøj (resultater), derefter assistentens (endelige svar)
5. Kontrollér altid, at den valgte **model og variant understøtter værktøjskald**.
6. Brug et OpenAI-kompatibelt lokalt endepunkt eller SDK'ets indbyggede sessions-API til at sende anmodninger om værktøjskald

---

Fortsæt til [Del 12: Byg en webgrænseflade til Zava Creative Writer](part12-zava-ui.md) for at tilføje en browserbaseret grænseflade til multiagent-pipelinen med streaming i realtid.

---

[← Del 10: Brugerdefinerede modeller](part10-custom-models.md) | [Del 12: Zava Writer-grænseflade →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->