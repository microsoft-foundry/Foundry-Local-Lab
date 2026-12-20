# Bahagian 1: Bermula dengan Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Apakah Foundry Local?

[Foundry Local](https://foundrylocal.ai) membolehkan anda menjalankan model AI **terus pada komputer anda**, tanpa langganan Azure. Sambungan internet diperlukan untuk muat turun awal model dan pembekal pelaksanaan; inferens berjalan secara setempat selepas persediaan. Ia:

- **Memuat turun dan menjalankan model secara setempat** dengan pengoptimuman perkakasan automatik (GPU, CPU atau NPU)
- **Menyediakan API yang serasi dengan OpenAI** supaya anda boleh menggunakan SDK dan alat yang biasa
- **Tidak memerlukan langganan Azure** atau pendaftaran — hanya pasang dan mula membina

Anggaplah ia sebagai AI peribadi anda sendiri yang berjalan sepenuhnya pada mesin anda.

## Objektif Pembelajaran

Pada akhir makmal ini, anda akan dapat:

- Pasang CLI Foundry Local pada sistem pengendalian anda
- Fahami maksud alias model dan cara ia berfungsi
- Muat turun dan jalankan model AI setempat pertama anda
- Hantar mesej sembang kepada model setempat daripada baris perintah
- Fahami perbezaan antara model AI setempat dengan model AI yang dihoskan di awan

---

## Prasyarat

### Keperluan Sistem

| Keperluan | Minimum | Disyorkan |
|-------------|---------|-------------|
| **RAM** | Berbeza mengikut model | 8 GB atau lebih untuk contoh bengkel |
| **Ruang cakera** | Berbeza mengikut model dan pembekal pelaksanaan | 10 GB ruang kosong untuk muat turun bengkel |
| **CPU / GPU / NPU** | Peranti dan pembekal pelaksanaan yang disokong | Semak [panduan perkakasan](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) untuk peranti anda |
| **OS** | Windows, macOS pada Apple silicon atau Linux yang disokong | Lihat [maklumat platform](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Nota:** Alias memilih varian yang tersedia untuk perkakasan anda. Pembekal CPU, GPU dan NPU yang tersedia bergantung pada peranti, pemacu dan model anda.

### Pasang CLI Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Lihat [keluaran Foundry Local](https://github.com/microsoft/Foundry-Local/releases) untuk pakej Linux yang tersedia dan keperluan platform.

Sahkan pemasangan:
```bash
foundry --version
```

---

## Latihan Makmal

### Latihan 1: Terokai Model yang Tersedia

Foundry Local merangkumi katalog model sumber terbuka yang telah dioptimumkan. Senaraikannya:

```bash
foundry model list
```

Katalog ini merangkumi model sembang seperti `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` dan `qwen3-0.6b`, serta model pertuturan seperti `whisper-base` dan `whisper-large-v3-turbo`. Ketersediaan, saiz muat turun dan ciri yang disokong berbeza mengikut varian model. Gunakan `foundry model info <alias>` dan `foundry model list --variants` untuk memeriksa katalog semasa.

> **Apakah alias model?** Alias seperti `phi-3.5-mini` ialah nama model yang ringkas. Foundry Local memilih varian yang tersedia untuk perkakasan anda; nyatakan ID varian jika anda memerlukan peranti tertentu.

### Latihan 2: Jalankan Model Pertama Anda

Muat turun model dan mula berbual dengannya secara interaktif:

```bash
foundry run phi-3.5-mini
```

Kali pertama anda menjalankan ini, Foundry Local akan:
1. Mengesan perkakasan anda
2. Memuat turun varian model yang optimum (proses ini mungkin mengambil masa beberapa minit)
3. Memuatkan model ke dalam memori
4. Memulakan sesi sembang interaktif

Cuba ajukan beberapa soalan kepadanya:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Taip `exit` atau tekan `Ctrl+C` untuk keluar.

### Latihan 3: Muat Turun Model Terlebih Dahulu

Jika anda mahu memuat turun model tanpa memulakan sembang:

```bash
foundry model download phi-3.5-mini
```

Semak model yang telah dimuat turun pada mesin anda:

```bash
foundry cache list
```

### Latihan 4: Fahami Seni Bina

SDK boleh menjalankan inferens dalam aplikasi anda, atau mendedahkan pilihan **perkhidmatan HTTP setempat** dengan API REST yang serasi dengan OpenAI. Untuk contoh berasaskan perkhidmatan dalam bengkel ini:

1. Mulakan perkhidmatan setempat apabila klien anda memerlukan akses HTTP.
2. Kenal pasti titik hujungnya dan bukannya mengandaikan port. Gunakan `foundry server status` untuk perkhidmatan CLI atau maklumat titik hujung SDK bagi perkhidmatan yang diuruskan SDK.
3. Gunakan pustaka klien yang serasi untuk menghantar permintaan ke titik hujung itu.

![Seni Bina Foundry Local](../../../translated_images/ms/part1-architecture.f6887b84d23f9e1d.webp)

> **Penting:** Perkhidmatan setempat boleh menggunakan port dinamik atau port yang dikonfigurasikan. Semak titik hujung semasanya sebelum menghantar permintaan; jangan anggap port contoh sepadan dengan mesin anda.

---

## Rumusan Utama

| Konsep | Perkara yang Dipelajari |
|---------|------------------|
| AI pada peranti | Inferens berjalan pada peranti anda; muat turun awal model dan pembekal memerlukan akses internet |
| Alias model | Alias seperti `phi-3.5-mini` secara automatik memilih varian terbaik untuk perkakasan anda |
| Port perkhidmatan | Semak titik hujung perkhidmatan dan bukannya mengandaikan port |
| CLI dan SDK | Gunakan CLI (`foundry run`) atau SDK; perkhidmatan HTTP SDK adalah pilihan |

---

## Langkah Seterusnya

Teruskan ke [Bahagian 2: Kupasan Mendalam SDK Foundry Local](part2-foundry-local-sdk.md) untuk menguasai API SDK bagi mengurus model, perkhidmatan dan caching secara programatik.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->