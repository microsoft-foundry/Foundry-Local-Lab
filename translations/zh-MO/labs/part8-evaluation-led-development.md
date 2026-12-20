![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 8 部分：以評估為先的 Foundry Local 開發

> **目標:** 建立評估框架，以系統化方式測試及評分 AI 代理，並以同一個本機模型分別作為受測代理及評審，讓你能在正式推出前放心地反覆調整提示。

## 為甚麼要以評估為先進行開發？

建立 AI 代理時，單憑「看起來還不錯」並不足夠。 <strong>以評估為先的開發</strong> 會像對待程式碼一樣對待代理輸出：先編寫測試、衡量質素，只有分數達到門檻才會推出。

在 Zava Creative Writer (第 7 部分)中， **Editor 代理** 已經扮演輕量評估器的角色，決定接受或修訂。這個實驗室會將此模式正式化為可重複使用的評估框架，供你套用到任何代理或流程。

| 問題 | 解決方案 |
|---------|----------|
| 提示變更會在不知不覺間損害質素 | <strong>黃金資料集</strong> 可偵測退步 |
| 「在一個範例中可行」的偏差 | <strong>多個測試案例</strong> 可揭示邊界情況 |
| 主觀的質素評估 | **以規則為本及 LLM 作評審的評分** 可提供數值 |
| 無法比較不同提示版本 | <strong>並排執行評估</strong> 並彙總分數 |

---

## 核心概念

### 1. 黃金資料集

黃金資料集 <strong>黃金資料集</strong> 是經整理的測試案例集合，每個案例都有已知的預期輸出。每個測試案例包括：

- <strong>輸入</strong>: 要傳送給代理的提示或問題
- <strong>預期輸出</strong>: 正確或高質素的回應應包含的內容 (關鍵字、結構、事實)
- <strong>類別</strong>: 用於報告的分組 (例如「事實準確度」、「語氣」、「完整性」)

### 2. 以規則為本的檢查

快速、確定性且毋須 LLM 的檢查：

| 檢查項目 | 測試內容 |
|-------|--------------|
| <strong>長度範圍</strong> | 回應不會太短 (敷衍) 或太長 (冗長離題) |
| <strong>必要關鍵字</strong> | 回應提及預期的詞語或實體 |
| <strong>格式驗證</strong> | JSON 可解析，且有 Markdown 標題 |
| <strong>禁止內容</strong> | 不得捏造品牌名稱或提及競爭對手 |

### 3. LLM 作評審

使用 <strong>同一個本機模型</strong> 為其自身輸出評分 (或為不同提示版本的輸出評分)。評審會收到：

- 原始問題
- 代理的回應
- 評分準則

然後回傳結構化分數。這與第 7 部分的 Editor 模式相似，但會有系統地套用到整套測試。

### 4. 以評估為導向的迭代循環

![以評估為導向的迭代循環](../../../images/eval-loop-flowchart.svg)

---

## 先決條件

| 要求 | 詳情 |
|-------------|---------|
| **Foundry Local SDK** | 範例會直接使用 SDK；安裝 Foundry Local CLI 並非必要。如模型尚未快取，範例會下載 `phi-3.5-mini` 模型，因此首次執行時請確保可連接互聯網並有足夠磁碟空間。 |
| <strong>支援的平台</strong> | Windows 11 24H2 版本 (組建 26100) 或更新版本；SDK 亦支援架構相容的 macOS 及 Linux。平台詳情請參閱 [Foundry Local SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 。 |
| <strong>語言執行環境</strong> | 請使用所選學習路徑的執行環境： **Python 3.11–3.14**, **Node.js 22 或更新版本**, 或 **.NET 10 SDK**. |
| <strong>已完成</strong> | [第 5 部分：單一代理](part5-single-agents.md) 及 [第 6 部分：多代理工作流程](part6-multi-agent-workflows.md) |

---

## 實驗室練習

### 練習 1 - 執行評估框架

工作坊包含完整的評估範例，會以 Zava DIY 相關問題的黃金資料集測試 Foundry Local 代理。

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
1. 連接 Foundry Local 並載入模型
2. 定義包含 5 個測試案例的黃金資料集 (Zava 產品問題)
3. 以兩個提示版本測試每個案例
4. 使用以下方式為每個回應評分： <strong>以規則為本的檢查</strong> (長度、關鍵字、格式)
5. 使用以下方式為每個回應評分： **LLM 作評審** (同一模型為質素評分，範圍為 1 至 5)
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

**相同的評估流程:** 黃金資料集、雙提示執行、以規則為本及 LLM 評分、評分表。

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

**相同的評估流程:** 黃金資料集、雙提示執行、以規則為本及 LLM 評分、評分表。

</details>

---

### 練習 2 - 了解黃金資料集

檢視評估範例中定義的測試案例。每個測試案例都有：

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
3. 你會為自己的應用程式加入哪些類別？

---

### 練習 3 - 了解以規則為本的評分與 LLM 作評審的評分

評估框架使用 <strong>兩個評分層</strong>:

#### 以規則為本的檢查 (快速、確定性)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM 作評審 (細緻、定性)

同一個本機模型會根據結構化評分準則擔任評審：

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
1. 甚麼情況下，你會較信任以規則為本的檢查，而非 LLM 作評審？
2. 模型能否可靠地評判自身輸出？有甚麼限制？
3. 這與第 7 部分的 Editor 代理模式有何比較？

---

### 練習 4 - 比較提示版本

範例會以 <strong>兩個提示版本</strong> 測試相同的案例：

| 版本 | 系統提示風格 |
|---------|-------------------|
| <strong>基準</strong> | 通用：「你是一個樂於助人的助手」 |
| <strong>專門化</strong> | 詳細：「你是一位 Zava DIY 專家，會推薦具體產品並提供逐步指引」 |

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

以下數值僅作示例，並非預期結果。如果評審回傳 1 至 5 的 JSON 數字，而非所要求的物件，範例會記錄分數而不附上推理。若回應不是 JSON，但包含一個有標籤的分數，或在首行提供分數，範例亦會作出標記。其他無效回應會令評估停止，而不會捏造分數。一次成功完成的執行，不代表之後的執行必定能完成或得出相同分數。分數並不能證明事實準確性，因此請檢查回應，並與可信的參考資料比較。

**練習:**
1. 執行評估並記下每個版本的分數
2. 修改專門化提示，令其更具體。分數有改善嗎？
3. 加入第三個提示版本，並比較三個版本。
4. 嘗試更改模型別名 (例如 `phi-4-mini` 與 `phi-3.5-mini`) 並比較結果。

---

### 練習 5 - 將評估套用到自己的代理

將評估框架作為範本，套用到自己的代理：

1. <strong>定義黃金資料集</strong>: 撰寫 5 至 10 個包含預期關鍵字的測試案例。
2. <strong>撰寫系統提示</strong>: 即你想測試的代理指示。
3. <strong>執行評估</strong>: 取得基準分數。
4. <strong>反覆改進</strong>: 微調提示、重新執行並比較。
5. <strong>設定門檻</strong>: 例如「綜合分數低於 0.75 就不予推出」。

---

### 練習 6 - 聯繫 Zava Editor 模式

回顧 Zava Creative Writer 的 Editor 代理 (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

這與第 8 部分中 LLM 作評審的方式是 <strong>相同概念</strong> 但它嵌入正式運作流程，而非離線測試套件。兩種模式都會：

- 使用模型的結構化 JSON 輸出。
- 套用系統提示中定義的質素準則。
- 作出通過/／不通過的判斷。

**兩者的分別:** 編輯器在正式環境中執行 (並處理每個請求)。評估框架則在開發期間執行， (在推出前).

---

## 重要摘要

| 概念 | 要點 |
|---------|----------|
| <strong>黃金資料集</strong> | 及早整理測試案例；它們就是 AI 的迴歸測試 |
| <strong>以規則為本的檢查</strong> | 快速、確定性，並能捕捉明顯錯誤 (長度、關鍵字、格式) |
| **LLM 作評審** | 使用同一個本機模型進行細緻的質素評分 |
| <strong>提示比較</strong> | 以同一套測試比較多個版本，選出最佳版本 |
| <strong>裝置端優勢</strong> | 所有評估都在本機執行：無 API 費用、無速率限制，資料不會離開你的電腦 |
| <strong>推出前先評估</strong> | 設定質素門檻，並以評估分數作為發布條件 |

---

## 下一步

- <strong>擴大規模</strong>: 為黃金資料集加入更多測試案例及類別。
- <strong>自動化</strong>: 將評估整合到 CI/／CD 流程中。
- <strong>進階評審</strong>: 測試較小模型的輸出時，使用較大的模型作評審。
- <strong>持續追蹤</strong>: 儲存評估結果，以便比較不同提示及模型版本。

---

## 下一個實驗室

繼續前往 [第 9 部分：使用 Whisper 進行語音轉錄](part9-whisper-voice-transcription.md) ，探索如何使用 Foundry Local SDK 在裝置端進行語音轉文字。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->