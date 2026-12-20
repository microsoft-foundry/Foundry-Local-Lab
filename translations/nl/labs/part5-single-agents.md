![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 5: AI-agenten bouwen met het Agent Framework

> **Doel:** Bouw een agent met instructies en een gedefinieerde rol, aangedreven door een lokaal Foundry Local-model.

## Wat is een AI-agent?

In deel 3 stuurde je een prompt naar een model. Een agent voegt instructies en een manier om taken rond dat model uit te voeren toe: je kunt het bijvoorbeeld vragen om op te treden als een behulpzame codebeoordelaar. Sommige agents kunnen ook tools gebruiken of de gespreksgeschiedenis bijhouden, maar die mogelijkheden moeten worden geconfigureerd; het woord ‘agent’ garandeert ze niet.

In deze lab voer je een agent uit, wijzig je zijn rol en ontdek je hoe je context tussen beurten kunt meenemen. Het model genereert nog steeds het antwoord, dus controleer belangrijke resultaten.

![ChatAgent-patroon](../../../translated_images/nl/part5-agent-pattern.36289d1421169525.webp)

## Het Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) biedt abstracties voor agents voor verschillende modelproviders. Python gebruikt de Foundry Local-integratie. C# verpakt een generieke OpenAI-compatibele chatclient die naar de lokale service verwijst; in de [integratiehandleiding voor Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) wordt momenteel geen native .NET-provider vermeld. Het JavaScript-voorbeeld implementeert in plaats daarvan een kleine, **handgeschreven** `ChatAgent` rond de OpenAI-client; dit is geen integratie met het Agent Framework.

| Concept | In deze workshop |
|---------|------------------|
| Client | Verbindt de agent met een lokaal model. |
| Instructies | Beschrijven de rol en het gewenste gedrag. |
| Uitvoeren | Verstuurt een taak en ontvangt een antwoord. |
| Sessie of geschiedenis | Neemt eerdere beurten mee wanneer deze expliciet opnieuw wordt gebruikt. |

---

## Oefeningen

### Oefening 1 - Het agentpatroon begrijpen

Een agent combineert een modelclient met instructies en een aanroep. Instructies verschillen van het gebruikersbericht: ze beschrijven de doorlopende rol van de agent, terwijl het gebruikersbericht hem een taak voor deze uitvoering geeft.

Denk aan een codebeoordelaar. De instructies kunnen om constructieve feedback vragen; het bericht van een gebruiker bevat de te beoordelen code. Hoe zou het antwoord veranderen als de instructies in plaats daarvan om een korte samenvatting vroegen?

### Oefening 2 - Het voorbeeld met één agent uitvoeren

Kies één programmeertaal. Bij de eerste uitvoering worden mogelijk een model en uitvoeringsproviders gedownload, dus houd rekening met de benodigde tijd en schijfruimte. De voorbeelden gebruiken verschillende aliassen: Python gebruikt `phi-4-mini`; JavaScript en C# gebruiken `phi-3.5-mini`. Als een alias niet beschikbaar is, kies dan een compatibel chatmodel uit `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Gebruik Python 3.11–3.14. Stel vanuit de hoofdmap van de repository de workshopomgeving in:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Op macOS of Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Lees [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Het importeert `Agent` from `agent_framework` en `FoundryLocalClient` from `agent_framework.foundry`, maakt `FoundryLocalClient(model=alias)`aan en geeft dit door aan `Agent(client=client, ...)`. Het drukt `result.text`af en gebruikt vervolgens `agent.run(..., stream=True)` voor een gestreamde reactie. De client maakt het model en de lokale HTTP-service gereed; het voorbeeld sluit de client en manager af bij het beëindigen. Zie de [officiële Foundry Local-integratie](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Gebruik Node.js 22 of hoger. Lees [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` retourneert de manager, die de webservice start. Het voorbeeld laadt het model en maakt een OpenAI-client aan met de gevonden URL plus `/v1`. De eigen `ChatAgent` verstuurt de instructies, opgeslagen geschiedenis en het gebruikersbericht; deze slaat elke beurt op in een array in het geheugen.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Lees [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Het voorbeeld maakt uitvoeringsproviders en een model gereed, start een lokale service en maakt een OpenAI-client aan `ChatClient` die verwijst naar de gevonden URL. `AsAIAgent()` verpakt die client als een Agent Framework `AIAgent`. `RunAsync()` retourneert een reactie; `RunStreamingAsync()` levert updates op. Het project is gericht op .NET 10 en verwijst naar `Microsoft.Agents.AI.OpenAI` 1.28.0. Raadpleeg voor nieuwere versies de [releaseopmerkingen van Agent Framework](https://github.com/microsoft/agent-framework/releases) en de [officiële OpenAI-integratie](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Verwacht resultaat:** Python en C# drukken een complete grap en een gestreamde reactie af. Het JavaScript-voorbeeld drukt één complete reactie af. De formulering verschilt per model en uitvoering.

> **Problemen oplossen:** Als het model niet wordt gevonden of niet wordt geladen, controleer dan de beschikbare aliassen en hardware in deel 1–2. Controleer de afhankelijkheidsversies in het manifest van het gekozen project in plaats van voorbeelden van oudere SDK's door elkaar te gebruiken.

### Oefening 3 - De persona wijzigen

Instructies helpen het antwoord van een agent vorm te geven. Probeer een van de volgende rollen door de `instructions` tekst in het gekozen voorbeeld te vervangen:

| Persona | Voorbeeldinstructies |
|---------|----------------------|
| Codebeoordelaar | ‘Geef constructieve feedback over leesbaarheid en correctheid.’ |
| Reisgids | ‘Stel activiteiten voor een bezoeker voor en licht elke keuze kort toe.’ |
| Socratische tutor | ‘Begeleid de leerling met vragen in plaats van meteen het antwoord te geven.’ |
| Technisch schrijver | ‘Leg technische ideeën helder uit en geef een kort voorbeeld.’ |

1. Pas de gebruikersprompt aan zodat deze bij de rol past.
2. Voer het voorbeeld opnieuw uit en vergelijk het antwoord met het oorspronkelijke antwoord.
3. Maak de instructies specifieker en probeer het nog een keer.

**Verwacht resultaat:** Het antwoord moet de nieuwe rol weerspiegelen, al garandeert een instructie niet dat de uitvoer correct is of aan de instructie voldoet.

### Oefening 4 - Context meenemen tussen beurten

De instructies van een agent betekenen niet automatisch dat afzonderlijke aanroepen een gesprek delen. Een **sessie** bewaart context voor een gesprek; gebruik deze opnieuw voor beide aanroepen. De voorbeelden met één agent in deze workshop voor Python en C# geven geen gedeelde sessie door, dus hun twee aanroepen mogen niet worden voorgesteld als een demonstratie van geheugen. Wijzig voor deze oefening de instructies van de agent in ‘Je bent een behulpzame assistent’ voordat je de aanroepen vervangt.

Voeg in het Python-voorbeeld na het aanmaken van `agent`, de demonstratieblokken voor niet-gestreamde en gestreamde uitvoer binnen `try` vervangen door:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Voeg in het C# -voorbeeld na het aanmaken van `joker`, de code vanaf `var prompt` tot en met de gestreamde uitvoer vervangen door:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Dit zijn toevoegingen aan de bestaande voorbeeldmethoden, geen zelfstandige bestanden. In JavaScript bewaart het voorbeeld met één agent `this.history`al. Vervang de bestaande aanroep van `agent.run()` en de afdrukinstructie, vóór het opruimen, door:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Beide aanroepen gebruiken dezelfde agentinstantie. De geschiedenis bestaat alleen in het geheugen en gaat verloren wanneer het proces eindigt.

**Verwacht resultaat:** Het tweede antwoord kan de naam uit de eerste beurt gebruiken. Als dat niet zo is, controleer dan de berichten of sessie en probeer het opnieuw; gegenereerde antwoorden zijn niet deterministisch. Zie [Gesprekken en geheugen in Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Oefening 5 - Gestructureerde uitvoer opvragen

Vraag de agent om een JSON-object met de velden `sentiment` en `summary` voor een korte zin. De volgende Python-oefening bouwt voort op het bestaande voorbeeld met één agent: voeg `import json` toe bij de imports, wijzig de instructies van de agent in `Return only JSON with string fields sentiment and summary.`, en vervang de demonstratieaanroepen binnen `try` door:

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

Pas in JavaScript of C#dezelfde wijziging toe op de instructies en gebruik de door het voorbeeld geretourneerde tekst met `JSON.parse` of `System.Text.Json.JsonDocument.Parse`respectievelijk. Handel parsefouten af en controleer of beide velden bestaan en tekenreeksen bevatten voordat je ze gebruikt. Voer het voorbeeld meerdere keren uit en vergelijk de ruwe reacties als de validatie mislukt.

**Verwacht resultaat:** Je krijgt mogelijk een bruikbaar JSON-object, maar instructies alleen dwingen geen schema af en garanderen geen geldige reactie. Beschouw het door een model zelf gerapporteerde vertrouwen nooit als een gekalibreerde waarschijnlijkheid. Zie voor ondersteunde opties voor gestructureerde uitvoer de [handleiding voor gestructureerde uitvoer van Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Belangrijkste punten

| Concept | Wat je hebt geleerd |
|---------|-----------------|
| Rol | Instructies sturen gedrag, maar garanderen dit niet. |
| Framework en aangepaste code | Python en C# gebruiken Agent Framework; JavaScript implementeert een eigen wrapper. |
| Gesprek | Gebruik een sessie opnieuw of bewaar de geschiedenis expliciet om context mee te nemen. |
| Gestructureerde uitvoer | Parse en valideer modeluitvoer, ook wanneer om JSON wordt gevraagd. |
| Lokale uitvoering | Foundry Local voert het model uit op het apparaat; voor de eerste downloads is een internetverbinding nodig. |

## Volgende stappen

Ga verder naar [Deel 6: Workflows met meerdere agents](part6-multi-agent-workflows.md) om gespecialiseerde agents in een pipeline met elkaar te verbinden.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->