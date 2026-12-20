![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 4 部分：使用 Foundry Local 建立 RAG 應用程式

## 概覽

大型語言模型功能強大，但只知道訓練資料中的內容。 **檢索增強生成 (RAG)** 透過在查詢時提供相關上下文來解決這個問題，這些內容取自你自己的文件、資料庫或知識庫。

在這個實驗中，你會使用 Foundry Local 建立一個完整的 RAG 管線，並讓它 <strong>完全在你的裝置上</strong> 運行。不需雲端服務、向量資料庫或 embeddings API，只需本機檢索和本機模型。

## 學習目標

完成這個實驗後，你將能夠：

- 解釋 RAG 是甚麼，以及它對 AI 應用程式的重要性
- 從文字文件建立本機知識庫
- 實作簡單的檢索函式，以尋找相關上下文
- 撰寫系統提示詞，讓模型以檢索到的事實為依據
- 在裝置上執行完整的「檢索 → 增強 → 生成」管線
- 了解簡單關鍵字檢索與向量搜尋之間的取捨

---

## 先決條件

- 完成 [第 3 部分：使用 Foundry Local SDK 與 OpenAI](part3-sdk-and-apis.md)
- 已安裝 Foundry Local CLI，並且 `phi-3.5-mini` 已下載模型

---

## 概念：甚麼是 RAG？

若沒有 RAG，LLM 只能根據訓練資料回答問題，而訓練資料可能過時、不完整，或不包含你的私人資訊：

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

使用 RAG 時，你會先 <strong>檢索</strong> 相關文件，然後在 <strong>增強</strong> 提示詞時加入這些上下文，再 <strong>生成</strong> 回應：

![RAG 管線](../../../translated_images/zh-HK/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

關鍵概念： **模型不必「知道」答案，只需讀取正確的文件.**

---

## 實驗練習

### 練習 1：了解知識庫

開啟你所用語言的 RAG 範例，並檢視知識庫：

<details>
<summary><b>🐍 Python： <code>python/foundry-local-rag.py</code></b></summary>

知識庫是一個簡單的字典清單，包含 `title` 和 `content` 欄位：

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

每個項目代表一個知識「區塊」，即針對某個主題的精簡資訊。

</details>

<details>
<summary><b>📘 JavaScript： <code>javascript/foundry-local-rag.mjs</code></b></summary>

知識庫使用相同的結構，以物件陣列呈現：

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

知識庫使用具名元組清單：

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

> <strong>在實際應用程式中</strong>, 知識庫會來自磁碟上的檔案、資料庫、搜尋索引或 API。在這個實驗中，我們使用記憶體內的清單，令內容保持簡單。

---

### 練習 2：了解檢索函式

檢索步驟會為使用者的問題找出最相關的區塊。這個範例使用 <strong>關鍵字重疊</strong> 方法，計算查詢中的字詞有多少也出現在每個區塊中：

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
2. 對每個知識區塊，計算其中出現了多少個查詢字詞
3. 按重疊分數排序 (由高至低)
4. 傳回最相關的前 k 個區塊

> **取捨:** 關鍵字重疊方法簡單但有限，無法理解同義詞或語意。正式環境中的 RAG 系統通常會使用 <strong>嵌入向量</strong> 以及 <strong>向量資料庫</strong> 進行語意搜尋。不過，關鍵字重疊是很好的起點，而且不需要額外相依套件。

---

### 練習 3：了解增強提示詞

檢索到的上下文會在傳送給模型之前，加入 <strong>系統提示詞</strong> 中：

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

主要設計決策：
- **"只限使用提供的資訊"** — 避免模型捏造上下文以外的事實
- **"如果上下文沒有足夠資訊，請如實說明"** — 鼓勵誠實回答「我不知道」
- 上下文會放在系統訊息中，因此會影響所有回應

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

你應該會看到列印出以下三項內容：
1. <strong>問題</strong> 即正在提問的內容
2. <strong>檢索到的上下文</strong> — 從知識庫中選出的區塊
3. <strong>答案</strong> — 模型只根據該上下文生成的內容

輸出範例：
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

留意模型的答案如何 <strong>以</strong> 檢索到的上下文為依據——只提及知識庫文件中的事實。

---

### 練習 5：試驗和擴展

試試以下修改，加深你的理解：

1. <strong>更改問題</strong> — 分別詢問知識庫中「有」和「沒有」涵蓋的內容：
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   答案不在上下文中時，模型會否正確地表示「我不知道」？

2. <strong>新增知識區塊</strong> — 在 `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   中附加一個新項目，然後再次詢問價格問題。

3. **更改 `top_k`** — 檢索更多或更少的區塊：
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   上下文數量會如何影響答案質素？

4. <strong>移除根據上下文回答的指示</strong> — 將系統提示詞改為「你是一個樂於助人的助理。」看看模型是否開始捏造事實。

---

## 深入探討：為裝置上的效能最佳化 RAG

在裝置上執行 RAG 會帶來雲端環境沒有的限制：RAM 有限、沒有專用 GPU (CPU/NPU 執行)，而且模型上下文視窗較小。以下設計決策直接針對這些限制，並參考使用 Foundry Local 建構、近似正式環境的本機 RAG 應用程式模式。

### 分塊策略：固定大小滑動視窗

分塊——即將文件拆分成小段——是任何 RAG 系統中影響最大的決策之一。對於裝置上的情境，建議從 <strong>具重疊的固定大小滑動視窗</strong> 開始：

| 參數 | 建議值 | 原因 |
|-----------|------------------|-----|
| <strong>區塊大小</strong> | ~200 個 tokens | 讓檢索到的上下文保持精簡，為 Phi-3.5 Mini 的上下文視窗留出空間，以容納系統提示詞、對話記錄和生成的輸出 |
| <strong>重疊</strong> | ~25 個 tokens (12.5%) | 避免在區塊邊界遺失資訊，這對程序和逐步指示尤其重要 |
| <strong>分詞</strong> | 以空白分隔 | 零相依套件，無需分詞器程式庫。所有運算資源都留給 LLM |

重疊的運作方式就像滑動視窗：每個新區塊都會從上一個區塊結尾之前 25 個 tokens 開始，因此跨越區塊邊界的句子會同時出現在兩個區塊中。

> **為何不採用其他策略?**
> - <strong>按句子拆分</strong> 會產生大小不一的區塊；有些安全程序是很長的單一句子，不適合拆分
> - <strong>按章節拆分</strong> (標題上的 `##` 標題) 會產生大小差異很大的區塊，有些太小，有些則大到超出模型的上下文視窗
> - <strong>語意分塊</strong> (以嵌入為基礎的主題偵測) 能提供最佳檢索質素，但需要在記憶體中與 Phi-3.5 Mini 同時運行第二個模型，對共用記憶體只有 8–16 GB 的硬件而言風險較高

### 提升檢索能力：TF-IDF 向量

本實驗中的關鍵字重疊方法可行，但若你想改善檢索效果，又不想加入嵌入模型， **TF-IDF (詞頻－逆向文件頻率)** 是不錯的折衷方案：

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF 會根據每個字詞在區塊中的重要性，將每個區塊轉換成數值向量 <em>並與所有區塊比較</em>. 在查詢時，問題會以相同方式向量化，並使用餘弦相似度進行比較。你可以使用 SQLite 和純 JavaScript/或 Python 實作，無需向量資料庫或 embedding API。

> **效能:** 對固定大小區塊進行 TF-IDF 餘弦相似度計算，檢索通常只需 **~1 毫秒**, 相較之下，若由嵌入模型編碼每個查詢，則需 ~100–500 毫秒。所有 20 多份文件都可在一秒內完成分塊和索引。

### Edge/精簡模式（適用於資源受限的裝置）

在資源非常有限的硬件上運行時 (較舊的手提電腦、平板電腦、現場裝置)，你可以調低以下三項設定以減少資源用量：

| 設定 | 標準模式 | Edge/精簡模式 |
|---------|--------------|-------------------|
| <strong>系統提示詞</strong> | ~300 個 tokens | ~80 個 tokens |
| **輸出 tokens 上限** | 1024 | 512 |
| **檢索區塊數量 (前 k 個)** | 5 | 3 |

檢索較少區塊，代表模型要處理的上下文較少，因此可降低延遲和記憶體壓力。縮短系統提示詞，則可為實際答案釋出更多上下文視窗空間。對於每個上下文 token 都很重要的裝置，這項取捨值得考慮。

### 記憶體中只載入一個模型

裝置上執行 RAG 最重要的原則之一是： <strong>只載入一個模型</strong>. 如果你使用嵌入模型進行檢索 <em>並</em> 使用語言模型生成內容，就會把有限的 NPU/和 RAM 資源分配給兩個模型。輕量級檢索方法，例如 (關鍵字重疊和 TF-IDF，) 則完全避免這個問題：

- 沒有嵌入模型與 LLM 爭用記憶體
- 冷啟動更快——只需載入一個模型
- 記憶體用量可預測——LLM 可使用所有可用資源
- 只需 8 GB RAM 的電腦也能運行

### 以 SQLite 作為本機向量儲存庫

對於中小型文件集合 (（數百至數千個區塊）), **SQLite 足以快速執行** 暴力餘弦相似度搜尋，而且完全不需額外基礎設施：

- 單一 `.db` 磁碟檔案——不需伺服器程序或設定
- 隨所有主流語言執行環境提供 (Python `sqlite3`、Node.js `better-sqlite3`、.NET `Microsoft.Data.Sqlite`)
- 在同一個資料表中儲存文件區塊及其 TF-IDF 向量
- 在這種規模下，無需使用 Pinecone、Qdrant、Chroma 或 FAISS

### 效能總結

這些設計選擇結合起來，讓 RAG 能在一般消費級硬件上迅速回應：

| 指標 | 裝置上的效能 |
|--------|----------------------|
| <strong>檢索延遲</strong> | ~1 毫秒 (TF-IDF) 至 ~5 毫秒 (關鍵字重疊) |
| <strong>資料匯入速度</strong> | 20 份文件完成分塊和索引需時 < 1 秒 |
| <strong>記憶體中的模型</strong> | 1 (只有 LLM，沒有嵌入模型) |
| <strong>額外儲存空間</strong> | < SQLite 中的區塊和向量需 1 MB |
| <strong>冷啟動</strong> | 只需載入單一模型，無需啟動嵌入執行環境 |
| <strong>最低硬件要求</strong> | 8 GB RAM，只需 CPU (不需 GPU) |

> **何時升級:** 如果你的規模擴展至數百份長文件、混合內容類型 (例如表格、程式碼和散文)，或需要理解查詢的語意，便可考慮加入嵌入模型並改用向量相似度搜尋。對於大多數文件範圍明確的裝置上使用情境，TF-IDF + SQLite 已能以極少資源提供出色效果。

---

## 重要概念

| 概念 | 說明 |
|---------|-------------|
| <strong>檢索</strong> | 根據使用者的查詢，從知識庫中找出相關文件 |
| <strong>增強</strong> | 將檢索到的文件插入提示詞，作為上下文 |
| <strong>生成</strong> | LLM 根據提供的上下文生成答案 |
| <strong>分塊</strong> | 將大型文件拆分成較小且主題集中的部分 |
| <strong>根據上下文回答</strong> | 限制模型只使用提供的上下文 (可減少幻覺) |
| **前 k 個** | 要檢索的最相關區塊數量 |

---

## 正式環境中的 RAG 與本實驗

| 項目 | 本實驗 | 針對裝置最佳化 | 雲端正式環境 |
|--------|----------|--------------------|-----------------|
| <strong>知識庫</strong> | 記憶體內清單 | 磁碟上的檔案、SQLite | 資料庫、搜尋索引 |
| <strong>檢索</strong> | 關鍵字重疊 | TF-IDF + 餘弦相似度 | 向量嵌入 + 相似度搜尋 |
| <strong>嵌入</strong> | 無需 | 無需，使用 TF-IDF 向量 | 嵌入模型 (本機或雲端) |
| <strong>向量儲存庫</strong> | 無需 | SQLite (單一 `.db` 檔案) | FAISS、Chroma、Azure AI Search 等 |
| <strong>分塊</strong> | 手動 | 固定大小滑動視窗 (~200 個 tokens，重疊 25 個 tokens) | 語意或遞迴分塊 |
| <strong>記憶體中的模型</strong> | 1 (LLM) | 1 (LLM) | 2+ (嵌入模型 + LLM) |
| <strong>檢索延遲</strong> | ~5ms | ~1ms | ~100-500ms |
| <strong>規模</strong> | 5 份文件 | 數百份文件 | 數百萬份文件 |

你在此學到的模式 (檢索、增強、生成) 在任何規模下都適用。檢索方法會有所改進，但整體架構維持不變。中間一欄展示了透過輕量技術在裝置上可達到的效果；對本機應用程式而言，這往往是最佳平衡點：以私隱、離線使用能力，以及外部服務零延遲為代價，換取雲端規模。

---

## 重點摘要

| 概念 | 學到的內容 |
|---------|------------------|
| RAG 模式 | 檢索 + 增強 + 生成：為模型提供合適的上下文，它便能回答有關你資料的問題 |
| 裝置端 | 所有操作均在本機執行，無需雲端 API 或向量資料庫訂閱 |
| 依據資料作答指示 | 系統提示中的限制條件至關重要，有助防止模型產生幻覺 |
| 關鍵字重疊 | 簡單但有效的檢索入門方法 |
| TF-IDF + SQLite | 輕量的升級方案，無需嵌入模型即可將檢索延遲維持在 1ms 以下 |
| 記憶體中只載入一個模型 | 在硬件資源受限的裝置上，避免在 LLM 以外再載入嵌入模型 |
| 區塊大小 | 約 200 個 token 並採用重疊區段，可兼顧檢索準確度和上下文視窗效率 |
| Edge/精簡模式 | 對於資源非常受限的裝置，請使用較少的區塊和較短的提示 |
| 通用模式 | 相同的 RAG 架構適用於任何資料來源：文件、資料庫、API 或維基 |

> **想看看完整的裝置端 RAG 應用程式嗎?** 請參閱 [Gas Field Local RAG](https://github.com/leestott/local-rag)，這是一個以 Foundry Local 和 Phi-3.5 Mini 建構、適用於正式環境的離線 RAG 代理程式，展示如何運用真實世界的文件集實踐這些最佳化模式。

---

## 下一步

繼續閱讀 [第 5 部分：建構 AI 代理程式](part5-single-agents.md) ，了解如何使用 Microsoft Agent Framework，透過角色設定、指示和多輪對話來建構智能代理程式。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->