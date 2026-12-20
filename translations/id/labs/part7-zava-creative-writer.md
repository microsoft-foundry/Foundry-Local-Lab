![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 7: Zava Creative Writer - Aplikasi Puncak

> **Tujuan:** Jelajahi aplikasi multiagen tempat empat agen khusus bekerja sama untuk menyusun artikel DIY Zava Retail menggunakan model lokal.

Ini adalah **lab puncak** lokakarya ini. Lab ini menyatukan semua yang telah Anda pelajari—integrasi SDK (Bagian 3), pengambilan data lokal (Bagian 4), persona agen (Bagian 5), dan orkestrasi multiagen (Bagian 6) —menjadi aplikasi lengkap yang tersedia dalam **Python**, **JavaScript**, dan **C#**.

---

## Hal yang Akan Anda Jelajahi

| Konsep | Lokasi dalam Zava Writer |
|---------|----------------------------|
| Persiapan model | Konfigurasi bersama memilih, mengunduh, dan memuat model lokal |
| Pengambilan bergaya RAG | Agen produk mencari di katalog lokal |
| Spesialisasi Agen | 4 agen dengan prompt sistem yang berbeda |
| Output streaming | Writer menghasilkan token secara waktu nyata |
| Serah terima terstruktur | Researcher → JSON, Editor → keputusan JSON |
| Siklus umpan balik | Editor dapat meminta hingga dua kali revisi |

---

## Arsitektur

Zava Creative Writer menggunakan **pipeline berurutan dengan umpan balik yang dipandu evaluator**. Ketiga implementasi bahasa mengikuti arsitektur yang sama:

![Arsitektur Zava Creative Writer](../../../translated_images/id/part7-zava-architecture.6abd0d700b667bf6.webp)

### Empat Agen

| Agen | Input | Output | Tujuan |
|-------|-------|--------|---------|
| **Researcher** | Topik + umpan balik opsional | `{"web": [{url, name, description}, ...]}` | Mengumpulkan riset latar belakang melalui LLM |
| **Pencarian Produk** | String konteks produk | Daftar produk yang cocok | Kueri yang dihasilkan LLM + pencarian kata kunci pada katalog lokal |
| **Writer** | Riset + produk + tugas + umpan balik | Teks artikel yang dialirkan (dipisahkan pada `---`) | Menyusun artikel berkualitas majalah secara waktu nyata |
| **Editor** | Artikel + umpan balik mandiri dari writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Meninjau kualitas, memicu percobaan ulang jika diperlukan |

### Alur Pipeline

1. **Researcher** menerima topik dan menghasilkan catatan riset terstruktur (JSON)
2. **Pencarian Produk** mencari di katalog produk lokal menggunakan istilah pencarian yang dihasilkan LLM
3. **Writer** menggabungkan riset + produk + tugas menjadi artikel streaming, lalu menambahkan umpan balik mandiri setelah `---` pemisah
4. **Editor** meninjau artikel dan memberikan keputusan JSON:
   - `"accept"` → pipeline selesai
   - `"revise"` → umpan balik dikirim kembali ke Researcher dan Writer (maks. 2 percobaan ulang)

> **Penting:** Researcher menghasilkan catatan menggunakan model; ia tidak menelusuri web atau memverifikasi sumber. Periksa semua fakta dan sitasi sebelum menggunakan artikel. Keputusan Editor juga dihasilkan oleh model dan tidak menjamin kualitas.

Jika Editor menghasilkan JSON yang tidak valid atau keputusan yang tidak dikenali, pipeline melaporkan kesalahan alih-alih menganggap artikel diterima.

---

## Prasyarat

- Selesaikan [Bagian 6: Alur Kerja Multiagen](part6-multi-agent-workflows.md)
- Perangkat yang didukung dan ruang disk yang cukup untuk `phi-3.5-mini` model, yang akan diunduh oleh sampel jika diperlukan
- Python 3.11–3.14 untuk layanan Python; Node.js 22 atau yang lebih baru untuk JavaScript; atau .NET 10 SDK untuk C#

---

## Latihan

### Latihan 1 - Jalankan Zava Creative Writer

Pilih bahasa Anda, lalu jalankan aplikasinya:

<details>
<summary><strong>🐍 Python - Layanan Web FastAPI</strong></summary>

Versi Python berjalan sebagai **layanan web** lokal dengan REST API. Ini adalah contoh lokakarya, bukan backend yang diperkuat untuk produksi.

**Penyiapan (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Penyiapan (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Jalankan:**
```bash
uvicorn main:app --reload
```

**Uji dari terminal lain (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Uji dari terminal lain (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Endpoint ini mendeklarasikan `text/event-stream` tetapi mengirimkan JSON yang dibatasi baris baru, bukan Server-Sent Events. PowerShell mungkin menampung respons. Revisi Editor dan catatan evaluasi akhir masing-masing muncul pada baris JSON tersendiri.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

Versi JavaScript berjalan sebagai **aplikasi CLI**, yang mencetak progres agen dan artikel langsung ke konsol.

**Penyiapan:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Jalankan:**
```bash
node main.mjs
```

Anda akan melihat:
1. Status pengunduhan dan pemuatan model Foundry Local
2. Setiap agen berjalan secara berurutan dengan pesan status
3. Artikel dialirkan ke konsol secara waktu nyata
4. Keputusan Editor: terima/atau revisi

</details>

<details>
<summary><strong>💜 C# - Aplikasi Konsol .NET</strong></summary>

Versi C# berjalan sebagai aplikasi konsol **..NET** dengan pipeline dan output streaming yang sama.

**Penyiapan:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Jalankan:**
```bash
dotnet run
```

Pola output sama seperti versi JavaScript—pesan status agen, artikel yang dialirkan, dan keputusan Editor.

</details>

---

### Latihan 2 - Pelajari Struktur Kode

Setiap implementasi bahasa memiliki komponen logis yang sama. Bandingkan strukturnya:

**Python** (`src/api/`):
| File | Tujuan |
|------|---------|
| `foundry_config.py` | Pengelola Foundry Local, model, dan klien bersama |
| `orchestrator.py` | Koordinasi pipeline dengan siklus umpan balik |
| `main.py` | Endpoint FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Riset berbasis LLM dengan output JSON |
| `agents/product/product.py` | Kueri yang dihasilkan LLM + pencarian kata kunci |
| `agents/writer/writer.py` | Pembuatan artikel streaming |
| `agents/editor/editor.py` | Keputusan terima/atau revisi berbasis JSON |

**JavaScript** (`src/javascript/`):
| File | Tujuan |
|------|---------|
| `foundryConfig.mjs` | Konfigurasi Foundry Local bersama dan status pengunduhan |
| `main.mjs` | Orkestrator + titik masuk CLI |
| `researcher.mjs` | Agen riset berbasis LLM |
| `product.mjs` | Pembuatan kueri LLM + pencarian kata kunci |
| `writer.mjs` | Pembuatan artikel streaming (generator async) |
| `editor.mjs` | Terima JSON/atau keputusan revisi |
| `products.mjs` | Data katalog produk |

**C#** (`src/csharp/`):
| File | Tujuan |
|------|---------|
| `Program.cs` | Pipeline lengkap: pemuatan model, agen, orkestrator, siklus umpan balik |
| `ZavaCreativeWriter.csproj` | Proyek .NET 10 dengan paket Foundry Local + OpenAI |

> **Catatan desain:** Python memisahkan setiap agen ke dalam filenya sendiri/direktori (cocok untuk tim yang lebih besar). JavaScript menggunakan satu modul per agen (cocok untuk proyek berukuran sedang). C# menempatkan semuanya dalam satu file dengan fungsi lokal (cocok untuk contoh mandiri). Dalam produksi, pilih pola yang sesuai dengan konvensi tim Anda.

---

### Latihan 3 - Telusuri Konfigurasi Bersama

Setiap agen dalam pipeline menggunakan klien model Foundry Local yang sama. Pelajari cara penyiapannya dalam setiap bahasa:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Cuplikan ini menunjukkan cara alias menjadi model yang dimuat dan klien HTTP lokal. Semua agen mengimpor `client` dan `model_id`; file lengkap juga menangani kegagalan penyiapan serta menutup klien, layanan, model, dan pengelola saat dimatikan.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Cuplikan ini memulai layanan dan menyiapkan model sebelum membuat klien. Semua agen mengimpor `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - bagian awal Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Fungsi agen menggunakan `chatClient` bersama dalam file yang sama. Sampel lengkap juga menemukan penyedia eksekusi, yaitu komponen runtime yang dapat mengaktifkan akselerasi perangkat keras.

</details>

> **Pola utama:** Pilih model, unduh jika diperlukan, lalu muat sebelum mengirim permintaan. Sampel Python memulai layanan web setelah pemuatan; sampel JavaScript dan C# memulainya terlebih dahulu. Masing-masing menggunakan URL layanan yang ditetapkan secara dinamis.

---

### Latihan 4 - Pahami Siklus Umpan Balik

Siklus umpan baliklah yang membuat pipeline ini "cerdas"—Editor dapat mengirim pekerjaan kembali untuk direvisi. Telusuri logikanya:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Pertanyaan untuk dipertimbangkan:**
- Mengapa batas percobaan ulang ditetapkan 2? Apa yang terjadi jika Anda menaikkannya?
- Mengapa Researcher mendapatkan `researchFeedback` sedangkan Writer mendapatkan `editorFeedback`?
- Apa yang terjadi jika Editor selalu mengatakan "revisi"?

---

### Latihan 5 - Ubah Agen

Coba ubah perilaku salah satu agen dan amati pengaruhnya terhadap pipeline:

| Perubahan | Yang diubah |
|-------------|----------------|
| **Editor yang lebih ketat** | Ubah prompt sistem Editor agar selalu meminta setidaknya satu revisi |
| **Artikel yang lebih panjang** | Ubah prompt Writer dari "800-1000 kata" menjadi "1500-2000 kata" |
| **Produk berbeda** | Tambahkan atau ubah produk dalam katalog produk |
| **Topik riset baru** | Ubah nilai default `researchContext` menjadi topik yang berbeda |
| **Researcher khusus JSON** | Buat Researcher mengembalikan 10 item, bukan 3-5 |

> **Tips:** Karena ketiga bahasa menerapkan arsitektur yang sama, Anda dapat membuat perubahan yang sama dalam bahasa yang paling Anda kuasai.

---

### Latihan 6 - Tambahkan Agen Kelima

Perluas pipeline dengan agen baru. Berikut beberapa gagasan:

| Agen | Lokasi dalam pipeline | Tujuan |
|-------|-------------------|---------|
| **Pemeriksa Fakta** | Setelah Writer, sebelum Editor | Memverifikasi klaim berdasarkan data riset |
| **Pengoptimal SEO** | Setelah Editor menyetujui | Menambahkan deskripsi meta, kata kunci, slug |
| **Ilustrator** | Setelah Editor menyetujui | Menghasilkan prompt gambar untuk artikel |
| **Penerjemah** | Setelah Editor menyetujui | Menerjemahkan artikel ke bahasa lain |

**Langkah-langkah:**
1. Tulis prompt sistem agen
2. Buat fungsi agen (dengan mengikuti pola yang sudah ada dalam bahasa Anda)
3. Masukkan agen ke dalam orkestrator di posisi yang tepat
4. Perbarui pencatatan/output untuk menampilkan kontribusi agen baru

---

## Cara Kerja Foundry Local dan Agen Secara Bersama

Aplikasi ini menggunakan pemanggilan chat biasa dan prompt terarah untuk membuat agen khusus. Orkestrasi ditulis dalam aplikasi, bukan disediakan oleh kerangka kerja agen:

| Lapisan | Komponen | Peran |
|-------|-----------|------|
| **Runtime** | Foundry Local | Mengunduh, mengelola, dan menyajikan model secara lokal |
| **Klien** | OpenAI SDK | Mengirim penyelesaian chat ke endpoint lokal |
| **Agen** | Prompt sistem + pemanggilan chat | perilaku khusus melalui instruksi terarah |
| **Orkestrator** | Koordinator pipeline | Mengelola alur data, urutan, dan siklus umpan balik |

Inti pemahamannya: gagasan orkestrasi umum yang sama dapat digunakan dengan endpoint lokal. Kemampuan model, kualitas output, dan API yang didukung mungkin berbeda dari layanan cloud. Untuk pendekatan terpisah berbasis kerangka kerja, lihat [Foundry Local dengan Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Poin Penting

| Konsep | Hal yang Dipelajari |
|---------|-----------------|
| Arsitektur aplikasi | Cara menyusun contoh multiagen dengan konfigurasi bersama dan agen terpisah |
| Persiapan model | Cara memilih, menyimpan dalam cache, memuat, dan menghubungkan ke model |
| Spesialisasi Agen | Masing-masing dari 4 agen memiliki instruksi terarah dan format output tertentu |
| Pembuatan streaming | Writer menghasilkan token secara waktu nyata, sehingga antarmuka pengguna lebih responsif |
| Siklus umpan balik | Percobaan ulang yang dipicu Editor dapat meminta revisi, tetapi output tetap perlu ditinjau |
| Pola lintas bahasa | Arsitektur yang sama berfungsi dalam Python, JavaScript, dan C# |
| API lokal | Foundry Local menyediakan endpoint yang kompatibel dengan OpenAI untuk inferensi lokal |

---

## Langkah Berikutnya

Lanjutkan ke [Bagian 8: Pengembangan Berbasis Evaluasi](part8-evaluation-led-development.md) untuk membangun kerangka evaluasi sistematis bagi agen Anda menggunakan set data acuan, pemeriksaan berbasis aturan, dan penilaian LLM sebagai juri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->