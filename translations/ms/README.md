<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Bengkel Foundry Local - Bina Aplikasi AI pada Peranti

Bengkel amali untuk menjalankan model bahasa pada komputer anda sendiri dan membina aplikasi pintar dengan [Foundry Local](https://foundrylocal.ai) dan [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Apakah Foundry Local?** Foundry Local ialah masa jalan ringan yang membolehkan anda memuat turun, mengurus dan menyediakan model bahasa sepenuhnya pada perkakasan anda. Ia menyediakan **API yang serasi dengan OpenAI** supaya sebarang alat atau SDK yang menyokong OpenAI boleh disambungkan - tanpa memerlukan akaun awan.

### 🌐 Sokongan Berbilang Bahasa

#### Disokong melalui Tindakan GitHub (Automatik & Sentiasa Terkini)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arab](../ar/README.md) | [Benggali](../bn/README.md) | [Bulgaria](../bg/README.md) | [Burma (Myanmar)](../my/README.md) | [Cina (Ringkas)](../zh-CN/README.md) | [Cina (Tradisional, Hong Kong)](../zh-HK/README.md) | [Cina (Tradisional, Macau)](../zh-MO/README.md) | [Cina (Tradisional, Taiwan)](../zh-TW/README.md) | [Croatia](../hr/README.md) | [Czech](../cs/README.md) | [Denmark](../da/README.md) | [Belanda](../nl/README.md) | [Estonia](../et/README.md) | [Finland](../fi/README.md) | [Perancis](../fr/README.md) | [Jerman](../de/README.md) | [Yunani](../el/README.md) | [Ibrani](../he/README.md) | [Hindi](../hi/README.md) | [Hungary](../hu/README.md) | [Indonesia](../id/README.md) | [Itali](../it/README.md) | [Jepun](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Korea](../ko/README.md) | [Lithuania](../lt/README.md) | [Melayu](./README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Nepal](../ne/README.md) | [Pidgin Nigeria](../pcm/README.md) | [Norway](../no/README.md) | [Parsi (Farsi)](../fa/README.md) | [Poland](../pl/README.md) | [Portugis (Brazil)](../pt-BR/README.md) | [Portugis (Portugal)](../pt-PT/README.md) | [Punjabi (Gurmukhi)](../pa/README.md) | [Romania](../ro/README.md) | [Rusia](../ru/README.md) | [Serbia (Siril)](../sr/README.md) | [Slovak](../sk/README.md) | [Slovenia](../sl/README.md) | [Sepanyol](../es/README.md) | [Swahili](../sw/README.md) | [Sweden](../sv/README.md) | [Tagalog (Filipina)](../tl/README.md) | [Tamil](../ta/README.md) | [Telugu](../te/README.md) | [Thai](../th/README.md) | [Turki](../tr/README.md) | [Ukraine](../uk/README.md) | [Urdu](../ur/README.md) | [Vietnam](../vi/README.md)

> **Lebih suka mengklon secara setempat?**
>
> Repositori ini merangkumi terjemahan dalam lebih 50 bahasa, yang meningkatkan saiz muat turun dengan ketara. Untuk mengklon tanpa terjemahan, gunakan daftar keluar jarang:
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
> Ini menyediakan semua yang anda perlukan untuk menamatkan kursus dengan muat turun yang jauh lebih pantas.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Objektif Pembelajaran

Pada akhir bengkel ini, anda akan dapat:

| # | Objektif |
|---|-----------|
| 1 | Memasang Foundry Local dan mengurus model dengan CLI |
| 2 | Menguasai API SDK Foundry Local untuk pengurusan model secara terprogram |
| 3 | Menyambung kepada pelayan inferens setempat menggunakan Python, JavaScript dan C# SDK |
| 4 | Membina (RAG) saluran paip yang mengasaskan jawapan pada data anda sendiri |
| 5 | Mencipta ejen AI dengan arahan dan persona yang kekal |
| 6 | Mengatur aliran kerja berbilang ejen dengan gelung maklum balas |
| 7 | Meneroka aplikasi projek akhir gred produksi - Zava Creative Writer |
| 8 | Membina rangka kerja penilaian dengan set data rujukan dan pemarkahan LLM-as-judge |
| 9 | Mentranskripsikan audio dengan Whisper - pertuturan kepada teks pada peranti menggunakan SDK Foundry Local |
| 10 | Menyusun dan menjalankan model tersuai atau Hugging Face dengan ONNX Runtime GenAI dan Foundry Local |
| 11 | Membolehkan model setempat memanggil fungsi luaran menggunakan corak pemanggilan alat |
| 12 | Membina UI berasaskan pelayar untuk Zava Creative Writer dengan penstriman masa nyata |

---

## Prasyarat

| Keperluan | Butiran |
|-------------|---------|
| **Perkakasan** | Keperluan berbeza mengikut model dan penyedia pelaksanaan; sediakan memori dan ruang cakera yang mencukupi untuk varian yang dipilih. |
| **Sistem pengendalian** | Windows, macOS pada Apple silicon atau Linux yang disokong. Lihat [platform yang disokong](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI Foundry Local** | Pasang melalui `winget install Microsoft.FoundryLocal` (Windows) atau `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Lihat [rujukan CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) dan [keluaran](https://github.com/microsoft/Foundry-Local/releases) untuk butiran pemasangan. |
| **Masa jalan bahasa** | **Python 3.11–3.14**, **.SDK .NET 10**, atau **Node.js 22+**, bergantung pada trek pilihan anda |
| **Git** | Untuk mengklon repositori ini |

---

## Bermula

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Bahasa | Permulaan Pantas |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Bahagian Bengkel

### Bahagian 1: Bermula dengan Foundry Local

**Panduan makmal:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Apakah Foundry Local dan cara ia berfungsi
- Memasang CLI pada Windows dan macOS
- Meneroka model - menyenaraikan, memuat turun, menjalankan
- Memahami alias model dan port dinamik

---

### Bahagian 2: Mendalami SDK Foundry Local

**Panduan makmal:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Sebab menggunakan SDK berbanding CLI untuk pembangunan aplikasi
- Corak SDK terkini untuk Python, JavaScript dan C#
- Pengurusan perkhidmatan, penerokaan katalog, kitar hayat model (memuat turun, memuatkan, menyahmuat)
- Corak mula pantas: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Metadata model, alias dan pemilihan varian yang bergantung pada perkakasan

---

### Bahagian 3: SDK dan API

**Panduan makmal:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Menyambung kepada Foundry Local daripada Python, JavaScript dan C#
- Menggunakan SDK Foundry Local untuk mengurus perkhidmatan secara terprogram
- Penyiapan sembang penstriman melalui API yang serasi dengan OpenAI
- Rujukan kaedah SDK bagi setiap bahasa

**Sampel kod:**

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Sembang penstriman asas |
| C# | `csharp/BasicChat.cs` | Sembang penstriman dengan .NET |
| JavaScript | `javascript/foundry-local.mjs` | Sembang penstriman dengan Node.js |

---

### Bahagian 4: Penjanaan Terimbuh Carian (RAG)

**Panduan makmal:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Apakah RAG dan sebab ia penting
- Membina pangkalan pengetahuan dalam memori
- Carian berdasarkan pertindihan kata kunci dengan pemarkahan
- Menggubah gesaan sistem yang berasaskan sumber
- Menjalankan saluran paip RAG lengkap pada peranti

**Sampel kod:**

| Bahasa | Fail |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Bahagian 5: Membina Ejen AI

**Panduan makmal:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Apakah ejen AI (berbanding panggilan LLM mentah)
- Corak `ChatAgent` dan Microsoft Agent Framework
- Arahan sistem, persona dan perbualan berbilang giliran
- Output berstruktur (JSON) daripada ejen

**Sampel kod:**

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Ejen tunggal dengan Agent Framework |
| C# | `csharp/SingleAgent.cs` | Ejen tunggal (corak ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Ejen tunggal (corak ChatAgent) |

---

### Bahagian 6: Aliran Kerja Berbilang Ejen

**Panduan makmal:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Saluran paip berbilang ejen: Penyelidik → Penulis → Editor
- Pengaturan berjujukan dan gelung maklum balas
- Konfigurasi kongsi dan serahan berstruktur
- Mereka bentuk aliran kerja berbilang ejen anda sendiri

**Sampel kod:**

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Saluran paip tiga ejen |
| C# | `csharp/MultiAgent.cs` | Saluran paip tiga ejen |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Saluran paip tiga ejen |

---

### Bahagian 7: Zava Creative Writer - Aplikasi Projek Akhir

**Panduan makmal:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Aplikasi berbilang ejen bergaya produksi dengan 4 ejen khusus
- Saluran paip berjujukan dengan gelung maklum balas dipacu penilai
- Output penstriman, carian katalog produk, serahan JSON berstruktur
- Pelaksanaan lengkap dalam Python (FastAPI), JavaScript (CLI Node.js), dan C# (konsol .NET)

**Sampel kod:**

| Bahasa | Direktori | Perihalan |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Perkhidmatan web FastAPI dengan pengatur |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Aplikasi CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Aplikasi konsol .NET 10 |

---

### Bahagian 8: Pembangunan Berpandukan Penilaian

**Panduan makmal:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Bina rangka kerja penilaian sistematik untuk ejen AI menggunakan set data rujukan
- Pemeriksaan berasaskan peraturan (panjang, liputan kata kunci, istilah terlarang) + pemarkahan LLM-as-judge
- Perbandingan sebelah-menyebelah bagi varian gesaan dengan kad skor agregat
- Memperluas corak ejen Zava Editor daripada Bahagian 7 menjadi suite ujian luar talian
- Python, JavaScript dan C# trek

**Sampel kod:**

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Rangka kerja penilaian |
| C# | `csharp/AgentEvaluation.cs` | Rangka kerja penilaian |
| JavaScript | `javascript/foundry-local-eval.mjs` | Rangka kerja penilaian |

---

### Bahagian 9: Transkripsi Suara dengan Whisper

**Panduan makmal:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Transkripsi pertuturan kepada teks menggunakan OpenAI Whisper yang dijalankan secara setempat
- Pemprosesan audio yang mengutamakan privasi - audio tidak pernah meninggalkan peranti anda
- Python, JavaScript dan C# trek; sampel JavaScript menggunakan `AudioSession`
- Termasuk fail audio sampel bertema Zava untuk latihan amali

**Sampel kod:**

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Transkripsi suara Whisper |
| C# | `csharp/WhisperTranscription.cs` | Transkripsi suara Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Transkripsi suara Whisper |

> **Nota:** Sampel ini menggunakan Foundry Local SDK untuk memuat turun dan memuatkan model Whisper, kemudian membuat transkripsi menggunakan sesi atau klien audio natif. Semak katalog untuk melihat alias Whisper yang tersedia. Muat turun model memerlukan akses internet; inferens dijalankan secara setempat.

---

### Bahagian 10: Menggunakan Model Tersuai atau Hugging Face

**Panduan makmal:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Menyusun model Hugging Face kepada format ONNX yang dioptimumkan menggunakan pembina model ONNX Runtime GenAI
- Penyusunan khusus perkakasan (CPU, GPU NVIDIA, DirectML, WebGPU) dan pengkuantitian (int4, fp16, bf16)
- Mencipta fail konfigurasi templat sembang untuk Foundry Local
- Menambahkan model yang disusun ke cache Foundry Local
- Menjalankan model tersuai melalui CLI, REST API dan OpenAI SDK
- Contoh rujukan: menyusun Qwen/Qwen3-0.6B dari hujung ke hujung

---

### Bahagian 11: Pemanggilan Alat dengan Model Setempat

**Panduan makmal:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Membolehkan model setempat memanggil fungsi luaran (alat/pemanggilan fungsi)
- Mentakrifkan skema alat menggunakan format pemanggilan fungsi OpenAI
- Mengendalikan aliran perbualan pemanggilan alat berbilang giliran
- Melaksanakan panggilan alat secara setempat dan memulangkan hasil kepada model
- Menyemak keupayaan model sebelum menggunakan pemanggilan alat
- Menggunakan klien yang serasi dengan OpenAI untuk pemanggilan alat

**Sampel kod:**

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Pemanggilan alat dengan alat cuaca/dan populasi |
| C# | `csharp/ToolCalling.cs` | Pemanggilan alat dengan .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Pemanggilan alat dengan klien OpenAI |

---

### Bahagian 12: Membina UI Web untuk Zava Creative Writer

**Panduan makmal:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Menambahkan bahagian hadapan berasaskan pelayar kepada Zava Creative Writer
- Menyediakan UI kongsi daripada Python (FastAPI), JavaScript (HTTP Node.js), dan C# (ASP.NET Core)
- Menggunakan NDJSON penstriman dalam pelayar dengan Fetch API dan ReadableStream
- Lencana status ejen langsung dan penstriman teks artikel masa nyata

**Kod (UI kongsi):**

| Fail | Perihalan |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Tataletak halaman |
| `zava-creative-writer-local/ui/style.css` | Penggayaan |
| `zava-creative-writer-local/ui/app.js` | Pembaca strim dan logik kemas kini DOM |

**Penambahan bahagian belakang:**

| Bahasa | Fail | Perihalan |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Dikemas kini untuk menyediakan UI statik |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Pelayan HTTP baharu yang membalut pengorkestra |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Projek API minimal ASP.NET Core baharu |

---

### Bahagian 13: Bengkel Selesai

**Panduan makmal:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Ringkasan semua yang telah anda bina merentas kesemua 12 bahagian
- Idea lanjut untuk memperluas aplikasi anda
- Pautan kepada sumber dan dokumentasi

---

## Struktur Projek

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

## Sumber

| Sumber | Pautan |
|----------|------|
| Laman web Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Katalog model | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| GitHub Foundry Local | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Panduan permulaan | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Rujukan Foundry Local SDK | [Microsoft Learn - Rujukan SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Lesen

Projek ini dilesenkan di bawah [Lesen MIT](../../LICENSE).

---

**Selamat membina! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->