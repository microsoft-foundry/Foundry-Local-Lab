# Hướng dẫn dành cho tác nhân lập trình

Tệp này cung cấp ngữ cảnh cho các tác nhân lập trình AI (GitHub Copilot, Copilot Workspace, Codex, v.v.) đang làm việc trong kho lưu trữ này.

## Tổng quan dự án

Đây là một **buổi thực hành** xây dựng ứng dụng AI bằng [Foundry Local](https://foundrylocal.ai) — một môi trường chạy nhẹ tải xuống, quản lý và cung cấp mô hình ngôn ngữ hoàn toàn trên thiết bị thông qua API tương thích với OpenAI. Buổi thực hành bao gồm hướng dẫn từng bước và các mẫu mã có thể chạy bằng Python, JavaScript và C#.

## Cấu trúc kho lưu trữ

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Chi tiết ngôn ngữ và framework

### Python
- **Vị trí:** `python/`, `zava-creative-writer-local/src/api/`
- **Các phần phụ thuộc:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Các gói chính:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Phạm vi workshop hỗ trợ:** Python 3.11–3.14 (Yêu cầu về connector của Agent Framework)
- **Chạy:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Vị trí:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Các phần phụ thuộc:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Các gói chính:** `foundry-local-sdk`, `openai`
- **SDK Foundry Local:** Cả hai tệp kê khai JavaScript đều cố định phiên bản `foundry-local-sdk` 2.5.0.
- **Hệ thống mô-đun:** Mô-đun ES (`.mjs` tệp `"type": "module"`)
- **Phiên bản tối thiểu:** Node.js 22+
- **Chạy:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Vị trí:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Các tệp dự án:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Các gói chính:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Mục tiêu:** .NET 10.0 (TFM có điều kiện: `net10.0-windows10.0.26100` trên Windows, `net10.0` ở những nơi khác)
- **Chạy:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Quy ước lập trình

### Chung
- Tất cả các mẫu mã đều là **ví dụ độc lập, gói gọn trong một tệp** — không dùng thư viện tiện ích hay lớp trừu tượng dùng chung.
- Mỗi mẫu có thể chạy độc lập sau khi cài đặt các phần phụ thuộc riêng.
- Khóa API là các giá trị giả rõ ràng, chẳng hạn như `"foundry-local"` hoặc `"not-required"`.
- Khám phá URL dịch vụ cục bộ động trong thời gian chạy (`manager.urls[0]` trong Python và JavaScript), rồi nối thêm `/v1` cho ứng dụng khách OpenAI.
- SDK Foundry Local xử lý việc khởi động dịch vụ và khám phá điểm cuối; hãy ưu tiên các mẫu SDK thay vì cổng được mã hóa cứng.

### Python
- Sử dụng `openai` SDK cùng với `OpenAI(base_url=..., api_key="not-required")`.
- Khởi tạo `FoundryLocalManager` bằng `Configuration` từ `foundry_local_sdk`, sau đó sử dụng `FoundryLocalManager.instance` cho vòng đời do SDK quản lý.
- Truyền dữ liệu liên tục: lặp qua `stream` đối tượng bằng `for chunk in stream:`.
- Không dùng chú thích kiểu trong các tệp mẫu (giúp các mẫu ngắn gọn, phù hợp với người học trong workshop).

### JavaScript
- Cú pháp mô-đun ES: `import ... from "..."`.
- Tạo trình quản lý bằng `FoundryLocalManager.create({ appName })`, sau đó lấy và tải mô hình thông qua `manager.catalog`.
- Đối với trò chuyện gốc, hãy dùng `ChatSession`, `Request` và `Item`; sử dụng `processStreamingRequest()` với `for await` và giải phóng phiên cùng trình quản lý.
- Mẫu Whisper sử dụng `AudioSession` và `Item.audioFromUri()`; kiểm tra `speechResult` văn bản được trả về.
- Đối với các mẫu HTTP tương thích với OpenAI, hãy khởi động dịch vụ web và sử dụng `OpenAI` từ `"openai"` với URL đã khám phá.
- Cấp cao nhất `await` được sử dụng xuyên suốt.

### C#
- Bật nullable, implicit usings, .NET 10.
- Sử dụng `FoundryLocalManager.CreateAsync()` và `manager.StartWebServiceAsync()` cho vòng đời do SDK quản lý.
- Truyền dữ liệu liên tục: `CompleteChatStreaming()` với `foreach (var update in completionUpdates)`.
- Phương thức chính `csharp/Program.cs` là bộ định tuyến CLI điều phối đến các phương thức `RunAsync()` tĩnh.

### Gọi công cụ
- Khả năng gọi công cụ khác nhau tùy theo mô hình và biến thể; hãy kiểm tra siêu dữ liệu danh mục hiện tại.
- Lược đồ công cụ tuân theo định dạng JSON gọi hàm của OpenAI (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Cuộc hội thoại dùng mẫu nhiều lượt: người dùng → trợ lý (tool_calls) → công cụ (kết quả) → trợ lý (câu trả lời cuối cùng).
- Trường `tool_call_id` trong thông báo kết quả công cụ phải khớp với trường `id` từ lệnh gọi công cụ của mô hình.
- Các mẫu sử dụng ứng dụng khách tương thích với OpenAI; C# định nghĩa công cụ bằng `ChatTool.CreateFunctionTool()`.

### Ứng dụng khách SDK gốc
- SDK JavaScript 2.5.0 hỗ trợ gốc `ChatSession` và `AudioSession`. Các phương thức trực tiếp cũ `ChatClient` và `AudioClient` đã bị ngừng hỗ trợ; `completeStreamingChat()` trả về một iterable bất đồng bộ.
- Mẫu gọi công cụ JavaScript vẫn sử dụng HTTP tương thích với OpenAI vì thao tác trực tiếp `ChatClient` xác thực thông báo từ chối các lệnh gọi công cụ của trợ lý có nội dung null.
- API gốc thay đổi tùy phiên bản SDK; hãy dùng các ví dụ trong [tài liệu tham khảo SDK hiện tại](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) cho gói đã cài đặt.

### Mô hình suy luận
- Dấu đánh dấu suy luận phụ thuộc vào từng mô hình. Hãy xem tài liệu của mô hình đã chọn trước khi phân tích chúng.

## Hướng dẫn thực hành

Các tệp bài thực hành nằm trong `labs/` dưới dạng Markdown. Chúng tuân theo cấu trúc thống nhất:
- Ảnh logo ở phần đầu
- Tiêu đề và lời giới thiệu mục tiêu
- Tổng quan, Mục tiêu học tập, Điều kiện tiên quyết
- Các phần giải thích khái niệm kèm sơ đồ
- Bài tập được đánh số, có khối mã và kết quả mong đợi
- Bảng tóm tắt, Điểm chính cần ghi nhớ, Tài liệu đọc thêm
- Liên kết điều hướng đến phần tiếp theo

Khi chỉnh sửa nội dung bài thực hành:
- Duy trì kiểu định dạng Markdown và hệ thống phân cấp mục hiện có.
- Khối mã phải chỉ rõ ngôn ngữ (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Cung cấp cả biến thể bash và PowerShell cho các lệnh shell khi hệ điều hành có liên quan.
- Sử dụng `> **Note:**`, `> **Tip:**`, và `> **Troubleshooting:**` kiểu hộp thông tin.
- Bảng sử dụng định dạng `| Header | Header |` dùng dấu sổ dọc.

## Lệnh biên dịch và kiểm thử

| Thao tác | Lệnh |
|--------|---------|
| **Mẫu Python** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **Mẫu JS** | `cd javascript && npm install && node <script>.mjs` |
| **Mẫu C# #** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Zava Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Zava JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Zava JS (web)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Zava C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Zava C# (web)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **CLI Foundry Local** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Tạo sơ đồ** | `npx mmdc -i <input>.mmd -o <output>.svg` (cần quyền root `npm install`) |

## Các phần phụ thuộc bên ngoài

- **CLI Foundry Local** được dùng cho các bài tập CLI (`winget install Microsoft.FoundryLocal` hoặc `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- Tùy chọn của SDK **dịch vụ web Foundry Local** cung cấp REST API tương thích với OpenAI trên một cổng động.
- Không cần dịch vụ đám mây, khóa API hay đăng ký Azure để chạy bất kỳ mẫu nào.
- Phần 10 (mô hình tùy chỉnh) cũng yêu cầu `onnxruntime-genai` và tải trọng số mô hình từ Hugging Face.

## Các tệp không nên được đưa vào kho lưu trữ

Tệp `.gitignore` nên loại trừ (và phần lớn đã thực hiện điều đó):
- `.venv/` — môi trường ảo Python
- `node_modules/` — các phần phụ thuộc npm
- `models/` — đầu ra mô hình ONNX đã biên dịch (các tệp nhị phân lớn được tạo bởi Phần 10)
- `cache_dir/` — bộ nhớ đệm tải xuống mô hình Hugging Face
- `.olive-cache/` — thư mục làm việc Microsoft Olive
- `samples/audio/*.wav` — các mẫu âm thanh được tạo (được tạo lại bằng `python samples/audio/generate_samples.py`)
- Các tạo phẩm bản dựng Python tiêu chuẩn (`__pycache__/`, `*.egg-info/`, `dist/`, v.v.)

## Giấy phép

MIT — xem `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->