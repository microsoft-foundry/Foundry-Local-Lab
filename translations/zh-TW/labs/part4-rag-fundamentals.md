![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 4 部分：使用 Foundry Local 建置 RAG 應用程式

## 概觀

大型語言模型功能強大，但它們只知道訓練資料中的內容。 **檢索增強生成 (RAG)** 透過在查詢時提供相關脈絡來解決這個問題，而這些脈絡是從您自己的文件、資料庫或知識庫中擷取而來。

在本實驗中，您將建置完整的 RAG 管線，並讓它 <strong>完全在您的裝置上</strong> 使用 Foundry Local 執行。不需要雲端服務、向量資料庫或嵌入 API，只需要本機檢索和本機模型。

## 學習目標

完成本實驗後，您將能夠：

- 說明 RAG 是什麼，以及它對 AI 應用程式的重要性
- 從文字文件建置本機知識庫
- 實作簡易的檢索函式，以尋找相關脈絡
- 撰寫系統提示，讓模型根據檢索到的事實回答
- 在裝置上執行完整的「檢索 → 增強 → 生成」管線
- 了解簡易關鍵字檢索與向量搜尋之間的取捨

---

## 必要條件

- 完成 [第 3 部分：搭配 OpenAI 使用 Foundry Local SDK](part3-sdk-and-apis.md)
- 已安裝 Foundry Local CLI，且 `phi-3.5-mini` 已下載模型

---

## 概念：什麼是 RAG？

沒有 RAG 時，LLM 只能根據訓練資料回答問題，而訓練資料可能已過時、不完整，或缺少您的私人資訊：

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

使用 RAG 時，您會先 <strong>檢索</strong> 相關文件，然後 <strong>增強</strong> 提示，加入這些脈絡，再 <strong>生成</strong> 回應：

![RAG 管線](../../../translated_images/zh-TW/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

關鍵在於： **模型不需要「知道」答案，只需要讀取正確的文件.**

---

## 實驗練習

### 練習 1：了解知識庫

開啟您所使用語言的 RAG 範例，並檢視知識庫：

<details>
<summary><b>🐍 Python： <code>python/foundry-local-rag.py</code></b></summary>

知識庫是由字典組成的簡單清單，包含 `title` 和 `content` 欄位：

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

每個項目代表一個知識「區塊」，也就是針對單一主題整理的資訊。

</details>

<details>
<summary><b>📘 JavaScript： <code>javascript/foundry-local-rag.mjs</code></b></summary>

知識庫使用相同的結構，以物件陣列表示：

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

知識庫使用具名值組成的清單：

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

> <strong>在實際應用程式中</strong>, 知識庫會來自磁碟上的檔案、資料庫、搜尋索引或 API。本實驗使用記憶體內的清單，讓內容保持簡單。

---

### 練習 2：了解檢索函式

檢索步驟會找出與使用者問題最相關的區塊。此範例使用 <strong>關鍵字重疊</strong> ，也就是計算查詢中的字詞有多少出現在各區塊中：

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

**運作方式:**
1. 將查詢拆分成個別字詞
2. 針對每個知識區塊，計算其中出現了多少查詢字詞
3. 依重疊分數排序 (分數最高者優先)
4. 傳回最相關的前 k 個區塊

> **取捨:** 關鍵字重疊雖然簡單，但有其限制；它無法理解同義詞或語意。正式環境中的 RAG 系統通常會使用 <strong>嵌入向量</strong> 以及 <strong>向量資料庫</strong> 進行語意搜尋。不過，關鍵字重疊是很好的起點，而且不需要額外相依項目。

---

### 練習 3：了解增強提示

檢索到的脈絡會在傳送給模型之前，加入 <strong>系統提示</strong> 中：

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

設計上的關鍵決策：
- **"僅使用提供的資訊"** —避免模型捏造脈絡中沒有的事實
- **"如果脈絡中沒有足夠資訊，請明確說明"** —鼓勵模型誠實回答「我不知道」
- 脈絡會放在系統訊息中，以影響所有回應

---

### 練習 4：執行 RAG 管線

執行完整範例：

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

您應該會看到列印出的三項內容：
1. <strong>提出的問題</strong> 內容
2. <strong>檢索到的脈絡</strong> —從知識庫中選出的區塊
3. <strong>答案</strong> —模型僅使用該脈絡生成的內容

範例輸出：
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

請注意，模型的答案 <strong>以檢索到的脈絡為根據</strong> —只提及知識庫文件中的事實。

---

### 練習 5：進行實驗並擴充

嘗試進行以下修改，加深您的理解：

1. <strong>變更問題</strong> —分別詢問知識庫中有答案和沒有答案的問題：
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   答案不在脈絡中時，模型是否會正確回答「我不知道」？

2. <strong>新增知識區塊</strong> —在 `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   中附加新項目，然後再次詢問價格問題。

3. **變更 `top_k`** —檢索較多或較少的區塊：
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   脈絡量如何影響答案品質？

4. <strong>移除根據脈絡回答的指示</strong> —將系統提示改成只有「您是一位樂於助人的助理。」並觀察模型是否開始捏造事實。

---

## 深入探討：最佳化 RAG 的裝置端效能

在裝置上執行 RAG，會遇到雲端環境沒有的限制：RAM 有限、沒有專用 GPU (CPU/或 NPU 執行)，而且模型的脈絡視窗很小。以下設計決策直接因應這些限制，並參考使用 Foundry Local 建置的正式環境風格本機 RAG 應用程式模式。

### 區塊切分策略：固定大小滑動視窗

區塊切分，也就是將文件分割成多個部分，是任何 RAG 系統中影響最大的決策之一。針對裝置端情境，建議從以下方式開始： <strong>具重疊區域的固定大小滑動視窗</strong> ：

| 參數 | 建議值 | 原因 |
|-----------|------------------|-----|
| <strong>區塊大小</strong> | ~200 個 token | 讓檢索到的脈絡保持精簡，為 Phi-3.5 Mini 的脈絡視窗保留空間，以容納系統提示、對話記錄和生成的輸出 |
| <strong>重疊量</strong> | ~25 個 token (12.5%) | 避免在區塊邊界遺失資訊，這對程序和逐步指示尤其重要 |
| <strong>分詞方式</strong> | 以空白分割 | 不需要任何相依項目或分詞器程式庫，所有運算資源都能留給 LLM 使用 |

重疊區域的運作方式就像滑動視窗：每個新區塊會從前一個區塊結尾往前 25 個 token 開始，因此跨越區塊邊界的句子會同時出現在兩個區塊中。

> **為何不採用其他策略?**
> - <strong>依句子切分</strong> 會產生大小不一的區塊；有些安全程序是很長的單一句子，不適合切分
> - <strong>依章節切分</strong> (根據 `##` 標題) 會產生大小差異極大的區塊，有些太小，有些則超出模型脈絡視窗可容納的大小
> - <strong>語意切分</strong> (根據嵌入進行主題偵測) 能提供最佳檢索品質，但需要在記憶體中額外載入第二個模型，與 Phi-3.5 Mini 並行使用；對共用記憶體只有 8–16 GB 的硬體而言風險較高

### 提升檢索效果：TF-IDF 向量

本實驗中的關鍵字重疊方法可行，但如果您想改善檢索效果，又不想加入嵌入模型， **TF-IDF (詞頻—反向文件頻率)** 是很好的折衷方案：

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF 會根據每個字詞在區塊中的重要性，將各區塊轉換成數值向量 <em>並以所有區塊作為比較基準</em>. 在查詢時，問題會以相同方式轉換成向量，並使用餘弦相似度進行比較。您可以使用 SQLite 和純 JavaScript/或 Python 實作，不需要向量資料庫或嵌入 API。

> **效能:** 對固定大小區塊計算 TF-IDF 餘弦相似度，檢索通常只需 **~1 毫秒**, 相較之下， ~使用嵌入模型編碼每個查詢需要 100–500 毫秒。20 多份文件都能在一秒內完成區塊切分和索引。

### Edge/適用於受限裝置的精簡模式

在資源非常受限的硬體上執行時 (例如較舊的筆電、平板電腦和現場裝置)，您可以調整三個參數來降低資源使用量：

| 設定 | 標準模式 | Edge/精簡模式 |
|---------|--------------|-------------------|
| <strong>系統提示</strong> | ~300 個 token | ~80 個 token |
| **輸出 token 上限** | 1024 | 512 |
| **檢索區塊 (前 k 個)** | 5 | 3 |

檢索較少區塊，代表模型需要處理的脈絡較少，因此能降低延遲和記憶體壓力。縮短系統提示則可為實際答案釋出更多脈絡視窗空間。對脈絡視窗中的每個 token 都很重要的裝置而言，這樣的取捨值得採用。

### 記憶體中只保留一個模型

裝置端 RAG 最重要的原則之一： <strong>只載入一個模型</strong>. 如果您使用嵌入模型進行檢索 <em>並且</em> 使用語言模型進行生成，就會將有限的 NPU/和 RAM 資源分配給兩個模型。輕量級檢索方式，例如 (關鍵字重疊或 TF-IDF) 則完全不會有這個問題：

- 不會有嵌入模型與 LLM 爭用記憶體
- 冷啟動速度更快，因為只需要載入一個模型
- 記憶體使用量可預測，LLM 能取得所有可用資源
- 在 RAM 僅有 8 GB 的電腦上也能執行

### 使用 SQLite 作為本機向量儲存區

針對中小型文件集合 (也就是數百至數千個區塊), **SQLite 的速度足以勝任** 暴力式餘弦相似度搜尋，而且不需要任何基礎架構：

- 單一 `.db` 磁碟上的檔案，不需要伺服器程序或設定
- 所有主要語言執行階段皆內建支援 (Python `sqlite3`、Node.js `better-sqlite3`和 .NET `Microsoft.Data.Sqlite`)
- 在同一個資料表中，同時儲存文件區塊及其 TF-IDF 向量
- 以這個規模而言，不需要 Pinecone、Qdrant、Chroma 或 FAISS

### 效能摘要

這些設計選擇能讓 RAG 在一般消費級硬體上快速回應：

| 指標 | 裝置端效能 |
|--------|----------------------|
| <strong>檢索延遲</strong> | ~1 毫秒 (TF-IDF) 至 ~5 毫秒 (關鍵字重疊) |
| <strong>資料匯入速度</strong> | 20 份文件完成區塊切分和索引的時間 < 1 秒 |
| <strong>記憶體中的模型</strong> | 1 (僅 LLM，不包含嵌入模型) |
| <strong>儲存空間額外用量</strong> | < SQLite 中的區塊和向量共 1 MB |
| <strong>冷啟動</strong> | 只需載入單一模型，不需要啟動嵌入執行階段 |
| <strong>最低硬體需求</strong> | 8 GB RAM，僅使用 CPU (不需要 GPU) |

> **何時該升級:** 如果您要擴充至數百份長文件、混合內容類型 (例如表格、程式碼和散文)，或需要理解查詢的語意，請考慮加入嵌入模型並改用向量相似度搜尋。對大多數使用特定文件集的裝置端情境而言，TF-IDF + SQLite 只需極少資源，就能提供出色的成果。

---

## 重要概念

| 概念 | 說明 |
|---------|-------------|
| <strong>檢索</strong> | 根據使用者的查詢，從知識庫中找出相關文件 |
| <strong>增強</strong> | 將檢索到的文件作為脈絡插入提示中 |
| <strong>生成</strong> | LLM 根據提供的脈絡生成答案 |
| <strong>區塊切分</strong> | 將大型文件拆分成較小且聚焦的部分 |
| <strong>根據脈絡回答</strong> | 限制模型只能使用提供的脈絡 (以減少幻覺) |
| **前 k 個** | 要檢索的最相關區塊數量 |

---

## 正式環境中的 RAG 與本實驗

| 面向 | 本實驗 | 裝置端最佳化 | 雲端正式環境 |
|--------|----------|--------------------|-----------------|
| <strong>知識庫</strong> | 記憶體內清單 | 磁碟上的檔案、SQLite | 資料庫、搜尋索引 |
| <strong>檢索</strong> | 關鍵字重疊 | TF-IDF + 餘弦相似度 | 向量嵌入 + 相似度搜尋 |
| <strong>嵌入</strong> | 不需要 | 不需要，使用 TF-IDF 向量 | 嵌入模型 (本機或雲端) |
| <strong>向量儲存區</strong> | 不需要 | SQLite (單一 `.db` 檔案) | FAISS、Chroma、Azure AI Search 等 |
| <strong>區塊切分</strong> | 手動 | 固定大小滑動視窗 (~200 個 token，重疊 25 個 token) | 語意或遞迴式區塊切分 |
| <strong>記憶體中的模型</strong> | 1 (LLM) | 1 (LLM) | 2+ (嵌入模型 + LLM) |
| <strong>檢索延遲</strong> | ~5ms | ~1ms | ~100-500ms |
| <strong>規模</strong> | 5 份文件 | 數百份文件 | 數百萬份文件 |

您在此學到的模式 (檢索、增強、生成) 在任何規模下都相同。檢索方法會改進，但整體架構維持不變。中間欄顯示使用輕量技術在裝置上可達成的效果；對本機應用程式而言，這通常是最佳選擇，能以隱私、離線能力，以及外部服務零延遲為代價，換取雲端規模。

---

## 重點摘要

| 概念 | 您學到的內容 |
|---------|------------------|
| RAG 模式 | 檢索 + 增強 + 生成：提供模型正確的脈絡，它就能回答與您的資料相關的問題 |
| 在裝置上執行 | 所有作業都在本機執行，不需要雲端 API 或向量資料庫訂閱 |
| 基礎設定指示 | 系統提示中的限制條件對於避免產生幻覺至關重要 |
| 關鍵字重疊 | 簡單但有效的檢索入門方法 |
| TF-IDF + SQLite | 輕量的升級途徑，無需嵌入模型即可將檢索時間維持在 1ms 以下 |
| 記憶體中只載入一個模型 | 在硬體資源受限時，避免同時載入嵌入模型與 LLM |
| 區塊大小 | 約 200 個 token 並搭配重疊區段，可在檢索精確度與脈絡視窗效率之間取得平衡 |
| 邊緣/精簡模式 | 對於資源非常受限的裝置，請減少區塊數量並縮短提示 |
| 通用模式 | 相同的 RAG 架構適用於任何資料來源：文件、資料庫、API 或 wiki |

> **想看看完整的裝置端 RAG 應用程式嗎?** 請參閱 [Gas Field Local RAG](https://github.com/leestott/local-rag)，這是一個以正式環境為目標的離線 RAG 代理程式，使用 Foundry Local 和 Phi-3.5 Mini 建置，並透過真實世界的文件集展示這些最佳化模式。

---

## 後續步驟

繼續閱讀 [第 5 部分：建置 AI 代理程式](part5-single-agents.md) ，了解如何使用 Microsoft Agent Framework，透過角色設定、指示和多輪對話來建置智慧代理程式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->