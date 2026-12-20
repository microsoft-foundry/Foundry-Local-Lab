![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 11: Gọi công cụ với mô hình cục bộ

> **Mục tiêu:** Cho phép mô hình cục bộ gọi các hàm bên ngoài (công cụ) để truy xuất dữ liệu thời gian thực, thực hiện phép tính hoặc tương tác với API — tất cả đều chạy riêng tư trên thiết bị của bạn.

## Gọi công cụ là gì?

Gọi công cụ (còn được gọi là **gọi hàm**) cho phép mô hình ngôn ngữ yêu cầu thực thi các hàm do bạn xác định. Thay vì đoán câu trả lời, mô hình nhận ra khi nào một công cụ có thể hữu ích và trả về yêu cầu có cấu trúc để mã của bạn thực thi. Ứng dụng của bạn chạy hàm, gửi kết quả trở lại, rồi mô hình đưa thông tin đó vào câu trả lời cuối cùng.

![Luồng gọi công cụ](../../../images/tool-calling-flow.svg)

Mẫu này thiết yếu để xây dựng các tác tử có thể:

- **Tra cứu dữ liệu trực tiếp** (thời tiết, giá cổ phiếu, truy vấn cơ sở dữ liệu)
- **Thực hiện phép tính chính xác** (toán học, chuyển đổi đơn vị)
- **Thực hiện hành động** (gửi email, tạo phiếu yêu cầu, cập nhật bản ghi)
- **Truy cập các hệ thống riêng tư** (API nội bộ, hệ thống tệp)

---

## Cách thức hoạt động của tính năng gọi công cụ

Luồng gọi công cụ gồm bốn giai đoạn:

| Giai đoạn | Điều xảy ra |
|-------|-------------|
| **1. Định nghĩa công cụ** | Bạn mô tả các hàm có sẵn bằng JSON Schema — tên, mô tả và tham số |
| **2. Mô hình quyết định** | Mô hình nhận thông điệp của bạn cùng với các định nghĩa công cụ. Nếu một công cụ có thể hữu ích, mô hình trả về một `tool_calls` thay vì câu trả lời bằng văn bản |
| **3. Thực thi cục bộ** | Mã của bạn phân tích lệnh gọi công cụ, chạy hàm và thu thập kết quả |
| **4. Câu trả lời cuối cùng** | Bạn gửi kết quả của công cụ trở lại mô hình, mô hình sẽ tạo câu trả lời cuối cùng |

> **Điểm mấu chốt:** Mô hình không bao giờ thực thi mã. Nó chỉ *yêu cầu* gọi một công cụ. Ứng dụng của bạn quyết định có chấp nhận yêu cầu đó hay không — nhờ vậy bạn luôn nắm toàn quyền kiểm soát.

---

## Những mô hình nào hỗ trợ gọi công cụ?

Không phải mô hình nào cũng hỗ trợ gọi công cụ. Danh mục có các mô hình như `qwen2.5-0.5b`, `qwen3-0.6b` và `phi-4-mini` có công bố hỗ trợ tính năng này. Tính khả dụng, năng lực và dung lượng tải xuống có thể khác nhau tùy biến thể và thay đổi khi danh mục được cập nhật.

Kiểm tra mô hình bạn định sử dụng:

```bash
foundry model info qwen2.5-0.5b -o json
```

Tìm `supportsToolCalling` và kiểm tra biến thể đã chọn trước khi chạy ví dụ. Bài thực hành này sử dụng `qwen2.5-0.5b`; ngay cả mô hình được hỗ trợ cũng có thể tạo lệnh gọi công cụ ngoài dự kiến hoặc không gọi công cụ nào.

---

## Mục tiêu học tập

Sau khi hoàn thành bài thực hành này, bạn sẽ có thể:

- Giải thích mẫu gọi công cụ và lý do mẫu này quan trọng đối với các tác tử AI
- Định nghĩa lược đồ công cụ theo định dạng gọi hàm của OpenAI
- Xử lý luồng hội thoại gọi công cụ nhiều lượt
- Thực thi lệnh gọi công cụ cục bộ và gửi kết quả về mô hình
- Chọn mô hình phù hợp cho các tình huống gọi công cụ

---

## Điều kiện tiên quyết

| Yêu cầu | Chi tiết |
|-------------|---------|
| **CLI Foundry Local** | Đã cài đặt và có trên `PATH` ([Phần 1](part1-getting-started.md)) |
| **SDK Foundry Local** | Python, JavaScript hoặc C# SDK đã cài đặt ([Phần 2](part2-foundry-local-sdk.md)) |
| **Mô hình hỗ trợ gọi công cụ** | qwen2.5-0.5b (sẽ được tự động tải xuống) |

---

## Bài tập

### Bài tập 1 — Tìm hiểu luồng gọi công cụ

Trước khi viết mã, hãy nghiên cứu sơ đồ trình tự sau:

![Sơ đồ trình tự gọi công cụ](../../../images/tool-calling-sequence.svg)

**Những điểm cần lưu ý:**

1. Bạn định nghĩa trước các công cụ dưới dạng đối tượng JSON Schema
2. Phản hồi của mô hình chứa `tool_calls` thay vì nội dung thông thường
3. Mỗi lệnh gọi công cụ có một `id` duy nhất mà bạn phải tham chiếu khi gửi kết quả về
4. Mô hình xem tất cả thông điệp trước đó *cùng với* kết quả của công cụ khi tạo câu trả lời cuối cùng
5. Một phản hồi có thể chứa nhiều lệnh gọi công cụ

> **Thảo luận:** Tại sao mô hình trả về lệnh gọi công cụ thay vì trực tiếp thực thi hàm? Điều này mang lại những lợi ích bảo mật nào?

---

### Bài tập 2 — Định nghĩa lược đồ công cụ

Công cụ được định nghĩa theo định dạng gọi hàm chuẩn của OpenAI. Mỗi công cụ cần có:

- **`type`**: Luôn luôn `"function"`
- **`function.name`**: Tên hàm mang tính mô tả (ví dụ `get_weather`)
- **`function.description`**: Mô tả rõ ràng — mô hình dựa vào đó để quyết định khi nào cần gọi công cụ
- **`function.parameters`**: Đối tượng JSON Schema mô tả các đối số dự kiến

```json
{
  "type": "function",
  "function": {
    "name": "get_weather",
    "description": "Get the current weather for a given city",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **Các phương pháp hay nhất khi mô tả công cụ:**
> - Cụ thể: “Lấy thời tiết hiện tại tại một thành phố” tốt hơn “Lấy thời tiết”
> - Mô tả tham số rõ ràng: mô hình đọc các mô tả này để điền đúng giá trị
> - Đánh dấu tham số bắt buộc và tùy chọn — điều này giúp mô hình quyết định cần hỏi thông tin nào

---

### Bài tập 3 — Chạy các ví dụ gọi công cụ

Mỗi mẫu mã định nghĩa hai công cụ (`get_weather` và `get_population`), gửi một câu hỏi có thể kích hoạt việc sử dụng công cụ, thực thi cục bộ mọi công cụ được yêu cầu rồi gửi kết quả về để nhận câu trả lời cuối cùng.

Các công cụ mẫu trả về **dữ liệu mô phỏng**: thời tiết được mã hóa cứng và giá trị dân số lấy từ một bảng tra cứu nhỏ. Chúng không kết nối với dịch vụ thời tiết hoặc truy xuất thông tin trực tiếp. Mô hình cũng có thể từ chối sử dụng công cụ, trả về phản hồi trống hoặc đưa ra câu trả lời cuối cùng không chính xác, vì vậy hãy so sánh câu trả lời của mô hình với kết quả công cụ được hiển thị. Yêu cầu gọi hàm được in ra dưới dạng văn bản thông thường không phải là lệnh gọi công cụ có cấu trúc và các mẫu không thực thi yêu cầu đó.

<details>
<summary><strong>🐍 Python</strong></summary>

**Điều kiện tiên quyết:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**Chạy:**
```bash
python foundry-local-tool-calling.py
```

> **Khắc phục sự cố:** Trên Windows, nếu đầu ra được chuyển hướng gây ra lỗi `UnicodeEncodeError`, hãy chạy `$env:PYTHONIOENCODING = "utf-8"` trong PowerShell trước khi khởi chạy mẫu.

**Đầu ra dự kiến:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Giải thích mã** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**Điều kiện tiên quyết:**
```bash
cd javascript
npm install
```

**Chạy:**
```bash
node foundry-local-tool-calling.mjs
```

**Đầu ra dự kiến:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Giải thích mã** (`javascript/foundry-local-tool-calling.mjs`):

SDK Foundry Local tải mô hình và khởi chạy dịch vụ cục bộ. Mẫu truyền `model.id` dưới dạng `modelId` cho một hàm trợ giúp, hàm này sử dụng SDK OpenAI để gửi thông điệp và các định nghĩa công cụ:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

Phần còn lại của mẫu kiểm tra `assistantMessage.tool_calls`, chạy từng hàm cục bộ được yêu cầu rồi gửi kết quả về mô hình. Đầu ra thay đổi tùy theo mô hình và mỗi lần chạy; hãy đối chiếu câu trả lời cuối cùng với kết quả công cụ.

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**Điều kiện tiên quyết:**
```bash
cd csharp
dotnet restore
```

**Chạy:**
```bash
dotnet run toolcall
```

**Đầu ra dự kiến:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**Giải thích mã** (`csharp/ToolCalling.cs`):

C# sử dụng hàm trợ giúp `ChatTool.CreateFunctionTool` để định nghĩa công cụ:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### Bài tập 4 — Luồng hội thoại gọi công cụ

Hiểu cấu trúc thông điệp là điều rất quan trọng. Sau đây là toàn bộ luồng, minh họa `messages` mảng ở từng giai đoạn:

**Giai đoạn 1 — Yêu cầu ban đầu:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**Giai đoạn 2 — Mô hình phản hồi bằng tool_calls (chứ không phải nội dung):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**Giai đoạn 3 — Bạn thêm thông điệp của assistant VÀ kết quả của công cụ:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**Giai đoạn 4 — Mô hình tạo câu trả lời cuối cùng dựa trên kết quả công cụ.**

> **Quan trọng:** Trường `tool_call_id` trong thông điệp của công cụ phải khớp với trường `id` trong lệnh gọi công cụ. Nhờ vậy mô hình liên kết kết quả với các yêu cầu tương ứng.

---

### Bài tập 5 — Nhiều lệnh gọi công cụ

Mô hình có thể yêu cầu nhiều lệnh gọi công cụ trong một phản hồi. Hãy thử thay đổi thông điệp người dùng để kích hoạt nhiều lệnh gọi:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

Mô hình có thể trả về hai `tool_calls` — một lệnh cho `get_weather` và một lệnh cho `get_population`. Mẫu xử lý nhiều lệnh gọi bằng cách lặp qua chúng, nhưng mô hình có thể chọn ít lệnh gọi hơn hoặc trả lời trực tiếp.

> **Hãy thử:** Sửa thông điệp người dùng rồi chạy lại mẫu. Mô hình có gọi cả hai công cụ không?

---

### Bài tập 6 — Thêm công cụ của riêng bạn

Mở rộng một trong các mẫu bằng công cụ mới. Ví dụ: thêm một công cụ `get_time` :

1. Định nghĩa lược đồ công cụ:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. Thêm logic thực thi:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. Thêm công cụ vào mảng `tools` và thử với câu hỏi: “Bây giờ là mấy giờ ở Tokyo?”

> **Thử thách:** Thêm một công cụ thực hiện phép tính, chẳng hạn như công cụ `convert_temperature` chuyển đổi giữa độ C và độ F. Thử với câu hỏi: “Đổi 100°F sang độ C.”

---

### Bài tập 7 — So sánh các ứng dụng khách gọi công cụ cục bộ

Các mẫu Python và JavaScript sử dụng SDK OpenAI cùng điểm cuối REST cục bộ của Foundry Local. SDK Foundry Local cũng cung cấp API phiên bản gốc, không cần ứng dụng khách HTTP.

So sánh vòng lặp yêu cầu và kết quả công cụ trong mẫu với ví dụ JavaScript trong [Sử dụng tính năng gọi công cụ với Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local). Trong cả hai cách tiếp cận, ứng dụng của bạn xử lý hàm được yêu cầu và trả kết quả về mô hình.

---

### Bài tập 8 — Tìm hiểu tool_choice

Tham số `tool_choice` yêu cầu cách mô hình nên sử dụng công cụ:

| Giá trị | Hành vi |
|-------|-----------|
| `"auto"` | Mô hình tự quyết định có gọi công cụ hay không (mặc định) |
| `"none"` | Mô hình sẽ không gọi bất kỳ công cụ nào, ngay cả khi đã cung cấp |
| `"required"` | Yêu cầu ít nhất một lệnh gọi công cụ (cố gắng tối đa) |
| `{"type": "function", "function": {"name": "get_weather"}}` | Yêu cầu công cụ có tên được chỉ định (cố gắng tối đa) |

Hãy thử từng tùy chọn trong mẫu Python:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **Lưu ý:** Mức hỗ trợ tùy thuộc vào mô hình. Các lựa chọn `"required"` và hàm được đặt tên chỉ là nỗ lực tối đa, vì vậy hãy luôn kiểm tra phản hồi để tìm lệnh gọi công cụ trước khi xử lý chúng.

---

## Các lỗi thường gặp

| Vấn đề | Giải pháp |
|---------|----------|
| Mô hình không bao giờ gọi công cụ | Kiểm tra khả năng gọi công cụ của mô hình và thử một câu nhắc cần đến một trong những công cụ đã định nghĩa. |
| `tool_call_id` không khớp | Luôn sử dụng `id` từ phản hồi gọi công cụ, không dùng giá trị được mã hóa cứng |
| Mô hình trả về JSON sai định dạng trong `arguments` | Các mô hình nhỏ đôi khi tạo JSON không hợp lệ. Hãy bọc `JSON.parse()` trong khối try/catch |
| Mô hình gọi một công cụ không tồn tại | Thêm trình xử lý mặc định vào hàm `execute_tool` của bạn |
| Vòng lặp gọi công cụ vô hạn | Đặt số vòng tối đa (ví dụ: 5) để ngăn vòng lặp chạy không kiểm soát |

---

## Điểm chính cần ghi nhớ

1. **Tính năng gọi công cụ** cho phép mô hình yêu cầu thực thi hàm thay vì đoán câu trả lời
2. Mô hình **không bao giờ thực thi mã**; ứng dụng của bạn quyết định việc cần chạy
3. Công cụ được định nghĩa dưới dạng đối tượng **JSON Schema** theo định dạng gọi hàm của OpenAI
4. Cuộc hội thoại sử dụng mẫu **nhiều lượt**: người dùng, rồi assistant (tool_calls), tiếp đến là công cụ (trả kết quả), rồi assistant (đưa ra câu trả lời cuối cùng)
5. Luôn kiểm tra xem **mô hình và biến thể bạn chọn có hỗ trợ gọi công cụ hay không**.
6. Sử dụng điểm cuối cục bộ tương thích với OpenAI hoặc API phiên bản gốc của SDK để gửi yêu cầu gọi công cụ

---

Tiếp tục đến [Phần 12: Xây dựng giao diện web cho Zava Creative Writer](part12-zava-ui.md) để bổ sung giao diện trình duyệt cho quy trình nhiều tác tử, có truyền dữ liệu thời gian thực.

---

[← Phần 10: Mô hình tùy chỉnh](part10-custom-models.md) | [Phần 12: Giao diện Zava Writer →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->