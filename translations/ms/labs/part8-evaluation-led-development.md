![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 8: Pembangunan Berpandukan Penilaian dengan Foundry Local

> **Matlamat:** Bina rangka kerja penilaian yang menguji dan memberikan skor kepada ejen AI anda secara sistematik, dengan menggunakan model tempatan yang sama sebagai ejen yang diuji dan juga sebagai penilai, supaya anda boleh mengulangi proses penambahbaikan prom tanpa rasa ragu sebelum melancarkannya.

## Mengapa Pembangunan Berpandukan Penilaian?

Apabila membina ejen AI, "nampak macam betul" tidak memadai. **Pembangunan berpandukan penilaian** menganggap output ejen seperti kod: anda menulis ujian terlebih dahulu, mengukur kualiti, dan hanya melancarkannya apabila skor mencapai ambang.

Dalam Zava Creative Writer (Bahagian 7), **ejen Editor** sudah bertindak sebagai penilai ringan; ejen itu memutuskan TERIMA atau SEMAK SEMULA. Makmal ini memformalkan corak tersebut menjadi rangka kerja penilaian boleh ulang yang boleh anda gunakan pada mana-mana ejen atau saluran kerja.

| Masalah | Penyelesaian |
|---------|----------|
| Perubahan prom menjejaskan kualiti secara senyap | **Set data rujukan** mengesan kemerosotan |
| Bias "berkesan pada satu contoh" | **Pelbagai kes ujian** mendedahkan kes pinggir |
| Penilaian kualiti secara subjektif | **Pemarkahan berasaskan peraturan + LLM sebagai penilai** memberikan angka |
| Tiada cara untuk membandingkan varian prom | **Jalankan penilaian sebelah-menyebelah** dengan skor agregat |

---

## Konsep Utama

### 1. Set Data Rujukan

Set **data rujukan** ialah set kes ujian terpilih yang mempunyai output dijangka yang diketahui. Setiap kes ujian merangkumi:

- **Input**: Prom atau soalan untuk dihantar kepada ejen
- **Output dijangka**: Perkara yang patut terkandung dalam respons yang betul atau berkualiti tinggi (kata kunci, struktur, fakta)
- **Kategori**: Pengelompokan untuk pelaporan (cth. "ketepatan fakta", "nada", "kelengkapan")

### 2. Pemeriksaan Berasaskan Peraturan

Pemeriksaan pantas dan deterministik yang tidak memerlukan LLM:

| Pemeriksaan | Perkara yang Diuji |
|-------|--------------|
| **Had panjang** | Respons tidak terlalu pendek (malas) atau terlalu panjang (meleret) |
| **Kata kunci wajib** | Respons menyebut istilah atau entiti yang dijangka |
| **Pengesahan format** | JSON boleh dihuraikan, pengepala Markdown tersedia |
| **Kandungan terlarang** | Tiada nama jenama yang direka-reka, tiada sebutan pesaing |

### 3. LLM sebagai Penilai

Gunakan **model tempatan yang sama** untuk menilai outputnya sendiri (atau output daripada varian prom yang berbeza). Penilai menerima:

- Soalan asal
- Respons ejen
- Kriteria pemarkahan

Lalu mengembalikan skor berstruktur. Ini mencerminkan corak Editor daripada Bahagian 7 tetapi digunakan secara sistematik merentas set ujian.

### 4. Gelung Iterasi Berpandukan Penilaian

![Gelung iterasi berpandukan penilaian](../../../images/eval-loop-flowchart.svg)

---

## Prasyarat

| Keperluan | Butiran |
|-------------|---------|
| **Foundry Local SDK** | Sampel menggunakan SDK secara langsung; pemasangan Foundry Local CLI adalah pilihan. Sampel memuat turun `phi-3.5-mini` sekiranya belum dicache, jadi pastikan akses internet dan ruang cakera yang mencukupi tersedia untuk kali pertama dijalankan. |
| **Platform yang disokong** | Windows 11, versi 24H2 (binaan 26100) atau lebih baharu; SDK juga menyokong macOS dan Linux pada seni bina yang disokong. Lihat [rujukan Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) untuk butiran platform. |
| **Runtime bahasa** | Gunakan runtime untuk trek pilihan anda: **Python 3.11–3.14**, **Node.js 22 atau lebih baharu**, atau **.SDK NET 10**. |
| **Selesai** | [Bahagian 5: Ejen Tunggal](part5-single-agents.md) dan [Bahagian 6: Aliran Kerja Berbilang Ejen](part6-multi-agent-workflows.md) |

---

## Latihan Makmal

### Latihan 1 - Jalankan Rangka Kerja Penilaian

Bengkel ini merangkumi sampel penilaian lengkap yang menguji ejen Foundry Local menggunakan set data rujukan soalan berkaitan Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Persediaan:**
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

**Perkara yang berlaku:**
1. Menyambung kepada Foundry Local dan memuatkan model
2. Menentukan set data rujukan yang mengandungi 5 kes ujian (Soalan produk Zava)
3. Menjalankan dua varian prom pada setiap kes ujian
4. Memberikan skor kepada setiap respons dengan **pemeriksaan berasaskan peraturan** (panjang, kata kunci, format)
5. Memberikan skor kepada setiap respons dengan **LLM sebagai penilai** (model yang sama menilai kualiti pada skala 1–5)
6. Memaparkan kad skor yang membandingkan kedua-dua varian prom

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Persediaan:**
```bash
cd javascript
npm install
```

**Jalankan:**
```bash
node foundry-local-eval.mjs
```

**Saluran kerja penilaian yang sama:** set data rujukan, dua pelaksanaan prom, pemarkahan berasaskan peraturan + LLM, kad skor.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Persediaan:**
```bash
cd csharp
dotnet restore
```

**Jalankan:**
```bash
dotnet run eval
```

**Saluran kerja penilaian yang sama:** set data rujukan, dua pelaksanaan prom, pemarkahan berasaskan peraturan + LLM, kad skor.

</details>

---

### Latihan 2 - Fahami Set Data Rujukan

Teliti kes ujian yang ditakrifkan dalam sampel penilaian. Setiap kes ujian mempunyai:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Soalan untuk dipertimbangkan:**
1. Mengapakah nilai yang dijangka berupa **kata kunci** dan bukannya ayat penuh?
2. Berapa banyak kes ujian yang diperlukan untuk penilaian yang boleh dipercayai?
3. Apakah kategori yang akan anda tambah untuk aplikasi anda sendiri?

---

### Latihan 3 - Fahami Pemarkahan Berasaskan Peraturan berbanding LLM sebagai Penilai

Rangka kerja penilaian menggunakan **dua lapisan pemarkahan**:

#### Pemeriksaan Berasaskan Peraturan (pantas, deterministik)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM sebagai Penilai (bernuansa, kualitatif)

Model tempatan yang sama bertindak sebagai penilai dengan rubrik berstruktur:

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

**Soalan untuk dipertimbangkan:**
1. Bilakah anda lebih mempercayai pemeriksaan berasaskan peraturan berbanding LLM sebagai penilai?
2. Bolehkah model menilai outputnya sendiri dengan andal? Apakah batasannya?
3. Bagaimanakah hal ini berbanding corak ejen Editor daripada Bahagian 7?

---

### Latihan 4 - Bandingkan Varian Prom

Sampel ini menjalankan **dua varian prom** pada kes ujian yang sama:

| Varian | Gaya Prom Sistem |
|---------|-------------------|
| **Asas** | Umum: "Anda ialah pembantu yang berguna" |
| **Khusus** | Terperinci: "Anda pakar Zava DIY yang mengesyorkan produk tertentu dan memberikan panduan langkah demi langkah" |

Selepas menjalankan penilaian, anda akan melihat kad skor seperti ini:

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

Angka ini hanyalah ilustrasi, bukan hasil yang dijangkakan. Jika penilai mengembalikan nombor JSON daripada 1 hingga 5 dan bukannya objek yang diminta, sampel merekodkan skor tanpa alasan. Sampel juga menandakan respons bukan JSON yang mengandungi satu skor berlabel atau skor pada baris pertamanya. Respons tidak sah yang lain akan menghentikan penilaian dan bukannya mereka-reka skor. Penilaian yang selesai tidak menjamin bahawa penilaian seterusnya akan selesai atau menghasilkan skor yang sama. Skor bukan bukti ketepatan fakta, jadi periksa respons dan bandingkannya dengan rujukan yang dipercayai.

**Latihan:**
1. Jalankan penilaian dan catat skor bagi setiap varian
2. Ubah suai prom khusus supaya lebih terperinci. Adakah skor meningkat?
3. Tambah varian prom ketiga dan bandingkan ketiga-tiganya.
4. Cuba tukar alias model (cth. `phi-4-mini` berbanding `phi-3.5-mini`) dan bandingkan hasilnya.

---

### Latihan 5 - Gunakan Penilaian pada Ejen Anda Sendiri

Gunakan rangka kerja penilaian sebagai templat untuk ejen anda sendiri:

1. **Tentukan set data rujukan anda**: tulis 5 hingga 10 kes ujian dengan kata kunci yang dijangka.
2. **Tulis prom sistem anda**: arahan ejen yang ingin anda uji.
3. **Jalankan penilaian**: dapatkan skor asas.
4. **Ulangi**: ubah suai prom, jalankan semula dan bandingkan.
5. **Tetapkan ambang**: cth. "jangan lancarkan jika skor gabungan di bawah 0.75".

---

### Latihan 6 - Hubungan dengan Corak Editor Zava

Lihat semula ejen Editor dalam Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Ini ialah **konsep yang sama** seperti LLM sebagai penilai dalam Bahagian 8, tetapi disematkan dalam saluran kerja pengeluaran dan bukannya dalam set ujian luar talian. Kedua-dua corak ini:

- Menggunakan output JSON berstruktur daripada model.
- Menggunakan kriteria kualiti yang ditakrifkan dalam prom sistem.
- Membuat keputusan/lulus/gagal.

**Perbezaannya:** Editor dijalankan dalam pengeluaran (pada setiap permintaan). Rangka kerja penilaian dijalankan semasa pembangunan (sebelum anda melancarkannya).

---

## Inti Penting

| Konsep | Inti Penting |
|---------|----------|
| **Set data rujukan** | Pilih kes ujian lebih awal; kes ini ialah ujian regresi untuk AI anda |
| **Pemeriksaan berasaskan peraturan** | Pantas, deterministik dan mengesan kegagalan yang jelas (panjang, kata kunci, format) |
| **LLM sebagai penilai** | Pemarkahan kualiti bernuansa menggunakan model tempatan yang sama |
| **Perbandingan prom** | Jalankan pelbagai varian pada set ujian yang sama untuk memilih yang terbaik |
| **Kelebihan pada peranti** | Semua penilaian dijalankan secara setempat: tiada kos API, tiada had kadar, tiada data meninggalkan mesin anda |
| **Nilai sebelum lancar** | Tetapkan ambang kualiti dan jadikan skor penilaian sebagai syarat pelancaran |

---

## Langkah Seterusnya

- **Tingkatkan skala**: Tambah lebih banyak kes ujian dan kategori pada set data rujukan anda.
- **Automatikkan**: Sepadukan penilaian ke dalam saluran kerja CI/CD anda.
- **Penilai lanjutan**: Gunakan model yang lebih besar sebagai penilai semasa menguji output model yang lebih kecil.
- **Jejak dari semasa ke semasa**: Simpan hasil penilaian untuk dibandingkan merentas versi prom dan model.

---

## Makmal Seterusnya

Teruskan ke [Bahagian 9: Transkripsi Suara dengan Whisper](part9-whisper-voice-transcription.md) untuk meneroka pertuturan ke teks pada peranti menggunakan Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->