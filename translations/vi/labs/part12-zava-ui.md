![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 12: Xây dựng giao diện web cho Zava Creative Writer

> **Mục tiêu:** Thêm giao diện chạy trên trình duyệt cho Zava Creative Writer để bạn có thể theo dõi quy trình nhiều tác tử chạy theo thời gian thực, với huy hiệu trạng thái tác tử cập nhật trực tiếp và văn bản bài viết được truyền liên tục, tất cả đều được phục vụ từ một máy chủ web cục bộ duy nhất.

Trong [Phần 7](part7-zava-creative-writer.md) bạn đã khám phá Zava Creative Writer dưới dạng một ứng dụng **CLI** (JavaScript, C#) và một **API không giao diện** (Python). Trong bài thực hành này, bạn sẽ kết nối một giao diện dùng chung viết bằng **HTML thuần/CSS/JavaScript** với từng backend để người dùng có thể tương tác với quy trình qua trình duyệt thay vì thiết bị đầu cuối.

---

## Bạn sẽ học được gì

| Mục tiêu | Mô tả |
|-----------|-------------|
| Phục vụ tệp tĩnh từ backend | Gắn một thư mục/CSS/JS bên cạnh route API |
| Tiếp nhận NDJSON truyền trực tuyến trong trình duyệt | Dùng Fetch API với `ReadableStream` để đọc JSON được phân tách bằng dòng mới |
| Thông điệp truyền trực tuyến | So sánh thông điệp tiến trình của các backend và những khác biệt đã biết |
| Cập nhật giao diện theo tiến trình | Cập nhật huy hiệu trạng thái tác tử và truyền văn bản bài viết từng token |
| Thêm lớp HTTP vào ứng dụng CLI | Bọc logic điều phối hiện có trong máy chủ kiểu Express (JS) hoặc Minimal API của ASP.NET Core (C#) |

---

## Kiến trúc

Giao diện là một tập hợp tệp tĩnh duy nhất (`index.html`, `style.css`, `app.js`) được cả ba backend dùng chung. Mỗi backend cung cấp cùng hai route:

![Kiến trúc Zava UI — giao diện dùng chung với ba backend](../../../images/part12-architecture.svg)

| Route | Phương thức | Mục đích |
|-------|--------|---------|
| `/` | GET | Phục vụ giao diện tĩnh |
| `/api/article` | POST | Chạy quy trình nhiều tác tử và truyền các thông điệp tiến trình |

Giao diện gửi phần thân JSON và đọc phản hồi dưới dạng JSON được phân tách bằng dòng mới (NDJSON). Giao diện xử lý các dòng đối tượng có trường `type` để cập nhật bảng điều khiển tương ứng và bỏ qua các dòng JSON khác:

Phần thân yêu cầu chứa `research`, `products`, và các trường dạng chuỗi `assignment` . Mặc dù các backend đặt kiểu phương tiện phản hồi là `text/event-stream`, chúng không sử dụng định dạng đóng khung của Server-Sent Events (`data:` các dòng và dấu phân cách dòng trống).

Backend Python phát ra từng thông điệp tiến trình và mảng đánh giá cuối cùng trên một dòng JSON riêng. Chưa xác minh ba backend hoạt động giống hệt nhau.

| Loại thông điệp | Ý nghĩa |
|-------------|---------|
| `message` | Cập nhật trạng thái (ví dụ: "Đang khởi chạy tác vụ của tác tử nghiên cứu...") |
| `researcher` | Đã có kết quả nghiên cứu |
| `marketing` | Đã có kết quả tìm kiếm sản phẩm |
| `writer` | Tác tử viết bài đã bắt đầu hoặc hoàn tất (chứa `{ start: true }` hoặc `{ complete: true }`) |
| `partial` | Một token được truyền trực tuyến từ tác tử viết bài (chứa `{ text: "..." }`) |
| `editor` | Đã có kết luận của biên tập viên |
| `error` | Đã xảy ra lỗi |

![Định tuyến loại thông điệp trong trình duyệt](../../../images/part12-message-types.svg)

![Trình tự truyền trực tuyến — Giao tiếp giữa trình duyệt và backend](../../../images/part12-streaming-sequence.svg)

---

## Điều kiện tiên quyết

- Hoàn thành [Phần 7: Zava Creative Writer](part7-zava-creative-writer.md)
- Nền tảng Foundry Local được hỗ trợ: Windows 11, phiên bản 24H2 (bản dựng 26100) hoặc mới hơn, hoặc macOS/Linux trên kiến trúc được hỗ trợ. Xem [tài liệu tham khảo Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) để biết chi tiết về nền tảng.
- Môi trường chạy cho backend bạn định chạy: **Python 3.11–3.14**, **Node.js 22 trở lên**, hoặc **.NET 10 SDK**.
- Kết nối Internet và đủ dung lượng đĩa cho lần chạy đầu tiên. Mỗi backend dùng SDK để tải xuống `phi-3.5-mini` nếu chưa được lưu trong bộ nhớ đệm; không cần cài đặt Foundry Local CLI hoặc tải trước mô hình.
- Trình duyệt web hiện đại (Chrome, Edge, Firefox hoặc Safari)

---

## Giao diện dùng chung

Trước khi chỉnh sửa mã backend, hãy dành chút thời gian khám phá giao diện mà cả ba nhánh ngôn ngữ sẽ dùng. Các tệp nằm trong `zava-creative-writer-local/ui/`:

| Tệp | Mục đích |
|------|---------|
| `index.html` | Bố cục trang: biểu mẫu nhập liệu, huy hiệu trạng thái tác tử, vùng hiển thị bài viết và các bảng chi tiết có thể thu gọn |
| `style.css` | Kiểu dáng tối giản với các trạng thái màu cho huy hiệu trạng thái (đang chờ, đang chạy, hoàn tất, lỗi) |
| `app.js` | Lệnh gọi Fetch, `ReadableStream` trình đọc dòng và logic cập nhật DOM |

> **Mẹo:** Mở `index.html` trực tiếp trong trình duyệt để xem trước bố cục. Hiện chưa có gì hoạt động vì chưa có backend, nhưng bạn có thể xem cấu trúc.

### Cách hoạt động của Trình đọc luồng

Đoạn trích sau từ `app.js` đọc phần thân phản hồi từng khối và tách theo ranh giới dòng mới:

```javascript
async function readStream(response) {
  const reader = response.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    buffer += decoder.decode(value, { stream: true });
    // Split on newlines; each complete line is a JSON message
    const lines = buffer.split("\n");
    // The last element may be an incomplete line, so keep it in the buffer
    buffer = lines.pop();

    for (const line of lines) {
      const trimmed = line.trim();
      if (!trimmed) continue;
      try {
        const msg = JSON.parse(trimmed);
        // Only process objects with { type } (NDJSON from orchestrator)
        if (msg && typeof msg === "object" && msg.type) {
          handleMessage(msg);
        }
      } catch {
        // Skip lines that are not valid JSON
      }
    }
  }
  // The full function also tries to process any remaining buffer.
}
```

Mỗi thông điệp đã phân tích được chuyển đến `handleMessage()`, nơi cập nhật phần tử DOM liên quan dựa trên `msg.type`. Đọc toàn bộ hàm trong `app.js` để xem cách hàm xử lý phần bộ đệm còn lại sau khi luồng kết thúc.

---

## Bài tập

### Bài tập 1: Chạy Backend Python với Giao diện

Biến thể Python (FastAPI) đã có sẵn một điểm cuối API truyền trực tuyến. Thay đổi duy nhất là gắn thư mục `ui/` dưới dạng tệp tĩnh.

**1.1** Đi đến thư mục API Python và cài đặt các phần phụ thuộc:

```bash
cd zava-creative-writer-local/src/api
pip install -r requirements.txt
```

```powershell
cd zava-creative-writer-local\src\api
pip install -r requirements.txt
```

**1.2** Khởi động máy chủ:

```bash
uvicorn main:app --reload --port 8000
```

```powershell
uvicorn main:app --reload --port 8000
```

**1.3** Mở trình duyệt tại `http://localhost:8000`. Bạn sẽ thấy giao diện Zava Creative Writer với ba trường văn bản và nút "Generate Article".

**1.4** Nhấp vào **Generate Article** với các giá trị mặc định. Theo dõi thay đổi trạng thái của tác tử và văn bản bài viết trong bảng đầu ra. Nếu biên tập viên yêu cầu chỉnh sửa, tác tử viết bài và biên tập viên sẽ chạy lại.

Nếu biên tập viên trả về JSON không hợp lệ hoặc quyết định không được nhận diện, backend sẽ gửi lỗi thay vì mặc định phê duyệt bài viết.

> **Khắc phục sự cố:** Nếu trang hiển thị phản hồi JSON thay vì giao diện, hãy đảm bảo bạn đang chạy phiên bản đã cập nhật của `main.py` có gắn các tệp tĩnh. Điểm cuối `/api/article` vẫn hoạt động tại đường dẫn ban đầu; phần gắn tệp tĩnh phục vụ giao diện ở mọi route khác.

**Cách hoạt động:** Phiên bản đã cập nhật của `main.py` thêm một dòng duy nhất ở cuối:

```python
app.mount("/", StaticFiles(directory=str(ui_dir), html=True), name="ui")
```

Lệnh này phục vụ mọi tệp từ `zava-creative-writer-local/ui/` dưới dạng tài nguyên tĩnh, với `index.html` làm tài liệu mặc định. Route `/api/article` POST được đăng ký trước phần gắn tệp tĩnh nên được ưu tiên.

---

### Bài tập 2: Thêm Máy chủ Web vào Biến thể JavaScript

Hiện tại, biến thể JavaScript là một ứng dụng CLI (`main.mjs`). Một tệp mới, `server.mjs`, bọc các mô-đun tác tử tương tự sau một máy chủ HTTP và phục vụ giao diện dùng chung.

**2.1** Đi đến thư mục JavaScript và cài đặt các phần phụ thuộc:

```bash
cd zava-creative-writer-local/src/javascript
npm install
```

```powershell
cd zava-creative-writer-local\src\javascript
npm install
```

**2.2** Khởi động máy chủ web:

```bash
node server.mjs
```

```powershell
node server.mjs
```

Bạn sẽ thấy:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:3000
```

**2.3** Mở `http://localhost:3000` trong trình duyệt và nhấp vào **Generate Article**. Backend JavaScript phục vụ cùng giao diện; hãy so sánh thông điệp trạng thái của nó với backend Python.

**Tìm hiểu mã:** Mở `server.mjs` và lưu ý các mẫu chính:

- **Phục vụ tệp tĩnh** dùng các mô-đun tích hợp sẵn của Node.js `http`, `fs`, và `path` mà không cần khung bên ngoài.
- **Bảo vệ chống duyệt đường dẫn** chuẩn hóa đường dẫn được yêu cầu và xác minh đường dẫn vẫn nằm trong thư mục `ui/` .
- **Truyền trực tuyến NDJSON** dùng một hàm trợ giúp `sendLine()` tuần tự hóa từng đối tượng, loại bỏ ký tự xuống dòng nội bộ và thêm ký tự xuống dòng ở cuối.
- **Điều phối tác tử** tái sử dụng các mô-đun hiện có `researcher.mjs`, `product.mjs`, `writer.mjs`, và `editor.mjs` mà không thay đổi.

<details>
<summary>Đoạn mã chính từ server.mjs</summary>

```javascript
function sendLine(res, obj) {
  res.write(JSON.stringify(obj).replace(/\n/g, "") + "\n");
}

// Researcher
sendLine(res, { type: "message", message: "Starting researcher agent task...", data: {} });
let researchResult = await research(researchContext, feedback);
sendLine(res, { type: "researcher", message: "Completed researcher task", data: researchResult });

// Writer (streaming)
for await (const token of write(...)) {
  sendLine(res, { type: "partial", message: "token", data: { text: token } });
}
```

</details>

---

### Bài tập 3: Thêm Minimal API vào Biến thể C# #

Biến thể C# hiện là ứng dụng bảng điều khiển. Một dự án mới, `csharp-web`, dùng Minimal API của ASP.NET Core để cung cấp cùng quy trình dưới dạng dịch vụ web.

**3.1** Đi đến dự án web C# và khôi phục các gói:

```bash
cd zava-creative-writer-local/src/csharp-web
dotnet restore
```

```powershell
cd zava-creative-writer-local\src\csharp-web
dotnet restore
```

**3.2** Chạy máy chủ web:

```bash
dotnet run
```

```powershell
dotnet run
```

Bạn sẽ thấy:

```
Starting Foundry Local service...
Model already downloaded: phi-3.5-mini
Loading model: phi-3.5-mini...
Model ready: ...

Zava Creative Writer UI is running at http://localhost:5000
```

**3.3** Mở `http://localhost:5000` trong trình duyệt và nhấp vào **Generate Article**.

**Tìm hiểu mã:** Mở `Program.cs` trong thư mục `csharp-web` và lưu ý:

- Tệp dự án sử dụng `Microsoft.NET.Sdk.Web` thay vì `Microsoft.NET.Sdk`, thành phần này bổ sung hỗ trợ ASP.NET Core.
- Tệp tĩnh được phục vụ thông qua `UseDefaultFiles` và `UseStaticFiles` trỏ đến thư mục dùng chung `ui/` .
- Điểm cuối `/api/article` ghi các dòng NDJSON trực tiếp vào `HttpContext.Response` và flush sau mỗi dòng để truyền trực tuyến theo thời gian thực.
- Toàn bộ logic tác tử (`RunResearcher`, `RunProductSearch`, `RunEditor`, `BuildWriterMessages`) giống với phiên bản bảng điều khiển.

<details>
<summary>Đoạn mã chính từ csharp-web/Program.cs</summary>

```csharp
app.MapPost("/api/article", async (HttpContext ctx) =>
{
    ctx.Response.ContentType = "text/event-stream; charset=utf-8";

    async Task SendLine(object obj)
    {
        var json = JsonSerializer.Serialize(obj).Replace("\n", "") + "\n";
        await ctx.Response.WriteAsync(json);
        await ctx.Response.Body.FlushAsync();
    }

    // Researcher
    await SendLine(new { type = "message", message = "Starting researcher agent task...", data = new { } });
    var researchResult = RunResearcher(body.Research, feedback);
    await SendLine(new { type = "researcher", message = "Completed researcher task", data = (object)researchResult });

    // Writer (streaming)
    foreach (var update in completionUpdates)
    {
        if (update.ContentUpdate.Count > 0)
        {
            var text = update.ContentUpdate[0].Text;
            await SendLine(new { type = "partial", message = "token", data = new { text } });
        }
    }
});
```

</details>

---

### Bài tập 4: Khám phá Huy hiệu Trạng thái Tác tử

Giờ đây, sau khi đã khám phá giao diện, hãy xem cách giao diện cập nhật các huy hiệu trạng thái. Tiến trình thực tế phụ thuộc vào việc backend, mô hình và luồng hoàn tất thành công.

**4.1** Mở `zava-creative-writer-local/ui/app.js` trong trình soạn thảo.

**4.2** Tìm hàm `handleMessage()` . Lưu ý cách hàm ánh xạ loại thông điệp sang các cập nhật DOM:

| Loại thông điệp | Thao tác trên giao diện |
|-------------|-----------|
| `message` có chứa "researcher" | Đặt huy hiệu Researcher thành "Running" |
| `researcher` | Đặt huy hiệu Researcher thành "Done" và điền bảng Research Results |
| `marketing` | Đặt huy hiệu Product Search thành "Done" và điền bảng Product Matches |
| `writer` cùng với `data.start` | Đặt huy hiệu Writer thành "Running" và xóa đầu ra bài viết |
| `partial` | Nối văn bản token vào đầu ra bài viết |
| `writer` cùng với `data.complete` | Đặt huy hiệu Writer thành "Done" |
| `editor` | Đặt huy hiệu Editor thành "Done" và điền bảng Editor Feedback |

**4.3** Mở các bảng có thể thu gọn "Research Results", "Product Matches" và "Editor Feedback" bên dưới bài viết để xem JSON thô do từng tác tử tạo ra.

---

### Bài tập 5: Tùy chỉnh Giao diện (Nâng cao)

Thử thực hiện một hoặc nhiều cải tiến sau:

**5.1 Thêm số từ.** Sau khi tác tử viết bài hoàn tất, hiển thị số từ của bài viết bên dưới bảng đầu ra. Bạn có thể tính giá trị này trong `handleMessage` khi `type === "writer"` và `data.complete` đều là true:

```javascript
case "writer":
  if (data && data.complete) {
    setAgentState(statusWriter, "done");
    const words = articleOutput.textContent.trim().split(/\s+/).length;
    articleOutput.textContent += "\n\n[Word count: " + words + "]";
  }
  break;
```

**5.2 Thêm chỉ báo thử lại.** Khi biên tập viên yêu cầu chỉnh sửa, quy trình sẽ chạy lại. Hiển thị biểu ngữ "Revision 1" hoặc "Revision 2" trong bảng trạng thái. Lắng nghe một thông điệp có `message` loại chứa "Revision" và cập nhật một phần tử DOM mới.

**5.3 Chế độ tối.** Thêm nút bật/tắt và một lớp `.dark` cho `<body>`. Ghi đè màu nền, văn bản và bảng trong `style.css` bằng một bộ chọn `body.dark` .

---

## Tóm tắt

| Việc đã làm | Cách thực hiện |
|-------------|-----|
| Phục vụ giao diện từ backend Python | Gắn thư mục `ui/` với `StaticFiles` trong FastAPI |
| Thêm máy chủ HTTP vào biến thể JavaScript | Tạo `server.mjs` bằng mô-đun tích hợp sẵn của Node.js `http` . |
| Đã bổ sung một API web cho C# biến thể | Đã tạo một dự án mới `csharp-web` với các API tối giản của ASP.NET Core |
| Đã dùng NDJSON dạng luồng trong trình duyệt | Đã sử dụng `fetch()` với `ReadableStream` và phân tích JSON theo từng dòng |
| Đã cập nhật giao diện người dùng theo thời gian thực | Đã ánh xạ các loại thông điệp thành các cập nhật DOM (huy hiệu, văn bản, bảng có thể thu gọn) |

---

## Những điểm chính

1. Một **giao diện người dùng tĩnh dùng chung** có thể hoạt động với bất kỳ backend nào hỗ trợ cùng giao thức truyền trực tuyến, qua đó củng cố giá trị của mô hình API tương thích với OpenAI.
2. **JSON phân tách bằng dòng mới (NDJSON)** là định dạng truyền trực tuyến đơn giản, hoạt động trực tiếp với API của trình duyệt `ReadableStream` API.
3. Biến thể **Python** cần ít thay đổi nhất vì đã có sẵn một endpoint FastAPI; các biến thể JavaScript và C# cần một lớp bọc HTTP mỏng.
4. Việc giữ giao diện người dùng ở dạng **HTML thuần/CSS/JS** giúp tránh các công cụ dựng, phần phụ thuộc vào framework và độ phức tạp bổ sung cho người học trong hội thảo.
5. Các mô-đun tác tử tương tự (Nhà nghiên cứu, Quản lý sản phẩm, Biên tập viên, Biên tập viên) được dùng lại mà không cần sửa đổi; chỉ có lớp truyền tải thay đổi.

---

## Đọc thêm

| Tài nguyên | Liên kết |
|----------|------|
| MDN: Sử dụng luồng có thể đọc | [developer.mozilla.org/en-US/docs/Web/API/ReadableStream](https://developer.mozilla.org/en-US/docs/Web/API/ReadableStream) |
| Tệp tĩnh FastAPI | [fastapi.tiangolo.com/tutorial/static-files](https://fastapi.tiangolo.com/tutorial/static-files/) |
| Tệp tĩnh ASP.NET Core | [learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/static-files) |
| Đặc tả NDJSON | [ndjson.org](https://ndjson.org) |
| Foundry Local | [foundrylocal.ai](https://foundrylocal.ai) |

---

Tiếp tục đến [Phần 13: Hoàn tất hội thảo](part13-workshop-complete.md) để xem tóm tắt mọi thứ bạn đã xây dựng trong suốt hội thảo này.

---

[← Phần 11: Gọi công cụ](part11-tool-calling.md) | [Phần 13: Hoàn tất hội thảo →](part13-workshop-complete.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->