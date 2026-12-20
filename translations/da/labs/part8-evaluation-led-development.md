![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 8: Evalueringsdrevet udvikling med Foundry Local

> **Formål:** Byg et evalueringsframework, der systematisk tester og bedømmer dine AI-agenter ved at bruge den samme lokale model både som agenten, der testes, og som dommer, så du trygt kan iterere på prompts, før du sender dem ud.

## Hvorfor evalueringsdrevet udvikling?

Når du bygger AI-agenter, er "det ser nogenlunde rigtigt ud" ikke godt nok. **Evalueringsdrevet udvikling** behandler agentoutput som kode: Du skriver tests først, måler kvaliteten og sender kun løsningen ud, når resultaterne når en bestemt tærskel.

I Zava Creative Writer (del 7)fungerer **Editor-agenten** allerede som en letvægts-evaluator; den beslutter ACCEPT eller REVISE. Dette lab formaliserer det mønster til et gentageligt evalueringsframework, som du kan anvende på enhver agent eller pipeline.

| Problem | Løsning |
|---------|----------|
| Promptændringer forringer ubemærket kvaliteten | **Gulddatasæt** afslører tilbagefald |
| Bias mod "det virker på ét eksempel" | **Flere testtilfælde** afslører kanttilfælde |
| Subjektiv kvalitetsvurdering | **Regelbaseret scoring + LLM som dommer** giver tal |
| Ingen mulighed for at sammenligne promptvarianter | **Sideordnede evalueringskørsler** med samlede resultater |

---

## Centrale begreber

### 1. Gulddatasæt

Et **gulddatasæt** er et kurateret sæt testtilfælde med kendte forventede output. Hvert testtilfælde indeholder:

- **Input**: Prompten eller spørgsmålet, der skal sendes til agenten
- **Forventet output**: Det, et korrekt svar eller svar af høj kvalitet bør indeholde (nøgleord, struktur, fakta)
- **Kategori**: Gruppering til rapportering (f.eks. "faktuel nøjagtighed", "tone", "fuldstændighed")

### 2. Regelbaserede kontroller

Hurtige, deterministiske kontroller, der ikke kræver en LLM:

| Kontrol | Hvad den tester |
|-------|--------------|
| **Længdegrænser** | Svaret er ikke for kort (overfladisk) eller for langt (omstændeligt) |
| **Påkrævede nøgleord** | Svaret nævner forventede termer eller entiteter |
| **Formatvalidering** | JSON kan fortolkes, Markdown-overskrifter er til stede |
| **Forbudt indhold** | Ingen hallucinerede varemærker, ingen omtale af konkurrenter |

### 3. LLM som dommer

Brug den **samme lokale model** til at bedømme dens egne output (eller output fra en anden promptvariant). Dommeren modtager:

- Det oprindelige spørgsmål
- Agentens svar
- Bedømmelseskriterier

Og returnerer en struktureret score. Dette afspejler Editor-mønstret fra del 7, men anvendt systematisk på tværs af en testpakke.

### 4. Evalueringsdrevet iterationsloop

![Evalueringsdrevet iterationsloop](../../../images/eval-loop-flowchart.svg)

---

## Forudsætninger

| Krav | Detaljer |
|-------------|---------|
| **Foundry Local SDK** | Eksemplerne bruger SDK'et direkte; installation af Foundry Local CLI er valgfri. De downloader `phi-3.5-mini` hvis den ikke allerede er cachelagret, så sørg for internetadgang og tilstrækkelig diskplads ved første kørsel. |
| **Understøttet platform** | Windows 11, version 24H2 (build 26100) eller nyere; SDK'et understøtter også macOS og Linux på understøttede arkitekturer. Se [referencen til Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for oplysninger om platforme. |
| **Sprogmiljø** | Brug sprogmiljøet til det valgte spor: **Python 3.11–3.14**, **Node.js 22 eller nyere**, eller **.NET 10 SDK**. |
| **Gennemført** | [Del 5: Enkeltagenter](part5-single-agents.md) og [Del 6: Arbejdsgange med flere agenter](part6-multi-agent-workflows.md) |

---

## Labøvelser

### Øvelse 1 – Kør evalueringsframeworket

Workshoppen indeholder et komplet evalueringseksempel, der tester en Foundry Local-agent mod et gulddatasæt med Zava DIY-relaterede spørgsmål.

<details>
<summary><strong>🐍 Python</strong></summary>

**Konfiguration:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Kør:**
```bash
python foundry-local-eval.py
```

**Hvad sker der:**
1. Opretter forbindelse til Foundry Local og indlæser modellen
2. Definerer et gulddatasæt med 5 testtilfælde (spørgsmål om Zava-produkter)
3. Kører to promptvarianter mod hvert testtilfælde
4. Bedømmer hvert svar med **regelbaserede kontroller** (længde, nøgleord, format)
5. Bedømmer hvert svar med **LLM som dommer** (den samme model bedømmer kvaliteten fra 1 til 5)
6. Udskriver et scorekort, der sammenligner begge promptvarianter

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Konfiguration:**
```bash
cd javascript
npm install
```

**Kør:**
```bash
node foundry-local-eval.mjs
```

**Samme evalueringspipeline:** gulddatasæt, kørsler med to prompts, regelbaseret scoring + LLM-scoring, scorekort.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Konfiguration:**
```bash
cd csharp
dotnet restore
```

**Kør:**
```bash
dotnet run eval
```

**Samme evalueringspipeline:** gulddatasæt, kørsler med to prompts, regelbaseret scoring + LLM-scoring, scorekort.

</details>

---

### Øvelse 2 – Forstå gulddatasættet

Undersøg testtilfældene, der er defineret i evalueringseksemplet. Hvert testtilfælde har:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Spørgsmål til overvejelse:**
1. Hvorfor er de forventede værdier **nøgleord** i stedet for hele sætninger?
2. Hvor mange testtilfælde skal der til for at få en pålidelig evaluering?
3. Hvilke kategorier ville du tilføje til din egen applikation?

---

### Øvelse 3 – Forstå regelbaseret scoring kontra LLM som dommer

Evalueringsframeworket bruger **to scoringslag**:

#### Regelbaserede kontroller (hurtige, deterministiske)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM som dommer (nuancerede, kvalitative)

Den samme lokale model fungerer som dommer med en struktureret bedømmelsesrubrik:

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

**Spørgsmål til overvejelse:**
1. Hvornår ville du stole mere på regelbaserede kontroller end på en LLM som dommer?
2. Kan en model pålideligt bedømme sit eget output? Hvilke begrænsninger er der?
3. Hvordan er dette sammenlignet med Editor-agentmønstret fra del 7?

---

### Øvelse 4 – Sammenlign promptvarianter

Eksemplet kører **to promptvarianter** mod de samme testtilfælde:

| Variant | Systempromptens stil |
|---------|-------------------|
| **Grundlæggende** | Generisk: "Du er en hjælpsom assistent" |
| **Specialiseret** | Detaljeret: "Du er ekspert i Zava DIY, anbefaler specifikke produkter og giver trinvis vejledning" |

Efter kørslen får du vist et scorekort som dette:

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

Disse tal er illustrative og ikke forventede resultater. Hvis dommeren returnerer et JSON-tal fra 1 til 5 i stedet for det ønskede objekt, registrerer eksemplerne scoren uden begrundelse. De markerer også et svar, der ikke er JSON, men indeholder én mærket score eller en score på første linje. Andre ugyldige svar afbryder evalueringen i stedet for at opfinde en score. En gennemført kørsel garanterer ikke, at en senere kørsel afsluttes eller giver de samme scorer. Scorer er ikke bevis på faktuel nøjagtighed, så undersøg svarene, og sammenlign dem med pålidelige kilder.

**Øvelser:**
1. Kør evalueringen, og notér scorerne for hver variant
2. Gør den specialiserede prompt endnu mere specifik. Bliver scoren bedre?
3. Tilføj en tredje promptvariant, og sammenlign alle tre.
4. Prøv at ændre modelaliaset (f.eks. `phi-4-mini` mod `phi-3.5-mini`) og sammenlign resultaterne.

---

### Øvelse 5 – Anvend evaluering på din egen agent

Brug evalueringsframeworket som skabelon til dine egne agenter:

1. **Definer dit gulddatasæt**: skriv 5 til 10 testtilfælde med forventede nøgleord.
2. **Skriv din systemprompt**: de instruktioner til agenten, som du vil teste.
3. **Kør evalueringen**: få grundlæggende scorer.
4. **Iterer**: juster prompten, kør igen, og sammenlign.
5. **Sæt en tærskel**: f.eks. "send ikke ud, hvis den samlede score er under 0,75".

---

### Øvelse 6 – Forbindelse til Zava Editor-mønstret

Se tilbage på Editor-agenten i Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Dette er **det samme koncept** som LLM-som-dommer i del 8, men indlejret i produktionspipelinen i stedet for i en offline-testpakke. Begge mønstre:

- Bruger struktureret JSON-output fra modellen.
- Anvender kvalitetskriterier, der er defineret i systemprompten.
- Træffer en beslutning om bestået/eller ikke bestået.

**Forskellen:** Editoren kører i produktion (ved hver anmodning). Evalueringsframeworket kører under udviklingen (før du sender løsningen ud).

---

## Vigtigste pointer

| Begreb | Hovedpointe |
|---------|----------|
| **Gulddatasæt** | Kurater testtilfælde tidligt; de er dine regressionstests for AI |
| **Regelbaserede kontroller** | Hurtige, deterministiske og gode til at fange åbenlyse fejl (længde, nøgleord, format) |
| **LLM som dommer** | Nuanceret kvalitetsscorering med den samme lokale model |
| **Prompt-sammenligning** | Kør flere varianter mod den samme testpakke for at vælge den bedste |
| **Fordelen ved lokal kørsel** | Alle evalueringer køres lokalt: ingen API-omkostninger, ingen hastighedsgrænser, ingen data forlader din maskine |
| **Evaluér før udsendelse** | Sæt kvalitetstærskler, og beting udgivelser af evalueringsresultaterne |

---

## Næste skridt

- **Skalér op**: Tilføj flere testtilfælde og kategorier til dit gulddatasæt.
- **Automatisér**: Integrer evaluering i din CI/CD-pipeline.
- **Avancerede dommere**: Brug en større model som dommer, mens du tester output fra en mindre model.
- **Følg udviklingen over tid**: Gem evalueringsresultater, så du kan sammenligne på tværs af prompt- og modelversioner.

---

## Næste lab

Fortsæt til [Del 9: Transskription af tale med Whisper](part9-whisper-voice-transcription.md) for at udforske tale-til-tekst direkte på enheden med Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->