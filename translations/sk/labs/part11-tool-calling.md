![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 11: Volanie nástrojov pomocou lokálnych modelov

> **Cieľ:** Umožniť vášmu lokálnemu modelu volať externé funkcie (nástroje) aby mohol získavať aktuálne údaje, vykonávať výpočty alebo pracovať s rozhraniami API — a to všetko súkromne vo vašom zariadení.

## Čo je volanie nástrojov?

Volanie nástrojov (známe aj ako **volanie funkcií**) umožňuje jazykovému modelu požiadať o spustenie funkcií, ktoré definujete. Namiesto hádania odpovede model rozpozná, kedy by nástroj pomohol, a vráti štruktúrovanú požiadavku, ktorú váš kód vykoná. Vaša aplikácia spustí funkciu, odošle výsledok späť a model tieto informácie zahrnie do svojej konečnej odpovede.

![Postup volania nástrojov](../../../images/tool-calling-flow.svg)

Tento vzor je nevyhnutný na vytváranie agentov, ktorí dokážu:

- **Vyhľadávať aktuálne údaje** (počasie, ceny akcií, databázové dotazy)
- **Vykonávať presné výpočty** (matematické výpočty, prevody jednotiek)
- **Vykonávať akcie** (odosielať e-maily, vytvárať tikety, aktualizovať záznamy)
- **Pristupovať k súkromným systémom** (interné rozhrania API, súborové systémy)

---

## Ako funguje volanie nástrojov

Postup volania nástrojov má štyri fázy:

| Fáza | Čo sa deje |
|-------|-------------|
| **1. Definovanie nástrojov** | Dostupné funkcie opíšete pomocou JSON Schema — názov, opis a parametre |
| **2. Model sa rozhodne** | Model dostane vašu správu spolu s definíciami nástrojov. Ak by nástroj pomohol, vráti `tool_calls` odpoveď namiesto textovej odpovede |
| **3. Lokálne vykonanie** | Váš kód spracuje volanie nástroja, spustí funkciu a zhromaždí výsledok |
| **4. Konečná odpoveď** | Výsledok nástroja odošlete späť modelu, ktorý vytvorí konečnú odpoveď |

> **Dôležitá poznámka:** Model kód nikdy nevykonáva. Iba *žiada* o zavolanie nástroja. Vaša aplikácia rozhoduje, či tejto požiadavke vyhovie — vďaka tomu máte všetko plne pod kontrolou.

---

## Ktoré modely podporujú volanie nástrojov?

Nie každý model podporuje volanie nástrojov. Katalóg obsahuje modely, napríklad `qwen2.5-0.5b`, `qwen3-0.6b` a `phi-4-mini` ktoré uvádzajú podporu tejto funkcie. Dostupnosť, možnosti a veľkosti na stiahnutie sa môžu líšiť podľa variantu a meniť sa pri aktualizácii katalógu.

Skontrolujte model, ktorý plánujete použiť:

```bash
foundry model info qwen2.5-0.5b -o json
```

Vyhľadajte `supportsToolCalling` a pred spustením príkladu skontrolujte vybraný variant. V tomto cvičení sa používa `qwen2.5-0.5b`; aj podporovaný model môže vygenerovať neočakávané volanie nástroja alebo sa rozhodnúť, že žiadny nástroj nezavolá.

---

## Ciele vzdelávania

Na konci tohto cvičenia budete vedieť:

- Vysvetliť vzor volania nástrojov a jeho význam pre agentov umelej inteligencie
- Definovať schémy nástrojov vo formáte volania funkcií OpenAI
- Spracovať viacťahový postup konverzácie s volaním nástrojov
- Lokálne vykonávať volania nástrojov a vracať výsledky modelu
- Vybrať vhodný model pre scenáre volania nástrojov

---

## Predpoklady

| Požiadavka | Podrobnosti |
|-------------|---------|
| **Rozhranie príkazového riadka Foundry Local** | Nainštalované a vo vašom `PATH` ([Časť 1](part1-getting-started.md)) |
| **Súprava SDK Foundry Local** | Python, JavaScript alebo C# Súprava SDK je nainštalovaná ([Časť 2](part2-foundry-local-sdk.md)) |
| **Model podporujúci volanie nástrojov** | qwen2.5-0.5b (sa stiahne automaticky) |

---

## Cvičenia

### Cvičenie 1 — Pochopenie postupu volania nástrojov

Pred písaním kódu si preštudujte tento sekvenčný diagram:

![Sekvenčný diagram volania nástrojov](../../../images/tool-calling-sequence.svg)

**Kľúčové postrehy:**

1. Nástroje definujete vopred ako objekty JSON Schema
2. Odpoveď modelu obsahuje `tool_calls` namiesto bežného obsahu
3. Každé volanie nástroja má jedinečný `id` na ktorý sa musíte odvolať pri vracaní výsledkov
4. Model vidí všetky predchádzajúce správy *a tiež* výsledky nástrojov pri vytváraní konečnej odpovede
5. V jednej odpovedi môže byť viacero volaní nástrojov

> **Diskusia:** Prečo model vracia volania nástrojov namiesto toho, aby funkcie vykonával priamo? Aké bezpečnostné výhody to prináša?

---

### Cvičenie 2 — Definovanie schém nástrojov

Nástroje sa definujú pomocou štandardného formátu volania funkcií OpenAI. Každý nástroj potrebuje:

- **`type`**: Vždy `"function"`
- **`function.name`**: Opisný názov funkcie (napr. `get_weather`)
- **`function.description`**: Jasný opis — model podľa neho rozhoduje, kedy nástroj zavolať
- **`function.parameters`**: Objekt JSON Schema opisujúci očakávané argumenty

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

> **Osvedčené postupy pri opisovaní nástrojov:**
> - Buďte konkrétni: „Zistiť aktuálne počasie v danom meste“ je lepšie než „Zistiť počasie“
> - Parametre opíšte jasne: model číta tieto opisy, aby vyplnil správne hodnoty
> - Označte povinné a voliteľné parametre — modelu to pomáha rozhodnúť sa, na čo sa má opýtať

---

### Cvičenie 3 — Spustenie príkladov volania nástrojov

Každá jazyková ukážka definuje dva nástroje (`get_weather` a `get_population`), odošle otázku, ktorá môže vyvolať použitie nástroja, lokálne vykoná požadované nástroje a odošle výsledok späť, aby model vytvoril konečnú odpoveď.

Ukážkové nástroje vracajú **simulované údaje**: počasie je pevne zadané v kóde a hodnoty počtu obyvateľov pochádzajú z malej vyhľadávacej tabuľky. Nástroje sa nepripájajú k meteorologickej službe ani nezískavajú aktuálne informácie. Model sa tiež môže rozhodnúť nástroj nepoužiť, vrátiť prázdnu odpoveď alebo poskytnúť nepresnú konečnú odpoveď, preto ju porovnajte so zobrazeným výsledkom nástroja. Požiadavka na funkciu vypísaná ako bežný text nie je štruktúrované volanie nástroja a ukážky ju nevykonajú.

<details>
<summary><strong>🐍 Python</strong></summary>

**Predpoklady:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Spustenie:**
```bash
python foundry-local-tool-calling.py
```

> **Riešenie problémov:** V systéme Windows, ak presmerovaný výstup vyvolá chybu `UnicodeEncodeError`, pred spustením ukážky spustite `$env:PYTHONIOENCODING = "utf-8"` v prostredí PowerShell.

**Očakávaný výstup:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Vysvetlenie kódu** (`python/foundry-local-tool-calling.py`):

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

**Predpoklady:**
```bash
cd javascript
npm install
```

**Spustenie:**
```bash
node foundry-local-tool-calling.mjs
```

**Očakávaný výstup:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Vysvetlenie kódu** (`javascript/foundry-local-tool-calling.mjs`):

Súprava SDK Foundry Local načíta model a spustí lokálnu službu. Ukážka odovzdá `model.id` ako `modelId` pomocnej funkcii, ktorá pomocou súpravy SDK OpenAI odošle správy a definície nástrojov:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Zvyšná časť ukážky kontroluje `assistantMessage.tool_calls`, spúšťa každú požadovanú lokálnu funkciu a odosiela výsledky späť modelu. Výstup sa líši podľa modelu a spustenia; konečnú odpoveď overte podľa výsledku nástroja.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Predpoklady:**
```bash
cd csharp
dotnet restore
```

**Spustenie:**
```bash
dotnet run toolcall
```

**Očakávaný výstup:**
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

**Vysvetlenie kódu** (`csharp/ToolCalling.cs`):

C# používa pomocnú funkciu `ChatTool.CreateFunctionTool` na definovanie nástrojov:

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

### Cvičenie 4 — Postup konverzácie s volaním nástrojov

Pochopenie štruktúry správ je zásadné. Tu je celý postup vrátane zobrazenia poľa `messages` v každej fáze:

**Fáza 1 — Počiatočná požiadavka:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Fáza 2 — Model odpovie pomocou tool_calls (nie obsahu):**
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

**Fáza 3 — Pridáte správu asistenta A výsledok nástroja:**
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

**Fáza 4 — Model vytvorí konečnú odpoveď na základe výsledku nástroja.**

> **Dôležité:** Hodnota `tool_call_id` v správe nástroja sa musí zhodovať s hodnotou `id` z volania nástroja. Takto model priradí výsledky k požiadavkám.

---

### Cvičenie 5 — Viacero volaní nástrojov

Model môže v jednej odpovedi požadovať viacero volaní nástrojov. Skúste upraviť správu používateľa tak, aby vyvolala viacero volaní:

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

Model môže vrátiť dve volania `tool_calls` — jedno pre `get_weather` a jedno pre `get_population`. Ukážka spracuje viacero volaní tak, že ich prechádza v cykle, ale model môže zvoliť menej volaní alebo odpovedať priamo.

> **Vyskúšajte to:** Upravte správu používateľa a znovu spustite ukážku. Zavolá model oba nástroje?

---

### Cvičenie 6 — Pridanie vlastného nástroja

Rozšírte jednu z ukážok o nový nástroj. Môžete napríklad pridať nástroj `get_time` :

1. Definujte schému nástroja:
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

2. Pridajte logiku vykonania:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Pridajte nástroj do poľa `tools` a otestujte ho otázkou: „Koľko je hodín v Tokiu?“

> **Výzva:** Pridajte nástroj, ktorý vykonáva výpočet, napríklad nástroj `convert_temperature` na prevod medzi stupňami Celzia a Fahrenheita. Otestujte ho otázkou: „Preveď 100 °F na stupne Celzia.“

---

### Cvičenie 7 — Porovnanie lokálnych klientov na volanie nástrojov

Ukážky v jazykoch Python a JavaScript používajú súpravu SDK OpenAI s lokálnym koncovým bodom REST nástroja Foundry Local. Súprava SDK Foundry Local ponúka aj natívne rozhranie API relácií, ktoré nevyžaduje klienta HTTP.

Porovnajte požiadavku a cyklus spracovania výsledkov nástroja v ukážke s príkladom v JavaScripte v časti [Používanie volania nástrojov s Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). V oboch prípadoch vaša aplikácia spracuje požadovanú funkciu a vráti jej výsledok modelu.

---

### Cvičenie 8 — Pochopenie parametra tool_choice

Parameter `tool_choice` určuje, ako má model používať nástroje:

| Hodnota | Správanie |
|-------|-----------|
| `"auto"` | Model rozhodne, či zavolá nástroj (predvolená hodnota) |
| `"none"` | Model nezavolá žiadne nástroje, ani keď sú k dispozícii |
| `"required"` | Požiada o aspoň jedno volanie nástroja (najlepšia snaha) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Požiada o pomenovaný nástroj (najlepšia snaha) |

Vyskúšajte každú možnosť v ukážke pre Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Poznámka:** Podpora sa líši podľa modelu. Možnosti `"required"` a pomenovanej funkcie sú založené na najlepšej snahe, preto pred spracovaním vždy skontrolujte, či odpoveď obsahuje volania nástrojov.

---

## Bežné problémy

| Problém | Riešenie |
|---------|----------|
| Model nikdy nevolá nástroje | Skontrolujte, či model podporuje volanie nástrojov, a skúste výzvu, ktorá vyžaduje niektorý z definovaných nástrojov. |
| `tool_call_id` nesúlad | Vždy použite hodnotu `id` z odpovede na volanie nástroja, nie pevne zadanú hodnotu |
| Model vráti neplatný JSON v `arguments` | Menšie modely občas vytvoria neplatný JSON. Obaľte `JSON.parse()` do bloku try/catch |
| Model zavolá neexistujúci nástroj | Pridajte predvolený obslužný kód do funkcie `execute_tool` function |
| Nekonečná slučka volania nástrojov | Nastavte maximálny počet kôl (napr. 5) aby ste zabránili nekontrolovanému opakovaniu |

---

## Kľúčové poznatky

1. **Volanie nástrojov** umožňuje modelom požadovať vykonanie funkcie namiesto hádania odpovedí
2. Model **nikdy nevykonáva kód**; vaša aplikácia rozhoduje, čo sa spustí
3. Nástroje sa definujú ako objekty **JSON Schema** podľa formátu volania funkcií OpenAI
4. Konverzácia používa **viacťahový vzor**: používateľ, potom asistent (tool_calls), potom nástroj (výsledky), potom asistent (konečná odpoveď)
5. Vždy overte, či vybraný **model a variant podporujú volanie nástrojov**.
6. Na odosielanie požiadaviek na volanie nástrojov použite lokálny koncový bod kompatibilný s OpenAI alebo natívne rozhranie API relácií súpravy SDK

---

Pokračujte na [Časť 12: Vytvorenie webového používateľského rozhrania pre Zava Creative Writer](part12-zava-ui.md) a pridajte k viacagentovému kanálu front-end v prehliadači so streamovaním v reálnom čase.

---

[← Časť 10: Vlastné modely](part10-custom-models.md) | [Časť 12: Používateľské rozhranie Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->