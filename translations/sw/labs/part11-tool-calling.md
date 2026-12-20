![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 11: Kuita Zana kwa Miundo ya Ndani

> **Lengo:** Wezesha modeli yako ya ndani kuita vitendaji vya nje (zana) ili iweze kupata data ya wakati halisi, kufanya hesabu au kuingiliana na API — yote yakitekelezwa kwa faragha kwenye kifaa chako.

## Kuita Zana ni Nini?

Kuita zana (pia kunakojulikana kama **kuita vitendaji**) huwezesha modeli ya lugha kuomba utekelezaji wa vitendaji unavyofafanua. Badala ya kubahatisha jibu, modeli hutambua wakati ambapo zana inaweza kusaidia na kurudisha ombi lenye muundo ili msimbo wako ulitekeleze. Programu yako hutekeleza kitendaji, hutuma matokeo tena, na modeli hujumuisha maelezo hayo katika jibu lake la mwisho.

![Mtiririko wa kuita zana](../../../images/tool-calling-flow.svg)

Muundo huu ni muhimu kwa kuunda mawakala wanaoweza:

- **Kutafuta data ya sasa** (hali ya hewa, bei za hisa, maswali ya hifadhidata)
- **Kufanya hesabu sahihi** (hisabati, ubadilishaji wa vipimo)
- **Kutekeleza vitendo** (kutuma barua pepe, kuunda tiketi, kusasisha rekodi)
- **Kufikia mifumo ya faragha** (API za ndani, mifumo ya faili)

---

## Jinsi Kuita Zana Kunavyofanya Kazi

Mtiririko wa kuita zana una hatua nne:

| Hatua | Kinachotokea |
|-------|-------------|
| **1. Fafanua zana** | Unaeleza vitendaji vinavyopatikana kwa kutumia JSON Schema — jina, maelezo na vigezo |
| **2. Modeli hufanya uamuzi** | Modeli hupokea ujumbe wako pamoja na ufafanuzi wa zana. Ikiwa zana inaweza kusaidia, hurudisha `tool_calls` jibu badala ya jibu la maandishi |
| **3. Tekeleza ndani ya kifaa** | Msimbo wako huchanganua mwito wa zana, huendesha kitendaji na kukusanya matokeo |
| **4. Jibu la mwisho** | Unatuma matokeo ya zana kwa modeli, ambayo hutayarisha jibu lake la mwisho |

> **Jambo kuu:** Modeli haiendeshi kamwe msimbo. Hu *omba* tu zana iitwe. Programu yako huamua kama itakubali ombi hilo — hivyo unabaki na udhibiti kamili.

---

## Ni Miundo Gani Inayotumia Kuita Zana?

Si kila modeli inayotumia kuita zana. Katalogi inajumuisha modeli kama `qwen2.5-0.5b`, `qwen3-0.6b` na `phi-4-mini` zinazotangaza uwezo huu. Upatikanaji, uwezo na ukubwa wa vipakuliwa vinaweza kutofautiana kulingana na lahaja, na kubadilika kadiri katalogi inavyosasishwa.

Angalia modeli unayopanga kutumia:

```bash
foundry model info qwen2.5-0.5b -o json
```

Tafuta `supportsToolCalling` na kagua lahaja iliyochaguliwa kabla ya kuendesha mfano. Mafunzo haya yanatumia `qwen2.5-0.5b`; modeli inayotumika bado inaweza kutoa mwito wa zana usiotarajiwa au kuchagua kutoiita.

---

## Malengo ya Kujifunza

Mwisho wa mafunzo haya utaweza:

- Kueleza muundo wa kuita zana na kwa nini ni muhimu kwa mawakala wa AI
- Kufafanua michoro ya zana kwa kutumia muundo wa OpenAI wa kuita vitendaji
- Kushughulikia mtiririko wa mazungumzo ya zamu nyingi ya kuita zana
- Kutekeleza miito ya zana ndani ya kifaa na kurudisha matokeo kwa modeli
- Kuchagua modeli inayofaa kwa hali zinazohitaji kuita zana

---

## Mahitaji ya Awali

| Sharti | Maelezo |
|-------------|---------|
| **CLI ya Foundry Local** | Imesakinishwa kwenye `PATH` ([Sehemu ya 1](part1-getting-started.md)) |
| **SDK ya Foundry Local** | Python, JavaScript au C# SDK imesakinishwa ([Sehemu ya 2](part2-foundry-local-sdk.md)) |
| **Modeli inayoweza kuita zana** | qwen2.5-0.5b (itapakuliwa kiotomatiki) |

---

## Mazoezi

### Zoezi la 1 — Elewa Mtiririko wa Kuita Zana

Kabla ya kuandika msimbo, soma mchoro huu wa mfuatano:

![Mchoro wa mfuatano wa kuita zana](../../../images/tool-calling-sequence.svg)

**Mambo muhimu ya kuzingatia:**

1. Unafafanua zana mapema kama vitu vya JSON Schema
2. Jibu la modeli huwa na `tool_calls` badala ya maudhui ya kawaida
3. Kila mwito wa zana una `id` ya kipekee unayopaswa kurejelea unaporejesha matokeo
4. Modeli huona ujumbe wote uliotangulia *pamoja na* matokeo ya zana inapozalisha jibu la mwisho
5. Miito mingi ya zana inaweza kutokea katika jibu moja

> **Majadiliano:** Kwa nini modeli hurudisha miito ya zana badala ya kutekeleza vitendaji moja kwa moja? Hili linatoa faida gani za usalama?

---

### Zoezi la 2 — Kufafanua Michoro ya Zana

Zana hufafanuliwa kwa kutumia muundo wa kawaida wa OpenAI wa kuita vitendaji. Kila zana inahitaji:

- **`type`**: Daima `"function"`
- **`function.name`**: Jina la kitendaji linaloeleweka (kwa mfano, `get_weather`)
- **`function.description`**: Maelezo yaliyo wazi — modeli huyatumia kuamua wakati wa kuita zana
- **`function.parameters`**: Kitu cha JSON Schema kinachoeleza hoja zinazotarajiwa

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

> **Mbinu bora za kuandika maelezo ya zana:**
> - Eleza kwa umahususi: "Pata hali ya hewa ya sasa ya jiji fulani" ni bora kuliko "Pata hali ya hewa"
> - Eleza vigezo kwa uwazi: modeli husoma maelezo haya ili kujaza thamani zinazofaa
> - Weka alama kwa vigezo vinavyohitajika dhidi ya vile vya hiari — hili husaidia modeli kuamua cha kuuliza

---

### Zoezi la 3 — Endesha Mifano ya Kuita Zana

Kila mfano wa lugha hufafanua zana mbili (`get_weather` na `get_population`), hutuma swali linaloweza kusababisha matumizi ya zana, hutekeleza zana zozote zilizoombwa ndani ya kifaa, kisha hutuma matokeo tena ili kupata jibu la mwisho.

Zana za mfano hurudisha **data ya kubuniwa**: hali ya hewa imewekwa moja kwa moja kwenye msimbo, na thamani za idadi ya watu hutoka kwenye jedwali dogo la utafutaji. Haziwasiliani na huduma ya hali ya hewa wala kupata taarifa za moja kwa moja. Modeli inaweza pia kuchagua kutotumia zana, kurudisha jibu tupu au kutoa jibu la mwisho lisilo sahihi, kwa hiyo linganisha jibu lake na matokeo ya zana yaliyoonyeshwa. Ombi la kitendaji lililochapishwa kama maandishi ya kawaida si mwito wa zana wenye muundo na halitekelezwi na mifano.

<details>
<summary><strong>🐍 Python</strong></summary>

**Mahitaji ya Awali:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Endesha:**
```bash
python foundry-local-tool-calling.py
```

> **Utatuzi wa Matatizo:** Kwenye Windows, ikiwa kuelekeza upya matokeo kunasababisha `UnicodeEncodeError`, endesha `$env:PYTHONIOENCODING = "utf-8"` katika PowerShell kabla ya kuanzisha mfano.

**Matokeo yanayotarajiwa:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Maelezo ya msimbo** (`python/foundry-local-tool-calling.py`):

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

**Mahitaji ya Awali:**
```bash
cd javascript
npm install
```

**Endesha:**
```bash
node foundry-local-tool-calling.mjs
```

**Matokeo yanayotarajiwa:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Maelezo ya msimbo** (`javascript/foundry-local-tool-calling.mjs`):

SDK ya Foundry Local hupakia modeli na kuanzisha huduma ya ndani. Mfano hutuma `model.id` kama `modelId` kwa kisaidizi, kinachotumia OpenAI SDK kutuma ujumbe na ufafanuzi wa zana:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Sehemu iliyosalia ya mfano hukagua `assistantMessage.tool_calls`, huendesha kila kitendaji cha ndani kilichoombwa, na kutuma matokeo tena kwa modeli. Matokeo hutofautiana kulingana na modeli na uendeshaji; hakiki jibu la mwisho kwa kulilinganisha na matokeo ya zana.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Mahitaji ya Awali:**
```bash
cd csharp
dotnet restore
```

**Endesha:**
```bash
dotnet run toolcall
```

**Matokeo yanayotarajiwa:**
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

**Maelezo ya msimbo** (`csharp/ToolCalling.cs`):

C# hutumia kisaidizi cha `ChatTool.CreateFunctionTool` kufafanua zana:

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

### Zoezi la 4 — Mtiririko wa Mazungumzo ya Kuita Zana

Kuelewa muundo wa ujumbe ni muhimu sana. Huu hapa mtiririko kamili, unaoonyesha safu ya `messages` katika kila hatua:

**Hatua ya 1 — Ombi la awali:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Hatua ya 2 — Modeli hujibu kwa tool_calls (siyo maudhui):**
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

**Hatua ya 3 — Unaongeza ujumbe wa msaidizi NA matokeo ya zana:**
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

**Hatua ya 4 — Modeli hutoa jibu la mwisho kwa kutumia matokeo ya zana.**

> **Muhimu:** ya `tool_call_id` katika ujumbe wa zana lazima ilingane na `id` kutoka kwenye mwito wa zana. Hivi ndivyo modeli inavyohusisha matokeo na maombi.

---

### Zoezi la 5 — Miito Mingi ya Zana

Modeli inaweza kuomba miito kadhaa ya zana katika jibu moja. Jaribu kubadilisha ujumbe wa mtumiaji ili kusababisha miito mingi:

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

Modeli inaweza kurudisha miito miwili ya `tool_calls` — mmoja wa `get_weather` na mwingine wa `get_population`. Mfano hushughulikia miito mingi kwa kuipitia moja baada ya nyingine, lakini modeli inaweza kuchagua miito michache au kujibu moja kwa moja.

> **Jaribu:** Badilisha ujumbe wa mtumiaji na uendeshe mfano tena. Je, modeli huita zana zote mbili?

---

### Zoezi la 6 — Ongeza Zana Yako Mwenyewe

Panua mmoja wa mifano kwa zana mpya. Kwa mfano, ongeza zana ya `get_time` :

1. Fafanua mchoro wa zana:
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

2. Ongeza mantiki ya utekelezaji:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Ongeza zana kwenye safu ya `tools` na ujaribu kwa kutumia: "Saa ngapi Tokyo?"

> **Changamoto:** Ongeza zana inayofanya hesabu, kama vile `convert_temperature` inayobadilisha kati ya Selsiasi na Farenhaiti. Ijaribu kwa kutumia: "Badilisha 100°F kuwa Selsiasi."

---

### Zoezi la 7 — Linganisha Wateja wa Ndani wa Kuita Zana

Mifano ya Python na JavaScript hutumia OpenAI SDK pamoja na mwisho wa REST wa ndani wa Foundry Local. SDK ya Foundry Local pia hutoa API asilia ya vipindi ambayo haihitaji mteja wa HTTP.

Linganisha ombi na mzunguko wa matokeo ya zana katika mfano na mfano wa JavaScript katika [Tumia kuita zana na Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Katika mbinu zote mbili, programu yako hushughulikia kitendaji kilichoombwa na kurudisha matokeo yake kwa modeli.

---

### Zoezi la 8 — Kuelewa tool_choice

Kigezo cha `tool_choice` huomba jinsi modeli inavyopaswa kutumia zana:

| Thamani | Tabia |
|-------|-----------|
| `"auto"` | Modeli huamua kama itaita zana (chaguomsingi) |
| `"none"` | Modeli haitaita zana zozote, hata kama zimetolewa |
| `"required"` | Omba angalau mwito mmoja wa zana (jitihada bora) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Omba zana iliyotajwa (jitihada bora) |

Jaribu kila chaguo katika mfano wa Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Dokezo:** Usaidizi hutofautiana kulingana na modeli. Chaguo za `"required"` na za kitendaji kilichotajwa hufanya juhudi bora tu, kwa hiyo hakikisha kila mara kama jibu lina miito ya zana kabla ya kuzichakata.

---

## Matatizo ya Kawaida

| Tatizo | Suluhisho |
|---------|----------|
| Modeli haiiti zana kamwe | Angalia kama modeli inaweza kuita zana na ujaribu kidokezo kinachohitaji mojawapo ya zana zilizofafanuliwa. |
| `tool_call_id` kutolingana | Tumia kila mara `id` kutoka kwenye jibu la mwito wa zana, si thamani iliyowekwa moja kwa moja kwenye msimbo |
| Modeli hurejesha JSON yenye muundo usio sahihi katika `arguments` | Modeli ndogo mara kwa mara hutoa JSON batili. Funga `JSON.parse()` ndani ya try/catch |
| Modeli huita zana ambayo haipo | Ongeza kidhibiti chaguomsingi katika `execute_tool` kitendaji chako |
| Mzunguko usioisha wa kuita zana | Weka idadi ya juu zaidi ya raundi (kwa mfano, 5) ili kuzuia mizunguko isiyodhibitiwa |

---

## Mambo Muhimu ya Kukumbuka

1. **Kuita zana** huwezesha modeli kuomba utekelezaji wa vitendaji badala ya kubahatisha majibu
2. Modeli **haiendeshi kamwe msimbo**; programu yako huamua kitakachoendeshwa
3. Zana hufafanuliwa kama vitu vya **JSON Schema** vinavyofuata muundo wa OpenAI wa kuita vitendaji
4. Mazungumzo hutumia muundo wa **zamu nyingi**: mtumiaji, kisha msaidizi (tool_calls), kisha zana (matokeo), kisha msaidizi (jibu la mwisho)
5. Hakikisha kila mara kwamba **modeli na lahaja uliyochagua zinaweza kuita zana**.
6. Tumia mwisho wa ndani unaooana na OpenAI au API asilia ya vipindi ya SDK kutuma maombi ya kuita zana

---

Endelea hadi [Sehemu ya 12: Kuunda Kiolesura cha Wavuti cha Zava Creative Writer](part12-zava-ui.md) ili kuongeza sehemu ya mbele inayotegemea kivinjari kwenye mfumo wa mawakala wengi wenye utiririshaji wa wakati halisi.

---

[← Sehemu ya 10: Miundo Maalum](part10-custom-models.md) | [Sehemu ya 12: Kiolesura cha Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->