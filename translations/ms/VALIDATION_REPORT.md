# Laporan pengesahan: SDK dan penyegaran kandungan

## Skop dan ringkasan

Laporan ini merangkumi bengkel Foundry Local sumber bahasa Inggeris, sampel dan sumber penggunaan. Laporan ini merekodkan semakan yang telah diselesaikan serta perkara yang tidak dapat disahkan. Terjemahan yang dijana tidak disertakan.

- Mengemas kini Python, JavaScript dan C# contoh SDK dan panduan bahasa Inggeris; terjemahan yang dijana tidak diedit.
- Pada Windows x64, beberapa contoh Python berjaya dijalankan menggunakan model kecil yang dicache. Penilaian model lalai menyelesaikan kedua-dua kad skor lima kes dalam ketiga-tiga trek; jawapan akhir panggilan alat Python dan JavaScript tidak tepat walaupun panggilan alat berjaya.
- Ujian regresi Python dan ujian panggilan alat berasaskan mock JavaScript berjaya. Ketiga-tiga projek C# berjaya melalui binaan ketat selepas Agent Framework 1.28.0 dipilih untuk projek utama. Pelaksanaan JavaScript terpencil menguji SDK, panggilan alat dan saluran paip Zava yang terhad dengan model yang dicache.
- macOS, Windows ARM64/NPU, penukaran model tersuai, liputan penuh model lalai dan keseluruhan saluran paip UI Zava masih belum disahkan.

## Persekitaran ujian

Pelaksanaan langsung yang diperhatikan menggunakan Windows x64 pada Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 dan Python SDK 2.5.0. Python Agent Framework ialah `1.0.0b261106`, dan OpenAI Python SDK ialah 2.54.0. Manifest bengkel yang dipasang membenarkan julat versi; inilah versi yang benar-benar diuji.

Wheel Python SDK 2.3.1, versi minimum dalam manifest, mengisytiharkan import audio yang digunakan oleh sampel Whisper. Semakan statik itu tidak membuktikan bahawa sampel boleh dijalankan dengan versi yang lebih lama ini.

Semakan JavaScript menggunakan Node.js 24.24.0 dan OpenAI JavaScript SDK 4.104.0. Pelaksanaan awal menggunakan Foundry Local JavaScript SDK 1.2.4. Semakan kemudian yang menggunakan cache sahaja menggunakan SDK 2.5.0 dengan ONNX Runtime 1.32.0 dan ONNX Runtime GenAI 0.20.0 yang dipulihkan secara berasingan dalam ruang kerja sementara sesi. Semakan binaan C# menggunakan .NET SDK 10.0.405.

Ujian sembang langsung Python terdahulu mengatasi alias model dan cache dalam memori untuk menggunakan model `qwen2.5-0.5b` CPU yang dicache. Fail sampel masih menggunakan alias yang didokumenkan sebagai lalai. Ujian Whisper yang berjaya menggunakan `whisper-tiny`, bukannya lalai sampel `whisper-medium`; percubaan model lalai yang kemudian direkodkan di bawah.

Pelaksanaan langsung C# menggunakan salinan setempat sesi bagi projek utama dengan kebergantungan yang sama seperti projek bengkel. Salinan itu menggunakan model `qwen2.5-0.5b` atau `whisper-tiny` CPU yang dicache, melangkau muat turun pembekal pelaksanaan dan gagal dan bukannya memuat turun model yang tiada. Ujian ini tidak mengesahkan alias lalai atau konfigurasi permulaan yang tidak diubah suai.

Pada salinan itu, `dotnet run --no-build --project <copy> -- <command>` berjaya ditamatkan untuk `chat`, `rag`, `agent`, `multi`, `toolcall` dan `whisper` (dengan `samples/audio/zava-customer-inquiry.wav` diluluskan secara jelas). Perintah `eval` terhenti apabila menerima JSON hakim yang tidak sah selepas enam hasil. Proses yang berjaya ditamatkan tidak membuktikan kualiti jawapan.

Konsol capstone C# juga diuji dalam salinan setempat sesi menggunakan model kecil yang dicache, dengan muat turun dan percubaan semula dilumpuhkan serta gesaan dan had token yang lebih pendek. Saluran paip selesai, tetapi artikel terpotong dan mengandungi dakwaan yang tidak tepat. Salinan itu dibina tanpa metadata SourceLink kerana ia berada di luar checkout Git; projek sebenar telah pun berjaya melalui binaan ketat.

Pelaksanaan langsung JavaScript menggunakan salinan terpencil dan salinan setempat bagi `qwen2.5-0.5b`. Untuk capstone, salinan tersebut menggantikan alias lalai dengan model CPU itu, memerlukan model yang telah dicache, melumpuhkan muat turun dan percubaan semula, serta memendekkan gesaan dan had token. Salinan web turut menggunakan port loopback sementara. Saluran paip CLI terhad diulang dengan SDK 2.5.0. Pelaksanaan ini tidak membuktikan tingkah laku model lalai, gelung maklum balas lengkap atau kualiti jawapan sepenuhnya.

## Inventori

Inventori ini merangkumi fail sumber bahasa Inggeris yang dijejak dan mengenal pasti ujian terfokus, bukannya liputan ujian yang menyeluruh. Tarikh komit terakhir merujuk kepada cabang ini. Terjemahan yang dijana dan imej terjemahan tidak disertakan.

| Laluan | Jenis | Bahasa/masa jalan | Fail kebergantungan | Ujian | Komit terakhir |
|---|---|---|---|---|---|
| `.gitignore` | Konfigurasi | Pelbagai | — | T/D | 2026-03-10 |
| `AGENTS.md` | Dokumentasi | Markdown/teks | — | T/D | 2026-12-13 |
| `CHANGELOG.md` | Dokumentasi | Markdown/teks | — | T/D | 2026-12-13 |
| `KNOWN-ISSUES.md` | Dokumentasi | Markdown/teks | — | T/D | 2026-12-13 |
| `LICENSE` | Dokumentasi | Markdown/teks | — | T/D | 2026-03-06 |
| `README.md` | Dokumentasi | Markdown/teks | — | T/D | 2026-12-13 |
| `VALIDATION_REPORT.md` | Dokumentasi | Markdown/teks | — | T/D | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/BasicChat.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/MultiAgent.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/Program.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-03-11 |
| `csharp/RagPipeline.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/SingleAgent.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/ToolCalling.cs` | Sampel | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Sampel | .NET | `csharp/csharp.csproj` | Terfokus | 2026-12-13 |
| `csharp/csharp.csproj` | Konfigurasi | .NET | `csharp/csharp.csproj` | Tidak | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Sumber | Imej | — | T/D | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Sumber | Imej | — | T/D | 2026-03-11 |
| `images/part1-architecture.png` | Sumber | Imej | — | T/D | 2026-03-06 |
| `images/part12-architecture.svg` | Sumber | Imej | — | T/D | 2026-03-11 |
| `images/part12-message-types.svg` | Sumber | Imej | — | T/D | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Sumber | Imej | — | T/D | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part5-agent-pattern.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part6-feedback-loop.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part6-shared-context.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part7-zava-architecture.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Sumber | Imej | — | T/D | 2026-03-08 |
| `images/tool-calling-flow.svg` | Sumber | Imej | — | T/D | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Sumber | Imej | — | T/D | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Sampel | Node.js | `javascript/package.json` | Terfokus | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Ujian | Node.js | `javascript/package.json` | T/D | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Sampel | Node.js | `javascript/package.json` | Terfokus | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Ujian | Node.js | `javascript/package.json` | T/D | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Sampel | Node.js | `javascript/package.json` | Terfokus | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Ujian | Node.js | — | T/D | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/foundry-local.mjs` | Sampel | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `javascript/package.json` | Konfigurasi | Node.js | `javascript/package.json` | Tidak | 2026-12-13 |
| `labs/part1-getting-started.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part10-custom-models.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part11-tool-calling.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part12-zava-ui.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Makmal | Markdown | — | T/D | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Makmal | Markdown | — | T/D | 2026-03-11 |
| `labs/part5-single-agents.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Makmal | Markdown | — | T/D | 2026-12-13 |
| `package.json` | Konfigurasi | Node.js | `package.json` | T/D | 2026-03-06 |
| `python/foundry-local-eval.py` | Sampel | Python | `python/requirements.txt` | Terfokus | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/foundry-local-rag.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Sampel | Python | `python/requirements.txt` | Terfokus | 2026-12-13 |
| `python/foundry-local-whisper.py` | Sampel | Python | `python/requirements.txt` | Terfokus | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/foundry-local.py` | Sampel | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/requirements.txt` | Konfigurasi | Python | `python/requirements.txt` | Tidak | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Ujian | Python | `python/requirements.txt` | T/D | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Ujian | Python | `python/requirements.txt` | T/D | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Ujian | Python | `python/requirements.txt` | T/D | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Ujian | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Ujian | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Ujian | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Sumber | Audio/dokumentasi | Lihat README audio | Tidak | 2026-03-11 |
| `samples/audio/generate_samples.py` | Skrip | Python | Lihat README audio | Fokus | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Sumber | Audio/dokumentasi | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Sumber | Audio/dokumentasi | Lihat README audio | Tidak | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Sumber | Audio/dokumentasi | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Sumber | Audio/dokumentasi | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Sumber | Audio/dokumentasi | Lihat README audio | Tidak | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Sumber | Audio/dokumentasi | Lihat README audio | Tidak | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Ujian | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Ujian | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Konfigurasi | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Ujian | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Skrip | PowerShell | — | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Aplikasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Konfigurasi | Python | `zava-creative-writer-local/src/api/requirements.txt` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Aplikasi | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Konfigurasi | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Aplikasi | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Konfigurasi | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokus | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Konfigurasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Fokus | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Aplikasi | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Tidak | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Ujian | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Ujian | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Ujian | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Ujian | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | UI | Pelayar | — | Tidak | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | UI | Pelayar | — | Tidak | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | UI | Pelayar | — | Tidak | 2026-03-11 |

Tiada `.github/` direktori, aliran kerja CI repositori, konfigurasi Dependabot, aliran kerja CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` atau `CONTRIBUTING.md` ditemui dalam checkout. Tetapan repositori dan ciri keselamatan peringkat organisasi tidak disahkan.

## Peta makmal kepada kod

| Bahagian | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Latihan CLI | Latihan CLI | Latihan CLI |
| 2–3: SDK dan sembang | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Ejen tunggal | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Berbilang ejen | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Projek kemuncak Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Penilaian | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Model tersuai | Perintah makmal dan contoh sebaris | Perintah makmal dan contoh sebaris | Perintah makmal dan contoh sebaris |
| 11: Panggilan alat | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: UI web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Rumusan | Ringkasan | Ringkasan | Ringkasan |

Bahagian 12 menggunakan fail yang dikongsi di bawah `zava-creative-writer-local/ui/`. Bahagian 9 menggunakan `samples/audio/`. Bahagian 1, 10 dan 13 tidak mempunyai fail contoh khusus bagi setiap bahasa. Fail yang dipetakan wujud; semakan ini tidak memastikan bahawa setiap cebisan kod telah dijalankan.

## Hasil mengikut bahagian dan landasan

| Bahagian | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Versi CLI, katalog dan perintah maklumat model diperhatikan pada Windows. Pelaksanaan model interaktif lalai tidak disemak semula. | CLI yang sama. | CLI yang sama. |
| 2–3: SDK dan sembang | Pengurus SDK, pemuatan model, titik akhir yang ditemui secara dinamik dan sembang penstriman berjalan dengan model kecil yang dicache. | Salinan contoh sembang natif SDK 2.5.0 yang hanya menggunakan cache menstrimkan respons. Alias lalai tidak diuji dalam pelaksanaan itu dan respons mengandungi kesilapan fakta. | Contoh sembang lalai berjalan dengan jayanya selepas penyedia dikonfigurasi. |
| 4: RAG | Contoh berjalan dengan model kecil yang dicache. Kualiti output tidak dinilai secara sistematik. | Salinan SDK 2.5.0 yang dihadkan berjalan dengan model yang dicache, tetapi menyertakan butiran pemasangan yang tiada dalam konteks yang diperoleh. | Contoh RAG lalai berjalan selepas penyedia dikonfigurasi; kualiti pembumian tidak dinilai secara sistematik. |
| 5–6: Ejen | Contoh ejen tunggal dan berbilang ejen berjalan dengan model kecil yang dicache. Respons lengkap dan respons penstriman Agent Framework diperhatikan; sesi dua giliran mengingati nama yang diberikan dalam giliran pertama. | Salinan SDK 2.5.0 yang dihadkan menyelesaikan panggilan ejen tunggal dan berbilang ejen dengan model yang dicache; output berbilang ejen dipendekkan. | Contoh ejen tunggal dan berbilang ejen lalai selesai selepas penyedia dikonfigurasi; kualiti output tidak dinilai secara sistematik. |
| 7: Projek kemuncak Zava | Ujian ejen olok-olok meliputi penerimaan dan dua pusingan semakan. Saluran paip API langsung sepenuhnya tidak dijalankan. | Salinan CLI model bercache yang dihadkan menyelesaikan penyelidikan, carian produk, penulisan dan penyuntingan dengan SDK 2.5.0. Tetapan lalai dan semakan tidak diuji. | Salinan konsol model bercache yang dihadkan menyelesaikan saluran paip. Artikelnya dipendekkan dan mengandungi ketidaktepatan; tetapan lalai dan semakan masih belum disahkan. |
| 8: Penilaian | Model lalai menyelesaikan kedua-dua kad skor lima kes. Pelaksanaan model kecil terdahulu terhenti selepas tujuh hasil akibat output penilai yang tidak sah. | Model lalai menyelesaikan kedua-dua kad skor lima kes. Pelaksanaan model kecil terdahulu yang dihadkan terhenti selepas satu hasil akibat output penilai yang tidak sah. | Selepas konfigurasi penyedia berjaya, model lalai menyelesaikan kedua-dua kad skor lima kes. Pelaksanaan model bercache terdahulu terhenti selepas enam hasil akibat output penilai yang tidak sah. |
| 9: Whisper | Lalai `whisper-medium` sampel memulangkan teks untuk kesemua enam fail WAV dengan pembahagian kepada cebisan, tetapi transkrip panjang mempunyai bahagian yang tertinggal. Ketepatan transkrip penuh tidak dinilai. | Lalai `whisper-medium` sampel memulangkan teks untuk kesemua enam fail WAV dengan pembahagian kepada cebisan, tetapi transkrip panjang mempunyai bahagian yang tertinggal. Ketepatan transkrip penuh tidak dinilai. | Salinan pengesahan yang memilih CPU `whisper-medium` mentranskripsikan kesemua enam fail dalam perbandingan di bawah. Varian CUDA lalai berjaya dimuatkan tetapi transkripsi gagal pada fail pertama kerana kebergantungan masa jalan tidak tersedia. |
| 10: Model tersuai | Penukaran, pendaftaran dan inferens Qwen3 tidak dijalankan. | Inferens model tersuai tidak dijalankan. | Inferens model tersuai tidak dijalankan. |
| 11: Panggilan alat | Model yang dicache meminta `get_weather`; jawapan akhirnya tersilap menyatakan bahawa terdapat ralat. | Ujian berasaskan olok-olok meliputi perbualan hasil alat dan jawapan langsung. Pelaksanaan SDK 2.5.0 dengan model bercache meminta `get_weather`, tetapi jawapan akhirnya tersilap menyatakan bahawa terdapat ralat. | Salinan pengesahan meminta `get_weather`, tetapi jawapan akhirnya tersilap menyatakan bahawa terdapat ralat. |
| 12: UI web | Pelaksanaan FastAPI lalai menstrimkan NDJSON yang sah dan teks penulis dalam Edge, tetapi tidak sampai ke editor dalam masa sepuluh minit. | Pelaksanaan web lalai menstrimkan NDJSON yang sah dan teks penulis dalam Edge, tetapi tidak sampai ke editor dalam masa sepuluh minit. | Pelaksanaan web lalai menstrimkan NDJSON yang sah dalam Edge dan mencapai semakan yang diminta editor. Respons editor seterusnya tidak sah dan UI memaparkan ralat; namun semua lencana kekal `done`. Penyelesaian yang berjaya belum disahkan. |

Bahagian 13 dan kandungan bengkel lain yang tidak diubah berada di luar skop semakan penyegaran terfokus ini. Status “tidak dijalankan” bukanlah keputusan lulus.

### Semakan tambahan dengan model lalai

Semakan ini dijalankan pada Windows x64 dengan muat turun model dan penyedia pelaksanaan dibenarkan. Hasil ini tidak mengesahkan keputusan pada platform atau perkakasan lain.

| Kawasan | Hasil yang diperhatikan |
|---|---|
| Sembang dan RAG Python | Sampel `phi-3.5-mini` sembang dan RAG yang didokumenkan menghasilkan respons. Output sembang yang dialihkan pada mulanya gagal akibat pengekodan konsol Windows; menetapkan `PYTHONUTF8=1` membolehkan sembang selesai. Kualiti respons RAG tidak dinilai secara sistematik. |
| Panggilan alat Python | Sampel lalai `qwen2.5-0.5b` meminta alat cuaca tetapi memberikan jawapan akhir yang salah. Salinan setempat sesi yang hanya mengubah gesaan meminta alat populasi dan memulangkan 8.8 juta. Output yang dialihkan memerlukan UTF-8. |
| Panggilan alat Python / Qwen3 | Salinan dalam memori yang menggunakan `qwen3-0.6b` meminta alat cuaca dan populasi untuk gesaan masing-masing. Kedua-duanya pada mulanya memulangkan jawapan akhir yang kosong. Pelaksanaan cuaca seterusnya dengan sampel yang dikemas kini memaparkan hasil alat dan keluar dengan ralat jawapan kosong yang dinyatakan secara jelas. |
| Panggilan alat Python / Phi-4-mini | Salinan dalam memori yang menggunakan `phi-4-mini` memuat turun dan memuatkan model, tetapi mengembalikan permintaan fungsi JSON berbentuk teks sebagai respons langsungnya, bukannya panggilan alat berstruktur. Alat itu tidak dilaksanakan. |
| Ejen Python dan FastAPI | Permulaan lalai awal gagal selepas ralat pengangkutan katalog, dengan laporan bahawa model yang dipilih tidak ditemui. Ini bukan bukti bahawa alias tersebut tidak wujud. Percubaan semula FastAPI kemudian memuatkan model lalai dan menyediakan UI bersama dalam Edge tanpa kepala. Permintaan artikel mengembalikan HTTP 200 dan 789 rekod NDJSON yang sah, termasuk teks penulis yang distrim; lencana penyelidik dan pemasaran mencapai `done`, manakala penulis kekal pada `running` dan editor `waiting`. Permintaan itu tidak selesai dalam masa sepuluh minit, jadi gelung maklum balas penilai tidak disahkan. |
| Whisper Python | Larian lalai pertama `whisper-medium` gagal selepas ralat pengangkutan katalog. Percubaan semula terkawal kemudian memuat turun model, mengembalikan teks untuk kesemua enam fail WAV dan keluar dengan jayanya; fail terpanjang dipecahkan kepada sembilan bahagian, tetapi outputnya meninggalkan petikan yang banyak. Ketepatan transkrip penuh tidak dinilai. |
| Penilaian Python | Selepas larian awal dihentikan akibat tekanan memori, larian terkawal bagi lalai `phi-3.5-mini` model CPU menyelesaikan kedua-dua kad skor lima kes. Skor gabungan garis dasar ialah 0.95 dan skor khusus ialah 0.97; hakim model memberikan semua sepuluh jawapan skor 5/5. Skor automatik ini tidak membuktikan kualiti jawapan. |
| Sembang JavaScript | Lalai `phi-3.5-mini` model dimuat turun dan dimuatkan, tetapi penjanaan natif gagal memperuntukkan cache nilai kunci untuk konteks model sebanyak 131,072 token. Percubaan semula dengan had output yang lebih kecil menghasilkan jawapan, tetapi dihentikan sebelum keluarannya disahkan apabila semakan serentak hampir menghabiskan memori yang tersedia. Satu lagi percubaan semula terkawal dihentikan apabila memori bebas jatuh di bawah ambang keselamatan. Had tersebut tidak disahkan sebagai penyelesaian. |
| Penilaian JavaScript | Lalai `phi-3.5-mini` model menyelesaikan kedua-dua kad skor lima kes. Skor gabungan garis dasar ialah 0.95 dan skor khusus ialah 0.97; hakim model memberikan semua sepuluh jawapan skor 5/5. Skor automatik ini tidak membuktikan kualiti jawapan. |
| Panggilan alat JavaScript | Sampel lalai `qwen2.5-0.5b` meminta alat cuaca dan memaparkan hasil simulasi, tetapi jawapan akhir tersilap mendakwa berlaku ralat. |
| Panggilan alat JavaScript / Qwen3 | Salinan terpencil yang hanya menukar alias kepada `qwen3-0.6b` meminta alat cuaca dan memaparkan hasilnya, kemudian keluar dengan ralat eksplisit baharu bagi jawapan kosong. |
| Panggilan alat JavaScript / Phi-4-mini | Salinan terpencil yang hanya menukar alias kepada `phi-4-mini` dihentikan selepas muat turun modelnya tidak selesai dalam masa lapan minit. Panggilan alat tidak diuji. |
| Whisper JavaScript | Sampel lalai menggunakan `openai-whisper-medium-generic-cpu:4`, mengembalikan teks untuk kesemua enam fail WAV dan keluar dengan jayanya. Rakaman terpanjang dipecahkan kepada sembilan bahagian; outputnya mengandungi petikan yang tertinggal, dan ketepatan transkrip penuh tidak dinilai. |
| Web JavaScript | Bahagian belakang lalai pada mulanya gagal selepas ralat pengangkutan katalog; percubaan semula memuatkan model CPU lalai dan menyediakan UI bersama dalam Edge tanpa kepala. Permintaan artikel mengembalikan HTTP 200 dan 724 rekod NDJSON yang sah, termasuk teks penulis yang distrim; lencana penyelidik dan pemasaran mencapai `done`, manakala penulis kekal pada `running` dan editor `waiting`. Permintaan itu tidak selesai dalam masa sepuluh minit, jadi gelung maklum balas penilai tidak disahkan. |
| C# sembang, RAG dan ejen | Persediaan sembang awal gagal apabila SDK memilih model TensorRT RTX selepas muat turun penyedia CUDA gagal. Selepas persediaan penyedia berjaya, arahan `chat`, `rag`, `agent` dan `multi` yang tidak diubah suai selesai dengan `phi-3.5-mini-instruct-trtrtx-gpu:2`. Kualiti output tidak dinilai secara sistematik. |
| C# web | Larian awal memilih varian TensorRT RTX selepas muat turun penyedia CUDA gagal; pemuatan model gagal kerana pustaka CUDA tiada. Percubaan semula kemudian menyelesaikan persediaan penyedia dan menyediakan UI dalam Edge tanpa kepala. Permintaan artikel mengembalikan HTTP 200 dan 3,016 rekod NDJSON yang sah. Editor meminta semakan, yang menjalankan semula penyelidikan dan penulisan, tetapi respons editor seterusnya tidak sah dan UI memaparkan ralat sementara keempat-empat lencana kekal `done`. |
| C# panggilan alat | Dalam larian kemudian, persediaan penyedia pelaksanaan dilaporkan berjaya dan lalai `qwen2.5-0.5b` dimuat turun, tetapi varian OpenVINO NPU yang dipilih gagal dimuatkan kerana fungsi percubaan ONNX Runtime tidak tersedia. Panggilan alat dan jawapan akhirnya tidak dicapai. |
| C# penilaian | Selepas persediaan penyedia pelaksanaan dilaporkan berjaya, lalai `phi-3.5-mini-instruct-trtrtx-gpu:2` model menyelesaikan kedua-dua kad skor lima kes. Skor gabungan garis dasar ialah 0.93 dan skor khusus ialah 0.94; hakim model memberikan semua sepuluh jawapan skor 5/5. Skor automatik ini tidak membuktikan kualiti jawapan. |
| C# Whisper | Lalai `whisper-medium` muat turun dan `openai-whisper-medium-cuda-gpu:3` pemuatan berjaya selepas persediaan penyedia. Transkripsi gagal pada fail WAV pertama: masa jalan melaporkan `nvrtc64_120_0.dll` tiada dan ralat graf Flash Attention cuDNN. |
| Pembina Bahagian 10 | `onnxruntime-genai` 0.20.0 dipasang, tetapi bantuan pembina gagal kerana `onnx_ir` tiada. Pemasangan prasyarat pembina daripada sumber pakej yang dikonfigurasi menemui tamat masa TLS dan ketidakpadanan integriti pakej. Satu percubaan semula berikutnya sekali lagi gagal dalam semakan integriti; semakan itu tidak dipintas. Konfigurasi model Hugging Face boleh dicapai, tetapi penukaran, pendaftaran cache dan inferens tidak dijalankan. |

### Susulan audio panjang Bahagian 9

Larian lalai Python dan JavaScript asal kedua-duanya meninggalkan petikan yang banyak daripada `zava-full-project-walkthrough.wav` walaupun mencetak ayat terakhir. Semakan SDK Python 2.5.0 yang berasingan dan terhad menggunakan varian model yang sama `openai-whisper-medium-generic-cpu:4` serta pilihan bahasa Inggeris pada segmen rakaman dari 30 hingga 60 saat. Semakan itu hanya mengembalikan `the`. Memecahkan selang yang sama kepada dua permintaan 15 saat mengembalikan lebih banyak perkataan daripada teks rujukan penjana. Segmen tunggal ini tidak menetapkan saiz bahagian yang boleh dipercayai.

Sebelum larian A/B berikutnya, perbandingan mentakrifkan **ingatan semula perkataan tersusun** sebagai jujukan sepunya terpanjang bagi token perkataan alfanumerik ASCII huruf kecil, dibahagikan dengan bilangan token rujukan dalam `samples/audio/generate_samples.py`. Kaedah ini mengabaikan huruf besar dan tanda baca tetapi tidak menormalkan nombor yang disebut atau nama produk; kaedah ini mengukur pertindihan perkataan, bukan makna atau ketepatan fakta. Perubahan kepada 15 saat memerlukan peningkatan sekurang-kurangnya 0.05 dalam min tidak berwajaran bagi enam fail dalam setiap trek yang selesai, tanpa mana-mana fail menurun lebih daripada 0.02. Ini ialah saringan praktikal, bukan jaminan statistik.

Salinan setempat sesi bagi sampel Python, JavaScript dan C# memproses enam fail WAV yang disertakan pada Windows x64 dengan SDK 2.5.0, bahasa Inggeris dan `openai-whisper-medium-generic-cpu:4`, sekali dengan bahagian 30 saat dan sekali dengan bahagian 15 saat. Salinan menggunakan cache model setempat sesi; C# memilih varian CPU secara eksplisit dan melangkau muat turun penyedia. Kelompok 15 saatnya mencapai fail terakhir sebelum pengawal lima minit menghentikannya; fail itu diselesaikan secara berasingan dalam sesi baharu dengan model dan saiz bahagian yang sama. Skor ingatan semula yang dibundarkan adalah sama bagi ketiga-tiga trek:

| Rakaman | 30 saat | 15 saat |
|---|---:|---:|
| Pertanyaan pelanggan | 1.000 | 1.000 |
| Panduan penuh projek | 0.717 | 0.752 |
| Ulasan produk | 0.926 | 0.543 |
| Perancangan projek | 0.876 | 0.570 |
| Panggilan sokongan | 0.988 | 0.988 |
| Persediaan bengkel | 0.940 | 0.933 |
| **Min tidak berwajaran** | **0.908** | **0.798** |

Bahagian yang lebih pendek meningkatkan skor bagi fail panjang tetapi mengurangkannya dengan ketara bagi dua fail lain, jadi saringan yang ditetapkan terlebih dahulu gagal dan sampel mengekalkan bahagian 30 saat. Ini ialah satu larian bagi setiap tetapan pada satu varian CPU, dengan fail terakhir C# dijalankan secara berasingan; ia tidak membuktikan kesetaraan umum, ketepatan atau punca petikan yang tertinggal. Semak transkrip penuh berdasarkan rakamannya.

### Perbandingan ulangan Bahagian 8

Satu lagi penilaian model lalai tanpa pengubahsuaian dijalankan secara berjujukan dalam setiap trek pada mesin Windows x64 yang sama, dengan set data, varian gesaan, versi SDK dan varian model yang sama seperti larian selesai di atas. Python dan JavaScript menggunakan `Phi-3.5-mini-instruct-generic-cpu:2`; C# menggunakan `phi-3.5-mini-instruct-trtrtx-gpu:2`. Ketiga-tiga ulangan selesai.

Sebelum ulangan, semakan ini mentakrifkan toleransi saringan praktikal pada skor yang dipaparkan dan dibundarkan: perbezaan mutlak paling banyak 0.05 bagi skor gabungan, 0.10 bagi setiap skor peraturan dan satu mata bagi setiap skor hakim 1–5. Ambang gabungan ialah saringan lima mata peratusan; ambang peraturan membolehkan sedikit perubahan dalam liputan kata kunci diskret, manakala ambang hakim membenarkan satu tahap ordinal. Ini ialah pilihan perbandingan, bukannya had yang ditetapkan secara statistik atau jaminan kualiti.

| Trek | Gabungan garis dasar: pertama → ulangan | Gabungan khusus: pertama → ulangan | Perbandingan setiap kes |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Kesemua sepuluh skor peraturan, skor hakim, pecahan kata kunci dan panjang/serta semakan istilah larangan tidak berubah. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Kesemua sepuluh skor peraturan, skor hakim, pecahan kata kunci dan panjang/serta semakan istilah larangan tidak berubah. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Tujuh daripada sepuluh skor peraturan berubah; tiga melebihi toleransi kes 0.10. Kesemua sepuluh skor hakim kekal 5/5, dan semakan panjang tidak berubah. Satu semakan istilah larangan berubah daripada gagal kepada lulus. |

Bagi C#, skor peraturan yang berubah ialah kes garis dasar 2: 0.87 → 1.00, 3: 0.93 → 0.87 dan 4: 0.87 → 1.00; kes khusus 1: 1.00 → 0.93, 2: 1.00 → 0.93, 3: 0.87 → 0.93 dan 4: 0.67 → 0.93. Perubahan istilah larangan berlaku dalam kes khusus 4. Semua perubahan skor gabungan berada dalam saringan 0.05;# variasi pada peringkat kes C melebihi saringan skor peraturannya walaupun skor agregat mematuhinya. Sampel tidak mentakrifkan ambang lulus keseluruhan bagi setiap kes.

Ini ialah pemerhatian daripada dua larian bagi setiap trek, bukan bukti kebolehulangan umum atau ketepatan fakta. Skor paparan yang sama tidak membuktikan respons model yang sama.

## Semakan dan batasan

| Semakan | Keputusan |
|---|---|
| `python -m unittest discover -s python/tests -v` | Lima belas ujian Python terfokus lulus, termasuk output hasil alat dan pengendalian jawapan kosong, pengendalian ralat penjana audio, penghuraian hakim, pembahagian WAV panjang, pembersihan strim penulis dan pembingkaian semakan oleh pengatur cara. |
| Semakan regresi editor projek capstone | Dua ujian Python, dua ujian JavaScript dan satu# harness meliputi keputusan editor yang diterima, disemak dan cacat format. Ujian Python dan JavaScript juga meliputi peristiwa ralat pada laluan awal dan laluan semakan. Kedua-dua projek capstone C# dibina dengan amaran sebagai ralat. |
| Semakan regresi pembahagian WAV | Sembilan ujian merentas trek yang dikonfigurasi lulus, termasuk pengepala enam fail WAV yang disertakan, bahagian kanonik dan berisi ruang tambahan, pemeliharaan PCM tepat bait demi bait serta penolakan input cacat format dalam JavaScript dan C#. Larian JavaScript sahaja lulus empat ujian dan melangkau lima kes merentas trek apabila harness tidak dikonfigurasi. |
| Penyusunan Python | Kesemua 20 fail Python sumber bahasa Inggeris yang dijejak berjaya disusun menggunakan laluan output pendek yang terasing. |
| Semakan asap web Python | Dengan ejen olok-olok, klien ujian FastAPI mengembalikan fail UI bersama yang sepadan dan 30 rekod NDJSON sah bagi permintaan artikel dengan dua semakan. Ujian ini tidak menggunakan model langsung atau pelayar. |
| `node --test` pada ujian panggilan alat dan penilaian | Lima ujian lulus terhadap pemasangan SDK 2.5.0 yang terasing, termasuk regresi jawapan kosong yang ditambah; respons API adalah olok-olok. |
| Semakan kebergantungan JavaScript | Pemasangan sementara bagi kedua-dua manifes JavaScript menyelesaikan SDK 2.5.0 dan kekangan kebergantungan yang diisytiharkan. Pertanyaan nasihat keselamatan bagi kedua-dua graf kebergantungan yang diselesaikan tidak melaporkan sebarang dapatan; kelengkapan sumber nasihat tidak diketahui. Tiada fail kunci repositori dijana. |
| `node --check` | Kesemua 18 fail JavaScript lulus semakan sintaks. Selepas muatan natif yang sepadan dipulihkan ke ruang sementara, siasatan SDK terasing dan larian model cache terpilih bermula dengan jayanya. |
| Semakan asap web JavaScript | Salinan terasing bermula dengan `node --no-warnings server.mjs` dan model cache. Permintaan terhad `POST /api/article` mengembalikan 200 dengan peristiwa saluran paip dan penulis separa. Selepas pembaikan laluan, `GET /` dan `GET /app.js` mengembalikan 200 dan sepadan dengan fail UI bersama; POST tidak diulang. |
| `dotnet build -warnaserror` | Kedua-dua projek capstone dipulihkan dan dibina selepas kemas kini kebergantungan binaan. Projek utama dipulihkan dan dibina dengan Agent Framework 1.28.0 dan OpenAI 2.15.0. Versi 1.29.0 telah dipilih sebagai keluaran stabil terkini tetapi tidak tersedia daripada sumber yang dikonfigurasi (`NU1102`); tingkah laku masa jalannya tidak disahkan. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Perintah tersebut tidak melaporkan sebarang pakej yang terdedah berdasarkan sumber semasa. Ini tidak membuktikan bahawa sumber tersebut mengandungi pangkalan data nasihat yang lengkap. |
| Binaan keserasian projek utama | Salinan setempat sesi yang dibina menggunakan katalog Bahagian 2, petikan perbualan Bahagian 5 dan petikan tajuk Bahagian 6 dengan Agent Framework 1.28.0. Harness berasingan lulus 12 kes penghurai penilai terhadap salinan ini. |
| Pemeriksaan# tanpa RID | Pada Windows x64, salinan projek setempat sesi dengan sifat `RuntimeIdentifier` dialih keluar berjaya dibina dengan amaran sebagai ralat. Kemudian, ia menjalankan sembang model cache dengan SDK 2.5.0; ARM64 dan macOS masih belum disahkan. |
| Ruff | Sampel Python, ujian, penjana audio dan API projek akhir lulus `ruff check` selepas sembilan dapatan diselesaikan. |
| Dokumentasi | Pemeriksaan pautan Markdown dan HTML setempat, rujukan imej serta sauh setempat tidak menemukan kegagalan dalam kalangan 136 rujukan. Selepas pautan platform dibetulkan, 58 URL awam dan sauh yang dirujuknya memberikan respons yang berjaya. Sembilan contoh setempat, tiga pengecam ruang nama XML dan satu URL perkhidmatan pakej dikecualikan. Pemeriksaan ini tidak meliputi setiap format pautan Markdown atau melaksanakan setiap petikan. |
| Aset imej dan audio | Kesemua 18 imej yang dijejak berjaya dihuraikan sebagai SVG atau lulus pemeriksaan CRC PNG dan strim imej. Kesemua enam fail WAV yang dijejak mempunyai pengepala yang boleh dibaca. Ujian sementara Windows menjana enam fail WAV dengan pyttsx3 2.99; skrip yang dikemas kini secara berasingan menjana dan menyemak satu fail WAV pendek, dan melangkauinya dengan betul pada larian kedua. |
| Mermaid CLI | Pemasangan sementara manifes akar dengan skrip dinyahdayakan memaparkan rajah ujian kecil kepada SVG menggunakan pelayar Edge setempat yang sedia ada. Repositori ini tidak mempunyai fail sumber `.mmd` yang dijejak. |
| Aset yang dijana | Tiada fail terjemahan, aset model atau audio yang dijana disertakan dalam komit penyegaran. |
| Skrip pengesahan NPU | `tests/validate-npu-workaround.tests.ps1` lulus dengan kes kejayaan dan kegagalan simulasi dalam Windows PowerShell dan PowerShell 7. Pada Windows x64, prapemeriksaan sebenar terhenti pada `NU1102` sebelum sampel dijalankan; pelaksanaan NPU tidak dapat dipastikan. |

Permintaan Whisper Python tanpa pembahagian pertama memotong rakaman sepanjang 34.9 saat. Dengan pembahagian, rakaman sepanjang 251.8 saat mencapai ayat terakhirnya. Ketiga-tiga trek memulangkan teks untuk kesemua enam rakaman yang digabungkan menggunakan salinan pengesahan `whisper-tiny` cache sahaja. Ini merupakan bukti liputan yang lebih baik, bukannya ujian lengkap kualiti transkripsi atau kesejajaran merentas bahasa. JavaScript dan C# kini mencari cebisan format dan data RIFF; Python menggunakan penghurai standard `wave` .

Untuk pemeriksaan enam fail, perintah yang digunakan ialah `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` dan `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Salinan tersebut menggunakan direktori WAV yang digabungkan dan model CPU cache, serta menolak muat turun model; salinan itu tidak menguji `whisper-medium` konfigurasi lalai. Penemuan ujian JavaScript penuh terhalang oleh kebergantungan checkout yang tiada dalam dua ujian lain; ujian WAV dan editor yang disasarkan lulus.

Sampel penilaian kini menerima skor JSON tanpa pembalut atau skor dalam teks bukan JSON yang boleh dikenal pasti secara jelas, dan melaporkan apabila penaakulan tiada. Respons penilai tidak sah yang lain menghentikan larian dan bukannya menjana skor lalai. Makmal yang disemak menggunakan struktur bengkel sedia ada dan menambah penerangan serta peringatan yang disasarkan, tetapi senarai semak penulisan untuk pemula yang lengkap—termasuk contoh kod berperingkat dan pengenalan bahagian—tidak dipenuhi secara seragam. Semakan pedagogi tambahan diperlukan sebelum pematuhan penuh terhadap gaya boleh didakwa.

## Status isu dan permintaan tarik

Pertanyaan baca sahaja pada 2026-12-13 memulangkan tiga isu terbuka, tiada permintaan tarik terbuka dan tiada isu yang ditutup dalam 90 hari sebelumnya. Ketiga-tiga isu terbuka tidak mempunyai label atau penerima tugasan; #7 tidak mempunyai aktiviti selama lebih daripada 60 hari. Saranan di bawah bukan tindakan GitHub.

| Isu | Bahagian / bahasa | Kategori | Keterukan | Status | Pendua / huluan | Tindakan yang disyorkan |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK | SDK/Perubahan API | Tinggi | Disahkan berbanding `origin/main`: kebergantungan dan import 0.x yang dilaporkan masih wujud. Cawangan penyegaran memindahkan sampel. | — | Semak pemindahan sebelum memutuskan sama ada untuk menutupnya. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Pemasangan / Windows ARM64 | Perkakasan / pemasang | Tinggi | Kegagalan pemasangan asal tidak dapat dihasilkan semula pada ARM64. Aset keluaran yang dilaporkan memberikan HTTP 200 untuk permintaan HEAD. | Berkaitan dengan #30; kesetaraan asas belum disahkan. | Minta hasil pemasangan ARM64 yang terkini sebelum membuat keputusan. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Pemasangan / Windows x64 | Pemasang | Tinggi | Tangkapan skrin asal menunjukkan 404. Aset keluaran yang dilaporkan memberikan HTTP 200 untuk permintaan HEAD; pemasangan baharu tidak dicuba. | Berkaitan dengan #29; seni bina berbeza. | Minta hasil pemasangan x64 yang terkini sebelum membuat keputusan. |

| PR | Tajuk | Jenis | CI | Konflik | Risiko | Tindakan yang disyorkan |
|---|---|---|---|---|---|---|
| — | Tiada permintaan tarik terbuka dipulangkan | — | — | — | — | Tiada tindakan. |

Tiada label, komen, penutupan atau penggabungan dilakukan. Status isu di atas ialah gambaran semasa, bukannya penghasilan semula yang menyeluruh.

## Dapatan kandungan dan pengesahan

| ID | Kawasan | Dapatan | Kategori | Keterukan | Keputusan / bukti | Isu berkaitan |
|---|---|---|---|---|---|---|
| C1 | Bahagian 8 / semua trek | Output penilai boleh menyebabkan Python ranap atau menghasilkan skor lalai secara senyap. | Sampel rosak | Sederhana | Penghuraian dibetulkan dan ujian Python serta JavaScript yang disasarkan ditambah. Larian model lalai dan satu larian ulangan melengkapkan kedua-dua kad skor dalam ketiga-tiga trek; larian model kecil terdahulu terhenti akibat output penilai yang tidak sah. C# menunjukkan variasi pada peringkat kes dalam larian ulangan; kebolehulangan yang lebih luas masih belum disahkan. | — |
| C2 | Bahagian 10 | Repositori resipi Olive yang dipautkan memulangkan HTTP 404. | Pautan rosak | Rendah | Pautan digantikan dengan dokumentasi Olive yang boleh dicapai; panduan Microsoft Learn semasa masih memautkan repositori yang tidak tersedia. Laporan kepada huluan ialah calon, tetapi belum difailkan. | — |
| C3 | Skrip pengesahan NPU | Skrip menggunakan laluan checkout setempat yang dikodkan keras dan mengesahkan hasil peranti, versi serta pelaksanaan yang bersejarah. | Skrip | Sederhana | Laluan dan pelaporan dibetulkan, prapemeriksaan binaan ditambah, dan penunjuk log dilabelkan sebagai tidak konklusif. Larian NPU sebenar masih terhalang. | — |
| C4 | C# / projek utama | Agent Framework 1.29.0 tidak tersedia daripada sumber pakej yang dikonfigurasikan. | Ketersediaan kebergantungan | Tinggi | Versi stabil 1.28.0 dipilih; projek sebenar berjaya memulihkan kebergantungan dan dibina, manakala salinan model cache menguji panggilan Agent Framework lengkap dan penstriman. Keluaran yang lebih baharu dan larian model lalai masih belum disahkan. | — |
| C5 | JavaScript / semua sampel dan projek akhir | Pemasangan SDK tanpa skrip tidak mengandungi muatan masa jalan natif yang lengkap. | Persekitaran / Pemasangan SDK | Tinggi | Muatan natif yang sepadan dipulihkan secara berasingan dalam persekitaran sementara; permulaan SDK 2.5.0 dan larian model cache terpilih berjaya. Pemasangan lalai dan sampel yang selebihnya masih belum disahkan. | — |
| C6 | Pemasangan / Windows | Ralat 404 pemasang dilaporkan untuk ARM64 dan x64. | Model / pemasangan masa jalan | Tinggi | Kedua-dua URL aset bersejarah memberikan HTTP 200 kepada HEAD; pemasangan pakej dan pelaksanaan ARM64 tidak diuji semula. | #29, #30 |
| C7 | Bahagian 12 / JavaScript | Pelayan web menyelesaikan UI kongsi di bawah `src` bukannya akar projek akhir, maka permintaan statik memulangkan 404. | Aplikasi rosak | Sederhana | Laluan UI relatif dibetulkan; pelayan terpencil memulangkan fail HTML dan JavaScript yang sepadan. | — |
| C8 | Bahagian 9 / penjana audio | Skrip melaporkan bahawa proses berjaya diselesaikan walaupun fail WAV tiada atau kosong. | Skrip rosak | Sederhana | Ralat dibangkitkan apabila output tiada atau kosong, enjin dihentikan sekiranya berlaku kegagalan dan ujian yang disasarkan ditambah. | — |
| C9 | Bahagian 9 / JavaScript | Transkripsi pendek memulangkan teks yang boleh dibaca tetapi tidak melaporkan tempoh audio dengan SDK 1.2.4 dan 2.5.0. | SDK / Tingkah laku API | Rendah | Bandingkan metadata tempoh dengan kontrak SDK semasa sebelum mempertimbangkan laporan kepada huluan. | — |
| C10 | Bahagian 7 dan 12 / Python | Pemberitahuan semakan ialah tupel dan tatasusunan penilaian akhir tidak mempunyai penamat baris, lalu mematahkan pembingkaian NDJSON; peristiwa penyiapan semakan terakhir juga tertinggal. | Aplikasi rosak | Sederhana | Pembingkaian dan peristiwa status akhir dibetulkan; ujian yang disasarkan meliputi penerimaan, dua semakan dan respons HTTP olok-olok. Larian langsung menstrim NDJSON yang sah tetapi tidak mencapai editor dalam masa sepuluh minit. | — |
| C11 | Bahagian 7 dan 12 / semua trek | Output editor yang tidak sah dianggap sebagai penerimaan, lalu membolehkan artikel yang belum disemak kelihatan diluluskan. | Aplikasi rosak | Tinggi | Tolak keputusan yang tidak sah atau tidak dikenali dalam Python, JavaScript dan kedua-dua aplikasi C# ; bahagian belakang web mengeluarkan ralat. Ujian luar talian yang disasarkan meliputi setiap trek. | — |
| C12 | Bahagian 9 / JavaScript dan C# | Pembahagi mengandaikan pengepala WAV 44 bait, tetapi audio bagi kesemua enam rakaman yang digabungkan bermula pada bait 46. | Sampel rosak | Sederhana | Huraikan cebisan RIFF dan kekalkan bingkai PCM; ujian merentas trek membandingkan data cebisan bait demi bait dan salinan pengesahan model cache mentranskripsi kesemua enam fail. | — |
| C13 | Sembang JavaScript natif | Lalai `phi-3.5-mini` penjanaan gagal memperuntukkan cache konteks pada Windows x64. | SDK / tingkah laku model | Tinggi | Panduan penyelesaian masalah ditambah; had output yang lebih kecil tidak membuktikan larian lalai yang selamat dan lengkap. Hasilkan semula dan siasat peruntukan konteks sebelum memfailkan laporan kepada huluan. | — |
| C14 | C# / pembekal pelaksanaan | Pemilihan pembekal dan model menyebabkan inferens gagal. | SDK / pemilihan pembekal | Tinggi | Sembang lalai dan permulaan web pada mulanya gagal selepas persediaan pembekal CUDA gagal dan model TensorRT RTX dipilih; larian penilaian kemudian berjaya selepas persediaan pembekal. Varian OpenVINO NPU panggilan alat gagal kerana fungsi masa jalan percubaan tidak tersedia. Whisper CUDA lalai gagal semasa inferens dengan NVRTC yang tiada dan ralat cuDNN. Muat turun varian CPU terpencil gagal merentas kesemua lapan rantau calon, maka tiada sandaran ditambah. | — |
| C15 | Bahagian 11 / semua trek | Makmal mengarahkan pelajar membandingkan jawapan dengan hasil alat, tetapi sampel tidak memaparkan hasil yang dipulangkan. | Output sampel | Sederhana | Cetak setiap hasil alat simulasi sebelum jawapan akhir dalam ketiga-tiga trek. Regresi output Python dan JavaScript lulus, larian Python lalai memaparkan hasil tersebut, dan C# lulus binaan ketat; output langsung C# masih belum disahkan. | — |
| C16 | Bahagian 11 / semua trek | Model boleh memulangkan teks jawapan kosong selepas panggilan alat, sedangkan sampel melaporkan proses berjaya atau tidak memaparkan jawapan yang berguna. | Pengendalian ralat sampel | Sederhana | Laporkan jawapan langsung atau selepas penggunaan alat yang kosong sebagai ralat. Ujian Python dan JavaScript yang disasarkan meliputi kedua-dua laluan, dan pemeriksaan Qwen3 langsung menguji ralat selepas penggunaan alat dalam kedua-dua trek. C# lulus binaan ketat tetapi laluan jawapan langsungnya masih belum disahkan. | — |
| C17 | Bahagian 12 / UI kongsi | Selepas kegagalan editor semasa semakan# C, UI memaparkan ralat tetapi keempat-empat lencana ejen masih menunjukkan `done`. | Pelaporan status | Sederhana | Peristiwa permulaan penyelidik ditambah semasa semakan dalam semua trek dan peristiwa permulaan editor ditambah dalam aliran semakan C# dan JavaScript. Strim JavaScript deterministik yang menjalankan semakan kemudian ralat dalam Edge memaparkan ralat itu dan membiarkan lencana editor `running`, bukan `error`. Pengendalian keadaan ralat UI kongsi dan regresi pelayar yang lulus masih belum diselesaikan. | — |
| C18 | Bahagian 9 / audio panjang | Transkrip Python dan JavaScript lalai meninggalkan bahagian penting walaupun mencapai ayat terakhir. | Model / tingkah laku SDK | Tinggi | Perbandingan CPU enam fail dan tiga trek mendapati cebisan 15 saat meningkatkan skor satu fail panjang tetapi mengurangkan skor dua fail lain dengan ketara. Cebisan 30 saat dikekalkan dan panduan untuk pelajar ditambah; punca masalah, strategi pembahagian yang boleh diharap dan kesejajaran yang lebih luas masih belum disahkan. | — |

Isu yang diketahui secara bersejarah 1–3 dan 5 memaut kepada laporan huluan yang ditutup sebagai selesai; penutupan tersebut tidak membuktikan bahawa SDK semasa telah disahkan pada perkakasan Snapdragon. Pakej SDK 2.5.0 semasa merangkumi `net8.0`, `net9.0` dan `netstandard2.0` assembly. Isu Whisper JavaScript masih belum disahkan dan tiada pautan isu sepadan yang disahkan.

## Semakan keselamatan

Semakan tertumpu dan sulit meneliti penyegaran serta sempadan repositori yang berkaitan. Semakan itu tidak mengenal pasti isu khusus penyegaran yang boleh dieksploitasi. Imbasan regex bagi tampalan komit cawangan tidak menemukan padanan untuk corak kunci peribadi, token dan rentetan sambungan yang diuji; kandungan binari dan format rahsia yang tidak dikenali tidak diliputi. Semakan sejarah terdahulu meliputi 1,654 blob teks tetapi melangkau 611 blob binari dan dua blob yang melebihi 2 MiB. Kedua-dua pemeriksaan ini tidak menggantikan imbasan rahsia khusus terhadap sejarah penuh.

Pertanyaan Pangkalan Data Nasihat GitHub meliputi 359 versi berbeza daripada persekitaran pengesahan Python setempat serta graf kebergantungan npm dan NuGet yang dicache. Hasilnya disimpan secara sulit untuk semakan penyelenggara. Ini ialah gambaran versi yang telah diselesaikan, bukannya audit bagi setiap versi yang dibenarkan oleh manifes atau semua kebergantungan khusus platform. Tetapan keselamatan repositori tidak dapat dipastikan.

## Rujukan

- [Rujukan SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Panduan migrasi SDK Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Panduan audio natif Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Panduan penyusunan model tersuai Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Pembina model ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Langkah seterusnya yang disyorkan

1. Sahkan projek C utama# model lalai dan pertimbangkan keluaran Agent Framework yang lebih baharu selepas menyemak nota keluarannya.
2. Jalankan setiap sampel model lalai dan semua bahagian belakang Zava pada Windows dan macOS, termasuk penstriman, semakan, penilaian, transkripsi dan kualiti hasil panggilan alat. Catat varian model dan perkakasan.
3. Sahkan keseluruhan proses penukaran dan pendaftaran Qwen3, atau gantikannya dengan resipi semasa yang telah disahkan.
4. Semak semula isu yang diketahui secara sejarah pada perkakasan yang berkaitan. Selesaikan aliran kerja isu, permintaan tarik dan keselamatan persendirian yang berasingan sebelum mendakwa pengesahan seluruh repositori.
5. Tambahkan aliran kerja permintaan tarik yang tidak memerlukan model pada Windows dan macOS, yang memulihkan kebergantungan, menyusun dan menjalankan lint pada Python, menjalankan ujian Python dan JavaScript yang disasarkan, menyemak sintaks JavaScript, serta membina ketiga-tiga projek C# projek C# ujian asap.

## Senarai tindakan penyelenggara

- **Permintaan tarik:** Snapshot terdahulu tidak menemukan permintaan tarik terbuka. Penyegaran kini dibuka sebagai #31; semak jurang pengesahan yang disenaraikan sebelum penggabungan.
- **Isu:** Minta pelapor bagi #29 dan #30 mencuba semula pemasangan masing-masing. Semak penghijrahan #7 sebelum memutuskan sama ada hendak menutupnya. Tiada penutupan atau penggabungan dicadangkan tanpa pengesahan penyelenggara.
- **Hulu:** Panduan model tersuai Microsoft Learn memaut ke repositori resipi Olive yang tidak tersedia. Laporkan pautan dokumentasi itu kepada pihak hulu selepas mengesahkan saluran yang sesuai; tiada isu hulu difailkan.
- **Kesihatan komuniti dan keselamatan:** Pertimbangkan panduan standard Microsoft `SECURITY.md` dan panduan sokongan/sumbangan. Tetapan keselamatan repositori belum dipastikan. Penyelenggara harus mengesahkan dan, jika sesuai, mendayakan amaran dan kemas kini keselamatan Dependabot, pengimbasan rahsia dengan perlindungan tolakan, serta CodeQL.
- **Rahsia:** Tiada imbasan rahsia khusus yang merangkumi keseluruhan sejarah tersedia, jadi tiada kesimpulan tentang penggiliran boleh dibuat.
- **Persekitaran masa jalan dan model:** Selesaikan pelaksanaan model lalai, khususnya kes peruntukan JavaScript natif dan pemilihan pembekal C# ; pelaksanaan macOS dan NPU masih belum disahkan. Nilai versi Agent Framework yang lebih baharu secara berasingan.

### Draf laporan hulu

Calon laporan hulu ini hanyalah draf. Sahkan repositori yang betul dan hasilkan semula tingkah laku tersebut sebelum memfailkannya.

**Peruntukan konteks JavaScript natif**

> **Tajuk:** Percubaan sembang natif Phi-3.5 lalai membuat peruntukan cache konteks yang besar
>
> Pada Windows x64, Foundry Local JavaScript SDK 2.5.0 memuatkan `Phi-3.5-mini-instruct-generic-cpu:2`, tetapi `ChatSession.processStreamingRequest()` gagal memperuntukkan cache nilai-kunci bagi konteks 131,072 token. Had output tidak menghasilkan pelaksanaan yang selesai dan disahkan. Sila jelaskan cara mengehadkan peruntukan konteks natif dan sama ada panjang konteks yang dilaporkan model dijangka sedemikian.

**C# pemilihan model yang mengambil kira pembekal**

> **Tajuk:** Varian TensorRT RTX dipilih selepas persediaan pembekal CUDA gagal
>
> Pada Windows x64 dengan Foundry Local C# SDK 2.5.0, muat turun pembekal CUDA gagal sementara pembekal lain didaftarkan. Carian lalai `phi-3.5-mini` memilih varian TensorRT RTX, yang kemudiannya gagal dimuatkan kerana `onnxruntime-genai-cuda.dll` tiada. Sila jelaskan cara aplikasi patut memilih varian yang boleh digunakan selepas persediaan pembekal separa.

**Pautan dokumentasi model tersuai**

> **Tajuk:** Panduan penyusunan model tersuai memaut ke resipi Olive yang tidak tersedia
>
> Panduan penyusunan model tersuai Foundry Local memaut ke repositori resipi Olive yang memulangkan HTTP 404 semasa diperiksa. Sila sahkan lokasi resipi semasa dan kemas kini pautan tersebut. Bengkel itu memaut ke dokumentasi Olive sebagai alternatif sementara.

**Metadata tempoh audio JavaScript**

> **Tajuk:** Jelaskan metadata tempoh yang dikembalikan oleh transkripsi audio natif
>
> Dalam pemeriksaan cache sahaja pada Windows x64 dengan Foundry Local JavaScript SDK 2.5.0 dan `whisper-tiny`, fail WAV pendek memulangkan teks transkripsi tanpa tempoh audio yang diperhatikan. Sila sahkan sama ada metadata tempoh dijangka dan, jika ya, dokumentasikan cara mendapatkannya. Hasilkan semula dengan SDK semasa sebelum memfailkan isu.

**Bahagian audio panjang Whisper yang tertinggal**

> **Tajuk:** Whisper medium mungkin meninggalkan kebanyakan permintaan audio 30 saat
>
> Pada Windows x64 dengan Python SDK 2.5.0 dan `openai-whisper-medium-generic-cpu:4`, sela 30–60 saat daripada `zava-full-project-walkthrough.wav` bengkel itu hanya memulangkan `the` dengan pilihan bahasa Inggeris. Dua permintaan berasingan selama 15 saat bagi sela yang sama memulangkan pertuturan yang jauh lebih banyak. Sampel Python dan JavaScript yang tidak diubah suai juga meninggalkan bahagian dalam output penuhnya. Sila siasat panjang permintaan yang dijangka dan sama ada tingkah laku ini khusus kepada varian model atau persekitaran masa jalan. Ini ialah draf; tiada isu hulu difailkan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->