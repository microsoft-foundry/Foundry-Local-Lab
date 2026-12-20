![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Phần 4: Xây dựng ứng dụng RAG với Foundry Local

## Tổng quan

Mô hình ngôn ngữ lớn rất mạnh, nhưng chúng chỉ biết những gì có trong dữ liệu huấn luyện của mình. **Tạo sinh tăng cường truy xuất (RAG)** giải quyết vấn đề này bằng cách cung cấp cho mô hình ngữ cảnh liên quan tại thời điểm truy vấn - được lấy từ tài liệu, cơ sở dữ liệu hoặc kho tri thức của chính bạn.

Trong bài thực hành này, bạn sẽ xây dựng một quy trình RAG hoàn chỉnh chạy **hoàn toàn trên thiết bị của bạn** bằng Foundry Local. Không cần dịch vụ đám mây, cơ sở dữ liệu vector hay API embedding - chỉ có truy xuất cục bộ và mô hình cục bộ.

## Mục tiêu học tập

Sau khi hoàn thành bài thực hành này, bạn sẽ có thể:

- Giải thích RAG là gì và vì sao nó quan trọng đối với các ứng dụng AI
- Xây dựng kho tri thức cục bộ từ tài liệu văn bản
- Triển khai hàm truy xuất đơn giản để tìm ngữ cảnh liên quan
- Soạn lời nhắc hệ thống giúp mô hình dựa trên các thông tin đã truy xuất
- Chạy quy trình Truy xuất → Tăng cường → Tạo sinh hoàn chỉnh trên thiết bị
- Hiểu sự đánh đổi giữa truy xuất từ khóa đơn giản và tìm kiếm vector

---

## Điều kiện tiên quyết

- Hoàn thành [Phần 3: Sử dụng Foundry Local SDK với OpenAI](part3-sdk-and-apis.md)
- Đã cài đặt Foundry Local CLI và `phi-3.5-mini` đã tải mô hình xuống

---

## Khái niệm: RAG là gì?

Không có RAG, LLM chỉ có thể trả lời dựa trên dữ liệu huấn luyện - vốn có thể đã lỗi thời, chưa đầy đủ hoặc thiếu thông tin riêng tư của bạn:

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

Với RAG, bạn **truy xuất** các tài liệu liên quan trước, sau đó **tăng cường** lời nhắc bằng ngữ cảnh đó trước khi **tạo** câu trả lời:

![Quy trình RAG](../../../translated_images/vi/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

Điểm mấu chốt: **mô hình không cần phải "biết" câu trả lời; nó chỉ cần đọc đúng tài liệu.**

---

## Bài tập thực hành

### Bài tập 1: Tìm hiểu kho tri thức

Mở ví dụ RAG dành cho ngôn ngữ của bạn và xem xét kho tri thức:

<details>
<summary><b>🐍 Python: <code>python/foundry-local-rag.py</code></b></summary>

Kho tri thức là một danh sách đơn giản gồm các từ điển với các trường `title` và `content` :

```python
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription..."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model..."
        ),
    },
    # ... more entries
]
```

Mỗi mục đại diện cho một "đoạn" tri thức - một phần thông tin tập trung vào một chủ đề.

</details>

<details>
<summary><b>📘 JavaScript: <code>javascript/foundry-local-rag.mjs</code></b></summary>

Kho tri thức sử dụng cùng cấu trúc dưới dạng một mảng các đối tượng:

```javascript
const KNOWLEDGE_BASE = [
  {
    title: "Foundry Local Overview",
    content:
      "Foundry Local brings the power of Azure AI Foundry to your local " +
      "device without requiring an Azure subscription...",
  },
  {
    title: "Supported Hardware",
    content:
      "Foundry Local automatically selects the best model variant for " +
      "your hardware...",
  },
  // ... more entries
];
```

</details>

<details>
<summary><b>💜 C#: <code>csharp/RagPipeline.cs</code></b></summary>

Kho tri thức sử dụng danh sách các bộ giá trị có tên:

```csharp
private static readonly List<(string Title, string Content)> KnowledgeBase =
[
    ("Foundry Local Overview",
     "Foundry Local brings the power of Azure AI Foundry to your local " +
     "device without requiring an Azure subscription..."),

    ("Supported Hardware",
     "Foundry Local automatically selects the best model variant for " +
     "your hardware..."),

    // ... more entries
];
```

</details>

> **Trong một ứng dụng thực tế**, kho tri thức sẽ được lấy từ các tệp trên đĩa, cơ sở dữ liệu, chỉ mục tìm kiếm hoặc API. Trong bài thực hành này, chúng ta dùng danh sách lưu trong bộ nhớ để mọi thứ đơn giản hơn.

---

### Bài tập 2: Tìm hiểu hàm truy xuất

Bước truy xuất tìm các đoạn liên quan nhất đến câu hỏi của người dùng. Ví dụ này sử dụng **mức độ trùng khớp từ khóa** - đếm số từ trong truy vấn cũng xuất hiện trong từng đoạn:

<details>
<summary><b>🐍 Python</b></summary>

```python
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to the query."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]
```

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```javascript
function retrieve(query, topK = 2) {
  const queryWords = new Set(query.toLowerCase().split(/\s+/));
  const scored = KNOWLEDGE_BASE.map((chunk) => {
    const chunkWords = new Set(chunk.content.toLowerCase().split(/\s+/));
    let overlap = 0;
    for (const w of queryWords) {
      if (chunkWords.has(w)) overlap++;
    }
    return { overlap, chunk };
  });
  scored.sort((a, b) => b.overlap - a.overlap);
  return scored.slice(0, topK).map((s) => s.chunk);
}
```

</details>

<details>
<summary><b>💜 C#</b></summary>

```csharp
private static List<(string Title, string Content)> Retrieve(string query, int topK = 2)
{
    var queryWords = new HashSet<string>(
        query.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));

    return KnowledgeBase
        .Select(chunk =>
        {
            var chunkWords = new HashSet<string>(
                chunk.Content.ToLowerInvariant().Split(' ', StringSplitOptions.RemoveEmptyEntries));
            var overlap = queryWords.Intersect(chunkWords).Count();
            return (Overlap: overlap, Chunk: chunk);
        })
        .OrderByDescending(x => x.Overlap)
        .Take(topK)
        .Select(x => x.Chunk)
        .ToList();
}
```

</details>

**Cách hoạt động:**
1. Tách truy vấn thành các từ riêng lẻ
2. Với mỗi đoạn tri thức, đếm số từ trong truy vấn xuất hiện trong đoạn đó
3. Sắp xếp theo điểm trùng khớp (cao nhất trước)
4. Trả về k đoạn liên quan nhất

> **Đánh đổi:** Mức độ trùng khớp từ khóa đơn giản nhưng hạn chế; nó không hiểu từ đồng nghĩa hoặc ý nghĩa. Các hệ thống RAG dùng trong sản xuất thường sử dụng **vector embedding** và một **cơ sở dữ liệu vector** để tìm kiếm ngữ nghĩa. Tuy nhiên, mức độ trùng khớp từ khóa là điểm khởi đầu rất tốt và không cần thêm phần phụ thuộc.

---

### Bài tập 3: Tìm hiểu lời nhắc được tăng cường

Ngữ cảnh đã truy xuất được đưa vào **lời nhắc hệ thống** trước khi gửi đến mô hình:

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

Các quyết định thiết kế chính:
- **"CHỈ thông tin được cung cấp"** - ngăn mô hình bịa ra thông tin không có trong ngữ cảnh
- **"Nếu ngữ cảnh không có đủ thông tin, hãy nói như vậy"** - khuyến khích trả lời thành thật "Tôi không biết"
- Ngữ cảnh được đặt trong thông điệp hệ thống để định hình mọi câu trả lời

---

### Bài tập 4: Chạy quy trình RAG

Chạy ví dụ hoàn chỉnh:

**Python:**
```bash
cd python
python foundry-local-rag.py
```

**JavaScript:**
```bash
cd javascript
node foundry-local-rag.mjs
```

**C#:**
```bash
cd csharp
dotnet run rag
```

Bạn sẽ thấy ba nội dung được in ra:
1. **Câu hỏi** được đặt ra
2. **Ngữ cảnh được truy xuất** - các đoạn được chọn từ kho tri thức
3. **Câu trả lời** - được mô hình tạo ra chỉ bằng ngữ cảnh đó

Đầu ra ví dụ:
```
Question: How do I install Foundry Local and what hardware does it support?

--- Retrieved Context ---
### Installation
On Windows install Foundry Local with: winget install Microsoft.FoundryLocal...

### Supported Hardware
Foundry Local automatically selects the best model variant for your hardware...
-------------------------

Answer: To install Foundry Local, you can use the following methods depending
on your operating system: On Windows, run `winget install Microsoft.FoundryLocal`.
On macOS, use `brew install microsoft/foundrylocal/foundrylocal`...
```

Lưu ý rằng câu trả lời của mô hình được **neo vào** ngữ cảnh đã truy xuất - câu trả lời chỉ đề cập đến các thông tin từ tài liệu trong kho tri thức.

---

### Bài tập 5: Thử nghiệm và mở rộng

Hãy thử các chỉnh sửa sau để hiểu sâu hơn:

1. **Thay đổi câu hỏi** - hỏi điều CÓ trong kho tri thức và điều KHÔNG có:
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   Mô hình có trả lời chính xác "Tôi không biết" khi câu trả lời không có trong ngữ cảnh không?

2. **Thêm đoạn tri thức mới** - nối thêm một mục mới vào `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   Bây giờ hãy hỏi lại câu hỏi về giá.

3. **Thay đổi `top_k`** - truy xuất nhiều hoặc ít đoạn hơn:
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   Lượng ngữ cảnh ảnh hưởng thế nào đến chất lượng câu trả lời?

4. **Xóa hướng dẫn neo câu trả lời** - đổi lời nhắc hệ thống thành chỉ "Bạn là một trợ lý hữu ích." và xem mô hình có bắt đầu bịa thông tin hay không.

---

## Tìm hiểu sâu: Tối ưu hóa RAG để đạt hiệu năng trên thiết bị

Chạy RAG trên thiết bị tạo ra những ràng buộc không gặp trên đám mây: RAM hạn chế, không có GPU chuyên dụng (CPU/thực thi NPU), và cửa sổ ngữ cảnh của mô hình nhỏ. Các quyết định thiết kế dưới đây trực tiếp giải quyết những ràng buộc này và dựa trên các mẫu từ những ứng dụng RAG cục bộ kiểu sản xuất được xây dựng bằng Foundry Local.

### Chiến lược chia đoạn: Cửa sổ trượt kích thước cố định

Chia đoạn - cách bạn tách tài liệu thành các phần - là một trong những quyết định ảnh hưởng nhiều nhất trong bất kỳ hệ thống RAG nào. Với các tình huống chạy trên thiết bị, **cửa sổ trượt kích thước cố định có phần chồng lấp** là điểm khởi đầu được đề xuất:

| Tham số | Giá trị đề xuất | Lý do |
|-----------|------------------|-----|
| **Kích thước đoạn** | ~200 token | Giữ ngữ cảnh được truy xuất gọn, dành chỗ trong cửa sổ ngữ cảnh của Phi-3.5 Mini cho lời nhắc hệ thống, lịch sử hội thoại và nội dung được tạo |
| **Phần chồng lấp** | ~25 token (12.5%) | Ngăn mất thông tin ở ranh giới đoạn - điều quan trọng đối với quy trình và hướng dẫn từng bước |
| **Token hóa** | Tách theo khoảng trắng | Không cần phụ thuộc hay thư viện tokenizer. Toàn bộ ngân sách tính toán dành cho LLM |

Phần chồng lấp hoạt động như cửa sổ trượt: mỗi đoạn mới bắt đầu sớm hơn 25 token so với điểm kết thúc của đoạn trước, vì vậy các câu nằm qua ranh giới đoạn sẽ xuất hiện trong cả hai đoạn.

> **Vì sao không dùng chiến lược khác?**
> - **Tách theo câu** tạo ra kích thước đoạn khó đoán; một số quy trình an toàn là câu đơn dài, không thể tách hợp lý
> - **Tách theo mục** (dựa trên `##` tiêu đề) tạo ra kích thước đoạn chênh lệch rất lớn - một số quá nhỏ, số khác quá lớn so với cửa sổ ngữ cảnh của mô hình
> - **Chia đoạn ngữ nghĩa** (phát hiện chủ đề dựa trên embedding) cho chất lượng truy xuất tốt nhất, nhưng cần một mô hình thứ hai trong bộ nhớ bên cạnh Phi-3.5 Mini - rủi ro trên phần cứng có bộ nhớ dùng chung 8-16 GB

### Nâng cấp truy xuất: Vector TF-IDF

Phương pháp trùng khớp từ khóa trong bài thực hành này hoạt động tốt, nhưng nếu muốn truy xuất tốt hơn mà không thêm mô hình embedding, **TF-IDF (Tần suất thuật ngữ - Tần suất tài liệu nghịch đảo)** là lựa chọn trung gian rất tốt:

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF chuyển mỗi đoạn thành một vector số dựa trên mức độ quan trọng của từng từ trong đoạn đó *so với tất cả các đoạn*. Khi truy vấn, câu hỏi được vector hóa theo cùng cách và đem so sánh bằng độ tương tự cosine. Bạn có thể triển khai cách này bằng SQLite và JavaScript thuần/Python - không cần cơ sở dữ liệu vector hay API embedding.

> **Hiệu năng:** Độ tương tự cosine TF-IDF trên các đoạn có kích thước cố định thường đạt **~truy xuất trong 1ms**, so với ~100-500ms khi mô hình embedding mã hóa từng truy vấn. Có thể chia đoạn và lập chỉ mục hơn 20 tài liệu trong chưa đầy một giây.

### Edge/Chế độ Compact cho thiết bị bị giới hạn

Khi chạy trên phần cứng rất hạn chế (máy tính xách tay đời cũ, máy tính bảng, thiết bị hiện trường), bạn có thể giảm mức sử dụng tài nguyên bằng cách thu nhỏ ba thông số:

| Thiết lập | Chế độ Standard | Edge/Chế độ Compact |
|---------|--------------|-------------------|
| **Lời nhắc hệ thống** | ~300 token | ~80 token |
| **Số token đầu ra tối đa** | 1024 | 512 |
| **Các đoạn được truy xuất (top-k)** | 5 | 3 |

Truy xuất ít đoạn hơn nghĩa là mô hình có ít ngữ cảnh hơn để xử lý, giúp giảm độ trễ và áp lực bộ nhớ. Lời nhắc hệ thống ngắn hơn sẽ dành thêm chỗ trong cửa sổ ngữ cảnh cho câu trả lời thực tế. Sự đánh đổi này đáng cân nhắc trên các thiết bị mà mỗi token trong cửa sổ ngữ cảnh đều quan trọng.

### Chỉ một mô hình trong bộ nhớ

Một trong những nguyên tắc quan trọng nhất của RAG trên thiết bị là: **chỉ giữ một mô hình được tải**. Nếu bạn dùng mô hình embedding để truy xuất *và* mô hình ngôn ngữ để tạo sinh, bạn đang chia sẻ tài nguyên NPU/RAM hạn chế cho hai mô hình. Truy xuất nhẹ (bằng trùng khớp từ khóa, TF-IDF) hoàn toàn tránh được điều này:

- Không có mô hình embedding tranh giành bộ nhớ với LLM
- Khởi động nguội nhanh hơn - chỉ cần tải một mô hình
- Mức sử dụng bộ nhớ có thể dự đoán - LLM nhận được toàn bộ tài nguyên hiện có
- Hoạt động trên máy có RAM chỉ 8 GB

### SQLite làm kho vector cục bộ

Với bộ sưu tập tài liệu cỡ nhỏ đến vừa (từ hàng trăm đến vài nghìn đoạn), **SQLite đủ nhanh** để tìm kiếm độ tương tự cosine bằng vét cạn và không cần thêm hạ tầng:

- Một `.db` tệp trên đĩa - không cần tiến trình máy chủ hay cấu hình
- Có sẵn trong môi trường chạy của mọi ngôn ngữ lớn (Python `sqlite3`, Node.js `better-sqlite3`, .NET `Microsoft.Data.Sqlite`)
- Lưu các đoạn tài liệu cùng vector TF-IDF trong một bảng
- Ở quy mô này, không cần Pinecone, Qdrant, Chroma hay FAISS

### Tóm tắt hiệu năng

Các lựa chọn thiết kế này kết hợp lại để mang đến RAG phản hồi nhanh trên phần cứng phổ thông:

| Chỉ số | Hiệu năng trên thiết bị |
|--------|----------------------|
| **Độ trễ truy xuất** | ~1ms (TF-IDF) đến ~5ms (trùng khớp từ khóa) |
| **Tốc độ nạp dữ liệu** | 20 tài liệu được chia đoạn và lập chỉ mục trong < 1 giây |
| **Số mô hình trong bộ nhớ** | 1 (Chỉ LLM - không có mô hình embedding) |
| **Dung lượng lưu trữ phát sinh** | < 1 MB cho các đoạn + vector trong SQLite |
| **Khởi động nguội** | Tải một mô hình, không cần khởi động môi trường chạy embedding |
| **Cấu hình phần cứng tối thiểu** | RAM 8 GB, chỉ dùng CPU (không cần GPU) |

> **Khi nào nên nâng cấp:** Nếu bạn mở rộng lên hàng trăm tài liệu dài, nhiều loại nội dung (bảng, mã, văn xuôi), hoặc cần hiểu ngữ nghĩa truy vấn, hãy cân nhắc thêm mô hình embedding và chuyển sang tìm kiếm độ tương tự vector. Với hầu hết trường hợp sử dụng trên thiết bị có bộ tài liệu tập trung, TF-IDF + SQLite cho kết quả xuất sắc với mức sử dụng tài nguyên tối thiểu.

---

## Các khái niệm chính

| Khái niệm | Mô tả |
|---------|-------------|
| **Truy xuất** | Tìm tài liệu liên quan trong kho tri thức dựa trên truy vấn của người dùng |
| **Tăng cường** | Chèn các tài liệu đã truy xuất vào lời nhắc làm ngữ cảnh |
| **Tạo sinh** | LLM tạo câu trả lời dựa trên ngữ cảnh được cung cấp |
| **Chia đoạn** | Chia tài liệu lớn thành các phần nhỏ hơn, tập trung vào từng nội dung |
| **Neo ngữ cảnh** | Giới hạn mô hình chỉ sử dụng ngữ cảnh được cung cấp (giúp giảm hiện tượng bịa thông tin) |
| **Top-k** | Số lượng đoạn liên quan nhất cần truy xuất |

---

## RAG trong môi trường sản xuất so với bài thực hành này

| Khía cạnh | Bài thực hành này | Tối ưu hóa trên thiết bị | Sản xuất trên đám mây |
|--------|----------|--------------------|-----------------|
| **Kho tri thức** | Danh sách trong bộ nhớ | Tệp trên đĩa, SQLite | Cơ sở dữ liệu, chỉ mục tìm kiếm |
| **Truy xuất** | Trùng khớp từ khóa | TF-IDF + độ tương tự cosine | Vector embedding + tìm kiếm độ tương tự |
| **Embedding** | Không cần | Không - dùng vector TF-IDF | Mô hình embedding (cục bộ hoặc đám mây) |
| **Kho vector** | Không cần | SQLite (một `.db` tệp) | FAISS, Chroma, Azure AI Search, v.v. |
| **Chia đoạn** | Thủ công | Cửa sổ trượt kích thước cố định (~200 token, chồng lấp 25 token) | Chia đoạn ngữ nghĩa hoặc đệ quy |
| **Mô hình trong bộ nhớ** | 1 (LLM) | 1 (LLM) | 2+ (embedding + LLM) |
| **Độ trễ truy xuất** | ~5 ms | ~1 ms | ~100–500 ms |
| **Quy mô** | 5 tài liệu | Hàng trăm tài liệu | Hàng triệu tài liệu |

Các mẫu hình bạn học ở đây (truy xuất, tăng cường, tạo sinh) đều giống nhau ở mọi quy mô. Phương pháp truy xuất sẽ được cải thiện, nhưng kiến trúc tổng thể vẫn không đổi. Cột giữa cho thấy những gì có thể thực hiện trên thiết bị bằng các kỹ thuật gọn nhẹ — thường là điểm cân bằng lý tưởng cho các ứng dụng cục bộ, nơi bạn đánh đổi quy mô đám mây để có quyền riêng tư, khả năng hoạt động ngoại tuyến và độ trễ bằng không đối với các dịch vụ bên ngoài.

---

## Những điểm chính

| Khái niệm | Điều bạn đã học |
|---------|------------------|
| Mẫu hình RAG | Truy xuất + Tăng cường + Tạo sinh: cung cấp cho mô hình ngữ cảnh phù hợp để mô hình có thể trả lời các câu hỏi về dữ liệu của bạn |
| Trên thiết bị | Mọi thứ chạy cục bộ, không cần API đám mây hay đăng ký cơ sở dữ liệu vector |
| Chỉ dẫn định hướng câu trả lời | Các ràng buộc trong lời nhắc hệ thống rất quan trọng để ngăn hiện tượng bịa đặt |
| Mức độ trùng khớp từ khóa | Một điểm khởi đầu đơn giản nhưng hiệu quả cho việc truy xuất |
| TF-IDF + SQLite | Lộ trình nâng cấp gọn nhẹ giúp duy trì thời gian truy xuất dưới 1 ms mà không cần mô hình embedding |
| Một mô hình trong bộ nhớ | Tránh tải mô hình embedding cùng lúc với LLM trên phần cứng hạn chế |
| Kích thước đoạn | Khoảng 200 token cùng phần chồng lấp giúp cân bằng độ chính xác truy xuất và hiệu quả sử dụng cửa sổ ngữ cảnh |
| Edge/chế độ gọn | Dùng ít đoạn hơn và lời nhắc ngắn hơn cho các thiết bị có tài nguyên rất hạn chế |
| Mẫu hình phổ quát | Cùng một kiến trúc RAG hoạt động với mọi nguồn dữ liệu: tài liệu, cơ sở dữ liệu, API hoặc wiki |

> **Bạn muốn xem một ứng dụng RAG hoàn chỉnh chạy trên thiết bị?** Hãy xem [Gas Field Local RAG](https://github.com/leestott/local-rag), một tác nhân RAG ngoại tuyến theo phong cách sản phẩm thực tế, được xây dựng bằng Foundry Local và Phi-3.5 Mini, minh họa các mẫu tối ưu hóa này với một bộ tài liệu thực tế.

---

## Các bước tiếp theo

Tiếp tục với [Phần 5: Xây dựng tác nhân AI](part5-single-agents.md) để tìm hiểu cách xây dựng các tác nhân thông minh với vai trò, chỉ dẫn và các cuộc hội thoại nhiều lượt bằng Microsoft Agent Framework.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Tuyên bố miễn trừ trách nhiệm**:
Tài liệu này đã được dịch bằng dịch vụ dịch thuật AI [Co-op Translator](https://github.com/Azure/co-op-translator). Mặc dù chúng tôi cố gắng đảm bảo độ chính xác, xin lưu ý rằng bản dịch tự động có thể chứa lỗi hoặc sai sót. Tài liệu gốc bằng ngôn ngữ gốc nên được coi là nguồn tin chính thức. Đối với thông tin quan trọng, nên sử dụng dịch vụ dịch thuật chuyên nghiệp bởi con người. Chúng tôi không chịu trách nhiệm về bất kỳ hiểu lầm hoặc giải thích sai nào phát sinh từ việc sử dụng bản dịch này.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->