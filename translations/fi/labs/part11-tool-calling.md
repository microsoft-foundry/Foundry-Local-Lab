![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 11: Työkalujen käyttö paikallisten mallien kanssa

> **Tavoite:** Ota paikallinen mallisi käyttämään ulkoisia funktioita (työkaluja) jotta se voi hakea reaaliaikaisia tietoja, tehdä laskelmia tai käyttää rajapintoja – kaikki yksityisesti laitteellasi.

## Mitä työkalujen käyttö tarkoittaa?

Työkalujen käyttö (tunnetaan myös nimellä **funktiokutsut**) antaa kielimallille mahdollisuuden pyytää määrittelemiesi funktioiden suorittamista. Arvaamisen sijaan malli tunnistaa, milloin työkalusta olisi hyötyä, ja palauttaa jäsennellyn pyynnön, jonka koodisi suorittaa. Sovelluksesi suorittaa funktion, lähettää tuloksen takaisin, ja malli sisällyttää tiedon lopulliseen vastaukseensa.

![Työkalukutsujen kulku](../../../images/tool-calling-flow.svg)

Tämä toimintamalli on olennainen, kun rakennat agentteja, jotka voivat:

- **Hakea ajantasaisia tietoja** (sää, osakekurssit, tietokantakyselyt)
- **Suorittaa tarkkoja laskutoimituksia** (matematiikka, yksikkömuunnokset)
- **Tehdä toimia** (lähettää sähköposteja, luoda tikettejä, päivittää tietueita)
- **Käyttää yksityisiä järjestelmiä** (sisäiset rajapinnat, tiedostojärjestelmät)

---

## Miten työkalujen käyttö toimii

Työkalukutsujen kulussa on neljä vaihetta:

| Vaihe | Mitä tapahtuu |
|-------|-------------|
| **1. Määrittele työkalut** | Kuvailet käytettävissä olevat funktiot JSON Scheman avulla – nimi, kuvaus ja parametrit |
| **2. Malli tekee päätöksen** | Malli saa viestisi ja työkalumäärittelyt. Jos työkalusta olisi hyötyä, se palauttaa `tool_calls` vastauksen tekstivastauksen sijaan |
| **3. Suorita paikallisesti** | Koodisi jäsentää työkalukutsun, suorittaa funktion ja kerää tuloksen |
| **4. Lopullinen vastaus** | Lähetät työkalun tuloksen takaisin mallille, joka muodostaa lopullisen vastauksensa |

> **Tärkeää:** Malli ei koskaan suorita koodia. Se vain *pyytää* työkalun kutsumista. Sovelluksesi päättää, toteutetaanko pyyntö – näin hallinta pysyy kokonaan sinulla.

---

## Mitkä mallit tukevat työkalujen käyttöä?

Kaikki mallit eivät tue työkalujen käyttöä. Luettelossa on malleja, kuten `qwen2.5-0.5b`, `qwen3-0.6b` ja `phi-4-mini` joiden ilmoitetaan tukevan tätä ominaisuutta. Saatavuus, ominaisuudet ja latauskoot voivat vaihdella variantin mukaan ja muuttua luettelon päivittyessä.

Tarkista, mitä mallia aiot käyttää:

```bash
foundry model info qwen2.5-0.5b -o json
```

Etsi `supportsToolCalling` ja tarkista valittu variantti ennen esimerkin suorittamista. Tässä harjoituksessa käytetään mallia `qwen2.5-0.5b`; tuettu malli voi silti tuottaa odottamattoman työkalukutsun tai olla kutsumatta työkalua.

---

## Oppimistavoitteet

Harjoituksen lopuksi osaat:

- Selittää työkalukutsujen toimintamallin ja sen merkityksen tekoälyagenteille
- Määritellä työkalujen skeemat OpenAI-funktiokutsujen muodossa
- Käsitellä monivaiheisen työkalukutsukeskustelun kulun
- Suorittaa työkalukutsut paikallisesti ja palauttaa tulokset mallille
- Valita oikean mallin työkalujen käyttöä edellyttäviin tilanteisiin

---

## Edellytykset

| Vaatimus | Tiedot |
|-------------|---------|
| **Foundry Local CLI** | Asennettu ja käytettävissä `PATH` ([Osa 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript tai C# SDK asennettuna ([Osa 2](part2-foundry-local-sdk.md)) |
| **Työkalukutsuja tukeva malli** | qwen2.5-0.5b (ladataan automaattisesti) |

---

## Harjoitukset

### Harjoitus 1 — Tutustu työkalukutsujen kulkuun

Tutustu tähän sekvenssikaavioon ennen koodin kirjoittamista:

![Työkalukutsujen sekvenssikaavio](../../../images/tool-calling-sequence.svg)

**Keskeiset huomiot:**

1. Määrittelet työkalut etukäteen JSON Schema -objekteina
2. Mallin vastaus sisältää `tool_calls` tavallisen sisällön sijaan
3. Jokaisella työkalukutsulla on yksilöllinen `id` johon sinun on viitattava tuloksia palauttaessasi
4. Malli näkee kaikki aiemmat viestit *sekä* työkalujen tulokset lopullista vastausta muodostaessaan
5. Yhdessä vastauksessa voi olla useita työkalukutsuja

> **Pohdittavaa:** Miksi malli palauttaa työkalukutsuja sen sijaan, että suorittaisi funktiot suoraan? Mitä tietoturvaetuja tästä on?

---

### Harjoitus 2 — Työkalujen skeemojen määrittely

Työkalut määritellään OpenAI-funktiokutsujen vakiomuodossa. Jokainen työkalu tarvitsee seuraavat:

- **`type`**: Aina `"function"`
- **`function.name`**: kuvaileva funktion nimi (esim. `get_weather`)
- **`function.description`**: Selkeä kuvaus – mallin avulla päätetään, milloin työkalua kutsutaan
- **`function.parameters`**: JSON Schema -objekti, joka kuvaa odotetut argumentit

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

> **Työkalujen kuvausten parhaat käytännöt:**
> - Ole täsmällinen: ”Hae kaupungin tämänhetkinen sää” on parempi kuin ”Hae sää”
> - Kuvaile parametrit selkeästi: malli lukee kuvaukset täyttääkseen oikeat arvot
> - Merkitse pakolliset ja valinnaiset parametrit – tämä auttaa mallia päättämään, mitä sen pitää kysyä

---

### Harjoitus 3 — Suorita työkalukutsuesimerkit

Kussakin kieliesimerkissä määritellään kaksi työkalua (`get_weather` ja `get_population`), lähetetään kysymys, joka saattaa käynnistää työkalun käytön, suoritetaan pyydetyt työkalut paikallisesti ja lähetetään tulos takaisin lopullista vastausta varten.

Esimerkkityökalut palauttavat **simuloituja tietoja**: sää on kovakoodattu, ja väestöarvot haetaan pienestä hakutaulukosta. Työkalut eivät ota yhteyttä sääpalveluun eivätkä hae ajantasaisia tietoja. Malli voi myös jättää työkalun käyttämättä, palauttaa tyhjän vastauksen tai antaa epätarkan lopullisen vastauksen, joten vertaa vastausta näytettyyn työkalun tulokseen. Tavallisena tekstinä tulostettu funktiopyyntö ei ole jäsennelty työkalukutsu, eivätkä esimerkit suorita sitä.

<details>
<summary><strong>🐍 Python</strong></summary>

**Edellytykset:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Suorita:**
```bash
python foundry-local-tool-calling.py
```

> **Vianmääritys:** Jos uudelleenohjattu tuloste aiheuttaa Windowsissa virheen `UnicodeEncodeError`, suorita `$env:PYTHONIOENCODING = "utf-8"` PowerShellissä ennen esimerkin käynnistämistä.

**Odotettu tuloste:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Koodin läpikäynti** (`python/foundry-local-tool-calling.py`):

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

**Edellytykset:**
```bash
cd javascript
npm install
```

**Suorita:**
```bash
node foundry-local-tool-calling.mjs
```

**Odotettu tuloste:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Koodin läpikäynti** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK lataa mallin ja käynnistää paikallisen palvelun. Esimerkki välittää `model.id` muodossa `modelId` apufunktiolle, joka lähettää viestit ja työkalumäärittelyt OpenAI SDK:n avulla:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Esimerkin loppuosa tarkistaa `assistantMessage.tool_calls`, suorittaa kunkin pyydetyn paikallisen funktion ja lähettää tulokset takaisin mallille. Tuloste vaihtelee mallin ja suorituskerran mukaan; tarkista lopullinen vastaus työkalun tuloksen perusteella.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Edellytykset:**
```bash
cd csharp
dotnet restore
```

**Suorita:**
```bash
dotnet run toolcall
```

**Odotettu tuloste:**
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

**Koodin läpikäynti** (`csharp/ToolCalling.cs`):

C# käyttää `ChatTool.CreateFunctionTool` apufunktiota työkalujen määrittelyyn:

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

### Harjoitus 4 — Työkalukutsukeskustelun kulku

Viestirakenteen ymmärtäminen on ratkaisevan tärkeää. Tässä on koko kulku, jossa näytetään `messages` taulukko jokaisessa vaiheessa:

**Vaihe 1 — Alkuperäinen pyyntö:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Vaihe 2 — Malli vastaa muodossa tool_calls (ei sisältönä):**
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

**Vaihe 3 — Lisäät avustajan viestin JA työkalun tuloksen:**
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

**Vaihe 4 — Malli muodostaa lopullisen vastauksen työkalun tuloksen perusteella.**

> **Tärkeää:** Työkalun viestissä olevan `tool_call_id` on vastattava työkalukutsun `id` arvoa. Näin malli yhdistää tulokset pyyntöihin.

---

### Harjoitus 5 — Useita työkalukutsuja

Malli voi pyytää useita työkalukutsuja yhdessä vastauksessa. Kokeile muuttaa käyttäjän viestiä niin, että se käynnistää useita kutsuja:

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

Malli voi palauttaa kaksi `tool_calls` – yhden kohteelle `get_weather` ja toisen kohteelle `get_population`. Esimerkki käsittelee useita kutsuja käymällä ne läpi silmukassa, mutta malli voi valita vähemmän kutsuja tai vastata suoraan.

> **Kokeile:** Muokkaa käyttäjän viestiä ja suorita esimerkki uudelleen. Kutsuuko malli molempia työkaluja?

---

### Harjoitus 6 — Lisää oma työkalu

Laajenna jotakin esimerkkiä uudella työkalulla. Lisää esimerkiksi `get_time` työkalu:

1. Määrittele työkalun skeema:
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

2. Lisää suorituslogiikka:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Lisää työkalu `tools` taulukkoon ja kokeile kysymystä: ”Paljonko kello on Tokiossa?”

> **Haaste:** Lisää laskutoimituksen suorittava työkalu, esimerkiksi `convert_temperature` joka muuntaa Celsius-asteet Fahrenheit-asteiksi ja päinvastoin. Kokeile kysymystä: ”Muunna 100 °F Celsius-asteiksi.”

---

### Harjoitus 7 — Vertaa paikallisia työkalukutsuasiakkaita

Python- ja JavaScript-esimerkeissä käytetään OpenAI SDK:ta ja Foundry Localin paikallista REST-päätepistettä. Foundry Local SDK tarjoaa myös natiivin istuntorajapinnan, joka ei vaadi HTTP-asiakasohjelmaa.

Vertaa esimerkin pyyntö- ja työkalutulossilmukkaa JavaScript-esimerkkiin kohdassa [Työkalujen käyttö Foundry Localin kanssa](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Molemmissa lähestymistavoissa sovelluksesi käsittelee pyydetyn funktion ja palauttaa sen tuloksen mallille.

---

### Harjoitus 8 — Ymmärrä tool_choice

Parametri `tool_choice` määrittää, miten mallin pyydetään käyttävän työkaluja:

| Arvo | Toiminta |
|-------|-----------|
| `"auto"` | Malli päättää, kutsuuko se työkalua (oletus) |
| `"none"` | Malli ei kutsu työkaluja, vaikka niitä olisi annettu |
| `"required"` | Pyydä vähintään yhtä työkalukutsua (parhaan yrityksen mukaan) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Pyydä nimettyä työkalua (parhaan yrityksen mukaan) |

Kokeile kutakin vaihtoehtoa Python-esimerkissä:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Huomautus:** Tuki vaihtelee mallin mukaan. Vaihtoehdot `"required"` ja nimetty funktio ovat parhaan yrityksen mukaisia, joten tarkista aina vastauksesta työkalukutsut ennen niiden käsittelyä.

---

## Yleisiä ongelmia

| Ongelma | Ratkaisu |
|---------|----------|
| Malli ei koskaan kutsu työkaluja | Tarkista, tukeeko malli työkalukutsuja, ja kokeile kehotetta, joka edellyttää jonkin määritellyn työkalun käyttöä. |
| `tool_call_id` ei täsmää | Käytä aina työkalukutsun vastauksesta saatua `id` arvoa, älä kovakoodattua arvoa |
| Malli palauttaa virheellistä JSON-muotoista tekstiä kohdassa `arguments` | Pienet mallit tuottavat toisinaan virheellistä JSON-tekstiä. Kääri `JSON.parse()` try-/catch-lohkoon |
| Malli kutsuu työkalua, jota ei ole olemassa | Lisää oletuskäsittelijä `execute_tool` funktioosi |
| Työkalukutsusilmukka ei pääty | Aseta kierrosten enimmäismäärä (esim. 5) jotta silmukka ei jatku hallitsemattomasti |

---

## Keskeiset opit

1. **Työkalujen käyttö** antaa mallien pyytää funktioiden suorittamista vastausten arvaamisen sijaan
2. Malli **ei koskaan suorita koodia**; sovelluksesi päättää, mitä suoritetaan
3. Työkalut määritellään **JSON Schema -** objekteina OpenAI-funktiokutsujen muodossa
4. Keskustelussa käytetään **monivaiheista toimintamallia**: käyttäjä, sitten avustaja (tool_calls), sitten työkalu (tulokset), sitten avustajan (lopullinen vastaus)
5. Tarkista aina, että valitsemasi **malli ja variantti tukevat työkalukutsuja**.
6. Lähetä työkalukutsupyyntöjä OpenAI-yhteensopivan paikallisen päätepisteen tai SDK:n natiivin istuntorajapinnan kautta

---

Jatka kohtaan [Osa 12: Verkkokäyttöliittymän rakentaminen Zava Creative Writerille](part12-zava-ui.md) ja lisää selainpohjainen käyttöliittymä moniagenttiputkeen reaaliaikaisella suoratoistolla.

---

[← Osa 10: Mukautetut mallit](part10-custom-models.md) | [Osa 12: Zava Writerin käyttöliittymä →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->