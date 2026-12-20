# Isu Diketahui — Bengkel Foundry Local

Isu yang ditemui semasa membina dan menguji bengkel ini pada peranti **Snapdragon X Elite (ARM64)** yang menjalankan Windows, dengan Foundry Local SDK v0.9.0, CLI v0.8.117 dan .NET SDK 10.0.

> **Pengesahan perkakasan terakhir:** 2026-03-11. Laporan ini menerangkan versi yang disenaraikan di bawah dan mungkin tidak menggambarkan SDK semasa. Isu ini belum disahkan semula pada perkakasan Snapdragon selepas migrasi SDK. Sampel JavaScript semasa menggunakan SDK 2.5.0.

Pada Windows, jalankan `.\validate-npu-workaround.ps1` dari akar repositori untuk membina dan menguji sampel C# Sampel mungkin memuat turun model. Skrip merekodkan sebarang petunjuk log yang berkaitan dengan NPU, tetapi petunjuk itu sahaja tidak membuktikan perkakasan yang digunakan untuk menjalankan inferens.

---

## 1. CPU Snapdragon X Elite Tidak Dikenali oleh ONNX Runtime

**Status:** Laporan huluan terdahulu [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) telah ditutup; tingkah laku semasa belum disahkan semula
**Keterukan:** Amaran (tidak menyekat)
**Komponen:** ONNX Runtime / cpuinfo
**Penghasilan semula terdahulu:** Setiap permulaan perkhidmatan Foundry Local pada peranti Snapdragon X Elite yang diuji

Dengan SDK terdahulu, setiap permulaan perkhidmatan Foundry Local mengeluarkan dua amaran:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Kesan terdahulu:** Inferens berfungsi walaupun terdapat amaran. Gabungan SDK dan peranti semasa belum diperiksa.

**Jangkaan:** Snapdragon X Elite sepatutnya dikenal pasti sebagai CPU ARM64 yang disokong tanpa mengeluarkan mesej tahap ralat.

---

## 2. Pengecualian NullReferenceException dalam SingleAgent pada Larian Pertama

**Status:** Laporan huluan terdahulu [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) telah ditutup; tingkah laku semasa belum disahkan semula
**Keterukan:** Kritikal (ranap)
**Komponen:** Foundry Local C# SDK + Microsoft Agent Framework
**Penghasilan semula terdahulu:** Dengan versi yang disenaraikan di bawah, `dotnet run agent` ranap sejurus selepas pemuatan model.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Konteks:** Dalam versi terdahulu, baris 37 memanggil `model.IsCachedAsync(default)`. Ranap berlaku pada larian pertama selepas perkhidmatan dihentikan. Larian seterusnya dengan kod yang sama berjaya. Sampel dan arahan CLI telah berubah sejak itu; versi semasa masih perlu disahkan pada perkakasan.

**Kesan:** Berlaku sekali-sekala — menunjukkan kemungkinan keadaan perlumbaan dalam pemulaan perkhidmatan atau pertanyaan katalog SDK. Panggilan `GetModelAsync()` mungkin kembali sebelum perkhidmatan benar-benar sedia.

**Jangkaan:** `GetModelAsync()` sepatutnya sama ada menunggu sehingga perkhidmatan sedia atau memulangkan mesej ralat yang jelas jika perkhidmatan belum selesai dimulakan.

---

## 3. C# SDK Memerlukan RuntimeIdentifier yang Dinyatakan Secara Jelas

**Status:** Laporan huluan terdahulu [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) telah ditutup. Pada Windows x64, salinan sampel yang menggunakan SDK 2.5.0 berjaya dibina dan menjalankan sembang dengan model cache tanpa RID yang dinyatakan secara jelas. ARM64 dan macOS masih belum disahkan.
**Keterukan:** Kekurangan dokumentasi
**Komponen:** `Microsoft.AI.Foundry.Local` Pakej NuGet
**Penghasilan semula terdahulu:** Cipta projek .NET 8+ tanpa `<RuntimeIdentifier>` dalam `.csproj`

Binaan gagal dengan:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Konteks terdahulu:** SDK terdahulu menyertakan binari natif dan memerlukan aset khusus platform diselesaikan. Pemeriksaan Windows x64 di atas tidak membuktikan sama ada penyelesaian yang sama diperlukan pada platform lain atau dengan versi SDK lain.

Perkara ini didokumenkan di MS Learn ([Cara menggunakan pelengkapan sembang natif](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), dengan arahan larian yang menunjukkan:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Walau bagaimanapun, pengguna perlu mengingati bendera `-r` setiap kali, dan perkara ini mudah terlupa.

**Penyelesaian sementara:** Tambahkan pengganti automatik dengan pengesanan pada `.csproj` supaya `dotnet run` berfungsi tanpa sebarang bendera:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` ialah sifat MSBuild terbina dalam yang diselesaikan secara automatik kepada RID mesin hos. Projek ujian SDK sendiri sudah menggunakan corak ini. Bendera `-r` yang dinyatakan secara jelas tetap digunakan jika diberikan.

> **Nota:** Bengkel ini `.csproj` menyertakan pengganti ini supaya `dotnet run` terus berfungsi tanpa konfigurasi tambahan pada mana-mana platform.

**Jangkaan:** Templat `.csproj` dalam dokumentasi MS Learn sepatutnya menyertakan corak pengesanan automatik ini supaya pengguna tidak perlu mengingati bendera `-r` .

---

## 4. Whisper JavaScript — Transkripsi Audio Mengembalikan Output Kosong/Binari

**Status:** Output kosong terdahulu/output binari itu tidak dapat dihasilkan semula pada Windows x64 dengan JavaScript SDK 1.2.4 dan model cache; `whisper-tiny`fail WAV pendek yang berbeza menghasilkan teks dengan beberapa ralat pengecaman dan melaporkan tempoh sifar untuk rakaman sepanjang 23.4 saat. Pemeriksaan SDK 2.5.0 pada fail pendek `AudioSession` juga memulangkan teks, tetapi tersalah mengecam nama produk dan tidak memulangkan tempoh. Fail asal yang digunakan dalam laporan terdahulu masih belum disahkan.
**Keterukan:** Utama
**Komponen:** Pelaksanaan Whisper JavaScript (`foundry-local-whisper.mjs`) / `AudioSession`
**Penghasilan semula terdahulu:** Dengan JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` memulangkan output kosong atau binari dan bukannya transkripsi teks.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Pada asalnya hanya fail audio ke-5 yang memulangkan output kosong; pada v0.9.x, kesemua 5 fail memulangkan satu bait (`\ufffd`) dan bukannya teks yang ditranskripsikan. Dalam pemeriksaan x64 yang lebih baharu, `zava-customer-inquiry.wav` menghasilkan transkrip yang tidak kosong tanpa aksara pengganti, walaupun nama produk tersalah dikenal pasti. Fail terdahulu `zava-product-description.wav` tidak terdapat dalam lekapan ujian semasa.

**Jangkaan:** `AudioSession` sepatutnya memulangkan transkripsi teks yang boleh digunakan. Bandingkan nama dan butiran lain dengan rakaman; ketepatan mungkin berbeza mengikut model dan trek.

---

## 5. C Terdahulu# Rangka Kerja Sasaran SDK 0.9.0

**Status:** Pemerhatian SDK 0.9.0 terdahulu; laporan huluan berkaitan [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) telah ditutup
**Keterukan:** Kekurangan dokumentasi
**Komponen:** `Microsoft.AI.Foundry.Local` Pakej NuGet v0.9.0
**Arahan pemasangan:** `dotnet add package Microsoft.AI.Foundry.Local`

Pakej NuGet hanya menyertakan satu rangka kerja sasaran:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Tiada `net9.0` atau `net10.0` TFM disertakan. Sebaliknya, pakej iringan `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) menyertakan `net8.0`, `net9.0`, `net10.0`, `net472`, dan `netstandard2.0`.

### Ujian Keserasian

| Rangka Kerja Sasaran | Bina | Jalankan | Nota |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Disokong secara rasmi |
| net9.0 | ✅ | ✅ | Dibina melalui keserasian ke hadapan — digunakan dalam sampel bengkel |
| net10.0 | ✅ | ✅ | Dibina dan dijalankan melalui keserasian ke hadapan dengan runtime .NET 10.0.3 |

Pemasangan net8.0 dimuatkan pada runtime yang lebih baharu melalui mekanisme keserasian ke hadapan .NET, maka binaan berjaya. Walau bagaimanapun, perkara ini tidak didokumenkan dan tidak diuji oleh pasukan SDK.

Pakej SDK 2.5.0 yang dipasang mengandungi `net8.0`, `net9.0` dan `netstandard2.0` pemasangan. Bengkel ini menyasarkan .NET 10; ketiga-tiga projek berjaya dibina pada Windows x64, tetapi tingkah laku runtime semasa pada peranti ARM64 terdahulu belum disahkan semula. Jadual ini hanya merekodkan ujian terdahulu.

---

## Butiran Persekitaran

| Komponen | Versi |
|-----------|---------|
| OS | Windows 11 ARM64 |
| Perkakasan | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->