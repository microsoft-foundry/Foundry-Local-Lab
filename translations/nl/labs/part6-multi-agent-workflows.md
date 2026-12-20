![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 6: Workflows met meerdere agents

> **Doel:** Verbind gespecialiseerde agents in een lokale, opeenvolgende workflow en begrijp hoe informatie tussen hen wordt doorgegeven.

## Waarom meerdere agents?

In deel 5 gaf je één agent een rol. Een workflow met meerdere agents verdeelt een grotere taak in kleinere rollen: de ene agent doet bijvoorbeeld voorstellen voor notities, een andere schrijft een concept en een derde beoordeelt het.

Door deze scheiding is elke stap eenvoudiger te controleren, maar de resultaten zijn daardoor niet automatisch nauwkeurig. Elke agent kan fouten herhalen of introduceren. Controleer belangrijke beweringen daarom aan de hand van betrouwbare bronnen.

![Workflow met meerdere agents](../../../translated_images/nl/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Patroon | Beschrijving |
|---------|-------------|
| Sequentieel | De uitvoer van de ene stap wordt de invoer voor de volgende. |
| Feedbacklus | Feedback van een beoordelaar leidt tot een herziening, volgens een stopregel. |
| Gedeeld model | Agents gebruiken hetzelfde lokale model of eindpunt, maar verschillende instructies. Hun gespreksgeschiedenis wordt hierdoor niet automatisch gedeeld. |
| Gestructureerde overdracht | Een gevalideerde structuur, zoals een JSON-object, kan de uitvoer eenvoudiger verwerkbaar maken. |

---

## Oefeningen

### Oefening 1 - De pipeline met meerdere agents uitvoeren

De voorbeelden gebruiken een reeks Onderzoeker → Schrijver → Redacteur. Kies een taal en voer het volledige voorbeeld uit vanuit de hoofdmap van de repository. Het downloaden van modellen en uitvoeringsproviders kan de eerste keer even duren.

<details>
<summary><strong>🐍 Python</strong></summary>

Stel met Python 3.11–3.14 de workshopomgeving in:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Op macOS of Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Lees [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Dit maakt drie Agent Framework `Agent` -objecten aan met één `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Lees [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Dit gebruikt drie instanties van de zelfgeschreven `ChatAgent`, niet Microsoft Agent Framework. De instanties delen een OpenAI-client die naar de lokale service verwijst; deze wrapper voor meerdere agents bewaart geen gespreksgeschiedenis.

Gebruik Node.js 22 of hoger, zoals aangegeven in de `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Lees [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Dit gebruikt `AsAIAgent()` om drie Agent Framework-agents aan te maken vanuit één lokale OpenAI-chatclient. Het project is gericht op .NET 10.

</details>

**Verwacht resultaat:** Het programma drukt onderzoeksnotities, een concept en een redactioneel oordeel af. Het Python-voorbeeld gebruikt `phi-4-mini`; de JavaScript- en C# -voorbeelden gebruiken `phi-3.5-mini`. De uitvoer en beschikbaarheid van modellen kunnen variëren. Kies zo nodig een andere beschikbare chatalias.

### Oefening 2 - De overdrachten volgen

Zoek deze drie aanroepen in je voorbeeld en volg de gegevens:

1. De **Onderzoeker** krijgt het onderwerp en maakt notities.
2. De **Schrijver** krijgt die notities en schrijft een artikelconcept.
3. De **Redacteur** krijgt zowel de notities als het concept en geeft een oordeel.

In Python en JavaScript gebruiken de overdrachten de `.text`van het voorgaande resultaat; in C# worden de geretourneerde antwoordobjecten in de volgende prompt geïnterpoleerd. De code roept elke agent expliciet op volgorde aan. Hoewel Python en C# Agent Framework **-agents gebruiken**, bouwt geen van deze drie voorbeelden een Agent Framework-workflow: de volgorde is vastgelegd in zelfgeschreven applicatiecode.

**Verwacht resultaat:** Je kunt precies aangeven welke tekst elke agent ontvangt. De Onderzoeker heeft in deze voorbeelden geen webzoekfunctie: zijn 'onderzoek' wordt gegenereerd op basis van de bestaande kennis van het model en is geen geverifieerd bewijs. De Redacteur kan het concept vergelijken met de notities, maar kan niet zelfstandig vaststellen of de notities waar zijn.

> **Tip:** Een oordeel als `ACCEPT` of `REVISE` is hier gewoon gegenereerde tekst. De voorbeelden drukken het af, maar parseren het niet, proberen het niet opnieuw en dwingen geen publicatieregels af.

### Oefening 3 - Een vierde agent toevoegen

Breid een kopie van het voorbeeld van je keuze uit met een koppenmaker na de aanroep van de redacteur. Geef deze de instructie om drie verschillende koppen voor te stellen en geef het concept mee. Gebruik hetzelfde constructiepatroon als voor de bestaande agents: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, of C# `chatClient.AsAIAgent(...)`.

Voeg het overeenkomstige voorbeeld toe nadat het oordeel van de redacteur is afgedrukt, maar vóór het opruimen. Deze fragmenten gebruiken de variabelen die al door de voorbeelden zijn aangemaakt; het zijn geen zelfstandige programma's.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Houd het fragment binnen het bestaande `try` -blok, zodat de client nog open is.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Verwacht resultaat:** De nieuwe stap drukt suggesties voor koppen af op basis van het concept. In de bestaande reeks wordt deze stap uitgevoerd ongeacht het oordeel van de redacteur. Als je wilt dat de stap alleen na goedkeuring wordt uitgevoerd, implementeer en valideer die beslissing dan expliciet in plaats van ervan uit te gaan dat een tekstoordeel betrouwbaar is.

Je kunt in plaats daarvan een 'feitencontroleur' toevoegen die beweringen vergelijkt met aangeleverde notities. Beschrijf deze als een **consistentiecontroleur** tenzij deze toegang heeft tot onafhankelijke, betrouwbare bronnen.

### Oefening 4 - Een workflow ontwerpen

Kies een domein en beschrijf de invoer en uitvoer van elke rol voordat je code schrijft:

| Domein | Voorbeeldreeks |
|--------|------------------|
| Codebeoordeling | Analist → Beoordelaar → Samenvatter |
| Klantenondersteuning | Classificeerder → Antwoordgever → Kwaliteitscontroleur |
| Onderwijs | Quizmaker → Beantwoorder → Beoordelaar |
| Gegevensanalyse | Interpreter → Analist → Rapporteur |

1. Definieer drie rollen en hun instructies.
2. Bepaal welke informatie naar elke stap wordt doorgegeven en wat er gebeurt als een antwoord ontbreekt.
3. Implementeer een sequentiële versie met het voorbeeld voor jouw taal.
4. Voeg eventueel een herzieningslus toe met een maximaal aantal pogingen en een duidelijke uitkomst wanneer die limiet is bereikt.

**Verwacht resultaat:** Je kunt de volgorde van de aanroepen uitleggen, welke context elke rol krijgt en wanneer de workflow stopt. Een feedbacklus toevoegen is een uitbreiding, niet iets wat al in het voorbeeld zit.

---

## Orkestratiepatronen

### Sequentiële pipeline

![Sequentiële pipeline](../../../translated_images/nl/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

In een sequentiële pipeline wordt elke fase uitgevoerd nadat de vorige fase is afgerond. Dit is eenvoudig te debuggen, omdat je elke overdracht kunt inspecteren.

### Feedbacklus

![Feedbacklus](../../../translated_images/nl/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Een beoordelaar kan om een nieuwe poging vragen. Implementeer een expliciete beslissing, een limiet voor het aantal pogingen en foutafhandeling; alleen het oordeel van een model is geen betrouwbaar besturingsmechanisme.

### Gedeelde context

![Gedeelde context](../../../translated_images/nl/part6-shared-context.63704188ab4995e4.webp)

Een gedeelde client of een gedeeld model bespaart instelwerk, maar deelt op zichzelf geen gespreksgeschiedenis. De voorbeelden geven notities en het concept expliciet mee in prompts. Voor grotere pipelines biedt [sequentiële orkestratie van Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) workflowbouwers; de overdracht van gesprekken werkt daar anders dan bij deze zelfgeschreven prompts. Raadpleeg daarom de handleiding in plaats van ervan uit te gaan dat het gedrag identiek is.

---

## Belangrijkste inzichten

| Concept | Wat je hebt geleerd |
|---------|-----------------|
| Specialisatie | Instructies geven elke agent een aparte rol. |
| Overdrachten | Applicatiecode geeft geselecteerde uitvoer door aan latere stappen. |
| Orkestratie | De voorbeelden roepen agents sequentieel aan; ze gebruiken geen workflowbouwer van een framework. |
| Verificatie | Gegenereerd onderzoek en redactionele oordelen moeten onafhankelijk worden gecontroleerd. |
| Feedback | Opnieuw proberen en stopvoorwaarden moeten expliciet worden geïmplementeerd. |

## Bronnen

- [Integratie van Foundry Local met Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI-integratie voor Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sequentiële orkestratie](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Volgende stappen

Ga verder met [Deel 7: Zava Creative Writer](part7-zava-creative-writer.md) om een grotere toepassing met meerdere agents te verkennen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->