![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 8: Phát triển dựa trên đánh giá với Foundry Local

> **Mục tiêu:** Xây dựng một khuôn khổ đánh giá để kiểm thử và chấm điểm có hệ thống các tác nhân AI của bạn, sử dụng cùng một mô hình cục bộ vừa làm tác nhân được kiểm thử vừa làm giám khảo, nhờ đó bạn có thể tự tin lặp lại và cải tiến prompt trước khi triển khai.

## Vì sao phát triển dựa trên đánh giá?

Khi xây dựng tác nhân AI, “trông có vẻ ổn” là chưa đủ. **Phát triển dựa trên đánh giá** coi đầu ra của tác nhân như mã: bạn viết kiểm thử trước, đo lường chất lượng và chỉ triển khai khi điểm số đạt ngưỡng.

Trong Zava Creative Writer (Phần 7), **tác nhân Editor** đã đóng vai trò như một bộ đánh giá gọn nhẹ; nó quyết định ACCEPT hoặc REVISE. Phòng thực hành này chính thức hóa mô hình đó thành một khuôn khổ đánh giá có thể lặp lại, áp dụng cho bất kỳ tác nhân hoặc quy trình nào.

| Vấn đề | Giải pháp |
|---------|----------|
| Thay đổi prompt âm thầm làm giảm chất lượng | **Tập dữ liệu chuẩn** phát hiện hồi quy |
| Thiên kiến “chạy được với một ví dụ” | **Nhiều trường hợp kiểm thử** phơi bày các tình huống biên |
| Đánh giá chất lượng chủ quan | **Chấm điểm dựa trên quy tắc + LLM làm giám khảo** cung cấp con số |
| Không có cách so sánh các biến thể prompt | **Các lượt đánh giá song song** kèm điểm tổng hợp |

---

## Các khái niệm chính

### 1. Tập dữ liệu chuẩn

Một **tập dữ liệu chuẩn** là một tập hợp các trường hợp kiểm thử được tuyển chọn, với đầu ra mong đợi đã biết. Mỗi trường hợp kiểm thử gồm:

- **Đầu vào**: Prompt hoặc câu hỏi gửi cho tác nhân
- **Đầu ra mong đợi**: Những gì một câu trả lời chính xác hoặc chất lượng cao cần có (từ khóa, cấu trúc, thông tin thực tế)
- **Danh mục**: Nhóm để lập báo cáo (ví dụ: “độ chính xác thực tế”, “giọng điệu”, “mức độ đầy đủ”)

### 2. Kiểm tra dựa trên quy tắc

Các kiểm tra nhanh, xác định, không cần LLM:

| Kiểm tra | Nội dung kiểm tra |
|-------|--------------|
| **Giới hạn độ dài** | Câu trả lời không quá ngắn (qua loa) hoặc quá dài (dài dòng) |
| **Từ khóa bắt buộc** | Câu trả lời có nhắc đến các thuật ngữ hoặc thực thể mong đợi |
| **Xác thực định dạng** | JSON có thể phân tích cú pháp, có các tiêu đề Markdown |
| **Nội dung bị cấm** | Không có tên thương hiệu bịa đặt, không nhắc đến đối thủ cạnh tranh |

### 3. LLM làm giám khảo

Sử dụng **cùng một mô hình cục bộ** để chấm điểm đầu ra của chính nó (hoặc đầu ra từ một biến thể prompt khác). Giám khảo nhận:

- Câu hỏi ban đầu
- Câu trả lời của tác nhân
- Tiêu chí chấm điểm

Và trả về một điểm số có cấu trúc. Cách này mô phỏng mô hình Editor từ Phần 7 nhưng được áp dụng có hệ thống trên cả bộ kiểm thử.

### 4. Vòng lặp cải tiến dựa trên đánh giá

![Vòng lặp cải tiến dựa trên đánh giá](../../../images/eval-loop-flowchart.svg)

---

## Điều kiện tiên quyết

| Yêu cầu | Chi tiết |
|-------------|---------|
| **Foundry Local SDK** | Các ví dụ sử dụng SDK trực tiếp; cài đặt Foundry Local CLI là tùy chọn. Chúng sẽ tải xuống `phi-3.5-mini` nếu chưa có trong bộ nhớ đệm, vì vậy hãy cho phép truy cập Internet và đảm bảo có đủ dung lượng đĩa trong lần chạy đầu tiên. |
| **Nền tảng được hỗ trợ** | Windows 11, phiên bản 24H2 (bản dựng 26100) trở lên; SDK cũng hỗ trợ macOS và Linux trên các kiến trúc được hỗ trợ. Xem [tài liệu tham khảo Foundry Local SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) để biết chi tiết về nền tảng. |
| **Môi trường thực thi ngôn ngữ** | Sử dụng môi trường thực thi cho lộ trình bạn chọn: **Python 3.11–3.14**, **Node.js 22 trở lên**, hoặc **.SDK .NET 10**. |
| **Đã hoàn thành** | [Phần 5: Tác nhân đơn](part5-single-agents.md) và [Phần 6: Quy trình đa tác nhân](part6-multi-agent-workflows.md) |

---

## Bài tập thực hành

### Bài tập 1 - Chạy khuôn khổ đánh giá

Buổi thực hành có một ví dụ đánh giá hoàn chỉnh, kiểm thử tác nhân Foundry Local dựa trên tập dữ liệu chuẩn gồm các câu hỏi về Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Thiết lập:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Chạy:**
```bash
python foundry-local-eval.py
```

**Quy trình thực hiện:**
1. Kết nối với Foundry Local và tải mô hình
2. Định nghĩa tập dữ liệu chuẩn gồm 5 trường hợp kiểm thử (câu hỏi về sản phẩm Zava)
3. Chạy hai biến thể prompt với từng trường hợp kiểm thử
4. Chấm điểm từng câu trả lời bằng **các kiểm tra dựa trên quy tắc** (độ dài, từ khóa, định dạng)
5. Chấm điểm từng câu trả lời bằng **LLM làm giám khảo** (cùng mô hình đó chấm chất lượng theo thang điểm 1–5)
6. In bảng điểm so sánh hai biến thể prompt

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Thiết lập:**
```bash
cd javascript
npm install
```

**Chạy:**
```bash
node foundry-local-eval.mjs
```

**Cùng quy trình đánh giá:** tập dữ liệu chuẩn, chạy hai prompt, chấm điểm dựa trên quy tắc + LLM, bảng điểm.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Thiết lập:**
```bash
cd csharp
dotnet restore
```

**Chạy:**
```bash
dotnet run eval
```

**Cùng quy trình đánh giá:** tập dữ liệu chuẩn, chạy hai prompt, chấm điểm dựa trên quy tắc + LLM, bảng điểm.

</details>

---

### Bài tập 2 - Tìm hiểu tập dữ liệu chuẩn

Xem xét các trường hợp kiểm thử được định nghĩa trong ví dụ đánh giá. Mỗi trường hợp kiểm thử có:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Câu hỏi cần cân nhắc:**
1. Tại sao các giá trị mong đợi lại là **từ khóa** thay vì câu hoàn chỉnh?
2. Bạn cần bao nhiêu trường hợp kiểm thử để có một đánh giá đáng tin cậy?
3. Bạn sẽ thêm những danh mục nào cho ứng dụng của mình?

---

### Bài tập 3 - Tìm hiểu cách chấm điểm dựa trên quy tắc và LLM làm giám khảo

Khuôn khổ đánh giá sử dụng **hai lớp chấm điểm**:

#### Kiểm tra dựa trên quy tắc (nhanh, xác định)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM làm giám khảo (tinh tế, định tính)

Cùng một mô hình cục bộ đóng vai trò giám khảo theo một bộ tiêu chí có cấu trúc:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Câu hỏi cần cân nhắc:**
1. Khi nào bạn tin tưởng các kiểm tra dựa trên quy tắc hơn LLM làm giám khảo?
2. Một mô hình có thể đánh giá đáng tin cậy đầu ra của chính nó không? Những hạn chế là gì?
3. Cách này so sánh thế nào với mô hình tác nhân Editor từ Phần 7?

---

### Bài tập 4 - So sánh các biến thể prompt

Ví dụ chạy **hai biến thể prompt** trên cùng các trường hợp kiểm thử:

| Biến thể | Phong cách prompt hệ thống |
|---------|-------------------|
| **Cơ sở** | Chung chung: “Bạn là một trợ lý hữu ích” |
| **Chuyên biệt** | Chi tiết: “Bạn là chuyên gia Zava DIY, đưa ra đề xuất sản phẩm cụ thể và hướng dẫn từng bước” |

Sau khi chạy, bạn sẽ thấy bảng điểm tương tự như sau:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

Các con số này chỉ mang tính minh họa, không phải kết quả được kỳ vọng. Nếu giám khảo trả về một số JSON từ 1 đến 5 thay vì đối tượng được yêu cầu, các ví dụ sẽ ghi nhận điểm mà không có phần giải thích. Chúng cũng đánh dấu phản hồi không phải JSON nếu có một điểm số kèm nhãn hoặc điểm số ở dòng đầu tiên. Các phản hồi không hợp lệ khác sẽ khiến quá trình đánh giá dừng lại thay vì tự tạo ra điểm số. Một lượt chạy hoàn tất không đảm bảo lượt chạy sau cũng sẽ hoàn tất hoặc cho ra cùng điểm số. Điểm số không chứng minh tính chính xác thực tế, vì vậy hãy kiểm tra các câu trả lời và so sánh chúng với những tài liệu tham khảo đáng tin cậy.

**Bài tập:**
1. Chạy đánh giá và ghi lại điểm số của từng biến thể
2. Điều chỉnh prompt chuyên biệt để cụ thể hơn nữa. Điểm số có cải thiện không?
3. Thêm biến thể prompt thứ ba và so sánh cả ba.
4. Thử thay đổi bí danh mô hình (ví dụ: `phi-4-mini` so với `phi-3.5-mini`) và so sánh kết quả.

---

### Bài tập 5 - Áp dụng đánh giá cho tác nhân của riêng bạn

Dùng khuôn khổ đánh giá làm mẫu cho các tác nhân của riêng bạn:

1. **Xác định tập dữ liệu chuẩn**: viết 5 đến 10 trường hợp kiểm thử cùng các từ khóa mong đợi.
2. **Viết prompt hệ thống**: các chỉ dẫn cho tác nhân mà bạn muốn kiểm thử.
3. **Chạy đánh giá**: lấy điểm cơ sở.
4. **Lặp lại và cải tiến**: điều chỉnh prompt, chạy lại và so sánh.
5. **Đặt ngưỡng**: ví dụ: “không phát hành nếu điểm tổng hợp dưới 0,75”.

---

### Bài tập 6 - Liên hệ với mô hình Zava Editor

Xem lại tác nhân Editor của Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

Đây là **cùng một khái niệm** với LLM làm giám khảo trong Phần 8, nhưng được tích hợp vào quy trình sản xuất thay vì bộ kiểm thử ngoại tuyến. Cả hai mô hình đều:

- Sử dụng đầu ra JSON có cấu trúc từ mô hình.
- Áp dụng các tiêu chí chất lượng được định nghĩa trong prompt hệ thống.
- Đưa ra quyết định/đạt hoặc không đạt.

**Điểm khác biệt:** Editor chạy trong môi trường sản xuất (trên mọi yêu cầu). Khuôn khổ đánh giá chạy trong quá trình phát triển (trước khi phát hành).

---

## Điểm chính cần nhớ

| Khái niệm | Điểm cần nhớ |
|---------|----------|
| **Tập dữ liệu chuẩn** | Tuyển chọn các trường hợp kiểm thử từ sớm; chúng là các bài kiểm thử hồi quy cho AI |
| **Kiểm tra dựa trên quy tắc** | Nhanh, xác định và phát hiện các lỗi hiển nhiên (độ dài, từ khóa, định dạng) |
| **LLM làm giám khảo** | Chấm điểm chất lượng tinh tế bằng cùng một mô hình cục bộ |
| **So sánh prompt** | Chạy nhiều biến thể trên cùng một bộ kiểm thử để chọn ra biến thể tốt nhất |
| **Ưu thế chạy trên thiết bị** | Mọi lượt đánh giá đều chạy cục bộ: không tốn phí API, không giới hạn tốc độ, không có dữ liệu rời khỏi máy của bạn |
| **Đánh giá trước khi phát hành** | Đặt ngưỡng chất lượng và dùng điểm đánh giá làm điều kiện kiểm soát các bản phát hành |

---

## Các bước tiếp theo

- **Mở rộng quy mô**: Thêm nhiều trường hợp kiểm thử và danh mục hơn vào tập dữ liệu chuẩn.
- **Tự động hóa**: Tích hợp đánh giá vào quy trình CI//CD.
- **Giám khảo nâng cao**: Dùng mô hình lớn hơn làm giám khảo khi kiểm thử đầu ra của mô hình nhỏ hơn.
- **Theo dõi theo thời gian**: Lưu kết quả đánh giá để so sánh giữa các phiên bản prompt và mô hình.

---

## Bài thực hành tiếp theo

Tiếp tục đến [Phần 9: Chuyển giọng nói thành văn bản với Whisper](part9-whisper-voice-transcription.md) để tìm hiểu về chuyển giọng nói thành văn bản trên thiết bị bằng Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->