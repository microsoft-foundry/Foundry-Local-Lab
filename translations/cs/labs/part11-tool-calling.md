![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 11: Volání nástrojů pomocí lokálních modelů

> **Cíl:** Umožněte svému lokálnímu modelu volat externí funkce (nástroje) aby mohl získávat aktuální data, provádět výpočty nebo pracovat s rozhraními API — to vše soukromě, přímo ve vašem zařízení.

## Co je volání nástrojů?

Volání nástrojů (známé také jako **volání funkcí**) umožňuje jazykovému modelu požádat o spuštění funkcí, které definujete. Místo hádání odpovědi model rozpozná, kdy by mu nástroj pomohl, a vrátí strukturovaný požadavek, který má váš kód vykonat. Vaše aplikace spustí funkci, odešle výsledek zpět a model tyto informace zohlední ve své závěrečné odpovědi.

![Průběh volání nástrojů](../../../images/tool-calling-flow.svg)

Tento přístup je zásadní při vytváření agentů, kteří dokážou:

- **Vyhledávat aktuální data** (počasí, ceny akcií, dotazy do databáze)
- **Provádět přesné výpočty** (matematika, převody jednotek)
- **Provádět akce** (odesílat e-maily, vytvářet požadavky, aktualizovat záznamy)
- **Přistupovat k soukromým systémům** (interní rozhraní API, souborové systémy)

---

## Jak funguje volání nástrojů

Volání nástrojů probíhá ve čtyřech fázích:

| Fáze | Co se děje |
|-------|-------------|
| **1. Definice nástrojů** | Dostupné funkce popíšete pomocí JSON Schema — názvem, popisem a parametry |
| **2. Rozhodnutí modelu** | Model obdrží vaši zprávu spolu s definicemi nástrojů. Pokud by mu nástroj pomohl, vrátí `tool_calls` odpověď místo textové odpovědi |
| **3. Místní spuštění** | Váš kód zpracuje volání nástroje, spustí funkci a získá výsledek |
| **4. Závěrečná odpověď** | Výsledek nástroje odešlete modelu zpět a ten vytvoří závěrečnou odpověď |

> **Klíčové:** Model kód nikdy nespouští. Pouze *požaduje* zavolání nástroje. Vaše aplikace rozhoduje, zda tomuto požadavku vyhoví — máte tak vše plně pod kontrolou.

---

## Které modely podporují volání nástrojů?

Volání nástrojů nepodporují všechny modely. Katalog zahrnuje například modely `qwen2.5-0.5b`, `qwen3-0.6b` a `phi-4-mini` u kterých je tato schopnost uvedena. Dostupnost, možnosti a velikost stahovaných souborů se mohou lišit podle varianty a měnit s aktualizacemi katalogu.

Ověřte model, který plánujete použít:

```bash
foundry model info qwen2.5-0.5b -o json
```

Vyhledejte položku `supportsToolCalling` a před spuštěním příkladu zkontrolujte vybranou variantu. V tomto cvičení se používá `qwen2.5-0.5b`; i podporovaný model může vygenerovat neočekávané volání nástroje nebo se rozhodnout žádný nástroj nezavolat.

---

## Cíle výuky

Na konci tohoto cvičení budete umět:

- Vysvětlit princip volání nástrojů a jeho význam pro agenty AI
- Definovat schémata nástrojů ve formátu OpenAI pro volání funkcí
- Zpracovat vícekrokový průběh konverzace s voláním nástrojů
- Spouštět volání nástrojů lokálně a vracet výsledky modelu
- Vybrat vhodný model pro scénáře využívající volání nástrojů

---

## Požadavky

| Požadavek | Podrobnosti |
|-------------|---------|
| **Rozhraní Foundry Local CLI** | Nainstalované a dostupné ve vašem `PATH` ([části 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript nebo C# nainstalované SDK ([části 2](part2-foundry-local-sdk.md)) |
| **Model podporující volání nástrojů** | qwen2.5-0.5b (se stáhne automaticky) |

---

## Cvičení

### Cvičení 1 — Seznamte se s průběhem volání nástrojů

Než začnete psát kód, prostudujte si tento sekvenční diagram:

![Sekvenční diagram volání nástrojů](../../../images/tool-calling-sequence.svg)

**Důležitá pozorování:**

1. Nástroje definujete předem jako objekty JSON Schema
2. Odpověď modelu obsahuje `tool_calls` místo běžného obsahu
3. Každé volání nástroje má jedinečné `id` na které musíte odkázat při vracení výsledků
4. Model vidí všechny předchozí zprávy *a také* výsledky nástrojů při vytváření závěrečné odpovědi
5. V jedné odpovědi může proběhnout více volání nástrojů

> **K zamyšlení:** Proč model vrací volání nástrojů, místo aby funkce spouštěl přímo? Jaké bezpečnostní výhody to přináší?

---

### Cvičení 2 — Definování schémat nástrojů

Nástroje se definují pomocí standardního formátu OpenAI pro volání funkcí. Každý nástroj potřebuje:

- **`type`**: Vždy `"function"`
- **`function.name`**: Popisný název funkce (například `get_weather`)
- **`function.description`**: Srozumitelný popis — podle něj se model rozhoduje, kdy má nástroj zavolat
- **`function.parameters`**: Objekt JSON Schema popisující očekávané argumenty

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

> **Osvědčené postupy pro popisy nástrojů:**
> - Buďte konkrétní: „Zjisti aktuální počasí v zadaném městě“ je lepší než „Zjisti počasí“
> - Parametry popište jasně: model podle těchto popisů doplňuje správné hodnoty
> - Označte povinné a nepovinné parametry — modelu to pomůže rozhodnout, na co se má zeptat

---

### Cvičení 3 — Spuštění příkladů volání nástrojů

Každá ukázka v daném jazyce definuje dva nástroje (`get_weather` a `get_population`), odešle dotaz, který může vyvolat použití nástroje, lokálně spustí všechny požadované nástroje a výsledek odešle zpět, aby model vytvořil závěrečnou odpověď.

Ukázkové nástroje vracejí **simulovaná data**: počasí je pevně zadané v kódu a hodnoty počtu obyvatel pocházejí z malé vyhledávací tabulky. Nástroje se nepřipojují ke službě předpovědi počasí ani nezískávají aktuální informace. Model také může nástroj odmítnout použít, vrátit prázdnou odpověď nebo vytvořit nepřesnou závěrečnou odpověď, proto ji porovnejte se zobrazeným výsledkem nástroje. Požadavek na funkci vypsaný jako běžný text není strukturované volání nástroje a ukázky jej nespustí.

<details>
<summary><strong>🐍 Python</strong></summary>

**Požadavky:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Spuštění:**
```bash
python foundry-local-tool-calling.py
```

> **Řešení problémů:** Pokud při přesměrování výstupu ve Windows dojde k chybě `UnicodeEncodeError`, spusťte před spuštěním ukázky v PowerShellu příkaz `$env:PYTHONIOENCODING = "utf-8"` .

**Očekávaný výstup:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Vysvětlení kódu** (`python/foundry-local-tool-calling.py`):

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

**Požadavky:**
```bash
cd javascript
npm install
```

**Spuštění:**
```bash
node foundry-local-tool-calling.mjs
```

**Očekávaný výstup:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Vysvětlení kódu** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK načte model a spustí místní službu. Ukázka předává `model.id` jako `modelId` pomocné funkci, která pomocí OpenAI SDK odešle zprávy a definice nástrojů:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Zbývající část ukázky zkontroluje `assistantMessage.tool_calls`, spustí každou požadovanou místní funkci a odešle výsledky zpět modelu. Výstup se liší podle modelu a jednotlivých spuštění; závěrečnou odpověď ověřte podle výsledku nástroje.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Požadavky:**
```bash
cd csharp
dotnet restore
```

**Spuštění:**
```bash
dotnet run toolcall
```

**Očekávaný výstup:**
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

**Vysvětlení kódu** (`csharp/ToolCalling.cs`):

C# používá pomocnou funkci `ChatTool.CreateFunctionTool` k definování nástrojů:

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

### Cvičení 4 — Průběh konverzace s voláním nástrojů

Porozumění struktuře zpráv je zásadní. Zde je celý průběh, který v každé fázi ukazuje pole `messages` :

**Fáze 1 — Úvodní požadavek:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Fáze 2 — Model odpoví pomocí tool_calls (nikoli obsahu):**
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

**Fáze 3 — Přidáte zprávu asistenta A VÝSLEDEK NÁSTROJE:**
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

**Fáze 4 — Model vytvoří závěrečnou odpověď s využitím výsledku nástroje.**

> **Důležité:** Hodnota `tool_call_id` ve zprávě nástroje se musí shodovat s hodnotou `id` z volání nástroje. Díky tomu model přiřadí výsledky k požadavkům.

---

### Cvičení 5 — Více volání nástrojů

Model může v jedné odpovědi požadovat několik volání nástrojů. Zkuste upravit zprávu uživatele tak, aby vyvolala více volání:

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

Model může vrátit dvě volání `tool_calls` — jedno pro `get_weather` a jedno pro `get_population`. Ukázka zpracovává více volání pomocí cyklu, ale model může zvolit méně volání nebo odpovědět přímo.

> **Vyzkoušejte:** Upravte zprávu uživatele a spusťte ukázku znovu. Zavolá model oba nástroje?

---

### Cvičení 6 — Přidání vlastního nástroje

Rozšiřte jednu z ukázek o nový nástroj. Můžete například přidat nástroj `get_time` :

1. Definujte schéma nástroje:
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

2. Přidejte logiku spuštění:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Přidejte nástroj do pole `tools` a vyzkoušejte dotaz: „Kolik je hodin v Tokiu?“

> **Výzva:** Přidejte nástroj pro výpočet, například nástroj `convert_temperature` pro převod mezi stupni Celsia a Fahrenheita. Vyzkoušejte ho s dotazem: „Převeď 100 °F na stupně Celsia.“

---

### Cvičení 7 — Porovnání místních klientů pro volání nástrojů

Ukázky v Pythonu a JavaScriptu používají OpenAI SDK s místním koncovým bodem REST služby Foundry Local. Foundry Local SDK nabízí také nativní rozhraní API relace, které nevyžaduje klienta HTTP.

Porovnejte cyklus požadavků a výsledků nástrojů v ukázce s příkladem v JavaScriptu v části [Použití volání nástrojů s Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). V obou přístupech vaše aplikace zpracuje požadovanou funkci a vrátí její výsledek modelu.

---

### Cvičení 8 — Porozumění tool_choice

Parametr `tool_choice` určuje, jak má model používat nástroje:

| Hodnota | Chování |
|-------|-----------|
| `"auto"` | Model rozhodne, zda zavolá nástroj (výchozí) |
| `"none"` | Model nezavolá žádný nástroj, ani když jsou k dispozici |
| `"required"` | Požadavek alespoň na jedno volání nástroje (podle možností) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Požadavek na zavolání pojmenovaného nástroje (podle možností) |

Vyzkoušejte jednotlivé možnosti v ukázce v Pythonu:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Poznámka:** Podpora se liší podle modelu. Možnosti `"required"` a pojmenované funkce jsou pouze orientační, proto před zpracováním odpovědi vždy ověřte, zda obsahuje volání nástrojů.

---

## Časté problémy

| Problém | Řešení |
|---------|----------|
| Model nikdy nevolá nástroje | Ověřte, zda model podporuje volání nástrojů, a zkuste zadat požadavek, který vyžaduje jeden z definovaných nástrojů. |
| `tool_call_id` nesoulad | Vždy používejte hodnotu `id` z odpovědi na volání nástroje, nikoli pevně zadanou hodnotu |
| Model vrací chybně formátovaný JSON v `arguments` | Menší modely občas vytvoří neplatný JSON. Ošetřete `JSON.parse()` blokem try/catch |
| Model volá neexistující nástroj | Přidejte výchozí obslužnou funkci do `execute_tool` funkce |
| Nekonečná smyčka volání nástrojů | Nastavte maximální počet kol (například 5) abyste zabránili nekonečnému opakování |

---

## Hlavní poznatky

1. **Volání nástrojů** umožňuje modelům požadovat spuštění funkcí, místo aby odpovědi hádaly
2. Model **nikdy nespouští kód**; o tom, co se spustí, rozhoduje vaše aplikace
3. Nástroje se definují jako objekty **JSON Schema** podle formátu OpenAI pro volání funkcí
4. Konverzace probíhá podle **vícekrokového vzoru**: uživatel, poté asistent (tool_calls), poté nástroj (vrátí výsledky), poté asistent (závěrečnou odpověď)
5. Vždy ověřte, že vámi vybraný **model a jeho varianta podporují volání nástrojů**.
6. K odesílání požadavků na volání nástrojů použijte místní koncový bod kompatibilní s OpenAI nebo nativní rozhraní API relace SDK

---

Pokračujte na [Část 12: Vytvoření webového rozhraní pro Zava Creative Writer](part12-zava-ui.md) a přidejte do víceagentního řetězce webové rozhraní s živým streamováním.

---

[← Část 10: Vlastní modely](part10-custom-models.md) | [Část 12: Rozhraní Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->