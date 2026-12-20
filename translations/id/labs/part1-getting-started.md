# Bagian 1: Memulai dengan Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Apa itu Foundry Local?

[Foundry Local](https://foundrylocal.ai) memungkinkan Anda menjalankan model AI **langsung di komputer Anda**, tanpa langganan Azure. Koneksi internet diperlukan untuk mengunduh model dan penyedia eksekusi untuk pertama kalinya; setelah penyiapan, inferensi berjalan secara lokal. Foundry Local:

- **Mengunduh dan menjalankan model secara lokal** dengan optimasi perangkat keras otomatis (GPU, CPU, atau NPU)
- **Menyediakan API yang kompatibel dengan OpenAI** agar Anda dapat menggunakan SDK dan alat yang sudah familier
- **Tidak memerlukan langganan Azure** atau pendaftaran—cukup instal dan mulai membuat

Anggap saja Anda memiliki AI pribadi yang berjalan sepenuhnya di komputer Anda.

## Tujuan Pembelajaran

Di akhir lab ini, Anda akan dapat:

- Menginstal CLI Foundry Local di sistem operasi Anda
- Memahami alias model dan cara kerjanya
- Mengunduh dan menjalankan model AI lokal pertama Anda
- Mengirim pesan obrolan ke model lokal dari baris perintah
- Memahami perbedaan antara model AI lokal dan model AI yang dihosting di cloud

---

## Prasyarat

### Persyaratan Sistem

| Persyaratan | Minimum | Disarankan |
|-------------|---------|-------------|
| **RAM** | Bervariasi menurut model | 8 GB atau lebih untuk contoh lokakarya |
| **Ruang disk** | Bervariasi menurut model dan penyedia eksekusi | 10 GB ruang kosong untuk unduhan lokakarya |
| **CPU / GPU / NPU** | Perangkat dan penyedia eksekusi yang didukung | Lihat [panduan perangkat keras](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) untuk perangkat Anda |
| **Sistem operasi** | Windows, macOS di Apple silicon, atau Linux yang didukung | Lihat [informasi platform](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Catatan:** Alias memilih varian yang tersedia untuk perangkat keras Anda. Penyedia CPU, GPU, dan NPU yang tersedia bergantung pada perangkat, driver, dan model Anda.

### Instal CLI Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Lihat [rilis Foundry Local](https://github.com/microsoft/Foundry-Local/releases) untuk mengetahui paket Linux yang tersedia dan persyaratan platform.

Verifikasi instalasi:
```bash
foundry --version
```

---

## Latihan Lab

### Latihan 1: Jelajahi Model yang Tersedia

Foundry Local menyertakan katalog model sumber terbuka yang telah dioptimalkan sebelumnya. Tampilkan daftarnya:

```bash
foundry model list
```

Katalog ini mencakup model obrolan seperti `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` dan `qwen3-0.6b`, serta model ucapan seperti `whisper-base` dan `whisper-large-v3-turbo`. Ketersediaan, ukuran unduhan, dan fitur yang didukung berbeda-beda menurut varian model. Gunakan `foundry model info <alias>` dan `foundry model list --variants` untuk memeriksa katalog terkini.

> **Apa itu alias model?** Alias seperti `phi-3.5-mini` adalah nama model singkat. Foundry Local memilih varian yang tersedia untuk perangkat keras Anda; tentukan ID varian jika Anda memerlukan perangkat tertentu.

### Latihan 2: Jalankan Model Pertama Anda

Unduh model dan mulai mengobrol dengannya secara interaktif:

```bash
foundry run phi-3.5-mini
```

Saat pertama kali menjalankannya, Foundry Local akan:
1. Mendeteksi perangkat keras Anda
2. Mengunduh varian model yang optimal (proses ini mungkin memerlukan beberapa menit)
3. Memuat model ke dalam memori
4. Memulai sesi obrolan interaktif

Coba ajukan beberapa pertanyaan:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Ketik `exit` atau tekan `Ctrl+C` untuk keluar.

### Latihan 3: Unduh Model Sebelumnya

Jika Anda ingin mengunduh model tanpa memulai obrolan:

```bash
foundry model download phi-3.5-mini
```

Periksa model yang sudah diunduh di komputer Anda:

```bash
foundry cache list
```

### Latihan 4: Pahami Arsitekturnya

SDK dapat menjalankan inferensi di aplikasi Anda, atau menyediakan **layanan HTTP lokal** opsional dengan REST API yang kompatibel dengan OpenAI. Untuk contoh berbasis layanan dalam lokakarya ini:

1. Mulai layanan lokal saat klien Anda memerlukan akses HTTP.
2. Temukan titik akhirnya alih-alih mengasumsikan nomor port. Gunakan `foundry server status` untuk layanan CLI, atau informasi titik akhir SDK untuk layanan yang dikelola SDK.
3. Gunakan pustaka klien yang kompatibel untuk mengirim permintaan ke titik akhir tersebut.

![Arsitektur Foundry Local](../../../translated_images/id/part1-architecture.f6887b84d23f9e1d.webp)

> **Penting:** Layanan lokal dapat menggunakan port dinamis atau port yang dikonfigurasi. Periksa titik akhir yang sedang digunakan sebelum mengirim permintaan; jangan menganggap port contoh sama dengan port di komputer Anda.

---

## Inti Penting

| Konsep | Yang Anda Pelajari |
|---------|------------------|
| AI di perangkat | Inferensi berjalan di perangkat Anda; unduhan awal model dan penyedia memerlukan akses internet |
| Alias model | Alias seperti `phi-3.5-mini` secara otomatis memilih varian terbaik untuk perangkat keras Anda |
| Port layanan | Periksa titik akhir layanan alih-alih mengasumsikan nomor port |
| CLI dan SDK | Gunakan CLI (`foundry run`) atau SDK; layanan HTTP SDK bersifat opsional |

---

## Langkah Berikutnya

Lanjutkan ke [Bagian 2: Pendalaman SDK Foundry Local](part2-foundry-local-sdk.md) untuk menguasai API SDK dalam mengelola model, layanan, dan cache secara terprogram.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->