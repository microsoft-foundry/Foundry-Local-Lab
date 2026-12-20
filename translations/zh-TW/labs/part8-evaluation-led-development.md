![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 8 部分：以評估為導向的 Foundry Local 開發

> **目標:** 建立評估架構，有系統地測試並評分 AI 代理程式；使用相同的本機模型，分別作為受測代理程式與評審，讓您在正式推出前能放心地反覆調整提示。

## 為什麼要以評估為導向開發？

建置 AI 代理程式時，「看起來好像沒問題」並不足夠。 <strong>以評估為導向的開發</strong> 將代理程式的輸出視同程式碼：先撰寫測試、衡量品質，並且只在分數達到門檻時才推出。

在 Zava Creative Writer (第 7 部分)中， **Editor 代理程式** 已經扮演輕量評估器的角色；它會判斷要 ACCEPT 或 REVISE。本實驗將這種模式正式化為可重複使用的評估架構，讓您能套用至任何代理程式或管線。

| 問題 | 解決方案 |
|---------|----------|
| 提示變更悄悄降低品質 | <strong>黃金資料集</strong> 可偵測退化 |
| 「只在一個範例上有效」的偏誤 | <strong>多個測試案例</strong> 可揭露邊界情況 |
| 主觀的品質評估 | **規則式檢查 + LLM 擔任評審** 可提供數據 |
| 無法比較不同提示版本 | <strong>並排執行評估</strong> 並彙整分數 |

---

## 重要概念

### 1. 黃金資料集

黃金資料集 <strong>黃金資料集</strong> 是經過挑選、具有已知預期輸出的測試案例集合。每個測試案例包含：

- <strong>輸入</strong>: 要傳送給代理程式的提示或問題
- <strong>預期輸出</strong>: 正確或高品質的回應應包含的內容 (關鍵字、結構、事實)
- <strong>類別</strong>: 用於報告的分組 (例如「事實正確性」、「語氣」、「完整性」)

### 2. 規則式檢查

快速且具確定性的檢查，不需要 LLM：

| 檢查項目 | 測試內容 |
|-------|--------------|
| <strong>長度限制</strong> | 回應不能太短 (敷衍) 也不能太長 (冗長) |
| <strong>必要關鍵字</strong> | 回應中提及預期的詞語或實體 |
| <strong>格式驗證</strong> | JSON 可解析，且包含 Markdown 標題 |
| <strong>禁止內容</strong> | 不得捏造品牌名稱，也不得提及競爭對手 |

### 3. LLM 擔任評審

使用 <strong>相同的本機模型</strong> 為自己的輸出評分 (或為不同提示版本的輸出評分)。評審會收到：

- 原始問題
- 代理程式的回應
- 評分標準

並回傳結構化分數。這與第 7 部分的 Editor 模式相似，但會有系統地套用至整套測試案例。

### 4. 評估驅動的反覆調整循環

![評估驅動的反覆調整循環](../../../images/eval-loop-flowchart.svg)

---

## 先決條件

| 需求 | 詳細資訊 |
|-------------|---------|
| **Foundry Local SDK** | 範例會下載 `phi-3.5-mini` 若尚未快取；因此首次執行時，請確保可連上網際網路並有足夠的磁碟空間。 |
| <strong>支援的平台</strong> | Windows 11，版本 24H2 (組建 26100) 或更新版本；SDK 也支援在受支援的架構上執行 macOS 和 Linux。請參閱 [Foundry Local SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 以取得平台詳細資訊。 |
| <strong>語言執行環境</strong> | 請使用所選路線的執行環境： **Python 3.11–3.14**, **Node.js 22 或更新版本**, 或使用 **.NET 10 SDK**. |
| <strong>已完成</strong> | [第 5 部分：單一代理程式](part5-single-agents.md) 和 [第 6 部分：多代理程式工作流程](part6-multi-agent-workflows.md) |

---

## 實驗練習

### 練習 1 - 執行評估架構

本工作坊包含完整的評估範例，會使用與 Zava DIY 相關問題組成的黃金資料集，測試 Foundry Local 代理程式。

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
3. 針對每個測試案例執行兩個提示版本
4. 使用 <strong>規則式檢查</strong> (長度、關鍵字、格式)
5. 為每個回應評分，使用 **LLM 擔任評審** (由相同模型為品質評分，範圍為 1 到 5)
6. 列印評分卡，比較兩個提示版本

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

**相同的評估管線:** 黃金資料集、雙提示執行、規則式 + LLM 評分、評分卡。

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

**相同的評估管線:** 黃金資料集、雙提示執行、規則式 + LLM 評分、評分卡。

</details>

---

### 練習 2 - 了解黃金資料集

檢視評估範例中定義的測試案例。每個測試案例都包含：

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**思考問題:**
1. 為什麼預期值使用 <strong>關鍵字</strong> 而不是完整句子？
2. 要有多少個測試案例，評估結果才可靠？
3. 您會為自己的應用程式新增哪些類別？

---

### 練習 3 - 了解規則式評分與 LLM 擔任評審評分

評估架構使用 <strong>兩個評分層</strong>:

#### 規則式檢查 (快速且具確定性)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM 擔任評審 (細緻且具質化判斷)

相同的本機模型會依照結構化評分規準擔任評審：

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
1. 什麼情況下，您會比起 LLM 擔任評審，更信任規則式檢查？
2. 模型能可靠地評判自己的輸出嗎？有哪些限制？
3. 這與第 7 部分的 Editor 代理程式模式有何異同？

---

### 練習 4 - 比較提示版本

範例會使用 <strong>兩個提示版本</strong> 測試相同的案例：

| 版本 | 系統提示風格 |
|---------|-------------------|
| <strong>基準版</strong> | 通用：「你是一位樂於助人的助理」 |
| <strong>專門版</strong> | 詳細：「你是 Zava DIY 專家，會推薦特定產品並提供逐步指引」 |

執行後，您會看到類似以下的評分卡：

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

這些數字僅供說明，並非預期結果。如果評審回傳 1 到 5 的 JSON 數字，而不是要求的物件，範例會記錄分數但不包含推理內容。如果回應不是 JSON，但包含一個有標籤的分數，或第一行是分數，範例也會加以標記。其他無效回應則會停止評估，而非捏造分數。一次成功完成的執行，不代表之後的執行也一定能完成或產生相同分數。分數並不能證明事實正確性，因此請檢視回應，並與可信賴的參考資料比對。

**練習:**
1. 執行評估，並記下各版本的分數
2. 修改專門版提示，讓內容更具體。分數有提升嗎？
3. 新增第三個提示版本，並比較三者。
4. 嘗試更改模型別名 (例如 `phi-4-mini` 與 `phi-3.5-mini`) 並比較結果。

---

### 練習 5 - 將評估套用至自己的代理程式

將評估架構做為範本，套用至自己的代理程式：

1. <strong>定義黃金資料集</strong>: 撰寫 5 到 10 個含有預期關鍵字的測試案例。
2. <strong>撰寫系統提示</strong>: 也就是您想要測試的代理程式指示。
3. <strong>執行評估</strong>: 取得基準分數。
4. <strong>反覆調整</strong>: 微調提示、重新執行並比較結果。
5. <strong>設定門檻</strong>: 例如：「綜合分數低於 0.75 就不要推出」。

---

### 練習 6 - 與 Zava Editor 模式的關聯

回顧 Zava Creative Writer 的 Editor 代理程式 (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

這是 <strong>相同的概念</strong> 與第 8 部分的 LLM 擔任評審相同，但整合在正式環境的管線中，而非離線測試套件中。兩種模式都會：

- 使用模型輸出的結構化 JSON。
- 套用系統提示中定義的品質標準。
- 做出通過/或失敗的判斷。

**差異在於:** Editor 會在正式環境中執行 (並處理每個要求)。評估架構則在開發期間執行 (並在推出前完成).

---

## 重點整理

| 概念 | 重點 |
|---------|----------|
| <strong>黃金資料集</strong> | 及早整理測試案例；它們就是 AI 的迴歸測試 |
| <strong>規則式檢查</strong> | 快速、具確定性，且能偵測明顯錯誤 (長度、關鍵字、格式) |
| **LLM 擔任評審** | 使用相同的本機模型進行細緻的品質評分 |
| <strong>提示比較</strong> | 使用相同的測試套件執行多個版本，選出最佳版本 |
| <strong>裝置端優勢</strong> | 所有評估都在本機執行：無 API 費用、無速率限制，資料也不會離開您的電腦 |
| <strong>推出前先評估</strong> | 設定品質門檻，並依評估分數決定是否發行 |

---

## 後續步驟

- <strong>擴大規模</strong>: 在黃金資料集中新增更多測試案例和類別。
- <strong>自動化</strong>: 將評估整合至 CI/CD 管線。
- <strong>進階評審</strong>: 使用較大型模型擔任評審，同時測試較小模型的輸出。
- <strong>持續追蹤</strong>: 儲存評估結果，以比較不同提示和模型版本。

---

## 下一個實驗

繼續前往 [第 9 部分：使用 Whisper 進行語音轉錄](part9-whisper-voice-transcription.md) 探索如何使用 Foundry Local SDK 在裝置上進行語音轉文字。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->