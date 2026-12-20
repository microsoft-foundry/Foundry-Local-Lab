![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bahagian 9: Transkripsi Pertuturan dengan Whisper dan Foundry Local

> **Matlamat:** Gunakan model Whisper setempat untuk menukar rakaman audio kepada teks, kemudian bandingkan transkrip dengan perkara yang dituturkan.

## Gambaran Keseluruhan

Dalam makmal terdahulu, anda menghantar teks kepada model sembang. Di sini, anda akan menggunakan model pertuturan ke teks: model ini menerima rakaman dan mengembalikan perkataan yang dikenal pastinya.

Contoh Python, JavaScript dan C# dimuatkan `whisper-medium` melalui Foundry Local dan mentranskripsikan fail pada peranti anda. Kali pertama dijalankan, sambungan internet mungkin diperlukan untuk memuat turun kebergantungan SDK dan model.

---

## Objektif Pembelajaran

Pada akhir makmal ini, anda boleh:

- Menjelaskan perbezaan antara penjanaan sembang dengan pertuturan ke teks.
- Menyediakan model audio dan menjalankan contoh transkripsi dalam bahasa pilihan anda.
- Membandingkan transkrip dengan sumbernya dan mengenal pasti kesilapan pengecaman.
- Menerangkan pendekatan audio panjang berbeza yang digunakan oleh contoh-contoh ini.

---

## Prasyarat

Lengkapkan [Bahagian 2: Penerokaan Mendalam SDK Foundry Local](part2-foundry-local-sdk.md) dan [Bahagian 3: SDK dan API](part3-sdk-and-apis.md). Pilih satu trek bahasa dan pastikan peranti anda mempunyai ruang cakera yang mencukupi untuk model tersebut.

| Trek | Persekitaran Jalanan | Contoh |
|-------|---------|--------|
| Python | Python 3.11–3.14 untuk keperluan bengkel | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 atau lebih baharu | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Nota:** Ketersediaan model, saiz muat turun dan perkakasan yang serasi mungkin berbeza-beza. Contoh-contoh ini meminta `whisper-medium` alias; SDK memilih varian yang tersedia. Contoh C# juga mengesan dan, jika perlu, mendaftarkan penyedia pelaksanaan.

---

## Cara Transkripsi Berfungsi

Bayangkan model ini sebagai pendengar yang mencatat nota. Rakaman dimasukkan ke dalam model pertuturan, yang menghasilkan transkrip teks. Tidak seperti contoh sembang, tugas ini tidak bermula dengan mesej pengguna untuk model perbualan.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Contoh-contoh ini mencipta item audio daripada laluan fail dan menghantarnya kepada `AudioSession`menggunakan segmen pertuturan yang distrim secara dalaman, kemudian mencetak transkrip yang lengkap bagi setiap fail atau cebisan.# menggunakan segmen pertuturan yang distrim secara dalaman, kemudian mencetak transkrip yang lengkap bagi setiap fail atau cebisan.

| Langkah | Contoh Python | Contoh JavaScript | C# contoh |
|------|---------------|-------------------|-----------|
| Pilih model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Sediakannya | `model.download()` dan `model.load()` | `model.download()` dan `model.load()` | `model.DownloadAsync()` dan `model.LoadAsync()` |
| Transkripsikan | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Baca teks | `transcription_text(response)` mengekstrak teks daripada item respons | Cari item `speechResult` dan baca `result.text` | Contoh ini menggabungkan `SpeechSegmentItem.Text` nilai |

> **Nota:** [Panduan audio Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) menunjukkan sesi audio asli dan item audio. Contoh Python juga mengendalikan teks di dalam `MessageItem` respons.

---

## Latihan 1 - Sediakan Audio

Anda boleh menggunakan rakaman WAV ringkas milik anda atau menjana enam rakaman Zava bengkel ini. Penjana menggunakan `pyttsx3` dan suara sintesis pertuturan sistem yang dipasang; persediaan Windows yang didokumenkan menggunakannya menggunakan SAPI5. Ciri suara dan audio yang dijana bergantung pada mesin.

Dari punca repositori, cipta persekitaran Python dan jana fail. Jika anda sudah mempunyai fail WAV yang sesuai, anda boleh melangkau langkah ini.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Penyelesaian Masalah:** Enjin pertuturan sistem dan suara yang berfungsi diperlukan. Jika penjanaan gagal, gunakan fail WAV PCM ringkas milik anda. Fail sampel sedia ada yang tidak kosong akan dilangkau oleh penjana.

Fail ditulis ke `samples/audio/`:

| Fail | Senario |
|------|----------|
| `zava-customer-inquiry.wav` | Soalan tentang gerudi tanpa wayar |
| `zava-product-review.wav` | Ulasan tentang cat dalaman |
| `zava-support-call.wav` | Permintaan sokongan tentang peti perkakas |
| `zava-project-planning.wav` | Merancang projek dek |
| `zava-workshop-setup.wav` | Menerangkan bengkel |
| `zava-full-project-walkthrough.wav` | Panduan ubah suai yang lebih panjang |

Kata-kata yang dijangka terdapat dalam `samples/audio/generate_samples.py`. Simpan kata-kata itu supaya anda boleh menyemak perkara yang didengar oleh model.

### Fahami fail WAV anda

Fail WAV ialah bekas untuk audio. **PCM** ialah salah satu cara menyimpan bunyi tidak termampat di dalamnya. **Kadar sampel** ialah bilangan ukuran bunyi sesaat: 16 kHz bermaksud 16,000 ukuran setiap saat. **Mono** bermaksud satu saluran audio.

Untuk rakaman permulaan, cuba fail WAV PCM 16-bit, mono, 16 kHz yang dituturkan dengan jelas dan berdurasi pendek. Ini ialah input ujian yang praktikal, bukannya jaminan keserasian atau ketepatan. Contoh-contoh ini tidak mensampel semula input anda secara eksplisit. Python membaca fail WAV PCM menggunakan modul standard `wave` JavaScript dan C# membaca ketulan RIFF WAV untuk mencari format dan data audionya, termasuk apabila terdapat ketulan tambahan.

Anda boleh memeriksa sifat fail WAV PCM menggunakan modul standard Python `wave` . Dari punca repositori, gantikan laluan contoh dengan fail anda jika perlu:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Arahan yang sama berfungsi dalam PowerShell; kekalkan garis miring ke hadapan di dalam rentetan Python. Sampel 16-bit mempunyai lebar dua bait. Semakan ini melaporkan sifat asas; ia tidak menjamin model akan menerima atau mentranskripsikan audio dengan tepat. Jika `wave` tidak dapat membuka rakaman anda, eksport fail WAV PCM yang serasi dan cuba lagi.

---

## Latihan 2 - Jalankan Contoh

Setiap contoh menerima satu laluan fail. Jika tiada laluan diberikan, contoh akan mencari semua fail `zava-*.wav` di dalam `samples/audio/`. Mulakan dengan rakaman pendek supaya anda boleh menyemak hasilnya sebelum mencuba rakaman yang lebih panjang.

### Python

Pasang keperluan dalam persekitaran Python pilihan anda, kemudian jalankan contoh dari punca repositori:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

Dalam PowerShell, laluan yang sepadan menggunakan garis miring songsang:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program ini memuat turun model jika model belum dicache, memuatkannya, mencetak teks yang dikenal pasti dan menutup sesi audionya. Untuk fail yang melebihi 30 saat, program ini mencipta cebisan WAV PCM sementara dan menggabungkan transkripnya. Direktori sementara dibersihkan apabila konteks cebisan ditamatkan, dan model dinyahmuat serta pengurus ditutup dalam blok `finally` .

### JavaScript

Pasang kebergantungan dari direktori JavaScript, kemudian jalankan contoh dari punca repositori:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Untuk PowerShell, gunakan arahan yang sama dengan `javascript\foundry-local-whisper.mjs` dan `samples\audio\zava-customer-inquiry.wav` dalam arahan terakhir.

Contoh ini mencipta `AudioSession`, menetapkan bahasa permintaan kepada `"en"`, dan mencetak teks item `speechResult` . Contoh ini melupuskan sesi dan pengurus serta menyahmuat model dalam `finally`; contoh ini tidak memulakan perkhidmatan web.

### C#

Jalankan projek sedia ada dari punca repositori. `whisper` memilih latihan ini dalam penghala arahan projek:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Laluan PowerShell yang sepadan ialah:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Contoh ini mencipta `AudioSession`asli, menetapkan bahasa kepada `"en"` melalui `RequestOptions`, dan mendayakan penstriman. Contoh ini mengumpulkan teks `SpeechSegmentItem` sebelum mencetak transkrip. Sesi dilupuskan dan model dinyahmuat selepas pemprosesan berjaya.

> **Penyelesaian Masalah:** Jika model tiada dalam katalog atau tidak dapat dimuatkan, semak peranti, persekitaran masa jalan, ruang cakera dan pemasangan Foundry Local anda. Muat turun model pertama mungkin mengambil masa beberapa minit.

---

## Latihan 3 - Jejaki Kod

Sekarang ikuti perjalanan rakaman daripada pemilihan model hingga menjadi transkrip. Petikan di bawah ialah petikan daripada contoh sedia ada, bukannya program kendiri; jalankan fail dalam Latihan 2 untuk menyertakan persediaan dan pembersihannya.

### Mulakan dengan model

Dalam Python, alias ialah nama mesra yang digunakan untuk mencari model dalam katalog:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Contoh lengkap menyemak sama ada model tiada, memuat turunnya jika perlu dan memuatkannya. Persediaan itu menjadikan model tersedia untuk sesi audio.

### Tambah permintaan

Contoh Python mewakili rakaman atau cebisan sebagai item audio. Petikan ini menggunakan item `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` yang mengenal pasti fail untuk ditranskripsikan. Contoh lengkap mencipta dan menutup permintaan dalam pengurus konteks, seperti yang ditunjukkan seterusnya.

### Proses permintaan

Sesi mengurus operasi transkripsi. Pengurus konteks `audio_chunks()` menghasilkan laluan asal untuk fail pendek atau laluan cebisan sementara untuk fail yang lebih panjang; pengurus konteks permintaan dan respons melepaskan sumbernya selepas digunakan:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Pilihan sesi meminta transkripsi bahasa Inggeris. Pembantu membaca bingkai WAV menggunakan `wave` dan membersihkan direktori sementaranya apabila konteks ditamatkan, termasuk jika berlaku pengecualian. Pembantu `transcription_text()` dalam contoh menggabungkan teks daripada `SpeechResultItem` dan `TextItem` respons, serta `TextItem` bahagian di dalam `MessageItem`. Ralat akan dibangkitkan jika tiada item teks transkripsi dikembalikan.

### Bandingkan sesi JavaScript

Contoh JavaScript juga menggunakan sesi asli. Petikan ini mengandaikan bahawa `AudioSession`, `Request`, dan `Item` telah diimport dan model sudah dimuatkan:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

menunjuk kepada fail WAV pendek asal atau salah satu cebisan sementara untuk rakaman yang lebih panjang. Contoh lengkap mencipta satu sesi dan menggunakannya semula bagi setiap fail atau cebisan. `audioPath` menunjuk kepada fail WAV pendek asal atau salah satu cebisan sementara untuk rakaman yang lebih panjang. Contoh lengkap mencipta satu sesi dan menggunakannya semula bagi setiap fail atau cebisan.

### Bandingkan sesi C# sesi

Contoh C# juga menggunakan sesi asli, tetapi meminta hasil penstriman. Pembantunya mengumpulkan setiap segmen menjadi transkrip dan bukannya mencetak segmen sebaik sahaja diterima. Petikan ini mengandaikan sesi sudah dicipta dan penstriman sudah didayakan:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Pembantu lengkap mengembalikan `transcript.ToString()`. Melupuskan item respons, respons akhir dan sesi akan melepaskan sumbernya.

---

## Latihan 4 - Bandingkan Rakaman Pendek dan Panjang

Mula-mula bandingkan transkrip pendek dengan teks dalam penjana. Berikan perhatian khusus kepada nama produk, nombor dan istilah teknikal. Output model mungkin berbeza-beza, jadi transkrip yang munasabah tidak semestinya betul.

Dalam ujian Windows x64 dengan JavaScript SDK 2.5.0, rakaman pendek menghasilkan teks tetapi nama produk tersalah dikenal pasti; tempoh audio tidak dikembalikan. Masa berlalu yang dicetak oleh contoh ialah masa pemprosesan, bukannya tempoh rakaman.

Kemudian cuba rakaman yang lebih panjang dan perhatikan perbezaan antara pelaksanaan:

| Trek | Pendekatan audio panjang dalam repositori |
|-------|---------------------------------------|
| Python | Menggunakan `wave` untuk membaca bingkai WAV PCM, menulis cebisan sementara bagi fail yang melebihi 30 saat dan menggabungkan transkripnya. |
| JavaScript | Mencari ketulan format dan data dalam WAV PCM, menulis cebisan sementara bagi fail yang melebihi 30 saat dan menggabungkan transkripnya. |
| C# | Mencari ketulan format dan data dalam WAV PCM serta menggunakan cebisan sementara berdurasi 30 saat sebelum menggabungkan hasilnya. |

> **Penting:** Pembahagian kepada cebisan tidak menjamin transkrip yang lengkap. Dalam ujian Windows x64, contoh Python dan JavaScript `whisper-medium` sampai ke penghujung rakaman panjang tetapi meninggalkan banyak bahagian di tengah-tengahnya. Perbandingan 15 saat mendapatkan semula lebih banyak daripada rakaman itu tetapi terlepas lebih banyak perkataan dalam dua rakaman yang lain. Semak keseluruhan transkrip dengan sumbernya, bukan hanya bahagian awal dan akhirnya. Hasilnya mungkin berbeza mengikut model dan peranti.

Pembahagi cebisan JavaScript dan C# menyokong fail WAV PCM tidak termampat dengan sampel 8, 16, 24 atau 32-bit; format yang cacat atau tidak disokong akan ditolak. Sokongan untuk audio termampat, MP3 dan M4A tidak dipastikan oleh contoh repositori ini. Ketiga-tiga contoh membersihkan fail cebisan sementara selepas pemprosesan, termasuk apabila transkripsi gagal. Gunakan hanya rakaman yang anda dibenarkan untuk proses.

### Cuba contoh kelompok

Setelah fail pendek berjaya, jalankan contoh pilihan anda **tanpa argumen fail** dari punca repositori. Contoh ini mengesan setiap fail `zava-*.wav` termasuk panduan yang lebih panjang jika tersedia:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Dalam PowerShell, gunakan `python python\foundry-local-whisper.py` atau `node javascript\foundry-local-whisper.mjs`; arahan C# adalah sama. Arahan ini mungkin mengambil masa yang agak lama: jalankan trek yang ingin anda terokai sahaja.

### Bandingkan dengan perkara yang anda dengar

1. Pilih sampel pendek dan cari `text` di dalam `samples/audio/generate_samples.py`. Baca teks asal sambil mendengar rakaman.
2. Bandingkan transkrip dengan teks itu. Perhatikan satu nama produk, nombor atau istilah teknikal yang dikenal pasti dengan betul oleh model dan satu yang terlepas. Jika tiada kesilapan, cuba rakaman yang berbeza.
3. Jika anda telah mengkonfigurasikan trek bahasa lain, jalankan **WAV yang sama** dengannya dan bandingkan perkara yang tertinggal serta pilihan kata. Perbezaan mungkin berpunca daripada laluan permintaan atau varian model; ini ialah latihan pemerhatian, bukan ujian kesetaraan.
4. Secara pilihan, transkripsikan `zava-full-project-walkthrough.wav` secara eksplisit. Perhatikan mesej cebisan dalam trek pilihan anda, kemudian semak bahagian permulaan, sempadan yang kelihatan dan penghujungnya berbanding rakaman asal. Hentikan dan siasat jika pemprosesan gagal; output yang berjaya tidak membuktikan liputan yang lengkap.

> **Petua:** Cebisan ialah bahagian pendek rakaman. Ketiga-tiga sampel membahagikan audio panjang pada sempadan tetap setiap 30 saat, bukan pada sempadan ayat, jadi perkataan atau konteks yang hampir dengan titik pisah mungkin hilang atau berubah.

### Soalan untuk dipertimbangkan

1. Perkataan manakah yang tersalah dengar oleh model, dan bagaimanakah anda boleh menyemaknya?
2. Maklumat apakah yang mungkin hilang apabila ayat merentasi sempadan cebisan?
3. Mengapakah transkrip mungkin perlu disemak oleh manusia sebelum dikongsi?

---

## Latihan 5 - Eksperimen dan Penyelesaian Masalah

Cuba ubah sedikit input anda dan perhatikan hasilnya. Bilik yang sunyi, pertuturan yang jelas dan rakaman pendek memudahkan anda menentukan sama ada saluran paip berfungsi.

1. **Rakam satu ayat pendek:** Simpan sebagai WAV PCM menggunakan alat rakaman biasa anda, periksa sifatnya seperti dalam Latihan 1, dan berikan laluannya kepada satu sampel. Bandingkan transkrip dengan ayat anda.
2. **Tukar subjek:** Cuba sampel Zava yang lain atau rakaman anda sendiri yang dibenarkan. Semak sama ada nama dan nombor dikenal pasti dengan andal.
3. **Gunakan teks dalam tugasan sembang:** Selepas menyemak transkrip untuk mengesan kesilapan, tampal petikan pendek ke dalam sampel sembang daripada Bahagian 3 dan minta ringkasan. Bandingkan ringkasan dengan transkrip; ringkasan itu mungkin mengandungi kesilapan tambahan.

Jika hasilnya tidak seperti yang dijangkakan, gunakan simptom untuk menentukan langkah seterusnya:

| Simptom | Perkara yang perlu diperiksa |
|---------|---------------|
| Fail tidak ditemui atau tiada sampel | Jalankan dari direktori akar repositori, semak laluan dan sambungan fail, atau jana WAV sampel dalam Latihan 1. |
| Muat turun atau pemuatan model gagal | Semak sambungan untuk muat turun awal, ruang cakera yang tersedia, versi masa jalan dan sokongan peranti. C# output juga melaporkan status persediaan penyedia pelaksanaan. |
| WAV tidak dapat dibaca atau dibahagikan kepada cebisan | Periksa format dan tempohnya; eksport sebagai WAV PCM tidak termampat dan cuba lagi. |
| Transkrip kosong atau tidak tepat | Cuba rakaman bahasa Inggeris yang pendek dan jelas, semak tetapan bahasa, dan bandingkan dengan rakaman asal. Python melaporkan ralat jika responsnya tidak mengandungi item teks transkripsi. |
| Output panjang kelihatan tidak lengkap | Bandingkan keseluruhan transkrip dengan sumber. Cuba rakaman yang lebih pendek atau segmen pendek yang disediakan secara manual, kemudian semak hasilnya juga; segmen yang lebih pendek tidak dijamin lengkap. |

---

## Perkara Utama

Anda telah beralih daripada gesaan teks kepada input audio sambil memastikan inferens kekal setempat. Katalog masih membantu mencari dan memuatkan model, tetapi transkripsi menggunakan API khusus audio.

Contoh repositori menggunakan laluan permintaan audio dan pengendalian fail panjang yang berbeza. Bandingkan hasilnya dan jangan anggap ketepatan atau liputannya setara.

| Konsep | Perkara yang perlu diingati |
|---------|------------------|
| Penyediaan model | Pilih, muat turun jika perlu, dan muatkan `whisper-medium`. |
| Bahasa | Ketiga-tiga sampel meminta bahasa Inggeris. Sentiasa semak output. |
| Pengendalian audio | Ketiga-tiganya membahagikan WAV PCM yang panjang kepada cebisan; Python menggunakan `wave`, manakala JavaScript dan C# mencari format RIFF dan cebisan data. |
| Pengesahan | Kesetaraan audio panjang dan ketepatan transkripsi belum dipastikan. |

---

## Sumber

- [Microsoft Learn: Transkripsikan fail audio dengan Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrasikan dengan SDK inferens](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK Foundry Local untuk Python](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Langkah Seterusnya

Teruskan ke [Bahagian 10: Menggunakan Model Tersuai atau Hugging Face](part10-custom-models.md) untuk meneroka cara membawa model lain ke dalam Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->