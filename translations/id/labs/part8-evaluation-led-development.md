![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 8: Pengembangan Berbasis Evaluasi dengan Foundry Local

> **Tujuan:** Bangun kerangka evaluasi yang menguji dan menilai agen AI Anda secara sistematis, dengan menggunakan model lokal yang sama sebagai agen yang diuji sekaligus penilai, sehingga Anda dapat mengiterasi prompt dengan yakin sebelum merilisnya.

## Mengapa Pengembangan Berbasis Evaluasi?

Saat membangun agen AI, "tampaknya sudah cukup baik" tidaklah memadai. **pengembangan berbasis evaluasi** memperlakukan keluaran agen seperti kode: Anda menulis pengujian terlebih dahulu, mengukur kualitas, dan hanya merilisnya jika nilainya memenuhi ambang batas.

Dalam Zava Creative Writer (Bagian 7), **agen Editor** sudah berperan sebagai evaluator sederhana; agen ini memutuskan ACCEPT atau REVISE. Lab ini meresmikan pola tersebut menjadi kerangka evaluasi berulang yang dapat Anda terapkan pada agen atau pipeline apa pun.

| Masalah | Solusi |
|---------|----------|
| Perubahan prompt diam-diam menurunkan kualitas | **Kumpulan data acuan** mendeteksi regresi |
| Bias "berhasil pada satu contoh" | **Beberapa kasus pengujian** mengungkap kasus tepi |
| Penilaian kualitas yang subjektif | **Penilaian berbasis aturan + LLM sebagai penilai** memberikan angka |
| Tidak ada cara untuk membandingkan variasi prompt | **Evaluasi berdampingan** dengan skor agregat |

---

## Konsep Utama

### 1. Kumpulan Data Acuan

Sebuah **kumpulan data acuan** adalah kumpulan kasus pengujian terpilih dengan keluaran yang diharapkan dan sudah diketahui. Setiap kasus pengujian mencakup:

- **Masukan**: Prompt atau pertanyaan yang dikirimkan kepada agen
- **Keluaran yang diharapkan**: Isi yang seharusnya ada dalam respons yang benar atau berkualitas tinggi (kata kunci, struktur, fakta)
- **Kategori**: Pengelompokan untuk pelaporan (misalnya "akurasi faktual", "nada", "kelengkapan")

### 2. Pemeriksaan Berbasis Aturan

Pemeriksaan cepat dan deterministik yang tidak memerlukan LLM:

| Pemeriksaan | Yang Diuji |
|-------|--------------|
| **Batas panjang** | Respons tidak terlalu pendek (asal-asalan) atau terlalu panjang (bertele-tele) |
| **Kata kunci wajib** | Respons menyebutkan istilah atau entitas yang diharapkan |
| **Validasi format** | JSON dapat diuraikan, header Markdown tersedia |
| **Konten terlarang** | Tidak ada nama merek yang dihalusinasi, tidak ada penyebutan pesaing |

### 3. LLM sebagai Penilai

Gunakan **model lokal yang sama** untuk menilai keluarannya sendiri (atau keluaran dari variasi prompt yang berbeda). Penilai menerima:

- Pertanyaan asli
- Respons agen
- Kriteria penilaian

Lalu menghasilkan skor terstruktur. Ini meniru pola Editor dari Bagian 7, tetapi diterapkan secara sistematis pada seluruh rangkaian pengujian.

### 4. Siklus Iterasi Berbasis Evaluasi

![Siklus iterasi berbasis evaluasi](../../../images/eval-loop-flowchart.svg)

---

## Prasyarat

| Persyaratan | Detail |
|-------------|---------|
| **Foundry Local SDK** | Contoh menggunakan SDK secara langsung; instalasi Foundry Local CLI bersifat opsional. Contoh akan mengunduh model `phi-3.5-mini` jika belum tersimpan dalam cache, jadi pastikan akses internet tersedia dan ruang disk cukup pada penggunaan pertama. |
| **Platform yang didukung** | Windows 11, versi 24H2 (build 26100) atau yang lebih baru; SDK juga mendukung macOS dan Linux pada arsitektur yang didukung. Lihat [referensi Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) untuk detail platform. |
| **Runtime bahasa** | Gunakan runtime untuk jalur yang Anda pilih: **Python 3.11–3.14**, **Node.js 22 atau yang lebih baru**, atau **.NET 10 SDK**. |
| **Selesaikan** | [Bagian 5: Agen Tunggal](part5-single-agents.md) dan [Bagian 6: Alur Kerja Multi-Agen](part6-multi-agent-workflows.md) |

---

## Latihan Lab

### Latihan 1 - Jalankan Kerangka Evaluasi

Lokakarya ini mencakup contoh evaluasi lengkap yang menguji agen Foundry Local menggunakan kumpulan data acuan berisi pertanyaan terkait Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Penyiapan:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Jalankan:**
```bash
python foundry-local-eval.py
```

**Yang terjadi:**
1. Menghubungkan ke Foundry Local dan memuat model
2. Menentukan kumpulan data acuan yang terdiri dari 5 kasus pengujian (pertanyaan tentang produk Zava)
3. Menjalankan dua variasi prompt pada setiap kasus pengujian
4. Menilai setiap respons dengan **pemeriksaan berbasis aturan** (panjang, kata kunci, format)
5. Menilai setiap respons dengan **LLM sebagai penilai** (model yang sama menilai kualitas dengan skor 1–5)
6. Mencetak kartu skor yang membandingkan kedua variasi prompt

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Penyiapan:**
```bash
cd javascript
npm install
```

**Jalankan:**
```bash
node foundry-local-eval.mjs
```

**Pipeline evaluasi yang sama:** kumpulan data acuan, dua eksekusi prompt, penilaian berbasis aturan + LLM, kartu skor.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Penyiapan:**
```bash
cd csharp
dotnet restore
```

**Jalankan:**
```bash
dotnet run eval
```

**Pipeline evaluasi yang sama:** kumpulan data acuan, dua eksekusi prompt, penilaian berbasis aturan + LLM, kartu skor.

</details>

---

### Latihan 2 - Pahami Kumpulan Data Acuan

Periksa kasus pengujian yang ditentukan dalam contoh evaluasi. Setiap kasus pengujian memiliki:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Pertanyaan untuk dipertimbangkan:**
1. Mengapa nilai yang diharapkan berupa **kata kunci** alih-alih kalimat lengkap?
2. Berapa banyak kasus pengujian yang Anda perlukan untuk evaluasi yang andal?
3. Kategori apa yang akan Anda tambahkan untuk aplikasi Anda sendiri?

---

### Latihan 3 - Pahami Penilaian Berbasis Aturan vs. LLM sebagai Penilai

Kerangka evaluasi menggunakan **dua lapisan penilaian**:

#### Pemeriksaan Berbasis Aturan (cepat, deterministik)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM sebagai Penilai (bernuansa, kualitatif)

Model lokal yang sama berperan sebagai penilai dengan rubrik terstruktur:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Pertanyaan untuk dipertimbangkan:**
1. Kapan Anda lebih memercayai pemeriksaan berbasis aturan daripada LLM sebagai penilai?
2. Dapatkah model menilai keluarannya sendiri dengan andal? Apa saja keterbatasannya?
3. Bagaimana perbandingannya dengan pola agen Editor dari Bagian 7?

---

### Latihan 4 - Bandingkan Variasi Prompt

Contoh ini menjalankan **dua variasi prompt** pada kasus pengujian yang sama:

| Variasi | Gaya Prompt Sistem |
|---------|-------------------|
| **Dasar** | Umum: "Anda adalah asisten yang siap membantu" |
| **Terspesialisasi** | Terperinci: "Anda adalah pakar Zava DIY yang merekomendasikan produk tertentu dan memberikan panduan langkah demi langkah" |

Setelah dijalankan, Anda akan melihat kartu skor seperti berikut:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Angka-angka ini hanya ilustrasi, bukan hasil yang diharapkan. Jika penilai menghasilkan angka JSON dari 1 hingga 5 alih-alih objek yang diminta, contoh akan mencatat skornya tanpa alasan. Contoh juga menandai respons non-JSON yang berisi satu skor berlabel atau skor pada baris pertamanya. Respons tidak valid lainnya akan menghentikan evaluasi alih-alih mengarang skor. Satu proses yang selesai tidak menjamin proses berikutnya akan selesai atau menghasilkan skor yang sama. Skor bukan bukti akurasi faktual, jadi periksa respons dan bandingkan dengan referensi tepercaya.

**Latihan:**
1. Jalankan evaluasi dan catat skor untuk setiap variasi
2. Ubah prompt terspesialisasi agar lebih spesifik. Apakah skornya meningkat?
3. Tambahkan variasi prompt ketiga dan bandingkan ketiganya.
4. Coba ubah alias model (misalnya `phi-4-mini` dibandingkan dengan `phi-3.5-mini`) lalu bandingkan hasilnya.

---

### Latihan 5 - Terapkan Evaluasi pada Agen Anda Sendiri

Gunakan kerangka evaluasi sebagai templat untuk agen Anda sendiri:

1. **Tentukan kumpulan data acuan**: tulis 5 hingga 10 kasus pengujian beserta kata kunci yang diharapkan.
2. **Tulis prompt sistem**: instruksi agen yang ingin Anda uji.
3. **Jalankan evaluasi**: dapatkan skor dasar.
4. **Lakukan iterasi**: ubah prompt, jalankan ulang, lalu bandingkan.
5. **Tetapkan ambang batas**: misalnya "jangan rilis jika skor gabungan di bawah 0,75".

---

### Latihan 6 - Hubungan dengan Pola Editor Zava

Tinjau kembali agen Editor di Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Ini adalah **konsep yang sama** dengan LLM sebagai penilai di Bagian 8, tetapi disematkan dalam pipeline produksi, bukan dalam rangkaian pengujian luring. Kedua pola ini:

- Menggunakan keluaran JSON terstruktur dari model.
- Menerapkan kriteria kualitas yang ditentukan dalam prompt sistem.
- Menghasilkan keputusan/lulus atau gagal.

**Perbedaannya:** Editor berjalan di lingkungan produksi (pada setiap permintaan). Kerangka evaluasi berjalan selama pengembangan (sebelum Anda merilisnya).

---

## Hal-Hal Penting

| Konsep | Inti Pembelajaran |
|---------|----------|
| **Kumpulan data acuan** | Susun kasus pengujian sejak awal; kasus tersebut menjadi pengujian regresi untuk AI Anda |
| **Pemeriksaan berbasis aturan** | Cepat, deterministik, dan mendeteksi kegagalan yang jelas (panjang, kata kunci, format) |
| **LLM sebagai penilai** | Penilaian kualitas yang bernuansa menggunakan model lokal yang sama |
| **Perbandingan prompt** | Jalankan beberapa variasi pada rangkaian pengujian yang sama untuk memilih yang terbaik |
| **Keunggulan perangkat** | Semua evaluasi berjalan secara lokal: tanpa biaya API, tanpa batas laju, tanpa data yang keluar dari komputer Anda |
| **Evaluasi sebelum rilis** | Tetapkan ambang batas kualitas dan jadikan skor evaluasi sebagai syarat rilis |

---

## Langkah Berikutnya

- **Perluas**: Tambahkan lebih banyak kasus pengujian dan kategori ke kumpulan data acuan Anda.
- **Otomatiskan**: Integrasikan evaluasi ke pipeline CI/CD Anda.
- **Penilai tingkat lanjut**: Gunakan model yang lebih besar sebagai penilai saat menguji keluaran model yang lebih kecil.
- **Lacak dari waktu ke waktu**: Simpan hasil evaluasi untuk membandingkan versi prompt dan model.

---

## Lab Berikutnya

Lanjutkan ke [Bagian 9: Transkripsi Suara dengan Whisper](part9-whisper-voice-transcription.md) untuk mempelajari pengenalan ucapan menjadi teks di perangkat menggunakan Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->