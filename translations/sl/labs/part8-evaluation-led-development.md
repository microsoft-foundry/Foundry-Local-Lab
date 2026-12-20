![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 8. del: Razvoj na podlagi vrednotenja s Foundry Local

> **Cilj:** Zgradite ogrodje za vrednotenje, ki sistematično preizkuša in ocenjuje vaše agente umetne inteligence. Za agenta, ki ga preizkušate, in ocenjevalca uporabite isti lokalni model, da boste lahko samozavestno izboljševali pozive, preden rešitev uvedete v produkcijo.

## Zakaj razvoj na podlagi vrednotenja?

Pri izdelavi agentov umetne inteligence »videti je dovolj dobro« ne zadostuje. **Razvoj na podlagi vrednotenja** obravnava izhode agentov kot kodo: najprej napišete teste, izmerite kakovost in rešitev uvedete šele, ko rezultati dosežejo določeni prag.

V Zava Creative Writer (7. delu), **agent Editor** že deluje kot lahek ocenjevalec; odloči se za ACCEPT ali REVISE. Ta laboratorijska vaja ta vzorec formalizira v ponovljivo ogrodje za vrednotenje, ki ga lahko uporabite za katerega koli agenta ali cevovod.

| Težava | Rešitev |
|---------|----------|
| Spremembe pozivov neopazno poslabšajo kakovost | **Zlati nabor podatkov** zazna nazadovanje |
| Pristranskost »deluje na enem primeru« | **Več testnih primerov** razkrije robne primere |
| Subjektivno ocenjevanje kakovosti | **Ocenjevanje na podlagi pravil + LLM kot ocenjevalec** zagotavlja številčne rezultate |
| Ni načina za primerjavo različic pozivov | **Vzporedni zagoni vrednotenja** s skupnimi rezultati |

---

## Ključni pojmi

### 1. Zlati nabori podatkov

Zlati nabor podatkov **zlati nabor podatkov** je kuriran nabor testnih primerov z znanimi pričakovanimi izhodi. Vsak testni primer vključuje:

- **Vhod**: Poziv ali vprašanje, ki ga pošljete agentu
- **Pričakovani izhod**: Kaj mora vsebovati pravilen ali kakovosten odgovor (ključne besede, struktura, dejstva)
- **Kategorija**: Razvrščanje za poročanje (npr. »faktografska točnost«, »ton«, »celovitost«)

### 2. Preverjanja na podlagi pravil

Hitra, deterministična preverjanja, za katera ne potrebujete LLM:

| Preverjanje | Kaj preverja |
|-------|--------------|
| **Omejitve dolžine** | Odgovor ni prekratek (površen) ali predolg (razvlečen) |
| **Obvezne ključne besede** | Odgovor vsebuje pričakovane izraze ali entitete |
| **Preverjanje oblike** | JSON je mogoče razčleniti, prisotni so naslovi Markdown |
| **Prepovedana vsebina** | Brez izmišljenih imen blagovnih znamk in omemb konkurentov |

### 3. LLM kot ocenjevalec

Uporabite **isti lokalni model** za ocenjevanje njegovih lastnih izhodov (ali izhodov druge različice poziva). Ocenjevalec prejme:

- Izvirno vprašanje
- Odgovor agenta
- Merila ocenjevanja

Nato vrne strukturirano oceno. To posnema vzorec agenta Editor iz 7. dela, vendar ga sistematično uporablja za celoten nabor testov.

### 4. Zanka iteracij na podlagi vrednotenja

![Zanka iteracij na podlagi vrednotenja](../../../images/eval-loop-flowchart.svg)

---

## Predpogoji

| Zahteva | Podrobnosti |
|-------------|---------|
| **SDK Foundry Local** | Vzorci neposredno uporabljajo SDK; namestitev CLI-ja Foundry Local ni obvezna. Vzorci prenesejo `phi-3.5-mini` datoteke, če še niso v predpomnilniku, zato pri prvem zagonu zagotovite dostop do interneta in dovolj prostora na disku. |
| **Podprta platforma** | Windows 11, različica 24H2 (gradnja 26100) ali novejša; SDK podpira tudi macOS in Linux na podprtih arhitekturah. Glejte [referenco za SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) za podrobnosti o platformah. |
| **Izvajalno okolje** | Uporabite izvajalno okolje za izbrano pot: **Python 3.11–3.14**, **Node.js 22 ali novejši**, ali **..NET 10 SDK**. |
| **Dokončana** | [5. del: Posamezni agenti](part5-single-agents.md) in [6. del: Poteki dela z več agenti](part6-multi-agent-workflows.md) |

---

## Laboratorijske vaje

### Vaja 1 – Zagon ogrodja za vrednotenje

Delavnica vključuje celoten primer vrednotenja, ki preizkusi agenta Foundry Local z zlatim naborom vprašanj o izdelkih Zava za domače mojstre.

<details>
<summary><strong>🐍 Python</strong></summary>

**Nastavitev:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Zagon:**
```bash
python foundry-local-eval.py
```

**Kaj se zgodi:**
1. Poveže se s Foundry Local in naloži model
2. Določi zlati nabor podatkov s 5 testnimi primeri (vprašanja o izdelkih Zava)
3. Zažene dve različici poziva za vsak testni primer
4. Vsak odgovor oceni s **preverjanji na podlagi pravil** (dolžina, ključne besede, oblika)
5. Vsak odgovor oceni z **LLM kot ocenjevalcem** (isti model oceni kakovost z oceno od 1 do 5)
6. Izpiše preglednico z rezultati za primerjavo obeh različic poziva

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Nastavitev:**
```bash
cd javascript
npm install
```

**Zagon:**
```bash
node foundry-local-eval.mjs
```

**Enak cevovod vrednotenja:** zlati nabor podatkov, dva zagona pozivov, ocenjevanje na podlagi pravil + ocenjevanje z LLM, preglednica z rezultati.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Nastavitev:**
```bash
cd csharp
dotnet restore
```

**Zagon:**
```bash
dotnet run eval
```

**Enak cevovod vrednotenja:** zlati nabor podatkov, dva zagona pozivov, ocenjevanje na podlagi pravil + ocenjevanje z LLM, preglednica z rezultati.

</details>

---

### Vaja 2 – Razumevanje zlatega nabora podatkov

Oglejte si testne primere, določene v vzorcu za vrednotenje. Vsak testni primer ima:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Vprašanja za razmislek:**
1. Zakaj so pričakovane vrednosti **ključne besede** in ne celotni stavki?
2. Koliko testnih primerov potrebujete za zanesljivo vrednotenje?
3. Katere kategorije bi dodali za svojo aplikacijo?

---

### Vaja 3 – Razumevanje ocenjevanja na podlagi pravil in z LLM kot ocenjevalcem

Ogrodje za vrednotenje uporablja **dve ravni ocenjevanja**:

#### Preverjanja na podlagi pravil (hitra, deterministična)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM kot ocenjevalec (niansirana, kvalitativna)

Isti lokalni model deluje kot ocenjevalec z uporabo strukturirane ocenjevalne lestvice:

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

**Vprašanja za razmislek:**
1. Kdaj bi bolj zaupali preverjanjem na podlagi pravil kot LLM-ju kot ocenjevalcu?
2. Ali lahko model zanesljivo oceni svoj lastni izhod? Kakšne so omejitve?
3. Kako se to primerja z vzorcem agenta Editor iz 7. dela?

---

### Vaja 4 – Primerjava različic pozivov

Primer zažene **dve različici poziva** za iste testne primere:

| Različica | Slog sistemskega poziva |
|---------|-------------------|
| **Osnovna** | Splošno: »Ste koristen pomočnik« |
| **Specializirana** | Podrobno: »Ste strokovnjak za domača opravila pri Zava, ki priporoča določene izdelke in poda navodila po korakih« |

Po zagonu boste videli preglednico z rezultati, podobno tej:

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

Te številke so ponazorilne in ne predstavljajo pričakovanih rezultatov. Če ocenjevalec namesto zahtevanega objekta vrne število JSON od 1 do 5, vzorci zabeležijo oceno brez utemeljitve. Označijo tudi neveljaven odgovor, ki ni JSON in vsebuje eno samo označeno oceno ali oceno v prvi vrstici. Drugi neveljavni odgovori ustavijo vrednotenje, namesto da bi si izmislili oceno. Dokončan zagon ne zagotavlja, da se bo poznejši zagon končal ali ustvaril enake rezultate. Rezultati niso dokaz faktografske točnosti, zato preglejte odgovore in jih primerjajte z zaupanja vrednimi viri.

**Vaje:**
1. Zaženite vrednotenje in zabeležite rezultate za vsako različico
2. Spremenite specializirani poziv, da bo še bolj specifičen. Se rezultat izboljša?
3. Dodajte tretjo različico poziva in primerjajte vse tri.
4. Poskusite spremeniti vzdevek modela (npr. `phi-4-mini` proti `phi-3.5-mini`) in primerjajte rezultate.

---

### Vaja 5 – Uporaba vrednotenja za lastnega agenta

Ogrodje za vrednotenje uporabite kot predlogo za svoje agente:

1. **Določite zlati nabor podatkov**: napišite 5 do 10 testnih primerov s pričakovanimi ključnimi besedami.
2. **Napišite sistemski poziv**: navodila za agenta, ki jih želite preizkusiti.
3. **Zaženite vrednotenje**: in pridobite osnovne rezultate.
4. **Izboljšujte**: prilagodite poziv, znova zaženite vrednotenje in primerjajte.
5. **Določite prag**: npr. »ne uvedite v produkcijo, če je skupna ocena nižja od 0,75«.

---

### Vaja 6 – Povezava z vzorcem Zava Editor

Oglejte si agenta Editor v Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

To je **isti koncept** kot LLM kot ocenjevalec v 8. delu, vendar vdelan v produkcijski cevovod namesto v nabor testov brez povezave. Oba vzorca:

- uporabljata strukturiran izhod JSON modela.
- uporabljata merila kakovosti, določena v sistemskem pozivu.
- sprejmeta odločitev/uspešno/neuspešno.

**Razlika:** Urejevalnik deluje v produkciji (pri vsaki zahtevi). Ogrodje za vrednotenje deluje med razvojem (pred uvedbo v produkcijo).

---

## Ključne ugotovitve

| Pojem | Ključna ugotovitev |
|---------|----------|
| **Zlati nabori podatkov** | Zgodaj pripravite nabor testnih primerov; to so vaši regresijski testi za umetno inteligenco |
| **Preverjanja na podlagi pravil** | Hitra so, deterministična in zaznajo očitne napake (dolžina, ključne besede, oblika) |
| **LLM kot ocenjevalec** | Niansirano ocenjevanje kakovosti z uporabo istega lokalnega modela |
| **Primerjava pozivov** | Zaženite več različic za isti nabor testov in izberite najboljšo |
| **Prednost izvajanja v napravi** | Vse vrednotenje poteka lokalno: brez stroškov API-ja, omejitev števila zahtev ali pošiljanja podatkov z vaše naprave |
| **Vrednotenje pred uvedbo** | Določite pragove kakovosti in uvedbo novih izdaj pogojujte z rezultati vrednotenja |

---

## Naslednji koraki

- **Razširite**: Dodajte več testnih primerov in kategorij v zlati nabor podatkov.
- **Avtomatizirajte**: Vrednotenje vključite v svoj cevovod/CI/CD.
- **Napredni ocenjevalci**: Med preizkušanjem izhodov manjšega modela uporabite večji model kot ocenjevalca.
- **Spremljajte skozi čas**: Shranite rezultate vrednotenja, da jih boste lahko primerjali med različicami pozivov in modelov.

---

## Naslednja laboratorijska vaja

Nadaljujte z [9. delom: Prepisovanje govora z Whisper](part9-whisper-voice-transcription.md) in raziščite prepoznavanje govora v besedilo v napravi z uporabo SDK-ja Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->