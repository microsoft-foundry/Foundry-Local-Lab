![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 3&#58; Menggunakan SDK Foundry Local dengan OpenAI

> **Tujuan:** Hubungkan ke model lokal dan amati respons streaming&#46;

## Gambaran Umum

Di Bagian 2, Anda mempelajari cara SDK Foundry Local menyiapkan model&#46; Dalam lab ini, Anda akan mengajukan pertanyaan melalui sesi native atau klien yang kompatibel dengan OpenAI&#46;

SDK mengelola **bidang kontrol**: untuk mencari, mengunduh, dan memuat model&#46; Untuk **bidang data**, klien OpenAI dapat mengirim permintaan chat ke layanan web lokal opsional, sedangkan sesi native berjalan dalam proses aplikasi&#46; Pilih Python, JavaScript, atau C#.

![Arsitektur SDK](../../../translated_images/id/part3-sdk-architecture.9925e51f20a277e5.webp)

## Tujuan Pembelajaran

Di akhir lab ini, Anda akan dapat&#58;

- Menyiapkan model dengan SDK Foundry Local&#46;
- Menjelaskan layanan web opsional dan URL lokalnya&#46;
- Mengirim permintaan penyelesaian chat menggunakan sesi native atau klien SDK OpenAI&#46;
- Menjelaskan perbedaan streaming dengan menerima respons lengkap&#46;
- Membandingkan chat native dalam proses dengan HTTP yang kompatibel dengan OpenAI&#46;

---

## Prasyarat

Selesaikan [Bagian 1](part1-getting-started.md) dan [Bagian 2](part2-foundry-local-sdk.md)&#46; Instal Python 3&#46;11–3&#46;14, Node&#46;js 22 atau yang lebih baru, atau SDK &#46;NET 10 untuk jalur yang Anda pilih&#46; Rentang versi Python juga mencakup dependensi Agent Framework dalam persyaratan lokakarya&#46;

Proyek C# menargetkan &#46;NET 10&#46; Lihat [siklus hidup &#46;NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Anda memerlukan akses internet untuk mengunduh paket dan model saat pertama kali&#46; Ketersediaan model dan dukungan perangkat keras bervariasi; gunakan `foundry model list` untuk melihat alias yang tersedia untuk perangkat Anda&#46;

---

## Latihan Lab

### Latihan 1&#58; Siapkan Lingkungan Anda

Gunakan manifes dependensi yang disertakan bersama sampel pilihan Anda&#46; Dengan demikian, API yang terpasang dan sampel tetap selaras, alih&#45;alih mencampur generasi SDK&#46;

<details>
<summary><b>🐍 Python</b></summary>

Dari direktori root repositori, buat dan aktifkan lingkungan virtual&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS atau Linux&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Paket Foundry saat ini adalah `foundry-local-sdk`, yang diimpor sebagai `foundry_local_sdk`; `openai` menyediakan klien&#46; Impor lama `foundry_local` dan bootstrap `FoundryLocalManager(alias)` adalah API lama&#46; Lihat [panduan migrasi](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Proyek ini memasang `foundry-local-sdk` dan `openai`&#46; Isinya `package.json` menentukan versi SDK&#58; periksa sebelum menggunakan contoh dari rilis lain&#46;

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

&#35; Proyek ini menggunakan paket NuGet Foundry Local dan OpenAI&#46; Untuk proyek baru, gunakan [konfigurasi proyek SDK saat ini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) beserta panduan penyedia eksekusi khusus platformnya&#46; File proyek lama yang merujuk ke paket `0.9.x` WinML sudah usang; jangan gabungkan pengaturannya dengan petunjuk SDK saat ini tanpa melakukan migrasi&#46;

</details>

### Latihan 2&#58; Jalankan Penyelesaian Chat Streaming

Buka sampel lengkap untuk jalur Anda dan ikuti langkah&#45;langkah berikut sebelum menjalankannya&#58;

1. **Inisialisasi pengelola** dan dapatkan model berdasarkan alias dari katalognya&#46;
2. **Unduh dan muat model** agar siap untuk inferensi&#46;
3. **Pilih jalur permintaan:** Python dan C# &#35; menggunakan layanan web lokal dan klien OpenAI&#46; JavaScript membuat `ChatSession`, sehingga layanan web tidak dijalankan&#46;
4. **Kirim penyelesaian chat** menggunakan model yang telah dimuat&#46; Cetak setiap potongan teks saat tiba, lalu bersihkan sumber daya&#46;

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Baca [`foundry-local.py`](../../../python/foundry-local.py), lalu jalankan dari direktori `python` &#58;

```bash
python foundry-local.py
```

Cari `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, dan `model.download()` / `model.load()`&#46; Setelah `manager.start_web_service()`, sampel menyusun URL dasar OpenAI dari `manager.urls[0]`&#46; Kunci API hanyalah placeholder untuk endpoint lokal ini&#46;

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Baca [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), lalu jalankan dari direktori `javascript` &#58;

```bash
node foundry-local.mjs
```

Nilai yang dikembalikan oleh `FoundryLocalManager.create()`&#46; Sampel mendapatkan dan memuat model melalui `manager.catalog`, lalu membuat `ChatSession` dan `Request`&#46; Perulangan `for await` mencetak item teks dari `processStreamingRequest()`&#46; Sesi, model, dan pengelola dibersihkan di `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Baca [`BasicChat.cs`](../../../csharp/BasicChat.cs)&#46; Router repositori menjalankan sampel ini dari direktori `csharp` &#58;

```bash
dotnet run chat
```

Ikuti `CreateAsync`, pencarian katalog, pengunduhan dan pemuatan, lalu pemanggilan OpenAI `ChatClient` &#46; Untuk contoh lain yang terbaru, lihat [sampel server web resmi C# &#35;](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Anda akan melihat respons terhadap pertanyaan tentang rasio emas&#46; Susunan kata persisnya dapat berbeda&#46; Saat pertama kali dijalankan, pengunduhan model atau penyedia eksekusi dapat memerlukan waktu; jika alias tidak tersedia, pilih model chat lain dari katalog&#46;

> **Pemecahan Masalah:** Jika klien OpenAI tidak dapat terhubung, pastikan layanan web sudah dimulai sebelum URL&#45;nya dibaca dan klien menggunakan URL tersebut dengan `/v1`&#46; Jangan mengganti port dengan tebakan&#46; Untuk penyiapan dan pendaftaran penyedia terbaru, bandingkan dengan [contoh integrasi resmi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Di Windows, jika output Python yang dialihkan memunculkan `UnicodeEncodeError`, atur `$env:PYTHONIOENCODING = "utf-8"` di PowerShell sebelum menjalankan sampel&#46; Respons model mungkin berisi karakter di luar enkode bawaan terminal&#46;

### Latihan 3&#58; Bereksperimen dengan Prompt

Setelah sampel berjalan, ubah satu hal setiap kali dan bandingkan hasilnya&#58;

1. Ubah pertanyaan pengguna&#46; Informasi apa yang dibutuhkan model untuk menjawabnya?
2. Tambahkan pesan sistem untuk menjelaskan peran asisten, lalu gunakan pertanyaan pengguna yang sama&#46;
3. Coba penyelesaian non&#45;streaming&#58; klien mengembalikan jawaban lengkap, bukan mencetak potongan saat tiba&#46; Ikuti [panduan integrasi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) untuk bahasa dan SDK yang terpasang&#46;
4. Ubah alias ke model chat lain yang tersedia&#46; Bandingkan waktu respons dan kualitas, bukan hanya ukuran unduhan&#46;

Alias adalah nama singkat yang digunakan untuk mencari model di katalog; `model.id` mengidentifikasi varian yang dipilih&#46; Klien HTTP menggunakan ID tersebut dalam permintaannya, sedangkan sesi native JavaScript dibuat dari objek model&#46;

### Latihan 4&#58; Coba Chat Native

Contoh Python dan C# &#35; di atas menggunakan endpoint HTTP lokal&#46; Contoh JavaScript menggunakan chat native, yang berjalan dalam proses aplikasi dan tidak memerlukan endpoint tersebut untuk dijalankan&#46; Ini berguna jika aplikasi Anda tidak memerlukan klien HTTP eksternal&#46;

API berbeda&#45;beda menurut generasi SDK&#46; Paket JavaScript 2&#46;5&#46;0 mendukung `ChatSession`; penggunaan langsung versi lamanya `ChatClient` sudah tidak digunakan lagi&#46; Panduan [chat native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) menunjukkan sesi native&#46; Gunakan contoh lengkap dan versi dependensi yang sesuai dengan API pilihan Anda&#46;

---

## Inti Pembelajaran

| Konsep | Hal yang Dipelajari |
|---------|------------------|
| Bidang kontrol | Foundry Local menyiapkan dan mengelola model&#46; |
| Bidang data | Klien inferensi mengirim prompt dan menerima jawaban&#46; |
| Endpoint dinamis | Baca URL layanan setelah layanan dimulai dan gunakan URL itu dengan `/v1`. |
| Streaming | Respons tiba dalam bentuk potongan, bukan satu pesan lengkap&#46; |
| Kompatibilitas | Foundry Local mendukung antarmuka yang kompatibel dengan OpenAI; fitur dan model tertentu dapat berbeda&#46; |
| Chat native | Inferensi dalam proses aplikasi merupakan alternatif untuk klien HTTP lokal&#46; |

## Sumber Daya

- [Referensi SDK terbaru](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Panduan migrasi SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrasi inferensi yang kompatibel dengan OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Penyelesaian chat native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Langkah Berikutnya

Lanjutkan ke [Bagian 4&#58; Membangun Aplikasi RAG](part4-rag-fundamentals.md) untuk mempelajari cara mendasarkan jawaban model lokal pada dokumen Anda sendiri&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->