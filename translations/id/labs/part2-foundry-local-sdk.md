![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 2: Pendalaman SDK Foundry Local

> **Tujuan:** Gunakan SDK Foundry Local untuk menemukan dan mengelola model lokal, serta memahami kapan harus menggunakan layanan web lokal.

## Ikhtisar

Di Bagian 1, Anda menggunakan antarmuka baris perintah Foundry Local (CLI) untuk menjelajahi model. Sekarang Anda dapat melakukan hal yang sama dari aplikasi menggunakan kit pengembangan perangkat lunak (SDK). Anggap SDK sebagai bagian dari aplikasi Anda yang menyiapkan model; kode obrolan Anda kemudian dapat menggunakannya untuk menjawab pertanyaan.

Anda akan menjelajahi siklus hidup model dengan Python, JavaScript, atau C#. Pilih satu bahasa dan kerjakan latihan sesuai kecepatan Anda. Referensi SDK [saat ini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) merupakan rujukan resmi untuk API lengkap.

## Tujuan Pembelajaran

Di akhir lab ini, Anda akan mampu:

- Menjelaskan perbedaan antara CLI dan SDK.
- Menginisialisasi pengelola dan menemukan model dalam katalognya.
- Menjelaskan perbedaan antara mengunduh, memuat, dan membongkar model.
- Menjelaskan alias, varian perangkat keras, dan penyedia eksekusi.
- Memilih antara inferensi native dan layanan web lokal opsional.

---

## Prasyarat

Selesaikan [Bagian 1](part1-getting-started.md). Untuk contoh lokakarya, gunakan Python 3.11–3.14, Node.js 22 atau yang lebih baru, atau SDK .NET 10. Rentang versi Python juga memperhitungkan dependensi Agent Framework yang digunakan dalam latihan selanjutnya.

CLI berguna untuk menjelajahi katalog, tetapi SDK saat ini tidak mengharuskan CLI tersedia di perangkat pengguna akhir aplikasi. Anda memerlukan akses internet untuk mengunduh paket, model, dan kemungkinan penyedia eksekusi pada awal penggunaan.

> **Catatan:** Proyek C# lokakarya menargetkan .NET 10, rilis dengan dukungan jangka panjang. Dukungan .NET 9 berakhir pada 10 November 2026; lihat [siklus hidup .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Konsep: SDK dan CLI

Kedua alat mengelola model lokal, tetapi memenuhi kebutuhan yang berbeda. Gunakan CLI secara interaktif; gunakan SDK saat program Anda perlu mengelola model sendiri.

| Tugas | CLI | SDK |
|------|-----|-----|
| Menemukan model | `foundry model list` | Menjelajahi katalog pengelola |
| Mengunduh model | `foundry model download <alias>` | Mengunduh melalui objek model |
| Memeriksa server | `foundry server status` | Memulai layanan web opsional dan membaca URL-nya |
| Menjalankan inferensi | Perintah CLI | Inferensi native dalam proses atau endpoint lokal yang kompatibel dengan OpenAI |

Bidang **kendali** menyiapkan model: menemukan, mengunduh, memuat, dan membongkarnya. Bidang **data** menangani inferensi: mengirimkan prompt dan menerima respons yang dihasilkan. Inferensi native tidak memerlukan server HTTP; SDK inferensi eksternal menggunakan layanan web lokal opsional.

---

## Latihan Lab

### Latihan 1: Memasang SDK

Gunakan file dependensi proyek lokakarya, alih-alih menggabungkan kode dari generasi SDK yang berbeda. Periksa file dalam checkout Anda untuk mengetahui versi yang benar-benar terpasang.

<details>
<summary><h3>🐍 Python</h3></summary>

Dari direktori root repositori, buat lingkungan virtual dan aktifkan:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS atau Linux, gunakan:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Paket saat ini adalah `foundry-local-sdk`, diimpor sebagai `foundry_local_sdk`. Impor dan inisialisasi konstruktor yang lebih lama merupakan bagian dari SDK lama; lihat `foundry_local` panduan migrasi [ini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

File `package.json` lokakarya `foundry-local-sdk` mengunci versi 2.5.0. Kode sumber JavaScript v2 berada di [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); direktori `sdk/js` yang lebih lama menjelaskan implementasi lama. Jangan mencampur contoh dari versi mayor paket yang berbeda.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Untuk proyek baru, [referensi SDK saat ini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) menggunakan `Microsoft.AI.Foundry.Local`. Pengaturan proyek khusus platform, pengenal runtime, dan dependensi GPU Linux opsional penting: ikuti referensi tersebut dan [proyek server web resmi](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), alih-alih menyalin rentang paket WinML lama. Halaman [paket NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) mencantumkan versi yang telah diterbitkan.

> **Catatan:** Konfigurasi proyek sampel resmi mungkin masih menargetkan .NET 9. Periksa targetnya dan sesuaikan ke framework yang didukung sebelum menggunakannya sebagai proyek baru; verifikasi hasilnya di platform Anda.

</details>

### Latihan 2: Menjelajahi Katalog

Sebuah **katalog** mencantumkan model yang tersedia bagi SDK; ini bukan berarti semua model telah diunduh. Mulailah dengan panduan ringkas untuk bahasa Anda di [referensi SDK saat ini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Panduan tersebut membuat pengelola dan mencantumkan model tanpa memuatnya.

| Bahasa | Inisialisasi dan katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, lalu `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, lalu `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, lalu `FoundryLocalManager.Instance.GetCatalogAsync()` dan `ListModelsAsync()` |

Pengaksesan singleton Python merupakan bagian dari API Python saat ini. Di JavaScript 2.5.0, gunakan pengelola yang dikembalikan oleh `create()` dan lepaskan sumber dayanya setelah selesai.

<details>
<summary><h3>🐍 Python</h3></summary>

Simpan contoh ini sebagai `inspect_catalog.py` di `python`, lalu jalankan `python inspect_catalog.py` dari direktori tersebut:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Hasil yang diharapkan:** Jumlah dan hingga sepuluh alias akan ditampilkan. Tidak ada model yang diunduh saat daftar ini dibuat. Pengelola ditutup meskipun proses pencantuman gagal.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Coba contoh JavaScript 2.5.0 lengkap ini setelah memasang dependensi lokakarya. Simpan sebagai `inspect-catalog.mjs` di `javascript`, lalu jalankan `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Hasil yang diharapkan:** Anda akan melihat jumlah alias, ID yang dipilih, serta ID dan metadata yang tersedia untuk varian alias tersebut. Jumlah dan kolomnya berbeda-beda tergantung perangkat dan katalog. Jika alias itu tidak tersedia, pilih salah satu dari `foundry model list`. Memeriksa katalog tidak mengunduh model. Contoh ini mengikuti [API model JavaScript berversi](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) dan [jenis metadata](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Di [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), sisipkan kode berikut tepat setelah `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Jalankan `dotnet run chat` dari `csharp`. **Hasil yang diharapkan:** Jumlah dan hingga sepuluh alias akan ditampilkan sebelum sampel melanjutkan untuk mengunduh dan memuat model yang dipilih. Cuplikan ini merupakan tambahan pada metode yang sudah ada, bukan program mandiri.

</details>

Untuk memeriksa metadata di berbagai jalur, gunakan `foundry model info phi-3.5-mini` dan `foundry model list --variants` tanpa mengandalkan kolom dari `FoundryModelInfo` API lama.

### Latihan 3: Mengunduh, Memuat, dan Membongkar

Sekarang ikuti perjalanan model. Sebuah **cache** adalah penyimpanan di disk; pemuatan memindahkan model yang dipilih ke runtime untuk inferensi. Membongkar model melepaskannya dari memori, tetapi tidak menghapus unduhan yang tersimpan di cache.

1. Pilih alias dari `foundry model list` atau katalog SDK. Sebuah **alias** adalah nama singkat seperti `phi-4-mini`, `phi-3.5-mini`, atau `qwen2.5-0.5b`.
2. Dapatkan objek model dengan `manager.catalog.get_model(alias)` di Python, `await manager.catalog.getModel(alias)` di JavaScript, atau `await catalog.GetModelAsync(alias)` di C#.
3. Pastikan pencarian berhasil. Unduh jika diperlukan, lalu muat. Setelah digunakan, bongkar model dan bersihkan sumber daya.

Untuk contoh obrolan lengkap, baca sampel lokakarya yang sesuai: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), atau [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Bagian 3 memandu Anda menjalankannya. Sampel Python dan JavaScript menggunakan `finally` untuk pembersihan; sampel C# membongkar model pada alur normal, jadi tambahkan pembersihan yang aman terhadap kesalahan saat mengadaptasinya.

| Langkah | Python | JavaScript | C# |
|------|--------|------------|----|
| Unduh | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Muat | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Bongkar | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Ini adalah operasi satu per satu pada model yang diperoleh di langkah 2, bukan program mandiri. Salinan yang diunduh tetap berada di cache setelah dibongkar, sehingga proses berikutnya dapat menggunakannya kembali.

Coba siklus hidup lengkap dengan CLI terlebih dahulu; ganti alias jika tidak tersedia:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Hasil yang diharapkan:** Model yang tersimpan di cache tetap tercantum setelah dibongkar. Pengunduhan pertama mungkin memerlukan waktu. Perintah ini mengelola daemon CLI; aplikasi SDK mengelola runtime dalam prosesnya sendiri dan mungkin memiliki konfigurasi atau lokasi cache yang berbeda. Jangan berasumsi bahwa daftar model yang dimuat oleh daemon sama dengan daftar model yang dimuat aplikasi SDK. Lihat [referensi CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Untuk melihat siklus hidup yang sama dari SDK, gunakan contoh JavaScript lengkap di Latihan 5 di bawah. Contoh tersebut memeriksa model yang tersimpan di cache dan yang dimuat melalui pengelolanya sendiri sebelum dan sesudah operasi.

> **Tips:** Pengunduhan pertama dapat memerlukan beberapa menit dan ruang disk yang cukup besar. Ketersediaan, ukuran model, dan perangkat keras yang kompatibel dapat berubah, jadi periksa katalog terkini alih-alih mengandalkan daftar tetap. Proyek [hulu](https://github.com/microsoft/Foundry-Local) menjelaskan keluarga model termasuk GPT-OSS, Qwen, DeepSeek, Mistral, dan Phi; tidak semua model atau varian tersedia di setiap perangkat.

### Latihan 4: Memahami Varian dan Perangkat Keras

Sebuah **varian** adalah model yang disiapkan untuk runtime atau perangkat tertentu. Sebuah **penyedia eksekusi** ((EP)) menghubungkan inferensi ke perangkat keras seperti CPU, GPU, atau NPU. Alias memungkinkan SDK memilih varian yang sesuai dan tersedia; alias tidak menjamin perangkat tertentu atau performa terbaik untuk setiap konfigurasi.

Jalankan `foundry model list --variants` dan `foundry model info <alias>` untuk memeriksa pilihan yang tersedia. Untuk metadata dan metode pemilihan khusus SDK, lihat referensi untuk versi yang terpasang.

Metadata dapat membantu Anda membandingkan tugas, ukuran, lisensi, dan varian model yang tersedia sebelum mengunduhnya. Periksa detail ini di katalog terkini; model yang sesuai untuk obrolan belum tentu cocok untuk transkripsi ucapan atau pemanggilan alat.

Panduan integrasi inferensi [saat ini](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) menyertakan pendaftaran penyedia eksekusi dalam contoh-contohnya. Dukungan dan penyiapan perangkat keras berbeda menurut platform dan versi paket. Jangan berasumsi bahwa paket WinML terpisah diperlukan, atau bahwa penyedia NPU tertentu tersedia: periksa konfigurasi proyek resmi dan penyedia yang tersedia di perangkat Anda.

### Latihan 5: Inferensi Native atau HTTP Lokal?

Inferensi native berjalan dalam proses aplikasi. Ini merupakan titik awal yang berguna ketika hanya aplikasi tersebut yang memerlukan model. Panduan [obrolan native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) menyediakan contoh lengkap terkini untuk setiap bahasa.

Layanan web lokal menyediakan endpoint REST yang kompatibel dengan OpenAI. Gunakan layanan ini ketika SDK OpenAI atau klien HTTP lain perlu memanggil model. Mulai layanan sebelum membaca URL yang ditetapkan untuknya, lalu tambahkan `/v1` untuk klien OpenAI seperti yang ditunjukkan di Bagian 3. Port yang ditetapkan secara dinamis menghindari asumsi bahwa port tertentu selalu kosong.

> **Catatan:** SDK JavaScript 2.5.0 menggunakan `ChatSession` untuk contoh native di bawah ini. Pemanggilan `ChatClient` langsung yang lebih lama sudah tidak digunakan lagi dan memiliki format respons yang berbeda. Lihat [panduan obrolan native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Coba streaming native dan pemeriksaan siklus hidup SDK secara bersamaan. Simpan contoh JavaScript 2.5.0 lengkap ini sebagai `native-lifecycle.mjs` di `javascript` dan jalankan `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Hasil yang diharapkan:** Teks akan muncul secara bertahap. Setelah dibongkar, model tidak lagi muncul sebagai model yang dimuat oleh pengelola ini, tetapi tetap tersimpan di cache. Model lain juga mungkin muncul dalam daftar. Contoh ini tidak memulai layanan web. Jika perangkat Anda memerlukan penyiapan penyedia eksekusi tambahan, lihat [panduan integrasi resmi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Pemecahan masalah:** Pembuatan native dapat memerlukan memori yang cukup besar untuk cache konteks model. Jika alokasi gagal, tutup aplikasi lain yang intensif memori atau coba model yang lebih kecil, seperti `qwen2.5-0.5b`, dengan mengubah alias. Hasil dan kebutuhan memori berbeda-beda menurut model dan perangkat.

Pemelajar Python dan C# dapat mengikuti contoh lengkap di [panduan obrolan native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), lalu membandingkan hasilnya dengan contoh HTTP Bagian 3 mereka.

### Latihan 6: Periksa Versi Model dan Pembaruan Katalog

Katalog model yang tersedia berubah seiring waktu. Dalam latihan katalog JavaScript 2.5.0, tambahkan yang berikut setelah memperoleh `model` untuk membandingkan varian yang dipilih dengan versi terbaru yang cocok di katalog:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Hasil yang diharapkan:** ID-nya bisa sama atau berbeda. Ini memeriksa metadata katalog SDK; tindakan ini tidak memaksa penyegaran, pengunduhan, pemuatan, atau peningkatan model. Tinjau varian, ukuran, lisensi, dan kompatibilitas perangkat keras sebelum memilih versi lain. Metode ini didokumentasikan di [sumber katalog berversi](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Python lama `refresh_catalog()`, `is_model_upgradeable()`, dan `upgrade_model()` contoh-contoh tersebut menggunakan API lama. Periksa [referensi terkini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) dan panduan migrasi untuk versi yang terpasang sebelum mencoba penyegaran atau peningkatan secara eksplisit; lab ini tidak menyatakan bahwa ada operasi publik yang setara tanpa API yang terverifikasi.

### Latihan 7: Bandingkan Model Penalaran

Coba alias model obrolan kedua yang tersedia di perangkat Anda. Jika katalog menyediakan `phi-4-mini-reasoning` untuk perangkat keras Anda, bandingkan dengan model obrolan lain yang tersedia menggunakan pertanyaan matematika yang sama. Kartu model Microsoft [kartu model](https://huggingface.co/microsoft/Phi-4-mini-reasoning) menjelaskan fokusnya pada penalaran matematika.

Misalnya, setelah memeriksa alias di `foundry model list`, jalankan berikut ini secara terpisah:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Hasil yang diharapkan:** Bandingkan jawaban dengan 391 dan amati waktu respons serta panjang keluaran. Model-model tersebut mungkin memberikan jawaban yang berbeda atau salah. Model penalaran mungkin menyertakan penanda khusus model; jangan menganggap semua model menampilkan penalaran atau menggunakan tag yang sama. Jika alias model penalaran tidak tersedia, bandingkan dua model obrolan yang tersedia.

Jika model tidak ditemukan atau gagal dimuat, tampilkan katalog lagi dan coba varian yang kompatibel. Periksa [referensi CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) dan referensi SDK untuk versi yang Anda pasang sebelum mengubah pengaturan perangkat keras.

---

## Inti Pembelajaran

| Konsep | Yang Dipelajari |
|---------|------------------|
| Katalog dan cache | Model yang tersedia dan model yang telah diunduh merupakan dua daftar yang berbeda. |
| Siklus hidup | Temukan → unduh → muat → gunakan → bongkar. |
| Alias | Nama singkat membantu memilih varian perangkat keras yang sesuai dan tersedia. |
| Native dan REST | Inferensi dalam proses tidak memerlukan layanan web; klien yang kompatibel dengan OpenAI menggunakan endpoint lokal opsional. |
| Versi | Generasi SDK memiliki API yang berbeda; gunakan contoh yang sesuai dengan paket yang Anda pasang. |

## Sumber daya

- [Referensi SDK terkini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Panduan migrasi SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrasi SDK inferensi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Penyelesaian obrolan native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Langkah Berikutnya

Lanjutkan ke [Bagian 3: Menggunakan SDK dengan OpenAI](part3-sdk-and-apis.md) untuk menghubungkan klien OpenAI ke model lokal.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->