![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 8. dio: razvoj vođen evaluacijom uz Foundry Local

> **Cilj:** Izradite okvir za evaluaciju koji sustavno testira i ocjenjuje vaše AI agente, koristeći isti lokalni model i kao agenta koji se testira i kao suca, kako biste mogli pouzdano iterirati na promptovima prije isporuke.

## Zašto razvoj vođen evaluacijom?

Pri izradi AI agenata nije dovoljno da „izgleda otprilike dobro”. **Razvoj vođen evaluacijom** tretira izlaze agenata poput koda: najprije pišete testove, mjerite kvalitetu i isporučujete tek kada rezultati dosegnu zadani prag.

U Zava Creative Writeru (7. dio), **agent Editor** već djeluje kao jednostavan evaluator; odlučuje hoće li prihvatiti ili zatražiti izmjene. Ova radionica formalizira taj obrazac u ponovljiv okvir za evaluaciju koji možete primijeniti na bilo kojeg agenta ili cjevovod.

| Problem | Rješenje |
|---------|----------|
| Promjene prompta neprimjetno narušavaju kvalitetu | **Zlatni skup podataka** otkriva regresije |
| Pristranost „radi na jednom primjeru” | **Više testnih slučajeva** otkriva rubne slučajeve |
| Subjektivna procjena kvalitete | **Bodovanje na temelju pravila + LLM kao sudac** daje brojčane rezultate |
| Nema načina za usporedbu inačica prompta | **Usporedna pokretanja evaluacije** s ukupnim rezultatima |

---

## Ključni pojmovi

### 1. Zlatni skupovi podataka

Zlatni skup podataka **zlatni skup podataka** uređen je skup testnih slučajeva s poznatim očekivanim izlazima. Svaki testni slučaj uključuje:

- **Ulaz**: Prompt ili pitanje koje treba poslati agentu
- **Očekivani izlaz**: Što bi točan odgovor ili odgovor visoke kvalitete trebao sadržavati (ključne riječi, struktura, činjenice)
- **Kategorija**: Grupiranje za izvješćivanje (npr. „činjenična točnost”, „ton”, „potpunost”)

### 2. Provjere na temelju pravila

Brze, determinističke provjere za koje nije potreban LLM:

| Provjera | Što se testira |
|-------|--------------|
| **Ograničenja duljine** | Odgovor nije prekratak (površan) ni predug (razvučen) |
| **Obavezne ključne riječi** | Odgovor spominje očekivane pojmove ili entitete |
| **Provjera formata** | JSON se može parsirati, prisutna su zaglavlja Markdowna |
| **Zabranjeni sadržaj** | Nema izmišljenih naziva robnih marki ni spominjanja konkurenata |

### 3. LLM kao sudac

Upotrijebite **isti lokalni model** za ocjenjivanje vlastitih izlaza (ili izlaza druge inačice prompta). Sudac prima:

- Izvorno pitanje
- Odgovor agenta
- Kriteriji ocjenjivanja

i vraća strukturiranu ocjenu. To je slično obrascu s agentom Editor iz 7. dijela, ali se sustavno primjenjuje na cijeli skup testova.

### 4. Petlja iteracije vođene evaluacijom

![Petlja iteracije vođene evaluacijom](../../../images/eval-loop-flowchart.svg)

---

## Preduvjeti

| Zahtjev | Pojedinosti |
|-------------|---------|
| **Foundry Local SDK** | Primjeri izravno upotrebljavaju SDK; instalacija Foundry Local CLI-ja nije obavezna. Preuzimaju model `phi-3.5-mini` ako još nije u predmemoriji, stoga pri prvom pokretanju omogućite pristup internetu i osigurajte dovoljno prostora na disku. |
| **Podržana platforma** | Windows 11, verzija 24H2 (međuverzija 26100) ili novija; SDK podržava i macOS i Linux na podržanim arhitekturama. Pogledajte [referentnu dokumentaciju za Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) za pojedinosti o platformama. |
| **Okruženje za izvođenje** | Upotrijebite okruženje za izvođenje odgovarajuće odabranoj stazi: **Python 3.11–3.14**, **Node.js 22 ili noviji**, ili **.NET 10 SDK**. |
| **Dovršeno** | [5. dio: Pojedinačni agenti](part5-single-agents.md) i [6. dio: Višeagentski tijekovi rada](part6-multi-agent-workflows.md) |

---

## Vježbe

### Vježba 1 – Pokrenite okvir za evaluaciju

Radionica uključuje cjelovit primjer evaluacije koji testira agenta Foundry Local na zlatnom skupu podataka s pitanjima o proizvodima Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Postavljanje:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Pokretanje:**
```bash
python foundry-local-eval.py
```

**Što se događa:**
1. Povezuje se s Foundry Localom i učitava model
2. Definira zlatni skup podataka s 5 testnih slučajeva (pitanja o proizvodima Zava)
3. Pokreće dvije inačice prompta za svaki testni slučaj
4. Ocjenjuje svaki odgovor pomoću **provjera na temelju pravila** (duljina, ključne riječi, format)
5. Ocjenjuje svaki odgovor pomoću **LLM-a kao suca** (isti model ocjenjuje kvalitetu ocjenom od 1 do 5)
6. Ispisuje preglednu tablicu rezultata za usporedbu obiju inačica prompta

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Postavljanje:**
```bash
cd javascript
npm install
```

**Pokretanje:**
```bash
node foundry-local-eval.mjs
```

**Isti cjevovod za evaluaciju:** zlatni skup podataka, dvije izvedbe prompta, bodovanje na temelju pravila + LLM-a, pregled rezultata.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Postavljanje:**
```bash
cd csharp
dotnet restore
```

**Pokretanje:**
```bash
dotnet run eval
```

**Isti cjevovod za evaluaciju:** zlatni skup podataka, dvije izvedbe prompta, bodovanje na temelju pravila + LLM-a, pregled rezultata.

</details>

---

### Vježba 2 – Upoznajte zlatni skup podataka

Pregledajte testne slučajeve definirane u primjeru evaluacije. Svaki testni slučaj ima:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Pitanja za razmatranje:**
1. Zašto su očekivane vrijednosti **ključne riječi** umjesto cijelih rečenica?
2. Koliko vam je testnih slučajeva potrebno za pouzdanu evaluaciju?
3. Koje biste kategorije dodali za vlastitu aplikaciju?

---

### Vježba 3 – Upoznajte bodovanje na temelju pravila i LLM-a kao suca

Okvir za evaluaciju upotrebljava **dva sloja bodovanja**:

#### Provjere na temelju pravila (brze, determinističke)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM kao sudac (nijansirane, kvalitativne)

Isti lokalni model djeluje kao sudac prema strukturiranoj rubrici:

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

**Pitanja za razmatranje:**
1. Kada biste se više pouzdali u provjere na temelju pravila nego u LLM kao suca?
2. Može li model pouzdano prosuđivati vlastiti izlaz? Koja su ograničenja?
3. Kako se to uspoređuje s obrascem agenta Editor iz 7. dijela?

---

### Vježba 4 – Usporedite inačice prompta

Primjer pokreće **dvije inačice prompta** na istim testnim slučajevima:

| Inačica | Stil sistemskog prompta |
|---------|-------------------|
| **Osnovna** | Općenit: „Ti si koristan asistent” |
| **Specijalizirana** | Detaljan: „Ti si stručnjak za Zava DIY koji preporučuje određene proizvode i daje upute korak po korak” |

Nakon pokretanja prikazat će vam se pregled rezultata poput ovog:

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

Ovi su brojevi ilustrativni i ne predstavljaju očekivane rezultate. Ako sudac vrati JSON broj od 1 do 5 umjesto traženog objekta, primjeri bilježe ocjenu bez obrazloženja. Također označavaju neispravan odgovor koji nije u JSON-u, a sadrži jednu označenu ocjenu ili ocjenu u prvom retku. Ostali nevaljani odgovori prekidaju evaluaciju umjesto da se izmisli ocjena. Dovršeno pokretanje ne jamči da će kasnije pokretanje završiti ni dati iste ocjene. Ocjene ne dokazuju činjeničnu točnost, stoga pregledajte odgovore i usporedite ih s pouzdanim izvorima.

**Vježbe:**
1. Pokrenite evaluaciju i zabilježite ocjene za svaku inačicu
2. Učinite specijalizirani prompt još konkretnijim. Poboljšava li se ocjena?
3. Dodajte treću inačicu prompta i usporedite sve tri.
4. Pokušajte promijeniti pseudonim modela (npr. `phi-4-mini` naspram `phi-3.5-mini`) i usporedite rezultate.

---

### Vježba 5 – Primijenite evaluaciju na vlastitog agenta

Upotrijebite okvir za evaluaciju kao predložak za vlastite agente:

1. **Definirajte zlatni skup podataka**: napišite 5 do 10 testnih slučajeva s očekivanim ključnim riječima.
2. **Napišite sistemski prompt**: upute za agenta koje želite testirati.
3. **Pokrenite evaluaciju**: dobijte početne ocjene.
4. **Iterirajte**: prilagodite prompt, ponovno pokrenite evaluaciju i usporedite rezultate.
5. **Postavite prag**: npr. „ne isporučivati ako je ukupna ocjena manja od 0,75”.

---

### Vježba 6 – Poveznica s obrascem Zava Editor

Prisjetite se agenta Editor iz Zava Creative Writera (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

To je **isti koncept** kao LLM kao sudac iz 8. dijela, ali ugrađen u produkcijski cjevovod, a ne u izvanmrežni skup testova. Oba obrasca:

- Upotrebljavaju strukturirani JSON izlaz modela.
- Primjenjuju kriterije kvalitete definirane u sistemskom promptu.
- Donose odluku/prolaz/pad.

**Razlika:** Editor se izvodi u produkciji (pri svakom zahtjevu). Okvir za evaluaciju izvodi se tijekom razvoja (prije isporuke).

---

## Ključne pouke

| Pojam | Pouka |
|---------|----------|
| **Zlatni skupovi podataka** | Rano prikupite testne slučajeve; oni su vaši regresijski testovi za AI |
| **Provjere na temelju pravila** | Brze su, determinističke i otkrivaju očite pogreške (duljina, ključne riječi, format) |
| **LLM kao sudac** | Nijansirano ocjenjivanje kvalitete pomoću istog lokalnog modela |
| **Usporedba promptova** | Pokrenite više inačica na istom skupu testova kako biste odabrali najbolju |
| **Prednost rada na uređaju** | Sve se evaluacije izvode lokalno: bez troškova API-ja, bez ograničenja broja zahtjeva i bez slanja podataka s vašeg računala |
| **Evaluacija prije isporuke** | Postavite pragove kvalitete i uvjetujte izdanja rezultatima evaluacije |

---

## Sljedeći koraci

- **Proširite**: Dodajte još testnih slučajeva i kategorija u zlatni skup podataka.
- **Automatizirajte**: Integrirajte evaluaciju u svoj CI/CD cjevovod.
- **Napredni suci**: Upotrijebite veći model kao suca dok testirate izlaz manjeg modela.
- **Pratite s vremenom**: Spremite rezultate evaluacije kako biste ih usporedili među inačicama prompta i modela.

---

## Sljedeća radionica

Nastavite na [9. dio: Transkripcija govora uz Whisper](part9-whisper-voice-transcription.md) kako biste istražili pretvorbu govora u tekst na uređaju pomoću Foundry Local SDK-a.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->