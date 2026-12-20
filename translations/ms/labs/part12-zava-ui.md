![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 12: Membina UI Web untuk Zava Creative Writer

> **Matlamat:** Tambahkan bahagian hadapan berasaskan pelayar pada Zava Creative Writer supaya anda boleh melihat saluran paip berbilang ejen berjalan dalam masa nyata, dengan lencana status ejen langsung dan teks artikel yang distrim, semuanya disediakan daripada satu pelayan web setempat.

Dalam [Bahagian 7](part7-zava-creative-writer.md) anda meneroka Zava Creative Writer sebagai **aplikasi CLI** (JavaScript, C#) dan **API tanpa antara muka** (Python). Dalam makmal ini, anda akan menyambungkan bahagian hadapan **HTML biasa/CSS/JavaScript** yang dikongsi kepada setiap bahagian belakang supaya pengguna boleh berinteraksi dengan saluran paip melalui pelayar dan bukannya terminal.

---

## Perkara yang Akan Anda Pelajari

| Objektif | Penerangan |
|-----------|-------------|
| Sediakan fail statik daripada bahagian belakang | Lekapkan direktori HTML/CSS/JS bersama-sama laluan API anda |
| Gunakan NDJSON penstriman dalam pelayar | Gunakan Fetch API dengan `ReadableStream` untuk membaca JSON yang dipisahkan baris |
| Mesej penstriman | Bandingkan mesej kemajuan bahagian belakang serta perbezaan yang diketahui |
| Kemas kini UI secara berperingkat | Kemas kini lencana status ejen dan strim teks artikel token demi token |
| Tambahkan lapisan HTTP pada aplikasi CLI | Balut logik pengatur cara sedia ada dalam pelayan gaya Express (JS) atau API minimum ASP.NET Core (C#) |

---

## Seni Bina

UI ialah satu set fail statik (`index.html`, `style.css`, `app.js`) yang dikongsi oleh ketiga-tiga bahagian belakang. Setiap bahagian belakang menyediakan dua laluan yang sama:

![Seni bina UI Zava — bahagian hadapan dikongsi dengan tiga bahagian belakang](../../../images/part12-architecture.svg)

| Laluan | Kaedah | Tujuan |
|-------|--------|---------|
| `/` | GET | Menyediakan UI statik |
| `/api/article` | POST | Menjalankan saluran paip berbilang ejen dan menstrim mesej kemajuan |

Bahagian hadapan menghantar isi JSON dan membaca respons sebagai JSON yang dipisahkan baris (NDJSON). Ia memproses baris objek dengan medan `type` untuk mengemas kini panel yang betul dan mengabaikan baris JSON yang lain:

Isi permintaan mengandungi `research`, `products`dan medan rentetan `assignment` . Walaupun bahagian belakang menetapkan jenis media respons kepada `text/event-stream`, ia tidak menggunakan pembingkaian Peristiwa Dihantar Pelayan (`data:` baris dan pemisah baris kosong).

Bahagian belakang Python mengeluarkan setiap mesej kemajuan dan tatasusunan penilaian akhir pada baris JSON tersendiri. Ketiga-tiga bahagian belakang belum disahkan berkelakuan sama.

| Jenis mesej | Maksud |
|-------------|---------|
| `message` | Kemas kini status (cth. "Memulakan tugas ejen penyelidik...") |
| `researcher` | Hasil penyelidikan sedia |
| `marketing` | Hasil carian produk sedia |
| `writer` | Penulis bermula atau selesai (mengandungi `{ start: true }` atau `{ complete: true }`) |
| `partial` | Satu token distrim daripada Penulis (mengandungi `{ text: "..." }`) |
| `editor` | Keputusan Editor sedia |
| `error` | Berlaku ralat |

![Penghalaan jenis mesej dalam pelayar](../../../images/part12-message-types.svg)

![Urutan penstriman — Komunikasi Pelayar ke Bahagian Belakang](../../../images/part12-streaming-sequence.svg)

---

## Prasyarat

- Selesaikan [Bahagian 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Platform Foundry Local yang disokong: Windows 11, versi 24H2 (binaan 26100) atau lebih baharu, atau macOS/Linux pada seni bina yang disokong. Lihat [rujukan SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) untuk butiran platform.
- Persekitaran masa jalan untuk bahagian belakang yang ingin anda jalankan: **Python 3.11–3.14**, **Node.js 22 atau lebih baharu**, atau **.SDK .NET 10**.
- Akses Internet dan ruang cakera yang mencukupi untuk kali pertama dijalankan. Setiap bahagian belakang menggunakan SDK untuk memuat turun `phi-3.5-mini` jika belum dicache; pemasangan CLI Foundry Local atau pramuat turun model tidak diperlukan.
- Pelayar web moden (Chrome, Edge, Firefox atau Safari)

---

## UI Dikongsi

Sebelum mengubah sebarang kod bahagian belakang, luangkan sedikit masa untuk meneroka bahagian hadapan yang akan digunakan oleh ketiga-tiga trek bahasa. Fail terletak di `zava-creative-writer-local/ui/`:

| Fail | Tujuan |
|------|---------|
| `index.html` | Reka letak halaman: borang input, lencana status ejen, kawasan output artikel, panel butiran boleh kuncup |
| `style.css` | Penggayaan minimum dengan keadaan warna lencana status (menunggu, berjalan, selesai, ralat) |
| `app.js` | Panggilan Fetch, `ReadableStream` pembaca baris dan logik kemas kini DOM |

> **Petua:** Buka `index.html` terus dalam pelayar anda untuk melihat pratonton reka letak. Belum ada apa-apa yang berfungsi kerana tiada bahagian belakang, tetapi anda boleh melihat strukturnya.

### Cara Pembaca Strim Berfungsi

Petikan berikut daripada `app.js` membaca isi respons bahagian demi bahagian dan memisahkannya mengikut sempadan baris baharu:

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

Setiap mesej yang dihuraikan dihantar kepada `handleMessage()`, yang mengemas kini elemen DOM yang berkaitan berdasarkan `msg.type`. Baca fungsi penuh dalam `app.js` untuk melihat cara ia mengendalikan penimbal yang tinggal selepas strim tamat.

---

## Latihan

### Latihan 1: Jalankan Bahagian Belakang Python dengan UI

Varian Python (FastAPI) sudah mempunyai titik akhir API penstriman. Satu-satunya perubahan ialah melekapkan folder `ui/` sebagai fail statik.

**1.1** Pergi ke direktori API Python dan pasang kebergantungan:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Mulakan pelayan:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Buka pelayar anda di `http://localhost:8000`. Anda sepatutnya melihat UI Zava Creative Writer dengan tiga medan teks dan butang "Jana Artikel".

**1.4** Klik **Jana Artikel** dengan nilai lalai. Perhatikan perubahan status ejen dan teks artikel dalam panel output. Jika editor meminta semakan, penulis dan editor akan berjalan semula.

Jika editor mengembalikan JSON tidak sah atau keputusan yang tidak dikenali, bahagian belakang akan menghantar ralat dan bukannya menganggap artikel itu diluluskan.

> **Penyelesaian masalah:** Jika halaman memaparkan respons JSON dan bukannya UI, pastikan anda menjalankan `main.py` yang dikemas kini dan melekapkan fail statik. Titik akhir `/api/article` masih berfungsi pada laluan asalnya; lekapan fail statik menyediakan UI pada semua laluan lain.

**Cara ia berfungsi:** Fail `main.py` yang dikemas kini menambahkan satu baris di bahagian bawah:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Ini menyediakan setiap fail daripada `zava-creative-writer-local/ui/` sebagai aset statik, dengan `index.html` sebagai dokumen lalai. Laluan `/api/article` POST didaftarkan sebelum lekapan statik, jadi ia mempunyai keutamaan.

---

### Latihan 2: Tambahkan Pelayan Web pada Varian JavaScript

Varian JavaScript pada masa ini ialah aplikasi CLI (`main.mjs`). Fail baharu, `server.mjs`, membalut modul ejen yang sama di sebalik pelayan HTTP dan menyediakan UI yang dikongsi.

**2.1** Pergi ke direktori JavaScript dan pasang kebergantungan:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Mulakan pelayan web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Anda sepatutnya melihat:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Buka `http://localhost:3000` dalam pelayar anda dan klik **Jana Artikel**. Bahagian belakang JavaScript menyediakan UI yang sama; bandingkan mesej statusnya dengan bahagian belakang Python.

**Teliti kod:** Buka `server.mjs` dan perhatikan corak utama:

- **Penyediaan fail statik** menggunakan `http`, `fs`serta modul terbina dalam Node.js `path` tanpa memerlukan rangka kerja luaran.
- **Perlindungan laluan traversal** menormalkan laluan yang diminta dan mengesahkan bahawa laluan itu kekal dalam direktori `ui/` .
- **Penstriman NDJSON** menggunakan pembantu `sendLine()` yang mensiri setiap objek, membuang baris baharu dalaman dan menambahkan baris baharu di hujung.
- **Pengaturan ejen** menggunakan semula modul `researcher.mjs`, `product.mjs`, `writer.mjs`dan `editor.mjs` tanpa perubahan.

<details>
<summary>Petikan utama daripada server.mjs</summary>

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

### Latihan 3: Tambahkan API Minimum pada Varian C# #

Varian C# pada masa ini ialah aplikasi konsol. Projek baharu, `csharp-web`, menggunakan API minimum ASP.NET Core untuk mendedahkan saluran paip yang sama sebagai perkhidmatan web.

**3.1** Pergi ke projek web C# # dan pulihkan pakej:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Jalankan pelayan web:

```bash
dotnet run
```

```powershell
dotnet run
```

Anda sepatutnya melihat:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Buka `http://localhost:5000` dalam pelayar anda dan klik **Jana Artikel**.

**Teliti kod:** Buka `Program.cs` dalam direktori `csharp-web` dan perhatikan:

- Fail projek menggunakan `Microsoft.NET.Sdk.Web` dan bukannya `Microsoft.NET.Sdk`, yang menambahkan sokongan ASP.NET Core.
- Fail statik disediakan melalui `UseDefaultFiles` dan `UseStaticFiles` diarahkan ke direktori `ui/` yang dikongsi.
- Titik akhir `/api/article` menulis baris NDJSON terus kepada `HttpContext.Response` dan mengosongkan penimbal selepas setiap baris untuk penstriman masa nyata.
- Semua logik ejen (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) sama seperti versi konsol.

<details>
<summary>Petikan utama daripada csharp-web/Program.cs</summary>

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

### Latihan 4: Teroka Lencana Status Ejen

Kini setelah anda meneroka UI, lihat cara bahagian hadapan mengemas kini lencana status. Kemajuan sebenar bergantung pada bahagian belakang, model dan strim yang selesai dengan jayanya.

**4.1** Buka `zava-creative-writer-local/ui/app.js` dalam editor anda.

**4.2** Cari fungsi `handleMessage()` . Perhatikan cara fungsi itu memetakan jenis mesej kepada kemas kini DOM:

| Jenis mesej | Tindakan UI |
|-------------|-----------|
| `message` yang mengandungi "researcher" | Menetapkan lencana Researcher kepada "Berjalan" |
| `researcher` | Menetapkan lencana Researcher kepada "Selesai" dan mengisi panel Hasil Penyelidikan |
| `marketing` | Menetapkan lencana Product Search kepada "Selesai" dan mengisi panel Padanan Produk |
| `writer` dengan `data.start` | Menetapkan lencana Writer kepada "Berjalan" dan mengosongkan output artikel |
| `partial` | Menambahkan teks token pada output artikel |
| `writer` dengan `data.complete` | Menetapkan lencana Writer kepada "Selesai" |
| `editor` | Menetapkan lencana Editor kepada "Selesai" dan mengisi panel Maklum Balas Editor |

**4.3** Buka panel "Hasil Penyelidikan", "Padanan Produk" dan "Maklum Balas Editor" yang boleh dikuncup di bawah artikel untuk memeriksa JSON mentah yang dihasilkan oleh setiap ejen.

---

### Latihan 5: Sesuaikan UI (Lanjutan)

Cuba satu atau lebih penambahbaikan ini:

**5.1 Tambahkan kiraan perkataan.** Selepas Penulis selesai, paparkan kiraan perkataan artikel di bawah panel output. Anda boleh mengiranya dalam `handleMessage` apabila `type === "writer"` dan `data.complete` bernilai benar:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Tambahkan penunjuk percubaan semula.** Apabila Editor meminta semakan, saluran paip berjalan semula. Paparkan sepanduk "Semakan 1" atau "Semakan 2" dalam panel status. Dengar jenis `message` yang mengandungi "Revision" dan kemas kini elemen DOM baharu.

**5.3 Mod gelap.** Tambahkan butang togol dan kelas `.dark` pada `<body>`. Gantikan warna latar belakang, teks dan panel dalam `style.css` dengan pemilih `body.dark` .

---

## Ringkasan

| Perkara yang anda lakukan | Cara |
|-------------|-----|
| Menyediakan UI daripada bahagian belakang Python | Melekapkan folder `ui/` dengan `StaticFiles` dalam FastAPI |
| Menambahkan pelayan HTTP pada varian JavaScript | Mencipta `server.mjs` menggunakan `http` terbina dalam Node.js |
| Menambah API web pada C# varian | Mencipta satu `csharp-web` projek dengan API minimal ASP.NET Core |
| Menggunakan NDJSON penstriman dalam pelayar | Menggunakan `fetch()` dengan `ReadableStream` dan penghuraian JSON baris demi baris |
| Mengemas kini UI dalam masa nyata | Memetakan jenis mesej kepada kemas kini DOM (lencana, teks, panel boleh kuncup) |

---

## Inti Pati

1. Satu **bahagian hadapan statik yang dikongsi** boleh berfungsi dengan mana-mana bahagian belakang yang menggunakan protokol penstriman yang sama, sekali gus mengukuhkan nilai corak API yang serasi dengan OpenAI.
2. **JSON yang dipisahkan dengan baris baharu (NDJSON)** ialah format penstriman ringkas yang berfungsi secara natif dengan `ReadableStream` API pelayar.
3. Varian **Python** memerlukan perubahan paling sedikit kerana ia sudah mempunyai titik akhir FastAPI; varian JavaScript dan C# varian memerlukan pembalut HTTP yang nipis.
4. Mengekalkan UI sebagai **HTML biasa/CSS/JS** mengelakkan alat binaan, kebergantungan rangka kerja dan kerumitan tambahan untuk peserta bengkel.
5. Modul ejen yang sama (Penyelidik, Pengurus Produk, Penulis, Editor) digunakan semula tanpa pengubahsuaian; hanya lapisan pengangkutan yang berubah.

---

## Bacaan Lanjut

| Sumber | Pautan |
|----------|------|
| MDN: Menggunakan Readable Streams | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Fail Statik FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Fail Statik ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Spesifikasi NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Teruskan ke [Bahagian 13: Bengkel Selesai](part13-workshop-complete.md) untuk mendapatkan ringkasan tentang segala-galanya yang telah anda bina sepanjang bengkel ini.

---

[← Bahagian 11: Pemanggilan Alat](part11-tool-calling.md) | [Bahagian 13: Bengkel Selesai →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->