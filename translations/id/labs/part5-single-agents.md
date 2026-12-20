![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 5: Membangun Agen AI dengan Agent Framework

> **Tujuan:** Membangun agen dengan instruksi dan peran yang ditetapkan, didukung oleh model Foundry Local lokal.

## Apa Itu Agen AI?

Di Bagian 3, Anda mengirimkan prompt ke model. Agen menambahkan instruksi dan cara untuk menjalankan tugas menggunakan model tersebut: misalnya, Anda dapat memintanya bertindak sebagai peninjau kode yang membantu. Beberapa agen juga dapat menggunakan alat atau menyimpan riwayat percakapan, tetapi kemampuan tersebut perlu dikonfigurasi; kemampuan itu tidak otomatis tersedia hanya karena disebut “agen”.

Dalam lab ini, Anda akan menjalankan agen, mengubah perannya, dan mempelajari cara membawa konteks dari satu giliran percakapan ke giliran berikutnya. Model tetap menghasilkan jawabannya, jadi periksa hasil yang penting.

![Pola ChatAgent](../../../translated_images/id/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) menyediakan abstraksi agen untuk berbagai penyedia model. Python menggunakan integrasi Foundry Local-nya. C# membungkus klien chat generik yang kompatibel dengan OpenAI dan diarahkan ke layanan lokal; [panduan integrasi Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) saat ini tidak mencantumkan penyedia .NET bawaan. Contoh JavaScript justru mengimplementasikan sendiri **buatan tangan** `ChatAgent` di sekitar klien OpenAI; ini bukan integrasi Agent Framework.

| Konsep | Dalam lokakarya ini |
|---------|------------------|
| Klien | Menghubungkan agen ke model lokal. |
| Instruksi | Menjelaskan peran dan perilaku yang diinginkan. |
| Menjalankan | Mengirim tugas dan menerima respons. |
| Sesi atau riwayat | Membawa giliran percakapan sebelumnya jika digunakan kembali secara eksplisit. |

---

## Latihan

### Latihan 1 - Memahami Pola Agen

Agen menggabungkan klien model dengan instruksi dan pemanggilan. Instruksi berbeda dari pesan pengguna: instruksi menjelaskan peran agen yang berkelanjutan, sedangkan pesan pengguna memberinya tugas untuk dijalankan kali ini.

Bayangkan seorang peninjau kode. Instruksinya mungkin memintanya memberikan umpan balik yang membangun; pesan pengguna menyediakan kode yang perlu ditinjau. Bagaimana jawaban mungkin berubah jika instruksinya justru meminta ringkasan singkat?

### Latihan 2 - Menjalankan Contoh Agen Tunggal

Pilih salah satu bahasa. Proses pertama mungkin mengunduh model dan penyedia eksekusi, jadi sediakan waktu dan ruang disk yang cukup. Contoh-contoh ini menggunakan alias yang berbeda: Python menggunakan `phi-4-mini`; JavaScript dan C# menggunakan `phi-3.5-mini`. Jika alias tidak tersedia, pilih model chat yang kompatibel dari `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Gunakan Python 3.11–3.14. Dari direktori root repositori, siapkan lingkungan lokakarya:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Di macOS atau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Baca [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Kode ini mengimpor `Agent` dari `agent_framework` dan `FoundryLocalClient` dari `agent_framework.foundry`, membuat `FoundryLocalClient(model=alias)`, lalu meneruskannya ke `Agent(client=client, ...)`. Kode ini mencetak `result.text`, kemudian menggunakan `agent.run(..., stream=True)` untuk respons yang dialirkan. Klien menyiapkan model dan layanan HTTP lokal; contoh ini menutup klien dan manajernya saat proses dihentikan. Lihat [integrasi resmi Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Gunakan Node.js 22 atau yang lebih baru. Baca [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` mengembalikan manajer yang memulai layanan web. Contoh ini memuat model dan membuat klien OpenAI menggunakan URL yang ditemukan beserta `/v1`. Kode `ChatAgent` miliknya mengirimkan instruksi, riwayat tersimpan, dan pesan pengguna; kode ini menyimpan setiap giliran dalam larik di memori.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Baca [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Contoh ini menyiapkan penyedia eksekusi dan model, memulai layanan lokal, lalu membuat klien OpenAI `ChatClient` yang diarahkan ke URL yang ditemukan. `AsAIAgent()` membungkus klien tersebut sebagai agen Agent Framework `AIAgent`. `RunAsync()` mengembalikan respons; `RunStreamingAsync()` menghasilkan pembaruan. Proyek ini menargetkan .NET 10 dan merujuk pada `Microsoft.Agents.AI.OpenAI` 1.28.0. Untuk rilis yang lebih baru, periksa [catatan rilis Agent Framework](https://github.com/microsoft/agent-framework/releases) dan [integrasi OpenAI resmi](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Hasil yang diharapkan:** Python dan C# mencetak lelucon lengkap dan respons yang dialirkan. Contoh JavaScript mencetak satu respons lengkap. Pilihan kata berbeda-beda tergantung model dan proses yang dijalankan.

> **Pemecahan masalah:** Jika model tidak ditemukan atau gagal dimuat, periksa alias dan perangkat keras yang tersedia di Bagian 1–2. Periksa versi dependensi dalam manifes proyek yang dipilih, alih-alih mencampur contoh dari SDK versi lama.

### Latihan 3 - Mengubah Persona

Instruksi membantu membentuk respons agen. Cobalah salah satu peran berikut dengan mengganti teks `instructions` pada contoh yang Anda pilih:

| Persona | Contoh instruksi |
|---------|----------------------|
| Peninjau kode | “Berikan umpan balik yang membangun tentang keterbacaan dan kebenaran.” |
| Pemandu wisata | “Sarankan kegiatan untuk pengunjung dan jelaskan setiap pilihan secara singkat.” |
| Tutor Sokratik | “Bimbing pelajar dengan pertanyaan alih-alih langsung memberikan jawabannya.” |
| Penulis teknis | “Jelaskan gagasan teknis dengan jelas dan sertakan contoh singkat.” |

1. Ubah prompt pengguna agar sesuai dengan peran tersebut.
2. Jalankan contoh sekali lagi dan bandingkan jawabannya dengan jawaban semula.
3. Buat instruksinya lebih spesifik, lalu coba sekali lagi.

**Hasil yang diharapkan:** Respons seharusnya mencerminkan peran baru, meskipun instruksi tidak menjamin keluaran yang benar atau sesuai.

### Latihan 4 - Membawa Konteks dari Satu Giliran ke Giliran Berikutnya

Instruksi agen tidak otomatis membuat pemanggilan yang terpisah berbagi percakapan. Sebuah **sesi** menyimpan konteks untuk suatu percakapan; gunakan kembali sesi yang sama untuk kedua pemanggilan. Contoh agen tunggal Python dan C# dalam lokakarya ini tidak menggunakan sesi bersama, jadi kedua pemanggilannya tidak boleh dianggap sebagai demonstrasi memori. Untuk latihan ini, ubah instruksi agen menjadi “Anda adalah asisten yang membantu” sebelum mengganti pemanggilan.

Dalam contoh Python, setelah membuat `agent`, ganti blok demonstrasi non-streaming dan streaming di dalam `try` dengan:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Dalam contoh C# , setelah membuat `joker`, ganti kode mulai dari `var prompt` hingga keluaran streaming dengan:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Kode berikut merupakan tambahan di dalam metode contoh yang sudah ada, bukan berkas mandiri. Dalam JavaScript, contoh agen tunggal sudah menyimpan `this.history`. Ganti pemanggilan `agent.run()` dan pernyataan cetak yang sudah ada, sebelum pembersihan, dengan:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Kedua pemanggilan menggunakan instans agen yang sama. Riwayatnya hanya disimpan di memori dan hilang saat proses berakhir.

**Hasil yang diharapkan:** Respons kedua dapat menggunakan nama dari giliran pertama. Jika tidak, periksa pesan atau sesi lalu coba lagi; jawaban yang dihasilkan tidak deterministik. Lihat [percakapan dan memori Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Latihan 5 - Meminta Keluaran Terstruktur

Minta agen mengembalikan objek JSON dengan kolom `sentiment` dan `summary` untuk sebuah kalimat pendek. Latihan Python berikut melanjutkan contoh agen tunggal yang sudah ada: tambahkan `import json` di dekat impor, ubah instruksi agen menjadi `Return only JSON with string fields sentiment and summary.`, lalu ganti pemanggilan demonstrasi di dalam `try` dengan:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

Dalam JavaScript atau C#, terapkan perubahan yang sama pada instruksi dan gunakan teks yang dikembalikan oleh contoh dengan `JSON.parse` atau `System.Text.Json.JsonDocument.Parse`, secara berurutan. Tangani kesalahan penguraian dan periksa apakah kedua kolom ada serta berisi string sebelum menggunakannya. Jalankan contoh beberapa kali dan bandingkan respons mentah jika validasi gagal.

**Hasil yang diharapkan:** Anda mungkin mendapatkan objek JSON yang berguna, tetapi instruksi saja tidak memberlakukan skema atau menjamin respons yang valid. Jangan pernah menganggap tingkat keyakinan yang dilaporkan sendiri oleh model sebagai probabilitas yang terkalibrasi. Untuk opsi keluaran terstruktur yang didukung, lihat [panduan keluaran terstruktur Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Inti Pembelajaran

| Konsep | Hal yang Dipelajari |
|---------|-----------------|
| Peran | Instruksi memandu perilaku, tetapi tidak menjaminnya. |
| Framework dan kode kustom | Python dan C# menggunakan Agent Framework; JavaScript mengimplementasikan pembungkusnya sendiri. |
| Percakapan | Gunakan kembali sesi atau simpan riwayat secara eksplisit untuk membawa konteks. |
| Keluaran terstruktur | Uraikan dan validasi keluaran model, bahkan jika JSON diminta. |
| Eksekusi lokal | Foundry Local menjalankan model di perangkat; unduhan awal memerlukan konektivitas. |

## Langkah Berikutnya

Lanjutkan ke [Bagian 6: Alur Kerja Multi-Agen](part6-multi-agent-workflows.md) untuk menghubungkan agen-agen khusus ke dalam sebuah pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->