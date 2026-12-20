![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 11. rész: Eszközhívás helyi modellekkel

> **Cél:** Tegye lehetővé, hogy a helyi modellje külső függvényeket hívjon meg (eszközöket) így valós idejű adatokat kérhet le, számításokat végezhet vagy API-kkal léphet kapcsolatba — mindezt az eszközén, bizalmasan.

## Mi az eszközhívás?

Az eszközhívás (más néven **függvényhívás**) lehetővé teszi, hogy a nyelvi modell az Ön által meghatározott függvények végrehajtását kérje. Ahelyett, hogy megtippelné a választ, a modell felismeri, mikor segítene egy eszköz, és strukturált kérést ad vissza, amelyet a kódja végrehajthat. Az alkalmazása futtatja a függvényt, visszaküldi az eredményt, a modell pedig beépíti ezt az információt a végső válaszába.

![Az eszközhívás folyamata](../../../images/tool-calling-flow.svg)

Ez a minta elengedhetetlen olyan ügynökök létrehozásához, amelyek képesek:

- **Élő adatok lekérdezésére** (időjárás, részvényárfolyamok, adatbázis-lekérdezések)
- **Pontos számítások elvégzésére** (matematika, mértékegység-átváltások)
- **Műveletek végrehajtására** (e-mailek küldése, hibajegyek létrehozása, rekordok frissítése)
- **Privát rendszerek elérésére** (belső API-k, fájlrendszerek)

---

## Az eszközhívás működése

Az eszközhívás folyamata négy szakaszból áll:

| Szakasz | Mi történik |
|-------|-------------|
| **1. Eszközök meghatározása** | JSON Schema használatával leírja az elérhető függvényeket — nevüket, leírásukat és paramétereiket |
| **2. A modell dönt** | A modell megkapja az üzenetét és az eszközdefiníciókat. Ha egy eszköz hasznos lehet, egy `tool_calls` választ ad vissza szöveges válasz helyett |
| **3. Helyi végrehajtás** | A kódja feldolgozza az eszközhívást, futtatja a függvényt, és összegyűjti az eredményt |
| **4. Végső válasz** | Visszaküldi az eszköz eredményét a modellnek, amely elkészíti a végső válaszát |

> **Fontos tudnivaló:** A modell soha nem hajt végre kódot. Csak *kéri* egy eszköz meghívását. Az alkalmazása dönti el, hogy teljesíti-e ezt a kérést — így teljes mértékben Ön irányít.

---

## Mely modellek támogatják az eszközhívást?

Nem minden modell támogatja az eszközhívást. A katalógusban olyan modellek is találhatók, mint a `qwen2.5-0.5b`, `qwen3-0.6b` és a `phi-4-mini` amelyek támogatják ezt a képességet. Az elérhetőség, a képességek és a letöltési méretek változatonként eltérhetnek, és a katalógus frissítésével módosulhatnak.

Ellenőrizze a használni kívánt modellt:

```bash
foundry model info qwen2.5-0.5b -o json
```

Keresse meg a `supportsToolCalling` jelölést, és ellenőrizze a kiválasztott változatot, mielőtt példát futtatna. Ez a gyakorlat a következőt használja: `qwen2.5-0.5b`; egy támogatott modell is adhat váratlan eszközhívást, vagy dönthet úgy, hogy nem hív meg eszközt.

---

## Tanulási célok

A gyakorlat végére képes lesz:

- Elmagyarázni az eszközhívási mintát és annak jelentőségét az AI-ügynökök számára
- Eszközsémákat meghatározni az OpenAI függvényhívási formátumával
- Kezelni a többfordulós eszközhívási beszélgetési folyamatot
- Helyben végrehajtani az eszközhívásokat, és visszaküldeni az eredményeket a modellnek
- Kiválasztani az eszközhívási helyzetekhez megfelelő modellt

---

## Előfeltételek

| Követelmény | Részletek |
|-------------|---------|
| **Foundry Local CLI** | Telepítve van, és rendelkezik a `PATH` ([1. részben](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript vagy C# SDK-val ([2. rész](part2-foundry-local-sdk.md)) |
| **Eszközhívást támogató modell** | qwen2.5-0.5b (automatikusan letöltődik) |

---

## Gyakorlatok

### 1. gyakorlat — Az eszközhívás folyamatának megértése

Kódírás előtt tanulmányozza ezt a szekvenciadiagramot:

![Az eszközhívás szekvenciadiagramja](../../../images/tool-calling-sequence.svg)

**Fontos megfigyelések:**

1. Az eszközöket előre, JSON Schema-objektumokként határozza meg
2. A modell válasza a következőt tartalmazza: `tool_calls` a szokásos tartalom helyett
3. Minden eszközhívásnak egyedi azonosítója van, amelyre `id` hivatkoznia kell az eredmények visszaküldésekor
4. A modell látja az összes korábbi üzenetet, *valamint* az eszközök eredményeit is a végső válasz létrehozásakor
5. Egyetlen válaszban több eszközhívás is történhet

> **Megbeszélés:** Miért eszközhívásokat ad vissza a modell ahelyett, hogy közvetlenül hajtaná végre a függvényeket? Milyen biztonsági előnyökkel jár ez?

---

### 2. gyakorlat — Eszközsémák meghatározása

Az eszközök meghatározása a szabványos OpenAI függvényhívási formátummal történik. Minden eszköznek szüksége van a következőkre:

- **`type`**: Mindig `"function"`
- **`function.name`**: Leíró függvénynév (például `get_weather`)
- **`function.description`**: Egyértelmű leírás — a modell ennek alapján dönti el, mikor hívja meg az eszközt
- **`function.parameters`**: Az elvárt argumentumokat leíró JSON Schema-objektum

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

> **Ajánlott gyakorlatok az eszközleírásokhoz:**
> - Legyen konkrét: „Az aktuális időjárás lekérése egy adott városra” jobb, mint az „Időjárás lekérése”
> - Írja le egyértelműen a paramétereket: a modell ezek alapján tölti ki a megfelelő értékeket
> - Jelölje meg, mely paraméterek kötelezők, és melyek választhatók — ez segít a modellnek eldönteni, mit kérdezzen meg

---

### 3. gyakorlat — Az eszközhívási példák futtatása

Minden nyelvi példa két eszközt határoz meg: (`get_weather` és `get_population`), elküld egy kérdést, amely eszközhasználatot válthat ki, helyben végrehajtja a kért eszközöket, majd visszaküldi az eredményt a végső válaszhoz.

A mintában szereplő eszközök **szimulált adatokat adnak vissza**: az időjárás rögzített értékű, a népességi adatok pedig egy kis keresőtáblából származnak. Nem kapcsolódnak időjárási szolgáltatáshoz, és nem kérnek le élő információkat. Előfordulhat az is, hogy a modell nem használ eszközt, üres választ ad, vagy pontatlan végső választ ad, ezért hasonlítsa össze a válaszát a megjelenített eszközeredménnyel. A szokásos szövegként kiírt függvénykérés nem strukturált eszközhívás, és a példák nem hajtják végre.

<details>
<summary><strong>🐍 Python</strong></summary>

**Előfeltételek:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Futtatás:**
```bash
python foundry-local-tool-calling.py
```

> **Hibaelhárítás:** Windows rendszeren, ha az átirányított kimenet hibát okoz: `UnicodeEncodeError`, futtassa a következőt: `$env:PYTHONIOENCODING = "utf-8"` a PowerShellben a példa indítása előtt.

**Várt kimenet:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**A kód áttekintése** (`python/foundry-local-tool-calling.py`):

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

**Előfeltételek:**
```bash
cd javascript
npm install
```

**Futtatás:**
```bash
node foundry-local-tool-calling.mjs
```

**Várt kimenet:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**A kód áttekintése** (`javascript/foundry-local-tool-calling.mjs`):

A Foundry Local SDK betölti a modellt, és elindítja a helyi szolgáltatást. A példa átadja a `model.id` értéket `modelId` egy segédfüggvénynek, amely az OpenAI SDK-val küldi el az üzeneteket és az eszközdefiníciókat:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

A példa további része ellenőrzi a `assistantMessage.tool_calls`értéket, futtatja az összes kért helyi függvényt, majd visszaküldi az eredményeket a modellnek. A kimenet modelltől és futtatástól függően változik; ellenőrizze a végső választ az eszköz eredményével összevetve.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Előfeltételek:**
```bash
cd csharp
dotnet restore
```

**Futtatás:**
```bash
dotnet run toolcall
```

**Várt kimenet:**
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

**A kód áttekintése** (`csharp/ToolCalling.cs`):

A C# a `ChatTool.CreateFunctionTool` segédfüggvényt használja az eszközök meghatározásához:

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

### 4. gyakorlat — Az eszközhívás beszélgetési folyamata

Az üzenetek szerkezetének megértése alapvető fontosságú. Íme a teljes folyamat, amely bemutatja az `messages` tömböt az egyes szakaszokban:

**1. szakasz — Kezdeti kérés:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**2. szakasz — A modell válasza a következővel: tool_calls (nem tartalommal):**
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

**3. szakasz — Az asszisztens üzenetének ÉS az eszköz eredményének hozzáadása:**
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

**4. szakasz — A modell az eszköz eredményét felhasználva elkészíti a végső választ.**

> **Fontos:** Az eszközüzenetben szereplő `tool_call_id` értéknek meg kell egyeznie az eszközhívásban szereplő `id` értékkel. Így kapcsolja össze a modell az eredményeket a kérésekkel.

---

### 5. gyakorlat — Több eszközhívás

A modell egyetlen válaszban több eszközhívást is kérhet. Próbálja meg úgy módosítani a felhasználói üzenetet, hogy több hívást váltson ki:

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

A modell két `tool_calls` értéket is visszaadhat — egyet a következőhöz: `get_weather` és egyet a következőhöz: `get_population`. A példa egy ciklussal kezeli a több hívást, de előfordulhat, hogy a modell kevesebb hívást választ, vagy közvetlenül válaszol.

> **Próbálja ki:** Módosítsa a felhasználói üzenetet, majd futtassa újra a példát. Mindkét eszközt meghívja a modell?

---

### 6. gyakorlat — Saját eszköz hozzáadása

Bővítse az egyik példát egy új eszközzel. Hozzáadhat például egy `get_time` eszközt:

1. Határozza meg az eszköz sémáját:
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

2. Adja hozzá a végrehajtási logikát:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Adja hozzá az eszközt az `tools` tömbhöz, majd tesztelje ezzel: „Mennyi az idő Tokióban?”

> **Kihívás:** Adjon hozzá egy számításokat végző eszközt, például olyat, `convert_temperature` amely Celsius- és Fahrenheit-fokok között vált át. Tesztelje ezzel: „Váltson át 100°F-ot Celsius-fokra.”

---

### 7. gyakorlat — Helyi eszközhívó kliensek összehasonlítása

A Python- és JavaScript-példák az OpenAI SDK-t használják a Foundry Local helyi REST-végpontjával. A Foundry Local SDK emellett natív munkamenet-API-t is kínál, amelyhez nincs szükség HTTP-kliensre.

Hasonlítsa össze a példában szereplő kérés- és eszközeredmény-ciklust a JavaScript-példával itt: [Eszközhívás használata a Foundry Local szolgáltatással](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Mindkét megközelítésnél az alkalmazása kezeli a kért függvényt, és visszaadja az eredményét a modellnek.

---

### 8. gyakorlat — A tool_choice

paraméter megadja, hogyan használja a modell az eszközöket: `tool_choice` paraméter azt kéri, hogy a modell hogyan használja az eszközöket:

| Érték | Viselkedés |
|-------|-----------|
| `"auto"` | A modell dönti el, hogy meghív-e egy eszközt (alapértelmezett) |
| `"none"` | A modell egyetlen eszközt sem hív meg, még akkor sem, ha rendelkezésre állnak |
| `"required"` | Legalább egy eszközhívás kérése (legjobb szándék szerint) |
| `{"type": "function", "function": {"name": "get_weather"}}` | A megnevezett eszköz kérése (legjobb szándék szerint) |

Próbálja ki az egyes lehetőségeket a Python-példában:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Megjegyzés:** A támogatás modellenként eltér. A `"required"` és a megnevezett függvényt választó beállítások legjobb szándék szerint működnek, ezért feldolgozás előtt mindig ellenőrizze, hogy a válasz tartalmaz-e eszközhívásokat.

---

## Gyakori buktatók

| Probléma | Megoldás |
|---------|----------|
| A modell soha nem hív meg eszközt | Ellenőrizze, hogy a modell támogatja-e az eszközhívást, és próbáljon olyan promptot használni, amelyhez szükség van valamelyik megadott eszközre. |
| `tool_call_id` eltérés | Mindig az eszközhívás válaszában kapott `id` értéket használja, ne egy rögzített értéket |
| A modell hibás JSON-t ad vissza a `arguments` | kérésben. A kisebb modellek időnként érvénytelen JSON-t állítanak elő. Tegye a `JSON.parse()` értéket try/catch |
| blokkokba | A modell nem létező eszközt hív meg `execute_tool` függvényében adjon hozzá egy alapértelmezett kezelőt |
| Végtelen eszközhívási ciklus | Állítsa be a fordulók maximális számát (például 5) a végtelen ciklusok megelőzésére |

---

## Legfontosabb tudnivalók

1. **Az eszközhívás** lehetővé teszi a modellek számára, hogy találgatás helyett függvényvégrehajtást kérjenek
2. A modell **soha nem hajt végre kódot**; az alkalmazása dönti el, mit futtat
3. Az eszközök **JSON Schema-** objektumként, az OpenAI függvényhívási formátumát követve vannak meghatározva
4. A beszélgetés egy **többfordulós mintát**: követ: felhasználó, majd asszisztens (tool_calls), majd eszköz (eredmények), majd az asszisztens (végső válasza)
5. Mindig ellenőrizze, hogy a választott **modell és változat támogatja-e az eszközhívást**.
6. Az eszközhívási kérések küldéséhez használjon OpenAI-kompatibilis helyi végpontot vagy az SDK natív munkamenet-API-ját

---

Folytatás a következővel: [12. rész: Webes felület készítése a Zava Creative Writerhez](part12-zava-ui.md) böngészőalapú kezelőfelület hozzáadásához a többügynökös folyamathoz, valós idejű adatfolyam-kezeléssel.

---

[← 10. rész: Egyéni modellek](part10-custom-models.md) | [12. rész: Zava Writer felhasználói felület →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->