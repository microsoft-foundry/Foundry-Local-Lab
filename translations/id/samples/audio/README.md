# Contoh file audio untuk Bagian 9: Transkripsi suara Whisper

File WAV ini menggunakan `pyttsx3` sintesis teks-ke-ucapan dan bertema **produk DIY Zava** dari demo Creative Writer. File yang disertakan dibuat di Windows menggunakan SAPI5.

## Buat sampel

Instal `pyttsx3` di lingkungan Python Anda, lalu jalankan generator dari direktori root repositori:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generator melewati file yang sudah ada dan tidak kosong. Untuk membuat ulang sampel, pindahkan atau hapus terlebih dahulu file WAV tertentu yang ingin Anda ganti. File WAV baru diabaikan oleh Git; enam sampel yang sudah ada dan dilacak tetap dilacak.

## File sampel

| File | Skenario | Durasi yang disertakan |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Pelanggan bertanya tentang **Bor Tanpa Kabel Zava ProGrip** - torsi, masa pakai baterai, tas jinjing | 23,4 detik |
| `zava-product-review.wav` | Pelanggan mengulas **Cat Interior Zava UltraSmooth** - daya tutup, waktu pengeringan, VOC rendah | 34,9 detik |
| `zava-support-call.wav` | Panggilan dukungan tentang **Kotak Perkakas Zava TitanLock** - kunci pengganti, pelapis laci tambahan | 30,6 detik |
| `zava-project-planning.wav` | Penggemar DIY merencanakan dek halaman belakang menggunakan **Papan Dek Komposit Zava EcoBoard** dan lampu BrightBeam | 38,3 detik |
| `zava-workshop-setup.wav` | Tur lengkap bengkel yang menggunakan **kelima produk Zava** | 48,9 detik |
| `zava-full-project-walkthrough.wav` | Tur renovasi garasi yang diperpanjang menggunakan **semua produk Zava** (untuk pengujian audio berdurasi panjang, lihat [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 detik |

## Catatan

- Skrip mengutamakan suara bahasa Inggris AS atau suara David yang telah terpasang; jika keduanya tidak tersedia, skrip menggunakan suara pertama yang terpasang atau suara bawaan mesin. Skrip mengatur kecepatan bicara menjadi 160 kata per menit. Durasi dan suara yang dihasilkan bergantung pada platform dan suara yang terpasang.
- Semua skenario merujuk pada produk dari [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->