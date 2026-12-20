![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 4. osa: RAG-rakenduse loomine Foundry Localiga

## Ülevaade

Suured keelemudelid on võimsad, kuid teavad ainult seda, mis sisaldus nende treeningandmetes. **Otsinguga täiendatud genereerimine (RAG)** lahendab selle probleemi, andes mudelile päringu esitamise ajal asjakohase konteksti, mis hangitakse teie enda dokumentidest, andmebaasidest või teadmistebaasidest.

Selles laboris koostate täieliku RAG-konveieri, mis töötab **täielikult teie seadmes** ja kasutab Foundry Localit. Pilveteenuseid, vektorandmebaase ega embeddings-API-t pole vaja – ainult kohalik otsing ja kohalik mudel.

## Õpieesmärgid

Labori lõpuks oskate:

- selgitada, mis on RAG ja miks see on tehisintellektirakenduste jaoks oluline
- luua tekstidokumentidest kohaliku teadmistebaasi
- rakendada lihtsat otsingufunktsiooni asjakohase konteksti leidmiseks
- koostada süsteemiviiba, mis seob mudeli hangitud faktidega
- käivitada kogu otsi → täienda → genereeri konveieri seadmes
- mõista lihtsa märksõnaotsingu ja vektorotsingu vahelisi kompromisse

---

## Eeldused

- Läbige [3. osa: Foundry Local SDK kasutamine koos OpenAI-ga](part3-sdk-and-apis.md)
- Foundry Locali CLI on installitud ja `phi-3.5-mini` mudel alla laaditud

---

## Mõiste: mis on RAG?

Ilma RAG-ita saab LLM vastata ainult oma treeningandmete põhjal – need võivad olla aegunud, puudulikud või jätta välja teie privaatsed andmed:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

RAG-i korral **hangite** esmalt asjakohased dokumendid ja seejärel **täiendate** viipa selle kontekstiga enne **vastuse** genereerimist:

![RAG-konveier](../../../translated_images/et/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Oluline mõte: **mudel ei pea vastust „teadma”; tal tuleb lihtsalt õiged dokumendid läbi lugeda.**

---

## Laboriharjutused

### Harjutus 1: tutvuge teadmistebaasiga

Avage oma keele RAG-i näide ja uurige teadmistebaasi:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Teadmistebaas on lihtne sõnastike loend, millel on `title` ja `content` väljad:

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

Iga kirje tähistab üht teadmiste „lõiku” – ühele teemale keskenduvat teabekildu.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Teadmistebaas kasutab objektide massiivi kujul sama struktuuri:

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

Teadmistebaas kasutab nimega korteežide loendit:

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

> **Päris rakenduses**, pärineks teadmistebaas kettal olevatest failidest, andmebaasist, otsinguindeksist või API-st. Selles laboris kasutame lihtsuse huvides mälus olevat loendit.

---

### Harjutus 2: tutvuge otsingufunktsiooniga

Otsingusamm leiab kasutaja küsimuse jaoks kõige asjakohasemad lõigud. Selles näites kasutatakse **märksõnade kattuvust** – loendatakse, mitu päringus olevat sõna leidub igas lõigus:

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

**Kuidas see töötab:**
1. Jagage päring üksikuteks sõnadeks
2. Loendage iga teadmislõigu puhul, mitu päringus olevat sõna selles esineb
3. Sorteerige kattuvusskoori järgi (alustades suurimast)
4. Tagastage k kõige asjakohasemat lõiku

> **Kompromiss:** Märksõnade kattuvus on lihtne, kuid piiratud; see ei mõista sünonüüme ega tähendust. Tootmiskeskkonna RAG-süsteemid kasutavad tavaliselt **vektormanuseid** ja **vektorandmebaasi** semantiliseks otsinguks. Märksõnade kattuvus on aga suurepärane lähtekoht ega vaja lisasõltuvusi.

---

### Harjutus 3: tutvuge täiendatud viibaga

Hangitud kontekst lisatakse **süsteemiviipa** enne mudelile saatmist:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Olulised kujundusotsused:
- **"AINULT esitatud teave"** – takistab mudelil kontekstis puuduvaid fakte hallutsineerimast
- **"Kui kontekstis pole piisavalt teavet, ütle seda"** – julgustab ausalt vastama „ma ei tea”
- Kontekst lisatakse süsteemisõnumisse, et see mõjutaks kõiki vastuseid

---

### Harjutus 4: käivitage RAG-konveier

Käivitage täielik näide:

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

Väljundis peaks olema kolm asja:
1. **Esitatav** küsimus
2. **Hangitud kontekst** – teadmistebaasist valitud lõigud
3. **Vastus** – mudeli loodud, kasutades ainult seda konteksti

Näidisväljund:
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

Pange tähele, kuidas mudeli vastus on **põhjendatud** hangitud kontekstiga – see mainib ainult teadmistebaasi dokumentides leiduvaid fakte.

---

### Harjutus 5: katsetage ja laiendage

Proovige neid muudatusi, et oma arusaamist süvendada:

1. **Muutke küsimust** – küsige midagi, mis ON teadmistebaasis, ja seejärel midagi, mida seal EI OLE:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Kas mudel ütleb õigesti „ma ei tea”, kui vastust kontekstis pole?

2. **Lisage uus teadmuslõik** – lisage uus kirje faili `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Seejärel esitage hinnaküsimus uuesti.

3. **Muutke `top_k`** – hangige rohkem või vähem lõike:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Kuidas mõjutab konteksti hulk vastuse kvaliteeti?

4. **Eemaldage põhjendamise juhis** – muutke süsteemiviip lihtsalt kujule „Oled abivalmis assistent.” ja vaadake, kas mudel hakkab fakte hallutsineerima.

---

## Süvitsi: RAG-i optimeerimine seadmes töötamiseks

RAG-i käitamine seadmes seab piirangud, mida pilves ei esine: piiratud RAM, spetsiaalse GPU puudumine (CPU/NPU käitus), samuti väike mudeli kontekstiaken. Alltoodud kujundusotsused käsitlevad neid piiranguid otseselt ja põhinevad Foundry Localiga loodud tootmisstiilis kohalike RAG-rakenduste mustritel.

### Tükeldamisstrateegia: fikseeritud suurusega libisev aken

Tükeldamine ehk dokumentide osadeks jagamine on üks mõjukamaid otsuseid igas RAG-süsteemis. Seadmes töötavate lahenduste puhul on soovitatav lähtekoht **fikseeritud suurusega libisev aken koos ülekattega** :

| Parameeter | Soovitatav väärtus | Põhjus |
|-----------|------------------|-----|
| **Lõigu suurus** | ~200 tokenit | Hoiab hangitud konteksti kompaktsena ja jätab Phi-3.5 Mini kontekstiaknas ruumi süsteemiviibale, vestlusajaloole ning genereeritud väljundile |
| **Ülekate** | ~25 tokenit (12.5%) | Hoiab ära teabekao lõikude piiridel – see on oluline toimingute ja samm-sammuliste juhiste puhul |
| **Tokeniseerimine** | Tühikute järgi jagamine | Sõltuvusi pole, tokeniseerimisteeki pole vaja. Kogu arvutusressurss jääb LLM-ile |

Ülekate toimib nagu libisev aken: iga uus lõik algab 25 tokenit enne eelmise lõppu, nii et lõikude piire ületavad laused sisalduvad mõlemas lõigus.

> **Miks mitte kasutada muid strateegiaid??**
> - **Lausetepõhine tükeldamine** annab ettearvamatu suurusega lõike; mõned ohutusprotseduurid koosnevad ühest pikast lausest, mida poleks hea tükeldada
> - **Jaotiste järgi tükeldamine** (pealkirjade `##` alusel) tekitab väga erineva suurusega lõike – mõned liiga väikesed, teised mudeli kontekstiakna jaoks liiga suured
> - **Semantiline tükeldamine** (manustel põhinev teematuvastus) annab parima otsingukvaliteedi, kuid nõuab lisaks Phi-3.5 Minile teist mälus olevat mudelit – see on riskantne riistvaral, kus jagatud mälu on 8–16 GB

### Tõhusam otsing: TF-IDF-vektorid

Selles laboris kasutatav märksõnade kattuvuse lähenemine töötab, kuid kui soovite paremat otsingut manustusmudelit lisamata, on **TF-IDF (Term Frequency-Inverse Document Frequency)** suurepärane kompromiss:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF teisendab iga lõigu arvvektoriks selle põhjal, kui oluline iga sõna lõigu sees on *võrreldes kõigi lõikudega*. Päringu esitamisel teisendatakse küsimus samal viisil vektoriks ja võrreldakse seda koosinussarnasuse abil. Seda saab rakendada SQLite'i ja puhta JavaScripti abil/või Pythonis – vektorandmebaasi ega embedding-API-t pole vaja.

> **Jõudlus:** Fikseeritud suurusega lõikude puhul saavutab TF-IDF-i koosinussarnasus tavaliselt **~1 ms otsinguaja**, võrreldes ~100–500 ms-ga, kui manustusmudel kodeerib iga päringu. Kõik 20+ dokumenti saab tükeldada ja indekseerida vähem kui sekundiga.

### Edge/kompaktrežiim piiratud võimalustega seadmetele

Väga piiratud võimalustega riistvaral käitamisel (vanemad sülearvutid, tahvelarvutid, välitööseadmed)saab ressursikasutust vähendada kolme parameetri väärtusi kärpides:

| Säte | Tavarežiim | Edge/kompaktrežiim |
|---------|--------------|-------------------|
| **Süsteemiviip** | ~300 tokenit | ~80 tokenit |
| **Väljundi maksimaalne tokenite arv** | 1024 | 512 |
| **Hangitud lõigud (top-k)** | 5 | 3 |

Väiksem hangitud lõikude arv tähendab, et mudel töötleb vähem konteksti, mis vähendab latentsust ja mälukoormust. Lühem süsteemiviip jätab kontekstiaknas rohkem ruumi tegelikule vastusele. See kompromiss tasub end ära seadmetel, kus iga kontekstiakna token loeb.

### Mälus ainult üks mudel

Seadmes töötava RAG-i üks tähtsamaid põhimõtteid on järgmine: **hoidke laadituna ainult üks mudel**. Kui kasutate otsinguks manustusmudelit *ja* genereerimiseks keelemudelit, jagate piiratud NPU-/ja RAM-ressursid kahe mudeli vahel. Kergekaaluline otsing (märksõnade kattuvus, TF-IDF) väldib seda täielikult:

- Manustusmudel ei võistle LLM-iga mälu pärast
- Kiirem külmkäivitus – laadida tuleb ainult üks mudel
- Ennustatav mälukasutus – LLM saab kõik saadaolevad ressursid
- Töötab ka masinates, mille RAM on vaid 8 GB

### SQLite kohaliku vektorandmehoidlana

Väikeste ja keskmise suurusega dokumendikogude korral (sadadest kuni mõne tuhande lõiguni), **on SQLite piisavalt kiire** jõumeetodil koosinussarnasuse otsinguks ega vaja mingit taristut:

- Üks `.db` fail kettal – serveriprotsessi ega seadistamist pole vaja
- Sisaldub iga suurema programmeerimiskeele käituskeskkonnas (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Salvestab ühes tabelis dokumendilõigud koos nende TF-IDF-vektoritega
- Sellise mahu korral pole Pinecone'i, Qdranti, Chroma ega FAISS-i vaja

### Jõudluse kokkuvõte

Need kujundusvalikud tagavad koos tarbijariistvaral sujuvalt reageeriva RAG-i:

| Mõõdik | Jõudlus seadmes |
|--------|----------------------|
| **Otsingu latentsus** | ~1 ms (TF-IDF-i korral) kuni ~5 ms (märksõnade kattuvuse korral) |
| **Andmete sissetoomise kiirus** | 20 dokumenti tükeldatakse ja indekseeritakse < 1 sekundiga |
| **Mälus olevad mudelid** | 1 (ainult LLM – manustusmudelit pole) |
| **Salvestusruumi lisakulu** | < 1 MB lõikude ja SQLite'i vektorite jaoks |
| **Külmkäivitus** | Ühe mudeli laadimine, manustuskeskkonna käivitust pole |
| **Riistvara miinimumnõuded** | 8 GB RAM, ainult CPU (GPU-d pole vaja) |

> **Millal täiendada:** Kui teie kogu kasvab sadade pikkade dokumentideni, sisaldab eri tüüpi sisu (tabelid, kood, proosa)või vajate päringute semantilist mõistmist, kaaluge manustusmudeli lisamist ja vektorsarnasuse otsingule üleminekut. Enamiku seadmes kasutamise juhtude puhul, kus dokumendikogud on piiritletud, annab TF-IDF + SQLite suurepäraseid tulemusi minimaalsete ressursikuludega.

---

## Põhimõisted

| Mõiste | Kirjeldus |
|---------|-------------|
| **Otsing** | Kasutaja päringu põhjal asjakohaste dokumentide leidmine teadmistebaasist |
| **Täiendamine** | Hangitud dokumentide lisamine viibale kontekstina |
| **Genereerimine** | LLM koostab vastuse, mis tugineb esitatud kontekstile |
| **Tükeldamine** | Suurte dokumentide jagamine väiksemateks, konkreetsetele teemadele keskenduvateks osadeks |
| **Põhjendamine** | Mudeli piiramine nii, et see kasutaks ainult esitatud konteksti (vähendab hallutsinatsioone) |
| **Top-k** | Hangitavate kõige asjakohasemate lõikude arv |

---

## RAG tootmiskeskkonnas ja selles laboris

| Aspekt | See labor | Seadmes optimeeritud | Pilvepõhine tootmiskeskkond |
|--------|----------|--------------------|-----------------|
| **Teadmistebaas** | Mälus olev loend | Failid kettal, SQLite | Andmebaas, otsinguindeks |
| **Otsing** | Märksõnade kattuvus | TF-IDF + koosinussarnasus | Vektormanused + sarnasuse otsing |
| **Manused** | Pole vaja | Pole vaja – TF-IDF-vektorid | Manustusmudel (kohalik või pilvepõhine) |
| **Vektorandmehoidla** | Pole vaja | SQLite (üks `.db` fail) | FAISS, Chroma, Azure AI Search jne |
| **Tükeldamine** | Käsitsi | Fikseeritud suurusega libisev aken (~200 tokenit, 25-tokeniline ülekate) | Semantiline või rekursiivne tükeldamine |
| **Mälus olevad mudelid** | 1 (LLM) | 1 (LLM) | 2+ (manustusmudel + LLM) |
| **Otsingu latentsus** | ~5 ms | ~1 ms | ~100–500 ms |
| **Mastaap** | 5 dokumenti | Sadu dokumente | Miljoneid dokumente |

Siin õpitavad mustrid (hankimine, täiendamine, genereerimine) on igas mastaabis samad. Otsingumeetod muutub paremaks, kuid üldine arhitektuur jääb samaks. Keskmine veerg näitab, mida on võimalik saavutada seadmes kergete tehnikatega. See on sageli kohalike rakenduste parim valik, kui vahetad pilve mastaabi privaatsuse, võrguühenduseta kasutamise ja väliste teenuste viivituse puudumise vastu.

---

## Peamised järeldused

| Mõiste | Mida õppisid |
|---------|------------------|
| RAG-muster | Hangi + täienda + genereeri: anna mudelile õige kontekst ja see saab vastata sinu andmeid puudutavatele küsimustele |
| Seadmesisene | Kõik töötab lokaalselt, ilma pilve-API-de või vektorandmebaasi tellimusteta |
| Maandamisjuhised | Süsteemiviiba piirangud on hallutsinatsioonide vältimiseks üliolulised |
| Märksõnade kattuvus | Lihtne, kuid tõhus lähtekoht otsingu jaoks |
| TF-IDF + SQLite | Kerge täiendus, mis hoiab otsingu latentsuse alla 1 ms ega vaja manustamismudelit |
| Üks mudel mälus | Piiratud riistvaraga seadmetes väldi manustamismudeli laadimist LLM-i kõrvale |
| Tükeldamise suurus | Ligikaudu 200 tokenit koos kattuvusega tasakaalustab otsingu täpsuse ja kontekstiakna tõhusa kasutamise |
| Ääreseadme/kompaktne režiim | Kasuta väga piiratud võimalustega seadmetes vähem tükke ja lühemaid viipasid |
| Universaalne muster | Sama RAG-arhitektuur toimib mis tahes andmeallikaga: dokumentide, andmebaaside, API-de või wikidega |

> **Kas soovid näha täielikku seadmesisest RAG-rakendust?** Vaata [Gas Field Local RAG](https://github.com/leestott/local-rag), Foundry Locali ja Phi-3.5 Miniga loodud tootmiskõlblikku võrguühenduseta RAG-agentti, mis demonstreerib neid optimeerimismustreid päriselulise dokumendikogumiga.

---

## Järgmised sammud

Jätka teemaga [5. osa: tehisintellekti agentide loomine](part5-single-agents.md) et õppida looma intelligentseid agente, kasutades Microsoft Agent Frameworki persoone, juhiseid ja mitme vooruga vestlusi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->