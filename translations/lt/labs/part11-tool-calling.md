![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 11 dalis. Įrankių iškvietimas naudojant vietinius modelius

> **Tikslas:** Įgalinti vietinį modelį iškviesti išorines funkcijas (įrankius) kad jis galėtų gauti realiojo laiko duomenis, atlikti skaičiavimus arba sąveikauti su API — visa tai vykdoma privačiai jūsų įrenginyje.

## Kas yra įrankių iškvietimas?

Įrankių iškvietimas (dar vadinamas **funkcijų iškvietimu**) leidžia kalbos modeliui paprašyti vykdyti jūsų apibrėžtas funkcijas. Užuot spėjęs atsakymą, modelis atpažįsta, kada praverstų įrankis, ir pateikia struktūrizuotą užklausą, kurią turi vykdyti jūsų kodas. Programa paleidžia funkciją, grąžina rezultatą, o modelis įtraukia šią informaciją į galutinį atsakymą.

![Įrankių iškvietimo eiga](../../../images/tool-calling-flow.svg)

Šis metodas būtinas kuriant agentus, kurie gali:

- **Ieškoti naujausių duomenų** (orų, akcijų kainų, duomenų bazės užklausų)
- **Atlikti tikslius skaičiavimus** (matematikos, matavimo vienetų konvertavimo)
- **Atlikti veiksmus** (siųsti el. laiškus, kurti užklausas, atnaujinti įrašus)
- **Pasiekti privačias sistemas** (vidines API, failų sistemas)

---

## Kaip veikia įrankių iškvietimas

Įrankių iškvietimo eiga susideda iš keturių etapų:

| Etapas | Kas vyksta |
|-------|-------------|
| **1. Apibrėžkite įrankius** | JSON Schema formatu aprašote prieinamas funkcijas — jų pavadinimus, aprašus ir parametrus |
| **2. Modelis priima sprendimą** | Modelis gauna jūsų pranešimą ir įrankių aprašus. Jei įrankis būtų naudingas, jis pateikia `tool_calls` atsakymą, o ne tekstinį atsakymą |
| **3. Vykdykite vietoje** | Jūsų kodas išanalizuoja įrankio iškvietimą, paleidžia funkciją ir surenka rezultatą |
| **4. Galutinis atsakymas** | Grąžinate įrankio rezultatą modeliui, kuris pateikia galutinį atsakymą |

> **Svarbiausia:** Modelis niekada nevykdo kodo. Jis tik *prašo* iškviesti įrankį. Jūsų programa nusprendžia, ar patenkinti šį prašymą — taip jūs išlaikote visišką kontrolę.

---

## Kurie modeliai palaiko įrankių iškvietimą?

Ne visi modeliai palaiko įrankių iškvietimą. Kataloge yra modelių, pavyzdžiui, `qwen2.5-0.5b`, `qwen3-0.6b` ir `phi-4-mini` , kurių aprašyme nurodyta ši galimybė. Prieinamumas, galimybės ir atsisiuntimo dydžiai gali skirtis priklausomai nuo varianto ir keistis atnaujinant katalogą.

Patikrinkite modelį, kurį ketinate naudoti:

```bash
foundry model info qwen2.5-0.5b -o json
```

Ieškokite `supportsToolCalling` ir prieš paleisdami pavyzdį patikrinkite pasirinktą variantą. Šiame praktiniame darbe naudojamas `qwen2.5-0.5b`; net ir palaikomas modelis gali netikėtai iškviesti įrankį arba nuspręsti jo neiškviesti.

---

## Mokymosi tikslai

Baigę šį praktinį darbą galėsite:

- Paaiškinti įrankių iškvietimo metodą ir jo svarbą DI agentams
- Apibrėžti įrankių schemas OpenAI funkcijų iškvietimo formatu
- Valdyti kelių ėjimų įrankių iškvietimo pokalbio eigą
- Vykdyti įrankių iškvietimus vietoje ir grąžinti rezultatus modeliui
- Pasirinkti įrankių iškvietimo scenarijams tinkamą modelį

---

## Būtinosios sąlygos

| Reikalavimas | Išsami informacija |
|-------------|---------|
| **Foundry Local CLI** | Įdiegta ir jūsų `PATH` ([1 dalies](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript arba C# SDK įdiegtas ([2 dalies](part2-foundry-local-sdk.md)) |
| **Įrankių iškvietimą palaikantis modelis** | qwen2.5-0.5b (bus atsisiųstas automatiškai) |

---

## Praktinės užduotys

### 1 užduotis — susipažinkite su įrankių iškvietimo eiga

Prieš rašydami kodą, išnagrinėkite šią sekos diagramą:

![Įrankių iškvietimo sekos diagrama](../../../images/tool-calling-sequence.svg)

**Svarbūs pastebėjimai:**

1. Įrankius iš anksto apibrėžiate kaip JSON Schema objektus
2. Modelio atsakyme pateikiamas `tool_calls` vietoj įprasto turinio
3. Kiekvienas įrankio iškvietimas turi unikalų `id` , kurį turite nurodyti grąžindami rezultatus
4. Modelis mato visus ankstesnius pranešimus *ir* įrankių rezultatus, kai kuria galutinį atsakymą
5. Viename atsakyme gali būti kelių įrankių iškvietimų

> **Aptarimas:** Kodėl modelis pateikia įrankių iškvietimus, užuot pats tiesiogiai vykdęs funkcijas? Kokių saugumo pranašumų tai suteikia?

---

### 2 užduotis — įrankių schemų apibrėžimas

Įrankiai apibrėžiami standartiniu OpenAI funkcijų iškvietimo formatu. Kiekvienam įrankiui reikia:

- **`type`**: Visada `"function"`
- **`function.name`**: Aprašomojo funkcijos pavadinimo (pvz., `get_weather`)
- **`function.description`**: Aiškaus aprašo — pagal jį modelis nusprendžia, kada iškviesti įrankį
- **`function.parameters`**: JSON Schema objekto, aprašančio laukiamus argumentus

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

> **Gero įrankių aprašymo praktika:**
> - Būkite konkretūs: „Gauti dabartinę orų prognozę nurodytame mieste“ yra geriau nei „Gauti orus“
> - Aiškiai aprašykite parametrus: modelis perskaito šiuos aprašus, kad nurodytų tinkamas reikšmes
> - Pažymėkite privalomus ir pasirenkamus parametrus — tai padeda modeliui nuspręsti, ko paklausti

---

### 3 užduotis — paleiskite įrankių iškvietimo pavyzdžius

Kiekviename kalbos pavyzdyje apibrėžiami du įrankiai (`get_weather` ir `get_population`), siunčiamas klausimas, galintis paskatinti naudoti įrankį, vietoje vykdomas bet kuris iškviestas įrankis, o rezultatas grąžinamas galutiniam atsakymui pateikti.

Pavyzdiniai įrankiai grąžina **imituojamus duomenis**: orai yra įrašyti tiesiogiai kode, o gyventojų skaičius paimamas iš nedidelės peržvalgos lentelės. Jie nesusisiekia su orų tarnyba ir negauna naujausios informacijos. Modelis taip pat gali nuspręsti nenaudoti įrankio, grąžinti tuščią atsakymą arba pateikti netikslų galutinį atsakymą, todėl palyginkite jo atsakymą su rodomu įrankio rezultatu. Funkcijos užklausa, pateikta kaip įprastas tekstas, nėra struktūrizuotas įrankio iškvietimas ir pavyzdžiuose nevykdoma.

<details>
<summary><strong>🐍 Python</strong></summary>

**Būtinosios sąlygos:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Paleidimas:**
```bash
python foundry-local-tool-calling.py
```

> **Trikčių šalinimas:** Jei sistemoje Windows peradresuota išvestis sukelia klaidą `UnicodeEncodeError`, prieš paleisdami pavyzdį vykdykite `$env:PYTHONIOENCODING = "utf-8"` PowerShell aplinkoje.

**Numatoma išvestis:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodo apžvalga** (`python/foundry-local-tool-calling.py`):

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

**Būtinosios sąlygos:**
```bash
cd javascript
npm install
```

**Paleidimas:**
```bash
node foundry-local-tool-calling.mjs
```

**Numatoma išvestis:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Kodo apžvalga** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK įkelia modelį ir paleidžia vietinę tarnybą. Pavyzdyje perduodamas `model.id` kaip `modelId` pagalbinės funkcijos argumentas; ši funkcija naudoja OpenAI SDK pranešimams ir įrankių aprašams siųsti:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Likusi pavyzdžio dalis patikrina `assistantMessage.tool_calls`, paleidžia kiekvieną prašomą vietinę funkciją ir grąžina rezultatus modeliui. Išvestis priklauso nuo modelio ir vykdymo; galutinį atsakymą patikrinkite pagal įrankio rezultatą.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Būtinosios sąlygos:**
```bash
cd csharp
dotnet restore
```

**Paleidimas:**
```bash
dotnet run toolcall
```

**Numatoma išvestis:**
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

**Kodo apžvalga** (`csharp/ToolCalling.cs`):

C# naudoja `ChatTool.CreateFunctionTool` pagalbinę funkciją įrankiams apibrėžti:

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

### 4 užduotis — įrankių iškvietimo pokalbio eiga

Labai svarbu suprasti pranešimų struktūrą. Toliau parodyta visa eiga ir `messages` masyvas kiekviename etape:

**1 etapas — pradinė užklausa:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**2 etapas — modelis atsako su tool_calls (o ne turiniu):**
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

**3 etapas — pridedate asistento pranešimą IR įrankio rezultatą:**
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

**4 etapas — modelis, naudodamas įrankio rezultatą, pateikia galutinį atsakymą.**

> **Svarbu:** Įrankio pranešime esantis `tool_call_id` turi sutapti su įrankio iškvietimo `id` . Taip modelis susieja rezultatus su užklausomis.

---

### 5 užduotis — kelių įrankių iškvietimas

Modelis gali viename atsakyme paprašyti iškviesti kelis įrankius. Pakeiskite naudotojo pranešimą taip, kad būtų iškviečiami keli įrankiai:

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

Modelis gali grąžinti du `tool_calls` — vieną, skirtą `get_weather` ir kitą, skirtą `get_population`. Pavyzdyje keli iškvietimai apdorojami ciklu, tačiau modelis gali pasirinkti mažiau iškvietimų arba atsakyti tiesiogiai.

> **Išbandykite:** Pakeiskite naudotojo pranešimą ir paleiskite pavyzdį dar kartą. Ar modelis iškviečia abu įrankius?

---

### 6 užduotis — pridėkite savo įrankį

Išplėskite vieną iš pavyzdžių nauju įrankiu. Pavyzdžiui, pridėkite `get_time` įrankį:

1. Apibrėžkite įrankio schemą:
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

2. Pridėkite vykdymo logiką:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Pridėkite įrankį prie `tools` masyvo ir išbandykite užklausą: „Kiek dabar valandų Tokijuje?“

> **Iššūkis:** Pridėkite skaičiavimus atliekantį įrankį, pavyzdžiui, `convert_temperature` , kuris konvertuoja Celsijaus laipsnius į Farenheito ir atvirkščiai. Išbandykite užklausą: „Konvertuokite 100 °F į Celsijaus laipsnius.“

---

### 7 užduotis — palyginkite vietinius įrankių iškvietimo klientus

Python ir JavaScript pavyzdžiuose naudojamas OpenAI SDK su Foundry Local vietiniu REST galiniu punktu. Foundry Local SDK taip pat siūlo savąją seanso API, kuriai nereikia HTTP kliento.

Palyginkite pavyzdyje naudojamą užklausų ir įrankių rezultatų ciklą su JavaScript pavyzdžiu, pateiktu skiltyje [Įrankių iškvietimo naudojimas su Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Abiem atvejais jūsų programa apdoroja prašomą funkciją ir grąžina jos rezultatą modeliui.

---

### 8 užduotis — supraskite tool_choice

Parametras `tool_choice` nurodo, kaip modelis turėtų naudoti įrankius:

| Reikšmė | Veikimas |
|-------|-----------|
| `"auto"` | Modelis pats nusprendžia, ar iškviesti įrankį (numatytoji reikšmė) |
| `"none"` | Modelis neiškvies jokių įrankių, net jei jie pateikti |
| `"required"` | Prašyti bent vieno įrankio iškvietimo (dedant visas pastangas) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Prašyti iškviesti nurodytą įrankį (dedant visas pastangas) |

Išbandykite kiekvieną parinktį Python pavyzdyje:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Pastaba:** Palaikymas priklauso nuo modelio. Parinktys `"required"` ir pavadintos funkcijos yra geriausių pastangų pobūdžio, todėl prieš apdorodami atsakymą visada patikrinkite, ar jame yra įrankių iškvietimų.

---

## Dažniausios problemos

| Problema | Sprendimas |
|---------|----------|
| Modelis niekada neiškviečia įrankių | Patikrinkite, ar modelis palaiko įrankių iškvietimą, ir išbandykite raginimą, kuriam reikia vieno iš apibrėžtų įrankių. |
| `tool_call_id` neatitikimas | Visada naudokite `id` iš įrankio iškvietimo atsakymo, o ne iš anksto nustatytą reikšmę |
| Modelis pateikia netinkamai suformuotą JSON `arguments` | Mažesni modeliai kartais pateikia netinkamą JSON. Apgaubkite `JSON.parse()` naudodami try/catch |
| Modelis iškviečia neegzistuojantį įrankį | Pridėkite numatytąjį apdorojimo veiksmą į savo `execute_tool` funkciją |
| Begalinis įrankių iškvietimo ciklas | Nustatykite maksimalų raundų skaičių (pvz., 5) kad išvengtumėte nevaldomų ciklų |

---

## Svarbiausios išvados

1. **Įrankių iškvietimas** leidžia modeliams prašyti vykdyti funkcijas, o ne spėlioti atsakymus
2. Modelis **niekada nevykdo kodo**; jūsų programa nusprendžia, ką vykdyti
3. Įrankiai apibrėžiami kaip **JSON Schema** objektai pagal OpenAI funkcijų iškvietimo formatą
4. Pokalbyje naudojamas **kelių ėjimų šablonas**: naudotojas, tada asistentas (tool_calls), tada įrankis (rezultatai), tada asistento (galutinis atsakymas)
5. Visada patikrinkite, ar jūsų pasirinktas **modelis ir variantas palaiko įrankių iškvietimą**.
6. Įrankių iškvietimo užklausoms siųsti naudokite su OpenAI suderinamą vietinį galinį punktą arba SDK savąją seanso API

---

Pereikite prie [12 dalies. Žiniatinklio sąsajos kūrimas „Zava Creative Writer“](part12-zava-ui.md) ir pridėkite naršyklėje veikiančią sąsają prie kelių agentų grandinės su realiojo laiko duomenų srautu.

---

[← 10 dalis. Pasirinktiniai modeliai](part10-custom-models.md) | [12 dalis. „Zava Writer“ sąsaja →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->