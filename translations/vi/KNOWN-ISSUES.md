# Các sự cố đã biết — Workshop Foundry Local

Các sự cố gặp phải khi xây dựng và kiểm thử workshop này trên thiết bị **Snapdragon X Elite (ARM64)** chạy Windows, với Foundry Local SDK v0.9.0, CLI v0.8.117 và .NET SDK 10.0.

> **Kiểm định phần cứng lần cuối:** 2026-03-11. Các báo cáo này mô tả những phiên bản được liệt kê bên dưới, không nhất thiết là SDK hiện tại. Chúng chưa được kiểm định lại trên phần cứng Snapdragon sau khi chuyển SDK. Các mẫu JavaScript hiện tại sử dụng SDK 2.5.0.

Trên Windows, chạy `.\validate-npu-workaround.ps1` từ thư mục gốc của kho lưu trữ để xây dựng và chạy thử các mẫu C## các mẫu. Các mẫu có thể tải xuống mô hình. Tập lệnh ghi lại mọi chỉ báo nhật ký liên quan đến NPU, nhưng chỉ riêng các chỉ báo đó không chứng minh phần cứng nào đã chạy suy luận.

---

## 1. ONNX Runtime không nhận diện CPU Snapdragon X Elite

**Trạng thái:** Báo cáo upstream trước đây [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) đã đóng; hành vi hiện tại chưa được kiểm định lại
**Mức độ nghiêm trọng:** Cảnh báo (không gây cản trở)
**Thành phần:** ONNX Runtime / cpuinfo
**Tái hiện sự cố trước đây:** Mỗi lần khởi động dịch vụ Foundry Local trên thiết bị Snapdragon X Elite đã kiểm thử

Với SDK trước đây, mỗi lần khởi động dịch vụ Foundry Local đều phát ra hai cảnh báo:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Ảnh hưởng trước đây:** Suy luận vẫn hoạt động bất chấp các cảnh báo. Tổ hợp SDK và thiết bị hiện tại chưa được kiểm tra.

**Mong đợi:** Snapdragon X Elite cần được nhận diện là CPU ARM64 được hỗ trợ mà không phát ra thông báo ở cấp độ lỗi.

---

## 2. SingleAgent gặp NullReferenceException trong lần chạy đầu tiên

**Trạng thái:** Báo cáo upstream trước đây [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) đã đóng; hành vi hiện tại chưa được kiểm định lại
**Mức độ nghiêm trọng:** Nghiêm trọng (sự cố)
**Thành phần:** Foundry Local C# SDK + Microsoft Agent Framework
**Tái hiện sự cố trước đây:** Với các phiên bản được liệt kê bên dưới, `dotnet run agent` bị lỗi ngay sau khi tải mô hình.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Bối cảnh:** Trong phiên bản trước đây, dòng 37 gọi `model.IsCachedAsync(default)`. Sự cố xảy ra trong lần chạy đầu tiên sau khi dừng dịch vụ. Các lần chạy tiếp theo với cùng mã đều thành công. Các lệnh mẫu và CLI đã thay đổi kể từ đó; phiên bản hiện tại vẫn cần được kiểm định trên phần cứng.

**Ảnh hưởng:** Không liên tục — có thể cho thấy tình trạng tranh chấp trong quá trình khởi tạo dịch vụ hoặc truy vấn danh mục của SDK. Lệnh `GetModelAsync()` có thể trả về trước khi dịch vụ sẵn sàng hoàn toàn.

**Mong đợi:** `GetModelAsync()` cần chặn cho đến khi dịch vụ sẵn sàng hoặc trả về thông báo lỗi rõ ràng nếu dịch vụ chưa khởi tạo xong.

---

## 3. C# SDK yêu cầu chỉ định RuntimeIdentifier một cách tường minh

**Trạng thái:** Báo cáo upstream trước đây [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) đã đóng. Trên Windows x64, một bản sao mẫu sử dụng SDK 2.5.0 đã xây dựng và chạy hội thoại với mô hình đã lưu trong bộ nhớ đệm mà không cần RID tường minh. ARM64 và macOS vẫn chưa được xác minh.
**Mức độ nghiêm trọng:** Thiếu sót trong tài liệu
**Thành phần:** `Microsoft.AI.Foundry.Local` gói NuGet
**Tái hiện sự cố trước đây:** Tạo dự án .NET 8+ không có `<RuntimeIdentifier>` trong `.csproj`

Quá trình xây dựng thất bại với:

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Bối cảnh trước đây:** SDK trước đây đi kèm các tệp nhị phân gốc và yêu cầu phân giải tài sản dành riêng cho nền tảng. Việc kiểm tra Windows x64 ở trên không xác nhận liệu có cần cách khắc phục tương tự trên các nền tảng khác hoặc với các phiên bản SDK khác hay không.

Điều này được ghi lại trên MS Learn ([Cách sử dụng tính năng hoàn tất hội thoại gốc](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp)), nơi hướng dẫn chạy có nội dung:

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

Tuy nhiên, người dùng phải nhớ thêm cờ `-r` mỗi lần chạy, điều này rất dễ bị quên.

**Cách khắc phục:** Thêm phương án dự phòng tự phát hiện vào `.csproj` để `dotnet run` hoạt động mà không cần cờ nào:

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` là thuộc tính MSBuild tích hợp, tự động phân giải RID của máy chủ. Các dự án kiểm thử của chính SDK đã sử dụng cách này. Các cờ `-r` tường minh vẫn được áp dụng khi được cung cấp.

> **Lưu ý:** Workshop `.csproj` bao gồm phương án dự phòng này để `dotnet run` hoạt động ngay mà không cần cấu hình trên mọi nền tảng.

**Mong đợi:** Mẫu `.csproj` trong tài liệu MS Learn nên bao gồm cách tự động phát hiện này để người dùng không cần nhớ `-r` cờ.

---

## 4. Whisper JavaScript — Phiên âm âm thanh trả về kết quả trống/đầu ra nhị phân

**Trạng thái:** Kết quả trống/ở dạng nhị phân trước đây không tái hiện được trên Windows x64 với JavaScript SDK 1.2.4 và `whisper-tiny`đã lưu trong bộ nhớ đệm; một tệp WAV ngắn khác tạo ra văn bản có một số lỗi nhận dạng và báo thời lượng bằng không cho bản ghi dài 23,4 giây. Một lần kiểm tra khác với SDK 2.5.0 trên tệp ngắn `AudioSession` cũng trả về văn bản, nhưng nhận dạng sai tên sản phẩm và không trả về thời lượng. Tệp ban đầu trong báo cáo trước đây vẫn chưa được xác minh.
**Mức độ nghiêm trọng:** Nghiêm trọng
**Thành phần:** cách triển khai Whisper bằng JavaScript (`foundry-local-whisper.mjs`) / `AudioSession`
**Tái hiện sự cố trước đây:** Với JavaScript SDK v0.9.x, `node foundry-local-whisper.mjs` trả về kết quả trống hoặc đầu ra nhị phân thay vì bản phiên âm văn bản.

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

Ban đầu chỉ tệp âm thanh thứ 5 trả về kết quả trống; kể từ v0.9.x, cả 5 tệp đều trả về một byte duy nhất (`\ufffd`) thay vì văn bản phiên âm. Trong lần kiểm tra x64 sau đó, `zava-customer-inquiry.wav` tạo ra bản phiên âm không rỗng và không có ký tự thay thế, dù nhận dạng sai tên sản phẩm. Tệp `zava-product-description.wav` trong báo cáo trước đây không có trong bộ dữ liệu kiểm thử hiện tại.

**Mong đợi:** `AudioSession` cần trả về bản phiên âm văn bản có thể sử dụng. Hãy đối chiếu tên và các chi tiết khác với bản ghi; độ chính xác có thể khác nhau giữa các mô hình và bản nhạc.

---

## 5. C trước đây# Target Framework của SDK 0.9.0

**Trạng thái:** Ghi nhận về SDK 0.9.0 trước đây; báo cáo upstream liên quan [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) đã đóng
**Mức độ nghiêm trọng:** Thiếu sót trong tài liệu
**Thành phần:** `Microsoft.AI.Foundry.Local` gói NuGet v0.9.0
**Lệnh cài đặt:** `dotnet add package Microsoft.AI.Foundry.Local`

Gói NuGet chỉ cung cấp một target framework duy nhất:

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

Không có `net9.0` hoặc `net10.0` TFM nào được bao gồm. Ngược lại, gói đi kèm `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) cung cấp `net8.0`, `net9.0`, `net10.0`, `net472`, và `netstandard2.0`.

### Kiểm thử khả năng tương thích

| Target Framework | Xây dựng | Chạy | Ghi chú |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | Được hỗ trợ chính thức |
| net9.0 | ✅ | ✅ | Xây dựng được nhờ khả năng tương thích tiến — được dùng trong các mẫu của workshop |
| net10.0 | ✅ | ✅ | Xây dựng và chạy được nhờ khả năng tương thích tiến với runtime .NET 10.0.3 |

Assembly net8.0 được tải trên các runtime mới hơn nhờ cơ chế tương thích tiến của .NET, vì vậy quá trình xây dựng thành công. Tuy nhiên, điều này không được ghi lại trong tài liệu và chưa được nhóm SDK kiểm thử.

Gói SDK 2.5.0 đã cài đặt có chứa `net8.0`, `net9.0` và `netstandard2.0` assembly. Workshop nhắm đến .NET 10; cả ba dự án đều được xây dựng trên Windows x64, nhưng hành vi runtime hiện tại trên thiết bị ARM64 trước đây chưa được kiểm định lại. Bảng chỉ ghi lại các lần kiểm thử trước đó.

---

## Chi tiết môi trường

| Thành phần | Phiên bản |
|-----------|---------|
| Hệ điều hành | Windows 11 ARM64 |
| Phần cứng | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->