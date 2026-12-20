![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 7: Zava Creative Writer - Aplikasi Capstone

> **Matlamat:** Terokai aplikasi berbilang ejen yang membolehkan empat ejen khusus bekerjasama untuk merangka artikel bagi Zava Retail DIY menggunakan model setempat.

Ini ialah **makmal capstone** bengkel ini. Ia menghimpunkan semua yang telah anda pelajari - penyepaduan SDK (Bahagian 3), mendapatkan semula data setempat (Bahagian 4), persona ejen (Bahagian 5), dan pengorkestraan berbilang ejen (Bahagian 6) - menjadi aplikasi lengkap yang tersedia dalam **Python**, **JavaScript**, dan **C#**.

---

## Perkara yang Akan Anda Terokai

| Konsep | Lokasi dalam Zava Writer |
|---------|----------------------------|
| Penyediaan model | Konfigurasi kongsi memilih, memuat turun dan memuatkan model setempat |
| Pengambilan semula seakan RAG | Ejen produk mencari dalam katalog setempat |
| Pengkhususan Ejen | 4 ejen dengan gesaan sistem yang berbeza |
| Output penstriman | Penulis mengeluarkan token dalam masa nyata |
| Penyerahan berstruktur | Penyelidik → JSON, Editor → keputusan JSON |
| Gelung maklum balas | Editor boleh meminta sehingga dua semakan |

---

## Seni Bina

Zava Creative Writer menggunakan **saluran paip berjujukan dengan maklum balas dipacu penilai**. Ketiga-tiga pelaksanaan bahasa mengikuti seni bina yang sama:

![Seni Bina Zava Creative Writer](../../../translated_images/ms/part7-zava-architecture.6abd0d700b667bf6.webp)

### Empat Ejen

| Ejen | Input | Output | Tujuan |
|-------|-------|--------|---------|
| **Penyelidik** | Topik + maklum balas pilihan | `{"web": [{url, name, description}, ...]}` | Mengumpulkan penyelidikan latar belakang melalui LLM |
| **Carian Produk** | Rentetan konteks produk | Senarai produk yang sepadan | Pertanyaan yang dijana LLM + carian kata kunci terhadap katalog setempat |
| **Penulis** | Penyelidikan + produk + tugasan + maklum balas | Teks artikel yang distrim (dipecahkan pada `---`) | Merangka artikel berkualiti majalah dalam masa nyata |
| **Editor** | Artikel + maklum balas kendiri penulis | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Menyemak kualiti, mencetuskan cubaan semula jika perlu |

### Aliran Saluran Paip

1. **Penyelidik** menerima topik dan menghasilkan nota penyelidikan berstruktur (JSON)
2. **Carian Produk** membuat pertanyaan kepada katalog produk setempat menggunakan istilah carian yang dijana LLM
3. **Penulis** menggabungkan penyelidikan + produk + tugasan menjadi artikel penstriman, dengan maklum balas kendiri ditambah selepas `---` pemisah
4. **Editor** menyemak artikel dan memberikan keputusan JSON:
   - `"accept"` → saluran paip selesai
   - `"revise"` → maklum balas dihantar semula kepada Penyelidik dan Penulis (maksimum 2 cubaan semula)

> **Penting:** Penyelidik menjana nota menggunakan model; ia tidak mencari di web atau mengesahkan sumber. Semak semua fakta dan petikan sebelum menggunakan artikel. Keputusan editor juga dijana oleh model dan tidak menjamin kualiti.

Jika editor memulangkan JSON yang tidak sah atau keputusan yang tidak dikenali, saluran paip melaporkan ralat dan bukannya menganggap artikel itu diterima.

---

## Prasyarat

- Lengkapkan [Bahagian 6: Aliran Kerja Berbilang Ejen](part6-multi-agent-workflows.md)
- Peranti yang disokong dan ruang cakera yang mencukupi untuk `phi-3.5-mini` model, yang akan dimuat turun oleh sampel jika perlu
- Python 3.11–3.14 untuk perkhidmatan Python; Node.js 22 atau lebih baharu untuk JavaScript; atau SDK .NET 10 untuk C#

---

## Latihan

### Latihan 1 - Jalankan Zava Creative Writer

Pilih bahasa anda dan jalankan aplikasi:

<details>
<summary><strong>🐍 Python - Perkhidmatan Web FastAPI</strong></summary>

Versi Python berjalan sebagai **perkhidmatan web** dengan API REST. Ini ialah contoh bengkel, bukan bahagian belakang yang diperkukuh untuk kegunaan produksi.

**Persediaan (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Persediaan (Windows PowerShell):**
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

**Uji daripada terminal lain (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Uji daripada terminal lain (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Titik akhir mengisytiharkan `text/event-stream` tetapi mengeluarkan JSON yang dipisahkan baris dan bukannya Server-Sent Events. PowerShell mungkin menimbal respons. Semakan editor dan rekod penilaian akhir masing-masing muncul pada baris JSON yang tersendiri.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

Versi JavaScript berjalan sebagai **aplikasi CLI**, yang memaparkan kemajuan ejen dan artikel terus pada konsol.

**Persediaan:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Jalankan:**
```bash
node main.mjs
```

Anda akan melihat:
1. Status muat turun dan pemuatan model Foundry Local
2. Setiap ejen berjalan mengikut turutan bersama-sama mesej status
3. Artikel distrim ke konsol dalam masa nyata
4. Keputusan terima/atau semak semula oleh editor

</details>

<details>
<summary><strong>💜 C# - Aplikasi Konsol .NET</strong></summary>

Versi C# berjalan sebagai aplikasi konsol **..NET** dengan saluran paip dan output penstriman yang sama.

**Persediaan:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Jalankan:**
```bash
dotnet run
```

Corak output yang sama seperti versi JavaScript - mesej status ejen, artikel penstriman dan keputusan editor.

</details>

---

### Latihan 2 - Kaji Struktur Kod

Setiap pelaksanaan bahasa mempunyai komponen logik yang sama. Bandingkan strukturnya:

**Python** (`src/api/`):
| Fail | Tujuan |
|------|---------|
| `foundry_config.py` | Pengurus, model dan klien Foundry Local yang dikongsi |
| `orchestrator.py` | Penyelarasan saluran paip dengan gelung maklum balas |
| `main.py` | Titik akhir FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Penyelidikan berasaskan LLM dengan output JSON |
| `agents/product/product.py` | Pertanyaan yang dijana LLM + carian kata kunci |
| `agents/writer/writer.py` | Penjanaan artikel penstriman |
| `agents/editor/editor.py` | Keputusan terima/atau semak semula berasaskan JSON |

**JavaScript** (`src/javascript/`):
| Fail | Tujuan |
|------|---------|
| `foundryConfig.mjs` | Konfigurasi Foundry Local dan status muat turun yang dikongsi |
| `main.mjs` | Pengorkestra + titik masuk CLI |
| `researcher.mjs` | Ejen penyelidikan berasaskan LLM |
| `product.mjs` | Penjanaan pertanyaan LLM + carian kata kunci |
| `writer.mjs` | Penjanaan artikel penstriman (penjana tak segerak) |
| `editor.mjs` | Penerimaan JSON/keputusan semak semula |
| `products.mjs` | Data katalog produk |

**C#** (`src/csharp/`):
| Fail | Tujuan |
|------|---------|
| `Program.cs` | Saluran paip lengkap: pemuatan model, ejen, pengorkestra, gelung maklum balas |
| `ZavaCreativeWriter.csproj` | Projek .NET 10 dengan pakej Foundry Local + OpenAI |

> **Nota reka bentuk:** Python mengasingkan setiap ejen dalam failnya sendiri/direktori (sesuai untuk pasukan yang lebih besar). JavaScript menggunakan satu modul bagi setiap ejen (sesuai untuk projek bersaiz sederhana). C# menyimpan semuanya dalam satu fail dengan fungsi setempat (sesuai untuk contoh kendiri). Dalam produksi, pilih corak yang sesuai dengan konvensyen pasukan anda.

---

### Latihan 3 - Jejaki Konfigurasi Kongsi

Setiap ejen dalam saluran paip berkongsi satu klien model Foundry Local. Kaji cara penyediaannya dalam setiap bahasa:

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

Petikan ini menunjukkan cara alias menjadi model yang dimuatkan dan klien HTTP setempat. Semua ejen mengimport `client` dan `model_id`; fail lengkap turut mengendalikan kegagalan persediaan dan menutup klien, perkhidmatan, model serta pengurus semasa penutupan.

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

Petikan ini memulakan perkhidmatan dan menyediakan model sebelum membina klien. Semua ejen mengimport `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - bahagian atas Program.cs</strong></summary>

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

Fungsi ejen menggunakan yang dikongsi `chatClient` dalam fail yang sama. Sampel lengkap juga mengesan penyedia pelaksanaan, iaitu komponen masa jalan yang boleh mendayakan pecutan perkakasan.

</details>

> **Corak utama:** Pilih model, muat turunnya jika perlu, kemudian muatkannya sebelum menghantar permintaan. Sampel Python memulakan perkhidmatan web selepas pemuatan; sampel JavaScript dan C# memulakan perkhidmatan masing-masing terlebih dahulu. Setiap sampel menggunakan URL perkhidmatan yang ditetapkan secara dinamik.

---

### Latihan 4 - Fahami Gelung Maklum Balas

Gelung maklum balas menjadikan saluran paip ini "pintar" - Editor boleh menghantar kerja untuk disemak semula. Jejaki logiknya:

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

**Soalan untuk dipertimbangkan:**
- Mengapa had cubaan semula ditetapkan kepada 2? Apakah yang berlaku jika anda meningkatkannya?
- Mengapa penyelidik menerima `researchFeedback` tetapi penulis menerima `editorFeedback`?
- Apakah yang akan berlaku jika editor sentiasa berkata "semak semula"?

---

### Latihan 5 - Ubah Suai Ejen

Cuba ubah tingkah laku satu ejen dan perhatikan kesannya terhadap saluran paip:

| Pengubahsuaian | Perkara yang perlu diubah |
|-------------|----------------|
| **Editor lebih tegas** | Ubah gesaan sistem editor supaya sentiasa meminta sekurang-kurangnya satu semakan |
| **Artikel lebih panjang** | Ubah gesaan penulis daripada "800-1000 patah perkataan" kepada "1500-2000 patah perkataan" |
| **Produk berbeza** | Tambah atau ubah produk dalam katalog produk |
| **Topik penyelidikan baharu** | Ubah nilai lalai `researchContext` kepada subjek yang berbeza |
| **Penyelidik JSON sahaja** | Jadikan penyelidik memulangkan 10 item dan bukannya 3-5 |

> **Petua:** Memandangkan ketiga-tiga bahasa melaksanakan seni bina yang sama, anda boleh membuat pengubahsuaian yang sama dalam bahasa yang paling anda selesa gunakan.

---

### Latihan 6 - Tambah Ejen Kelima

Kembangkan saluran paip dengan ejen baharu. Berikut beberapa idea:

| Ejen | Lokasi dalam saluran paip | Tujuan |
|-------|-------------------|---------|
| **Penyemak Fakta** | Selepas Penulis, sebelum Editor | Sahkan dakwaan berdasarkan data penyelidikan |
| **Pengoptimum SEO** | Selepas Editor menerima | Tambah perihalan meta, kata kunci, slug |
| **Ilustrator** | Selepas Editor menerima | Jana gesaan imej untuk artikel |
| **Penterjemah** | Selepas Editor menerima | Terjemahkan artikel ke bahasa lain |

**Langkah:**
1. Tulis gesaan sistem ejen
2. Cipta fungsi ejen (mengikut corak sedia ada dalam bahasa anda)
3. Masukkannya ke dalam pengorkestra pada kedudukan yang betul
4. Kemas kini pengelogan/untuk menunjukkan sumbangan ejen baharu

---

## Cara Foundry Local dan Ejen Bekerjasama

Aplikasi ini menggunakan panggilan sembang biasa dan gesaan khusus untuk mencipta ejen khusus. Pengorkestraan ditulis dalam aplikasi, bukannya disediakan oleh rangka kerja ejen:

| Lapisan | Komponen | Peranan |
|-------|-----------|------|
| **Masa jalan** | Foundry Local | Memuat turun, mengurus dan menyediakan model secara setempat |
| **Klien** | OpenAI SDK | Menghantar pelengkapan sembang ke titik akhir setempat |
| **Ejen** | Gesaan sistem + panggilan sembang | tingkah laku khusus melalui arahan terarah |
| **Pengorkestra** | Penyelaras saluran paip | Mengurus aliran data, penjujukan dan gelung maklum balas |

Inti utamanya: idea pengorkestraan umum yang sama boleh digunakan dengan titik akhir setempat. Keupayaan model, kualiti output dan API yang disokong mungkin berbeza daripada perkhidmatan awan. Untuk pendekatan berasaskan rangka kerja yang berasingan, lihat [Foundry Local dengan Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Rumusan Utama

| Konsep | Perkara yang Dipelajari |
|---------|-----------------|
| Seni bina aplikasi | Cara menstrukturkan contoh berbilang ejen dengan konfigurasi kongsi dan ejen berasingan |
| Penyediaan model | Cara memilih, menyimpan dalam cache, memuatkan dan menyambung kepada model |
| Pengkhususan Ejen | Setiap daripada 4 ejen mempunyai arahan terarah dan format output khusus |
| Penjanaan penstriman | Penulis mengeluarkan token dalam masa nyata, membolehkan UI yang responsif |
| Gelung maklum balas | Cubaan semula yang dipacu editor boleh meminta semakan, tetapi output masih perlu disemak |
| Corak merentas bahasa | Seni bina yang sama berfungsi dalam Python, JavaScript dan C# |
| API setempat | Foundry Local menyediakan titik akhir serasi OpenAI untuk inferens setempat |

---

## Langkah Seterusnya

Teruskan ke [Bahagian 8: Pembangunan Berpandukan Penilaian](part8-evaluation-led-development.md) untuk membina rangka kerja penilaian sistematik bagi ejen anda dengan menggunakan set data emas, semakan berasaskan peraturan dan pemarkahan LLM sebagai hakim.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->