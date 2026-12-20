# Phần 1: Bắt đầu với Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Foundry Local là gì?

[Foundry Local](https://foundrylocal.ai) cho phép bạn chạy các mô hình AI **trực tiếp trên máy tính của bạn**, mà không cần gói đăng ký Azure. Cần có kết nối Internet để tải xuống mô hình và nhà cung cấp thực thi lần đầu; sau khi thiết lập, quá trình suy luận chạy cục bộ. Nền tảng này:

- **Tải xuống và chạy mô hình cục bộ** với khả năng tự động tối ưu hóa phần cứng (GPU, CPU hoặc NPU)
- **Cung cấp API tương thích với OpenAI** để bạn có thể sử dụng các SDK và công cụ quen thuộc
- **Không yêu cầu gói đăng ký Azure** hay đăng ký tài khoản — chỉ cần cài đặt và bắt đầu xây dựng

Hãy hình dung bạn có AI riêng tư của mình, chạy hoàn toàn trên máy tính.

## Mục tiêu học tập

Kết thúc bài thực hành này, bạn sẽ có thể:

- Cài đặt CLI Foundry Local trên hệ điều hành của bạn
- Hiểu bí danh mô hình là gì và cách chúng hoạt động
- Tải xuống và chạy mô hình AI cục bộ đầu tiên
- Gửi tin nhắn trò chuyện đến mô hình cục bộ từ dòng lệnh
- Hiểu sự khác biệt giữa mô hình AI cục bộ và mô hình AI được lưu trữ trên đám mây

---

## Điều kiện tiên quyết

### Yêu cầu hệ thống

| Yêu cầu | Tối thiểu | Khuyến nghị |
|-------------|---------|-------------|
| **RAM** | Tùy theo mô hình | Từ 8 GB trở lên cho các ví dụ trong hội thảo |
| **Dung lượng đĩa** | Tùy theo mô hình và nhà cung cấp thực thi | Còn trống 10 GB để tải xuống các tài nguyên của hội thảo |
| **CPU / GPU / NPU** | Thiết bị và nhà cung cấp thực thi được hỗ trợ | Xem [hướng dẫn phần cứng](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) cho thiết bị của bạn |
| **Hệ điều hành** | Windows, macOS trên Apple silicon hoặc Linux được hỗ trợ | Xem [thông tin nền tảng](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Lưu ý:** Bí danh chọn một biến thể có sẵn phù hợp với phần cứng của bạn. Các nhà cung cấp CPU, GPU và NPU hiện có tùy thuộc vào thiết bị, trình điều khiển và mô hình của bạn.

### Cài đặt CLI Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Xem [các bản phát hành Foundry Local](https://github.com/microsoft/Foundry-Local/releases) để biết các gói Linux hiện có và yêu cầu nền tảng.

Xác minh quá trình cài đặt:
```bash
foundry --version
```

---

## Bài tập thực hành

### Bài tập 1: Khám phá các mô hình hiện có

Foundry Local có danh mục các mô hình mã nguồn mở được tối ưu hóa trước. Liệt kê các mô hình đó:

```bash
foundry model list
```

Danh mục bao gồm các mô hình trò chuyện như `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` và `qwen3-0.6b`, cùng các mô hình giọng nói như `whisper-base` và `whisper-large-v3-turbo`. Tính khả dụng, kích thước tải xuống và các tính năng được hỗ trợ khác nhau tùy theo biến thể mô hình. Dùng `foundry model info <alias>` và `foundry model list --variants` để kiểm tra danh mục hiện tại.

> **Bí danh mô hình là gì?** Bí danh như `phi-3.5-mini` là tên mô hình ngắn gọn. Foundry Local chọn một biến thể hiện có phù hợp với phần cứng của bạn; hãy chỉ định ID biến thể nếu bạn cần một thiết bị cụ thể.

### Bài tập 2: Chạy mô hình đầu tiên

Tải xuống mô hình và bắt đầu trò chuyện tương tác:

```bash
foundry run phi-3.5-mini
```

Lần đầu chạy lệnh này, Foundry Local sẽ:
1. Phát hiện phần cứng của bạn
2. Tải xuống biến thể mô hình tối ưu (quá trình này có thể mất vài phút)
3. Tải mô hình vào bộ nhớ
4. Bắt đầu phiên trò chuyện tương tác

Thử đặt một vài câu hỏi:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Nhập `exit` hoặc nhấn `Ctrl+C` để thoát.

### Bài tập 3: Tải trước một mô hình

Nếu bạn muốn tải xuống một mô hình mà không bắt đầu trò chuyện:

```bash
foundry model download phi-3.5-mini
```

Kiểm tra những mô hình nào đã được tải xuống máy của bạn:

```bash
foundry cache list
```

### Bài tập 4: Tìm hiểu kiến trúc

SDK có thể chạy suy luận trong ứng dụng của bạn hoặc cung cấp tùy chọn **dịch vụ HTTP cục bộ** với API REST tương thích với OpenAI. Đối với các ví dụ dựa trên dịch vụ trong hội thảo này:

1. Khởi động dịch vụ cục bộ khi ứng dụng khách của bạn cần truy cập HTTP.
2. Tìm điểm cuối của dịch vụ thay vì giả định cổng. Dùng `foundry server status` cho dịch vụ CLI hoặc thông tin điểm cuối của SDK đối với dịch vụ do SDK quản lý.
3. Dùng thư viện ứng dụng khách tương thích để gửi yêu cầu đến điểm cuối đó.

![Kiến trúc Foundry Local](../../../translated_images/vi/part1-architecture.f6887b84d23f9e1d.webp)

> **Quan trọng:** Dịch vụ cục bộ có thể dùng cổng động hoặc cổng được cấu hình. Hãy kiểm tra điểm cuối hiện tại trước khi gửi yêu cầu; đừng cho rằng cổng trong ví dụ sẽ trùng với cổng trên máy của bạn.

---

## Điểm chính cần ghi nhớ

| Khái niệm | Điều bạn đã học |
|---------|------------------|
| AI trên thiết bị | Suy luận chạy trên thiết bị của bạn; cần có Internet để tải xuống mô hình và nhà cung cấp lần đầu |
| Bí danh mô hình | Các bí danh như `phi-3.5-mini` tự động chọn biến thể phù hợp nhất với phần cứng của bạn |
| Cổng dịch vụ | Kiểm tra điểm cuối dịch vụ thay vì giả định cổng |
| CLI và SDK | Sử dụng CLI (`foundry run`) hoặc SDK; dịch vụ HTTP của SDK là tùy chọn |

---

## Các bước tiếp theo

Tiếp tục đến [Phần 2: Tìm hiểu chuyên sâu về SDK Foundry Local](part2-foundry-local-sdk.md) để nắm vững API SDK dùng để quản lý mô hình, dịch vụ và bộ nhớ đệm theo cách lập trình.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->