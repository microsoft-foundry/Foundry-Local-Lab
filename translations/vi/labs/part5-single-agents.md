![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 5: Xây dựng tác tử AI bằng Agent Framework

> **Mục tiêu:** Xây dựng một tác tử có hướng dẫn và vai trò xác định, chạy bằng mô hình Foundry Local cục bộ.

## Tác tử AI là gì?

Ở Phần 3, bạn đã gửi lời nhắc đến một mô hình. Tác tử bổ sung hướng dẫn và cách thực hiện tác vụ bằng mô hình đó; chẳng hạn, bạn có thể yêu cầu tác tử đóng vai trò người đánh giá mã hữu ích. Một số tác tử cũng có thể sử dụng công cụ hoặc duy trì lịch sử hội thoại, nhưng các khả năng đó cần được cấu hình; từ “tác tử” không đảm bảo rằng chúng có sẵn.

Trong bài thực hành này, bạn sẽ chạy một tác tử, thay đổi vai trò của nó và tìm hiểu cách duy trì ngữ cảnh giữa các lượt. Mô hình vẫn tạo ra câu trả lời, vì vậy hãy kiểm tra các kết quả quan trọng.

![Mẫu ChatAgent](../../../translated_images/vi/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) cung cấp các lớp trừu tượng cho tác tử để dùng với nhiều nhà cung cấp mô hình khác nhau. Python sử dụng tích hợp Foundry Local. C# bọc một ứng dụng trò chuyện tương thích với OpenAI chung, trỏ đến dịch vụ cục bộ; [hướng dẫn tích hợp Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) hiện chưa liệt kê nhà cung cấp .NET gốc. Thay vào đó, ví dụ JavaScript tự triển khai một **thủ công** `ChatAgent` dựa trên ứng dụng khách OpenAI; đây không phải là tích hợp với Agent Framework.

| Khái niệm | Trong buổi thực hành này |
|---------|------------------|
| Ứng dụng khách | Kết nối tác tử với mô hình cục bộ. |
| Hướng dẫn | Mô tả vai trò và hành vi mong muốn. |
| Chạy | Gửi tác vụ và nhận phản hồi. |
| Phiên hoặc lịch sử | Mang theo các lượt trước khi được tái sử dụng rõ ràng. |

---

## Bài tập

### Bài tập 1 - Tìm hiểu mẫu tác tử

Tác tử kết hợp ứng dụng khách mô hình với hướng dẫn và một lần gọi. Hướng dẫn khác với tin nhắn của người dùng: hướng dẫn mô tả vai trò xuyên suốt của tác tử, còn tin nhắn của người dùng giao cho tác tử một nhiệm vụ trong lần chạy này.

Hãy xem xét một người đánh giá mã. Hướng dẫn có thể yêu cầu đưa ra phản hồi mang tính xây dựng; tin nhắn của người dùng cung cấp mã cần đánh giá. Câu trả lời có thể thay đổi thế nào nếu hướng dẫn thay vào đó yêu cầu một bản tóm tắt ngắn?

### Bài tập 2 - Chạy ví dụ một tác tử

Chọn một ngôn ngữ. Lần chạy đầu tiên có thể tải xuống mô hình và các nhà cung cấp thực thi, vì vậy hãy dành đủ thời gian và dung lượng ổ đĩa. Các mẫu sử dụng những bí danh khác nhau: Python dùng `phi-4-mini`; JavaScript và C# dùng `phi-3.5-mini`. Nếu không có bí danh này, hãy chọn một mô hình trò chuyện tương thích từ `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Sử dụng Python 3.11–3.14. Từ thư mục gốc của kho lưu trữ, thiết lập môi trường thực hành:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Trên macOS hoặc Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Đọc [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). Tệp này nhập `Agent` từ `agent_framework` và `FoundryLocalClient` từ `agent_framework.foundry`, tạo `FoundryLocalClient(model=alias)`, rồi truyền đối tượng đó cho `Agent(client=client, ...)`. Tệp in ra `result.text`, sau đó dùng `agent.run(..., stream=True)` để nhận phản hồi dạng luồng. Ứng dụng khách chuẩn bị mô hình và dịch vụ HTTP cục bộ; mẫu đóng ứng dụng khách và trình quản lý khi tắt. Xem [hướng dẫn tích hợp Foundry Local chính thức](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Sử dụng Node.js 22 trở lên. Đọc [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` trả về trình quản lý, trình quản lý này khởi chạy dịch vụ web. Mẫu tải mô hình và tạo ứng dụng khách OpenAI bằng URL được phát hiện cùng với `/v1`. Phương thức `ChatAgent` của ứng dụng khách gửi hướng dẫn, lịch sử đã lưu và tin nhắn của người dùng; phương thức này lưu từng lượt vào một mảng trong bộ nhớ.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Đọc [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). Mẫu chuẩn bị các nhà cung cấp thực thi và một mô hình, khởi chạy dịch vụ cục bộ, rồi tạo một ứng dụng khách OpenAI `ChatClient` trỏ đến URL được phát hiện của dịch vụ đó. `AsAIAgent()` bọc ứng dụng khách đó thành một tác tử Agent Framework `AIAgent`. `RunAsync()` trả về một phản hồi; `RunStreamingAsync()` trả về các bản cập nhật. Dự án nhắm đến .NET 10 và tham chiếu `Microsoft.Agents.AI.OpenAI` 1.28.0. Với các bản phát hành mới hơn, hãy xem [ghi chú phát hành Agent Framework](https://github.com/microsoft/agent-framework/releases) và [tích hợp OpenAI chính thức](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Kết quả mong đợi:** Python và C# in ra một câu chuyện cười hoàn chỉnh và một phản hồi dạng luồng. Ví dụ JavaScript in ra một phản hồi hoàn chỉnh. Cách diễn đạt thay đổi tùy theo mô hình và lần chạy.

> **Khắc phục sự cố:** Nếu không tìm thấy hoặc không tải được mô hình, hãy kiểm tra các bí danh hiện có và phần cứng trong Phần 1–2. Kiểm tra phiên bản phụ thuộc trong tệp kê khai của dự án đã chọn, thay vì trộn lẫn các ví dụ từ SDK cũ.

### Bài tập 3 - Thay đổi tính cách

Hướng dẫn giúp định hình phản hồi của tác tử. Hãy thử một trong các vai trò sau bằng cách thay thế phần `instructions` văn bản trong mẫu bạn chọn:

| Tính cách | Ví dụ về hướng dẫn |
|---------|----------------------|
| Người đánh giá mã | “Đưa ra phản hồi mang tính xây dựng về khả năng đọc và tính chính xác.” |
| Hướng dẫn viên du lịch | “Đề xuất hoạt động cho khách tham quan và giải thích ngắn gọn từng lựa chọn.” |
| Gia sư Socrates | “Hướng dẫn người học bằng câu hỏi thay vì đưa ra câu trả lời ngay lập tức.” |
| Người viết tài liệu kỹ thuật | “Giải thích rõ ràng các ý tưởng kỹ thuật và kèm một ví dụ ngắn.” |

1. Thay đổi lời nhắc của người dùng cho phù hợp với vai trò.
2. Chạy lại ví dụ và so sánh câu trả lời với bản ban đầu.
3. Làm cho hướng dẫn cụ thể hơn rồi thử thêm một lần nữa.

**Kết quả mong đợi:** Phản hồi phải thể hiện vai trò mới, dù hướng dẫn không đảm bảo đầu ra chính xác hoặc tuân thủ yêu cầu.

### Bài tập 4 - Duy trì ngữ cảnh giữa các lượt

Hướng dẫn của tác tử không tự động khiến các lần gọi độc lập chia sẻ một cuộc hội thoại. Một **phiên** lưu giữ ngữ cảnh cho một cuộc hội thoại; hãy tái sử dụng phiên đó cho cả hai lần gọi. Các mẫu một tác tử trong bài thực hành này dành cho Python và C# không truyền một phiên dùng chung, vì vậy không nên trình bày hai lần gọi của chúng như một minh họa về bộ nhớ. Trong bài tập này, hãy đổi hướng dẫn của tác tử thành “Bạn là một trợ lý hữu ích” trước khi thay thế các lần gọi.

Trong mẫu Python, sau khi tạo `agent`, hãy thay các khối minh họa không phát trực tuyến và phát trực tuyến bên trong `try` bằng đoạn sau:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

Trong mẫu C# , sau khi tạo `joker`, hãy thay đoạn mã từ `var prompt` đến hết phần xuất dữ liệu dạng luồng bằng đoạn sau:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

Đây là phần bổ sung bên trong các phương thức mẫu hiện có, không phải các tệp độc lập. Trong JavaScript, mẫu một tác tử đã lưu giữ sẵn `this.history`. Hãy thay lời gọi `agent.run()` hiện có và câu lệnh in, trước phần dọn dẹp, bằng đoạn sau:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Cả hai lần gọi đều sử dụng cùng một thể hiện tác tử. Lịch sử chỉ nằm trong bộ nhớ và sẽ mất khi tiến trình kết thúc.

**Kết quả mong đợi:** Phản hồi thứ hai có thể sử dụng tên được nêu ở lượt đầu tiên. Nếu không, hãy kiểm tra các tin nhắn hoặc phiên rồi thử lại; câu trả lời do mô hình tạo ra không mang tính xác định. Xem [các cuộc hội thoại và bộ nhớ của Agent Framework](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Bài tập 5 - Yêu cầu đầu ra có cấu trúc

Yêu cầu tác tử trả về một đối tượng JSON có các trường `sentiment` và `summary` cho một câu ngắn. Bài tập Python sau đây dựa trên mẫu một tác tử hiện có: thêm `import json` gần các câu lệnh nhập, đổi hướng dẫn của tác tử thành `Return only JSON with string fields sentiment and summary.`, rồi thay các lời gọi minh họa bên trong `try` bằng đoạn sau:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

Trong JavaScript hoặc C#, áp dụng thay đổi tương tự cho hướng dẫn và dùng văn bản trả về từ mẫu cùng với `JSON.parse` hoặc `System.Text.Json.JsonDocument.Parse`, tương ứng. Xử lý lỗi phân tích cú pháp và kiểm tra xem cả hai trường có tồn tại, đồng thời chứa chuỗi, trước khi sử dụng. Chạy ví dụ vài lần và so sánh phản hồi thô nếu bước xác thực thất bại.

**Kết quả mong đợi:** Bạn có thể nhận được một đối tượng JSON hữu ích, nhưng chỉ riêng hướng dẫn không thể thực thi một lược đồ hoặc đảm bảo phản hồi hợp lệ. Đừng bao giờ coi mức độ tự tin do mô hình tự báo cáo là một xác suất đã được hiệu chuẩn. Để biết các tùy chọn đầu ra có cấu trúc được hỗ trợ, hãy xem [hướng dẫn đầu ra có cấu trúc của Agent Framework](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Điểm chính cần nhớ

| Khái niệm | Điều bạn đã học |
|---------|-----------------|
| Vai trò | Hướng dẫn định hướng hành vi nhưng không đảm bảo hành vi đó. |
| Framework và mã tùy chỉnh | Python và C# sử dụng Agent Framework; JavaScript tự triển khai trình bao bọc. |
| Cuộc hội thoại | Tái sử dụng một phiên hoặc lưu giữ lịch sử một cách rõ ràng để duy trì ngữ cảnh. |
| Đầu ra có cấu trúc | Phân tích cú pháp và xác thực đầu ra của mô hình, ngay cả khi đã yêu cầu JSON. |
| Thực thi cục bộ | Foundry Local chạy mô hình trên thiết bị; cần kết nối mạng để tải xuống lần đầu. |

## Các bước tiếp theo

Tiếp tục đến [Phần 6: Quy trình làm việc nhiều tác tử](part6-multi-agent-workflows.md) để kết nối các tác tử chuyên biệt thành một quy trình.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->