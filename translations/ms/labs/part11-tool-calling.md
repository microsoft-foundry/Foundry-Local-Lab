![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 11: Panggilan Alat dengan Model Setempat

> **Matlamat:** Dayakan model setempat anda untuk memanggil fungsi luaran (alat) supaya model boleh mendapatkan data masa nyata, melakukan pengiraan atau berinteraksi dengan API — semuanya berjalan secara peribadi pada peranti anda.

## Apakah Itu Panggilan Alat?

Panggilan alat (juga dikenali sebagai **panggilan fungsi**) membolehkan model bahasa meminta pelaksanaan fungsi yang anda takrifkan. Daripada meneka jawapan, model mengenal pasti apabila alat boleh membantu lalu mengembalikan permintaan berstruktur untuk dilaksanakan oleh kod anda. Aplikasi anda menjalankan fungsi itu, menghantar hasilnya semula, dan model menggunakan maklumat tersebut dalam jawapan akhirnya.

![Aliran panggilan alat](../../../images/tool-calling-flow.svg)

Corak ini penting untuk membina ejen yang boleh:

- **Mencari data terkini** (cuaca, harga saham, pertanyaan pangkalan data)
- **Melakukan pengiraan tepat** (matematik, penukaran unit)
- **Mengambil tindakan** (menghantar e-mel, membuat tiket, mengemas kini rekod)
- **Mengakses sistem peribadi** (API dalaman, sistem fail)

---

## Cara Panggilan Alat Berfungsi

Aliran panggilan alat mempunyai empat peringkat:

| Peringkat | Perkara yang Berlaku |
|-------|-------------|
| **1. Takrifkan alat** | Anda menerangkan fungsi yang tersedia menggunakan JSON Schema — nama, perihalan dan parameter |
| **2. Model membuat keputusan** | Model menerima mesej anda bersama takrifan alat. Jika alat boleh membantu, model mengembalikan `tool_calls` respons dan bukannya jawapan teks |
| **3. Laksanakan secara setempat** | Kod anda menghuraikan panggilan alat, menjalankan fungsi dan mendapatkan hasilnya |
| **4. Jawapan akhir** | Anda menghantar hasil alat kembali kepada model, yang kemudian menghasilkan jawapan akhirnya |

> **Perkara utama:** Model tidak pernah melaksanakan kod. Model hanya *meminta* agar alat dipanggil. Aplikasi anda menentukan sama ada permintaan itu akan dipenuhi — ini memastikan anda mempunyai kawalan penuh.

---

## Model Manakah yang Menyokong Panggilan Alat?

Bukan semua model menyokong panggilan alat. Katalog ini merangkumi model seperti `qwen2.5-0.5b`, `qwen3-0.6b` dan `phi-4-mini` yang menyatakan bahawa keupayaan ini disokong. Ketersediaan, keupayaan dan saiz muat turun mungkin berbeza mengikut varian dan berubah apabila katalog dikemas kini.

Semak model yang anda ingin gunakan:

```bash
foundry model info qwen2.5-0.5b -o json
```

Cari `supportsToolCalling` dan periksa varian yang dipilih sebelum menjalankan contoh. Makmal ini menggunakan `qwen2.5-0.5b`; model yang disokong masih boleh menghasilkan panggilan alat yang tidak dijangka atau memilih untuk tidak memanggil alat.

---

## Objektif Pembelajaran

Pada akhir makmal ini, anda akan dapat:

- Menerangkan corak panggilan alat dan sebab corak ini penting untuk ejen AI
- Mentakrifkan skema alat menggunakan format panggilan fungsi OpenAI
- Mengendalikan aliran perbualan panggilan alat berbilang giliran
- Melaksanakan panggilan alat secara setempat dan mengembalikan hasil kepada model
- Memilih model yang sesuai untuk senario panggilan alat

---

## Prasyarat

| Keperluan | Butiran |
|-------------|---------|
| **Foundry Local CLI** | Dipasang dan pada `PATH` ([Bahagian 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript atau C# SDK dipasang ([Bahagian 2](part2-foundry-local-sdk.md)) |
| **Model panggilan alat** | qwen2.5-0.5b (akan dimuat turun secara automatik) |

---

## Latihan

### Latihan 1 — Fahami Aliran Panggilan Alat

Sebelum menulis kod, teliti rajah jujukan ini:

![Rajah jujukan panggilan alat](../../../images/tool-calling-sequence.svg)

**Pemerhatian utama:**

1. Anda mentakrifkan alat terlebih dahulu sebagai objek JSON Schema
2. Respons model mengandungi `tool_calls` dan bukannya kandungan biasa
3. Setiap panggilan alat mempunyai `id` unik yang perlu anda rujuk apabila mengembalikan hasil
4. Model melihat semua mesej terdahulu *serta* hasil alat semasa menjana jawapan akhir
5. Beberapa panggilan alat boleh berlaku dalam satu respons

> **Perbincangan:** Mengapakah model mengembalikan panggilan alat dan bukannya melaksanakan fungsi secara langsung? Apakah kelebihan keselamatan yang diberikan?

---

### Latihan 2 — Mentakrifkan Skema Alat

Alat ditakrifkan menggunakan format panggilan fungsi OpenAI standard. Setiap alat memerlukan:

- **`type`**: Sentiasa `"function"`
- **`function.name`**: Nama fungsi yang deskriptif (cth. `get_weather`)
- **`function.description`**: Perihalan yang jelas — model menggunakannya untuk menentukan masa alat perlu dipanggil
- **`function.parameters`**: Objek JSON Schema yang menerangkan argumen yang dijangka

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

> **Amalan terbaik untuk perihalan alat:**
> - Berikan butiran khusus: “Dapatkan cuaca semasa bagi bandar tertentu” lebih baik daripada “Dapatkan cuaca”
> - Terangkan parameter dengan jelas: model membaca perihalan ini untuk mengisi nilai yang betul
> - Tandakan parameter yang wajib berbanding pilihan — ini membantu model menentukan perkara yang perlu ditanya

---

### Latihan 3 — Jalankan Contoh Panggilan Alat

Setiap sampel bahasa mentakrifkan dua alat (`get_weather` dan `get_population`), menghantar soalan yang mungkin mencetuskan penggunaan alat, melaksanakan alat yang diminta secara setempat, dan menghantar hasilnya semula untuk mendapatkan jawapan akhir.

Alat sampel mengembalikan **data simulasi**: cuaca ditetapkan secara kod dan nilai populasi diambil daripada jadual carian kecil. Alat ini tidak menghubungi perkhidmatan cuaca atau mendapatkan maklumat masa nyata. Model juga mungkin memilih untuk tidak menggunakan alat, mengembalikan respons kosong atau memberikan jawapan akhir yang tidak tepat. Oleh itu, bandingkan jawapannya dengan hasil alat yang dipaparkan. Permintaan fungsi yang dicetak sebagai teks biasa bukan panggilan alat berstruktur dan tidak akan dilaksanakan oleh sampel.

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

> **Penyelesaian masalah:** Pada Windows, jika output yang diubah hala mencetuskan `UnicodeEncodeError`, jalankan `$env:PYTHONIOENCODING = "utf-8"` dalam PowerShell sebelum memulakan sampel.

**Output yang dijangka:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Panduan kod** (`python/foundry-local-tool-calling.py`):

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

**Output yang dijangka:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Panduan kod** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK memuatkan model dan memulakan perkhidmatan setempat. Sampel menghantar `model.id` sebagai `modelId` kepada pembantu, yang menggunakan OpenAI SDK untuk menghantar mesej dan takrifan alat:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Selebihnya sampel menyemak `assistantMessage.tool_calls`, menjalankan setiap fungsi setempat yang diminta dan menghantar hasilnya semula kepada model. Output berbeza mengikut model dan larian; sahkan jawapan akhir dengan hasil alat.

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

**Output yang dijangka:**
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

**Panduan kod** (`csharp/ToolCalling.cs`):

C# menggunakan pembantu `ChatTool.CreateFunctionTool` untuk mentakrifkan alat:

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

### Latihan 4 — Aliran Perbualan Panggilan Alat

Memahami struktur mesej adalah penting. Berikut ialah aliran lengkap yang menunjukkan `messages` tatasusunan pada setiap peringkat:

**Peringkat 1 — Permintaan awal:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Peringkat 2 — Model membalas dengan tool_calls (dan bukannya kandungan):**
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

**Peringkat 3 — Anda menambah mesej pembantu DAN hasil alat:**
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

**Peringkat 4 — Model menghasilkan jawapan akhir menggunakan hasil alat.**

> **Penting:** Nilai `tool_call_id` dalam mesej alat mesti sepadan dengan nilai `id` daripada panggilan alat. Inilah cara model memadankan hasil dengan permintaan.

---

### Latihan 5 — Beberapa Panggilan Alat

Model boleh meminta beberapa panggilan alat dalam satu respons. Cuba ubah mesej pengguna untuk mencetuskan beberapa panggilan:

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

Model mungkin mengembalikan dua `tool_calls` — satu untuk `get_weather` dan satu untuk `get_population`. Sampel mengendalikan beberapa panggilan dengan mengulanginya, tetapi model mungkin memilih untuk membuat lebih sedikit panggilan atau menjawab secara langsung.

> **Cuba:** Ubah mesej pengguna dan jalankan sampel sekali lagi. Adakah model memanggil kedua-dua alat?

---

### Latihan 6 — Tambahkan Alat Anda Sendiri

Kembangkan salah satu sampel dengan alat baharu. Contohnya, tambahkan alat `get_time` :

1. Takrifkan skema alat:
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

2. Tambahkan logik pelaksanaan:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Tambahkan alat itu pada tatasusunan `tools` dan uji dengan: “Pukul berapakah sekarang di Tokyo?”

> **Cabaran:** Tambahkan alat untuk melakukan pengiraan, seperti alat `convert_temperature` yang menukar antara Celsius dengan Fahrenheit. Uji dengan: “Tukarkan 100°F kepada Celsius.”

---

### Latihan 7 — Bandingkan klien panggilan alat setempat

Sampel Python dan JavaScript menggunakan OpenAI SDK dengan titik akhir REST setempat Foundry Local. Foundry Local SDK turut menyediakan API sesi natif yang tidak memerlukan klien HTTP.

Bandingkan gelung permintaan dan hasil alat dalam sampel dengan contoh JavaScript dalam [Gunakan panggilan alat dengan Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Dalam kedua-dua pendekatan, aplikasi anda mengendalikan fungsi yang diminta dan mengembalikan hasilnya kepada model.

---

### Latihan 8 — Memahami tool_choice

Parameter `tool_choice` meminta cara model patut menggunakan alat:

| Nilai | Tingkah laku |
|-------|-----------|
| `"auto"` | Model menentukan sama ada hendak memanggil alat (lalai) |
| `"none"` | Model tidak akan memanggil sebarang alat, walaupun alat disediakan |
| `"required"` | Minta sekurang-kurangnya satu panggilan alat (usaha terbaik) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Minta alat yang dinamakan (usaha terbaik) |

Cuba setiap pilihan dalam sampel Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Nota:** Sokongan berbeza mengikut model. Pilihan `"required"` dan fungsi bernama ialah usaha terbaik, jadi sentiasa semak respons untuk melihat sama ada terdapat panggilan alat sebelum memprosesnya.

---

## Perkara Lazim yang Menjadi Masalah

| Masalah | Penyelesaian |
|---------|----------|
| Model tidak pernah memanggil alat | Semak keupayaan panggilan alat model dan cuba gesaan yang memerlukan salah satu alat yang ditakrifkan. |
| `tool_call_id` tidak sepadan | Sentiasa gunakan nilai `id` daripada respons panggilan alat, bukan nilai yang ditetapkan secara kod |
| Model mengembalikan JSON tidak sah dalam `arguments` | Model yang lebih kecil kadangkala menghasilkan JSON tidak sah. Balut `JSON.parse()` dalam try/catch |
| Model memanggil alat yang tidak wujud | Tambahkan pengendali lalai dalam fungsi `execute_tool` anda |
| Gelung panggilan alat tanpa henti | Tetapkan bilangan pusingan maksimum (cth. 5) untuk mengelakkan gelung tanpa henti |

---

## Perkara Penting

1. **Panggilan alat** membolehkan model meminta pelaksanaan fungsi dan bukannya meneka jawapan
2. Model **tidak pernah melaksanakan kod**; aplikasi anda menentukan perkara yang hendak dijalankan
3. Alat ditakrifkan sebagai objek **JSON Schema** mengikut format panggilan fungsi OpenAI
4. Perbualan menggunakan corak **berbilang giliran**: pengguna, kemudian pembantu (tool_calls), kemudian alat (hasil), kemudian jawapan akhir (pembantu)
5. Sentiasa pastikan bahawa **model dan varian**.
6. yang anda pilih menyokong panggilan alat. Gunakan titik akhir setempat yang serasi dengan OpenAI atau API sesi natif SDK untuk menghantar permintaan panggilan alat

---

Teruskan ke [Bahagian 12: Membina UI Web untuk Zava Creative Writer](part12-zava-ui.md) untuk menambahkan bahagian hadapan berasaskan pelayar pada saluran paip berbilang ejen dengan penstriman masa nyata.

---

[← Bahagian 10: Model Tersuai](part10-custom-models.md) | [Bahagian 12: UI Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->