![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 2: Penyelaman Mendalam SDK Foundry Local

> **Matlamat:** Gunakan SDK Foundry Local untuk menemui dan mengurus model tempatan, serta memahami bila perlu menggunakan perkhidmatan web tempatan.

## Gambaran Keseluruhan

Dalam Bahagian 1, anda menggunakan antara muka baris perintah Foundry Local (CLI) untuk meneroka model. Kini anda boleh melakukan perkara yang sama daripada aplikasi menggunakan kit pembangunan perisian (SDK). Anggap SDK sebagai bahagian aplikasi anda yang menyediakan model; kod sembang anda kemudiannya boleh menggunakannya untuk menjawab soalan.

Anda akan meneroka kitar hayat model dalam Python, JavaScript atau C#. Pilih satu bahasa dan lakukan latihan mengikut kemampuan anda. [Rujukan SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ialah rujukan berautoriti untuk API yang lengkap.

## Objektif Pembelajaran

Pada penghujung makmal ini, anda akan dapat:

- Menjelaskan perbezaan antara CLI dengan SDK.
- Memulakan pengurus dan mencari model dalam katalognya.
- Menerangkan perbezaan antara memuat turun, memuatkan dan menyahmuat model.
- Menerangkan alias, varian perkakasan dan penyedia pelaksanaan.
- Memilih antara inferens natif dengan perkhidmatan web tempatan pilihan.

---

## Prasyarat

Selesaikan [Bahagian 1](part1-getting-started.md). Untuk contoh bengkel, gunakan Python 3.11–3.14, Node.js 22 atau lebih baharu, atau SDK .NET 10. Julat Python turut mengambil kira kebergantungan Agent Framework yang digunakan dalam latihan seterusnya.

CLI berguna untuk meneroka katalog, tetapi SDK semasa tidak memerlukan CLI pada peranti pengguna akhir aplikasi. Anda memerlukan akses internet untuk muat turun awal pakej, model dan mungkin penyedia pelaksanaan.

> **Nota:** Projek C bengkel ini# menyasarkan .NET 10, keluaran sokongan jangka panjang. Sokongan .NET 9 tamat pada 10 November 2026; lihat [kitar hayat .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Konsep: SDK dan CLI

Kedua-dua alat mengurus model tempatan, tetapi memenuhi keperluan yang berbeza. Gunakan CLI secara interaktif; gunakan SDK apabila program anda perlu mengurus model sendiri.

| Tugas | CLI | SDK |
|------|-----|-----|
| Menemui model | `foundry model list` | Melayari katalog pengurus |
| Memuat turun model | `foundry model download <alias>` | Muat turun melalui objek model |
| Memeriksa pelayan | `foundry server status` | Memulakan perkhidmatan web pilihan dan membaca URL-nya |
| Menjalankan inferens | Perintah CLI | Inferens natif dalam proses atau titik akhir tempatan yang serasi dengan OpenAI |

Satah **kawalan** menyediakan model: menemui, memuat turun, memuatkan dan menyahmuatnya. Satah **data** mengendalikan inferens: menghantar gesaan dan menerima respons yang dijana. Inferens natif tidak memerlukan pelayan HTTP; SDK inferens luaran menggunakan perkhidmatan web tempatan pilihan.

---

## Latihan Makmal

### Latihan 1: Pasang SDK

Gunakan fail kebergantungan projek bengkel, bukannya menggabungkan kod daripada generasi SDK yang berbeza. Semak fail dalam salinan repositori anda untuk melihat versi yang sebenarnya dipasang.

<details>
<summary><h3>🐍 Python</h3></summary>

Dari akar repositori, cipta persekitaran maya dan aktifkannya:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS atau Linux, gunakan:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Pakej semasa ialah `foundry-local-sdk`, diimport sebagai `foundry_local_sdk`. Import dan pemulaan pembina yang lebih lama adalah untuk SDK legasi; lihat `foundry_local` untuk mengetahui tentang import dan pemulaan pembina bagi SDK legasi; lihat [panduan migrasi](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Bengkel ini `package.json` mengunci versi kepada `foundry-local-sdk` 2.5.0. Kod sumber JavaScript v2 terletak di bawah [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); direktori yang lebih lama `sdk/js` menerangkan pelaksanaan legasi. Jangan campurkan contoh daripada versi utama pakej yang berlainan.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Untuk projek baharu, [rujukan SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) menggunakan `Microsoft.AI.Foundry.Local`. Tetapan projek khusus platform, pengecam masa jalan dan kebergantungan GPU Linux pilihan adalah penting: ikuti rujukan itu dan [projek pelayan web rasmi](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), bukannya menyalin julat pakej WinML yang lama. [Halaman pakej NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) menyenaraikan versi yang diterbitkan.

> **Nota:** Konfigurasi projek sampel rasmi mungkin menyasarkan .NET 9. Semak sasaran projek itu dan sesuaikannya dengan rangka kerja yang disokong sebelum menggunakannya sebagai projek baharu; sahkan hasilnya pada platform anda.

</details>

### Latihan 2: Teroka Katalog

Sebuah **katalog** menyenaraikan model yang tersedia untuk SDK; ini tidak bermakna setiap model telah dimuat turun. Mulakan dengan panduan mula pantas ringkas untuk bahasa anda dalam [rujukan SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Panduan itu mencipta pengurus dan menyenaraikan model tanpa memuatkan mana-mana model.

| Bahasa | Pemulaan dan katalog |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, kemudian `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, kemudian `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, kemudian `FoundryLocalManager.Instance.GetCatalogAsync()` dan `ListModelsAsync()` |

Akses singleton Python ialah sebahagian daripada API Python semasa. Dalam JavaScript 2.5.0, gunakan pengurus yang dikembalikan oleh `create()` dan lupuskan apabila selesai.

<details>
<summary><h3>🐍 Python</h3></summary>

Simpan contoh ini sebagai `inspect_catalog.py` dalam `python`, kemudian jalankannya `python inspect_catalog.py` daripada direktori itu:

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

**Hasil yang dijangka:** Bilangan dan sehingga sepuluh alias akan dipaparkan. Tiada model dimuat turun melalui penyenaraian ini. Pengurus ditutup walaupun penyenaraian gagal.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Cuba contoh JavaScript 2.5.0 yang lengkap ini selepas memasang kebergantungan bengkel. Simpan sebagai `inspect-catalog.mjs` dalam `javascript`, kemudian jalankannya `node inspect-catalog.mjs`:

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

**Hasil yang dijangka:** Anda akan melihat bilangan alias, ID yang dipilih serta ID dan metadata yang tersedia bagi varian alias itu. Bilangan dan medan berbeza mengikut peranti dan katalog. Jika alias itu tiada, pilih satu daripada `foundry model list`. Pemeriksaan katalog tidak memuat turun model. Contoh ini mengikuti [API model JavaScript berversi](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) dan [jenis metadata](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Dalam [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), sisipkan yang berikut sejurus selepas `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Jalankan `dotnet run chat` daripada `csharp`. **Hasil yang dijangka:** Bilangan dan sehingga sepuluh alias akan dipaparkan sebelum sampel meneruskan proses memuat turun dan memuatkan model yang dipilih. Petikan ini ialah tambahan kepada kaedah sedia ada, bukannya program kendiri.

</details>

Untuk memeriksa metadata merentas trek, gunakan `foundry model info phi-3.5-mini` dan `foundry model list --variants` tanpa bergantung pada medan daripada `FoundryModelInfo` API lama.

### Latihan 3: Muat Turun, Muatkan dan Nyahmuat

Sekarang ikuti perjalanan model. **Cache** ialah storan pada cakera; pemuatan memindahkan model yang dipilih ke dalam masa jalan untuk inferens. Penyahmuatan melepaskannya daripada memori tetapi tidak memadam muat turun yang dicache.

1. Pilih alias daripada `foundry model list` atau katalog SDK. Sesuatu **alias** ialah nama ringkas seperti `phi-4-mini`, `phi-3.5-mini`, atau `qwen2.5-0.5b`.
2. Dapatkan objek model menggunakan `manager.catalog.get_model(alias)` dalam Python, `await manager.catalog.getModel(alias)` dalam JavaScript, atau `await catalog.GetModelAsync(alias)` dalam C#.
3. Pastikan carian berjaya. Muat turun jika perlu, kemudian muatkan. Selepas digunakan, nyahmuat model dan bersihkan sumber.

Untuk contoh sembang lengkap, baca sampel bengkel yang sepadan: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), atau [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Bahagian 3 membimbing anda untuk menjalankannya. Sampel Python dan JavaScript menggunakan `finally` untuk pembersihan; sampel C# menyahmuat model pada laluan biasa, jadi tambahkan pembersihan yang selamat daripada ralat apabila menyesuaikannya.

| Langkah | Python | JavaScript | C# |
|------|--------|------------|----|
| Muat turun | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Muatkan | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Nyahmuat | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Ini ialah operasi individu pada model yang anda peroleh dalam langkah 2, bukannya program kendiri. Salinan yang dimuat turun kekal dalam cache selepas dinyahmuat, jadi ia boleh digunakan semula pada pelaksanaan seterusnya.

Cuba kitar hayat penuh dengan CLI dahulu; gantikan alias jika alias itu tidak tersedia:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Hasil yang dijangka:** Model yang dicache kekal dalam senarai selepas dinyahmuat. Muat turun pertama mungkin mengambil masa. Perintah ini mengurus daemon CLI; aplikasi SDK mengurus masa jalan dalam proses masing-masing dan mungkin mempunyai konfigurasi atau lokasi cache yang berbeza. Jangan anggap senarai model yang dimuatkan oleh daemon sama dengan senarai model yang dimuatkan oleh aplikasi SDK. Lihat [rujukan CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Untuk melihat kitar hayat yang sama melalui SDK, gunakan contoh JavaScript lengkap dalam Latihan 5 di bawah. Contoh itu menyemak model yang dicache dan dimuatkan melalui pengurusnya sendiri sebelum dan selepas operasi.

> **Petua:** Muat turun pertama boleh mengambil masa beberapa minit dan menggunakan ruang cakera yang banyak. Ketersediaan, saiz model dan perkakasan yang serasi boleh berubah, jadi semak katalog semasa dan bukannya bergantung pada senarai tetap. [Projek huluan](https://github.com/microsoft/Foundry-Local) menerangkan keluarga model termasuk GPT-OSS, Qwen, DeepSeek, Mistral dan Phi; tidak semua model atau varian tersedia pada setiap peranti.

### Latihan 4: Fahami Varian dan Perkakasan

Sesuatu **varian** ialah model yang disediakan untuk masa jalan atau peranti tertentu. **Penyedia pelaksanaan** ((EP)) menghubungkan inferens dengan perkakasan seperti CPU, GPU atau NPU. Alias membolehkan SDK memilih varian sesuai yang tersedia; ia tidak menjamin peranti tertentu atau prestasi terbaik dalam setiap konfigurasi.

Jalankan `foundry model list --variants` dan `foundry model info <alias>` untuk memeriksa pilihan yang tersedia. Untuk metadata dan kaedah pemilihan khusus SDK, rujuk dokumentasi bagi versi yang dipasang.

Metadata boleh membantu anda membandingkan tugas, saiz, lesen dan varian model yang tersedia sebelum memuat turun. Semak butiran ini dalam katalog semasa; model yang sesuai untuk sembang tidak semestinya sesuai untuk transkripsi pertuturan atau panggilan alat.

Panduan [penyepaduan inferens](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) semasa menyertakan pendaftaran penyedia pelaksanaan dalam contohnya. Sokongan dan persediaan perkakasan berbeza mengikut platform dan versi pakej. Jangan anggap pakej WinML yang berasingan diperlukan, atau bahawa penyedia NPU tertentu tersedia: semak konfigurasi projek rasmi dan penyedia yang tersedia pada peranti anda.

### Latihan 5: Inferens Natif atau HTTP Tempatan?

Inferens natif berjalan dalam proses aplikasi. Ini titik permulaan yang berguna apabila hanya aplikasi itu memerlukan model. [Panduan sembang natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) menyediakan contoh semasa yang lengkap untuk setiap bahasa.

Perkhidmatan web tempatan mendedahkan titik akhir REST yang serasi dengan OpenAI. Gunakannya apabila SDK OpenAI atau klien HTTP lain perlu memanggil model. Mulakan perkhidmatan sebelum membaca URL yang ditetapkan kepadanya, dan tambah `/v1` untuk klien OpenAI seperti yang ditunjukkan dalam Bahagian 3. Port yang ditetapkan secara dinamik mengelakkan anda daripada mengandaikan port tetap tidak digunakan.

> **Nota:** SDK JavaScript 2.5.0 menggunakan `ChatSession` untuk contoh natif di bawah. Kaedah terus `ChatClient` yang lebih lama sudah tidak digalakkan dan mempunyai format respons yang berbeza. Lihat [panduan sembang natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Cuba penstriman natif dan pemeriksaan kitar hayat SDK secara serentak. Simpan contoh JavaScript 2.5.0 lengkap ini sebagai `native-lifecycle.mjs` dalam `javascript` dan jalankan `node native-lifecycle.mjs`:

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

**Hasil yang dijangka:** Teks tiba dalam cebisan. Selepas dinyahmuat, model tidak lagi muncul sebagai dimuatkan oleh pengurus ini, tetapi kekal dicache. Model lain juga mungkin muncul dalam senarai. Contoh ini tidak memulakan perkhidmatan web. Jika peranti anda memerlukan persediaan penyedia pelaksanaan tambahan, rujuk [panduan penyepaduan rasmi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Penyelesaian masalah:** Penjanaan natif boleh memerlukan memori yang besar untuk cache konteks model. Jika peruntukan memori gagal, tutup aplikasi lain yang menggunakan banyak memori atau cuba model yang lebih kecil, seperti `qwen2.5-0.5b`, dengan menukar alias. Hasil dan keperluan memori berbeza mengikut model dan peranti.

Pelajar Python dan C# boleh mengikuti contoh lengkap dalam [panduan sembang natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), kemudian membandingkan hasilnya dengan sampel HTTP Bahagian 3 mereka.

### Latihan 6: Semak Versi Model dan Kemas Kini Katalog

Katalog model yang tersedia berubah dari semasa ke semasa. Dalam latihan katalog JavaScript 2.5.0, tambahkan yang berikut selepas mendapatkan `model` untuk membandingkan varian yang dipilih dengan versi sepadan terkini dalam katalog:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Hasil yang dijangka:** ID mungkin sama atau berbeza. Ini menyemak metadata katalog SDK; ia tidak memaksa penyegaran, muat turun, pemuatan atau peningkatan model. Semak varian, saiz, lesen dan keserasian perkakasan sebelum memilih versi lain. Kaedah ini didokumenkan dalam [sumber katalog berversi](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Python yang lama `refresh_catalog()`, `is_model_upgradeable()`, dan `upgrade_model()` contoh tersebut tergolong dalam API legasi. Semak [rujukan semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) dan panduan migrasi untuk versi yang dipasang sebelum cuba melakukan penyegaran atau peningkatan secara eksplisit; makmal ini tidak mendakwa terdapat operasi awam yang setara tanpa API yang disahkan.

### Latihan 7: Bandingkan Model Penaakulan

Cuba alias model sembang kedua yang tersedia pada peranti anda. Jika katalog menawarkan `phi-4-mini-reasoning` untuk perkakasan anda, bandingkan model itu dengan model sembang lain yang tersedia menggunakan soalan matematik yang sama. Kad model Microsoft [kad model](https://huggingface.co/microsoft/Phi-4-mini-reasoning) menerangkan tumpuannya pada penaakulan matematik.

Sebagai contoh, selepas menyemak alias dalam `foundry model list`, jalankan yang berikut secara berasingan:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Hasil yang dijangka:** Bandingkan jawapan dengan 391 dan perhatikan masa tindak balas serta panjang output. Model mungkin memberikan jawapan yang berbeza atau salah. Model penaakulan mungkin menyertakan penanda khusus model; jangan anggap semua model mendedahkan penaakulan atau menggunakan teg yang sama. Jika alias penaakulan tidak tersedia, bandingkan dua model sembang yang tersedia.

Jika model tidak ditemui atau tidak dapat dimuatkan, senaraikan katalog sekali lagi dan cuba varian yang serasi. Semak [rujukan CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) dan rujukan SDK untuk versi yang dipasang sebelum menukar tetapan perkakasan.

---

## Inti Utama

| Konsep | Perkara yang Dipelajari |
|---------|------------------|
| Katalog dan cache | Model yang tersedia dan model yang telah dimuat turun ialah senarai yang berbeza. |
| Kitar hayat | Temui → muat turun → muatkan → gunakan → nyahmuat. |
| Alias | Nama ringkas membantu memilih varian perkakasan tersedia yang sesuai. |
| Natif dan REST | Inferens dalam proses tidak memerlukan perkhidmatan web; klien yang serasi dengan OpenAI menggunakan titik akhir setempat pilihan. |
| Versi | Generasi SDK mempunyai API yang berbeza; gunakan contoh yang sepadan dengan pakej yang dipasang. |

## Sumber

- [Rujukan SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Panduan migrasi SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Penyepaduan SDK inferens](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Pelengkapan sembang natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Langkah Seterusnya

Teruskan ke [Bahagian 3: Menggunakan SDK dengan OpenAI](part3-sdk-and-apis.md) untuk menyambungkan klien OpenAI kepada model setempat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->