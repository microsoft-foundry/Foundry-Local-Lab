![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Del 4: Bygga en RAG-applikation med Foundry Local

## Översikt

Stora språkmodeller är kraftfulla, men de känner bara till det som fanns i deras träningsdata. **Retrieval-Augmented Generation (RAG)** löser detta genom att ge modellen relevant kontext vid frågetillfället – hämtad från dina egna dokument, databaser eller kunskapsbaser.

I den här laborationen bygger du en komplett RAG-pipeline som körs **helt på din enhet** med Foundry Local. Inga molntjänster, inga vektordatabaser, inget API för inbäddningar – bara lokal hämtning och en lokal modell.

## Lärandemål

När du har slutfört den här laborationen kan du:

- Förklara vad RAG är och varför det är viktigt för AI-applikationer
- Skapa en lokal kunskapsbas från textdokument
- Implementera en enkel hämtningsfunktion för att hitta relevant kontext
- Skapa en systemprompt som förankrar modellen i hämtade fakta
- Köra hela pipelinen Hämta → Förstärk → Generera på enheten
- Förstå avvägningarna mellan enkel nyckelordshämtning och vektorsökning

---

## Förkunskaper

- Slutför [Del 3: Använda Foundry Local SDK med OpenAI](part3-sdk-and-apis.md)
- Foundry Local CLI installerat och `phi-3.5-mini` modell nedladdad

---

## Begrepp: Vad är RAG?

Utan RAG kan en LLM bara svara utifrån sina träningsdata – som kan vara föråldrade, ofullständiga eller sakna din privata information:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Med RAG **hämtar du** relevanta dokument först och **förstärker sedan** prompten med den kontexten innan **du genererar** ett svar:

![RAG-pipeline](../../../translated_images/sv/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Den viktiga insikten: **modellen behöver inte ”känna till” svaret; den behöver bara läsa rätt dokument.**

---

## Laborationsövningar

### Övning 1: Förstå kunskapsbasen

Öppna RAG-exemplet för ditt språk och granska kunskapsbasen:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Kunskapsbasen är en enkel lista med ordböcker som innehåller `title` och `content` fält:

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

Varje post motsvarar ett ”textavsnitt” med kunskap – en koncentrerad informationsdel om ett ämne.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Kunskapsbasen använder samma struktur som en matris med objekt:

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

Kunskapsbasen använder en lista med namngivna tupler:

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

> **I en verklig applikation**, skulle kunskapsbasen hämtas från filer på disk, en databas, ett sökindex eller ett API. I den här laborationen använder vi en lista i minnet för att hålla det enkelt.

---

### Övning 2: Förstå hämtningsfunktionen

Hämtningssteget hittar de mest relevanta avsnitten för en användares fråga. Det här exemplet använder **överlappning av nyckelord** – det räknar hur många ord i frågan som också förekommer i varje avsnitt:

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

**Så fungerar det:**
1. Dela upp frågan i enskilda ord
2. Räkna för varje kunskapsavsnitt hur många frågeord som förekommer i avsnittet
3. Sortera efter överlappningspoäng (högst först)
4. Returnera de k mest relevanta avsnitten

> **Avvägning:** Överlappning av nyckelord är enkelt men begränsat; metoden förstår inte synonymer eller betydelse. RAG-system i produktion använder vanligtvis **inbäddningsvektorer** och en **vektordatabas** för semantisk sökning. Överlappning av nyckelord är ändå en utmärkt startpunkt och kräver inga extra beroenden.

---

### Övning 3: Förstå den förstärkta prompten

Den hämtade kontexten infogas i **systemprompten** innan den skickas till modellen:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Viktiga designbeslut:
- **"ENDAST den information som tillhandahålls"** – hindrar modellen från att hallucinera fakta som inte finns i kontexten
- **"Om kontexten inte innehåller tillräcklig information ska du säga det"** – uppmuntrar ärliga svar av typen ”Jag vet inte”
- Kontexten placeras i systemmeddelandet så att den påverkar alla svar

---

### Övning 4: Kör RAG-pipelinen

Kör hela exemplet:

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

Du bör se tre saker skrivas ut:
1. **Frågan** som ställs
2. **Den hämtade kontexten** – de avsnitt som valts från kunskapsbasen
3. **Svaret** – genererat av modellen med enbart den kontexten

Exempelutdata:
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

Lägg märke till hur modellens svar är **förankrat** i den hämtade kontexten – det nämner bara fakta från kunskapsbasens dokument.

---

### Övning 5: Experimentera och bygg vidare

Prova de här ändringarna för att fördjupa din förståelse:

1. **Ändra frågan** – fråga om något som FINNS i kunskapsbasen och sedan om något som INTE FINNS där:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Säger modellen korrekt ”Jag vet inte” när svaret inte finns i kontexten?

2. **Lägg till ett nytt kunskapsavsnitt** – lägg till en ny post i `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Ställ nu prisfrågan igen.

3. **Ändra `top_k`** – hämta fler eller färre avsnitt:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Hur påverkar mängden kontext svarets kvalitet?

4. **Ta bort förankringsinstruktionen** – ändra systemprompten till bara ”Du är en hjälpsam assistent.” och se om modellen börjar hallucinera fakta.

---

## Fördjupning: Optimera RAG för prestanda på enheten

Att köra RAG på enheten innebär begränsningar som du inte har i molnet: begränsat RAM-minne, ingen dedikerad GPU (CPU-/eller NPU-körning), och ett litet kontextfönster för modellen. Designbesluten nedan hanterar dessa begränsningar direkt och bygger på mönster från lokala RAG-applikationer av produktionstyp som har byggts med Foundry Local.

### Strategi för textsegmentering: glidande fönster med fast storlek

Textsegmentering – hur du delar upp dokument i mindre delar – är ett av de mest betydelsefulla besluten i alla RAG-system. För scenarier där körningen sker på enheten är ett **glidande fönster med fast storlek och överlappning** en rekommenderad startpunkt:

| Parameter | Rekommenderat värde | Varför |
|-----------|------------------|-----|
| **Segmentstorlek** | ~200 token | Håller den hämtade kontexten kompakt och lämnar utrymme i Phi-3.5 Minis kontextfönster för systemprompten, konversationshistoriken och genererad utdata |
| **Överlappning** | ~25 token (12.5%) | Förhindrar informationsförlust vid segmentgränser – viktigt för procedurer och stegvisa instruktioner |
| **Tokenisering** | Uppdelning vid blanksteg | Inga beroenden och inget tokeniseringsbibliotek behövs. Hela beräkningsbudgeten kan användas av LLM:en |

Överlappningen fungerar som ett glidande fönster: varje nytt segment börjar 25 token före det föregående segmentets slut, så meningar som sträcker sig över segmentgränser förekommer i båda segmenten.

> **Varför inte andra strategier??**
> - **Uppdelning efter meningar** ger oförutsägbara segmentstorlekar; vissa säkerhetsprocedurer består av en enda lång mening som inte lämpar sig för uppdelning
> - **Uppdelning efter avsnitt** (utifrån `##` rubriker) skapar mycket varierande segmentstorlekar – vissa blir för små, andra för stora för modellens kontextfönster
> - **Semantisk segmentering** (ämnesidentifiering baserad på inbäddningar) ger den bästa hämtningskvaliteten, men kräver en andra modell i minnet vid sidan av Phi-3.5 Mini – riskabelt på maskinvara med 8–16 GB delat minne

### Nästa steg inom hämtning: TF-IDF-vektorer

Metoden med överlappande nyckelord i den här laborationen fungerar, men om du vill förbättra hämtningen utan att lägga till en inbäddningsmodell är **TF-IDF (Term Frequency-Inverse Document Frequency)** ett utmärkt mellanting:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF omvandlar varje segment till en numerisk vektor baserad på hur viktig varje term är i segmentet *i förhållande till alla segment*. Vid frågetillfället vektoriseras frågan på samma sätt och jämförs med cosinuslikhet. Du kan implementera detta med SQLite och ren JavaScript/eller Python – ingen vektordatabas och inget API för inbäddningar.

> **Prestanda:** Cosinuslikhet med TF-IDF över segment med fast storlek ger vanligtvis **~1 ms för hämtning**, jämfört med ~100–500 ms när en inbäddningsmodell kodar varje fråga. Alla 20+ dokument kan segmenteras och indexeras på under en sekund.

### Edge/Kompakt läge för begränsade enheter

När du kör på mycket begränsad maskinvara (äldre bärbara datorer, surfplattor och fältenheter), kan du minska resursanvändningen genom att dra ned på tre inställningar:

| Inställning | Standardläge | Edge-/kompaktläge |
|---------|--------------|-------------------|
| **Systemprompt** | ~300 token | ~80 token |
| **Maximalt antal utdatatoken** | 1024 | 512 |
| **Hämtade segment (topp-k)** | 5 | 3 |

Färre hämtade segment innebär mindre kontext för modellen att bearbeta, vilket minskar svarstiden och minnesbelastningen. En kortare systemprompt frigör mer av kontextfönstret för själva svaret. Den här avvägningen är värd att göra på enheter där varje token i kontextfönstret räknas.

### En enda modell i minnet

En av de viktigaste principerna för RAG på enheten är att **bara ha en modell inläst åt gången**. Om du använder en inbäddningsmodell för hämtning *och* en språkmodell för generering delar du de begränsade NPU- och/RAM-resurserna mellan två modeller. Lättviktig hämtning med (överlappande nyckelord eller TF-IDF) undviker detta helt:

- Ingen inbäddningsmodell som konkurrerar med LLM:en om minne
- Snabbare kallstart – bara en modell behöver läsas in
- Förutsägbar minnesanvändning – LLM:en får alla tillgängliga resurser
- Fungerar på datorer med så lite som 8 GB RAM

### SQLite som lokal vektorlagring

För små till medelstora dokumentsamlingar (från hundratals till några tusen segment), **är SQLite tillräckligt snabbt** för brute force-sökning med cosinuslikhet och tillför ingen infrastruktur:

- En enda `.db` fil på disk – ingen serverprocess och ingen konfiguration
- Ingår i alla större språkdistributioner (Python `sqlite3`, Node.js `better-sqlite3`och .NET `Microsoft.Data.Sqlite`)
- Lagrar dokumentsegment och deras TF-IDF-vektorer i en och samma tabell
- Du behöver inte Pinecone, Qdrant, Chroma eller FAISS i den här skalan

### Prestandasammanfattning

Tillsammans ger dessa designval responsiv RAG på konsumentmaskinvara:

| Mått | Prestanda på enheten |
|--------|----------------------|
| **Hämtningsfördröjning** | ~1 ms (TF-IDF) till ~5 ms (överlappande nyckelord) |
| **Inläsningshastighet** | 20 dokument segmenteras och indexeras på < 1 sekund |
| **Modeller i minnet** | 1 (Endast LLM – ingen inbäddningsmodell) |
| **Lagringsutrymme** | < 1 MB för segment och vektorer i SQLite |
| **Kallstart** | En enda modell läses in; ingen start av körningsmiljö för inbäddningar |
| **Minimikrav på maskinvara** | 8 GB RAM, endast CPU (ingen GPU krävs) |

> **När du bör uppgradera:** Om du skalar upp till hundratals långa dokument, blandade innehållstyper (tabeller, kod och löptext), eller behöver semantisk förståelse av frågor kan du överväga att lägga till en inbäddningsmodell och byta till vektorsökning efter likhet. För de flesta användningsfall på enheten med fokuserade dokumentsamlingar ger TF-IDF + SQLite utmärkta resultat med minimal resursanvändning.

---

## Viktiga begrepp

| Begrepp | Beskrivning |
|---------|-------------|
| **Hämtning** | Hitta relevanta dokument i en kunskapsbas utifrån användarens fråga |
| **Förstärkning** | Infoga hämtade dokument i prompten som kontext |
| **Generering** | LLM:en skapar ett svar som är förankrat i den angivna kontexten |
| **Textsegmentering** | Dela upp stora dokument i mindre, fokuserade delar |
| **Förankring** | Begränsa modellen till att endast använda den angivna kontexten (minskar hallucinationer) |
| **Topp-k** | Antalet mest relevanta segment som ska hämtas |

---

## RAG i produktion jämfört med den här laborationen

| Aspekt | Den här laborationen | Optimerat för körning på enheten | Molnproduktion |
|--------|----------|--------------------|-----------------|
| **Kunskapsbas** | Lista i minnet | Filer på disk, SQLite | Databas, sökindex |
| **Hämtning** | Överlappande nyckelord | TF-IDF + cosinuslikhet | Vektorinbäddningar + likhetssökning |
| **Inbäddningar** | Behövs inte | Inga – TF-IDF-vektorer | Inbäddningsmodell (lokal eller i molnet) |
| **Vektorlager** | Behövs inte | SQLite (en enda `.db` fil) | FAISS, Chroma, Azure AI Search med flera |
| **Textsegmentering** | Manuell | Glidande fönster med fast storlek (~200 token, 25 tokens överlappning) | Semantisk eller rekursiv segmentering |
| **Modeller i minnet** | 1 (LLM) | 1 (LLM) | 2+ (inbäddning + LLM) |
| **Hämtningsfördröjning** | ~5 ms | ~1 ms | ~100–500 ms |
| **Skala** | 5 dokument | Hundratals dokument | Miljontals dokument |

De mönster du lär dig här (hämta, utöka, generera) är desamma oavsett skala. Hämtningsmetoden förbättras, men den övergripande arkitekturen förblir densamma. Den mittersta kolumnen visar vad som är möjligt på enheten med lätta tekniker – ofta den bästa kompromissen för lokala applikationer där du byter molnskala mot integritet, möjlighet att arbeta offline och noll fördröjning till externa tjänster.

---

## Viktigaste lärdomarna

| Begrepp | Vad du har lärt dig |
|---------|------------------|
| RAG-mönster | Hämta + utöka + generera: ge modellen rätt kontext så kan den svara på frågor om dina data |
| På enheten | Allt körs lokalt utan moln-API:er eller abonnemang på vektordatabaser |
| Förankringsinstruktioner | Begränsningar i systemprompten är avgörande för att förhindra hallucinationer |
| Nyckelordsöverlappning | En enkel men effektiv startpunkt för hämtning |
| TF-IDF + SQLite | En lättviktig uppgraderingsväg som håller hämtningen under 1 ms utan en inbäddningsmodell |
| En modell i minnet | Undvik att läsa in en inbäddningsmodell tillsammans med LLM:en på hårdvara med begränsade resurser |
| Chunkstorlek | Cirka 200 token med överlapp ger en bra balans mellan hämtningsprecision och effektiv användning av kontextfönstret |
| Edge/kompakt läge | Använd färre chunkar och kortare prompter på enheter med mycket begränsade resurser |
| Universellt mönster | Samma RAG-arkitektur fungerar med alla datakällor: dokument, databaser, API:er eller wikis |

> **Vill du se ett komplett RAG-program som körs på enheten?** Ta en titt på [Gas Field Local RAG](https://github.com/leestott/local-rag), en offlinebaserad RAG-agent av produktionskvalitet, byggd med Foundry Local och Phi-3.5 Mini, som demonstrerar dessa optimeringsmönster med en verklig dokumentuppsättning.

---

## Nästa steg

Fortsätt till [Del 5: Bygga AI-agenter](part5-single-agents.md) för att lära dig bygga intelligenta agenter med personligheter, instruktioner och konversationer med flera turer med Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->