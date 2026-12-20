![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 4 部分：使用 Foundry Local 建構 RAG 應用程式

## 概覽

大型語言模型功能強大，但它們只知道訓練資料中的內容。 **檢索增強生成 (RAG)** 透過在查詢時為模型提供相關背景資料來解決此問題，資料取自您自己的文件、資料庫或知識庫。

在本實驗中，您將建構一個完整的 RAG 管線，並 <strong>完全在您的裝置上執行</strong> ，使用 Foundry Local。無需雲端服務、向量資料庫或嵌入 API，只有本機檢索和本機模型。

## 學習目標

完成本實驗後，您將能夠：

- 解釋 RAG 是甚麼，以及它為何對 AI 應用程式很重要
- 從文字文件建立本機知識庫
- 實作簡單的檢索函式，以尋找相關背景資料
- 撰寫系統提示詞，根據檢索到的事實為模型提供依據
- 在裝置上執行完整的「檢索 → 增強 → 生成」管線
- 了解簡單關鍵字檢索與向量搜尋之間的取捨

---

## 先決條件

- 完成 [第 3 部分：使用 Foundry Local SDK 和 OpenAI](part3-sdk-and-apis.md)
- 已安裝 Foundry Local CLI，並且 `phi-3.5-mini` 已下載模型

---

## 概念：甚麼是 RAG？

沒有 RAG 時，LLM 只能根據訓練資料回答問題，而這些資料可能已過時、不完整，或缺少您的私人資訊：

```
User: "What is Zava's return policy?"
LLM:  "I do not have information about Zava's return policy."  ← No context!
```

使用 RAG 時，您會先 <strong>檢索</strong> 相關文件，然後在提示詞中 <strong>增強</strong> 加入這些背景資料，再 <strong>生成</strong> 回應：

![RAG 管線](../../../translated_images/zh-MO/part4-rag-pipeline.74ac3b5ea63d8b92.webp)

關鍵見解： **模型不需要「知道」答案，只需要讀取正確的文件.**

---

## 實驗練習

### 練習 1：了解知識庫

開啟您所使用語言的 RAG 範例，並檢視知識庫：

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

每個項目都代表一個知識「區塊」——針對一個主題的精簡資訊。

</details>

<details>
<summary><b>📘 JavaScript： <code>javascript/foundry-local-rag.mjs</code></b></summary>

知識庫使用相同結構，以物件陣列表示：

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

> <strong>在實際應用程式中</strong>, 知識庫會來自磁碟上的檔案、資料庫、搜尋索引或 API。在本實驗中，我們使用記憶體內的清單，讓操作保持簡單。

---

### 練習 2：了解檢索函式

檢索步驟會找出與使用者問題最相關的區塊。本範例使用 <strong>關鍵字重疊</strong> ——計算查詢中的多少個詞語亦出現在各個區塊中：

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
1. 將查詢拆分成個別詞語
2. 對每個知識區塊，計算查詢詞語中有多少個出現在該區塊內
3. 按重疊分數排序 (由最高分開始)
4. 傳回最相關的前 k 個區塊

> **取捨:** 關鍵字重疊雖然簡單，但有其限制；它無法理解同義詞或含義。正式環境中的 RAG 系統通常會使用 <strong>嵌入向量</strong> 以及 <strong>向量資料庫</strong> 進行語義搜尋。不過，關鍵字重疊是很好的起點，而且不需要額外相依項目。

---

### 練習 3：了解增強後的提示詞

檢索到的背景資料會注入模型的 <strong>系統提示詞</strong> 中，然後再傳送給模型：

```python
system_prompt = (
    "You are a helpful assistant. Answer the user's question using ONLY "
    "the information provided in the context below. If the context does "
    "not contain enough information, say so.\n\n"
    f"Context:\n{context_text}"
)
```

重要的設計決策：
- **"僅限所提供的資訊"** ——避免模型捏造背景資料中沒有的事實
- **"如果背景資料沒有足夠資訊，請如實說明"** ——鼓勵模型誠實地回答「我不知道」
- 背景資料會放在系統訊息中，因此會影響所有回應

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

您應該會看到以下三項輸出：
1. <strong>提出的問題</strong> 內容
2. <strong>檢索到的背景資料</strong> ——從知識庫中選出的區塊
3. <strong>答案</strong> ——模型僅根據這些背景資料生成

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

請注意，模型的答案 **以……為依據** 並根據檢索到的背景資料——它只提及知識庫文件中的事實。

---

### 練習 5：進行實驗並擴充

試試以下修改，以加深您的理解：

1. <strong>更改問題</strong> ——分別詢問知識庫中有答案和沒有答案的問題：
   ```python
   question = "What programming languages does Foundry Local support?"  # ← In context
   question = "How much does Foundry Local cost?"                       # ← Not in context
   ```
   當背景資料中沒有答案時，模型會否正確地回答「我不知道」？

2. <strong>新增知識區塊</strong> ——在 `KNOWLEDGE_BASE`:
   ```python
   {
       "title": "Pricing",
       "content": "Foundry Local is completely free and open source under the MIT license.",
   }
   ```
   中附加一個新項目。然後再次詢問價格問題。

3. **更改 `top_k`** ——檢索更多或更少的區塊：
   ```python
   context_chunks = retrieve(question, top_k=3)  # More context
   context_chunks = retrieve(question, top_k=1)  # Less context
   ```
   背景資料的多寡會如何影響答案品質？

4. <strong>移除根據背景資料回答的指示</strong> ——將系統提示詞改為單純的「你是一位樂於助人的助手。」並觀察模型會否開始捏造事實。

---

## 深入探討：針對裝置端效能最佳化 RAG

在裝置上執行 RAG 會受到雲端環境中不會遇到的限制：RAM 有限、沒有專用 GPU， (CPU/NPU 執行)，而且模型的上下文視窗較小。以下設計決策直接應對這些限制，並以使用 Foundry Local 建構、類似正式環境的本機 RAG 應用程式模式為依據。

### 分塊策略：固定大小滑動視窗

分塊——即將文件拆分成多個部分——是任何 RAG 系統中影響最大的決策之一。對於裝置端情境，建議以 <strong>具重疊的固定大小滑動視窗</strong> 作為起點：

| 參數 | 建議值 | 原因 |
|-----------|------------------|-----|
| <strong>區塊大小</strong> | ~200 個 token | 讓檢索到的背景資料保持精簡，為 Phi-3.5 Mini 的上下文視窗留出空間，以容納系統提示詞、對話記錄和生成的輸出 |
| <strong>重疊</strong> | ~25 個 token (12.5%) | 避免在區塊邊界遺失資訊——這對程序和逐步指示尤其重要 |
| **Token 化** | 按空白拆分 | 無需相依項目，也不需要 tokenizer 程式庫。所有運算資源都留給 LLM |

重疊的運作方式就像滑動視窗：每個新區塊都會從上一個區塊結束前 25 個 token 開始，因此跨越區塊邊界的句子會同時出現在兩個區塊中。

> **為何不採用其他策略?**
> - <strong>按句子拆分</strong> 會產生大小不一的區塊；有些安全程序是很長的單一句子，不適合拆分
> - <strong>依章節拆分</strong> (標題 `##` 時) 會產生大小差異極大的區塊——有些太小，有些則大到超出模型的上下文視窗
> - <strong>語義分塊</strong> (以嵌入為基礎的主題偵測) 可提供最佳檢索品質，但需要在記憶體中與 Phi-3.5 Mini 同時執行第二個模型——對配備 8–16 GB 共用記憶體的硬件而言風險較高

### 提升檢索能力：TF-IDF 向量

本實驗中的關鍵字重疊方法可行，但如果您想改善檢索效果，又不想加入嵌入模型， **TF-IDF (詞頻－逆向文件頻率)** 是非常理想的折衷方案：

```
Keyword Overlap  →  TF-IDF Vectors  →  Embedding Models
    (this lab)     (lightweight upgrade)   (production)
  Simple & fast    Better ranking,         Best quality,
  No dependencies  still no ML model       requires embedding model
  ~Basic matching  ~1ms retrieval          ~100-500ms per query
```

TF-IDF 會根據每個詞語在該區塊中的重要程度，將每個區塊轉換成數值向量 <em>相對於所有區塊而言</em>. 在查詢時，問題會以相同方式向量化，並使用餘弦相似度進行比較。您可以使用 SQLite 和純 JavaScript/或 Python 實作，無需向量資料庫或嵌入 API。

> **效能:** 對固定大小區塊進行 TF-IDF 餘弦相似度計算，通常可達到 **~1 毫秒檢索時間**, 相較之下， ~使用嵌入模型編碼每個查詢需要 100–500 毫秒。20 多份文件都可在一秒內完成分塊和索引。

### 邊緣/受限裝置的精簡模式

在資源非常有限的硬件上執行時 (較舊的手提電腦、平板電腦、現場裝置)，您可以調低以下三項設定來減少資源用量：

| 設定 | 標準模式 | 邊緣/精簡模式 |
|---------|--------------|-------------------|
| <strong>系統提示詞</strong> | ~300 個 token | ~80 個 token |
| **輸出 token 上限** | 1024 | 512 |
| **檢索到的區塊 (前 k 個)** | 5 | 3 |

檢索較少區塊，代表模型要處理的背景資料較少，因此可降低延遲和記憶體壓力。縮短系統提示詞可為上下文視窗騰出更多空間，供實際答案使用。對於上下文視窗中的每個 token 都很重要的裝置而言，這項取捨值得考慮。

### 記憶體中只載入一個模型

裝置端 RAG 最重要的原則之一是： <strong>只載入一個模型</strong>. 如果使用嵌入模型進行檢索 <em>以及</em> 使用語言模型生成內容，有限的 NPU/RAM 資源就會分配給兩個模型。輕量級檢索方式，例如 (關鍵字重疊、TF-IDF) 則可完全避免這種情況：

- 沒有嵌入模型與 LLM 爭用記憶體
- 冷啟動更快——只需載入一個模型
- 記憶體用量可預測——LLM 可使用所有可用資源
- 可在 RAM 只有 8 GB 的電腦上運作

### 使用 SQLite 作為本機向量儲存區

對於中小型文件集合 (數百至數千個區塊), **SQLite 的速度足以應付** 暴力餘弦相似度搜尋，而且無需任何基礎架構：

- 單一 `.db` 磁碟上的檔案——無需伺服器程序或設定
- 所有主要語言執行環境都內建 (Python `sqlite3`、Node.js `better-sqlite3`、.NET `Microsoft.Data.Sqlite`)
- 在同一個資料表中，將文件區塊與其 TF-IDF 向量一併儲存
- 在這種規模下，無需使用 Pinecone、Qdrant、Chroma 或 FAISS

### 效能摘要

這些設計選擇結合起來，可在一般消費級硬件上提供反應靈敏的 RAG：

| 指標 | 裝置端效能 |
|--------|----------------------|
| <strong>檢索延遲</strong> | ~1 毫秒 (TF-IDF) 至 ~5 毫秒 (關鍵字重疊) |
| <strong>資料匯入速度</strong> | 20 份文件完成分塊和索引所需時間 < 1 秒 |
| <strong>記憶體中的模型</strong> | 1 (僅 LLM——不需要嵌入模型) |
| <strong>儲存空間額外用量</strong> | < SQLite 中的區塊和向量共 1 MB |
| <strong>冷啟動</strong> | 只需載入單一模型，無需啟動嵌入執行環境 |
| <strong>最低硬件要求</strong> | 8 GB RAM，僅使用 CPU (無需 GPU) |

> **何時升級:** 如果您需要處理數百份長文件、混合內容類型 (表格、程式碼、散文)，或需要理解查詢的語義，請考慮加入嵌入模型並改用向量相似度搜尋。對於大多數使用特定文件集的裝置端情境，TF-IDF + SQLite 能以極少的資源用量提供出色效果。

---

## 重要概念

| 概念 | 說明 |
|---------|-------------|
| <strong>檢索</strong> | 根據使用者的查詢，從知識庫中找出相關文件 |
| <strong>增強</strong> | 將檢索到的文件作為背景資料插入提示詞中 |
| <strong>生成</strong> | LLM 根據所提供的背景資料生成答案 |
| <strong>分塊</strong> | 將大型文件拆分成較小且聚焦的部分 |
| <strong>根據背景資料回答</strong> | 限制模型只使用所提供的背景資料 (可減少幻覺) |
| **前 k 個** | 要檢索的最相關區塊數量 |

---

## 正式環境中的 RAG 與本實驗

| 方面 | 本實驗 | 針對裝置端最佳化 | 雲端正式環境 |
|--------|----------|--------------------|-----------------|
| <strong>知識庫</strong> | 記憶體內清單 | 磁碟上的檔案、SQLite | 資料庫、搜尋索引 |
| <strong>檢索</strong> | 關鍵字重疊 | TF-IDF + 餘弦相似度 | 向量嵌入 + 相似度搜尋 |
| <strong>嵌入</strong> | 無需 | 無需——使用 TF-IDF 向量 | 嵌入模型 (本機或雲端) |
| <strong>向量儲存區</strong> | 無需 | SQLite (單一 `.db` 檔案) | FAISS、Chroma、Azure AI Search 等 |
| <strong>分塊</strong> | 手動 | 固定大小滑動視窗 (~200 個 token，重疊 25 個 token) | 語義或遞歸分塊 |
| <strong>記憶體中的模型</strong> | 1 (LLM) | 1 (LLM) | 2+ (嵌入模型 + LLM) |
| <strong>檢索延遲</strong> | ~5 毫秒 | ~1 毫秒 | ~100–500 毫秒 |
| <strong>規模</strong> | 5 份文件 | 數百份文件 | 數百萬份文件 |

你在此學到的模式 (檢索、增強、生成) 在任何規模下都相同。檢索方法會有所改進，但整體架構保持不變。中間一欄展示了透過輕量技術在裝置上可達到的效果；對本機應用程式而言，這往往是最佳平衡點，讓你以私隱保護、離線能力，以及對外部服務零延遲為代價，換取雲端規模。

---

## 重點摘要

| 概念 | 你學到的內容 |
|---------|------------------|
| RAG 模式 | 檢索 + 增強 + 生成：為模型提供合適的上下文，它便能回答有關你資料的問題 |
| 裝置端 | 所有操作均在本機執行，無須使用雲端 API 或訂閱向量資料庫服務 |
| 基礎約束指示 | 系統提示中的約束至關重要，可防止模型產生幻覺 |
| 關鍵詞重疊 | 簡單但有效的檢索入門方法 |
| TF-IDF + SQLite | 輕量的升級方案，無須使用嵌入模型，即可將檢索延遲維持在 1 毫秒以下 |
| 記憶體中只載入一個模型 | 在資源受限的硬件上，避免在 LLM 旁邊載入嵌入模型 |
| 區塊大小 | 約 200 個 token 並採用重疊區段，可在檢索精確度與上下文視窗效率之間取得平衡 |
| Edge/精簡模式 | 對於資源極受限制的裝置，請減少區塊數量並縮短提示 |
| 通用模式 | 相同的 RAG 架構適用於任何資料來源：文件、資料庫、API 或 wiki |

> **想看看完整的裝置端 RAG 應用程式嗎?** 請參閱 [Gas Field Local RAG](https://github.com/leestott/local-rag)，這是一個以 Foundry Local 和 Phi-3.5 Mini 建構、適用於實際部署的離線 RAG 代理，透過真實世界的文件集示範這些最佳化模式。

---

## 下一步

繼續閱讀 [第 5 部分：建構 AI 代理](part5-single-agents.md) ，了解如何使用 Microsoft Agent Framework，透過角色設定、指示和多輪對話來建構智能代理。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->