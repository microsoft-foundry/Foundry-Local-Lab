![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 4. rész: RAG-alkalmazás készítése a Foundry Local használatával

## Áttekintés

A nagy nyelvi modellek nagy teljesítményűek, de csak azt tudják, ami szerepelt a tanítóadataikban. **A visszakereséssel kiegészített generálás (RAG)** ezt úgy oldja meg, hogy a modell a lekérdezés pillanatában releváns kontextust kap – a saját dokumentumaidból, adatbázisaidból vagy tudásbázisaidból.

Ebben a laborban egy teljes RAG-folyamatot építesz, amely **teljes egészében az eszközödön** fut a Foundry Local használatával. Nincs szükség felhőszolgáltatásokra, vektoradatbázisokra vagy beágyazási API-ra – csak helyi keresésre és helyi modellre.

## Tanulási célok

A labor végére képes leszel:

- elmagyarázni, mi a RAG, és miért fontos a MI-alkalmazásokban
- helyi tudásbázist készíteni szöveges dokumentumokból
- egyszerű keresőfüggvényt megvalósítani a releváns kontextus megtalálásához
- olyan rendszerpromptot összeállítani, amely a modellt a visszakeresett tényekhez köti
- eszközön futtatni a teljes Visszakeresés → Kiegészítés → Generálás folyamatot
- megérteni az egyszerű kulcsszavas keresés és a vektorkeresés közötti kompromisszumokat

---

## Előfeltételek

- Végezd el [3. rész: A Foundry Local SDK használata az OpenAI-jal](part3-sdk-and-apis.md)
- A Foundry Local CLI telepítve van, és a `phi-3.5-mini` modell le van töltve

---

## Fogalom: Mi a RAG?

RAG nélkül az LLM csak a tanítóadatai alapján tud válaszolni – ezek elavultak, hiányosak lehetnek, vagy nem tartalmazhatják a személyes adataidat:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

A RAG segítségével először **visszakeresed** a releváns dokumentumokat, majd **kiegészíted** a promptot ezzel a kontextussal, mielőtt **létrehoznád** a választ:

![RAG-folyamat](../../../translated_images/hu/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

A lényeg: **a modellnek nem kell „ismernie” a választ; csak a megfelelő dokumentumokat kell elolvasnia.**

---

## Laborfeladatok

### 1. feladat: Ismerkedés a tudásbázissal

Nyisd meg a RAG-példát a választott nyelven, és vizsgáld meg a tudásbázist:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

A tudásbázis egyszerű szótárlistaként tárolódik, amely `title` és `content` mezőket tartalmaz:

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

Minden bejegyzés egy tudásegységet, azaz egy adott témáról szóló, körülhatárolt információt képvisel.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

A tudásbázis ugyanazt a struktúrát használja, mint az objektumok tömbje:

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

A tudásbázis elnevezett tuple-ök listáját használja:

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

> **Egy valós alkalmazásban**, a tudásbázis származhatna a lemezen lévő fájlokból, adatbázisból, keresési indexből vagy API-ból. Ebben a laborban a dolgok egyszerűsítése érdekében memóriában tárolt listát használunk.

---

### 2. feladat: Ismerkedés a visszakeresési függvénnyel

A visszakeresési lépés megkeresi a felhasználó kérdéséhez leginkább kapcsolódó egységeket. Ez a példa a **kulcsszavak átfedését** használja – megszámolja, hogy a lekérdezésben szereplő szavak közül hány található meg az egyes egységekben:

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

**Működése:**
1. A lekérdezést egyedi szavakra bontja
2. Minden tudásegységnél megszámolja, hogy a lekérdezés szavai közül hány szerepel az adott egységben
3. Az átfedési pontszám szerint rendezi az egységeket (a legmagasabbal kezdve)
4. Visszaadja a legrelevánsabb k egységet

> **Kompromisszum:** A kulcsszavak átfedése egyszerű, de korlátozott; nem érti a szinonimákat vagy a jelentést. Az éles RAG-rendszerek általában **beágyazási vektorokat** és **vektoradatbázist** használnak szemantikus kereséshez. A kulcsszavak átfedése azonban kiváló kiindulópont, és nem igényel további függőségeket.

---

### 3. feladat: A kiegészített prompt megértése

A visszakeresett kontextus bekerül a **rendszerpromptba** mielőtt elküldenénk a modellnek:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Fontos tervezési döntések:
- **"CSAK a megadott információkat"** – megakadályozza, hogy a modell a kontextusban nem szereplő tényeket hallucináljon
- **"Ha a kontextus nem tartalmaz elegendő információt, jelezze ezt"** – őszinte „nem tudom” válaszokra ösztönöz
- A kontextus a rendszerszintű üzenetbe kerül, így minden választ befolyásol

---

### 4. feladat: A RAG-folyamat futtatása

Futtasd a teljes példát:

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

Három dolgot kell látnod kiírva:
1. **A feltett** kérdés
2. **A visszakeresett kontextus** – a tudásbázisból kiválasztott egységek
3. **A válasz** – amelyet a modell kizárólag e kontextus felhasználásával hozott létre

Példakimenet:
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

Figyeld meg, hogy a modell válasza **a visszakeresett kontextuson alapul** – csak a tudásbázis dokumentumaiban szereplő tényeket említi.

---

### 5. feladat: Kísérletezés és bővítés

Próbáld ki az alábbi módosításokat, hogy elmélyítsd a tudásodat:

1. **Módosítsd a kérdést** – kérdezz rá olyasmire, ami BENNE VAN a tudásbázisban, majd olyasmire, ami NINCS BENNE:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   A modell helyesen azt mondja, hogy „nem tudom”, ha a válasz nem szerepel a kontextusban?

2. **Adj hozzá egy új tudásegységet** – fűzz hozzá egy új bejegyzést a `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Ezután tedd fel újra az árakra vonatkozó kérdést.

3. **Módosítsd a `top_k`** – kérj vissza több vagy kevesebb egységet:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Hogyan befolyásolja a kontextus mennyisége a válasz minőségét?

4. **Távolítsd el a megalapozásra vonatkozó utasítást** – módosítsd a rendszerpromptot erre: „Te egy segítőkész asszisztens vagy.”, és figyeld meg, hogy a modell elkezd-e tényeket hallucinálni.

---

## Részletesebben: a RAG optimalizálása eszközön történő futtatáshoz

Az eszközön futtatott RAG olyan korlátozásokkal jár, amelyekkel a felhőben nem kell számolnod: kevés RAM, dedikált GPU hiánya (CPU-s/NPU-s végrehajtás), valamint kis kontextusablakú modell. Az alábbi tervezési döntések közvetlenül kezelik ezeket a korlátokat, és a Foundry Local használatával készített, éles környezethez hasonló helyi RAG-alkalmazások bevált mintáin alapulnak.

### Darabolási stratégia: rögzített méretű, átfedő ablak

A darabolás – vagyis a dokumentumok kisebb részekre bontása – az egyik legnagyobb hatású döntés bármely RAG-rendszerben. Eszközön történő futtatás esetén a **rögzített méretű, átfedő ablak** ajánlott kiindulópont:

| Paraméter | Ajánlott érték | Indoklás |
|-----------|------------------|-----|
| **Darab mérete** | ~200 token | A visszakeresett kontextust tömören tartja, így marad hely a Phi-3.5 Mini kontextusablakában a rendszerpromptnak, a beszélgetési előzményeknek és a generált kimenetnek |
| **Átfedés** | ~25 token (12.5%) | Megakadályozza az információvesztést a darabhatárokon – ez különösen fontos eljárások és lépésről lépésre követhető utasítások esetén |
| **Tokenizálás** | Szóközök menti felosztás | Nincsenek függőségek, nincs szükség tokenizáló könyvtárra. A teljes számítási keret az LLM rendelkezésére áll |

Az átfedés egy csúszóablakhoz hasonlóan működik: minden új darab 25 tokennel az előző darab vége előtt kezdődik, így a darabhatáron átnyúló mondatok mindkét darabban megjelennek.

> **Miért nem más stratégiák??**
> - **Mondatalapú felosztás** kiszámíthatatlan méretű darabokat eredményez; egyes biztonsági eljárások egyetlen hosszú mondatból állnak, amelyeket nehéz megfelelően felbontani
> - **Szakaszokhoz igazodó felosztás** (a `##` címek) rendkívül eltérő méretű darabokat eredményez – egyesek túl kicsik, mások túl nagyok a modell kontextusablakához
> - **Szemantikus darabolás** (beágyazásalapú témadetektálás) biztosítja a legjobb keresési minőséget, de a Phi-3.5 Mini mellett egy második modell memóriában tartását igényli – ez kockázatos a 8–16 GB megosztott memóriával rendelkező eszközökön

### Továbblépés a keresésben: TF-IDF-vektorok

A laborban használt kulcsszó-átfedési módszer működik, de ha jobb keresést szeretnél beágyazási modell hozzáadása nélkül, a **TF-IDF (a kifejezésgyakoriság és az inverz dokumentumgyakoriság)** kiváló köztes megoldás:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

A TF-IDF minden darabot numerikus vektorrá alakít aszerint, hogy az egyes szavak mennyire fontosak az adott darabon belül *az összes darabhoz viszonyítva*. A lekérdezés idején a kérdés ugyanígy vektorizálódik, majd koszinuszhasonlósággal vetjük össze. Ez SQLite-tal és tiszta JavaScripttel/vagy Pythonnal is megvalósítható – vektoradatbázis és beágyazási API nélkül.

> **Teljesítmény:** A rögzített méretű darabokon végzett TF-IDF-koszinuszhasonlóság általában **~1 ms-os keresést**, biztosít, szemben a ~100–500 ms-mal, amikor egy beágyazási modell kódolja az egyes lekérdezéseket. Mind a több mint 20 dokumentum feldarabolható és indexelhető egy másodperc alatt.

### Edge/Kompakt mód korlátozott erőforrású eszközökhöz

Nagyon korlátozott hardveren történő futtatáskor (régebbi laptopokon, táblagépeken és terepi eszközökön)három beállítás csökkentésével mérsékelheted az erőforrás-használatot:

| Beállítás | Normál mód | Edge/Kompakt mód |
|---------|--------------|-------------------|
| **Rendszerprompt** | ~300 token | ~80 token |
| **Maximális kimeneti tokenszám** | 1024 | 512 |
| **Visszakeresett darabok (top-k)** | 5 | 3 |

A kevesebb visszakeresett darab kevesebb feldolgozandó kontextust jelent a modell számára, ami csökkenti a késleltetést és a memóriaigényt. A rövidebb rendszerprompt több helyet szabadít fel a kontextusablakban a tényleges válasz számára. Ez a kompromisszum megéri olyan eszközökön, ahol a kontextusablak minden tokenje számít.

### Egyetlen modell a memóriában

Az eszközön futó RAG egyik legfontosabb alapelve: **csak egy modellt tarts betöltve**. Ha egy beágyazási modellt használsz a kereséshez *és* egy nyelvi modellt a generáláshoz, akkor a korlátozott NPU- és/RAM-erőforrásokat két modell között osztod meg. A könnyű keresés (kulcsszó-átfedéssel vagy TF-IDF-fel) ezt teljes egészében elkerüli:

- Nem verseng beágyazási modell az LLM-mel a memóriáért
- Gyorsabb hidegindítás – csak egy modellt kell betölteni
- Kiszámítható memóriahasználat – az LLM megkapja az összes rendelkezésre álló erőforrást
- Akár 8 GB RAM-mal rendelkező gépeken is működik

### SQLite helyi vektortárolóként

Kis és közepes méretű dokumentumgyűjtemények esetén (néhány száztól néhány ezerig terjedő darabszámnál), **az SQLite elég gyors** a teljes körű koszinuszhasonlósági kereséshez, és semmilyen infrastruktúrát nem igényel:

- Egyetlen `.db` lemezen tárolt fájl – nincs kiszolgálófolyamat és konfiguráció
- Minden fontosabb nyelvi futtatókörnyezet része (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- A dokumentumdarabokat és a TF-IDF-vektoraikat egyetlen táblában tárolja
- Ekkora léptékben nincs szükség Pinecone-ra, Qdrant-ra, Chroma-ra vagy FAISS-re

### Teljesítmény-összefoglaló

Ezek a tervezési döntések együttesen gyors reagálású RAG-ot tesznek lehetővé fogyasztói hardveren:

| Mérőszám | Eszközön nyújtott teljesítmény |
|--------|----------------------|
| **Keresési késleltetés** | ~1 ms (TF-IDF esetén) és ~5 ms (kulcsszó-átfedés esetén) |
| **Betöltési sebesség** | 20 dokumentum feldarabolása és indexelése < 1 másodperc alatt |
| **Memóriában lévő modellek** | 1 (Csak az LLM – beágyazási modell nélkül) |
| **Tárhelyigény** | < 1 MB a darabok és vektorok SQLite-ban való tárolásához |
| **Hidegindítás** | Egyetlen modell betöltése, nincs beágyazási futtatókörnyezet-indítás |
| **Minimális hardverigény** | 8 GB RAM, csak CPU (nincs szükség GPU-ra) |

> **Mikor érdemes továbblépni?:** Ha több száz hosszú dokumentumra, vegyes tartalomtípusokra (táblázatokra, kódra, prózai szövegre)van szükséged, vagy a lekérdezések szemantikai megértése fontos, érdemes beágyazási modellt hozzáadni, és vektorhasonlósági keresésre váltani. A legtöbb, célzott dokumentumkészletekkel végzett, eszközön futó felhasználási esetben a TF-IDF + SQLite kiváló eredményt nyújt minimális erőforrás-használattal.

---

## Főbb fogalmak

| Fogalom | Leírás |
|---------|-------------|
| **Visszakeresés** | A felhasználói lekérdezés alapján releváns dokumentumok keresése a tudásbázisból |
| **Kiegészítés** | A visszakeresett dokumentumok beillesztése a promptba kontextusként |
| **Generálás** | Az LLM a megadott kontextuson alapuló választ állít elő |
| **Darabolás** | Nagy dokumentumok felbontása kisebb, célzott részekre |
| **Megalapozás** | A modell arra korlátozása, hogy csak a megadott kontextust használja (csökkenti a hallucinációt) |
| **Top-k** | A visszakeresendő legrelevánsabb darabok száma |

---

## RAG éles környezetben és ebben a laborban

| Szempont | Ez a labor | Eszközön optimalizált | Felhős éles környezet |
|--------|----------|--------------------|-----------------|
| **Tudásbázis** | Memóriában tárolt lista | Lemezen tárolt fájlok, SQLite | Adatbázis, keresési index |
| **Visszakeresés** | Kulcsszavak átfedése | TF-IDF + koszinuszhasonlóság | Vektorbeágyazások + hasonlósági keresés |
| **Beágyazások** | Nem szükséges | Nem szükséges – TF-IDF-vektorok | Beágyazási modell (helyi vagy felhős) |
| **Vektortároló** | Nem szükséges | SQLite (egyetlen `.db` fájl) | FAISS, Chroma, Azure AI Search stb. |
| **Darabolás** | Manuális | Rögzített méretű, átfedő ablak (~200 token, 25 tokenes átfedés) | Szemantikus vagy rekurzív darabolás |
| **Memóriában lévő modellek** | 1 (LLM) | 1 (LLM) | 2+ (beágyazási modell + LLM) |
| **Lekérdezési késleltetés** | ~5 ms | ~1 ms | ~100–500 ms |
| **Skálázás** | 5 dokumentum | Több száz dokumentum | Több millió dokumentum |

Az itt elsajátított minták (lekérdezés, kiegészítés, generálás) bármilyen léptékben ugyanazok. A lekérdezési módszer fejlődik, de az általános architektúra változatlan marad. A középső oszlop azt mutatja be, hogy könnyű technikákkal mi valósítható meg az eszközön; ez gyakran az ideális megoldás a helyi alkalmazásokhoz, ahol a felhőméretű kapacitásért cserébe nagyobb adatvédelmet, offline működést és a külső szolgáltatások eléréséből adódó késleltetés teljes kiküszöbölését kapjuk.

---

## Legfontosabb tanulságok

| Fogalom | Amit megtanultál |
|---------|------------------|
| RAG-minta | Lekérdezés + kiegészítés + generálás: add meg a modellnek a megfelelő kontextust, és válaszolni tud az adataiddal kapcsolatos kérdésekre |
| Eszközön futtatás | Minden helyben fut, felhőalapú API-k és vektoradatbázis-előfizetések nélkül |
| Alapozó utasítások | A hallucinációk megelőzéséhez elengedhetetlenek a rendszerprompt korlátozásai |
| Kulcsszavak átfedése | Egyszerű, de hatékony kiindulópont a lekérdezéshez |
| TF-IDF + SQLite | Könnyűsúlyú továbblépési lehetőség, amellyel a lekérdezés késleltetése 1 ms alatt tartható beágyazási modell nélkül |
| Egyetlen modell a memóriában | Korlátozott erőforrású hardveren ne tölts be beágyazási modellt az LLM mellé |
| Darabméret | A körülbelül 200 tokenes, átfedéseket tartalmazó darabméret egyensúlyt teremt a lekérdezés pontossága és a kontextusablak hatékony kihasználása között |
| Edge/kompakt mód | Nagyon korlátozott erőforrású eszközökön használj kevesebb darabot és rövidebb promptokat |
| Univerzális minta | Ugyanaz a RAG-architektúra bármilyen adatforrással működik: dokumentumokkal, adatbázisokkal, API-kkal vagy wikikkel |

> **Szeretnél megnézni egy teljes, eszközön futó RAG-alkalmazást?** Nézd meg [Gas Field Local RAG](https://github.com/leestott/local-rag), egy éles használatra tervezett, offline RAG-ügynököt, amely a Foundry Local és a Phi-3.5 Mini használatával készült, és valós dokumentumkészleten mutatja be ezeket az optimalizálási mintákat.

---

## Következő lépések

Folytasd a következővel: [5. rész: AI-ügynökök építése](part5-single-agents.md) ahol megtanulhatod, hogyan építhetsz személyiségekkel, utasításokkal és többfordulós beszélgetésekkel rendelkező intelligens ügynököket a Microsoft Agent Framework használatával.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->