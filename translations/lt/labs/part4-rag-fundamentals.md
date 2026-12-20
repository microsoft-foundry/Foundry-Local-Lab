![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 4 dalis. RAG programos kūrimas naudojant Foundry Local

## Apžvalga

Didieji kalbos modeliai yra galingi, tačiau jie žino tik tai, kas buvo jų mokymo duomenyse. **Papildytoji generacija pagal paieškos rezultatus (RAG)** išsprendžia šią problemą, pateikdama modeliui aktualų kontekstą užklausos metu – paimtą iš jūsų dokumentų, duomenų bazių ar žinių bazių.

Šioje praktinėje užduotyje sukursite visą RAG konvejerį, kuris veikia **vien jūsų įrenginyje** naudojant Foundry Local. Jokių debesijos paslaugų, vektorinių duomenų bazių ar įterpinių API – tik vietinė paieška ir vietinis modelis.

## Mokymosi tikslai

Atlikę šią praktinę užduotį galėsite:

- Paaiškinti, kas yra RAG ir kodėl jis svarbus DI programoms
- Sukurti vietinę žinių bazę iš tekstinių dokumentų
- Įgyvendinti paprastą paieškos funkciją aktualiam kontekstui rasti
- Sukurti sistemos raginimą, kuris susieja modelio atsakymą su rastais faktais
- Paleisti visą paieškos → papildymo → generavimo konvejerį įrenginyje
- Suprasti paprastos paieškos pagal raktažodžius ir vektorinės paieškos kompromisus

---

## Būtinosios sąlygos

- Atlikite [3 dalį. Foundry Local SDK naudojimas su OpenAI](part3-sdk-and-apis.md)
- Įdiekite Foundry Local CLI ir `phi-3.5-mini` atsisiųskite modelį

---

## Sąvoka: kas yra RAG?

Be RAG, LLM gali atsakyti tik remdamasis mokymo duomenimis, kurie gali būti pasenę, neišsamūs arba juose gali trūkti jūsų privačios informacijos:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Naudojant RAG, pirmiausia **randami** aktualūs dokumentai, o tada **papildomas** raginimas šiuo kontekstu prieš **generuojant** atsakymą:

![RAG konvejeris](../../../translated_images/lt/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Pagrindinė mintis: **modeliui nereikia „žinoti“ atsakymo – jam tereikia perskaityti tinkamus dokumentus.**

---

## Praktinės užduotys

### 1 užduotis. Susipažinkite su žinių baze

Atverkite jūsų programavimo kalbai skirtą RAG pavyzdį ir peržiūrėkite žinių bazę:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Žinių bazė yra paprastas žodynų sąrašas su laukais `title` ir `content` :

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

Kiekvienas įrašas atitinka žinių „dalį“ – konkrečią informaciją viena tema.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Žinių bazė naudoja tokią pačią struktūrą kaip objektų masyvas:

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
<summary><b>💜 C##: <code>csharp/RagPipeline.cs</code></b></summary>

Žinių bazėje naudojamas vardinių kortežų sąrašas:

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

> **Tikroje programoje**, žinių bazė būtų sudaryta iš diske esančių failų, duomenų bazės, paieškos indekso arba API. Šioje praktinėje užduotyje naudojame atmintyje laikomą sąrašą, kad viskas būtų paprasčiau.

---

### 2 užduotis. Susipažinkite su paieškos funkcija

Paieškos etape randamos aktualiausios dalys pagal naudotojo klausimą. Šiame pavyzdyje naudojamas **raktažodžių sutapimas** – skaičiuojama, kiek užklausos žodžių pasitaiko kiekvienoje dalyje:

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
<summary><b>💜 C##</b></summary>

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

**Kaip tai veikia:**
1. Užklausa suskaidoma į atskirus žodžius
2. Kiekvienai žinių daliai skaičiuojama, kiek užklausos žodžių joje pasitaiko
3. Dalys surikiuojamos pagal sutapimų skaičių (pirmiausia pateikiant didžiausią)
4. Grąžinamos aktualiausios dalys – pirmosios k

> **Kompromisas:** Raktažodžių sutapimą lengva įgyvendinti, bet jo galimybės ribotos; jis nesupranta sinonimų ar reikšmės. Gamybinėse RAG sistemose paprastai naudojami **įterpinių vektoriai** ir **vektorinė duomenų bazė** semantinei paieškai. Vis dėlto raktažodžių sutapimas yra puiki pradžia ir nereikalauja papildomų priklausomybių.

---

### 3 užduotis. Susipažinkite su papildytu raginimu

Rastas kontekstas įterpiamas į **sistemos raginimą** prieš siunčiant jį modeliui:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Svarbūs projektavimo sprendimai:
- **"TIK pateikta informacija"** – neleidžia modeliui išgalvoti kontekste nepateiktų faktų
- **"Jei kontekste nepakanka informacijos, tai pasakykite"** – skatina sąžiningai atsakyti „nežinau“
- Kontekstas įtraukiamas į sistemos pranešimą, todėl daro įtaką visiems atsakymams

---

### 4 užduotis. Paleiskite RAG konvejerį

Paleiskite visą pavyzdį:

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

**C##:**
```bash
cd csharp
dotnet run rag
```

Turėtumėte matyti tris išvestus elementus:
1. **Užduodamas** klausimas
2. **Rastas kontekstas** – iš žinių bazės parinktos dalys
3. **Atsakymas** – modelio sugeneruotas remiantis tik tuo kontekstu

Išvesties pavyzdys:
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

Atkreipkite dėmesį, kad modelio atsakymas yra **pagrįstas** rastu kontekstu – jame minimi tik žinių bazės dokumentuose pateikti faktai.

---

### 5 užduotis. Eksperimentuokite ir plėskite

Išbandykite šiuos pakeitimus, kad geriau suprastumėte veikimą:

1. **Pakeiskite klausimą** – paklauskite apie tai, kas YRA žinių bazėje, ir apie tai, ko JOJE NĖRA:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Ar modelis teisingai atsako „nežinau“, kai atsakymo kontekste nėra?

2. **Pridėkite naują žinių dalį** – pridėkite naują įrašą prie `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Tada dar kartą užduokite klausimą apie kainą.

3. **Pakeiskite `top_k`** – gaukite daugiau arba mažiau dalių:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Kaip konteksto apimtis veikia atsakymo kokybę?

4. **Pašalinkite nurodymą pagrįsti atsakymą** – pakeiskite sistemos raginimą į paprastą „Tu esi naudingas asistentas.“ ir pažiūrėkite, ar modelis pradės išgalvoti faktus.

---

## Išsamiau: RAG našumo optimizavimas įrenginyje

Vykdant RAG įrenginyje atsiranda apribojimų, kurių debesijoje nėra: ribota operatyvioji atmintis, nėra specializuoto GPU (CPU/ar NPU vykdymo), taip pat nedidelis modelio konteksto langas. Toliau pateikti projektavimo sprendimai tiesiogiai sprendžia šias problemas ir yra pagrįsti gamybinėse vietinėse RAG programose, sukurtose naudojant Foundry Local, taikomais metodais.

### Skaldymo strategija: slankusis fiksuoto dydžio langas

Skaldymas – dokumentų suskaidymas į dalis – yra vienas didžiausią poveikį RAG sistemai darančių sprendimų. Įrenginiuose rekomenduojama pradėti nuo **slankiojo fiksuoto dydžio lango su persidengimu** :

| Parametras | Rekomenduojama reikšmė | Kodėl |
|-----------|------------------|-----|
| **Dalies dydis** | ~200 žetonų | Rastas kontekstas išlieka kompaktiškas, todėl Phi-3.5 Mini konteksto lange lieka vietos sistemos raginimui, pokalbio istorijai ir generuojamai išvesčiai |
| **Persidengimas** | ~25 žetonai (12.5%) | Išvengiama informacijos praradimo ties dalių ribomis – tai svarbu procedūroms ir nuoseklioms instrukcijoms |
| **Žetonizavimas** | Skaldymas pagal tarpus | Nereikia jokių priklausomybių ar žetonizavimo bibliotekos. Visi skaičiavimo ištekliai lieka LLM |

Persidengimas veikia kaip slankusis langas: kiekviena nauja dalis prasideda 25 žetonais anksčiau, nei baigėsi ankstesnė, todėl sakiniai, kertantys dalių ribas, patenka į abi dalis.

> **Kodėl ne kitos strategijos?**
> - **Skaldymas pagal sakinius** sukuria nenuspėjamo dydžio dalis; kai kurios saugos procedūros yra vienas ilgas sakinys, kurio nepavyktų tinkamai suskaidyti
> - **Skaldymas pagal skyrius** (pagal `##` antraštes) sukuria labai skirtingo dydžio dalis – kai kurios per mažos, kitos per didelės modelio konteksto langui
> - **Semantinis skaldymas** (temų aptikimas pagal įterpinius) užtikrina geriausią paieškos kokybę, bet reikia laikyti atmintyje antrą modelį kartu su Phi-3.5 Mini – tai rizikinga įrenginiuose, kuriuose bendrai naudojama 8–16 GB atminties

### Paieškos patobulinimas: TF-IDF vektoriai

Šioje praktinėje užduotyje naudojamas paieškos pagal raktažodžių sutapimą metodas veikia, tačiau jei norite tikslesnės paieškos nepridėdami įterpinių modelio, **TF-IDF (Term Frequency-Inverse Document Frequency)** yra puikus tarpinis variantas:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF kiekvieną dalį paverčia skaitiniu vektoriumi, atspindinčiu kiekvieno žodžio svarbą toje dalyje *palyginti su visomis dalimis*. Užklausos pateikimo metu klausimas vektorizuojamas tokiu pačiu būdu ir palyginamas naudojant kosinusinį panašumą. Tai galima įgyvendinti naudojant SQLite ir grynąjį JavaScript/arba Python – nereikia vektorinės duomenų bazės ar įterpinių API.

> **Našumas:** Kosinusinis TF-IDF panašumas fiksuoto dydžio dalims paprastai užtikrina **~1 ms paiešką**, palyginti su ~100–500 ms, kai įterpinių modelis užkoduoja kiekvieną užklausą. Daugiau nei 20 dokumentų galima suskaidyti ir indeksuoti greičiau nei per sekundę.

### Ribotų išteklių/kompaktiškasis režimas įrenginiams su apribojimais

Kai dirbama itin ribotų išteklių įrenginiuose (senesniuose nešiojamuosiuose kompiuteriuose, planšetėse ar lauko įrenginiuose), išteklių naudojimą galima sumažinti pakoregavus tris parametrus:

| Parametras | Standartinis režimas | Ribotų išteklių/kompaktiškasis režimas |
|---------|--------------|-------------------|
| **Sistemos raginimas** | ~300 žetonų | ~80 žetonų |
| **Didžiausias išvesties žetonų skaičius** | 1024 | 512 |
| **Rastos dalys (didžiausias k)** | 5 | 3 |

Mažiau rastų dalių reiškia mažiau konteksto, kurį modelis turi apdoroti, todėl sumažėja delsa ir atminties apkrova. Trumpesnis sistemos raginimas atlaisvina daugiau konteksto lango vietos pačiam atsakymui. Šis kompromisas naudingas įrenginiuose, kuriuose svarbus kiekvienas konteksto lango žetonas.

### Atmintyje – vienas modelis

Vienas svarbiausių RAG vykdymo įrenginyje principų: **laikykite įkeltą tik vieną modelį**. Jei paieškai naudojate įterpinių modelį *o* generavimui – kalbos modelį, riboti NPU/ir RAM ištekliai paskirstomi dviem modeliams. Lengvi paieškos metodai (– raktažodžių sutapimas, TF-IDF –) visiškai išvengia šios problemos:

- Įterpinių modelis nekonkuruoja su LLM dėl atminties
- Greitesnis šaltasis paleidimas – įkeliamas tik vienas modelis
- Nuspėjamas atminties naudojimas – LLM gauna visus pasiekiamus išteklius
- Veikia kompiuteriuose, kuriuose yra vos 8 GB RAM

### SQLite kaip vietinė vektorių saugykla

Mažoms ir vidutinėms dokumentų kolekcijoms (nuo kelių šimtų iki kelių tūkstančių dalių), **SQLite sparta pakankama** visų vektorių kosinusinio panašumo paieškai tiesiogiai ir nereikia jokios papildomos infrastruktūros:

- Vienas `.db` diske esantis failas – nereikia serverio proceso ar konfigūracijos
- Yra su visomis pagrindinėmis kalbų vykdymo aplinkomis (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Dokumentų dalys ir jų TF-IDF vektoriai saugomi vienoje lentelėje
- Tokiu mastu nereikia Pinecone, Qdrant, Chroma ar FAISS

### Našumo santrauka

Šie projektavimo sprendimai užtikrina spartų RAG veikimą įprastuose vartotojų įrenginiuose:

| Metrika | Našumas įrenginyje |
|--------|----------------------|
| **Paieškos delsa** | ~1 ms (TF-IDF) iki ~5 ms (raktažodžių sutapimui) |
| **Indeksavimo sparta** | 20 dokumentų suskaidoma ir indeksuojama per < 1 sekundę |
| **Atmintyje esantys modeliai** | 1 (Tik LLM – be įterpinių modelio) |
| **Saugyklos sąnaudos** | < 1 MB dalims ir vektoriams SQLite duomenų bazėje |
| **Šaltasis paleidimas** | Įkeliamas vienas modelis, nereikia paleisti įterpinių vykdymo aplinkos |
| **Minimalūs aparatinės įrangos reikalavimai** | 8 GB RAM, tik CPU (GPU nereikia) |

> **Kada verta atnaujinti:** Jei naudojate šimtus ilgų dokumentų, mišraus turinio tipus (lenteles, kodą, prozą), arba reikia semantiškai suprasti užklausas, apsvarstykite galimybę pridėti įterpinių modelį ir pereiti prie vektorių panašumo paieškos. Daugumai RAG naudojimo įrenginyje atvejų su konkrečios temos dokumentų rinkiniais TF-IDF ir SQLite užtikrina puikius rezultatus, naudodami minimalius išteklius.

---

## Pagrindinės sąvokos

| Sąvoka | Aprašymas |
|---------|-------------|
| **Paieška** | Aktualių dokumentų radimas žinių bazėje pagal naudotojo užklausą |
| **Papildymas** | Rastų dokumentų įterpimas į raginimą kaip konteksto |
| **Generavimas** | LLM sugeneruoja atsakymą, pagrįstą pateiktu kontekstu |
| **Skaldymas į dalis** | Didelių dokumentų skaidymas į mažesnes, konkrečias dalis |
| **Pagrindimas kontekstu** | Modelio apribojimas naudoti tik pateiktą kontekstą (sumažina haliucinacijų tikimybę) |
| **Didžiausias k** | Didžiausias aktualiausių dalių, kurias reikia rasti, skaičius |

---

## RAG gamyboje ir šioje praktinėje užduotyje

| Aspektas | Ši praktinė užduotis | Optimizuota darbui įrenginyje | Gamybinė debesija |
|--------|----------|--------------------|-----------------|
| **Žinių bazė** | Atmintyje laikomas sąrašas | Failai diske, SQLite | Duomenų bazė, paieškos indeksas |
| **Paieška** | Raktažodžių sutapimas | TF-IDF ir kosinusinis panašumas | Vektoriniai įterpiniai ir panašumo paieška |
| **Įterpiniai** | Nereikalingi | Nereikalingi – TF-IDF vektoriai | Įterpinių modelis (vietinis arba debesijoje) |
| **Vektorinė saugykla** | Nereikalinga | SQLite (vienas `.db` failas) | FAISS, Chroma, Azure AI Search ir kt. |
| **Skaldymas į dalis** | Rankinis | Slankusis fiksuoto dydžio langas (~200 žetonų, 25 žetonų persidengimas) | Semantinis arba rekursinis skaldymas |
| **Atmintyje esantys modeliai** | 1 (LLM) | 1 (LLM) | 2+ (įterpinių modelis ir LLM) |
| **Gavimo delsa** | ~5 ms | ~1 ms | ~100–500 ms |
| **Mastelis** | 5 dokumentai | Šimtai dokumentų | Milijonai dokumentų |

Čia išmokti šablonai (gauti, papildyti, generuoti) yra vienodi bet kokio mastelio sistemose. Gavimo metodas tobulėja, tačiau bendra architektūra išlieka tokia pati. Viduriniame stulpelyje parodyta, ką galima pasiekti įrenginyje taikant lengvus metodus – dažnai tai yra optimalus variantas vietinėms programoms, kai debesijos mastas iškeičiamas į privatumą, veikimą neprisijungus ir nulinę delsą jungiantis prie išorinių paslaugų.

---

## Svarbiausios įžvalgos

| Sąvoka | Ko išmokote |
|---------|------------------|
| RAG šablonas | Gauti + papildyti + generuoti: pateikite modeliui tinkamą kontekstą, ir jis galės atsakyti į klausimus apie jūsų duomenis |
| Įrenginyje | Viskas veikia vietoje – nereikia debesijos API ar mokamų vektorių duomenų bazių prenumeratų |
| Pagrindimo instrukcijos | Sistemos raginimo apribojimai yra būtini, kad būtų išvengta haliucinacijų |
| Raktažodžių sutapimas | Paprastas, bet veiksmingas pradinis informacijos gavimo būdas |
| TF-IDF + SQLite | Paprastas atnaujinimo būdas, užtikrinantis trumpesnę nei 1 ms gavimo delsą ir nereikalaujantis įterpinių modelio |
| Vienas modelis atmintyje | Ribotų išteklių įrenginiuose venkite kartu su LLM įkelti įterpinių modelį |
| Dalies dydis | Maždaug 200 žetonų su persidengimu užtikrina pusiausvyrą tarp gavimo tikslumo ir konteksto lango efektyvumo |
| Kraštinis/kompaktiškas režimas | Labai ribotų galimybių įrenginiuose naudokite mažiau dalių ir trumpesnius raginimus |
| Universalus šablonas | Ta pati RAG architektūra tinka bet kokiam duomenų šaltiniui: dokumentams, duomenų bazėms, API ar vikims |

> **Norite pamatyti visavertę įrenginyje veikiančią RAG programą?** Peržiūrėkite [Gas Field Local RAG](https://github.com/leestott/local-rag), gamybinio lygio neprisijungus veikiantį RAG agentą, sukurtą naudojant Foundry Local ir Phi-3.5 Mini. Jis demonstruoja šiuos optimizavimo šablonus su realaus pasaulio dokumentų rinkiniu.

---

## Tolesni žingsniai

Tęskite [5 dalis. DI agentų kūrimas](part5-single-agents.md) ir sužinokite, kaip kurti išmaniuosius agentus su personomis, instrukcijomis ir kelių ėjimų pokalbiais naudojant Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->