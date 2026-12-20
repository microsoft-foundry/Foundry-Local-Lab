![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 3: De Foundry Local SDK gebruiken met OpenAI

> **Doel:** Verbinding maken met een lokaal model en een gestreamd antwoord bekijken.

## Overzicht

In deel 2 hebt u ontdekt hoe de Foundry Local SDK een model voorbereidt. In dit lab stelt u het model een vraag via een native sessie of een OpenAI-compatibele client.

De SDK beheert het **besturingsvlak**: het vinden, downloaden en laden van het model. Voor het **gegevensvlak**, kan een OpenAI-client een chatverzoek versturen naar de optionele lokale webservice, terwijl een native sessie in het proces zelf wordt uitgevoerd. Kies Python, JavaScript of C#.

![SDK-architectuur](../../../translated_images/nl/part3-sdk-architecture.9925e51f20a277e5.webp)

## Leerdoelen

Na afloop van dit lab kunt u:

- Een model voorbereiden met de Foundry Local SDK.
- De optionele webservice en de lokale URL ervan beschrijven.
- Een chatcompletionverzoek versturen met een native sessie of een OpenAI SDK-client.
- Uitleggen hoe streaming verschilt van het ontvangen van een volledig antwoord.
- Native chat in het proces vergelijken met OpenAI-compatibele HTTP.

---

## Vereisten

Voltooi [deel 1](part1-getting-started.md) en [deel 2](part2-foundry-local-sdk.md). Installeer Python 3.11–3.14, Node.js 22 of hoger, of de .NET 10 SDK voor het gekozen traject. Het Python-bereik omvat ook de afhankelijkheid Agent Framework in de workshopvereisten.

Het C# project is gericht op .NET 10. Zie de [.NET-levenscyclus](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

U hebt internettoegang nodig om de eerste pakketten en modellen te downloaden. De beschikbaarheid van modellen en hardwareondersteuning verschilt; gebruik `foundry model list` om de aliassen te bekijken die beschikbaar zijn op uw apparaat.

---

## Labopdrachten

### Opdracht 1: Uw omgeving instellen

Gebruik het afhankelijkheidsmanifest dat bij het gekozen voorbeeld hoort. Zo blijven de geïnstalleerde API en het voorbeeld op elkaar afgestemd, in plaats van SDK-generaties door elkaar te gebruiken.

<details>
<summary><b>🐍 Python</b></summary>

Maak vanuit de hoofdmap van de repository een virtuele omgeving en activeer deze:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Op macOS of Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Het huidige Foundry-pakket is `foundry-local-sdk`, geïmporteerd als `foundry_local_sdk`; `openai` levert de client. De oude `foundry_local` import en `FoundryLocalManager(alias)` bootstrap zijn verouderde API's. Zie de [migratiehandleiding](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Het project installeert `foundry-local-sdk` en `openai`. De `package.json` bepaalt de SDK-versie: controleer deze voordat u een voorbeeld uit een andere release gebruikt.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Het project gebruikt Foundry Local- en OpenAI-NuGet-pakketten. Gebruik voor een nieuw project de [huidige SDK-projectconfiguratie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) en de richtlijnen voor uitvoeringsproviders per platform. Oudere projectbestanden die verwijzen naar het `0.9.x` WinML-pakket zijn verouderd; combineer de instellingen daarvan niet met de huidige SDK-instructies zonder ze eerst te migreren.

</details>

### Opdracht 2: Een gestreamde chatcompletion uitvoeren

Open het volledige voorbeeld voor uw traject en doorloop deze stappen voordat u het uitvoert:

1. **Initialiseer de manager** en haal een model op alias op uit de catalogus.
2. **Download en laad het model** zodat het klaar is voor inferentie.
3. **Kies het aanvraagpad:** Python en C# gebruiken de lokale webservice en een OpenAI-client. JavaScript maakt een native `ChatSession`, dus daarmee wordt de webservice niet gestart.
4. **Verstuur een chatcompletion** met het geladen model. Druk elke tekstchunk af zodra deze binnenkomt en voer daarna de opruiming uit.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Lees [`foundry-local.py`](../../../python/foundry-local.py), en voer het vervolgens uit vanuit de `python` map:

```bash
python foundry-local.py
```

Let op `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, en `model.download()` / `model.load()`. Na `manager.start_web_service()`stelt het voorbeeld de OpenAI-basis-URL samen op basis van `manager.urls[0]`. De API-sleutel is een tijdelijke aanduiding voor dit lokale eindpunt.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Lees [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), en voer het vervolgens uit vanuit de `javascript` map:

```bash
node foundry-local.mjs
```

De manager is de geretourneerde waarde van `FoundryLocalManager.create()`. Het voorbeeld haalt een model op en laadt het via `manager.catalog`, en maakt vervolgens een `ChatSession` en een `Request`. De `for await` lus drukt tekstelementen uit `processStreamingRequest()`. De sessie, het model en de manager worden opgeruimd in `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Lees [`BasicChat.cs`](../../../csharp/BasicChat.cs). De router van de repository voert dit voorbeeld uit vanuit de `csharp` map:

```bash
dotnet run chat
```

Volg `CreateAsync`, het opzoeken in de catalogus, het downloaden en laden, en daarna de OpenAI- `ChatClient` aanroep. Zie voor een ander actueel voorbeeld het [officiële C# webservervoorbeeld](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

U zou een antwoord moeten zien op een vraag over de gulden snede. De precieze formulering kan verschillen. Bij de eerste uitvoering kan het downloaden van een model of uitvoeringsproviders tijd kosten; als een alias niet beschikbaar is, kiest u een ander chatmodel uit de catalogus.

> **Probleemoplossing:** Als de OpenAI-client geen verbinding kan maken, controleer dan of de webservice is gestart voordat de URL werd gelezen en of de client die URL gebruikt met `/v1`. Gebruik geen gegokte poort. Vergelijk voor de huidige installatie en registratie van providers de [officiële integratievoorbeelden](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Als omgeleide Python-uitvoer in Windows een fout veroorzaakt `UnicodeEncodeError`, stelt u `$env:PYTHONIOENCODING = "utf-8"` in PowerShell in voordat u het voorbeeld uitvoert. Modelantwoorden kunnen tekens bevatten die niet voorkomen in de standaardcodering van de terminal.

### Opdracht 3: Experimenteren met prompts

Pas één ding tegelijk aan zodra uw voorbeeld werkt en vergelijk de resultaten:

1. Wijzig de gebruikersvraag. Welke informatie heeft het model nodig om deze te beantwoorden?
2. Voeg een systeembericht toe om de rol van de assistent te beschrijven en behoud daarna dezelfde gebruikersvraag.
3. Probeer een niet-gestreamde completion: de client retourneert het volledige antwoord in plaats van de chunks af te drukken zodra ze binnenkomen. Volg de [integratiehandleiding](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) voor uw taal en geïnstalleerde SDK.
4. Wijzig de alias in een ander beschikbaar chatmodel. Vergelijk de responstijd en kwaliteit, niet alleen de downloadgrootte.

Een alias is de korte naam die wordt gebruikt om iets in de catalogus op te zoeken; `model.id` identificeert de geselecteerde variant. HTTP-clients gebruiken die ID in hun aanvragen, terwijl de native JavaScript-sessie wordt gemaakt op basis van het modelobject.

### Opdracht 4: Native chat proberen

De Python- en C# voorbeelden hierboven gebruiken een lokaal HTTP-eindpunt. Het JavaScript-voorbeeld gebruikt native chat, die in het proces zelf wordt uitgevoerd en niet vereist dat dat eindpunt wordt gestart. Dit is handig wanneer uw toepassing geen externe HTTP-client nodig heeft.

De API's verschillen per SDK-generatie. JavaScript-pakket 2.5.0 ondersteunt `ChatSession`; de oudere directe `ChatClient` is verouderd. De [handleiding voor native chat](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) demonstreert native sessies. Gebruik het volledige voorbeeld en de afhankelijkheidsversies die bij de API van uw keuze horen.

---

## Belangrijkste punten

| Concept | Wat u hebt geleerd |
|---------|------------------|
| Besturingsvlak | Foundry Local bereidt het model voor en beheert het. |
| Gegevensvlak | De inferentieclient verstuurt een prompt en ontvangt een antwoord. |
| Dynamisch eindpunt | Lees de URL van de service na het opstarten uit en gebruik deze met `/v1`. |
| Streaming | Een antwoord komt binnen in chunks in plaats van als één volledig bericht. |
| Compatibiliteit | Foundry Local ondersteunt OpenAI-compatibele interfaces; afzonderlijke functies en modellen kunnen verschillen. |
| Native chat | Inferentie in het proces zelf is een alternatief voor een lokale HTTP-client. |

## Bronnen

- [Huidige SDK-referentie](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK-migratiehandleiding](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integratie voor OpenAI-compatibele inferentie](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chatcompletions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Volgende stappen

Ga verder naar [deel 4: Een RAG-toepassing bouwen](part4-rag-fundamentals.md) om te leren hoe u de antwoorden van een lokaal model kunt baseren op uw eigen documenten.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->