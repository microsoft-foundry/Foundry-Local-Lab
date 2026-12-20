![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 8: Dezvoltare ghidată de evaluare cu Foundry Local

> **Obiectiv:** Construiți un cadru de evaluare care testează și punctează sistematic agenții AI, folosind același model local atât ca agent evaluat, cât și ca evaluator, astfel încât să puteți itera cu încredere asupra prompturilor înainte de lansare.

## De ce dezvoltare ghidată de evaluare?

Când construiți agenți AI, „pare destul de bine” nu este suficient. **Dezvoltarea ghidată de evaluare** tratează rezultatele agenților ca pe cod: scrieți mai întâi teste, măsurați calitatea și lansați doar când scorurile ating un prag.

În Zava Creative Writer (Partea 7), **agentul Editor** acționează deja ca un evaluator simplu; decide ACCEPT sau REVISE. Acest laborator formalizează acest tipar într-un cadru de evaluare repetabil, pe care îl puteți aplica oricărui agent sau flux de lucru.

| Problemă | Soluție |
|---------|----------|
| Modificările promptului degradează calitatea fără să vă dați seama | **Set de date de referință** detectează regresiile |
| Părtinirea „funcționează pe un singur exemplu” | **Mai multe cazuri de testare** dezvăluie cazurile-limită |
| Evaluare subiectivă a calității | **Punctare bazată pe reguli + LLM ca evaluator** oferă valori numerice |
| Nicio modalitate de a compara variantele de prompt | **Rulări de evaluare comparative** cu scoruri agregate |

---

## Concepte-cheie

### 1. Seturi de date de referință

Un **set de date de referință** este o colecție selectată de cazuri de testare cu rezultate așteptate cunoscute. Fiecare caz de testare include:

- **Intrare**: Promptul sau întrebarea trimisă agentului
- **Rezultat așteptat**: Ce ar trebui să conțină un răspuns corect sau de calitate (cuvinte-cheie, structură, fapte)
- **Categorie**: Grupare pentru raportare (de exemplu, „acuratețe factuală”, „ton”, „completitudine”)

### 2. Verificări bazate pe reguli

Verificări rapide și deterministe, care nu necesită un LLM:

| Verificare | Ce testează |
|-------|--------------|
| **Limite de lungime** | Răspunsul nu este prea scurt (superficial) sau prea lung (divagant) |
| **Cuvinte-cheie obligatorii** | Răspunsul menționează termenii sau entitățile așteptate |
| **Validarea formatului** | JSON-ul poate fi analizat, antetele Markdown sunt prezente |
| **Conținut interzis** | Fără nume de mărci inventate, fără menționarea concurenților |

### 3. LLM ca evaluator

Folosiți **același model local** pentru a-i evalua propriile rezultate (sau rezultatele unei alte variante de prompt). Evaluatorul primește:

- Întrebarea inițială
- Răspunsul agentului
- Criterii de evaluare

Și returnează un scor structurat. Acest lucru reproduce tiparul Editor din Partea 7, dar îl aplică sistematic întregii suite de teste.

### 4. Bucla de iterație ghidată de evaluare

![Bucla de iterație ghidată de evaluare](../../../images/eval-loop-flowchart.svg)

---

## Cerințe preliminare

| Cerință | Detalii |
|-------------|---------|
| **Foundry Local SDK** | Exemplele folosesc SDK-ul direct; instalarea Foundry Local CLI este opțională. Acestea descarcă `phi-3.5-mini` dacă nu sunt deja în memoria cache, așa că asigurați accesul la internet și suficient spațiu pe disc la prima rulare. |
| **Platformă acceptată** | Windows 11, versiunea 24H2 (compilarea 26100) sau o versiune ulterioară; SDK-ul acceptă și macOS și Linux pe arhitecturi compatibile. Consultați [documentația de referință Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) pentru detalii despre platforme. |
| **Mediu de execuție** | Folosiți mediul de execuție pentru pista aleasă: **Python 3.11–3.14**, **Node.js 22 sau o versiune ulterioară**, sau **..NET 10 SDK**. |
| **Finalizat** | [Partea 5: Agenți individuali](part5-single-agents.md) și [Partea 6: Fluxuri de lucru cu mai mulți agenți](part6-multi-agent-workflows.md) |

---

## Exerciții de laborator

### Exercițiul 1 - Rulați cadrul de evaluare

Atelierul include un exemplu complet de evaluare care testează un agent Foundry Local cu un set de date de referință cu întrebări despre Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Configurare:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Rulare:**
```bash
python foundry-local-eval.py
```

**Ce se întâmplă:**
1. Se conectează la Foundry Local și încarcă modelul
2. Definește un set de date de referință cu 5 cazuri de testare (întrebări despre produsele Zava)
3. Rulează două variante de prompt pentru fiecare caz de testare
4. Punctează fiecare răspuns cu **verificări bazate pe reguli** (lungime, cuvinte-cheie, format)
5. Punctează fiecare răspuns cu **LLM ca evaluator** (același model evaluează calitatea cu un scor de la 1 la 5)
6. Afișează un tabel de scoruri care compară cele două variante de prompt

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Configurare:**
```bash
cd javascript
npm install
```

**Rulare:**
```bash
node foundry-local-eval.mjs
```

**Același flux de evaluare:** set de date de referință, rulări cu două prompturi, punctare bazată pe reguli + LLM, tabel de scoruri.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Configurare:**
```bash
cd csharp
dotnet restore
```

**Rulare:**
```bash
dotnet run eval
```

**Același flux de evaluare:** set de date de referință, rulări cu două prompturi, punctare bazată pe reguli + LLM, tabel de scoruri.

</details>

---

### Exercițiul 2 - Înțelegeți setul de date de referință

Examinați cazurile de testare definite în exemplul de evaluare. Fiecare caz de testare are:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Întrebări de luat în considerare:**
1. De ce sunt valorile așteptate **cuvinte-cheie** și nu propoziții complete?
2. De câte cazuri de testare aveți nevoie pentru o evaluare fiabilă?
3. Ce categorii ați adăuga pentru propria aplicație?

---

### Exercițiul 3 - Înțelegeți punctarea bazată pe reguli versus LLM ca evaluator

Cadrul de evaluare folosește **două niveluri de punctare**:

#### Verificări bazate pe reguli (rapide, deterministe)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM ca evaluator (nuanțat, calitativ)

Același model local acționează ca evaluator, folosind o grilă structurată:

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

**Întrebări de luat în considerare:**
1. Când ați avea mai multă încredere în verificările bazate pe reguli decât în LLM ca evaluator?
2. Poate un model să-și evalueze în mod fiabil propriul rezultat? Care sunt limitările?
3. Cum se compară acest lucru cu tiparul agentului Editor din Partea 7?

---

### Exercițiul 4 - Comparați variantele de prompt

Exemplul rulează **două variante de prompt** pentru aceleași cazuri de testare:

| Variantă | Stilul promptului de sistem |
|---------|-------------------|
| **De bază** | Generic: „Ești un asistent util” |
| **Specializată** | Detaliat: „Ești un expert Zava DIY care recomandă produse concrete și oferă îndrumări pas cu pas” |

După rulare, veți vedea un tabel de scoruri precum acesta:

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

Aceste numere sunt orientative, nu reprezintă rezultate așteptate. Dacă evaluatorul returnează un număr JSON de la 1 la 5 în locul obiectului solicitat, exemplele înregistrează scorul fără explicații. De asemenea, semnalează un răspuns care nu este JSON, dar conține un singur scor etichetat sau un scor pe primul rând. Alte răspunsuri nevalide opresc evaluarea în loc să inventeze un scor. O rulare finalizată nu garantează că o rulare ulterioară se va încheia sau va produce aceleași scoruri. Scorurile nu dovedesc acuratețea factuală; inspectați răspunsurile și comparați-le cu surse de încredere.

**Exerciții:**
1. Rulați evaluarea și notați scorurile fiecărei variante
2. Modificați promptul specializat pentru a-l face și mai specific. Se îmbunătățește scorul?
3. Adăugați o a treia variantă de prompt și comparați-le pe toate trei.
4. Încercați să schimbați aliasul modelului (de exemplu, `phi-4-mini` față de `phi-3.5-mini`) și comparați rezultatele.

---

### Exercițiul 5 - Aplicați evaluarea propriului agent

Folosiți cadrul de evaluare ca șablon pentru propriii agenți:

1. **Definiți setul de date de referință**: scrieți între 5 și 10 cazuri de testare cu cuvinte-cheie așteptate.
2. **Scrieți promptul de sistem**: instrucțiunile agentului pe care doriți să-l testați.
3. **Rulați evaluarea**: obțineți scorurile de bază.
4. **Iterați**: ajustați promptul, rulați din nou și comparați.
5. **Stabiliți un prag**: de exemplu, „nu lansați dacă scorul combinat este sub 0,75”.

---

### Exercițiul 6 - Legătura cu tiparul Zava Editor

Revedeți agentul Editor din Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Acesta este **același concept** ca LLM-ul ca evaluator din Partea 8, dar integrat în fluxul de producție, în loc să fie într-o suită de teste offline. Ambele tipare:

- Folosesc rezultate JSON structurate de la model.
- Aplică criterii de calitate definite în promptul de sistem.
- Ia o decizie de/trecere/respingere.

**Diferența:** Editorul rulează în producție (la fiecare solicitare). Cadrul de evaluare rulează în timpul dezvoltării (înainte de lansare).

---

## Idei-cheie

| Concept | Concluzie |
|---------|----------|
| **Seturi de date de referință** | Selectați din timp cazurile de testare; acestea sunt testele de regresie pentru AI |
| **Verificări bazate pe reguli** | Rapide, deterministe și detectează erorile evidente (lungime, cuvinte-cheie, format) |
| **LLM ca evaluator** | Punctare nuanțată a calității, folosind același model local |
| **Compararea prompturilor** | Rulați mai multe variante pe aceeași suită de teste pentru a o alege pe cea mai bună |
| **Avantajul procesării pe dispozitiv** | Toate evaluările rulează local: fără costuri API, fără limite de solicitări, fără ca datele să părăsească dispozitivul |
| **Evaluare înainte de lansare** | Stabiliți praguri de calitate și condiționați lansările de scorurile evaluării |

---

## Pașii următori

- **Extindeți**: Adăugați mai multe cazuri de testare și categorii în setul de date de referință.
- **Automatizați**: Integrați evaluarea în fluxul CI/CD.
- **Evaluatori avansați**: Folosiți un model mai mare ca evaluator în timp ce testați rezultatul unui model mai mic.
- **Urmăriți evoluția în timp**: Salvați rezultatele evaluărilor pentru a le compara între versiunile prompturilor și ale modelelor.

---

## Următorul laborator

Continuați cu [Partea 9: Transcriere vocală cu Whisper](part9-whisper-voice-transcription.md) pentru a explora conversia vorbirii în text pe dispozitiv, folosind Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->