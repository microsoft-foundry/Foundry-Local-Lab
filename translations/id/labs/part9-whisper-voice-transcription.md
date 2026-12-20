![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Bagian 9: Transkripsi Suara dengan Whisper dan Foundry Local

> **Tujuan:** Gunakan model Whisper lokal untuk mengubah rekaman audio menjadi teks, lalu bandingkan transkrip dengan apa yang diucapkan.

## Ringkasan

Di lab sebelumnya, Anda mengirim teks ke model percakapan. Di sini, Anda akan menggunakan model suara-ke-teks: model ini menerima rekaman dan mengembalikan kata-kata yang dikenali.

Contoh Python, JavaScript, dan C# memuat `whisper-medium` melalui Foundry Local dan mentranskripsikan berkas di perangkat Anda. Pada penggunaan pertama, koneksi internet mungkin diperlukan untuk mengunduh dependensi SDK dan model.

---

## Tujuan Pembelajaran

Di akhir lab ini, Anda dapat:

- Menjelaskan perbedaan antara pembuatan percakapan dan suara-ke-teks.
- Menyiapkan model audio dan menjalankan contoh transkripsi dalam bahasa yang Anda pilih.
- Membandingkan transkrip dengan sumbernya dan mengidentifikasi kesalahan pengenalan.
- Menjelaskan berbagai pendekatan audio berdurasi panjang yang digunakan oleh contoh-contoh ini.

---

## Prasyarat

Selesaikan [Bagian 2: Pendalaman SDK Foundry Local](part2-foundry-local-sdk.md) dan [Bagian 3: SDK dan API](part3-sdk-and-apis.md). Pilih salah satu jalur bahasa dan pastikan perangkat Anda memiliki ruang disk yang cukup untuk model tersebut.

| Jalur | Runtime | Contoh |
|-------|---------|--------|
| Python | Python 3.11–3.14 sesuai persyaratan lokakarya | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 atau yang lebih baru | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Catatan:** Ketersediaan model, ukuran unduhan, dan perangkat keras yang kompatibel dapat berbeda-beda. Contoh-contoh ini meminta `whisper-medium` alias; SDK memilih varian yang tersedia. Contoh C# juga menemukan dan, jika perlu, mendaftarkan penyedia eksekusi.

---

## Cara Kerja Transkripsi

Bayangkan model sebagai pendengar yang mencatat. Rekaman masuk ke model suara, yang menghasilkan transkrip teks. Tidak seperti contoh percakapan, tugas ini tidak dimulai dengan pesan pengguna untuk model percakapan.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Contoh-contoh ini membuat item audio dari jalur berkas dan mengirimkannya ke `AudioSession`. Ketiganya meminta transkripsi bahasa Inggris. C# secara internal memproses segmen suara yang dialirkan, lalu mencetak transkrip lengkap untuk setiap berkas atau potongan.

| Langkah | Contoh Python | Contoh JavaScript | C# contoh |
|------|---------------|-------------------|-----------|
| Memilih model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Menyiapkannya | `model.download()` dan `model.load()` | `model.download()` dan `model.load()` | `model.DownloadAsync()` dan `model.LoadAsync()` |
| Mentranskripsikan | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Membaca teks | `transcription_text(response)` mengekstrak teks dari item respons | Temukan `speechResult` item tersebut dan baca `result.text` | Contoh ini menggabungkan `SpeechSegmentItem.Text` nilai |

> **Catatan:** [Panduan audio Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) mendemonstrasikan sesi audio native dan item audio. Contoh Python juga menangani teks di dalam `MessageItem` respons.

---

## Latihan 1 - Menyiapkan Audio

Anda dapat menggunakan rekaman WAV singkat milik Anda atau membuat enam rekaman Zava untuk lokakarya ini. Generator menggunakan `pyttsx3` dan suara text-to-speech sistem yang telah terpasang; penyiapan Windows yang didokumentasikan menggunakan SAPI5. Karakteristik suara dan audio yang dihasilkan bergantung pada mesin.

Dari direktori akar repositori, buat lingkungan Python dan hasilkan berkas-berkasnya. Jika Anda sudah memiliki berkas WAV yang sesuai, Anda dapat melewati langkah ini.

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

> **Pemecahan Masalah:** Diperlukan mesin dan suara sintesis ucapan sistem yang berfungsi. Jika pembuatan gagal, gunakan berkas PCM WAV singkat milik Anda. Berkas contoh yang sudah ada dan tidak kosong akan dilewati oleh generator.

Berkas ditulis ke `samples/audio/`:

| Berkas | Skenario |
|------|----------|
| `zava-customer-inquiry.wav` | Pertanyaan tentang bor tanpa kabel |
| `zava-product-review.wav` | Ulasan cat interior |
| `zava-support-call.wav` | Permintaan dukungan tentang kotak perkakas |
| `zava-project-planning.wav` | Merencanakan proyek dek |
| `zava-workshop-setup.wav` | Mendeskripsikan bengkel |
| `zava-full-project-walkthrough.wav` | Panduan renovasi yang lebih panjang |

Kata-kata yang diharapkan ada di `samples/audio/generate_samples.py`. Simpan agar Anda dapat memeriksa apa yang didengar model.

### Pahami berkas WAV Anda

Berkas WAV adalah wadah untuk audio. **PCM** adalah salah satu cara untuk menyimpan suara tanpa kompresi di dalamnya. **Laju sampel** adalah jumlah pengukuran suara per detik: 16 kHz berarti 16.000 pengukuran setiap detik. **Mono** berarti satu kanal audio.

Untuk rekaman awal, cobalah berkas WAV PCM 16-bit mono 16 kHz dengan ucapan yang jelas dan singkat. Ini adalah masukan uji yang praktis, bukan jaminan kompatibilitas atau akurasi. Contoh-contoh ini tidak melakukan resampling masukan Anda secara eksplisit. Python membaca berkas WAV PCM menggunakan modul standar `wave` . JavaScript dan C# membaca potongan RIFF WAV untuk menemukan format dan data audio, termasuk saat terdapat potongan tambahan.

Anda dapat memeriksa properti WAV PCM menggunakan modul standar Python `wave` . Dari direktori akar repositori, ganti jalur contoh dengan berkas Anda jika perlu:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Perintah yang sama berfungsi di PowerShell; gunakan garis miring ke depan di dalam string Python. Sampel 16-bit memiliki lebar dua byte. Pemeriksaan ini melaporkan properti dasar; pemeriksaan ini tidak menjamin bahwa model akan menerima atau mentranskripsikan audio secara akurat. Jika `wave` tidak dapat membuka rekaman Anda, ekspor WAV PCM yang kompatibel lalu coba lagi.

---

## Latihan 2 - Menjalankan Contoh

Setiap contoh menerima satu jalur berkas. Jika tidak ada jalur yang diberikan, contoh akan mencari semua berkas `zava-*.wav` di `samples/audio/`. Mulailah dengan rekaman singkat agar Anda dapat memeriksa hasilnya sebelum mencoba rekaman yang lebih panjang.

### Python

Instal persyaratan di lingkungan Python pilihan Anda, lalu jalankan contoh dari direktori akar repositori:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

Di PowerShell, jalur yang setara menggunakan garis miring terbalik:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Program mengunduh model jika belum tersimpan di cache, memuatnya, mencetak teks yang dikenali, lalu menutup sesi audionya. Untuk berkas yang lebih panjang dari 30 detik, program membuat potongan WAV PCM sementara dan menggabungkan transkripnya. Program membersihkan direktori sementara saat konteks potongan berakhir, serta membongkar model dan menutup pengelola di dalam blok `finally` .

### JavaScript

Instal dependensi dari direktori JavaScript, lalu jalankan contoh dari direktori akar repositori:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Di PowerShell, gunakan perintah yang sama dengan `javascript\foundry-local-whisper.mjs` dan `samples\audio\zava-customer-inquiry.wav` pada perintah terakhir.

Contoh ini membuat `AudioSession`, mengatur bahasa permintaan ke `"en"`, lalu mencetak teks item `speechResult` . Contoh ini membuang sesi dan pengelola serta membongkar model di dalam `finally`; contoh ini tidak memulai layanan web.

### C#

Jalankan proyek yang sudah ada dari direktori akar repositori. `whisper` memilih latihan ini di perute perintah proyek:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Jalur PowerShell yang setara adalah:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Contoh ini membuat `AudioSession`native, mengatur bahasa ke `"en"` melalui `RequestOptions`, dan mengaktifkan streaming. Contoh ini mengumpulkan teks `SpeechSegmentItem` sebelum mencetak transkrip. Sesi dibuang dan model dibongkar setelah pemrosesan berhasil.

> **Pemecahan Masalah:** Jika model tidak ada dalam katalog atau tidak dapat dimuat, periksa perangkat, runtime, ruang disk, dan instalasi Foundry Local Anda. Pengunduhan model pertama dapat memerlukan waktu beberapa menit.

---

## Latihan 3 - Menelusuri Kode

Sekarang ikuti perjalanan rekaman dari pemilihan model hingga menjadi transkrip. Cuplikan di bawah adalah kutipan dari contoh yang sudah ada, bukan program mandiri; jalankan berkas pada Latihan 2 agar penyiapan dan pembersihannya turut dilakukan.

### Mulai dengan model

Di Python, alias adalah nama yang mudah diingat untuk menemukan model di katalog:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Contoh lengkap memeriksa apakah model tidak tersedia, mengunduhnya jika perlu, lalu memuatnya. Persiapan ini membuat model tersedia untuk sesi audio.

### Tambahkan permintaan

Contoh Python merepresentasikan rekaman atau potongan sebagai item audio. Cuplikan ini menggunakan `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` untuk menunjukkan berkas yang akan ditranskripsikan. Contoh lengkap membuat dan menutup permintaan dalam pengelola konteks, seperti ditunjukkan berikutnya.

### Memproses permintaan

Sesi mengelola operasi transkripsi. Pengelola konteks `audio_chunks()` menghasilkan jalur asli untuk berkas singkat atau jalur potongan sementara untuk berkas yang lebih panjang; pengelola konteks permintaan dan respons melepaskan sumber dayanya setelah digunakan:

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

Opsi sesi meminta transkripsi bahasa Inggris. Pembantu ini membaca frame WAV menggunakan `wave` dan membersihkan direktori sementaranya saat konteks berakhir, termasuk jika terjadi pengecualian. Pembantu `transcription_text()` dalam contoh menggabungkan teks dari `SpeechResultItem` dan `TextItem` respons, serta `TextItem` bagian di dalam sebuah `MessageItem`. Pembantu ini menimbulkan kesalahan jika tidak ada item teks transkripsi yang dikembalikan.

### Bandingkan sesi JavaScript

Contoh JavaScript juga menggunakan sesi native. Cuplikan ini mengasumsikan `AudioSession`, `Request`, dan `Item` sudah diimpor dan model telah dimuat:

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

Objek `audioPath` menunjuk ke WAV singkat asli atau salah satu potongan sementara untuk rekaman yang lebih panjang. Contoh lengkap membuat satu sesi dan menggunakannya kembali untuk setiap berkas atau potongan.

### Bandingkan sesi# C

Contoh C# juga menggunakan sesi native, tetapi meminta hasil streaming. Pembantunya mengumpulkan setiap segmen menjadi transkrip, alih-alih mencetak segmen saat diterima. Cuplikan ini mengasumsikan sesi telah dibuat dan streaming telah diaktifkan:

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

Pembantu lengkap mengembalikan `transcript.ToString()`. Membuang item respons, respons akhir, dan sesi akan melepaskan sumber dayanya.

---

## Latihan 4 - Bandingkan Rekaman Singkat dan Panjang

Pertama, bandingkan transkrip singkat dengan teks dari generator. Perhatikan nama produk, angka, dan istilah teknis. Keluaran model dapat bervariasi, jadi transkrip yang tampak masuk akal belum tentu benar.

Dalam pengujian Windows x64 dengan JavaScript SDK 2.5.0, rekaman singkat menghasilkan teks tetapi nama produk salah dikenali; durasi audio tidak dikembalikan. Waktu berlalu yang dicetak oleh contoh adalah waktu pemrosesan, bukan durasi rekaman.

Kemudian coba rekaman yang lebih panjang dan catat perbedaan implementasinya:

| Jalur | Pendekatan audio panjang di repositori |
|-------|---------------------------------------|
| Python | Menggunakan `wave` untuk membaca frame WAV PCM, menulis potongan sementara untuk berkas yang lebih panjang dari 30 detik, dan menggabungkan transkripnya. |
| JavaScript | Menemukan potongan format dan data dalam WAV PCM, menulis potongan sementara untuk berkas yang lebih panjang dari 30 detik, dan menggabungkan transkripnya. |
| C# | Menemukan potongan format dan data dalam WAV PCM, lalu menggunakan potongan sementara berdurasi 30 detik sebelum menggabungkan hasilnya. |

> **Penting:** Pemotongan tidak menjamin transkrip yang lengkap. Dalam pengujian Windows x64, contoh Python dan JavaScript `whisper-medium` mencapai akhir rekaman panjang tetapi menghilangkan banyak bagian di tengahnya. Perbandingan berdurasi 15 detik berhasil menangkap lebih banyak bagian dari rekaman tersebut, tetapi melewatkan lebih banyak kata pada dua rekaman lainnya. Periksa seluruh transkrip dengan membandingkannya dengan sumber, bukan hanya bagian awal dan akhirnya. Hasil dapat berbeda menurut model dan perangkat.

Pemotong JavaScript dan C# mendukung berkas WAV PCM tanpa kompresi dengan sampel 8, 16, 24, atau 32-bit; keduanya menolak format yang tidak valid atau tidak didukung. Contoh repositori ini tidak menetapkan dukungan untuk audio terkompresi, MP3, dan M4A. Ketiga contoh membersihkan berkas potongan sementara setelah pemrosesan, termasuk jika transkripsi gagal. Gunakan hanya rekaman yang pemrosesannya telah Anda izinkan.

### Coba contoh batch

Setelah berkas singkat berhasil, jalankan contoh pilihan Anda **tanpa argumen berkas** dari direktori akar repositori. Contoh akan menemukan setiap berkas `zava-*.wav` , termasuk panduan yang lebih panjang jika tersedia:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Di PowerShell, gunakan `python python\foundry-local-whisper.py` atau `node javascript\foundry-local-whisper.mjs`; perintah C# sama saja. Perintah-perintah ini mungkin memerlukan waktu cukup lama: jalankan hanya jalur yang ingin Anda coba.

### Bandingkan dengan yang Anda dengar

1. Pilih sampel singkat dan temukan `text` di `samples/audio/generate_samples.py`. Baca teks aslinya sambil mendengarkan rekaman.
2. Bandingkan transkrip dengan teks tersebut. Catat satu nama produk, angka, atau istilah teknis yang dikenali model dengan benar dan satu yang terlewat. Jika tidak ada kesalahan, coba rekaman lain.
3. Jika Anda mengonfigurasi trek bahasa lain, jalankan **file WAV yang sama** dengan trek tersebut, lalu bandingkan bagian yang terlewat dan pilihan katanya. Perbedaan dapat berasal dari jalur permintaan atau varian model; ini adalah latihan pengamatan, bukan uji kesetaraan.
4. Secara opsional, transkripsikan `zava-full-project-walkthrough.wav` secara eksplisit. Amati pesan potongan pada trek yang Anda pilih, lalu periksa bagian awal, satu batas yang tampak, dan bagian akhir dengan membandingkannya dengan rekaman asli. Hentikan proses dan selidiki jika pemrosesan gagal; keluaran yang berhasil tidak membuktikan bahwa seluruh rekaman telah tercakup.

> **Tips:** Potongan adalah bagian pendek dari rekaman. Ketiga sampel membagi audio panjang pada batas tetap setiap 30 detik, bukan pada batas kalimat, sehingga kata atau konteks di dekat batas pemisah mungkin hilang atau berubah.

### Pertanyaan untuk dipertimbangkan

1. Kata apa yang salah didengar model, dan bagaimana Anda dapat memeriksanya?
2. Informasi apa yang mungkin hilang ketika sebuah kalimat melewati batas potongan?
3. Mengapa transkrip mungkin perlu ditinjau manusia sebelum dibagikan?

---

## Latihan 5 - Bereksperimen dan Memecahkan Masalah

Coba ubah sedikit masukan Anda dan amati hasilnya. Ruangan yang tenang, ucapan yang jelas, dan rekaman singkat memudahkan Anda mengetahui apakah alur pemrosesan berfungsi.

1. **Rekam sebuah kalimat pendek:** Simpan sebagai WAV PCM menggunakan alat perekam yang biasa Anda gunakan, periksa propertinya seperti pada Latihan 1, lalu berikan jalurnya ke salah satu sampel. Bandingkan transkrip dengan kalimat Anda.
2. **Ubah topiknya:** Coba sampel Zava lain atau rekaman Anda sendiri yang telah mendapat izin. Periksa apakah nama dan angka dikenali dengan andal.
3. **Gunakan teks dalam tugas obrolan:** Setelah meninjau transkrip dan memperbaiki kesalahan, tempelkan sebagian kecil ke sampel obrolan dari Bagian 3 dan minta ringkasan. Bandingkan ringkasan dengan transkrip; ringkasan dapat menambahkan kesalahan lain.

Jika hasilnya tidak sesuai harapan, gunakan gejalanya untuk menentukan langkah berikutnya:

| Gejala | Hal yang perlu diperiksa |
|---------|---------------|
| File tidak ditemukan atau tidak ada sampel | Jalankan dari direktori root repositori, periksa jalur dan ekstensi, atau buat WAV sampel pada Latihan 1. |
| Pengunduhan atau pemuatan model gagal | Periksa konektivitas untuk pengunduhan awal, ruang disk yang tersedia, versi runtime, dan dukungan perangkat. Keluaran C# juga melaporkan status penyiapan penyedia eksekusi. |
| WAV tidak dapat dibaca atau dipotong | Periksa format dan durasinya; ekspor sebagai WAV PCM tanpa kompresi, lalu coba lagi. |
| Transkrip kosong atau tidak akurat | Coba rekaman bahasa Inggris yang singkat dan jelas, periksa pengaturan bahasa, lalu bandingkan dengan rekaman asli. Python melaporkan kesalahan jika responsnya tidak berisi item teks transkripsi. |
| Keluaran panjang tampak tidak lengkap | Bandingkan seluruh transkrip dengan sumbernya. Coba rekaman yang lebih pendek atau segmen pendek yang disiapkan secara manual, lalu tinjau juga hasilnya; segmen yang lebih pendek tidak dijamin lengkap. |

---

## Inti Penting

Anda telah beralih dari perintah teks ke masukan audio sambil tetap menjalankan inferensi secara lokal. Katalog tetap membantu menemukan dan memuat model, tetapi transkripsi menggunakan API khusus audio.

Contoh repositori menggunakan jalur permintaan audio dan penanganan file panjang yang berbeda. Bandingkan hasilnya dan jangan berasumsi bahwa akurasi atau cakupannya setara.

| Konsep | Hal yang perlu diingat |
|---------|------------------|
| Persiapan model | Pilih, unduh jika perlu, lalu muat `whisper-medium`. |
| Bahasa | Ketiga sampel meminta bahasa Inggris. Selalu tinjau keluarannya. |
| Penanganan audio | Ketiganya memotong WAV PCM yang lebih panjang; Python menggunakan `wave`, sedangkan JavaScript dan C# mendeteksi format RIFF dan potongan data. |
| Verifikasi | Kesetaraan transkripsi audio panjang dan akurasinya belum dipastikan. |

---

## Sumber daya

- [Microsoft Learn: Mentranskripsikan file audio dengan Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Mengintegrasikan dengan SDK inferensi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK Python Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Langkah Berikutnya

Lanjutkan ke [Bagian 10: Menggunakan Model Kustom atau Hugging Face](part10-custom-models.md) untuk mempelajari cara menghadirkan model lain ke Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->