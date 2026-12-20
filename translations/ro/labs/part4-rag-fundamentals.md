![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Partea 4: Crearea unei aplicații RAG cu Foundry Local

## Prezentare generală

Modelele lingvistice mari sunt puternice, dar cunosc doar informațiile din datele lor de antrenare. **Generarea augmentată prin regăsire (RAG)** rezolvă această problemă oferind modelului context relevant în momentul interogării, preluat din propriile documente, baze de date sau baze de cunoștințe.

În acest laborator vei crea o conductă RAG completă, care rulează **integral pe dispozitivul tău** folosind Foundry Local. Fără servicii cloud, fără baze de date vectoriale, fără API pentru încorporări — doar regăsire locală și un model local.

## Obiective de învățare

La finalul acestui laborator vei putea:

- Să explici ce este RAG și de ce este important pentru aplicațiile AI
- Să creezi o bază de cunoștințe locală din documente text
- Să implementezi o funcție simplă de regăsire pentru a găsi context relevant
- Să compui un prompt de sistem care ancorează modelul în informațiile regăsite
- Să rulezi pe dispozitiv întregul proces Regăsește → Augmentează → Generează
- Să înțelegi compromisurile dintre regăsirea simplă pe bază de cuvinte-cheie și căutarea vectorială

---

## Cerințe preliminare

- Finalizează [Partea 3: Utilizarea SDK-ului Foundry Local cu OpenAI](part3-sdk-and-apis.md)
- CLI-ul Foundry Local instalat și `phi-3.5-mini` modelul descărcat

---

## Concept: Ce este RAG?

Fără RAG, un LLM poate răspunde doar pe baza datelor sale de antrenare — care pot fi depășite, incomplete sau pot să nu includă informațiile tale private:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Cu RAG, mai întâi **regăsești** documente relevante, apoi **augmentezi** promptul cu acel context înainte de a **genera** un răspuns:

![Conductă RAG](../../../translated_images/ro/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Ideea-cheie: **modelul nu trebuie să „știe” răspunsul; trebuie doar să citească documentele potrivite.**

---

## Exerciții de laborator

### Exercițiul 1: Înțelegerea bazei de cunoștințe

Deschide exemplul RAG pentru limbajul tău și examinează baza de cunoștințe:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Baza de cunoștințe este o listă simplă de dicționare cu câmpurile `title` și `content` :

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

Fiecare element reprezintă un „fragment” de cunoștințe — o informație concentrată pe un singur subiect.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Baza de cunoștințe folosește aceeași structură ca o matrice de obiecte:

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

Baza de cunoștințe folosește o listă de tupluri denumite:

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

> **Într-o aplicație reală**, baza de cunoștințe ar proveni din fișiere de pe disc, dintr-o bază de date, un index de căutare sau un API. Pentru acest laborator folosim o listă păstrată în memorie, ca să simplificăm lucrurile.

---

### Exercițiul 2: Înțelegerea funcției de regăsire

Etapa de regăsire găsește fragmentele cele mai relevante pentru întrebarea utilizatorului. Acest exemplu folosește **suprapunerea cuvintelor-cheie** — numărând câte cuvinte din interogare apar și în fiecare fragment:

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

**Cum funcționează:**
1. Împarte interogarea în cuvinte individuale
2. Pentru fiecare fragment de cunoștințe, numără câte dintre cuvintele interogării apar în fragment
3. Sortează după scorul de suprapunere (mai întâi scorul cel mai mare)
4. Returnează primele k fragmente cele mai relevante

> **Compromis:** Suprapunerea cuvintelor-cheie este simplă, dar limitată; nu înțelege sinonimele sau sensul. Sistemele RAG de producție folosesc de obicei **vectori de încorporări** și o **bază de date vectorială** pentru căutare semantică. Totuși, suprapunerea cuvintelor-cheie este un punct de pornire excelent și nu necesită dependențe suplimentare.

---

### Exercițiul 3: Înțelegerea promptului augmentat

Contextul regăsit este introdus în **promptul de sistem** înainte de a-l trimite modelului:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Decizii-cheie de proiectare:
- **"NUMAI informațiile furnizate"** — împiedică modelul să halucineze fapte care nu sunt în context
- **"Dacă informațiile din context nu sunt suficiente, spune acest lucru"** — încurajează răspunsurile sincere de tipul „Nu știu”
- Contextul este plasat în mesajul de sistem, astfel încât să influențeze toate răspunsurile

---

### Exercițiul 4: Rularea conductei RAG

Rulează exemplul complet:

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

Ar trebui să vezi afișate trei lucruri:
1. **Întrebarea** adresată
2. **Contextul regăsit** — fragmentele selectate din baza de cunoștințe
3. **Răspunsul** — generat de model folosind doar acel context

Exemplu de rezultat:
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

Observă cum răspunsul modelului este **ancorat** în contextul regăsit — menționează doar fapte din documentele bazei de cunoștințe.

---

### Exercițiul 5: Experimentează și extinde

Încearcă aceste modificări pentru a-ți aprofunda înțelegerea:

1. **Schimbă întrebarea** — întreabă despre ceva care ESTE în baza de cunoștințe, în comparație cu ceva care NU ESTE:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Spune corect modelul „Nu știu” când răspunsul nu se află în context?

2. **Adaugă un fragment nou de cunoștințe** — adaugă un element nou la `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Acum adresează din nou întrebarea despre preț.

3. **Schimbă `top_k`** — regăsește mai multe sau mai puține fragmente:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Cum influențează cantitatea de context calitatea răspunsului?

4. **Elimină instrucțiunea de ancorare** — schimbă promptul de sistem în doar „Ești un asistent util.” și observă dacă modelul începe să halucineze fapte.

---

## Analiză aprofundată: Optimizarea RAG pentru performanță pe dispozitiv

Rularea RAG pe dispozitiv impune constrângeri pe care nu le întâlnești în cloud: memorie RAM limitată, lipsa unui GPU dedicat (CPU/execuție NPU), precum și o fereastră de context mică pentru model. Deciziile de proiectare de mai jos abordează direct aceste constrângeri și se bazează pe modele folosite în aplicații RAG locale de nivel producție create cu Foundry Local.

### Strategia de segmentare: fereastră glisantă de dimensiune fixă

Segmentarea — împărțirea documentelor în fragmente — este una dintre deciziile cu cel mai mare impact într-un sistem RAG. Pentru scenariile de utilizare pe dispozitiv, **o fereastră glisantă de dimensiune fixă, cu suprapunere,** este punctul de pornire recomandat:

| Parametru | Valoare recomandată | Motiv |
|-----------|------------------|-----|
| **Dimensiunea fragmentului** | ~200 de tokeni | Păstrează compact contextul regăsit, lăsând loc în fereastra de context a Phi-3.5 Mini pentru promptul de sistem, istoricul conversației și textul generat |
| **Suprapunere** | ~25 de tokeni (12.5%) | Previne pierderea informațiilor la granițele fragmentelor — important pentru proceduri și instrucțiuni pas cu pas |
| **Tokenizare** | Separare după spații albe | Fără dependențe, nu este necesară o bibliotecă de tokenizare. Întregul buget de calcul rămâne la dispoziția LLM-ului |

Suprapunerea funcționează ca o fereastră glisantă: fiecare fragment nou începe cu 25 de tokeni înainte de sfârșitul celui precedent, astfel încât propozițiile care se întind peste granițele fragmentelor apar în ambele fragmente.

> **De ce nu alte strategii?**
> - **Segmentarea după propoziții** produce dimensiuni imprevizibile ale fragmentelor; unele proceduri de siguranță constau într-o singură propoziție lungă, care nu s-ar segmenta bine
> - **Segmentarea ținând cont de secțiuni** (în funcție de `##` titluri) creează fragmente cu dimensiuni foarte diferite — unele prea mici, altele prea mari pentru fereastra de context a modelului
> - **Segmentarea semantică** (detectarea subiectelor pe bază de încorporări) oferă cea mai bună calitate a regăsirii, dar necesită un al doilea model în memorie alături de Phi-3.5 Mini — riscant pe dispozitive cu 8–16 GB de memorie partajată

### Îmbunătățirea regăsirii: vectori TF-IDF

Metoda bazată pe suprapunerea cuvintelor-cheie din acest laborator funcționează, dar dacă vrei o regăsire mai bună fără să adaugi un model de încorporări, **TF-IDF (Frecvența termenului — frecvența inversă în documente)** reprezintă o soluție intermediară excelentă:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF convertește fiecare fragment într-un vector numeric, în funcție de importanța fiecărui cuvânt în fragmentul respectiv *în raport cu toate fragmentele*. La interogare, întrebarea este vectorizată în același mod și comparată folosind similaritatea cosinus. Poți implementa aceasta cu SQLite și JavaScript pur/sau Python — fără bază de date vectorială și fără API pentru încorporări.

> **Performanță:** Similaritatea cosinus TF-IDF pentru fragmente de dimensiune fixă are de obicei o durată de **~1 ms pentru regăsire**, în comparație cu ~100–500 ms atunci când un model de încorporări codifică fiecare interogare. Toate cele peste 20 de documente pot fi segmentate și indexate în mai puțin de o secundă.

### Edge/Mod compact pentru dispozitive cu resurse limitate

Când rulezi pe hardware cu resurse foarte limitate (laptopuri mai vechi, tablete, dispozitive de teren), poți reduce consumul de resurse ajustând trei parametri:

| Setare | Mod standard | Mod compact/Edge |
|---------|--------------|-------------------|
| **Prompt de sistem** | ~300 de tokeni | ~80 de tokeni |
| **Număr maxim de tokeni la ieșire** | 1024 | 512 |
| **Fragmente regăsite (top-k)** | 5 | 3 |

Mai puține fragmente regăsite înseamnă mai puțin context de procesat pentru model, ceea ce reduce latența și presiunea asupra memoriei. Un prompt de sistem mai scurt eliberează mai mult spațiu în fereastra de context pentru răspunsul propriu-zis. Acest compromis merită făcut pe dispozitive unde fiecare token din fereastra de context contează.

### Un singur model în memorie

Unul dintre cele mai importante principii pentru RAG pe dispozitiv: **păstrează încărcat un singur model**. Dacă folosești un model de încorporări pentru regăsire *și* un model lingvistic pentru generare, împarți resursele limitate ale NPU-ului și ale memoriei RAM între două modele. Regăsirea ușoară/— (suprapunerea cuvintelor-cheie, TF-IDF) evită complet acest lucru:

- Niciun model de încorporări nu concurează cu LLM-ul pentru memorie
- Pornire la rece mai rapidă — trebuie încărcat un singur model
- Utilizare previzibilă a memoriei — LLM-ul primește toate resursele disponibile
- Funcționează pe sisteme cu doar 8 GB de RAM

### SQLite ca depozit vectorial local

Pentru colecții de documente mici și medii (de la sute la câteva mii de fragmente), **SQLite este suficient de rapid** pentru căutarea prin forță brută a similarității cosinus și nu necesită infrastructură suplimentară:

- Un singur `.db` fișier pe disc — fără proces de server, fără configurare
- Inclus în toate mediile de execuție majore pentru limbaje (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Stochează fragmentele de documente alături de vectorii TF-IDF într-un singur tabel
- La această scară nu ai nevoie de Pinecone, Qdrant, Chroma sau FAISS

### Rezumatul performanței

Aceste decizii de proiectare oferă împreună o experiență RAG responsivă pe hardware de uz general:

| Metrică | Performanță pe dispozitiv |
|--------|----------------------|
| **Latența regăsirii** | ~1 ms (TF-IDF) până la ~5 ms (suprapunerea cuvintelor-cheie) |
| **Viteza de ingestie** | 20 de documente segmentate și indexate în < 1 secundă |
| **Modele în memorie** | 1 (Doar LLM-ul — fără model de încorporări) |
| **Spațiu de stocare suplimentar** | < 1 MB pentru fragmente și vectori în SQLite |
| **Pornire la rece** | Încărcarea unui singur model, fără pornirea mediului de execuție pentru încorporări |
| **Cerințe minime hardware** | 8 GB RAM, doar CPU (nu este necesar un GPU) |

> **Când să faci upgrade:** Dacă extinzi sistemul la sute de documente lungi, tipuri de conținut mixte (tabele, cod, proză), sau ai nevoie de înțelegerea semantică a interogărilor, ia în considerare adăugarea unui model de încorporări și trecerea la căutarea după similaritate vectorială. Pentru majoritatea scenariilor de utilizare pe dispozitiv, cu seturi de documente bine delimitate, TF-IDF + SQLite oferă rezultate excelente cu un consum minim de resurse.

---

## Concepte-cheie

| Concept | Descriere |
|---------|-------------|
| **Regăsire** | Găsirea documentelor relevante într-o bază de cunoștințe, pe baza interogării utilizatorului |
| **Augmentare** | Inserarea documentelor regăsite în prompt, ca context |
| **Generare** | LLM-ul produce un răspuns ancorat în contextul furnizat |
| **Segmentare** | Împărțirea documentelor mari în fragmente mai mici și concentrate |
| **Ancorare** | Limitarea modelului la utilizarea exclusivă a contextului furnizat (reduce halucinațiile) |
| **Top-k** | Numărul celor mai relevante fragmente care trebuie regăsite |

---

## RAG în producție versus acest laborator

| Aspect | Acest laborator | Optimizat pentru dispozitiv | Producție în cloud |
|--------|----------|--------------------|-----------------|
| **Bază de cunoștințe** | Listă în memorie | Fișiere pe disc, SQLite | Bază de date, index de căutare |
| **Regăsire** | Suprapunerea cuvintelor-cheie | TF-IDF + similaritate cosinus | Încorporări vectoriale + căutare după similaritate |
| **Încorporări** | Nu sunt necesare | Niciuna — vectori TF-IDF | Model de încorporări (local sau în cloud) |
| **Depozit vectorial** | Nu este necesar | SQLite (un singur `.db` fișier) | FAISS, Chroma, Azure AI Search etc. |
| **Segmentare** | Manuală | Fereastră glisantă de dimensiune fixă (~200 de tokeni, suprapunere de 25 de tokeni) | Segmentare semantică sau recursivă |
| **Modele în memorie** | 1 (LLM) | 1 (LLM) | 2+ (încorporări + LLM) |
| **Latență de regăsire** | ~5ms | ~1ms | ~100-500ms |
| **Scală** | 5 documente | Sute de documente | Milioane de documente |

Modelele pe care le înveți aici (regăsire, augmentare, generare) sunt aceleași la orice scară. Metoda de regăsire se îmbunătățește, dar arhitectura generală rămâne identică. Coloana din mijloc arată ce se poate obține pe dispozitiv cu tehnici ușoare, adesea varianta optimă pentru aplicațiile locale, în care renunți la scalabilitatea cloud în favoarea confidențialității, funcționării offline și latenței zero către servicii externe.

---

## Idei esențiale

| Concept | Ce ai învățat |
|---------|------------------|
| Modelul RAG | Regăsire + augmentare + generare: oferă modelului contextul potrivit și acesta poate răspunde la întrebări despre datele tale |
| Pe dispozitiv | Totul rulează local, fără API-uri cloud sau abonamente la baze de date vectoriale |
| Instrucțiuni de fundamentare | Restricțiile din promptul de sistem sunt esențiale pentru a preveni halucinațiile |
| Potrivirea cuvintelor-cheie | Un punct de pornire simplu, dar eficient, pentru regăsire |
| TF-IDF + SQLite | O cale simplă de îmbunătățire care menține regăsirea sub 1ms, fără un model de embedding |
| Un singur model în memorie | Evită încărcarea unui model de embedding alături de LLM pe hardware cu resurse limitate |
| Dimensiunea fragmentului | Aproximativ 200 de tokenuri, cu suprapunere, oferă un echilibru între precizia regăsirii și utilizarea eficientă a ferestrei de context |
| Edge/mod compact | Folosește mai puține fragmente și prompturi mai scurte pentru dispozitive cu resurse foarte limitate |
| Model universal | Aceeași arhitectură RAG funcționează pentru orice sursă de date: documente, baze de date, API-uri sau wiki-uri |

> **Vrei să vezi o aplicație RAG completă care rulează pe dispozitiv?** Consultă [Gas Field Local RAG](https://github.com/leestott/local-rag), un agent RAG offline, de nivel producție, construit cu Foundry Local și Phi-3.5 Mini, care demonstrează aceste modele de optimizare folosind un set de documente din lumea reală.

---

## Pașii următori

Continuă cu [Partea 5: Crearea agenților AI](part5-single-agents.md) pentru a afla cum să creezi agenți inteligenți cu personaje, instrucțiuni și conversații cu mai multe schimburi, folosind Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->