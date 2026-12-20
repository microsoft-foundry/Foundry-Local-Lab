![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 11. del: Klicanje orodij z lokalnimi modeli

> **Cilj:** Omogočite lokalnemu modelu klicanje zunanjih funkcij (orodij) da lahko pridobiva podatke v realnem času, izvaja izračune ali komunicira z API-ji — vse to zasebno v vaši napravi.

## Kaj je klicanje orodij?

Klicanje orodij (znano tudi kot **klicanje funkcij**) omogoča jezikovnemu modelu, da zahteva izvedbo funkcij, ki jih določite. Namesto da ugiba odgovor, model prepozna, kdaj bi mu orodje koristilo, in vrne strukturirano zahtevo, ki jo izvede vaša koda. Aplikacija zažene funkcijo, pošlje rezultat nazaj, model pa te informacije upošteva v končnem odgovoru.

![Potek klicanja orodij](../../../images/tool-calling-flow.svg)

Ta vzorec je bistven za izdelavo agentov, ki lahko:

- **Pridobivajo aktualne podatke** (vreme, cene delnic, poizvedbe v podatkovnih zbirkah)
- **Izvajajo natančne izračune** (matematika, pretvarjanje enot)
- **Izvajajo dejanja** (pošiljajo e-pošto, ustvarjajo zahtevke, posodabljajo zapise)
- **Dostopajo do zasebnih sistemov** (notranji API-ji, datotečni sistemi)

---

## Kako deluje klicanje orodij

Potek klicanja orodij ima štiri faze:

| Faza | Kaj se zgodi |
|-------|-------------|
| **1. Določite orodja** | Razpoložljive funkcije opišete z uporabo JSON Schema — ime, opis in parametri |
| **2. Model se odloči** | Model prejme vaše sporočilo in definicije orodij. Če bi mu orodje koristilo, vrne `tool_calls` odziv namesto besedilnega odgovora |
| **3. Izvedite lokalno** | Vaša koda razčleni klic orodja, zažene funkcijo in zbere rezultat |
| **4. Končni odgovor** | Rezultat orodja pošljete nazaj modelu, ki oblikuje končni odgovor |

> **Ključna točka:** Model nikoli ne izvede kode. Samo *zahteva* klic orodja. Vaša aplikacija se odloči, ali bo zahtevo upoštevala — tako ohranite popoln nadzor.

---

## Kateri modeli podpirajo klicanje orodij?

Vsi modeli ne podpirajo klicanja orodij. Katalog vključuje modele, kot sta `qwen2.5-0.5b`, `qwen3-0.6b` in `phi-4-mini` ki oglašujeta to zmožnost. Razpoložljivost, zmožnosti in velikosti prenosov se lahko razlikujejo glede na različico in se spreminjajo ob posodobitvah kataloga.

Preverite model, ki ga nameravate uporabiti:

```bash
foundry model info qwen2.5-0.5b -o json
```

Poiščite `supportsToolCalling` in pred zagonom primera preverite izbrano različico. V tej laboratorijski vaji uporabljamo `qwen2.5-0.5b`; tudi podprt model lahko sproži nepričakovan klic orodja ali pa se odloči, da ga ne bo uporabil.

---

## Cilji učenja

Ob koncu te vaje boste znali:

- Razložiti vzorec klicanja orodij in njegov pomen za agente umetne inteligence
- Določiti sheme orodij v obliki za klicanje funkcij OpenAI
- Upravljati večkrožni potek pogovora s klicanjem orodij
- Lokalno izvesti klice orodij in vrniti rezultate modelu
- Izbrati ustrezen model za primere uporabe klicanja orodij

---

## Predpogoji

| Zahteva | Podrobnosti |
|-------------|---------|
| **CLI Foundry Local** | Nameščen in v vašem `PATH` ([1. del](part1-getting-started.md)) |
| **SDK Foundry Local** | Python, JavaScript ali C# nameščen SDK ([2. del](part2-foundry-local-sdk.md)) |
| **Model za klicanje orodij** | qwen2.5-0.5b (bo samodejno prenesen) |

---

## Vaje

### Vaja 1 — Razumevanje poteka klicanja orodij

Preden napišete kodo, preučite ta diagram zaporedja:

![Diagram zaporedja klicanja orodij](../../../images/tool-calling-sequence.svg)

**Ključna opažanja:**

1. Orodja vnaprej določite kot objekte JSON Schema
2. Odgovor modela vsebuje `tool_calls` namesto običajne vsebine
3. Vsak klic orodja ima enoličen `id` na katerega se morate sklicevati pri vračanju rezultatov
4. Model vidi vsa prejšnja sporočila *ter* rezultate orodij pri ustvarjanju končnega odgovora
5. V enem odgovoru se lahko pojavi več klicev orodij

> **Razprava:** Zakaj model vrne klice orodij, namesto da bi funkcije izvedel neposredno? Katere varnostne prednosti to prinaša?

---

### Vaja 2 — Določanje shem orodij

Orodja so določena v standardni obliki za klicanje funkcij OpenAI. Vsako orodje potrebuje:

- **`type`**: Vedno `"function"`
- **`function.name`**: Opisno ime funkcije (npr. `get_weather`)
- **`function.description`**: Jasen opis — model ga uporabi pri odločitvi, kdaj naj pokliče orodje
- **`function.parameters`**: Objekt JSON Schema, ki opisuje pričakovane argumente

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

> **Dobre prakse za opise orodij:**
> - Bodite natančni: »Pridobi trenutno vreme za določeno mesto« je bolje kot »Pridobi vreme«
> - Jasno opišite parametre: model na podlagi teh opisov izbere ustrezne vrednosti
> - Označite obvezne in neobvezne parametre — to modelu pomaga pri odločitvi, kaj naj vpraša

---

### Vaja 3 — Zagon primerov klicanja orodij

Vsak jezikovni primer določa dve orodji (`get_weather` in `get_population`), pošlje vprašanje, ki lahko sproži uporabo orodja, lokalno izvede vsa zahtevana orodja in pošlje rezultat nazaj za končni odgovor.

Vzorčna orodja vrnejo **simulirane podatke**: vreme je določeno v kodi, vrednosti prebivalstva pa prihajajo iz majhne iskalne tabele. Primeri se ne povežejo z vremensko storitvijo in ne pridobivajo aktualnih informacij. Model se lahko tudi odloči, da orodja ne bo uporabil, vrne prazen odgovor ali poda netočen končni odgovor, zato njegov odgovor primerjajte s prikazanim rezultatom orodja. Zahteva za funkcijo, izpisana kot običajno besedilo, ni strukturiran klic orodja in je primeri ne izvedejo.

<details>
<summary><strong>🐍 Python</strong></summary>

**Predpogoji:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Zagon:**
```bash
python foundry-local-tool-calling.py
```

> **Odpravljanje težav:** V sistemu Windows, če preusmerjeni izhod sproži napako `UnicodeEncodeError`, zaženite `$env:PYTHONIOENCODING = "utf-8"` v PowerShellu, preden zaženete primer.

**Pričakovani izhod:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Razlaga kode** (`python/foundry-local-tool-calling.py`):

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

**Predpogoji:**
```bash
cd javascript
npm install
```

**Zagon:**
```bash
node foundry-local-tool-calling.mjs
```

**Pričakovani izhod:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Razlaga kode** (`javascript/foundry-local-tool-calling.mjs`):

SDK Foundry Local naloži model in zažene lokalno storitev. Primer posreduje `model.id` kot `modelId` pomožni funkciji, ki uporabi SDK OpenAI za pošiljanje sporočil in definicij orodij:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Preostanek primera preveri `assistantMessage.tool_calls`, zažene vsako zahtevano lokalno funkcijo in pošlje rezultate nazaj modelu. Izhod se razlikuje glede na model in zagon; končni odgovor preverite glede na rezultat orodja.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Predpogoji:**
```bash
cd csharp
dotnet restore
```

**Zagon:**
```bash
dotnet run toolcall
```

**Pričakovani izhod:**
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

**Razlaga kode** (`csharp/ToolCalling.cs`):

C# uporablja pomožno funkcijo `ChatTool.CreateFunctionTool` za določanje orodij:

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

### Vaja 4 — Potek pogovora s klicanjem orodij

Razumevanje strukture sporočil je ključnega pomena. Tukaj je celoten potek, ki prikazuje polje `messages` na vsaki stopnji:

**1. stopnja — Začetna zahteva:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**2. stopnja — Model odgovori s tool_calls (ne z vsebino):**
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

**3. stopnja — Dodate sporočilo pomočnika IN rezultat orodja:**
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

**4. stopnja — Model na podlagi rezultata orodja oblikuje končni odgovor.**

> **Pomembno:** Vrednost `tool_call_id` v sporočilu orodja se mora ujemati z vrednostjo `id` iz klica orodja. Tako model poveže rezultate z zahtevami.

---

### Vaja 5 — Več klicev orodij

Model lahko v enem odgovoru zahteva več klicev orodij. Poskusite spremeniti uporabniško sporočilo tako, da sproži več klicev:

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

Model lahko vrne dva `tool_calls` — enega za `get_weather` in enega za `get_population`. Primer obravnava več klicev tako, da jih obdela v zanki, vendar se model lahko odloči za manj klicev ali odgovori neposredno.

> **Poskusite:** Spremenite uporabniško sporočilo in znova zaženite primer. Ali model pokliče obe orodji?

---

### Vaja 6 — Dodajte svoje orodje

Razširite enega od primerov z novim orodjem. Dodajte na primer orodje za `get_time` orodje:

1. Določite shemo orodja:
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

2. Dodajte logiko za izvedbo:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Dodajte orodje v polje `tools` in preizkusite z vprašanjem: »Koliko je ura v Tokiu?«

> **Izziv:** Dodajte orodje za izračun, na primer orodje `convert_temperature` za pretvarjanje med Celzijevo in Fahrenheitovo lestvico. Preizkusite ga z vprašanjem: »Pretvori 100 °F v Celzijeve stopinje.«

---

### Vaja 7 — Primerjava lokalnih odjemalcev za klicanje orodij

Primeri za Python in JavaScript uporabljajo SDK OpenAI z lokalno končno točko REST v Foundry Local. SDK Foundry Local ponuja tudi izvorni API za seje, ki ne zahteva odjemalca HTTP.

Primerjajte zanko za zahteve in rezultate orodij v vzorcu z zgledom za JavaScript v razdelku [Uporaba klicanja orodij s Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). V obeh pristopih vaša aplikacija obdela zahtevano funkcijo in vrne njen rezultat modelu.

---

### Vaja 8 — Razumevanje tool_choice

Parameter `tool_choice` določa, kako naj model uporablja orodja:

| Vrednost | Delovanje |
|-------|-----------|
| `"auto"` | Model se odloči, ali bo poklical orodje (privzeto) |
| `"none"` | Model ne bo poklical nobenega orodja, tudi če so na voljo |
| `"required"` | Zahtevaj vsaj en klic orodja (po najboljših močeh) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Zahtevaj klic imenovanega orodja (po najboljših močeh) |

Preizkusite vsako možnost v primeru za Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Opomba:** Podpora se razlikuje glede na model. Možnosti `"required"` in imenovane funkcije se izvajata po najboljših močeh, zato pred obdelavo vedno preverite, ali odgovor vsebuje klice orodij.

---

## Pogoste težave

| Težava | Rešitev |
|---------|----------|
| Model nikoli ne pokliče orodij | Preverite, ali model podpira klicanje orodij, in poskusite poziv, ki zahteva eno od določenih orodij. |
| `tool_call_id` neujemanje | Vedno uporabite vrednost `id` iz odgovora s klicem orodja, ne pa vnaprej določene vrednosti |
| Model vrne nepravilno oblikovan JSON v `arguments` | Manjši modeli občasno ustvarijo neveljaven JSON. Zaščitite `JSON.parse()` v bloku try//catch |
| Model pokliče neobstoječe orodje | V funkcijo `execute_tool` dodajte privzeti obravnavalnik |
| Neskončna zanka klicanja orodij | Nastavite največje število krogov (npr. 5) da preprečite neskončno izvajanje |

---

## Ključne ugotovitve

1. **Klicanje orodij** omogoča modelom, da zahtevajo izvedbo funkcij, namesto da bi ugibali odgovore
2. Model **nikoli ne izvede kode**; vaša aplikacija se odloči, kaj se bo izvedlo
3. Orodja so določena kot objekti **JSON Schema** v skladu z obliko za klicanje funkcij OpenAI
4. Pogovor sledi **večkrožnemu vzorcu**: uporabnik, nato pomočnik (tool_calls), nato orodje (rezultati), nato končni odgovor (pomočnika)
5. Vedno preverite, ali izbrani **model in različica podpirata klicanje orodij**.
6. Za pošiljanje zahtev za klicanje orodij uporabite lokalno končno točko, združljivo z OpenAI, ali izvorni API za seje v SDK-ju

---

Nadaljujte na [12. del: Izdelava spletnega uporabniškega vmesnika za Zava Creative Writer](part12-zava-ui.md) in dodajte spletnemu večagentskemu cevovodu uporabniški vmesnik z neposrednim pretakanjem.

---

[← 10. del: Modeli po meri](part10-custom-models.md) | [12. del: Uporabniški vmesnik Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->