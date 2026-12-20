![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 4: Vytvorenie aplikácie RAG s Foundry Local

## Prehľad

Veľké jazykové modely sú výkonné, ale poznajú iba to, čo bolo v ich tréningových dátach. **Generovanie rozšírené o vyhľadávanie (RAG)** rieši tento problém tak, že modelu v čase zadania otázky poskytne relevantný kontext získaný z vašich dokumentov, databáz alebo znalostných bázy.

V tomto laboratórnom cvičení vytvoríte kompletný proces RAG, ktorý beží **úplne vo vašom zariadení** pomocou Foundry Local. Bez cloudových služieb, vektorových databáz či rozhrania API na vkladanie – iba lokálne vyhľadávanie a lokálny model.

## Ciele učenia

Na konci tohto laboratórneho cvičenia budete vedieť:

- Vysvetliť, čo je RAG a prečo je dôležitý pre aplikácie umelej inteligencie
- Vytvoriť lokálnu znalostnú bázu z textových dokumentov
- Implementovať jednoduchú funkciu vyhľadávania relevantného kontextu
- Zostaviť systémovú výzvu, ktorá modelu poskytne oporu vo vyhľadaných faktoch
- Spustiť celý proces Vyhľadať → Rozšíriť → Generovať priamo v zariadení
- Pochopiť kompromisy medzi jednoduchým vyhľadávaním podľa kľúčových slov a vektorovým vyhľadávaním

---

## Predpoklady

- Dokončite [Časť 3: Používanie súpravy SDK Foundry Local s OpenAI](part3-sdk-and-apis.md)
- Nainštalujte Foundry Local CLI a `phi-3.5-mini` stiahnite model

---

## Pojem: Čo je RAG?

Bez RAG môže LLM odpovedať iba na základe tréningových dát – ktoré môžu byť zastarané, neúplné alebo neobsahovať vaše súkromné informácie:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Pomocou RAG najprv **vyhľadáte** relevantné dokumenty a potom **rozšírite** výzvu o tento kontext ešte pred **vygenerovaním** odpovede:

![Proces RAG](../../../translated_images/sk/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Kľúčové zistenie: **model nemusí odpoveď „poznať“; stačí, ak si prečíta správne dokumenty.**

---

## Laboratórne cvičenia

### Cvičenie 1: Zoznámte sa so znalostnou bázou

Otvorte príklad RAG pre svoj jazyk a preskúmajte znalostnú bázu:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Znalostná báza je jednoduchý zoznam slovníkov s poľami `title` a `content` :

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

Každá položka predstavuje „blok“ znalostí – stručnú informáciu zameranú na jednu tému.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Znalostná báza používa rovnakú štruktúru ako pole objektov:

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

Znalostná báza používa zoznam pomenovaných n-tíc:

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

> **V skutočnej aplikácii**, by znalostná báza pochádzala zo súborov na disku, databázy, vyhľadávacieho indexu alebo rozhrania API. V tomto laboratórnom cvičení používame zoznam uložený v pamäti, aby to bolo jednoduché.

---

### Cvičenie 2: Oboznámte sa s funkciou vyhľadávania

Krok vyhľadávania nájde najrelevantnejšie bloky pre otázku používateľa. Tento príklad používa **prekrytie kľúčových slov** – počíta, koľko slov z otázky sa nachádza v každom bloku:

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

**Ako to funguje:**
1. Rozdeľte otázku na jednotlivé slová
2. Pre každý blok znalostí spočítajte, koľko slov z otázky sa v ňom nachádza
3. Zoraďte podľa skóre prekrytia (od najvyššieho)
4. Vráťte najrelevantnejšie bloky v počte k

> **Kompromis:** Prekrytie kľúčových slov je jednoduché, ale má obmedzenia; nerozumie synonymám ani významu. Produkčné systémy RAG zvyčajne používajú **vektory vkladania** a **vektorovú databázu** na sémantické vyhľadávanie. Prekrytie kľúčových slov je však skvelým začiatkom a nevyžaduje žiadne ďalšie závislosti.

---

### Cvičenie 3: Oboznámte sa s rozšírenou výzvou

Vyhľadaný kontext sa vloží do **systémovej výzvy** pred odoslaním modelu:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Kľúčové rozhodnutia pri návrhu:
- **"IBA poskytnuté informácie"** – zabraňuje modelu vymýšľať si fakty, ktoré v kontexte nie sú
- **"Ak kontext neobsahuje dostatok informácií, povedzte to"** – podporuje úprimné odpovede typu „Neviem“
- Kontext sa umiestni do systémovej správy, aby ovplyvňoval všetky odpovede

---

### Cvičenie 4: Spustite proces RAG

Spustite celý príklad:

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

Mali by sa zobraziť tri vypísané položky:
1. **Položená otázka** ktorá sa kladie
2. **Vyhľadaný kontext** – bloky vybrané zo znalostnej bázy
3. **Odpoveď** – vygenerovaná modelom iba na základe tohto kontextu

Ukážkový výstup:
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

Všimnite si, ako je odpoveď modelu **podložená** vyhľadaným kontextom – uvádza iba fakty z dokumentov znalostnej bázy.

---

### Cvičenie 5: Experimentujte a rozširujte

Vyskúšajte tieto úpravy, aby ste si prehĺbili porozumenie:

1. **Zmeňte otázku** – opýtajte sa na niečo, čo sa v znalostnej báze NACHÁDZA, a potom na niečo, čo sa v nej NENACHÁDZA:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Povie model správne „Neviem“, keď odpoveď nie je v kontexte?

2. **Pridajte nový blok znalostí** – pridajte novú položku do `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Teraz sa znova opýtajte na cenu.

3. **Zmeňte `top_k`** – vyhľadajte viac alebo menej blokov:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Ako množstvo kontextu ovplyvňuje kvalitu odpovede?

4. **Odstráňte pokyn na ukotvenie** – zmeňte systémovú výzvu iba na „Ste užitočný asistent.“ a sledujte, či si model začne vymýšľať fakty.

---

## Podrobnejší pohľad: Optimalizácia RAG na výkon v zariadení

Spustenie RAG priamo v zariadení prináša obmedzenia, s ktorými sa v cloude nestretnete: obmedzená pamäť RAM, žiadny vyhradený grafický procesor (procesora/vykonávania na NPU)a malé kontextové okno modelu. Nasledujúce rozhodnutia pri návrhu priamo riešia tieto obmedzenia a vychádzajú zo vzorov produkčných lokálnych aplikácií RAG vytvorených pomocou Foundry Local.

### Stratégia delenia na bloky: posuvné okno s pevnou veľkosťou

Delenie na bloky – rozdeľovanie dokumentov na menšie časti – je jedným z najvplyvnejších rozhodnutí v každom systéme RAG. Pre scenáre používania priamo v zariadení sa ako **východiskový bod odporúča posuvné okno s pevnou veľkosťou a prekrytím** :

| Parameter | Odporúčaná hodnota | Dôvod |
|-----------|------------------|-----|
| **Veľkosť bloku** | ~200 tokenov | Udržuje vyhľadaný kontext stručný a ponecháva v kontextovom okne modelu Phi-3.5 Mini priestor pre systémovú výzvu, históriu konverzácie a vygenerovaný výstup |
| **Prekrytie** | ~25 tokenov (12.5%) | Zabraňuje strate informácií na hraniciach blokov – dôležité pri postupoch a inštrukciách krok za krokom |
| **Tokenizácia** | Rozdelenie podľa medzier | Bez závislostí a bez potreby knižnice tokenizéra. Celý výpočtový rozpočet zostáva pre LLM |

Prekrytie funguje ako posuvné okno: každý nový blok sa začína 25 tokenov pred koncom predchádzajúceho bloku, takže vety presahujúce hranice blokov sa nachádzajú v oboch blokoch.

> **Prečo nie iné stratégie?**
> - **Delenie podľa viet** vytvára nepredvídateľne veľké bloky; niektoré bezpečnostné postupy tvoria jednu dlhú vetu, ktorú nemožno dobre rozdeliť
> - **Delenie podľa sekcií** (podľa `##` nadpisov) vytvára výrazne rozdielne veľkosti blokov – niektoré sú príliš malé, iné príliš veľké pre kontextové okno modelu
> - **Sémantické delenie na bloky** (detekcia tém na základe vkladania) poskytuje najlepšiu kvalitu vyhľadávania, ale vyžaduje druhý model v pamäti popri Phi-3.5 Mini – riziko na hardvéri so zdieľanou pamäťou s kapacitou 8 – 16 GB

### Pokročilejšie vyhľadávanie: vektory TF-IDF

Prístup s prekrytím kľúčových slov použitý v tomto laboratórnom cvičení funguje, ale ak chcete lepšie vyhľadávanie bez pridania modelu vkladania, **TF-IDF (frekvencia výrazu – inverzná frekvencia dokumentu)** je výborným kompromisom:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF prevádza každý blok na číselný vektor podľa dôležitosti jednotlivých slov v danom bloku *v porovnaní so všetkými blokmi*. V čase zadania otázky sa otázka rovnakým spôsobom prevedie na vektor a porovná pomocou kosínusovej podobnosti. Dá sa to implementovať pomocou SQLite a čistého JavaScriptu/Python – bez vektorovej databázy a rozhrania API na vkladanie.

> **Výkon:** Kosínusová podobnosť TF-IDF pri blokoch s pevnou veľkosťou zvyčajne dosahuje **~vyhľadávanie za 1 ms**, v porovnaní s ~100 – 500 ms, keď model vkladania zakóduje každú otázku. Všetkých viac než 20 dokumentov možno rozdeliť na bloky a indexovať za menej než sekundu.

### Edge/Kompaktný režim pre obmedzené zariadenia

Pri spustení na veľmi obmedzenom hardvéri (starších prenosných počítačoch, tabletoch a terénnych zariadeniach)môžete znížiť spotrebu zdrojov úpravou troch parametrov:

| Nastavenie | Štandardný režim | Edge/Kompaktný režim |
|---------|--------------|-------------------|
| **Systémová výzva** | ~300 tokenov | ~80 tokenov |
| **Maximálny počet výstupných tokenov** | 1024 | 512 |
| **Vyhľadané bloky (top-k)** | 5 | 3 |

Menej vyhľadaných blokov znamená menej kontextu na spracovanie pre model, čím sa znižuje latencia a tlak na pamäť. Kratšia systémová výzva uvoľní väčšiu časť kontextového okna pre samotnú odpoveď. Tento kompromis sa oplatí na zariadeniach, kde záleží na každom tokene kontextového okna.

### Jediný model v pamäti

Jedna z najdôležitejších zásad RAG priamo v zariadení: **ponechajte načítaný iba jeden model**. Ak na vyhľadávanie používate model vkladania *a* na generovanie jazykový model, rozdeľujete obmedzené zdroje NPU/a pamäte RAM medzi dva modely. Ľahké vyhľadávanie pomocou (prekrytia kľúčových slov alebo TF-IDF) tomu úplne predchádza:

- Žiadny model vkladania nesúťaží s LLM o pamäť
- Rýchlejšie studené spustenie – načítava sa iba jeden model
- Predvídateľné využitie pamäte – LLM má k dispozícii všetky dostupné zdroje
- Funguje aj na počítačoch s pamäťou RAM už od 8 GB

### SQLite ako lokálne úložisko vektorov

Pri malých až stredne veľkých kolekciách dokumentov (od stoviek po niekoľko tisíc blokov), **je SQLite dostatočne rýchle** na vyhľadávanie kosínusovej podobnosti hrubou silou a nevyžaduje žiadnu infraštruktúru:

- Jeden `.db` súbor na disku – bez serverového procesu a konfigurácie
- Je súčasťou každého významného jazykového prostredia (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Ukladá bloky dokumentov spolu s ich vektormi TF-IDF do jednej tabuľky
- Na tomto rozsahu nepotrebujete Pinecone, Qdrant, Chroma ani FAISS

### Súhrn výkonu

Tieto rozhodnutia pri návrhu spoločne zabezpečujú pohotový systém RAG na bežnom spotrebiteľskom hardvéri:

| Metrika | Výkon v zariadení |
|--------|----------------------|
| **Latencia vyhľadávania** | ~1 ms (TF-IDF) až ~5 ms (prekrytie kľúčových slov) |
| **Rýchlosť spracovania** | 20 dokumentov rozdelených na bloky a indexovaných za < 1 sekundu |
| **Modely v pamäti** | 1 (Iba LLM – bez modelu vkladania) |
| **Dodatočné úložisko** | < 1 MB pre bloky a vektory v SQLite |
| **Studené spustenie** | Načítanie jediného modelu bez spúšťania prostredia modelu vkladania |
| **Minimálne požiadavky na hardvér** | 8 GB RAM, iba procesor (bez potreby grafického procesora) |

> **Kedy prejsť na výkonnejšie riešenie:** Ak rozšírite riešenie na stovky dlhých dokumentov, zmiešané typy obsahu (tabuľky, kód, prózu)alebo potrebujete sémantické porozumenie otázok, zvážte pridanie modelu vkladania a prechod na vyhľadávanie pomocou vektorovej podobnosti. Pre väčšinu prípadov používania priamo v zariadení s cielenými kolekciami dokumentov poskytujú TF-IDF a SQLite výborné výsledky pri minimálnej spotrebe zdrojov.

---

## Kľúčové pojmy

| Pojem | Opis |
|---------|-------------|
| **Vyhľadávanie** | Hľadanie relevantných dokumentov v znalostnej báze na základe otázky používateľa |
| **Rozšírenie** | Vloženie vyhľadaných dokumentov do výzvy ako kontextu |
| **Generovanie** | LLM vytvorí odpoveď podloženú poskytnutým kontextom |
| **Delenie na bloky** | Rozdelenie veľkých dokumentov na menšie, tematicky zamerané časti |
| **Ukotvenie** | Obmedzenie modelu na používanie výhradne poskytnutého kontextu (znižuje mieru halucinácií) |
| **Top-k** | Počet najrelevantnejších blokov, ktoré sa majú vyhľadať |

---

## RAG v produkcii v porovnaní s týmto laboratórnym cvičením

| Aspekt | Toto laboratórne cvičenie | Optimalizované pre zariadenie | Produkčné cloudové riešenie |
|--------|----------|--------------------|-----------------|
| **Znalostná báza** | Zoznam v pamäti | Súbory na disku, SQLite | Databáza, vyhľadávací index |
| **Vyhľadávanie** | Prekrytie kľúčových slov | TF-IDF + kosínusová podobnosť | Vektorové vkladania + vyhľadávanie podobnosti |
| **Vkladania** | Nie sú potrebné | Nie sú potrebné – vektory TF-IDF | Model vkladania (lokálny alebo cloudový) |
| **Vektorové úložisko** | Nie je potrebné | SQLite (jeden `.db` súbor) | FAISS, Chroma, Azure AI Search atď. |
| **Delenie na bloky** | Manuálne | Posuvné okno s pevnou veľkosťou (~200 tokenov, prekrytie 25 tokenov) | Sémantické alebo rekurzívne delenie na bloky |
| **Modely v pamäti** | 1 (LLM) | 1 (LLM) | 2+ (model vkladania + LLM) |
| **Latencia vyhľadávania** | ~5 ms | ~1 ms | ~100 – 500 ms |
| **Rozsah** | 5 dokumentov | Stovky dokumentov | Milióny dokumentov |

Vzory, ktoré sa tu naučíte (načítať, rozšíriť, generovať) sú rovnaké bez ohľadu na rozsah. Metóda vyhľadávania sa zlepšuje, no celková architektúra zostáva rovnaká. Stredný stĺpec ukazuje, čo možno dosiahnuť priamo v zariadení pomocou ľahkých techník; často ide o ideálnu voľbu pre lokálne aplikácie, pri ktorých výmenou za súkromie, možnosť používania offline a nulovú latenciu pri komunikácii s externými službami obetujete škálovateľnosť cloudu.

---

## Kľúčové poznatky

| Pojem | Čo ste sa naučili |
|---------|------------------|
| Vzor RAG | Načítajte + rozšírte + generujte: poskytnite modelu správny kontext a bude vedieť odpovedať na otázky o vašich údajoch |
| Priamo v zariadení | Všetko beží lokálne, bez cloudových rozhraní API a predplatného vektorovej databázy |
| Pokyny na ukotvenie | Obmedzenia v systémovom pokyne sú kľúčové na predchádzanie halucináciám |
| Prekrývanie kľúčových slov | Jednoduchý, ale účinný začiatok vyhľadávania |
| TF-IDF + SQLite | Jednoduchá cesta k vylepšeniu, ktorá zachová latenciu vyhľadávania pod 1 ms bez modelu na vkladanie |
| Jeden model v pamäti | Na zariadeniach s obmedzenými zdrojmi sa vyhnite súčasnému načítaniu modelu na vkladanie a LLM |
| Veľkosť častí | Približne 200 tokenov s prekrytím predstavuje vyvážený pomer medzi presnosťou vyhľadávania a efektívnym využitím kontextového okna |
| Okrajové zariadenia/kompaktný režim | Na zariadeniach s veľmi obmedzenými zdrojmi použite menej častí a kratšie výzvy |
| Univerzálny vzor | Rovnaká architektúra RAG funguje s akýmkoľvek zdrojom údajov: dokumentmi, databázami, rozhraniami API či wiki |

> **Chcete si pozrieť kompletnú aplikáciu RAG fungujúcu priamo v zariadení?** Pozrite si [Gas Field Local RAG](https://github.com/leestott/local-rag), offline agenta RAG v produkčnom štýle vytvoreného pomocou Foundry Local a Phi-3.5 Mini, ktorý demonštruje tieto optimalizačné vzory na súbore dokumentov z reálneho sveta.

---

## Ďalšie kroky

Pokračujte na [Časť 5: Tvorba agentov AI](part5-single-agents.md) a zistite, ako vytvárať inteligentných agentov s personami, pokynmi a viackolovými konverzáciami pomocou Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->