![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Sehemu ya 4: Kuunda Programu ya RAG kwa Foundry Local

## Muhtasari

Miundo Mikubwa ya Lugha ina uwezo mkubwa, lakini inajua tu yaliyokuwapo kwenye data yake ya mafunzo. **Uzalishaji Ulioboreshwa kwa Urejeshaji (RAG)** hutatua tatizo hili kwa kuupa modeli muktadha unaofaa wakati wa kuuliza swali — unaopatikana kutoka kwenye hati, hifadhidata au misingi ya maarifa yako.

Katika maabara hii utaunda mfumo kamili wa RAG unaoendeshwa **kwenye kifaa chako pekee** kwa kutumia Foundry Local. Hakuna huduma za wingu, hifadhidata za vekta wala API ya embeddings — ni urejeshaji wa ndani na modeli ya ndani tu.

## Malengo ya Kujifunza

Mwisho wa maabara hii utaweza:

- Kueleza RAG ni nini na kwa nini ni muhimu kwa programu za AI
- Kuunda msingi wa maarifa wa ndani kutoka kwa hati za maandishi
- Kutekeleza kitendakazi rahisi cha urejeshaji ili kupata muktadha unaofaa
- Kutunga kidokezo cha mfumo kinachoiweka modeli kwenye msingi wa ukweli uliorejeshwa
- Kuendesha mchakato mzima wa Rejesha → Boresha → Zalisha kwenye kifaa
- Kuelewa tofauti kati ya urejeshaji rahisi wa maneno muhimu na utafutaji wa vekta

---

## Masharti ya Awali

- Kamilisha [Sehemu ya 3: Kutumia Foundry Local SDK pamoja na OpenAI](part3-sdk-and-apis.md)
- CLI ya Foundry Local imesakinishwa na `phi-3.5-mini` modeli imepakuliwa

---

## Dhana: RAG ni nini?

Bila RAG, LLM inaweza kujibu tu kutokana na data yake ya mafunzo — ambayo huenda imepitwa na wakati, haijakamilika au haina taarifa zako za faragha:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Kwa RAG, kwanza **unarejesha** hati zinazofaa, kisha **unaboresha** kidokezo kwa muktadha huo kabla ya **kuzalisha** jibu:

![Mchakato wa RAG](../../../translated_images/sw/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Jambo muhimu ni hili: **modeli haihitaji "kujua" jibu; inahitaji tu kusoma hati zinazofaa.**

---

## Mazoezi ya Maabara

### Zoezi la 1: Fahamu Msingi wa Maarifa

Fungua mfano wa RAG wa lugha yako na uchunguze msingi wa maarifa:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Msingi wa maarifa ni orodha rahisi ya kamusi zilizo na sehemu za `title` na `content` :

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

Kila kipengee kinawakilisha "kipande" cha maarifa — taarifa fupi inayolenga mada moja.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Msingi wa maarifa unatumia muundo huohuo kama mkusanyiko wa objekti:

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

Msingi wa maarifa unatumia orodha ya tuples zenye majina:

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

> **Katika programu halisi**, msingi wa maarifa ungepatikana kutoka kwenye faili kwenye diski, hifadhidata, faharasa ya utafutaji au API. Kwa maabara hii, tunatumia orodha iliyo kwenye kumbukumbu ili kurahisisha mambo.

---

### Zoezi la 2: Fahamu Kitendakazi cha Urejeshaji

Hatua ya urejeshaji hupata vipande vinavyohusiana zaidi na swali la mtumiaji. Mfano huu unatumia **ulinganifu wa maneno muhimu** — huhesabu maneno mangapi ya swali yanapatikana pia kwenye kila kipande:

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

**Jinsi inavyofanya kazi:**
1. Gawa swali katika maneno mahususi
2. Kwa kila kipande cha maarifa, hesabu maneno mangapi ya swali yanapatikana kwenye kipande hicho
3. Panga kwa alama ya ulinganifu (ya juu zaidi kwanza)
4. Rejesha vipande k vinavyohusiana zaidi

> **Mabadilishano:** Ulinganifu wa maneno muhimu ni rahisi lakini una mipaka; hauelewi visawe wala maana. Kwa kawaida mifumo ya RAG ya uzalishaji hutumia **vekta za embeddings** na **hifadhidata ya vekta** kwa utafutaji wa kisemantiki. Hata hivyo, ulinganifu wa maneno muhimu ni mwanzo mzuri na hauhitaji vitegemezi vya ziada.

---

### Zoezi la 3: Fahamu Kidokezo Kilichoboreshwa

Muktadha uliorejeshwa huingizwa kwenye **kidokezo cha mfumo** kabla ya kutumwa kwa modeli:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Maamuzi muhimu ya usanifu:
- **"Taarifa zilizotolewa PEKEE"** — huzuia modeli kubuni ukweli usiopatikana kwenye muktadha
- **"Ikiwa muktadha hauna taarifa za kutosha, sema hivyo"** — huhimiza majibu ya kweli ya aina ya "Sijui"
- Muktadha huwekwa kwenye ujumbe wa mfumo ili uathiri majibu yote

---

### Zoezi la 4: Endesha Mfumo wa RAG

Endesha mfano kamili:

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

Unapaswa kuona vitu vitatu vikichapishwa:
1. **Swali** linaloulizwa
2. **Muktadha uliorejeshwa** — vipande vilivyochaguliwa kutoka kwenye msingi wa maarifa
3. **Jibu** — lililozalishwa na modeli kwa kutumia muktadha huo pekee

Matokeo ya mfano:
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

Angalia jinsi jibu la modeli lilivyo **limeegemezwa** kwenye muktadha uliorejeshwa — linataja tu ukweli kutoka kwenye hati za msingi wa maarifa.

---

### Zoezi la 5: Jaribu na Panua

Jaribu marekebisho haya ili kuongeza uelewa wako:

1. **Badilisha swali** — uliza kuhusu jambo LILILO kwenye msingi wa maarifa dhidi ya jambo LISILOKUWAMO:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Je, modeli husema kwa usahihi "Sijui" wakati jibu halipo kwenye muktadha?

2. **Ongeza kipande kipya cha maarifa** — ongeza ingizo jipya kwenye `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Sasa uliza tena swali kuhusu bei.

3. **Badilisha `top_k`** — rejesha vipande vingi au vichache zaidi:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Kiasi cha muktadha kinaathirije ubora wa jibu?

4. **Ondoa agizo la kuweka msingi** — badilisha kidokezo cha mfumo kiwe tu "Wewe ni msaidizi mwenye manufaa." kisha uone kama modeli inaanza kubuni ukweli.

---

## Uchambuzi wa Kina: Kuboresha RAG kwa Utendaji wa Kwenye Kifaa

Kuendesha RAG kwenye kifaa huleta vikwazo ambavyo havipo kwenye wingu: RAM chache, hakuna GPU maalum (CPU/utekelezaji wa NPU), na dirisha dogo la muktadha wa modeli. Maamuzi ya usanifu yaliyo hapa chini yanashughulikia vikwazo hivi moja kwa moja na yanategemea mifumo ya programu za RAG za ndani zilizojengwa kwa Foundry Local na kutumiwa katika uzalishaji.

### Mkakati wa Kugawa Vipande: Dirisha Tetezi la Ukubwa Usiobadilika

Ugawaji vipande — jinsi unavyogawa hati kuwa sehemu — ni mojawapo ya maamuzi yenye athari kubwa zaidi katika mfumo wowote wa RAG. Kwa matumizi kwenye kifaa, **dirisha tetezi la ukubwa usiobadilika lenye mwingiliano** ndilo pendekezo bora la kuanzia:

| Kigezo | Thamani Inayopendekezwa | Sababu |
|-----------|------------------|-----|
| **Ukubwa wa kipande** | ~tokeni 200 | Huweka muktadha uliorejeshwa katika ukubwa mdogo, na kuacha nafasi kwenye dirisha la muktadha la Phi-3.5 Mini kwa kidokezo cha mfumo, historia ya mazungumzo na matokeo yatakayozalishwa |
| **Mwingiliano** | ~tokeni 25 (12.5%) | Huzuia upotevu wa taarifa kwenye mipaka ya vipande — muhimu kwa taratibu na maelekezo ya hatua kwa hatua |
| **Uwekaji tokeni** | Mgawanyo kwa nafasi nyeupe | Hakuna vitegemezi; hakuna maktaba ya tokenizer inayohitajika. Bajeti yote ya ukokotoaji hutumiwa na LLM |

Mwingiliano hufanya kazi kama dirisha tetezi: kila kipande kipya huanza tokeni 25 kabla ya mwisho wa kipande kilichotangulia, kwa hivyo sentensi zinazovuka mipaka ya vipande huonekana katika vipande vyote viwili.

> **Kwa nini usitumie mikakati mingine?**
> - **Mgawanyo kwa sentensi** huleta ukubwa wa vipande usiotabirika; baadhi ya taratibu za usalama ni sentensi moja ndefu ambayo haiwezi kugawanywa vizuri
> - **Mgawanyo unaozingatia sehemu** (kwa kutumia `##` vichwa) huleta ukubwa wa vipande unaotofautiana sana — vingine ni vidogo mno, vingine vikubwa mno kwa dirisha la muktadha la modeli
> - **Ugawaji wa kisemantiki** (ugunduzi wa mada unaotegemea embeddings) hutoa ubora bora zaidi wa urejeshaji, lakini huhitaji modeli ya pili kwenye kumbukumbu sambamba na Phi-3.5 Mini — jambo hatarishi kwenye maunzi yenye kumbukumbu ya pamoja ya GB 8–16

### Kuboresha Urejeshaji: Vekta za TF-IDF

Mbinu ya ulinganifu wa maneno muhimu katika maabara hii inafanya kazi, lakini ikiwa unataka urejeshaji bora bila kuongeza modeli ya embeddings, **TF-IDF (Masafa ya Neno–Masafa ya Hati Kinyume)** ni chaguo bora la kati:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF hubadilisha kila kipande kuwa vekta ya nambari kulingana na umuhimu wa kila neno ndani ya kipande hicho *ikilinganishwa na vipande vyote*. Wakati wa swali, swali hubadilishwa kuwa vekta kwa njia iyo hiyo na kulinganishwa kwa kutumia ufanano wa kosini. Unaweza kutekeleza hili kwa SQLite na JavaScript halisi/Python — hakuna hifadhidata ya vekta wala API ya embeddings.

> **Utendaji:** Ufanano wa kosini wa TF-IDF kwenye vipande vya ukubwa usiobadilika kwa kawaida hufikia **~urejeshaji wa ms 1**, ikilinganishwa na ~ms 100–500 modeli ya embeddings inapoweka kila swali katika vekta. Hati zaidi ya 20 zinaweza kugawanywa vipande na kuorodheshwa kwa chini ya sekunde moja.

### Edge/Hali Finyu kwa Vifaa Vyenye Rasilimali Chache

Unapoendesha kwenye maunzi yenye rasilimali chache sana (kompyuta mpakato za zamani, kompyuta kibao, vifaa vya uwanjani), unaweza kupunguza matumizi ya rasilimali kwa kupunguza vigezo vitatu:

| Mpangilio | Hali ya Kawaida | Hali ya Edge/Hali Finyu |
|---------|--------------|-------------------|
| **Kidokezo cha mfumo** | ~tokeni 300 | ~tokeni 80 |
| **Tokeni za juu zaidi za matokeo** | 1024 | 512 |
| **Vipande vilivyorejeshwa (k ya juu)** | 5 | 3 |

Vipande vichache vilivyorejeshwa humaanisha muktadha mdogo wa kuchakatwa na modeli, jambo linalopunguza ucheleweshaji na shinikizo la kumbukumbu. Kidokezo kifupi zaidi cha mfumo huacha nafasi zaidi kwenye dirisha la muktadha kwa jibu lenyewe. Mabadilishano haya yanafaa kwenye vifaa ambapo kila tokeni ya dirisha la muktadha ni muhimu.

### Modeli Moja Kwenye Kumbukumbu

Mojawapo ya kanuni muhimu zaidi za RAG kwenye kifaa ni: **weka modeli moja tu iliyopakiwa**. Ukitumia modeli ya embeddings kwa urejeshaji *na* modeli ya lugha kwa uzalishaji, unagawanya rasilimali chache za NPU/na RAM kati ya modeli mbili. Urejeshaji mwepesi (ulinganifu wa maneno muhimu, TF-IDF) huepusha jambo hili kabisa:

- Hakuna modeli ya embeddings inayoshindana na LLM kupata kumbukumbu
- Uanzishaji baridi wa haraka zaidi — modeli moja tu ya kupakia
- Matumizi ya kumbukumbu yanayotabirika — LLM hupata rasilimali zote zinazopatikana
- Hufanya kazi kwenye kompyuta zenye RAM ya GB 8 pekee

### SQLite kama Hifadhi ya Vekta ya Ndani

Kwa mikusanyiko midogo hadi ya wastani ya hati (mamia hadi maelfu machache ya vipande), **SQLite ina kasi ya kutosha** kwa utafutaji wa ufanano wa kosini kwa nguvu ghafi na haihitaji miundombinu ya ziada:

- Faili `.db` moja kwenye diski — hakuna mchakato wa seva wala usanidi
- Hujumuishwa kwenye mazingira ya uendeshaji ya lugha zote kuu (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Huhifadhi vipande vya hati pamoja na vekta zake za TF-IDF kwenye jedwali moja
- Hakuna haja ya Pinecone, Qdrant, Chroma au FAISS kwa kiwango hiki

### Muhtasari wa Utendaji

Chaguo hizi za usanifu kwa pamoja huwezesha RAG kuitikia haraka kwenye maunzi ya kawaida ya watumiaji:

| Kipimo | Utendaji Kwenye Kifaa |
|--------|----------------------|
| **Ucheleweshaji wa urejeshaji** | ~ms 1 (TF-IDF) hadi ~ms 5 (ulinganifu wa maneno muhimu) |
| **Kasi ya uingizaji** | hati 20 zilizogawanywa vipande na kuorodheshwa kwa < sekunde 1 |
| **Modeli kwenye kumbukumbu** | 1 (LLM pekee — hakuna modeli ya embeddings) |
| **Nafasi ya hifadhi ya ziada** | < MB 1 kwa vipande + vekta kwenye SQLite |
| **Uanzishaji baridi** | Kupakia modeli moja; hakuna muda wa kuanzisha mazingira ya embeddings |
| **Kiwango cha chini cha maunzi** | RAM ya GB 8, CPU pekee (hakuna GPU inayohitajika) |

> **Wakati wa kuboresha:** Ukiongeza hadi mamia ya hati ndefu, aina mbalimbali za maudhui (majedwali, msimbo, maandishi), au ukihitaji uelewa wa kisemantiki wa maswali, fikiria kuongeza modeli ya embeddings na kubadili kwenda utafutaji wa ufanano wa vekta. Kwa matumizi mengi ya kwenye kifaa yenye seti za hati zinazolenga mada maalum, TF-IDF + SQLite hutoa matokeo bora huku ikitumia rasilimali chache.

---

## Dhana Muhimu

| Dhana | Maelezo |
|---------|-------------|
| **Urejeshaji** | Kupata hati zinazofaa kutoka kwenye msingi wa maarifa kulingana na swali la mtumiaji |
| **Uboreshaji** | Kuingiza hati zilizorejeshwa kwenye kidokezo kama muktadha |
| **Uzalishaji** | LLM huzalisha jibu linalotegemea muktadha uliotolewa |
| **Ugawaji vipande** | Kugawa hati kubwa kuwa sehemu ndogo zinazolenga mada |
| **Kuweka msingi** | Kuzuia modeli kutumia chochote isipokuwa muktadha uliotolewa (hupunguza majibu ya kubuni) |
| **K ya juu** | Idadi ya vipande vinavyohusiana zaidi vya kurejesha |

---

## RAG kwenye Uzalishaji dhidi ya Maabara Hii

| Kipengele | Maabara Hii | Imeboreshwa kwa Kifaa | Uzalishaji wa Wingu |
|--------|----------|--------------------|-----------------|
| **Msingi wa maarifa** | Orodha iliyo kwenye kumbukumbu | Faili kwenye diski, SQLite | Hifadhidata, faharasa ya utafutaji |
| **Urejeshaji** | Ulinganifu wa maneno muhimu | TF-IDF + ufanano wa kosini | Embeddings za vekta + utafutaji wa ufanano |
| **Embeddings** | Hazihitajiki | Hakuna — vekta za TF-IDF | Modeli ya embeddings (ya ndani au ya wingu) |
| **Hifadhi ya vekta** | Haihitajiki | SQLite (moja `.db` faili) | FAISS, Chroma, Azure AI Search, n.k. |
| **Ugawaji vipande** | Kwa mikono | Dirisha tetezi la ukubwa usiobadilika (~tokeni 200, mwingiliano wa tokeni 25) | Ugawaji wa kisemantiki au wa kujirudia |
| **Modeli kwenye kumbukumbu** | 1 (LLM) | 1 (LLM) | 2+ (embeddings + LLM) |
| **Ucheleweshaji wa urejeshaji** | ~5ms | ~1ms | ~100-500ms |
| **Kiwango** | hati 5 | Mamia ya hati | Mamilioni ya hati |

Miundo unayojifunza hapa (rejesha, ongeza muktadha, zalisha) ni ileile kwa kiwango chochote. Mbinu ya urejeshaji huboreka, lakini usanifu wa jumla hubaki vilevile. Safu ya kati inaonyesha kinachowezekana kwenye kifaa kwa kutumia mbinu nyepesi, mara nyingi ikiwa chaguo bora kwa programu za ndani ambapo unabadilishana uwezo wa kiwango cha wingu kwa faragha, utendaji bila mtandao na kutokuwepo kabisa kwa ucheleweshaji kutoka kwa huduma za nje.

---

## Mambo Muhimu ya Kukumbuka

| Dhana | Ulichokijifunza |
|---------|------------------|
| Muundo wa RAG | Rejesha + Ongeza muktadha + Zalisha: ipe modeli muktadha unaofaa ili iweze kujibu maswali kuhusu data yako |
| Kwenye kifaa | Kila kitu hufanyika ndani ya kifaa bila API za wingu wala usajili wa hifadhidata ya vekta |
| Maelekezo ya kuweka msingi | Vizuizi katika kidokezo cha mfumo ni muhimu sana ili kuzuia kubuni majibu yasiyo na msingi |
| Ulinganifu wa maneno muhimu | Mwanzo rahisi lakini wenye ufanisi wa urejeshaji |
| TF-IDF + SQLite | Njia nyepesi ya kuboresha inayodumisha urejeshaji chini ya 1ms bila modeli ya embedding |
| Modeli moja kwenye kumbukumbu | Epuka kupakia modeli ya embedding pamoja na LLM kwenye maunzi yenye rasilimali chache |
| Ukubwa wa vipande | Takriban tokeni 200 zenye mwingiliano husawazisha usahihi wa urejeshaji na utumiaji bora wa dirisha la muktadha |
| Edge/hali fupi | Tumia vipande vichache na vidokezo vifupi kwa vifaa vyenye vikwazo vikali |
| Muundo wa jumla | Usanifu uleule wa RAG hufanya kazi kwa chanzo chochote cha data: hati, hifadhidata, API au wiki |

> **Ungependa kuona programu kamili ya RAG inayotumia kifaa pekee?** Tazama [Gas Field Local RAG](https://github.com/leestott/local-rag), wakala wa RAG wa nje ya mtandao wa kiwango cha uzalishaji, aliyeundwa kwa Foundry Local na Phi-3.5 Mini, anayeonyesha mbinu hizi za uboreshaji kwa kutumia seti halisi ya hati.

---

## Hatua Zinazofuata

Endelea hadi [Sehemu ya 5: Kuunda Mawakala wa AI](part5-single-agents.md) ili ujifunze jinsi ya kuunda mawakala mahiri wenye wasifu, maelekezo na mazungumzo ya zamu nyingi kwa kutumia Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->