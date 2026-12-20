# Contoh fail audio untuk Bahagian 9: Transkripsi suara Whisper

Fail WAV ini menggunakan `pyttsx3` sintesis pertuturan dan bertemakan **produk DIY Zava** daripada demo Creative Writer. Fail yang disertakan dalam repositori dijana pada Windows menggunakan SAPI5.

## Jana contoh

Pasang `pyttsx3` dalam persekitaran Python anda, kemudian jalankan penjana dari akar repositori:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Penjana melangkau fail sedia ada yang tidak kosong. Untuk menjana semula sampel, alihkan atau buang dahulu fail WAV tertentu yang ingin digantikan. Fail WAV baharu diabaikan oleh Git; enam sampel sedia ada yang dijejaki kekal dijejaki.

## Fail sampel

| Fail | Senario | Tempoh dalam repositori |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Pelanggan bertanya tentang **Gerudi Tanpa Wayar Zava ProGrip** - tork, hayat bateri, bekas pembawa | 23.4 saat |
| `zava-product-review.wav` | Pelanggan memberikan ulasan tentang **Cat Dalaman Zava UltraSmooth** - liputan, masa pengeringan, VOC rendah | 34.9 saat |
| `zava-support-call.wav` | Panggilan sokongan tentang **Peti Alat Zava TitanLock** - kunci ganti, pelapik laci tambahan | 30.6 saat |
| `zava-project-planning.wav` | Penggemar DIY merancang dek halaman belakang menggunakan **Papan Dek Komposit Zava EcoBoard** dan lampu BrightBeam | 38.3 saat |
| `zava-workshop-setup.wav` | Panduan menyeluruh tentang bengkel lengkap yang menggunakan **kelima-lima produk Zava** | 48.9 saat |
| `zava-full-project-walkthrough.wav` | Panduan pengubahsuaian garaj yang panjang menggunakan **semua produk Zava** (untuk ujian audio panjang, lihat [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 saat |

## Nota

- Skrip mengutamakan suara bahasa Inggeris AS atau David yang telah dipasang; jika kedua-duanya tiada, skrip menggunakan suara pertama yang dipasang atau suara lalai enjin. Skrip menetapkan kadar pertuturan kepada 160 perkataan seminit. Tempoh dan suara yang dijana bergantung pada platform dan suara yang dipasang.
- Semua senario merujuk kepada produk daripada [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->