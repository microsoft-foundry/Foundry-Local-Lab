# Nhật ký thay đổi — Foundry Local Workshop

Tất cả thay đổi đáng chú ý đối với workshop này được ghi lại bên dưới.

---

## Chưa phát hành — cập nhật SDK và workshop

### Đã thay đổi
- Đã chuyển Python, JavaScript và C# các mẫu và phần phụ trợ Zava sang API Foundry Local SDK hiện hành, bao gồm trình kết nối Python Agent Framework và các phiên âm thanh gốc.
- Đã cập nhật các điều kiện tiên quyết của workshop thành Python 3.11–3.14, Node.js 22+ và .NET 10, đồng thời đồng bộ các yêu cầu về engine của gói JavaScript.
- Đã làm mới hướng dẫn thực hành tiếng Anh và README để sử dụng các lệnh CLI hiện hành, khám phá khả năng của mô hình, vòng đời SDK và đăng ký mô hình tùy chỉnh.
- Đã làm rõ những vấn đề đã biết trong quá khứ nào vẫn cần được xác thực bằng các phiên bản SDK và phần cứng hiện hành.
- Đã thêm báo cáo xác thực và khôi phục các bài thực hành có hướng dẫn về SDK và agent.
- Đã khiến tập lệnh xác thực NPU không phụ thuộc vào một bản sao mã nguồn hay mô tả phần cứng cụ thể.
- Đã chọn Agent Framework 1.28.0 cho dự án C# chính và ghi chú phiên bản này trong bài thực hành agent đơn.
- Đã cập nhật JavaScript SDK lên 2.5.0 và sử dụng các phiên gốc cho trò chuyện và phiên âm.

### Đã sửa
- Xử lý nhất quán các phản hồi bất ngờ từ bộ đánh giá trong mọi mẫu đánh giá, không tự tạo điểm mặc định.
- Đã thay liên kết công thức Olive không khả dụng bằng tài liệu Olive có thể truy cập.
- Đã sửa đường dẫn của máy chủ web JavaScript đến giao diện người dùng Zava dùng chung.
- Đã cập nhật liên kết thông tin nền tảng sau khi điểm neo ở nguồn thượng nguồn thay đổi.
- Bỏ qua các tệp WAV mẫu mới được tạo và các biến thể tệp môi trường cục bộ.
- Báo lỗi nếu thiếu hoặc tệp âm thanh được tạo bị rỗng, đồng thời đếm riêng các tệp hiện có.
- Đã xử lý các phát hiện lint trong mẫu Python và bài thực hành cuối khóa.
- Đảm bảo các sự kiện chỉnh sửa và đánh giá cuối cùng của bài thực hành Python được đóng khung đúng cách dưới dạng NDJSON.
- Từ chối các quyết định không hợp lệ của trình chỉnh sửa bài thực hành cuối khóa thay vì coi chúng là chấp thuận.
- Giữ nguyên âm thanh PCM từ các tệp WAV có thêm các chunk RIFF mở rộng hoặc bổ sung trong các mẫu JavaScript và C# về phiên âm.
- Sửa số phần, thời lượng và hướng dẫn tạo trong hướng dẫn âm thanh mẫu.

---

## 2026-03-11 — Phần 12 & 13, Giao diện web, Viết lại Whisper, WinML/Sửa lỗi QNN và xác thực

### Đã thêm
- **Phần 12: Xây dựng giao diện web cho Zava Creative Writer** — hướng dẫn thực hành mới (`labs/part12-zava-ui.md`) với các bài tập về NDJSON truyền luồng, trình duyệt `ReadableStream`, huy hiệu trạng thái agent trực tiếp và truyền luồng văn bản bài viết theo thời gian thực
- **Phần 13: Hoàn tất Workshop** — bài thực hành tổng kết mới (`labs/part13-workshop-complete.md`) với phần tổng kết cả 12 phần, các ý tưởng mở rộng và liên kết tài nguyên
- **Giao diện người dùng Zava:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — HTML thuần dùng chung/CSS/giao diện trình duyệt JS được cả ba phần phụ trợ sử dụng
- **Máy chủ HTTP JavaScript:** `zava-creative-writer-local/src/javascript/server.mjs` — máy chủ HTTP kiểu Express mới, bao bọc bộ điều phối để truy cập qua trình duyệt
- **Phần phụ trợ ASP.NET Core C# Phần phụ trợ ASP.NET Core:** `zava-creative-writer-local/src/csharp-web/Program.cs` và `ZavaCreativeWriterWeb.csproj` — dự án API tối giản mới, phục vụ giao diện người dùng và truyền luồng NDJSON
- **Trình tạo mẫu âm thanh:** `samples/audio/generate_samples.py` — tập lệnh TTS ngoại tuyến sử dụng `pyttsx3` để tạo các tệp WAV theo chủ đề Zava cho Phần 9
- **Mẫu âm thanh:** `samples/audio/zava-full-project-walkthrough.wav` — mẫu âm thanh dài hơn mới để kiểm thử phiên âm
- **Tập lệnh xác thực:** `validate-npu-workaround.ps1` — tập lệnh PowerShell tự động để xác thực giải pháp khắc phục NPU/QNN trên mọi mẫu C# mẫu
- **Sơ đồ SVG Mermaid:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **Hỗ trợ đa nền tảng WinML:** Cả 3 tệp C# `.csproj` tệp (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) hiện dùng TFM có điều kiện và các tham chiếu gói loại trừ lẫn nhau để hỗ trợ đa nền tảng. Trên Windows: `net9.0-windows10.0.26100` TFM + `Microsoft.AI.Foundry.Local.WinML` (bộ siêu tập có plugin QNN EP). Trên hệ điều hành không phải Windows: `net9.0` TFM + `Microsoft.AI.Foundry.Local` (SDK cơ sở). `win-arm64` RID được mã hóa cứng trong các dự án Zava đã được thay bằng tính năng tự phát hiện. Giải pháp khắc phục phụ thuộc bắc cầu loại trừ các tài sản gốc khỏi `Microsoft.ML.OnnxRuntime.Gpu.Linux` vốn có tham chiếu win-arm64 bị lỗi. Giải pháp khắc phục NPU try-catch trước đây đã bị xóa khỏi cả 7 tệp C/catch khắc phục NPU đã bị xóa khỏi cả 7 tệp C# tệp.

### Đã thay đổi
- **Phần 9 (Whisper):** Được viết lại đáng kể — JavaScript hiện sử dụng `AudioClient` (`model.createAudioClient()`) tích hợp sẵn trong SDK thay vì suy luận ONNX Runtime thủ công; đã cập nhật mô tả kiến trúc, bảng so sánh và sơ đồ quy trình để phản ánh cách tiếp cận JS/C# `AudioClient` so với cách tiếp cận ONNX Runtime của Python
- **Phần 11:** Đã cập nhật liên kết điều hướng (giờ trỏ đến Phần 12); đã thêm sơ đồ SVG được kết xuất cho luồng gọi công cụ và trình tự
- **Phần 10:** Đã cập nhật điều hướng để chuyển qua Phần 12 thay vì kết thúc workshop
- **Python Whisper (`foundry-local-whisper.py`):** Được mở rộng với các mẫu âm thanh bổ sung và xử lý lỗi cải thiện
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Được viết lại để sử dụng `model.createAudioClient()` cùng với `audioClient.transcribe()` thay vì các phiên ONNX Runtime thủ công
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Đã cập nhật để phục vụ các tệp giao diện tĩnh bên cạnh API
- **Zava C# console (`zava-creative-writer-local/src/csharp/Program.cs`):** Đã xóa giải pháp khắc phục NPU (hiện được xử lý bởi gói WinML)
- **README.md:** Đã thêm mục Phần 12 với các bảng mẫu mã và phần bổ sung cho backend; thêm mục Phần 13; cập nhật mục tiêu học tập và cấu trúc dự án
- **KNOWN-ISSUES.md:** Đã xóa Vấn đề #7 (C# Biến thể mô hình NPU SDK — hiện được xử lý bởi gói WinML). Đánh số lại các vấn đề còn lại thành #1–#6. Cập nhật chi tiết môi trường với .NET SDK 10.0.104
- **AGENTS.md:** Đã cập nhật cây cấu trúc dự án với các mục `zava-creative-writer-local` mới (`ui/`, `csharp-web/`, `server.mjs`); cập nhật các gói chính của C# và chi tiết TFM có điều kiện
- **các bài thực hành/part2-foundry-local-sdk.md:** Đã cập nhật `.csproj` ví dụ để thể hiện đầy đủ mẫu đa nền tảng với TFM có điều kiện, tham chiếu gói loại trừ lẫn nhau và ghi chú giải thích

### Đã xác thực
- Cả 3 dự án C# dự án (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) biên dịch thành công trên Windows ARM64
- Mẫu trò chuyện (`dotnet run chat`): mô hình tải dưới dạng `phi-3.5-mini-instruct-qnn-npu:1` qua WinML/QNN — biến thể NPU tải trực tiếp mà không chuyển sang CPU dự phòng
- Mẫu Agent (`dotnet run agent`): chạy xuyên suốt với hội thoại nhiều lượt, mã thoát 0
- Foundry Local CLI v0.8.117 và SDK v0.9.0 trên .NET SDK 9.0.312

---

## 2026-03-11 — Sửa lỗi mã, dọn dẹp mô hình, sơ đồ Mermaid và xác thực

### Đã sửa
- **Cả 21 mẫu mã (7 Python, 7 JavaScript, 7 C#):** Đã thêm `model.unload()` / `unload_model()` / `model.UnloadAsync()` dọn dẹp khi thoát để khắc phục cảnh báo rò rỉ bộ nhớ OGA (Vấn đề đã biết #4)
- **csharp/WhisperTranscription.cs:** Đã thay thế `AppContext.BaseDirectory` đường dẫn tương đối dễ lỗi bằng `FindSamplesDirectory()` cách đi ngược lên các thư mục để tìm `samples/audio` một cách đáng tin cậy (Vấn đề đã biết #7)
- **csharp/csharp.csproj:** Đã thay thế `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` bằng phương án dự phòng tự phát hiện sử dụng `$(NETCoreSdkRuntimeIdentifier)` để `dotnet run` hoạt động trên mọi nền tảng mà không cần cờ `-r` cờ ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Đã thay đổi
- **Phần 8:** Đã chuyển sơ đồ vòng lặp lặp lại dựa trên đánh giá từ sơ đồ khung ASCII thành hình SVG được kết xuất
- **Phần 10:** Đã chuyển sơ đồ quy trình biên dịch từ các mũi tên ASCII thành hình SVG được kết xuất
- **Phần 11:** Đã chuyển sơ đồ luồng gọi công cụ và trình tự thành hình SVG được kết xuất
- **Phần 10:** Đã chuyển mục "Hoàn tất Workshop!" sang Phần 11 (bài thực hành cuối cùng); thay bằng liên kết "Các bước tiếp theo"
- **KNOWN-ISSUES.md:** Đã xác thực lại toàn bộ vấn đề dựa trên CLI v0.8.117. Đã xóa các vấn đề đã khắc phục: Rò rỉ bộ nhớ OGA (đã thêm dọn dẹp), đường dẫn Whisper (FindSamplesDirectory), suy luận kéo dài HTTP 500 (không tái hiện được, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice các hạn chế (giờ hoạt động với `"required"` và chỉ định hàm cụ thể trên qwen2.5-0.5b). Đã cập nhật vấn đề JS Whisper — hiện tất cả tệp đều trả về đầu ra rỗng/đầu ra nhị phân (hồi quy từ v0.9.x, mức độ nghiêm trọng được nâng lên Major). Đã cập nhật #4 C# RID bằng giải pháp khắc phục tự phát hiện và [#497](https://github.com/microsoft/Foundry-Local/issues/497) liên kết. Còn lại 7 vấn đề đang mở.
- **javascript/foundry-local-whisper.mjs:** Đã sửa tên biến dọn dẹp (`whisperModel` → `model`)

### Đã xác thực
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — chạy thành công với thao tác dọn dẹp
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — chạy thành công với thao tác dọn dẹp
- C#: `dotnet build` thành công với 0 cảnh báo, 0 lỗi (mục tiêu net9.0)
- Cả 7 tệp Python đều vượt qua `py_compile` kiểm tra cú pháp
- Cả 7 tệp JavaScript đều vượt qua `node --check` xác thực cú pháp

---

## 2026-03-10 — Phần 11: Gọi công cụ, mở rộng API SDK và phạm vi mô hình

### Đã thêm
- **Phần 11: Gọi công cụ bằng mô hình cục bộ** — hướng dẫn thực hành mới (`labs/part11-tool-calling.md`) với 8 bài tập về lược đồ công cụ, luồng nhiều lượt, nhiều lần gọi công cụ, công cụ tùy chỉnh, gọi công cụ ChatClient và `tool_choice`
- **Mẫu Python:** `python/foundry-local-tool-calling.py` — gọi công cụ với các công cụ `get_weather`/`get_population` bằng OpenAI SDK
- **Mẫu JavaScript:** `javascript/foundry-local-tool-calling.mjs` — gọi công cụ bằng `ChatClient` (`model.createChatClient()`)
- **mẫu C# mẫu:** `csharp/ToolCalling.cs` — gọi công cụ bằng `ChatTool.CreateFunctionTool()` với OpenAI C# SDK
- **Phần 2, Bài tập 7:** gốc `ChatClient` — `model.createChatClient()` (JS) và `model.GetChatClientAsync()` (C#) làm lựa chọn thay thế cho OpenAI SDK
- **Phần 2, Bài tập 8:** Biến thể mô hình và lựa chọn phần cứng — `selectVariant()`, `variants`, bảng biến thể NPU (7 mô hình)
- **Phần 2, Bài tập 9:** Nâng cấp mô hình và làm mới danh mục — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Phần 2, Bài tập 10:** Mô hình suy luận — `phi-4-mini-reasoning` với `<think>` ví dụ phân tích thẻ
- **Phần 3, Bài tập 4:** `createChatClient` làm lựa chọn thay thế cho OpenAI SDK, kèm tài liệu về mẫu gọi lại truyền luồng
- **AGENTS.md:** Đã thêm các quy ước lập trình về gọi công cụ, ChatClient và mô hình suy luận

### Đã thay đổi
- **Phần 1:** Đã mở rộng danh mục mô hình — thêm phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b, whisper-large-v3-turbo
- **Phần 2:** Đã mở rộng các bảng tham chiếu API — đã thêm `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Phần 2:** Đánh số lại các bài tập 7-9 → 10-13 để bổ sung các bài tập mới
- **Phần 3:** Đã cập nhật bảng Điểm chính để bao gồm ChatClient gốc
- **README.md:** Đã thêm mục Phần 11 kèm bảng mẫu mã; thêm mục tiêu học tập #11; cập nhật cây cấu trúc dự án
- **csharp/Program.cs:** Đã thêm trường hợp `toolcall` vào bộ định tuyến CLI và cập nhật văn bản trợ giúp

---

## 2026-03-09 — Cập nhật SDK v0.9.0, tiếng Anh Anh và lượt xác thực

### Đã thay đổi
- **Tất cả mẫu mã (Python, JavaScript, C#):** Đã cập nhật lên API Foundry Local SDK v0.9.0 — đã sửa `await catalog.getModel()` (bị thiếu `await`), đã cập nhật `FoundryLocalManager` các mẫu khởi tạo, đã sửa lỗi phát hiện endpoint
- **Tất cả hướng dẫn thực hành (Phần 1-10):** Đã chuyển sang tiếng Anh Anh (colour, catalogue, optimised, v.v.)
- **Tất cả hướng dẫn thực hành:** Đã cập nhật các ví dụ mã SDK để phù hợp với API của phiên bản v0.9.0
- **Tất cả hướng dẫn thực hành:** Đã cập nhật các bảng tham chiếu API và khối mã bài tập
- **Bản sửa lỗi quan trọng cho JavaScript:** Đã bổ sung trường còn thiếu `await` trong `catalog.getModel()` — trả về một `Promise` chứ không phải một `Model` đối tượng, gây ra lỗi âm thầm ở các bước tiếp theo

### Đã xác thực
- Tất cả mẫu Python chạy thành công với dịch vụ Foundry Local
- Tất cả mẫu JavaScript chạy thành công (Node.js 18 trở lên)
- Dự án C# được biên dịch và chạy trên .NET 9.0 (tương thích ngược với assembly SDK net8.0)
- Đã sửa đổi và xác thực 29 tệp trên toàn bộ hội thảo

---

## Danh mục tệp

| Tệp | Cập nhật lần cuối | Mô tả |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Mở rộng danh mục mô hình |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Bài tập mới 7–10, mở rộng các bảng API |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Bài tập 4 mới (ChatClient), cập nhật các điểm chính |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + tiếng Anh Anh |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + tiếng Anh Anh |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + tiếng Anh Anh |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + tiếng Anh Anh |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Sơ đồ Mermaid |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + tiếng Anh Anh |
| `labs/part10-custom-models.md` | 2026-03-11 | Sơ đồ Mermaid, chuyển mục Hoàn thành hội thảo sang Phần 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Bài thực hành mới, sơ đồ Mermaid, mục Hoàn thành hội thảo |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Mới: mẫu gọi công cụ |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Mới: mẫu gọi công cụ |
| `csharp/ToolCalling.cs` | 2026-03-10 | Mới: mẫu gọi công cụ |
| `csharp/Program.cs` | 2026-03-10 | Đã thêm `toolcall` lệnh CLI |
| `README.md` | 2026-03-10 | Phần 11, cấu trúc dự án |
| `AGENTS.md` | 2026-03-10 | Quy ước gọi công cụ + ChatClient |
| `KNOWN-ISSUES.md` | 2026-03-11 | Đã xóa sự cố đã được giải quyết #7, còn 6 sự cố chưa giải quyết |
| `csharp/csharp.csproj` | 2026-03-11 | TFM đa nền tảng, WinML/tham chiếu SDK cơ sở có điều kiện |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | TFM đa nền tảng, tự động phát hiện RID |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | TFM đa nền tảng, tự động phát hiện RID |
| `csharp/BasicChat.cs` | 2026-03-11 | Đã xóa cách khắc phục bằng try/catch cho NPU |
| `csharp/SingleAgent.cs` | 2026-03-11 | Đã xóa cách khắc phục bằng try/catch cho NPU |
| `csharp/MultiAgent.cs` | 2026-03-11 | Đã xóa cách khắc phục bằng try/catch cho NPU |
| `csharp/RagPipeline.cs` | 2026-03-11 | Đã xóa cách khắc phục bằng try/catch cho NPU |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | Đã xóa cách khắc phục bằng try/catch cho NPU |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Ví dụ .csproj đa nền tảng |
| `AGENTS.md` | 2026-03-11 | Đã cập nhật các gói C# và thông tin chi tiết về TFM |
| `CHANGELOG.md` | 2026-03-11 | Tệp này |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->