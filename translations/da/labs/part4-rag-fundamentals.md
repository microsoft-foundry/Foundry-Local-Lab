![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 4: Opbygning af en RAG-applikation med Foundry Local

## Oversigt

Store sprogmodeller er kraftfulde, men de kender kun det, der indgik i deres træningsdata. **Retrieval-Augmented Generation (RAG)** løser dette ved at give modellen relevant kontekst på forespørgselstidspunktet – hentet fra dine egne dokumenter, databaser eller vidensbaser.

I denne øvelse opbygger du en komplet RAG-pipeline, der kører **udelukkende på din enhed** med Foundry Local. Ingen cloudtjenester, ingen vektordatabaser, ingen API til embeddings – kun lokal hentning og en lokal model.

## Læringsmål

Når du er færdig med denne øvelse, kan du:

- Forklare, hvad RAG er, og hvorfor det er vigtigt for AI-applikationer
- Opbygge en lokal vidensbase ud fra tekstdokumenter
- Implementere en enkel hentningsfunktion, der finder relevant kontekst
- Sammensætte en systemprompt, der forankrer modellen i de hentede fakta
- Køre hele pipelinen Hent → Udvid → Generér på enheden
- Forstå afvejningerne mellem enkel nøgleordshentning og vektorsøgning

---

## Forudsætninger

- Gennemfør [Del 3: Brug af Foundry Local SDK med OpenAI](part3-sdk-and-apis.md)
- Foundry Local CLI installeret og `phi-3.5-mini` model downloadet

---

## Begreb: Hvad er RAG?

Uden RAG kan en LLM kun svare ud fra sine træningsdata – som kan være forældede, ufuldstændige eller mangle dine private oplysninger:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Med RAG **henter** du først relevante dokumenter og **udvider** derefter prompten med denne kontekst, før du **genererer** et svar:

![RAG-pipeline](../../../translated_images/da/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Den vigtigste pointe: **modellen behøver ikke at "kende" svaret; den skal blot læse de rigtige dokumenter.**

---

## Øvelser

### Øvelse 1: Forstå vidensbasen

Åbn RAG-eksemplet for dit programmeringssprog, og undersøg vidensbasen:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Vidensbasen er en simpel liste af ordbøger med felterne `title` og `content` :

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

Hvert element repræsenterer en "chunk" af viden – et fokuseret informationsstykke om ét emne.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Vidensbasen bruger den samme struktur som et array af objekter:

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

Vidensbasen bruger en liste med navngivne tupler:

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

> **I en rigtig applikation**, ville vidensbasen komme fra filer på disken, en database, et søgeindeks eller en API. I denne øvelse bruger vi en liste i hukommelsen for at holde det enkelt.

---

### Øvelse 2: Forstå hentningsfunktionen

Hentningstrinnet finder de mest relevante chunks til brugerens spørgsmål. Dette eksempel bruger **overlap mellem nøgleord** – det tæller, hvor mange ord i forespørgslen der også forekommer i hver chunk:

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

**Sådan fungerer det:**
1. Opdel forespørgslen i enkeltord
2. Tæl for hver videnschunk, hvor mange af forespørgslens ord der forekommer i den pågældende chunk
3. Sortér efter overlapscore (højeste først)
4. Returnér de k mest relevante chunks

> **Afvejning:** Overlap mellem nøgleord er enkelt, men begrænset; det forstår ikke synonymer eller betydning. RAG-systemer i produktion bruger typisk **vektorer for embeddings** og en **vektordatabase** til semantisk søgning. Overlap mellem nøgleord er dog et godt udgangspunkt og kræver ingen ekstra afhængigheder.

---

### Øvelse 3: Forstå den udvidede prompt

Den hentede kontekst indsættes i **systemprompten** før den sendes til modellen:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Vigtige designvalg:
- **"KUN de angivne oplysninger"** – forhindrer modellen i at hallucinere fakta, der ikke findes i konteksten
- **"Hvis konteksten ikke indeholder tilstrækkelige oplysninger, skal du sige det"** – opfordrer til ærlige svar som "Det ved jeg ikke"
- Konteksten placeres i systemmeddelelsen, så den påvirker alle svar

---

### Øvelse 4: Kør RAG-pipelinen

Kør hele eksemplet:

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

Du bør se tre ting blive udskrevet:
1. **Spørgsmålet** der stilles
2. **Den hentede kontekst** – de chunks, der er valgt fra vidensbasen
3. **Svaret** – genereret af modellen udelukkende med denne kontekst

Eksempel på output:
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

Bemærk, hvordan modellens svar er **forankret** i den hentede kontekst – det nævner kun fakta fra vidensbasens dokumenter.

---

### Øvelse 5: Eksperimentér og udvid

Prøv disse ændringer for at få en dybere forståelse:

1. **Skift spørgsmålet** – spørg om noget, der ER i vidensbasen, og om noget, der IKKE ER:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Siger modellen korrekt "Det ved jeg ikke", når svaret ikke findes i konteksten?

2. **Tilføj en ny videnschunk** – føj et nyt element til `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Stil nu prisspørgsmålet igen.

3. **Skift `top_k`** – hent flere eller færre chunks:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Hvordan påvirker mængden af kontekst svarets kvalitet?

4. **Fjern instruktionen om forankring** – ændr systemprompten til blot "Du er en hjælpsom assistent." og se, om modellen begynder at hallucinere fakta.

---

## Dybdegående: Optimering af RAG til ydeevne på enheden

RAG på enheden medfører begrænsninger, som du ikke møder i skyen: begrænset RAM, ingen dedikeret GPU (CPU/NPU-eksekvering), og et lille kontekstvindue for modellen. Designvalgene nedenfor adresserer disse begrænsninger direkte og bygger på mønstre fra lokale RAG-applikationer i produktionsstil, der er udviklet med Foundry Local.

### Chunkingstrategi: Glidende vindue med fast størrelse

Chunking – hvordan du opdeler dokumenter i mindre stykker – er et af de valg, der har størst indflydelse i ethvert RAG-system. Til scenarier på enheden er et **glidende vindue med fast størrelse og overlap** det anbefalede udgangspunkt:

| Parameter | Anbefalet værdi | Hvorfor |
|-----------|------------------|-----|
| **Chunkstørrelse** | ~200 tokens | Holder den hentede kontekst kompakt og giver plads i Phi-3.5 Minis kontekstvindue til systemprompten, samtalehistorikken og det genererede output |
| **Overlap** | ~25 tokens (12.5%) | Forhindrer informationstab ved chunkgrænser – vigtigt for procedurer og trinvis vejledning |
| **Tokenisering** | Opdeling ved mellemrum | Ingen afhængigheder og intet tokenizer-bibliotek nødvendigt. Hele beregningsbudgettet går til LLM'en |

Overlappet fungerer som et glidende vindue: Hver ny chunk starter 25 tokens før den forrige sluttede, så sætninger, der går på tværs af chunkgrænser, forekommer i begge chunks.

> **Hvorfor ikke andre strategier??**
> - **Opdeling efter sætninger** giver uforudsigelige chunkstørrelser; nogle sikkerhedsprocedurer består af én lang sætning, som ikke ville blive opdelt hensigtsmæssigt
> - **Opdeling, der tager højde for afsnit** (efter `##` overskrifter) giver meget forskellige chunkstørrelser – nogle for små, andre for store til modellens kontekstvindue
> - **Semantisk chunking** (emneidentifikation baseret på embeddings) giver den bedste hentningskvalitet, men kræver en ekstra model i hukommelsen ved siden af Phi-3.5 Mini – risikabelt på hardware med 8-16 GB delt hukommelse

### Et skridt videre med hentning: TF-IDF-vektorer

Metoden med overlap mellem nøgleord i denne øvelse fungerer, men hvis du ønsker bedre hentning uden at tilføje en embeddingsmodel, er **TF-IDF (Term Frequency-Inverse Document Frequency)** et fremragende kompromis:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF konverterer hver chunk til en numerisk vektor baseret på, hvor vigtigt hvert ord er i den pågældende chunk *i forhold til alle chunks*. Når forespørgslen stilles, vektoriseres spørgsmålet på samme måde og sammenlignes med cosinuslighed. Du kan implementere dette med SQLite og ren JavaScript/Python – ingen vektordatabase og ingen API til embeddings.

> **Ydeevne:** Cosinuslighed med TF-IDF over chunks med fast størrelse giver typisk **~1 ms hentningstid**, sammenlignet med ~100-500 ms, når en embeddingsmodel koder hver forespørgsel. Alle 20+ dokumenter kan opdeles i chunks og indekseres på under ét sekund.

### Edge/Kompakt tilstand til begrænsede enheder

Når du kører på meget begrænset hardware (ældre bærbare computere, tablets, feltenheder), kan du reducere ressourceforbruget ved at justere tre parametre:

| Indstilling | Standardtilstand | Edge/Kompakttilstand |
|---------|--------------|-------------------|
| **Systemprompt** | ~300 tokens | ~80 tokens |
| **Maks. outputtokens** | 1024 | 512 |
| **Hentede chunks (top-k)** | 5 | 3 |

Færre hentede chunks betyder mindre kontekst, modellen skal behandle, hvilket reducerer latenstid og hukommelsesbelastning. En kortere systemprompt frigør mere af kontekstvinduet til selve svaret. Denne afvejning er værd at foretage på enheder, hvor hvert token i kontekstvinduet tæller.

### Én model i hukommelsen

Et af de vigtigste principper for RAG på enheden er: **hav kun én model indlæst**. Hvis du bruger en embeddingsmodel til hentning *og* en sprogmodel til generering, fordeler du begrænsede NPU- og/RAM-ressourcer mellem to modeller. Letvægtsbaseret hentning med (overlap mellem nøgleord og TF-IDF) undgår dette helt:

- Ingen embeddingsmodel, der konkurrerer med LLM'en om hukommelsen
- Hurtigere koldstart – kun én model skal indlæses
- Forudsigeligt hukommelsesforbrug – LLM'en får alle tilgængelige ressourcer
- Fungerer på maskiner med helt ned til 8 GB RAM

### SQLite som lokalt vektorlager

Til små til mellemstore dokumentsamlinger (fra hundredvis til et par tusinde chunks), **er SQLite hurtigt nok** til brute-force-søgning efter cosinuslighed og kræver ingen infrastruktur:

- Én enkelt `.db` fil på disken – ingen serverproces og ingen konfiguration
- Følger med alle større sprogmiljøer (Python `sqlite3`, Node.js `better-sqlite3`og .NET `Microsoft.Data.Sqlite`)
- Gemmer dokumentchunks sammen med deres TF-IDF-vektorer i én tabel
- Ingen grund til Pinecone, Qdrant, Chroma eller FAISS i denne skala

### Oversigt over ydeevne

Disse designvalg giver tilsammen responsiv RAG på almindelig forbrugerhardware:

| Måling | Ydeevne på enheden |
|--------|----------------------|
| **Hentningslatenstid** | ~1 ms (TF-IDF) til ~5 ms (overlap mellem nøgleord) |
| **Indlæsningshastighed** | 20 dokumenter opdelt i chunks og indekseret på < 1 sekund |
| **Modeller i hukommelsen** | 1 (Kun LLM – ingen embeddingsmodel) |
| **Lagerplads** | < 1 MB til chunks + vektorer i SQLite |
| **Koldstart** | Indlæsning af én model, ingen opstart af embeddingsruntime |
| **Minimumskrav til hardware** | 8 GB RAM, kun CPU (ingen GPU nødvendig) |

> **Hvornår bør du opgradere?:** Hvis du skalerer op til hundredvis af lange dokumenter, blandede indholdstyper (tabeller, kode, prosa), eller har brug for semantisk forståelse af forespørgsler, kan du overveje at tilføje en embeddingsmodel og skifte til vektorsøgning efter lighed. Til de fleste anvendelser på enheden med fokuserede dokumentsamlinger giver TF-IDF + SQLite fremragende resultater med minimalt ressourceforbrug.

---

## Vigtige begreber

| Begreb | Beskrivelse |
|---------|-------------|
| **Hentning** | At finde relevante dokumenter i en vidensbase ud fra brugerens forespørgsel |
| **Udvidelse** | Indsættelse af hentede dokumenter i prompten som kontekst |
| **Generering** | LLM'en producerer et svar, der er forankret i den angivne kontekst |
| **Chunking** | Opdeling af store dokumenter i mindre, fokuserede stykker |
| **Forankring** | Begrænsning af modellen, så den kun bruger den angivne kontekst (reducerer hallucinationer) |
| **Top-k** | Antallet af mest relevante chunks, der skal hentes |

---

## RAG i produktion sammenlignet med denne øvelse

| Aspekt | Denne øvelse | Optimeret til enheden | Cloudproduktion |
|--------|----------|--------------------|-----------------|
| **Vidensbase** | Liste i hukommelsen | Filer på disk, SQLite | Database, søgeindeks |
| **Hentning** | Overlap mellem nøgleord | TF-IDF + cosinuslighed | Vektorembeddings + lighedssøgning |
| **Embeddings** | Ingen nødvendige | Ingen – TF-IDF-vektorer | Embeddingsmodel (lokal eller i skyen) |
| **Vektorlager** | Intet nødvendigt | SQLite (enkelt `.db` fil) | FAISS, Chroma, Azure AI Search osv. |
| **Chunking** | Manuel | Glidende vindue med fast størrelse (~200 tokens, 25 tokens overlap) | Semantisk eller rekursiv chunking |
| **Modeller i hukommelsen** | 1 (LLM) | 1 (LLM) | 2+ (embeddings + LLM) |
| **Hentningsforsinkelse** | ~5 ms | ~1 ms | ~100-500 ms |
| **Skalering** | 5 dokumenter | Hundredvis af dokumenter | Millioner af dokumenter |

Mønstrene, du lærer her (hent, udvid, generér) er de samme uanset skala. Hentningsmetoden forbedres, men den overordnede arkitektur forbliver identisk. Kolonnen i midten viser, hvad der kan lade sig gøre på enheden med letvægtsmetoder – ofte det optimale valg til lokale programmer, hvor du bytter skala som i skyen for privatliv, offlinefunktionalitet og ingen forsinkelse fra eksterne tjenester.

---

## Vigtigste pointer

| Begreb | Det, du har lært |
|---------|------------------|
| RAG-mønster | Hent + udvid + generér: Giv modellen den rette kontekst, så kan den besvare spørgsmål om dine data |
| På enheden | Alt kører lokalt uden cloud-API'er eller abonnementer på en vektordatabase |
| Instruktioner til faktuel forankring | Begrænsninger i systemprompten er afgørende for at forhindre hallucinationer |
| Nøgleords-overlap | Et enkelt, men effektivt udgangspunkt for hentning |
| TF-IDF + SQLite | En let opgraderingsvej, der holder hentningen under 1 ms uden en indlejringsmodel |
| Én model i hukommelsen | Undgå at indlæse en indlejringsmodel sammen med LLM'en på hardware med begrænsede ressourcer |
| Segmentstørrelse | Omkring 200 tokens med overlap giver en god balance mellem præcision i hentningen og effektiv udnyttelse af kontekstvinduet |
| Edge/kompakt tilstand | Brug færre segmenter og kortere prompts på enheder med meget begrænsede ressourcer |
| Universelt mønster | Den samme RAG-arkitektur fungerer med alle datakilder: dokumenter, databaser, API'er eller wikier |

> **Vil du se et komplet RAG-program, der kører på enheden?** Se [Gas Field Local RAG](https://github.com/leestott/local-rag), en offline-RAG-agent i produktionskvalitet, der er bygget med Foundry Local og Phi-3.5 Mini, og som demonstrerer disse optimeringsmønstre med et virkeligt dokumentsæt.

---

## Næste trin

Fortsæt til [Del 5: Byg AI-agenter](part5-single-agents.md) for at lære, hvordan du bygger intelligente agenter med personaer, instruktioner og samtaler over flere runder ved hjælp af Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->