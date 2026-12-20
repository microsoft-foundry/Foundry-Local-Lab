![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 11. osa: tööriistade kasutamine kohalike mudelitega

> **Eesmärk:** Luba oma kohalikul mudelil kutsuda väliseid funktsioone (tööriistu) et see saaks hankida reaalajas andmeid, teha arvutusi või kasutada API-sid — kõik toimub privaatselt sinu seadmes.

## Mis on tööriistade kasutamine?

Tööriistade kasutamine (tuntud ka kui **funktsioonide kasutamine**) võimaldab keelemudelil taotleda sinu määratud funktsioonide käivitamist. Vastuse äraarvamise asemel tunneb mudel ära, millal tööriistast võiks abi olla, ja tagastab struktureeritud päringu, mille sinu kood käivitab. Sinu rakendus käivitab funktsiooni, saadab tulemuse tagasi ning mudel kasutab seda teavet oma lõplikus vastuses.

![Tööriistade kasutamise voog](../../../images/tool-calling-flow.svg)

See muster on vajalik selliste agentide loomiseks, kes suudavad:

- **Otsida reaalajas andmeid** (ilm, aktsiahinnad, andmebaasipäringud)
- **Teha täpseid arvutusi** (matemaatika, ühikute teisendamine)
- **Teha toiminguid** (saata e-kirju, luua pileteid, uuendada kirjeid)
- **Juurdepääs privaatsetele süsteemidele** (sisemised API-d, failisüsteemid)

---

## Kuidas tööriistade kasutamine toimib

Tööriistade kasutamise voog koosneb neljast etapist:

| Etapp | Mis toimub |
|-------|-------------|
| **1. Tööriistade määratlemine** | Kirjeldad saadaolevaid funktsioone JSON Schema abil — nimi, kirjeldus ja parameetrid |
| **2. Mudel teeb otsuse** | Mudel saab sinu sõnumi koos tööriistade määratlustega. Kui tööriistast võiks abi olla, tagastab see `tool_calls` vastuse teksti asemel |
| **3. Käivitamine kohapeal** | Sinu kood töötleb tööriistakutse, käivitab funktsiooni ja kogub tulemuse |
| **4. Lõplik vastus** | Saadad tööriista tulemuse mudelile tagasi, mis koostab seejärel lõpliku vastuse |

> **Põhipunkt:** Mudel ei käivita kunagi koodi. See ainult *taotleb* tööriista kasutamist. Sinu rakendus otsustab, kas see taotlus täita — nii on kontroll täielikult sinu käes.

---

## Millised mudelid toetavad tööriistade kasutamist?

Kõik mudelid ei toeta tööriistade kasutamist. Kataloogis on selliseid mudeleid nagu `qwen2.5-0.5b`, `qwen3-0.6b` ja `phi-4-mini` mille puhul on see võimalus välja toodud. Saadavus, võimalused ja allalaaditavate failide suurused võivad varianditi erineda ning kataloogi uuendamisel muutuda.

Kontrolli mudelit, mida kavatsed kasutada:

```bash
foundry model info qwen2.5-0.5b -o json
```

Otsi `supportsToolCalling` ja vaata valitud variant enne näite käivitamist üle. Selles praktilises töös kasutatakse `qwen2.5-0.5b`; toetatud mudel võib siiski teha ootamatu tööriistakutse või otsustada tööriista mitte kasutada.

---

## Õpieesmärgid

Selle praktilise töö lõpuks oskad:

- selgitada tööriistade kasutamise mustrit ja selle olulisust tehisintellekti agentide jaoks
- määratleda tööriistade skeeme OpenAI funktsioonide kasutamise vormingus
- hallata mitmevoorulist tööriistade kasutamise vestlusvoogu
- käivitada tööriistakutseid kohapeal ja saata tulemused mudelile tagasi
- valida tööriistade kasutamise juhtude jaoks sobiva mudeli

---

## Eeltingimused

| Nõue | Üksikasjad |
|-------------|---------|
| **Foundry Local CLI** | Paigaldatud ja sinu `PATH` ([1. osa](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript või C# SDK paigaldatud ([2. osa](part2-foundry-local-sdk.md)) |
| **Tööriistade kasutamist toetav mudel** | qwen2.5-0.5b (laaditakse automaatselt alla) |

---

## Harjutused

### Harjutus 1 — tööriistade kasutamise voo mõistmine

Enne koodi kirjutamist uuri seda jadadiagrammi:

![Tööriistade kasutamise jadadiagramm](../../../images/tool-calling-sequence.svg)

**Olulised tähelepanekud:**

1. Määratled tööriistad ette JSON Schema objektidena
2. Mudeli vastus sisaldab `tool_calls` tavalise sisu asemel
3. Igal tööriistakutsel on kordumatu `id` millele pead tulemuste tagastamisel viitama
4. Mudel näeb kõiki varasemaid sõnumeid *ning* tööriistade tulemusi lõpliku vastuse koostamisel
5. Ühes vastuses võib olla mitu tööriistakutset

> **Arutelu:** Miks tagastab mudel tööriistakutseid, selle asemel et funktsioone otse käivitada? Milliseid turvaeeliseid see pakub?

---

### Harjutus 2 — tööriistade skeemide määratlemine

Tööriistad määratletakse standardses OpenAI funktsioonide kasutamise vormingus. Iga tööriist vajab järgmist:

- **`type`**: Alati `"function"`
- **`function.name`**: Kirjeldav funktsiooni nimi (nt `get_weather`)
- **`function.description`**: Selge kirjeldus — mudel kasutab seda otsustamaks, millal tööriista kutsuda
- **`function.parameters`**: Oodatavaid argumente kirjeldav JSON Schema objekt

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

> **Tööriistade kirjelduste head tavad:**
> - Ole konkreetne: „Hangi valitud linna praegune ilm” on parem kui „Hangi ilmateade”
> - Kirjelda parameetreid selgelt: mudel loeb neid kirjeldusi, et sisestada õiged väärtused
> - Märgi kohustuslikud ja valikulised parameetrid — see aitab mudelil otsustada, mida küsida

---

### Harjutus 3 — tööriistade kasutamise näidete käivitamine

Iga keele näide määratleb kaks tööriista (`get_weather` ja `get_population`), saadab küsimuse, mis võib käivitada tööriista kasutamise, käivitab kõik taotletud tööriistad kohapeal ja saadab tulemuse lõpliku vastuse saamiseks tagasi.

Näidistööriistad tagastavad **simuleeritud andmeid**: ilm on kõvakodeeritud ning rahvaarvu väärtused pärinevad väikesest otsingutabelist. Need ei võta ühendust ilmateenusega ega hangi reaalajas teavet. Samuti võib mudel tööriista kasutamisest loobuda, tagastada tühja vastuse või anda ebatäpse lõpliku vastuse, seega võrdle vastust kuvatud tööriistatulemusega. Tavalise tekstina väljastatud funktsioonipäring ei ole struktureeritud tööriistakutse ja näited seda ei käivita.

<details>
<summary><strong>🐍 Python</strong></summary>

**Eeltingimused:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Käivitamine:**
```bash
python foundry-local-tool-calling.py
```

> **Tõrkeotsing:** Kui ümbersuunatud väljundi korral tekib Windowsis viga `UnicodeEncodeError`, käivita enne näite alustamist PowerShellis `$env:PYTHONIOENCODING = "utf-8"` .

**Oodatav väljund:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Koodi ülevaade** (`python/foundry-local-tool-calling.py`):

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

**Eeltingimused:**
```bash
cd javascript
npm install
```

**Käivitamine:**
```bash
node foundry-local-tool-calling.mjs
```

**Oodatav väljund:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Koodi ülevaade** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK laadib mudeli ja käivitab kohaliku teenuse. Näide edastab `model.id` argumendina `modelId` abilisele, mis kasutab sõnumite ja tööriistade määratluste saatmiseks OpenAI SDK-d:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Ülejäänud näites kontrollitakse `assistantMessage.tool_calls`, käivitatakse kõik taotletud kohalikud funktsioonid ja saadetakse tulemused mudelile tagasi. Väljund erineb mudeli ja käivituse järgi; võrdle lõplikku vastust tööriista tulemusega.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Eeltingimused:**
```bash
cd csharp
dotnet restore
```

**Käivitamine:**
```bash
dotnet run toolcall
```

**Oodatav väljund:**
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

**Koodi ülevaade** (`csharp/ToolCalling.cs`):

C# kasutab tööriistade määratlemiseks `ChatTool.CreateFunctionTool` abilist:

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

### Harjutus 4 — tööriistade kasutamise vestlusvoog

Sõnumistruktuuri mõistmine on väga oluline. Siin on täielik voog, mis näitab `messages` massiivi igas etapis:

**1. etapp — esialgne päring:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**2. etapp — mudel vastab kujul tool_calls (mitte sisuna):**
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

**3. etapp — lisad assistendi sõnumi JA tööriista tulemuse:**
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

**4. etapp — mudel koostab tööriista tulemuse põhjal lõpliku vastuse.**

> **Oluline:** Tööriista sõnumis olev `tool_call_id` peab vastama tööriistakutse `id` omale. Nii seostab mudel tulemused päringutega.

---

### Harjutus 5 — mitu tööriistakutset

Mudel võib ühes vastuses taotleda mitut tööriistakutset. Proovi muuta kasutaja sõnumit nii, et see käivitaks mitu kutset:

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

Mudel võib tagastada kaks `tool_calls` — ühe `get_weather` ja teise `get_population`jaoks. Näide käsitleb mitut kutset neid tsüklis läbides, kuid mudel võib valida vähem kutseid või vastata otse.

> **Proovi järele:** Muuda kasutaja sõnumit ja käivita näide uuesti. Kas mudel kutsub mõlemat tööriista?

---

### Harjutus 6 — oma tööriista lisamine

Täienda üht näidet uue tööriistaga. Näiteks lisa `get_time` tööriist:

1. Määratle tööriista skeem:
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

2. Lisa käivitamisloogika:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Lisa tööriist `tools` massiivi ja katseta päringuga „Mis kell Tokyos on?”

> **Väljakutse:** Lisa arvutusi tegev tööriist, näiteks `convert_temperature` mis teisendab Celsiuse kraade Fahrenheiti kraadideks. Katseta päringuga „Teisenda 100 °F Celsiuse kraadideks.”

---

### Harjutus 7 — kohalike tööriistade kasutamise klientide võrdlemine

Pythoni ja JavaScripti näited kasutavad OpenAI SDK-d koos Foundry Locali kohaliku REST-lõpp-punktiga. Foundry Local SDK pakub ka natiivset seansi API-t, mis ei vaja HTTP-klienti.

Võrdle näite päringu- ja tööriistatulemuse tsüklit JavaScripti näitega jaotises [Tööriistade kasutamine Foundry Localiga](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Mõlema lähenemise korral käsitleb sinu rakendus taotletud funktsiooni ja tagastab selle tulemuse mudelile.

---

### Harjutus 8 — mõistmine tool_choice

Parameeter `tool_choice` määrab, kuidas mudel peaks tööriistu kasutama:

| Väärtus | Käitumine |
|-------|-----------|
| `"auto"` | Mudel otsustab, kas kutsuda tööriista (vaikimisi) |
| `"none"` | Mudel ei kutsu ühtegi tööriista isegi siis, kui need on antud |
| `"required"` | Taotle vähemalt üht tööriistakutset (parima võimaluse järgi) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Taotle nimega tööriista kasutamist (parima võimaluse järgi) |

Proovi Pythoni näites iga valikut:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Märkus:** Tugi sõltub mudelist. Valikud `"required"` ja nimega funktsioon on parima võimaluse järgi, seega kontrolli enne töötlemist alati, kas vastuses on tööriistakutseid.

---

## Levinud probleemid

| Probleem | Lahendus |
|---------|----------|
| Mudel ei kutsu kunagi tööriistu | Kontrolli, kas mudel toetab tööriistade kasutamist, ja proovi viipa, mis vajab mõnda määratletud tööriista. |
| `tool_call_id` ei ühti | Kasuta alati `id` tööriistakutse vastusest, mitte kõvakodeeritud väärtust |
| Mudel tagastab vigase JSON-i kujul `arguments` | Väiksemad mudelid väljastavad aeg-ajalt vigast JSON-i. Ümbritse `JSON.parse()` try/catch |
| Mudel kutsub tööriista, mida pole olemas | Lisa vaikehaldur oma `execute_tool` funktsiooni |
| Lõputu tööriistade kasutamise tsükkel | Määra voorude maksimaalne arv (nt 5) et vältida lõputuid tsükleid |

---

## Peamised järeldused

1. **Tööriistade kasutamine** võimaldab mudelitel vastuste äraarvamise asemel taotleda funktsioonide käivitamist
2. Mudel **ei käivita kunagi koodi**; sinu rakendus otsustab, mida käivitada
3. Tööriistad määratletakse **JSON Schema** objektidena OpenAI funktsioonide kasutamise vormingus
4. Vestlus järgib **mitmevoorulist mustrit**: kasutaja, seejärel assistent (tool_calls), seejärel tööriist (tulemused), seejärel assistendi (lõplik vastus)
5. Kontrolli alati, kas valitud **mudel ja variant toetavad tööriistade kasutamist**.
6. Kasuta tööriistakutsete saatmiseks OpenAI-ga ühilduvat kohalikku lõpp-punkti või SDK natiivset seansi API-t

---

Jätka järgmise osaga: [12. osa: Zava Creative Writeri veebiliidese loomine](part12-zava-ui.md) et lisada mitme agendiga töövoole brauseripõhine kasutajaliides reaalajas voogedastusega.

---

[← 10. osa: kohandatud mudelid](part10-custom-models.md) | [12. osa: Zava Writeri kasutajaliides →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->