![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 4: Membangun Aplikasi RAG dengan Foundry Local

## Gambaran Umum

Model Bahasa Besar memang canggih, tetapi hanya mengetahui hal-hal yang ada dalam data pelatihannya. **Retrieval-Augmented Generation (RAG)** mengatasi hal ini dengan memberikan konteks yang relevan kepada model saat kueri diajukan—diambil dari dokumen, basis data, atau basis pengetahuan Anda sendiri.

Dalam lab ini, Anda akan membangun pipeline RAG lengkap yang berjalan **sepenuhnya di perangkat Anda** menggunakan Foundry Local. Tanpa layanan cloud, tanpa basis data vektor, tanpa API embedding—hanya pengambilan lokal dan model lokal.

## Tujuan Pembelajaran

Di akhir lab ini, Anda akan mampu:

- Menjelaskan apa itu RAG dan mengapa RAG penting bagi aplikasi AI
- Membangun basis pengetahuan lokal dari dokumen teks
- Menerapkan fungsi pengambilan sederhana untuk menemukan konteks yang relevan
- Menyusun prompt sistem yang mendasarkan model pada fakta yang diambil
- Menjalankan pipeline Ambil → Perkaya → Hasilkan secara penuh di perangkat
- Memahami kompromi antara pengambilan kata kunci sederhana dan pencarian vektor

---

## Prasyarat

- Selesaikan [Bagian 3: Menggunakan Foundry Local SDK dengan OpenAI](part3-sdk-and-apis.md)
- CLI Foundry Local telah terpasang dan `phi-3.5-mini` model telah diunduh

---

## Konsep: Apa itu RAG?

Tanpa RAG, LLM hanya dapat menjawab berdasarkan data pelatihannya—yang mungkin sudah usang, tidak lengkap, atau tidak memuat informasi pribadi Anda:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Dengan RAG, Anda **mengambil** dokumen yang relevan terlebih dahulu, lalu **memperkaya** prompt dengan konteks tersebut sebelum **menghasilkan** respons:

![Pipeline RAG](../../../translated_images/id/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Inti pentingnya: **model tidak perlu "mengetahui" jawabannya; model hanya perlu membaca dokumen yang tepat.**

---

## Latihan Lab

### Latihan 1: Memahami Basis Pengetahuan

Buka contoh RAG untuk bahasa pemrograman Anda dan periksa basis pengetahuannya:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Basis pengetahuan adalah daftar sederhana yang berisi kamus dengan kolom `title` dan `content` :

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

Setiap entri mewakili "potongan" pengetahuan—informasi terfokus tentang satu topik.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Basis pengetahuan menggunakan struktur yang sama berupa larik objek:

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

Basis pengetahuan menggunakan daftar tuple bernama:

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

> **Dalam aplikasi nyata**, basis pengetahuan akan bersumber dari file di disk, basis data, indeks pencarian, atau API. Untuk lab ini, kita menggunakan daftar dalam memori agar tetap sederhana.

---

### Latihan 2: Memahami Fungsi Pengambilan

Langkah pengambilan menemukan potongan yang paling relevan dengan pertanyaan pengguna. Contoh ini menggunakan **tumpang tindih kata kunci** —menghitung jumlah kata dalam kueri yang juga muncul di setiap potongan:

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

**Cara kerjanya:**
1. Pisahkan kueri menjadi kata-kata satu per satu
2. Untuk setiap potongan pengetahuan, hitung jumlah kata kueri yang muncul di dalam potongan tersebut
3. Urutkan berdasarkan skor tumpang tindih (dari yang tertinggi)
4. Kembalikan k potongan paling relevan

> **Kompromi:** Tumpang tindih kata kunci sederhana tetapi terbatas; metode ini tidak memahami sinonim atau makna. Sistem RAG produksi biasanya menggunakan **vektor embedding** dan **basis data vektor** untuk pencarian semantik. Namun, tumpang tindih kata kunci merupakan titik awal yang bagus dan tidak memerlukan dependensi tambahan.

---

### Latihan 3: Memahami Prompt yang Diperkaya

Konteks yang diambil disisipkan ke dalam **prompt sistem** sebelum dikirim ke model:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Keputusan desain utama:
- **"HANYA informasi yang diberikan"** —mencegah model mengarang fakta yang tidak ada dalam konteks
- **"Jika konteks tidak memuat informasi yang cukup, katakan demikian"** —mendorong jawaban jujur seperti "Saya tidak tahu"
- Konteks ditempatkan di pesan sistem sehingga memengaruhi semua respons

---

### Latihan 4: Menjalankan Pipeline RAG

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

Anda akan melihat tiga hal tercetak:
1. **Pertanyaan** yang diajukan
2. **Konteks yang diambil** —potongan yang dipilih dari basis pengetahuan
3. **Jawaban** —dihasilkan oleh model hanya dengan menggunakan konteks tersebut

Contoh keluaran:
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

Perhatikan bahwa jawaban model **berlandaskan** pada konteks yang diambil—jawaban hanya menyebutkan fakta dari dokumen basis pengetahuan.

---

### Latihan 5: Bereksperimen dan Mengembangkan

Coba perubahan berikut untuk memperdalam pemahaman Anda:

1. **Ubah pertanyaan** —tanyakan sesuatu yang ADA dalam basis pengetahuan, lalu sesuatu yang TIDAK ADA:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Apakah model dengan benar mengatakan "Saya tidak tahu" ketika jawabannya tidak ada dalam konteks?

2. **Tambahkan potongan pengetahuan baru** —tambahkan entri baru ke `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Sekarang ajukan kembali pertanyaan tentang harga.

3. **Ubah `top_k`** —ambil lebih banyak atau lebih sedikit potongan:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Bagaimana jumlah konteks memengaruhi kualitas jawaban?

4. **Hapus instruksi untuk mendasarkan jawaban** —ubah prompt sistem menjadi "Anda adalah asisten yang membantu." saja dan lihat apakah model mulai mengarang fakta.

---

## Pembahasan Mendalam: Mengoptimalkan RAG untuk Performa di Perangkat

Menjalankan RAG di perangkat menimbulkan batasan yang tidak dihadapi di cloud: RAM terbatas, tanpa GPU khusus (CPU/eksekusi NPU), serta jendela konteks model yang kecil. Keputusan desain di bawah ini secara langsung mengatasi batasan tersebut dan didasarkan pada pola dari aplikasi RAG lokal bergaya produksi yang dibangun dengan Foundry Local.

### Strategi Pemotongan: Jendela Geser Berukuran Tetap

Pemotongan—cara Anda membagi dokumen menjadi beberapa bagian—merupakan salah satu keputusan paling berdampak dalam sistem RAG. Untuk skenario di perangkat, **jendela geser berukuran tetap dengan tumpang tindih** merupakan titik awal yang disarankan:

| Parameter | Nilai yang Disarankan | Alasan |
|-----------|------------------|-----|
| **Ukuran potongan** | ~200 token | Menjaga konteks yang diambil tetap ringkas, sehingga menyisakan ruang di jendela konteks Phi-3.5 Mini untuk prompt sistem, riwayat percakapan, dan keluaran yang dihasilkan |
| **Tumpang tindih** | ~25 token (12.5%) | Mencegah hilangnya informasi pada batas potongan—penting untuk prosedur dan instruksi langkah demi langkah |
| **Tokenisasi** | Pemisahan berdasarkan spasi | Tanpa dependensi, tidak memerlukan pustaka tokenizer. Seluruh anggaran komputasi tetap tersedia untuk LLM |

Tumpang tindih berfungsi seperti jendela geser: setiap potongan baru dimulai 25 token sebelum akhir potongan sebelumnya, sehingga kalimat yang melintasi batas potongan muncul di kedua potongan.

> **Mengapa bukan strategi lain?**
> - **Pemisahan berbasis kalimat** menghasilkan ukuran potongan yang tidak dapat diprediksi; beberapa prosedur keselamatan terdiri dari satu kalimat panjang yang tidak dapat dipisahkan dengan baik
> - **Pemisahan yang memperhatikan bagian** (pada `##` judul) menghasilkan ukuran potongan yang sangat beragam—ada yang terlalu kecil, ada pula yang terlalu besar untuk jendela konteks model
> - **Pemotongan semantik** (deteksi topik berbasis embedding) memberikan kualitas pengambilan terbaik, tetapi memerlukan model kedua di memori selain Phi-3.5 Mini—berisiko pada perangkat keras dengan memori bersama 8–16 GB

### Meningkatkan Pengambilan: Vektor TF-IDF

Pendekatan tumpang tindih kata kunci di lab ini berfungsi, tetapi jika Anda menginginkan pengambilan yang lebih baik tanpa menambahkan model embedding, **TF-IDF (Term Frequency-Inverse Document Frequency)** merupakan jalan tengah yang sangat baik:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF mengubah setiap potongan menjadi vektor numerik berdasarkan tingkat pentingnya setiap kata dalam potongan tersebut *dibandingkan dengan semua potongan*. Saat kueri diajukan, pertanyaan diubah menjadi vektor dengan cara yang sama lalu dibandingkan menggunakan kemiripan kosinus. Anda dapat menerapkannya dengan SQLite dan JavaScript murni/Python—tanpa basis data vektor dan tanpa API embedding.

> **Performa:** Kemiripan kosinus TF-IDF pada potongan berukuran tetap biasanya mencapai **~pengambilan dalam 1 md**, dibandingkan dengan ~100–500 md ketika model embedding mengodekan setiap kueri. Lebih dari 20 dokumen dapat dipotong dan diindeks dalam waktu kurang dari satu detik.

### Edge/Mode Ringkas untuk Perangkat dengan Sumber Daya Terbatas

Saat dijalankan pada perangkat keras yang sangat terbatas (laptop lama, tablet, perangkat lapangan), Anda dapat mengurangi penggunaan sumber daya dengan mengecilkan tiga parameter:

| Pengaturan | Mode Standar | Edge/Mode Ringkas |
|---------|--------------|-------------------|
| **Prompt sistem** | ~300 token | ~80 token |
| **Token keluaran maks.** | 1024 | 512 |
| **Potongan yang diambil (k teratas)** | 5 | 3 |

Lebih sedikit potongan yang diambil berarti lebih sedikit konteks yang harus diproses model, sehingga mengurangi latensi dan tekanan pada memori. Prompt sistem yang lebih pendek menyediakan lebih banyak ruang di jendela konteks untuk jawaban itu sendiri. Kompromi ini sepadan pada perangkat yang setiap token dalam jendela konteksnya sangat berarti.

### Satu Model di Memori

Salah satu prinsip terpenting untuk RAG di perangkat: **muat hanya satu model**. Jika Anda menggunakan model embedding untuk pengambilan *dan* model bahasa untuk pembuatan, Anda membagi sumber daya NPU/RAM yang terbatas di antara dua model. Pengambilan ringan (tumpang tindih kata kunci, TF-IDF) sepenuhnya menghindari hal ini:

- Tidak ada model embedding yang bersaing dengan LLM dalam penggunaan memori
- Waktu mulai dingin lebih cepat—hanya satu model yang perlu dimuat
- Penggunaan memori yang dapat diprediksi—LLM mendapatkan semua sumber daya yang tersedia
- Berfungsi pada mesin dengan RAM hanya 8 GB

### SQLite sebagai Penyimpanan Vektor Lokal

Untuk koleksi dokumen kecil hingga menengah (ratusan hingga beberapa ribu potongan), **SQLite cukup cepat** untuk pencarian kemiripan kosinus brute-force dan tidak memerlukan infrastruktur tambahan:

- Satu `.db` file di disk—tanpa proses server, tanpa konfigurasi
- Tersedia bersama runtime bahasa pemrograman utama (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Menyimpan potongan dokumen beserta vektor TF-IDF-nya dalam satu tabel
- Tidak perlu Pinecone, Qdrant, Chroma, atau FAISS pada skala ini

### Ringkasan Performa

Pilihan desain ini menghasilkan RAG yang responsif pada perangkat keras konsumen:

| Metrik | Performa di Perangkat |
|--------|----------------------|
| **Latensi pengambilan** | ~1 md (TF-IDF) hingga ~5 md (tumpang tindih kata kunci) |
| **Kecepatan pemasukan data** | 20 dokumen dipotong dan diindeks dalam < 1 detik |
| **Model di memori** | 1 (Hanya LLM—tanpa model embedding) |
| **Overhead penyimpanan** | < 1 MB untuk potongan + vektor di SQLite |
| **Waktu mulai dingin** | Memuat satu model, tanpa waktu mulai runtime embedding |
| **Spesifikasi perangkat keras minimum** | RAM 8 GB, hanya CPU (tidak memerlukan GPU) |

> **Kapan perlu meningkatkan:** Jika Anda menangani ratusan dokumen panjang, jenis konten campuran (tabel, kode, prosa), atau memerlukan pemahaman semantik atas kueri, pertimbangkan untuk menambahkan model embedding dan beralih ke pencarian kemiripan vektor. Untuk sebagian besar kasus penggunaan di perangkat dengan kumpulan dokumen yang terfokus, TF-IDF + SQLite memberikan hasil yang sangat baik dengan penggunaan sumber daya minimal.

---

## Konsep Utama

| Konsep | Deskripsi |
|---------|-------------|
| **Pengambilan** | Menemukan dokumen yang relevan dari basis pengetahuan berdasarkan kueri pengguna |
| **Pengayaan** | Menyisipkan dokumen yang diambil ke dalam prompt sebagai konteks |
| **Pembuatan** | LLM menghasilkan jawaban yang berlandaskan konteks yang diberikan |
| **Pemotongan** | Memecah dokumen besar menjadi bagian-bagian yang lebih kecil dan terfokus |
| **Pendasaran** | Membatasi model agar hanya menggunakan konteks yang diberikan (mengurangi halusinasi) |
| **k teratas** | Jumlah potongan paling relevan yang diambil |

---

## RAG dalam Produksi vs. Lab Ini

| Aspek | Lab Ini | Dioptimalkan untuk Perangkat | Produksi Cloud |
|--------|----------|--------------------|-----------------|
| **Basis pengetahuan** | Daftar dalam memori | File di disk, SQLite | Basis data, indeks pencarian |
| **Pengambilan** | Tumpang tindih kata kunci | TF-IDF + kemiripan kosinus | Embedding vektor + pencarian kemiripan |
| **Embedding** | Tidak diperlukan | Tidak ada—vektor TF-IDF | Model embedding (lokal atau cloud) |
| **Penyimpanan vektor** | Tidak diperlukan | SQLite (satu `.db` file) | FAISS, Chroma, Azure AI Search, dll. |
| **Pemotongan** | Manual | Jendela geser berukuran tetap (~200 token, tumpang tindih 25 token) | Pemotongan semantik atau rekursif |
| **Model di memori** | 1 (LLM) | 1 (LLM) | 2+ (embedding + LLM) |
| **Latensi pengambilan** | ~5 md | ~1 md | ~100–500 md |
| **Skala** | 5 dokumen | Ratusan dokumen | Jutaan dokumen |

Pola yang Anda pelajari di sini (mengambil, memperkaya, menghasilkan) sama pada skala apa pun. Metode pengambilan dapat ditingkatkan, tetapi arsitektur keseluruhan tetap sama. Kolom tengah menunjukkan hal yang dapat dicapai di perangkat dengan teknik ringan, yang sering kali menjadi pilihan ideal untuk aplikasi lokal karena Anda menukar skala cloud dengan privasi, kemampuan bekerja offline, dan tanpa latensi ke layanan eksternal.

---

## Hal-Hal Penting

| Konsep | Hal yang Dipelajari |
|---------|------------------|
| Pola RAG | Ambil + Perkaya + Hasilkan: berikan konteks yang tepat kepada model agar dapat menjawab pertanyaan tentang data Anda |
| Di perangkat | Semuanya berjalan secara lokal tanpa API cloud atau langganan basis data vektor |
| Instruksi grounding | Batasan pada system prompt sangat penting untuk mencegah halusinasi |
| Tumpang tindih kata kunci | Titik awal yang sederhana tetapi efektif untuk pengambilan |
| TF-IDF + SQLite | Jalur peningkatan ringan yang menjaga pengambilan di bawah 1 md tanpa model embedding |
| Satu model dalam memori | Hindari memuat model embedding bersama LLM pada perangkat dengan sumber daya terbatas |
| Ukuran chunk | Sekitar 200 token dengan tumpang tindih menyeimbangkan ketepatan pengambilan dan efisiensi jendela konteks |
| Perangkat edge/mode ringkas | Gunakan lebih sedikit chunk dan prompt yang lebih pendek untuk perangkat yang sangat terbatas |
| Pola universal | Arsitektur RAG yang sama berfungsi untuk sumber data apa pun: dokumen, basis data, API, atau wiki |

> **Ingin melihat aplikasi RAG lengkap yang berjalan di perangkat?** Lihat [Gas Field Local RAG](https://github.com/leestott/local-rag), agen RAG offline bergaya produksi yang dibuat dengan Foundry Local dan Phi-3.5 Mini, yang mendemonstrasikan pola pengoptimalan ini dengan kumpulan dokumen dunia nyata.

---

## Langkah Berikutnya

Lanjutkan ke [Bagian 5: Membangun Agen AI](part5-single-agents.md) untuk mempelajari cara membangun agen cerdas dengan persona, instruksi, dan percakapan multi-giliran menggunakan Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->