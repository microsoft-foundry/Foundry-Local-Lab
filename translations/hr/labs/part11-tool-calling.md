![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 11. dio: Pozivanje alata s lokalnim modelima

> **Cilj:** Omogućite lokalnom modelu da poziva vanjske funkcije (alate) kako bi mogao dohvaćati podatke u stvarnom vremenu, izvoditi izračune ili komunicirati s API-jima — sve uz privatno izvođenje na vašem uređaju.

## Što je pozivanje alata?

Pozivanje alata (poznato i kao **pozivanje funkcija**) omogućuje jezičnom modelu da zatraži izvršavanje funkcija koje definirate. Umjesto da nagađa odgovor, model prepoznaje kada bi mu alat mogao pomoći i vraća strukturirani zahtjev koji vaš kod treba izvršiti. Vaša aplikacija pokreće funkciju, šalje rezultat natrag, a model uključuje te informacije u svoj konačni odgovor.

![Tijek pozivanja alata](../../../images/tool-calling-flow.svg)

Ovaj je obrazac ključan za izradu agenata koji mogu:

- **Dohvaćati podatke uživo** (vrijeme, cijene dionica, upiti u bazu podataka)
- **Izvoditi precizne izračune** (matematika, pretvorbe mjernih jedinica)
- **Poduzimati radnje** (slati e-poštu, stvarati zahtjeve, ažurirati zapise)
- **Pristupati privatnim sustavima** (interni API-ji, datotečni sustavi)

---

## Kako funkcionira pozivanje alata

Tijek pozivanja alata sastoji se od četiri faze:

| Faza | Što se događa |
|-------|-------------|
| **1. Definiranje alata** | Dostupne funkcije opisujete pomoću JSON Schema — nazivom, opisom i parametrima |
| **2. Model odlučuje** | Model prima vašu poruku i definicije alata. Ako bi mu alat mogao pomoći, vraća `tool_calls` odgovor umjesto tekstualnog odgovora |
| **3. Lokalno izvršavanje** | Vaš kod obrađuje poziv alata, pokreće funkciju i prikuplja rezultat |
| **4. Konačni odgovor** | Šaljete rezultat alata natrag modelu, koji zatim sastavlja konačni odgovor |

> **Važno:** Model nikada ne izvršava kod. On samo *traži* pozivanje alata. Vaša aplikacija odlučuje hoće li ispuniti taj zahtjev — tako zadržavate potpunu kontrolu.

---

## Koji modeli podržavaju pozivanje alata?

Ne podržavaju svi modeli pozivanje alata. Katalog obuhvaća modele poput `qwen2.5-0.5b`, `qwen3-0.6b` i `phi-4-mini` koji navode ovu mogućnost. Dostupnost, mogućnosti i veličine preuzimanja mogu se razlikovati ovisno o varijanti i mijenjati ažuriranjem kataloga.

Provjerite model koji namjeravate upotrijebiti:

```bash
foundry model info qwen2.5-0.5b -o json
```

Potražite `supportsToolCalling` i pregledajte odabranu varijantu prije pokretanja primjera. U ovoj se vježbi koristi `qwen2.5-0.5b`; podržani model ipak može neočekivano pozvati alat ili odlučiti da ga neće pozvati.

---

## Ciljevi učenja

Do kraja ove vježbe moći ćete:

- Objasniti obrazac pozivanja alata i zašto je važan za AI agente
- Definirati sheme alata u formatu OpenAI function-calling
- Obraditi višekružni tijek razgovora s pozivanjem alata
- Lokalno izvršavati pozive alata i vraćati rezultate modelu
- Odabrati pravi model za scenarije pozivanja alata

---

## Preduvjeti

| Zahtjev | Pojedinosti |
|-------------|---------|
| **Foundry Local CLI** | Instaliran i na vašem `PATH` ([1. dio](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript ili C# instaliran SDK ([2. dio](part2-foundry-local-sdk.md)) |
| **Model za pozivanje alata** | qwen2.5-0.5b (automatski će se preuzeti) |

---

## Vježbe

### Vježba 1 — Razumijevanje tijeka pozivanja alata

Prije pisanja koda proučite ovaj dijagram slijeda:

![Dijagram slijeda pozivanja alata](../../../images/tool-calling-sequence.svg)

**Ključna zapažanja:**

1. Unaprijed definirate alate kao objekte JSON Schema
2. Odgovor modela sadrži `tool_calls` umjesto uobičajenog sadržaja
3. Svaki poziv alata ima jedinstveni `id` koji morate navesti pri vraćanju rezultata
4. Model vidi sve prethodne poruke *kao i* rezultate alata prilikom generiranja konačnog odgovora
5. U jednom odgovoru može biti više poziva alata

> **Rasprava:** Zašto model vraća pozive alata umjesto da izravno izvršava funkcije? Koje sigurnosne prednosti to pruža?

---

### Vježba 2 — Definiranje shema alata

Alati se definiraju u standardnom formatu OpenAI function-calling. Svaki alat treba imati:

- **`type`**: Uvijek `"function"`
- **`function.name`**: Opisni naziv funkcije (npr. `get_weather`)
- **`function.description`**: Jasan opis — model ga upotrebljava da bi odlučio kada pozvati alat
- **`function.parameters`**: Objekt JSON Schema koji opisuje očekivane argumente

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

> **Najbolji postupci za opise alata:**
> - Budite konkretni: „Dohvati trenutačno vrijeme u određenom gradu” bolje je od „Dohvati vrijeme”
> - Jasno opišite parametre: model čita te opise kako bi odabrao odgovarajuće vrijednosti
> - Označite obvezne i neobvezne parametre — to modelu pomaže odlučiti što treba pitati

---

### Vježba 3 — Pokretanje primjera pozivanja alata

Svaki jezični primjer definira dva alata (`get_weather` i `get_population`), šalje pitanje koje može potaknuti upotrebu alata, lokalno izvršava svaki zatraženi alat i šalje rezultat natrag za konačni odgovor.

Primjeri alata vraćaju **simulirane podatke**: vrijeme je zadano u kodu, a vrijednosti broja stanovnika dolaze iz male tablice za pretraživanje. Ne povezuju se s meteorološkom uslugom niti dohvaćaju podatke uživo. Model može i odbiti upotrijebiti alat, vratiti prazan odgovor ili dati netočan konačni odgovor, stoga usporedite njegov odgovor s prikazanim rezultatom alata. Zahtjev za funkciju ispisan kao običan tekst nije strukturirani poziv alata i primjeri ga ne izvršavaju.

<details>
<summary><strong>🐍 Python</strong></summary>

**Preduvjeti:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Pokretanje:**
```bash
python foundry-local-tool-calling.py
```

> **Otklanjanje poteškoća:** U sustavu Windows, ako preusmjereni izlaz uzrokuje pogrešku `UnicodeEncodeError`, pokrenite `$env:PYTHONIOENCODING = "utf-8"` u PowerShellu prije pokretanja primjera.

**Očekivani izlaz:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Objašnjenje koda** (`python/foundry-local-tool-calling.py`):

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

**Preduvjeti:**
```bash
cd javascript
npm install
```

**Pokretanje:**
```bash
node foundry-local-tool-calling.mjs
```

**Očekivani izlaz:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Objašnjenje koda** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK učitava model i pokreće lokalnu uslugu. Primjer prosljeđuje `model.id` kao `modelId` pomoćnoj funkciji koja upotrebljava OpenAI SDK za slanje poruka i definicija alata:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Ostatak primjera provjerava `assistantMessage.tool_calls`, pokreće svaku zatraženu lokalnu funkciju i šalje rezultate natrag modelu. Izlaz se razlikuje ovisno o modelu i pokretanju; provjerite konačni odgovor u odnosu na rezultat alata.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Preduvjeti:**
```bash
cd csharp
dotnet restore
```

**Pokretanje:**
```bash
dotnet run toolcall
```

**Očekivani izlaz:**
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

**Objašnjenje koda** (`csharp/ToolCalling.cs`):

C# upotrebljava pomoćnu funkciju `ChatTool.CreateFunctionTool` za definiranje alata:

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

### Vježba 4 — Tijek razgovora s pozivanjem alata

Razumijevanje strukture poruka ključno je. Evo cjelovitog tijeka koji prikazuje polje `messages` u svakoj fazi:

**1. faza — Početni zahtjev:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**2. faza — Model odgovara s tool_calls (a ne sadržajem):**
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

**3. faza — Dodajete poruku asistenta I rezultat alata:**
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

**4. faza — Model sastavlja konačni odgovor koristeći rezultat alata.**

> **Važno:** Vrijednost `tool_call_id` u poruci alata mora odgovarati vrijednosti `id` iz poziva alata. Tako model povezuje rezultate sa zahtjevima.

---

### Vježba 5 — Više poziva alata

Model može zatražiti nekoliko poziva alata u jednom odgovoru. Pokušajte promijeniti korisničku poruku tako da potaknete više poziva:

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

Model može vratiti dva `tool_calls` — jedan za `get_weather` i jedan za `get_population`. Primjer obrađuje više poziva tako što ih prolazi petljom, ali model može odabrati manji broj poziva ili odgovoriti izravno.

> **Isprobajte:** Izmijenite korisničku poruku i ponovno pokrenite primjer. Poziva li model oba alata?

---

### Vježba 6 — Dodavanje vlastitog alata

Proširite jedan od primjera novim alatom. Primjerice, dodajte alat za `get_time` :

1. Definirajte shemu alata:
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

2. Dodajte logiku izvršavanja:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Dodajte alat u polje `tools` i isprobajte s pitanjem: „Koliko je sati u Tokiju?”

> **Izazov:** Dodajte alat za izračun, primjerice alat `convert_temperature` koji pretvara stupnjeve Celzija u Fahrenheite i obratno. Isprobajte ga s pitanjem: „Pretvori 100 °F u Celzijeve stupnjeve.”

---

### Vježba 7 — Usporedba lokalnih klijenata za pozivanje alata

Primjeri za Python i JavaScript upotrebljavaju OpenAI SDK s lokalnom REST krajnjom točkom servisa Foundry Local. Foundry Local SDK nudi i izvorni API za sesije za koji nije potreban HTTP klijent.

Usporedite petlju zahtjeva i rezultata alata u primjeru s primjerom za JavaScript u odjeljku [Upotreba pozivanja alata s Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). U oba pristupa vaša aplikacija obrađuje zatraženu funkciju i vraća njezin rezultat modelu.

---

### Vježba 8 — Razumijevanje tool_choice

Parametar `tool_choice` određuje kako model treba upotrebljavati alate:

| Vrijednost | Ponašanje |
|-------|-----------|
| `"auto"` | Model odlučuje hoće li pozvati alat (zadano) |
| `"none"` | Model neće pozvati nijedan alat, čak ni ako su navedeni |
| `"required"` | Zatraži barem jedan poziv alata (najbolji mogući pokušaj) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Zatraži navedeni alat (najbolji mogući pokušaj) |

Isprobajte svaku mogućnost u primjeru za Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Napomena:** Podrška se razlikuje ovisno o modelu. Mogućnosti `"required"` i odabira funkcije prema nazivu nisu zajamčene, stoga uvijek provjerite sadrži li odgovor pozive alata prije nego što ih obradite.

---

## Česti problemi

| Problem | Rješenje |
|---------|----------|
| Model nikad ne poziva alate | Provjerite podržava li model pozivanje alata i pokušajte s upitom koji zahtijeva jedan od definiranih alata. |
| `tool_call_id` nepodudaranje | Uvijek upotrijebite `id` iz odgovora na poziv alata, a ne unaprijed zadanu vrijednost |
| Model vraća neispravan JSON u `arguments` | Manji modeli ponekad generiraju nevaljan JSON. Omotajte `JSON.parse()` u blok try/catch |
| Model poziva alat koji ne postoji | Dodajte zadani rukovatelj u svoju funkciju `execute_tool` function |
| Beskonačna petlja pozivanja alata | Postavite najveći broj krugova (npr. 5) kako biste spriječili nekontrolirane petlje |

---

## Ključne napomene

1. **Pozivanje alata** omogućuje modelima da zatraže izvršavanje funkcije umjesto da nagađaju odgovore
2. Model **nikad ne izvršava kod**; vaša aplikacija odlučuje što će se pokrenuti
3. Alati se definiraju kao objekti **JSON Schema** u skladu s formatom OpenAI function-calling
4. Razgovor slijedi obrazac **s više krugova**: korisnik, zatim asistent (tool_calls), pa alat (rezultati), a zatim asistentov (konačni odgovor)
5. Uvijek provjerite podržavaju li odabrani **model i varijanta pozivanje alata**.
6. Za slanje zahtjeva za pozivanje alata upotrijebite lokalnu krajnju točku kompatibilnu s OpenAI-jem ili izvorni API za sesije u SDK-u

---

Nastavite na [12. dio: Izrada web-sučelja za Zava Creative Writer](part12-zava-ui.md) kako biste višestrukom agentskom tijeku dodali sučelje u pregledniku s prijenosom podataka u stvarnom vremenu.

---

[← 10. dio: Prilagođeni modeli](part10-custom-models.md) | [12. dio: Sučelje Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->