![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 7: Zava Creative Writer - Ứng dụng tổng kết

> **Mục tiêu:** Khám phá một ứng dụng đa tác tử, trong đó bốn tác tử chuyên biệt phối hợp soạn thảo bài viết cho Zava Retail DIY bằng mô hình cục bộ.

Đây là **bài thực hành tổng kết** của hội thảo. Bài thực hành kết hợp mọi nội dung bạn đã học - tích hợp SDK (Phần 3), truy xuất dữ liệu cục bộ (Phần 4), vai trò tác tử (Phần 5), và điều phối đa tác tử (Phần 6) - thành một ứng dụng hoàn chỉnh có sẵn bằng **Python**, **JavaScript**, và **C#**.

---

## Bạn sẽ khám phá những gì

| Khái niệm | Trong Zava Writer |
|---------|----------------------------|
| Chuẩn bị mô hình | Cấu hình dùng chung chọn, tải xuống và nạp mô hình cục bộ |
| Truy xuất kiểu RAG | Tác tử sản phẩm tìm kiếm trong danh mục cục bộ |
| Chuyên biệt hóa tác tử | 4 tác tử có lời nhắc hệ thống riêng biệt |
| Đầu ra truyền trực tuyến | Writer xuất token theo thời gian thực |
| Bàn giao có cấu trúc | Researcher → JSON, Editor → quyết định JSON |
| Vòng lặp phản hồi | Editor có thể yêu cầu tối đa hai lần chỉnh sửa |

---

## Kiến trúc

Zava Creative Writer sử dụng **quy trình tuần tự có phản hồi do bộ đánh giá điều khiển**. Cả ba bản triển khai ngôn ngữ đều theo cùng một kiến trúc:

![Kiến trúc Zava Creative Writer](../../../translated_images/vi/part7-zava-architecture.6abd0d700b667bf6.webp)

### Bốn tác tử

| Tác tử | Đầu vào | Đầu ra | Mục đích |
|-------|-------|--------|---------|
| **Researcher** | Chủ đề + phản hồi tùy chọn | `{"web": [{url, name, description}, ...]}` | Thu thập thông tin nền qua LLM |
| **Product Search** | Chuỗi ngữ cảnh sản phẩm | Danh sách sản phẩm phù hợp | Truy vấn do LLM tạo + tìm kiếm từ khóa trong danh mục cục bộ |
| **Writer** | Nghiên cứu + sản phẩm + yêu cầu + phản hồi | Văn bản bài viết được truyền trực tuyến (được tách tại `---`) | Soạn bài viết chất lượng tạp chí theo thời gian thực |
| **Editor** | Bài viết + phản hồi tự đánh giá của writer | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | Đánh giá chất lượng, kích hoạt thử lại nếu cần |

### Luồng quy trình

1. **Researcher** nhận chủ đề và tạo ghi chú nghiên cứu có cấu trúc (JSON)
2. **Product Search** truy vấn danh mục sản phẩm cục bộ bằng các cụm từ tìm kiếm do LLM tạo
3. **Writer** kết hợp nghiên cứu + sản phẩm + yêu cầu thành bài viết truyền trực tuyến, thêm phản hồi tự đánh giá sau `---` dấu phân cách
4. **Editor** đánh giá bài viết và trả về kết quả JSON:
   - `"accept"` → quy trình hoàn tất
   - `"revise"` → phản hồi được gửi lại cho Researcher và Writer (tối đa 2 lần thử lại)

> **Quan trọng:** Researcher tạo ghi chú bằng mô hình; tác tử này không tìm kiếm trên web hoặc xác minh nguồn. Hãy kiểm tra mọi dữ kiện và trích dẫn trước khi sử dụng bài viết. Kết quả đánh giá của Editor cũng do mô hình tạo ra và không đảm bảo chất lượng.

Nếu Editor trả về JSON không hợp lệ hoặc quyết định không được nhận diện, quy trình sẽ báo lỗi thay vì xem bài viết là đã được chấp nhận.

---

## Điều kiện tiên quyết

- Hoàn thành [Phần 6: Quy trình đa tác tử](part6-multi-agent-workflows.md)
- Thiết bị được hỗ trợ và đủ dung lượng đĩa cho `phi-3.5-mini` mô hình; các mẫu sẽ tải mô hình xuống nếu cần
- Python 3.11–3.14 cho dịch vụ Python; Node.js 22 trở lên cho JavaScript; hoặc .NET 10 SDK cho C#

---

## Bài thực hành

### Bài thực hành 1 - Chạy Zava Creative Writer

Chọn ngôn ngữ của bạn và chạy ứng dụng:

<details>
<summary><strong>🐍 Python - Dịch vụ web FastAPI</strong></summary>

Phiên bản Python chạy dưới dạng **dịch vụ web** có REST API. Đây là ví dụ dùng trong hội thảo, không phải phần phụ trợ đã được gia cố cho môi trường sản xuất.

**Thiết lập (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**Thiết lập (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**Chạy:**
```bash
uvicorn main:app --reload
```

**Kiểm thử từ một cửa sổ dòng lệnh khác (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**Kiểm thử từ một cửa sổ dòng lệnh khác (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

Điểm cuối khai báo `text/event-stream` nhưng xuất JSON được phân tách bằng dòng mới thay vì Server-Sent Events. PowerShell có thể đệm phản hồi. Mỗi lần chỉnh sửa của Editor và bản ghi đánh giá cuối cùng đều xuất hiện trên một dòng JSON riêng.

</details>

<details>
<summary><strong>📦 JavaScript - CLI Node.js</strong></summary>

Phiên bản JavaScript chạy dưới dạng **ứng dụng CLI**, in tiến trình của các tác tử và bài viết trực tiếp ra bảng điều khiển.

**Thiết lập:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**Chạy:**
```bash
node main.mjs
```

Bạn sẽ thấy:
1. Trạng thái tải xuống và nạp mô hình Foundry Local
2. Từng tác tử thực thi tuần tự cùng thông báo trạng thái
3. Bài viết được truyền trực tuyến ra bảng điều khiển theo thời gian thực
4. quyết định chấp nhận/hoặc chỉnh sửa của Editor

</details>

<details>
<summary><strong>💜 C# - Ứng dụng bảng điều khiển .NET</strong></summary>

Phiên bản C# chạy dưới dạng ứng dụng bảng điều khiển **.NET** với cùng quy trình và đầu ra truyền trực tuyến.

**Thiết lập:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**Chạy:**
```bash
dotnet run
```

Mẫu đầu ra tương tự phiên bản JavaScript - thông báo trạng thái tác tử, bài viết truyền trực tuyến và kết quả đánh giá của Editor.

</details>

---

### Bài thực hành 2 - Tìm hiểu cấu trúc mã

Mỗi bản triển khai ngôn ngữ đều có cùng các thành phần logic. Hãy so sánh cấu trúc:

**Python** (`src/api/`):
| Tệp | Mục đích |
|------|---------|
| `foundry_config.py` | Trình quản lý Foundry Local, mô hình và máy khách dùng chung |
| `orchestrator.py` | Điều phối quy trình cùng vòng lặp phản hồi |
| `main.py` | Các điểm cuối FastAPI (`POST /api/article`) |
| `agents/researcher/researcher.py` | Nghiên cứu dựa trên LLM với đầu ra JSON |
| `agents/product/product.py` | Truy vấn do LLM tạo + tìm kiếm từ khóa |
| `agents/writer/writer.py` | Tạo bài viết truyền trực tuyến |
| `agents/editor/editor.py` | Quyết định chấp nhận/hoặc chỉnh sửa dựa trên JSON |

**JavaScript** (`src/javascript/`):
| Tệp | Mục đích |
|------|---------|
| `foundryConfig.mjs` | Cấu hình Foundry Local dùng chung và trạng thái tải xuống |
| `main.mjs` | Bộ điều phối + điểm vào CLI |
| `researcher.mjs` | Tác tử nghiên cứu dựa trên LLM |
| `product.mjs` | Tạo truy vấn bằng LLM + tìm kiếm từ khóa |
| `writer.mjs` | Tạo bài viết truyền trực tuyến (bộ tạo bất đồng bộ) |
| `editor.mjs` | Chấp nhận bằng JSON/hoặc quyết định chỉnh sửa |
| `products.mjs` | Dữ liệu danh mục sản phẩm |

**C#** (`src/csharp/`):
| Tệp | Mục đích |
|------|---------|
| `Program.cs` | Quy trình hoàn chỉnh: nạp mô hình, tác tử, bộ điều phối, vòng lặp phản hồi |
| `ZavaCreativeWriter.csproj` | Dự án .NET 10 với các gói Foundry Local + OpenAI |

> **Ghi chú thiết kế:** Python đặt mỗi tác tử trong một tệp riêng/thư mục (phù hợp với các nhóm lớn). JavaScript dùng một mô-đun cho mỗi tác tử (phù hợp với các dự án cỡ vừa). C# đặt mọi thứ trong một tệp với các hàm cục bộ (phù hợp với các ví dụ độc lập). Trong môi trường sản xuất, hãy chọn mẫu phù hợp với quy ước của nhóm bạn.

---

### Bài thực hành 3 - Theo dõi cấu hình dùng chung

Mỗi tác tử trong quy trình dùng chung một máy khách mô hình Foundry Local. Tìm hiểu cách thiết lập trong từng ngôn ngữ:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

Đoạn trích này cho thấy bí danh trở thành mô hình đã nạp và máy khách HTTP cục bộ như thế nào. Tất cả tác tử đều nhập `client` và `model_id`; toàn bộ tệp cũng xử lý lỗi thiết lập và đóng máy khách, dịch vụ, mô hình cùng trình quản lý khi tắt.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

Đoạn trích này khởi động dịch vụ và chuẩn bị mô hình trước khi tạo máy khách. Tất cả tác tử đều nhập `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - phần đầu của Program.cs</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

Các hàm tác tử sử dụng phần dùng chung `chatClient` trong cùng một tệp. Mẫu đầy đủ cũng phát hiện các trình cung cấp thực thi, là những thành phần thời gian chạy có thể bật khả năng tăng tốc phần cứng.

</details>

> **Mẫu chính:** Chọn mô hình, tải xuống nếu cần và nạp mô hình trước khi gửi yêu cầu. Mẫu Python khởi động dịch vụ web sau khi nạp; mẫu JavaScript và C# khởi động dịch vụ trước. Mỗi mẫu sử dụng URL dịch vụ được gán động.

---

### Bài thực hành 4 - Tìm hiểu vòng lặp phản hồi

Vòng lặp phản hồi giúp quy trình này trở nên “thông minh” - Editor có thể gửi lại nội dung để chỉnh sửa. Hãy theo dõi logic:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**Câu hỏi cần cân nhắc:**
- Tại sao giới hạn thử lại được đặt là 2? Điều gì xảy ra nếu bạn tăng giới hạn?
- Tại sao Researcher nhận `researchFeedback` nhưng Writer lại nhận `editorFeedback`?
- Điều gì sẽ xảy ra nếu Editor luôn yêu cầu “chỉnh sửa”?

---

### Bài thực hành 5 - Sửa đổi một tác tử

Hãy thử thay đổi hành vi của một tác tử và quan sát ảnh hưởng đến quy trình:

| Thay đổi | Nội dung cần đổi |
|-------------|----------------|
| **Editor nghiêm ngặt hơn** | Đổi lời nhắc hệ thống của Editor để luôn yêu cầu ít nhất một lần chỉnh sửa |
| **Bài viết dài hơn** | Đổi lời nhắc của Writer từ “800-1000 từ” thành “1500-2000 từ” |
| **Sản phẩm khác** | Thêm hoặc sửa đổi sản phẩm trong danh mục sản phẩm |
| **Chủ đề nghiên cứu mới** | Đổi giá trị mặc định `researchContext` sang một chủ đề khác |
| **Researcher chỉ trả về JSON** | Yêu cầu Researcher trả về 10 mục thay vì 3-5 |

> **Mẹo:** Vì cả ba ngôn ngữ đều triển khai cùng một kiến trúc, bạn có thể thực hiện cùng một thay đổi bằng ngôn ngữ mà bạn cảm thấy thoải mái nhất.

---

### Bài thực hành 6 - Thêm tác tử thứ năm

Mở rộng quy trình bằng một tác tử mới. Một số ý tưởng:

| Tác tử | Vị trí trong quy trình | Mục đích |
|-------|-------------------|---------|
| **Fact-Checker** | Sau Writer, trước Editor | Xác minh các khẳng định dựa trên dữ liệu nghiên cứu |
| **SEO Optimiser** | Sau khi Editor chấp nhận | Thêm mô tả meta, từ khóa, slug |
| **Illustrator** | Sau khi Editor chấp nhận | Tạo lời nhắc hình ảnh cho bài viết |
| **Translator** | Sau khi Editor chấp nhận | Dịch bài viết sang ngôn ngữ khác |

**Các bước:**
1. Viết lời nhắc hệ thống cho tác tử
2. Tạo hàm tác tử (theo mẫu hiện có trong ngôn ngữ của bạn)
3. Chèn tác tử vào bộ điều phối tại vị trí phù hợp
4. Cập nhật phần ghi/nhật đầu ra để thể hiện đóng góp của tác tử mới

---

## Cách Foundry Local và các tác tử phối hợp

Ứng dụng này sử dụng các lệnh gọi chat thông thường và lời nhắc tập trung để tạo ra các tác tử chuyên biệt. Việc điều phối được viết trong ứng dụng, không do một khung tác tử cung cấp:

| Lớp | Thành phần | Vai trò |
|-------|-----------|------|
| **Thời gian chạy** | Foundry Local | Tải xuống, quản lý và phục vụ mô hình cục bộ |
| **Máy khách** | OpenAI SDK | Gửi các yêu cầu hoàn tất chat đến điểm cuối cục bộ |
| **Tác tử** | Lời nhắc hệ thống + lệnh gọi chat | hành vi chuyên biệt nhờ các chỉ dẫn tập trung |
| **Bộ điều phối** | Bộ điều phối quy trình | Quản lý luồng dữ liệu, thứ tự thực hiện và vòng lặp phản hồi |

Điểm mấu chốt: có thể áp dụng những ý tưởng điều phối tổng quát tương tự với một điểm cuối cục bộ. Khả năng của mô hình, chất lượng đầu ra và API được hỗ trợ có thể khác với dịch vụ đám mây. Để tìm hiểu một cách tiếp cận riêng dựa trên khung, hãy xem [Foundry Local với Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## Điểm chính cần ghi nhớ

| Khái niệm | Những gì bạn đã học |
|---------|-----------------|
| Kiến trúc ứng dụng | Cách cấu trúc ví dụ đa tác tử với cấu hình dùng chung và các tác tử riêng biệt |
| Chuẩn bị mô hình | Cách chọn, lưu vào bộ nhớ đệm, nạp và kết nối với mô hình |
| Chuyên biệt hóa tác tử | Mỗi tác tử trong số 4 tác tử đều có chỉ dẫn tập trung và định dạng đầu ra cụ thể |
| Tạo nội dung truyền trực tuyến | Writer xuất token theo thời gian thực, cho phép tạo giao diện người dùng phản hồi nhanh |
| Vòng lặp phản hồi | Cơ chế thử lại do Editor điều khiển có thể yêu cầu chỉnh sửa, nhưng đầu ra vẫn cần được xem xét |
| Mẫu đa ngôn ngữ | Cùng một kiến trúc hoạt động trong Python, JavaScript và C# |
| API cục bộ | Foundry Local cung cấp điểm cuối tương thích OpenAI để suy luận cục bộ |

---

## Bước tiếp theo

Tiếp tục đến [Phần 8: Phát triển dựa trên đánh giá](part8-evaluation-led-development.md) để xây dựng một khung đánh giá có hệ thống cho các tác tử của bạn, sử dụng bộ dữ liệu chuẩn, kiểm tra dựa trên quy tắc và chấm điểm bằng LLM làm giám khảo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->