![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 3: Sử dụng SDK Foundry Local với OpenAI

> **Mục tiêu:** Kết nối với một mô hình cục bộ và quan sát phản hồi dạng luồng.

## Tổng quan

Trong Phần 2, bạn đã tìm hiểu cách SDK Foundry Local chuẩn bị mô hình. Trong bài thực hành này, bạn sẽ đặt câu hỏi cho mô hình thông qua một phiên gốc hoặc một ứng dụng khách tương thích với OpenAI.

SDK quản lý **mặt phẳng điều khiển**: việc tìm, tải xuống và tải mô hình. Đối với **mặt phẳng dữ liệu**, ứng dụng khách OpenAI có thể gửi yêu cầu trò chuyện đến dịch vụ web cục bộ tùy chọn, trong khi phiên gốc chạy trong tiến trình. Chọn Python, JavaScript hoặc C#.

![Kiến trúc SDK](../../../translated_images/vi/part3-sdk-architecture.9925e51f20a277e5.webp)

## Mục tiêu học tập

Đến cuối bài thực hành này, bạn sẽ có thể:

- Chuẩn bị mô hình bằng SDK Foundry Local.
- Mô tả dịch vụ web tùy chọn và URL cục bộ của dịch vụ.
- Gửi yêu cầu hoàn tất trò chuyện bằng phiên gốc hoặc ứng dụng khách SDK OpenAI.
- Giải thích sự khác biệt giữa phát trực tuyến và nhận toàn bộ phản hồi.
- So sánh trò chuyện gốc trong tiến trình với HTTP tương thích OpenAI.

---

## Điều kiện tiên quyết

Hoàn thành [Phần 1](part1-getting-started.md) và [Phần 2](part2-foundry-local-sdk.md). Cài đặt Python 3.11–3.14, Node.js 22 trở lên hoặc SDK .NET 10 cho lộ trình bạn chọn. Phạm vi phiên bản Python cũng hỗ trợ phần phụ thuộc Agent Framework trong các yêu cầu của hội thảo.

Dự án C# nhắm đến .NET 10. Xem [vòng đời .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Bạn cần truy cập Internet để tải xuống các gói và mô hình lần đầu. Khả năng cung cấp mô hình và hỗ trợ phần cứng có thể khác nhau; dùng `foundry model list` để xem các bí danh có sẵn cho thiết bị của bạn.

---

## Bài tập thực hành

### Bài tập 1: Thiết lập môi trường

Sử dụng tệp kê khai phụ thuộc đi kèm với mẫu bạn chọn. Cách này giúp API đã cài đặt và mẫu tương thích với nhau, thay vì kết hợp các thế hệ SDK khác nhau.

<details>
<summary><b>🐍 Python</b></summary>

Từ thư mục gốc của kho lưu trữ, tạo và kích hoạt môi trường ảo:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS hoặc Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Gói Foundry hiện tại là `foundry-local-sdk`, được nhập dưới tên `foundry_local_sdk`; `openai` cung cấp ứng dụng khách. Các API cũ `foundry_local` và `FoundryLocalManager(alias)` bootstrap là API đời cũ. Xem [hướng dẫn di chuyển](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Dự án cài đặt `foundry-local-sdk` và `openai`. Tệp `package.json` xác định phiên bản SDK: hãy kiểm tra tệp này trước khi sử dụng ví dụ từ một bản phát hành khác.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Dự án sử dụng các gói NuGet Foundry Local và OpenAI. Với dự án mới, hãy dùng [cấu hình dự án SDK hiện tại](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) và hướng dẫn về nhà cung cấp thực thi dành riêng cho nền tảng. Các tệp dự án cũ tham chiếu đến gói `0.9.x` WinML đã lỗi thời; đừng kết hợp các thiết lập của chúng với hướng dẫn SDK hiện tại nếu chưa di chuyển chúng.

</details>

### Bài tập 2: Chạy hoàn tất trò chuyện dạng luồng

Mở mẫu hoàn chỉnh cho lộ trình của bạn và theo dõi các bước sau trước khi chạy mẫu:

1. **Khởi tạo trình quản lý** và lấy mô hình theo bí danh từ danh mục.
2. **Tải xuống và tải mô hình** để mô hình sẵn sàng suy luận.
3. **Chọn đường dẫn yêu cầu:** Python và C# sử dụng dịch vụ web cục bộ và một ứng dụng khách OpenAI. JavaScript tạo một `ChatSession`, vì vậy không khởi động dịch vụ web.
4. **Gửi yêu cầu hoàn tất trò chuyện** bằng mô hình đã tải. In từng đoạn văn bản khi nhận được, sau đó dọn dẹp.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Đọc [`foundry-local.py`](../../../python/foundry-local.py), sau đó chạy từ thư mục `python` :

```bash
python foundry-local.py
```

Tìm `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, và `model.download()` / `model.load()`. Sau `manager.start_web_service()`, mẫu tạo URL cơ sở OpenAI từ `manager.urls[0]`. Khóa API là giá trị giữ chỗ cho điểm cuối cục bộ này.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Đọc [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), sau đó chạy từ thư mục `javascript` :

```bash
node foundry-local.mjs
```

Trình quản lý là giá trị trả về từ `FoundryLocalManager.create()`. Mẫu lấy và tải mô hình thông qua `manager.catalog`, sau đó tạo một `ChatSession` và một `Request`. Vòng lặp `for await` in các mục văn bản từ `processStreamingRequest()`. Phiên, mô hình và trình quản lý được dọn dẹp trong `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Đọc [`BasicChat.cs`](../../../csharp/BasicChat.cs). Bộ định tuyến của kho lưu trữ chạy mẫu này từ thư mục `csharp` :

```bash
dotnet run chat
```

Làm theo `CreateAsync`, tra cứu danh mục, tải xuống và tải mô hình, sau đó gọi OpenAI `ChatClient` . Để xem một ví dụ hiện tại khác, hãy tham khảo [C# mẫu máy chủ web chính thức](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Bạn sẽ thấy phản hồi cho câu hỏi về tỷ lệ vàng. Cách diễn đạt chính xác có thể khác nhau. Trong lần chạy đầu tiên, việc tải xuống mô hình hoặc các nhà cung cấp thực thi có thể mất thời gian; nếu bí danh không khả dụng, hãy chọn một mô hình trò chuyện khác trong danh mục.

> **Khắc phục sự cố:** Nếu ứng dụng khách OpenAI không thể kết nối, hãy kiểm tra xem dịch vụ web đã khởi động trước khi đọc URL chưa, đồng thời đảm bảo ứng dụng khách sử dụng URL đó với `/v1`. Đừng thay bằng một cổng phỏng đoán. Để biết cách thiết lập hiện tại và đăng ký nhà cung cấp, hãy đối chiếu với [các ví dụ tích hợp chính thức](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Trên Windows, nếu đầu ra Python được chuyển hướng gây ra lỗi `UnicodeEncodeError`, hãy đặt `$env:PYTHONIOENCODING = "utf-8"` trong PowerShell trước khi chạy mẫu. Phản hồi của mô hình có thể chứa các ký tự nằm ngoài bảng mã mặc định của thiết bị đầu cuối.

### Bài tập 3: Thử nghiệm với lời nhắc

Khi mẫu đã chạy, hãy thay đổi từng yếu tố một và so sánh kết quả:

1. Thay đổi câu hỏi của người dùng. Mô hình cần thông tin gì để trả lời câu hỏi đó?
2. Thêm thông điệp hệ thống để mô tả vai trò của trợ lý, sau đó giữ nguyên câu hỏi của người dùng.
3. Thử hoàn tất không phát trực tuyến: ứng dụng khách trả về toàn bộ câu trả lời thay vì in từng đoạn khi nhận được. Làm theo [hướng dẫn tích hợp](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) cho ngôn ngữ và SDK đã cài đặt của bạn.
4. Đổi bí danh sang một mô hình trò chuyện khả dụng khác. So sánh thời gian phản hồi và chất lượng, không chỉ kích thước tải xuống.

Bí danh là tên ngắn dùng để tra cứu trong danh mục; `model.id` xác định biến thể được chọn. Ứng dụng khách HTTP sử dụng ID đó trong yêu cầu, còn phiên gốc JavaScript được tạo từ đối tượng mô hình.

### Bài tập 4: Thử trò chuyện gốc

Các ví dụ Python và C# ở trên sử dụng điểm cuối HTTP cục bộ. Ví dụ JavaScript sử dụng trò chuyện gốc, chạy trong tiến trình và không yêu cầu khởi động điểm cuối đó. Cách này hữu ích khi ứng dụng của bạn không cần ứng dụng khách HTTP bên ngoài.

Các API khác nhau tùy theo thế hệ SDK. Gói JavaScript 2.5.0 hỗ trợ `ChatSession`; API `ChatClient` trực tiếp cũ hơn đã bị phản đối. Hướng dẫn [trò chuyện gốc](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) minh họa các phiên gốc. Hãy sử dụng ví dụ hoàn chỉnh và các phiên bản phụ thuộc tương ứng với API bạn chọn.

---

## Điểm chính cần ghi nhớ

| Khái niệm | Điều bạn đã học |
|---------|------------------|
| Mặt phẳng điều khiển | Foundry Local chuẩn bị và quản lý mô hình. |
| Mặt phẳng dữ liệu | Ứng dụng khách suy luận gửi lời nhắc và nhận câu trả lời. |
| Điểm cuối động | Đọc URL dịch vụ sau khi khởi động và sử dụng URL đó với `/v1`. |
| Phát trực tuyến | Phản hồi được gửi theo từng đoạn thay vì dưới dạng một thông điệp hoàn chỉnh. |
| Khả năng tương thích | Foundry Local hỗ trợ các giao diện tương thích OpenAI; từng tính năng và mô hình có thể khác nhau. |
| Trò chuyện gốc | Suy luận trong tiến trình là một lựa chọn thay thế cho ứng dụng khách HTTP cục bộ. |

## Tài nguyên

- [Tài liệu tham khảo SDK hiện tại](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Hướng dẫn di chuyển SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Tích hợp suy luận tương thích OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Hoàn tất trò chuyện gốc](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Các bước tiếp theo

Tiếp tục đến [Phần 4: Xây dựng ứng dụng RAG](part4-rag-fundamentals.md) để tìm hiểu cách cung cấp căn cứ từ tài liệu của riêng bạn cho câu trả lời của mô hình cục bộ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->