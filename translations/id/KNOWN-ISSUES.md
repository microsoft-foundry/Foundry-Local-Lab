# Masalah yang Diketahui — Lokakarya Foundry Local

Masalah yang ditemukan saat membangun dan menguji lokakarya ini pada perangkat **Snapdragon X Elite (ARM64)** yang menjalankan Windows, dengan Foundry Local SDK v0.9.0, CLI v0.8.117, dan .NET SDK 10.0.

> **Validasi perangkat keras terakhir:** 2026-03-11. Laporan ini menjelaskan versi-versi yang tercantum di bawah, belum tentu SDK saat ini. Masalah ini belum divalidasi ulang pada perangkat keras Snapdragon setelah migrasi SDK. Sampel JavaScript saat ini menggunakan SDK 2.5.0.

Di Windows, jalankan `.\validate-npu-workaround.ps1` dari root repositori untuk membangun dan menjalankan sampel C# Sampel mungkin mengunduh model. Skrip mencatat indikator log yang berkaitan dengan NPU, tetapi indikator tersebut saja tidak membuktikan perangkat keras yang digunakan untuk menjalankan inferensi.

---

## 1. CPU Snapdragon X Elite Tidak Dikenali oleh ONNX Runtime

**Status:** Laporan upstream historis [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) telah ditutup; perilaku saat ini belum divalidasi ulang
**Tingkat keparahan:** Peringatan (tidak menghalangi)
**Komponen:** ONNX Runtime / cpuinfo
**Reproduksi historis:** Setiap kali layanan Foundry Local dimulai pada perangkat Snapdragon X Elite yang diuji

Dengan SDK sebelumnya, setiap kali layanan Foundry Local dimulai, muncul dua peringatan:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Dampak historis:** Inferensi tetap berfungsi meskipun ada peringatan. Kombinasi SDK dan perangkat saat ini belum diperiksa.

**Ekspektasi:** Snapdragon X Elite seharusnya dikenali sebagai CPU ARM64 yang didukung tanpa mengeluarkan pesan tingkat kesalahan.

---

## 2. NullReferenceException SingleAgent pada Penggunaan Pertama

**Status:** Laporan upstream historis [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) telah ditutup; perilaku saat ini belum divalidasi ulang
**Tingkat keparahan:** Kritis (crash)
**Komponen:** Foundry Local C# SDK + Microsoft Agent Framework
**Reproduksi historis:** Dengan versi yang tercantum di bawah, `dotnet run agent` mengalami crash segera setelah model dimuat.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Konteks:** Pada versi historis, baris 37 memanggil `model.IsCachedAsync(default)`. Crash terjadi pada penggunaan pertama setelah layanan dihentikan. Penggunaan berikutnya dengan kode yang sama berhasil. Sampel dan perintah CLI telah berubah sejak saat itu; versi saat ini masih perlu divalidasi pada perangkat keras.

**Dampak:** Terjadi sesekali — mengindikasikan kondisi balapan pada inisialisasi layanan atau kueri katalog SDK. Pemanggilan `GetModelAsync()` mungkin mengembalikan hasil sebelum layanan benar-benar siap.

**Ekspektasi:** `GetModelAsync()` seharusnya menunggu hingga layanan siap atau menampilkan pesan kesalahan yang jelas jika layanan belum selesai diinisialisasi.

---

## 3. C# SDK Memerlukan RuntimeIdentifier Eksplisit

**Status:** Laporan upstream historis [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) telah ditutup. Di Windows x64, salinan sampel yang menggunakan SDK 2.5.0 berhasil dibangun dan menjalankan obrolan dengan model yang di-cache tanpa RID eksplisit. ARM64 dan macOS belum diverifikasi.
**Tingkat keparahan:** Kesenjangan dokumentasi
**Komponen:** `Microsoft.AI.Foundry.Local` Paket NuGet
**Reproduksi historis:** Buat proyek .NET 8+ tanpa `<RuntimeIdentifier>` di dalam `.csproj`

Build gagal dengan pesan:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Konteks historis:** SDK sebelumnya menyertakan biner native dan memerlukan aset khusus platform untuk diresolusikan. Pemeriksaan Windows x64 di atas tidak memastikan apakah solusi sementara yang sama diperlukan di platform lain atau dengan versi SDK lainnya.

Hal ini didokumentasikan di MS Learn ([Cara menggunakan penyelesaian obrolan native](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), yang petunjuk menjalankannya menunjukkan:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Namun, pengguna harus mengingat `-r` flag ini setiap kali, yang mudah terlupakan.

**Solusi sementara:** Tambahkan fallback deteksi otomatis ke `.csproj` agar `dotnet run` dapat berfungsi tanpa flag apa pun:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` adalah properti MSBuild bawaan yang secara otomatis mengidentifikasi RID mesin host. Proyek pengujian SDK itu sendiri sudah menggunakan pola ini. Flag `-r` eksplisit tetap digunakan jika diberikan.

> **Catatan:** Lokakarya `.csproj` menyertakan fallback ini agar `dotnet run` dapat langsung digunakan di platform apa pun.

**Ekspektasi:** Templat `.csproj` dalam dokumentasi MS Learn seharusnya menyertakan pola deteksi otomatis ini agar pengguna tidak perlu mengingat `-r` flag tersebut.

---

## 4. JavaScript Whisper — Transkripsi Audio Menghasilkan Keluaran/Biner Kosong

**Status:** Keluaran biner kosong historis/tidak muncul kembali di Windows x64 dengan JavaScript SDK 1.2.4 dan `whisper-tiny`yang di-cache; WAV pendek lain menghasilkan teks dengan beberapa kesalahan pengenalan dan melaporkan durasi nol untuk rekaman berdurasi 23,4 detik. Pemeriksaan SDK 2.5.0 pada berkas pendek `AudioSession` juga menghasilkan teks, tetapi salah mengenali nama produk dan tidak mengembalikan durasi. Berkas historis asli masih belum diverifikasi.
**Tingkat keparahan:** Mayor
**Komponen:** Implementasi JavaScript Whisper (`foundry-local-whisper.mjs`) / `AudioSession`
**Reproduksi historis:** Dengan JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` menghasilkan keluaran kosong atau biner, bukan transkripsi teks.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Awalnya hanya berkas audio ke-5 yang menghasilkan keluaran kosong; pada v0.9.x, kelima berkas menghasilkan satu byte (`\ufffd`) alih-alih teks hasil transkripsi. Dalam pemeriksaan x64 yang lebih baru, `zava-customer-inquiry.wav` menghasilkan transkrip tidak kosong tanpa karakter pengganti, meskipun nama produk salah dikenali. Berkas historis `zava-product-description.wav` tidak ada dalam fixture saat ini.

**Ekspektasi:** `AudioSession` seharusnya menghasilkan transkripsi teks yang dapat digunakan. Bandingkan nama dan detail lainnya dengan rekaman; akurasi dapat bervariasi antar-model dan trek.

---

## 5. C Historis# Target Framework SDK 0.9.0

**Status:** Temuan historis SDK 0.9.0; laporan upstream terkait [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) telah ditutup
**Tingkat keparahan:** Kesenjangan dokumentasi
**Komponen:** `Microsoft.AI.Foundry.Local` Paket NuGet v0.9.0
**Perintah instalasi:** `dotnet add package Microsoft.AI.Foundry.Local`

Paket NuGet hanya menyertakan satu target framework:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Tidak ada `net9.0` atau `net10.0` TFM yang disertakan. Sebaliknya, paket pendamping `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) menyertakan `net8.0`, `net9.0`, `net10.0`, `net472`, dan `netstandard2.0`.

### Pengujian Kompatibilitas

| Target Framework | Build | Jalankan | Catatan |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Didukung secara resmi |
| net9.0 | ✅ | ✅ | Berhasil dibangun melalui kompatibilitas maju — digunakan dalam sampel lokakarya |
| net10.0 | ✅ | ✅ | Berhasil dibangun dan dijalankan melalui kompatibilitas maju dengan runtime .NET 10.0.3 |

Assembly net8.0 dimuat pada runtime yang lebih baru melalui mekanisme kompatibilitas maju .NET, sehingga build berhasil. Namun, hal ini tidak didokumentasikan dan tidak diuji oleh tim SDK.

Paket SDK 2.5.0 yang terpasang berisi `net8.0`, `net9.0` dan `netstandard2.0` assembly. Lokakarya ini menargetkan .NET 10; ketiga proyek berhasil dibangun di Windows x64, tetapi perilaku runtime saat ini pada perangkat ARM64 historis belum divalidasi ulang. Tabel ini hanya mencatat pengujian sebelumnya.

---

## Detail Lingkungan

| Komponen | Versi |
|-----------|---------|
| OS | Windows 11 ARM64 |
| Perangkat keras | Snapdragon X Elite (X1E78100) |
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
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->