# Laporan validasi: penyegaran SDK dan konten

## Cakupan dan ringkasan

Laporan ini mencakup lokakarya Foundry Local, sampel, dan sumber daya deployment berbahasa Inggris. Laporan ini mencatat pemeriksaan yang telah diselesaikan dan area yang tidak dapat divalidasi. Terjemahan yang dihasilkan tidak disertakan.

- Memperbarui Python, JavaScript, dan C# Contoh SDK dan panduan berbahasa Inggris; terjemahan yang dihasilkan tidak diedit.
- Di Windows x64, beberapa contoh Python berhasil dijalankan dengan model kecil yang tersimpan dalam cache. Evaluasi model default menyelesaikan kedua kartu skor lima kasus di ketiga jalur; jawaban akhir Python dan JavaScript untuk pemanggilan alat tidak akurat meskipun pemanggilan alat berhasil.
- Semua proyek Python dan JavaScript lulus# pengujian regresi Python dan pengujian pemanggilan alat berbasis mock JavaScript. Ketiga proyek C
- macOS, Windows ARM64/NPU, konversi model kustom, cakupan penuh model default, dan alur UI Zava lengkap masih belum diverifikasi.

## Lingkungan pengujian

Pengujian langsung yang diamati menggunakan Windows x64 pada Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14, dan Python SDK 2.5.0. Python Agent Framework `1.0.0b261106`, dan OpenAI Python SDK adalah versi 2.54.0. Manifes lokakarya yang terpasang mengizinkan rentang versi; versi-versi inilah yang benar-benar diuji.

Wheel Python SDK 2.3.1, versi minimum yang tercantum dalam manifes, mendeklarasikan impor audio yang digunakan oleh sampel Whisper. Pemeriksaan statis tersebut tidak membuktikan bahwa sampel dapat dijalankan dengan versi yang lebih lama ini.

Pemeriksaan JavaScript menggunakan Node.js 24.24.0 dan OpenAI JavaScript SDK 4.104.0. Pengujian awal menggunakan Foundry Local JavaScript SDK 1.2.4. Pemeriksaan selanjutnya yang hanya menggunakan cache menggunakan SDK 2.5.0 dengan ONNX Runtime 1.32.0 dan ONNX Runtime GenAI 0.20.0 yang dipulihkan secara terpisah di direktori sementara sesi. Pemeriksaan# build menggunakan .NET SDK 10.0.405.

Pengujian chat Python langsung sebelumnya mengganti alias model dan cache di memori untuk menggunakan varian `qwen2.5-0.5b` CPU yang tersimpan dalam cache. Berkas sampel tetap menggunakan alias yang didokumentasikan sebagai nilai default. Pengujian Whisper yang berhasil menggunakan `whisper-tiny`, bukan nilai default sampel `whisper-medium`; upaya berikutnya dengan model default dicatat di bawah.

Pengujian langsung C# menggunakan salinan lokal sesi dari proyek utama dengan dependensi yang sama seperti proyek lokakarya. Salinan itu menggunakan model `qwen2.5-0.5b` atau `whisper-tiny` CPU yang tersimpan dalam cache, melewati pengunduhan penyedia eksekusi, dan gagal alih-alih mengunduh model yang tidak tersedia. Pengujian tersebut tidak memvalidasi alias default atau konfigurasi startup yang tidak dimodifikasi.

Pada salinan tersebut, `dotnet run --no-build --project <copy> -- <command>` berhasil dijalankan untuk `chat`, `rag`, `agent`, `multi`, `toolcall` dan `whisper` (dengan `samples/audio/zava-customer-inquiry.wav` diteruskan secara eksplisit). Perintah `eval` terhenti karena JSON penilai tidak valid setelah enam hasil. Proses yang berhasil keluar tidak membuktikan kualitas jawaban.

Konsol proyek puncak C# juga diuji dalam salinan lokal sesi dengan model kecil yang tersimpan dalam cache, unduhan dan percobaan ulang dinonaktifkan, serta prompt dan batas token yang lebih pendek. Pipeline selesai, tetapi artikelnya terpotong dan memuat klaim yang tidak akurat. Salinan tersebut dibangun tanpa metadata SourceLink karena berada di luar checkout Git; proyek sebenarnya sebelumnya telah lulus build ketat.

Pengujian langsung JavaScript menggunakan salinan terisolasi dan salinan lokal dari `qwen2.5-0.5b`. Untuk proyek puncak, salinan tersebut mengganti alias default dengan model CPU itu, mewajibkan model sudah tersedia di cache, menonaktifkan unduhan dan percobaan ulang, serta mempersingkat prompt dan batas token. Salinan web juga menggunakan port loopback sementara. Pipeline CLI terbatas diulang dengan SDK 2.5.0. Pengujian ini tidak membuktikan perilaku model default, siklus umpan balik lengkap, atau kualitas jawaban secara menyeluruh.

## Inventaris

Inventaris mencakup berkas terlacak berbahasa Inggris dan mengidentifikasi pengujian terarah, bukan cakupan pengujian yang komprehensif. Tanggal commit terakhir merujuk pada cabang ini. Terjemahan yang dihasilkan dan gambar terjemahan tidak disertakan.

| Jalur | Jenis | Bahasa/runtime | Berkas dependensi | Pengujian | Commit terakhir |
|---|---|---|---|---|---|
| `.gitignore` | Konfigurasi | Beragam | — | N/A | 2026-03-10 |
| `AGENTS.md` | Dokumentasi | Markdown/teks | — | N/A | 2026-12-13 |
| `CHANGELOG.md` | Dokumentasi | Markdown/teks | — | N/A | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentasi | Markdown/teks | — | N/A | 2026-12-13 |
| `LICENSE` | Dokumentasi | Markdown/teks | — | N/A | 2026-03-06 |
| `README.md` | Dokumentasi | Markdown/teks | — | N/A | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentasi | Markdown/teks | — | N/A | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/BasicChat.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/MultiAgent.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/Program.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-03-11 |
| `csharp/RagPipeline.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/SingleAgent.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/ToolCalling.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Sampel | .NET | `csharp/csharp.csproj` | Terarah | 2026-12-13 |
| `csharp/csharp.csproj` | Konfigurasi | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Sumber daya | Gambar | — | N/A | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Sumber daya | Gambar | — | N/A | 2026-03-11 |
| `images/part1-architecture.png` | Sumber daya | Gambar | — | N/A | 2026-03-06 |
| `images/part12-architecture.svg` | Sumber daya | Gambar | — | N/A | 2026-03-11 |
| `images/part12-message-types.svg` | Sumber daya | Gambar | — | N/A | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Sumber daya | Gambar | — | N/A | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part5-agent-pattern.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part6-feedback-loop.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part6-shared-context.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part7-zava-architecture.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Sumber daya | Gambar | — | N/A | 2026-03-08 |
| `images/tool-calling-flow.svg` | Sumber daya | Gambar | — | N/A | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Sumber daya | Gambar | — | N/A | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Sampel | Node.js | `javascript/package.json` | Terarah | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Pengujian | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Sampel | Node.js | `javascript/package.json` | Terarah | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Pengujian | Node.js | `javascript/package.json` | N/A | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Sampel | Node.js | `javascript/package.json` | Terarah | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Pengujian | Node.js | — | N/A | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/foundry-local.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/package.json` | Konfigurasi | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `labs/part1-getting-started.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part10-custom-models.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part11-tool-calling.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part12-zava-ui.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Lab | Markdown | — | N/A | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Lab | Markdown | — | N/A | 2026-03-11 |
| `labs/part5-single-agents.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Lab | Markdown | — | N/A | 2026-12-13 |
| `package.json` | Konfigurasi | Node.js | `package.json` | N/A | 2026-03-06 |
| `python/foundry-local-eval.py` | Sampel | Python | `python/requirements.txt` | Terarah | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/foundry-local-rag.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Sampel | Python | `python/requirements.txt` | Terarah | 2026-12-13 |
| `python/foundry-local-whisper.py` | Sampel | Python | `python/requirements.txt` | Terarah | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/foundry-local.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/requirements.txt` | Konfigurasi | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Pengujian | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Pengujian | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Pengujian | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Uji | Python | `python/requirements.txt` | T/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Uji | Python | `python/requirements.txt` | T/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Uji | Python | `python/requirements.txt` | T/A | 2026-12-13 |
| `samples/audio/README.md` | Sumber daya | Audio/dokumen | Lihat README audio | Tidak | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skrip | Python | Lihat README audio | Terfokus | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Sumber daya | Audio/dokumen | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Sumber daya | Audio/dokumen | Lihat README audio | Tidak | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Sumber daya | Audio/dokumen | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Sumber daya | Audio/dokumen | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Sumber daya | Audio/dokumen | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Sumber daya | Audio/dokumen | Lihat README audio | Tidak | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Uji | PowerShell | — | T/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Uji | .NET | `tests/WhisperChunkHarness.csproj` | T/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfigurasi | .NET | `csharp/csharp.csproj` | T/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Uji | Python | — | T/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skrip | PowerShell | — | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfigurasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplikasi | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfigurasi | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplikasi | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfigurasi | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Terfokus | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfigurasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Terfokus | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Uji | .NET | — | T/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Uji | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | T/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Uji | Node.js | — | T/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Uji | Python | `zava-creative-writer-local/src/api/requirements.txt` | T/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | Browser | — | Tidak | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | Browser | — | Tidak | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | Browser | — | Tidak | 2026-03-11 |

Tidak ada `.github/` direktori, alur kerja CI repositori, konfigurasi Dependabot, alur kerja CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` atau `CONTRIBUTING.md` ditemukan di checkout. Pengaturan repositori dan fitur keamanan tingkat organisasi tidak diverifikasi.

## Peta lab ke kode

| Bagian | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Latihan CLI | Latihan CLI | Latihan CLI |
| 2–3: SDK dan obrolan | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Agen tunggal | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Multiagen | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Proyek akhir Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Evaluasi | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Model kustom | Perintah lab dan contoh inline | Perintah lab dan contoh inline | Perintah lab dan contoh inline |
| 11: Pemanggilan alat | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: UI web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Penutup | Ringkasan | Ringkasan | Ringkasan |

Bagian 12 menggunakan berkas di `zava-creative-writer-local/ui/`. Bagian 9 menggunakan `samples/audio/`. Bagian 1, 10, dan 13 tidak memiliki berkas contoh khusus dalam setiap bahasa. Berkas yang dipetakan tersedia; pemeriksaan ini tidak memastikan bahwa setiap cuplikan telah dijalankan.

## Hasil menurut bagian dan jalur

| Bagian | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Perintah versi CLI, katalog, dan informasi model diamati di Windows. Eksekusi model interaktif default tidak diperiksa ulang. | CLI yang sama. | CLI yang sama. |
| 2–3: SDK dan obrolan | Pengelola SDK, pemuatan model, endpoint yang ditemukan secara dinamis, dan obrolan beraliran berhasil dijalankan dengan model kecil yang tersimpan dalam cache. | Salinan khusus cache dari contoh obrolan native SDK 2.5.0 mengalirkan respons. Alias default tidak diuji dalam eksekusi tersebut dan responsnya mengandung kesalahan faktual. | Contoh obrolan default berhasil dijalankan setelah penyiapan penyedia. |
| 4: RAG | Contoh berhasil dijalankan dengan model kecil yang tersimpan dalam cache. Kualitas keluaran tidak dinilai secara sistematis. | Salinan terbatas SDK 2.5.0 berhasil dijalankan dengan model yang tersimpan dalam cache, tetapi menyertakan detail instalasi yang tidak ada dalam konteks hasil pengambilan. | Contoh RAG default berhasil dijalankan setelah penyiapan penyedia; kualitas grounding tidak dinilai secara sistematis. |
| 5–6: Agen | Contoh agen tunggal dan multiagen berhasil dijalankan dengan model kecil yang tersimpan dalam cache. Respons lengkap dan beraliran dari Agent Framework teramati; sesi dua giliran mengingat nama yang diberikan pada giliran pertama. | Salinan terbatas SDK 2.5.0 menyelesaikan panggilan agen tunggal dan multiagen dengan model yang tersimpan dalam cache; keluaran multiagen terpotong. | Contoh agen tunggal dan multiagen default berhasil diselesaikan setelah penyiapan penyedia; kualitas keluaran tidak dinilai secara sistematis. |
| 7: Proyek akhir Zava | Pengujian agen tiruan mencakup kriteria penerimaan dan dua putaran revisi. Pipeline API live penuh tidak dijalankan. | Salinan CLI terbatas dengan model tersimpan dalam cache menyelesaikan riset, pencarian produk, penulisan, dan penyuntingan dengan SDK 2.5.0. Pengaturan default dan revisi tidak diuji. | Salinan konsol terbatas dengan model tersimpan dalam cache menyelesaikan pipeline. Artikelnya terpotong dan mengandung ketidakakuratan; pengaturan default dan revisi belum diverifikasi. |
| 8: Evaluasi | Model default menyelesaikan kedua kartu skor berisi lima kasus. Eksekusi model kecil sebelumnya berhenti setelah tujuh hasil karena keluaran juri tidak valid. | Model default menyelesaikan kedua kartu skor berisi lima kasus. Eksekusi model kecil terbatas sebelumnya berhenti setelah satu hasil karena keluaran juri tidak valid. | Setelah penyiapan penyedia berhasil, model default menyelesaikan kedua kartu skor berisi lima kasus. Eksekusi model tersimpan dalam cache sebelumnya berhenti setelah enam hasil karena keluaran juri tidak valid. |
| 9: Whisper | Contoh default `whisper-medium` menghasilkan teks untuk keenam WAV dengan chunking, tetapi transkrip panjangnya mengandung bagian yang terlewat. Akurasi transkrip penuh tidak dinilai. | Contoh default `whisper-medium` menghasilkan teks untuk keenam WAV dengan chunking, tetapi transkrip panjangnya mengandung bagian yang terlewat. Akurasi transkrip penuh tidak dinilai. | Salinan validasi yang memilih CPU `whisper-medium` mentranskripsikan keenam berkas dalam perbandingan di bawah ini. Varian CUDA default berhasil dimuat, tetapi transkripsi gagal pada berkas pertama karena dependensi runtime tidak tersedia. |
| 10: Model kustom | Konversi, pendaftaran, dan inferensi Qwen3 tidak dijalankan. | Inferensi model kustom tidak dijalankan. | Inferensi model kustom tidak dijalankan. |
| 11: Pemanggilan alat | Model yang tersimpan dalam cache meminta `get_weather`; jawaban akhirnya keliru menyatakan bahwa terjadi kesalahan. | Pengujian berbasis mock mencakup percakapan hasil alat dan jawaban langsung. Eksekusi SDK 2.5.0 dengan model tersimpan dalam cache meminta `get_weather`, tetapi jawaban akhirnya keliru menyatakan bahwa terjadi kesalahan. | Salinan validasi meminta `get_weather`, tetapi jawaban akhirnya keliru menyatakan bahwa terjadi kesalahan. |
| 12: UI web | Eksekusi FastAPI default mengalirkan NDJSON yang valid dan teks penulis di Edge, tetapi tidak mencapai editor dalam sepuluh menit. | Eksekusi web default mengalirkan NDJSON yang valid dan teks penulis di Edge, tetapi tidak mencapai editor dalam sepuluh menit. | Eksekusi web default mengalirkan NDJSON yang valid di Edge dan mencapai revisi yang diminta editor. Respons editor berikutnya tidak valid dan UI menampilkan kesalahan; meskipun demikian, semua lencana tetap `done`. Penyelesaian yang berhasil belum diverifikasi. |

Bagian 13 dan konten lokakarya lainnya yang tidak dimodifikasi berada di luar tinjauan penyegaran terfokus ini. Status “tidak dijalankan” bukan hasil lulus.

### Pemeriksaan tambahan dengan model default

Pemeriksaan ini dijalankan di Windows x64 dengan unduhan model dan penyedia eksekusi diaktifkan. Pemeriksaan ini tidak membuktikan hasil pada platform atau perangkat keras lain.

| Area | Hasil yang diamati |
|---|---|
| Obrolan dan RAG Python | Contoh `phi-3.5-mini` obrolan dan RAG yang didokumentasikan menghasilkan respons. Keluaran obrolan yang dialihkan awalnya gagal karena enkode konsol Windows; pengaturan `PYTHONUTF8=1` memungkinkan obrolan selesai. Kualitas respons RAG tidak dinilai secara sistematis. |
| Pemanggilan alat Python | Contoh default `qwen2.5-0.5b` meminta alat cuaca, tetapi memberikan jawaban akhir yang salah. Salinan khusus sesi yang hanya mengubah prompt meminta alat populasi dan menghasilkan 8,8 juta. Keluaran yang dialihkan memerlukan UTF-8. |
| Pemanggilan alat Python / Qwen3 | Salinan dalam memori yang menggunakan `qwen3-0.6b` meminta alat cuaca dan populasi untuk prompt masing-masing. Keduanya awalnya menghasilkan jawaban akhir kosong. Eksekusi cuaca berikutnya dengan contoh yang diperbarui menampilkan hasil alat dan keluar dengan kesalahan jawaban kosong yang eksplisit. |
| Pemanggilan tool Python / Phi-4-mini | Salinan dalam memori yang menggunakan `phi-4-mini` mengunduh dan memuat model, tetapi mengembalikan permintaan fungsi JSON tekstual sebagai respons langsung, bukan pemanggilan tool terstruktur. Tool tidak dijalankan. |
| Agen Python dan FastAPI | Upaya awal dengan setelan bawaan gagal setelah terjadi kesalahan transport katalog, dengan laporan bahwa model yang dipilih tidak ditemukan. Ini bukan bukti bahwa alias tersebut tidak ada. Upaya ulang FastAPI berikutnya memuat model bawaan dan menyajikan UI bersama di Edge tanpa antarmuka grafis. Permintaan artikel mengembalikan HTTP 200 dan 789 catatan NDJSON yang valid, termasuk teks penulis yang dialirkan; lencana peneliti dan pemasaran mencapai `done`, sedangkan penulis tetap `running` dan editor `waiting`. Permintaan tidak selesai dalam sepuluh menit, sehingga siklus umpan balik evaluator tidak terverifikasi. |
| Whisper Python | Pertama, setelan bawaan `whisper-medium` gagal dijalankan setelah terjadi kesalahan transport katalog. Upaya ulang dengan pengamanan kemudian mengunduh model, mengembalikan teks untuk keenam berkas WAV, dan keluar dengan sukses; berkas terpanjang dibagi menjadi sembilan bagian, tetapi keluarannya menghilangkan bagian-bagian penting. Akurasi transkrip secara keseluruhan tidak dinilai. |
| Evaluasi Python | Setelah proses awal dihentikan karena tekanan memori, proses terjaga dengan setelan bawaan `phi-3.5-mini` model CPU menyelesaikan kedua kartu skor yang masing-masing berisi lima kasus. Skor gabungan baseline adalah 0.95 dan skor terspesialisasi 0.97; penilai model memberi skor 5/5 untuk kesepuluh jawaban. Skor otomatis ini tidak membuktikan kualitas jawaban. |
| Obrolan JavaScript | Model bawaan `phi-3.5-mini` diunduh dan dimuat, tetapi pembuatan teks native gagal saat mengalokasikan cache key-value untuk konteks model sepanjang 131.072 token. Percobaan ulang dengan batas keluaran yang lebih kecil menghasilkan jawaban, tetapi dihentikan sebelum status keluarnya dipastikan karena pemeriksaan yang berjalan bersamaan hampir menghabiskan memori yang tersedia. Upaya ulang terjaga berikutnya dihentikan saat memori bebas turun di bawah ambang keselamatan. Batas tersebut belum terverifikasi sebagai solusi. |
| Evaluasi JavaScript | Model bawaan `phi-3.5-mini` menyelesaikan kedua kartu skor yang masing-masing berisi lima kasus. Skor gabungan baseline adalah 0.95 dan skor terspesialisasi 0.97; penilai model memberi skor 5/5 untuk kesepuluh jawaban. Skor otomatis ini tidak membuktikan kualitas jawaban. |
| Pemanggilan tool JavaScript | Sampel bawaan `qwen2.5-0.5b` meminta tool cuaca dan menampilkan hasil simulasinya, tetapi jawaban akhir secara keliru menyatakan bahwa terjadi kesalahan. |
| Pemanggilan tool JavaScript / Qwen3 | Salinan terisolasi yang hanya mengubah alias menjadi `qwen3-0.6b` meminta tool cuaca dan menampilkan hasilnya, lalu keluar dengan kesalahan eksplisit baru karena jawaban kosong. |
| Pemanggilan tool JavaScript / Phi-4-mini | Salinan terisolasi yang hanya mengubah alias menjadi `phi-4-mini` dihentikan setelah pengunduhan modelnya tidak selesai dalam delapan menit. Pemanggilan tool tidak diuji. |
| Whisper JavaScript | Sampel bawaan menggunakan `openai-whisper-medium-generic-cpu:4`, mengembalikan teks untuk keenam berkas WAV, dan keluar dengan sukses. Rekaman terpanjang dibagi menjadi sembilan bagian; keluarannya mengandung bagian yang terlewat, dan akurasi transkrip secara keseluruhan tidak dinilai. |
| Web JavaScript | Backend bawaan awalnya gagal setelah terjadi kesalahan transport katalog; percobaan ulang memuat model CPU bawaan dan menyajikan UI bersama di Edge tanpa antarmuka grafis. Permintaan artikel mengembalikan HTTP 200 dan 724 catatan NDJSON yang valid, termasuk teks penulis yang dialirkan; lencana peneliti dan pemasaran mencapai `done`, sedangkan penulis tetap `running` dan editor `waiting`. Permintaan tidak selesai dalam sepuluh menit, sehingga siklus umpan balik evaluator tidak terverifikasi. |
| C# obrolan, RAG, dan agen | Penyiapan obrolan awal gagal saat SDK memilih model TensorRT RTX setelah pengunduhan penyedia CUDA gagal. Setelah penyiapan penyedia berhasil, perintah `chat`, `rag`, `agent` dan `multi` yang tidak diubah selesai dengan `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kualitas keluaran tidak dinilai secara sistematis. |
| C# web | Proses awal memilih varian TensorRT RTX setelah pengunduhan penyedia CUDA gagal; pemuatan model gagal karena pustaka CUDA tidak tersedia. Percobaan ulang berikutnya menyelesaikan penyiapan penyedia dan menyajikan UI di Edge tanpa antarmuka grafis. Permintaan artikel mengembalikan HTTP 200 dan 3.016 catatan NDJSON yang valid. Editor meminta revisi, yang memicu riset dan penulisan ulang, tetapi respons editor berikutnya tidak valid dan UI menampilkan kesalahan sementara keempat lencana tetap `done`. |
| C# pemanggilan tool | Pada proses berikutnya, penyiapan penyedia eksekusi dilaporkan berhasil dan model bawaan `qwen2.5-0.5b` diunduh, tetapi varian OpenVINO NPU yang dipilih gagal dimuat karena fungsi ONNX Runtime eksperimental tidak tersedia. Pemanggilan tool dan jawaban akhirnya tidak tercapai. |
| C# evaluasi | Setelah penyiapan penyedia eksekusi dilaporkan berhasil, model bawaan `phi-3.5-mini-instruct-trtrtx-gpu:2` menyelesaikan kedua kartu skor yang masing-masing berisi lima kasus. Skor gabungan baseline adalah 0.93 dan skor terspesialisasi 0.94; penilai model memberi skor 5/5 untuk kesepuluh jawaban. Skor otomatis ini tidak membuktikan kualitas jawaban. |
| C# Whisper | Model bawaan `whisper-medium` pengunduhan dan `openai-whisper-medium-cuda-gpu:3` pemuatan berhasil setelah penyiapan penyedia. Transkripsi gagal pada WAV pertama: runtime melaporkan `nvrtc64_120_0.dll` tidak tersedia dan kesalahan graf Flash Attention cuDNN. |
| Pembuat Part 10 | `onnxruntime-genai` 0.20.0 terpasang, tetapi bantuan pembuat gagal karena `onnx_ir` tidak tersedia. Pemasangan prasyarat pembuat dari sumber paket yang dikonfigurasi mengalami waktu habis TLS dan ketidakcocokan integritas paket. Percobaan ulang berikutnya kembali gagal dalam pemeriksaan integritas; pemeriksaan itu tidak dilewati. Konfigurasi model Hugging Face dapat diakses, tetapi konversi, pendaftaran cache, dan inferensi tidak dijalankan. |

### Tindak lanjut audio panjang Part 9

Proses bawaan Python dan JavaScript yang asli sama-sama menghilangkan bagian penting dari `zava-full-project-walkthrough.wav` meskipun mencetak kalimat terakhir. Pemeriksaan SDK Python 2.5.0 terpisah dengan batas durasi menggunakan varian model yang sama `openai-whisper-medium-generic-cpu:4` dan opsi bahasa Inggris pada segmen rekaman 30–60 detik. Hasilnya hanya `the`. Membagi interval yang sama menjadi dua permintaan berdurasi 15 detik mengembalikan jauh lebih banyak bagian dari susunan kata dalam teks referensi generator. Segmen tunggal ini tidak menetapkan ukuran bagian yang andal.

Sebelum proses A/B berikutnya, perbandingan menetapkan **recall kata berurutan** sebagai panjang subsekuens umum terpanjang dari token kata alfanumerik ASCII huruf kecil, dibagi jumlah token referensi dalam `samples/audio/generate_samples.py`. Ini mengabaikan kapitalisasi dan tanda baca, tetapi tidak menormalisasi angka yang diucapkan atau nama produk; metrik ini mengukur tumpang tindih kata, bukan makna atau akurasi faktual. Perubahan ke 15 detik mensyaratkan peningkatan sekurangnya 0.05 pada rerata enam berkas tanpa bobot di setiap jalur yang selesai, tanpa satu pun berkas turun lebih dari 0.02. Ini adalah pemeriksaan praktis, bukan jaminan statistik.

Salinan khusus sesi dari sampel Python, JavaScript, dan C# memproses keenam berkas WAV yang disertakan dalam repositori di Windows x64 dengan SDK 2.5.0, bahasa Inggris, dan `openai-whisper-medium-generic-cpu:4`, sekali dengan bagian 30 detik dan sekali dengan bagian 15 detik. Salinan menggunakan cache model khusus sesi; C# secara eksplisit memilih varian CPU dan melewati pengunduhan penyedia. Proses batch 15 detiknya mencapai berkas terakhir sebelum penghentian oleh pengaman lima menit; berkas tersebut diselesaikan secara terpisah dalam sesi baru dengan model dan ukuran bagian yang sama. Skor recall yang dibulatkan identik di ketiga jalur:

| Rekaman | 30 detik | 15 detik |
|---|---:|---:|
| Pertanyaan pelanggan | 1.000 | 1.000 |
| Panduan lengkap proyek | 0.717 | 0.752 |
| Ulasan produk | 0.926 | 0.543 |
| Perencanaan proyek | 0.876 | 0.570 |
| Panggilan dukungan | 0.988 | 0.988 |
| Penyiapan lokakarya | 0.940 | 0.933 |
| **Rerata tanpa bobot** | **0.908** | **0.798** |

Bagian yang lebih pendek meningkatkan skor berkas panjang, tetapi menurunkannya secara substansial untuk dua berkas lainnya, sehingga pemeriksaan yang telah ditetapkan sebelumnya gagal dan sampel tetap menggunakan bagian 30 detik. Ini merupakan satu kali proses untuk setiap setelan pada satu varian CPU, dengan berkas terakhir C# dijalankan secara terpisah; hasil ini tidak membuktikan kesetaraan umum, akurasi, atau penyebab bagian yang terlewat. Tinjau transkrip lengkap dengan membandingkannya terhadap rekaman.

### Perbandingan pengulangan Part 8

Satu evaluasi tambahan dengan model bawaan yang tidak diubah dijalankan secara berurutan di setiap jalur pada mesin Windows x64 yang sama, dengan set data, variasi prompt, versi SDK, dan varian model yang sama seperti proses selesai di atas. Python dan JavaScript menggunakan `Phi-3.5-mini-instruct-generic-cpu:2`; C# menggunakan `phi-3.5-mini-instruct-trtrtx-gpu:2`. Ketiga proses ulang selesai.

Sebelum proses ulang, pemeriksaan ini menetapkan toleransi penyaringan praktis pada skor yang ditampilkan dan dibulatkan: selisih absolut paling banyak 0.05 untuk skor gabungan, 0.10 untuk setiap skor aturan, dan satu poin untuk setiap skor penilai 1–5. Ambang gabungan merupakan pemeriksaan lima poin persentase; ambang aturan mengakomodasi sedikit perubahan pada cakupan kata kunci diskret, dan ambang penilai mengizinkan satu tingkat ordinal. Ini adalah pilihan perbandingan, bukan batas yang ditetapkan secara statistik atau jaminan kualitas.

| Jalur | Gabungan baseline: pertama → pengulangan | Gabungan terspesialisasi: pertama → pengulangan | Perbandingan per kasus |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Kesepuluh skor aturan, skor penilai, fraksi kata kunci, dan pemeriksaan panjang/serta istilah terlarang tidak berubah. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Kesepuluh skor aturan, skor penilai, fraksi kata kunci, dan pemeriksaan panjang/serta istilah terlarang tidak berubah. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Tujuh dari sepuluh skor aturan berubah; tiga di antaranya melampaui toleransi kasus 0.10. Kesepuluh skor penilai tetap 5/5, dan pemeriksaan panjang tidak berubah. Satu pemeriksaan istilah terlarang berubah dari gagal menjadi lulus. |

Untuk C#, skor aturan yang berubah adalah kasus baseline 2: 0.87 → 1.00, 3: 0.93 → 0.87, dan 4: 0.87 → 1.00; kasus terspesialisasi 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93, dan 4: 0.67 → 0.93. Perubahan istilah terlarang terjadi pada kasus terspesialisasi 4. Semua perubahan skor gabungan berada dalam ambang 0.05; C# variasi tingkat kasus melampaui ambang skor aturannya meskipun hasil agregat masih dalam batas. Sampel ini tidak menetapkan ambang kelulusan keseluruhan pada tingkat kasus.

Ini adalah pengamatan dari dua proses per jalur, bukan bukti bahwa hasil umumnya dapat direproduksi atau akurat secara faktual. Skor yang ditampilkan identik tidak membuktikan bahwa respons modelnya identik.

## Pemeriksaan dan keterbatasan

| Pemeriksaan | Hasil |
|---|---|
| `python -m unittest discover -s python/tests -v` | Lima belas pengujian terarah Python lulus, termasuk keluaran hasil tool dan penanganan jawaban kosong, penanganan kesalahan generator audio, penguraian penilai, pembagian WAV panjang, pembersihan aliran penulis, dan pembingkaian revisi orkestrator. |
| Pemeriksaan regresi editor Capstone | Dua pengujian Python, dua pengujian JavaScript, dan satu harness C# mencakup keputusan editor yang diterima, direvisi, dan cacat. Pengujian Python dan JavaScript juga mencakup peristiwa kesalahan pada jalur awal dan jalur revisi. Kedua proyek# capstone C dibangun dengan peringatan diperlakukan sebagai kesalahan. |
| Pemeriksaan regresi pembagian WAV | Sembilan pengujian lintas jalur yang dikonfigurasi lulus, termasuk header keenam berkas WAV yang disertakan, bagian kanonis dan berpadded, pelestarian PCM byte demi byte, serta penolakan masukan cacat di JavaScript dan C#. Proses khusus JavaScript lulus empat pengujian dan melewati lima kasus lintas jalur saat harness tidak dikonfigurasi. |
| Kompilasi Python | Seluruh 20 berkas Python sumber berbahasa Inggris yang dilacak berhasil dikompilasi menggunakan jalur keluaran pendek yang terisolasi. |
| Pemeriksaan cepat web Python | Dengan agen tiruan, klien pengujian FastAPI mengembalikan berkas UI bersama yang sesuai dan 30 catatan NDJSON valid untuk permintaan artikel dengan dua revisi. Pengujian ini tidak menjalankan model langsung atau peramban. |
| `node --test` pada pengujian pemanggilan tool dan evaluasi | Lima pengujian lulus pada instalasi SDK 2.5.0 yang terisolasi, termasuk regresi jawaban kosong yang ditambahkan; respons API dibuat tiruan. |
| Pemeriksaan dependensi JavaScript | Pemasangan sementara dari kedua manifes JavaScript menyelesaikan SDK 2.5.0 beserta batasan dependensi yang dideklarasikan. Kueri advisori untuk kedua graf dependensi hasil penyelesaian tidak melaporkan temuan; kelengkapan sumber advisori tidak diketahui. Tidak ada berkas lock repositori yang dibuat. |
| `node --check` | Seluruh 18 berkas JavaScript lulus pemeriksaan sintaks. Setelah payload native yang sesuai dipulihkan ke lingkungan sementara, pemeriksaan SDK terisolasi dan proses model tersimpan yang dipilih berhasil dimulai. |
| Pemeriksaan cepat web JavaScript | Salinan terisolasi dimulai dengan `node --no-warnings server.mjs` dan model tersimpan. Permintaan terbatas `POST /api/article` mengembalikan 200 dengan peristiwa alur kerja dan penulis parsial. Setelah perbaikan jalur, `GET /` dan `GET /app.js` mengembalikan 200 dan cocok dengan berkas UI bersama; POST tidak diulangi. |
| `dotnet build -warnaserror` | Kedua proyek capstone berhasil dipulihkan dan dibangun setelah pembaruan dependensi build. Proyek utama dipulihkan dan dibangun dengan Agent Framework 1.28.0 dan OpenAI 2.15.0. Versi 1.29.0 telah dipilih sebagai rilis stabil terbaru, tetapi tidak tersedia dari sumber yang dikonfigurasi (`NU1102`); perilaku runtime-nya tidak diverifikasi. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Perintah tidak melaporkan paket rentan berdasarkan sumber saat ini. Ini tidak membuktikan bahwa sumber tersebut berisi basis data advisori yang lengkap. |
| Build kompatibilitas proyek utama | Salinan proyek khusus sesi yang dibangun dengan katalog Bagian 2, cuplikan percakapan Bagian 5, dan cuplikan judul Bagian 6 menggunakan Agent Framework 1.28.0. Harness terpisah berhasil melewati 12 kasus parser penilai terhadap salinan ini. |
| C# pemeriksaan tanpa RID | Di Windows x64, salinan proyek khusus sesi dengan properti `RuntimeIdentifier` dihapus berhasil dibangun dengan peringatan diperlakukan sebagai kesalahan. Salinan itu kemudian menjalankan chat dengan model yang di-cache menggunakan SDK 2.5.0; ARM64 dan macOS belum diverifikasi. |
| Ruff | Sampel Python, pengujian, generator audio, dan API capstone berhasil melewati `ruff check` setelah sembilan temuan ditangani. |
| Dokumentasi | Pemeriksaan tautan lokal Markdown dan HTML, referensi gambar, serta jangkar lokal tidak menemukan kegagalan di antara 136 referensi. Setelah tautan platform diperbaiki, 58 URL publik dan jangkar yang dirujuknya merespons dengan sukses. Sembilan contoh lokal, tiga pengenal namespace XML, dan satu URL layanan paket dikecualikan. Pemeriksaan ini tidak mencakup setiap format tautan Markdown atau menjalankan setiap cuplikan. |
| Aset gambar dan audio | Semua 18 gambar yang dilacak berhasil diurai sebagai SVG atau lolos pemeriksaan CRC PNG dan aliran gambar. Keenam berkas WAV yang dilacak memiliki header yang dapat dibaca. Uji sementara di Windows menghasilkan enam berkas WAV dengan pyttsx3 2.99; skrip yang diperbarui secara terpisah menghasilkan dan memeriksa satu berkas WAV pendek, lalu melewatinya dengan benar pada proses kedua. |
| Mermaid CLI | Instalasi sementara dari manifest root dengan skrip dinonaktifkan berhasil merender diagram uji kecil menjadi SVG menggunakan peramban Edge lokal yang sudah tersedia. Repositori ini tidak memiliki berkas `.mmd` sumber yang dilacak. |
| Aset yang dihasilkan | Tidak ada berkas terjemahan, aset model, atau audio hasil generasi yang disertakan dalam commit penyegaran. |
| Skrip validasi NPU | `tests/validate-npu-workaround.tests.ps1` berhasil melewati kasus sukses dan kegagalan simulasi di Windows PowerShell dan PowerShell 7. Di Windows x64, pemeriksaan awal sebenarnya berhenti pada `NU1102` sebelum sampel dijalankan; eksekusi NPU belum terbukti. |

Permintaan Python Whisper tanpa pembagian pertama memotong rekaman berdurasi 34,9 detik. Dengan pembagian, rekaman berdurasi 251,8 detik mencapai kalimat terakhirnya. Ketiga track menghasilkan teks untuk keenam rekaman yang disertakan menggunakan salinan validasi `whisper-tiny` yang hanya menggunakan cache. Ini merupakan bukti cakupan yang meningkat, bukan pengujian kualitas transkripsi yang menyeluruh atau kesetaraan lintas bahasa. JavaScript dan C# sekarang menemukan chunk format dan data RIFF; Python menggunakan `wave` parser standar.

Untuk pemeriksaan enam berkas, perintahnya adalah `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` dan `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Salinan tersebut menggunakan direktori WAV yang disertakan dan model CPU yang di-cache, serta menolak pengunduhan model; konfigurasi default tidak diuji. Proses penemuan pengujian JavaScript penuh terhambat karena dependensi checkout tidak tersedia untuk dua pengujian lain; pengujian WAV dan editor yang ditargetkan berhasil. `whisper-medium` Pengujian evaluasi kini menerima skor JSON polos atau skor yang dapat diidentifikasi secara eksplisit dalam teks non-JSON, serta melaporkan jika penalaran tidak tersedia. Respons penilai tidak valid lainnya menghentikan proses, alih-alih menghasilkan skor default. Lab yang ditinjau menggunakan struktur lokakarya yang sudah ada dan menambahkan penjelasan serta peringatan yang terarah, tetapi seluruh daftar periksa penulisan untuk pemula—termasuk contoh kode bertahap dan pengantar bagian—belum diterapkan secara konsisten. Tinjauan pedagogis tambahan diperlukan sebelum menyatakan kepatuhan gaya secara penuh.

Sampel evaluasi kini menerima skor JSON polos atau skor yang dapat diidentifikasi secara eksplisit dalam teks non-JSON, serta melaporkan jika penalaran tidak tersedia. Respons penilai tidak valid lainnya menghentikan proses, alih-alih menghasilkan skor default. Lab yang ditinjau menggunakan struktur lokakarya yang sudah ada dan menambahkan penjelasan serta peringatan yang terarah, tetapi seluruh daftar periksa penulisan untuk pemula—termasuk contoh kode bertahap dan pengantar bagian—belum diterapkan secara konsisten. Tinjauan pedagogis tambahan diperlukan sebelum menyatakan kepatuhan gaya secara penuh.

## Status issue dan pull request

Kueri hanya-baca pada 2026-12-13 menghasilkan tiga issue terbuka, tidak ada pull request terbuka, dan tidak ada issue yang ditutup dalam 90 hari sebelumnya. Ketiga issue terbuka tidak memiliki label atau penanggung jawab; #7 tidak memiliki aktivitas selama lebih dari 60 hari. Rekomendasi di bawah ini bukan tindakan GitHub.

| Issue | Bagian / bahasa | Kategori | Tingkat keparahan | Status | Duplikat / hulu | Tindakan yang disarankan |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Perubahan API | Tinggi | Dikonfirmasi pada `origin/main`: dependensi 0.x dan impor yang dilaporkan masih ada. Cabang penyegaran memigrasikan sampel. | — | Tinjau migrasi sebelum memutuskan apakah akan menutupnya. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Instalasi / Windows ARM64 | Perangkat keras / penginstal | Tinggi | Kegagalan instalasi awal tidak berhasil direproduksi di ARM64. Aset rilis yang dilaporkan menghasilkan HTTP 200 pada permintaan HEAD. | Terkait dengan #30; kesetaraan yang mendasarinya belum dikonfirmasi. | Minta hasil instalasi ARM64 terbaru sebelum menentukan tindakan. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Instalasi / Windows x64 | Penginstal | Tinggi | Tangkapan layar asli menunjukkan 404. Aset rilis yang dilaporkan menghasilkan HTTP 200 pada permintaan HEAD; instalasi baru tidak dicoba. | Terkait dengan #29; arsitekturnya berbeda. | Minta hasil instalasi x64 terbaru sebelum menentukan tindakan. |

| PR | Judul | Jenis | CI | Konflik | Risiko | Tindakan yang disarankan |
|---|---|---|---|---|---|---|
| — | Tidak ada pull request terbuka yang ditemukan | — | — | — | — | Tidak perlu tindakan. |

Tidak ada label, komentar, penutupan, atau penggabungan yang dilakukan. Status issue di atas merupakan potret saat ini, bukan reproduksi menyeluruh.

## Temuan konten dan validasi

| ID | Area | Temuan | Kategori | Tingkat keparahan | Keputusan / bukti | Issue terkait |
|---|---|---|---|---|---|---|
| C1 | Bagian 8 / semua track | Keluaran penilai dapat menyebabkan Python mogok atau diam-diam menghasilkan skor default. | Sampel rusak | Sedang | Penguraian diperbaiki dan pengujian Python serta JavaScript yang terarah ditambahkan. Eksekusi dengan model default dan satu pengulangan berhasil menyelesaikan kedua kartu skor di ketiga track; eksekusi sebelumnya dengan model kecil berhenti karena keluaran penilai tidak valid. C# menunjukkan variasi per kasus pada pengulangan tersebut; reproduktibilitas yang lebih luas belum diverifikasi. | — |
| C2 | Bagian 10 | Repositori resep Olive yang ditautkan menghasilkan HTTP 404. | Tautan rusak | Rendah | Tautan diganti dengan dokumentasi Olive yang dapat diakses; panduan Microsoft Learn saat ini masih menautkan ke repositori yang tidak tersedia. Laporan ke upstream dapat dipertimbangkan, tetapi belum diajukan. | — |
| C3 | Skrip validasi NPU | Skrip menggunakan jalur checkout lokal yang di-hard-code dan menegaskan hasil perangkat, versi, serta eksekusi historis. | Skrip | Sedang | Jalur dan pelaporan diperbaiki, pemeriksaan awal build ditambahkan, dan indikator log diberi label sebagai hal yang belum konklusif. Eksekusi NPU sebenarnya masih terhambat. | — |
| C4 | C# / proyek utama | Agent Framework 1.29.0 tidak tersedia dari sumber paket yang dikonfigurasi. | Ketersediaan dependensi | Tinggi | Versi stabil 1.28.0 dipilih; proyek sebenarnya berhasil memulihkan dependensi dan dibangun, dan salinan dengan model yang di-cache menjalankan panggilan Agent Framework lengkap serta streaming. Versi yang lebih baru dan eksekusi dengan model default belum diverifikasi. | — |
| C5 | JavaScript / semua sampel dan capstone | Instalasi SDK dengan skrip dinonaktifkan tidak menyertakan seluruh payload runtime native yang diperlukan. | Lingkungan / instalasi SDK | Tinggi | Payload native yang cocok dipulihkan secara terpisah di lingkungan sementara; startup SDK 2.5.0 dan eksekusi terpilih dengan model yang di-cache berhasil. Instalasi default dan sampel lainnya belum diverifikasi. | — |
| C6 | Instalasi / Windows | 404 penginstal dilaporkan untuk ARM64 dan x64. | Model / instalasi runtime | Tinggi | Kedua URL aset historis menghasilkan HTTP 200 untuk HEAD; instalasi paket dan eksekusi ARM64 tidak diuji ulang. | #29, #30 |
| C7 | Bagian 12 / JavaScript | Server web menyelesaikan UI bersama di bawah `src` alih-alih di root capstone, sehingga permintaan statis menghasilkan 404. | Aplikasi rusak | Sedang | Jalur UI relatif diperbaiki; server terisolasi mengembalikan berkas HTML dan JavaScript yang sesuai. | — |
| C8 | Bagian 9 / generator audio | Skrip melaporkan penyelesaian yang berhasil meskipun berkas WAV hilang atau kosong. | Skrip rusak | Sedang | Kesalahan kini dipicu jika keluaran hilang atau kosong, mesin dihentikan saat terjadi kegagalan, dan pengujian terarah ditambahkan. | — |
| C9 | Bagian 9 / JavaScript | Transkripsi pendek menghasilkan teks yang dapat dibaca, tetapi tidak melaporkan durasi audio dengan SDK 1.2.4 dan 2.5.0. | SDK / perilaku API | Rendah | Bandingkan metadata durasi dengan kontrak SDK saat ini sebelum mempertimbangkan laporan ke upstream. | — |
| C10 | Bagian 7 dan 12 / Python | Notifikasi revisi berupa tuple dan larik evaluasi akhir tidak memiliki terminator baris, sehingga merusak pembingkaian NDJSON; peristiwa penyelesaian untuk revisi terakhir juga tidak disertakan. | Aplikasi rusak | Sedang | Pembingkaian dan peristiwa status akhir diperbaiki; pengujian terarah mencakup penerimaan, dua revisi, dan respons HTTP yang di-mock. Eksekusi langsung mengalirkan NDJSON yang valid, tetapi editor tidak tercapai dalam sepuluh menit. | — |
| C11 | Bagian 7 dan 12 / semua track | Keluaran editor yang tidak valid dianggap sebagai penerimaan, sehingga artikel yang belum ditinjau dapat tampak disetujui. | Aplikasi rusak | Tinggi | Tolak keputusan yang tidak valid atau tidak dikenali di Python, JavaScript, dan kedua# aplikasi C; backend web menghasilkan kesalahan. Pengujian offline terarah mencakup setiap track. | — |
| C12 | Bagian 9 / JavaScript dan C# | Pembagi mengasumsikan header WAV 44 byte, tetapi data audio di keenam rekaman yang disertakan dimulai pada byte 46. | Sampel rusak | Sedang | Chunk RIFF diurai dan frame PCM dipertahankan; pengujian lintas track membandingkan data chunk byte demi byte, dan salinan validasi dengan model yang di-cache mentranskripsikan keenam berkas. | — |
| C13 | Chat JavaScript native | Default `phi-3.5-mini` generasi gagal mengalokasikan cache konteks di Windows x64. | SDK / perilaku model | Tinggi | Panduan pemecahan masalah ditambahkan; batas keluaran yang lebih kecil tidak membuktikan adanya eksekusi default yang aman dan selesai. Reproduksi dan selidiki alokasi konteks sebelum mengajukan laporan ke upstream. | — |
| C14 | C# / penyedia eksekusi | Pemilihan penyedia dan model menyebabkan kegagalan inferensi. | SDK / pemilihan penyedia | Tinggi | Chat default dan startup web awalnya gagal setelah penyiapan penyedia CUDA gagal dan model TensorRT RTX dipilih; eksekusi evaluasi berikutnya berhasil setelah penyiapan penyedia. Varian tool-call OpenVINO NPU gagal karena fungsi runtime eksperimental tidak tersedia. Whisper CUDA default gagal saat inferensi karena NVRTC tidak tersedia dan terjadi kesalahan cuDNN. Pengunduhan varian CPU secara terisolasi gagal di seluruh delapan wilayah kandidat, sehingga tidak ada fallback yang ditambahkan. | — |
| C15 | Bagian 11 / semua track | Lab menginstruksikan peserta untuk membandingkan jawaban dengan hasil alat, tetapi sampel tidak menampilkan hasil yang dikembalikan. | Keluaran sampel | Sedang | Cetak setiap hasil alat yang disimulasikan sebelum jawaban akhir di ketiga track. Regresi keluaran Python dan JavaScript berhasil, eksekusi Python default menampilkan hasilnya, dan C# berhasil melewati build ketat; keluaran langsung C# belum diverifikasi. | — |
| C16 | Bagian 11 / semua track | Model dapat mengembalikan teks jawaban kosong setelah pemanggilan alat, sedangkan sampel melaporkan proses berhasil atau tidak menampilkan jawaban yang berguna. | Penanganan kesalahan sampel | Sedang | Laporkan jawaban langsung atau jawaban setelah pemanggilan alat yang kosong sebagai kesalahan. Pengujian Python dan JavaScript terarah mencakup kedua jalur, dan pemeriksaan langsung Qwen3 menjalankan kesalahan setelah pemanggilan alat di kedua track. C# berhasil melewati build ketat, tetapi jalur jawaban langsungnya belum diverifikasi. | — |
| C17 | Bagian 12 / UI bersama | Setelah kegagalan editor selama revisi# C, UI menampilkan kesalahan, tetapi keempat lencana agen tetap menunjukkan `done`. | Pelaporan status | Sedang | Peristiwa awal peneliti saat revisi ditambahkan di semua track, begitu pula peristiwa awal editor dalam alur revisi C# dan JavaScript. Aliran JavaScript deterministik yang berisi revisi lalu kesalahan di Edge menampilkan kesalahan dan membiarkan lencana editor dalam keadaan `running`bukan `error`. Penanganan keadaan kesalahan UI bersama dan regresi peramban yang berhasil masih belum tersedia. | — |
| C18 | Bagian 9 / audio panjang | Transkrip Python dan JavaScript default menghilangkan bagian penting meskipun mencapai kalimat terakhir. | Model / perilaku SDK | Tinggi | Perbandingan CPU enam berkas di tiga track menemukan bahwa chunk 15 detik meningkatkan skor satu berkas panjang, tetapi menurunkan dua skor lainnya secara signifikan. Chunk 30 detik dipertahankan dan panduan untuk peserta ditambahkan; penyebabnya, strategi pembagian yang andal, dan kesetaraan yang lebih luas belum diverifikasi. | — |

Issue historis yang diketahui 1–3 dan 5 menautkan ke laporan upstream yang ditutup sebagai selesai; penutupan tersebut tidak membuktikan bahwa SDK saat ini telah divalidasi pada perangkat keras Snapdragon. Paket SDK 2.5.0 saat ini menyertakan `net8.0`, `net9.0` dan `netstandard2.0` assembly. Issue Whisper JavaScript masih belum diverifikasi dan tidak memiliki tautan issue yang cocok dan terkonfirmasi.

## Tinjauan keamanan

Tinjauan privat yang terfokus memeriksa penyegaran dan batas repositori yang relevan. Tinjauan tersebut tidak menemukan adanya masalah yang dapat dieksploitasi dan secara khusus disebabkan oleh penyegaran. Pemindaian regex terhadap patch commit cabang tersebut tidak menemukan kecocokan untuk pola kunci privat, token, dan string koneksi yang diuji; konten biner dan format rahasia yang tidak dikenali tidak tercakup. Pemeriksaan riwayat sebelumnya mencakup 1.654 blob teks, tetapi melewati 611 blob biner dan dua blob berukuran lebih dari 2 MiB. Kedua pemeriksaan ini tidak menggantikan pemindaian rahasia khusus yang mencakup seluruh riwayat.

Kueri GitHub Advisory Database mencakup 359 versi unik dari lingkungan validasi Python lokal serta grafik dependensi npm dan NuGet yang di-cache. Hasilnya disimpan secara privat untuk ditinjau oleh pemelihara. Ini adalah potret versi yang terselesaikan, bukan audit atas setiap versi yang diizinkan oleh manifest atau semua dependensi khusus platform. Pengaturan keamanan repositori tidak dapat dipastikan.

## Referensi

- [Referensi Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Panduan migrasi Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Panduan audio native Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Panduan kompilasi model kustom Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Pembuat model ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Langkah selanjutnya yang disarankan

1. Validasi model default utama proyek C# # dan pertimbangkan rilis Agent Framework yang lebih baru setelah memeriksa catatan rilisnya.
2. Jalankan setiap sampel model default dan semua backend Zava di Windows dan macOS, termasuk streaming, revisi, evaluasi, transkripsi, dan kualitas hasil pemanggilan alat. Catat varian model dan perangkat keras yang digunakan.
3. Validasi alur konversi dan pendaftaran Qwen3 secara menyeluruh, atau ganti dengan resep terkini yang telah diverifikasi.
4. Periksa kembali masalah historis yang diketahui pada perangkat keras terkait. Selesaikan alur kerja masalah, pull request, dan keamanan privat secara terpisah sebelum menyatakan validasi seluruh repositori telah selesai.
5. Tambahkan alur kerja pull request tanpa model di Windows dan macOS yang memulihkan dependensi, mengompilasi dan memeriksa lint Python, menjalankan pengujian Python dan JavaScript yang terfokus, memeriksa sintaks JavaScript, serta membangun ketiga proyek C# #. Tambahkan uji dasar C# #.

## Daftar tindakan pengelola

- **Pull request:** Snapshot sebelumnya tidak menemukan pull request terbuka. Penyegaran kini telah dibuka sebagai ##31; tinjau kekurangan validasi yang tercantum sebelum menggabungkannya.
- **Masalah:** Minta pelapor ##29 dan ##30 untuk mencoba kembali instalasi masing-masing. Tinjau migrasi ##7 sebelum memutuskan apakah akan menutupnya. Tidak ada usulan penutupan atau penggabungan tanpa konfirmasi pengelola.
- **Hulu:** Panduan model kustom Microsoft Learn menautkan ke repositori resep Olive yang tidak tersedia. Laporkan tautan dokumentasi tersebut ke hulu setelah memastikan kanal yang sesuai; tidak ada masalah hulu yang diajukan.
- **Kesehatan komunitas dan keamanan:** Pertimbangkan panduan standar Microsoft `SECURITY.md` dan panduan kontribusi/. Pengaturan keamanan repositori belum dipastikan. Pengelola sebaiknya memverifikasi dan, jika sesuai, mengaktifkan peringatan serta pembaruan keamanan Dependabot, pemindaian rahasia dengan perlindungan push, dan CodeQL.
- **Rahasia:** Tidak tersedia pemindaian riwayat lengkap khusus untuk rahasia, sehingga tidak dapat disimpulkan apakah rotasi diperlukan.
- **Runtime dan model:** Selesaikan pengujian model default, terutama kasus alokasi native JavaScript dan pemilihan penyedia C# #; pengujian macOS dan NPU belum diverifikasi. Nilai versi Agent Framework yang lebih baru secara terpisah.

### Draf laporan hulu

Kandidat laporan hulu ini hanya berupa draf. Pastikan repositori yang tepat dan reproduksi perilakunya sebelum mengajukan laporan.

**Alokasi konteks JavaScript native**

> **Judul:** Chat native Phi-3.5 default mencoba mengalokasikan cache konteks berukuran besar
>
> Di Windows x64, SDK JavaScript Foundry Local 2.5.0 berhasil dimuat `Phi-3.5-mini-instruct-generic-cpu:2`, tetapi `ChatSession.processStreamingRequest()` gagal mengalokasikan cache key-value untuk konteks 131.072 token. Batas keluaran tidak menghasilkan eksekusi selesai yang terverifikasi. Mohon jelaskan cara membatasi alokasi konteks native dan apakah panjang konteks yang dilaporkan model memang diharapkan.

**Pemilihan model yang mempertimbangkan penyedia# C**

> **Judul:** Varian TensorRT RTX dipilih setelah penyiapan penyedia CUDA gagal
>
> Di Windows x64 dengan SDK Foundry Local C# # 2.5.0, pengunduhan penyedia CUDA gagal sementara penyedia lainnya berhasil didaftarkan. Pencarian default `phi-3.5-mini` memilih varian TensorRT RTX, yang kemudian gagal dimuat karena `onnxruntime-genai-cuda.dll` tidak ditemukan. Mohon jelaskan cara aplikasi sebaiknya memilih varian yang dapat digunakan setelah penyiapan penyedia hanya berhasil sebagian.

**Tautan dokumentasi model kustom**

> **Judul:** Panduan kompilasi model kustom menautkan ke resep Olive yang tidak tersedia
>
> Panduan kompilasi model kustom Foundry Local menautkan ke repositori resep Olive yang saat diperiksa menghasilkan HTTP 404. Mohon konfirmasikan lokasi resep terkini dan perbarui tautannya. Sebagai alternatif sementara, lokakarya tersebut menautkan ke dokumentasi Olive.

**Metadata durasi audio JavaScript**

> **Judul:** Perjelas metadata durasi yang dikembalikan oleh transkripsi audio native
>
> Dalam pemeriksaan cache saja di Windows x64 dengan SDK JavaScript Foundry Local 2.5.0 dan `whisper-tiny`, berkas WAV pendek menghasilkan teks transkripsi tanpa durasi audio yang teramati. Mohon konfirmasikan apakah metadata durasi memang diharapkan dan, jika ya, dokumentasikan cara mendapatkannya. Reproduksi dengan SDK terkini sebelum mengajukan laporan.

**Bagian audio panjang Whisper yang terlewat**

> **Judul:** Whisper medium mungkin melewatkan sebagian besar permintaan audio 30 detik
>
> Di Windows x64 dengan SDK Python 2.5.0 dan `openai-whisper-medium-generic-cpu:4`, interval 30–60 detik dari `zava-full-project-walkthrough.wav` lokakarya hanya menghasilkan `the` dengan opsi bahasa Inggris. Dua permintaan terpisah berdurasi 15 detik untuk interval yang sama menghasilkan jauh lebih banyak ucapan. Sampel Python dan JavaScript yang tidak dimodifikasi juga melewatkan bagian-bagian dalam keluaran lengkapnya. Mohon selidiki panjang permintaan yang diharapkan dan apakah perilaku ini khusus untuk varian model atau runtime. Ini adalah draf; tidak ada masalah hulu yang diajukan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->