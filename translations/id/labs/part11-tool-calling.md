![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 11: Pemanggilan Tool dengan Model Lokal

> **Tujuan:** Memungkinkan model lokal Anda memanggil fungsi eksternal ((tools)) agar dapat mengambil data real-time, melakukan perhitungan, atau berinteraksi dengan API — semuanya berjalan secara privat di perangkat Anda.

## Apa Itu Pemanggilan Tool?

Pemanggilan tool (juga dikenal sebagai **pemanggilan fungsi**) memungkinkan model bahasa meminta eksekusi fungsi yang Anda tentukan. Alih-alih menebak jawaban, model mengenali kapan sebuah tool dapat membantu dan mengembalikan permintaan terstruktur untuk dieksekusi oleh kode Anda. Aplikasi Anda menjalankan fungsi tersebut, mengirimkan hasilnya kembali, lalu model memasukkan informasi itu ke dalam respons akhirnya.

![Alur pemanggilan tool](../../../images/tool-calling-flow.svg)

Pola ini penting untuk membangun agen yang dapat:

- **Mencari data langsung** (cuaca, harga saham, kueri basis data)
- **Melakukan perhitungan presisi** (matematika, konversi satuan)
- **Melakukan tindakan** (mengirim email, membuat tiket, memperbarui catatan)
- **Mengakses sistem privat** (API internal, sistem berkas)

---

## Cara Kerja Pemanggilan Tool

Alur pemanggilan tool terdiri dari empat tahap:

| Tahap | Yang Terjadi |
|-------|-------------|
| **1. Menentukan tool** | Anda menjelaskan fungsi yang tersedia menggunakan JSON Schema — nama, deskripsi, dan parameter |
| **2. Model memutuskan** | Model menerima pesan Anda beserta definisi tool. Jika sebuah tool dapat membantu, model mengembalikan `tool_calls` respons alih-alih jawaban teks |
| **3. Menjalankan secara lokal** | Kode Anda mengurai pemanggilan tool, menjalankan fungsi, dan mengumpulkan hasilnya |
| **4. Jawaban akhir** | Anda mengirimkan hasil tool kembali ke model, yang kemudian menghasilkan respons akhirnya |

> **Hal penting:** Model tidak pernah mengeksekusi kode. Model hanya *meminta* agar sebuah tool dipanggil. Aplikasi Anda memutuskan apakah akan memenuhi permintaan tersebut — sehingga kendali sepenuhnya tetap di tangan Anda.

---

## Model Mana yang Mendukung Pemanggilan Tool?

Tidak semua model mendukung pemanggilan tool. Katalog ini mencakup model seperti `qwen2.5-0.5b`, `qwen3-0.6b` dan `phi-4-mini` yang mencantumkan kemampuan ini. Ketersediaan, kemampuan, dan ukuran unduhan dapat berbeda-beda menurut varian dan berubah saat katalog diperbarui.

Periksa model yang akan Anda gunakan:

```bash
foundry model info qwen2.5-0.5b -o json
```

Cari `supportsToolCalling` dan periksa varian yang dipilih sebelum menjalankan contoh. Lab ini menggunakan `qwen2.5-0.5b`; model yang didukung tetap dapat menghasilkan pemanggilan tool yang tidak terduga atau memilih untuk tidak memanggil tool.

---

## Tujuan Pembelajaran

Di akhir lab ini, Anda akan dapat:

- Menjelaskan pola pemanggilan tool dan alasan pentingnya bagi agen AI
- Mendefinisikan skema tool menggunakan format pemanggilan fungsi OpenAI
- Menangani alur percakapan pemanggilan tool multi-giliran
- Menjalankan pemanggilan tool secara lokal dan mengembalikan hasilnya ke model
- Memilih model yang tepat untuk skenario pemanggilan tool

---

## Prasyarat

| Persyaratan | Detail |
|-------------|---------|
| **CLI Foundry Local** | Terpasang dan siap digunakan pada `PATH` ([Bagian 1](part1-getting-started.md)) |
| **SDK Foundry Local** | Python, JavaScript, atau C# SDK terpasang ([Bagian 2](part2-foundry-local-sdk.md)) |
| **Model pemanggil tool** | qwen2.5-0.5b (akan diunduh secara otomatis) |

---

## Latihan

### Latihan 1 — Memahami Alur Pemanggilan Tool

Sebelum menulis kode, pelajari diagram urutan berikut:

![Diagram urutan pemanggilan tool](../../../images/tool-calling-sequence.svg)

**Pengamatan penting:**

1. Anda menentukan tool terlebih dahulu sebagai objek JSON Schema
2. Respons model berisi `tool_calls` alih-alih konten biasa
3. Setiap pemanggilan tool memiliki `id` unik yang harus Anda rujuk saat mengembalikan hasil
4. Model melihat semua pesan sebelumnya *beserta* hasil tool saat membuat jawaban akhir
5. Beberapa pemanggilan tool dapat terjadi dalam satu respons

> **Diskusi:** Mengapa model mengembalikan pemanggilan tool alih-alih menjalankan fungsi secara langsung? Apa keuntungan keamanan yang diberikan hal ini?

---

### Latihan 2 — Mendefinisikan Skema Tool

Tool didefinisikan menggunakan format pemanggilan fungsi OpenAI standar. Setiap tool memerlukan:

- **`type`**: Selalu `"function"`
- **`function.name`**: Nama fungsi yang deskriptif (mis. `get_weather`)
- **`function.description`**: Deskripsi yang jelas — model menggunakannya untuk memutuskan kapan harus memanggil tool
- **`function.parameters`**: Objek JSON Schema yang menjelaskan argumen yang diharapkan

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Praktik terbaik untuk deskripsi tool:**
> - Bersikaplah spesifik: "Dapatkan cuaca terkini untuk kota tertentu" lebih baik daripada "Dapatkan cuaca"
> - Jelaskan parameter dengan gamblang: model membaca deskripsi ini untuk mengisi nilai yang tepat
> - Tandai parameter wajib dan opsional — ini membantu model memutuskan informasi apa yang perlu ditanyakan

---

### Latihan 3 — Menjalankan Contoh Pemanggilan Tool

Setiap contoh bahasa pemrograman mendefinisikan dua tool (`get_weather` dan `get_population`), mengirim pertanyaan yang mungkin memicu penggunaan tool, menjalankan tool yang diminta secara lokal, lalu mengirimkan hasilnya kembali untuk memperoleh jawaban akhir.

Tool contoh mengembalikan **data simulasi**: cuaca ditetapkan langsung di kode dan nilai populasi berasal dari tabel pencarian kecil. Tool tersebut tidak menghubungi layanan cuaca atau mengambil informasi langsung. Model juga dapat memilih untuk tidak menggunakan tool, mengembalikan respons kosong, atau memberikan jawaban akhir yang tidak akurat, jadi bandingkan jawabannya dengan hasil tool yang ditampilkan. Permintaan fungsi yang dicetak sebagai teks biasa bukanlah pemanggilan tool terstruktur dan tidak dijalankan oleh contoh-contoh ini.

<details>
<summary><strong>🐍 Python</strong></summary>

**Prasyarat:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Jalankan:**
```bash
python foundry-local-tool-calling.py
```

> **Pemecahan masalah:** Di Windows, jika keluaran yang dialihkan menyebabkan `UnicodeEncodeError`, jalankan `$env:PYTHONIOENCODING = "utf-8"` di PowerShell sebelum memulai contoh.

**Keluaran yang diharapkan:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Penjelasan kode** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Prasyarat:**
```bash
cd javascript
npm install
```

**Jalankan:**
```bash
node foundry-local-tool-calling.mjs
```

**Keluaran yang diharapkan:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Penjelasan kode** (`javascript/foundry-local-tool-calling.mjs`):

SDK Foundry Local memuat model dan memulai layanan lokal. Contoh ini meneruskan `model.id` sebagai `modelId` ke helper, yang menggunakan SDK OpenAI untuk mengirim pesan dan definisi tool:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Bagian selanjutnya pada contoh memeriksa `assistantMessage.tool_calls`, menjalankan setiap fungsi lokal yang diminta, lalu mengirimkan hasilnya kembali ke model. Keluaran berbeda-beda menurut model dan proses yang dijalankan; verifikasi jawaban akhir dengan hasil tool.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Prasyarat:**
```bash
cd csharp
dotnet restore
```

**Jalankan:**
```bash
dotnet run toolcall
```

**Keluaran yang diharapkan:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Penjelasan kode** (`csharp/ToolCalling.cs`):

C# menggunakan helper `ChatTool.CreateFunctionTool` untuk mendefinisikan tool:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Latihan 4 — Alur Percakapan Pemanggilan Tool

Memahami struktur pesan sangat penting. Berikut alur lengkapnya, yang menunjukkan larik `messages` di setiap tahap:

**Tahap 1 — Permintaan awal:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Tahap 2 — Model merespons dengan tool_calls (bukan konten):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Tahap 3 — Anda menambahkan pesan assistant DAN hasil tool:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Tahap 4 — Model menghasilkan jawaban akhir menggunakan hasil tool.**

> **Penting:** Nilai `tool_call_id` dalam pesan tool harus sama dengan nilai `id` dari pemanggilan tool. Dengan cara inilah model mengaitkan hasil dengan permintaan.

---

### Latihan 5 — Beberapa Pemanggilan Tool

Model dapat meminta beberapa pemanggilan tool dalam satu respons. Coba ubah pesan pengguna untuk memicu beberapa pemanggilan:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Model mungkin mengembalikan dua `tool_calls` — satu untuk `get_weather` dan satu untuk `get_population`. Contoh ini menangani beberapa pemanggilan dengan mengulanginya satu per satu, tetapi model mungkin memilih lebih sedikit pemanggilan atau menjawab secara langsung.

> **Coba:** Ubah pesan pengguna dan jalankan kembali contoh. Apakah model memanggil kedua tool?

---

### Latihan 6 — Menambahkan Tool Anda Sendiri

Kembangkan salah satu contoh dengan tool baru. Misalnya, tambahkan tool `get_time` :

1. Tentukan skema tool:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Tambahkan logika eksekusi:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Tambahkan tool ke `tools` larik dan uji dengan: "Jam berapa sekarang di Tokyo?"

> **Tantangan:** Tambahkan tool untuk melakukan perhitungan, seperti `convert_temperature` yang mengonversi Celsius ke Fahrenheit dan sebaliknya. Uji dengan: "Konversikan 100°F ke Celsius."

---

### Latihan 7 — Membandingkan Klien Pemanggil Tool Lokal

Contoh Python dan JavaScript menggunakan SDK OpenAI dengan endpoint REST lokal milik Foundry Local. SDK Foundry Local juga menyediakan API sesi native yang tidak memerlukan klien HTTP.

Bandingkan permintaan dan perulangan hasil tool pada contoh dengan contoh JavaScript di [Menggunakan pemanggilan tool dengan Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Pada kedua pendekatan, aplikasi Anda menangani fungsi yang diminta dan mengembalikan hasilnya ke model.

---

### Latihan 8 — Memahami tool_choice

Parameter `tool_choice` menentukan cara model seharusnya menggunakan tool:

| Nilai | Perilaku |
|-------|-----------|
| `"auto"` | Model memutuskan apakah akan memanggil tool (default) |
| `"none"` | Model tidak akan memanggil tool apa pun, meskipun tool disediakan |
| `"required"` | Meminta setidaknya satu pemanggilan tool (upaya terbaik) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Meminta tool yang disebutkan (upaya terbaik) |

Coba setiap opsi pada contoh Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Catatan:** Dukungan berbeda-beda menurut model. Pilihan `"required"` dan fungsi bernama merupakan upaya terbaik, jadi selalu periksa respons untuk mengetahui apakah ada pemanggilan tool sebelum memprosesnya.

---

## Masalah Umum

| Masalah | Solusi |
|---------|----------|
| Model tidak pernah memanggil tool | Periksa kemampuan pemanggilan tool model dan coba prompt yang memerlukan salah satu tool yang telah ditentukan. |
| `tool_call_id` ketidakcocokan | Selalu gunakan `id` dari respons pemanggilan tool, bukan nilai yang ditetapkan langsung di kode |
| Model mengembalikan JSON yang formatnya salah dalam `arguments` | Model yang lebih kecil terkadang menghasilkan JSON tidak valid. Bungkus `JSON.parse()` dalam blok try/catch |
| Model memanggil tool yang tidak ada | Tambahkan penangan default dalam fungsi `execute_tool` Anda |
| Perulangan pemanggilan tool tanpa henti | Tetapkan jumlah putaran maksimum (misalnya 5) untuk mencegah perulangan tak terkendali |

---

## Hal-Hal Penting

1. **Pemanggilan tool** memungkinkan model meminta eksekusi fungsi alih-alih menebak jawaban
2. Model **tidak pernah mengeksekusi kode**; aplikasi Anda yang memutuskan apa yang dijalankan
3. Tool didefinisikan sebagai objek **JSON Schema** yang mengikuti format pemanggilan fungsi OpenAI
4. Percakapan menggunakan pola **multi-giliran**: pengguna, lalu assistant (tool_calls), lalu tool (hasil), lalu jawaban akhir (assistant)
5. Selalu pastikan bahwa **model dan varian yang Anda pilih mendukung pemanggilan tool**.
6. Gunakan endpoint lokal yang kompatibel dengan OpenAI atau API sesi native SDK untuk mengirim permintaan pemanggilan tool

---

Lanjutkan ke [Bagian 12: Membangun UI Web untuk Zava Creative Writer](part12-zava-ui.md) untuk menambahkan antarmuka berbasis browser ke pipeline multiagen dengan streaming real-time.

---

[← Bagian 10: Model Kustom](part10-custom-models.md) | [Bagian 12: UI Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->