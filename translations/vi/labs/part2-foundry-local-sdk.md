![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 2: Tìm hiểu sâu về SDK của Foundry Local

> **Mục tiêu:** Sử dụng SDK của Foundry Local để khám phá và quản lý các mô hình cục bộ, đồng thời tìm hiểu khi nào nên dùng dịch vụ web cục bộ.

## Tổng quan

Trong Phần 1, bạn đã dùng giao diện dòng lệnh (CLI) của Foundry Local để khám phá các mô hình. Giờ đây, bạn có thể thực hiện những việc tương tự từ một ứng dụng bằng bộ công cụ phát triển phần mềm (SDK). Hãy xem SDK là phần trong ứng dụng chuẩn bị mô hình; sau đó, mã trò chuyện của bạn có thể dùng mô hình để trả lời câu hỏi.

Bạn sẽ khám phá vòng đời mô hình bằng Python, JavaScript hoặc C#. Hãy chọn một ngôn ngữ và thực hiện các bài tập theo tốc độ của riêng bạn. Tài liệu tham khảo SDK [hiện hành](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) là tài liệu tham khảo có thẩm quyền cho toàn bộ API.

## Mục tiêu học tập

Sau khi hoàn thành bài thực hành này, bạn sẽ có thể:

- Giải thích sự khác nhau giữa CLI và SDK.
- Khởi tạo một trình quản lý và tìm mô hình trong danh mục của trình quản lý đó.
- Mô tả sự khác nhau giữa tải xuống, tải vào bộ nhớ và dỡ một mô hình.
- Giải thích bí danh, biến thể phần cứng và trình cung cấp thực thi.
- Lựa chọn giữa suy luận gốc và dịch vụ web cục bộ tùy chọn.

---

## Điều kiện tiên quyết

Hoàn thành [Phần 1](part1-getting-started.md). Đối với các ví dụ trong buổi hội thảo, hãy dùng Python 3.11–3.14, Node.js 22 trở lên hoặc SDK .NET 10. Phạm vi phiên bản Python cũng tính đến phần phụ thuộc Agent Framework được dùng trong các bài tập sau.

CLI hữu ích để khám phá danh mục, nhưng SDK hiện tại không yêu cầu cài CLI trên thiết bị của người dùng cuối ứng dụng. Bạn cần có kết nối Internet để tải xuống các gói ban đầu, mô hình và có thể cả trình cung cấp thực thi.

> **Lưu ý:** Dự án C# trong buổi hội thảo nhắm đến .NET 10, một bản phát hành hỗ trợ dài hạn. .NET 9 đã hết hỗ trợ vào ngày 10 tháng 11 năm 2026; xem [vòng đời .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Khái niệm: SDK và CLI

Cả hai công cụ đều quản lý mô hình cục bộ, nhưng phục vụ những nhu cầu khác nhau. Dùng CLI để thao tác tương tác; dùng SDK khi chương trình của bạn cần tự quản lý mô hình.

| Tác vụ | CLI | SDK |
|------|-----|-----|
| Khám phá mô hình | `foundry model list` | Duyệt danh mục của trình quản lý |
| Tải mô hình xuống | `foundry model download <alias>` | Tải xuống thông qua đối tượng mô hình |
| Kiểm tra máy chủ | `foundry server status` | Khởi động dịch vụ web tùy chọn và đọc các URL của dịch vụ |
| Chạy suy luận | Lệnh CLI | Suy luận gốc trong tiến trình hoặc điểm cuối cục bộ tương thích với OpenAI |

Mặt phẳng **điều khiển** chuẩn bị mô hình: tìm kiếm, tải xuống, tải vào bộ nhớ và dỡ mô hình. Mặt phẳng **dữ liệu** xử lý suy luận: gửi lời nhắc và nhận phản hồi được tạo ra. Suy luận gốc không cần máy chủ HTTP; SDK suy luận bên ngoài sử dụng dịch vụ web cục bộ tùy chọn.

---

## Bài tập thực hành

### Bài tập 1: Cài đặt SDK

Dùng tệp phụ thuộc của dự án trong buổi hội thảo, thay vì kết hợp mã từ các thế hệ SDK khác nhau. Kiểm tra các tệp trong bản sao mã nguồn của bạn để biết những phiên bản thực sự được cài đặt.

<details>
<summary><h3>🐍 Python</h3></summary>

Từ thư mục gốc của kho mã, tạo môi trường ảo và kích hoạt môi trường đó:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Trên macOS hoặc Linux, hãy dùng:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Gói hiện tại là `foundry-local-sdk`, được nhập bằng tên `foundry_local_sdk`. Phần nhập và khởi tạo cũ thuộc SDK phiên bản cũ; xem `foundry_local` hướng dẫn di trú [để biết thêm.](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

Tệp của buổi hội thảo `package.json` ghim phiên bản `foundry-local-sdk` 2.5.0. Mã nguồn JavaScript v2 nằm trong [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); thư mục cũ hơn `sdk/js` mô tả cách triển khai phiên bản cũ. Đừng trộn các ví dụ từ những phiên bản chính khác nhau của gói.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Đối với dự án mới, [tài liệu tham khảo SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) hiện tại sử dụng `Microsoft.AI.Foundry.Local`. Các thiết lập dự án theo nền tảng, mã định danh thời gian chạy và phần phụ thuộc GPU Linux tùy chọn rất quan trọng: hãy làm theo tài liệu tham khảo đó và [dự án máy chủ web chính thức](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)thay vì sao chép dải phiên bản gói WinML cũ. Trang [gói NuGet](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) liệt kê các phiên bản đã phát hành.

> **Lưu ý:** Cấu hình dự án của ví dụ chính thức có thể vẫn nhắm đến .NET 9. Hãy kiểm tra framework đích và điều chỉnh sang framework được hỗ trợ trước khi dùng dự án này làm dự án mới; xác minh kết quả trên nền tảng của bạn.

</details>

### Bài tập 2: Khám phá danh mục

Một **danh mục** liệt kê các mô hình có sẵn cho SDK; điều đó không có nghĩa là mọi mô hình đều đã được tải xuống. Hãy bắt đầu với hướng dẫn bắt đầu nhanh ngắn dành cho ngôn ngữ của bạn trong [tài liệu tham khảo SDK hiện hành](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). Hướng dẫn này tạo trình quản lý và liệt kê các mô hình mà không tải mô hình nào vào bộ nhớ.

| Ngôn ngữ | Khởi tạo và danh mục |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, sau đó `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, sau đó `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, sau đó `FoundryLocalManager.Instance.GetCatalogAsync()` và `ListModelsAsync()` |

Cách truy cập singleton trong Python là một phần của API Python hiện hành. Trong JavaScript 2.5.0, hãy dùng trình quản lý được trả về bởi `create()` và giải phóng tài nguyên khi hoàn tất.

<details>
<summary><h3>🐍 Python</h3></summary>

Lưu ví dụ này dưới tên `inspect_catalog.py` trong `python`, rồi chạy lệnh `python inspect_catalog.py` từ thư mục đó:

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**Kết quả dự kiến:** Số lượng và tối đa mười bí danh sẽ xuất hiện. Việc liệt kê này không tải mô hình nào xuống. Trình quản lý sẽ được đóng ngay cả khi thao tác liệt kê thất bại.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Hãy thử ví dụ JavaScript 2.5.0 hoàn chỉnh này sau khi cài đặt các phần phụ thuộc của buổi hội thảo. Lưu ví dụ dưới tên `inspect-catalog.mjs` trong `javascript`, rồi chạy lệnh `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**Kết quả dự kiến:** Bạn sẽ thấy số lượng bí danh, ID được chọn, cùng các ID và siêu dữ liệu hiện có cho những biến thể của bí danh đó. Số lượng và các trường dữ liệu thay đổi tùy theo thiết bị và danh mục. Nếu không có bí danh đó, hãy chọn một bí danh trong `foundry model list`. Việc kiểm tra danh mục không tải mô hình xuống. Ví dụ này làm theo [API mô hình JavaScript có phiên bản](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) và [các kiểu siêu dữ liệu](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Trong [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), hãy chèn đoạn sau ngay sau `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Chạy `dotnet run chat` từ `csharp`. **Kết quả dự kiến:** Số lượng và tối đa mười bí danh sẽ xuất hiện trước khi ví dụ tiếp tục tải xuống và tải vào bộ nhớ mô hình đã chọn. Đoạn mã này bổ sung vào phương thức hiện có, không phải là một chương trình độc lập.

</details>

Để kiểm tra siêu dữ liệu trên nhiều luồng phiên bản, hãy dùng `foundry model info phi-3.5-mini` và `foundry model list --variants` mà không phụ thuộc vào các trường từ API `FoundryModelInfo` cũ.

### Bài tập 3: Tải xuống, tải vào bộ nhớ và dỡ mô hình

Giờ hãy theo dõi hành trình của mô hình. Một **bộ nhớ đệm** là nơi lưu trữ trên đĩa; thao tác tải vào bộ nhớ đưa mô hình đã chọn vào môi trường chạy để suy luận. Dỡ mô hình sẽ giải phóng bộ nhớ nhưng không xóa bản tải xuống trong bộ nhớ đệm.

1. Chọn một bí danh trong `foundry model list` hoặc danh mục SDK. Một **bí danh** là tên ngắn như `phi-4-mini`, `phi-3.5-mini`hoặc `qwen2.5-0.5b`.
2. Lấy đối tượng mô hình bằng `manager.catalog.get_model(alias)` trong Python, `await manager.catalog.getModel(alias)` trong JavaScript hoặc `await catalog.GetModelAsync(alias)` trong C#.
3. Kiểm tra để xác nhận việc tra cứu thành công. Nếu cần, hãy tải mô hình xuống rồi tải vào bộ nhớ. Sau khi sử dụng, hãy dỡ mô hình và dọn dẹp tài nguyên.

Để xem ví dụ trò chuyện hoàn chỉnh, hãy đọc ví dụ mẫu tương ứng trong buổi hội thảo: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), hoặc [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Phần 3 sẽ hướng dẫn bạn chạy ví dụ. Các ví dụ Python và JavaScript dùng `finally` để dọn dẹp; ví dụ C# dỡ mô hình theo luồng chạy bình thường, vì vậy hãy bổ sung bước dọn dẹp an toàn khi có lỗi nếu điều chỉnh ví dụ.

| Bước | Python | JavaScript | C# |
|------|--------|------------|----|
| Tải xuống | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Tải vào bộ nhớ | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Dỡ mô hình | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

Đây là các thao tác riêng lẻ trên mô hình bạn đã lấy ở bước 2, không phải các chương trình độc lập. Bản đã tải xuống vẫn nằm trong bộ nhớ đệm sau khi dỡ mô hình, nên lần chạy sau có thể dùng lại.

Trước tiên, hãy thử toàn bộ vòng đời bằng CLI; thay bí danh nếu không có sẵn:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Kết quả dự kiến:** Mô hình được lưu trong bộ nhớ đệm vẫn xuất hiện trong danh sách sau khi được dỡ. Lần tải xuống đầu tiên có thể mất thời gian. Các lệnh này quản lý daemon của CLI; ứng dụng SDK tự quản lý môi trường chạy trong tiến trình và có thể có cấu hình hoặc vị trí bộ nhớ đệm khác. Đừng cho rằng danh sách mô hình đã tải trong daemon cũng là danh sách mô hình đã tải trong ứng dụng SDK. Xem [tài liệu tham khảo CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

Để xem vòng đời tương tự qua SDK, hãy dùng ví dụ JavaScript hoàn chỉnh trong Bài tập 5 bên dưới. Ví dụ kiểm tra các mô hình đã lưu trong bộ nhớ đệm và đã tải bằng chính trình quản lý của nó trước và sau thao tác.

> **Mẹo:** Lần tải xuống đầu tiên có thể mất vài phút và chiếm nhiều dung lượng đĩa. Tính khả dụng, kích thước mô hình và phần cứng tương thích có thể thay đổi, vì vậy hãy kiểm tra danh mục trực tiếp thay vì dựa vào một danh sách cố định. Dự án [thượng nguồn](https://github.com/microsoft/Foundry-Local) mô tả các họ mô hình, bao gồm GPT-OSS, Qwen, DeepSeek, Mistral và Phi; không phải mô hình hay biến thể nào cũng có trên mọi thiết bị.

### Bài tập 4: Tìm hiểu biến thể và phần cứng

Một **biến thể** là mô hình được chuẩn bị cho một môi trường chạy hoặc thiết bị cụ thể. Một **trình cung cấp thực thi** ((EP)) kết nối suy luận với phần cứng như CPU, GPU hoặc NPU. Bí danh cho phép SDK chọn một biến thể phù hợp hiện có; điều đó không đảm bảo một thiết bị cụ thể hoặc hiệu năng tốt nhất trong mọi cấu hình.

Chạy `foundry model list --variants` và `foundry model info <alias>` để kiểm tra các lựa chọn hiện có. Để biết siêu dữ liệu và phương thức lựa chọn dành riêng cho SDK, hãy tham khảo tài liệu cho phiên bản đã cài đặt.

Siêu dữ liệu có thể giúp bạn so sánh tác vụ, kích thước, giấy phép và các biến thể hiện có của mô hình trước khi tải xuống. Hãy kiểm tra những chi tiết này trong danh mục trực tiếp; mô hình phù hợp để trò chuyện chưa chắc phù hợp để chuyển lời nói thành văn bản hoặc gọi công cụ.

Hướng dẫn [tích hợp suy luận](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) hiện hành có các ví dụ đăng ký trình cung cấp thực thi. Hỗ trợ phần cứng và cách thiết lập khác nhau tùy nền tảng và phiên bản gói. Đừng cho rằng cần một gói WinML riêng hoặc có sẵn một trình cung cấp NPU cụ thể: hãy kiểm tra cấu hình dự án chính thức và các trình cung cấp có trên thiết bị của bạn.

### Bài tập 5: Suy luận gốc hay HTTP cục bộ?

Suy luận gốc chạy trong tiến trình ứng dụng. Đây là điểm khởi đầu hữu ích khi chỉ ứng dụng đó cần dùng mô hình. Hướng dẫn [trò chuyện gốc](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) cung cấp các ví dụ hiện hành hoàn chỉnh cho từng ngôn ngữ.

Dịch vụ web cục bộ cung cấp điểm cuối REST tương thích với OpenAI. Hãy dùng dịch vụ này khi SDK OpenAI hoặc một ứng dụng HTTP khác cần gọi mô hình. Khởi động dịch vụ trước khi đọc URL được cấp, rồi nối thêm `/v1` cho ứng dụng OpenAI như minh họa trong Phần 3. Cổng được cấp động giúp tránh giả định rằng một cổng cố định đang trống.

> **Lưu ý:** SDK JavaScript 2.5.0 dùng `ChatSession` cho ví dụ gốc bên dưới. Phương thức trực tiếp cũ hơn `ChatClient` đã lỗi thời và có định dạng phản hồi khác. Xem [hướng dẫn trò chuyện gốc](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

để biết thêm. Hãy thử kết hợp tính năng truyền dữ liệu suy luận gốc theo luồng với việc kiểm tra vòng đời SDK. Lưu ví dụ JavaScript 2.5.0 hoàn chỉnh này dưới tên `native-lifecycle.mjs` trong `javascript` và chạy lệnh `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**Kết quả dự kiến:** Văn bản sẽ đến theo từng phần. Sau khi dỡ mô hình, trình quản lý này sẽ không còn liệt kê mô hình là đã tải, nhưng mô hình vẫn được lưu trong bộ nhớ đệm. Các mô hình khác cũng có thể xuất hiện trong danh sách. Ví dụ này không khởi động dịch vụ web. Nếu thiết bị cần thiết lập trình cung cấp thực thi bổ sung, hãy tham khảo [hướng dẫn tích hợp chính thức](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Khắc phục sự cố:** Việc tạo nội dung nguyên bản có thể cần nhiều bộ nhớ cho bộ nhớ đệm ngữ cảnh của mô hình. Nếu không thể cấp phát bộ nhớ, hãy đóng các ứng dụng khác tiêu tốn nhiều bộ nhớ hoặc thử một mô hình nhỏ hơn, chẳng hạn như `qwen2.5-0.5b`, bằng cách đổi bí danh. Kết quả và yêu cầu bộ nhớ khác nhau tùy theo mô hình và thiết bị.

Người học Python và C# có thể làm theo các ví dụ đầy đủ trong [hướng dẫn trò chuyện nguyên bản](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), rồi so sánh kết quả với ví dụ HTTP ở Phần 3.

### Bài tập 6: Kiểm tra phiên bản mô hình và cập nhật danh mục

Danh mục mô hình hiện có thay đổi theo thời gian. Trong bài tập về danh mục JavaScript 2.5.0, hãy thêm đoạn sau sau khi lấy được `model` để so sánh biến thể đã chọn với phiên bản mới nhất phù hợp trong danh mục:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Kết quả mong đợi:** Các ID có thể giống nhau hoặc khác nhau. Thao tác này kiểm tra siêu dữ liệu danh mục của SDK; không buộc làm mới, tải xuống, nạp hoặc nâng cấp mô hình. Hãy xem xét biến thể, kích thước, giấy phép và khả năng tương thích với phần cứng trước khi chọn phiên bản khác. Phương thức này được mô tả trong [mã nguồn danh mục có phiên bản](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

Các ví dụ Python cũ về `refresh_catalog()`, `is_model_upgradeable()`, và `upgrade_model()` đều thuộc về API cũ. Hãy kiểm tra [tài liệu tham khảo hiện hành](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) và hướng dẫn di trú cho phiên bản đã cài đặt trước khi thử làm mới hoặc nâng cấp thủ công; bài thực hành này không khẳng định có thao tác công khai tương đương nếu chưa xác minh API.

### Bài tập 7: So sánh mô hình suy luận

Hãy thử một bí danh mô hình trò chuyện thứ hai có trên thiết bị của bạn. Nếu danh mục có `phi-4-mini-reasoning` phù hợp với phần cứng của bạn, hãy so sánh mô hình đó với một mô hình trò chuyện khác hiện có bằng cùng một câu hỏi toán học. Thẻ mô hình của Microsoft [thẻ mô hình](https://huggingface.co/microsoft/Phi-4-mini-reasoning) mô tả trọng tâm của mô hình này là suy luận toán học.

Ví dụ, sau khi kiểm tra các bí danh trong `foundry model list`, hãy chạy riêng đoạn sau:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Kết quả mong đợi:** So sánh câu trả lời với 391, đồng thời quan sát thời gian phản hồi và độ dài đầu ra. Các mô hình có thể đưa ra câu trả lời khác nhau hoặc không chính xác. Mô hình suy luận có thể bao gồm các dấu đánh dấu riêng của mô hình; đừng cho rằng mọi mô hình đều hiển thị quá trình suy luận hoặc dùng cùng một thẻ. Nếu không có bí danh mô hình suy luận, hãy thay vào đó so sánh hai mô hình trò chuyện hiện có.

Nếu không tìm thấy mô hình hoặc không thể nạp mô hình, hãy liệt kê lại danh mục và thử một biến thể tương thích. Hãy xem [tài liệu tham khảo CLI](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) và tài liệu tham khảo SDK dành cho phiên bản đã cài đặt trước khi thay đổi cài đặt phần cứng.

---

## Điểm chính cần ghi nhớ

| Khái niệm | Điều bạn đã học |
|---------|------------------|
| Danh mục và bộ nhớ đệm | Mô hình hiện có và mô hình đã tải xuống là hai danh sách khác nhau. |
| Vòng đời | Khám phá → tải xuống → nạp → sử dụng → gỡ nạp. |
| Bí danh | Tên ngắn giúp chọn biến thể phù hợp với phần cứng hiện có. |
| Nguyên bản và REST | Suy luận trong tiến trình không cần dịch vụ web; các ứng dụng khách tương thích với OpenAI sử dụng điểm cuối cục bộ tùy chọn. |
| Phiên bản | Các thế hệ SDK có API khác nhau; hãy dùng ví dụ phù hợp với gói đã cài đặt. |

## Tài nguyên

- [Tài liệu tham khảo SDK hiện hành](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Hướng dẫn di trú SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Tích hợp Inference SDK](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Hoàn tất trò chuyện nguyên bản](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Các bước tiếp theo

Tiếp tục đến [Phần 3: Sử dụng SDK với OpenAI](part3-sdk-and-apis.md) để kết nối ứng dụng khách OpenAI với một mô hình cục bộ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->