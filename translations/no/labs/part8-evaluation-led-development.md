![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 8: Evalueringsstyrt utvikling med Foundry Local

> **Mål:** Bygg et evalueringsrammeverk som systematisk tester og poengsetter KI-agentene dine, ved å bruke den samme lokale modellen både som agenten som testes, og som dommer. Da kan du iterere på instruksjoner med trygghet før lansering.

## Hvorfor evalueringsstyrt utvikling?

Når du bygger KI-agenter, er «det ser omtrent riktig ut» ikke godt nok. **evalueringsstyrt utvikling** behandler agentresultater som kode: Du skriver tester først, måler kvaliteten og sender bare ut når resultatene når en terskel.

I Zava Creative Writer (del 7), **Editor-agenten** fungerer allerede som en enkel evaluator; den avgjør ACCEPT eller REVISE. Denne laben formaliserer mønsteret til et repeterbart evalueringsrammeverk som du kan bruke på enhver agent eller pipeline.

| Problem | Løsning |
|---------|----------|
| Endringer i instruksjoner svekker kvaliteten i det stille | **Et fasitdatasett** avdekker tilbakefall |
| «Fungerer på ett eksempel»-skjevhet | **Flere testtilfeller** avdekker randtilfeller |
| Subjektiv kvalitetsvurdering | **Regelbasert poengsetting + LLM som dommer** gir tallfestede resultater |
| Ingen måte å sammenligne instruksjonsvarianter på | **Sammenlignende evalueringskjøringer** med samlede poengsummer |

---

## Nøkkelbegreper

### 1. Fasitdatasett

Et **fasitdatasett** er et kuratert sett med testtilfeller og kjente forventede resultater. Hvert testtilfelle inneholder:

- **Inndata**: Instruksjonen eller spørsmålet som skal sendes til agenten
- **Forventet resultat**: Hva et korrekt svar eller svar av høy kvalitet bør inneholde (nøkkelord, struktur, fakta)
- **Kategori**: Gruppering for rapportering (f.eks. «faktisk nøyaktighet», «tone», «fullstendighet»)

### 2. Regelbaserte kontroller

Raske, deterministiske kontroller som ikke krever en LLM:

| Kontroll | Hva den tester |
|-------|--------------|
| **Lengdegrenser** | Svaret er ikke for kort (overfladisk) eller for langt (omstendelig) |
| **Påkrevde nøkkelord** | Svaret nevner forventede termer eller entiteter |
| **Formatvalidering** | JSON kan analyseres, Markdown-overskrifter er til stede |
| **Forbudt innhold** | Ingen hallusinerte merkenavn, ingen omtale av konkurrenter |

### 3. LLM som dommer

Bruk den **samme lokale modellen** til å vurdere sine egne resultater (eller resultater fra en annen instruksjonsvariant). Dommeren får følgende:

- Det opprinnelige spørsmålet
- Agentens svar
- Vurderingskriterier

Og returnerer en strukturert poengsum. Dette gjenspeiler Editor-mønsteret fra del 7, men anvendt systematisk på en hel testpakke.

### 4. Evalueringsdrevet itereringssløyfe

![Evalueringsdrevet itereringssløyfe](../../../images/eval-loop-flowchart.svg)

---

## Forutsetninger

| Krav | Detaljer |
|-------------|---------|
| **Foundry Local SDK** | Eksemplene bruker SDK-et direkte; det er valgfritt å installere Foundry Local CLI. De laster ned modellen `phi-3.5-mini` hvis den ikke allerede er hurtigbufret, så sørg for internettilgang og nok diskplass første gang du kjører dem. |
| **Plattformstøtte** | Windows 11, versjon 24H2 (bygg 26100) eller nyere; SDK-et støtter også macOS og Linux på støttede arkitekturer. Se [referansen for Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for plattformdetaljer. |
| **Språkkjøretid** | Bruk kjøretiden for sporet du har valgt: **Python 3.11–3.14**, **Node.js 22 eller nyere**, eller **.NET 10 SDK**. |
| **Fullført** | [Del 5: Enkeltagenter](part5-single-agents.md) og [Del 6: Arbeidsflyter med flere agenter](part6-multi-agent-workflows.md) |

---

## Labøvelser

### Øvelse 1 – Kjør evalueringsrammeverket

Workshopen inneholder et komplett evalueringseksempel som tester en Foundry Local-agent mot et fasitdatasett med spørsmål om Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Oppsett:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Kjør:**
```bash
python foundry-local-eval.py
```

**Hva skjer:**
1. Kobler til Foundry Local og laster inn modellen
2. Definerer et fasitdatasett med 5 testtilfeller (spørsmål om Zava-produkter)
3. Kjører to instruksjonsvarianter mot hvert testtilfelle
4. Poengsetter hvert svar med **regelbaserte kontroller** (lengde, nøkkelord, format)
5. Poengsetter hvert svar med **LLM som dommer** (den samme modellen vurderer kvaliteten fra 1 til 5)
6. Skriver ut en poengoversikt som sammenligner de to instruksjonsvariantene

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Oppsett:**
```bash
cd javascript
npm install
```

**Kjør:**
```bash
node foundry-local-eval.mjs
```

**Samme evalueringspipeline:** fasitdatasett, to instruksjonskjøringer, regelbasert poengsetting + LLM-poengsetting, poengoversikt.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Oppsett:**
```bash
cd csharp
dotnet restore
```

**Kjør:**
```bash
dotnet run eval
```

**Samme evalueringspipeline:** fasitdatasett, to instruksjonskjøringer, regelbasert poengsetting + LLM-poengsetting, poengoversikt.

</details>

---

### Øvelse 2 – Forstå fasitdatasettet

Undersøk testtilfellene som er definert i evalueringseksempelet. Hvert testtilfelle har:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Spørsmål til refleksjon:**
1. Hvorfor er de forventede verdiene **nøkkelord** i stedet for hele setninger?
2. Hvor mange testtilfeller trenger du for en pålitelig evaluering?
3. Hvilke kategorier ville du lagt til for din egen applikasjon?

---

### Øvelse 3 – Forstå regelbasert poengsetting kontra LLM som dommer

Evalueringsrammeverket bruker **to poengsettingslag**:

#### Regelbaserte kontroller (raske, deterministiske)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM som dommer (nyanserte, kvalitative)

Den samme lokale modellen fungerer som dommer med en strukturert vurderingsrubrikk:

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

**Spørsmål til refleksjon:**
1. Når ville du stolt mer på regelbaserte kontroller enn på LLM som dommer?
2. Kan en modell pålitelig vurdere sitt eget resultat? Hva er begrensningene?
3. Hvordan sammenlignes dette med Editor-agentmønsteret fra del 7?

---

### Øvelse 4 – Sammenlign instruksjonsvarianter

Eksempelet kjører **to instruksjonsvarianter** mot de samme testtilfellene:

| Variant | Stil på systeminstruksjonen |
|---------|-------------------|
| **Grunnlinje** | Generisk: «Du er en hjelpsom assistent» |
| **Spesialisert** | Detaljert: «Du er en Zava DIY-ekspert som anbefaler bestemte produkter og gir veiledning trinn for trinn» |

Etter kjøringen ser du en poengoversikt som denne:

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

Disse tallene er kun illustrative og er ikke forventede resultater. Hvis dommeren returnerer et JSON-tall fra 1 til 5 i stedet for det forespurte objektet, registrerer eksemplene poengsummen uten begrunnelse. De flagger også et svar som ikke er JSON, men som inneholder én merket poengsum eller en poengsum på første linje. Andre ugyldige svar avbryter evalueringen i stedet for at det diktes opp en poengsum. En fullført kjøring garanterer ikke at en senere kjøring fullføres eller gir de samme poengsummene. Poengsummer er ikke bevis på faktisk nøyaktighet, så undersøk svarene og sammenlign dem med pålitelige kilder.

**Øvelser:**
1. Kjør evalueringen og noter poengsummene for hver variant
2. Gjør den spesialiserte instruksjonen enda mer spesifikk. Blir poengsummen bedre?
3. Legg til en tredje instruksjonsvariant og sammenlign alle tre.
4. Prøv å endre modellaliaset (f.eks. `phi-4-mini` mot `phi-3.5-mini`) og sammenlign resultatene.

---

### Øvelse 5 – Bruk evaluering på din egen agent

Bruk evalueringsrammeverket som mal for dine egne agenter:

1. **Definer fasitdatasettet ditt**: skriv 5 til 10 testtilfeller med forventede nøkkelord.
2. **Skriv systeminstruksjonen din**: agentinstruksjonene du vil teste.
3. **Kjør evalueringen**: og få grunnlinjepoengsummer.
4. **Iterer**: juster instruksjonen, kjør på nytt og sammenlign.
5. **Sett en terskel**: f.eks. «ikke lanser hvis den samlede poengsummen er under 0,75».

---

### Øvelse 6 – Kobling til Zava Editor-mønsteret

Se tilbake på Editor-agenten i Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Dette er **det samme konseptet** som LLM som dommer i del 8, men integrert i produksjonspipelinen i stedet for i en frakoblet testpakke. Begge mønstrene:

- Bruker strukturert JSON-utdata fra modellen.
- Anvender kvalitetskriterier definert i systeminstruksjonen.
- Tar en beslutning om/bestått eller ikke bestått.

**Forskjellen:** Editor kjører i produksjon (på hver forespørsel). Evalueringsrammeverket kjører under utvikling (før lansering).

---

## Viktig lærdom

| Konsept | Viktig lærdom |
|---------|----------|
| **Fasitdatasett** | Kurer testtilfeller tidlig; de er regresjonstestene dine for KI |
| **Regelbaserte kontroller** | Raske, deterministiske og fanger opp åpenbare feil (lengde, nøkkelord, format) |
| **LLM som dommer** | Nyansert kvalitetspoengsetting med den samme lokale modellen |
| **Sammenligning av instruksjoner** | Kjør flere varianter mot den samme testpakken for å velge den beste |
| **Fordeler med lokal kjøring** | All evaluering kjøres lokalt: ingen API-kostnader, ingen hastighetsbegrensninger, ingen data forlater maskinen din |
| **Evaluer før lansering** | Sett kvalitetsterskler og la evalueringspoengsummene avgjøre om utgivelser godkjennes |

---

## Neste steg

- **Skaler opp**: Legg til flere testtilfeller og kategorier i fasitdatasettet ditt.
- **Automatiser**: Integrer evaluering i CI-/og CD-pipelinen.
- **Avanserte dommere**: Bruk en større modell som dommer mens du tester resultatene fra en mindre modell.
- **Følg utviklingen over tid**: Lagre evalueringsresultater for å sammenligne ulike versjoner av instruksjoner og modeller.

---

## Neste lab

Fortsett til [Del 9: Transkribering av tale med Whisper](part9-whisper-voice-transcription.md) for å utforske tale-til-tekst på enheten med Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->