![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 5 dalis. AI agentų kūrimas naudojant Agent Framework

> **Tikslas:** Sukurti agentą su instrukcijomis ir apibrėžtu vaidmeniu, veikiantį naudojant vietinį Foundry Local modelį.

## Kas yra AI agentas?

3 dalyje modeliui pateikėte raginimą. Agentas prie modelio prideda instrukcijas ir būdą vykdyti užduotis: pavyzdžiui, galite paprašyti jo veikti kaip paslaugiam kodo peržiūrėtojui. Kai kurie agentai taip pat gali naudoti įrankius arba išsaugoti pokalbio istoriją, tačiau šias galimybes reikia sukonfigūruoti; vien žodis „agentas“ jų negarantuoja.

Šiame laboratoriniame darbe paleisite agentą, pakeisite jo vaidmenį ir išbandysite, kaip perkelti kontekstą iš vieno ėjimo į kitą. Atsakymą vis tiek generuoja modelis, todėl svarbius rezultatus patikrinkite.

![ChatAgent šablonas](../../../translated_images/lt/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) teikia agentų abstrakcijas, skirtas skirtingiems modelių teikėjams. Python naudoja savo Foundry Local integraciją. C# apgaubia bendrą su OpenAI suderinamą pokalbių klientą, nukreiptą į vietinę paslaugą; sistemos [Foundry Local integracijos vadove](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) šiuo metu nenurodytas savasis .NET teikėjas. JavaScript pavyzdyje vietoj to įgyvendinamas nedidelis **rankomis parašytas** `ChatAgent` aplink OpenAI klientą; tai nėra Agent Framework integracija.

| Sąvoka | Šiame seminare |
|---------|------------------|
| Klientas | Sujungia agentą su vietiniu modeliu. |
| Instrukcijos | Apibūdina vaidmenį ir pageidaujamą elgesį. |
| Vykdymas | Išsiunčia užduotį ir gauna atsakymą. |
| Sesija arba istorija | Perduoda ankstesnius ėjimus, kai aiškiai naudojama pakartotinai. |

---

## Pratimai

### 1 pratimas – susipažinkite su agento šablonu

Agentas sujungia modelio klientą su instrukcijomis ir iškvietimu. Instrukcijos skiriasi nuo naudotojo pranešimo: jos apibūdina nuolatinį agento vaidmenį, o naudotojo pranešime pateikiama šio vykdymo užduotis.

Apsvarstykite kodo peržiūrėtojo pavyzdį. Jo instrukcijose gali būti prašoma pateikti konstruktyvių pastabų, o naudotojo pranešime pateikiamas peržiūrėtinas kodas. Kaip galėtų pasikeisti atsakymas, jei instrukcijose vietoj to būtų prašoma trumpos santraukos?

### 2 pratimas – paleiskite vieno agento pavyzdį

Pasirinkite vieną kalbą. Pirmą kartą paleidus gali būti atsisiunčiamas modelis ir vykdymo teikėjai, todėl skirkite tam laiko ir vietos diske. Pavyzdžiuose naudojami skirtingi slapyvardžiai: Python naudoja `phi-4-mini`; JavaScript ir C# naudoja `phi-3.5-mini`. Jei slapyvardžio nėra, pasirinkite suderinamą pokalbių modelį iš `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Naudokite Python 3.11–3.14. Iš saugyklos šakninio katalogo paruoškite seminaro aplinką:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

„macOS“ arba „Linux“ sistemoje:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Perskaitykite [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Jis importuoja `Agent` iš `agent_framework` ir `FoundryLocalClient` iš `agent_framework.foundry`, sukuria `FoundryLocalClient(model=alias)`ir perduoda jį `Agent(client=client, ...)`. Jis išveda `result.text`, tada naudoja `agent.run(..., stream=True)` srautiniam atsakymui gauti. Klientas paruošia modelį ir vietinę HTTP paslaugą; pavyzdys išjungimo metu uždaro klientą ir tvarkytuvę. Žr. [oficialų Foundry Local integracijos vadovą](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Naudokite Node.js 22 arba naujesnę versiją. Perskaitykite [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` grąžina tvarkytuvę, kuri paleidžia žiniatinklio paslaugą. Pavyzdys įkelia modelį ir sukuria OpenAI klientą, naudodamas aptiktą URL ir `/v1`. Jo paties `ChatAgent` išsiunčia instrukcijas, išsaugotą istoriją ir naudotojo pranešimą; kiekvieną ėjimą išsaugo atmintyje esančiame masyve.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Perskaitykite [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Pavyzdys paruošia vykdymo teikėjus ir modelį, paleidžia vietinę paslaugą ir sukuria OpenAI `ChatClient` klientą, nukreiptą į aptiktą URL. `AsAIAgent()` apgaubia tą klientą kaip Agent Framework `AIAgent`. `RunAsync()` pateikia atsakymą; `RunStreamingAsync()` pateikia atnaujinimus. Projektas skirtas .NET 10 ir nurodo `Microsoft.Agents.AI.OpenAI` 1.28.0. Naujesnėms versijoms peržiūrėkite [Agent Framework leidimo pastabas](https://github.com/microsoft/agent-framework/releases) ir [oficialią OpenAI integraciją](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Tikėtinas rezultatas:** Python ir C# išveda visą anekdotą ir srautiniu būdu pateikiamą atsakymą. JavaScript pavyzdys išveda vieną visą atsakymą. Formuluotė skiriasi priklausomai nuo modelio ir vykdymo.

> **Trikčių šalinimas:** Jei modelis nerandamas arba neįkeliamas, patikrinkite 1–2 dalyse nurodytus galimus slapyvardžius ir aparatinę įrangą. Pasirinkto projekto manifeste patikrinkite priklausomybių versijas ir nemaišykite pavyzdžių iš senesnių SDK.

### 3 pratimas – pakeiskite asmenybę

Instrukcijos padeda formuoti agento atsakymą. Išbandykite vieną iš šių vaidmenų, pakeisdami `instructions` tekstą pasirinktame pavyzdyje:

| Asmenybė | Instrukcijų pavyzdys |
|---------|----------------------|
| Kodo peržiūrėtojas | „Pateikite konstruktyvių pastabų apie skaitomumą ir teisingumą.“ |
| Kelionių vadovas | „Pasiūlykite lankytojui veiklų ir trumpai paaiškinkite kiekvieną pasirinkimą.“ |
| Sokratiškasis mokytojas | „Padėkite besimokančiajam klausimais, o ne iškart pateikdami atsakymą.“ |
| Techninis rašytojas | „Aiškiai paaiškinkite technines idėjas ir pateikite trumpą pavyzdį.“ |

1. Pakeiskite naudotojo raginimą, kad jis atitiktų vaidmenį.
2. Dar kartą paleiskite pavyzdį ir palyginkite atsakymą su pradiniu.
3. Patikslinkite instrukcijas ir pabandykite dar kartą.

**Tikėtinas rezultatas:** Atsakyme turėtų atsispindėti naujas vaidmuo, nors instrukcija negarantuoja, kad išvestis bus teisinga ar jos bus laikomasi.

### 4 pratimas – išsaugokite kontekstą tarp ėjimų

Agentui pateiktos instrukcijos savaime nereiškia, kad nepriklausomi iškvietimai dalysis pokalbio kontekstu. A **sesija** išsaugo pokalbio kontekstą; naudokite ją pakartotinai abiem iškvietimams. Šio seminaro Python ir C# vieno agento pavyzdžiai neperduoda bendros sesijos, todėl jų dviejų iškvietimų nereikėtų pateikti kaip atminties demonstracijos. Šiam pratimui prieš pakeisdami iškvietimus pakeiskite agento instrukcijas į „Esate paslaugus asistentas“.

Python pavyzdyje sukūrę `agent`, pakeiskite demonstravimo blokus, skirtus ne srautiniam ir srautiniam atsakymui, esančius `try` į:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# pavyzdyje sukūrę `joker`, pakeiskite kodą nuo `var prompt` iki srautinės išvesties:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Tai papildymai esamų pavyzdinių metodų viduje, o ne atskiri failai. JavaScript vieno agento pavyzdyje jau išsaugoma `this.history`. Pakeiskite esamą `agent.run()` iškvietimą ir spausdinimo sakinį prieš valymą į:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Abu iškvietimai naudoja tą patį agento egzempliorių. Jo istorija saugoma tik atmintyje ir prarandama procesui pasibaigus.

**Tikėtinas rezultatas:** Antrame atsakyme gali būti panaudotas pirmo ėjimo vardas. Jei taip nenutinka, patikrinkite pranešimus arba sesiją ir bandykite dar kartą; generuojami atsakymai nėra deterministiniai. Žr. [Agent Framework pokalbius ir atmintį](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### 5 pratimas – paprašykite struktūruotos išvesties

Paprašykite agento grąžinti JSON objektą su laukais `sentiment` ir `summary` , skirtą trumpam sakiniui. Toliau pateiktas Python pratimas tęsiamas pagal esamą vieno agento pavyzdį: prie importų pridėkite `import json` , pakeiskite agento instrukcijas į `Return only JSON with string fields sentiment and summary.`, o demonstracinius iškvietimus viduje `try` pakeiskite į:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

JavaScript arba C#, taip pat pakeiskite instrukcijas ir naudokite pavyzdžio grąžinamą tekstą su `JSON.parse` arba `System.Text.Json.JsonDocument.Parse`, atitinkamai. Apdorokite analizės klaidas ir prieš naudodami patikrinkite, ar abu laukai yra ir juose pateiktos eilutės. Paleiskite pavyzdį kelis kartus ir, jei tikrinimas nepavyksta, palyginkite neapdorotus atsakymus.

**Tikėtinas rezultatas:** Galite gauti naudingą JSON objektą, tačiau vien instrukcijos neužtikrina schemos laikymosi ar galiojančio atsakymo. Niekada nelaikykite modelio paties nurodyto užtikrintumo kalibruota tikimybe. Apie palaikomas struktūruotos išvesties parinktis žr. [Agent Framework struktūruotos išvesties vadovą](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Svarbiausios išvados

| Sąvoka | Ką sužinojote |
|---------|-----------------|
| Vaidmuo | Instrukcijos nurodo elgesį, bet jo negarantuoja. |
| Sistema ir pasirinktinis kodas | Python ir C# naudoja Agent Framework; JavaScript įgyvendina savo apvalkalą. |
| Pokalbis | Pakartotinai naudokite sesiją arba aiškiai išsaugokite istoriją, kad išlaikytumėte kontekstą. |
| Struktūruota išvestis | Analizuokite ir tikrinkite modelio išvestį, net kai prašoma JSON. |
| Vietinis vykdymas | Foundry Local paleidžia modelį įrenginyje; pradiniam atsisiuntimui reikia interneto ryšio. |

## Tolesni veiksmai

Tęskite [6 dalis. Kelių agentų darbo eigos](part6-multi-agent-workflows.md) ir sujunkite specializuotus agentus į konvejerį.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->