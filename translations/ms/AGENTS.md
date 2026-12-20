# Arahan untuk Ejen Pengekodan

Fail ini menyediakan konteks untuk ejen pengekodan AI (GitHub Copilot, Copilot Workspace, Codex, dll.) yang bekerja dalam repositori ini.

## Gambaran Keseluruhan Projek

Ini ialah **bengkel amali** untuk membina aplikasi AI dengan [Foundry Local](https://foundrylocal.ai) — masa jalan ringan yang memuat turun, mengurus dan menyediakan model bahasa sepenuhnya pada peranti melalui API yang serasi dengan OpenAI. Bengkel ini merangkumi panduan makmal langkah demi langkah dan sampel kod yang boleh dijalankan dalam Python, JavaScript dan C#.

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

## Butiran Bahasa & Rangka Kerja

### Python
- **Lokasi:** `python/`, `zava-creative-writer-local/src/api/`
- **Kebergantungan:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Pakej utama:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Julat versi yang disokong untuk bengkel:** Python 3.11–3.14 (Keperluan penyambung Agent Framework)
- **Jalankan:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Lokasi:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Kebergantungan:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Pakej utama:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Kedua-dua manifest JavaScript menetapkan versi `foundry-local-sdk` 2.5.0.
- **Sistem modul:** Modul ES (`.mjs` fail, `"type": "module"`)
- **Versi minimum:** Node.js 22+
- **Jalankan:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Lokasi:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Fail projek:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Pakej utama:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Sasaran:** .NET 10.0 (TFM bersyarat: `net10.0-windows10.0.26100` pada Windows, `net10.0` di tempat lain)
- **Jalankan:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Konvensyen Pengekodan

### Umum
- Semua sampel kod ialah **contoh kendiri dalam satu fail** — tiada pustaka utiliti atau abstraksi kongsi.
- Setiap sampel boleh dijalankan secara berasingan selepas memasang kebergantungannya sendiri.
- Kunci API ialah pemegang tempat palsu yang jelas, seperti `"foundry-local"` atau `"not-required"`.
- Temukan URL perkhidmatan setempat dinamik semasa masa jalan (`manager.urls[0]` dalam Python dan JavaScript), kemudian tambahkan `/v1` untuk klien OpenAI.
- Foundry Local SDK mengendalikan permulaan perkhidmatan dan penemuan titik akhir; utamakan corak SDK berbanding port yang dikodkan secara tegar.

### Python
- Gunakan `openai` SDK dengan `OpenAI(base_url=..., api_key="not-required")`.
- Mulakan `FoundryLocalManager` dengan `Configuration` daripada `foundry_local_sdk`kemudian gunakan `FoundryLocalManager.instance` untuk kitar hayat yang diurus SDK.
- Penstriman: ulangi `stream` objek dengan `for chunk in stream:`.
- Tiada anotasi jenis dalam fail sampel (pastikan sampel ringkas untuk peserta bengkel).

### JavaScript
- Sintaks modul ES: `import ... from "..."`.
- Cipta pengurus dengan `FoundryLocalManager.create({ appName })`, kemudian dapatkan dan muatkan model melalui `manager.catalog`.
- Untuk sembang natif, gunakan `ChatSession`, `Request` dan `Item`; gunakan `processStreamingRequest()` dengan `for await` dan lupuskan sesi serta pengurus.
- Sampel Whisper menggunakan `AudioSession` dan `Item.audioFromUri()`; periksa `speechResult` teks yang dipulangkan.
- Untuk sampel HTTP yang serasi dengan OpenAI, mulakan perkhidmatan web dan gunakan `OpenAI` daripada `"openai"` dengan URL yang ditemui.
- Peringkat atas `await` digunakan di seluruh sampel.

### C#
- Nullable didayakan, penggunaan tersirat, .NET 10.
- Gunakan `FoundryLocalManager.CreateAsync()` dan `manager.StartWebServiceAsync()` untuk kitar hayat yang diurus SDK.
- Penstriman: `CompleteChatStreaming()` dengan `foreach (var update in completionUpdates)`.
- Utama `csharp/Program.cs` ialah penghala CLI yang menghantar kepada kaedah statik `RunAsync()` .

### Pemanggilan Alat
- Sokongan pemanggilan alat berbeza mengikut model dan variannya; semak metadata katalog semasa.
- Skema alat mengikut format JSON pemanggilan fungsi OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Perbualan menggunakan corak berbilang giliran: pengguna → pembantu (tool_calls) → alat (hasil) → pembantu (jawapan akhir).
- Bahagian `tool_call_id` dalam mesej hasil alat mesti sepadan dengan `id` daripada panggilan alat model.
- Sampel menggunakan klien yang serasi dengan OpenAI; C# mentakrifkan alat dengan `ChatTool.CreateFunctionTool()`.

### Klien SDK Natif
- JavaScript SDK 2.5.0 menyokong natif `ChatSession` dan `AudioSession`. Versi lama yang menggunakan `ChatClient` dan `AudioClient` telah ditamatkan; `completeStreamingChat()` memulangkan iterabel tak segerak.
- Sampel pemanggilan alat JavaScript mengekalkan HTTP yang serasi dengan OpenAI kerana `ChatClient` pengesahan mesej menolak panggilan alat pembantu dengan kandungan null.
- API natif berbeza mengikut versi SDK; gunakan contoh daripada [rujukan SDK semasa](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) untuk pakej yang dipasang.

### Model Penaakulan
- Penanda penaakulan khusus untuk setiap model. Semak dokumentasi model yang dipilih sebelum menghuraikannya.

## Panduan Makmal

Fail makmal berada dalam `labs/` sebagai Markdown. Fail ini mengikut struktur yang konsisten:
- Imej pengepala logo
- Seruan tajuk dan matlamat
- Gambaran Keseluruhan, Objektif Pembelajaran, Prasyarat
- Bahagian penerangan konsep dengan rajah
- Latihan bernombor dengan blok kod dan output yang dijangka
- Jadual ringkasan, Perkara Penting, Bacaan Lanjut
- Pautan navigasi ke bahagian seterusnya

Semasa menyunting kandungan makmal:
- Kekalkan gaya pemformatan Markdown dan hierarki bahagian sedia ada.
- Blok kod mesti menyatakan bahasa (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Sediakan varian bash dan PowerShell untuk arahan shell apabila sistem pengendalian berbeza.
- Gunakan `> **Note:**`, `> **Tip:**`dan `> **Troubleshooting:**` gaya seruan.
- Jadual menggunakan format `| Header | Header |` paip.

## Arahan Bina & Ujian

| Tindakan | Arahan |
|--------|---------|
| **Sampel Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Sampel JS** | `cd javascript && npm install && node <script>.mjs` |
| **Sampel C# sampel** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Jana rajah** | `npx mmdc -i <input>.mmd -o <output>.svg` (memerlukan keistimewaan root `npm install`) |

## Kebergantungan Luaran

- **CLI Foundry Local** digunakan untuk latihan CLI (`winget install Microsoft.FoundryLocal` atau `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Pilihan SDK **perkhidmatan web Foundry Local** menyediakan API REST yang serasi dengan OpenAI pada port dinamik.
- Tiada perkhidmatan awan, kunci API atau langganan Azure diperlukan untuk menjalankan mana-mana sampel.
- Bahagian 10 (model tersuai) juga memerlukan `onnxruntime-genai` dan memuat turun pemberat model daripada Hugging Face.

## Fail yang Tidak Patut Dikomit

Fail `.gitignore` sepatutnya mengecualikan (dan memang berbuat demikian bagi kebanyakan):
- `.venv/` — persekitaran maya Python
- `node_modules/` — kebergantungan npm
- `models/` — output model ONNX yang dikompil (fail binari besar yang dijana oleh Bahagian 10)
- `cache_dir/` — cache muat turun model Hugging Face
- `.olive-cache/` — direktori kerja Microsoft Olive
- `samples/audio/*.wav` — sampel audio yang dijana (dijana semula melalui `python samples/audio/generate_samples.py`)
- Artifak binaan Python standard (`__pycache__/`, `*.egg-info/`, `dist/`, dll.)

## Lesen

MIT — lihat `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->