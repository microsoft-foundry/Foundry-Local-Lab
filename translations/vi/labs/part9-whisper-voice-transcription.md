![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 9: Phiên âm giọng nói bằng Whisper và Foundry Local

> **Mục tiêu:** Sử dụng mô hình Whisper cục bộ để chuyển bản ghi âm thành văn bản, sau đó so sánh bản phiên âm với nội dung đã nói.

## Tổng quan

Trong các bài thực hành trước, bạn đã gửi văn bản đến mô hình trò chuyện. Ở đây, thay vào đó, bạn sẽ dùng mô hình chuyển giọng nói thành văn bản: mô hình nhận bản ghi âm và trả về những từ mà nó nhận dạng được.

Các ví dụ Python, JavaScript và C# tải `whisper-medium` thông qua Foundry Local và phiên âm các tệp trên thiết bị của bạn. Lần chạy đầu tiên có thể cần kết nối Internet để tải các phần phụ thuộc của SDK và mô hình.

---

## Mục tiêu học tập

Sau khi hoàn thành bài thực hành này, bạn có thể:

- Giải thích sự khác nhau giữa tạo nội dung bằng mô hình trò chuyện và chuyển giọng nói thành văn bản.
- Chuẩn bị mô hình âm thanh và chạy ví dụ phiên âm bằng ngôn ngữ bạn chọn.
- So sánh bản phiên âm với nội dung gốc và xác định lỗi nhận dạng.
- Mô tả các phương pháp xử lý âm thanh dài khác nhau được dùng trong các ví dụ.

---

## Điều kiện tiên quyết

Hoàn thành [Phần 2: Tìm hiểu sâu về Foundry Local SDK](part2-foundry-local-sdk.md) và [Phần 3: SDK và API](part3-sdk-and-apis.md). Chọn một lộ trình ngôn ngữ và đảm bảo thiết bị có đủ dung lượng đĩa cho mô hình.

| Lộ trình | Môi trường chạy | Ví dụ |
|-------|---------|--------|
| Python | Python 3.11–3.14 theo yêu cầu của buổi thực hành | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 trở lên | `javascript/foundry-local-whisper.mjs` |
| C# | SDK .NET 10 | `csharp/WhisperTranscription.cs` |

> **Lưu ý:** Mô hình hiện có, kích thước tải xuống và phần cứng tương thích có thể khác nhau. Các ví dụ yêu cầu `whisper-medium` bí danh này; SDK sẽ chọn biến thể hiện có phù hợp. Ví dụ C# cũng tự tìm và, nếu cần, đăng ký các nhà cung cấp thực thi.

---

## Cách thức phiên âm hoạt động

Hãy hình dung mô hình như một người nghe đang ghi chép. Bản ghi âm được đưa vào mô hình giọng nói, mô hình tạo ra bản phiên âm dạng văn bản. Không giống các ví dụ trò chuyện, tác vụ này không bắt đầu bằng một tin nhắn người dùng gửi cho mô hình hội thoại.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Các ví dụ tạo một mục âm thanh từ đường dẫn tệp và gửi mục đó đến một `AudioSession`. Cả ba đều yêu cầu phiên âm tiếng Anh. Ví dụ C# xử lý nội bộ các đoạn giọng nói được truyền trực tuyến, sau đó in bản phiên âm hoàn chỉnh cho từng tệp hoặc đoạn.

| Bước | Ví dụ Python | Ví dụ JavaScript | Ví dụ C# mẫu |
|------|---------------|-------------------|-----------|
| Chọn mô hình | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Chuẩn bị mô hình | `model.download()` và `model.load()` | `model.download()` và `model.load()` | `model.DownloadAsync()` và `model.LoadAsync()` |
| Phiên âm | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Đọc văn bản | `transcription_text(response)` trích xuất văn bản từ các mục phản hồi | Tìm `speechResult` mục đó và đọc `result.text` | Ví dụ nối các `SpeechSegmentItem.Text` giá trị |

> **Lưu ý:** [Hướng dẫn âm thanh của Microsoft Learn](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) minh họa các phiên âm thanh gốc và mục âm thanh. Ví dụ Python cũng xử lý văn bản bên trong `MessageItem` các phản hồi.

---

## Bài tập 1 - Chuẩn bị âm thanh

Bạn có thể dùng một tệp ghi âm WAV ngắn của riêng mình hoặc tạo sáu bản ghi âm Zava của buổi thực hành. Trình tạo sử dụng `pyttsx3` và một giọng tổng hợp giọng nói đã cài đặt trên hệ thống; thiết lập Windows được tài liệu hướng dẫn sử dụng SAPI5. Đặc điểm giọng nói và âm thanh được tạo phụ thuộc vào máy.

Từ thư mục gốc của kho mã, tạo môi trường Python và tạo các tệp. Nếu đã có tệp WAV phù hợp, bạn có thể bỏ qua bước này.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Khắc phục sự cố:** Cần có công cụ và giọng nói tổng hợp hệ thống hoạt động. Nếu quá trình tạo thất bại, hãy dùng tệp PCM WAV ngắn của riêng bạn. Trình tạo sẽ bỏ qua các tệp mẫu hiện có và không rỗng.

Các tệp được ghi vào `samples/audio/`:

| Tệp | Tình huống |
|------|----------|
| `zava-customer-inquiry.wav` | Câu hỏi về máy khoan không dây |
| `zava-product-review.wav` | Đánh giá sơn nội thất |
| `zava-support-call.wav` | Yêu cầu hỗ trợ về tủ đựng dụng cụ |
| `zava-project-planning.wav` | Lập kế hoạch cho dự án làm sàn gỗ ngoài trời |
| `zava-workshop-setup.wav` | Mô tả xưởng làm việc |
| `zava-full-project-walkthrough.wav` | Hướng dẫn cải tạo dài hơn |

Nội dung dự kiến có trong `samples/audio/generate_samples.py`. Hãy để sẵn tệp này để kiểm tra những gì mô hình nghe được.

### Tìm hiểu tệp WAV của bạn

Tệp WAV là một định dạng chứa âm thanh. **PCM** là một cách lưu âm thanh không nén bên trong tệp. Tần số **lấy mẫu** là số phép đo âm thanh mỗi giây: 16 kHz nghĩa là 16.000 phép đo mỗi giây. **Mono** nghĩa là có một kênh âm thanh.

Để bắt đầu, hãy thử bản ghi âm ngắn, lời nói rõ ràng, 16 kHz, mono, PCM WAV 16-bit. Đây là đầu vào thực tế để thử nghiệm, không phải bảo đảm về tính tương thích hay độ chính xác. Các ví dụ không chủ động chuyển đổi tần số lấy mẫu đầu vào. Python đọc tệp PCM WAV bằng mô-đun chuẩn `wave` của Python. JavaScript và C# đọc các khối RIFF của WAV để tìm định dạng và dữ liệu âm thanh, kể cả khi có các khối bổ sung.

Bạn có thể kiểm tra thuộc tính của tệp PCM WAV bằng mô-đun chuẩn `wave` của Python. Từ thư mục gốc của kho mã, thay đường dẫn ví dụ bằng đường dẫn đến tệp của bạn nếu cần:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Lệnh tương tự cũng chạy được trong PowerShell; hãy giữ dấu gạch chéo xuôi bên trong chuỗi Python. Mẫu 16-bit có độ rộng hai byte. Phép kiểm tra này báo cáo các thuộc tính cơ bản; nó không bảo đảm mô hình sẽ chấp nhận hoặc phiên âm chính xác âm thanh. Nếu `wave` không thể mở bản ghi âm của bạn, hãy xuất thành tệp PCM WAV tương thích rồi thử lại.

---

## Bài tập 2 - Chạy ví dụ

Mỗi ví dụ nhận một đường dẫn tệp. Nếu không có đường dẫn, chương trình sẽ tìm tất cả các tệp `zava-*.wav` trong `samples/audio/`. Hãy bắt đầu với bản ghi âm ngắn để kiểm tra kết quả trước khi thử bản dài hơn.

### Python

Cài đặt các yêu cầu trong môi trường Python bạn chọn, sau đó chạy ví dụ từ thư mục gốc của kho mã:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

Trong PowerShell, các đường dẫn tương ứng dùng dấu gạch chéo ngược:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Chương trình tải mô hình nếu mô hình chưa được lưu trong bộ nhớ đệm, nạp mô hình, in văn bản nhận dạng được rồi đóng phiên âm thanh. Với các tệp dài hơn 30 giây, chương trình tạo các đoạn PCM WAV tạm thời và nối các bản phiên âm lại. Chương trình dọn dẹp thư mục tạm khi ngữ cảnh xử lý đoạn kết thúc, đồng thời gỡ tải mô hình và đóng trình quản lý trong một khối `finally` .

### JavaScript

Cài đặt các phần phụ thuộc từ thư mục JavaScript, sau đó chạy ví dụ từ thư mục gốc của kho mã:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

Trong PowerShell, dùng cùng các lệnh nhưng thay bằng `javascript\foundry-local-whisper.mjs` và `samples\audio\zava-customer-inquiry.wav` ở lệnh cuối.

Ví dụ tạo một `AudioSession`, đặt ngôn ngữ yêu cầu thành `"en"`, rồi in văn bản của mục `speechResult` . Ví dụ giải phóng phiên và trình quản lý, đồng thời gỡ tải mô hình trong `finally`; chương trình không khởi chạy dịch vụ web.

### C#

Chạy dự án hiện có từ thư mục gốc của kho mã. `whisper` chọn bài tập này trong bộ định tuyến lệnh của dự án:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Đường dẫn tương ứng trong PowerShell là:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Ví dụ tạo một `AudioSession`gốc, đặt ngôn ngữ thành `"en"` thông qua `RequestOptions`, và bật chế độ truyền trực tuyến. Ví dụ thu thập `SpeechSegmentItem` văn bản trước khi in bản phiên âm. Sau khi xử lý thành công, phiên sẽ được giải phóng và mô hình được gỡ tải.

> **Khắc phục sự cố:** Nếu không tìm thấy mô hình trong danh mục hoặc không thể tải mô hình, hãy kiểm tra thiết bị, môi trường chạy, dung lượng đĩa và cài đặt Foundry Local. Lần tải mô hình đầu tiên có thể mất vài phút.

---

## Bài tập 3 - Theo dõi mã

Bây giờ hãy theo dõi quá trình từ lúc chọn mô hình đến khi có bản phiên âm. Các đoạn mã bên dưới được trích từ những ví dụ hiện có, không phải chương trình độc lập; hãy chạy các tệp ở Bài tập 2 để bao gồm cả bước thiết lập và dọn dẹp.

### Bắt đầu bằng một mô hình

Trong Python, bí danh là tên thân thiện dùng để tìm mô hình trong danh mục:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Ví dụ hoàn chỉnh kiểm tra xem có thiếu mô hình hay không, tải mô hình nếu cần rồi nạp mô hình. Bước chuẩn bị này giúp phiên âm thanh có thể sử dụng mô hình.

### Thêm một yêu cầu

Ví dụ Python biểu diễn bản ghi âm hoặc đoạn âm thanh bằng một mục âm thanh. Đoạn trích này dùng một `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` được chọn để chỉ định tệp cần phiên âm. Ví dụ đầy đủ tạo và đóng yêu cầu bằng trình quản lý ngữ cảnh, như minh họa tiếp theo.

### Xử lý yêu cầu

Phiên sở hữu thao tác phiên âm. Trình quản lý ngữ cảnh `audio_chunks()` cung cấp đường dẫn gốc cho tệp ngắn hoặc các đường dẫn đến đoạn tạm thời cho tệp dài hơn; trình quản lý ngữ cảnh của yêu cầu và phản hồi giải phóng tài nguyên sau khi sử dụng:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Các tùy chọn phiên yêu cầu phiên âm tiếng Anh. Hàm trợ giúp đọc các khung WAV bằng `wave` và dọn dẹp thư mục tạm khi ngữ cảnh kết thúc, kể cả khi có ngoại lệ. Hàm trợ giúp `transcription_text()` của ví dụ nối văn bản từ `SpeechResultItem` và `TextItem` các phản hồi, cũng như các `TextItem` phần bên trong một `MessageItem`. Hàm sẽ báo lỗi nếu không có mục văn bản phiên âm nào được trả về.

### So sánh phiên JavaScript

Ví dụ JavaScript cũng dùng một phiên âm thanh gốc. Đoạn trích này giả định rằng `AudioSession`, `Request`và `Item` đã được nhập, đồng thời mô hình đã được nạp:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

Mục `audioPath` trỏ đến tệp WAV ngắn gốc hoặc một trong các đoạn tạm thời của bản ghi dài hơn. Ví dụ đầy đủ tạo một phiên và dùng lại phiên đó cho từng tệp hoặc đoạn.

### So sánh phiên C# phiên

Ví dụ C# cũng dùng một phiên gốc, nhưng yêu cầu kết quả truyền trực tuyến. Hàm trợ giúp thu thập từng đoạn thành một bản phiên âm thay vì in từng đoạn ngay khi nhận được. Đoạn trích này giả định phiên đã được tạo và chế độ truyền trực tuyến đã bật:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Hàm trợ giúp đầy đủ trả về `transcript.ToString()`. Việc giải phóng các mục phản hồi, phản hồi cuối cùng và phiên sẽ thu hồi tài nguyên của chúng.

---

## Bài tập 4 - So sánh bản ghi âm ngắn và dài

Trước tiên, hãy so sánh bản phiên âm ngắn với văn bản trong trình tạo. Đặc biệt chú ý đến tên sản phẩm, con số và thuật ngữ kỹ thuật. Kết quả của mô hình có thể khác nhau, vì vậy bản phiên âm có vẻ hợp lý chưa chắc đã chính xác.

Trong thử nghiệm Windows x64 với JavaScript SDK 2.5.0, bản ghi ngắn tạo ra văn bản nhưng nhận dạng sai tên sản phẩm; không có thời lượng âm thanh nào được trả về. Thời gian đã trôi qua mà ví dụ in ra là thời gian xử lý, không phải thời lượng bản ghi âm.

Tiếp đó, hãy thử một bản ghi âm dài hơn và lưu ý sự khác biệt giữa các cách triển khai:

| Lộ trình | Cách xử lý âm thanh dài trong kho mã |
|-------|---------------------------------------|
| Python | Sử dụng `wave` để đọc các khung PCM WAV, ghi các đoạn tạm thời với tệp dài hơn 30 giây, rồi nối các bản phiên âm. |
| JavaScript | Tìm các khối định dạng và dữ liệu trong PCM WAV, ghi các đoạn tạm thời với tệp dài hơn 30 giây, rồi nối các bản phiên âm. |
| C# | Tìm các khối định dạng và dữ liệu trong PCM WAV, dùng các đoạn tạm thời dài 30 giây rồi nối kết quả. |

> **Quan trọng:** Việc chia đoạn không bảo đảm có bản phiên âm đầy đủ. Trong thử nghiệm Windows x64, các ví dụ Python và JavaScript `whisper-medium` đã xử lý đến cuối bản ghi dài nhưng bỏ sót nhiều đoạn đáng kể ở giữa. So sánh theo từng đoạn 15 giây khôi phục được nhiều nội dung hơn trong bản ghi đó nhưng lại bỏ sót thêm từ ở hai bản ghi khác. Hãy đối chiếu toàn bộ bản phiên âm với nội dung gốc, không chỉ phần đầu và phần cuối. Kết quả có thể khác nhau tùy mô hình và thiết bị.

Các bộ chia đoạn JavaScript và C# hỗ trợ tệp PCM WAV không nén với mẫu 8-, 16-, 24- hoặc 32-bit; chúng từ chối định dạng sai hoặc không được hỗ trợ. Các ví dụ trong kho mã này chưa xác lập việc hỗ trợ âm thanh nén, MP3 hay M4A. Cả ba ví dụ đều dọn dẹp các tệp đoạn tạm thời sau khi xử lý, kể cả khi phiên âm thất bại. Chỉ sử dụng các bản ghi âm mà bạn được phép xử lý.

### Thử các ví dụ xử lý hàng loạt

Khi đã chạy được tệp ngắn, hãy chạy ví dụ bạn chọn **mà không cung cấp đối số tệp** từ thư mục gốc của kho mã. Ví dụ sẽ tìm mọi tệp `zava-*.wav` , bao gồm cả bản hướng dẫn dài hơn nếu có:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

Trong PowerShell, dùng `python python\foundry-local-whisper.py` hoặc `node javascript\foundry-local-whisper.mjs`; lệnh C# cũng tương tự. Các lệnh này có thể mất nhiều thời gian: chỉ chạy lộ trình bạn muốn khám phá.

### So sánh với nội dung bạn đã nghe

1. Chọn một bản ghi âm ngắn và tìm `text` của bản ghi đó trong `samples/audio/generate_samples.py`. Vừa đọc bản gốc vừa nghe bản ghi âm.
2. So sánh bản chép lời với văn bản đó. Ghi lại một tên sản phẩm, con số hoặc thuật ngữ kỹ thuật mà mô hình nhận diện chính xác và một mục mà mô hình nhận diện sai. Nếu không có lỗi, hãy thử một bản ghi khác.
3. Nếu bạn đã cấu hình một bản âm thanh bằng ngôn ngữ khác, hãy chạy **cùng tệp WAV** với bản đó và so sánh những chỗ bị bỏ sót cũng như cách diễn đạt. Sự khác biệt có thể đến từ đường đi của yêu cầu hoặc biến thể mô hình; đây là bài tập quan sát, không phải bài kiểm tra tính tương đương.
4. Tùy chọn, hãy phiên âm `zava-full-project-walkthrough.wav` một cách tường minh. Theo dõi các thông báo về phân đoạn trong bản âm thanh bạn đã chọn, rồi đối chiếu phần đầu, một điểm có vẻ là ranh giới và phần cuối với bản gốc. Dừng lại và tìm hiểu nếu quá trình xử lý thất bại; kết quả thành công không chứng minh rằng toàn bộ nội dung đã được xử lý.

> **Mẹo:** Một phân đoạn là một phần ngắn của bản ghi âm. Cả ba mẫu đều chia âm thanh dài thành các đoạn cố định 30 giây, không theo ranh giới câu, vì vậy từ ngữ hoặc ngữ cảnh gần điểm chia có thể bị mất hoặc thay đổi.

### Các câu hỏi cần cân nhắc

1. Mô hình đã nghe nhầm những từ nào và bạn có thể kiểm tra chúng bằng cách nào?
2. Thông tin nào có thể bị mất khi một câu nằm vắt qua ranh giới giữa các phân đoạn?
3. Vì sao bản chép lời có thể cần được con người xem xét trước khi chia sẻ?

---

## Bài tập 5 - Thử nghiệm và khắc phục sự cố

Hãy thử thay đổi một chút đầu vào và quan sát kết quả. Phòng yên tĩnh, lời nói rõ ràng và bản ghi ngắn sẽ giúp bạn dễ nhận biết quy trình có hoạt động hay không.

1. **Ghi âm một câu ngắn:** Dùng công cụ ghi âm thường dùng để lưu dưới dạng PCM WAV, kiểm tra thuộc tính như ở Bài tập 1 và đưa đường dẫn của tệp cho một mẫu. So sánh bản chép lời với câu bạn đã nói.
2. **Thay đổi chủ đề:** Thử một mẫu Zava khác hoặc bản ghi của riêng bạn mà bạn được phép sử dụng. Kiểm tra xem tên riêng và con số có được nhận diện đáng tin cậy hay không.
3. **Dùng văn bản trong tác vụ trò chuyện:** Sau khi kiểm tra bản chép lời để tìm lỗi, hãy dán một đoạn ngắn vào một mẫu trò chuyện ở Phần 3 và yêu cầu tóm tắt. So sánh bản tóm tắt với bản chép lời; bản tóm tắt có thể phát sinh thêm lỗi.

Nếu kết quả không như mong đợi, hãy dùng dấu hiệu sự cố để xác định bước tiếp theo cần kiểm tra:

| Dấu hiệu | Cần kiểm tra |
|---------|---------------|
| Không tìm thấy tệp hoặc không có mẫu | Chạy từ thư mục gốc của kho lưu trữ, kiểm tra đường dẫn và phần mở rộng, hoặc tạo các tệp WAV mẫu ở Bài tập 1. |
| Tải xuống hoặc tải mô hình thất bại | Kiểm tra kết nối mạng cho lần tải xuống đầu tiên, dung lượng đĩa còn trống, phiên bản runtime và khả năng hỗ trợ thiết bị. Đầu ra C# cũng báo trạng thái thiết lập execution provider. |
| Không thể đọc hoặc chia nhỏ tệp WAV | Kiểm tra định dạng và thời lượng; xuất thành tệp PCM WAV không nén rồi thử lại. |
| Bản chép lời trống hoặc không chính xác | Thử một bản ghi tiếng Anh ngắn, rõ ràng, kiểm tra cài đặt ngôn ngữ và đối chiếu với bản gốc. Python sẽ báo lỗi nếu phản hồi không chứa mục văn bản phiên âm nào. |
| Đầu ra dài có vẻ chưa đầy đủ | So sánh toàn bộ bản chép lời với nguồn. Thử các bản ghi ngắn hơn hoặc tự chia thành các đoạn ngắn hơn, rồi cũng kiểm tra các kết quả đó; các đoạn ngắn hơn không được đảm bảo là đầy đủ. |

---

## Điểm chính cần ghi nhớ

Bạn đã chuyển từ lời nhắc văn bản sang đầu vào âm thanh trong khi vẫn chạy suy luận cục bộ. Danh mục vẫn giúp tìm và tải mô hình, nhưng việc phiên âm sử dụng các API dành riêng cho âm thanh.

Các ví dụ trong kho lưu trữ sử dụng những cách gửi yêu cầu âm thanh và xử lý tệp dài khác nhau. Hãy so sánh kết quả thay vì cho rằng độ chính xác hoặc phạm vi xử lý là tương đương.

| Khái niệm | Điều cần ghi nhớ |
|---------|------------------|
| Chuẩn bị mô hình | Chọn, tải xuống nếu cần và tải mô hình `whisper-medium`. |
| Ngôn ngữ | Cả ba mẫu đều yêu cầu tiếng Anh. Luôn xem lại đầu ra. |
| Xử lý âm thanh | Cả ba đều chia nhỏ các tệp PCM WAV dài; Python sử dụng `wave`, còn JavaScript và C# xác định định dạng RIFF và các phần dữ liệu. |
| Xác minh | Chưa xác định được tính tương đương trong xử lý âm thanh dài và độ chính xác của bản chép lời. |

---

## Tài nguyên

- [Microsoft Learn: Phiên âm tệp âm thanh bằng Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Tích hợp với các SDK suy luận](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [SDK Python của Foundry Local](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Bước tiếp theo

Tiếp tục đến [Phần 10: Sử dụng mô hình tùy chỉnh hoặc mô hình Hugging Face](part10-custom-models.md) để tìm hiểu cách đưa một mô hình khác vào Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->