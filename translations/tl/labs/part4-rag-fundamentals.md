![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagi 4: Pagbuo ng RAG Application gamit ang Foundry Local

## Pangkalahatang-ideya

Makapangyarihan ang malalaking modelo ng wika, pero ang alam lang nila ay ang nasa kanilang datos ng pagsasanay. **Retrieval-Augmented Generation (RAG)** nilulutas ito sa pamamagitan ng pagbibigay sa modelo ng nauugnay na konteksto sa oras ng pagtatanong—kinukuha mula sa sarili mong mga dokumento, database, o knowledge base.

Sa lab na ito, bubuo ka ng kumpletong pipeline ng RAG na tumatakbo **nang buo sa iyong device** gamit ang Foundry Local. Walang serbisyo sa cloud, vector database, o API para sa embedding—lokal na retrieval at lokal na modelo lamang.

## Mga Layunin sa Pagkatuto

Sa pagtatapos ng lab na ito, magagawa mong:

- Ipaliwanag kung ano ang RAG at kung bakit ito mahalaga para sa mga AI application
- Bumuo ng lokal na knowledge base mula sa mga tekstong dokumento
- Magpatupad ng simpleng function ng retrieval para maghanap ng nauugnay na konteksto
- Bumuo ng system prompt na ibinabatay ang modelo sa mga nakuhang impormasyon
- Patakbuhin sa device ang buong pipeline na Retrieve → Augment → Generate
- Unawain ang mga kapalit sa pagitan ng simpleng retrieval batay sa keyword at vector search

---

## Mga Kinakailangan

- Kumpletuhin ang [Bahagi 3: Paggamit ng Foundry Local SDK kasama ng OpenAI](part3-sdk-and-apis.md)
- Naka-install ang Foundry Local CLI at `phi-3.5-mini` na-download ang modelo

---

## Konsepto: Ano ang RAG?

Kung walang RAG, masasagot lang ng LLM ang mga tanong batay sa datos ng pagsasanay nito—na maaaring luma, kulang, o walang pribado mong impormasyon:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Sa RAG, **kinukuha mo muna** ang mga nauugnay na dokumento, saka **dinadagdagan** ang prompt ng kontekstong iyon bago **bumuo** ng sagot:

![Pipeline ng RAG](../../../translated_images/tl/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Ang mahalagang punto: **hindi kailangang "alam" ng modelo ang sagot; kailangan lang nitong basahin ang mga tamang dokumento.**

---

## Mga Ehersisyo sa Lab

### Ehersisyo 1: Unawain ang Knowledge Base

Buksan ang halimbawa ng RAG para sa wika mo at suriin ang knowledge base:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Isa lamang simpleng listahan ng mga dictionary na may mga field na `title` at `content` :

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

Ang bawat entry ay kumakatawan sa isang "tipak" ng kaalaman—isang nakatuong impormasyon tungkol sa isang paksa.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Ginagamit ng knowledge base ang kaparehong estruktura gaya ng array ng mga object:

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

Gumagamit ang knowledge base ng listahan ng mga pinangalanang tuple:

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

> **Sa totoong application,**, maaaring manggaling ang knowledge base sa mga file sa disk, database, search index, o API. Para sa lab na ito, gumagamit tayo ng listahang nasa memorya para mapanatiling simple ang mga bagay.

---

### Ehersisyo 2: Unawain ang Function ng Retrieval

Hinahanap ng hakbang ng retrieval ang mga tipak na pinakanauugnay sa tanong ng user. Gumagamit ang halimbawang ito ng **pagkakatugma ng mga keyword** —binibilang kung ilang salita sa query ang lumilitaw din sa bawat tipak:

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

**Paano ito gumagana:**
1. Hatiin ang query sa magkakahiwalay na salita
2. Para sa bawat tipak ng kaalaman, bilangin kung ilang salita sa query ang lumilitaw dito
3. Pagbukud-bukurin ayon sa iskor ng pagkakatugma (pinakamataas muna)
4. Ibalik ang nangungunang k pinakanauugnay na tipak

> **Kapalit:** Simple pero limitado ang pagkakatugma ng mga keyword; hindi nito nauunawaan ang mga kasingkahulugan o kahulugan. Karaniwang gumagamit ang mga production RAG system ng **mga embedding vector** at isang **vector database** para sa semantic search. Gayunman, magandang panimulang hakbang ang pagkakatugma ng mga keyword at hindi ito nangangailangan ng karagdagang dependency.

---

### Ehersisyo 3: Unawain ang Pinalawak na Prompt

Isinasama ang nakuhang konteksto sa **system prompt** bago ito ipadala sa modelo:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Mahahalagang desisyon sa disenyo:
- **"ANG impormasyong ibinigay LAMANG"** —pinipigilan nito ang modelo na mag-imbento ng mga impormasyong wala sa konteksto
- **"Kung walang sapat na impormasyon sa konteksto, sabihin ito"** —hinihikayat nito ang tapat na mga sagot na "Hindi ko alam"
- Inilalagay ang konteksto sa system message para maimpluwensiyahan nito ang lahat ng sagot

---

### Ehersisyo 4: Patakbuhin ang Pipeline ng RAG

Patakbuhin ang kumpletong halimbawa:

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

Dapat mong makitang naka-print ang tatlong bagay na ito:
1. **Ang tanong** na itinatanong
2. **Ang nakuhang konteksto** —ang mga tipak na pinili mula sa knowledge base
3. **Ang sagot** —na binuo ng modelo gamit lamang ang kontekstong iyon

Halimbawang output:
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

Pansinin kung paano **nakabatay** ang sagot ng modelo sa nakuhang konteksto—mga impormasyon lang mula sa mga dokumento ng knowledge base ang binabanggit nito.

---

### Ehersisyo 5: Mag-eksperimento at Magpalawak

Subukan ang mga pagbabagong ito para mas mapalalim ang iyong pag-unawa:

1. **Baguhin ang tanong** —magtanong tungkol sa isang bagay na NASA knowledge base kumpara sa isang bagay na WALA RITO:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Tama bang sinasabi ng modelo na "Hindi ko alam" kapag wala sa konteksto ang sagot?

2. **Magdagdag ng bagong tipak ng kaalaman** —magdagdag ng bagong entry sa `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Itanong muli ang tanong tungkol sa presyo.

3. **Baguhin ang `top_k`** —kunin ang mas marami o mas kaunting tipak:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Paano naaapektuhan ng dami ng konteksto ang kalidad ng sagot?

4. **Alisin ang tagubilin sa pagbatay** —palitan ang system prompt ng "Isa kang matulunging assistant." lamang at tingnan kung magsisimulang mag-imbento ng impormasyon ang modelo.

---

## Mas Malalim na Pagtalakay: Pag-optimize ng RAG para sa Performance sa Device

May mga limitasyon ang pagpapatakbo ng RAG sa device na wala sa cloud: limitadong RAM, walang nakalaang GPU (CPU/pagpapatakbo sa NPU), at maliit na window ng konteksto ng modelo. Direktang tinutugunan ng mga desisyon sa disenyo sa ibaba ang mga limitasyong ito at nakabatay ang mga ito sa mga padron mula sa mga lokal na RAG application na ginawa gamit ang Foundry Local at kahawig ng mga nasa aktuwal na production.

### Estratehiya sa Paghiwa-hiwa: Sliding Window na Nakapirmi ang Laki

Ang paghiwa-hiwa—kung paano mo hinahati ang mga dokumento sa mas maliliit na bahagi—ay isa sa mga desisyong may pinakamalaking epekto sa anumang RAG system. Para sa mga sitwasyong tumatakbo sa device, **inirerekomenda bilang panimulang hakbang ang sliding window na nakapirmi ang laki at may overlap** :

| Parameter | Inirerekomendang Halaga | Dahilan |
|-----------|------------------|-----|
| **Laki ng tipak** | ~200 token | Pinananatiling maikli ang nakuhang konteksto, kaya may puwang sa window ng konteksto ng Phi-3.5 Mini para sa system prompt, kasaysayan ng pag-uusap, at nabuong output |
| **Overlap** | ~25 token (12.5%) | Pinipigilan ang pagkawala ng impormasyon sa mga hangganan ng tipak—mahalaga para sa mga pamamaraan at sunod-sunod na tagubilin |
| **Tokenization** | Paghahati batay sa whitespace | Walang dependency na kailangan at hindi kailangan ng library para sa tokenizer. Nananatili sa LLM ang buong badyet sa pagkukuwenta |

Gumagana ang overlap na parang sliding window: nagsisimula ang bawat bagong tipak nang 25 token bago matapos ang nauna, kaya lumilitaw sa parehong tipak ang mga pangungusap na tumatawid sa hangganan.

> **Bakit hindi gumamit ng ibang estratehiya?**
> - **Paghahati batay sa pangungusap** ay nagbubunga ng mga tipak na hindi tiyak ang laki; may mga pamamaraang pangkaligtasan na iisang mahabang pangungusap lang at hindi mahahati nang maayos
> - **Paghahati na may kamalayan sa mga seksyon** (batay sa `##` mga heading) ay lumilikha ng mga tipak na lubhang magkakaiba ang laki—may napakaliit at may napakalaki para sa window ng konteksto ng modelo
> - **Semantic chunking** (pagtukoy sa paksa batay sa embedding) ay nagbibigay ng pinakamahusay na kalidad ng retrieval, pero nangangailangan ng pangalawang modelong nakalagay sa memorya kasabay ng Phi-3.5 Mini—mapanganib ito sa hardware na may 8–16 GB na pinagsasaluhang memorya

### Pag-angat ng Antas ng Retrieval: Mga TF-IDF Vector

Gumagana ang paraan ng pagkakatugma ng keyword sa lab na ito, pero kung gusto mo ng mas mahusay na retrieval nang hindi nagdaragdag ng embedding model, **TF-IDF (Term Frequency-Inverse Document Frequency)** ay napakahusay na gitnang opsyon:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

Ginagawang numerikong vector ng TF-IDF ang bawat tipak batay sa kahalagahan ng bawat salita sa loob nito *kumpara sa lahat ng tipak*. Sa oras ng query, ginagawang vector sa parehong paraan ang tanong at inihahambing gamit ang cosine similarity. Maipatutupad mo ito gamit ang SQLite at purong JavaScript/o Python—walang vector database o embedding API.

> **Performance:** Karaniwang nakakamit ng cosine similarity ng TF-IDF sa mga tipak na nakapirmi ang laki ang **~1ms na retrieval**, kumpara sa ~100–500ms kapag nag-e-encode ng bawat query ang isang embedding model. Mahahati at mai-index ang lahat ng mahigit 20 dokumento nang wala pang isang segundo.

### Edge/Compact Mode para sa mga Device na may Limitadong Kakayahan

Kapag tumatakbo sa hardware na lubhang limitado ang kakayahan (mga lumang laptop, tablet, at device na ginagamit sa field), mababawasan mo ang paggamit ng mga resource sa pamamagitan ng pagpapaliit sa tatlong parameter:

| Setting | Standard Mode | Edge/Compact Mode |
|---------|--------------|-------------------|
| **System prompt** | ~300 token | ~80 token |
| **Pinakamaraming output token** | 1024 | 512 |
| **Mga nakuhang tipak (top-k)** | 5 | 3 |

Kapag mas kaunti ang nakuhang tipak, mas kaunti ang kontekstong kailangang iproseso ng modelo, kaya nababawasan ang latency at bigat sa memorya. Kapag mas maikli ang system prompt, mas malaking bahagi ng window ng konteksto ang naiiwan para sa mismong sagot. Sulit ang kapalit na ito sa mga device kung saan mahalaga ang bawat token ng window ng konteksto.

### Iisang Modelo sa Memorya

Isa sa pinakamahahalagang prinsipyo para sa RAG na tumatakbo sa device: **isa lang ang panatilihing naka-load na modelo**. Kung gagamit ka ng embedding model para sa retrieval *at* language model para sa pagbuo ng sagot, paghahati-hatian ng dalawang modelo ang limitadong resource ng NPU/at RAM. Iniiwasan ito nang tuluyan ng magaang retrieval (gamit ang pagkakatugma ng keyword o TF-IDF) :

- Walang embedding model na nakikipag-agawan sa LLM para sa memorya
- Mas mabilis na cold start—iisa lang ang kailangang i-load na modelo
- Nahuhulaang paggamit ng memorya—nakukuha ng LLM ang lahat ng magagamit na resource
- Gumagana sa mga makinang may 8 GB RAM lamang

### SQLite bilang Lokal na Vector Store

Para sa maliliit hanggang katamtamang koleksiyon ng dokumento (mula ilang daan hanggang ilang libong tipak), **sapat na ang bilis ng SQLite** para sa brute-force na paghahanap gamit ang cosine similarity at wala itong idinadagdag na imprastraktura:

- Iisang `.db` file sa disk—walang server process o kailangang i-configure
- Kasama ito sa lahat ng pangunahing language runtime (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Nag-iimbak ng mga tipak ng dokumento at ng mga TF-IDF vector ng mga ito sa iisang talahanayan
- Hindi kailangan ang Pinecone, Qdrant, Chroma, o FAISS para sa ganitong laki

### Buod ng Performance

Pinagsasama-sama ng mga pagpiling ito sa disenyo ang mabilis at tumutugong RAG sa pangkaraniwang hardware:

| Sukatan | Performance sa Device |
|--------|----------------------|
| **Latency ng retrieval** | ~1ms (TF-IDF) hanggang ~5ms (pagkakatugma ng keyword) |
| **Bilis ng pag-ingest** | Nahati at nai-index ang 20 dokumento sa loob ng < 1 segundo |
| **Mga modelong nasa memorya** | 1 (LLM lamang—walang embedding model) |
| **Dagdag na storage** | < 1 MB para sa mga tipak at vector sa SQLite |
| **Cold start** | Pag-load ng iisang modelo, walang pagsisimula ng embedding runtime |
| **Pinakamababang kailangan sa hardware** | 8 GB RAM, CPU lamang (hindi kailangan ng GPU) |

> **Kailan dapat mag-upgrade:** Kung lalawak ang sistema mo sa daan-daang mahahabang dokumento, halo-halong uri ng nilalaman (mga talahanayan, code, at prosa), o kailangan mo ng semantikong pag-unawa sa mga query, isaalang-alang ang pagdaragdag ng embedding model at paglipat sa vector similarity search. Para sa karamihan ng paggamit sa device na may nakatuong hanay ng mga dokumento, napakahusay ng resulta ng TF-IDF + SQLite habang kaunti lamang ang ginagamit na resource.

---

## Mahahalagang Konsepto

| Konsepto | Paglalarawan |
|---------|-------------|
| **Retrieval** | Paghahanap ng mga nauugnay na dokumento sa knowledge base batay sa query ng user |
| **Augmentation** | Pagsasama ng mga nakuhang dokumento sa prompt bilang konteksto |
| **Generation** | Bumubuo ang LLM ng sagot na nakabatay sa ibinigay na konteksto |
| **Chunking** | Paghahati ng malalaking dokumento sa mas maliliit at nakatuong bahagi |
| **Grounding** | Paglilimita sa modelo upang gamitin lamang ang ibinigay na konteksto (nagpapababa sa pag-iimbento ng impormasyon) |
| **Top-k** | Ang bilang ng pinakanauugnay na tipak na kukunin |

---

## RAG sa Production kumpara sa Lab na Ito

| Aspeto | Lab na Ito | Na-optimize para sa Device | Cloud Production |
|--------|----------|--------------------|-----------------|
| **Knowledge base** | Listahang nasa memorya | Mga file sa disk, SQLite | Database, search index |
| **Retrieval** | Pagkakatugma ng keyword | TF-IDF + cosine similarity | Mga vector embedding + similarity search |
| **Mga embedding** | Hindi kailangan | Wala—mga TF-IDF vector | Embedding model (lokal o cloud) |
| **Vector store** | Hindi kailangan | SQLite (iisang `.db` file) | FAISS, Chroma, Azure AI Search, atbp. |
| **Chunking** | Manuwal | Sliding window na nakapirmi ang laki (~200 token, 25-token na overlap) | Semantic o recursive na chunking |
| **Mga modelong nasa memorya** | 1 (LLM) | 1 (LLM) | 2+ (embedding + LLM) |
| **Latency ng retrieval** | ~5ms | ~1ms | ~100-500ms |
| **Saklaw** | 5 dokumento | Daan-daang dokumento | Milyun-milyong dokumento |

Ang mga pattern na matututuhan mo rito (kunin, dagdagan, buuin) ay pareho sa anumang lawak. Mas napapahusay ang paraan ng retrieval, pero nananatiling pareho ang kabuuang arkitektura. Ipinapakita ng gitnang column kung ano ang makakamit sa mismong device gamit ang magagaan na teknik—madalas, ito ang pinakamainam para sa mga lokal na application kung saan ipinagpapalit mo ang lawak ng cloud para sa privacy, kakayahang gumana offline, at walang latency mula sa mga panlabas na serbisyo.

---

## Mahahalagang Punto

| Konsepto | Mga Natutuhan Mo |
|---------|------------------|
| Pattern ng RAG | Kunin + Dagdagan + Bumuo: ibigay sa modelo ang tamang konteksto para masagot nito ang mga tanong tungkol sa iyong data |
| Sa mismong device | Lokal na tumatakbo ang lahat, nang walang mga cloud API o subscription sa vector database |
| Mga tagubilin para sa paglalapat ng konteksto | Napakahalaga ng mga limitasyon sa system prompt para maiwasan ang mga halusinasyon |
| Pagkakatugma ng mga keyword | Isang simple pero epektibong panimula sa retrieval |
| TF-IDF + SQLite | Isang magaan na opsyon sa pag-upgrade na nagpapanatili sa latency ng retrieval na mas mababa sa 1ms nang walang embedding model |
| Isang modelong nasa memorya | Iwasang mag-load ng embedding model kasabay ng LLM sa hardware na may limitadong kakayahan |
| Laki ng chunk | Binabalanse ng humigit-kumulang 200 token na may overlap ang katumpakan ng retrieval at kahusayan ng context window |
| Edge/compact mode | Gumamit ng mas kaunting chunk at mas maiikling prompt para sa mga device na may mahigpit na limitasyon |
| Pangkalahatang pattern | Gumagana ang parehong arkitektura ng RAG sa anumang pinagmumulan ng data: mga dokumento, database, API, o wiki |

> **Gusto mo bang makakita ng kumpletong RAG application na tumatakbo sa mismong device?** Tingnan ang [Gas Field Local RAG](https://github.com/leestott/local-rag), isang offline na RAG agent na pang-produksiyon, binuo gamit ang Foundry Local at Phi-3.5 Mini, na nagpapakita ng mga pattern na ito ng pag-optimize gamit ang isang dokumentong mula sa totoong mundo.

---

## Mga Susunod na Hakbang

Magpatuloy sa [Bahagi 5: Pagbuo ng mga AI Agent](part5-single-agents.md) upang matutuhan kung paano bumuo ng mga matatalinong agent na may mga persona, tagubilin, at maraming-palitang pag-uusap gamit ang Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->