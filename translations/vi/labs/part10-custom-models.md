![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 10: Sử dụng mô hình tùy chỉnh hoặc mô hình Hugging Face với Foundry Local

> **Mục tiêu:** Tìm hiểu cách biên dịch một mô hình Hugging Face tương thích sang định dạng ONNX, đăng ký mô hình đó với Foundry Local, rồi sử dụng CLI và API tương thích với OpenAI.

## Tổng quan

Foundry Local đi kèm danh mục các mô hình đã biên dịch sẵn, nhưng bạn không bị giới hạn ở danh sách đó. Một số mô hình ngôn ngữ có trên [Hugging Face](https://huggingface.co/) hoặc được lưu cục bộ dưới dạng PyTorch / Safetensors có thể được chuyển đổi thành mô hình ONNX Runtime GenAI tương thích. Khả năng hỗ trợ phụ thuộc vào kiến trúc mô hình, công cụ chuyển đổi và phần cứng đích.

Các bài tập bên dưới tìm hiểu về **ONNX Runtime GenAI Model Builder**. Microsoft cũng có tài liệu về [Olive để biên dịch mô hình](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) và khuyến nghị kiểm tra các công thức dành riêng cho từng mô hình hiện tại. Lệnh chuyển đổi và kiến trúc được hỗ trợ có thể thay đổi giữa các bản phát hành.

Bài thực hành này sử dụng **Qwen/Qwen3-0.6B** từ Hugging Face làm ví dụ. Ví dụ này yêu cầu tải xuống mô hình và chưa được xác minh lại với mọi bản phát hành model builder hiện tại. Nếu quá trình chuyển đổi thất bại, hãy tham khảo [hướng dẫn biên dịch Foundry Local hiện tại](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) và công thức của mô hình trước khi tiếp tục.

---

## Mục tiêu học tập

Sau khi hoàn thành bài thực hành này, bạn sẽ có thể:

- Giải thích lý do biên dịch mô hình tùy chỉnh hữu ích và khi nào bạn cần đến nó
- Cài đặt ONNX Runtime GenAI model builder
- Biên dịch mô hình Hugging Face sang định dạng ONNX đã tối ưu bằng một lệnh duy nhất
- Hiểu các tham số biên dịch chính (execution provider, precision)
- Tạo siêu dữ liệu để SDK có thể tìm thấy bộ nhớ đệm
- Đăng ký mô hình đã biên dịch tương thích với Foundry Local CLI
- Chạy suy luận bằng mô hình tùy chỉnh thông qua CLI, REST API và OpenAI SDK

---

## Điều kiện tiên quyết

| Yêu cầu | Chi tiết |
|-------------|---------|
| **Foundry Local CLI** | Đã cài đặt và có trên `PATH` ([Phần 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Phạm vi phiên bản Python được hội thảo hỗ trợ; model builder cũng có yêu cầu phiên bản riêng |
| **pip** | Trình quản lý gói Python |
| **Dung lượng đĩa** | Còn trống ít nhất 5 GB cho các tệp mô hình nguồn và đã biên dịch |
| **Tài khoản Hugging Face** | Một số mô hình yêu cầu bạn chấp nhận giấy phép trước khi tải xuống. Qwen3-0.6B sử dụng giấy phép Apache 2.0 và được cung cấp miễn phí. |

---

## Thiết lập môi trường

Việc biên dịch mô hình cần một số gói Python có dung lượng lớn (PyTorch, ONNX Runtime GenAI, Transformers). Hãy tạo một môi trường ảo riêng để các gói này không ảnh hưởng đến Python hệ thống hoặc những dự án khác của bạn.

```bash
# From the repository root
python -m venv .venv
```

Kích hoạt môi trường:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Nâng cấp pip để tránh sự cố khi phân giải phụ thuộc:

```bash
python -m pip install --upgrade pip
```

> **Mẹo:** Nếu bạn đã có `.venv` từ các bài thực hành trước, bạn có thể dùng lại. Chỉ cần đảm bảo môi trường đã được kích hoạt trước khi tiếp tục.

---

## Khái niệm: Quy trình biên dịch

Foundry Local yêu cầu mô hình ở định dạng ONNX kèm cấu hình ONNX Runtime GenAI. Hầu hết mô hình nguồn mở trên Hugging Face được phân phối dưới dạng trọng số PyTorch hoặc Safetensors, vì vậy cần có bước chuyển đổi.

![Quy trình biên dịch mô hình tùy chỉnh](../../../images/custom-model-pipeline.svg)

### Model Builder làm gì?

1. **Tải xuống** mô hình nguồn từ Hugging Face (hoặc đọc mô hình từ đường dẫn cục bộ).
2. **Chuyển đổi** trọng số PyTorch / hoặc Safetensors sang định dạng ONNX.
3. **Lượng tử hóa** mô hình xuống độ chính xác thấp hơn (ví dụ int4) để giảm mức sử dụng bộ nhớ và cải thiện thông lượng.
4. **Tạo ra** cấu hình ONNX Runtime GenAI (`genai_config.json`), mẫu trò chuyện (`chat_template.jinja`)và tất cả tệp tokenizer để Foundry Local có thể tải và cung cấp mô hình.

### ONNX Runtime GenAI Model Builder và Microsoft Olive

Bạn có thể bắt gặp các tài liệu đề cập đến **Microsoft Olive** như một công cụ thay thế để tối ưu hóa mô hình. Cả hai công cụ đều có thể tạo mô hình ONNX, nhưng phục vụ các mục đích khác nhau và có những đánh đổi riêng:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Gói** | `onnxruntime-genai` | `olive-ai` |
| **Mục đích chính** | Chuyển đổi và lượng tử hóa mô hình AI tạo sinh để suy luận bằng ONNX Runtime GenAI | Khung tối ưu hóa mô hình đầu cuối hỗ trợ nhiều nền tảng phụ trợ và phần cứng đích |
| **Dễ sử dụng** | Một lệnh — chuyển đổi và lượng tử hóa trong một bước | Dựa trên quy trình — các pipeline nhiều lượt có thể cấu hình bằng YAML/JSON |
| **Định dạng đầu ra** | Định dạng ONNX Runtime GenAI | ONNX tổng quát, ONNX Runtime GenAI hoặc các định dạng khác tùy theo quy trình |
| **Phần cứng đích** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN và nhiều hơn nữa |
| **Các tùy chọn lượng tử hóa** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, cùng các tối ưu hóa đồ thị và tinh chỉnh theo từng lớp |
| **Phạm vi mô hình** | Mô hình AI tạo sinh (LLM, SLM) | Mọi mô hình có thể chuyển đổi sang ONNX (thị giác, NLP, âm thanh, đa phương thức) |
| **Phù hợp nhất khi** | Cần biên dịch nhanh một mô hình để suy luận cục bộ | Cần pipeline sản xuất với khả năng kiểm soát tối ưu hóa chi tiết |
| **Mức độ phụ thuộc** | Trung bình (PyTorch, Transformers, ONNX Runtime) | Lớn hơn (bổ sung khung Olive và các tiện ích tùy chọn theo từng quy trình) |
| **Tích hợp Foundry Local** | Yêu cầu tài nguyên tương thích và đăng ký | Phụ thuộc vào công thức và định dạng đầu ra đã chọn |

> **Lưu ý:** Đầu ra của Model Builder và khả năng hỗ trợ phần cứng thay đổi tùy theo phiên bản và mô hình. Hướng dẫn [biên dịch Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) hiện tại sử dụng Olive; hãy kiểm tra hướng dẫn này và [tài liệu Olive](https://microsoft.github.io/Olive/) để biết quy trình chuyển đổi cập nhật. Kho công thức được liên kết trong hướng dẫn biên dịch không truy cập được tại thời điểm kiểm tra.

> **Lưu ý:** Quá trình chuyển đổi Qwen3 và đăng ký sau đó trong bài thực hành này chưa được xác minh lại từ đầu đến cuối bằng các công cụ hiện tại. Nếu thất bại, hãy dùng hướng dẫn biên dịch Foundry Local hiện tại cùng công thức được hỗ trợ trong hướng dẫn.

---

## Bài tập thực hành

### Bài tập 1: Cài đặt ONNX Runtime GenAI Model Builder

Cài đặt gói ONNX Runtime GenAI, bao gồm công cụ model builder:

```bash
pip install onnxruntime-genai
```

Xác minh cài đặt bằng cách kiểm tra xem model builder có sẵn hay không:

```bash
python -m onnxruntime_genai.models.builder --help
```

Bạn sẽ thấy đầu ra trợ giúp liệt kê các tham số như `-m` (tên mô hình), `-o` (đường dẫn đầu ra), `-p` (độ chính xác), và `-e` (execution provider).

> **Lưu ý:** Model builder phụ thuộc vào PyTorch, Transformers, ONNX IR và các gói khác. Chỉ cài đặt gói `onnxruntime-genai` có thể không cài đặt các phần phụ thuộc của builder. Nếu lệnh trợ giúp báo thiếu mô-đun, hãy cài đặt các phần phụ thuộc cần thiết từ nguồn gói được phê duyệt rồi thử lại.

Chỉ tải mô hình từ những nguồn bạn tin cậy và kiểm tra giấy phép của chúng. Tùy chọn `hf_remote=true` của builder cho phép chạy mã do mô hình cung cấp; hãy để tùy chọn này tắt trừ khi bạn đã xem xét và tin tưởng mã đó. Xem [tài liệu của builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Bài tập 2: Biên dịch Qwen3-0.6B cho CPU

Chạy lệnh sau để tải mô hình Qwen3-0.6B từ Hugging Face và biên dịch mô hình để suy luận trên CPU với lượng tử hóa int4:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Chức năng của từng tham số

| Tham số | Mục đích | Giá trị sử dụng |
|-----------|---------|------------|
| `-m` | ID mô hình Hugging Face hoặc đường dẫn thư mục cục bộ | `Qwen/Qwen3-0.6B` |
| `-o` | Thư mục nơi lưu mô hình ONNX đã biên dịch | `models/qwen3` |
| `-p` | Độ chính xác lượng tử hóa áp dụng trong quá trình biên dịch | `int4` |
| `-e` | Execution provider của ONNX Runtime (phần cứng đích) | `cpu` |
| `--extra_options hf_token=false` | Bỏ qua xác thực Hugging Face (phù hợp với mô hình công khai) | `hf_token=false` |

Thời gian biên dịch và mức sử dụng bộ nhớ phụ thuộc vào phần cứng, mô hình và phiên bản builder.

Sau khi lệnh hoàn tất, bạn sẽ thấy một thư mục `models/qwen3` chứa các tệp mô hình đã biên dịch. Xác minh đầu ra:

```bash
ls models/qwen3
```

Kiểm tra `genai_config.json`, tài nguyên mô hình ONNX và cấu hình tokenizer. Tên tệp và các tệp hỗ trợ có thể khác nhau tùy theo mô hình và phiên bản builder.

---

### Bài tập 3: Biên dịch cho GPU (Tùy chọn)

Nếu bạn có GPU NVIDIA hỗ trợ CUDA, bạn có thể biên dịch một biến thể được tối ưu hóa cho GPU để suy luận nhanh hơn:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Lưu ý:** Việc biên dịch cho GPU cần `onnxruntime-gpu` và bản cài đặt CUDA hoạt động tốt. Nếu không có những thành phần này, model builder sẽ báo lỗi. Bạn có thể bỏ qua bài tập này và tiếp tục với biến thể CPU.

#### Tham khảo biên dịch theo phần cứng

| Đích | Execution Provider (`-e`) | Độ chính xác đề xuất (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| GPU NVIDIA | `cuda` | `fp16` hoặc `int4` |
| DirectML (GPU Windows) | `dml` | `fp16` hoặc `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Đánh đổi về độ chính xác

| Độ chính xác | Kích thước | Điểm cần lưu ý |
|-----------|------|----------------|
| `fp32` | Lớn hơn | Mốc chuẩn; hãy so sánh trên phần cứng của bạn |
| `fp16` | Nhỏ hơn fp32 | Thường phù hợp với phần cứng GPU được hỗ trợ |
| `int8` | Trọng số nhỏ hơn | Đo chất lượng và tốc độ cho mô hình của bạn |
| `int4` | Trọng số nhỏ hơn | Đo chất lượng và tốc độ cho mô hình của bạn |

Lượng tử hóa có thể ảnh hưởng khác nhau đến chất lượng và hiệu năng tùy theo mô hình và thiết bị. Hãy đo hiệu năng của các lựa chọn được mô hình và execution provider của bạn hỗ trợ.

Với các cấu hình CUDA được hỗ trợ, builder cũng cung cấp `--extra_options use_cuda_bf16=true` cho kiểu đầu vào và đầu ra BF16. Hãy xem [tài liệu tham khảo của builder](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) để biết các giới hạn theo mô hình và phiên bản; BF16 không phải là phương án thay thế phổ quát cho các giá trị `-p` ở trên.

---

### Bài tập 4: Kiểm tra cấu hình mô hình

Thư mục đã biên dịch cần có `genai_config.json` cùng các tệp tokenizer và mẫu trò chuyện của mô hình. Các tệp chính xác và định dạng mẫu phụ thuộc vào mô hình và công cụ chuyển đổi. Hãy kiểm tra [hướng dẫn biên dịch hiện tại](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) nếu đầu ra khác với dự kiến.

#### Bước 1: Kiểm tra đầu ra đã biên dịch

Liệt kê nội dung của thư mục mô hình đã biên dịch:

```bash
ls models/qwen3
```

Kiểm tra các tài nguyên ONNX được tạo, `genai_config.json`và các tệp tokenizer. Có thể không có tệp mẫu trò chuyện riêng.

#### Bước 2: Tạo siêu dữ liệu để SDK tìm thấy bộ nhớ đệm

Hướng dẫn biên dịch hiện tại sử dụng tệp `inference_model.json` để đặt tên cho mô hình đã biên dịch nhằm giúp SDK tìm thấy bộ nhớ đệm. Tạo một tập lệnh Python có tên `generate_model_metadata.py` **trong thư mục gốc của kho lưu trữ**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Chạy tập lệnh từ thư mục gốc của kho lưu trữ:

```bash
python generate_model_metadata.py
```

Tệp `Name` xác định mô hình đã biên dịch cho ví dụ về bộ nhớ đệm của SDK. Việc đăng ký trong CLI ở Bài tập 6 cũng sử dụng tên riêng biệt này để tránh nhầm lẫn với mô hình `qwen3-0.6b` trong danh mục.

#### Bước 3: Xác minh cấu hình

Mở `models/qwen3/inference_model.json` và xác nhận rằng tệp có trường `Name` . Các tệp tokenizer và mẫu trò chuyện của mô hình nằm riêng với siêu dữ liệu này.

---

### Bài tập 5: Xác minh cấu trúc thư mục mô hình

Model builder đặt tất cả các tệp đã biên dịch trực tiếp vào thư mục đầu ra mà bạn chỉ định. Xác minh rằng cấu trúc cuối cùng trông chính xác:

```bash
ls models/qwen3
```

Thư mục có thể chứa các tệp như sau; tên và tài nguyên hỗ trợ phụ thuộc vào builder và mô hình:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

CLI yêu cầu một thư mục tương thích chứa `genai_config.json` và các tài nguyên mô hình của nó.

---

### Bài tập 6: Đăng ký mô hình bằng CLI

Đăng ký thư mục đã biên dịch bằng một ID mô hình riêng. Việc đăng ký tham chiếu đến các tệp hiện có; không sao chép chúng vào bộ nhớ đệm:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Kiểm tra mô hình đã đăng ký:

```bash
foundry model info qwen3-workshop:1
```

Giữ nguyên thư mục đã biên dịch trong khi đăng ký còn được sử dụng. `foundry cache cd` thay đổi thư mục bộ nhớ đệm; thao tác này không đăng ký mô hình.

---

### Bài tập 7: Chạy mô hình tùy chỉnh bằng CLI

Bắt đầu phiên trò chuyện tương tác với mô hình có ID bạn đã đăng ký:

```bash
foundry run qwen3-workshop:1 --verbose
```

Cờ `--verbose` hiển thị thêm thông tin chẩn đoán, hữu ích khi lần đầu kiểm thử mô hình tùy chỉnh. Nếu mô hình tải thành công, bạn sẽ thấy dấu nhắc tương tác. Hãy thử gửi vài tin nhắn:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Nhập `exit` hoặc nhấn `Ctrl+C` để kết thúc phiên.

> **Khắc phục sự cố:** Nếu mô hình không tải được, hãy kiểm tra những điều sau:
> - Tệp `genai_config.json` được tạo bởi trình tạo mô hình.
> - Thư mục đã biên dịch vẫn nằm ở đường dẫn được truyền cho `foundry model register`.
> - Các tệp mô hình ONNX nằm trong đúng thư mục.
> - Bạn có đủ RAM khả dụng cho mô hình, thời gian chạy và trình cung cấp thực thi đã chọn.
> - Nếu mô hình tạo ra các thẻ `<think>...</think>` , hãy kiểm tra tài liệu dành riêng cho mô hình và mẫu trò chuyện để biết các thiết lập suy luận được hỗ trợ.

---

### Bài tập 8: Truy vấn mô hình tùy chỉnh qua REST API

Nếu bạn đã thoát phiên tương tác ở Bài tập 7, mô hình có thể không còn được tải. Trước tiên, hãy khởi động dịch vụ Foundry Local và tải mô hình:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Kiểm tra dịch vụ đang chạy trên cổng nào:

```bash
foundry server status
```

Sau đó gửi yêu cầu (thay `5273` bằng cổng thực tế của bạn nếu cổng đó khác):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Lưu ý dành cho Windows:** Lệnh `curl` ở trên sử dụng cú pháp bash. Trên Windows, hãy dùng lệnh ghép ngắn PowerShell `Invoke-RestMethod` thay vào đó.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### Bài tập 9: Sử dụng mô hình tùy chỉnh với OpenAI SDK

Bạn có thể kết nối với mô hình tùy chỉnh bằng chính đoạn mã OpenAI SDK mà bạn đã dùng cho các mô hình tích hợp sẵn (xem [Phần 3](part3-sdk-and-apis.md)). Điểm khác biệt duy nhất là tên mô hình.

Trong mỗi ví dụ, hãy thay `5273` bằng cổng được báo cáo bởi `foundry server status` trong Bài tập 8. Hãy để dịch vụ tiếp tục chạy và giữ mô hình đã đăng ký ở trạng thái được tải trong khi bạn gửi yêu cầu.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Điểm chính:** Các mô hình đã đăng ký tương thích sử dụng cùng một API cục bộ. Từng mô hình có thể hỗ trợ các tính năng và tham số yêu cầu khác nhau.

---

### Bài tập 10: Kiểm thử mô hình tùy chỉnh với Foundry Local SDK

Việc đăng ký qua CLI và danh mục mô hình do SDK quản lý là hai cách riêng biệt để tìm mô hình tùy chỉnh. Để khám phá suy luận do SDK quản lý, hãy dùng các ví dụ Python, JavaScript hoặc C# trong [hướng dẫn biên dịch hiện tại](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Đặt thư mục bộ nhớ đệm mô hình của SDK thành thư mục **cha** của thư mục mô hình đã biên dịch, chọn `qwen3-workshop:1` trong số các mô hình được lưu trong bộ nhớ đệm, rồi giải phóng mô hình sau khi sử dụng. Các ví dụ trong hướng dẫn dùng tên và đường dẫn mô hình khác, vì vậy hãy điều chỉnh cả hai cho phù hợp với bài tập này. Khả năng phát hiện mô hình trong bộ nhớ đệm SDK và quy trình chuyển đổi Qwen3 chưa được kiểm chứng lại từ đầu đến cuối cho buổi thực hành này.

---

## Chọn mô hình để biên dịch

Qwen3-0.6B được dùng làm ví dụ tham chiếu trong bài thực hành này vì mô hình nhỏ, biên dịch nhanh và được cung cấp miễn phí theo giấy phép Apache 2.0. Tuy nhiên, bạn có thể biên dịch nhiều mô hình khác. Dưới đây là một số gợi ý:

| Mô hình | ID Hugging Face | Số tham số | Giấy phép | Ghi chú |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Rất nhỏ, biên dịch nhanh, phù hợp để kiểm thử |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Chất lượng tốt hơn, vẫn biên dịch nhanh |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Chất lượng cao, cần nhiều RAM hơn |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Cần chấp nhận giấy phép trên Hugging Face |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Chất lượng cao, tải xuống lớn hơn và biên dịch lâu hơn |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Đã có trong danh mục Foundry Local (hữu ích để so sánh) |

> **Nhắc nhở về giấy phép:** Luôn kiểm tra giấy phép của mô hình trên Hugging Face trước khi sử dụng. Một số mô hình (chẳng hạn như Llama) yêu cầu bạn chấp nhận thỏa thuận cấp phép và xác thực với `huggingface-cli login` trước khi tải xuống.

---

## Khái niệm: Khi nào nên dùng mô hình tùy chỉnh

| Tình huống | Vì sao nên tự biên dịch? |
|----------|----------------------|
| **Mô hình bạn cần không có trong danh mục** | Danh mục Foundry Local được tuyển chọn. Nếu mô hình bạn muốn không có trong danh sách, hãy tự biên dịch mô hình đó. |
| **Mô hình được tinh chỉnh** | Nếu bạn đã tinh chỉnh mô hình bằng dữ liệu chuyên ngành, bạn cần tự biên dịch trọng số của mô hình. |
| **Yêu cầu lượng tử hóa cụ thể** | Bạn có thể cần độ chính xác hoặc chiến lược lượng tử hóa khác với mặc định của danh mục. |
| **Bản phát hành mô hình mới hơn** | Khi một mô hình mới được phát hành trên Hugging Face, mô hình đó có thể chưa có trong danh mục Foundry Local. Tự biên dịch mô hình sẽ giúp bạn sử dụng ngay. |
| **Nghiên cứu và thử nghiệm** | Thử các kiến trúc, kích thước hoặc cấu hình mô hình khác nhau trên máy cục bộ trước khi quyết định lựa chọn đưa vào môi trường sản xuất. |

---

## Tóm tắt

Trong bài thực hành này, bạn đã học cách:

| Bước | Việc đã thực hiện |
|------|-------------|
| 1 | Cài đặt trình tạo mô hình ONNX Runtime GenAI |
| 2 | Biên dịch `Qwen/Qwen3-0.6B` từ Hugging Face thành mô hình ONNX được tối ưu hóa |
| 3 | Tạo siêu dữ liệu mô hình để phát hiện mô hình trong bộ nhớ đệm SDK |
| 4 | Đăng ký mô hình đã biên dịch bằng CLI |
| 5 | Trò chuyện tương tác với mô hình tùy chỉnh qua CLI |
| 6 | Truy vấn mô hình qua REST API tương thích với OpenAI |
| 7 | Kết nối từ Python, JavaScript và C# bằng OpenAI SDK |
| 8 | Khám phá các ví dụ SDK hiện tại dành cho mô hình tùy chỉnh |

Các mô hình tương thích cần có kiến trúc được hỗ trợ, tài nguyên ONNX Runtime GenAI và cấu hình phù hợp. API tương thích với OpenAI cho phép ứng dụng khách sử dụng mô hình đã đăng ký thông qua dịch vụ cục bộ.

---

## Điểm cần nhớ

| Khái niệm | Chi tiết |
|---------|--------|
| Trình tạo mô hình ONNX Runtime GenAI | Chuyển đổi mô hình Hugging Face sang định dạng ONNX kèm lượng tử hóa bằng một lệnh |
| Định dạng ONNX | Foundry Local yêu cầu mô hình ONNX có cấu hình ONNX Runtime GenAI |
| Mẫu trò chuyện | Tokenizer và mẫu của mô hình mô tả cách định dạng lời nhắc |
| Mục tiêu phần cứng | Biên dịch cho CPU, GPU NVIDIA (CUDA), DirectML (GPU Windows)hoặc WebGPU tùy theo phần cứng của bạn |
| Lượng tử hóa | Độ chính xác thấp hơn (int4) giúp giảm kích thước và tăng tốc độ nhưng phải đánh đổi một phần độ chính xác; fp16 duy trì chất lượng cao trên GPU |
| Khả năng tương thích API | Mô hình tùy chỉnh sử dụng cùng API tương thích với OpenAI như các mô hình tích hợp sẵn |
| Foundry Local SDK | Cấu hình bộ nhớ đệm hoặc danh mục cục bộ của SDK để phát hiện mô hình tùy chỉnh |

---

## Đọc thêm

| Tài nguyên | Liên kết |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Hướng dẫn mô hình tùy chỉnh Foundry Local | [Biên dịch mô hình cho Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Họ mô hình Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Tài liệu Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Các bước tiếp theo

Tiếp tục đến [Phần 11: Gọi công cụ với mô hình cục bộ](part11-tool-calling.md) để tìm hiểu cách cho phép mô hình cục bộ gọi các hàm bên ngoài.

[← Phần 9: Chuyển giọng nói thành văn bản bằng Whisper](part9-whisper-voice-transcription.md) | [Phần 11: Gọi công cụ →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->