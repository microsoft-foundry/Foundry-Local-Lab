![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 8 部分：使用 Foundry Local 以評估為先進行開發

> **目標:** 建立一個評估框架，有系統地測試及評分你的 AI 代理，並使用同一個本機模型作為受測代理及評審，讓你在推出前可以放心地反覆調整提示。

## 為何要以評估為先進行開發？

建立 AI 代理時，「看起來好像沒問題」並不足夠。 <strong>以評估為先的開發</strong> 會像對待程式碼一樣對待代理的輸出：先編寫測試、衡量質素，並只在分數達到門檻時才推出。

在 Zava 創意寫作工具的 (第 7 部分)中， <strong>編輯代理</strong> 已經充當輕量級評估器；它會決定接受還是修改。這個實驗會將該模式正式化為可重複使用的評估框架，讓你套用於任何代理或流程。

| 問題 | 解決方案 |
|---------|----------|
| 提示變更會在不知不覺間降低質素 | <strong>黃金資料集</strong> 可偵測退步 |
| 「只在一個例子中有效」的偏差 | <strong>多個測試案例</strong> 可揭示邊緣情況 |
| 主觀的質素評估 | **基於規則的評分 + LLM 作評審** 提供量化分數 |
| 無法比較不同提示版本 | <strong>並排執行評估</strong> 並比較整體分數 |

---

## 主要概念

### 1. 黃金資料集

黃金資料集 <strong>黃金資料集</strong> 是經挑選並附有已知預期輸出的測試案例集合。每個測試案例包括：

- <strong>輸入</strong>: 要傳送給代理的提示或問題
- <strong>預期輸出</strong>: 正確或高質素的回應應包含的內容 (關鍵字、結構、事實)
- <strong>類別</strong>: 用於報告的分組 (例如「事實準確度」、「語氣」、「完整度」)

### 2. 基於規則的檢查

快速、確定性且不需要 LLM 的檢查：

| 檢查項目 | 測試內容 |
|-------|--------------|
| <strong>長度界限</strong> | 回應不會太短 (敷衍) 或太長 (冗長) |
| <strong>必要關鍵字</strong> | 回應提及預期的詞語或實體 |
| <strong>格式驗證</strong> | JSON 可解析，並包含 Markdown 標題 |
| <strong>禁止內容</strong> | 沒有捏造的品牌名稱，也沒有提及競爭對手 |

### 3. LLM 作評審

使用 <strong>同一個本機模型</strong> 為其本身的輸出評分 (或為另一個提示版本的輸出評分)。評審會收到：

- 原始問題
- 代理的回應
- 評分準則

然後傳回結構化分數。這與第 7 部分的編輯代理模式相似，但會有系統地套用於整個測試套件。

### 4. 以評估為導向的迭代循環

![以評估為導向的迭代循環](../../../images/eval-loop-flowchart.svg)

---

## 先決條件

| 要求 | 詳細資料 |
|-------------|---------|
| **Foundry Local SDK** | 範例會直接使用 SDK；安裝 Foundry Local CLI 則屬可選。範例會下載 `phi-3.5-mini` 尚未快取的內容，因此首次執行時請確保可連線至互聯網，並有足夠磁碟空間。 |
| <strong>支援的平台</strong> | Windows 11，版本 24H2 (組建 26100) 或更新版本；SDK 亦支援在受支援架構上的 macOS 和 Linux。平台詳細資料請參閱 [Foundry Local SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 。 |
| <strong>語言執行環境</strong> | 使用所選學習路線的執行環境： **Python 3.11–3.14**, **Node.js 22 或更新版本**, 或 **.NET 10 SDK**. |
| <strong>已完成</strong> | [第 5 部分：單一代理](part5-single-agents.md) 及 [第 6 部分：多代理工作流程](part6-multi-agent-workflows.md) |

---

## 實驗練習

### 練習 1 - 執行評估框架

工作坊包含一個完整的評估範例，會使用與 Zava DIY 相關問題的黃金資料集，測試 Foundry Local 代理。

<details>
<summary><strong>🐍 Python</strong></summary>

**設定:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**執行:**
```bash
python foundry-local-eval.py
```

**執行內容:**
1. 連線至 Foundry Local 並載入模型
2. 定義包含 5 個測試案例的黃金資料集 (Zava 產品問題)
3. 使用兩個提示版本測試每個測試案例
4. 使用 <strong>基於規則的檢查</strong> (長度、關鍵字、格式)
5. 為每個回應評分，並使用 **LLM 作評審** (由同一個模型為質素評分，分數為 1 至 5)
6. 列印比較兩個提示版本的評分表

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**設定:**
```bash
cd javascript
npm install
```

**執行:**
```bash
node foundry-local-eval.mjs
```

**相同的評估流程:** 黃金資料集、雙提示測試、基於規則 + LLM 評分、評分表。

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**設定:**
```bash
cd csharp
dotnet restore
```

**執行:**
```bash
dotnet run eval
```

**相同的評估流程:** 黃金資料集、雙提示測試、基於規則 + LLM 評分、評分表。

</details>

---

### 練習 2 - 了解黃金資料集

檢視評估範例中定義的測試案例。每個測試案例包含：

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**思考問題:**
1. 為甚麼預期值是 <strong>關鍵字</strong> 而不是完整句子？
2. 要有多少個測試案例，評估才可靠？
3. 你會為自己的應用程式新增哪些類別？

---

### 練習 3 - 了解基於規則與 LLM 作評審的評分方式

評估框架使用 <strong>兩個評分層</strong>:

#### 基於規則的檢查 (快速、確定性)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM 作評審 (細緻、定性)

同一個本機模型會根據結構化評分準則充當評審：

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

**思考問題:**
1. 甚麼時候你會比起 LLM 作評審，更信任基於規則的檢查？
2. 模型能否可靠地評審自己的輸出？有甚麼限制？
3. 這與第 7 部分的編輯代理模式有何比較？

---

### 練習 4 - 比較提示版本

範例會使用 <strong>兩個提示版本</strong> 測試相同的測試案例：

| 版本 | 系統提示風格 |
|---------|-------------------|
| <strong>基準</strong> | 通用：「你是一個樂於助人的助理」 |
| <strong>專門化</strong> | 詳細：「你是 Zava DIY 專家，會推薦特定產品並提供逐步指引」 |

執行後，你會看到類似以下的評分表：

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

這些數字僅供說明，並非預期結果。如果評審傳回 1 至 5 的 JSON 數字，而不是要求的物件，範例會記錄分數，但不會記錄推理內容。如果非 JSON 回應只有一個附有標籤的分數，或分數位於第一行，範例亦會將其標示出來。其他無效回應會令評估停止，而不會虛構分數。完成一次執行並不保證之後的執行也能完成或得出相同分數。分數並不能證明事實準確度，因此請檢查回應，並與可信的參考資料比較。

**練習:**
1. 執行評估，並記下每個版本的分數
2. 修改專門化提示，讓內容更具體。分數有改善嗎？
3. 新增第三個提示版本，並比較三個版本。
4. 嘗試更改模型別名 (例如 `phi-4-mini` 與 `phi-3.5-mini`) 並比較結果。

---

### 練習 5 - 將評估套用至自己的代理

將評估框架用作自己代理的範本：

1. <strong>定義你的黃金資料集</strong>: 編寫 5 至 10 個附有預期關鍵字的測試案例。
2. <strong>編寫系統提示</strong>: 即你想測試的代理指示。
3. <strong>執行評估</strong>: 取得基準分數。
4. <strong>反覆調整</strong>: 微調提示、重新執行並比較。
5. <strong>設定門檻</strong>: 例如：「綜合分數低於 0.75 就不要推出」。

---

### 練習 6 - 與 Zava 編輯代理模式的關聯

回顧 Zava 創意寫作工具的編輯代理 (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

這是 <strong>相同的概念</strong> ，與第 8 部分的 LLM 作評審相同，但它內嵌於正式環境的流程中，而非離線測試套件中。兩種模式都會：

- 使用模型的結構化 JSON 輸出。
- 套用系統提示中定義的質素準則。
- 作出通過/或不通過的決定。

**兩者的分別:** 編輯代理在正式環境中執行 (每次收到請求時)。評估框架則在開發期間執行 (推出前).

---

## 重點摘要

| 概念 | 重點 |
|---------|----------|
| <strong>黃金資料集</strong> | 及早整理測試案例；它們就是 AI 的迴歸測試 |
| <strong>基於規則的檢查</strong> | 快速、確定性，並能偵測明顯錯誤 (長度、關鍵字、格式) |
| **LLM 作評審** | 使用同一個本機模型進行細緻的質素評分 |
| <strong>提示比較</strong> | 使用相同測試套件測試多個版本，選出最佳版本 |
| <strong>裝置端優勢</strong> | 所有評估都在本機執行：沒有 API 費用、沒有速率限制、資料不會離開你的裝置 |
| <strong>推出前評估</strong> | 設定質素門檻，並根據評估分數決定是否推出 |

---

## 下一步

- <strong>擴大規模</strong>: 在黃金資料集中新增更多測試案例和類別。
- <strong>自動化</strong>: 將評估整合至你的 CI/CD 流程。
- <strong>進階評審</strong>: 使用較大型模型作評審，同時測試較小型模型的輸出。
- <strong>追蹤變化</strong>: 儲存評估結果，以便比較不同提示和模型版本。

---

## 下一個實驗

繼續前往 [第 9 部分：使用 Whisper 進行語音轉錄](part9-whisper-voice-transcription.md) ，探索如何使用 Foundry Local SDK 在裝置上進行語音轉文字。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->