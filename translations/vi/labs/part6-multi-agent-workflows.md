![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 6: Quy trình làm việc đa tác tử

> **Mục tiêu:** Kết nối các tác tử chuyên biệt thành một quy trình tuần tự chạy cục bộ và tìm hiểu cách thông tin được truyền giữa chúng.

## Tại sao cần đa tác tử?

Ở Phần 5, bạn đã giao một vai trò cho một tác tử. Quy trình làm việc đa tác tử chia một nhiệm vụ lớn thành các vai trò nhỏ hơn: chẳng hạn, một tác tử đề xuất ghi chú, tác tử khác viết bản nháp và tác tử thứ ba đánh giá.

Cách phân chia này giúp dễ kiểm tra từng bước hơn, nhưng không khiến kết quả tự động chính xác. Mỗi tác tử có thể lặp lại hoặc tạo ra lỗi, vì vậy hãy kiểm chứng các khẳng định quan trọng bằng những nguồn đáng tin cậy.

![Quy trình làm việc đa tác tử](../../../translated_images/vi/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Mẫu | Mô tả |
|---------|-------------|
| Tuần tự | Đầu ra của bước này trở thành đầu vào của bước tiếp theo. |
| Vòng lặp phản hồi | Phản hồi của người đánh giá kích hoạt việc sửa đổi, tùy theo điều kiện dừng. |
| Mô hình dùng chung | Các tác tử sử dụng cùng một mô hình hoặc điểm cuối cục bộ nhưng có chỉ dẫn khác nhau. Điều này không tự động chia sẻ lịch sử hội thoại của chúng. |
| Bàn giao có cấu trúc | Một cấu trúc đã được xác thực, chẳng hạn như đối tượng JSON, có thể giúp xử lý đầu ra dễ dàng hơn. |

---

## Bài tập

### Bài tập 1 - Chạy quy trình đa tác tử

Các ví dụ sử dụng chuỗi Nhà nghiên cứu → Người viết → Biên tập viên. Chọn một ngôn ngữ và chạy toàn bộ ví dụ từ thư mục gốc của kho lưu trữ. Việc tải xuống mô hình và nhà cung cấp thực thi lần đầu có thể mất thời gian.

<details>
<summary><strong>🐍 Python</strong></summary>

Với Python 3.11–3.14, hãy thiết lập môi trường workshop:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Trên macOS hoặc Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Đọc [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). Tệp này tạo ba đối tượng Agent Framework `Agent` sử dụng chung một `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Đọc [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). Tệp này sử dụng ba phiên bản của `ChatAgent`được viết thủ công trong ví dụ, không phải Microsoft Agent Framework. Các phiên bản này dùng chung một OpenAI client được trỏ đến dịch vụ cục bộ; lớp bao đa tác tử này không lưu giữ lịch sử hội thoại.

Sử dụng Node.js 22 trở lên, theo yêu cầu của `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Đọc [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). Tệp này sử dụng `AsAIAgent()` để tạo ba tác tử Agent Framework từ một OpenAI chat client cục bộ. Dự án nhắm đến .NET 10.

</details>

**Kết quả dự kiến:** Chương trình in ra ghi chú nghiên cứu, bản nháp và nhận xét biên tập. Ví dụ Python sử dụng `phi-4-mini`; các ví dụ JavaScript và C# sử dụng `phi-3.5-mini`. Đầu ra và mức độ sẵn có của mô hình có thể khác nhau. Nếu cần, hãy chọn một bí danh chat khác đang khả dụng.

### Bài tập 2 - Theo dõi các bước bàn giao

Tìm ba lời gọi sau trong ví dụ của bạn và theo dõi dữ liệu:

1. Tác tử **Nhà nghiên cứu** nhận chủ đề và tạo ghi chú.
2. Tác tử **Người viết** nhận các ghi chú đó và soạn một bài viết.
3. Tác tử **Biên tập viên** nhận cả ghi chú lẫn bản nháp và đưa ra nhận xét.

Trong Python và JavaScript, các bước bàn giao sử dụng `.text`; C# chèn các đối tượng phản hồi được trả về vào lời nhắc tiếp theo. Mã gọi rõ ràng từng tác tử theo thứ tự. Mặc dù Python và C# sử dụng các tác tử Agent Framework **tác tử**, không ví dụ nào trong ba ví dụ này xây dựng quy trình làm việc Agent Framework: thứ tự các bước được viết thủ công trong mã ứng dụng.

**Kết quả dự kiến:** Bạn có thể xác định chính xác văn bản mà mỗi tác tử nhận được. Trong các ví dụ này, Nhà nghiên cứu không có công cụ tìm kiếm trên web: phần “nghiên cứu” được tạo từ kiến thức sẵn có của mô hình, chứ không phải bằng chứng đã được xác minh. Biên tập viên có thể đối chiếu bản nháp với ghi chú, nhưng không thể tự xác minh tính đúng đắn của ghi chú.

> **Mẹo:** Một nhận xét như `ACCEPT` hoặc `REVISE` ở đây chỉ là văn bản được tạo ra. Các ví dụ in nhận xét đó; chúng không phân tích cú pháp, thử lại hoặc áp dụng quy tắc xuất bản.

### Bài tập 3 - Thêm tác tử thứ tư

Mở rộng một bản sao của ví dụ bạn đã chọn bằng cách thêm một tác tử viết tiêu đề sau lời gọi biên tập viên. Yêu cầu tác tử đề xuất ba tiêu đề khác biệt và truyền bản nháp cho nó. Sử dụng cùng kiểu khởi tạo như các tác tử hiện có: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, hoặc C# `chatClient.AsAIAgent(...)`.

Chèn ví dụ tương ứng sau khi in nhận xét của biên tập viên nhưng trước khi dọn dẹp. Các đoạn mã này sử dụng những biến đã được tạo trong ví dụ; chúng không phải chương trình độc lập.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Đặt đoạn mã bên trong khối `try` hiện có để client vẫn mở.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Kết quả dự kiến:** Bước mới sẽ in ra các gợi ý tiêu đề dựa trên bản nháp. Trong chuỗi hiện có, bước này chạy bất kể nhận xét của biên tập viên là gì. Nếu bạn chỉ muốn bước này chạy khi được chấp thuận, hãy triển khai và xác thực quyết định đó một cách rõ ràng thay vì cho rằng nhận xét dạng văn bản là đáng tin cậy.

Thay vào đó, bạn có thể thêm một “trình kiểm tra sự thật” để đối chiếu các khẳng định với ghi chú được cung cấp. Hãy mô tả nó là **trình kiểm tra tính nhất quán** trừ khi nó có quyền truy cập vào các nguồn độc lập, đáng tin cậy.

### Bài tập 4 - Thiết kế quy trình làm việc

Chọn một lĩnh vực và mô tả đầu vào, đầu ra của từng vai trò trước khi viết mã:

| Lĩnh vực | Chuỗi ví dụ |
|--------|------------------|
| Đánh giá mã | Người phân tích → Người đánh giá → Người tóm tắt |
| Hỗ trợ khách hàng | Bộ phân loại → Người phản hồi → Người kiểm tra chất lượng |
| Giáo dục | Người tạo câu đố → Người trả lời → Người chấm điểm |
| Phân tích dữ liệu | Người diễn giải → Nhà phân tích → Người lập báo cáo |

1. Xác định ba vai trò và chỉ dẫn cho từng vai trò.
2. Quyết định thông tin nào được truyền đến mỗi bước và cần làm gì nếu thiếu phản hồi.
3. Triển khai phiên bản tuần tự bằng ví dụ dành cho ngôn ngữ của bạn.
4. Tùy chọn: thêm vòng lặp sửa đổi với số lần thử tối đa và kết quả rõ ràng khi đạt giới hạn.

**Kết quả dự kiến:** Bạn có thể giải thích thứ tự các lời gọi, ngữ cảnh mà mỗi vai trò nhận được và thời điểm quy trình dừng. Thêm vòng lặp phản hồi là phần mở rộng, không phải tính năng đã có trong ví dụ.

---

## Các mẫu điều phối

### Quy trình tuần tự

![Quy trình tuần tự](../../../translated_images/vi/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

Trong quy trình tuần tự, mỗi giai đoạn chạy sau giai đoạn trước đó. Cách này giúp gỡ lỗi đơn giản vì bạn có thể kiểm tra từng bước bàn giao.

### Vòng lặp phản hồi

![Vòng lặp phản hồi](../../../translated_images/vi/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Người đánh giá có thể yêu cầu thử lại. Hãy triển khai quyết định rõ ràng, giới hạn số lần thử và xử lý lỗi; chỉ dựa vào nhận xét của mô hình không phải là cơ chế kiểm soát đáng tin cậy.

### Ngữ cảnh dùng chung

![Ngữ cảnh dùng chung](../../../translated_images/vi/part6-shared-context.63704188ab4995e4.webp)

Dùng chung client hoặc mô hình giúp tiết kiệm công sức thiết lập, nhưng bản thân việc đó không chia sẻ lịch sử hội thoại. Các ví dụ truyền ghi chú và bản nháp một cách rõ ràng trong lời nhắc. Với các quy trình lớn hơn, [tính năng điều phối tuần tự của Agent Framework](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) cung cấp các công cụ tạo quy trình; cách bàn giao hội thoại của tính năng này khác với những lời nhắc được viết thủ công ở đây, vì vậy hãy tham khảo hướng dẫn thay vì cho rằng chúng hoạt động giống hệt nhau.

---

## Điểm chính

| Khái niệm | Điều bạn đã học |
|---------|-----------------|
| Chuyên môn hóa | Chỉ dẫn giao cho mỗi tác tử một vai trò riêng biệt. |
| Bàn giao | Mã ứng dụng chuyển các đầu ra đã chọn cho những bước tiếp theo. |
| Điều phối | Các ví dụ gọi tác tử tuần tự; chúng không sử dụng công cụ tạo quy trình làm việc của framework. |
| Xác minh | Nghiên cứu được tạo ra và nhận xét biên tập cần được kiểm tra độc lập. |
| Phản hồi | Việc thử lại và điều kiện dừng phải được triển khai một cách rõ ràng. |

## Tài nguyên

- [Tích hợp Foundry Local cho Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [Tích hợp OpenAI cho Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Điều phối tuần tự](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Các bước tiếp theo

Tiếp tục đến [Phần 7: Người viết sáng tạo Zava](part7-zava-creative-writer.md) để tìm hiểu một ứng dụng đa tác tử lớn hơn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->