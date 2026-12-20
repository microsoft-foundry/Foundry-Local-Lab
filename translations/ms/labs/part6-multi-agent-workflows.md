![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 6: Aliran Kerja Berbilang Ejen

> **Matlamat:** Hubungkan ejen khusus ke dalam aliran kerja setempat yang berjujukan dan fahami cara maklumat dihantar antara ejen.

## Mengapa Berbilang Ejen?

Dalam Bahagian 5, anda memberikan satu ejen sebuah peranan. Aliran kerja berbilang ejen membahagikan tugas yang lebih besar kepada peranan yang lebih kecil: contohnya, satu ejen mencadangkan nota, ejen lain menulis draf, dan ejen ketiga menyemaknya.

Pemisahan ini menjadikan setiap langkah lebih mudah diperiksa, tetapi hasilnya tidak secara automatik menjadi tepat. Setiap ejen boleh mengulangi atau memperkenalkan ralat, jadi sahkan dakwaan penting dengan sumber yang boleh dipercayai.

![Aliran Kerja Berbilang Ejen](../../../translated_images/ms/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Corak | Penerangan |
|---------|-------------|
| Berjujukan | Output satu langkah menjadi input kepada langkah seterusnya. |
| Gelung maklum balas | Maklum balas penilai mencetuskan semakan, tertakluk pada peraturan untuk berhenti. |
| Model dikongsi | Ejen menggunakan model atau titik akhir setempat yang sama tetapi arahan yang berbeza. Ini tidak secara automatik berkongsi sejarah perbualan mereka. |
| Serahan berstruktur | Struktur yang disahkan, seperti objek JSON, boleh menjadikan output lebih mudah diproses. |

---

## Latihan

### Latihan 1 - Jalankan Aliran Kerja Berbilang Ejen

Sampel menggunakan urutan Penyelidik → Penulis → Editor. Pilih bahasa dan jalankan sampel lengkap dari direktori akar repositori. Muat turun model dan penyedia pelaksanaan buat kali pertama mungkin mengambil masa.

<details>
<summary><strong>🐍 Python</strong></summary>

Dengan Python 3.11–3.14, sediakan persekitaran bengkel:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Pada macOS atau Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Baca [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Ia mencipta tiga objek Agent Framework `Agent` menggunakan satu `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Baca [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Ia menggunakan tiga contoh `ChatAgent`yang ditulis sendiri, bukan Microsoft Agent Framework. Contoh-contoh ini berkongsi klien OpenAI yang disasarkan kepada perkhidmatan setempat; pembungkus berbilang ejen ini tidak mengekalkan sejarah perbualan.

Gunakan Node.js 22 atau yang lebih baharu, seperti yang dinyatakan dalam `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Baca [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Ia menggunakan `AsAIAgent()` untuk mencipta tiga ejen Agent Framework daripada satu klien sembang OpenAI setempat. Projek ini menyasarkan .NET 10.

</details>

**Hasil yang dijangka:** Program ini mencetak nota penyelidikan, draf dan keputusan editorial. Sampel Python menggunakan `phi-4-mini`; sampel JavaScript dan C# menggunakan `phi-3.5-mini`. Output dan ketersediaan model berbeza-beza. Pilih alias sembang lain yang tersedia jika perlu.

### Latihan 2 - Jejaki Serahan

Cari tiga panggilan ini dalam sampel anda dan jejaki datanya:

1. Ejen **Penyelidik** menerima topik dan menghasilkan nota.
2. Ejen **Penulis** menerima nota tersebut dan menghasilkan draf artikel.
3. Ejen **Editor** menerima nota dan draf, lalu menghasilkan keputusan.

Dalam Python dan JavaScript, serahan menggunakan `.text`hasil sebelumnya; C# menyisipkan objek respons yang dipulangkan ke dalam gesaan seterusnya. Kod tersebut memanggil setiap ejen secara jelas mengikut turutan. Walaupun Python dan C# menggunakan ejen **Agent Framework**, tiada satu pun daripada tiga contoh ini membina aliran kerja Agent Framework: penjujukannya ditulis sendiri dalam kod aplikasi.

**Hasil yang dijangka:** Anda boleh mengenal pasti dengan tepat teks yang diterima oleh setiap ejen. Penyelidik tidak mempunyai alat carian web dalam sampel ini: “penyelidikannya” dijana daripada pengetahuan sedia ada model, bukan bukti yang disahkan. Editor boleh membandingkan draf dengan nota, tetapi tidak boleh menentukan secara bebas sama ada nota itu benar.

> **Petua:** Keputusan `ACCEPT` atau `REVISE` hanyalah teks yang dijana dalam contoh ini. Sampel mencetaknya; ia tidak menghuraikannya, mencuba semula atau menguatkuasakan peraturan penerbitan.

### Latihan 3 - Tambah Ejen Keempat

Kembangkan salinan sampel pilihan anda dengan menambah penulis tajuk utama selepas panggilan editor. Arahkannya supaya mencadangkan tiga tajuk utama yang berbeza dan berikan draf kepadanya. Gunakan corak pembinaan yang sama seperti ejen sedia ada: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, atau C# `chatClient.AsAIAgent(...)`.

Sisipkan contoh yang sepadan selepas keputusan editor dicetak, tetapi sebelum pembersihan. Petikan kod ini menggunakan pemboleh ubah yang telah dicipta oleh sampel; ia bukan program kendiri.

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

Letakkan petikan kod ini di dalam blok `try` sedia ada supaya klien masih terbuka.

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

**Hasil yang dijangka:** Langkah baharu itu mencetak cadangan tajuk utama berdasarkan draf. Dalam urutan sedia ada, langkah ini berjalan tanpa mengira keputusan editor. Jika anda mahu langkah ini berjalan hanya selepas penerimaan, laksanakan dan sahkan keputusan itu secara jelas dan bukannya menganggap keputusan teks boleh dipercayai.

Sebagai alternatif, anda boleh menambah “penyemak fakta” yang membandingkan dakwaan dengan nota yang diberikan. Huraikannya sebagai **penyemak ketekalan** melainkan jika ia mempunyai akses kepada sumber bebas yang boleh dipercayai.

### Latihan 4 - Reka Aliran Kerja

Pilih domain dan huraikan input serta output setiap peranan sebelum menulis kod:

| Domain | Contoh urutan |
|--------|------------------|
| Semakan kod | Penganalisis → Penyemak → Perumus |
| Sokongan pelanggan | Pengelas → Pemberi respons → Pemeriksa kualiti |
| Pendidikan | Pembuat kuiz → Penjawab → Penggred |
| Analisis data | Pentafsir → Penganalisis → Pelapor |

1. Takrifkan tiga peranan dan arahannya.
2. Tentukan maklumat yang dihantar kepada setiap langkah dan tindakan jika respons tiada.
3. Laksanakan versi berjujukan menggunakan sampel untuk bahasa anda.
4. Sebagai pilihan, tambahkan gelung semakan dengan bilangan percubaan maksimum dan hasil yang jelas apabila had dicapai.

**Hasil yang dijangka:** Anda boleh menerangkan turutan panggilan, konteks yang diterima setiap peranan dan bila aliran kerja berhenti. Menambah gelung maklum balas ialah pengembangan, bukannya ciri yang sudah tersedia dalam sampel.

---

## Corak Orkestrasi

### Saluran Paip Berjujukan

![Saluran Paip Berjujukan](../../../translated_images/ms/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Dalam saluran paip berjujukan, setiap peringkat berjalan selepas peringkat sebelumnya. Proses ini mudah dinyahpepijat kerana anda boleh memeriksa setiap serahan.

### Gelung Maklum Balas

![Gelung Maklum Balas](../../../translated_images/ms/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Penyemak boleh meminta percubaan semula. Laksanakan keputusan yang jelas, had percubaan dan pengendalian ralat; keputusan model semata-mata bukan mekanisme kawalan yang boleh diharap.

### Konteks Dikongsi

![Konteks Dikongsi](../../../translated_images/ms/part6-shared-context.63704188ab4995e4.webp)

Klien atau model yang dikongsi menjimatkan persediaan, tetapi dengan sendirinya tidak berkongsi sejarah perbualan. Sampel menghantar nota dan draf secara jelas dalam gesaan. Untuk saluran paip yang lebih besar, [orkestrasi berjujukan Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) menyediakan pembina aliran kerja; serahan perbualannya berbeza daripada gesaan yang ditulis sendiri ini, jadi rujuk panduan dan bukannya mengandaikan tingkah lakunya sama.

---

## Perkara Utama

| Konsep | Perkara yang Dipelajari |
|---------|-----------------|
| Pengkhususan | Arahan memberikan peranan yang berbeza kepada setiap ejen. |
| Serahan | Kod aplikasi menghantar output terpilih kepada langkah seterusnya. |
| Orkestrasi | Sampel memanggil ejen secara berjujukan; sampel tidak menggunakan pembina aliran kerja rangka kerja. |
| Pengesahan | Penyelidikan yang dijana dan keputusan editorial memerlukan semakan bebas. |
| Maklum balas | Percubaan semula dan syarat berhenti mesti dilaksanakan secara jelas. |

## Sumber

- [Penyepaduan Foundry Local untuk Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Penyepaduan OpenAI untuk Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Orkestrasi berjujukan](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Langkah Seterusnya

Teruskan ke [Bahagian 7: Penulis Kreatif Zava](part7-zava-creative-writer.md) untuk meneroka aplikasi berbilang ejen yang lebih besar.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->