![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 6: Alur Kerja Multi-Agen

> **Tujuan:** Menghubungkan agen-agen khusus ke dalam alur kerja lokal yang berurutan dan memahami bagaimana informasi diteruskan di antara mereka.

## Mengapa Multi-Agen?

Di Bagian 5, Anda memberi satu agen sebuah peran. Alur kerja multi-agen membagi tugas yang lebih besar menjadi beberapa peran yang lebih kecil: misalnya, satu agen mengusulkan catatan, agen lain menulis draf, dan agen ketiga meninjaunya.

Pemisahan ini memudahkan pemeriksaan setiap langkah, tetapi tidak otomatis membuat hasilnya akurat. Setiap agen dapat mengulangi atau menimbulkan kesalahan, jadi verifikasi klaim penting dengan sumber tepercaya.

![Alur Kerja Multi-Agen](../../../translated_images/id/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Pola | Deskripsi |
|---------|-------------|
| Berurutan | Keluaran dari satu langkah menjadi masukan bagi langkah berikutnya. |
| Siklus umpan balik | Umpan balik dari evaluator memicu revisi, dengan tunduk pada aturan penghentian. |
| Model bersama | Agen menggunakan model atau endpoint lokal yang sama, tetapi instruksinya berbeda. Ini tidak otomatis membagikan riwayat percakapan mereka. |
| Serah terima terstruktur | Struktur yang telah divalidasi, seperti objek JSON, dapat mempermudah pemrosesan keluaran. |

---

## Latihan

### Latihan 1 - Jalankan Pipeline Multi-Agen

Contoh-contoh ini menggunakan urutan Peneliti → Penulis → Editor. Pilih bahasa dan jalankan contoh lengkap dari direktori root repositori. Pengunduhan model dan penyedia eksekusi untuk penggunaan pertama mungkin memerlukan waktu.

<details>
<summary><strong>🐍 Python</strong></summary>

Dengan Python 3.11–3.14, siapkan lingkungan lokakarya:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Di macOS atau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Baca [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). File ini membuat tiga agen Agent Framework `Agent` menggunakan satu `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Baca [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). File ini menggunakan tiga instans dari `ChatAgent`buatan tangan pada contoh tersebut, bukan Microsoft Agent Framework. Instans-instans tersebut berbagi klien OpenAI yang diarahkan ke layanan lokal; pembungkus multi-agen ini tidak menyimpan riwayat percakapan.

Gunakan Node.js 22 atau yang lebih baru, sebagaimana ditentukan oleh `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Baca [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). File ini menggunakan `AsAIAgent()` untuk membuat tiga agen Agent Framework dari satu klien obrolan OpenAI lokal. Proyek ini menargetkan .NET 10.

</details>

**Hasil yang diharapkan:** Program mencetak catatan riset, draf, dan putusan editorial. Contoh Python menggunakan `phi-4-mini`; sedangkan contoh JavaScript dan C# menggunakan `phi-3.5-mini`. Keluaran dan ketersediaan model dapat bervariasi. Jika perlu, pilih alias obrolan lain yang tersedia.

### Latihan 2 - Telusuri Serah Terima

Temukan tiga pemanggilan ini dalam contoh Anda dan telusuri datanya:

1. Agen **Peneliti** menerima topik dan menghasilkan catatan.
2. Agen **Penulis** menerima catatan tersebut dan menyusun draf artikel.
3. Agen **Editor** menerima catatan dan draf, lalu menghasilkan putusan.

Dalam Python dan JavaScript, serah terima menggunakan `.text`dari hasil sebelumnya; C# menyisipkan objek respons yang dikembalikan ke dalam prompt berikutnya. Kode secara eksplisit memanggil setiap agen secara berurutan. Meskipun Python dan C# menggunakan agen Agent Framework **agen**, tak satu pun dari ketiga contoh ini membangun alur kerja Agent Framework: urutannya ditulis secara manual dalam kode aplikasi.

**Hasil yang diharapkan:** Anda dapat mengidentifikasi dengan tepat teks yang diterima setiap agen. Dalam contoh-contoh ini, Peneliti tidak memiliki alat pencarian web: “risetnya” dihasilkan dari pengetahuan model yang sudah ada, bukan dari bukti yang diverifikasi. Editor dapat membandingkan draf dengan catatan, tetapi tidak dapat memastikan secara independen bahwa catatan tersebut benar.

> **Tips:** Putusan berupa `ACCEPT` atau `REVISE` di sini hanyalah teks yang dihasilkan. Contoh-contoh tersebut mencetaknya; tidak menguraikannya, mencoba ulang, atau menerapkan aturan publikasi.

### Latihan 3 - Tambahkan Agen Keempat

Kembangkan salinan contoh pilihan Anda dengan menambahkan penulis judul setelah pemanggilan editor. Beri instruksi untuk mengusulkan tiga judul yang berbeda dan berikan draf kepadanya. Gunakan pola konstruksi yang sama dengan agen-agen yang sudah ada: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, atau C# `chatClient.AsAIAgent(...)`.

Sisipkan contoh yang sesuai setelah putusan editor dicetak, tetapi sebelum pembersihan. Cuplikan ini menggunakan variabel yang sudah dibuat oleh contoh-contoh tersebut; bukan program mandiri.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Tempatkan cuplikan di dalam blok `try` yang sudah ada agar klien tetap terbuka.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Hasil yang diharapkan:** Langkah baru ini mencetak saran judul berdasarkan draf. Dalam urutan yang sudah ada, langkah ini berjalan terlepas dari putusan editor. Jika Anda ingin langkah ini hanya berjalan setelah persetujuan, terapkan dan validasi keputusan tersebut secara eksplisit, alih-alih menganggap putusan berupa teks dapat diandalkan.

Anda juga dapat menambahkan “pemeriksa fakta” yang membandingkan klaim dengan catatan yang diberikan. Sebut saja **pemeriksa konsistensi** kecuali jika ia memiliki akses ke sumber independen yang tepercaya.

### Latihan 4 - Rancang Alur Kerja

Pilih suatu domain dan uraikan masukan serta keluaran setiap peran sebelum menulis kode:

| Domain | Contoh urutan |
|--------|------------------|
| Tinjauan kode | Penganalisis → Peninjau → Perangkum |
| Dukungan pelanggan | Pengklasifikasi → Penanggap → Pemeriksa kualitas |
| Pendidikan | Pembuat kuis → Penjawab → Penilai |
| Analisis data | Penerjemah → Analis → Pelapor |

1. Tentukan tiga peran dan instruksinya.
2. Tentukan informasi yang diteruskan ke setiap langkah dan tindakan yang dilakukan jika respons tidak tersedia.
3. Implementasikan versi berurutan menggunakan contoh untuk bahasa Anda.
4. Opsional, tambahkan siklus revisi dengan jumlah percobaan maksimum dan hasil yang jelas ketika batasnya tercapai.

**Hasil yang diharapkan:** Anda dapat menjelaskan urutan pemanggilan, konteks yang diterima setiap peran, dan kapan alur kerja berhenti. Menambahkan siklus umpan balik merupakan pengembangan, bukan fitur yang sudah ada dalam contoh.

---

## Pola Orkestrasi

### Pipeline Berurutan

![Pipeline Berurutan](../../../translated_images/id/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Dalam pipeline berurutan, setiap tahap berjalan setelah tahap sebelumnya. Proses ini mudah di-debug karena Anda dapat memeriksa setiap serah terima.

### Siklus Umpan Balik

![Siklus Umpan Balik](../../../translated_images/id/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Peninjau dapat meminta percobaan lagi. Terapkan keputusan eksplisit, batas percobaan, dan penanganan kesalahan; putusan model saja bukan mekanisme kendali yang dapat diandalkan.

### Konteks Bersama

![Konteks Bersama](../../../translated_images/id/part6-shared-context.63704188ab4995e4.webp)

Klien atau model bersama menghemat penyiapan, tetapi itu sendiri tidak membagikan riwayat percakapan. Contoh-contoh tersebut secara eksplisit meneruskan catatan dan draf dalam prompt. Untuk pipeline yang lebih besar, [orkestrasi berurutan Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) menyediakan pembangun alur kerja; serah terima percakapannya berbeda dari prompt yang ditulis secara manual ini, jadi bacalah panduannya alih-alih menganggap perilakunya sama.

---

## Kesimpulan Utama

| Konsep | Hal yang Dipelajari |
|---------|-----------------|
| Spesialisasi | Instruksi memberi setiap agen peran yang berbeda. |
| Serah terima | Kode aplikasi meneruskan keluaran yang dipilih ke langkah-langkah berikutnya. |
| Orkestrasi | Contoh-contoh tersebut memanggil agen secara berurutan; tidak menggunakan pembangun alur kerja kerangka kerja. |
| Verifikasi | Riset yang dihasilkan dan putusan editorial memerlukan pemeriksaan independen. |
| Umpan balik | Percobaan ulang dan kondisi penghentian harus diterapkan secara eksplisit. |

## Sumber

- [Integrasi Foundry Local untuk Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Integrasi OpenAI untuk Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orkestrasi berurutan](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Langkah Berikutnya

Lanjutkan ke [Bagian 7: Penulis Kreatif Zava](part7-zava-creative-writer.md) untuk mempelajari aplikasi multi-agen yang lebih besar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->