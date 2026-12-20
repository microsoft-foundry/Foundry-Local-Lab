![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 11: Verktøykall med lokale modeller

> **Mål:** Gjør det mulig for den lokale modellen å kalle eksterne funksjoner (verktøy) slik at den kan hente sanntidsdata, utføre beregninger eller samhandle med API-er – alt kjøres privat på enheten din.

## Hva er verktøykall?

Verktøykall (også kjent som **funksjonskall**) lar en språkmodell be om kjøring av funksjoner du definerer. I stedet for å gjette et svar, gjenkjenner modellen når et verktøy kan være nyttig, og returnerer en strukturert forespørsel som koden din kan utføre. Programmet ditt kjører funksjonen, sender resultatet tilbake, og modellen tar med denne informasjonen i det endelige svaret.

![Flyt for verktøykall](../../../images/tool-calling-flow.svg)

Dette mønsteret er viktig for å bygge agenter som kan:

- **Slå opp direkte data** (vær, aksjekurser, databasespørringer)
- **Utføre nøyaktige beregninger** (matematikk, enhetskonverteringer)
- **Utføre handlinger** (sende e-post, opprette saker, oppdatere poster)
- **Få tilgang til private systemer** (interne API-er, filsystemer)

---

## Slik fungerer verktøykall

Flyten for verktøykall består av fire trinn:

| Trinn | Hva skjer |
|-------|-------------|
| **1. Definer verktøy** | Du beskriver tilgjengelige funksjoner ved hjelp av JSON Schema – navn, beskrivelse og parametere |
| **2. Modellen bestemmer** | Modellen mottar meldingen din sammen med verktøydefinisjonene. Hvis et verktøy kan være nyttig, returnerer den et `tool_calls` svar i stedet for et tekstsvar |
| **3. Kjør lokalt** | Koden din tolker verktøykallet, kjører funksjonen og samler inn resultatet |
| **4. Endelig svar** | Du sender verktøyresultatet tilbake til modellen, som produserer det endelige svaret |

> **Viktig poeng:** Modellen kjører aldri kode. Den bare *ber om* at et verktøy kalles. Programmet ditt avgjør om forespørselen skal følges – dette gjør at du har full kontroll.

---

## Hvilke modeller støtter verktøykall?

Ikke alle modeller støtter verktøykall. Katalogen inneholder modeller som `qwen2.5-0.5b`, `qwen3-0.6b` og `phi-4-mini` som oppgir at de har denne funksjonen. Tilgjengelighet, funksjoner og nedlastingsstørrelser kan variere mellom varianter og endres når katalogen oppdateres.

Kontroller modellen du planlegger å bruke:

```bash
foundry model info qwen2.5-0.5b -o json
```

Se etter `supportsToolCalling` og undersøk den valgte varianten før du kjører et eksempel. Denne øvelsen bruker `qwen2.5-0.5b`; selv en støttet modell kan likevel gi et uventet verktøykall eller velge å ikke kalle et verktøy.

---

## Læringsmål

Når du er ferdig med denne øvelsen, skal du kunne:

- Forklare mønsteret for verktøykall og hvorfor det er viktig for AI-agenter
- Definere verktøyskjemaer med OpenAI-formatet for funksjonskall
- Håndtere samtaleflyten med flere runder for verktøykall
- Kjøre verktøykall lokalt og returnere resultater til modellen
- Velge riktig modell for situasjoner med verktøykall

---

## Forutsetninger

| Krav | Detaljer |
|-------------|---------|
| **Foundry Local CLI** | Installert og på din `PATH` ([Del 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript eller C# SDK installert ([Del 2](part2-foundry-local-sdk.md)) |
| **En modell for verktøykall** | qwen2.5-0.5b (lastes ned automatisk) |

---

## Øvelser

### Øvelse 1 – Forstå flyten for verktøykall

Før du skriver kode, bør du studere dette sekvensdiagrammet:

![Sekvensdiagram for verktøykall](../../../images/tool-calling-sequence.svg)

**Viktige observasjoner:**

1. Du definerer verktøyene på forhånd som JSON Schema-objekter
2. Modellens svar inneholder `tool_calls` i stedet for vanlig innhold
3. Hvert verktøykall har en unik `id` som du må referere til når du returnerer resultater
4. Modellen ser alle tidligere meldinger *samt* verktøyresultatene når den lager det endelige svaret
5. Flere verktøykall kan forekomme i ett enkelt svar

> **Diskusjon:** Hvorfor returnerer modellen verktøykall i stedet for å kjøre funksjonene direkte? Hvilke sikkerhetsfordeler gir dette?

---

### Øvelse 2 – Definere verktøyskjemaer

Verktøy defineres ved hjelp av OpenAIs standardformat for funksjonskall. Hvert verktøy trenger:

- **`type`**: Alltid `"function"`
- **`function.name`**: Et beskrivende funksjonsnavn (f.eks. `get_weather`)
- **`function.description`**: En tydelig beskrivelse – modellen bruker den til å avgjøre når verktøyet skal kalles
- **`function.parameters`**: Et JSON Schema-objekt som beskriver de forventede argumentene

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

> **Anbefalte fremgangsmåter for verktøybeskrivelser:**
> - Vær spesifikk: «Hent gjeldende vær for en bestemt by» er bedre enn «Hent vær»
> - Beskriv parametere tydelig: Modellen leser disse beskrivelsene for å fylle inn riktige verdier
> - Angi hvilke parametere som er obligatoriske og valgfrie – dette hjelper modellen med å avgjøre hva den skal spørre om

---

### Øvelse 3 – Kjør eksemplene på verktøykall

Hvert språkeksempel definerer to verktøy (`get_weather` og `get_population`), sender et spørsmål som kan utløse bruk av verktøy, kjører eventuelle forespurte verktøy lokalt og sender resultatet tilbake for å få et endelig svar.

Eksempelverktøyene returnerer **simulerte data**: været er hardkodet, og befolkningstallene kommer fra en liten oppslagstabell. De kontakter ikke en værtjeneste eller henter sanntidsinformasjon. En modell kan også velge å ikke bruke et verktøy, returnere et tomt svar eller gi et unøyaktig endelig svar, så sammenlign svaret med det viste verktøyresultatet. En funksjonsforespørsel som skrives ut som vanlig tekst, er ikke et strukturert verktøykall og kjøres ikke av eksemplene.

<details>
<summary><strong>🐍 Python</strong></summary>

**Forutsetninger:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Kjør:**
```bash
python foundry-local-tool-calling.py
```

> **Feilsøking:** I Windows, hvis omdirigert utdata gir feilen `UnicodeEncodeError`, kjør `$env:PYTHONIOENCODING = "utf-8"` i PowerShell før du starter eksempelet.

**Forventet utdata:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodegjennomgang** (`python/foundry-local-tool-calling.py`):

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

**Forutsetninger:**
```bash
cd javascript
npm install
```

**Kjør:**
```bash
node foundry-local-tool-calling.mjs
```

**Forventet utdata:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodegjennomgang** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK laster inn modellen og starter den lokale tjenesten. Eksempelet sender `model.id` som `modelId` til en hjelpefunksjon, som bruker OpenAI SDK til å sende meldingene og verktøydefinisjonene:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Resten av eksempelet kontrollerer `assistantMessage.tool_calls`, kjører hver forespurte lokale funksjon og sender resultatene tilbake til modellen. Utdataene varierer med modell og kjøring; kontroller det endelige svaret mot verktøyresultatet.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Forutsetninger:**
```bash
cd csharp
dotnet restore
```

**Kjør:**
```bash
dotnet run toolcall
```

**Forventet utdata:**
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

**Kodegjennomgang** (`csharp/ToolCalling.cs`):

C# bruker `ChatTool.CreateFunctionTool` hjelpefunksjonen til å definere verktøy:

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

### Øvelse 4 – Samtaleflyten for verktøykall

Det er avgjørende å forstå meldingsstrukturen. Her er hele flyten, med `messages` -matrisen vist i hvert trinn:

**Trinn 1 – Første forespørsel:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Trinn 2 – Modellen svarer med tool_calls (ikke innhold):**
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

**Trinn 3 – Du legger til assistentmeldingen OG verktøyresultatet:**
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

**Trinn 4 – Modellen lager det endelige svaret ved hjelp av verktøyresultatet.**

> **Viktig:** Den `tool_call_id` i verktøymeldingen må samsvare med `id` fra verktøykallet. Slik knytter modellen resultater til forespørsler.

---

### Øvelse 5 – Flere verktøykall

En modell kan be om flere verktøykall i ett enkelt svar. Prøv å endre brukermeldingen for å utløse flere kall:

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

Modellen kan returnere to `tool_calls` – ett for `get_weather` og ett for `get_population`. Eksempelet håndterer flere kall ved å gå gjennom dem i en løkke, men modellen kan velge færre kall eller svare direkte.

> **Prøv det:** Endre brukermeldingen og kjør eksempelet på nytt. Kaller modellen begge verktøyene?

---

### Øvelse 6 – Legg til ditt eget verktøy

Utvid ett av eksemplene med et nytt verktøy. Du kan for eksempel legge til et `get_time` verktøy:

1. Definer verktøyskjemaet:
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

2. Legg til kjøringslogikken:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Legg til verktøyet i `tools` matrisen og test med: «Hva er klokka i Tokyo?»

> **Utfordring:** Legg til et verktøy som utfører en beregning, for eksempel `convert_temperature` som konverterer mellom Celsius og Fahrenheit. Test med: «Konverter 100 °F til Celsius.»

---

### Øvelse 7 – Sammenlign lokale klienter for verktøykall

Python- og JavaScript-eksemplene bruker OpenAI SDK med Foundry Locals lokale REST-endepunkt. Foundry Local SDK tilbyr også et innebygd økt-API som ikke krever en HTTP-klient.

Sammenlign forespørsels- og verktøyresultatløkken i eksempelet med JavaScript-eksempelet i [Bruk verktøykall med Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). I begge tilnærmingene håndterer programmet ditt den forespurte funksjonen og returnerer resultatet til modellen.

---

### Øvelse 8 – Forstå tool_choice

Parameteren `tool_choice` angir hvordan modellen bør bruke verktøy:

| Verdi | Atferd |
|-------|-----------|
| `"auto"` | Modellen avgjør om den skal kalle et verktøy (standard) |
| `"none"` | Modellen kaller ingen verktøy, selv om de er oppgitt |
| `"required"` | Be om minst ett verktøykall (beste innsats) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Be om det navngitte verktøyet (beste innsats) |

Prøv hvert alternativ i Python-eksempelet:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Merk:** Støtten varierer fra modell til modell. Alternativene `"required"` og navngitt funksjon er forsøk på beste innsats, så kontroller alltid om svaret inneholder verktøykall før du behandler dem.

---

## Vanlige fallgruver

| Problem | Løsning |
|---------|----------|
| Modellen kaller aldri verktøy | Kontroller at modellen støtter verktøykall, og prøv en ledetekst som krever et av de definerte verktøyene. |
| `tool_call_id` feil samsvar | Bruk alltid `id` fra svaret på verktøykallet, ikke en hardkodet verdi |
| Modellen returnerer feilformet JSON i `arguments` | Mindre modeller produserer av og til ugyldig JSON. Pakk `JSON.parse()` inn i en try/catch |
| Modellen kaller et verktøy som ikke finnes | Legg til en standardbehandler i `execute_tool` funksjonen |
| Uendelig løkke med verktøykall | Angi et maksimalt antall runder (f.eks. 5) for å hindre løkker som løper løpsk |

---

## Viktig å huske

1. **Verktøykall** lar modeller be om kjøring av funksjoner i stedet for å gjette svar
2. Modellen **kjører aldri kode**; programmet ditt avgjør hva som skal kjøres
3. Verktøy defineres som **JSON Schema** -objekter som følger OpenAIs format for funksjonskall
4. Samtalen følger et **mønster med flere runder**: bruker, deretter assistent (tool_calls), deretter verktøy (resultater), deretter assistentens (endelige svar)
5. Kontroller alltid at den valgte **modellen og varianten støtter verktøykall**.
6. Bruk et lokalt endepunkt som er kompatibelt med OpenAI, eller SDK-ens innebygde økt-API, til å sende forespørsler om verktøykall

---

Gå videre til [Del 12: Bygg et nettgrensesnitt for Zava Creative Writer](part12-zava-ui.md) for å legge til et nettleserbasert grensesnitt med sanntidsstrømming til fleragentsrørledningen.

---

[← Del 10: Egendefinerte modeller](part10-custom-models.md) | [Del 12: Zava Writer-grensesnitt →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->