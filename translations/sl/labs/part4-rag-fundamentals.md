![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 4. del: Gradnja aplikacije RAG s Foundry Local

## Pregled

Veliki jezikovni modeli so zmogljivi, vendar poznajo le podatke, ki so bili vključeni v njihovo učno množico. **generiranje z dopolnjevanjem z iskanjem (RAG)** to rešuje tako, da modelu ob poizvedbi zagotovi ustrezen kontekst, pridobljen iz vaših dokumentov, podatkovnih zbirk ali baz znanja.

V tej laboratorijski vaji boste izdelali celoten cevovod RAG, ki deluje **v celoti v vaši napravi** z uporabo Foundry Local. Brez storitev v oblaku, vektorskih podatkovnih zbirk ali API-ja za vdelave – samo lokalno iskanje in lokalni model.

## Učni cilji

Ob koncu te laboratorijske vaje boste znali:

- Pojasniti, kaj je RAG in zakaj je pomemben za aplikacije umetne inteligence
- Iz besedilnih dokumentov izdelati lokalno bazo znanja
- Izvesti preprosto funkcijo za iskanje ustreznega konteksta
- Sestaviti sistemski poziv, ki model usmerja na podlagi pridobljenih dejstev
- V napravi izvesti celoten cevovod Pridobi → Dopolni → Ustvari
- Razumeti kompromise med preprostim iskanjem po ključnih besedah in vektorskim iskanjem

---

## Predpogoji

- Dokončajte [3. del: Uporaba SDK-ja Foundry Local z OpenAI](part3-sdk-and-apis.md)
- Nameščen CLI Foundry Local in `phi-3.5-mini` prenesen model

---

## Pojem: Kaj je RAG?

Brez RAG lahko LLM odgovarja samo na podlagi svojih učnih podatkov, ki so lahko zastareli, nepopolni ali ne vsebujejo vaših zasebnih informacij:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Z RAG najprej **pridobite** ustrezne dokumente, nato pa **dopolnite** poziv s tem kontekstom, preden **ustvarite** odgovor:

![Cevovod RAG](../../../translated_images/sl/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Ključno spoznanje: **modelu ni treba »poznati« odgovora; prebrati mora le prave dokumente.**

---

## Laboratorijske vaje

### Vaja 1: Spoznajte bazo znanja

Odprite primer RAG za svoj jezik in preglejte bazo znanja:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Baza znanja je preprost seznam slovarjev s polji `title` in `content` :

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

Vsak vnos predstavlja »kos« znanja – osredotočeno informacijo o določeni temi.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Baza znanja uporablja enako strukturo kot polje objektov:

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

Baza znanja uporablja seznam poimenovanih n-teric:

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

> **V resnični aplikaciji**, bi baza znanja izvirala iz datotek na disku, podatkovne zbirke, iskalnega indeksa ali API-ja. V tej laboratorijski vaji uporabljamo seznam v pomnilniku, da ohranimo preprostost.

---

### Vaja 2: Spoznajte funkcijo za iskanje

Korak iskanja poišče najprimernejše dele za uporabnikovo vprašanje. Ta primer uporablja **ujemanje ključnih besed** – prešteje, koliko besed iz poizvedbe se pojavi v posameznem delu:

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

**Kako deluje:**
1. Razdelite poizvedbo na posamezne besede
2. Za vsak kos znanja preštejte, koliko besed iz poizvedbe se pojavi v njem
3. Razvrstite po rezultatu ujemanja (najprej najvišji)
4. Vrnite prvih k najprimernejših kosov

> **Kompromis:** Ujemanje ključnih besed je preprosto, vendar omejeno; ne razume sopomenk ali pomena. Produkcijski sistemi RAG običajno uporabljajo **vektorje vdelav** in **vektorsko podatkovno zbirko** za semantično iskanje. Kljub temu je ujemanje ključnih besed odlično izhodišče in ne zahteva dodatnih odvisnosti.

---

### Vaja 3: Spoznajte dopolnjeni poziv

Pridobljeni kontekst se vstavi v **sistemski poziv** pred pošiljanjem modelu:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Ključne oblikovne odločitve:
- **"SAMO podane informacije"** – modelu prepreči haluciniranje dejstev, ki jih v kontekstu ni
- **"Če kontekst ne vsebuje dovolj informacij, to povejte"** – spodbuja iskrene odgovore »Ne vem«
- Kontekst je umeščen v sistemsko sporočilo, zato vpliva na vse odgovore

---

### Vaja 4: Zaženite cevovod RAG

Zaženite celoten primer:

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

Izpisati bi se morale tri stvari:
1. **Vprašanje** ki je zastavljeno
2. **Pridobljeni kontekst** – izbrani kosi iz baze znanja
3. **Odgovor** – model ga ustvari samo na podlagi tega konteksta

Primer izhoda:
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

Opazite, kako je modelov odgovor **utemeljen** na pridobljenem kontekstu – omenja samo dejstva iz dokumentov v bazi znanja.

---

### Vaja 5: Eksperimentirajte in razširite

Preizkusite te spremembe, da poglobite svoje razumevanje:

1. **Spremenite vprašanje** – vprašajte nekaj, kar JE v bazi znanja, in nekaj, česar NI:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Ali model pravilno odgovori »Ne vem«, kadar odgovora ni v kontekstu?

2. **Dodajte nov kos znanja** – dodajte nov vnos v `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Zdaj znova zastavite vprašanje o cenah.

3. **Spremenite `top_k`** – pridobite več ali manj kosov:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Kako količina konteksta vpliva na kakovost odgovora?

4. **Odstranite navodilo za utemeljevanje** – spremenite sistemski poziv v zgolj »You are a helpful assistant.« in preverite, ali model začne halucinirati dejstva.

---

## Podrobneje: Optimizacija RAG za delovanje v napravi

Izvajanje RAG v napravi prinaša omejitve, ki jih v oblaku ni: malo pomnilnika RAM, brez namenskega grafičnega procesorja (CPE/izvajanja na NPE), pa tudi majhno kontekstno okno modela. Spodnje oblikovne odločitve neposredno naslavljajo te omejitve in temeljijo na vzorcih iz lokalnih aplikacij RAG, zasnovanih za produkcijsko rabo in izdelanih s Foundry Local.

### Strategija razčlenjevanja na kose: drseče okno fiksne velikosti

Razčlenjevanje na kose – razdelitev dokumentov na manjše dele – je ena najpomembnejših odločitev v vsakem sistemu RAG. Za uporabo v napravi je **drseče okno fiksne velikosti s prekrivanjem** priporočena začetna izbira:

| Parameter | Priporočena vrednost | Razlog |
|-----------|------------------|-----|
| **Velikost kosa** | ~200 žetonov | Ohranja pridobljeni kontekst zgoščen, zato ostane v kontekstnem oknu Phi-3.5 Mini dovolj prostora za sistemski poziv, zgodovino pogovora in ustvarjeni izhod |
| **Prekrivanje** | ~25 žetonov (12.5%) | Preprečuje izgubo informacij na mejah kosov – pomembno pri postopkih in navodilih po korakih |
| **Tokenizacija** | Razdelitev po presledkih | Brez odvisnosti, ni potrebna knjižnica za tokenizacijo. Celoten računski proračun ostane na voljo LLM-ju |

Prekrivanje deluje kot drseče okno: vsak nov kos se začne 25 žetonov pred koncem prejšnjega, zato se stavki, ki segajo prek meja kosov, pojavijo v obeh kosih.

> **Zakaj ne uporabiti drugih strategij?**
> - **Razdelitev po stavkih** ustvari nepredvidljive velikosti kosov; nekateri varnostni postopki so zapisani v enem dolgem stavku, ki ga ni mogoče dobro razdeliti
> - **Razdelitev po razdelkih** (glede na `##` naslove) ustvari zelo različne velikosti kosov – nekateri so premajhni, drugi pa preveliki za kontekstno okno modela
> - **Semantično razčlenjevanje na kose** (zaznavanje tem na podlagi vdelav) zagotavlja najboljšo kakovost iskanja, vendar zahteva drugi model v pomnilniku poleg Phi-3.5 Mini – tvegano pri strojni opremi z 8–16 GB skupnega pomnilnika

### Naprednejše iskanje: vektorji TF-IDF

Pristop z ujemanjem ključnih besed v tej laboratorijski vaji deluje, če pa želite boljše iskanje brez dodajanja modela za vdelave, je **TF-IDF (pogostost izrazov–inverzna pogostost dokumentov)** odlična vmesna rešitev:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF vsak kos pretvori v številski vektor glede na pomembnost posamezne besede v tem kosu *glede na vse kose*. Ob poizvedbi se vprašanje vektorizira na enak način in primerja s kosinovno podobnostjo. To lahko izvedete s SQLite ter čistim JavaScriptom/in Pythonom – brez vektorske podatkovne zbirke in API-ja za vdelave.

> **Zmogljivost:** Kosinusna podobnost TF-IDF pri kosih fiksne velikosti običajno omogoča **~iskanje v 1 ms**, v primerjavi s ~100–500 ms, kadar model za vdelave kodira vsako poizvedbo. Več kot 20 dokumentov je mogoče razčleniti na kose in indeksirati v manj kot sekundi.

### Robni/kompaktni način za omejene naprave

Pri izvajanju na zelo omejeni strojni opremi (starejših prenosnikih, tabličnih računalnikih, terenskih napravah)lahko porabo virov zmanjšate z nastavitvijo treh parametrov:

| Nastavitev | Standardni način | Robni/kompaktni način |
|---------|--------------|-------------------|
| **Sistemski poziv** | ~300 žetonov | ~80 žetonov |
| **Največje število izhodnih žetonov** | 1024 | 512 |
| **Pridobljeni kosi (najboljših k)** | 5 | 3 |

Manj pridobljenih kosov pomeni manj konteksta, ki ga mora model obdelati, s čimer se zmanjšata zakasnitev in obremenitev pomnilnika. Krajši sistemski poziv sprosti več prostora v kontekstnem oknu za dejanski odgovor. Ta kompromis se izplača na napravah, kjer šteje vsak žeton kontekstnega okna.

### En sam model v pomnilniku

Eno najpomembnejših načel za RAG v napravi je: **v pomnilniku naj bo naložen samo en model**. Če za iskanje uporabljate model za vdelave *in* jezikovni model za ustvarjanje, omejene vire NPE in/pomnilnika RAM delite med dva modela. Lahkotno iskanje (z ujemanjem ključnih besed ali TF-IDF) se temu v celoti izogne:

- Noben model za vdelave ne tekmuje z LLM-jem za pomnilnik
- Hitrejši hladen zagon – naložiti je treba samo en model
- Predvidljiva poraba pomnilnika – LLM dobi vse razpoložljive vire
- Deluje na napravah z že 8 GB pomnilnika RAM

### SQLite kot lokalna vektorska shramba

Za majhne do srednje velike zbirke dokumentov (od nekaj sto do nekaj tisoč kosov), **je SQLite dovolj hiter** za iskanje kosinusne podobnosti z neposrednim preverjanjem in ne zahteva nobene infrastrukture:

- Ena sama `.db` datoteka na disku – brez strežniškega procesa in konfiguracije
- Vključen je v vsa glavna jezikovna izvajalna okolja (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- V eni tabeli shranjuje kose dokumentov skupaj z njihovimi vektorji TF-IDF
- Pri tem obsegu ne potrebujete Pinecone, Qdrant, Chroma ali FAISS

### Povzetek zmogljivosti

Te oblikovne odločitve omogočajo odziven RAG na običajni strojni opremi:

| Meritev | Zmogljivost v napravi |
|--------|----------------------|
| **Zakasnitev iskanja** | ~1 ms (TF-IDF) do ~5 ms (ujemanje ključnih besed) |
| **Hitrost vnosa** | 20 dokumentov razčlenjenih na kose in indeksiranih v < 1 sekundi |
| **Modeli v pomnilniku** | 1 (Samo LLM – brez modela za vdelave) |
| **Prostor za shranjevanje** | < 1 MB za kose in vektorje v SQLite |
| **Hladen zagon** | Naloži se en sam model, brez zagona izvajalnega okolja za vdelave |
| **Minimalne zahteve glede strojne opreme** | 8 GB RAM, samo CPE (grafični procesor ni potreben) |

> **Kdaj nadgraditi:** Če obdelujete na stotine obsežnih dokumentov, mešane vrste vsebin (tabele, kodo, besedilo)ali potrebujete semantično razumevanje poizvedb, razmislite o dodajanju modela za vdelave in prehodu na iskanje z vektorsko podobnostjo. Za večino primerov uporabe v napravi z osredotočenimi zbirkami dokumentov TF-IDF in SQLite zagotavljata odlične rezultate ob minimalni porabi virov.

---

## Ključni pojmi

| Pojem | Opis |
|---------|-------------|
| **Pridobivanje** | Iskanje ustreznih dokumentov v bazi znanja na podlagi uporabnikove poizvedbe |
| **Dopolnjevanje** | Vstavljanje pridobljenih dokumentov v poziv kot kontekst |
| **Ustvarjanje** | LLM ustvari odgovor, utemeljen na podanem kontekstu |
| **Razčlenjevanje na kose** | Razdelitev obsežnih dokumentov na manjše, osredotočene dele |
| **Utemeljevanje** | Omejitev modela na uporabo samo podanega konteksta (zmanjšuje halucinacije) |
| **Najboljših k** | Število najprimernejših kosov za pridobitev |

---

## RAG v produkciji v primerjavi s to laboratorijsko vajo

| Vidik | Ta laboratorijska vaja | Optimizirano za uporabo v napravi | Produkcija v oblaku |
|--------|----------|--------------------|-----------------|
| **Baza znanja** | Seznam v pomnilniku | Datoteke na disku, SQLite | Podatkovna zbirka, iskalni indeks |
| **Iskanje** | Ujemanje ključnih besed | TF-IDF in kosinusna podobnost | Vektorske vdelave in iskanje podobnosti |
| **Vdelave** | Niso potrebne | Nobene – vektorji TF-IDF | Model za vdelave (lokalni ali v oblaku) |
| **Vektorska shramba** | Ni potrebna | SQLite (ena sama `.db` datoteka) | FAISS, Chroma, Azure AI Search itd. |
| **Razčlenjevanje na kose** | Ročno | Drseče okno fiksne velikosti (~200 žetonov, 25 žetonov prekrivanja) | Semantično ali rekurzivno razčlenjevanje na kose |
| **Modeli v pomnilniku** | 1 (LLM) | 1 (LLM) | 2+ (vdelave + LLM) |
| **Zakasnitev iskanja** | ~5 ms | ~1 ms | ~100–500 ms |
| **Obseg** | 5 dokumentov | Stotine dokumentov | Milijoni dokumentov |

Vzorci, ki se jih naučite tukaj (pridobi, obogati, ustvari) so enaki pri vsakem obsegu. Metoda pridobivanja se izboljšuje, vendar celotna arhitektura ostaja enaka. Srednji stolpec prikazuje, kaj je mogoče doseči v napravi z lahkimi tehnikami; to je pogosto najboljša izbira za lokalne aplikacije, pri katerih se odpoveste obsegu oblaka v zameno za zasebnost, delovanje brez povezave in ničelno zakasnitev pri dostopu do zunanjih storitev.

---

## Ključne ugotovitve

| Koncept | Kaj ste se naučili |
|---------|------------------|
| Vzorec RAG | Pridobi + obogati + ustvari: modelu posredujte ustrezen kontekst in lahko odgovarja na vprašanja o vaših podatkih |
| V napravi | Vse deluje lokalno, brez oblačnih API-jev ali naročnin na vektorske podatkovne zbirke |
| Navodila za utemeljevanje | Omejitve v sistemskem pozivu so ključne za preprečevanje halucinacij |
| Prekrivanje ključnih besed | Preprost, a učinkovit začetek pridobivanja podatkov |
| TF-IDF + SQLite | Lahka nadgradnja, ki ohranja zakasnitev pridobivanja pod 1 ms in ne zahteva vdelavnega modela |
| En model v pomnilniku | Na strojni opremi z omejenimi zmogljivostmi se izognite sočasnemu nalaganju vdelavnega modela in modela LLM |
| Velikost odseka | Približno 200 žetonov s prekrivanjem uravnoteži natančnost pridobivanja in učinkovito uporabo kontekstnega okna |
| Robni/kompaktni način | Za naprave z zelo omejenimi zmogljivostmi uporabite manj odsekov in krajše pozive |
| Univerzalni vzorec | Ista arhitektura RAG deluje za kateri koli vir podatkov: dokumente, podatkovne zbirke, API-je ali wikije |

> **Želite videti celovito aplikacijo RAG, ki deluje v napravi?** Oglejte si [Gas Field Local RAG](https://github.com/leestott/local-rag), produkcijsko zasnovanega agenta RAG brez povezave, zgrajenega z Foundry Local in Phi-3.5 Mini, ki prikazuje te vzorce optimizacije na resničnem naboru dokumentov.

---

## Naslednji koraki

Nadaljujte na [5. del: Izdelava agentov umetne inteligence](part5-single-agents.md) in se naučite graditi inteligentne agente z osebnostmi, navodili in večkratnimi pogovori z uporabo ogrodja Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->