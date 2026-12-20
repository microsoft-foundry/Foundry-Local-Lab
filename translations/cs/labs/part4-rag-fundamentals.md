![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Část 4: Vytvoření aplikace RAG pomocí Foundry Local

## Přehled

Velké jazykové modely jsou výkonné, ale znají pouze to, co bylo obsaženo v jejich trénovacích datech. **Generování rozšířené o vyhledávání (RAG)** to řeší tím, že modelu v době dotazu poskytuje relevantní kontext získaný z vašich vlastních dokumentů, databází nebo znalostních bází.

V tomto cvičení vytvoříte kompletní kanál RAG, který poběží **zcela na vašem zařízení** pomocí Foundry Local. Bez cloudových služeb, vektorových databází a API pro vkládání – pouze místní vyhledávání a místní model.

## Cíle výuky

Na konci tohoto cvičení budete umět:

- Vysvětlit, co je RAG a proč je důležitý pro aplikace AI
- Vytvořit místní znalostní bázi z textových dokumentů
- Implementovat jednoduchou funkci vyhledávání relevantního kontextu
- Sestavit systémovou instrukci, která ukotví model v získaných faktech
- Spustit celý kanál Získání → Rozšíření → Generování přímo na zařízení
- Porozumět kompromisům mezi jednoduchým vyhledáváním podle klíčových slov a vektorovým vyhledáváním

---

## Předpoklady

- Dokončete [Část 3: Použití sady SDK Foundry Local s OpenAI](part3-sdk-and-apis.md)
- Nainstalované rozhraní příkazového řádku Foundry Local a `phi-3.5-mini` stažený model

---

## Pojem: Co je RAG?

Bez RAG může LLM odpovídat pouze na základě trénovacích dat, která mohou být zastaralá, neúplná nebo nemusí obsahovat vaše soukromé informace:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

S RAG nejprve **vyhledáte** relevantní dokumenty a poté **rozšíříte** prompt o tento kontext, než **vygenerujete** odpověď:

![Kanál RAG](../../../translated_images/cs/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Klíčová myšlenka: **model nemusí odpověď „znát“; stačí, když si přečte správné dokumenty.**

---

## Cvičení

### Cvičení 1: Seznamte se se znalostní bází

Otevřete příklad RAG pro svůj jazyk a prohlédněte si znalostní bázi:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Znalostní báze je jednoduchý seznam slovníků s poli `title` a `content` :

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

Každá položka představuje „blok“ znalostí – stručnou informaci zaměřenou na jedno téma.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Znalostní báze používá stejnou strukturu jako pole objektů:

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

Znalostní báze používá seznam pojmenovaných n-tic:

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

> **V reálné aplikaci**, by znalostní báze pocházela ze souborů na disku, databáze, vyhledávacího indexu nebo rozhraní API. V tomto cvičení používáme seznam uložený v paměti, abychom vše zjednodušili.

---

### Cvičení 2: Seznamte se s funkcí vyhledávání

Krok vyhledávání najde nejrelevantnější bloky pro otázku uživatele. Tento příklad používá **překryv klíčových slov** – počítá, kolik slov z dotazu se vyskytuje také v každém bloku:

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

**Jak to funguje:**
1. Rozdělte dotaz na jednotlivá slova
2. U každého bloku znalostí spočítejte, kolik slov z dotazu se v něm vyskytuje
3. Seřaďte podle míry překryvu (od nejvyššího)
4. Vraťte prvních k nejrelevantnějších bloků

> **Kompromis:** Překryv klíčových slov je jednoduchý, ale omezený; nerozumí synonymům ani významu. Produkční systémy RAG obvykle používají **vektory vkládání** a **vektorovou databázi** pro sémantické vyhledávání. Překryv klíčových slov je však skvělým výchozím bodem a nevyžaduje žádné další závislosti.

---

### Cvičení 3: Seznamte se s rozšířeným promptem

Získaný kontext se vloží do **systémového promptu** před odesláním modelu:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Klíčová návrhová rozhodnutí:
- **"POUZE poskytnuté informace"** – brání modelu ve vymýšlení faktů, která v kontextu nejsou
- **"Pokud kontext neobsahuje dostatek informací, řekněte to"** – podporuje poctivé odpovědi „Nevím“
- Kontext je vložen do systémové zprávy, takže ovlivňuje všechny odpovědi

---

### Cvičení 4: Spusťte kanál RAG

Spusťte celý příklad:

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

Měly by se vypsat tři položky:
1. **Položená** otázka
2. **Získaný kontext** – bloky vybrané ze znalostní báze
3. **Odpověď** – vygenerovaná modelem pouze s využitím tohoto kontextu

Ukázkový výstup:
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

Všimněte si, že odpověď modelu je **ukotvena** v získaném kontextu – zmiňuje pouze fakta z dokumentů ve znalostní bázi.

---

### Cvičení 5: Experimentujte a rozšiřujte

Vyzkoušejte následující úpravy, abyste lépe porozuměli fungování:

1. **Změňte otázku** – zeptejte se na něco, co ve znalostní bázi JE, a na něco, co v ní NENÍ:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Řekne model správně „Nevím“, pokud odpověď v kontextu není?

2. **Přidejte nový blok znalostí** – připojte novou položku do `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Nyní položte znovu otázku týkající se cen.

3. **Změňte `top_k`** – získejte více nebo méně bloků:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Jak množství kontextu ovlivňuje kvalitu odpovědi?

4. **Odstraňte pokyn k ukotvení** – změňte systémový prompt pouze na „Jsi užitečný asistent.“ a sledujte, zda model nezačne vymýšlet fakta.

---

## Podrobnější pohled: Optimalizace RAG pro výkon přímo na zařízení

Provozování RAG přímo na zařízení přináší omezení, která v cloudu nemáte: omezenou RAM, žádnou vyhrazenou GPU (CPU/nebo NPU)a malou velikost kontextového okna modelu. Následující návrhová rozhodnutí tato omezení přímo řeší a vycházejí ze vzorců používaných v produkčně orientovaných místních aplikacích RAG sestavených pomocí Foundry Local.

### Strategie dělení na bloky: posuvné okno pevné velikosti

Dělení na bloky – rozdělení dokumentů na menší části – patří k rozhodnutím, která mají na systém RAG největší vliv. Pro scénáře provozu přímo na zařízení je **posuvné okno pevné velikosti s překryvem** doporučeným výchozím řešením:

| Parametr | Doporučená hodnota | Proč |
|-----------|------------------|-----|
| **Velikost bloku** | ~200 tokenů | Udržuje získaný kontext kompaktní a ponechává v kontextovém okně Phi-3.5 Mini prostor pro systémový prompt, historii konverzace a generovaný výstup |
| **Překryv** | ~25 tokenů (12.5%) | Zabraňuje ztrátě informací na hranicích bloků – důležité u postupů a pokynů krok za krokem |
| **Tokenizace** | Rozdělení podle mezer | Žádné závislosti, není potřeba knihovna tokenizéru. Veškerý výpočetní rozpočet zůstává k dispozici pro LLM |

Překryv funguje jako posuvné okno: každý nový blok začíná 25 tokenů před koncem předchozího bloku, takže věty přesahující hranice bloků jsou obsaženy v obou blocích.

> **Proč nepoužít jiné strategie?**
> - **Dělení podle vět** vytváří nepředvídatelně velké bloky; některé bezpečnostní postupy tvoří jedinou dlouhou větu, kterou nelze dobře rozdělit
> - **Dělení podle sekcí** (podle `##` nadpisů) vytváří velmi rozdílně velké bloky – některé jsou příliš malé, jiné příliš velké pro kontextové okno modelu
> - **Sémantické dělení** (detekce témat založená na vkládání) zajišťuje nejlepší kvalitu vyhledávání, ale vyžaduje druhý model v paměti vedle Phi-3.5 Mini – což je riskantní na hardwaru se sdílenou pamětí 8–16 GB

### Pokročilejší vyhledávání: vektory TF-IDF

Přístup založený na překryvu klíčových slov použitý v tomto cvičení funguje, ale pokud chcete lepší vyhledávání bez přidání modelu pro vkládání, **TF-IDF (frekvence termínů–inverzní frekvence dokumentů)** je výborným kompromisem:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF převádí každý blok na číselný vektor podle důležitosti jednotlivých slov v daném bloku *v porovnání se všemi bloky*. V době dotazu se otázka převede na vektor stejným způsobem a porovná pomocí kosinové podobnosti. Lze to implementovat pomocí SQLite a čistého JavaScriptu/nebo Pythonu – bez vektorové databáze a bez API pro vkládání.

> **Výkon:** Kosinová podobnost TF-IDF u bloků pevné velikosti obvykle umožňuje **~vyhledávání za 1 ms**, oproti ~100–500 ms, když model pro vkládání zakóduje každý dotaz. Více než 20 dokumentů lze rozdělit na bloky a indexovat za méně než sekundu.

### Režim/Kompaktní režim pro zařízení s omezenými prostředky

Při provozu na velmi omezeném hardwaru (starších noteboocích, tabletech a terénních zařízeních)můžete snížit spotřebu prostředků úpravou tří parametrů:

| Nastavení | Standardní režim | Kompaktní/režim |
|---------|--------------|-------------------|
| **Systémový prompt** | ~300 tokenů | ~80 tokenů |
| **Max. počet výstupních tokenů** | 1024 | 512 |
| **Získané bloky (nejlepších k)** | 5 | 3 |

Menší počet získaných bloků znamená méně kontextu ke zpracování, což snižuje latenci i tlak na paměť. Kratší systémový prompt uvolní větší část kontextového okna pro vlastní odpověď. Tento kompromis se vyplatí na zařízeních, kde záleží na každém tokenu kontextového okna.

### Jediný model v paměti

Jednou z nejdůležitějších zásad pro místní RAG je: **mějte načtený pouze jeden model**. Pokud k vyhledávání používáte model pro vkládání *a* jazykový model ke generování, rozdělujete omezené prostředky NPU a/RAM mezi dva modely. Nenáročné vyhledávání (překryvem klíčových slov nebo TF-IDF) tomu zcela předchází:

- Žádný model pro vkládání nesoutěží s LLM o paměť
- Rychlejší studený start – načítá se pouze jeden model
- Předvídatelná spotřeba paměti – LLM získá všechny dostupné prostředky
- Funguje na počítačích s pouhými 8 GB RAM

### SQLite jako místní úložiště vektorů

U malých až středně velkých kolekcí dokumentů (od stovek po několik tisíc bloků), **je SQLite dostatečně rychlé** pro úplné prohledání pomocí kosinové podobnosti a nevyžaduje žádnou infrastrukturu:

- Jeden `.db` soubor na disku – žádný serverový proces ani konfigurace
- Je součástí všech hlavních jazykových běhových prostředí (Pythonu `sqlite3`, Node.js `better-sqlite3`a .NET `Microsoft.Data.Sqlite`)
- Ukládá bloky dokumentů i jejich vektory TF-IDF do jediné tabulky
- V tomto měřítku není potřeba Pinecone, Qdrant, Chroma ani FAISS

### Shrnutí výkonu

Tyto návrhové volby společně zajišťují svižný běh RAG na běžném spotřebitelském hardwaru:

| Metrika | Výkon přímo na zařízení |
|--------|----------------------|
| **Latence vyhledávání** | ~1 ms (TF-IDF) až ~5 ms (překryv klíčových slov) |
| **Rychlost příjmu dat** | 20 dokumentů rozdělených na bloky a indexovaných za < 1 sekundu |
| **Modely v paměti** | 1 (Pouze LLM – bez modelu pro vkládání) |
| **Režie úložiště** | < 1 MB pro bloky a vektory v SQLite |
| **Studený start** | Načtení jediného modelu, bez spouštění běhového prostředí pro vkládání |
| **Minimální požadavky na hardware** | 8 GB RAM, pouze CPU (není potřeba GPU) |

> **Kdy přejít na pokročilejší řešení:** Pokud pracujete se stovkami dlouhých dokumentů, kombinovanými typy obsahu (tabulkami, kódem a prózou)nebo potřebujete sémantické porozumění dotazům, zvažte přidání modelu pro vkládání a přechod na vyhledávání pomocí vektorové podobnosti. Pro většinu případů použití přímo na zařízení se zaměřenými kolekcemi dokumentů poskytuje TF-IDF + SQLite vynikající výsledky s minimální spotřebou prostředků.

---

## Klíčové pojmy

| Pojem | Popis |
|---------|-------------|
| **Vyhledávání** | Vyhledání relevantních dokumentů ve znalostní bázi na základě dotazu uživatele |
| **Rozšíření** | Vložení získaných dokumentů do promptu jako kontextu |
| **Generování** | LLM vytvoří odpověď ukotvenou v poskytnutém kontextu |
| **Dělení na bloky** | Rozdělení rozsáhlých dokumentů na menší, tematicky zaměřené části |
| **Ukotvení** | Omezení modelu na používání pouze poskytnutého kontextu (omezuje halucinace) |
| **Top-k** | Počet nejrelevantnějších bloků, které se mají získat |

---

## RAG v produkci oproti tomuto cvičení

| Aspekt | Toto cvičení | Optimalizováno pro provoz na zařízení | Produkční cloudové řešení |
|--------|----------|--------------------|-----------------|
| **Znalostní báze** | Seznam v paměti | Soubory na disku, SQLite | Databáze, vyhledávací index |
| **Vyhledávání** | Překryv klíčových slov | TF-IDF + kosinová podobnost | Vektorová vkládání + vyhledávání podle podobnosti |
| **Vkládání** | Není potřeba | Nejsou potřeba – vektory TF-IDF | Model pro vkládání (místní nebo cloudový) |
| **Vektorové úložiště** | Není potřeba | SQLite (jeden `.db` soubor) | FAISS, Chroma, Azure AI Search atd. |
| **Dělení na bloky** | Ruční | Posuvné okno pevné velikosti (~200 tokenů, překryv 25 tokenů) | Sémantické nebo rekurzivní dělení |
| **Modely v paměti** | 1 (LLM) | 1 (LLM) | 2+ (model pro vkládání + LLM) |
| **Latence načítání** | ~5 ms | ~1 ms | ~100–500 ms |
| **Škálovatelnost** | 5 dokumentů | Stovky dokumentů | Miliony dokumentů |

Vzory, které se zde naučíte (načíst, rozšířit, vygenerovat) jsou stejné v jakémkoli měřítku. Metoda načítání se vylepšuje, ale celková architektura zůstává totožná. Prostřední sloupec ukazuje, čeho lze dosáhnout přímo v zařízení pomocí odlehčených technik; často jde o ideální řešení pro lokální aplikace, kde výměnou za soukromí, možnost provozu offline a nulovou latenci externích služeb obětujete škálovatelnost cloudu.

---

## Klíčové poznatky

| Pojem | Co jste se naučili |
|---------|------------------|
| Postup RAG | Načtení + rozšíření + generování: poskytněte modelu správný kontext a bude schopen odpovídat na otázky týkající se vašich dat |
| Přímo v zařízení | Vše běží lokálně bez cloudových API a předplatného vektorové databáze |
| Pokyny pro ukotvení | Omezení v systémovém promptu jsou zásadní pro prevenci halucinací |
| Překryv klíčových slov | Jednoduchý, ale účinný začátek pro načítání |
| TF-IDF + SQLite | Odlehčená možnost upgradu, která udrží načítání pod 1 ms bez modelu pro vkládání |
| Jeden model v paměti | Na omezeném hardwaru se vyhněte současnému načítání modelu pro vkládání a LLM |
| Velikost úseků | Přibližně 200 tokenů s překryvem vyvažuje přesnost načítání a efektivní využití kontextového okna |
| Edge/kompaktní režim | Pro velmi omezená zařízení použijte méně úseků a kratší prompty |
| Univerzální vzor | Stejná architektura RAG funguje s jakýmkoli zdrojem dat: dokumenty, databázemi, API nebo wiki |

> **Chcete vidět plnohodnotnou aplikaci RAG běžící přímo v zařízení?** Podívejte se na [Gas Field Local RAG](https://github.com/leestott/local-rag), offline agenta RAG v produkčním stylu vytvořeného pomocí Foundry Local a Phi-3.5 Mini, který na skutečné sadě dokumentů předvádí tyto optimalizační postupy.

---

## Další kroky

Pokračujte na [Část 5: Tvorba agentů AI](part5-single-agents.md) a naučte se vytvářet inteligentní agenty s personami, pokyny a vícetahovými konverzacemi pomocí Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->