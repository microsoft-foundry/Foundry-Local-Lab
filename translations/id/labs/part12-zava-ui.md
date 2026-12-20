![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 12: Membuat UI Web untuk Zava Creative Writer

> **Tujuan:** Tambahkan antarmuka browser ke Zava Creative Writer agar Anda dapat menyaksikan pipeline multi-agen berjalan secara real time, dengan lencana status agen langsung dan teks artikel yang dialirkan, semuanya disajikan dari satu server web lokal.

Di [Bagian 7](part7-zava-creative-writer.md) Anda menjelajahi Zava Creative Writer sebagai aplikasi **CLI** (JavaScript, C#) dan **API tanpa antarmuka** (Python). Di lab ini, Anda akan menghubungkan antarmuka depan bersama berbasis **HTML murni/CSS/JavaScript** ke setiap backend agar pengguna dapat berinteraksi dengan pipeline melalui browser, bukan terminal.

---

## Yang Akan Anda Pelajari

| Tujuan | Deskripsi |
|-----------|-------------|
| Menyajikan file statis dari backend | Memasang direktori HTML/CSS/JS di samping rute API |
| Mengonsumsi NDJSON streaming di browser | Menggunakan Fetch API dengan `ReadableStream` untuk membaca JSON yang dipisahkan baris baru |
| Pesan streaming | Membandingkan pesan progres backend dan perbedaan yang diketahui |
| Pembaruan UI progresif | Memperbarui lencana status agen dan mengalirkan teks artikel token demi token |
| Menambahkan lapisan HTTP ke aplikasi CLI | Membungkus logika orkestrator yang ada dengan server bergaya Express (JS) atau minimal API ASP.NET Core (C#) |

---

## Arsitektur

UI berupa satu kumpulan file statis (`index.html`, `style.css`, `app.js`) yang digunakan bersama oleh ketiga backend. Setiap backend menyediakan dua rute yang sama:

![Arsitektur UI Zava — antarmuka depan bersama dengan tiga backend](../../../images/part12-architecture.svg)

| Rute | Metode | Tujuan |
|-------|--------|---------|
| `/` | GET | Menyajikan UI statis |
| `/api/article` | POST | Menjalankan pipeline multi-agen dan mengalirkan pesan progres |

Antarmuka depan mengirim isi JSON dan membaca respons sebagai JSON yang dipisahkan baris baru (NDJSON). Antarmuka memproses baris objek yang memiliki kolom `type` untuk memperbarui panel yang tepat dan mengabaikan baris JSON lainnya:

Isi permintaan memuat `research`, `products`, dan kolom string `assignment` . Meskipun backend menetapkan tipe media respons menjadi `text/event-stream`, backend tidak menggunakan pembingkaian Server-Sent Events (`data:` baris dan pemisah baris kosong).

Backend Python mengeluarkan setiap pesan progres dan larik evaluasi akhir pada baris JSON tersendiri. Ketiga backend belum diverifikasi agar berperilaku identik.

| Jenis pesan | Arti |
|-------------|---------|
| `message` | Pembaruan status (misalnya, "Memulai tugas agen peneliti...") |
| `researcher` | Hasil riset siap |
| `marketing` | Hasil pencarian produk siap |
| `writer` | Penulis dimulai atau selesai (berisi `{ start: true }` atau `{ complete: true }`) |
| `partial` | Satu token streaming dari Penulis (berisi `{ text: "..." }`) |
| `editor` | Penilaian Editor siap |
| `error` | Terjadi kesalahan |

![Perutean jenis pesan di browser](../../../images/part12-message-types.svg)

![Urutan streaming — komunikasi Browser ke Backend](../../../images/part12-streaming-sequence.svg)

---

## Prasyarat

- Selesaikan [Bagian 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Platform Foundry Local yang didukung: Windows 11, versi 24H2 (build 26100) atau yang lebih baru, atau macOS/Linux pada arsitektur yang didukung. Lihat [referensi Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) untuk detail platform.
- Runtime untuk backend yang ingin Anda jalankan: **Python 3.11–3.14**, **Node.js 22 atau yang lebih baru**, atau **.NET 10 SDK**.
- Akses internet dan ruang disk yang cukup untuk penggunaan pertama. Setiap backend menggunakan SDK untuk mengunduh `phi-3.5-mini` jika belum tersimpan di cache; Anda tidak perlu menginstal Foundry Local CLI atau mengunduh model terlebih dahulu.
- Browser web modern (Chrome, Edge, Firefox, atau Safari)

---

## UI Bersama

Sebelum mengubah kode backend, luangkan waktu untuk menjelajahi antarmuka depan yang akan digunakan oleh ketiga jalur bahasa. File-file ini berada di `zava-creative-writer-local/ui/`:

| File | Tujuan |
|------|---------|
| `index.html` | Tata letak halaman: formulir input, lencana status agen, area keluaran artikel, panel detail yang dapat diciutkan |
| `style.css` | Penataan gaya minimal dengan variasi warna lencana status (menunggu, berjalan, selesai, error) |
| `app.js` | Pemanggilan Fetch, `ReadableStream` pembaca baris, dan logika pembaruan DOM |

> **Tips:** Buka `index.html` langsung di browser untuk melihat pratinjau tata letak. Belum ada yang berfungsi karena backend belum tersedia, tetapi Anda dapat melihat strukturnya.

### Cara Kerja Pembaca Stream

Cuplikan berikut dari `app.js` membaca isi respons potongan demi potongan dan memisahkannya pada batas baris baru:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Setiap pesan yang diuraikan diteruskan ke `handleMessage()`, yang memperbarui elemen DOM terkait berdasarkan `msg.type`. Baca fungsi lengkapnya di `app.js` untuk melihat cara fungsi tersebut menangani sisa buffer setelah stream berakhir.

---

## Latihan

### Latihan 1: Jalankan Backend Python dengan UI

Varian Python (FastAPI) sudah memiliki endpoint API streaming. Satu-satunya perubahan adalah memasang folder `ui/` sebagai file statis.

**1.1** Buka direktori API Python dan instal dependensi:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Jalankan server:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Buka browser Anda di `http://localhost:8000`. Anda akan melihat UI Zava Creative Writer dengan tiga kolom teks dan tombol "Buat Artikel".

**1.4** Klik **Buat Artikel** dengan nilai bawaan. Amati perubahan status agen dan teks artikel di panel keluaran. Jika editor meminta revisi, penulis dan editor akan berjalan lagi.

Jika editor mengembalikan JSON yang tidak valid atau keputusan yang tidak dikenali, backend akan mengirim kesalahan alih-alih menganggap artikel telah disetujui.

> **Pemecahan Masalah:** Jika halaman menampilkan respons JSON alih-alih UI, pastikan Anda menjalankan `main.py` yang telah diperbarui dan memasang file statis. Endpoint `/api/article` tetap berfungsi di jalur aslinya; pemasangan file statis menyajikan UI pada semua rute lainnya.

**Cara kerjanya:** File `main.py` yang diperbarui menambahkan satu baris di bagian bawah:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Ini menyajikan setiap file dari `zava-creative-writer-local/ui/` sebagai aset statis, dengan `index.html` sebagai dokumen default. Rute `/api/article` POST didaftarkan sebelum pemasangan statis, sehingga rute tersebut mendapat prioritas.

---

### Latihan 2: Menambahkan Server Web ke Varian JavaScript

Varian JavaScript saat ini merupakan aplikasi CLI (`main.mjs`). File baru, `server.mjs`, membungkus modul agen yang sama di balik server HTTP dan menyajikan UI bersama.

**2.1** Buka direktori JavaScript dan instal dependensi:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Jalankan server web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Anda akan melihat:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Buka `http://localhost:3000` di browser Anda dan klik **Buat Artikel**. Backend JavaScript menyajikan UI yang sama; bandingkan pesan statusnya dengan backend Python.

**Pelajari kodenya:** Buka `server.mjs` dan perhatikan pola-pola utamanya:

- **Penyajian file statis** menggunakan modul bawaan Node.js `http`, `fs`, serta modul `path` tanpa memerlukan framework eksternal.
- **Perlindungan dari traversal jalur** menormalkan jalur yang diminta dan memverifikasi bahwa jalur tersebut tetap berada di dalam direktori `ui/` .
- **Streaming NDJSON** menggunakan helper `sendLine()` yang menserialisasi setiap objek, menghapus baris baru internal, dan menambahkan baris baru di bagian akhir.
- **Orkestrasi agen** menggunakan kembali modul yang sudah ada `researcher.mjs`, `product.mjs`, `writer.mjs`, dan `editor.mjs` tanpa perubahan.

<details>
<summary>Cuplikan utama dari server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Latihan 3: Menambahkan Minimal API ke Varian C# #

Varian C# saat ini merupakan aplikasi konsol. Proyek baru, `csharp-web`, menggunakan minimal API ASP.NET Core untuk menyediakan pipeline yang sama sebagai layanan web.

**3.1** Buka proyek web C# dan pulihkan paket:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Jalankan server web:

```bash
dotnet run
```

```powershell
dotnet run
```

Anda akan melihat:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Buka `http://localhost:5000` di browser Anda dan klik **Buat Artikel**.

**Pelajari kodenya:** Buka `Program.cs` di direktori `csharp-web` dan perhatikan:

- File proyek menggunakan `Microsoft.NET.Sdk.Web` alih-alih `Microsoft.NET.Sdk`, yang menambahkan dukungan ASP.NET Core.
- File statis disajikan melalui `UseDefaultFiles` dan `UseStaticFiles` diarahkan ke direktori bersama `ui/` .
- Endpoint `/api/article` menulis baris NDJSON langsung ke `HttpContext.Response` dan melakukan flush setelah setiap baris untuk streaming real time.
- Semua logika agen (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) sama seperti versi konsol.

<details>
<summary>Cuplikan utama dari csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Latihan 4: Jelajahi Lencana Status Agen

Setelah menjelajahi UI, lihat bagaimana antarmuka depan memperbarui lencana status. Progres yang sebenarnya bergantung pada keberhasilan backend, model, dan stream.

**4.1** Buka `zava-creative-writer-local/ui/app.js` di editor Anda.

**4.2** Temukan fungsi `handleMessage()` . Perhatikan bagaimana fungsi tersebut memetakan jenis pesan ke pembaruan DOM:

| Jenis pesan | Tindakan UI |
|-------------|-----------|
| `message` yang berisi "researcher" | Mengatur lencana Researcher menjadi "Berjalan" |
| `researcher` | Mengatur lencana Researcher menjadi "Selesai" dan mengisi panel Hasil Riset |
| `marketing` | Mengatur lencana Product Search menjadi "Selesai" dan mengisi panel Produk yang Cocok |
| `writer` dengan `data.start` | Mengatur lencana Writer menjadi "Berjalan" dan mengosongkan keluaran artikel |
| `partial` | Menambahkan teks token ke keluaran artikel |
| `writer` dengan `data.complete` | Mengatur lencana Writer menjadi "Selesai" |
| `editor` | Mengatur lencana Editor menjadi "Selesai" dan mengisi panel Umpan Balik Editor |

**4.3** Buka panel "Hasil Riset", "Produk yang Cocok", dan "Umpan Balik Editor" yang dapat diciutkan di bawah artikel untuk memeriksa JSON mentah yang dihasilkan setiap agen.

---

### Latihan 5: Sesuaikan UI (Tantangan tambahan)

Coba satu atau beberapa peningkatan berikut:

**5.1 Tambahkan jumlah kata.** Setelah Writer selesai, tampilkan jumlah kata artikel di bawah panel keluaran. Anda dapat menghitungnya di `handleMessage` ketika `type === "writer"` dan `data.complete` bernilai true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Tambahkan indikator percobaan ulang.** Saat Editor meminta revisi, pipeline akan dijalankan kembali. Tampilkan banner "Revisi 1" atau "Revisi 2" di panel status. Dengarkan jenis `message` yang berisi "Revision" dan perbarui elemen DOM baru.

**5.3 Mode gelap.** Tambahkan tombol pengalih dan kelas `.dark` pada `<body>`. Ganti warna latar, teks, dan panel di `style.css` dengan selektor `body.dark` .

---

## Ringkasan

| Yang Anda lakukan | Caranya |
|-------------|-----|
| Menyajikan UI dari backend Python | Memasang folder `ui/` dengan `StaticFiles` di FastAPI |
| Menambahkan server HTTP ke varian JavaScript | Membuat `server.mjs` menggunakan modul bawaan Node.js `http` . |
| Menambahkan API web ke C# varian | Membuat `csharp-web` proyek baru dengan minimal API ASP.NET Core |
| Mengonsumsi NDJSON streaming di browser | Menggunakan `fetch()` dengan `ReadableStream` dan penguraian JSON baris demi baris |
| Memperbarui UI secara real time | Memetakan jenis pesan ke pembaruan DOM (badge, teks, panel yang dapat diciutkan) |

---

## Inti Penting

1. Sebuah **front end statis bersama** dapat bekerja dengan backend apa pun yang menggunakan protokol streaming yang sama, menegaskan nilai pola API yang kompatibel dengan OpenAI.
2. **JSON yang dibatasi baris baru (NDJSON)** adalah format streaming sederhana yang berfungsi secara native dengan browser `ReadableStream` API.
3. Varian **Python** memerlukan perubahan paling sedikit karena sudah memiliki endpoint FastAPI; varian JavaScript dan C# memerlukan pembungkus HTTP tipis.
4. Mempertahankan UI sebagai **HTML biasa/CSS/JS** menghindari alat build, dependensi framework, dan kompleksitas tambahan bagi peserta lokakarya.
5. Modul agen yang sama (Peneliti, Produk, Penulis, Editor) digunakan kembali tanpa modifikasi; hanya lapisan transport yang berubah.

---

## Bacaan Lebih Lanjut

| Sumber | Tautan |
|----------|------|
| MDN: Menggunakan Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| File Statis FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| File Statis ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Spesifikasi NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Lanjutkan ke [Bagian 13: Lokakarya Selesai](part13-workshop-complete.md) untuk ringkasan semua hal yang telah Anda buat selama lokakarya ini.

---

[← Bagian 11: Pemanggilan Tool](part11-tool-calling.md) | [Bagian 13: Lokakarya Selesai →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->