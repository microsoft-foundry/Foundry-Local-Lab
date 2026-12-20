![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Deel 4: Een RAG-toepassing bouwen met Foundry Local

## Overzicht

Grote taalmodellen zijn krachtig, maar weten alleen wat er in hun trainingsgegevens stond. **Retrieval-Augmented Generation (RAG)** lost dit op door het model op het moment van de vraag relevante context te geven, afkomstig uit je eigen documenten, databases of kennisbanken.

In dit practicum bouw je een volledige RAG-pijplijn die **volledig op je apparaat** draait met Foundry Local. Geen clouddiensten, geen vectordatabases, geen embeddings-API: alleen lokale zoekopdrachten en een lokaal model.

## Leerdoelen

Na afloop van dit practicum kun je:

- Uitleggen wat RAG is en waarom het belangrijk is voor AI-toepassingen
- Een lokale kennisbank opbouwen op basis van tekstdocumenten
- Een eenvoudige zoekfunctie implementeren om relevante context te vinden
- Een systeemprompt samenstellen die het model baseert op opgehaalde feiten
- De volledige pijplijn Retrieve → Augment → Generate op het apparaat uitvoeren
- De afwegingen begrijpen tussen eenvoudig zoeken op trefwoorden en zoeken met vectoren

---

## Vereisten

- Voltooi [Deel 3: De Foundry Local SDK gebruiken met OpenAI](part3-sdk-and-apis.md)
- De Foundry Local CLI geïnstalleerd en `phi-3.5-mini` het model gedownload

---

## Concept: Wat is RAG?

Zonder RAG kan een LLM alleen antwoorden op basis van zijn trainingsgegevens, die verouderd of onvolledig kunnen zijn of je privégegevens niet bevatten:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Met RAG **haal je** eerst relevante documenten op en **vul je** de prompt aan met die context voordat het model een antwoord **genereert** :

![RAG-pijplijn](../../../translated_images/nl/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Het belangrijkste inzicht: **het model hoeft het antwoord niet te ‘kennen’; het hoeft alleen de juiste documenten te lezen.**

---

## Practicumoefeningen

### Oefening 1: De kennisbank begrijpen

Open het RAG-voorbeeld voor jouw programmeertaal en bekijk de kennisbank:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

De kennisbank is een eenvoudige lijst met woordenboeken met velden `title` en `content` :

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

Elke vermelding vertegenwoordigt een ‘chunk’ kennis: een gericht stukje informatie over één onderwerp.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

De kennisbank gebruikt dezelfde structuur als een array van objecten:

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

De kennisbank gebruikt een lijst met benoemde tuples:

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

> **In een echte toepassing**, zou de kennisbank afkomstig zijn uit bestanden op schijf, een database, een zoekindex of een API. Voor dit practicum gebruiken we een lijst in het geheugen om het eenvoudig te houden.

---

### Oefening 2: De ophaalfunctie begrijpen

De ophaalstap zoekt de meest relevante chunks voor de vraag van een gebruiker. In dit voorbeeld wordt **overlap van trefwoorden** gebruikt: er wordt geteld hoeveel woorden uit de vraag ook in elke chunk voorkomen:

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

**Zo werkt het:**
1. Splits de vraag op in afzonderlijke woorden
2. Tel voor elke kennischunk hoeveel woorden uit de vraag erin voorkomen
3. Sorteer op overlapscore (van hoog naar laag)
4. Geef de top-k meest relevante chunks terug

> **Afweging:** Overlap van trefwoorden is eenvoudig, maar beperkt; synoniemen en betekenis worden niet begrepen. RAG-systemen voor productie gebruiken doorgaans **embeddingvectoren** en een **vectordatabase** voor semantisch zoeken. Overlap van trefwoorden is echter een uitstekend startpunt en vereist geen extra afhankelijkheden.

---

### Oefening 3: De aangevulde prompt begrijpen

De opgehaalde context wordt ingevoegd in de **systeemprompt** voordat deze naar het model wordt verzonden:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Belangrijke ontwerpkeuzes:
- **"ALLEEN de verstrekte informatie"** — voorkomt dat het model feiten verzint die niet in de context staan
- **"Als de context onvoldoende informatie bevat, moet je dat zeggen"** — moedigt eerlijke antwoorden als ‘Ik weet het niet’ aan
- De context staat in het systeembericht, zodat deze alle antwoorden beïnvloedt

---

### Oefening 4: De RAG-pijplijn uitvoeren

Voer het volledige voorbeeld uit:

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

Je zou drie dingen moeten zien verschijnen:
1. **De vraag** die wordt gesteld
2. **De opgehaalde context** — de geselecteerde chunks uit de kennisbank
3. **Het antwoord** — gegenereerd door het model met uitsluitend die context

Voorbeelduitvoer:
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

Let op hoe het antwoord van het model **is gebaseerd** op de opgehaalde context: het noemt alleen feiten uit de documenten van de kennisbank.

---

### Oefening 5: Experimenteren en uitbreiden

Probeer deze aanpassingen om je begrip te verdiepen:

1. **Wijzig de vraag** — vraag iets wat WEL in de kennisbank staat en iets wat er NIET in staat:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Zegt het model correct ‘Ik weet het niet’ wanneer het antwoord niet in de context staat?

2. **Voeg een nieuwe kennischunk toe** — voeg een nieuwe vermelding toe aan `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Stel nu de vraag over de prijzen opnieuw.

3. **Wijzig `top_k`** — haal meer of minder chunks op:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Welke invloed heeft de hoeveelheid context op de kwaliteit van het antwoord?

4. **Verwijder de instructie om het antwoord op de context te baseren** — wijzig de systeemprompt in alleen ‘Je bent een behulpzame assistent.’ en kijk of het model feiten begint te verzinnen.

---

## Verdieping: RAG optimaliseren voor prestaties op het apparaat

RAG uitvoeren op het apparaat brengt beperkingen met zich mee die je niet in de cloud hebt: beperkt RAM-geheugen, geen aparte GPU (CPU/NPU-uitvoering), en een klein contextvenster voor het model. De ontwerpkeuzes hieronder pakken deze beperkingen rechtstreeks aan en zijn gebaseerd op patronen uit lokale RAG-toepassingen van productiekwaliteit die zijn gebouwd met Foundry Local.

### Chunkstrategie: schuivend venster met vaste grootte

Chunking — documenten opsplitsen in kleinere stukken — is een van de keuzes met de grootste impact in elk RAG-systeem. Voor scenario's op het apparaat is een **schuivend venster met vaste grootte en overlap** een aanbevolen startpunt:

| Parameter | Aanbevolen waarde | Waarom |
|-----------|------------------|-----|
| **Chunkgrootte** | ~200 tokens | Houdt de opgehaalde context compact, zodat er in het contextvenster van Phi-3.5 Mini ruimte overblijft voor de systeemprompt, gespreksgeschiedenis en gegenereerde uitvoer |
| **Overlap** | ~25 tokens (12.5%) | Voorkomt informatieverlies op grenzen tussen chunks — belangrijk voor procedures en stapsgewijze instructies |
| **Tokenisatie** | Splitsen op witruimte | Geen afhankelijkheden, er is geen tokeniseringsbibliotheek nodig. Alle rekenbudget blijft beschikbaar voor de LLM |

De overlap werkt als een schuivend venster: elke nieuwe chunk begint 25 tokens vóór het einde van de vorige, zodat zinnen die over chunkgrenzen heen lopen in beide chunks staan.

> **Waarom geen andere strategieën??**
> - **Splitsen op zinnen** levert onvoorspelbare chunkgroottes op; sommige veiligheidsprocedures bestaan uit één lange zin die niet goed kan worden opgesplitst
> - **Splitsen op basis van secties** (op `##` koppen) levert sterk uiteenlopende chunkgroottes op: sommige zijn te klein, andere te groot voor het contextvenster van het model
> - **Semantische chunking** (detectie van onderwerpen op basis van embeddings) levert de beste zoekkwaliteit op, maar vereist een tweede model in het geheugen naast Phi-3.5 Mini — riskant op hardware met 8-16 GB gedeeld geheugen

### Een stap verder met zoeken: TF-IDF-vectoren

De aanpak met overlap van trefwoorden in dit practicum werkt, maar als je beter wilt zoeken zonder een embeddingmodel toe te voegen, is **TF-IDF (Term Frequency-Inverse Document Frequency)** een uitstekend tussenalternatief:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF zet elke chunk om in een numerieke vector op basis van hoe belangrijk elk woord in die chunk is *ten opzichte van alle chunks*. Op het moment van de vraag wordt de vraag op dezelfde manier omgezet in een vector en vergeleken met cosinusovereenkomst. Je kunt dit implementeren met SQLite en puur JavaScript/of Python — geen vectordatabase en geen embeddings-API.

> **Prestaties:** Cosinusovereenkomst met TF-IDF over chunks met een vaste grootte levert doorgaans **~een zoektijd van 1 ms**, op, vergeleken met ~100-500 ms wanneer een embeddingmodel elke vraag codeert. Alle 20+ documenten kunnen in minder dan een seconde worden opgedeeld in chunks en geïndexeerd.

### Edge/Compacte modus voor apparaten met beperkte mogelijkheden

Wanneer je werkt op zeer beperkte hardware (oudere laptops, tablets, veldapparaten), kun je het resourcegebruik verlagen door drie instellingen aan te passen:

| Instelling | Standaardmodus | Edge/Compacte modus |
|---------|--------------|-------------------|
| **Systeemprompt** | ~300 tokens | ~80 tokens |
| **Maximaal aantal uitvoertokens** | 1024 | 512 |
| **Opgehaalde chunks (top-k)** | 5 | 3 |

Minder opgehaalde chunks betekent minder context die het model moet verwerken, wat de latentie en geheugendruk verlaagt. Een kortere systeemprompt maakt meer ruimte vrij in het contextvenster voor het daadwerkelijke antwoord. Deze afweging is de moeite waard op apparaten waar elke token in het contextvenster telt.

### Eén model in het geheugen

Een van de belangrijkste principes voor RAG op het apparaat: **houd slechts één model geladen**. Als je een embeddingmodel gebruikt voor het ophalen *en* een taalmodel voor het genereren, verdeel je de beperkte NPU-/en RAM-bronnen over twee modellen. Lichtgewicht zoekmethoden (zoals overlap van trefwoorden en TF-IDF) voorkomen dit volledig:

- Geen embeddingmodel dat met de LLM om geheugen concurreert
- Snellere koude start: er hoeft maar één model te worden geladen
- Voorspelbaar geheugengebruik: de LLM krijgt alle beschikbare resources
- Werkt op machines met slechts 8 GB RAM

### SQLite als lokale vectoropslag

Voor kleine tot middelgrote documentverzamelingen (van honderden tot enkele duizenden chunks), **is SQLite snel genoeg** voor brute-force zoeken op cosinusovereenkomst en voegt het geen infrastructuur toe:

- Eén `.db` bestand op schijf — geen serverproces, geen configuratie
- Inbegrepen bij elke belangrijke runtime voor programmeertalen (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Slaat documentchunks en hun TF-IDF-vectoren samen op in één tabel
- Op deze schaal heb je Pinecone, Qdrant, Chroma of FAISS niet nodig

### Prestatieoverzicht

Deze ontwerpkeuzes zorgen samen voor responsieve RAG op hardware voor consumenten:

| Maatstaf | Prestaties op het apparaat |
|--------|----------------------|
| **Zoeklatentie** | ~1 ms (TF-IDF) tot ~5 ms (overlap van trefwoorden) |
| **Invoersnelheid** | 20 documenten opgedeeld in chunks en geïndexeerd in < 1 seconde |
| **Modellen in het geheugen** | 1 (Alleen de LLM — geen embeddingmodel) |
| **Opslagoverhead** | < 1 MB voor chunks + vectoren in SQLite |
| **Koude start** | Eén model laden, geen opstart van een embeddingruntime |
| **Minimale hardwarevereisten** | 8 GB RAM, alleen CPU (geen GPU vereist) |

> **Wanneer opschalen:** Als je opschaalt naar honderden lange documenten, gemengde inhoudstypen (tabellen, code, proza)of semantisch begrip van vragen nodig hebt, kun je overwegen een embeddingmodel toe te voegen en over te stappen op zoeken op basis van vectorovereenkomst. Voor de meeste gebruiksscenario's op het apparaat met gerichte documentverzamelingen levert TF-IDF + SQLite uitstekende resultaten met minimaal resourcegebruik.

---

## Belangrijke concepten

| Concept | Beschrijving |
|---------|-------------|
| **Ophalen** | Relevante documenten uit een kennisbank vinden op basis van de vraag van de gebruiker |
| **Aanvullen** | Opgehaalde documenten als context in de prompt invoegen |
| **Genereren** | De LLM genereert een antwoord dat is gebaseerd op de verstrekte context |
| **Chunking** | Grote documenten opsplitsen in kleinere, gerichte stukken |
| **Antwoorden op context baseren** | Het model beperken tot het gebruik van uitsluitend de verstrekte context (vermindert hallucinaties) |
| **Top-k** | Het aantal meest relevante chunks dat wordt opgehaald |

---

## RAG in productie versus dit practicum

| Aspect | Dit practicum | Geoptimaliseerd voor het apparaat | Productie in de cloud |
|--------|----------|--------------------|-----------------|
| **Kennisbank** | Lijst in het geheugen | Bestanden op schijf, SQLite | Database, zoekindex |
| **Zoeken** | Overlap van trefwoorden | TF-IDF + cosinusovereenkomst | Vector-embeddings + zoeken op overeenkomst |
| **Embeddings** | Niet nodig | Niet nodig — TF-IDF-vectoren | Embeddingmodel (lokaal of in de cloud) |
| **Vectoropslag** | Niet nodig | SQLite (één `.db` bestand) | FAISS, Chroma, Azure AI Search, enz. |
| **Chunking** | Handmatig | Schuivend venster met vaste grootte (~200 tokens, overlap van 25 tokens) | Semantische of recursieve chunking |
| **Modellen in het geheugen** | 1 (LLM) | 1 (LLM) | 2+ (embedding + LLM) |
| **Ophaallatentie** | ~5 ms | ~1 ms | ~100-500 ms |
| **Schaal** | 5 documenten | Honderden documenten | Miljoenen documenten |

De patronen die je hier leert (ophalen, aanvullen, genereren) zijn op elke schaal hetzelfde. De ophaalmethode wordt beter, maar de algehele architectuur blijft identiek. De middelste kolom laat zien wat haalbaar is op het apparaat met lichtgewicht technieken; vaak is dit de ideale keuze voor lokale toepassingen waarbij je cloudcapaciteit inruilt voor privacy, offline mogelijkheden en geen latentie naar externe services.

---

## Belangrijkste inzichten

| Concept | Wat je hebt geleerd |
|---------|------------------|
| RAG-patroon | Ophalen + aanvullen + genereren: geef het model de juiste context en het kan vragen over je gegevens beantwoorden |
| Op het apparaat | Alles wordt lokaal uitgevoerd, zonder cloud-API's of abonnementen op vectordatabases |
| Instructies voor onderbouwing | Beperkingen in de systeemprompt zijn cruciaal om hallucinaties te voorkomen |
| Overlap van trefwoorden | Een eenvoudig maar effectief beginpunt voor het ophalen van informatie |
| TF-IDF + SQLite | Een lichtgewicht upgradepad dat het ophalen van informatie onder 1 ms houdt, zonder embeddingmodel |
| Eén model in het geheugen | Laad geen embeddingmodel naast het LLM op hardware met beperkte middelen |
| Chunkgrootte | Ongeveer 200 tokens met overlap biedt een goede balans tussen ophaalnauwkeurigheid en efficiënt gebruik van het contextvenster |
| Edge/compacte modus | Gebruik minder chunks en kortere prompts voor apparaten met zeer beperkte middelen |
| Universeel patroon | Dezelfde RAG-architectuur werkt voor elke gegevensbron: documenten, databases, API's of wiki's |

> **Wil je een complete RAG-toepassing op het apparaat zien?** Bekijk [Gas Field Local RAG](https://github.com/leestott/local-rag), een productiegerichte offline RAG-agent gebouwd met Foundry Local en Phi-3.5 Mini die deze optimalisatiepatronen demonstreert met een documentenset uit de praktijk.

---

## Volgende stappen

Ga verder naar [Deel 5: AI-agenten bouwen](part5-single-agents.md) om te leren hoe je intelligente agenten bouwt met persona's, instructies en gesprekken met meerdere beurten met behulp van het Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->