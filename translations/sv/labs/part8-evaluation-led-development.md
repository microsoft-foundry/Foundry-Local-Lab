![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 8: Utveckling med utvärdering i centrum med Foundry Local

> **Mål:** Bygg ett utvärderingsramverk som systematiskt testar och poängsätter dina AI-agenter. Använd samma lokala modell både som agenten som testas och som domare, så att du tryggt kan iterera på prompter innan du driftsätter.

## Varför utveckling med utvärdering i centrum?

När du bygger AI-agenter räcker det inte att ”det ser väl ungefär rätt ut”. **Utveckling med utvärdering i centrum** behandlar agentutdata som kod: du skriver tester först, mäter kvaliteten och driftsätter först när poängen når en tröskel.

I Zava Creative Writer (del 7), fungerar **Editor-agenten** redan som en enkel utvärderare; den avgör om resultatet ska godkännas (ACCEPT) eller revideras (REVISE). Den här laborationen formaliserar det mönstret till ett repeterbart utvärderingsramverk som du kan använda för valfri agent eller pipeline.

| Problem | Lösning |
|---------|----------|
| Ändringar i prompten försämrar kvaliteten i det tysta | **En gulddatamängd** fångar upp regressioner |
| Biasen ”fungerar på ett exempel” | **Flera testfall** avslöjar randfall |
| Subjektiv kvalitetsbedömning | **Regelbaserad poängsättning + LLM som domare** ger mätvärden |
| Inget sätt att jämföra promptvarianter | **Utvärderingskörningar sida vid sida** med sammanlagda poäng |

---

## Viktiga begrepp

### 1. Gulddatamängder

En **gulddatamängd** är en utvald uppsättning testfall med kända förväntade utdata. Varje testfall innehåller:

- **Indata**: Prompten eller frågan som ska skickas till agenten
- **Förväntad utdata**: Vad ett korrekt svar eller svar av hög kvalitet bör innehålla (nyckelord, struktur, fakta)
- **Kategori**: Gruppering för rapportering (t.ex. ”faktamässig korrekthet”, ”ton”, ”fullständighet”)

### 2. Regelbaserade kontroller

Snabba, deterministiska kontroller som inte kräver någon LLM:

| Kontroll | Vad den testar |
|-------|--------------|
| **Längdgränser** | Svaret är inte för kort (slarvigt) eller för långt (svamligt) |
| **Obligatoriska nyckelord** | Svaret nämner förväntade termer eller entiteter |
| **Formatvalidering** | JSON kan parsas, Markdown-rubriker finns |
| **Otillåtet innehåll** | Inga påhittade varumärken, inga omnämnanden av konkurrenter |

### 3. LLM som domare

Använd **samma lokala modell** för att bedöma dess egna utdata (eller utdata från en annan promptvariant). Domaren får följande:

- Den ursprungliga frågan
- Agentens svar
- Bedömningskriterier

Och returnerar ett strukturerat betyg. Detta motsvarar Editor-mönstret från del 7, men används systematiskt för en testsvit.

### 4. Utvärderingsdriven iterationsloop

![Utvärderingsdriven iterationsloop](../../../images/eval-loop-flowchart.svg)

---

## Förutsättningar

| Krav | Detaljer |
|-------------|---------|
| **Foundry Local SDK** | Exemplen använder SDK:t direkt. Det är valfritt att installera Foundry Local CLI. De hämtar `phi-3.5-mini` modellen om den inte redan finns i cacheminnet, så se till att du har internetåtkomst och tillräckligt med diskutrymme vid den första körningen. |
| **Plattform som stöds** | Windows 11, version 24H2 (version 26100) eller senare; SDK:t stöder även macOS och Linux på arkitekturer som stöds. Se [referensen för Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) för plattformsinformation. |
| **Språkkörmiljö** | Använd körmiljön för det spår du har valt: **Python 3.11–3.14**, **Node.js 22 eller senare**, eller **.NET 10 SDK**. |
| **Genomförda** | [Del 5: Enskilda agenter](part5-single-agents.md) och [Del 6: Arbetsflöden med flera agenter](part6-multi-agent-workflows.md) |

---

## Laborationsövningar

### Övning 1 – Kör utvärderingsramverket

Workshopen innehåller ett komplett utvärderingsexempel som testar en Foundry Local-agent mot en gulddatamängd med frågor om Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Konfigurera:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Kör:**
```bash
python foundry-local-eval.py
```

**Vad händer:**
1. Ansluter till Foundry Local och läser in modellen
2. Definierar en gulddatamängd med 5 testfall (frågor om Zava-produkter)
3. Kör två promptvarianter mot varje testfall
4. Poängsätter varje svar med **regelbaserade kontroller** (längd, nyckelord, format)
5. Poängsätter varje svar med **LLM som domare** (samma modell bedömer kvaliteten på en skala från 1 till 5)
6. Skriver ut ett poängkort som jämför de två promptvarianterna

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Konfigurera:**
```bash
cd javascript
npm install
```

**Kör:**
```bash
node foundry-local-eval.mjs
```

**Samma utvärderingspipeline:** gulddatamängd, dubbla promptrundor, regelbaserad poängsättning + LLM-poängsättning, poängkort.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Konfigurera:**
```bash
cd csharp
dotnet restore
```

**Kör:**
```bash
dotnet run eval
```

**Samma utvärderingspipeline:** gulddatamängd, dubbla promptrundor, regelbaserad poängsättning + LLM-poängsättning, poängkort.

</details>

---

### Övning 2 – Förstå gulddatamängden

Granska testfallen som definieras i utvärderingsexemplet. Varje testfall har:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Frågor att fundera över:**
1. Varför är de förväntade värdena **nyckelord** i stället för hela meningar?
2. Hur många testfall behöver du för en tillförlitlig utvärdering?
3. Vilka kategorier skulle du lägga till för din egen applikation?

---

### Övning 3 – Förstå regelbaserad poängsättning kontra LLM som domare

Utvärderingsramverket använder **två poängsättningslager**:

#### Regelbaserade kontroller (snabba, deterministiska)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM som domare (nyanserade, kvalitativa)

Samma lokala modell fungerar som domare med en strukturerad bedömningsmall:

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

**Frågor att fundera över:**
1. När skulle du lita mer på regelbaserade kontroller än på en LLM som domare?
2. Kan en modell tillförlitligt bedöma sina egna utdata? Vilka begränsningar finns?
3. Hur står sig detta i jämförelse med Editor-agentmönstret från del 7?

---

### Övning 4 – Jämför promptvarianter

Exemplet kör **två promptvarianter** mot samma testfall:

| Variant | Stil på systemprompten |
|---------|-------------------|
| **Baslinje** | Generisk: ”Du är en hjälpsam assistent” |
| **Specialiserad** | Detaljerad: ”Du är en Zava DIY-expert som rekommenderar specifika produkter och ger stegvisa instruktioner” |

Efter körningen visas ett poängkort som liknar följande:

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

Dessa siffror är illustrativa och inte förväntade resultat. Om domaren returnerar ett JSON-tal från 1 till 5 i stället för det begärda objektet, registrerar exemplen poängen utan motivering. De flaggar även ett svar som inte är JSON och innehåller en enda märkt poäng eller en poäng på första raden. Andra ogiltiga svar avbryter utvärderingen i stället för att hitta på en poäng. En slutförd körning garanterar inte att en senare körning slutförs eller ger samma poäng. Poäng bevisar inte att svaren är faktamässigt korrekta, så granska svaren och jämför dem med tillförlitliga källor.

**Övningar:**
1. Kör utvärderingen och anteckna poängen för varje variant
2. Gör den specialiserade prompten ännu mer specifik. Förbättras poängen?
3. Lägg till en tredje promptvariant och jämför alla tre.
4. Prova att ändra modellaliaset (t.ex. `phi-4-mini` jämfört med `phi-3.5-mini`) och jämför resultaten.

---

### Övning 5 – Tillämpa utvärdering på din egen agent

Använd utvärderingsramverket som mall för dina egna agenter:

1. **Definiera din gulddatamängd**: skriv 5 till 10 testfall med förväntade nyckelord.
2. **Skriv systemprompten**: agentinstruktionerna som du vill testa.
3. **Kör utvärderingen**: och få baslinjepoäng.
4. **Iterera**: justera prompten, kör igen och jämför.
5. **Ange en tröskel**: t.ex. ”driftsätt inte om den sammanlagda poängen är lägre än 0,75”.

---

### Övning 6 – Koppling till Zava Editor-mönstret

Gå tillbaka till Editor-agenten i Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Detta är **samma koncept** som LLM-som-domare i del 8, men inbäddat i produktionspipelinen i stället för i en offline-testsvit. Båda mönstren:

- Använder strukturerad JSON-utdata från modellen.
- Tillämpar kvalitetskriterier som definieras i systemprompten.
- Fattar ett godkänn/eller underkänn-beslut.

**Skillnaden:** Editorn körs i produktion (vid varje förfrågan). Utvärderingsramverket körs under utvecklingen (innan du driftsätter).

---

## Viktigaste lärdomarna

| Begrepp | Lärdom |
|---------|----------|
| **Gulddatamängder** | Samla testfall tidigt; de är dina regressionstester för AI |
| **Regelbaserade kontroller** | Snabba, deterministiska och fångar upp uppenbara fel (längd, nyckelord, format) |
| **LLM som domare** | Nyanserad kvalitetspoängsättning med samma lokala modell |
| **Jämförelse av prompter** | Kör flera varianter mot samma testsvit för att välja den bästa |
| **Fördel med lokal körning** | Alla utvärderingskörningar sker lokalt: inga API-kostnader, inga hastighetsbegränsningar, inga data lämnar din dator |
| **Utvärdera innan driftsättning** | Ange kvalitetsgränser och villkora releaser på utvärderingspoäng |

---

## Nästa steg

- **Skala upp**: Lägg till fler testfall och kategorier i gulddatamängden.
- **Automatisera**: Integrera utvärdering i din CI/CD-pipeline.
- **Avancerade domare**: Använd en större modell som domare när du testar utdata från en mindre modell.
- **Följ utvecklingen över tid**: Spara utvärderingsresultat så att du kan jämföra olika prompt- och modellversioner.

---

## Nästa laboration

Fortsätt till [Del 9: Rösttranskribering med Whisper](part9-whisper-voice-transcription.md) för att utforska tal-till-text lokalt på enheten med Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->