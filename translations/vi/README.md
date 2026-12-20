<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Hội thảo Foundry Local - Xây dựng ứng dụng AI trên thiết bị

Hội thảo thực hành về cách chạy mô hình ngôn ngữ trên máy tính của bạn và xây dựng ứng dụng thông minh với [Foundry Local](https://foundrylocal.ai) và [Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).

> **Foundry Local là gì?** Foundry Local là một môi trường chạy gọn nhẹ cho phép bạn tải xuống, quản lý và cung cấp mô hình ngôn ngữ hoàn toàn trên phần cứng của mình. Công cụ này cung cấp một **API tương thích với OpenAI** để mọi công cụ hoặc SDK hỗ trợ OpenAI đều có thể kết nối — không cần tài khoản đám mây.

### 🌐 Hỗ trợ nhiều ngôn ngữ

#### Được hỗ trợ thông qua GitHub Action (Tự động và luôn được cập nhật)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Tiếng Ả Rập](../ar/README.md) | [Tiếng Bengal](../bn/README.md) | [Tiếng Bulgaria](../bg/README.md) | [Tiếng Miến Điện (Myanmar)](../my/README.md) | [Tiếng Trung (Giản thể)](../zh-CN/README.md) | [Tiếng Trung (Phồn thể, Hồng Kông)](../zh-HK/README.md) | [Tiếng Trung (Phồn thể, Ma Cao)](../zh-MO/README.md) | [Tiếng Trung (Phồn thể, Đài Loan)](../zh-TW/README.md) | [Tiếng Croatia](../hr/README.md) | [Tiếng Séc](../cs/README.md) | [Tiếng Đan Mạch](../da/README.md) | [Tiếng Hà Lan](../nl/README.md) | [Tiếng Estonia](../et/README.md) | [Tiếng Phần Lan](../fi/README.md) | [Tiếng Pháp](../fr/README.md) | [Tiếng Đức](../de/README.md) | [Tiếng Hy Lạp](../el/README.md) | [Tiếng Do Thái](../he/README.md) | [Tiếng Hindi](../hi/README.md) | [Tiếng Hungary](../hu/README.md) | [Tiếng Indonesia](../id/README.md) | [Tiếng Ý](../it/README.md) | [Tiếng Nhật](../ja/README.md) | [Tiếng Kannada](../kn/README.md) | [Tiếng Khmer](../km/README.md) | [Tiếng Hàn](../ko/README.md) | [Tiếng Litva](../lt/README.md) | [Tiếng Mã Lai](../ms/README.md) | [Tiếng Malayalam](../ml/README.md) | [Tiếng Marathi](../mr/README.md) | [Tiếng Nepal](../ne/README.md) | [Tiếng Pidgin Nigeria](../pcm/README.md) | [Tiếng Na Uy](../no/README.md) | [Tiếng Ba Tư (Farsi)](../fa/README.md) | [Tiếng Ba Lan](../pl/README.md) | [Tiếng Bồ Đào Nha (Brazil)](../pt-BR/README.md) | [Tiếng Bồ Đào Nha (Bồ Đào Nha)](../pt-PT/README.md) | [Tiếng Punjab (Chữ Gurmukhi)](../pa/README.md) | [Tiếng Romania](../ro/README.md) | [Tiếng Nga](../ru/README.md) | [Tiếng Serbia (Chữ Kirin)](../sr/README.md) | [Tiếng Slovak](../sk/README.md) | [Tiếng Slovenia](../sl/README.md) | [Tiếng Tây Ban Nha](../es/README.md) | [Tiếng Swahili](../sw/README.md) | [Tiếng Thụy Điển](../sv/README.md) | [Tiếng Tagalog (Tiếng Filipino)](../tl/README.md) | [Tiếng Tamil](../ta/README.md) | [Tiếng Telugu](../te/README.md) | [Tiếng Thái](../th/README.md) | [Tiếng Thổ Nhĩ Kỳ](../tr/README.md) | [Tiếng Ukraina](../uk/README.md) | [Tiếng Urdu](../ur/README.md) | [Tiếng Việt](./README.md)

> **Muốn sao chép về máy cục bộ??**
>
> Kho lưu trữ này bao gồm bản dịch sang hơn 50 ngôn ngữ, làm tăng đáng kể dung lượng tải xuống. Để sao chép mà không tải bản dịch, hãy dùng sparse checkout:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Cách này cung cấp mọi thứ bạn cần để hoàn thành khóa học với tốc độ tải xuống nhanh hơn nhiều.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Mục tiêu học tập

Sau khi hoàn thành hội thảo này, bạn sẽ có thể:

| # | Mục tiêu |
|---|-----------|
| 1 | Cài đặt Foundry Local và quản lý mô hình bằng CLI |
| 2 | Nắm vững API SDK Foundry Local để quản lý mô hình theo cách lập trình |
| 3 | Kết nối với máy chủ suy luận cục bộ bằng Python, JavaScript và C# SDK |
| 4 | Xây dựng quy trình Tạo sinh tăng cường truy xuất (RAG) để tạo câu trả lời dựa trên dữ liệu của riêng bạn |
| 5 | Tạo tác nhân AI với chỉ dẫn và tính cách nhất quán |
| 6 | Điều phối quy trình làm việc đa tác nhân với các vòng phản hồi |
| 7 | Khám phá ứng dụng tổng kết thực tế - Zava Creative Writer |
| 8 | Xây dựng khung đánh giá với bộ dữ liệu chuẩn và chấm điểm bằng LLM làm giám khảo |
| 9 | Chép lời âm thanh bằng Whisper - chuyển giọng nói thành văn bản ngay trên thiết bị bằng SDK Foundry Local |
| 10 | Biên dịch và chạy mô hình tùy chỉnh hoặc mô hình Hugging Face bằng ONNX Runtime GenAI và Foundry Local |
| 11 | Cho phép mô hình cục bộ gọi các hàm bên ngoài bằng mẫu gọi công cụ |
| 12 | Xây dựng giao diện người dùng trên trình duyệt cho Zava Creative Writer với khả năng truyền dữ liệu theo thời gian thực |

---

## Điều kiện tiên quyết

| Yêu cầu | Chi tiết |
|-------------|---------|
| **Phần cứng** | Yêu cầu thay đổi tùy theo mô hình và nhà cung cấp thực thi; hãy đảm bảo đủ bộ nhớ và dung lượng ổ đĩa cho biến thể đã chọn. |
| **Hệ điều hành** | Windows, macOS trên máy dùng Apple silicon hoặc Linux được hỗ trợ. Xem [các nền tảng được hỗ trợ](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **CLI Foundry Local** | Cài đặt qua `winget install Microsoft.FoundryLocal` (Windows) hoặc `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Xem [tài liệu tham khảo CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) và [các bản phát hành](https://github.com/microsoft/Foundry-Local/releases) để biết chi tiết cài đặt. |
| **Môi trường chạy ngôn ngữ** | **Python 3.11–3.14**, **.SDK .NET 10**, hoặc **Node.js 22+**, tùy theo lộ trình bạn chọn |
| **Git** | Để sao chép kho lưu trữ này |

---

## Bắt đầu

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Ngôn ngữ | Bắt đầu nhanh |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Các phần của workshop

### Phần 1: Bắt đầu với Foundry Local

**Hướng dẫn thực hành:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Foundry Local là gì và cách hoạt động
- Cài đặt CLI trên Windows và macOS
- Khám phá mô hình - liệt kê, tải xuống, chạy
- Tìm hiểu bí danh mô hình và cổng động

---

### Phần 2: Tìm hiểu sâu về SDK Foundry Local

**Hướng dẫn thực hành:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Tại sao nên dùng SDK thay vì CLI khi phát triển ứng dụng
- Các mẫu SDK hiện tại cho Python, JavaScript và C#
- Quản lý dịch vụ, duyệt danh mục, vòng đời mô hình (tải xuống, tải, dỡ tải)
- Các mẫu bắt đầu nhanh: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Siêu dữ liệu mô hình, bí danh và lựa chọn biến thể phụ thuộc vào phần cứng

---

### Phần 3: SDK và API

**Hướng dẫn thực hành:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Kết nối với Foundry Local từ Python, JavaScript và C#
- Sử dụng SDK Foundry Local để quản lý dịch vụ theo cách lập trình
- Truyền phát các lượt hoàn tất trò chuyện qua API tương thích OpenAI
- Tài liệu tham khảo về phương thức SDK cho từng ngôn ngữ

**Mẫu mã:**

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Trò chuyện truyền phát cơ bản |
| C# | `csharp/BasicChat.cs` | Trò chuyện truyền phát với .NET |
| JavaScript | `javascript/foundry-local.mjs` | Trò chuyện truyền phát với Node.js |

---

### Phần 4: Tạo sinh tăng cường truy xuất (RAG)

**Hướng dẫn thực hành:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- RAG là gì và tại sao nó quan trọng
- Xây dựng cơ sở tri thức trong bộ nhớ
- Truy xuất dựa trên mức độ trùng khớp từ khóa kèm tính điểm
- Tạo lời nhắc hệ thống có căn cứ
- Chạy quy trình RAG hoàn chỉnh trên thiết bị

**Mẫu mã:**

| Ngôn ngữ | Tệp |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Phần 5: Xây dựng tác nhân AI

**Hướng dẫn thực hành:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Tác nhân AI là gì (so với một lệnh gọi LLM thuần túy)
- Mẫu `ChatAgent` và Microsoft Agent Framework
- Chỉ dẫn hệ thống, vai trò và hội thoại nhiều lượt
- Đầu ra có cấu trúc (JSON) từ các tác nhân

**Mẫu mã:**

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Tác nhân đơn với Agent Framework |
| C# | `csharp/SingleAgent.cs` | Tác nhân đơn (mẫu ChatAgent) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Tác nhân đơn (mẫu ChatAgent) |

---

### Phần 6: Quy trình đa tác nhân

**Hướng dẫn thực hành:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Quy trình đa tác nhân: Nhà nghiên cứu → Người viết → Biên tập viên
- Điều phối tuần tự và vòng lặp phản hồi
- Cấu hình dùng chung và bàn giao có cấu trúc
- Thiết kế quy trình đa tác nhân của riêng bạn

**Mẫu mã:**

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Quy trình gồm ba tác nhân |
| C# | `csharp/MultiAgent.cs` | Quy trình gồm ba tác nhân |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Quy trình gồm ba tác nhân |

---

### Phần 7: Zava Creative Writer - Ứng dụng tổng kết

**Hướng dẫn thực hành:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Ứng dụng đa tác nhân theo phong cách sản xuất với 4 tác nhân chuyên biệt
- Quy trình tuần tự với vòng lặp phản hồi do bộ đánh giá điều khiển
- Đầu ra truyền phát, tìm kiếm danh mục sản phẩm, bàn giao JSON có cấu trúc
- Triển khai đầy đủ bằng Python (FastAPI), JavaScript (CLI Node.js), và C# (ứng dụng bảng điều khiển .NET)

**Mẫu mã:**

| Ngôn ngữ | Thư mục | Mô tả |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | Dịch vụ web FastAPI với bộ điều phối |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Ứng dụng CLI Node.js |
| C# | `zava-creative-writer-local/src/csharp/` | Ứng dụng bảng điều khiển .NET 10 |

---

### Phần 8: Phát triển dựa trên đánh giá

**Hướng dẫn thực hành:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Xây dựng khuôn khổ đánh giá có hệ thống cho tác nhân AI bằng các bộ dữ liệu chuẩn
- Các bước kiểm tra dựa trên quy tắc (độ dài, mức độ bao phủ từ khóa, thuật ngữ bị cấm) + chấm điểm bằng LLM làm giám khảo
- So sánh song song các biến thể lời nhắc bằng bảng điểm tổng hợp
- Mở rộng mẫu tác nhân Zava Editor từ Phần 7 thành bộ kiểm thử ngoại tuyến
- Python, JavaScript và C# lộ trình

**Mẫu mã:**

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Khuôn khổ đánh giá |
| C# | `csharp/AgentEvaluation.cs` | Khuôn khổ đánh giá |
| JavaScript | `javascript/foundry-local-eval.mjs` | Khuôn khổ đánh giá |

---

### Phần 9: Phiên âm giọng nói với Whisper

**Hướng dẫn thực hành:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Phiên âm giọng nói thành văn bản bằng OpenAI Whisper chạy cục bộ
- Xử lý âm thanh ưu tiên quyền riêng tư - âm thanh không bao giờ rời khỏi thiết bị của bạn
- Python, JavaScript và C# lộ trình; mẫu JavaScript sử dụng `AudioSession`
- Bao gồm các tệp âm thanh mẫu theo chủ đề Zava để thực hành trực tiếp

**Mẫu mã:**

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Phiên âm giọng nói Whisper |
| C# | `csharp/WhisperTranscription.cs` | Phiên âm giọng nói Whisper |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Phiên âm giọng nói Whisper |

> **Lưu ý:** Các ví dụ sử dụng Foundry Local SDK để tải xuống và tải mô hình Whisper, sau đó phiên âm bằng các phiên âm thanh gốc hoặc máy khách. Hãy xem danh mục để biết các bí danh Whisper hiện có. Việc tải mô hình xuống cần có kết nối Internet; quá trình suy luận chạy cục bộ.

---

### Phần 10: Sử dụng mô hình tùy chỉnh hoặc mô hình Hugging Face

**Hướng dẫn thực hành:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Biên dịch mô hình Hugging Face sang định dạng ONNX được tối ưu hóa bằng trình tạo mô hình ONNX Runtime GenAI
- Biên dịch theo phần cứng cụ thể (CPU, GPU NVIDIA, DirectML, WebGPU) và lượng tử hóa (int4, fp16, bf16)
- Tạo tệp cấu hình mẫu chat cho Foundry Local
- Thêm mô hình đã biên dịch vào bộ nhớ đệm Foundry Local
- Chạy mô hình tùy chỉnh qua CLI, REST API và OpenAI SDK
- Ví dụ tham khảo: biên dịch Qwen/Qwen3-0.6B từ đầu đến cuối

---

### Phần 11: Gọi công cụ bằng mô hình cục bộ

**Hướng dẫn thực hành:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Cho phép mô hình cục bộ gọi các hàm bên ngoài (công cụ/gọi hàm)
- Định nghĩa lược đồ công cụ theo định dạng gọi hàm của OpenAI
- Xử lý luồng hội thoại gọi công cụ nhiều lượt
- Thực thi lệnh gọi công cụ cục bộ và trả kết quả cho mô hình
- Kiểm tra khả năng của mô hình trước khi sử dụng tính năng gọi công cụ
- Sử dụng máy khách tương thích với OpenAI để gọi công cụ

**Mã mẫu:**

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Gọi công cụ thời tiết/công cụ dân số |
| C# | `csharp/ToolCalling.cs` | Gọi công cụ bằng .NET |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Gọi công cụ bằng máy khách OpenAI |

---

### Phần 12: Xây dựng giao diện web cho Zava Creative Writer

**Hướng dẫn thực hành:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Thêm giao diện người dùng trên trình duyệt cho Zava Creative Writer
- Phục vụ giao diện người dùng dùng chung từ Python (FastAPI), JavaScript (Node.js HTTP), và C# (ASP.NET Core)
- Tiếp nhận NDJSON dạng luồng trong trình duyệt bằng Fetch API và ReadableStream
- Huy hiệu trạng thái tác tử trực tiếp và nội dung bài viết được truyền theo thời gian thực

**Mã (giao diện người dùng dùng chung):**

| Tệp | Mô tả |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Bố cục trang |
| `zava-creative-writer-local/ui/style.css` | Tạo kiểu |
| `zava-creative-writer-local/ui/app.js` | Logic đọc luồng và cập nhật DOM |

**Bổ sung cho phần phụ trợ:**

| Ngôn ngữ | Tệp | Mô tả |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Đã cập nhật để phục vụ giao diện người dùng tĩnh |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Máy chủ HTTP mới bọc quanh bộ điều phối |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Dự án API tối giản ASP.NET Core mới |

---

### Phần 13: Hoàn thành hội thảo

**Hướng dẫn thực hành:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Tóm tắt mọi nội dung bạn đã xây dựng trong 12 phần
- Các ý tưởng khác để mở rộng ứng dụng của bạn
- Liên kết đến tài nguyên và tài liệu

---

## Cấu trúc dự án

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Tài nguyên

| Tài nguyên | Liên kết |
|----------|------|
| Trang web Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |
| Danh mục mô hình | [foundrylocal.ai/models](https://www.foundrylocal.ai/models) |
| Foundry Local trên GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Hướng dẫn bắt đầu | [Microsoft Learn - Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Tài liệu tham khảo Foundry Local SDK | [Microsoft Learn - Tài liệu tham khảo SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn - Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Giấy phép

Dự án này được cấp phép theo [giấy phép MIT](../../LICENSE).

---

**Chúc bạn xây dựng vui vẻ!! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->