# Deel 1: Aan de slag met Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Wat is Foundry Local?

[Met Foundry Local](https://foundrylocal.ai) kun je AI-modellen uitvoeren **rechtstreeks op je computer**, zonder Azure-abonnement. Voor de eerste downloads van modellen en uitvoeringsproviders is een internetverbinding nodig; na de installatie wordt de inferentie lokaal uitgevoerd. Het:

- **Downloadt en voert modellen lokaal uit** met automatische hardwareoptimalisatie (GPU, CPU of NPU)
- **Biedt een OpenAI-compatibele API** zodat je vertrouwde SDK's en tools kunt gebruiken
- **Vereist geen Azure-abonnement** of registratie: gewoon installeren en aan de slag

Je kunt het zien als je eigen privé-AI die volledig op je computer draait.

## Leerdoelen

Na afloop van dit practicum kun je:

- De Foundry Local CLI installeren op je besturingssysteem
- Begrijpen wat modelaliassen zijn en hoe ze werken
- Je eerste lokale AI-model downloaden en uitvoeren
- Een chatbericht vanaf de opdrachtregel naar een lokaal model sturen
- Het verschil begrijpen tussen lokale AI-modellen en AI-modellen die in de cloud worden gehost

---

## Vereisten

### Systeemvereisten

| Vereiste | Minimum | Aanbevolen |
|-------------|---------|-------------|
| **RAM** | Verschilt per model | 8 GB of meer voor de voorbeelden in de workshop |
| **Schijfruimte** | Verschilt per model en uitvoeringsprovider | 10 GB vrije ruimte voor downloads van de workshop |
| **CPU / GPU / NPU** | Een ondersteund apparaat en een ondersteunde uitvoeringsprovider | Raadpleeg de [hardwarerichtlijnen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) voor je apparaat |
| **Besturingssysteem** | Windows, macOS op Apple silicon of ondersteunde Linux-distributies | Zie de [platforminformatie](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Opmerking:** Een alias selecteert een beschikbare variant voor je hardware. Welke CPU-, GPU- en NPU-providers beschikbaar zijn, hangt af van je apparaat, stuurprogramma's en model.

### De Foundry Local CLI installeren

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Raadpleeg de [Foundry Local-releases](https://github.com/microsoft/Foundry-Local/releases) voor beschikbare Linux-pakketten en platformvereisten.

Controleer de installatie:
```bash
foundry --version
```

---

## Practicumopdrachten

### Opdracht 1: beschikbare modellen verkennen

Foundry Local bevat een catalogus met vooraf geoptimaliseerde opensourcemodellen. Geef de lijst weer:

```bash
foundry model list
```

De catalogus bevat chatmodellen zoals `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` en `qwen3-0.6b`, en spraakmodellen zoals `whisper-base` en `whisper-large-v3-turbo`. De beschikbaarheid, downloadgrootte en ondersteunde functies verschillen per modelvariant. Gebruik `foundry model info <alias>` en `foundry model list --variants` om de actuele catalogus te bekijken.

> **Wat is een modelalias?** Een alias zoals `phi-3.5-mini` is een korte modelnaam. Foundry Local selecteert een beschikbare variant voor je hardware; geef een variant-ID op als je een specifiek apparaat nodig hebt.

### Opdracht 2: je eerste model uitvoeren

Download een model en begin interactief te chatten:

```bash
foundry run phi-3.5-mini
```

De eerste keer dat je dit uitvoert, zal Foundry Local:
1. Je hardware detecteren
2. De optimale modelvariant downloaden (dit kan enkele minuten duren)
3. Het model in het geheugen laden
4. Een interactieve chatsessie starten

Probeer het een paar vragen te stellen:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Typ `exit` of druk op `Ctrl+C` om af te sluiten.

### Opdracht 3: een model vooraf downloaden

Als je een model wilt downloaden zonder een chat te starten:

```bash
foundry model download phi-3.5-mini
```

Controleer welke modellen al op je computer zijn gedownload:

```bash
foundry cache list
```

### Opdracht 4: de architectuur begrijpen

De SDK kan inferentie uitvoeren in je toepassing of een optionele **lokale HTTP-service** beschikbaar stellen met een OpenAI-compatibele REST API. Gebruik voor de servicegebaseerde voorbeelden in deze workshop het volgende:

1. Start de lokale service wanneer je client HTTP-toegang nodig heeft.
2. Zoek het eindpunt op in plaats van een poort te veronderstellen. Gebruik `foundry server status` voor de CLI-service of de eindpuntinformatie van de SDK voor een service die door de SDK wordt beheerd.
3. Gebruik een compatibele clientbibliotheek om verzoeken naar dat eindpunt te sturen.

![Architectuur van Foundry Local](../../../translated_images/nl/part1-architecture.f6887b84d23f9e1d.webp)

> **Belangrijk:** Een lokale service kan een dynamische of geconfigureerde poort gebruiken. Controleer het huidige eindpunt voordat je verzoeken verstuurt; ga er niet van uit dat een voorbeeldpoort overeenkomt met die van jouw computer.

---

## Belangrijkste inzichten

| Concept | Wat je hebt geleerd |
|---------|------------------|
| AI op het apparaat | Inferentie wordt op je apparaat uitgevoerd; voor de eerste downloads van modellen en providers is internettoegang nodig |
| Modelaliassen | Aliassen zoals `phi-3.5-mini` selecteren automatisch de beste variant voor je hardware |
| Servicepoorten | Controleer het service-eindpunt in plaats van een poort te veronderstellen |
| CLI en SDK | Gebruik de CLI (`foundry run`) of de SDK; de HTTP-service van de SDK is optioneel |

---

## Volgende stappen

Ga verder naar [Deel 2: een diepgaande blik op de Foundry Local SDK](part2-foundry-local-sdk.md) om de SDK-API voor het programmatisch beheren van modellen, services en caching onder de knie te krijgen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->