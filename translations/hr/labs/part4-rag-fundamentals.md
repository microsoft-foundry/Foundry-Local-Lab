![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 4. dio: Izrada RAG aplikacije uz Foundry Local

## Pregled

Veliki jezični modeli moćni su, ali znaju samo ono što je bilo u njihovim podacima za treniranje. **Generiranje potpomognuto dohvatom (RAG)** rješava taj problem tako što modelu u trenutku upita daje relevantan kontekst dohvaćen iz vaših dokumenata, baza podataka ili baza znanja.

U ovoj ćete vježbi izraditi cjelovit RAG cjevovod koji se izvršava **u potpunosti na vašem uređaju** uz Foundry Local. Bez usluga u oblaku, vektorskih baza podataka i API-ja za ugrađivanja – samo lokalni dohvat i lokalni model.

## Ciljevi učenja

Na kraju ove vježbe moći ćete:

- Objasniti što je RAG i zašto je važan za aplikacije umjetne inteligencije
- Izraditi lokalnu bazu znanja iz tekstualnih dokumenata
- Implementirati jednostavnu funkciju dohvaćanja za pronalaženje relevantnog konteksta
- Sastaviti sistemski upit koji utemeljuje model na dohvaćenim činjenicama
- Pokrenuti cijeli cjevovod Dohvati → Proširi → Generiraj na uređaju
- Razumjeti kompromise između jednostavnog dohvaćanja po ključnim riječima i vektorskog pretraživanja

---

## Preduvjeti

- Dovršite [3. dio: Korištenje Foundry Local SDK-a s OpenAI-jem](part3-sdk-and-apis.md)
- Instaliran Foundry Local CLI i `phi-3.5-mini` preuzet model

---

## Pojam: Što je RAG?

Bez RAG-a, LLM može odgovarati samo na temelju podataka za treniranje – koji mogu biti zastarjeli, nepotpuni ili ne sadržavati vaše privatne informacije:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Uz RAG najprije **dohvaćate** relevantne dokumente, a zatim **proširujete** upit tim kontekstom prije **generiranja** odgovora:

![RAG cjevovod](../../../translated_images/hr/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Ključna je ideja sljedeća: **model ne mora „znati” odgovor; dovoljno je da pročita prave dokumente.**

---

## Vježbe

### Vježba 1: Upoznajte bazu znanja

Otvorite RAG primjer za svoj jezik i pregledajte bazu znanja:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Baza znanja jednostavan je popis rječnika s poljima `title` i `content` :

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

Svaki unos predstavlja „dio” znanja – usmjereni skup informacija o jednoj temi.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Baza znanja koristi istu strukturu kao niz objekata:

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

Baza znanja koristi popis imenovanih n-torki:

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **U stvarnoj aplikaciji**, baza znanja dolazila bi iz datoteka na disku, baze podataka, indeksa pretraživanja ili API-ja. U ovoj vježbi koristimo popis u memoriji kako bismo pojednostavnili stvari.

---

### Vježba 2: Upoznajte funkciju dohvaćanja

Korak dohvaćanja pronalazi najrelevantnije dijelove za korisnikovo pitanje. Ovaj primjer koristi **podudaranje ključnih riječi** – broji koliko se riječi iz upita pojavljuje u svakom dijelu:

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**Kako funkcionira:**
1. Podijelite upit na pojedinačne riječi
2. Za svaki dio znanja prebrojite koliko se riječi iz upita pojavljuje u tom dijelu
3. Poredajte prema rezultatu podudaranja (najprije najveći)
4. Vratite prvih k najrelevantnijih dijelova

> **Kompromis:** Podudaranje ključnih riječi jednostavno je, ali ograničeno; ne razumije sinonime ni značenje. RAG sustavi za produkciju obično koriste **vektore ugrađivanja** i **vektorsku bazu podataka** za semantičko pretraživanje. Ipak, podudaranje ključnih riječi odlična je početna točka i ne zahtijeva dodatne ovisnosti.

---

### Vježba 3: Upoznajte prošireni upit

Dohvaćeni se kontekst umeće u **sistemski upit** prije slanja modelu:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Ključne odluke u dizajnu:
- **"SAMO navedene informacije"** – sprječava model da izmišlja činjenice kojih nema u kontekstu
- **"Ako kontekst ne sadrži dovoljno informacija, recite to"** – potiče iskrene odgovore „Ne znam”
- Kontekst se smješta u sistemsku poruku kako bi usmjeravao sve odgovore

---

### Vježba 4: Pokrenite RAG cjevovod

Pokrenite cijeli primjer:

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

Trebali biste vidjeti ispisane tri stavke:
1. **Pitanje** koje se postavlja
2. **Dohvaćeni kontekst** – odabrani dijelovi iz baze znanja
3. **Odgovor** – model ga je generirao koristeći samo taj kontekst

Primjer izlaza:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

Primijetite kako je odgovor modela **utemeljen** na dohvaćenom kontekstu – spominje samo činjenice iz dokumenata baze znanja.

---

### Vježba 5: Eksperimentirajte i proširite

Isprobajte ove izmjene kako biste produbili svoje razumijevanje:

1. **Promijenite pitanje** – pitajte nešto što se NALAZI u bazi znanja i nešto što se NE NALAZI:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Odgovara li model ispravno „Ne znam” kada odgovora nema u kontekstu?

2. **Dodajte novi dio znanja** – dodajte novi unos na kraj `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Sada ponovno postavite pitanje o cijeni.

3. **Promijenite `top_k`** – dohvatite više ili manje dijelova:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Kako količina konteksta utječe na kvalitetu odgovora?

4. **Uklonite uputu za utemeljenje** – promijenite sistemski upit samo u „Ti si koristan asistent.” i provjerite počinje li model izmišljati činjenice.

---

## Detaljna analiza: Optimizacija RAG-a za rad na uređaju

Pokretanje RAG-a na uređaju nameće ograničenja kojih nema u oblaku: ograničenu radnu memoriju, bez namjenskog GPU-a (CPU/izvršavanja na NPU-u), kao i mali prozor konteksta modela. Odluke u dizajnu u nastavku izravno se bave tim ograničenjima i temelje se na obrascima iz lokalnih RAG aplikacija namijenjenih produkciji, izrađenih uz Foundry Local.

### Strategija razdvajanja na dijelove: klizni prozor fiksne veličine

Razdvajanje na dijelove – način na koji dijelite dokumente na segmente – jedna je od odluka s najvećim utjecajem u svakom RAG sustavu. Za scenarije rada na uređaju preporučuje se kao početna točka **klizni prozor fiksne veličine s preklapanjem** :

| Parametar | Preporučena vrijednost | Razlog |
|-----------|------------------|-----|
| **Veličina dijela** | ~200 tokena | Dohvaćeni kontekst ostaje kompaktan, čime se ostavlja prostora u prozoru konteksta Phi-3.5 Mini za sistemski upit, povijest razgovora i generirani izlaz |
| **Preklapanje** | ~25 tokena (12.5%) | Sprječava gubitak informacija na granicama dijelova – važno za postupke i upute korak po korak |
| **Tokenizacija** | Razdvajanje po razmacima | Nema ovisnosti, nije potrebna biblioteka za tokenizaciju. Sav računalni kapacitet ostaje dostupan LLM-u |

Preklapanje funkcionira poput kliznog prozora: svaki novi dio počinje 25 tokena prije završetka prethodnog pa se rečenice koje prelaze granice dijelova pojavljuju u oba dijela.

> **Zašto ne upotrijebiti druge strategije?**
> - **Razdvajanje po rečenicama** daje nepredvidive veličine dijelova; neki sigurnosni postupci sastoje se od jedne duge rečenice koja se ne bi dobro razdvojila
> - **Razdvajanje prema odjeljcima** (na temelju `##` naslova) stvara vrlo različite veličine dijelova – neki su premali, a drugi preveliki za prozor konteksta modela
> - **Semantičko razdvajanje** (otkrivanje tema na temelju ugrađivanja) pruža najbolju kvalitetu dohvaćanja, ali zahtijeva drugi model u memoriji uz Phi-3.5 Mini – rizično na uređajima s 8–16 GB zajedničke memorije

### Naprednije dohvaćanje: TF-IDF vektori

Pristup podudaranja ključnih riječi u ovoj vježbi funkcionira, no ako želite bolje dohvaćanje bez dodavanja modela za ugrađivanje, **TF-IDF (frekvencija pojavljivanja riječi – inverzna frekvencija dokumenta)** odličan je kompromis:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF pretvara svaki dio u brojčani vektor na temelju važnosti svake riječi u tom dijelu *u odnosu na sve dijelove*. U trenutku upita pitanje se vektorizira na isti način i uspoređuje se kosinusnom sličnošću. To možete implementirati pomoću SQLitea i čistog JavaScripta/i Pythona – bez vektorske baze podataka i API-ja za ugrađivanje.

> **Performanse:** Kosinusna sličnost TF-IDF-a na dijelovima fiksne veličine obično omogućuje **~dohvaćanje za 1 ms**, u usporedbi s ~100–500 ms kada model za ugrađivanje kodira svaki upit. Svih 20 ili više dokumenata može se podijeliti na dijelove i indeksirati za manje od sekunde.

### Rubni uređaji/Kompaktni način rada za uređaje s ograničenim resursima

Pri pokretanju na vrlo ograničenom hardveru (starija prijenosna računala, tableti, terenski uređaji), potrošnju resursa možete smanjiti podešavanjem triju parametara:

| Postavka | Standardni način rada | Rubni uređaji/Kompaktni način rada |
|---------|--------------|-------------------|
| **Sistemski upit** | ~300 tokena | ~80 tokena |
| **Najveći broj izlaznih tokena** | 1024 | 512 |
| **Dohvaćeni dijelovi (najviših k)** | 5 | 3 |

Manje dohvaćenih dijelova znači manje konteksta koji model mora obraditi, što smanjuje latenciju i opterećenje memorije. Kraći sistemski upit oslobađa veći dio prozora konteksta za stvarni odgovor. Taj se kompromis isplati na uređajima na kojima je važan svaki token prozora konteksta.

### Jedan model u memoriji

Jedno je od najvažnijih načela RAG-a koji se izvodi na uređaju sljedeće: **u memoriji držite učitan samo jedan model**. Ako za dohvaćanje koristite model za ugrađivanje *a* jezični model za generiranje, ograničene resurse NPU-a i/radne memorije dijelite između dvaju modela. Lagani načini dohvaćanja (podudaranje ključnih riječi, TF-IDF) u potpunosti izbjegavaju taj problem:

- Nema modela za ugrađivanje koji bi se s LLM-om natjecao za memoriju
- Brže hladno pokretanje – učitava se samo jedan model
- Predvidljiva potrošnja memorije – LLM-u su dostupni svi raspoloživi resursi
- Radi na računalima sa samo 8 GB radne memorije

### SQLite kao lokalna vektorska pohrana

Za male i srednje zbirke dokumenata (od nekoliko stotina do nekoliko tisuća dijelova), **SQLite je dovoljno brz** za izravno pretraživanje kosinusnom sličnošću i ne zahtijeva nikakvu infrastrukturu:

- Jedna `.db` datoteka na disku – nema poslužiteljskog procesa ni konfiguracije
- Dio je svih glavnih jezičnih okruženja (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Pohranjuje dijelove dokumenata i njihove TF-IDF vektore u jednoj tablici
- Za ovaj opseg nema potrebe za Pineconeom, Qdrantom, Chromom ni FAISS-om

### Sažetak performansi

Ovi odabiri u dizajnu zajedno omogućuju odzivan RAG na potrošačkom hardveru:

| Mjerna vrijednost | Performanse na uređaju |
|--------|----------------------|
| **Latencija dohvaćanja** | ~1 ms (TF-IDF) do ~5 ms (podudaranje ključnih riječi) |
| **Brzina unosa podataka** | 20 dokumenata podijeljenih na dijelove i indeksiranih za < 1 sekundu |
| **Modeli u memoriji** | 1 (Samo LLM – bez modela za ugrađivanje) |
| **Dodatni prostor za pohranu** | < 1 MB za dijelove i vektore u SQLiteu |
| **Hladno pokretanje** | Učitava se samo jedan model, bez pokretanja okruženja za ugrađivanje |
| **Minimalni zahtjevi za hardver** | 8 GB radne memorije, samo CPU (nije potreban GPU) |

> **Kada prijeći na naprednije rješenje:** Ako povećate opseg na stotine dugih dokumenata, kombinirane vrste sadržaja (tablice, kod, proza), ili vam je potrebno semantičko razumijevanje upita, razmislite o dodavanju modela za ugrađivanje i prelasku na pretraživanje vektorskom sličnošću. Za većinu slučajeva rada na uređaju s usmjerenim skupovima dokumenata, TF-IDF i SQLite daju izvrsne rezultate uz minimalnu potrošnju resursa.

---

## Ključni pojmovi

| Pojam | Opis |
|---------|-------------|
| **Dohvaćanje** | Pronalaženje relevantnih dokumenata iz baze znanja na temelju korisnikova upita |
| **Proširivanje** | Umetanje dohvaćenih dokumenata u upit kao konteksta |
| **Generiranje** | LLM izrađuje odgovor utemeljen na zadanom kontekstu |
| **Razdvajanje na dijelove** | Dijeljenje velikih dokumenata na manje, usmjerene dijelove |
| **Utemeljenje** | Ograničavanje modela na korištenje samo zadanog konteksta (smanjuje halucinacije) |
| **Top-k** | Broj najrelevantnijih dijelova za dohvaćanje |

---

## RAG u produkciji u usporedbi s ovom vježbom

| Aspekt | Ova vježba | Optimizirano za rad na uređaju | Produkcija u oblaku |
|--------|----------|--------------------|-----------------|
| **Baza znanja** | Popis u memoriji | Datoteke na disku, SQLite | Baza podataka, indeks pretraživanja |
| **Dohvaćanje** | Podudaranje ključnih riječi | TF-IDF + kosinusna sličnost | Vektorska ugrađivanja + pretraživanje sličnošću |
| **Ugrađivanja** | Nisu potrebna | Nisu potrebna – TF-IDF vektori | Model za ugrađivanje (lokalni ili oblak) |
| **Vektorska pohrana** | Nije potrebna | SQLite (jedna `.db` datoteka) | FAISS, Chroma, Azure AI Search itd. |
| **Razdvajanje na dijelove** | Ručno | Klizni prozor fiksne veličine (~200 tokena, preklapanje od 25 tokena) | Semantičko ili rekurzivno razdvajanje |
| **Modeli u memoriji** | 1 (LLM) | 1 (LLM) | 2+ (ugrađivanje + LLM) |
| **Latencija dohvaćanja** | ~5 ms | ~1 ms | ~100–500 ms |
| **Opseg** | 5 dokumenata | Stotine dokumenata | Milijuni dokumenata |

Obrasci koje ovdje naučite (dohvaćanje, obogaćivanje, generiranje) isti su pri bilo kojem opsegu. Metoda dohvaćanja se poboljšava, ali cjelokupna arhitektura ostaje ista. Srednji stupac prikazuje što se može postići na uređaju laganim tehnikama, što je često idealna ravnoteža za lokalne aplikacije u kojima mogućnosti rada u oblaku velikog opsega zamjenjujete privatnošću, radom bez internetske veze i nultom latencijom prema vanjskim uslugama.

---

## Ključne zaključne napomene

| Pojam | Što ste naučili |
|---------|------------------|
| Obrazac RAG | Dohvatite + obogatite + generirajte: modelu pružite odgovarajući kontekst i moći će odgovarati na pitanja o vašim podacima |
| Na uređaju | Sve se izvršava lokalno, bez API-ja u oblaku i pretplata na vektorske baze podataka |
| Upute za utemeljenje | Ograničenja u sistemskom upitu ključna su za sprječavanje halucinacija |
| Preklapanje ključnih riječi | Jednostavno, ali učinkovito polazište za dohvaćanje |
| TF-IDF + SQLite | Lagani put nadogradnje koji održava dohvaćanje ispod 1 ms i ne zahtijeva model za ugrađivanje |
| Jedan model u memoriji | Izbjegavajte učitavanje modela za ugrađivanje uz LLM na uređajima s ograničenim resursima |
| Veličina dijela | Otprilike 200 tokena s preklapanjem uravnotežuje preciznost dohvaćanja i učinkovitost kontekstnog prozora |
| Rubni uređaj/kompaktni način rada | Upotrijebite manje dijelova i kraće upite za uređaje s vrlo ograničenim resursima |
| Univerzalni obrazac | Ista arhitektura RAG-a funkcionira s bilo kojim izvorom podataka: dokumentima, bazama podataka, API-jima ili wikijima |

> **Želite li vidjeti cjelovitu RAG aplikaciju koja radi na uređaju?** Pogledajte [Gas Field Local RAG](https://github.com/leestott/local-rag), produkcijski oblikovanog agenta RAG koji radi izvanmrežno, izgrađenog uz Foundry Local i Phi-3.5 Mini, a koji prikazuje ove obrasce optimizacije na stvarnom skupu dokumenata.

---

## Sljedeći koraci

Nastavite na [5. dio: Izrada agenata umjetne inteligencije](part5-single-agents.md) kako biste naučili izrađivati inteligentne agente s personama, uputama i višekružnim razgovorima pomoću okvira Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->