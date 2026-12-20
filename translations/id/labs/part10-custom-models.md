![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 10: Menggunakan Model Kustom atau Hugging Face dengan Foundry Local

> **Tujuan:** Jelajahi cara mengompilasi model Hugging Face yang kompatibel ke format ONNX, mendaftarkannya di Foundry Local, serta menggunakan CLI dan API yang kompatibel dengan OpenAI.

## Ikhtisar

Foundry Local dilengkapi katalog model yang telah dikompilasi sebelumnya, tetapi Anda tidak terbatas pada daftar tersebut. Beberapa model bahasa yang tersedia di [Hugging Face](https://huggingface.co/) atau disimpan secara lokal dalam format PyTorch / Safetensors dapat dikonversi menjadi model ONNX Runtime GenAI yang kompatibel. Dukungan bergantung pada arsitektur model, alat konversi, dan perangkat keras target.

Latihan di bawah ini menjelajahi **ONNX Runtime GenAI Model Builder**. Microsoft juga mendokumentasikan [Olive untuk kompilasi model](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) dan menyarankan untuk memeriksa resep khusus model terkini. Perintah konversi dan arsitektur yang didukung dapat berubah antarversi.

Lab ini menggunakan **Qwen/Qwen3-0.6B** dari Hugging Face sebagai contoh. Contoh ini memerlukan pengunduhan model dan belum divalidasi ulang dengan setiap rilis model builder terbaru. Jika konversi gagal, lihat [panduan kompilasi Foundry Local terkini](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) dan resep model tersebut sebelum melanjutkan.

---

## Tujuan Pembelajaran

Di akhir lab ini, Anda akan dapat:

- Menjelaskan alasan kompilasi model kustom berguna dan kapan Anda mungkin membutuhkannya
- Menginstal ONNX Runtime GenAI model builder
- Mengompilasi model Hugging Face ke format ONNX yang dioptimalkan dengan satu perintah
- Memahami parameter utama kompilasi (execution provider, precision)
- Membuat metadata model untuk penemuan cache SDK
- Mendaftarkan model terkompilasi yang kompatibel dengan Foundry Local CLI
- Menjalankan inferensi dengan model kustom menggunakan CLI, REST API, dan OpenAI SDK

---

## Prasyarat

| Persyaratan | Detail |
|-------------|---------|
| **Foundry Local CLI** | Terinstal dan tersedia di `PATH` ([Bagian 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Rentang versi Python yang didukung lokakarya ini; builder juga memiliki persyaratan versinya sendiri |
| **pip** | Pengelola paket Python |
| **Ruang disk** | Setidaknya 5 GB ruang kosong untuk berkas model sumber dan model terkompilasi |
| **Akun Hugging Face** | Untuk beberapa model, Anda harus menyetujui lisensi sebelum mengunduhnya. Qwen3-0.6B menggunakan lisensi Apache 2.0 dan tersedia secara gratis. |

---

## Penyiapan Lingkungan

Kompilasi model memerlukan beberapa paket Python berukuran besar (PyTorch, ONNX Runtime GenAI, Transformers). Buat lingkungan virtual khusus agar paket-paket ini tidak mengganggu Python sistem atau proyek lain.

```bash
# From the repository root
python -m venv .venv
```

Aktifkan lingkungan:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Tingkatkan pip untuk menghindari masalah resolusi dependensi:

```bash
python -m pip install --upgrade pip
```

> **Tips:** Jika Anda sudah memiliki `.venv` dari lab sebelumnya, Anda dapat menggunakannya kembali. Pastikan saja lingkungan tersebut diaktifkan sebelum melanjutkan.

---

## Konsep: Pipeline Kompilasi

Foundry Local memerlukan model dalam format ONNX dengan konfigurasi ONNX Runtime GenAI. Sebagian besar model sumber terbuka di Hugging Face didistribusikan sebagai bobot PyTorch atau Safetensors, sehingga diperlukan langkah konversi.

![Pipeline kompilasi model kustom](../../../images/custom-model-pipeline.svg)

### Apa yang Dilakukan Model Builder?

1. **Mengunduh** model sumber dari Hugging Face (atau membacanya dari jalur lokal).
2. **Mengonversi** bobot PyTorch / atau Safetensors ke format ONNX.
3. **Mengkuantisasi** model ke presisi yang lebih rendah (misalnya, int4) untuk mengurangi penggunaan memori dan meningkatkan throughput.
4. **Menghasilkan** konfigurasi ONNX Runtime GenAI (`genai_config.json`), templat chat (`chat_template.jinja`), dan semua berkas tokenizer agar Foundry Local dapat memuat dan menyajikan model.

### ONNX Runtime GenAI Model Builder dibandingkan dengan Microsoft Olive

Anda mungkin menjumpai referensi ke **Microsoft Olive** sebagai alat alternatif untuk pengoptimalan model. Kedua alat ini dapat menghasilkan model ONNX, tetapi memiliki kegunaan dan kompromi yang berbeda:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paket** | `onnxruntime-genai` | `olive-ai` |
| **Tujuan utama** | Mengonversi dan mengkuantisasi model AI generatif untuk inferensi ONNX Runtime GenAI | Kerangka kerja pengoptimalan model menyeluruh yang mendukung banyak backend dan target perangkat keras |
| **Kemudahan penggunaan** | Satu perintah — konversi dan kuantisasi satu langkah | Berbasis alur kerja — pipeline multi-pass yang dapat dikonfigurasi dengan YAML/JSON |
| **Format keluaran** | Format ONNX Runtime GenAI | ONNX generik, ONNX Runtime GenAI, atau format lain, bergantung pada alur kerja |
| **Target perangkat keras** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN, dan lainnya |
| **Opsi kuantisasi** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, serta pengoptimalan graf dan penyetelan per lapisan |
| **Cakupan model** | Model AI generatif (LLM, SLM) | Model apa pun yang dapat dikonversi ke ONNX (visi, NLP, audio, multimodal) |
| **Paling cocok untuk** | Kompilasi satu model dengan cepat untuk inferensi lokal | Pipeline produksi yang memerlukan kendali pengoptimalan terperinci |
| **Jejak dependensi** | Sedang (PyTorch, Transformers, ONNX Runtime) | Lebih besar (menambahkan kerangka kerja Olive dan ekstra opsional untuk tiap alur kerja) |
| **Integrasi Foundry Local** | Memerlukan aset dan pendaftaran yang kompatibel | Bergantung pada resep yang dipilih dan format keluaran |

> **Catatan:** Keluaran Model Builder dan dukungan perangkat keras bervariasi menurut versi dan model. Panduan [kompilasi Foundry Local terkini](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) menggunakan Olive; periksa panduan tersebut dan [dokumentasi Olive](https://microsoft.github.io/Olive/) untuk jalur konversi terbaru. Repositori resep yang ditautkan dari panduan kompilasi tidak tersedia saat diperiksa.

> **Catatan:** Konversi Qwen3 dan pendaftaran selanjutnya dalam lab ini belum divalidasi ulang dari awal hingga akhir menggunakan alat terkini. Jika gagal, gunakan panduan kompilasi Foundry Local terkini dan resep yang didukung di dalamnya.

---

## Latihan Lab

### Latihan 1: Menginstal ONNX Runtime GenAI Model Builder

Instal paket ONNX Runtime GenAI, yang menyertakan alat model builder:

```bash
pip install onnxruntime-genai
```

Verifikasi instalasi dengan memastikan model builder tersedia:

```bash
python -m onnxruntime_genai.models.builder --help
```

Anda akan melihat keluaran bantuan yang mencantumkan parameter seperti `-m` (nama model), `-o` (jalur keluaran), `-p` (presisi), dan `-e` (execution provider).

> **Catatan:** Model builder bergantung pada PyTorch, Transformers, ONNX IR, dan paket lainnya. Paket `onnxruntime-genai` saja mungkin tidak menginstal dependensi builder tersebut. Jika perintah bantuan melaporkan modul yang hilang, instal dependensi yang diperlukan dari sumber paket yang disetujui, lalu coba lagi.

Unduh model hanya dari sumber yang Anda percayai dan periksa lisensinya. Opsi `hf_remote=true` builder memungkinkan kode yang disediakan model untuk dijalankan; biarkan opsi ini dinonaktifkan kecuali Anda telah meninjau dan memercayai kode tersebut. Lihat [dokumentasi builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Latihan 2: Mengompilasi Qwen3-0.6B untuk CPU

Jalankan perintah berikut untuk mengunduh model Qwen3-0.6B dari Hugging Face dan mengompilasinya untuk inferensi CPU dengan kuantisasi int4:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Fungsi Tiap Parameter

| Parameter | Kegunaan | Nilai yang Digunakan |
|-----------|---------|------------|
| `-m` | ID model Hugging Face atau jalur direktori lokal | `Qwen/Qwen3-0.6B` |
| `-o` | Direktori tempat model ONNX terkompilasi akan disimpan | `models/qwen3` |
| `-p` | Presisi kuantisasi yang diterapkan selama kompilasi | `int4` |
| `-e` | Execution provider ONNX Runtime (perangkat keras target) | `cpu` |
| `--extra_options hf_token=false` | Melewati autentikasi Hugging Face (cocok untuk model publik) | `hf_token=false` |

Waktu kompilasi dan penggunaan memori bergantung pada perangkat keras, model, dan versi builder.

Setelah perintah selesai, Anda akan melihat direktori `models/qwen3` yang berisi berkas model terkompilasi. Verifikasi keluarannya:

```bash
ls models/qwen3
```

Periksa keberadaan `genai_config.json`, aset model ONNX, dan konfigurasi tokenizer. Nama dan berkas pendukung dapat berbeda menurut model dan versi builder.

---

### Latihan 3: Mengompilasi untuk GPU (Opsional)

Jika Anda memiliki GPU NVIDIA dengan dukungan CUDA, Anda dapat mengompilasi varian yang dioptimalkan untuk GPU agar inferensi lebih cepat:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Catatan:** Kompilasi GPU memerlukan `onnxruntime-gpu` dan instalasi CUDA yang berfungsi. Jika keduanya tidak tersedia, model builder akan melaporkan kesalahan. Anda dapat melewati latihan ini dan melanjutkan dengan varian CPU.

#### Referensi Kompilasi Khusus Perangkat Keras

| Target | Execution Provider (`-e`) | Presisi yang Disarankan (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` atau `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` atau `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Kompromi Presisi

| Presisi | Ukuran | Pertimbangan |
|-----------|------|----------------|
| `fp32` | Lebih besar | Tolok ukur dasar; bandingkan pada perangkat keras Anda |
| `fp16` | Lebih kecil daripada fp32 | Sering cocok untuk perangkat keras GPU yang didukung |
| `int8` | Bobot lebih kecil | Ukur kualitas dan kecepatan untuk model Anda |
| `int4` | Bobot lebih kecil | Ukur kualitas dan kecepatan untuk model Anda |

Kuantisasi dapat memengaruhi kualitas dan kinerja secara berbeda pada berbagai model dan perangkat. Lakukan tolok ukur terhadap pilihan yang didukung model dan execution provider Anda.

Untuk konfigurasi CUDA yang didukung, builder juga menyediakan `--extra_options use_cuda_bf16=true` untuk tipe input dan output BF16. Periksa [referensi builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) untuk batasan model dan versi; BF16 bukan pengganti universal untuk nilai `-p` di atas.

---

### Latihan 4: Memeriksa konfigurasi model

Direktori terkompilasi seharusnya menyertakan `genai_config.json` serta berkas tokenizer dan templat chat model. Berkas persis dan format templat bergantung pada model dan alat konversi. Periksa [panduan kompilasi terkini](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) jika keluarannya berbeda.

#### Langkah 1: Memeriksa Keluaran Terkompilasi

Cantumkan isi direktori model terkompilasi:

```bash
ls models/qwen3
```

Periksa aset ONNX yang dihasilkan, `genai_config.json`, dan berkas tokenizer. Berkas templat chat terpisah mungkin tidak tersedia.

#### Langkah 2: Membuat metadata untuk penemuan cache SDK

Panduan kompilasi terkini menggunakan berkas `inference_model.json` untuk memberi nama model terkompilasi agar dapat ditemukan oleh cache SDK. Buat skrip Python bernama `generate_model_metadata.py` **di direktori root repositori**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Jalankan skrip dari direktori root repositori:

```bash
python generate_model_metadata.py
```

Nama `Name` mengidentifikasi model terkompilasi untuk contoh cache SDK. Pendaftaran CLI pada Latihan 6 juga menggunakan nama unik ini agar tidak tertukar dengan model `qwen3-0.6b` dalam katalog.

#### Langkah 3: Memverifikasi Konfigurasi

Buka `models/qwen3/inference_model.json` dan pastikan berkas tersebut berisi kolom `Name` . Berkas tokenizer dan templat chat model terpisah dari metadata ini.

---

### Latihan 5: Memverifikasi Struktur Direktori Model

Model builder menempatkan semua berkas terkompilasi langsung ke direktori keluaran yang Anda tentukan. Verifikasi bahwa struktur akhirnya sudah benar:

```bash
ls models/qwen3
```

Direktori dapat berisi berkas seperti berikut; nama dan aset pendukung bergantung pada builder dan model:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

CLI memerlukan direktori kompatibel yang berisi `genai_config.json` dan aset modelnya.

---

### Latihan 6: Mendaftarkan model dengan CLI

Daftarkan folder terkompilasi menggunakan ID model yang berbeda. Pendaftaran merujuk ke berkas yang sudah ada; berkas tersebut tidak disalin ke cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Periksa model yang terdaftar:

```bash
foundry model info qwen3-workshop:1
```

Biarkan direktori terkompilasi tetap di tempatnya selama pendaftaran masih digunakan. `foundry cache cd` mengubah direktori cache; perintah ini tidak mendaftarkan model.

---

### Latihan 7: Menjalankan Model Kustom dengan CLI

Mulai sesi obrolan interaktif dengan ID model yang Anda daftarkan:

```bash
foundry run qwen3-workshop:1 --verbose
```

Bendera `--verbose` menampilkan informasi diagnostik tambahan, yang berguna saat pertama kali menguji model kustom. Jika model berhasil dimuat, Anda akan melihat prompt interaktif. Coba kirim beberapa pesan:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Ketik `exit` atau tekan `Ctrl+C` untuk mengakhiri sesi.

> **Pemecahan Masalah:** Jika model gagal dimuat, periksa hal-hal berikut:
> - File `genai_config.json` dibuat oleh pembuat model.
> - Folder hasil kompilasi masih berada di jalur yang diberikan ke `foundry model register`.
> - File model ONNX berada di direktori yang benar.
> - RAM yang tersedia cukup untuk model, runtime, dan penyedia eksekusi yang dipilih.
> - Jika model mengeluarkan `<think>...</think>` tag, periksa dokumentasi khusus model dan templat obrolannya untuk mengetahui pengaturan berpikir yang didukung.

---

### Latihan 8: Kueri Model Kustom melalui REST API

Jika Anda keluar dari sesi interaktif pada Latihan 7, model mungkin tidak lagi dimuat. Mulai layanan Foundry Local dan muat model terlebih dahulu:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Periksa port yang digunakan layanan:

```bash
foundry server status
```

Kemudian kirim permintaan (ganti `5273` dengan port Anda yang sebenarnya jika berbeda):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Catatan untuk Windows:** Perintah `curl` di atas menggunakan sintaks bash. Di Windows, gunakan cmdlet PowerShell `Invoke-RestMethod` berikut sebagai gantinya.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Latihan 9: Gunakan Model Kustom dengan OpenAI SDK

Anda dapat terhubung ke model kustom menggunakan kode OpenAI SDK yang sama persis dengan yang Anda gunakan untuk model bawaan (lihat [Bagian 3](part3-sdk-and-apis.md)). Satu-satunya perbedaan adalah nama modelnya.

Di setiap contoh, ganti `5273` dengan port yang dilaporkan oleh `foundry server status` pada Latihan 8. Biarkan layanan tetap berjalan dan model yang terdaftar tetap dimuat saat Anda mengirim permintaan.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Poin penting:** Model terdaftar yang kompatibel menggunakan API lokal yang sama. Setiap model mungkin mendukung fitur dan parameter permintaan yang berbeda.

---

### Latihan 10: Uji Model Kustom dengan Foundry Local SDK

Pendaftaran melalui CLI dan katalog model yang dikelola SDK adalah dua cara terpisah untuk menemukan model kustom. Untuk menjelajahi inferensi yang dikelola SDK, gunakan contoh Python, JavaScript, atau C# di [panduan kompilasi saat ini](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Atur direktori cache model SDK ke direktori **induk** dari direktori model hasil kompilasi Anda, pilih `qwen3-workshop:1` dari model yang di-cache, lalu bongkar model setelah digunakan. Contoh dalam panduan menggunakan nama dan jalur model yang berbeda, jadi sesuaikan keduanya untuk latihan ini. Penemuan cache SDK dan konversi Qwen3 belum divalidasi ulang secara menyeluruh untuk lokakarya ini.

---

## Memilih Model untuk Dikompilasi

Qwen3-0.6B digunakan sebagai contoh acuan di lab ini karena ukurannya kecil, cepat dikompilasi, dan tersedia secara bebas di bawah lisensi Apache 2.0. Namun, Anda dapat mengompilasi banyak model lainnya. Berikut beberapa saran:

| Model | ID Hugging Face | Parameter | Lisensi | Catatan |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Sangat kecil, kompilasi cepat, cocok untuk pengujian |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Kualitas lebih baik, tetap cepat dikompilasi |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Kualitas tinggi, membutuhkan lebih banyak RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Memerlukan persetujuan lisensi di Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Kualitas tinggi, unduhan lebih besar dan kompilasi lebih lama |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Sudah tersedia di katalog Foundry Local (berguna untuk perbandingan) |

> **Pengingat lisensi:** Selalu periksa lisensi model di Hugging Face sebelum menggunakannya. Beberapa model (seperti Llama) mengharuskan Anda menyetujui perjanjian lisensi dan melakukan autentikasi dengan `huggingface-cli login` sebelum mengunduh.

---

## Konsep: Kapan Menggunakan Model Kustom

| Skenario | Mengapa Mengompilasi Sendiri? |
|----------|----------------------|
| **Model yang Anda perlukan tidak ada di katalog** | Katalog Foundry Local dikurasi. Jika model yang Anda inginkan tidak tercantum, kompilasilah sendiri. |
| **Model yang disetel dengan penyesuaian** | Jika Anda telah menyetel model dengan data khusus domain, Anda perlu mengompilasi bobot model sendiri. |
| **Persyaratan kuantisasi khusus** | Anda mungkin menginginkan presisi atau strategi kuantisasi yang berbeda dari pengaturan bawaan katalog. |
| **Rilis model yang lebih baru** | Saat model baru dirilis di Hugging Face, model tersebut mungkin belum tersedia di katalog Foundry Local. Dengan mengompilasinya sendiri, Anda dapat langsung mengaksesnya. |
| **Riset dan eksperimen** | Mencoba berbagai arsitektur, ukuran, atau konfigurasi model secara lokal sebelum menentukan pilihan untuk produksi. |

---

## Ringkasan

Di lab ini, Anda telah mempelajari cara:

| Langkah | Yang Anda Lakukan |
|------|-------------|
| 1 | Menginstal pembuat model ONNX Runtime GenAI |
| 2 | Mengompilasi `Qwen/Qwen3-0.6B` dari Hugging Face menjadi model ONNX yang dioptimalkan |
| 3 | Membuat metadata model untuk penemuan cache SDK |
| 4 | Mendaftarkan model hasil kompilasi dengan CLI |
| 5 | Menjalankan obrolan interaktif dengan model kustom melalui CLI |
| 6 | Membuat kueri pada model melalui REST API yang kompatibel dengan OpenAI |
| 7 | Terhubung dari Python, JavaScript, dan C# menggunakan OpenAI SDK |
| 8 | Menjelajahi contoh SDK terkini untuk model kustom |

Model yang kompatibel memerlukan arsitektur yang didukung, aset ONNX Runtime GenAI, dan konfigurasi yang sesuai. API yang kompatibel dengan OpenAI memungkinkan klien menggunakan model terdaftar melalui layanan lokal.

---

## Hal-Hal Penting

| Konsep | Detail |
|---------|--------|
| Pembuat Model ONNX Runtime GenAI | Mengonversi model Hugging Face ke format ONNX dengan kuantisasi menggunakan satu perintah |
| Format ONNX | Foundry Local memerlukan model ONNX dengan konfigurasi ONNX Runtime GenAI |
| Templat obrolan | Tokenizer dan templat model menjelaskan cara memformat prompt |
| Target perangkat keras | Kompilasi untuk CPU, GPU NVIDIA (CUDA), DirectML (GPU Windows), atau WebGPU, bergantung pada perangkat keras Anda |
| Kuantisasi | Presisi yang lebih rendah (int4) mengurangi ukuran dan meningkatkan kecepatan dengan mengorbankan sebagian akurasi; fp16 mempertahankan kualitas tinggi pada GPU |
| Kompatibilitas API | Model kustom menggunakan API yang kompatibel dengan OpenAI, sama seperti model bawaan |
| Foundry Local SDK | Konfigurasikan cache atau katalog lokal SDK untuk menemukan model kustom |

---

## Bacaan Lanjutan

| Sumber | Tautan |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Panduan model kustom Foundry Local | [Mengompilasi model untuk Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Keluarga model Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentasi Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Langkah Berikutnya

Lanjutkan ke [Bagian 11: Pemanggilan Alat dengan Model Lokal](part11-tool-calling.md) untuk mempelajari cara mengaktifkan model lokal Anda agar dapat memanggil fungsi eksternal.

[← Bagian 9: Transkripsi Suara dengan Whisper](part9-whisper-voice-transcription.md) | [Bagian 11: Pemanggilan Alat →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->