![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 3: Menggunakan SDK Foundry Local dengan OpenAI

> **Matlamat:** Sambungkan kepada model tempatan dan perhatikan respons penstriman.

## Gambaran Keseluruhan

Dalam Bahagian 2, anda mengetahui cara SDK Foundry Local menyediakan model. Dalam makmal ini, anda akan mengemukakan soalan kepadanya melalui sesi natif atau klien yang serasi dengan OpenAI.

SDK menguruskan **satah kawalan**: mencari, memuat turun dan memuatkan model. Untuk **satah data**, klien OpenAI boleh menghantar permintaan sembang kepada perkhidmatan web tempatan pilihan, manakala sesi natif berjalan dalam proses. Pilih Python, JavaScript atau C#.

![Seni Bina SDK](../../../translated_images/ms/part3-sdk-architecture.9925e51f20a277e5.webp)

## Objektif Pembelajaran

Pada akhir makmal ini, anda akan dapat:

- Menyediakan model dengan SDK Foundry Local.
- Menerangkan perkhidmatan web pilihan dan URL tempatannya.
- Menghantar permintaan pelengkapan sembang menggunakan sesi natif atau klien SDK OpenAI.
- Menerangkan perbezaan penstriman daripada penerimaan respons lengkap.
- Membandingkan sembang natif dalam proses dengan HTTP yang serasi dengan OpenAI.

---

## Prasyarat

Selesaikan [Bahagian 1](part1-getting-started.md) dan [Bahagian 2](part2-foundry-local-sdk.md). Pasang Python 3.11–3.14, Node.js 22 atau lebih baharu, atau SDK .NET 10 untuk laluan yang anda pilih. Julat Python turut merangkumi kebergantungan Agent Framework dalam keperluan bengkel.

Projek C# menyasarkan .NET 10. Lihat [kitar hayat .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Anda memerlukan akses internet untuk muat turun pakej dan model yang pertama. Ketersediaan model dan sokongan perkakasan berbeza-beza; gunakan `foundry model list` untuk melihat alias yang tersedia untuk peranti anda.

---

## Latihan Makmal

### Latihan 1: Sediakan Persekitaran Anda

Gunakan manifes kebergantungan yang disertakan bersama sampel pilihan anda. Ini memastikan API yang dipasang dan sampel sepadan, bukannya mencampurkan generasi SDK.

<details>
<summary><b>🐍 Python</b></summary>

Dari akar repositori, cipta dan aktifkan persekitaran maya:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS atau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Pakej Foundry semasa ialah `foundry-local-sdk`, yang diimport sebagai `foundry_local_sdk`; `openai` menyediakan klien. Import lama `foundry_local` dan bootstrap `FoundryLocalManager(alias)` ialah API legasi. Lihat [panduan migrasi](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projek ini memasang `foundry-local-sdk` dan `openai`. Fail `package.json` menentukan versi SDK: semaknya sebelum menggunakan contoh daripada keluaran lain.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projek ini menggunakan pakej NuGet Foundry Local dan OpenAI. Untuk projek baharu, gunakan [konfigurasi projek SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) serta panduan penyedia pelaksanaan khusus platformnya. Fail projek lama yang merujuk kepada pakej `0.9.x` WinML ialah legasi; jangan gabungkan tetapannya dengan arahan SDK semasa tanpa melakukan migrasi.

</details>

### Latihan 2: Jalankan Pelengkapan Sembang Penstriman

Buka sampel lengkap untuk laluan anda dan ikuti langkah-langkah ini sebelum menjalankannya:

1. **Mulakan pengurus** dan dapatkan model melalui alias daripada katalognya.
2. **Muat turun dan muatkan model** supaya model sedia untuk inferens.
3. **Pilih laluan permintaan:** Python dan C# menggunakan perkhidmatan web tempatan dan klien OpenAI. JavaScript mencipta `ChatSession`natif, jadi perkhidmatan web tidak dimulakan.
4. **Hantar pelengkapan sembang** menggunakan model yang dimuatkan. Paparkan setiap cebisan teks apabila diterima, kemudian lakukan pembersihan.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Baca [`foundry-local.py`](../../../python/foundry-local.py), kemudian jalankannya dari direktori `python` :

```bash
python foundry-local.py
```

Cari `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, dan `model.download()` / `model.load()`. Selepas `manager.start_web_service()`, sampel membina URL asas OpenAI daripada `manager.urls[0]`. Kunci API ialah pemegang tempat untuk titik akhir tempatan ini.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Baca [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), kemudian jalankannya dari direktori `javascript` :

```bash
node foundry-local.mjs
```

Pengurus ialah nilai pulangan daripada `FoundryLocalManager.create()`. Sampel mendapatkan dan memuatkan model melalui `manager.catalog`, kemudian mencipta `ChatSession` dan `Request`. Gelung `for await` mencetak item teks daripada `processStreamingRequest()`. Sesi, model dan pengurus dibersihkan dalam `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Baca [`BasicChat.cs`](../../../csharp/BasicChat.cs). Penghala repositori menjalankan sampel ini dari direktori `csharp` :

```bash
dotnet run chat
```

Ikuti `CreateAsync`, carian katalog, muat turun dan pemuatan, kemudian panggilan OpenAI `ChatClient` . Untuk contoh semasa yang lain, lihat [C rasmi# sampel pelayan web](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Anda sepatutnya melihat respons kepada soalan tentang nisbah keemasan. Ayat tepatnya mungkin berbeza. Pada kali pertama dijalankan, muat turun model atau penyedia pelaksanaan mungkin mengambil masa; jika alias tidak tersedia, pilih model sembang lain daripada katalog.

> **Penyelesaian Masalah:** Jika klien OpenAI tidak dapat bersambung, pastikan perkhidmatan web telah dimulakan sebelum URLnya dibaca dan klien menggunakan URL itu dengan `/v1`. Jangan gantikan dengan port yang diteka. Untuk persediaan semasa dan pendaftaran penyedia, bandingkan dengan [contoh integrasi rasmi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Pada Windows, jika output Python yang diubah hala menimbulkan `UnicodeEncodeError`, tetapkan `$env:PYTHONIOENCODING = "utf-8"` dalam PowerShell sebelum menjalankan sampel. Respons model mungkin mengandungi aksara di luar pengekodan lalai terminal.

### Latihan 3: Bereksperimen dengan Prom

Setelah sampel anda berjalan, ubah satu perkara pada satu masa dan bandingkan hasilnya:

1. Ubah soalan pengguna. Apakah maklumat yang diperlukan oleh model untuk menjawabnya?
2. Tambah mesej sistem untuk menerangkan peranan pembantu, kemudian kekalkan soalan pengguna yang sama.
3. Cuba pelengkapan tanpa penstriman: klien memulangkan jawapan lengkap dan bukannya mencetak cebisan apabila diterima. Ikuti [panduan integrasi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) untuk bahasa dan SDK yang dipasang pada anda.
4. Tukar alias kepada model sembang lain yang tersedia. Bandingkan masa respons dan kualiti, bukan saiz muat turun sahaja.

Alias ialah nama ringkas yang digunakan untuk carian katalog; `model.id` mengenal pasti varian yang dipilih. Klien HTTP menggunakan ID itu dalam permintaan mereka, manakala sesi natif JavaScript dicipta daripada objek model.

### Latihan 4: Cuba Sembang Natif

Contoh Python dan C# di atas menggunakan titik akhir HTTP tempatan. Contoh JavaScript menggunakan sembang natif, yang berjalan dalam proses dan tidak memerlukan titik akhir itu dimulakan. Ini berguna apabila aplikasi anda tidak memerlukan klien HTTP luaran.

API berbeza mengikut generasi SDK. Pakej JavaScript 2.5.0 menyokong `ChatSession`; kaedah langsung yang lebih lama `ChatClient` telah ditamatkan. Panduan [sembang natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) menunjukkan sesi natif. Gunakan contoh lengkap dan versi kebergantungan yang sepadan dengan API pilihan anda.

---

## Inti Penting

| Konsep | Perkara yang Anda Pelajari |
|---------|------------------|
| Satah kawalan | Foundry Local menyediakan dan menguruskan model. |
| Satah data | Klien inferens menghantar prompt dan menerima jawapan. |
| Titik akhir dinamik | Baca URL perkhidmatan selepas permulaan dan gunakannya dengan `/v1`. |
| Penstriman | Respons diterima dalam bentuk cebisan, bukannya satu mesej lengkap. |
| Keserasian | Foundry Local menyokong antara muka yang serasi dengan OpenAI; ciri dan model tertentu mungkin berbeza. |
| Sembang natif | Inferens dalam proses ialah alternatif kepada klien HTTP tempatan. |

## Sumber

- [Rujukan SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Panduan migrasi SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrasi inferens yang serasi dengan OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Pelengkapan sembang natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Langkah Seterusnya

Teruskan ke [Bahagian 4: Membina Aplikasi RAG](part4-rag-fundamentals.md) untuk mengetahui cara mengasaskan jawapan model tempatan pada dokumen anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->