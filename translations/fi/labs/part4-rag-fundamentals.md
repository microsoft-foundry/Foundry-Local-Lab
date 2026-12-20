![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 4: RAG-sovelluksen rakentaminen Foundry Localilla

## Yleiskatsaus

Suuret kielimallit ovat tehokkaita, mutta ne tietävät vain sen, mitä niiden koulutusdataan sisältyi. **Tiedonhakuun perustuva generointi (RAG)** ratkaisee tämän tarjoamalla mallille kyselyhetkellä olennaista kontekstia, joka haetaan omista asiakirjoistasi, tietokannoistasi tai tietämyskannoistasi.

Tässä harjoituksessa rakennat täydellisen RAG-putken, joka toimii **kokonaan laitteellasi** Foundry Localin avulla. Ei pilvipalveluja, vektoritietokantoja eikä upotusrajapintaa – vain paikallinen haku ja paikallinen malli.

## Oppimistavoitteet

Harjoituksen lopuksi osaat:

- Selittää, mitä RAG tarkoittaa ja miksi se on tärkeä tekoälysovelluksissa
- Rakentaa tekstiasiakirjoista paikallisen tietämyskannan
- Toteuttaa yksinkertaisen hakutoiminnon olennaisen kontekstin löytämiseksi
- Muodostaa järjestelmäkehotteen, joka perustaa mallin vastaukset haettuihin tietoihin
- Suorittaa koko Hae → Täydennä → Generoi -putken laitteella
- Ymmärtää yksinkertaisen avainsanahaun ja vektorihaun väliset kompromissit

---

## Edellytykset

- Suorita [Osa 3: Foundry Local SDK:n käyttäminen OpenAI:n kanssa](part3-sdk-and-apis.md)
- Foundry Local CLI asennettuna ja `phi-3.5-mini` malli ladattuna

---

## Käsite: mitä RAG tarkoittaa?

Ilman RAGia LLM voi vastata vain koulutusdatansa perusteella, joka voi olla vanhentunutta, puutteellista tai vailla yksityisiä tietojasi:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

RAGin avulla **haet** ensin olennaiset asiakirjat ja sitten **täydennät** kehotetta kyseisellä kontekstilla ennen **vastauksen** generointia:

![RAG-putki](../../../translated_images/fi/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Keskeinen oivallus: **mallin ei tarvitse "tietää" vastausta; sen tarvitsee vain lukea oikeat asiakirjat.**

---

## Harjoitukset

### Harjoitus 1: Tutustu tietämyskantaan

Avaa oman kielesi RAG-esimerkki ja tutki tietämyskantaa:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Tietämyskanta on yksinkertainen sanakirjojen luettelo, jossa on `title` ja `content` kentät:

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

Kukin alkio edustaa tietämystietuetta eli yhteen aiheeseen keskittyvää tietoa.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Tietämyskanta käyttää samaa rakennetta kuin objektitaulukko:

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

Tietämyskanta käyttää nimettyjen tuplejen luetteloa:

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

> **Todellisessa sovelluksessa**, tietämyskanta luettaisiin levyllä olevista tiedostoista, tietokannasta, hakuindeksistä tai rajapinnasta. Tässä harjoituksessa käytämme yksinkertaisuuden vuoksi muistissa olevaa luetteloa.

---

### Harjoitus 2: Tutustu hakutoimintoon

Hakuvaihe etsii käyttäjän kysymykseen olennaisimmin liittyvät tietopalat. Tässä esimerkissä käytetään **avainsanojen päällekkäisyyttä** – lasketaan, kuinka monta kyselyn sanaa esiintyy kussakin tietopalassa:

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

**Näin se toimii:**
1. Jaa kysely yksittäisiksi sanoiksi
2. Laske kunkin tietopalan kohdalla, kuinka monta kyselyn sanaa siinä esiintyy
3. Järjestä päällekkäisyyspisteiden mukaan (suurimmasta alkaen)
4. Palauta k relevantinta tietopalaa

> **Kompromissi:** Avainsanojen päällekkäisyyksien laskeminen on yksinkertaista mutta rajallista; menetelmä ei ymmärrä synonyymejä eikä merkityksiä. Tuotantokäytössä olevissa RAG-järjestelmissä käytetään yleensä **upotusvektoreita** ja **vektoritietokantaa** semanttiseen hakuun. Avainsanojen päällekkäisyyksien laskeminen on kuitenkin hyvä lähtökohta, eikä se edellytä ylimääräisiä riippuvuuksia.

---

### Harjoitus 3: Tutustu täydennettyyn kehotteeseen

Haettu konteksti lisätään **järjestelmäkehotteeseen** ennen sen lähettämistä mallille:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Keskeiset suunnitteluratkaisut:
- **"VAIN annettuja tietoja"** – estää mallia keksimästä kontekstissa mainitsemattomia tietoja
- **"Jos kontekstissa ei ole riittävästi tietoa, sano se"** – kannustaa vastaamaan rehellisesti "En tiedä"
- Konteksti sijoitetaan järjestelmäviestiin, jotta se ohjaa kaikkia vastauksia

---

### Harjoitus 4: Suorita RAG-putki

Suorita koko esimerkki:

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

Tulosteessa pitäisi näkyä kolme asiaa:
1. **Esitetty** kysymys
2. **Haettu konteksti** – tietämyskannasta valitut tietopalat
3. **Vastaus** – mallin generoima vastaus, jossa käytetään vain kyseistä kontekstia

Esimerkkituloste:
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

Huomaa, kuinka mallin vastaus **perustuu** haettuun kontekstiin – siinä mainitaan vain tietämyskannan asiakirjoissa olevia tietoja.

---

### Harjoitus 5: Kokeile ja laajenna

Kokeile seuraavia muutoksia syventääksesi ymmärrystäsi:

1. **Muuta kysymystä** – kysy jotain, joka ON tietämyskannassa, tai jotain, joka EI OLE siellä:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Sanooko malli oikein "En tiedä", kun vastausta ei ole kontekstissa?

2. **Lisää uusi tietopala** – lisää uusi alkio tiedostoon `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Kysy nyt hintaa koskeva kysymys uudelleen.

3. **Muuta `top_k`** – hae enemmän tai vähemmän tietopaloja:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Miten kontekstin määrä vaikuttaa vastauksen laatuun?

4. **Poista vastausten perustamista koskeva ohje** – muuta järjestelmäkehote muotoon "Olet avulias avustaja." ja katso, alkaako malli keksiä tietoja.

---

## Syventävä osio: RAGin optimointi laitteella toimivaa suorituskykyä varten

RAGin suorittaminen laitteella tuo mukanaan rajoitteita, joita pilviympäristössä ei ole: rajallinen RAM-muisti, erillisen näytönohjaimen puuttuminen (CPU/NPU-suoritus), ja pieni mallin konteksti-ikkuna. Alla esitellyt suunnitteluratkaisut vastaavat suoraan näihin rajoitteisiin, ja ne perustuvat Foundry Localilla toteutettujen tuotantotyylisten paikallisten RAG-sovellusten käytäntöihin.

### Lohkomisstrategia: kiinteän kokoinen liukuva ikkuna

Lohkominen eli asiakirjojen jakaminen osiin on yksi RAG-järjestelmän vaikuttavimmista suunnitteluratkaisuista. Laitteella suoritettavissa sovelluksissa **kiinteän kokoinen liukuva ikkuna, jossa on päällekkäisyyttä,** on suositeltava lähtökohta:

| Parametri | Suositeltu arvo | Perustelu |
|-----------|------------------|-----|
| **Lohkon koko** | ~200 tokenia | Pitää haetun kontekstin tiiviinä ja jättää Phi-3.5 Minin konteksti-ikkunaan tilaa järjestelmäkehotteelle, keskusteluhistorialle ja generoidulle tulosteelle |
| **Päällekkäisyys** | ~25 tokenia (12.5%) | Estää tietojen katoamisen lohkojen rajoilla – tärkeää menettelyissä ja vaiheittaisissa ohjeissa |
| **Tokenisointi** | Jako välilyöntien kohdalta | Ei riippuvuuksia eikä tarvetta tokenisointikirjastolle. Kaikki laskentabudjetti jää LLM:n käyttöön |

Päällekkäisyys toimii liukuvan ikkunan tavoin: jokainen uusi lohko alkaa 25 tokenia ennen edellisen lohkon loppua, joten lohkorajan ylittävät lauseet esiintyvät molemmissa lohkoissa.

> **Miksi ei muita strategioita??**
> - **Lausepohjainen jako** tuottaa arvaamattoman kokoisia lohkoja; jotkin turvallisuusmenettelyt ovat pitkiä yksittäisiä lauseita, jotka eivät jakaudu hyvin
> - **Osioiden mukaan tehtävä jako** (otsikoiden `##` perusteella) tuottaa hyvin erikokoisia lohkoja – osa on liian pieniä, toiset taas liian suuria mallin konteksti-ikkunaan
> - **Semanttinen lohkominen** (upotuksiin perustuva aiheen tunnistus) tuottaa laadukkaimmat hakutulokset, mutta vaatii Phi-3.5 Minin rinnalle muistissa toisen mallin – mikä on riskialtista laitteissa, joissa on 8–16 Gt jaettua muistia

### Seuraava askel haussa: TF-IDF-vektorit

Tämän harjoituksen avainsanojen päällekkäisyyksiin perustuva menetelmä toimii, mutta jos haluat parantaa hakua lisäämättä upotusmallia, **TF-IDF (sanan esiintymistiheys käänteiseen dokumenttitiheyteen painotettuna)** on erinomainen kompromissi:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF muuntaa jokaisen tietopalan numeeriseksi vektoriksi sen mukaan, kuinka tärkeä kukin sana on kyseisessä tietopalassa *suhteessa kaikkiin tietopaloihin*. Kyselyhetkellä kysymys vektoroidaan samalla tavalla ja sitä verrataan kosinisamankaltaisuuden avulla. Tämän voi toteuttaa SQLitea ja puhdasta JavaScriptiä/tai Pythonia käyttäen – ilman vektoritietokantaa tai upotusrajapintaa.

> **Suorituskyky:** Kiinteänkokoisten lohkojen TF-IDF-kosinisamankaltaisuushaku kestää yleensä **~1 ms**, verrattuna ~100–500 ms:iin silloin, kun upotusmalli koodaa jokaisen kyselyn. Yli 20 asiakirjaa voidaan lohkoa ja indeksoida alle sekunnissa.

### Edge/kompakti tila rajoitetuille laitteille

Kun suoritat sovellusta hyvin rajoitetuilla laitteilla (vanhemmilla kannettavilla tietokoneilla, tableteilla tai kenttälaitteilla), voit vähentää resurssien käyttöä säätämällä kolmea asetusta:

| Asetus | Vakiotila | Edge-/kompakti tila |
|---------|--------------|-------------------|
| **Järjestelmäkehote** | ~300 tokenia | ~80 tokenia |
| **Tulosteen tokenien enimmäismäärä** | 1024 | 512 |
| **Haetut tietopalat (top-k)** | 5 | 3 |

Kun haetaan vähemmän tietopaloja, mallilla on vähemmän kontekstia käsiteltävänä, mikä vähentää viivettä ja muistipainetta. Lyhyempi järjestelmäkehote vapauttaa enemmän konteksti-ikkunaa varsinaiselle vastaukselle. Tämä kompromissi kannattaa laitteissa, joissa jokainen konteksti-ikkunan token on tärkeä.

### Vain yksi malli muistissa

Yksi tärkeimmistä laitteella suoritettavan RAGin periaatteista on: **pidä muistissa vain yksi ladattu malli**. Jos käytät hakuun upotusmallia *ja* generointiin kielimallia, jaat rajalliset NPU- ja/RAM-resurssit kahden mallin kesken. Kevyet hakumenetelmät, kuten (avainsanojen päällekkäisyydet ja TF-IDF,) välttävät tämän kokonaan:

- Mikään upotusmalli ei kilpaile LLM:n kanssa muistista
- Nopeampi kylmäkäynnistys – ladattavana on vain yksi malli
- Ennakoitava muistinkäyttö – LLM saa käyttöönsä kaikki käytettävissä olevat resurssit
- Toimii myös tietokoneissa, joissa on vain 8 Gt RAM-muistia

### SQLite paikallisena vektorivarastona

Pienten ja keskisuurten asiakirjakokoelmien (eli sadoista muutamaan tuhanteen tietopalaan), **kohdalla SQLite on riittävän nopea** raakaan kosinisamankaltaisuushakuun eikä vaadi lainkaan infrastruktuuria:

- Yksi `.db` levyllä oleva tiedosto – ei palvelinprosessia eikä määrityksiä
- Sisältyy kaikkiin merkittäviin kielten suoritusaikaympäristöihin (Python `sqlite3`, Node.js `better-sqlite3`ja .NET `Microsoft.Data.Sqlite`)
- Tallentaa asiakirjojen tietopalat ja niiden TF-IDF-vektorit samaan tauluun
- Tässä mittakaavassa ei tarvita Pineconea, Qdrantia, Chromaa eikä FAISSia

### Suorituskyvyn yhteenveto

Näillä suunnitteluratkaisuilla RAG toimii responsiivisesti tavallisilla kuluttajalaitteilla:

| Mittari | Suorituskyky laitteella |
|--------|----------------------|
| **Haun viive** | ~1 ms (TF-IDF-haussa) – ~5 ms (avainsanojen päällekkäisyyksiin perustuvassa haussa) |
| **Indeksoinnin nopeus** | 20 asiakirjan lohkominen ja indeksointi kestää < 1 sekunnin |
| **Muistissa olevat mallit** | 1 (Vain LLM – ei upotusmallia) |
| **Tallennustilan lisätarve** | < Alle 1 Mt lohkoille ja vektoreille SQLite-tietokannassa |
| **Kylmäkäynnistys** | Yksi mallin lataus, ei upotusajoympäristön käynnistystä |
| **Laitteiston vähimmäisvaatimukset** | 8 Gt RAM-muistia, vain CPU (erillistä näytönohjainta ei tarvita) |

> **Milloin kannattaa päivittää?:** Jos käsittelet satoja pitkiä asiakirjoja, erityyppistä sisältöä (taulukoita, koodia ja tekstiä)tai tarvitset kyselyiden semanttista ymmärtämistä, harkitse upotusmallin lisäämistä ja siirtymistä vektorien samankaltaisuushakuun. Useimmissa laitteella suoritettavissa käyttötapauksissa, joissa asiakirjakokoelma on rajattu, TF-IDF ja SQLite tuottavat erinomaisia tuloksia vähäisellä resurssien käytöllä.

---

## Keskeiset käsitteet

| Käsite | Kuvaus |
|---------|-------------|
| **Haku** | Olennaisten asiakirjojen etsiminen tietämyskannasta käyttäjän kyselyn perusteella |
| **Täydentäminen** | Haettujen asiakirjojen lisääminen kehotteeseen kontekstiksi |
| **Generointi** | LLM tuottaa vastauksen, joka perustuu annettuun kontekstiin |
| **Lohkominen** | Suurten asiakirjojen jakaminen pienemmiksi, rajattuihin aiheisiin keskittyviksi osiksi |
| **Vastausten perustaminen** | Mallin rajaaminen käyttämään vain annettua kontekstia (vähentää hallusinaatioita) |
| **Top-k** | Haettavien relevantimpien tietopalojen määrä |

---

## RAG tuotantokäytössä ja tässä harjoituksessa

| Osa-alue | Tämä harjoitus | Laitteelle optimoitu | Pilvipalvelun tuotantokäyttö |
|--------|----------|--------------------|-----------------|
| **Tietämyskanta** | Muistissa oleva luettelo | Levyn tiedostot, SQLite | Tietokanta, hakuindeksi |
| **Haku** | Avainsanojen päällekkäisyys | TF-IDF + kosinisamankaltaisuus | Vektoriupotukset + samankaltaisuushaku |
| **Upotukset** | Ei tarvita | Ei tarvita – TF-IDF-vektorit | Upotusmalli (paikallinen tai pilvipalvelussa) |
| **Vektorivarasto** | Ei tarvita | SQLite (yksi `.db` tiedosto) | FAISS, Chroma, Azure AI Search jne. |
| **Lohkominen** | Manuaalinen | Kiinteän kokoinen liukuva ikkuna (~200 tokenia, 25 tokenin päällekkäisyys) | Semanttinen tai rekursiivinen lohkominen |
| **Muistissa olevat mallit** | 1 (LLM) | 1 (LLM) | 2+ (upotus + LLM) |
| **Noutoviive** | ~5 ms | ~1 ms | ~100–500 ms |
| **Skaala** | 5 asiakirjaa | Satoja asiakirjoja | Miljoonia asiakirjoja |

Tässä opittavat toimintamallit (hae, täydennä, generoi) ovat samat kaikissa mittakaavoissa. Hakumenetelmä kehittyy, mutta kokonaisarkkitehtuuri pysyy samana. Keskimmäinen sarake näyttää, mitä kevyillä menetelmillä voidaan saavuttaa suoraan laitteessa. Se on usein paikallisten sovellusten ihanteellinen kompromissi, jossa pilvipalveluiden skaalan sijaan saadaan yksityisyyttä, offline-toimivuutta ja nolla viivettä ulkoisiin palveluihin.

---

## Tärkeimmät huomiot

| Käsite | Mitä opit |
|---------|------------------|
| RAG-malli | Hae + täydennä + generoi: anna mallille oikea konteksti, niin se pystyy vastaamaan dataasi koskeviin kysymyksiin |
| Suoraan laitteessa | Kaikki toimii paikallisesti ilman pilvi-API-rajapintoja tai vektoritietokannan tilauksia |
| Maadoitusohjeet | Järjestelmäkehotteen rajoitteet ovat ratkaisevan tärkeitä hallusinaatioiden estämiseksi |
| Avainsanojen päällekkäisyys | Yksinkertainen mutta tehokas lähtökohta hakuun |
| TF-IDF + SQLite | Kevyt päivityspolku, joka pitää haun alle 1 ms:ssa ilman upotusmallia |
| Yksi malli muistissa | Vältä upotusmallin lataamista LLM:n rinnalle laitteissa, joiden resurssit ovat rajalliset |
| Palojen koko | Noin 200 tokenia ja päällekkäisyys tasapainottavat hakutarkkuuden ja konteksti-ikkunan tehokkaan käytön |
| Edge/tiivis tila | Käytä vähemmän paloja ja lyhyempiä kehotteita erittäin rajallisten resurssien laitteissa |
| Yleispätevä malli | Sama RAG-arkkitehtuuri toimii minkä tahansa tietolähteen kanssa: asiakirjojen, tietokantojen, API-rajapintojen tai wikien |

> **Haluatko nähdä kokonaisen suoraan laitteessa toimivan RAG-sovelluksen?** Tutustu tähän: [Gas Field Local RAG](https://github.com/leestott/local-rag), tuotantotasoiseen offline-RAG-agenttiin, joka on rakennettu Foundry Localilla ja Phi-3.5 Minillä ja joka havainnollistaa näitä optimointimalleja käytännön asiakirja-aineistolla.

---

## Seuraavat vaiheet

Jatka osaan [Osa 5: Tekoälyagenttien rakentaminen](part5-single-agents.md) ja opi rakentamaan älykkäitä agentteja, joilla on persoonat ja ohjeet ja jotka käyvät monivuorovaikutteisia keskusteluja Microsoft Agent Frameworkin avulla.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->