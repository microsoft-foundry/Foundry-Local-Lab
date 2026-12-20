<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Lokakarya Foundry Local - Membangun Aplikasi AI di Perangkat

Lokakarya praktik langsung untuk menjalankan model bahasa di komputer Anda sendiri dan membangun aplikasi cerdas dengan [Foundry Local](https://foundrylocal.ai) serta [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Apa itu Foundry Local?** Foundry Local adalah runtime ringan yang memungkinkan Anda mengunduh, mengelola, dan menyajikan model bahasa sepenuhnya di perangkat keras Anda. Runtime ini menyediakan **API yang kompatibel dengan OpenAI** sehingga alat atau SDK apa pun yang mendukung OpenAI dapat terhubung—tanpa perlu akun cloud.

### 🌐 Dukungan Multibahasa

#### Didukung melalui GitHub Action (Otomatis & Selalu Terkini)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Tionghoa (Sederhana)](../zh-CN/README.md) | [Tionghoa (Tradisional, Hong Kong)](../zh-HK/README.md) | [Tionghoa (Tradisional, Makau)](../zh-MO/README.md) | [Tionghoa (Tradisional, Taiwan)](../zh-TW/README.md) | [Kroasia](../hr/README.md) | [Ceko](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finlandia](../fi/README.md) | [Prancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungaria](../hu/README.md) | [Indonesia](./README.md) | [Italia](../it/README.md) | [Jepang](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lituania](../lt/README.md) | [Melayu](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepali](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norwegia](../no/README.md) | [Persia (Farsi)](../fa/README.md) | [Polandia](../pl/README.md) | [Portugis (Brasil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Rumania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Sirilik)](../sr/README.md) | [Slovakia](../sk/README.md) | [Slovenia](../sl/README.md) | [Spanyol](../es/README.md) | [Swahili](../sw/README.md) | [Swedia](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraina](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih suka mengkloning secara lokal?**
>
> Repositori ini mencakup terjemahan ke lebih dari 50 bahasa sehingga ukuran unduhannya jauh lebih besar. Untuk mengkloning tanpa terjemahan, gunakan sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Cara ini menyediakan semua yang Anda perlukan untuk menyelesaikan kursus dengan unduhan yang jauh lebih cepat.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Tujuan Pembelajaran

Di akhir lokakarya ini, Anda akan mampu:

| # | Tujuan |
|---|-----------|
| 1 | Menginstal Foundry Local dan mengelola model dengan CLI |
| 2 | Menguasai API Foundry Local SDK untuk pengelolaan model secara terprogram |
| 3 | Terhubung ke server inferensi lokal menggunakan Python, JavaScript, dan C# SDK |
| 4 | Membangun pipeline Retrieval-Augmented Generation (RAG) yang mendasarkan jawaban pada data Anda sendiri |
| 5 | Membuat agen AI dengan instruksi dan persona yang tersimpan |
| 6 | Mengorkestrasi alur kerja multi-agen dengan siklus umpan balik |
| 7 | Menjelajahi aplikasi proyek akhir bergaya produksi - Zava Creative Writer |
| 8 | Membangun kerangka evaluasi dengan himpunan data acuan dan penilaian LLM-as-judge |
| 9 | Mentranskripsikan audio dengan Whisper - mengubah ucapan menjadi teks di perangkat menggunakan Foundry Local SDK |
| 10 | Mengompilasi dan menjalankan model kustom atau Hugging Face dengan ONNX Runtime GenAI dan Foundry Local |
| 11 | Memungkinkan model lokal memanggil fungsi eksternal dengan pola pemanggilan alat |
| 12 | Membangun UI berbasis browser untuk Zava Creative Writer dengan streaming waktu nyata |

---

## Prasyarat

| Persyaratan | Detail |
|-------------|---------|
| **Perangkat keras** | Persyaratan bervariasi menurut model dan penyedia eksekusi; pastikan tersedia cukup memori dan ruang disk untuk varian yang dipilih. |
| **OS** | Windows, macOS di Apple silicon, atau Linux yang didukung. Lihat [platform yang didukung](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Instal melalui `winget install Microsoft.FoundryLocal` (Windows) atau `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Lihat [referensi CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) dan [rilis](https://github.com/microsoft/Foundry-Local/releases) untuk detail instalasi. |
| **Runtime bahasa** | **Python 3.11–3.14**, **.SDK .NET 10**, atau **Node.js 22+**, tergantung jalur yang Anda pilih |
| **Git** | Untuk mengkloning repositori ini |

---

## Memulai

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Bahasa | Mulai Cepat |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Bagian Lokakarya

### Bagian 1: Memulai dengan Foundry Local

**Panduan lab:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Apa itu Foundry Local dan cara kerjanya
- Menginstal CLI di Windows dan macOS
- Menjelajahi model - mencantumkan, mengunduh, menjalankan
- Memahami alias model dan port dinamis

---

### Bagian 2: Pendalaman Foundry Local SDK

**Panduan lab:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Mengapa menggunakan SDK alih-alih CLI untuk pengembangan aplikasi
- Pola SDK terkini untuk Python, JavaScript, dan C#
- Pengelolaan layanan, penelusuran katalog, siklus hidup model (mengunduh, memuat, membongkar)
- Pola mulai cepat: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadata model, alias, dan pemilihan varian yang bergantung pada perangkat keras

---

### Bagian 3: SDK dan API

**Panduan lab:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Menghubungkan ke Foundry Local dari Python, JavaScript, dan C#
- Menggunakan Foundry Local SDK untuk mengelola layanan secara terprogram
- Streaming penyelesaian obrolan melalui API yang kompatibel dengan OpenAI
- Referensi metode SDK untuk setiap bahasa

**Contoh kode:**

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Obrolan streaming dasar |
| C# | `csharp/BasicChat.cs` | Obrolan streaming dengan .NET |
| JavaScript | `javascript/foundry-local.mjs` | Obrolan streaming dengan Node.js |

---

### Bagian 4: Retrieval-Augmented Generation (RAG)

**Panduan lab:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Apa itu RAG dan mengapa penting
- Membangun basis pengetahuan dalam memori
- Pengambilan berbasis tumpang tindih kata kunci dengan pemberian skor
- Menyusun prompt sistem yang berlandaskan data
- Menjalankan pipeline RAG lengkap di perangkat

**Contoh kode:**

| Bahasa | File |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Bagian 5: Membangun Agen AI

**Panduan lab:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Apa itu agen AI (dibandingkan dengan pemanggilan LLM biasa)
- Pola `ChatAgent` dan Microsoft Agent Framework
- Instruksi sistem, persona, dan percakapan multi-giliran
- Output terstruktur (JSON) dari agen

**Contoh kode:**

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Agen tunggal dengan Agent Framework |
| C# | `csharp/SingleAgent.cs` | Agen tunggal (pola ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Agen tunggal (pola ChatAgent) |

---

### Bagian 6: Alur Kerja Multi-Agen

**Panduan lab:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Pipeline multi-agen: Peneliti → Penulis → Editor
- Orkestrasi berurutan dan siklus umpan balik
- Konfigurasi bersama dan serah terima terstruktur
- Merancang alur kerja multi-agen Anda sendiri

**Contoh kode:**

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Pipeline tiga agen |
| C# | `csharp/MultiAgent.cs` | Pipeline tiga agen |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Pipeline tiga agen |

---

### Bagian 7: Zava Creative Writer - Aplikasi Proyek Akhir

**Panduan lab:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Aplikasi multi-agen bergaya produksi dengan 4 agen khusus
- Pipeline berurutan dengan siklus umpan balik yang dipandu evaluator
- Output streaming, pencarian katalog produk, serah terima JSON terstruktur
- Implementasi lengkap dalam Python (FastAPI), JavaScript (CLI Node.js), dan C# (Konsol .NET)

**Contoh kode:**

| Bahasa | Direktori | Deskripsi |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Layanan web FastAPI dengan orkestrator |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplikasi CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Aplikasi konsol .NET 10 |

---

### Bagian 8: Pengembangan Berbasis Evaluasi

**Panduan lab:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Membangun kerangka evaluasi sistematis untuk agen AI menggunakan himpunan data acuan
- Pemeriksaan berbasis aturan (panjang, cakupan kata kunci, istilah terlarang) + penilaian LLM-as-judge
- Perbandingan berdampingan varian prompt dengan kartu skor agregat
- Mengembangkan pola agen Zava Editor dari Bagian 7 menjadi rangkaian pengujian luring
- Python, JavaScript, dan C# jalur

**Contoh kode:**

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Kerangka evaluasi |
| C# | `csharp/AgentEvaluation.cs` | Kerangka evaluasi |
| JavaScript | `javascript/foundry-local-eval.mjs` | Kerangka evaluasi |

---

### Bagian 9: Transkripsi Suara dengan Whisper

**Panduan lab:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transkripsi ucapan menjadi teks menggunakan OpenAI Whisper yang berjalan secara lokal
- Pemrosesan audio yang mengutamakan privasi - audio tidak pernah meninggalkan perangkat Anda
- Python, JavaScript, dan C# jalur; contoh JavaScript menggunakan `AudioSession`
- Mencakup file audio sampel bertema Zava untuk latihan langsung

**Contoh kode:**

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transkripsi suara Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transkripsi suara Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transkripsi suara Whisper |

> **Catatan:** Contoh ini menggunakan Foundry Local SDK untuk mengunduh dan memuat model Whisper, lalu melakukan transkripsi menggunakan sesi atau klien audio native. Periksa katalog untuk mengetahui alias Whisper yang tersedia. Pengunduhan model memerlukan akses internet; inferensi berjalan secara lokal.

---

### Bagian 10: Menggunakan Model Kustom atau Hugging Face

**Panduan lab:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Mengompilasi model Hugging Face ke format ONNX yang dioptimalkan menggunakan ONNX Runtime GenAI model builder
- Kompilasi khusus perangkat keras (CPU, GPU NVIDIA, DirectML, WebGPU) dan kuantisasi (int4, fp16, bf16)
- Membuat file konfigurasi templat chat untuk Foundry Local
- Menambahkan model yang dikompilasi ke cache Foundry Local
- Menjalankan model kustom melalui CLI, REST API, dan OpenAI SDK
- Contoh referensi: mengompilasi Qwen/Qwen3-0.6B dari awal hingga akhir

---

### Bagian 11: Pemanggilan Tool dengan Model Lokal

**Panduan lab:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Mengaktifkan model lokal untuk memanggil fungsi eksternal (tool/pemanggilan fungsi)
- Mendefinisikan skema tool menggunakan format pemanggilan fungsi OpenAI
- Menangani alur percakapan pemanggilan tool dengan beberapa giliran
- Menjalankan pemanggilan tool secara lokal dan mengembalikan hasilnya ke model
- Memeriksa kemampuan model sebelum menggunakan pemanggilan tool
- Menggunakan klien yang kompatibel dengan OpenAI untuk pemanggilan tool

**Contoh kode:**

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Pemanggilan tool untuk cuaca/tool populasi |
| C# | `csharp/ToolCalling.cs` | Pemanggilan tool dengan .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Pemanggilan tool dengan klien OpenAI |

---

### Bagian 12: Membangun UI Web untuk Zava Creative Writer

**Panduan lab:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Menambahkan antarmuka front-end berbasis browser ke Zava Creative Writer
- Menyajikan UI bersama dari Python (FastAPI), JavaScript (Node.js HTTP), dan C# (ASP.NET Core)
- Menggunakan NDJSON streaming di browser dengan Fetch API dan ReadableStream
- Lencana status agen langsung dan streaming teks artikel secara real-time

**Kode (UI bersama):**

| File | Deskripsi |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Tata letak halaman |
| `zava-creative-writer-local/ui/style.css` | Penataan gaya |
| `zava-creative-writer-local/ui/app.js` | Logika pembaca stream dan pembaruan DOM |

**Penambahan backend:**

| Bahasa | File | Deskripsi |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Diperbarui untuk menyajikan UI statis |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Server HTTP baru yang membungkus orkestrator |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Proyek minimal API ASP.NET Core baru |

---

### Bagian 13: Lokakarya Selesai

**Panduan lab:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Ringkasan semua yang telah Anda buat dalam 12 bagian
- Ide lebih lanjut untuk mengembangkan aplikasi Anda
- Tautan ke sumber daya dan dokumentasi

---

## Struktur Proyek

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Sumber Daya

| Sumber daya | Tautan |
|----------|------|
| Situs web Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalog model | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Panduan memulai | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Referensi Foundry Local SDK | [Microsoft Learn - Referensi SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Lisensi

Proyek ini dilisensikan berdasarkan [Lisensi MIT](../../LICENSE).

---

**Selamat berkarya! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->