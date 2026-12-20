![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 10: Menggunakan Model Tersuai atau Hugging Face dengan Foundry Local

> **Matlamat:** Terokai cara menyusun model Hugging Face yang serasi ke dalam format ONNX, mendaftarkannya dengan Foundry Local, serta menggunakan CLI dan API yang serasi dengan OpenAI.

## Gambaran Keseluruhan

Foundry Local disertakan dengan katalog model prasusun, tetapi anda tidak terhad kepada senarai itu. Sesetengah model bahasa yang tersedia di [Hugging Face](https://huggingface.co/) atau disimpan secara setempat dalam format PyTorch / Safetensors boleh ditukar menjadi model ONNX Runtime GenAI yang serasi. Sokongan bergantung pada seni bina model, alat penukaran dan perkakasan sasaran.

Latihan di bawah meneroka **ONNX Runtime GenAI Model Builder**. Microsoft juga mendokumenkan [Olive untuk penyusunan model](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) dan mengesyorkan agar anda menyemak resipi khusus model yang terkini. Arahan penukaran dan seni bina yang disokong boleh berubah antara keluaran.

Makmal ini menggunakan **Qwen/Qwen3-0.6B** daripada Hugging Face sebagai contoh. Contoh ini memerlukan muat turun model dan belum disahkan semula dengan setiap keluaran Model Builder semasa. Jika penukaran gagal, rujuk [panduan penyusunan Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) yang terkini dan resipi model sebelum meneruskan.

---

## Objektif Pembelajaran

Pada akhir makmal ini, anda akan dapat:

- Menjelaskan sebab penyusunan model tersuai berguna dan bila anda mungkin memerlukannya
- Memasang ONNX Runtime GenAI Model Builder
- Menyusun model Hugging Face kepada format ONNX yang dioptimumkan dengan satu arahan
- Memahami parameter penyusunan utama (penyedia pelaksanaan, ketepatan)
- Mencipta metadata untuk penemuan cache SDK
- Mendaftarkan model tersusun yang serasi dengan CLI Foundry Local
- Menjalankan inferens terhadap model tersuai menggunakan CLI, REST API dan OpenAI SDK

---

## Prasyarat

| Keperluan | Butiran |
|-------------|---------|
| **Foundry Local CLI** | Dipasang dan berada pada `PATH` ([Bahagian 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Julat Python yang disokong bengkel ini; Builder juga mempunyai keperluan versinya sendiri |
| **pip** | Pengurus pakej Python |
| **Ruang cakera** | Sekurang-kurangnya 5 GB ruang kosong untuk fail model sumber dan model tersusun |
| **Akaun Hugging Face** | Sesetengah model memerlukan anda menerima lesen sebelum memuat turunnya. Qwen3-0.6B menggunakan lesen Apache 2.0 dan tersedia secara percuma. |

---

## Persediaan Persekitaran

Penyusunan model memerlukan beberapa pakej Python yang besar (PyTorch, ONNX Runtime GenAI, Transformers). Cipta persekitaran maya khusus supaya pakej ini tidak mengganggu Python sistem atau projek lain anda.

```bash
# From the repository root
python -m venv .venv
```

Aktifkan persekitaran:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Naik taraf pip untuk mengelakkan masalah penyelesaian kebergantungan:

```bash
python -m pip install --upgrade pip
```

> **Petua:** Jika anda sudah mempunyai `.venv` daripada makmal terdahulu, anda boleh menggunakannya semula. Pastikan persekitaran itu diaktifkan sebelum meneruskan.

---

## Konsep: Saluran Paip Penyusunan

Foundry Local memerlukan model dalam format ONNX dengan konfigurasi ONNX Runtime GenAI. Kebanyakan model sumber terbuka di Hugging Face diedarkan sebagai pemberat PyTorch atau Safetensors, jadi langkah penukaran diperlukan.

![Saluran paip penyusunan model tersuai](../../../images/custom-model-pipeline.svg)

### Apakah yang Dilakukan oleh Model Builder?

1. **Memuat turun** model sumber daripada Hugging Face (atau membacanya daripada laluan setempat).
2. **Menukar** pemberat PyTorch / atau Safetensors kepada format ONNX.
3. **Mengkuantisasikan** model kepada ketepatan yang lebih rendah (contohnya, int4) untuk mengurangkan penggunaan memori dan meningkatkan daya pemprosesan.
4. **Menghasilkan** konfigurasi ONNX Runtime GenAI (`genai_config.json`), templat sembang (`chat_template.jinja`)dan semua fail tokenizer supaya Foundry Local boleh memuatkan dan menyediakan model.

### ONNX Runtime GenAI Model Builder berbanding Microsoft Olive

Anda mungkin menemui rujukan kepada **Microsoft Olive** sebagai alat alternatif untuk pengoptimuman model. Kedua-dua alat boleh menghasilkan model ONNX, tetapi mempunyai tujuan dan pertukaran yang berbeza:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Pakej** | `onnxruntime-genai` | `olive-ai` |
| **Tujuan utama** | Menukar dan mengkuantisasikan model AI generatif untuk inferens ONNX Runtime GenAI | Rangka kerja pengoptimuman model hujung ke hujung yang menyokong banyak bahagian belakang dan sasaran perkakasan |
| **Kemudahan penggunaan** | Satu arahan — penukaran dan pengkuantisasian dalam satu langkah | Berasaskan aliran kerja — saluran paip berbilang laluan yang boleh dikonfigurasi menggunakan YAML/JSON |
| **Format output** | Format ONNX Runtime GenAI | ONNX generik, ONNX Runtime GenAI atau format lain bergantung pada aliran kerja |
| **Sasaran perkakasan** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN dan banyak lagi |
| **Pilihan pengkuantisasian** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, serta pengoptimuman graf dan penalaan mengikut lapisan |
| **Skop model** | Model AI generatif (LLM, SLM) | Sebarang model yang boleh ditukar kepada ONNX (penglihatan, NLP, audio, multimodal) |
| **Paling sesuai untuk** | Penyusunan pantas satu model untuk inferens setempat | Saluran paip produksi yang memerlukan kawalan pengoptimuman terperinci |
| **Jejak kebergantungan** | Sederhana (PyTorch, Transformers, ONNX Runtime) | Lebih besar (menambah rangka kerja Olive dan tambahan pilihan bagi setiap aliran kerja) |
| **Penyepaduan Foundry Local** | Memerlukan aset dan pendaftaran yang serasi | Bergantung pada resipi dan format output yang dipilih |

> **Nota:** Output Model Builder dan sokongan perkakasan berbeza mengikut versi dan model. Panduan [penyusunan Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) terkini menggunakan Olive; semak panduan itu dan [dokumentasi Olive](https://microsoft.github.io/Olive/) untuk laluan penukaran yang terkini. Repositori resipi yang dipautkan daripada panduan penyusunan tidak tersedia semasa semakan dibuat.

> **Nota:** Penukaran Qwen3 dan pendaftaran seterusnya dalam makmal ini belum disahkan semula dari hujung ke hujung dengan alat semasa. Jika gagal, gunakan panduan penyusunan Foundry Local terkini dan resipi yang disokongnya.

---

## Latihan Makmal

### Latihan 1: Pasang ONNX Runtime GenAI Model Builder

Pasang pakej ONNX Runtime GenAI, yang merangkumi alat Model Builder:

```bash
pip install onnxruntime-genai
```

Sahkan pemasangan dengan menyemak bahawa Model Builder tersedia:

```bash
python -m onnxruntime_genai.models.builder --help
```

Anda sepatutnya melihat output bantuan yang menyenaraikan parameter seperti `-m` (nama model), `-o` (laluan output), `-p` (ketepatan), dan `-e` (penyedia pelaksanaan).

> **Nota:** Model Builder bergantung pada PyTorch, Transformers, ONNX IR dan pakej lain. Pakej `onnxruntime-genai` sahaja mungkin tidak memasang kebergantungan Builder ini. Jika arahan bantuan melaporkan modul yang tiada, pasang kebergantungan yang diperlukan daripada sumber pakej yang diluluskan dan cuba lagi.

Muat turun model hanya daripada sumber yang anda percayai dan semak lesennya. Pilihan `hf_remote=true` Model Builder membolehkan kod yang dibekalkan oleh model dijalankan; biarkan pilihan itu dinyahdayakan melainkan anda telah menyemak dan mempercayai kod tersebut. Lihat [dokumentasi Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Latihan 2: Susun Qwen3-0.6B untuk CPU

Jalankan arahan berikut untuk memuat turun model Qwen3-0.6B daripada Hugging Face dan menyusunnya untuk inferens CPU dengan pengkuantisasian int4:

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

#### Fungsi Setiap Parameter

| Parameter | Tujuan | Nilai Digunakan |
|-----------|---------|------------|
| `-m` | ID model Hugging Face atau laluan direktori setempat | `Qwen/Qwen3-0.6B` |
| `-o` | Direktori tempat model ONNX tersusun akan disimpan | `models/qwen3` |
| `-p` | Ketepatan pengkuantisasian yang digunakan semasa penyusunan | `int4` |
| `-e` | Penyedia pelaksanaan ONNX Runtime (perkakasan sasaran) | `cpu` |
| `--extra_options hf_token=false` | Melangkau pengesahan Hugging Face (sesuai untuk model awam) | `hf_token=false` |

Masa penyusunan dan penggunaan memori bergantung pada perkakasan, model dan versi Builder.

Setelah arahan selesai, anda sepatutnya melihat direktori `models/qwen3` yang mengandungi fail model tersusun. Sahkan output:

```bash
ls models/qwen3
```

Semak `genai_config.json`, aset model ONNX dan konfigurasi tokenizer. Nama dan fail sokongan mungkin berbeza mengikut model dan versi Builder.

---

### Latihan 3: Susun untuk GPU (Pilihan)

Jika anda mempunyai GPU NVIDIA dengan sokongan CUDA, anda boleh menyusun varian yang dioptimumkan untuk GPU bagi inferens yang lebih pantas:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Nota:** Penyusunan GPU memerlukan `onnxruntime-gpu` dan pemasangan CUDA yang berfungsi. Jika kedua-duanya tiada, Model Builder akan melaporkan ralat. Anda boleh melangkau latihan ini dan meneruskan dengan varian CPU.

#### Rujukan Penyusunan Khusus Perkakasan

| Sasaran | Penyedia Pelaksanaan (`-e`) | Ketepatan Disyorkan (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` atau `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` atau `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Pertukaran Ketepatan

| Ketepatan | Saiz | Pertimbangan |
|-----------|------|----------------|
| `fp32` | Lebih besar | Asas; bandingkan pada perkakasan anda |
| `fp16` | Lebih kecil daripada fp32 | Selalunya sesuai untuk perkakasan GPU yang disokong |
| `int8` | Pemberat lebih kecil | Ukur kualiti dan kelajuan untuk model anda |
| `int4` | Pemberat lebih kecil | Ukur kualiti dan kelajuan untuk model anda |

Pengkuantisasian boleh memberikan kesan berbeza terhadap kualiti dan prestasi merentas model dan peranti. Tanda aras pilihan yang disokong oleh model dan penyedia pelaksanaan anda.

Untuk konfigurasi CUDA yang disokong, Builder turut menyediakan `--extra_options use_cuda_bf16=true` untuk jenis input dan output BF16. Semak [rujukan Builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) untuk sekatan model dan versi; BF16 bukan pengganti sejagat bagi nilai `-p` di atas.

---

### Latihan 4: Periksa konfigurasi model

Direktori tersusun sepatutnya mengandungi `genai_config.json` serta fail tokenizer dan templat sembang model. Fail yang tepat dan format templat bergantung pada model dan alat penukaran. Semak [panduan penyusunan terkini](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) jika outputnya berbeza.

#### Langkah 1: Periksa Output yang Telah Disusun

Senaraikan kandungan direktori model tersusun:

```bash
ls models/qwen3
```

Semak aset ONNX yang dijana, `genai_config.json`dan fail tokenizer. Fail templat sembang yang berasingan mungkin tiada.

#### Langkah 2: Cipta metadata untuk penemuan cache SDK

Panduan penyusunan terkini menggunakan fail `inference_model.json` untuk menamakan model tersusun bagi penemuan cache SDK. Cipta skrip Python bernama `generate_model_metadata.py` **di akar repositori**:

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

Jalankan skrip dari akar repositori:

```bash
python generate_model_metadata.py
```

Nilai `Name` mengenal pasti model tersusun untuk contoh cache SDK. Pendaftaran CLI dalam Latihan 6 juga menggunakan nama unik ini supaya tidak dikelirukan dengan model `qwen3-0.6b` dalam katalog.

#### Langkah 3: Sahkan Konfigurasi

Buka `models/qwen3/inference_model.json` dan sahkan bahawa ia mengandungi medan `Name` . Fail tokenizer dan templat sembang model berasingan daripada metadata ini.

---

### Latihan 5: Sahkan Struktur Direktori Model

Model Builder meletakkan semua fail tersusun terus ke dalam direktori output yang anda tentukan. Sahkan bahawa struktur akhir kelihatan betul:

```bash
ls models/qwen3
```

Direktori itu mungkin mengandungi fail seperti ini; nama dan aset sokongan bergantung pada Builder dan model:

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

CLI memerlukan direktori yang serasi dan mengandungi `genai_config.json` serta aset modelnya.

---

### Latihan 6: Daftarkan model dengan CLI

Daftarkan folder tersusun menggunakan ID model yang berbeza. Pendaftaran merujuk kepada fail sedia ada; fail tersebut tidak disalin ke dalam cache:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Periksa model yang didaftarkan:

```bash
foundry model info qwen3-workshop:1
```

Pastikan direktori tersusun kekal di tempatnya selagi pendaftaran digunakan. `foundry cache cd` mengubah direktori cache; ia tidak mendaftarkan model.

---

### Latihan 7: Jalankan Model Tersuai dengan CLI

Mulakan sesi sembang interaktif dengan ID model yang anda daftarkan:

```bash
foundry run qwen3-workshop:1 --verbose
```

Bendera `--verbose` memaparkan maklumat diagnostik tambahan, yang berguna apabila menguji model tersuai buat kali pertama. Jika model berjaya dimuatkan, anda akan melihat gesaan interaktif. Cuba hantar beberapa mesej:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Taip `exit` atau tekan `Ctrl+C` untuk menamatkan sesi.

> **Penyelesaian masalah:** Jika model gagal dimuatkan, semak perkara berikut:
> - Fail `genai_config.json` dijana oleh pembina model.
> - Folder yang dikompil masih berada di laluan yang diberikan kepada `foundry model register`.
> - Fail model ONNX berada dalam direktori yang betul.
> - Anda mempunyai RAM tersedia yang mencukupi untuk model, masa jalan dan pembekal pelaksanaan yang dipilih.
> - Jika model mengeluarkan teg `<think>...</think>` , semak dokumentasi khusus model dan templat sembangnya untuk mengetahui tetapan pemikiran yang disokong.

---

### Latihan 8: Buat Pertanyaan kepada Model Tersuai melalui API REST

Jika anda keluar daripada sesi interaktif dalam Latihan 7, model itu mungkin tidak lagi dimuatkan. Mulakan perkhidmatan Foundry Local dan muatkan model terlebih dahulu:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Semak port yang sedang digunakan oleh perkhidmatan:

```bash
foundry server status
```

Kemudian hantar permintaan (gantikan `5273` dengan port sebenar anda jika port itu berbeza):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Nota Windows:** Perintah `curl` di atas menggunakan sintaks bash. Pada Windows, gunakan cmdlet PowerShell `Invoke-RestMethod` di bawah.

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

### Latihan 9: Gunakan Model Tersuai dengan OpenAI SDK

Anda boleh menyambung kepada model tersuai anda menggunakan kod OpenAI SDK yang sama seperti yang anda gunakan untuk model terbina dalam (lihat [Bahagian 3](part3-sdk-and-apis.md)). Satu-satunya perbezaan ialah nama model.

Dalam setiap contoh, gantikan `5273` dengan port yang dilaporkan oleh `foundry server status` dalam Latihan 8. Pastikan perkhidmatan terus berjalan dan model berdaftar dimuatkan semasa anda membuat permintaan.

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

> **Perkara utama:** Model berdaftar yang serasi menggunakan API setempat yang sama. Model individu mungkin menyokong ciri dan parameter permintaan yang berbeza.

---

### Latihan 10: Uji Model Tersuai dengan Foundry Local SDK

Pendaftaran CLI dan katalog model yang diuruskan SDK ialah dua cara berasingan untuk mencari model tersuai. Untuk meneroka inferens yang diuruskan SDK, gunakan contoh Python, JavaScript atau C# dalam [panduan kompilasi semasa](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Tetapkan direktori cache model SDK kepada **direktori induk** bagi direktori model terkompil anda, pilih `qwen3-workshop:1` daripada model yang dicache, dan nyahmuatkannya selepas digunakan. Contoh dalam panduan itu menggunakan nama dan laluan model yang berbeza, jadi sesuaikan kedua-duanya untuk latihan ini. Penemuan cache SDK dan penukaran Qwen3 belum disahkan semula dari hujung ke hujung untuk bengkel ini.

---

## Memilih Model untuk Dikompil

Qwen3-0.6B digunakan sebagai contoh rujukan dalam makmal ini kerana saiznya kecil, pantas dikompil dan tersedia secara percuma di bawah lesen Apache 2.0. Walau bagaimanapun, anda boleh mengkompil banyak model lain. Berikut ialah beberapa cadangan:

| Model | ID Hugging Face | Parameter | Lesen | Nota |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Sangat kecil, kompilasi pantas, sesuai untuk ujian |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Kualiti lebih baik, masih pantas dikompil |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Kualiti tinggi, memerlukan lebih banyak RAM |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Penerimaan lesen di Hugging Face diperlukan |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Kualiti tinggi, muat turun lebih besar dan kompilasi lebih lama |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Sudah tersedia dalam katalog Foundry Local (berguna untuk perbandingan) |

> **Peringatan tentang lesen:** Sentiasa semak lesen model di Hugging Face sebelum menggunakannya. Sesetengah model (seperti Llama) memerlukan anda menerima perjanjian lesen dan mengesahkan diri dengan `huggingface-cli login` sebelum memuat turunnya.

---

## Konsep: Bila Perlu Menggunakan Model Tersuai

| Senario | Mengapa Mengkompil Model Sendiri? |
|----------|----------------------|
| **Model yang anda perlukan tiada dalam katalog** | Katalog Foundry Local dikurasi. Jika model yang anda inginkan tiada dalam senarai, kompil model itu sendiri. |
| **Model terlaras halus** | Jika anda telah melaras halus model menggunakan data khusus domain, anda perlu mengkompil pemberat model sendiri. |
| **Keperluan pengkuantitian khusus** | Anda mungkin mahukan ketepatan atau strategi pengkuantitian yang berbeza daripada tetapan lalai katalog. |
| **Keluaran model yang lebih baharu** | Apabila model baharu dikeluarkan di Hugging Face, model itu mungkin belum lagi tersedia dalam katalog Foundry Local. Mengkompilnya sendiri memberi anda akses serta-merta. |
| **Penyelidikan dan eksperimen** | Mencuba seni bina, saiz atau konfigurasi model yang berbeza secara setempat sebelum memilih model untuk pengeluaran. |

---

## Ringkasan

Dalam makmal ini, anda telah mempelajari cara untuk:

| Langkah | Perkara yang Dilakukan |
|------|-------------|
| 1 | Memasang pembina model ONNX Runtime GenAI |
| 2 | Mengkompil `Qwen/Qwen3-0.6B` daripada Hugging Face menjadi model ONNX yang dioptimumkan |
| 3 | Mencipta metadata model untuk penemuan cache SDK |
| 4 | Mendaftarkan model terkompil dengan CLI |
| 5 | Menjalankan sembang interaktif dengan model tersuai melalui CLI |
| 6 | Membuat pertanyaan kepada model melalui API REST yang serasi dengan OpenAI |
| 7 | Menyambung dari Python, JavaScript dan C# menggunakan OpenAI SDK |
| 8 | Meneroka contoh SDK semasa untuk model tersuai |

Model yang serasi memerlukan seni bina yang disokong, aset ONNX Runtime GenAI dan konfigurasi yang sesuai. API yang serasi dengan OpenAI membolehkan klien menggunakan model berdaftar melalui perkhidmatan setempat.

---

## Inti pati utama

| Konsep | Butiran |
|---------|--------|
| Pembina Model ONNX Runtime GenAI | Menukar model Hugging Face kepada format ONNX dengan pengkuantitian menggunakan satu perintah |
| Format ONNX | Foundry Local memerlukan model ONNX dengan konfigurasi ONNX Runtime GenAI |
| Templat sembang | Tokenisasi dan templat model menerangkan cara memformatkan gesaan |
| Sasaran perkakasan | Kompil untuk CPU, GPU NVIDIA (CUDA), DirectML (GPU Windows)atau WebGPU bergantung pada perkakasan anda |
| Pengkuantitian | Ketepatan lebih rendah (int4) mengurangkan saiz dan meningkatkan kelajuan dengan mengorbankan sedikit ketepatan; fp16 mengekalkan kualiti tinggi pada GPU |
| Keserasian API | Model tersuai menggunakan API yang sama dan serasi dengan OpenAI seperti model terbina dalam |
| Foundry Local SDK | Konfigurasikan cache SDK atau katalog setempat untuk menemukan model tersuai |

---

## Bacaan Lanjut

| Sumber | Pautan |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Panduan model tersuai Foundry Local | [Kompil model untuk Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Keluarga model Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentasi Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Langkah Seterusnya

Teruskan ke [Bahagian 11: Panggilan Alat dengan Model Setempat](part11-tool-calling.md) untuk mempelajari cara membolehkan model setempat anda memanggil fungsi luaran.

[← Bahagian 9: Transkripsi Suara Whisper](part9-whisper-voice-transcription.md) | [Bahagian 11: Panggilan Alat →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->