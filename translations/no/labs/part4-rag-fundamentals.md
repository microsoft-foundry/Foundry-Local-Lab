![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 4: Bygging av en RAG-applikasjon med Foundry Local

## Oversikt

Store språkmodeller er kraftige, men de kjenner bare til det som var med i treningsdataene deres. **Hentingsforsterket generering (RAG)** løser dette ved å gi modellen relevant kontekst på forespørselstidspunktet – hentet fra dine egne dokumenter, databaser eller kunnskapsbaser.

I denne øvingen skal du bygge en komplett RAG-pipeline som kjøres **utelukkende på enheten din** med Foundry Local. Ingen skytjenester, ingen vektordatabaser, ingen API for innebygginger – bare lokal henting og en lokal modell.

## Læringsmål

Når du er ferdig med denne øvingen, skal du kunne:

- Forklare hva RAG er, og hvorfor det er viktig for KI-applikasjoner
- Bygge en lokal kunnskapsbase fra tekstdokumenter
- Implementere en enkel hente-funksjon for å finne relevant kontekst
- Sette sammen en systeminstruksjon som forankrer modellen i hentede fakta
- Kjøre hele pipelinen Hent → Utvid → Generer på enheten
- Forstå avveiningene mellom enkel nøkkelordhenting og vektorsøk

---

## Forutsetninger

- Fullfør [Del 3: Bruk av Foundry Local SDK med OpenAI](part3-sdk-and-apis.md)
- Foundry Local CLI er installert og `phi-3.5-mini` modellen er lastet ned

---

## Konsept: Hva er RAG?

Uten RAG kan en LLM bare svare ut fra treningsdataene sine – som kan være utdaterte, ufullstendige eller mangle privat informasjon:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Med RAG **henter du** først relevante dokumenter, og **utvider** deretter instruksjonen med denne konteksten før du **genererer** et svar:

![RAG-pipeline](../../../translated_images/no/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Den viktigste innsikten: **modellen trenger ikke å «vite» svaret; den trenger bare å lese de riktige dokumentene.**

---

## Øvelser

### Øvelse 1: Bli kjent med kunnskapsbasen

Åpne RAG-eksemplet for språket ditt, og undersøk kunnskapsbasen:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Kunnskapsbasen er en enkel liste med ordbøker som har feltene `title` og `content` :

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

Hver oppføring representerer en «del» av kunnskapen – en avgrenset informasjonsbit om ett emne.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Kunnskapsbasen bruker samme struktur som en matrise med objekter:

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

Kunnskapsbasen bruker en liste med navngitte tupler:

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

> **I en virkelig applikasjon**, ville kunnskapsbasen kommet fra filer på disk, en database, en søkeindeks eller et API. I denne øvingen bruker vi en liste i minnet for å holde det enkelt.

---

### Øvelse 2: Forstå hente-funksjonen

Hentetrinnet finner de mest relevante delene for brukerens spørsmål. Dette eksemplet bruker **overlapp mellom nøkkelord** – det teller hvor mange ord i spørsmålet som også finnes i hver del:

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

**Slik fungerer det:**
1. Del spørsmålet opp i enkeltord
2. Tell hvor mange av spørsmålsordene som forekommer i hver kunnskapsdel
3. Sorter etter overlappscore (høyest først)
4. Returner de k mest relevante delene

> **Avveining:** Overlapp mellom nøkkelord er enkelt, men begrenset; det forstår ikke synonymer eller betydning. RAG-systemer i produksjon bruker vanligvis **vektorrepresentasjoner** og en **vektordatabase** til semantisk søk. Overlapp mellom nøkkelord er likevel et godt utgangspunkt og krever ingen ekstra avhengigheter.

---

### Øvelse 3: Forstå den utvidede instruksjonen

Den hentede konteksten settes inn i **systeminstruksjonen** før den sendes til modellen:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Viktige designvalg:
- **"BARE informasjonen som er oppgitt"** – hindrer modellen i å dikte opp fakta som ikke finnes i konteksten
- **"Hvis konteksten ikke inneholder nok informasjon, skal du si det"** – oppmuntrer til ærlige svar av typen «Jeg vet ikke»
- Konteksten plasseres i systemmeldingen, slik at den påvirker alle svar

---

### Øvelse 4: Kjør RAG-pipelinen

Kjør hele eksemplet:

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

Du skal se tre ting bli skrevet ut:
1. **Spørsmålet** som stilles
2. **Den hentede konteksten** – delene som er valgt fra kunnskapsbasen
3. **Svaret** – generert av modellen ved bruk av bare denne konteksten

Eksempel på utdata:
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

Legg merke til at modellens svar er **forankret** i den hentede konteksten – det nevner bare fakta fra dokumentene i kunnskapsbasen.

---

### Øvelse 5: Eksperimenter og bygg videre

Prøv disse endringene for å få en dypere forståelse:

1. **Endre spørsmålet** – spør om noe som FINNES i kunnskapsbasen, og deretter om noe som IKKE FINNES:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Sier modellen riktig «Jeg vet ikke» når svaret ikke finnes i konteksten?

2. **Legg til en ny kunnskapsdel** – legg til en ny oppføring i `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Still nå spørsmålet om priser på nytt.

3. **Endre `top_k`** – hent flere eller færre deler:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Hvordan påvirker mengden kontekst kvaliteten på svaret?

4. **Fjern forankringsinstruksjonen** – endre systeminstruksjonen til bare «Du er en hjelpsom assistent.» og se om modellen begynner å dikte opp fakta.

---

## Fordypning: Optimalisering av RAG for ytelse på enheten

Når RAG kjøres på enheten, oppstår det begrensninger som ikke finnes i skyen: begrenset RAM, ingen dedikert GPU (CPU/NPU-kjøring), og et lite kontekstvindu for modellen. Designvalgene nedenfor tar direkte hensyn til disse begrensningene og bygger på mønstre fra lokale RAG-applikasjoner av produksjonskvalitet som er bygget med Foundry Local.

### Oppdeling i tekstbiter: Glidende vindu med fast størrelse

Oppdeling i tekstbiter – hvordan dokumenter deles opp i mindre deler – er et av valgene som har størst innvirkning i ethvert RAG-system. For scenarier der kjøringen skjer på enheten, anbefales det å begynne med et **glidende vindu med fast størrelse og overlapp** :

| Parameter | Anbefalt verdi | Hvorfor |
|-----------|------------------|-----|
| **Størrelse på tekstbit** | ~200 tokener | Holder den hentede konteksten kompakt og gir plass i kontekstvinduet til Phi-3.5 Mini for systeminstruksjonen, samtalehistorikken og generert utdata |
| **Overlapp** | ~25 tokener (12.5%) | Hindrer informasjonstap ved grensene mellom tekstbiter – viktig for prosedyrer og trinnvise instruksjoner |
| **Tokenisering** | Oppdeling ved mellomrom | Ingen avhengigheter og ikke behov for et tokeniseringsbibliotek. Hele beregningsbudsjettet går til LLM-en |

Overlappen fungerer som et glidende vindu: Hver nye del begynner 25 tokener før den forrige delen sluttet, slik at setninger som går over grensene mellom delene, vises i begge delene.

> **Hvorfor ikke andre strategier??**
> - **Oppdeling etter setninger** gir uforutsigbare størrelser på tekstbitene; enkelte sikkerhetsprosedyrer består av én lang setning som ikke egner seg for oppdeling
> - **Oppdeling etter seksjoner** (basert på `##` overskrifter) gir svært ulike størrelser på tekstbitene – noen blir for små, andre for store for modellens kontekstvindu
> - **Semantisk oppdeling** (emneidentifisering basert på innebygginger) gir best kvalitet på hentingen, men krever en ekstra modell i minnet sammen med Phi-3.5 Mini – risikabelt på maskinvare med 8–16 GB delt minne

### Bedre henting: TF-IDF-vektorer

Metoden med overlapp mellom nøkkelord i denne øvingen fungerer, men hvis du ønsker bedre henting uten å legge til en modell for innebygginger, er **TF-IDF (Term Frequency-Inverse Document Frequency)** et utmerket kompromiss:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF gjør hver del om til en numerisk vektor basert på hvor viktig hvert ord er i den aktuelle delen *sammenlignet med alle delene*. Når et spørsmål stilles, gjøres det om til en vektor på samme måte og sammenlignes ved hjelp av cosinuslikhet. Du kan implementere dette med SQLite og ren JavaScript/eller Python – ingen vektordatabase og ikke noe API for innebygginger.

> **Ytelse:** Cosinuslikhet med TF-IDF over tekstbiter med fast størrelse gir vanligvis **~1 ms hentetid**, sammenlignet med ~100–500 ms når en modell for innebygginger koder hvert spørsmål. Alle de over 20 dokumentene kan deles opp og indekseres på under ett sekund.

### Edge/Kompaktmodus for enheter med begrensede ressurser

Når kjøringen skjer på svært begrenset maskinvare (eldre bærbare datamaskiner, nettbrett, feltenheter), kan du redusere ressursbruken ved å justere tre innstillinger:

| Innstilling | Standardmodus | Edge/Kompaktmodus |
|---------|--------------|-------------------|
| **Systeminstruksjon** | ~300 tokener | ~80 tokener |
| **Maksimalt antall utdatatokener** | 1024 | 512 |
| **Hentede tekstbiter (topp k)** | 5 | 3 |

Færre hentede tekstbiter betyr mindre kontekst som modellen må behandle, noe som reduserer forsinkelse og minnebelastning. En kortere systeminstruksjon frigjør mer av kontekstvinduet til selve svaret. Denne avveiningen er verdt det på enheter der hvert token i kontekstvinduet teller.

### Én modell i minnet

Et av de viktigste prinsippene for RAG på enheten er å **bare ha én modell lastet inn**. Hvis du bruker en modell for innebygginger til henting *og* en språkmodell til generering, fordeler du begrensede NPU- og/RAM-ressurser mellom to modeller. Lettvektsmetoder for henting, som (overlapp mellom nøkkelord og TF-IDF,) unngår dette helt:

- Ingen modell for innebygginger som konkurrerer med LLM-en om minnet
- Raskere kaldstart – bare én modell å laste inn
- Forutsigbar minnebruk – LLM-en får alle tilgjengelige ressurser
- Fungerer på maskiner med så lite som 8 GB RAM

### SQLite som lokal vektorlager

For små og mellomstore dokumentsamlinger (fra noen hundre til noen få tusen tekstbiter), **er SQLite raskt nok** til direkte søk etter cosinuslikhet og krever ingen infrastruktur:

- Én `.db` fil på disk – ingen serverprosess eller konfigurasjon
- Følger med alle større språkkjøremiljøer (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Lagrer dokumentbiter sammen med TF-IDF-vektorene deres i én tabell
- Du trenger ikke Pinecone, Qdrant, Chroma eller FAISS i denne størrelsesklassen

### Ytelsesoppsummering

Disse designvalgene gir rask RAG på maskinvare for vanlige forbrukere:

| Måling | Ytelse på enheten |
|--------|----------------------|
| **Henteforsinkelse** | ~1 ms (TF-IDF) til ~5 ms (overlapp mellom nøkkelord) |
| **Inntakshastighet** | 20 dokumenter delt opp og indeksert på < 1 sekund |
| **Modeller i minnet** | 1 (Bare LLM – ingen modell for innebygginger) |
| **Lagringsbehov** | < 1 MB for tekstbiter og vektorer i SQLite |
| **Kaldstart** | Laster inn én modell; ingen oppstart av kjøremiljø for innebygginger |
| **Minimumskrav til maskinvare** | 8 GB RAM, bare CPU (ingen GPU nødvendig) |

> **Når bør du oppgradere?:** Hvis du skalerer opp til hundrevis av lange dokumenter, ulike innholdstyper (tabeller, kode, prosa), eller trenger semantisk forståelse av spørsmål, bør du vurdere å legge til en modell for innebygginger og bytte til vektorsøking etter likhet. For de fleste bruksområder på enheten med avgrensede dokumentsamlinger gir TF-IDF + SQLite utmerkede resultater med minimalt ressursforbruk.

---

## Viktige begreper

| Begrep | Beskrivelse |
|---------|-------------|
| **Henting** | Finne relevante dokumenter i en kunnskapsbase basert på brukerens spørsmål |
| **Utvidelse** | Sette inn hentede dokumenter i instruksjonen som kontekst |
| **Generering** | LLM-en lager et svar som er forankret i den oppgitte konteksten |
| **Oppdeling i tekstbiter** | Dele store dokumenter opp i mindre, avgrensede deler |
| **Forankring** | Begrense modellen til å bare bruke den oppgitte konteksten (reduserer hallusinering) |
| **Topp k** | Antallet av de mest relevante tekstbitene som skal hentes |

---

## RAG i produksjon sammenlignet med denne øvingen

| Aspekt | Denne øvingen | Optimalisert for enheten | Produksjon i skyen |
|--------|----------|--------------------|-----------------|
| **Kunnskapsbase** | Liste i minnet | Filer på disk, SQLite | Database, søkeindeks |
| **Henting** | Overlapp mellom nøkkelord | TF-IDF + cosinuslikhet | Vektorinnebygginger + likhetssøk |
| **Innebygginger** | Ikke nødvendig | Ingen – TF-IDF-vektorer | Modell for innebygginger (lokal eller i skyen) |
| **Vektorlager** | Ikke nødvendig | SQLite (én `.db` fil) | FAISS, Chroma, Azure AI Search osv. |
| **Oppdeling i tekstbiter** | Manuell | Glidende vindu med fast størrelse (~200 tokener, 25 tokener overlapp) | Semantisk eller rekursiv oppdeling |
| **Modeller i minnet** | 1 (LLM) | 1 (LLM) | 2+ (modell for innebygginger + LLM) |
| **Henteforsinkelse** | ~5 ms | ~1 ms | ~100–500 ms |
| **Skalering** | 5 dokumenter | Hundrevis av dokumenter | Millioner av dokumenter |

Mønstrene du lærer her (hente, utvide, generere) er de samme uansett skala. Hentemetoden blir bedre, men den overordnede arkitekturen forblir identisk. Kolonnen i midten viser hva som er mulig på enheten med lette teknikker, ofte det optimale valget for lokale applikasjoner der du bytter skybasert skala mot personvern, mulighet for bruk uten nett og null forsinkelse fra eksterne tjenester.

---

## Viktige lærdommer

| Konsept | Dette har du lært |
|---------|------------------|
| RAG-mønster | Hent + utvid + generer: Gi modellen riktig kontekst, så kan den svare på spørsmål om dataene dine |
| På enheten | Alt kjører lokalt, uten sky-API-er eller abonnementer på vektordatabaser |
| Instruksjoner for forankring | Begrensninger i systemprompten er avgjørende for å forhindre hallusinering |
| Søkeordoverlapp | Et enkelt, men effektivt utgangspunkt for informasjonsinnhenting |
| TF-IDF + SQLite | En lett oppgraderingsvei som holder informasjonsinnhentingen under 1 ms uten en embeddingmodell |
| Én modell i minnet | Unngå å laste inn en embeddingmodell ved siden av LLM-en på maskinvare med begrensede ressurser |
| Delstørrelse | Omtrent 200 tokener med overlapp gir en god balanse mellom presis informasjonsinnhenting og effektiv bruk av kontekstvinduet |
| Edge/kompakt modus | Bruk færre deler og kortere prompter på enheter med svært begrensede ressurser |
| Universelt mønster | Den samme RAG-arkitekturen fungerer med alle datakilder: dokumenter, databaser, API-er eller wikier |

> **Vil du se en komplett RAG-applikasjon som kjører på enheten?** Ta en titt på [Gas Field Local RAG](https://github.com/leestott/local-rag), en offline-RAG-agent i produksjonsstil bygget med Foundry Local og Phi-3.5 Mini, som viser disse optimaliseringsmønstrene med et realistisk dokumentsett.

---

## Neste steg

Gå videre til [Del 5: Bygging av AI-agenter](part5-single-agents.md) for å lære hvordan du bygger intelligente agenter med personaer, instruksjoner og samtaler med flere meldingsrunder ved hjelp av Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->