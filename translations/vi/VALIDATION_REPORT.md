# Báo cáo xác thực: SDK và nội dung được làm mới

## Phạm vi và tóm tắt

Báo cáo này bao quát workshop Foundry Local, các mẫu và tài nguyên triển khai bằng tiếng Anh. Báo cáo ghi lại các bước kiểm tra đã hoàn tất và những phần chưa thể xác thực. Không bao gồm các bản dịch được tạo tự động.

- Đã cập nhật Python, JavaScript và C# các ví dụ SDK và hướng dẫn tiếng Anh; không chỉnh sửa các bản dịch được tạo tự động.
- Trên Windows x64, một số ví dụ Python đã chạy với một mô hình nhỏ được lưu trong bộ nhớ đệm. Các lượt đánh giá bằng mô hình mặc định đã hoàn thành cả hai bảng điểm gồm năm trường hợp ở cả ba nhánh; câu trả lời cuối cùng của Python và JavaScript cho tác vụ gọi công cụ không chính xác dù các lệnh gọi công cụ thành công.
- Các bài kiểm thử hồi quy Python và bài kiểm thử gọi công cụ dựa trên mock của JavaScript đều đạt. Cả ba dự án C# đều vượt qua quá trình biên dịch nghiêm ngặt sau khi chọn Agent Framework 1.28.0 cho dự án chính. Các lần chạy JavaScript độc lập đã kiểm tra SDK, gọi công cụ và một quy trình Zava giới hạn với mô hình được lưu trong bộ nhớ đệm.
- macOS, Windows ARM64/NPU, chuyển đổi mô hình tùy chỉnh, phạm vi kiểm thử đầy đủ với mô hình mặc định và toàn bộ quy trình giao diện người dùng Zava vẫn chưa được xác minh.

## Môi trường kiểm thử

Các lần chạy trực tiếp được ghi nhận sử dụng Windows x64 trên Intel Core Ultra 9 285H, Foundry Local CLI 0.14.0, Python 3.13.14 và Python SDK 2.5.0. Python Agent Framework là phiên bản `1.0.0b261106`, còn OpenAI Python SDK là phiên bản 2.54.0. Tệp kê khai của workshop cho phép một khoảng phiên bản; đây là những phiên bản thực sự được kiểm thử.

Gói wheel Python SDK 2.3.1, phiên bản tối thiểu trong tệp kê khai, khai báo các mục nhập âm thanh được mẫu Whisper sử dụng. Kiểm tra tĩnh đó không chứng minh rằng mẫu chạy được với phiên bản cũ hơn này.

Các bước kiểm tra JavaScript sử dụng Node.js 24.24.0 và OpenAI JavaScript SDK 4.104.0. Các lần chạy ban đầu sử dụng Foundry Local JavaScript SDK 1.2.4. Các bước kiểm tra sau đó, chỉ dùng bộ nhớ đệm, sử dụng SDK 2.5.0 cùng ONNX Runtime 1.32.0 và ONNX Runtime GenAI 0.20.0 được khôi phục riêng trong thư mục tạm của phiên. Các bước kiểm tra biên dịch C# sử dụng .NET SDK 10.0.405.

Các bài kiểm thử trò chuyện Python trực tiếp trước đó đã ghi đè bí danh mô hình và bộ nhớ đệm trong bộ nhớ để sử dụng biến thể `qwen2.5-0.5b` CPU được lưu trong bộ nhớ đệm. Các tệp mẫu vẫn dùng bí danh được ghi trong tài liệu làm mặc định. Các bài kiểm thử Whisper thành công sử dụng `whisper-tiny`, không phải phiên bản mặc định `whisper-medium`của mẫu; các lần thử sau đó với mô hình mặc định được ghi lại bên dưới.

Các lần chạy trực tiếp của C# sử dụng một bản sao cục bộ trong phiên của dự án chính, với các phần phụ thuộc giống dự án workshop. Bản sao đó sử dụng các mô hình CPU `qwen2.5-0.5b` hoặc `whisper-tiny` , bỏ qua việc tải xuống nhà cung cấp thực thi và thất bại thay vì tải xuống mô hình còn thiếu. Các lần chạy này không xác thực bí danh mặc định hoặc cấu hình khởi động chưa chỉnh sửa.

Trên bản sao đó, `dotnet run --no-build --project <copy> -- <command>` đã thoát thành công cho `chat`, `rag`, `agent`, `multi`, `toolcall` và `whisper` (với `samples/audio/zava-customer-inquiry.wav` được truyền rõ ràng). Lệnh `eval` đã dừng do JSON của bộ đánh giá không hợp lệ sau sáu kết quả. Việc tiến trình thoát thành công không chứng minh chất lượng câu trả lời.

Bản console capstone C# cũng được kiểm tra trên một bản sao cục bộ trong phiên, sử dụng mô hình nhỏ được lưu trong bộ nhớ đệm, tắt tải xuống và thử lại, đồng thời rút ngắn lời nhắc và giới hạn token. Quy trình hoàn tất, nhưng bài viết bị cắt ngắn và có những khẳng định không chính xác. Bản sao được biên dịch không có siêu dữ liệu SourceLink vì nằm ngoài một bản checkout Git; dự án thực tế đã vượt qua bước biên dịch nghiêm ngặt trước đó.

Các lần chạy trực tiếp của JavaScript sử dụng các bản sao độc lập và một bản sao cục bộ của `qwen2.5-0.5b`. Với capstone, các bản sao thay bí danh mặc định bằng mô hình CPU đó, yêu cầu mô hình đã có sẵn trong bộ nhớ đệm, tắt tải xuống và thử lại, đồng thời rút ngắn lời nhắc và giới hạn token. Bản sao web cũng sử dụng một cổng loopback tạm thời. Quy trình CLI giới hạn được chạy lại với SDK 2.5.0. Những lần chạy này không xác nhận hành vi của mô hình mặc định, vòng phản hồi hoàn chỉnh hoặc chất lượng câu trả lời đầy đủ.

## Danh mục

Danh mục bao quát các tệp nguồn tiếng Anh được theo dõi và nêu các bài kiểm thử trọng tâm, không phải phạm vi kiểm thử toàn diện. Ngày commit gần nhất là của nhánh này. Không bao gồm các bản dịch được tạo tự động và hình ảnh đã dịch.

| Đường dẫn | Loại | Ngôn ngữ/thời gian chạy | Tệp phụ thuộc | Kiểm thử | Commit gần nhất |
|---|---|---|---|---|---|
| `.gitignore` | Cấu hình | Khác nhau | — | Không/áp dụng | 2026-03-10 |
| `AGENTS.md` | Tài liệu | Markdown/văn bản | — | Không/áp dụng | 2026-12-13 |
| `CHANGELOG.md` | Tài liệu | Markdown/văn bản | — | Không/áp dụng | 2026-12-13 |
| `KNOWN-ISSUES.md` | Tài liệu | Markdown/văn bản | — | Không/áp dụng | 2026-12-13 |
| `LICENSE` | Tài liệu | Markdown/văn bản | — | Không/áp dụng | 2026-03-06 |
| `README.md` | Tài liệu | Markdown/văn bản | — | Không/áp dụng | 2026-12-13 |
| `VALIDATION_REPORT.md` | Tài liệu | Markdown/văn bản | — | Không/áp dụng | 2026-12-13 |
| `csharp/AgentEvaluation.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Không | 2026-12-13 |
| `csharp/BasicChat.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Không | 2026-12-13 |
| `csharp/MultiAgent.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Không | 2026-12-13 |
| `csharp/Program.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Không | 2026-03-11 |
| `csharp/RagPipeline.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Không | 2026-12-13 |
| `csharp/SingleAgent.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Không | 2026-12-13 |
| `csharp/ToolCalling.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Không | 2026-12-13 |
| `csharp/WhisperTranscription.cs` | Mẫu | .NET | `csharp/csharp.csproj` | Trọng tâm | 2026-12-13 |
| `csharp/csharp.csproj` | Cấu hình | .NET | `csharp/csharp.csproj` | Không | 2026-12-13 |
| `images/custom-model-pipeline.svg` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-11 |
| `images/eval-loop-flowchart.svg` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-11 |
| `images/part1-architecture.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-06 |
| `images/part12-architecture.svg` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-11 |
| `images/part12-message-types.svg` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-11 |
| `images/part12-streaming-sequence.svg` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-11 |
| `images/part3-sdk-architecture.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part4-rag-pipeline.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part5-agent-pattern.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part6-feedback-loop.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part6-multi-agent-flow.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part6-sequential-pipeline.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part6-shared-context.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part7-fastapi-architecture.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part7-zava-architecture.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/part9-whisper-architecture.png` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-08 |
| `images/tool-calling-flow.svg` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-11 |
| `images/tool-calling-sequence.svg` | Tài nguyên | Hình ảnh | — | Không/áp dụng | 2026-03-11 |
| `javascript/foundry-local-eval.mjs` | Mẫu | Node.js | `javascript/package.json` | Trọng tâm | 2026-12-13 |
| `javascript/foundry-local-eval.test.mjs` | Kiểm thử | Node.js | `javascript/package.json` | Không/áp dụng | 2026-12-13 |
| `javascript/foundry-local-multi-agent.mjs` | Mẫu | Node.js | `javascript/package.json` | Không | 2026-12-13 |
| `javascript/foundry-local-rag.mjs` | Mẫu | Node.js | `javascript/package.json` | Không | 2026-12-13 |
| `javascript/foundry-local-tool-calling.mjs` | Mẫu | Node.js | `javascript/package.json` | Trọng tâm | 2026-12-13 |
| `javascript/foundry-local-tool-calling.test.mjs` | Kiểm thử | Node.js | `javascript/package.json` | Không/áp dụng | 2026-12-13 |
| `javascript/foundry-local-whisper.mjs` | Mẫu | Node.js | `javascript/package.json` | Trọng tâm | 2026-12-13 |
| `javascript/foundry-local-whisper.test.mjs` | Kiểm thử | Node.js | — | Không/áp dụng | 2026-12-13 |
| `javascript/foundry-local-with-agent.mjs` | Mẫu | Node.js | `javascript/package.json` | Không | 2026-12-13 |
| `javascript/foundry-local.mjs` | Mẫu | Node.js | `javascript/package.json` | Không | 2026-12-13 |
| `javascript/package.json` | Cấu hình | Node.js | `javascript/package.json` | Không | 2026-12-13 |
| `labs/part1-getting-started.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part10-custom-models.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part11-tool-calling.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part12-zava-ui.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part13-workshop-complete.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-03-11 |
| `labs/part2-foundry-local-sdk.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part3-sdk-and-apis.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part4-rag-fundamentals.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-03-11 |
| `labs/part5-single-agents.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part6-multi-agent-workflows.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part7-zava-creative-writer.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part8-evaluation-led-development.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `labs/part9-whisper-voice-transcription.md` | Phòng thực hành | Markdown | — | Không/áp dụng | 2026-12-13 |
| `package.json` | Cấu hình | Node.js | `package.json` | Không/áp dụng | 2026-03-06 |
| `python/foundry-local-eval.py` | Mẫu | Python | `python/requirements.txt` | Trọng tâm | 2026-12-13 |
| `python/foundry-local-multi-agent.py` | Mẫu | Python | `python/requirements.txt` | Không | 2026-12-13 |
| `python/foundry-local-rag.py` | Mẫu | Python | `python/requirements.txt` | Không | 2026-12-13 |
| `python/foundry-local-tool-calling.py` | Mẫu | Python | `python/requirements.txt` | Trọng tâm | 2026-12-13 |
| `python/foundry-local-whisper.py` | Mẫu | Python | `python/requirements.txt` | Trọng tâm | 2026-12-13 |
| `python/foundry-local-with-agf.py` | Mẫu | Python | `python/requirements.txt` | Không | 2026-12-13 |
| `python/foundry-local.py` | Mẫu | Python | `python/requirements.txt` | Không | 2026-12-13 |
| `python/requirements.txt` | Cấu hình | Python | `python/requirements.txt` | Không | 2026-12-13 |
| `python/tests/test_audio_generator.py` | Kiểm thử | Python | `python/requirements.txt` | Không/áp dụng | 2026-12-13 |
| `python/tests/test_eval_judge.py` | Kiểm thử | Python | `python/requirements.txt` | Không/áp dụng | 2026-12-13 |
| `python/tests/test_orchestrator_stream.py` | Kiểm thử | Python | `python/requirements.txt` | Không/áp dụng | 2026-12-13 |
| `python/tests/test_tool_calling.py` | Kiểm thử | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_whisper_response.py` | Kiểm thử | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `python/tests/test_writer_stream.py` | Kiểm thử | Python | `python/requirements.txt` | N/A | 2026-12-13 |
| `samples/audio/README.md` | Tài nguyên | Âm thanh/tài liệu | Xem README về âm thanh | Không | 2026-03-11 |
| `samples/audio/generate_samples.py` | Tập lệnh | Python | Xem README về âm thanh | Có trọng tâm | 2026-12-13 |
| `samples/audio/zava-customer-inquiry.wav` | Tài nguyên | Âm thanh/tài liệu | Xem README về âm thanh | Không | 2026-03-07 |
| `samples/audio/zava-full-project-walkthrough.wav` | Tài nguyên | Âm thanh/tài liệu | Xem README về âm thanh | Không | 2026-03-11 |
| `samples/audio/zava-product-review.wav` | Tài nguyên | Âm thanh/tài liệu | Xem README về âm thanh | Không | 2026-03-07 |
| `samples/audio/zava-project-planning.wav` | Tài nguyên | Âm thanh/tài liệu | Xem README về âm thanh | Không | 2026-03-07 |
| `samples/audio/zava-support-call.wav` | Tài nguyên | Âm thanh/tài liệu | Xem README về âm thanh | Không | 2026-03-07 |
| `samples/audio/zava-workshop-setup.wav` | Tài nguyên | Âm thanh/tài liệu | Xem README về âm thanh | Không | 2026-03-07 |
| `tests/validate-npu-workaround.tests.ps1` | Kiểm thử | PowerShell | — | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.cs` | Kiểm thử | .NET | `tests/WhisperChunkHarness.csproj` | N/A | 2026-12-13 |
| `tests/WhisperChunkHarness.csproj` | Cấu hình | .NET | `csharp/csharp.csproj` | N/A | 2026-12-13 |
| `tests/whisper_chunk_harness.py` | Kiểm thử | Python | — | N/A | 2026-12-13 |
| `validate-npu-workaround.ps1` | Tập lệnh | PowerShell | — | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/editor/editor.py` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/api/agents/product/product.py` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Không | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/researcher/researcher.py` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Không | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/products.json` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Không | 2026-03-06 |
| `zava-creative-writer-local/src/api/agents/writer/writer.py` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/api/foundry_config.py` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Không | 2026-12-13 |
| `zava-creative-writer-local/src/api/main.py` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/api/orchestrator.py` | Ứng dụng | Python | `zava-creative-writer-local/src/api/requirements.txt` | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/api/requirements.txt` | Cấu hình | Python | `zava-creative-writer-local/src/api/requirements.txt` | Không | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/Program.cs` | Ứng dụng | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Cấu hình | .NET | `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | Không | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/Program.cs` | Ứng dụng | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Cấu hình | .NET | `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | Không | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/editor.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Có trọng tâm | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/foundryConfig.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Không | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/main.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Không | 2026-03-07 |
| `zava-creative-writer-local/src/javascript/package.json` | Cấu hình | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Không | 2026-12-13 |
| `zava-creative-writer-local/src/javascript/product.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Không | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/products.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Không | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/researcher.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Không | 2026-03-06 |
| `zava-creative-writer-local/src/javascript/server.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Có trọng tâm | 2026-03-11 |
| `zava-creative-writer-local/src/javascript/writer.mjs` | Ứng dụng | Node.js | `zava-creative-writer-local/src/javascript/package.json` | Không | 2026-03-07 |
| `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | Kiểm thử | .NET | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/csharp/Program.cs` | Kiểm thử | .NET | `zava-creative-writer-local/tests/csharp/EditorRegression.csproj` | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/editor.test.mjs` | Kiểm thử | Node.js | — | N/A | 2026-12-13 |
| `zava-creative-writer-local/tests/test_editor.py` | Kiểm thử | Python | `zava-creative-writer-local/src/api/requirements.txt` | N/A | 2026-12-13 |
| `zava-creative-writer-local/ui/app.js` | Giao diện người dùng | Trình duyệt | — | Không | 2026-12-13 |
| `zava-creative-writer-local/ui/index.html` | Giao diện người dùng | Trình duyệt | — | Không | 2026-03-11 |
| `zava-creative-writer-local/ui/style.css` | Giao diện người dùng | Trình duyệt | — | Không | 2026-03-11 |

Không `.github/` thư mục, quy trình CI của kho lưu trữ, cấu hình Dependabot, quy trình CodeQL, `SECURITY.md`, `CODE_OF_CONDUCT.md`, `SUPPORT.md` hoặc `CONTRIBUTING.md` được tìm thấy trong bản checkout. Chưa xác minh cài đặt kho lưu trữ và các tính năng bảo mật cấp tổ chức.

## Bản đồ phòng thực hành sang mã nguồn

| Phần | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Bài tập CLI | Bài tập CLI | Bài tập CLI |
| 2–3: SDK và trò chuyện | `python/foundry-local.py` | `javascript/foundry-local.mjs` | `csharp/BasicChat.cs` |
| 4: RAG | `python/foundry-local-rag.py` | `javascript/foundry-local-rag.mjs` | `csharp/RagPipeline.cs` |
| 5: Tác tử đơn | `python/foundry-local-with-agf.py` | `javascript/foundry-local-with-agent.mjs` | `csharp/SingleAgent.cs` |
| 6: Đa tác tử | `python/foundry-local-multi-agent.py` | `javascript/foundry-local-multi-agent.mjs` | `csharp/MultiAgent.cs` |
| 7: Đồ án tổng kết Zava | `zava-creative-writer-local/src/api/` | `zava-creative-writer-local/src/javascript/` | `zava-creative-writer-local/src/csharp/` |
| 8: Đánh giá | `python/foundry-local-eval.py` | `javascript/foundry-local-eval.mjs` | `csharp/AgentEvaluation.cs` |
| 9: Whisper | `python/foundry-local-whisper.py` | `javascript/foundry-local-whisper.mjs` | `csharp/WhisperTranscription.cs` |
| 10: Mô hình tùy chỉnh | Lệnh phòng thực hành và ví dụ nội dòng | Lệnh phòng thực hành và ví dụ nội dòng | Lệnh phòng thực hành và ví dụ nội dòng |
| 11: Gọi công cụ | `python/foundry-local-tool-calling.py` | `javascript/foundry-local-tool-calling.mjs` | `csharp/ToolCalling.cs` |
| 12: Giao diện web | `zava-creative-writer-local/src/api/main.py` | `zava-creative-writer-local/src/javascript/server.mjs` | `zava-creative-writer-local/src/csharp-web/Program.cs` |
| 13: Tổng kết | Tóm tắt | Tóm tắt | Tóm tắt |

Phần 12 dùng chung các tệp trong `zava-creative-writer-local/ui/`. Phần 9 sử dụng `samples/audio/`. Các phần 1, 10 và 13 không có tệp mẫu riêng cho từng ngôn ngữ. Các tệp được ánh xạ đều tồn tại; việc kiểm tra này không xác nhận rằng mọi đoạn mã đều đã được chạy.

## Kết quả theo phần và ngôn ngữ

| Phần | Python | JavaScript | C# |
|---|---|---|---|
| 1: CLI | Đã kiểm tra các lệnh phiên bản CLI, danh mục và thông tin mô hình trên Windows. Chưa kiểm tra lại lần chạy mô hình tương tác mặc định. | Tương tự CLI. | Tương tự CLI. |
| 2–3: SDK và trò chuyện | Trình quản lý SDK, tải mô hình, điểm cuối được phát hiện động và trò chuyện truyền phát đều chạy với mô hình nhỏ đã lưu trong bộ nhớ đệm. | Bản sao chỉ dùng bộ nhớ đệm của mẫu trò chuyện gốc SDK 2.5.0 đã truyền phát phản hồi. Bí danh mặc định không được kiểm tra trong lần chạy đó và phản hồi có chứa thông tin sai lệch. | Mẫu trò chuyện mặc định chạy thành công sau khi thiết lập nhà cung cấp. |
| 4: RAG | Mẫu chạy với mô hình nhỏ đã lưu trong bộ nhớ đệm. Chất lượng đầu ra không được chấm điểm một cách có hệ thống. | Bản sao giới hạn của SDK 2.5.0 chạy với mô hình đã lưu trong bộ nhớ đệm, nhưng có thêm chi tiết cài đặt không xuất hiện trong ngữ cảnh truy xuất. | Mẫu RAG mặc định chạy sau khi thiết lập nhà cung cấp; chất lượng căn cứ theo nguồn không được chấm điểm một cách có hệ thống. |
| 5–6: Tác tử | Các mẫu tác tử đơn và đa tác tử chạy với mô hình nhỏ đã lưu trong bộ nhớ đệm. Đã quan sát thấy Agent Framework hoàn tất và truyền phát phản hồi; một phiên hai lượt nhớ lại tên được cung cấp ở lượt đầu. | Các bản sao SDK 2.5.0 có giới hạn đã hoàn tất lệnh gọi tác tử đơn và đa tác tử với mô hình đã lưu trong bộ nhớ đệm; đầu ra đa tác tử bị cắt ngắn. | Các mẫu tác tử đơn và đa tác tử mặc định hoàn tất sau khi thiết lập nhà cung cấp; chất lượng đầu ra không được chấm điểm một cách có hệ thống. |
| 7: Đồ án tổng kết Zava | Các bài kiểm thử tác tử giả lập bao quát việc chấp nhận và hai lượt chỉnh sửa. Chưa chạy toàn bộ quy trình API trực tiếp. | Bản sao CLI giới hạn dùng mô hình lưu trong bộ nhớ đệm đã hoàn tất các bước nghiên cứu, tra cứu sản phẩm, viết và biên tập với SDK 2.5.0. Chưa thử nghiệm cài đặt mặc định và các lần chỉnh sửa. | Bản sao console giới hạn dùng mô hình lưu trong bộ nhớ đệm đã hoàn tất quy trình. Bài viết bị cắt ngắn và có thông tin không chính xác; cài đặt mặc định và các lần chỉnh sửa vẫn chưa được xác minh. |
| 8: Đánh giá | Mô hình mặc định đã hoàn tất cả hai bảng chấm điểm gồm năm trường hợp. Lần chạy trước đó với mô hình nhỏ dừng sau bảy kết quả do đầu ra của bộ đánh giá không hợp lệ. | Mô hình mặc định đã hoàn tất cả hai bảng chấm điểm gồm năm trường hợp. Lần chạy trước đó có giới hạn với mô hình nhỏ dừng sau một kết quả do đầu ra của bộ đánh giá không hợp lệ. | Sau khi thiết lập nhà cung cấp thành công, mô hình mặc định đã hoàn tất cả hai bảng chấm điểm gồm năm trường hợp. Lần chạy trước đó với mô hình lưu trong bộ nhớ đệm dừng sau sáu kết quả do đầu ra của bộ đánh giá không hợp lệ. |
| 9: Whisper | Mẫu mặc định `whisper-medium` đã trả về văn bản cho cả sáu tệp WAV khi bật chia đoạn, nhưng bản chép lời dài bị thiếu nội dung. Chưa đánh giá độ chính xác của toàn bộ bản chép lời. | Mẫu mặc định `whisper-medium` đã trả về văn bản cho cả sáu tệp WAV khi bật chia đoạn, nhưng bản chép lời dài bị thiếu nội dung. Chưa đánh giá độ chính xác của toàn bộ bản chép lời. | Bản sao xác thực được chọn CPU `whisper-medium` đã chép lời cả sáu tệp trong phần so sánh bên dưới. Biến thể CUDA mặc định đã tải được nhưng không thể chép lời tệp đầu tiên do thiếu các phần phụ thuộc thời gian chạy. |
| 10: Mô hình tùy chỉnh | Chưa chạy chuyển đổi, đăng ký và suy luận Qwen3. | Chưa chạy suy luận mô hình tùy chỉnh. | Chưa chạy suy luận mô hình tùy chỉnh. |
| 11: Gọi công cụ | Mô hình lưu trong bộ nhớ đệm đã yêu cầu `get_weather`; câu trả lời cuối cùng của mô hình lại khẳng định sai rằng đã xảy ra lỗi. | Các bài kiểm thử dựa trên mô phỏng bao quát hội thoại có kết quả công cụ và câu trả lời trực tiếp. Lần chạy SDK 2.5.0 với mô hình lưu trong bộ nhớ đệm đã yêu cầu `get_weather`, nhưng câu trả lời cuối cùng lại khẳng định sai rằng đã xảy ra lỗi. | Bản sao xác thực đã yêu cầu `get_weather`, nhưng câu trả lời cuối cùng lại khẳng định sai rằng đã xảy ra lỗi. |
| 12: Giao diện web | Lần chạy FastAPI mặc định đã truyền phát NDJSON hợp lệ và văn bản của tác giả trong Edge, nhưng không chuyển đến trình biên tập trong vòng mười phút. | Lần chạy web mặc định đã truyền phát NDJSON hợp lệ và văn bản của tác giả trong Edge, nhưng không chuyển đến trình biên tập trong vòng mười phút. | Lần chạy web mặc định đã truyền phát NDJSON hợp lệ trong Edge và thực hiện một lần chỉnh sửa theo yêu cầu của trình biên tập. Phản hồi tiếp theo của trình biên tập không hợp lệ và giao diện người dùng hiển thị lỗi; tuy vậy, tất cả huy hiệu vẫn giữ trạng thái `done`. Chưa xác minh việc hoàn tất thành công. |

Phần 13 và nội dung hội thảo còn lại chưa chỉnh sửa nằm ngoài phạm vi rà soát cập nhật tập trung này. Trạng thái “chưa chạy” không đồng nghĩa với kết quả đạt.

### Các lần kiểm tra bổ sung với mô hình mặc định

Các lần kiểm tra này được thực hiện trên Windows x64, cho phép tải xuống mô hình và nhà cung cấp thực thi. Kết quả không thể hiện kết quả trên các nền tảng hoặc phần cứng khác.

| Khu vực | Kết quả quan sát được |
|---|---|
| Trò chuyện và RAG bằng Python | Các mẫu `phi-3.5-mini` trò chuyện và RAG được ghi trong tài liệu đã tạo ra phản hồi. Ban đầu, đầu ra trò chuyện được chuyển hướng gặp lỗi do mã hóa của console Windows; việc thiết lập `PYTHONUTF8=1` giúp trò chuyện chạy đến hết. Chất lượng phản hồi RAG không được đánh giá một cách có hệ thống. |
| Gọi công cụ bằng Python | Mẫu mặc định `qwen2.5-0.5b` đã yêu cầu công cụ thời tiết nhưng đưa ra câu trả lời cuối cùng không chính xác. Một bản sao chỉ tồn tại trong phiên, chỉ thay đổi lời nhắc, đã yêu cầu công cụ dân số và trả về 8,8 triệu. Đầu ra được chuyển hướng cần UTF-8. |
| Gọi công cụ bằng Python / Qwen3 | Các bản sao chạy trong bộ nhớ, sử dụng `qwen3-0.6b` đã yêu cầu công cụ thời tiết và dân số cho các lời nhắc tương ứng. Cả hai ban đầu đều trả về câu trả lời cuối cùng trống. Lần chạy thời tiết tiếp theo với mẫu đã cập nhật hiển thị kết quả công cụ và kết thúc với lỗi rõ ràng về câu trả lời trống. |
| Gọi công cụ bằng Python / Phi-4-mini | Bản sao trong bộ nhớ sử dụng `phi-4-mini` đã tải xuống và tải mô hình, nhưng trả về một yêu cầu hàm JSON dạng văn bản làm phản hồi trực tiếp thay vì một lệnh gọi công cụ có cấu trúc. Công cụ không được thực thi. |
| Tác tử Python và FastAPI | Các lần khởi chạy mặc định ban đầu thất bại sau các lỗi truyền tải danh mục, báo rằng không tìm thấy mô hình đã chọn. Đây không phải là bằng chứng cho thấy các bí danh không tồn tại. Một lần thử lại FastAPI sau đó đã tải mô hình mặc định và cung cấp giao diện dùng chung trong Edge chạy không giao diện. Yêu cầu bài viết trả về HTTP 200 và 789 bản ghi NDJSON hợp lệ, bao gồm văn bản của người viết được truyền theo luồng; huy hiệu nhà nghiên cứu và tiếp thị đạt `done`, trong khi người viết vẫn ở trạng thái `running` và biên tập viên ở trạng thái `waiting`. Yêu cầu không hoàn tất trong vòng mười phút, vì vậy vòng lặp phản hồi của bộ đánh giá chưa được xác minh. |
| Whisper bằng Python | Lần chạy mặc định đầu tiên `whisper-medium` thất bại sau các lỗi truyền tải danh mục. Một lần thử lại có cơ chế bảo vệ sau đó đã tải mô hình xuống, trả về văn bản cho cả sáu tệp WAV và thoát thành công; tệp dài nhất được chia thành chín đoạn, nhưng đầu ra bỏ sót nhiều phần đáng kể. Độ chính xác toàn bộ bản chép lời chưa được đánh giá. |
| Đánh giá bằng Python | Sau khi lần chạy ban đầu bị dừng do áp lực bộ nhớ, một lần chạy có cơ chế bảo vệ với mô hình CPU mặc định `phi-3.5-mini` đã hoàn tất cả hai bảng điểm gồm năm trường hợp. Điểm tổng hợp cơ sở là 0,95 và điểm chuyên biệt là 0,97; giám khảo mô hình chấm cả mười câu trả lời/5/5. Các điểm số tự động này không chứng minh chất lượng câu trả lời. |
| Trò chuyện bằng JavaScript | Mô hình mặc định `phi-3.5-mini` đã được tải xuống và tải, nhưng quá trình tạo văn bản gốc thất bại khi cấp phát bộ nhớ đệm khóa-giá trị cho ngữ cảnh 131.072 token của mô hình. Một lần thử lại với giới hạn đầu ra nhỏ hơn đã tạo ra câu trả lời, nhưng bị dừng trước khi xác nhận thoát vì các lượt kiểm tra đồng thời gần như làm cạn bộ nhớ khả dụng. Một lần thử lại có cơ chế bảo vệ khác bị dừng khi bộ nhớ trống giảm xuống dưới ngưỡng an toàn. Chưa xác minh được giới hạn này có khắc phục được vấn đề hay không. |
| Đánh giá bằng JavaScript | Mô hình mặc định `phi-3.5-mini` đã hoàn tất cả hai bảng điểm gồm năm trường hợp. Điểm tổng hợp cơ sở là 0,95 và điểm chuyên biệt là 0,97; giám khảo mô hình chấm cả mười câu trả lời/5/5. Các điểm số tự động này không chứng minh chất lượng câu trả lời. |
| Gọi công cụ bằng JavaScript | Mẫu mặc định `qwen2.5-0.5b` đã yêu cầu công cụ thời tiết và hiển thị kết quả mô phỏng, nhưng câu trả lời cuối cùng lại khẳng định sai rằng đã xảy ra lỗi. |
| Gọi công cụ bằng JavaScript / Qwen3 | Một bản sao riêng chỉ thay bí danh thành `qwen3-0.6b` đã yêu cầu công cụ thời tiết và hiển thị kết quả, sau đó thoát với lỗi mới nêu rõ câu trả lời trống. |
| Gọi công cụ bằng JavaScript / Phi-4-mini | Một bản sao riêng chỉ thay bí danh thành `phi-4-mini` đã bị dừng sau khi quá trình tải mô hình xuống không hoàn tất trong vòng tám phút. Chưa kiểm tra việc gọi công cụ. |
| Whisper bằng JavaScript | Mẫu mặc định đã sử dụng `openai-whisper-medium-generic-cpu:4`, trả về văn bản cho cả sáu tệp WAV và thoát thành công. Bản ghi dài nhất được chia thành chín đoạn; đầu ra có những chỗ bị lược bỏ, và độ chính xác toàn bộ bản chép lời chưa được đánh giá. |
| Web bằng JavaScript | Ban đầu, phần phụ trợ mặc định thất bại sau các lỗi truyền tải danh mục; một lần thử lại đã tải mô hình CPU mặc định và cung cấp giao diện dùng chung trong Edge chạy không giao diện. Yêu cầu bài viết trả về HTTP 200 và 724 bản ghi NDJSON hợp lệ, bao gồm văn bản của người viết được truyền theo luồng; huy hiệu nhà nghiên cứu và tiếp thị đạt `done`, trong khi người viết vẫn ở trạng thái `running` và biên tập viên ở trạng thái `waiting`. Yêu cầu không hoàn tất trong vòng mười phút, vì vậy vòng lặp phản hồi của bộ đánh giá chưa được xác minh. |
| C# trò chuyện, RAG và tác tử | Thiết lập trò chuyện ban đầu thất bại khi SDK chọn một mô hình TensorRT RTX sau khi tải xuống nhà cung cấp CUDA thất bại. Sau khi thiết lập nhà cung cấp thành công, các lệnh `chat`, `rag`, `agent` và `multi` không chỉnh sửa đã hoàn tất với `phi-3.5-mini-instruct-trtrtx-gpu:2`. Chất lượng đầu ra không được chấm điểm một cách có hệ thống. |
| C# web | Lần chạy ban đầu chọn một biến thể TensorRT RTX sau khi tải xuống nhà cung cấp CUDA thất bại; việc tải mô hình thất bại vì thiếu thư viện CUDA. Một lần thử lại sau đó đã hoàn tất thiết lập nhà cung cấp và cung cấp giao diện trong Edge chạy không giao diện. Yêu cầu bài viết trả về HTTP 200 và 3.016 bản ghi NDJSON hợp lệ. Biên tập viên yêu cầu chỉnh sửa, khiến nghiên cứu và soạn thảo được chạy lại, nhưng phản hồi tiếp theo của biên tập viên không hợp lệ và giao diện hiển thị lỗi trong khi cả bốn huy hiệu vẫn ở trạng thái `done`. |
| C# gọi công cụ | Trong một lượt chạy sau đó, thiết lập nhà cung cấp thực thi báo thành công và mô hình mặc định `qwen2.5-0.5b` đã được tải xuống, nhưng biến thể OpenVINO NPU được chọn không tải được vì thiếu một hàm thử nghiệm của ONNX Runtime. Chưa thực hiện được lệnh gọi công cụ cũng như câu trả lời cuối cùng. |
| C# đánh giá | Sau khi thiết lập nhà cung cấp thực thi báo thành công, mô hình mặc định `phi-3.5-mini-instruct-trtrtx-gpu:2` đã hoàn tất cả hai bảng điểm gồm năm trường hợp. Điểm tổng hợp cơ sở là 0,93 và điểm chuyên biệt là 0,94; giám khảo mô hình chấm cả mười câu trả lời/5/5. Các điểm số tự động này không chứng minh chất lượng câu trả lời. |
| C# Whisper | Mô hình mặc định `whisper-medium` đã tải xuống và `openai-whisper-medium-cuda-gpu:3` tải thành công sau khi thiết lập nhà cung cấp. Phiên âm thất bại ở tệp WAV đầu tiên: môi trường chạy báo rằng `nvrtc64_120_0.dll` bị thiếu và xảy ra lỗi đồ thị Flash Attention của cuDNN. |
| Trình tạo Part 10 | `onnxruntime-genai` đã cài đặt phiên bản 0.20.0, nhưng trợ giúp của trình tạo thất bại vì thiếu `onnx_ir` . Việc cài đặt các điều kiện tiên quyết của trình tạo từ nguồn gói đã cấu hình gặp lỗi hết thời gian TLS và sai lệch tính toàn vẹn gói. Một lần thử lại tiếp theo lại không vượt qua bước kiểm tra tính toàn vẹn; không bỏ qua bước này. Có thể truy cập cấu hình mô hình Hugging Face, nhưng không chạy chuyển đổi, đăng ký bộ nhớ đệm hay suy luận. |

### Phần 9: theo dõi âm thanh dài

Các lượt chạy Python và JavaScript mặc định ban đầu đều bỏ sót nhiều phần đáng kể trong `zava-full-project-walkthrough.wav` mặc dù vẫn in ra câu cuối cùng. Một lượt kiểm tra SDK Python 2.5.0 riêng biệt, có giới hạn, đã dùng cùng biến thể mô hình `openai-whisper-medium-generic-cpu:4` và tùy chọn tiếng Anh trên đoạn ghi âm từ giây 30 đến giây 60. Kết quả chỉ có `the`. Chia cùng khoảng thời gian đó thành hai yêu cầu 15 giây giúp trả về nhiều phần câu chữ hơn trong văn bản tham chiếu của bộ tạo. Đoạn đơn lẻ này không xác định được độ dài đoạn chia đáng tin cậy.

Trước lượt chạy A/B tiếp theo, phép so sánh định nghĩa **mức độ khớp từ theo thứ tự** là độ dài dãy con chung dài nhất của các token từ gồm chữ và số ASCII viết thường, chia cho số token trong văn bản tham chiếu ở `samples/audio/generate_samples.py`. Cách này bỏ qua chữ hoa/thường và dấu câu nhưng không chuẩn hóa số được nói thành lời hoặc tên sản phẩm; nó đo độ trùng khớp từ ngữ, không đo ý nghĩa hay độ chính xác thực tế. Thay đổi sang 15 giây cần cải thiện ít nhất 0,05 ở giá trị trung bình không trọng số của sáu tệp trong mỗi nhánh đã hoàn tất, đồng thời không tệp nào giảm quá 0,02. Đây là các phép sàng lọc thực tiễn, không phải bảo đảm thống kê.

Các bản sao chỉ dùng trong phiên của mẫu Python, JavaScript và C# đã xử lý sáu tệp WAV có sẵn trong kho trên Windows x64 với SDK 2.5.0, tiếng Anh và `openai-whisper-medium-generic-cpu:4`, một lần với đoạn 30 giây và một lần với đoạn 15 giây. Các bản sao sử dụng bộ nhớ đệm mô hình chỉ dùng trong phiên; C# đã chọn rõ ràng biến thể CPU và bỏ qua việc tải xuống nhà cung cấp. Lô 15 giây của C chạy đến tệp cuối cùng trước khi cơ chế bảo vệ năm phút dừng lại; tệp đó được hoàn tất riêng trong một phiên mới với cùng mô hình và độ dài đoạn. Điểm mức độ khớp đã làm tròn giống hệt nhau ở cả ba nhánh:

| Bản ghi | 30 giây | 15 giây |
|---|---:|---:|
| Yêu cầu của khách hàng | 1.000 | 1.000 |
| Hướng dẫn toàn bộ dự án | 0.717 | 0.752 |
| Đánh giá sản phẩm | 0.926 | 0.543 |
| Lập kế hoạch dự án | 0.876 | 0.570 |
| Cuộc gọi hỗ trợ | 0.988 | 0.988 |
| Thiết lập hội thảo | 0.940 | 0.933 |
| **Trung bình không trọng số** | **0.908** | **0.798** |

Các đoạn ngắn hơn cải thiện điểm của tệp dài nhưng làm giảm đáng kể điểm ở hai tệp khác, nên không đạt phép sàng lọc đã định trước và các mẫu vẫn giữ đoạn 30 giây. Đây là mỗi thiết lập chỉ chạy một lần trên một biến thể CPU, với tệp cuối của C# được chạy riêng; các kết quả này không chứng minh được tính tương đương nói chung, độ chính xác hoặc nguyên nhân của các phần bị lược bỏ. Hãy đối chiếu toàn bộ bản chép lời với bản ghi âm.

### Phần 8: so sánh chạy lặp lại

Mỗi nhánh có thêm một lượt đánh giá mô hình mặc định không chỉnh sửa, chạy tuần tự trên cùng máy Windows x64, với cùng tập dữ liệu, các biến thể câu lệnh, phiên bản SDK và biến thể mô hình như những lượt chạy đã hoàn tất ở trên. Python và JavaScript sử dụng `Phi-3.5-mini-instruct-generic-cpu:2`; C# sử dụng `phi-3.5-mini-instruct-trtrtx-gpu:2`. Cả ba lượt chạy lặp lại đều hoàn tất.

Trước các lượt chạy lặp lại, phép kiểm tra này xác định ngưỡng sàng lọc thực tiễn cho các điểm số đã hiển thị và làm tròn: chênh lệch tuyệt đối tối đa 0,05 đối với điểm tổng hợp, 0,10 đối với từng điểm quy tắc và một điểm đối với mỗi điểm giám khảo trên thang 1–5. Ngưỡng tổng hợp là phép sàng lọc năm điểm phần trăm; ngưỡng quy tắc cho phép thay đổi nhỏ về mức độ bao phủ từ khóa rời rạc, còn ngưỡng giám khảo cho phép chênh lệch một bậc thứ tự. Đây là các lựa chọn so sánh, không phải giới hạn được xác lập bằng thống kê hay bảo đảm về chất lượng.

| Nhánh | Điểm tổng hợp cơ sở: lần đầu → lặp lại | Điểm tổng hợp chuyên biệt: lần đầu → lặp lại | So sánh theo từng trường hợp |
|---|---|---|---|
| Python | 0.95 → 0.95 | 0.97 → 0.97 | Cả mười điểm quy tắc, điểm giám khảo, tỷ lệ từ khóa và kiểm tra độ dài/đối với thuật ngữ bị cấm đều không thay đổi. |
| JavaScript | 0.95 → 0.95 | 0.97 → 0.97 | Cả mười điểm quy tắc, điểm giám khảo, tỷ lệ từ khóa và kiểm tra độ dài/đối với thuật ngữ bị cấm đều không thay đổi. |
| C# | 0.93 → 0.95 | 0.94 → 0.96 | Bảy trong mười điểm quy tắc thay đổi; ba điểm vượt ngưỡng dung sai 0,10 cho mỗi trường hợp. Cả mười điểm giám khảo vẫn là/5/5, và các kiểm tra độ dài không thay đổi. Một kiểm tra thuật ngữ bị cấm chuyển từ không đạt sang đạt. |

Đối với C#, các điểm quy tắc thay đổi như sau: trường hợp cơ sở 2: 0,87 → 1,00, 3: 0,93 → 0,87 và 4: 0,87 → 1,00; trường hợp chuyên biệt 1: 1,00 → 0,93, 2: 1,00 → 0,93, 3: 0,87 → 0,93 và 4: 0,67 → 0,93. Thay đổi về thuật ngữ bị cấm xảy ra ở trường hợp chuyên biệt 4. Mọi thay đổi điểm tổng hợp đều nằm trong ngưỡng sàng lọc 0,05; ở cấp độ từng trường hợp, C# có mức biến động vượt ngưỡng sàng lọc điểm quy tắc dù kết quả tổng hợp vẫn đạt. Các mẫu không xác định ngưỡng đạt tổng thể cho từng trường hợp.

Đây là những quan sát từ hai lượt chạy mỗi nhánh, không phải bằng chứng về khả năng tái lập nói chung hay độ chính xác thực tế. Các điểm số hiển thị giống nhau không chứng minh phản hồi của mô hình giống hệt nhau.

## Kiểm tra và hạn chế

| Kiểm tra | Kết quả |
|---|---|
| `python -m unittest discover -s python/tests -v` | Mười lăm bài kiểm tra Python có trọng tâm đều đạt, bao gồm đầu ra kết quả công cụ và xử lý câu trả lời trống, xử lý lỗi của bộ tạo âm thanh, phân tích cú pháp giám khảo, chia đoạn WAV dài, dọn dẹp luồng của người viết và định dạng khung yêu cầu sửa đổi của bộ điều phối. |
| Kiểm tra hồi quy biên tập viên Capstone | Hai bài kiểm tra Python, hai bài kiểm tra JavaScript và một bộ kiểm thử C# kiểm tra các quyết định chấp nhận, yêu cầu chỉnh sửa và không đúng định dạng. Các bài kiểm tra Python và JavaScript cũng bao gồm sự kiện lỗi trên đường dẫn ban đầu và đường dẫn chỉnh sửa. Cả hai dự án# Capstone đều được biên dịch với cảnh báo được xem là lỗi. |
| Kiểm tra hồi quy chia đoạn WAV | Chín bài kiểm tra liên nhánh đã cấu hình đều đạt, bao gồm tiêu đề của sáu tệp WAV có sẵn trong kho, các đoạn chuẩn và có đệm, bảo toàn PCM từng byte và từ chối đầu vào không hợp lệ trong JavaScript và C#. Lượt chạy chỉ có JavaScript đạt bốn bài kiểm tra và bỏ qua năm trường hợp liên nhánh khi chưa cấu hình bộ kiểm thử. |
| Biên dịch Python | Cả 20 tệp Python nguồn tiếng Anh được theo dõi đều biên dịch thành công bằng các đường dẫn đầu ra riêng biệt, ngắn. |
| Kiểm tra nhanh web Python | Với các tác tử được mô phỏng, ứng dụng kiểm thử FastAPI trả về các tệp giao diện dùng chung tương ứng và 30 bản ghi NDJSON hợp lệ cho yêu cầu bài viết có hai lượt chỉnh sửa. Kiểm tra này không sử dụng mô hình đang chạy trực tiếp hay trình duyệt. |
| `node --test` trên các bài kiểm tra gọi công cụ và đánh giá | Năm bài kiểm tra đã đạt trên bản cài SDK 2.5.0 riêng biệt, bao gồm kiểm tra hồi quy câu trả lời trống mới được thêm; các phản hồi API được mô phỏng. |
| Kiểm tra phần phụ thuộc JavaScript | Các lần cài đặt thử nghiệm của cả hai tệp kê khai JavaScript đều phân giải SDK 2.5.0 và các ràng buộc phần phụ thuộc đã khai báo. Truy vấn cảnh báo cho cả hai đồ thị phần phụ thuộc đã phân giải không phát hiện vấn đề; chưa rõ mức độ đầy đủ của nguồn cảnh báo. Không tạo tệp khóa nào trong kho. |
| `node --check` | Cả 18 tệp JavaScript đều vượt qua kiểm tra cú pháp. Sau khi khôi phục tải trọng gốc tương ứng vào khu vực thử nghiệm, một phép thăm dò SDK riêng biệt và các lượt chạy mô hình được lưu đệm đã chọn đều khởi chạy thành công. |
| Kiểm tra nhanh web JavaScript | Một bản sao riêng biệt đã khởi chạy với `node --no-warnings server.mjs` và một mô hình được lưu đệm. Một yêu cầu `POST /api/article` có giới hạn trả về 200 cùng các sự kiện quy trình và nội dung một phần của người viết. Sau khi sửa đường dẫn, `GET /` và `GET /app.js` đã trả về 200 và khớp với các tệp giao diện dùng chung; không lặp lại yêu cầu POST. |
| `dotnet build -warnaserror` | Cả hai dự án Capstone đều khôi phục phần phụ thuộc và biên dịch thành công sau khi cập nhật phần phụ thuộc bản dựng. Dự án chính đã khôi phục và biên dịch với Agent Framework 1.28.0 và OpenAI 2.15.0. Phiên bản 1.29.0 được chọn là bản ổn định mới nhất nhưng không có sẵn từ nguồn đã cấu hình (`NU1102`); hành vi khi chạy chưa được xác minh. |
| `dotnet list csharp/csharp.csproj package --vulnerable --include-transitive --no-restore` | Lệnh không phát hiện gói dễ bị tổn thương nào trong các nguồn hiện tại. Điều này không chứng minh rằng các nguồn có cơ sở dữ liệu tư vấn bảo mật đầy đủ. |
| Bản dựng kiểm tra tính tương thích của dự án chính | Bản sao cục bộ theo phiên được dựng bằng danh mục Phần 2, các đoạn hội thoại Phần 5 và tiêu đề Phần 6 với Agent Framework 1.28.0. Một bộ kiểm thử riêng đã vượt qua 12 trường hợp của bộ phân tích cú pháp đánh giá trên bản sao này. |
| Kiểm tra# không có RID | Trên Windows x64, bản sao dự án cục bộ theo phiên với thuộc tính `RuntimeIdentifier` đã bị loại bỏ được dựng với cảnh báo được xem là lỗi. Sau đó, bản sao chạy trò chuyện bằng mô hình đã lưu trong bộ nhớ đệm với SDK 2.5.0; ARM64 và macOS vẫn chưa được xác minh. |
| Ruff | Các mẫu Python, bài kiểm thử, trình tạo âm thanh và API capstone đã vượt qua `ruff check` sau khi xử lý chín phát hiện. |
| Tài liệu | Một lần kiểm tra các liên kết cục bộ trong Markdown và HTML, tham chiếu hình ảnh và neo cục bộ không phát hiện lỗi nào trong số 136 tham chiếu. Sau khi sửa liên kết nền tảng, 58 URL công khai cùng các neo được tham chiếu đã phản hồi thành công. Chín ví dụ cục bộ, ba mã định danh namespace XML và một URL dịch vụ gói đã bị loại trừ. Lần kiểm tra này không bao quát mọi định dạng liên kết Markdown hay thực thi mọi đoạn mã. |
| Tài nguyên hình ảnh và âm thanh | Cả 18 hình ảnh được theo dõi đều phân tích được dưới dạng SVG hoặc vượt qua kiểm tra CRC PNG và luồng hình ảnh. Cả sáu tệp WAV được theo dõi đều có tiêu đề đọc được. Một lần chạy thử trên Windows đã tạo sáu tệp WAV bằng pyttsx3 2.99; tập lệnh đã cập nhật tạo và kiểm tra riêng một tệp WAV ngắn, đồng thời bỏ qua đúng cách khi chạy lần thứ hai. |
| Mermaid CLI | Một bản cài đặt thử của manifest gốc với các tập lệnh bị tắt đã kết xuất một sơ đồ thử nghiệm nhỏ thành SVG bằng trình duyệt Edge cục bộ có sẵn. Kho lưu trữ không có `.mmd` tệp mã nguồn nào được theo dõi. |
| Tài nguyên được tạo | Không có tệp đã dịch, tài nguyên mô hình hay âm thanh được tạo nào được đưa vào các commit làm mới. |
| Tập lệnh xác thực NPU | `tests/validate-npu-workaround.tests.ps1` đã vượt qua các trường hợp mô phỏng thành công và thất bại trong Windows PowerShell và PowerShell 7. Trên Windows x64, bước kiểm tra trước thực tế đã dừng tại `NU1102` trước khi chạy các mẫu; việc thực thi trên NPU chưa được xác nhận. |

Yêu cầu Whisper Python đầu tiên không chia đoạn đã cắt cụt bản ghi âm dài 34,9 giây. Khi chia đoạn, bản ghi âm dài 251,8 giây đã xử lý đến câu cuối cùng. Cả ba track đều trả về văn bản cho cả sáu bản ghi âm đi kèm bằng các bản sao xác thực chỉ dùng bộ nhớ đệm. `whisper-tiny` Đây là bằng chứng về mức độ bao phủ được cải thiện, không phải kiểm thử hoàn chỉnh về chất lượng phiên âm hay tính tương đương giữa các ngôn ngữ. JavaScript và C# hiện xác định được các chunk định dạng và dữ liệu RIFF; Python sử dụng bộ phân tích cú pháp chuẩn `wave` của nó.

Trong các lần kiểm tra sáu tệp, các lệnh là `python <validation-copy>/foundry-local-whisper.py`, `node <validation-copy>/whisper-corrected-cache.mjs` và `dotnet run --project <validation-copy>/csharp.csproj --no-build -- whisper`. Các bản sao sử dụng thư mục WAV đi kèm và mô hình CPU được lưu trong bộ nhớ đệm, đồng thời từ chối tải mô hình; chúng không kiểm tra cấu hình mặc định `whisper-medium` . Lần chạy khám phá toàn bộ bài kiểm thử JavaScript bị chặn do thiếu các phần phụ thuộc trong bản checkout ở hai bài kiểm thử khác; các bài kiểm thử WAV và trình chỉnh sửa được nhắm mục tiêu đã vượt qua.

Các mẫu đánh giá hiện chấp nhận điểm số JSON thuần hoặc điểm số có thể nhận diện rõ trong văn bản không phải JSON, đồng thời thông báo khi thiếu phần giải thích. Các phản hồi đánh giá không hợp lệ khác sẽ dừng lần chạy thay vì tạo điểm số mặc định. Các bài thực hành được rà soát sử dụng cấu trúc workshop hiện có và bổ sung giải thích cùng lưu ý có trọng tâm, nhưng chưa đáp ứng đồng đều toàn bộ danh sách kiểm tra dành cho người mới viết—bao gồm ví dụ mã theo từng bước và phần giới thiệu mục. Cần rà soát thêm về phương pháp sư phạm trước khi tuyên bố tuân thủ đầy đủ phong cách.

## Trạng thái issue và pull request

Truy vấn chỉ đọc ngày 2026-12-13 trả về ba issue đang mở, không có pull request đang mở và không có issue nào được đóng trong 90 ngày trước đó. Cả ba issue đang mở đều không có nhãn hay người được giao; #issue 7 không có hoạt động trong hơn 60 ngày. Các đề xuất bên dưới không phải là thao tác trên GitHub.

| Issue | Phần / ngôn ngữ | Danh mục | Mức độ nghiêm trọng | Trạng thái | Trùng lặp / thượng nguồn | Hành động đề xuất |
|---|---|---|---|---|---|---|
| [#7](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/7) | SDK Python | SDK/Thay đổi API | Cao | Được xác nhận trên `origin/main`: phần phụ thuộc và các câu lệnh import 0.x được báo cáo vẫn còn. Nhánh làm mới chuyển đổi các mẫu. | — | Rà soát việc chuyển đổi trước khi quyết định có đóng issue hay không. |
| [#29](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/29) | Cài đặt / Windows ARM64 | Phần cứng / bộ cài đặt | Cao | Không tái hiện được lỗi cài đặt ban đầu trên ARM64. Tài nguyên bản phát hành được báo cáo trả về HTTP 200 cho yêu cầu HEAD. | Liên quan đến #30; chưa xác nhận tính tương đương cơ bản. | Yêu cầu kết quả cài đặt ARM64 mới trước khi quyết định xử lý. |
| [#30](https://github.com/microsoft-foundry/Foundry-Local-Lab/issues/30) | Cài đặt / Windows x64 | Bộ cài đặt | Cao | Ảnh chụp màn hình ban đầu cho thấy lỗi 404. Tài nguyên bản phát hành được báo cáo trả về HTTP 200 cho yêu cầu HEAD; chưa thử cài đặt lại. | Liên quan đến #29; khác kiến trúc. | Yêu cầu kết quả cài đặt x64 mới trước khi quyết định xử lý. |

| PR | Tiêu đề | Loại | CI | Xung đột | Rủi ro | Hành động đề xuất |
|---|---|---|---|---|---|---|
| — | Không có pull request đang mở nào được trả về | — | — | — | — | Không cần hành động. |

Không có nhãn, bình luận, issue nào được đóng hay hợp nhất. Trạng thái issue ở trên là ảnh chụp tại một thời điểm, không phải bản tái hiện đầy đủ.

## Phát hiện về nội dung và xác thực

| ID | Khu vực | Phát hiện | Danh mục | Mức độ nghiêm trọng | Quyết định / bằng chứng | Issue liên quan |
|---|---|---|---|---|---|---|
| C1 | Phần 8 / tất cả track | Đầu ra của bộ đánh giá có thể khiến Python gặp lỗi hoặc âm thầm tạo điểm số mặc định. | Mẫu bị lỗi | Trung bình | Đã sửa việc phân tích cú pháp và bổ sung các bài kiểm thử tập trung cho Python và JavaScript. Các lần chạy bằng mô hình mặc định và một lần chạy lặp lại đều hoàn tất cả hai bảng điểm ở cả ba track; các lần chạy mô hình nhỏ trước đó dừng lại do đầu ra đánh giá không hợp lệ. C# cho thấy có khác biệt giữa các trường hợp trong lần chạy lặp lại; khả năng tái lập trên phạm vi rộng hơn vẫn chưa được xác minh. | — |
| C2 | Phần 10 | Kho công thức Olive được liên kết trả về HTTP 404. | Liên kết hỏng | Thấp | Đã thay liên kết bằng tài liệu Olive có thể truy cập; hướng dẫn Microsoft Learn hiện tại vẫn liên kết đến kho lưu trữ không khả dụng. Báo cáo thượng nguồn là một khả năng, nhưng chưa được gửi. | — |
| C3 | Tập lệnh xác thực NPU | Tập lệnh sử dụng đường dẫn checkout cục bộ được ghi cứng và xác nhận thiết bị, phiên bản cùng kết quả thực thi trong quá khứ. | Tập lệnh | Trung bình | Đã sửa đường dẫn và phần báo cáo, thêm bước kiểm tra trước khi dựng, đồng thời gắn nhãn các chỉ dấu trong nhật ký là chưa có tính kết luận. Lần chạy NPU thực tế vẫn bị chặn. | — |
| C4 | Dự án chính# / C | Không có Agent Framework 1.29.0 trên nguồn gói đã cấu hình. | Tính khả dụng của phần phụ thuộc | Cao | Đã chọn phiên bản ổn định 1.28.0; dự án thực tế đã khôi phục phần phụ thuộc và dựng thành công, còn một bản sao dùng mô hình được lưu trong bộ nhớ đệm đã chạy thử các lệnh gọi hoàn tất và truyền dữ liệu của Agent Framework. Các bản phát hành sau này và lần chạy bằng mô hình mặc định vẫn chưa được xác minh. | — |
| C5 | JavaScript / tất cả mẫu và capstone | Các bản cài đặt SDK tắt tập lệnh không có đầy đủ tải trọng runtime gốc. | Môi trường / Cài đặt SDK | Cao | Đã khôi phục riêng các tải trọng gốc tương ứng trong môi trường thử; quá trình khởi động SDK 2.5.0 và các lần chạy được chọn bằng mô hình lưu trong bộ nhớ đệm đã thành công. Bản cài đặt mặc định và các mẫu còn lại vẫn chưa được xác minh. | — |
| C6 | Cài đặt / Windows | Đã báo cáo lỗi 404 của bộ cài đặt cho ARM64 và x64. | Cài đặt runtime / mô hình | Cao | Cả hai URL tài nguyên trong quá khứ đều trả về HTTP 200 cho yêu cầu HEAD; chưa kiểm tra lại việc cài đặt gói và thực thi trên ARM64. | #29, #30 |
| C7 | Phần 12 / JavaScript | Máy chủ web phân giải UI dùng chung vào bên dưới `src` thay vì thư mục gốc của capstone, nên các yêu cầu tệp tĩnh trả về 404. | Ứng dụng bị lỗi | Trung bình | Đã sửa đường dẫn tương đối đến UI; máy chủ cô lập trả về đúng các tệp HTML và JavaScript. | — |
| C8 | Phần 9 / trình tạo âm thanh | Tập lệnh báo hoàn tất thành công ngay cả khi thiếu tệp WAV hoặc tệp rỗng. | Tập lệnh bị lỗi | Trung bình | Đã tạo lỗi khi đầu ra bị thiếu hoặc rỗng, dừng engine khi thất bại và thêm các bài kiểm thử tập trung. | — |
| C9 | Phần 9 / JavaScript | Một bản phiên âm ngắn trả về văn bản đọc được nhưng không báo thời lượng âm thanh với SDK 1.2.4 và 2.5.0. | SDK / Hành vi API | Thấp | So sánh metadata thời lượng với hợp đồng SDK hiện tại trước khi cân nhắc gửi báo cáo thượng nguồn. | — |
| C10 | Phần 7 và 12 / Python | Thông báo sửa đổi là các tuple và mảng đánh giá cuối cùng thiếu ký tự kết thúc dòng, làm hỏng định dạng NDJSON; các sự kiện hoàn tất của lần sửa đổi cuối cũng bị bỏ sót. | Ứng dụng bị lỗi | Trung bình | Đã sửa định dạng và sự kiện trạng thái cuối; các bài kiểm thử tập trung bao quát việc chấp nhận, hai lần sửa đổi và phản hồi HTTP giả lập. Một lần chạy trực tiếp đã truyền NDJSON hợp lệ nhưng không đến được trình chỉnh sửa trong vòng mười phút. | — |
| C11 | Phần 7 và 12 / tất cả track | Đầu ra trình chỉnh sửa không hợp lệ được xem là chấp nhận, khiến một bài viết chưa được rà soát vẫn có thể xuất hiện như đã được phê duyệt. | Ứng dụng bị lỗi | Cao | Từ chối các quyết định không hợp lệ hoặc không nhận diện được trong Python, JavaScript và cả hai ứng dụng C# ; các backend web phát ra lỗi. Bài kiểm thử ngoại tuyến tập trung bao quát từng track. | — |
| C12 | Phần 9 / JavaScript và C# | Các bộ chia đoạn giả định tiêu đề WAV dài 44 byte, nhưng cả sáu bản ghi âm đi kèm đều bắt đầu dữ liệu âm thanh ở byte 46. | Mẫu bị lỗi | Trung bình | Phân tích các chunk RIFF và giữ nguyên khung PCM; các bài kiểm thử xuyên track so sánh dữ liệu chunk từng byte, còn các bản sao xác thực dùng mô hình lưu trong bộ nhớ đệm đã phiên âm cả sáu tệp. | — |
| C13 | Trò chuyện JavaScript gốc | Mặc định `phi-3.5-mini` quá trình tạo không cấp phát được bộ nhớ đệm ngữ cảnh trên Windows x64. | SDK / hành vi mô hình | Cao | Đã bổ sung hướng dẫn khắc phục sự cố; giới hạn đầu ra nhỏ hơn không chứng minh được rằng lần chạy mặc định có thể hoàn tất an toàn. Hãy tái hiện và điều tra việc cấp phát ngữ cảnh trước khi gửi báo cáo thượng nguồn. | — |
| C14 | Nhà cung cấp thực thi C# / C | Việc chọn nhà cung cấp và mô hình dẫn đến lỗi suy luận. | SDK / lựa chọn nhà cung cấp | Cao | Ban đầu, trò chuyện mặc định và việc khởi chạy web thất bại sau khi thiết lập nhà cung cấp CUDA lỗi và mô hình RTX TensorRT được chọn; một lần chạy đánh giá sau đó thành công sau khi thiết lập nhà cung cấp. Biến thể NPU OpenVINO gọi công cụ thất bại do thiếu một hàm runtime thử nghiệm. Whisper CUDA mặc định thất bại trong quá trình suy luận với lỗi thiếu NVRTC và lỗi cuDNN. Tải xuống biến thể CPU cô lập thất bại ở cả tám khu vực ứng viên, nên không bổ sung phương án dự phòng. | — |
| C15 | Phần 11 / tất cả track | Bài thực hành yêu cầu người học so sánh câu trả lời với kết quả công cụ, nhưng các mẫu không hiển thị kết quả được trả về. | Đầu ra mẫu | Trung bình | In từng kết quả công cụ mô phỏng trước câu trả lời cuối cùng ở cả ba track. Các bài kiểm thử hồi quy đầu ra của Python và JavaScript đã vượt qua; lần chạy Python mặc định hiển thị kết quả, và C# đã vượt qua bản dựng nghiêm ngặt; đầu ra trực tiếp của C# vẫn chưa được xác minh. | — |
| C16 | Phần 11 / tất cả track | Mô hình có thể trả về nội dung câu trả lời rỗng sau khi gọi công cụ, trong khi các mẫu lại báo tiến trình thành công hoặc không hiển thị câu trả lời hữu ích. | Xử lý lỗi trong mẫu | Trung bình | Báo lỗi khi câu trả lời trực tiếp hoặc câu trả lời sau khi gọi công cụ bị rỗng. Các bài kiểm thử tập trung của Python và JavaScript bao quát cả hai trường hợp; các lần kiểm tra Qwen3 trực tiếp đã chạy qua lỗi sau khi gọi công cụ ở cả hai track. C# đã vượt qua bản dựng nghiêm ngặt nhưng đường đi câu trả lời trực tiếp của nó vẫn chưa được xác minh. | — |
| C17 | Phần 12 / UI dùng chung | Sau khi trình chỉnh sửa gặp lỗi trong lần sửa đổi C# , UI hiển thị lỗi nhưng huy hiệu của cả bốn tác tử vẫn cho biết `done`. | Báo cáo trạng thái | Trung bình | Đã thêm sự kiện bắt đầu nghiên cứu khi sửa đổi ở tất cả các track và sự kiện bắt đầu trình chỉnh sửa trong luồng sửa đổi C# và JavaScript. Một luồng JavaScript xác định được, lần lượt sửa đổi rồi gặp lỗi, chạy trong Edge đã hiển thị lỗi và để huy hiệu trình chỉnh sửa ở trạng thái `running`chứ không phải `error`. Việc xử lý trạng thái lỗi của UI dùng chung và một bài kiểm thử hồi quy trình duyệt đạt yêu cầu vẫn còn cần thực hiện. | — |
| C18 | Phần 9 / âm thanh dài | Bản phiên âm Python và JavaScript mặc định đã bỏ sót nhiều đoạn đáng kể dù xử lý đến câu cuối cùng. | Mô hình / hành vi SDK | Cao | Một phép so sánh CPU trên sáu tệp và ba track cho thấy đoạn 15 giây cải thiện điểm số của một tệp dài nhưng làm giảm đáng kể điểm số của hai tệp khác. Giữ nguyên đoạn 30 giây và bổ sung hướng dẫn cho người học; nguyên nhân, chiến lược chia đoạn đáng tin cậy và tính tương đương trên phạm vi rộng hơn vẫn chưa được xác minh. | — |

Các vấn đề đã biết trong quá khứ 1–3 và 5 liên kết đến báo cáo thượng nguồn đã đóng với trạng thái hoàn tất; các lần đóng đó không chứng minh SDK hiện tại đã được xác thực trên phần cứng Snapdragon. Gói SDK 2.5.0 hiện tại có chứa `net8.0`, `net9.0` và `netstandard2.0` các assembly. Vấn đề Whisper của JavaScript vẫn chưa được xác minh và chưa có liên kết issue tương ứng nào được xác nhận.

## Rà soát bảo mật

Một đợt rà soát riêng tư, có trọng tâm đã kiểm tra nội dung làm mới và các ranh giới liên quan trong kho lưu trữ. Đợt rà soát không xác định được vấn đề có thể khai thác nào đặc thù của lần làm mới. Một lần quét regex trên các bản vá commit của nhánh không tìm thấy kết quả khớp với các mẫu khóa riêng, token và chuỗi kết nối được kiểm tra; nội dung nhị phân và các định dạng bí mật không được nhận diện nằm ngoài phạm vi. Một lần kiểm tra lịch sử trước đó bao quát 1.654 blob văn bản nhưng bỏ qua 611 blob nhị phân và hai blob lớn hơn 2 MiB. Không lần kiểm tra nào thay thế được một đợt quét bí mật chuyên biệt trên toàn bộ lịch sử.

Các truy vấn GitHub Advisory Database bao quát 359 phiên bản riêng biệt từ môi trường xác thực Python cục bộ và đồ thị phần phụ thuộc npm cùng NuGet đã lưu trong bộ nhớ đệm. Kết quả được lưu riêng để maintainer rà soát. Đây là ảnh chụp các phiên bản đã phân giải, không phải cuộc kiểm tra mọi phiên bản mà manifest cho phép hay mọi phần phụ thuộc đặc thù nền tảng. Không thể xác định các thiết lập bảo mật của kho lưu trữ.

## Tài liệu tham khảo

- [Tài liệu tham khảo Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Hướng dẫn chuyển đổi Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Hướng dẫn âm thanh gốc của Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Hướng dẫn biên dịch mô hình tùy chỉnh của Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models)
- [Trình tạo mô hình ONNX Runtime GenAI](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md)

## Các bước tiếp theo được đề xuất

1. Xác thực các mô hình mặc định của dự án C# # chính và cân nhắc các bản phát hành Agent Framework mới hơn sau khi xem ghi chú phát hành của chúng.
2. Chạy từng mẫu mô hình mặc định và tất cả backend Zava trên Windows và macOS, bao gồm phát trực tuyến, bản sửa đổi, đánh giá, phiên âm và chất lượng kết quả gọi công cụ. Ghi lại biến thể mô hình và phần cứng.
3. Xác thực toàn bộ quy trình chuyển đổi và đăng ký Qwen3, hoặc thay thế bằng một quy trình đã được xác minh và cập nhật.
4. Kiểm tra lại các vấn đề đã biết trong quá khứ trên phần cứng liên quan. Hoàn tất các luồng công việc riêng biệt về issue, pull request và bảo mật riêng tư trước khi tuyên bố đã xác thực toàn bộ kho lưu trữ.
5. Thêm quy trình pull request không phụ thuộc mô hình trên Windows và macOS để khôi phục các phần phụ thuộc, biên dịch và kiểm tra lint Python, chạy các bài kiểm thử Python và JavaScript trọng tâm, kiểm tra cú pháp JavaScript và xây dựng cả ba dự án C# #.# Thêm một bài kiểm tra smoke.

## Danh sách hành động dành cho người duy trì

- **Pull request:** Ảnh chụp nhanh trước đó không ghi nhận pull request nào đang mở. Bản cập nhật hiện đã được mở dưới dạng #31; hãy xem xét các khoảng trống xác thực được liệt kê trước khi hợp nhất.
- **Issue:** Yêu cầu người báo cáo #29 và #30 thử lại các quy trình cài đặt tương ứng. Xem xét bản #7 trước khi quyết định có đóng hay không. Không đề xuất đóng hay hợp nhất nếu chưa có xác nhận của người duy trì.
- **Dự án upstream:** Hướng dẫn mô hình tùy chỉnh trên Microsoft Learn liên kết đến kho lưu trữ công thức Olive không khả dụng. Hãy báo cáo liên kết tài liệu này lên upstream sau khi xác nhận đúng kênh; chưa có issue upstream nào được gửi.
- **Tình trạng cộng đồng và bảo mật:** Cân nhắc hướng dẫn tiêu chuẩn của Microsoft về `SECURITY.md` và đóng góp/cho dự án. Chưa xác định được các cài đặt bảo mật của kho lưu trữ. Người duy trì nên xác minh và bật, khi phù hợp, cảnh báo và cập nhật bảo mật của Dependabot, tính năng quét bí mật kèm bảo vệ khi push, và CodeQL.
- **Bí mật:** Không có sẵn công cụ quét toàn bộ lịch sử chuyên dụng, vì vậy không thể đưa ra kết luận về việc luân chuyển bí mật.
- **Môi trường chạy và mô hình:** Hoàn tất các lượt chạy mô hình mặc định, đặc biệt là các trường hợp cấp phát JavaScript gốc và chọn nhà cung cấp C# #; các lượt chạy trên macOS và NPU vẫn chưa được xác minh. Đánh giá riêng các phiên bản Agent Framework mới hơn.

### Bản nháp báo cáo upstream

Các ứng viên báo cáo upstream này chỉ là bản nháp. Hãy xác nhận đúng kho lưu trữ và tái hiện hành vi trước khi gửi báo cáo.

**Cấp phát ngữ cảnh JavaScript gốc**

> **Tiêu đề:** Chat gốc Phi-3.5 mặc định thử cấp phát bộ nhớ đệm ngữ cảnh lớn
>
> Trên Windows x64, Foundry Local JavaScript SDK 2.5.0 đã tải `Phi-3.5-mini-instruct-generic-cpu:2`, nhưng `ChatSession.processStreamingRequest()` không cấp phát được bộ nhớ đệm khóa-giá trị cho ngữ cảnh 131.072 token. Giới hạn đầu ra không giúp hoàn tất lượt chạy đã được xác minh. Vui lòng làm rõ cách giới hạn cấp phát ngữ cảnh gốc và liệu độ dài ngữ cảnh mà mô hình báo cáo có đúng như dự kiến hay không.

**Lựa chọn mô hình có xét đến nhà cung cấp C# #**

> **Tiêu đề:** Đã chọn biến thể TensorRT RTX sau khi thiết lập nhà cung cấp CUDA thất bại
>
> Trên Windows x64 với Foundry Local C# # SDK 2.5.0, quá trình tải xuống nhà cung cấp CUDA thất bại trong khi các nhà cung cấp khác đã đăng ký. Tra cứu mặc định `phi-3.5-mini` đã chọn một biến thể TensorRT RTX, nhưng quá trình tải biến thể đó thất bại vì thiếu `onnxruntime-genai-cuda.dll` . Vui lòng làm rõ cách ứng dụng nên chọn một biến thể có thể sử dụng sau khi thiết lập nhà cung cấp chỉ thành công một phần.

**Liên kết tài liệu về mô hình tùy chỉnh**

> **Tiêu đề:** Hướng dẫn biên dịch mô hình tùy chỉnh liên kết đến công thức Olive không khả dụng
>
> Hướng dẫn biên dịch mô hình tùy chỉnh của Foundry Local liên kết đến một kho lưu trữ công thức Olive trả về HTTP 404 khi được kiểm tra. Vui lòng xác nhận vị trí hiện tại của công thức và cập nhật liên kết. Workshop liên kết đến tài liệu Olive như một phương án thay thế tạm thời.

**Siêu dữ liệu thời lượng âm thanh JavaScript**

> **Tiêu đề:** Làm rõ siêu dữ liệu thời lượng do phiên âm âm thanh gốc trả về
>
> Trong lần kiểm tra chỉ dùng bộ nhớ đệm trên Windows x64 với Foundry Local JavaScript SDK 2.5.0 và `whisper-tiny`, một tệp WAV ngắn trả về văn bản phiên âm nhưng không thấy thời lượng âm thanh. Vui lòng xác nhận liệu siêu dữ liệu thời lượng có được mong đợi hay không; nếu có, hãy ghi lại cách lấy siêu dữ liệu đó. Hãy tái hiện bằng SDK hiện tại trước khi gửi báo cáo.

**Whisper bỏ sót nội dung trong âm thanh dài**

> **Tiêu đề:** Whisper medium có thể bỏ sót phần lớn yêu cầu âm thanh dài 30 giây
>
> Trên Windows x64 với Python SDK 2.5.0 và `openai-whisper-medium-generic-cpu:4`, khoảng thời gian 30–60 giây trong `zava-full-project-walkthrough.wav` của workshop chỉ trả về `the` khi dùng tùy chọn tiếng Anh. Hai yêu cầu riêng biệt dài 15 giây cho cùng khoảng thời gian đó trả về nhiều lời nói hơn đáng kể. Các mẫu Python và JavaScript không sửa đổi cũng bỏ sót các đoạn trong toàn bộ đầu ra. Vui lòng điều tra độ dài yêu cầu dự kiến và liệu hành vi này có chỉ xảy ra với biến thể mô hình hoặc môi trường chạy cụ thể hay không. Đây là bản nháp; chưa có issue upstream nào được gửi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->