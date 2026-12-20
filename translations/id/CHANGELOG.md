# Log Perubahan — Foundry Local Workshop

Semua perubahan penting pada workshop ini didokumentasikan di bawah.

---

## Belum dirilis — Penyegaran SDK dan workshop

### Diubah
- Memigrasikan contoh Python, JavaScript, dan C# serta backend Zava ke API Foundry Local SDK terkini, termasuk konektor Python Agent Framework dan sesi audio native.
- Memperbarui prasyarat workshop ke Python 3.11–3.14, Node.js 22+, dan .NET 10, serta menyelaraskan persyaratan engine paket JavaScript.
- Memperbarui panduan lab berbahasa Inggris dan README untuk perintah CLI terkini, penemuan kapabilitas model, siklus hidup SDK, dan pendaftaran model kustom.
- Memperjelas masalah umum historis mana yang masih perlu divalidasi dengan versi SDK dan perangkat keras terkini.
- Menambahkan laporan validasi dan memulihkan latihan SDK dan agen terpandu.
- Membuat skrip validasi NPU tidak bergantung pada checkout atau deskripsi perangkat keras tertentu.
- Memilih Agent Framework 1.28.0 untuk proyek C# utama dan mencatat versinya di lab agen tunggal.
- Memperbarui JavaScript SDK ke 2.5.0 dan menggunakan sesi native untuk obrolan dan transkripsi.

### Diperbaiki
- Menangani respons juri yang tidak terduga secara konsisten di seluruh contoh evaluasi tanpa mengarang skor default.
- Mengganti tautan resep Olive yang tidak tersedia dengan dokumentasi Olive yang dapat diakses.
- Memperbaiki path server web JavaScript ke UI Zava bersama.
- Memperbarui tautan informasi platform setelah anchor upstream berubah.
- Mengabaikan file WAV contoh yang baru dihasilkan dan variasi file lingkungan lokal.
- Melaporkan file audio hasil pembuatan yang hilang atau kosong sebagai kesalahan dan menghitung file yang ada secara terpisah.
- Mengatasi temuan lint pada contoh Python dan proyek akhir.
- Memastikan revisi proyek akhir Python dan peristiwa evaluasi final dibingkai dengan benar sebagai NDJSON.
- Menolak keputusan editor proyek akhir yang tidak valid alih-alih menganggapnya sebagai persetujuan.
- Mempertahankan audio PCM dari file WAV dengan chunk RIFF yang diperluas atau tambahan dalam contoh JavaScript dan C# transkripsi.
- Memperbaiki nomor bagian, durasi, dan petunjuk pembuatan pada panduan audio contoh.

---

## 2026-03-11 — Bagian 12 & 13, UI Web, Penulisan Ulang Whisper, Perbaikan WinML/QNN, dan Validasi

### Ditambahkan
- **Bagian 12: Membangun UI Web untuk Zava Creative Writer** — panduan lab baru (`labs/part12-zava-ui.md`) dengan latihan yang mencakup streaming NDJSON, browser `ReadableStream`, lencana status agen langsung, dan streaming teks artikel secara waktu nyata
- **Bagian 13: Workshop Selesai** — lab rangkuman baru (`labs/part13-workshop-complete.md`) yang merangkum seluruh 12 bagian, gagasan lanjutan, dan tautan sumber daya
- **Frontend UI Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — antarmuka browser HTML/CSS/JS vanilla bersama yang digunakan oleh ketiga backend
- **Server HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — server HTTP baru bergaya Express yang membungkus orkestrator untuk akses berbasis browser
- **Backend C# ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` dan `ZavaCreativeWriterWeb.csproj` — proyek API minimal baru yang menyajikan UI dan melakukan streaming NDJSON
- **Pembuat contoh audio:** `samples/audio/generate_samples.py` — skrip TTS offline yang menggunakan `pyttsx3` untuk menghasilkan file WAV bertema Zava untuk Bagian 9
- **Contoh audio:** `samples/audio/zava-full-project-walkthrough.wav` — contoh audio baru yang lebih panjang untuk pengujian transkripsi
- **Skrip validasi:** `validate-npu-workaround.ps1` — skrip PowerShell otomatis untuk memvalidasi solusi sementara NPU/QNN di seluruh contoh C# sampel
- **SVG diagram Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Dukungan lintas platform WinML:** Ketiga file C# `.csproj` sekarang menggunakan TFM kondisional dan referensi paket yang saling eksklusif untuk dukungan lintas platform. Di Windows: (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) TFM + `net9.0-windows10.0.26100` superset yang menyertakan plugin QNN EP `Microsoft.AI.Foundry.Local.WinML` (. Di non-Windows:)TFM + `net9.0` SDK dasar `Microsoft.AI.Foundry.Local` (. RID yang dikodekan secara langsung)di proyek Zava diganti dengan deteksi otomatis. Solusi sementara dependensi transitif mengecualikan aset native dari `win-arm64` yang memiliki referensi win-arm64 rusak. Solusi sementara try `Microsoft.ML.OnnxRuntime.Gpu.Linux` catch NPU sebelumnya telah dihapus dari ketujuh file C/proyek.# Diubah

### Bagian 9
- **Whisper (Penulisan ulang besar — JavaScript kini menggunakan):** bawaan SDK alih-alih inferensi ONNX Runtime manual; deskripsi arsitektur, tabel perbandingan, dan diagram pipeline diperbarui agar mencerminkan pendekatan JS `AudioClient` (`model.createAudioClient()`) C/dibandingkan dengan pendekatan ONNX Runtime Python# `AudioClient` Bagian 11
- **Memperbarui tautan navigasi:** kini mengarah ke Bagian 12 (; menambahkan diagram SVG hasil render untuk alur pemanggilan alat dan urutan)Bagian 10
- **Memperbarui navigasi agar menuju Bagian 12 alih-alih mengakhiri workshop:** Whisper Python
- **Diperluas dengan contoh audio tambahan dan penanganan kesalahan yang lebih baik (`foundry-local-whisper.py`):** Whisper JavaScript
- **Ditulis ulang agar menggunakan (`foundry-local-whisper.mjs`):** dengan `model.createAudioClient()` alih-alih sesi ONNX Runtime manual `audioClient.transcribe()` Python FastAPI
- **Diperbarui agar menyajikan file UI statis bersama API (`zava-creative-writer-local/src/api/main.py`):** Konsol C Zava
- **Menghapus solusi sementara NPU# kini ditangani oleh paket WinML (`zava-creative-writer-local/src/csharp/Program.cs`):** README.md (Menambahkan bagian Bagian 12 dengan tabel contoh kode dan penambahan backend; menambahkan bagian Bagian 13; memperbarui tujuan pembelajaran dan struktur proyek)
- **KNOWN-ISSUES.md:** Menghapus Masalah
- **C:** Varian Model NPU SDK — kini ditangani oleh paket WinML #7 (. Menomori ulang masalah yang tersisa menjadi# 6. Memperbarui detail lingkungan dengan .NET SDK 10.0.104)AGENTS.md #1–#Memperbarui pohon struktur proyek dengan entri
- **baru:** ; memperbarui paket utama C `zava-creative-writer-local` lab (`ui/`, `csharp-web/`, `server.mjs`)part2-foundry-local-sdk.md# Memperbarui
- **contoh agar menunjukkan pola lintas platform lengkap dengan TFM kondisional, referensi paket yang saling eksklusif, dan catatan penjelas/Divalidasi:** Ketiga proyek C `.csproj` berhasil dibangun di Windows ARM64

### Contoh obrolan
- : model dimuat sebagai# melalui WinML (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) QNN — varian NPU dimuat langsung tanpa fallback CPU
- Contoh agen (`dotnet run chat`): berjalan dari awal hingga akhir dengan percakapan multi-giliran, kode keluar 0 `phi-3.5-mini-instruct-qnn-npu:1` Foundry Local CLI v0.8.117 dan SDK v0.9.0 pada .NET SDK 9.0.312/2026-03-11 — Perbaikan Kode, Pembersihan Model, Diagram Mermaid, dan Validasi
- Diperbaiki (`dotnet run agent`)Semua 21 contoh kode
- 7 Python, 7 JavaScript, 7 C

---

## Menambahkan

### pembersihan saat keluar untuk mengatasi peringatan kebocoran memori OGA
- **Masalah Umum (csharp#):** WhisperTranscription.cs `model.unload()` / `unload_model()` / `model.UnloadAsync()` Mengganti (path relatif yang rapuh dengan #4)
- **yang menelusuri direktori ke atas untuk menemukan/secara andal:** Masalah Umum `AppContext.BaseDirectory` csharp `FindSamplesDirectory()` csharp.csproj `samples/audio` Mengganti (yang dikodekan secara langsung dengan fallback deteksi otomatis menggunakan #7)
- **agar/berfungsi di platform apa pun tanpa flag:** Foundry-Local `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` Diubah `$(NETCoreSdkRuntimeIdentifier)` Bagian 8 `dotnet run` Mengubah diagram loop iterasi berbasis evaluasi dari diagram kotak ASCII menjadi gambar SVG hasil render `-r` Bagian 10 ([Mengubah diagram pipeline kompilasi dari panah ASCII menjadi gambar SVG hasil render#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Bagian 11
- **Mengubah diagram alur dan urutan pemanggilan alat menjadi gambar SVG hasil render:** Bagian 10
- **Memindahkan bagian "Workshop Selesai:** " ke Bagian 11
- **lab terakhir:** ; menggantinya dengan tautan "Langkah Berikutnya"
- **KNOWN-ISSUES.md:** Validasi ulang lengkap semua masalah terhadap CLI v0.8.117. Menghapus masalah yang telah terselesaikan: Kebocoran Memori OGA!pembersihan ditambahkan (, path Whisper)FindSamplesDirectory
- **, inferensi berkelanjutan HTTP 500:** tidak dapat direproduksi, (batasan)kini berfungsi dengan (dan penargetan fungsi tertentu pada qwen2.5-0.5b). Masalah Whisper JS diperbarui — kini semua file menghasilkan (keluaran biner kosong [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice regresi dari v0.9.x, tingkat keparahan dinaikkan menjadi Mayor (. Memperbarui `"required"` RID C)dengan solusi sementara deteksi otomatis dan/tautan. Masih ada 7 masalah terbuka. (javascript)foundry-local-whisper.mjs #Memperbaiki nama variabel pembersihan# Divalidasi [#497](https://github.com/microsoft/Foundry-Local/issues/497) Python:
- **— berhasil dijalankan dengan pembersihan/JavaScript::** — berhasil dijalankan dengan pembersihan (`whisperModel` → `model`)

### C
- berhasil dengan 0 peringatan, 0 kesalahan `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` target net9.0
- Semua 7 file Python lolos `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` pemeriksaan sintaks
- Semua 7 file JavaScript lolos#: `dotnet build` validasi sintaks (2026-03-10 — Bagian 11: Pemanggilan Alat, Perluasan API SDK, dan Cakupan Model)
- Ditambahkan `py_compile` Bagian 11: Pemanggilan Alat dengan Model Lokal
- — panduan lab baru `node --check` dengan 8 latihan yang mencakup skema alat, alur multi-giliran, beberapa pemanggilan alat, alat kustom, pemanggilan alat ChatClient, dan

---

## Contoh Python

### — pemanggilan alat dengan
- **alat menggunakan OpenAI SDK** Contoh JavaScript (`labs/part11-tool-calling.md`) — pemanggilan alat menggunakan `tool_choice`
- **native SDK:** `python/foundry-local-tool-calling.py` Contoh C `get_weather`/`get_population` — pemanggilan alat menggunakan
- **dengan OpenAI C:** `javascript/foundry-local-tool-calling.mjs` SDK `ChatClient` (`model.createChatClient()`)
- **Bagian 2, Latihan 7# Native:** `csharp/ToolCalling.cs` JS `ChatTool.CreateFunctionTool()` dan# C
- **sebagai alternatif OpenAI SDK:** Bagian 2, Latihan 8 `ChatClient` — `model.createChatClient()` (Varian model dan pemilihan perangkat keras —) , tabel varian NPU `model.GetChatClientAsync()` (7 model#) Bagian 2, Latihan 9
- **Peningkatan model dan penyegaran katalog —:** Bagian 2, Latihan 10 `selectVariant()`, `variants`Model penalaran — (dengan)
- **contoh penguraian tag:** Bagian 3, Latihan 4 `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **sebagai alternatif OpenAI SDK, dengan dokumentasi pola callback streaming:** AGENTS.md `phi-4-mini-reasoning` Menambahkan konvensi pengodean Tool Calling, ChatClient, dan Reasoning Models `<think>` Diubah
- **Bagian 1:** `createChatClient` Katalog model diperluas — menambahkan phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Bagian 2:** Tabel referensi API diperluas — menambahkan

### Bagian 2
- **Menomori ulang latihan 7–9 → 10–13 untuk mengakomodasi latihan baru:** Bagian 3
- **Memperbarui tabel Ringkasan Utama agar menyertakan ChatClient native:** README.md `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Menambahkan bagian Bagian 11 dengan tabel contoh kode; menambahkan tujuan pembelajaran:** 11; memperbarui pohon struktur proyek
- **csharp:** Program.cs
- **Menambahkan:** kasus ke perute CLI dan memperbarui teks bantuan #2026-03-09 — Pembaruan SDK v0.9.0, Bahasa Inggris Britania, dan Putaran Validasi
- **Diubah/Semua contoh kode:** Python, JavaScript, C `toolcall` Diperbarui ke API Foundry Local SDK v0.9.0 — memperbaiki

---

## yang sebelumnya hilang

### , memperbarui
- **pola init, memperbaiki penemuan endpoint (Semua panduan lab#):** Bagian 1–10 `await catalog.getModel()` (Dialihbahasakan ke Bahasa Inggris Britania `await`)colour, catalogue, optimised, dan sebagainya. `FoundryLocalManager` placeholder?
- **placeholder? (placeholder?):** placeholder? (placeholder?)
- **Semua panduan lab:** Contoh kode SDK diperbarui agar sesuai dengan cakupan API v0.9.0
- **Semua panduan lab:** Tabel referensi API dan blok kode latihan diperbarui
- **Perbaikan kritis JavaScript:** Menambahkan yang hilang `await` pada `catalog.getModel()` — mengembalikan sebuah `Promise` bukan sebuah `Model` objek, sehingga menyebabkan kegagalan senyap di tahap selanjutnya

### Telah divalidasi
- Semua sampel Python berhasil dijalankan dengan layanan Foundry Local
- Semua sampel JavaScript berhasil dijalankan (Node.js 18+)
- C# proyek dapat dibangun dan dijalankan pada .NET 9.0 (kompatibel dengan net8.0 SDK assembly untuk kompatibilitas ke depan)
- 29 file diubah dan divalidasi di seluruh lokakarya

---

## Indeks File

| File | Terakhir Diperbarui | Deskripsi |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Katalog model diperluas |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Latihan baru 7–10, tabel API diperluas |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Latihan 4 baru (ChatClient), poin-poin penting diperbarui |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + Inggris Britania |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + Inggris Britania |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + Inggris Britania |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + Inggris Britania |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Diagram Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + Inggris Britania |
| `labs/part10-custom-models.md` | 2026-03-11 | Diagram Mermaid, Workshop Complete dipindahkan ke Bagian 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Lab baru, diagram Mermaid, bagian Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Baru: sampel pemanggilan alat |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Baru: sampel pemanggilan alat |
| `csharp/ToolCalling.cs` | 2026-03-10 | Baru: sampel pemanggilan alat |
| `csharp/Program.cs` | 2026-03-10 | Ditambahkan `toolcall` perintah CLI |
| `README.md` | 2026-03-10 | Bagian 11, struktur proyek |
| `AGENTS.md` | 2026-03-10 | Konvensi pemanggilan alat + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Masalah yang telah diselesaikan dihapus #7, tersisa 6 masalah terbuka |
| `csharp/csharp.csproj` | 2026-03-11 | TFM lintas platform, WinML/referensi kondisional SDK dasar |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM lintas platform, deteksi otomatis RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM lintas platform, deteksi otomatis RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Percobaan NPU dihapus/solusi sementara catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Percobaan NPU dihapus/solusi sementara catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Percobaan NPU dihapus/solusi sementara catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Percobaan NPU dihapus/solusi sementara catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Percobaan NPU dihapus/solusi sementara catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Contoh .csproj lintas platform |
| `AGENTS.md` | 2026-03-11 | C diperbarui# detail paket dan TFM |
| `CHANGELOG.md` | 2026-03-11 | File ini |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->