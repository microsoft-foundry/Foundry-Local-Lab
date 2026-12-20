![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 8: Evaluatiegestuurde ontwikkeling met Foundry Local

> **Doel:** Bouw een evaluatiekader dat je AI-agents systematisch test en beoordeelt. Gebruik daarbij hetzelfde lokale model als agent die wordt getest én als beoordelaar, zodat je prompts met vertrouwen kunt verbeteren voordat je ze in productie neemt.

## Waarom evaluatiegestuurde ontwikkeling?

Bij het bouwen van AI-agents is 'het lijkt wel goed' niet goed genoeg. **Evaluatiegestuurde ontwikkeling** behandelt agentuitvoer als code: je schrijft eerst tests, meet de kwaliteit en neemt de agent pas in productie wanneer de scores de drempel halen.

In de Zava Creative Writer (Deel 7), treedt de **Editor-agent** al op als een eenvoudige evaluator; die beslist ACCEPT of REVISE. In deze workshop wordt dat patroon uitgewerkt tot een herhaalbaar evaluatiekader dat je op elke agent of pipeline kunt toepassen.

| Probleem | Oplossing |
|---------|----------|
| Promptwijzigingen tasten ongemerkt de kwaliteit aan | **Een gouden dataset** signaleert regressies |
| De neiging om af te gaan op één voorbeeld | **Meerdere testgevallen** brengen randgevallen aan het licht |
| Subjectieve kwaliteitsbeoordeling | **Regelgebaseerde controles + LLM als beoordelaar** leveren cijfers op |
| Geen manier om promptvarianten te vergelijken | **Evaluatieruns naast elkaar** met totaalscores |

---

## Belangrijke concepten

### 1. Gouden datasets

Een **gouden dataset** is een zorgvuldig samengestelde verzameling testgevallen met bekende verwachte uitvoer. Elk testgeval bevat:

- **Invoer**: De prompt of vraag die je naar de agent stuurt
- **Verwachte uitvoer**: Wat een correct of kwalitatief goed antwoord moet bevatten (trefwoorden, structuur, feiten)
- **Categorie**: Groepering voor rapportage (bijv. 'feitelijke juistheid', 'toon', 'volledigheid')

### 2. Regelgebaseerde controles

Snelle, deterministische controles waarvoor geen LLM nodig is:

| Controle | Wat wordt getest |
|-------|--------------|
| **Lengtegrenzen** | Het antwoord is niet te kort (lui) of te lang (langdradig) |
| **Verplichte trefwoorden** | Het antwoord bevat verwachte termen of entiteiten |
| **Indelingsvalidatie** | JSON kan worden geparseerd, Markdown-koppen zijn aanwezig |
| **Verboden inhoud** | Geen verzonnen merknamen, geen vermeldingen van concurrenten |

### 3. LLM als beoordelaar

Gebruik het **zelfde lokale model** om de eigen uitvoer te beoordelen (of uitvoer van een andere promptvariant). De beoordelaar krijgt het volgende:

- De oorspronkelijke vraag
- Het antwoord van de agent
- Beoordelingscriteria

En geeft een gestructureerde score terug. Dit weerspiegelt het Editor-patroon uit deel 7, maar past het systematisch toe op een testsuite.

### 4. Iteratiecyclus op basis van evaluaties

![Iteratiecyclus op basis van evaluaties](../../../images/eval-loop-flowchart.svg)

---

## Vereisten

| Vereiste | Details |
|-------------|---------|
| **Foundry Local SDK** | De voorbeelden gebruiken de SDK rechtstreeks; de installatie van de Foundry Local CLI is optioneel. Ze downloaden het model `phi-3.5-mini` als het nog niet in de cache staat. Zorg daarom bij de eerste uitvoering voor internettoegang en voldoende schijfruimte. |
| **Ondersteund platform** | Windows 11, versie 24H2 (build 26100) of hoger; de SDK ondersteunt ook macOS en Linux op ondersteunde architecturen. Zie de [referentie voor de Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) voor platformdetails. |
| **Taalruntime** | Gebruik de runtime voor het door jou gekozen spoor: **Python 3.11–3.14**, **Node.js 22 of hoger**, of de **..NET 10 SDK**. |
| **Voltooid** | [Deel 5: Losse agents](part5-single-agents.md) en [Deel 6: Workflows met meerdere agents](part6-multi-agent-workflows.md) |

---

## Workshopoefeningen

### Oefening 1 - Voer het evaluatiekader uit

De workshop bevat een volledig evaluatievoorbeeld dat een Foundry Local-agent test met een gouden dataset van vragen over Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Installatie:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Uitvoeren:**
```bash
python foundry-local-eval.py
```

**Wat er gebeurt:**
1. Maakt verbinding met Foundry Local en laadt het model
2. Definieert een gouden dataset met 5 testgevallen (vragen over Zava-producten)
3. Voert twee promptvarianten uit voor elk testgeval
4. Beoordeelt elk antwoord met **regelgebaseerde controles** (lengte, trefwoorden, indeling)
5. Beoordeelt elk antwoord met **LLM als beoordelaar** (hetzelfde model beoordeelt de kwaliteit op een schaal van 1 tot 5)
6. Drukt een scorekaart af waarin beide promptvarianten worden vergeleken

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Installatie:**
```bash
cd javascript
npm install
```

**Uitvoeren:**
```bash
node foundry-local-eval.mjs
```

**Dezelfde evaluatiepipeline:** gouden dataset, twee promptuitvoeringen, regelgebaseerde + LLM-beoordeling, scorekaart.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Installatie:**
```bash
cd csharp
dotnet restore
```

**Uitvoeren:**
```bash
dotnet run eval
```

**Dezelfde evaluatiepipeline:** gouden dataset, twee promptuitvoeringen, regelgebaseerde + LLM-beoordeling, scorekaart.

</details>

---

### Oefening 2 - Begrijp de gouden dataset

Bekijk de testgevallen die in het evaluatievoorbeeld zijn gedefinieerd. Elk testgeval bevat:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Vragen om over na te denken:**
1. Waarom zijn de verwachte waarden **trefwoorden** en geen volledige zinnen?
2. Hoeveel testgevallen heb je nodig voor een betrouwbare evaluatie?
3. Welke categorieën zou je aan je eigen toepassing toevoegen?

---

### Oefening 3 - Begrijp regelgebaseerde beoordeling versus LLM als beoordelaar

Het evaluatiekader gebruikt **twee beoordelingslagen**:

#### Regelgebaseerde controles (snel, deterministisch)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM als beoordelaar (genuanceerd, kwalitatief)

Hetzelfde lokale model treedt op als beoordelaar met een gestructureerd beoordelingsschema:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Vragen om over na te denken:**
1. Wanneer zou je meer vertrouwen op regelgebaseerde controles dan op een LLM als beoordelaar?
2. Kan een model de eigen uitvoer betrouwbaar beoordelen? Wat zijn de beperkingen?
3. Hoe verhoudt dit zich tot het Editor-agentpatroon uit deel 7?

---

### Oefening 4 - Vergelijk promptvarianten

Het voorbeeld voert **twee promptvarianten** uit voor dezelfde testgevallen:

| Variant | Stijl van systeemprompt |
|---------|-------------------|
| **Basisvariant** | Algemeen: 'Je bent een behulpzame assistent' |
| **Gespecialiseerd** | Gedetailleerd: 'Je bent een Zava DIY-expert die specifieke producten aanbeveelt en stapsgewijze instructies geeft' |

Na uitvoering zie je een scorekaart zoals deze:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Deze cijfers zijn ter illustratie en zijn geen verwachte resultaten. Als de beoordelaar een JSON-getal van 1 tot 5 teruggeeft in plaats van het gevraagde object, slaan de voorbeelden de score op zonder toelichting. Ze markeren ook een niet-JSON-antwoord met één gelabelde score of een score op de eerste regel. Andere ongeldige antwoorden stoppen de evaluatie in plaats van een score te verzinnen. Een voltooide uitvoering garandeert niet dat een latere uitvoering wordt afgerond of dezelfde scores oplevert. Scores bewijzen geen feitelijke juistheid; controleer daarom de antwoorden en vergelijk ze met betrouwbare bronnen.

**Oefeningen:**
1. Voer de evaluatie uit en noteer de scores voor elke variant
2. Maak de gespecialiseerde prompt nog specifieker. Verbetert de score?
3. Voeg een derde promptvariant toe en vergelijk ze alle drie.
4. Probeer de modelalias te wijzigen (bijv. `phi-4-mini` tegenover `phi-3.5-mini`) en vergelijk de resultaten.

---

### Oefening 5 - Pas evaluatie toe op je eigen agent

Gebruik het evaluatiekader als sjabloon voor je eigen agents:

1. **Stel je gouden dataset samen**: schrijf 5 tot 10 testgevallen met verwachte trefwoorden.
2. **Schrijf je systeemprompt**: de agentinstructies die je wilt testen.
3. **Voer de evaluatie uit**: en bepaal de basisscores.
4. **Itereer**: pas de prompt aan, voer de evaluatie opnieuw uit en vergelijk.
5. **Stel een drempelwaarde in**: bijv. 'niet uitbrengen als de totaalscore lager is dan 0,75'.

---

### Oefening 6 - Verband met het Zava Editor-patroon

Kijk nog eens naar de Editor-agent van de Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Dit is **hetzelfde concept** als de LLM als beoordelaar in deel 8, maar dan ingebed in de productiepipeline in plaats van in een offline testsuite. Beide patronen:

- gebruiken gestructureerde JSON-uitvoer van het model.
- passen kwaliteitscriteria toe die in de systeemprompt zijn vastgelegd.
- nemen een beslissing over slagen/of zakken.

**Het verschil:** De editor draait in productie (bij elk verzoek). Het evaluatiekader draait tijdens de ontwikkeling (voordat je iets uitbrengt).

---

## Belangrijkste inzichten

| Concept | Inzicht |
|---------|----------|
| **Gouden datasets** | Stel vroeg testgevallen samen; ze zijn je regressietests voor AI |
| **Regelgebaseerde controles** | Snel, deterministisch en goed in het opsporen van duidelijke fouten (lengte, trefwoorden, indeling) |
| **LLM als beoordelaar** | Genuanceerde kwaliteitsbeoordeling met hetzelfde lokale model |
| **Promptvergelijking** | Voer meerdere varianten uit op dezelfde testsuite om de beste te kiezen |
| **Voordeel van uitvoering op het apparaat** | Alle evaluaties worden lokaal uitgevoerd: geen API-kosten, geen limieten voor aanvragen en geen gegevens die je apparaat verlaten |
| **Eerst evalueren, dan uitbrengen** | Stel kwaliteitsdrempels in en maak evaluatiescores bepalend voor releases |

---

## Volgende stappen

- **Breid uit**: Voeg meer testgevallen en categorieën toe aan je gouden dataset.
- **Automatiseer**: Integreer evaluatie in je CI/CD-pipeline.
- **Geavanceerde beoordelaars**: Gebruik een groter model als beoordelaar terwijl je de uitvoer van een kleiner model test.
- **Volg resultaten in de tijd**: Sla evaluatieresultaten op om prompt- en modelversies met elkaar te vergelijken.

---

## Volgende workshop

Ga verder met [Deel 9: Spraaktranscriptie met Whisper](part9-whisper-voice-transcription.md) om met de Foundry Local SDK spraak-naar-tekst op het apparaat te verkennen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->