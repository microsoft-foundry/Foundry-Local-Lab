# Petunjuk untuk Agen Coding

File ini memberikan konteks bagi agen coding AI (GitHub Copilot, Copilot Workspace, Codex, dll.) yang bekerja di repositori ini.

## Ikhtisar Proyek

Ini adalah **lokakarya praktik langsung** untuk membangun aplikasi AI dengan [Foundry Local](https://foundrylocal.ai) — runtime ringan yang mengunduh, mengelola, dan menyajikan model bahasa sepenuhnya di perangkat melalui API yang kompatibel dengan OpenAI. Lokakarya ini mencakup panduan lab langkah demi langkah dan contoh kode yang dapat dijalankan dalam Python, JavaScript, dan C#.

## Struktur Repositori

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Detail Bahasa & Framework

### Python
- **Lokasi:** `python/`, `zava-creative-writer-local/src/api/`
- **Dependensi:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Paket utama:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Rentang versi yang didukung untuk lokakarya:** Python 3.11–3.14 (Persyaratan konektor Agent Framework)
- **Jalankan:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Lokasi:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Dependensi:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Paket utama:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Kedua manifest JavaScript menetapkan versi `foundry-local-sdk` 2.5.0.
- **Sistem modul:** Modul ES (`.mjs` file, `"type": "module"`)
- **Versi minimum:** Node.js 22+
- **Jalankan:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Lokasi:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **File proyek:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Paket utama:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Target:** .NET 10.0 (TFM bersyarat: `net10.0-windows10.0.26100` di Windows, `net10.0` di tempat lain)
- **Jalankan:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Konvensi Coding

### Umum
- Semua contoh kode adalah **contoh mandiri dalam satu file** — tanpa pustaka utilitas atau abstraksi bersama.
- Setiap contoh dapat dijalankan secara mandiri setelah dependensinya sendiri dipasang.
- Kunci API menggunakan placeholder palsu yang jelas, seperti `"foundry-local"` atau `"not-required"`.
- Temukan URL layanan lokal dinamis saat runtime (`manager.urls[0]` dalam Python dan JavaScript), lalu tambahkan `/v1` untuk klien OpenAI.
- Foundry Local SDK menangani pengaktifan layanan dan penemuan endpoint; utamakan pola SDK daripada port yang di-hard-code.

### Python
- Gunakan `openai` SDK dengan `OpenAI(base_url=..., api_key="not-required")`.
- Inisialisasi `FoundryLocalManager` dengan `Configuration` dari `foundry_local_sdk`, lalu gunakan `FoundryLocalManager.instance` untuk siklus hidup yang dikelola SDK.
- Streaming: lakukan iterasi pada `stream` objek dengan `for chunk in stream:`.
- Tidak ada anotasi tipe dalam file contoh (agar contoh tetap ringkas bagi peserta lokakarya).

### JavaScript
- Sintaks modul ES: `import ... from "..."`.
- Buat manager dengan `FoundryLocalManager.create({ appName })`, lalu dapatkan dan muat model melalui `manager.catalog`.
- Untuk chat native, gunakan `ChatSession`, `Request` dan `Item`; konsumsi `processStreamingRequest()` dengan `for await` dan buang sesi serta manager.
- Contoh Whisper menggunakan `AudioSession` dan `Item.audioFromUri()`; periksa `speechResult` teks yang dikembalikan.
- Untuk contoh HTTP yang kompatibel dengan OpenAI, jalankan layanan web dan gunakan `OpenAI` dari `"openai"` dengan URL yang ditemukan.
- Tingkat atas `await` digunakan di seluruh contoh.

### C#
- Nullable diaktifkan, implicit usings, .NET 10.
- Gunakan `FoundryLocalManager.CreateAsync()` dan `manager.StartWebServiceAsync()` untuk siklus hidup yang dikelola SDK.
- Streaming: `CompleteChatStreaming()` dengan `foreach (var update in completionUpdates)`.
- Utama `csharp/Program.cs` adalah router CLI yang mendispatch ke metode statis `RunAsync()` .

### Pemanggilan Tool
- Dukungan pemanggilan tool berbeda-beda menurut model dan variannya; periksa metadata katalog terkini.
- Skema tool mengikuti format JSON pemanggilan fungsi OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Percakapan menggunakan pola multi-giliran: pengguna → asisten (tool_calls) → tool (hasil) → asisten (jawaban akhir).
- Nilai `tool_call_id` dalam pesan hasil tool harus cocok dengan `id` dari pemanggilan tool oleh model.
- Contoh-contoh tersebut menggunakan klien yang kompatibel dengan OpenAI; C# mendefinisikan tool dengan `ChatTool.CreateFunctionTool()`.

### Klien SDK Native
- JavaScript SDK 2.5.0 mendukung native `ChatSession` dan `AudioSession`. Direct `ChatClient` dan `AudioClient` versi lamanya sudah usang; `completeStreamingChat()` mengembalikan iterable asinkron.
- Contoh pemanggilan tool JavaScript tetap menggunakan HTTP yang kompatibel dengan OpenAI karena pemvalidasian pesan langsung menolak pemanggilan tool asisten dengan konten null. `ChatClient` validasi pesan menolak pemanggilan tool asisten dengan konten null.
- API native berbeda-beda menurut versi SDK; gunakan contoh dari [referensi SDK terkini](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) untuk paket yang terpasang.

### Model Penalaran
- Penanda penalaran berbeda-beda menurut model. Periksa dokumentasi model yang dipilih sebelum menguraikannya.

## Panduan Lab

File lab berada di `labs/` dalam format Markdown. Susunannya konsisten:
- Gambar logo di header
- Judul dan kotak sorotan tujuan
- Ikhtisar, Tujuan Pembelajaran, Prasyarat
- Bagian penjelasan konsep dengan diagram
- Latihan bernomor dengan blok kode dan keluaran yang diharapkan
- Tabel ringkasan, Poin Penting, Bacaan Lanjutan
- Tautan navigasi ke bagian berikutnya

Saat mengedit konten lab:
- Pertahankan gaya pemformatan Markdown dan hierarki bagian yang sudah ada.
- Blok kode harus mencantumkan bahasa (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Sediakan varian bash dan PowerShell untuk perintah shell jika sistem operasi berpengaruh.
- Gunakan gaya `> **Note:**`, `> **Tip:**`dan `> **Troubleshooting:**` untuk kotak sorotan.
- Tabel menggunakan format `| Header | Header |` pipa.

## Perintah Build & Test

| Tindakan | Perintah |
|--------|---------|
| **Contoh Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Contoh JS** | `cd javascript && npm install && node <script>.mjs` |
| **Contoh# C** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Buat diagram** | `npx mmdc -i <input>.mmd -o <output>.svg` (memerlukan root `npm install`) |

## Dependensi Eksternal

- **CLI Foundry Local** digunakan untuk latihan CLI (`winget install Microsoft.FoundryLocal` atau `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Opsional dari SDK **layanan web Foundry Local** menyediakan REST API yang kompatibel dengan OpenAI pada port dinamis.
- Tidak diperlukan layanan cloud, kunci API, atau langganan Azure untuk menjalankan contoh apa pun.
- Bagian 10 (model kustom) juga memerlukan `onnxruntime-genai` dan mengunduh bobot model dari Hugging Face.

## File yang Tidak Boleh Di-commit

File `.gitignore` seharusnya dikecualikan oleh (dan memang demikian untuk sebagian besar):
- `.venv/` — lingkungan virtual Python
- `node_modules/` — dependensi npm
- `models/` — keluaran model ONNX yang dikompilasi (file biner besar yang dihasilkan oleh Bagian 10)
- `cache_dir/` — cache unduhan model Hugging Face
- `.olive-cache/` — direktori kerja Microsoft Olive
- `samples/audio/*.wav` — sampel audio yang dihasilkan (dibuat ulang melalui `python samples/audio/generate_samples.py`)
- Artefak build Python standar (`__pycache__/`, `*.egg-info/`, `dist/`, dll.)

## Lisensi

MIT — lihat `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->