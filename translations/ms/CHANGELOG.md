# Log perubahan — Foundry Local Workshop

Semua perubahan penting pada bengkel ini didokumenkan di bawah.

---

## Belum dikeluarkan — Penyegaran SDK dan bengkel

### Diubah
- Memindahkan contoh Python, JavaScript dan C# serta bahagian belakang Zava kepada API Foundry Local SDK semasa, termasuk penyambung Python Agent Framework dan sesi audio natif.
- Mengemas kini prasyarat bengkel kepada Python 3.11–3.14, Node.js 22+ dan .NET 10, serta menyelaraskan keperluan enjin pakej JavaScript.
- Menyegarkan panduan makmal dan README bahasa Inggeris agar selaras dengan arahan CLI semasa, penemuan keupayaan model, kitar hayat SDK dan pendaftaran model tersuai.
- Menjelaskan isu diketahui lama yang masih perlu disahkan dengan versi SDK dan perkakasan semasa.
- Menambah laporan pengesahan dan memulihkan latihan SDK dan ejen berpandukan.
- Menjadikan skrip pengesahan NPU tidak bergantung pada daftar keluar atau perihalan perkakasan tertentu.
- Memilih Agent Framework 1.28.0 untuk projek utama C# dan mencatatkan versi itu dalam makmal ejen tunggal.
- Mengemas kini JavaScript SDK kepada 2.5.0 dan menggunakan sesi natif untuk sembang dan transkripsi.

### Dibaiki
- Mengendalikan respons hakim yang tidak dijangka secara konsisten merentas contoh penilaian tanpa mereka skor lalai.
- Menggantikan pautan resipi Olive yang tidak tersedia dengan dokumentasi Olive yang boleh dicapai.
- Membetulkan laluan pelayan web JavaScript ke UI Zava yang dikongsi.
- Mengemas kini pautan maklumat platform selepas sauh huluan berubah.
- Mengabaikan fail WAV sampel yang baru dijana dan variasi fail persekitaran setempat.
- Melaporkan fail audio terjana yang tiada atau kosong sebagai ralat dan mengira fail sedia ada secara berasingan.
- Menyelesaikan dapatan lint untuk sampel Python dan projek akhir.
- Memastikan peristiwa semakan dan penilaian akhir projek akhir Python dibingkaikan dengan betul sebagai NDJSON.
- Menolak keputusan editor projek akhir yang tidak sah dan bukannya menganggapnya sebagai penerimaan.
- Mengekalkan audio PCM daripada fail WAV dengan bahagian RIFF lanjutan atau tambahan dalam sampel JavaScript dan C# untuk transkripsi.
- Membetulkan nombor bahagian panduan audio sampel, tempoh dan arahan penjanaan.

---

## 2026-03-11 — Bahagian 12 & 13, UI Web, Penulisan Semula Whisper, WinML/Pembetulan QNN dan Pengesahan

### Ditambah
- **Bahagian 12: Membina UI Web untuk Zava Creative Writer** — panduan makmal baharu (`labs/part12-zava-ui.md`) dengan latihan yang merangkumi NDJSON penstriman, pelayar `ReadableStream`, lencana status ejen langsung dan penstriman teks artikel masa nyata
- **Bahagian 13: Bengkel Selesai** — ringkasan makmal baharu (`labs/part13-workshop-complete.md`) dengan imbasan semula semua 12 bahagian, idea lanjutan dan pautan sumber
- **Bahagian hadapan UI Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — HTML vanila yang dikongsi/CSS/Antara muka pelayar JS yang digunakan oleh ketiga-tiga bahagian belakang
- **Pelayan HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — pelayan HTTP gaya Express baharu yang membalut orkestra untuk akses berasaskan pelayar
- **Bahagian belakang C# ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` dan `ZavaCreativeWriterWeb.csproj` — projek API minimal baharu yang menyediakan UI dan menstrim NDJSON
- **Penjana sampel audio:** `samples/audio/generate_samples.py` — skrip TTS luar talian yang menggunakan `pyttsx3` untuk menjana fail WAV bertema Zava bagi Bahagian 9
- **Sampel audio:** `samples/audio/zava-full-project-walkthrough.wav` — sampel audio baharu yang lebih panjang untuk menguji transkripsi
- **Skrip pengesahan:** `validate-npu-workaround.ps1` — skrip PowerShell automatik untuk mengesahkan penyelesaian sementara NPU/QNN merentas semua sampel C# sampel
- **SVG rajah Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Sokongan rentas platform WinML:** Ketiga-tiga fail C# `.csproj` fail (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) kini menggunakan TFM bersyarat dan rujukan pakej yang saling eksklusif untuk sokongan rentas platform. Pada Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (superset yang merangkumi pemalam QNN EP). Pada bukan Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (SDK asas). RID yang dikod keras `win-arm64` dalam projek Zava digantikan dengan pengesanan automatik. Penyelesaian sementara kebergantungan transitif mengecualikan aset natif daripada `Microsoft.ML.OnnxRuntime.Gpu.Linux` yang mempunyai rujukan win-arm64 yang rosak. Penyelesaian sementara NPU try-catch terdahulu telah dialih keluar daripada semua 7 fail C/fail# fail.

### Diubah
- **Bahagian 9 (Whisper):** Penulisan semula besar — JavaScript kini menggunakan `AudioClient` (`model.createAudioClient()`) terbina dalam SDK dan bukannya inferens ONNX Runtime manual; perihalan seni bina, jadual perbandingan dan rajah saluran paip dikemas kini untuk mencerminkan pendekatan JS/C# `AudioClient` berbanding pendekatan Python ONNX Runtime
- **Bahagian 11:** Mengemas kini pautan navigasi (kini menuju ke Bahagian 12); menambah rajah SVG terpapar untuk aliran panggilan alat dan jujukan
- **Bahagian 10:** Mengemas kini navigasi supaya menuju melalui Bahagian 12 dan bukannya menamatkan bengkel
- **Whisper Python (`foundry-local-whisper.py`):** Diperluas dengan sampel audio tambahan dan pengendalian ralat yang dipertingkat
- **Whisper JavaScript (`foundry-local-whisper.mjs`):** Ditulis semula untuk menggunakan `model.createAudioClient()` dengan `audioClient.transcribe()` dan bukannya sesi ONNX Runtime manual
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Dikemas kini untuk menyediakan fail UI statik bersama API
- **Konsol Zava C# konsol (`zava-creative-writer-local/src/csharp/Program.cs`):** Penyelesaian sementara NPU dialih keluar (kini dikendalikan oleh pakej WinML)
- **README.md:** Menambah bahagian Bahagian 12 dengan jadual sampel kod dan penambahan bahagian belakang; menambah bahagian Bahagian 13; mengemas kini objektif pembelajaran dan struktur projek
- **KNOWN-ISSUES.md:** Mengalih keluar Isu #7 (C# Varian Model NPU SDK — kini dikendalikan oleh pakej WinML). Menomborkan semula isu yang selebihnya kepada #1–#6. Mengemas kini butiran persekitaran dengan .NET SDK 10.0.104
- **AGENTS.md:** Mengemas kini pepohon struktur projek dengan entri `zava-creative-writer-local` baharu (`ui/`, `csharp-web/`, `server.mjs`); mengemas kini pakej utama C# serta butiran TFM bersyarat
- **makmal/part2-foundry-local-sdk.md:** Mengemas kini `.csproj` contoh untuk menunjukkan corak rentas platform penuh dengan TFM bersyarat, rujukan pakej saling eksklusif dan nota penerangan

### Disahkan
- Ketiga-tiga projek C# projek (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) berjaya dibina pada Windows ARM64
- Sampel sembang (`dotnet run chat`): model dimuatkan sebagai `phi-3.5-mini-instruct-qnn-npu:1` melalui WinML/QNN — varian NPU dimuatkan terus tanpa sandaran CPU
- Sampel ejen (`dotnet run agent`): berjalan hujung ke hujung dengan perbualan berbilang giliran, kod keluar 0
- Foundry Local CLI v0.8.117 dan SDK v0.9.0 pada .NET SDK 9.0.312

---

## 2026-03-11 — Pembetulan Kod, Pembersihan Model, Rajah Mermaid dan Pengesahan

### Dibaiki
- **Kesemua 21 sampel kod (7 Python, 7 JavaScript, 7 C#):** Ditambah `model.unload()` / `unload_model()` / `model.UnloadAsync()` pembersihan semasa keluar untuk menyelesaikan amaran kebocoran memori OGA (Isu Diketahui #4)
- **csharp/WhisperTranscription.cs:** Menggantikan laluan relatif `AppContext.BaseDirectory` yang rapuh dengan `FindSamplesDirectory()` yang menelusuri direktori ke atas untuk mencari `samples/audio` dengan andal (Isu Diketahui #7)
- **csharp/csharp.csproj:** Menggantikan nilai yang dikod keras `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` dengan sandaran pengesanan automatik menggunakan `$(NETCoreSdkRuntimeIdentifier)` supaya `dotnet run` berfungsi pada mana-mana platform tanpa bendera `-r` bendera ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Diubah
- **Bahagian 8:** Menukar rajah kotak ASCII gelung lelaran berpandukan penilaian kepada imej SVG terpapar
- **Bahagian 10:** Menukar rajah saluran paip kompilasi daripada anak panah ASCII kepada imej SVG terpapar
- **Bahagian 11:** Menukar rajah aliran panggilan alat dan jujukan kepada imej SVG terpapar
- **Bahagian 10:** Memindahkan bahagian "Bengkel Selesai!" ke Bahagian 11 (makmal terakhir); menggantikannya dengan pautan "Langkah Seterusnya"
- **KNOWN-ISSUES.md:** Pengesahan semula penuh semua isu terhadap CLI v0.8.117. Isu yang telah diselesaikan dialih keluar: Kebocoran Memori OGA (pembersihan ditambah), laluan Whisper (FindSamplesDirectory), inferens berterusan HTTP 500 (tidak dapat dihasilkan semula, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice batasan (kini berfungsi dengan `"required"` dan penyasaran fungsi khusus pada qwen2.5-0.5b). Isu Whisper JS dikemas kini — kini semua fail memulangkan output kosong/binari (regresi daripada v0.9.x, keterukan dinaikkan kepada Major). Dikemas kini #4 C# RID dengan penyelesaian sementara pengesanan automatik dan [#497](https://github.com/microsoft/Foundry-Local/issues/497) pautan. 7 isu terbuka masih ada.
- **javascript/foundry-local-whisper.mjs:** Membetulkan nama pemboleh ubah pembersihan (`whisperModel` → `model`)

### Disahkan
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — berjaya dijalankan dengan pembersihan
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — berjaya dijalankan dengan pembersihan
- C#: `dotnet build` berjaya dengan 0 amaran, 0 ralat (sasaran net9.0)
- Semua 7 fail Python lulus `py_compile` semakan sintaks
- Semua 7 fail JavaScript lulus `node --check` pengesahan sintaks

---

## 2026-03-10 — Bahagian 11: Panggilan Alat, Pengembangan API SDK dan Liputan Model

### Ditambah
- **Bahagian 11: Panggilan Alat dengan Model Setempat** — panduan makmal baharu (`labs/part11-tool-calling.md`) dengan 8 latihan yang merangkumi skema alat, aliran berbilang giliran, berbilang panggilan alat, alat tersuai, panggilan alat ChatClient dan `tool_choice`
- **Sampel Python:** `python/foundry-local-tool-calling.py` — panggilan alat dengan `get_weather`/`get_population` alat menggunakan OpenAI SDK
- **Sampel JavaScript:** `javascript/foundry-local-tool-calling.mjs` — panggilan alat menggunakan `ChatClient` (`model.createChatClient()`)
- **C# sampel:** `csharp/ToolCalling.cs` — panggilan alat menggunakan `ChatTool.CreateFunctionTool()` dengan OpenAI C# SDK
- **Bahagian 2, Latihan 7:** Natif `ChatClient` — `model.createChatClient()` (JS) dan `model.GetChatClientAsync()` (C#) sebagai alternatif kepada OpenAI SDK
- **Bahagian 2, Latihan 8:** Varian model dan pemilihan perkakasan — `selectVariant()`, `variants`, jadual varian NPU (7 model)
- **Bahagian 2, Latihan 9:** Naik taraf model dan penyegaran katalog — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Bahagian 2, Latihan 10:** Model penaakulan — `phi-4-mini-reasoning` dengan `<think>` contoh penghuraian tag
- **Bahagian 3, Latihan 4:** `createChatClient` sebagai alternatif kepada OpenAI SDK, dengan dokumentasi corak panggil balik penstriman
- **AGENTS.md:** Menambah konvensyen pengekodan Tool Calling, ChatClient dan Reasoning Models

### Diubah
- **Bahagian 1:** Katalog model diperluas — menambah phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Bahagian 2:** Jadual rujukan API diperluas — menambah `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Bahagian 2:** Menomborkan semula latihan 7-9 → 10-13 untuk menyediakan ruang bagi latihan baharu
- **Bahagian 3:** Mengemas kini jadual Inti Pati Utama untuk memasukkan ChatClient natif
- **README.md:** Menambah bahagian Bahagian 11 dengan jadual sampel kod; menambah objektif pembelajaran #11; mengemas kini pepohon struktur projek
- **csharp/Program.cs:** Menambah `toolcall` kes pada penghala CLI dan mengemas kini teks bantuan

---

## 2026-03-09 — Kemas Kini SDK v0.9.0, Bahasa Inggeris British dan Pusingan Pengesahan

### Diubah
- **Semua sampel kod (Python, JavaScript, C#):** Dikemas kini kepada API Foundry Local SDK v0.9.0 — membetulkan `await catalog.getModel()` (yang tiada `await`), mengemas kini `FoundryLocalManager` corak init, membetulkan penemuan titik akhir
- **Semua panduan makmal (Bahagian 1-10):** Ditukar kepada Bahasa Inggeris British (colour, catalogue, optimised dan sebagainya.)
- **Semua panduan makmal:** Contoh kod SDK dikemas kini agar sepadan dengan permukaan API v0.9.0
- **Semua panduan makmal:** Jadual rujukan API dan blok kod latihan dikemas kini
- **Pembaikan kritikal JavaScript:** Menambahkan yang hilang `await` pada `catalog.getModel()` — memulangkan nilai `Promise` bukannya `Model` objek, menyebabkan kegagalan senyap seterusnya

### Disahkan
- Semua sampel Python berjaya dijalankan dengan perkhidmatan Foundry Local
- Semua sampel JavaScript berjaya dijalankan (Node.js 18+)
- C# projek dibina dan dijalankan pada .NET 9.0 (keserasian ke hadapan daripada pemasangan SDK net8.0)
- 29 fail diubah suai dan disahkan merentas bengkel

---

## Indeks Fail

| Fail | Kemas Kini Terakhir | Penerangan |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Katalog model diperluas |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Latihan baharu 7-10, jadual API diperluas |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Latihan 4 baharu (ChatClient), dapatan utama dikemas kini |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + Bahasa Inggeris British |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + Bahasa Inggeris British |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + Bahasa Inggeris British |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + Bahasa Inggeris British |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Rajah Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + Bahasa Inggeris British |
| `labs/part10-custom-models.md` | 2026-03-11 | Rajah Mermaid, Workshop Complete dipindahkan ke Bahagian 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Makmal baharu, rajah Mermaid, bahagian Workshop Complete |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Baharu: sampel pemanggilan alat |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Baharu: sampel pemanggilan alat |
| `csharp/ToolCalling.cs` | 2026-03-10 | Baharu: sampel pemanggilan alat |
| `csharp/Program.cs` | 2026-03-10 | Ditambahkan `toolcall` arahan CLI |
| `README.md` | 2026-03-10 | Bahagian 11, struktur projek |
| `AGENTS.md` | 2026-03-10 | Konvensyen pemanggilan alat + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Isu yang telah diselesaikan dialih keluar #7, 6 isu terbuka masih berbaki |
| `csharp/csharp.csproj` | 2026-03-11 | TFM berbilang platform, WinML/rujukan SDK asas bersyarat |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM berbilang platform, RID dikesan secara automatik |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM berbilang platform, RID dikesan secara automatik |
| `csharp/BasicChat.cs` | 2026-03-11 | Cubaan NPU dialih keluar/penyelesaian sementara catch |
| `csharp/SingleAgent.cs` | 2026-03-11 | Cubaan NPU dialih keluar/penyelesaian sementara catch |
| `csharp/MultiAgent.cs` | 2026-03-11 | Cubaan NPU dialih keluar/penyelesaian sementara catch |
| `csharp/RagPipeline.cs` | 2026-03-11 | Cubaan NPU dialih keluar/penyelesaian sementara catch |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Cubaan NPU dialih keluar/penyelesaian sementara catch |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Contoh .csproj berbilang platform |
| `AGENTS.md` | 2026-03-11 | C dikemas kini# butiran pakej dan TFM |
| `CHANGELOG.md` | 2026-03-11 | Fail ini |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->