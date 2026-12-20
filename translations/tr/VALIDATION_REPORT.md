# Doğrulama raporu: SDK ve içerik yenilemesi

## Kapsam ve özet

Bu rapor, İngilizce kaynaklı Foundry Local atölyesini, örnekleri ve dağıtım kaynaklarını kapsar. Tamamlanan kontrolleri ve doğrulanamayan alanları kaydeder. Oluşturulan çeviriler kapsam dışıdır.

- Python, JavaScript ve C# SDK örnekleri ve İngilizce yönergeler güncellendi; oluşturulan çeviriler düzenlenmedi.
- Windows x64 üzerinde, önbelleğe alınmış küçük bir modelle birkaç Python örneği çalıştırıldı. Varsayılan model değerlendirmelerinde, üç parçanın tümünde beşer durum içeren puan kartları tamamlandı; ancak araç çağrıları başarılı olmasına rağmen son Python ve JavaScript araç çağırma yanıtları hatalıydı.
- Python regresyon testleri ve JavaScript sahte araç çağrısı testleri başarılı oldu. Üç C# projesinin tümü, ana proje için Agent Framework 1.28.0 seçildikten sonra katı derlemeleri geçti. Yalıtılmış JavaScript çalıştırmaları; SDK'yı, araç çağırmayı ve önbelleğe alınmış bir modelle sınırlandırılmış bir Zava işlem hattını kullandı.
- macOS, Windows ARM64/NPU, özel model dönüştürme, varsayılan modelin tüm kapsamı ve Zava kullanıcı arayüzü işlem hattının tamamı doğrulanmamış durumda.

## Test ortamı

Gözlemlenen canlı çalıştırmalarda Windows x64, Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 ve Python SDK 2.5.0 kullanıldı. Python Agent Framework `1.0.0b261106`idi ve OpenAI Python SDK'sı 2.54.0 sürümündeydi. Yüklü atölye manifesti bir sürüm aralığına izin veriyor; burada test edilen gerçek sürümler bunlardır.

Manifestteki minimum sürüm olan Python SDK 2.3.1 wheel'i, Whisper örneğinin kullandığı ses içe aktarımlarını bildiriyor. Bu statik kontrol, örneğin bu eski sürümle çalıştığını kanıtlamaz.

JavaScript kontrollerinde Node.js 24.24.0 ve OpenAI JavaScript SDK 4.104.0 kullanıldı. İlk çalıştırmalarda Foundry Local JavaScript SDK 1.2.4 kullanıldı. Sonraki yalnızca önbelleği kullanan kontrollerde, oturumun geçici alanına ayrı olarak geri yüklenen ONNX Runtime 1.32.0 ve ONNX Runtime GenAI 0.20.0 ile SDK 2.5.0 kullanıldı. C# derleme kontrollerinde .NET SDK 10.0.405 kullanıldı.

Daha önceki canlı Python sohbet testlerinde, önbelleğe alınmış `qwen2.5-0.5b` CPU varyantını kullanmak için model diğer adı ve önbellek bellekte geçersiz kılındı. Örnek dosyaları, belgelenmiş diğer adlarını varsayılan olarak kullanmaya devam ediyor. Başarılı Whisper testlerinde `whisper-tiny`kullanıldı; örneğin varsayılanı olan `whisper-medium`değil. Daha sonraki varsayılan model denemeleri aşağıda kaydedilmiştir.

C# canlı çalıştırmalarında, atölye projesiyle aynı bağımlılıklara sahip ana projenin oturuma özel bir kopyası kullanıldı. Bu kopyada önbelleğe alınmış `qwen2.5-0.5b` veya `whisper-tiny` CPU modelleri kullanıldı, yürütme sağlayıcısı indirmeleri atlandı ve eksik bir modeli indirmek yerine hata verildi. Bunlar varsayılan diğer adları veya değiştirilmemiş başlangıç yapılandırmasını doğrulamaz.

Bu kopyada, `dotnet run --no-build --project <copy> -- <command>` şu işlem için başarıyla tamamlandı: `chat`, `rag`, `agent`, `multi`, `toolcall` ve `whisper` (ile `samples/audio/zava-customer-inquiry.wav` açıkça geçirildi). `eval` komutu, altı sonuçtan sonra geçersiz jüri JSON'u nedeniyle durdu. İşlemin başarıyla sonlanması, yanıt kalitesini kanıtlamaz.

C# bitirme konsolu da önbelleğe alınmış küçük modelle, indirmeler ve yeniden denemeler devre dışı bırakılarak ve istemler ile belirteç sınırları kısaltılarak oturuma özel bir kopyada çalıştırıldı. İşlem hattı tamamlandı ancak makale kesildi ve hatalı iddialar içeriyordu. Kopya bir Git çalışma alanının dışında olduğundan SourceLink meta verileri olmadan derlendi; gerçek proje daha önce katı derlemeyi geçmişti.

JavaScript canlı çalıştırmalarında yalıtılmış kopyalar ve `qwen2.5-0.5b`yerel bir kopyası kullanıldı. Bitirme projesi için kopyalarda varsayılan diğer ad yerine bu CPU modeli kullanıldı, yalnızca önbellekte zaten bulunan bir model zorunlu kılındı, indirmeler ve yeniden denemeler devre dışı bırakıldı, istemler ve belirteç sınırları kısaltıldı. Web kopyasında ayrıca geçici bir loopback bağlantı noktası kullanıldı. Sınırlandırılmış CLI işlem hattı SDK 2.5.0 ile tekrarlandı. Bu çalıştırmalar varsayılan model davranışını, geri bildirim döngüsünün tamamını veya yanıt kalitesinin tümünü kanıtlamaz.

## Envanter

Envanter, izlenen İngilizce kaynak dosyalarını kapsar ve kapsamlı test kapsamını değil, belirli alanlara odaklanan testleri belirtir. Son işleme tarihleri bu dala aittir. Oluşturulan çeviriler ve çevrilmiş görseller kapsam dışıdır.

| Yol | Tür | Dil/çalışma zamanı | Bağımlılıklar dosyası | Testler | Son işleme |
|---|---|---|---|---|---|
| `.gitignore` | Yapılandırma | Çeşitli | — | Y/Yok | 2026-03-10 |
| `AGENTS.md` | Belgeler | Markdown/metin | — | Y/Yok | 2026-12-13 |
| `CHANGELOG.md` | Belgeler | Markdown/metin | — | Y/Yok | 2026-12-13 |
| `KNOWN-ISSUES.md` | Belgeler | Markdown/metin | — | Y/Yok | 2026-12-13 |
| `LICENSE` | Belgeler | Markdown/metin | — | Y/Yok | 2026-03-06 |
| `README.md` | Belgeler | Markdown/metin | — | Y/Yok | 2026-12-13 |
| `VALIDATION_REPORT.md` | Belgeler | Markdown/metin | — | Y/Yok | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Örnek | .NET | `csharp/csharp.csproj` | Hayır | 2026-12-13 |
| `csharp/BasicChat.cs` | Örnek | .NET | `csharp/csharp.csproj` | Hayır | 2026-12-13 |
| `csharp/MultiAgent.cs` | Örnek | .NET | `csharp/csharp.csproj` | Hayır | 2026-12-13 |
| `csharp/Program.cs` | Örnek | .NET | `csharp/csharp.csproj` | Hayır | 2026-03-11 |
| `csharp/RagPipeline.cs` | Örnek | .NET | `csharp/csharp.csproj` | Hayır | 2026-12-13 |
| `csharp/SingleAgent.cs` | Örnek | .NET | `csharp/csharp.csproj` | Hayır | 2026-12-13 |
| `csharp/ToolCalling.cs` | Örnek | .NET | `csharp/csharp.csproj` | Hayır | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Örnek | .NET | `csharp/csharp.csproj` | Odaklı | 2026-12-13 |
| `csharp/csharp.csproj` | Yapılandırma | .NET | `csharp/csharp.csproj` | Hayır | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Kaynak | Görsel | — | Y/Yok | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Kaynak | Görsel | — | Y/Yok | 2026-03-11 |
| `images/part1-architecture.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-06 |
| `images/part12-architecture.svg` | Kaynak | Görsel | — | Y/Yok | 2026-03-11 |
| `images/part12-message-types.svg` | Kaynak | Görsel | — | Y/Yok | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Kaynak | Görsel | — | Y/Yok | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part5-agent-pattern.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part6-feedback-loop.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part6-shared-context.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part7-zava-architecture.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Kaynak | Görsel | — | Y/Yok | 2026-03-08 |
| `images/tool-calling-flow.svg` | Kaynak | Görsel | — | Y/Yok | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Kaynak | Görsel | — | Y/Yok | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Örnek | Node.js | `javascript/package.json` | Odaklı | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Test | Node.js | `javascript/package.json` | Y/Yok | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Örnek | Node.js | `javascript/package.json` | Hayır | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Örnek | Node.js | `javascript/package.json` | Hayır | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Örnek | Node.js | `javascript/package.json` | Odaklı | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Test | Node.js | `javascript/package.json` | Y/Yok | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Örnek | Node.js | `javascript/package.json` | Odaklı | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Test | Node.js | — | Y/Yok | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Örnek | Node.js | `javascript/package.json` | Hayır | 2026-12-13 |
| `javascript/foundry-local.mjs` | Örnek | Node.js | `javascript/package.json` | Hayır | 2026-12-13 |
| `javascript/package.json` | Yapılandırma | Node.js | `javascript/package.json` | Hayır | 2026-12-13 |
| `labs/part1-getting-started.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part10-custom-models.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part11-tool-calling.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part12-zava-ui.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-03-11 |
| `labs/part5-single-agents.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Laboratuvar | Markdown | — | Y/Yok | 2026-12-13 |
| `package.json` | Yapılandırma | Node.js | `package.json` | Y/Yok | 2026-03-06 |
| `python/foundry-local-eval.py` | Örnek | Python | `python/requirements.txt` | Odaklı | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Örnek | Python | `python/requirements.txt` | Hayır | 2026-12-13 |
| `python/foundry-local-rag.py` | Örnek | Python | `python/requirements.txt` | Hayır | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Örnek | Python | `python/requirements.txt` | Odaklı | 2026-12-13 |
| `python/foundry-local-whisper.py` | Örnek | Python | `python/requirements.txt` | Odaklı | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Örnek | Python | `python/requirements.txt` | Hayır | 2026-12-13 |
| `python/foundry-local.py` | Örnek | Python | `python/requirements.txt` | Hayır | 2026-12-13 |
| `python/requirements.txt` | Yapılandırma | Python | `python/requirements.txt` | Hayır | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Test | Python | `python/requirements.txt` | Y/Yok | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Test | Python | `python/requirements.txt` | Y/Yok | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Test | Python | `python/requirements.txt` | Y/Yok | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Test | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Kaynak | Ses/belgeleri | Ses README&#39;sine bakın | Hayır | 2026-03-11 |
| `samples/audio/generate_samples.py` | Betik | Python | Ses README&#39;sine bakın | Odaklı | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Kaynak | Ses/belgeleri | Ses README&#39;sine bakın | Hayır | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Kaynak | Ses/belgeleri | Ses README&#39;sine bakın | Hayır | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Kaynak | Ses/belgeleri | Ses README&#39;sine bakın | Hayır | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Kaynak | Ses/belgeleri | Ses README&#39;sine bakın | Hayır | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Kaynak | Ses/belgeleri | Ses README&#39;sine bakın | Hayır | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Kaynak | Ses/belgeleri | Ses README&#39;sine bakın | Hayır | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Test | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Test | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Yapılandırma | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Test | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Betik | PowerShell | — | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hayır | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hayır | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hayır | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hayır | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Uygulama | Python | `zava-creative-writer-local/src/api/requirements.txt` | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Yapılandırma | Python | `zava-creative-writer-local/src/api/requirements.txt` | Hayır | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Uygulama | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Yapılandırma | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Hayır | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Uygulama | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Yapılandırma | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Hayır | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Odaklı | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hayır | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hayır | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Yapılandırma | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hayır | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hayır | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hayır | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hayır | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Odaklı | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Uygulama | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Hayır | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Test | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Test | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Test | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Test | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Kullanıcı arayüzü | Tarayıcı | — | Hayır | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Kullanıcı arayüzü | Tarayıcı | — | Hayır | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Kullanıcı arayüzü | Tarayıcı | — | Hayır | 2026-03-11 |

Yok `.github/` dizin, depo CI iş akışı, Dependabot yapılandırması, CodeQL iş akışı, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` veya `CONTRIBUTING.md` checkout içinde bulundu&#46; Depo ayarları ve kuruluş düzeyindeki güvenlik özellikleri doğrulanmadı&#46;

## Laboratuvar&#45;kod eşlemesi

| Bölüm | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | CLI alıştırmaları | CLI alıştırmaları | CLI alıştırmaları |
| 2–3&#58; SDK ve sohbet | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5&#58; Tek aracı | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6&#58; Çoklu aracı | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7&#58; Zava bitirme projesi | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8&#58; Değerlendirme | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10&#58; Özel modeller | Laboratuvar komutları ve satır içi örnekler | Laboratuvar komutları ve satır içi örnekler | Laboratuvar komutları ve satır içi örnekler |
| 11&#58; Araç çağırma | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12&#58; Web kullanıcı arayüzü | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13&#58; Kapanış | Özet | Özet | Özet |

12&#46; bölüm dosyaları şurada paylaşır&#58; `zava-creative-writer-local/ui/`&#46; 9&#46; bölüm şunu kullanır&#58; `samples/audio/`&#46; 1&#46;, 10&#46; ve 13&#46; bölümlerin her dil için özel bir örnek dosyası yoktur&#46; Eşleştirilen dosyalar mevcuttur; bu kontrol her kod parçacığının çalıştırıldığını göstermez&#46;

## Bölüm ve iz bazında sonuçlar

| Bölüm | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Windows&#39;ta CLI sürümü, katalog ve model bilgisi komutları gözlemlendi&#46; Varsayılan etkileşimli model çalıştırması yeniden kontrol edilmedi&#46; | Aynı CLI&#46; | Aynı CLI&#46; |
| 2–3&#58; SDK ve sohbet | SDK yöneticisi, model yükleme, dinamik olarak keşfedilen uç nokta ve önbelleğe alınmış küçük modelle akışlı sohbet çalıştı&#46; | SDK 2&#46;5&#46;0 yerel sohbet örneğinin yalnızca önbelleği kullanan bir kopyası yanıtı akış halinde sundu&#46; Varsayılan takma ad bu çalıştırmada test edilmedi ve yanıtta olgusal hatalar vardı&#46; | Sağlayıcı kurulumu yapıldıktan sonra varsayılan sohbet örneği başarıyla çalıştı&#46; |
| 4: RAG | Örnek, önbelleğe alınmış küçük modelle çalıştı&#46; Çıktı kalitesi sistematik olarak puanlanmadı&#46; | SDK 2&#46;5&#46;0&#39;ın sınırlandırılmış bir kopyası önbelleğe alınmış modelle çalıştı, ancak alınan bağlamda bulunmayan kurulum ayrıntılarını içerdi&#46; | Sağlayıcı kurulumu yapıldıktan sonra varsayılan RAG örneği çalıştı; temellendirme kalitesi sistematik olarak puanlanmadı&#46; |
| 5–6&#58; Aracılar | Tek aracılı ve çok aracılı örnekler önbelleğe alınmış küçük modelle çalıştı&#46; Agent Framework&#39;ün tamamlanmış ve akış halinde sunulan yanıtları gözlemlendi; iki turlu bir oturumda ilk turda verilen ad hatırlandı&#46; | SDK 2&#46;5&#46;0&#39;ın sınırlandırılmış kopyaları, önbelleğe alınmış modelle tek aracılı ve çok aracılı çağrıları tamamladı; çok aracılı çıktı kesildi&#46; | Sağlayıcı kurulumu yapıldıktan sonra varsayılan tek aracılı ve çok aracılı örnekler tamamlandı; çıktı kalitesi sistematik olarak puanlanmadı&#46; |
| 7&#58; Zava bitirme projesi | Sahte aracılarla yapılan testler kabulü ve iki düzeltme turunu kapsıyor&#46; Canlı API hattının tamamı çalıştırılmadı&#46; | SDK 2&#46;5&#46;0 kullanan, önbelleğe alınmış modelle çalışan sınırlandırılmış bir CLI kopyası araştırma, ürün arama, yazma ve düzenleme adımlarını tamamladı&#46; Varsayılan ayarlar ve düzeltmeler denenmedi&#46; | Önbelleğe alınmış modelle çalışan sınırlandırılmış bir konsol kopyası hattı tamamladı&#46; Makalesi kesilmiş ve yanlışlıklar içeriyordu; varsayılan ayarlar ve düzeltmeler doğrulanmadı&#46; |
| 8&#58; Değerlendirme | Varsayılan model, beşer vakalık iki puan kartını da tamamladı&#46; Daha önceki küçük model çalıştırması, geçersiz değerlendirici çıktısı nedeniyle yedi sonuçtan sonra durdu&#46; | Varsayılan model, beşer vakalık iki puan kartını da tamamladı&#46; Önceki sınırlandırılmış küçük model çalıştırması, geçersiz değerlendirici çıktısı nedeniyle bir sonuçtan sonra durdu&#46; | Sağlayıcı kurulumu başarıyla tamamlandıktan sonra varsayılan model, beşer vakalık iki puan kartını da tamamladı&#46; Önbelleğe alınmış modelle yapılan önceki çalıştırma, geçersiz değerlendirici çıktısı nedeniyle altı sonuçtan sonra durdu&#46; |
| 9: Whisper | Varsayılan `whisper-medium` örnek, parçalara ayırma ile altı WAV dosyasının tümü için metin döndürdü; ancak uzun dökümde eksiklikler vardı&#46; Dökümün genel doğruluğu değerlendirilmedi&#46; | Varsayılan `whisper-medium` örnek, parçalara ayırma ile altı WAV dosyasının tümü için metin döndürdü; ancak uzun dökümde eksiklikler vardı&#46; Dökümün genel doğruluğu değerlendirilmedi&#46; | CPU seçili `whisper-medium` doğrulama kopyası, aşağıdaki karşılaştırmada altı dosyanın tümünü metne dönüştürdü&#46; Varsayılan CUDA çeşidi yüklendi, ancak çalışma zamanı bağımlılıkları kullanılamadığından ilk dosyadaki dönüştürme başarısız oldu&#46; |
| 10&#58; Özel modeller | Qwen3 dönüştürme, kaydetme ve çıkarım işlemleri çalıştırılmadı&#46; | Özel model çıkarımı çalıştırılmadı&#46; | Özel model çıkarımı çalıştırılmadı&#46; |
| 11&#58; Araç çağırma | Önbelleğe alınmış model şunu istedi&#58; `get_weather`; son yanıtında yanlışlıkla bir hata olduğunu belirtti&#46; | Sahte nesnelerle yapılan testler araç sonucu konuşmasını ve doğrudan yanıtı kapsıyor&#46; SDK 2&#46;5&#46;0 ile önbelleğe alınmış model kullanılarak yapılan bir çalıştırma şunu istedi&#58; `get_weather`, ancak son yanıtında yanlışlıkla bir hata olduğunu belirtti&#46; | Doğrulama kopyası şunu istedi&#58; `get_weather`, ancak son yanıtında yanlışlıkla bir hata olduğunu belirtti&#46; |
| 12&#58; Web kullanıcı arayüzü | Varsayılan bir FastAPI çalıştırması Edge&#39;de geçerli NDJSON ve yazar metnini akış halinde sundu, ancak on dakika içinde düzenleyiciye ulaşmadı&#46; | Varsayılan bir web çalıştırması Edge&#39;de geçerli NDJSON ve yazar metnini akış halinde sundu, ancak on dakika içinde düzenleyiciye ulaşmadı&#46; | Varsayılan bir web çalıştırması Edge&#39;de geçerli NDJSON sundu ve düzenleyicinin istediği bir düzeltme aşamasına ulaştı&#46; Düzenleyicinin sonraki yanıtı geçersizdi ve kullanıcı arayüzünde hata gösterildi; buna rağmen tüm rozetler `done`olarak kaldı&#46; Başarılı tamamlama doğrulanmadı&#46; |

13&#46; bölüm ve değiştirilmemiş atölye içeriğinin geri kalanı bu odaklı yenileme incelemesinin kapsamı dışındaydı&#46; “Çalıştırılmadı” durumu başarılı sonuç anlamına gelmez&#46;

### Varsayılan modelle ilgili ek kontroller

Bu kontroller, model ve yürütme sağlayıcısı indirmeleri etkinleştirilmiş olarak Windows x64 üzerinde çalıştırıldı&#46; Diğer platformlarda veya donanımlarda aynı sonuçların elde edileceğini göstermez&#46;

| Alan | Gözlemlenen sonuç |
|---|---|
| Python sohbeti ve RAG | Belgelenen `phi-3.5-mini` sohbet ve RAG örnekleri yanıt üretti&#46; Yönlendirilen sohbet çıktısı başlangıçta Windows konsolunun karakter kodlaması nedeniyle başarısız oldu; ayarlandığında `PYTHONUTF8=1` sohbet tamamlandı&#46; RAG yanıt kalitesi sistematik olarak değerlendirilmedi&#46; |
| Python araç çağırma | Varsayılan `qwen2.5-0.5b` örnek, hava durumu aracını istedi ancak yanlış bir son yanıt verdi&#46; Yalnızca istemi değiştiren, oturuma özel bir kopya nüfus aracını istedi ve 8,8 milyon sonucunu döndürdü&#46; Yönlendirilen çıktı UTF&#45;8 gerektirdi&#46; |
| Python araç çağırma / Qwen3 | Şunları kullanan bellek içi kopyalar `qwen3-0.6b` ilgili istemleri için hava durumu ve nüfus araçlarını istedi&#46; Her ikisi de başlangıçta boş son yanıtlar döndürdü&#46; Daha sonra güncellenmiş örnekle yapılan hava durumu çalıştırması araç sonucunu gösterdi ve açık bir boş yanıt hatasıyla sonlandı&#46; |
| Python araç çağırma / Phi-4-mini | kullanılarak bellekte oluşturulan bir kopya `phi-4-mini` modeli indirip yükledi, ancak yapılandırılmış bir araç çağrısı yerine doğrudan yanıt olarak metinsel bir JSON işlev isteği döndürdü. Araç çalıştırılmadı. |
| Python aracısı ve FastAPI | İlk varsayılan başlatma denemeleri katalog aktarım hatalarının ardından başarısız oldu ve seçilen modelin bulunamadığını bildirdi. Bu, takma adların mevcut olmadığına dair kanıt değildir. Daha sonraki bir FastAPI yeniden denemesinde varsayılan model yüklendi ve ortak kullanıcı arayüzü başsız Edge'de sunuldu. Makale isteği HTTP 200 ve akış hâlinde yazar metni de içeren 789 geçerli NDJSON kaydı döndürdü; araştırmacı ve pazarlama rozetleri `done`seviyesine ulaşırken yazar rozeti `running` ve editör rozeti `waiting`olarak kaldı. İstek on dakika içinde tamamlanmadı, dolayısıyla değerlendirici geri bildirim döngüsü doğrulanmadı. |
| Python Whisper | İlk varsayılan `whisper-medium` çalıştırma, katalog aktarım hatalarının ardından başarısız oldu. Daha sonraki korumalı bir yeniden deneme modeli indirdi, altı WAV dosyasının tümü için metin döndürdü ve başarıyla sona erdi; en uzun dosya dokuz parçaya bölündü, ancak çıktıda önemli bölümler eksikti. Transkriptin tamamının doğruluğu değerlendirilmedi. |
| Python değerlendirmesi | İlk çalıştırma bellek baskısı nedeniyle durdurulduktan sonra varsayılan `phi-3.5-mini` CPU modeliyle yapılan korumalı çalıştırma, beş vakalık her iki puan kartını da tamamladı. Birleşik başlangıç puanı 0,95, uzmanlaşmış puan ise 0,97 oldu; model değerlendiricisi on yanıtın tümüne 5/5 puanını verdi. Bu otomatik puanlar yanıt kalitesini kanıtlamaz. |
| JavaScript sohbeti | Varsayılan `phi-3.5-mini` model indirildi ve yüklendi, ancak modelin 131.072 tokenlık bağlamı için anahtar-değer önbelleği ayrılırken yerel üretim başarısız oldu. Daha düşük bir çıktı sınırıyla yapılan yeniden denemede yanıt üretildi, ancak eşzamanlı kontroller kullanılabilir belleği neredeyse tükettiği için çıkışın doğrulandığı teyit edilmeden durduruldu. Boş bellek güvenlik eşiğinin altına düştüğünde bir başka korumalı yeniden deneme de durduruldu. Sınırın sorunu çözdüğü doğrulanmadı. |
| JavaScript değerlendirmesi | Varsayılan `phi-3.5-mini` model, beş vakalık her iki puan kartını da tamamladı. Birleşik başlangıç puanı 0,95, uzmanlaşmış puan ise 0,97 oldu; model değerlendiricisi on yanıtın tümüne 5/5 puanını verdi. Bu otomatik puanlar yanıt kalitesini kanıtlamaz. |
| JavaScript araç çağırma | Varsayılan `qwen2.5-0.5b` örnek hava durumu aracını istedi ve simüle edilmiş sonucunu gösterdi, ancak son yanıtında hatalı biçimde bir hata olduğunu iddia etti. |
| JavaScript araç çağırma / Qwen3 | Yalnızca takma adı `qwen3-0.6b` olarak değiştiren yalıtılmış bir kopya hava durumu aracını istedi ve sonucu gösterdi, ardından yeni açık boş yanıt hatasıyla sona erdi. |
| JavaScript araç çağırma / Phi-4-mini | Yalnızca takma adı `phi-4-mini` olarak değiştiren yalıtılmış bir kopya, modelin indirilmesi sekiz dakika içinde tamamlanmayınca durduruldu. Araç çağırma sınanmadı. |
| JavaScript Whisper | Varsayılan örnek `openai-whisper-medium-generic-cpu:4`kullandı, altı WAV dosyasının tümü için metin döndürdü ve başarıyla sona erdi. En uzun kayıt dokuz parçaya bölündü; çıktısında eksikler vardı ve transkriptin tamamının doğruluğu değerlendirilmedi. |
| JavaScript web | Varsayılan arka uç başlangıçta katalog aktarım hatalarının ardından başarısız oldu; yeniden denemede varsayılan CPU modeli yüklendi ve ortak kullanıcı arayüzü başsız Edge'de sunuldu. Makale isteği HTTP 200 ve akış hâlinde yazar metni de içeren 724 geçerli NDJSON kaydı döndürdü; araştırmacı ve pazarlama rozetleri `done`seviyesine ulaşırken yazar rozeti `running` ve editör rozeti `waiting`olarak kaldı. İstek on dakika içinde tamamlanmadı, dolayısıyla değerlendirici geri bildirim döngüsü doğrulanmadı. |
| C# sohbet, RAG ve aracılar | İlk sohbet kurulumu, SDK'nin CUDA sağlayıcısı indirme hatasının ardından bir TensorRT RTX modeli seçmesiyle başarısız oldu. Sağlayıcı kurulumu başarıyla tamamlandıktan sonra değiştirilmemiş `chat`, `rag`, `agent` ve `multi` komutları `phi-3.5-mini-instruct-trtrtx-gpu:2`ile tamamlandı. Çıktı kalitesi sistematik olarak puanlanmadı. |
| C# web | İlk çalıştırmada CUDA sağlayıcısı indirme hatasının ardından bir TensorRT RTX çeşidi seçildi; CUDA kitaplığı eksik olduğu için model yüklenemedi. Daha sonraki bir yeniden denemede sağlayıcı kurulumu tamamlandı ve kullanıcı arayüzü başsız Edge'de sunuldu. Makale isteği HTTP 200 ve 3.016 geçerli NDJSON kaydı döndürdü. Editör bir düzeltme istedi; bunun üzerine araştırma ve yazım yeniden çalıştırıldı, ancak editörün sonraki yanıtı geçersizdi ve dört rozetin tümü `done`. |
| C# araç çağırma | Daha sonraki bir çalıştırmada yürütme sağlayıcısı kurulumu başarılı olarak bildirildi ve varsayılan `qwen2.5-0.5b` indirildi, ancak seçilen OpenVINO NPU çeşidi, deneysel bir ONNX Runtime işlevi kullanılamadığı için yüklenemedi. Araç çağrısına ve son yanıtına ulaşılmadı. |
| C# değerlendirmesi | Yürütme sağlayıcısı kurulumu başarılı olarak bildirildikten sonra varsayılan `phi-3.5-mini-instruct-trtrtx-gpu:2` model, beş vakalık her iki puan kartını da tamamladı. Birleşik başlangıç puanı 0,93, uzmanlaşmış puan ise 0,94 oldu; model değerlendiricisi on yanıtın tümüne 5/5 puanını verdi. Bu otomatik puanlar yanıt kalitesini kanıtlamaz. |
| C# Whisper | Varsayılan `whisper-medium` indirme ve `openai-whisper-medium-cuda-gpu:3` yükleme işlemleri sağlayıcı kurulumu sonrasında başarıyla tamamlandı. İlk WAV dosyasının dökümü sırasında çalışma zamanı, `nvrtc64_120_0.dll` eksik olduğunu ve cuDNN Flash Attention grafiği hatası bulunduğunu bildirdi. |
| Bölüm 10 oluşturucu | `onnxruntime-genai` 0.20.0 yüklendi, ancak oluşturucunun yardım bilgisi `onnx_ir` eksik olduğu için başarısız oldu. Yapılandırılmış paket kaynağından oluşturucu ön koşullarını yüklemeye çalışırken TLS zaman aşımları ve paket bütünlüğü uyuşmazlığı yaşandı. Sonraki bir yeniden denemede bütünlük denetimi yine başarısız oldu; bu denetim atlanmadı. Hugging Face model yapılandırmasına erişilebiliyordu, ancak dönüştürme, önbellek kaydı ve çıkarım çalıştırılmadı. |

### Bölüm 9 uzun ses takibi

İlk varsayılan Python ve JavaScript çalıştırmalarının ikisi de `zava-full-project-walkthrough.wav` içeriğindeki önemli bölümleri atladı; buna karşın son cümleyi yazdırdılar. Ayrı ve sınırlandırılmış bir Python SDK 2.5.0 kontrolünde, kaydın 30–60 saniyelik bölümü için aynı `openai-whisper-medium-generic-cpu:4` model çeşidi ve İngilizce seçeneği kullanıldı. Yalnızca `the`döndürüldü. Aynı aralığı iki adet 15 saniyelik isteğe bölmek, oluşturucunun referans metnindeki ifadelerin çok daha fazlasını döndürdü. Bu tek bölüm, güvenilir bir parça uzunluğu belirlemeye yetmedi.

Daha sonraki bir A/B çalıştırmasından önce karşılaştırmada **sıralı sözcük geri çağırımı** küçük harfli ASCII alfasayısal sözcük belirteçlerinin en uzun ortak alt dizisinin, `samples/audio/generate_samples.py`içindeki referans belirteçlerinin sayısına bölümü olarak tanımlandı. Bu yöntem büyük-küçük harf ve noktalama işaretlerini dikkate almaz, ancak konuşulan sayıları veya ürün adlarını normalleştirmez; anlamı ya da olgusal doğruluğu değil, sözcük örtüşmesini ölçer. 15 saniyeye geçiş için, tamamlanan her bir izde altı dosyanın ağırlıksız ortalamasında en az 0,05 artış ve hiçbir dosyada 0,02'den fazla düşüş olmaması gerekiyordu. Bunlar pratik eleme ölçütleridir; istatistiksel güvenceler değildir.

Python, JavaScript ve C# örneklerinin oturuma özgü kopyaları, SDK 2.5.0, İngilizce ve `openai-whisper-medium-generic-cpu:4`ile Windows x64 üzerinde kontrol edilen altı WAV dosyasını bir kez 30 saniyelik, bir kez 15 saniyelik parçalarla işledi. Kopyalar oturuma özgü bir model önbelleği kullandı; C# CPU çeşidini açıkça seçti ve sağlayıcı indirmelerini atladı. C'nin 15 saniyelik toplu çalıştırması, beş dakikalık koruma sınırı durdurmadan önce son dosyaya ulaştı; bu dosya aynı model ve parça uzunluğuyla yeni bir oturumda ayrıca tamamlandı. Yuvarlanmış geri çağırım puanları üç izde de aynıydı:

| Kayıt | 30 saniye | 15 saniye |
|---|---:|---:|
| Müşteri sorusu | 1.000 | 1.000 |
| Projenin baştan sona anlatımı | 0.717 | 0.752 |
| Ürün incelemesi | 0.926 | 0.543 |
| Proje planlaması | 0.876 | 0.570 |
| Destek görüşmesi | 0.988 | 0.988 |
| Atölye kurulumu | 0.940 | 0.933 |
| **Ağırlıksız ortalama** | **0.908** | **0.798** |

Daha kısa parçalar uzun dosyanın puanını artırdı, ancak diğer iki dosyanın puanını önemli ölçüde düşürdü; bu nedenle önceden belirlenen ölçüt karşılanmadı ve örneklerde 30 saniyelik parçalar korundu. Bunlar tek bir CPU çeşidiyle her ayar için yapılan tek çalıştırmalardır; C'nin# son dosyası ayrı çalıştırılmıştır. Bu sonuçlar genel eşdeğerliği, doğruluğu veya eksiklerin nedenini kanıtlamaz. Tam transkriptleri kayıtlarıyla karşılaştırarak inceleyin.

### Bölüm 8 tekrarlı karşılaştırma

Yukarıda tamamlanan çalıştırmalardaki veri kümesi, istem çeşitlemeleri, SDK sürümleri ve model çeşitleriyle aynı koşullarda, aynı Windows x64 makinesinde her iz için sırayla değiştirilmemiş varsayılan modelle bir ek değerlendirme çalıştırıldı. Python ve JavaScript `Phi-3.5-mini-instruct-generic-cpu:2`kullandı; C# kullandı `phi-3.5-mini-instruct-trtrtx-gpu:2`. Üç tekrarlı çalıştırmanın tümü tamamlandı.

Tekrarlardan önce bu kontrolde, görüntülenen ve yuvarlanmış puanlar için pratik eleme toleransları tanımlandı: birleşik puanlarda en fazla 0,05 mutlak fark, her kural puanında 0,10 ve 1–5 aralığındaki her değerlendirici puanında bir puan. Birleşik puan eşiği beş yüzde puanlık bir elemedir; kural puanı eşiği ayrık anahtar sözcük kapsamındaki küçük değişikliklere, değerlendirici eşiği ise bir sıralı adıma izin verir. Bunlar karşılaştırma tercihleridir; istatistiksel olarak belirlenmiş sınırlar veya kalite güvenceleri değildir.

| İz | Başlangıç birleşik puanı: ilk → tekrar | Uzmanlaşmış birleşik puan: ilk → tekrar | Vaka başına karşılaştırma |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | On kural puanının tümü, değerlendirici puanları, anahtar sözcük oranları ve uzunluk/yasaklı terim denetimleri değişmeden kaldı. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | On kural puanının tümü, değerlendirici puanları, anahtar sözcük oranları ve uzunluk/yasaklı terim denetimleri değişmeden kaldı. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | On kural puanının yedisi değişti; üçü vaka toleransı olan 0,10'u aştı. On değerlendirici puanının tümü 5/5 olarak kaldı ve uzunluk denetimleri değişmedi. Bir yasaklı terim denetimi başarısızlıktan başarılıya değişti. |

C#için değişen kural puanları şunlardı: başlangıç vakaları 2: 0,87 → 1,00, 3: 0,93 → 0,87 ve 4: 0,87 → 1,00; uzmanlaşmış vakalar 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 ve 4: 0,67 → 0,93. Yasaklı terim değişikliği uzmanlaşmış vaka 4'te gerçekleşti. Birleşik puandaki tüm değişiklikler 0,05'lik eleme sınırı içindeydi; C'nin# vaka düzeyindeki değişkenliği, toplam puana rağmen kural puanı eşiğini aştı. Örnekler, vaka başına genel bir geçme eşiği tanımlamaz.

Bunlar her izde iki çalıştırmadan elde edilen gözlemlerdir; genel tekrarlanabilirliği veya olgusal doğruluğu kanıtlamaz. Görüntülenen puanların aynı olması, model yanıtlarının da aynı olduğunu göstermez.

## Kontroller ve sınırlamalar

| Kontrol | Sonuç |
|---|---|
| `python -m unittest discover -s python/tests -v` | Araç sonucu çıktısı ve boş yanıt işleme, ses oluşturucu hata işleme, değerlendirici ayrıştırma, uzun WAV parçalama, yazar akışı temizliği ve düzenleyici revizyon çerçevelemesi dâhil olmak üzere Python odaklı on beş test geçti. |
| Bitirme projesi editörü regresyon kontrolleri | İki Python testi, iki JavaScript testi ve bir C# düzeneği kabul edilen, revize edilen ve hatalı editör kararlarını kapsıyor. Python ve JavaScript testleri ayrıca ilk yanıtta ve revizyon yolunda hata olaylarını da kapsıyor. Her iki C# bitirme projesi, uyarılar hata sayılacak şekilde derlendi. |
| WAV parçalama regresyon kontrolleri | Kontrol edilen altı WAV dosyasının başlıkları, kanonik ve dolgulu parçalar, bayt düzeyinde PCM koruması ve JavaScript ile C'de hatalı girdi reddi dâhil olmak üzere izler arası yapılandırılmış dokuz test geçti#. JavaScript'e özel çalıştırmada dört test geçti; düzenekler yapılandırılmadığında izler arası beş vaka atlandı. |
| Python derlemesi | İzlenen 20 İngilizce kaynak Python dosyasının tümü, yalıtılmış ve kısa çıktı yolları kullanılarak derlendi. |
| Python web duman testi | Sahte aracılarla FastAPI test istemcisi, eşleşen ortak kullanıcı arayüzü dosyalarını ve iki revizyon içeren bir makale isteği için 30 geçerli NDJSON kaydını döndürdü. Bu test canlı bir modeli veya tarayıcıyı kullanmadı. |
| `node --test` araç çağırma ve değerlendirme testlerinde | Eklenen boş yanıt regresyon testi de dâhil olmak üzere, yalıtılmış SDK 2.5.0 kurulumunda beş test geçti; API yanıtları sahtelendi. |
| JavaScript bağımlılık kontrolleri | Her iki JavaScript bildirim dosyası için yapılan geçici kurulumlarda SDK 2.5.0 ve bildirilmiş bağımlılık kısıtlamaları çözümlendi. Çözümlenen her iki bağımlılık grafiği için yapılan danışma sorgularında bulgu bildirilmedi; danışma kaynağının eksiksiz olup olmadığı bilinmiyor. Depoda kilit dosyası oluşturulmadı. |
| `node --check` | 18 JavaScript dosyasının tümü sözdizimi kontrollerini geçti. Eşleşen yerel yük JavaScript dosyalarına geri yüklendikten sonra yalıtılmış SDK yoklaması ve önbelleğe alınmış modelle seçilen çalıştırmalar başarıyla başlatıldı. |
| JavaScript web duman testi | Yalıtılmış bir kopya, `node --no-warnings server.mjs` ve önbelleğe alınmış bir modelle başlatıldı. Sınırlandırılmış bir `POST /api/article` 200 yanıtını; işlem hattı ve kısmi yazar olaylarıyla birlikte döndürdü. Yol düzeltmesinden sonra, `GET /` ve `GET /app.js` 200 yanıtını döndürdü ve ortak kullanıcı arayüzü dosyalarıyla eşleşti; POST isteği yinelenmedi. |
| `dotnet build -warnaserror` | Her iki bitirme projesi de bir derleme bağımlılığı güncellemesinin ardından geri yüklendi ve derlendi. Ana proje Agent Framework 1.28.0 ve OpenAI 2.15.0 ile geri yüklendi ve derlendi. En son kararlı sürüm olarak 1.29.0 seçilmişti, ancak yapılandırılmış kaynaktan edinilemiyordu (`NU1102`); çalışma zamanı davranışı doğrulanmadı. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Geçerli kaynaklar kullanıldığında komut, güvenlik açığı bulunan paket olmadığını bildirdi. Bu, kaynakların eksiksiz bir güvenlik önerileri veritabanı içerdiğini kanıtlamaz. |
| Ana proje uyumluluk derlemesi | Bölüm 2 kataloğu, Bölüm 5 konuşması ve Bölüm 6 başlık parçacıkları kullanılarak oturum içinde oluşturulan bir kopya. Agent Framework 1.28.0 ile ayrı bir test düzeneği bu kopyada 12 yargıç ayrıştırıcısı vakasını geçti. |
| C# no-RID denetimi | Windows x64 üzerinde, oturum içinde oluşturulan ve `RuntimeIdentifier` özelliği kaldırılmış proje kopyası, uyarıları hata sayacak şekilde derlendi. Ardından SDK 2.5.0 ile önbelleğe alınmış model sohbeti çalıştırıldı; ARM64 ve macOS doğrulanmadı. |
| Ruff | Python örnekleri, testler, ses oluşturucu ve bitirme projesi API'si `ruff check` dokuz bulgu giderildikten sonra başarılı oldu. |
| Dokümantasyon | Markdown ve HTML yerel bağlantıları, görsel referansları ve yerel bağlantı noktaları denetiminde 136 referans arasında hata bulunmadı. Platform bağlantısı düzeltildikten sonra 58 herkese açık URL ve bunların referans verdiği bağlantı noktaları başarıyla yanıt verdi. Dokuz yerel örnek, üç XML ad alanı tanımlayıcısı ve bir paket hizmeti URL'si denetim dışında bırakıldı. Denetim, tüm Markdown bağlantı biçimlerini kapsamaz ve her kod parçacığını çalıştırmaz. |
| Görsel ve ses varlıkları | İzlenen 18 görselin tümü SVG olarak ayrıştırıldı veya PNG CRC ve görsel akışı denetimlerini geçti. İzlenen altı WAV dosyasının tümünün başlıkları okunabiliyordu. Windows üzerinde geçici bir çalıştırmada pyttsx3 2.99 ile altı WAV dosyası oluşturuldu; güncellenmiş betik ayrıca kısa bir WAV dosyası oluşturup denetledi ve ikinci çalıştırmada dosyayı doğru biçimde atladı. |
| Mermaid CLI | Betikleri devre dışı bırakarak kök bildirimin geçici kurulumu yapıldı; yerel Edge tarayıcısı kullanılarak küçük bir test diyagramı SVG'ye dönüştürüldü. Depoda izlenen `.mmd` kaynak dosyaları yoktur. |
| Oluşturulan varlıklar | Yenileme commit'lerine çevrilmiş dosyalar, model varlıkları veya oluşturulmuş ses eklenmedi. |
| NPU doğrulama betiği | `tests/validate-npu-workaround.tests.ps1` Windows PowerShell ve PowerShell 7'de benzetilmiş başarı ve başarısızlık durumlarıyla başarılı oldu. Windows x64 üzerinde gerçek ön kontrol, örnekler çalıştırılmadan önce `NU1102` noktasında durdu; NPU yürütmesi doğrulanmadı. |

Parçalara ayrılmamış ilk Python Whisper isteği, 34,9 saniyelik bir kaydı kesti. Parçalama kullanıldığında 251,8 saniyelik bir kayıt son cümlesine kadar ulaştı. Önbellekten başka yere indirme yapmayan `whisper-tiny` doğrulama kopyaları kullanılarak üç parçanın tümü, birlikte sunulan altı kaydın tamamı için metin döndürdü. Bu, kapsamın iyileştiğine dair kanıttır; eksiksiz bir transkripsiyon kalitesi veya diller arası eşdeğerlik testi değildir. JavaScript ve C# artık RIFF biçimi ve veri parçalarını buluyor; Python ise standart `wave` ayrıştırıcıyı kullanıyor.

Altı dosyalı denetimler için komutlar şunlardı: `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` ve `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Kopyalar, birlikte sunulan WAV dizinini ve önbelleğe alınmış CPU modelini kullandı ve model indirmelerini reddetti; varsayılan `whisper-medium` yapılandırmayı sınamadılar. JavaScript testlerinin tamamını keşfetme çalıştırması, diğer iki testteki eksik checkout bağımlılıkları nedeniyle engellendi; hedeflenen WAV ve düzenleyici testleri başarılı oldu.

Değerlendirme örnekleri artık yalın bir JSON puanını veya JSON olmayan metin içinde açıkça tanımlanabilir bir puanı kabul ediyor ve akıl yürütme eksik olduğunda bunu bildiriyor. Diğer geçersiz yargıç yanıtları, varsayılan puan oluşturmak yerine çalıştırmayı durduruyor. İncelenen laboratuvarlar mevcut atölye yapısını kullanıyor ve hedeflenmiş açıklamalar ile uyarılar ekliyor; ancak aşamalı kod örnekleri ve bölüm girişleri de dahil olmak üzere yeni başlayanlara yönelik yazım kontrol listesi tümünde tutarlı biçimde karşılanmıyor. Tam stil uyumluluğu iddiasında bulunmadan önce ek pedagojik inceleme gerekiyor.

## Sorun ve çekme isteği durumu

2026-12-13 tarihinde salt okunur sorgu, açık üç sorun, açık çekme isteği olmadığını ve önceki 90 gün içinde kapatılan sorun bulunmadığını gösterdi. Açık üç sorunun da etiketi veya atananı yoktu; #7 numaralı sorun 60 günden uzun süredir etkinlik görmemişti. Aşağıdaki öneriler GitHub üzerinde işlem yapıldığı anlamına gelmez.

| Sorun | Bölüm / dil | Kategori | Önem derecesi | Durum | Yinelenen / üst kaynak | Önerilen işlem |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | Python SDK'sı | SDK/API değişikliği | Yüksek | Şunlara göre doğrulandı: `origin/main`: bildirilen 0.x bağımlılığı ve içe aktarmalar hâlâ mevcut. Yenileme dalı örnekleri taşıyor. | — | Kapatmaya karar vermeden önce geçişi inceleyin. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Kurulum / Windows ARM64 | Donanım / yükleyici | Yüksek | ARM64'te özgün kurulum hatası yeniden üretilemedi. Bildirilen sürüm varlığı HEAD isteğine HTTP 200 yanıtı verdi. | Şununla ilişkili: #30; temel eşdeğerlik doğrulanmadı. | Karar vermeden önce ARM64'te yeni bir kurulum sonucu isteyin. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Kurulum / Windows x64 | Yükleyici | Yüksek | Özgün ekran görüntüsünde 404 hatası görülüyor. Bildirilen sürüm varlığı HEAD isteğine HTTP 200 yanıtı verdi; yeni bir kurulum denenmedi. | Şununla ilişkili: #29; mimari farklı. | Karar vermeden önce x64'te yeni bir kurulum sonucu isteyin. |

| Çekme isteği | Başlık | Tür | CI | Çakışmalar | Risk | Önerilen işlem |
|---|---|---|---|---|---|---|
| — | Açık çekme isteği bulunmadı | — | — | — | — | İşlem gerekmiyor. |

Etiket, yorum, kapatma veya birleştirme işlemi yapılmadı. Yukarıdaki sorun durumları bir anlık görüntüdür; eksiksiz bir yeniden üretim değildir.

## İçerik ve doğrulama bulguları

| Kimlik | Alan | Bulgu | Kategori | Önem derecesi | Karar / kanıt | Bağlantılı sorun |
|---|---|---|---|---|---|---|
| C1 | Bölüm 8 / tüm parçalar | Yargıç çıktısı Python'ın çökmesine veya sessizce varsayılan bir puan üretmesine neden olabilirdi. | Bozuk örnek | Orta | Ayrıştırma düzeltildi ve odaklı Python ile JavaScript testleri eklendi. Varsayılan model çalıştırmaları ve bir tekrar, üç parçanın tümünde iki puan kartını da tamamladı; daha önceki küçük model çalıştırmaları geçersiz yargıç çıktısı nedeniyle durmuştu. C# tekrarda vaka bazında farklılık gösterdi; daha geniş ölçekte tekrarlanabilirlik doğrulanmadı. | — |
| C2 | Bölüm 10 | Bağlantı verilen Olive tarifleri deposu HTTP 404 yanıtı verdi. | Bozuk bağlantı | Düşük | Bağlantı, erişilebilir Olive belgeleriyle değiştirildi; mevcut Microsoft Learn kılavuzu hâlâ erişilemeyen depoya bağlantı veriyor. Üst kaynağa bildirimde bulunmak bir seçenek, ancak bildirim yapılmadı. | — |
| C3 | NPU doğrulama betiği | Betik, yerel checkout için sabit kodlanmış bir yol kullandı ve geçmiş cihaz, sürüm ve yürütme sonuçlarını doğruladı. | Betik | Orta | Yollar ve raporlama düzeltildi, derleme ön kontrolü eklendi ve günlük göstergeleri kesin sonuç vermeyen olarak etiketlendi. Gerçek NPU çalıştırması hâlâ engellenmiş durumda. | — |
| C4 | C# / ana proje | Agent Framework 1.29.0, yapılandırılmış paket kaynağında mevcut değildi. | Bağımlılık kullanılabilirliği | Yüksek | Kararlı 1.28.0 seçildi; gerçek proje geri yüklendi ve derlendi, önbelleğe alınmış model kopyası Agent Framework'ün tamamlama ve akış çağrılarını çalıştırdı. Sonraki sürümler ve varsayılan model çalıştırmaları doğrulanmadı. | — |
| C5 | JavaScript / tüm örnekler ve bitirme projesi | Betikler devre dışı SDK kurulumlarında yerel çalışma zamanı yüklerinin tamamı bulunmuyordu. | Ortam / SDK kurulumu | Yüksek | Eşleşen yerel yükler geçici bir ortamda ayrı olarak geri yüklendi; SDK 2.5.0 başlatması ve seçilen önbelleğe alınmış model çalıştırmaları başarılı oldu. Varsayılan kurulum ve kalan örnekler doğrulanmadı. | — |
| C6 | Kurulum / Windows | ARM64 ve x64 için yükleyici 404 hataları bildirildi. | Model / çalışma zamanı kurulumu | Yüksek | Geçmişteki her iki varlık URL'si de HEAD isteğine HTTP 200 yanıtı verdi; paket kurulumu ve ARM64 yürütmesi yeniden test edilmedi. | #29, #30 |
| C7 | Bölüm 12 / JavaScript | Web sunucusu, paylaşılan kullanıcı arayüzünü `src` altında çözümlüyordu; bu nedenle statik istekler 404 yanıtı veriyordu. | Bozuk uygulama | Orta | Göreli kullanıcı arayüzü yolu düzeltildi; yalıtılmış bir sunucu eşleşen HTML ve JavaScript dosyalarını döndürdü. | — |
| C8 | Bölüm 9 / ses oluşturucu | Betik, WAV dosyası eksik veya boş olsa bile işlemin başarıyla tamamlandığını bildiriyordu. | Bozuk betik | Orta | Eksik veya boş çıktı için hata verilecek şekilde düzenlendi, başarısızlıkta altyapı durduruldu ve odaklı testler eklendi. | — |
| C9 | Bölüm 9 / JavaScript | SDK 1.2.4 ve 2.5.0 ile kısa bir transkripsiyon okunabilir metin döndürdü ancak ses süresi bildirmedi. | SDK / API davranışı | Düşük | Üst kaynağa bildirimde bulunmayı değerlendirmeden önce süre meta verilerini mevcut SDK sözleşmesiyle karşılaştırın. | — |
| C10 | Bölüm 7 ve 12 / Python | Düzeltme bildirimleri tuple biçimindeydi ve son değerlendirme dizilerinin satır sonu ayraçları yoktu; bu da NDJSON çerçevelemesini bozuyordu. Ayrıca son düzeltmenin tamamlanma olayları da atlanıyordu. | Bozuk uygulama | Orta | Çerçeveleme ve son durum olayları düzeltildi; odaklı testler kabulü, iki düzeltmeyi ve benzetilmiş HTTP yanıtını kapsıyor. Canlı çalıştırmada geçerli NDJSON akışı sağlandı ancak on dakika içinde düzenleyiciye ulaşılamadı. | — |
| C11 | Bölüm 7 ve 12 / tüm parçalar | Geçersiz düzenleyici çıktısı kabul edilmiş sayılıyordu; bu da incelenmemiş bir makalenin onaylanmış gibi görünmesine yol açıyordu. | Bozuk uygulama | Yüksek | Python, JavaScript ve her iki C# uygulamasında geçersiz veya tanınmayan kararlar reddediliyor; web arka uçları hata bildiriyor. Odaklı çevrimdışı testler her parçayı kapsıyor. | — |
| C12 | Bölüm 9 / JavaScript ve C# | Parçalayıcılar 44 baytlık bir WAV başlığı varsayıyordu, ancak birlikte sunulan altı kaydın tümünde ses verisi 46. bayttan başlıyor. | Bozuk örnek | Orta | RIFF parçalarını ayrıştırıp PCM karelerini koruyacak şekilde düzeltildi; parçalar arası testler parça verilerini bayt bayt karşılaştırıyor ve önbelleğe alınmış model doğrulama kopyaları altı dosyanın tümünü yazıya döktü. | — |
| C13 | Yerel JavaScript sohbeti | Varsayılan `phi-3.5-mini` Windows x64 üzerinde bağlam önbelleği ayrılamadığı için oluşturma işlemi başarısız oldu. | SDK / model davranışı | Yüksek | Sorun giderme yönergeleri eklendi; daha küçük bir çıktı sınırı, güvenli ve tamamlanmış bir varsayılan çalıştırmayı doğrulamadı. Üst kaynağa bildirimde bulunmadan önce bağlam ayırma sorununu yeniden üretin ve inceleyin. | — |
| C14 | C# / yürütme sağlayıcıları | Sağlayıcı ve model seçimi, çıkarım hatalarına yol açtı. | SDK / sağlayıcı seçimi | Yüksek | Sağlayıcı kurulumu başarısız olup TensorRT RTX modeli seçildikten sonra varsayılan sohbet ve web başlatması başlangıçta başarısız oldu; sağlayıcı kurulumu sonrasında daha sonraki bir değerlendirme çalıştırması başarılı oldu. Araç çağıran OpenVINO NPU varyantı, mevcut olmayan deneysel bir çalışma zamanı işlevinde başarısız oldu. Varsayılan CUDA Whisper, eksik NVRTC ve cuDNN hatası nedeniyle çıkarım sırasında başarısız oldu. Yalıtılmış bir CPU varyantı indirme girişimi sekiz aday bölgenin tümünde başarısız olduğu için geri dönüş seçeneği eklenmedi. | — |
| C15 | Bölüm 11 / tüm parçalar | Laboratuvar, öğrenenlere yanıtı araç sonuçlarıyla karşılaştırmalarını söylüyordu; ancak örnekler döndürülen sonuçları göstermiyordu. | Örnek çıktısı | Orta | Her üç parçada da nihai yanıttan önce benzetilmiş her araç sonucunu yazdırın. Python ve JavaScript çıktı regresyon testleri geçti, varsayılan Python çalıştırması sonucu gösterdi ve C# katı derlemeyi geçti; C# canlı çıktısı doğrulanmadı. | — |
| C16 | Bölüm 11 / tüm parçalar | Bir model, araç çağrısından sonra boş yanıt metni döndürebilirken örnekler işlem başarısını bildiriyor veya kullanışlı bir yanıt göstermiyordu. | Örnek hata işleme | Orta | Doğrudan veya araç çağrısı sonrasındaki boş yanıtları hata olarak bildirin. Odaklı Python ve JavaScript testleri her iki yolu da kapsıyor; canlı Qwen3 denetimleri her iki parçada da araç çağrısı sonrası hatayı çalıştırdı. C# katı derlemeyi geçti ancak canlı yanıt yolu doğrulanmadı. | — |
| C17 | Bölüm 12 / paylaşılan kullanıcı arayüzü | C# düzeltmesi sırasında düzenleyici hatası oluştuğunda kullanıcı arayüzü hatayı gösteriyordu ancak dört aracının da rozeti hâlâ `done`. | Durum raporlaması | Orta | Tüm parçalarda düzeltme sırasında araştırmacı başlatma olayları, C# ve JavaScript düzeltme akışlarında düzenleyici başlatma olayları eklendi. Edge'de deterministik bir JavaScript düzeltme-sonra-hata akışı hatayı gösterdi ve düzenleyici rozetini `running`değil `error`olarak bıraktı. Paylaşılan kullanıcı arayüzü hata durumu işleme ve başarılı bir tarayıcı regresyon testi hâlâ beklemede. | — |
| C18 | Bölüm 9 / uzun ses | Varsayılan Python ve JavaScript transkriptleri son cümleye ulaşmalarına rağmen önemli bölümleri atladı. | Model / SDK davranışı | Yüksek | Altı dosya ve üç parçayı kapsayan CPU karşılaştırmasında, 15 saniyelik parçalar bir uzun dosyanın puanını iyileştirirken diğer iki dosyanın puanını önemli ölçüde düşürdü. 30 saniyelik parçalar korundu ve öğrenenlere yönelik yönergeler eklendi; neden, güvenilir bir parçalama stratejisi ve daha geniş eşdeğerlik doğrulanmadı. | — |

Geçmişteki bilinen 1–3 ve 5 numaralı sorunlar, tamamlandı olarak kapatılan üst kaynak bildirimlerine bağlantı veriyor; bu kapatılmalar mevcut SDK'nın Snapdragon donanımında doğrulandığını kanıtlamaz. Mevcut SDK 2.5.0 paketi `net8.0`, `net9.0` ve `netstandard2.0` derlemelerini içeriyor. JavaScript Whisper sorunu doğrulanmadı ve eşleştiği teyit edilmiş bir sorun bağlantısı yok.

## Güvenlik incelemesi

Özel ve odaklı bir incelemede yenileme ile ilgili depo sınırları incelendi. Yenilemeye özgü istismar edilebilir bir sorun saptanmadı. Dalın commit yamalarında yapılan regex taramasında test edilen özel anahtar, belirteç ve bağlantı dizesi örüntülerine rastlanmadı; ikili içerik ve tanınmayan gizli bilgi biçimleri kapsanmadı. Önceki bir geçmiş denetimi 1.654 metin blob'unu kapsadı ancak 611 ikili blob'u ve 2 MiB'tan büyük iki blob'u atladı. Bu denetimlerin hiçbiri özel, tüm geçmişi kapsayan gizli bilgi taramasının yerini tutmaz.

GitHub Advisory Database sorguları, yerel Python doğrulama ortamındaki ve önbelleğe alınmış npm ve NuGet bağımlılık grafiklerindeki 359 farklı sürümü kapsadı. Sonuçlar, bakım sorumlularının incelemesi için özel olarak saklanıyor. Bunlar, bildirimlerin izin verdiği tüm sürümlerin veya platforma özgü tüm bağımlılıkların denetimi değil, çözümlenen sürümlerin anlık görüntüleridir. Depo güvenlik ayarlarının durumu belirlenemedi.

## Kaynaklar

- [Foundry Local SDK başvuru belgesi](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Foundry Local SDK geçiş kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Foundry Local yerel ses rehberi](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Foundry Local özel model derleme kılavuzu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [ONNX Runtime GenAI model oluşturucu](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Önerilen sonraki adımlar

1. Ana C# projesinin varsayılan modellerini doğrulayın ve sürüm notlarını inceledikten sonra daha yeni Agent Framework sürümlerini değerlendirin.
2. Akış, revizyonlar, değerlendirme, transkripsiyon ve araç çağrısı sonuçlarının kalitesi de dahil olmak üzere her varsayılan model örneğini ve tüm Zava arka uçlarını Windows ve macOS'ta çalıştırın. Model varyantını ve donanımı kaydedin.
3. Qwen3 dönüştürme ve kayıt yolunu baştan sona doğrulayın veya bunun yerine güncel olduğu doğrulanmış bir tarif kullanın.
4. Geçmişte bilinen sorunları ilgili donanımlarda yeniden kontrol edin. Depo genelinde doğrulama yapıldığını belirtmeden önce ayrı sorun, çekme isteği ve özel güvenlik iş akışlarını tamamlayın.
5. Windows ve macOS'ta bağımlılıkları geri yükleyen, Python'ı derleyip lint denetiminden geçiren, odaklanmış Python ve JavaScript testlerini çalıştıran, JavaScript sözdizimini denetleyen ve üç C# projesinin tümünü derleyen, modellerden bağımsız bir çekme isteği iş akışı ekleyin. Bir C# temel işlev testi ekleyin.

## Bakım sorumlusu eylem listesi

- **Çekme istekleri:** Önceki anlık görüntüde açık çekme isteği yoktu. Yenileme artık açık durumda: #31; birleştirmeden önce listelenen doğrulama eksiklerini inceleyin.
- **Sorunlar:** Şunları bildiren kişilerden #29 numaralı bildirimdeki ve #30 numaralı bildirimdeki #ilgili kurulumları yeniden denemelerini isteyin. Kapatmaya karar vermeden önce #7 geçişini inceleyin. Bakım sorumlusu onayı olmadan kapatma veya birleştirme önerilmemektedir.
- **Üst proje:** Microsoft Learn özel model kılavuzunda, kullanılamayan bir Olive tarifleri deposuna bağlantı veriliyor. Uygun kanalı doğruladıktan sonra bu dokümantasyon bağlantısı sorununu üst projeye bildirin; üst projeye herhangi bir sorun bildirilmedi.
- **Topluluk sağlığı ve güvenliği:** Standart Microsoft `SECURITY.md` ve katkı/destek yönergelerini değerlendirin. Deponun güvenlik ayarları belirlenemedi. Bir bakım sorumlusu, uygun olduğu durumlarda Dependabot uyarılarını ve güvenlik güncellemelerini, gönderim korumalı gizli bilgi taramasını ve CodeQL'i doğrulayıp etkinleştirmelidir.
- **Gizli bilgiler:** Tüm geçmişi kapsayan özel bir gizli bilgi taraması yapılamadığından anahtarların yenilenmesi konusunda herhangi bir sonuca varılamaz.
- **Çalışma zamanları ve modeller:** Varsayılan model çalıştırmalarını, özellikle yerel JavaScript bellek ayırma ve C# sağlayıcı seçimi durumlarını tamamlayın; macOS ve NPU çalıştırmaları henüz doğrulanmadı. Daha yeni Agent Framework sürümlerini ayrıca değerlendirin.

### Üst projeye gönderilecek taslak raporlar

Bunlar yalnızca taslak niteliğinde üst proje adayı bildirimlerdir. Bildirim göndermeden önce doğru depoyu doğrulayın ve davranışı yeniden üretin.

**Yerel JavaScript bağlamı için bellek ayırma**

> **Başlık:** Varsayılan Phi-3.5 yerel sohbeti, büyük bir bağlam önbelleği ayırmayı deniyor
>
> Windows x64'te Foundry Local JavaScript SDK 2.5.0 yüklendi `Phi-3.5-mini-instruct-generic-cpu:2`, ancak `ChatSession.processStreamingRequest()` 131.072 belirteçlik bir bağlam için anahtar-değer önbelleği ayrılamadı. Çıktı sınırı, tamamlandığı doğrulanmış bir çalıştırma sağlamadı. Lütfen yerel bağlam ayırmanın nasıl sınırlandırılacağını ve modelin bildirdiği bağlam uzunluğunun beklenen bir değer olup olmadığını açıklayın.

**C# sağlayıcısını dikkate alan model seçimi**

> **Başlık:** CUDA sağlayıcısı kurulumu başarısız olduktan sonra TensorRT RTX varyantı seçildi
>
> Windows x64'te Foundry Local C# SDK 2.5.0 ile CUDA sağlayıcısının indirilmesi başarısız oldu, ancak diğer sağlayıcılar kaydedildi. Varsayılan `phi-3.5-mini` arama TensorRT RTX varyantını seçti; yükleme başarısız oldu çünkü `onnxruntime-genai-cuda.dll` bulunamadı. Lütfen kısmi sağlayıcı kurulumu sonrasında uygulamaların kullanılabilir bir varyantı nasıl seçmesi gerektiğini açıklayın.

**Özel model dokümantasyonu bağlantısı**

> **Başlık:** Özel model derleme kılavuzunda kullanılamayan Olive tariflerine bağlantı veriliyor
>
> Foundry Local özel model derleme kılavuzunda, kontrol edildiğinde HTTP 404 döndüren bir Olive tarifleri deposuna bağlantı veriliyor. Lütfen tariflerin güncel konumunu doğrulayın ve bağlantıyı güncelleyin. Geçici bir alternatif olarak atölye, Olive dokümantasyonuna bağlantı veriyor.

**JavaScript ses süresi meta verileri**

> **Başlık:** Yerel ses transkripsiyonunun döndürdüğü süre meta verilerini açıklığa kavuşturun
>
> Windows x64'te Foundry Local JavaScript SDK 2.5.0 ile önbellek kullanımıyla sınırlı bir kontrolde ve `whisper-tiny`kullanıldığında, kısa bir WAV dosyası ses süresi gözlemlenmeden transkripsiyon metni döndürdü. Lütfen süre meta verilerinin beklenip beklenmediğini doğrulayın; bekleniyorsa bunların nasıl elde edileceğini belgeleyin. Bildirim göndermeden önce güncel SDK ile yeniden üretin.

**Whisper'ın uzun seslerdeki eksiklikleri**

> **Başlık:** Whisper medium, 30 saniyelik bir ses isteğinin büyük bölümünü atlayabilir
>
> Windows x64'te Python SDK 2.5.0 ile `openai-whisper-medium-generic-cpu:4`, atölyedeki `zava-full-project-walkthrough.wav` yalnızca `the` İngilizce seçeneğiyle döndürüldü. Aynı aralık için yapılan iki ayrı 15 saniyelik istek, konuşmanın çok daha büyük bir bölümünü döndürdü. Değiştirilmemiş Python ve JavaScript örnekleri de tam çıktılarında bazı bölümleri atladı. Lütfen beklenen istek uzunluğunu ve bu davranışın model varyantına ya da çalışma zamanına özgü olup olmadığını araştırın. Bu bir taslaktır; üst projeye herhangi bir sorun bildirilmedi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->