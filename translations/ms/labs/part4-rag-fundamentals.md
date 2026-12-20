![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 4: Membina Aplikasi RAG dengan Foundry Local

## Gambaran keseluruhan

Model Bahasa Besar berkuasa, tetapi model ini hanya mengetahui perkara yang terdapat dalam data latihannya. **Penjanaan Diperkukuh dengan Carian (RAG)** menyelesaikan masalah ini dengan memberikan konteks yang relevan kepada model pada masa pertanyaan — diambil daripada dokumen, pangkalan data atau pangkalan pengetahuan anda sendiri.

Dalam makmal ini, anda akan membina saluran paip RAG lengkap yang berjalan **sepenuhnya pada peranti anda** menggunakan Foundry Local. Tiada perkhidmatan awan, pangkalan data vektor atau API pembenaman — hanya pencarian setempat dan model setempat.

## Objektif Pembelajaran

Pada akhir makmal ini, anda akan dapat:

- Menerangkan maksud RAG dan sebab kepentingannya untuk aplikasi AI
- Membina pangkalan pengetahuan setempat daripada dokumen teks
- Melaksanakan fungsi pencarian ringkas untuk mencari konteks yang relevan
- Menggubah gesaan sistem yang membumikan model pada fakta yang diperoleh
- Menjalankan saluran paip Dapatkan → Tambah → Jana sepenuhnya pada peranti
- Memahami kompromi antara pencarian kata kunci ringkas dengan carian vektor

---

## Prasyarat

- Lengkapkan [Bahagian 3: Menggunakan Foundry Local SDK dengan OpenAI](part3-sdk-and-apis.md)
- Foundry Local CLI dipasang dan `phi-3.5-mini` model dimuat turun

---

## Konsep: Apakah itu RAG?

Tanpa RAG, LLM hanya boleh menjawab berdasarkan data latihannya — yang mungkin lapuk, tidak lengkap atau tidak mengandungi maklumat peribadi anda:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Dengan RAG, anda **mendapatkan** dokumen yang relevan dahulu, kemudian **menambah** konteks tersebut pada gesaan sebelum **menjana** jawapan:

![Saluran Paip RAG](../../../translated_images/ms/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Kesimpulan utama: **model tidak perlu "mengetahui" jawapannya; model hanya perlu membaca dokumen yang betul.**

---

## Latihan Makmal

### Latihan 1: Memahami Pangkalan Pengetahuan

Buka contoh RAG untuk bahasa anda dan periksa pangkalan pengetahuan:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Pangkalan pengetahuan ialah senarai kamus ringkas dengan medan `title` dan `content` :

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

Setiap entri mewakili satu "segmen" pengetahuan — maklumat tertumpu tentang satu topik.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Pangkalan pengetahuan menggunakan struktur yang sama seperti tatasusunan objek:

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

Pangkalan pengetahuan menggunakan senarai tuple bernama:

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

> **Dalam aplikasi sebenar**, pangkalan pengetahuan akan diperoleh daripada fail pada cakera, pangkalan data, indeks carian atau API. Untuk makmal ini, kami menggunakan senarai dalam memori supaya lebih mudah.

---

### Latihan 2: Memahami Fungsi Pencarian

Langkah pencarian mencari segmen yang paling relevan untuk soalan pengguna. Contoh ini menggunakan **pertindihan kata kunci** — mengira bilangan perkataan dalam pertanyaan yang turut muncul dalam setiap segmen:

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

**Cara ia berfungsi:**
1. Pisahkan pertanyaan kepada perkataan individu
2. Bagi setiap segmen pengetahuan, kira bilangan perkataan pertanyaan yang muncul dalam segmen tersebut
3. Isih mengikut skor pertindihan (tertinggi dahulu)
4. Kembalikan segmen paling relevan yang teratas

> **Kompromi:** Pertindihan kata kunci ringkas tetapi terhad; kaedah ini tidak memahami sinonim atau makna. Sistem RAG produksi biasanya menggunakan **vektor pembenaman** dan **pangkalan data vektor** untuk carian semantik. Walau bagaimanapun, pertindihan kata kunci ialah titik permulaan yang baik dan tidak memerlukan kebergantungan tambahan.

---

### Latihan 3: Memahami Gesaan Diperkaya

Konteks yang diperoleh dimasukkan ke dalam **gesaan sistem** sebelum dihantar kepada model:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Keputusan reka bentuk utama:
- **"HANYA maklumat yang diberikan"** - menghalang model daripada mereka-reka fakta yang tiada dalam konteks
- **"Jika konteks tidak mengandungi maklumat yang mencukupi, nyatakan demikian"** - menggalakkan jawapan jujur seperti "Saya tidak tahu"
- Konteks diletakkan dalam mesej sistem supaya membentuk semua jawapan

---

### Latihan 4: Menjalankan Saluran Paip RAG

Jalankan contoh lengkap:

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

Anda sepatutnya melihat tiga perkara dicetak:
1. **Soalan** yang ditanya
2. **Konteks yang diperoleh** - segmen yang dipilih daripada pangkalan pengetahuan
3. **Jawapan** - dijana oleh model dengan menggunakan konteks itu sahaja

Contoh output:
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

Perhatikan bahawa jawapan model **berpaksikan** pada konteks yang diperoleh — jawapan itu hanya menyebut fakta daripada dokumen pangkalan pengetahuan.

---

### Latihan 5: Bereksperimen dan Mengembangkan

Cuba pengubahsuaian ini untuk memperdalam pemahaman anda:

1. **Tukar soalan** - tanya sesuatu yang ADA dalam pangkalan pengetahuan berbanding sesuatu yang TIADA:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Adakah model menyatakan "Saya tidak tahu" dengan betul apabila jawapannya tiada dalam konteks?

2. **Tambah segmen pengetahuan baharu** - tambah entri baharu pada `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Kemudian tanya soalan harga sekali lagi.

3. **Ubah `top_k`** - dapatkan lebih banyak atau lebih sedikit segmen:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Bagaimanakah jumlah konteks mempengaruhi kualiti jawapan?

4. **Buang arahan pembumian** - ubah gesaan sistem kepada "Anda ialah pembantu yang membantu." sahaja dan lihat sama ada model mula mereka-reka fakta.

---

## Kupasan Mendalam: Mengoptimumkan RAG untuk Prestasi Pada Peranti

Menjalankan RAG pada peranti membawa kekangan yang tidak anda hadapi di awan: RAM terhad, tiada GPU khusus (CPU/pelaksanaan NPU), dan tetingkap konteks model yang kecil. Keputusan reka bentuk di bawah menangani kekangan ini secara langsung dan berdasarkan corak daripada aplikasi RAG setempat gaya produksi yang dibina dengan Foundry Local.

### Strategi Pembahagian Segmen: Tetingkap Gelongsor Saiz Tetap

Pembahagian segmen — cara anda memecahkan dokumen kepada bahagian — ialah antara keputusan yang paling memberi kesan dalam mana-mana sistem RAG. Untuk senario pada peranti, **tetingkap gelongsor saiz tetap dengan pertindihan** ialah titik permulaan yang disyorkan:

| Parameter | Nilai Disyorkan | Sebab |
|-----------|------------------|-----|
| **Saiz segmen** | ~200 token | Mengekalkan konteks yang diperoleh supaya ringkas, sekali gus menyediakan ruang dalam tetingkap konteks Phi-3.5 Mini untuk gesaan sistem, sejarah perbualan dan output yang dijana |
| **Pertindihan** | ~25 token (12.5%) | Mengelakkan kehilangan maklumat pada sempadan segmen — penting untuk prosedur dan arahan langkah demi langkah |
| **Pengesanan token** | Pemisahan ruang putih | Tiada kebergantungan, tidak memerlukan pustaka tokenizer. Seluruh belanjawan pengiraan kekal untuk LLM |

Pertindihan berfungsi seperti tetingkap gelongsor: setiap segmen baharu bermula 25 token sebelum penghujung segmen sebelumnya, jadi ayat yang merentasi sempadan segmen muncul dalam kedua-dua segmen.

> **Mengapa bukan strategi lain?**
> - **Pemisahan berasaskan ayat** menghasilkan saiz segmen yang tidak menentu; sesetengah prosedur keselamatan terdiri daripada satu ayat panjang yang tidak dapat dipisahkan dengan baik
> - **Pemisahan yang mengambil kira bahagian** (pada `##` tajuk) menghasilkan saiz segmen yang sangat berbeza — sesetengahnya terlalu kecil, yang lain pula terlalu besar untuk tetingkap konteks model
> - **Pembahagian semantik** (pengesanan topik berasaskan pembenaman) memberikan kualiti pencarian terbaik, tetapi memerlukan model kedua dalam memori bersama Phi-3.5 Mini — berisiko pada perkakasan dengan memori kongsi 8-16 GB

### Meningkatkan Pencarian: Vektor TF-IDF

Pendekatan pertindihan kata kunci dalam makmal ini berfungsi, tetapi jika anda mahukan pencarian yang lebih baik tanpa menambah model pembenaman, **TF-IDF (Kekerapan Istilah-Kekerapan Dokumen Songsang)** ialah pilihan pertengahan yang sangat baik:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF menukarkan setiap segmen kepada vektor berangka berdasarkan kepentingan setiap perkataan dalam segmen tersebut *berbanding semua segmen*. Pada masa pertanyaan, soalan itu divektorkan dengan cara yang sama dan dibandingkan menggunakan keserupaan kosinus. Anda boleh melaksanakannya dengan SQLite dan JavaScript tulen/Python — tanpa pangkalan data vektor atau API pembenaman.

> **Prestasi:** Keserupaan kosinus TF-IDF pada segmen saiz tetap biasanya mencapai **~pencarian 1ms**, berbanding dengan ~100-500ms apabila model pembenaman mengekod setiap pertanyaan. Kesemua 20+ dokumen boleh dibahagikan kepada segmen dan diindeks dalam masa kurang daripada satu saat.

### Edge/Mod Ringkas untuk Peranti Berkekangan

Apabila berjalan pada perkakasan yang sangat terkekang (komputer riba lama, tablet, peranti lapangan), anda boleh mengurangkan penggunaan sumber dengan mengecilkan tiga tetapan:

| Tetapan | Mod Standard | Mod Ringkas/Edge |
|---------|--------------|-------------------|
| **Gesaan sistem** | ~300 token | ~80 token |
| **Token output maksimum** | 1024 | 512 |
| **Segmen yang diperoleh (top-k)** | 5 | 3 |

Kurang segmen yang diperoleh bermakna kurang konteks untuk diproses oleh model, sekali gus mengurangkan kependaman dan tekanan memori. Gesaan sistem yang lebih pendek menyediakan lebih banyak ruang dalam tetingkap konteks untuk jawapan sebenar. Kompromi ini berbaloi pada peranti yang setiap token dalam tetingkap konteks amat bernilai.

### Satu Model dalam Memori

Salah satu prinsip paling penting untuk RAG pada peranti: **pastikan hanya satu model dimuatkan**. Jika anda menggunakan model pembenaman untuk pencarian *dan* model bahasa untuk penjanaan, anda membahagikan sumber NPU/RAM yang terhad antara dua model. Pencarian ringan (pertindihan kata kunci, TF-IDF) mengelakkan perkara ini sepenuhnya:

- Tiada model pembenaman bersaing dengan LLM untuk mendapatkan memori
- Permulaan sejuk lebih pantas — hanya satu model untuk dimuatkan
- Penggunaan memori yang boleh dijangka — LLM mendapat semua sumber yang tersedia
- Berfungsi pada mesin dengan RAM serendah 8 GB

### SQLite sebagai Storan Vektor Setempat

Untuk koleksi dokumen kecil hingga sederhana (ratusan hingga beberapa ribu segmen), **SQLite cukup pantas** untuk carian keserupaan kosinus secara brute-force dan tidak memerlukan infrastruktur:

- Satu `.db` fail pada cakera — tiada proses pelayan atau konfigurasi
- Disertakan dengan setiap persekitaran masa jalan bahasa utama (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Menyimpan segmen dokumen bersama vektor TF-IDF dalam satu jadual
- Tidak perlu menggunakan Pinecone, Qdrant, Chroma atau FAISS pada skala ini

### Ringkasan Prestasi

Pilihan reka bentuk ini bergabung untuk memberikan RAG yang responsif pada perkakasan pengguna:

| Metrik | Prestasi Pada Peranti |
|--------|----------------------|
| **Kependaman pencarian** | ~1ms (TF-IDF) hingga ~5ms (pertindihan kata kunci) |
| **Kelajuan pemuatan** | 20 dokumen dibahagikan kepada segmen dan diindeks dalam < 1 saat |
| **Model dalam memori** | 1 (LLM sahaja — tiada model pembenaman) |
| **Overhed storan** | < 1 MB untuk segmen + vektor dalam SQLite |
| **Permulaan sejuk** | Pemuatan satu model, tiada permulaan masa jalan pembenaman |
| **Keperluan perkakasan minimum** | RAM 8 GB, CPU sahaja (tiada GPU diperlukan) |

> **Bila perlu menaik taraf:** Jika anda mengembangkan skala kepada ratusan dokumen panjang, jenis kandungan bercampur (jadual, kod, prosa), atau memerlukan pemahaman semantik pertanyaan, pertimbangkan untuk menambah model pembenaman dan beralih kepada carian keserupaan vektor. Bagi kebanyakan kes penggunaan pada peranti dengan set dokumen yang tertumpu, TF-IDF + SQLite memberikan hasil yang sangat baik dengan penggunaan sumber minimum.

---

## Konsep Utama

| Konsep | Penerangan |
|---------|-------------|
| **Pencarian** | Mencari dokumen relevan daripada pangkalan pengetahuan berdasarkan pertanyaan pengguna |
| **Penambahan** | Memasukkan dokumen yang diperoleh ke dalam gesaan sebagai konteks |
| **Penjanaan** | LLM menghasilkan jawapan yang berpaksikan konteks yang diberikan |
| **Pembahagian segmen** | Memecahkan dokumen besar kepada bahagian kecil yang tertumpu |
| **Pembumian** | Mengehadkan model supaya hanya menggunakan konteks yang diberikan (mengurangkan halusinasi) |
| **Top-k** | Bilangan segmen paling relevan untuk diperoleh |

---

## RAG dalam Produksi berbanding Makmal Ini

| Aspek | Makmal Ini | Dioptimumkan untuk Peranti | Produksi Awan |
|--------|----------|--------------------|-----------------|
| **Pangkalan pengetahuan** | Senarai dalam memori | Fail pada cakera, SQLite | Pangkalan data, indeks carian |
| **Pencarian** | Pertindihan kata kunci | TF-IDF + keserupaan kosinus | Pembenaman vektor + carian keserupaan |
| **Pembenaman** | Tidak diperlukan | Tiada — vektor TF-IDF | Model pembenaman (setempat atau awan) |
| **Storan vektor** | Tidak diperlukan | SQLite (satu `.db` fail) | FAISS, Chroma, Azure AI Search dan sebagainya |
| **Pembahagian segmen** | Manual | Tetingkap gelongsor saiz tetap (~200 token, pertindihan 25 token) | Pembahagian semantik atau rekursif |
| **Model dalam memori** | 1 (LLM) | 1 (LLM) | 2+ (pembenaman + LLM) |
| **Kependaman pemerolehan** | ~5ms | ~1ms | ~100-500ms |
| **Skala** | 5 dokumen | Ratusan dokumen | Jutaan dokumen |

Corak yang anda pelajari di sini (peroleh, tambah konteks, jana) adalah sama pada sebarang skala. Kaedah pemerolehan bertambah baik, tetapi seni bina keseluruhan kekal sama. Lajur tengah menunjukkan perkara yang boleh dicapai pada peranti dengan teknik ringan, yang selalunya menjadi pilihan terbaik untuk aplikasi setempat apabila anda mengutamakan privasi, keupayaan luar talian dan sifar kependaman kepada perkhidmatan luaran berbanding skala awan.

---

## Pengajaran Utama

| Konsep | Perkara yang Dipelajari |
|---------|------------------|
| Corak RAG | Peroleh + Tambah konteks + Jana: berikan model konteks yang betul dan model itu boleh menjawab soalan tentang data anda |
| Pada peranti | Semuanya berjalan secara setempat tanpa API awan atau langganan pangkalan data vektor |
| Arahan pembumian | Kekangan gesaan sistem amat penting untuk mengelakkan halusinasi |
| Pertindihan kata kunci | Permulaan yang mudah tetapi berkesan untuk pemerolehan |
| TF-IDF + SQLite | Laluan naik taraf ringan yang mengekalkan pemerolehan di bawah 1ms tanpa model pembenaman |
| Satu model dalam memori | Elakkan memuatkan model pembenaman bersama LLM pada perkakasan yang mempunyai kekangan |
| Saiz cebisan | Kira-kira 200 token dengan pertindihan mengimbangi ketepatan pemerolehan dan kecekapan tetingkap konteks |
| Edge/mod kompak | Gunakan cebisan yang lebih sedikit dan gesaan yang lebih pendek untuk peranti yang mempunyai kekangan ketat |
| Corak universal | Seni bina RAG yang sama berfungsi untuk sebarang sumber data: dokumen, pangkalan data, API atau wiki |

> **Ingin melihat aplikasi RAG pada peranti yang lengkap?** Lihat [Gas Field Local RAG](https://github.com/leestott/local-rag), ejen RAG luar talian bertaraf pengeluaran yang dibina menggunakan Foundry Local dan Phi-3.5 Mini, yang menunjukkan corak pengoptimuman ini dengan set dokumen dunia sebenar.

---

## Langkah Seterusnya

Teruskan ke [Bahagian 5: Membina Ejen AI](part5-single-agents.md) untuk mengetahui cara membina ejen pintar dengan persona, arahan dan perbualan berbilang giliran menggunakan Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->