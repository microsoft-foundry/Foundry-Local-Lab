![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 9 部分：使用 Whisper 和 Foundry Local 進行語音轉錄

> **目標:** 使用本機 Whisper 模型將音訊錄音轉成文字，然後將轉錄稿與實際說話內容進行比較。

## 概述

在先前的實驗中，您將文字傳送給聊天模型。在此實驗中，您將改用語音轉文字模型：它會接收錄音並傳回辨識出的文字。

Python、JavaScript 和 C# 範例會載入 `whisper-medium` ，透過 Foundry Local 在您的裝置上轉錄檔案。首次執行時，可能需要網際網路連線以下載 SDK 相依項目和模型。

---

## 學習目標

完成此實驗後，您將能夠：

- 說明聊天生成和語音轉文字之間的差異。
- 準備音訊模型，並以您選擇的語言執行轉錄範例。
- 將轉錄稿與原始內容進行比較，並找出辨識錯誤。
- 說明範例採用的不同長音訊處理方式。

---

## 必要條件

完成 [第 2 部分：深入了解 Foundry Local SDK](part2-foundry-local-sdk.md) 和 [第 3 部分：SDK 和 API](part3-sdk-and-apis.md)。選擇一種語言版本，並確認裝置有足夠的磁碟空間存放模型。

| 語言版本 | 執行階段 | 範例 |
|-------|---------|--------|
| Python | 符合工作坊需求的 Python 3.11–3.14 | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 或更新版本 | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **注意:** 模型的可用性、下載大小和相容硬體可能有所不同。範例會要求 `whisper-medium` 別名；SDK 會選擇可用的變體。C# 範例也會探索執行提供者，並視需要註冊提供者。

---

## 轉錄的運作方式

您可以把模型想像成一位聆聽並做筆記的人。錄音會傳入語音模型，模型則會產生文字轉錄稿。與聊天範例不同，這項工作不會從傳送給對話模型的使用者訊息開始。

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

範例會從檔案路徑建立音訊項目，並將其傳送至原生 `AudioSession`。三種範例都會要求以英文進行轉錄。C# 會在內部處理串流語音片段，然後列印每個檔案或區塊的完整轉錄稿。

| 步驟 | Python 範例 | JavaScript 範例 | C# 範例 |
|------|---------------|-------------------|-----------|
| 選取模型 | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| 準備模型 | `model.download()` 以及 `model.load()` | `model.download()` 以及 `model.load()` | `model.DownloadAsync()` 以及 `model.LoadAsync()` |
| 轉錄 | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| 讀取文字 | `transcription_text(response)` 從回應項目擷取文字 | 找出 `speechResult` 項目並讀取 `result.text` | 範例會合併 `SpeechSegmentItem.Text` 值 |

> **注意:** [Microsoft Learn 音訊指引](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) 示範原生音訊工作階段和音訊項目。Python 範例也會處理 `MessageItem` 回應中的文字。

---

## 練習 1 - 準備音訊

您可以使用自己的短 WAV 錄音，也可以產生工作坊提供的六段 Zava 錄音。產生器會使用 `pyttsx3` 以及已安裝的系統文字轉語音語音。文件中說明的 Windows 設定使用 SAPI5。產生的語音和音訊特性會因電腦而異。

在儲存庫根目錄中建立 Python 環境並產生檔案。如果您已有合適的 WAV 檔案，可以略過此步驟。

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

> **疑難排解:** 您需要可正常運作的系統語音引擎和語音。如果產生失敗，請改用自己的短 PCM WAV 檔案。產生器會略過已存在且非空的範例檔案。

檔案會寫入 `samples/audio/`:

| 檔案 | 情境 |
|------|----------|
| `zava-customer-inquiry.wav` | 詢問有關充電式電鑽的問題 |
| `zava-product-review.wav` | 室內油漆的評論 |
| `zava-support-call.wav` | 工具箱的支援請求 |
| `zava-project-planning.wav` | 規劃露臺工程 |
| `zava-workshop-setup.wav` | 描述工作坊 |
| `zava-full-project-walkthrough.wav` | 較長的裝修過程介紹 |

預期內容位於 `samples/audio/generate_samples.py`。請將其備妥，以便核對模型辨識的內容。

### 了解您的 WAV 檔案

WAV 檔案是一種音訊容器。 **PCM** 是其中一種未壓縮音訊的儲存方式。 <strong>取樣率</strong> 是每秒測量音訊的次數：16 kHz 代表每秒測量 16,000 次。 <strong>單聲道</strong> 表示只有一個音訊聲道。

若要準備初始錄音，請嘗試使用一段簡短、清晰、取樣率為 16 kHz、單聲道、16 位元 PCM 的 WAV 錄音。這是實用的測試輸入，但不保證相容性或準確度。範例不會明確對輸入重新取樣。Python 會使用標準 `wave` 模組讀取 PCM WAV 檔案。JavaScript 和 C# 會讀取 WAV 的 RIFF 區塊，以找出其格式和音訊資料，即使檔案中包含額外區塊也能處理。

您可以使用 Python 標準 `wave` 模組檢查 PCM WAV 的屬性。在儲存庫根目錄中，視需要將範例路徑替換為您的檔案：

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

相同的命令也適用於 PowerShell；請在 Python 字串中保留正斜線。16 位元取樣的寬度為兩個位元組。此檢查會回報基本屬性，但不保證模型會接受音訊或能準確轉錄。如果 `wave` 無法開啟您的錄音，請匯出相容的 PCM WAV，然後再試一次。

---

## 練習 2 - 執行範例

每個範例都接受一個檔案路徑。若未提供路徑，則會尋找所有 `zava-*.wav` 位於 `samples/audio/`的檔案。請先從短錄音開始，以便檢查結果，再嘗試較長的錄音。

### Python

在您選擇的 Python 環境中安裝必要套件，然後從儲存庫根目錄執行範例：

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

在 PowerShell 中，對應的路徑使用反斜線：

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

程式會在模型尚未快取時下載模型，接著載入模型、列印辨識出的文字，並關閉音訊工作階段。對於長度超過 30 秒的檔案，程式會建立暫存 PCM WAV 區塊並合併其轉錄稿。區塊內容管理器結束時會清除暫存目錄，並在 `finally` 區塊中卸載模型並關閉管理員。

### JavaScript

從 JavaScript 目錄安裝相依項目，然後從儲存庫根目錄執行範例：

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

在 PowerShell 中，使用相同的命令，但將 `javascript\foundry-local-whisper.mjs` 和 `samples\audio\zava-customer-inquiry.wav` 用於最後一個命令。

範例會建立 `AudioSession`，並將要求的語言設為 `"en"`，然後列印 `speechResult` 項目的文字。它會在 `finally`中處置工作階段和管理員並卸載模型；不會啟動 Web 服務。

### C#

從儲存庫根目錄執行現有專案。 `whisper` 會在專案的命令路由器中選取此練習：

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

對應的 PowerShell 路徑如下：

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

範例會建立原生 `AudioSession`，並透過 `"en"` 將語言設為 `RequestOptions`，同時啟用串流。它會收集 `SpeechSegmentItem` 文字，然後列印轉錄稿。成功處理後會處置工作階段並卸載模型。

> **疑難排解:** 如果目錄中沒有模型，或模型無法載入，請檢查您的裝置、執行階段、磁碟空間和 Foundry Local 安裝狀態。首次下載模型可能需要數分鐘。

---

## 練習 3 - 追蹤程式碼

現在，追蹤錄音從選取模型到產生轉錄稿的流程。以下程式碼片段摘錄自現有範例，並非獨立程式；請執行練習 2 中的檔案，以包含其設定和清理步驟。

### 先選取模型

在 Python 中，別名是用來在目錄中尋找模型的易記名稱：

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

完整範例會檢查模型是否不存在，並視需要下載和載入模型。完成準備後，音訊工作階段即可使用該模型。

### 新增要求

Python 範例會將錄音或區塊表示為音訊項目。此程式碼片段使用選取的 `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` 來指定要轉錄的檔案。完整範例會如下一節所示，使用內容管理器建立並關閉要求。

### 處理要求

工作階段負責轉錄作業。 `audio_chunks()` 內容管理器會針對短檔案提供原始路徑，或針對較長檔案提供暫存區塊路徑；要求和回應的內容管理器會在使用後釋放資源：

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

工作階段選項會要求以英文轉錄。此輔助函式會使用 `wave` 讀取 WAV 音訊影格，並在內容管理器結束時清除暫存目錄，即使發生例外狀況也不例外。範例的 `transcription_text()` 輔助函式會合併來自 `SpeechResultItem` 和 `TextItem` 回應的文字，以及 `TextItem` 內的部分內容。若未傳回任何轉錄文字項目，則會引發錯誤。 `MessageItem`。

### 比較 JavaScript 工作階段

JavaScript 範例也會使用原生工作階段。此程式碼片段假設已匯入 `AudioSession`, `Request`和 `Item` ，且模型已載入：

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

會 `audioPath` 指向原始短 WAV 檔案，或較長錄音的其中一個暫存區塊。完整範例會建立一個工作階段，並針對每個檔案或區塊重複使用。

### 比較 C# 工作階段

C# 範例也會使用原生工作階段，但會要求串流結果。其輔助函式會將每個片段收集到轉錄稿中，而非在片段到達時立即列印。此程式碼片段假設工作階段已建立並啟用串流：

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

完整的輔助函式會傳回 `transcript.ToString()`。處置回應項目、最終回應和工作階段即可釋放其資源。

---

## 練習 4 - 比較短錄音和長錄音

先將短錄音的轉錄稿與產生器中的文字進行比較。請特別留意產品名稱、數字和技術詞彙。模型輸出可能有所不同，因此看似合理的轉錄稿不一定正確。

在 Windows x64 環境中使用 JavaScript SDK 2.5.0 進行測試時，短錄音產生了文字，但產品名稱辨識錯誤；未傳回音訊長度。範例列印的經過時間是處理時間，而非錄音長度。

接著試試較長的錄音，並記下各實作方式的差異：

| 語言版本 | 儲存庫中的長音訊處理方式 |
|-------|---------------------------------------|
| Python | 使用 `wave` 讀取 PCM WAV 音訊影格，對於長度超過 30 秒的檔案建立暫存區塊，並合併其轉錄稿。 |
| JavaScript | 找出 PCM WAV 中的格式和資料區塊，對於長度超過 30 秒的檔案建立暫存區塊，並合併其轉錄稿。 |
| C# | 找出 PCM WAV 中的格式和資料區塊，並使用暫存的 30 秒區塊，再合併結果。 |

> **重要:** 分塊處理不保證能取得完整轉錄稿。在 Windows x64 測試中，Python 和 JavaScript 的 `whisper-medium` 範例處理到長錄音結尾，但省略了其中大量內容。以 15 秒為單位進行比較時，該錄音的內容辨識較完整，但另外兩段錄音漏掉的詞更多。請將整份轉錄稿與原始內容核對，而不只是檢查開頭和結尾。結果可能因模型和裝置而異。

JavaScript 和 C# 的分塊處理器支援使用 8、16、24 或 32 位元取樣的未壓縮 PCM WAV 檔案；格式錯誤或不受支援的檔案會遭到拒絕。此儲存庫中的範例並未證實支援壓縮音訊、MP3 或 M4A。所有三種範例都會在處理後清除暫存區塊檔案，即使轉錄失敗也一樣。請只處理您獲授權使用的錄音。

### 試用批次範例

短檔案順利執行後，請執行您選擇的範例， <strong>不提供檔案引數</strong> 並從儲存庫根目錄執行。範例會尋找每個 `zava-*.wav` 檔案，包括存在時的較長過程介紹：

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

在 PowerShell 中，請使用 `python python\foundry-local-whisper.py` 或 `node javascript\foundry-local-whisper.mjs`；C# 命令則相同。這些命令可能需要相當長的時間：只執行您想探索的語言版本。

### 比較您聽到的內容

1. 選擇一段短錄音，並在 `text` 中找出其 `samples/audio/generate_samples.py`。聆聽錄音時，閱讀原始文字。
2. 將逐字稿與該文字比較。記下一個模型正確辨識的產品名稱、數字或技術術語，以及一個辨識錯誤的項目。如果沒有錯誤，請嘗試不同的錄音。
3. 如果你已設定另一個語言軌，請使用 **相同的 WAV 檔** 執行，並比較遺漏內容與措辭。差異可能來自請求路徑或模型變體；這是觀察練習，而非等同性測試。
4. 也可以明確地使用 `zava-full-project-walkthrough.wav` 進行轉錄。請留意所選音軌中的區塊訊息，然後對照原始錄音檢查開頭、看似分界處的位置，以及結尾。如果處理失敗，請停止並調查原因；成功產生輸出並不代表內容已完整涵蓋。

> **提示:** 區塊是錄音中的一小段。這三個範例都會以固定的 30 秒為界切分較長的音訊，而不是依照句子分界，因此分割處附近的字詞或上下文可能會遺失或改變。

### 思考問題

1. 模型聽錯了哪些字詞？你可以如何確認？
2. 句子跨越區塊分界時，哪些資訊可能會遺失？
3. 逐字稿在分享前為什麼可能需要人工審閱？

---

## 練習 5 - 實驗與疑難排解

試著對輸入做小幅修改，並觀察結果。在安靜的環境中清楚說話，並使用較短的錄音，會更容易判斷整個流程是否正常運作。

1. **錄製一個短句:** 使用你慣用的錄音工具儲存 PCM WAV，依照練習 1 的方式檢查其屬性，並將檔案路徑傳給其中一個範例。將逐字稿與你說的句子比較。
2. **更換主題:** 試試不同的 Zava 範例，或使用你有權使用的錄音。檢查名稱和數字是否能可靠地辨識。
3. **在聊天任務中使用文字:** 檢查逐字稿並修正錯誤後，將其中一小段貼到第 3 部分的聊天範例，並要求產生摘要。將摘要與逐字稿比較；摘要可能會引入其他錯誤。

如果結果不如預期，請根據症狀縮小範圍，判斷下一步該檢查什麼：

| 症狀 | 檢查項目 |
|---------|---------------|
| 找不到檔案或沒有範例 | 請從儲存庫根目錄執行、檢查路徑和副檔名，或在練習 1 中產生範例 WAV 檔。 |
| 模型下載或載入失敗 | 檢查初次下載時的網路連線、可用磁碟空間、執行階段版本，以及裝置支援情況。# 輸出也會回報執行提供者的設定狀態。 |
| 無法讀取或分塊 WAV | 檢查其格式與長度；請匯出未壓縮的 PCM WAV，然後再試一次。 |
| 逐字稿為空或不準確 | 試著使用簡短、清楚的英文錄音，檢查語言設定，並與原始內容比較。如果回應中沒有轉錄文字項目，Python 會回報錯誤。 |
| 長篇輸出似乎不完整 | 將完整逐字稿與來源比較。試著使用較短的錄音，或手動準備較短的片段，並同樣檢查這些結果；較短的片段不保證內容完整。 |

---

## 重點整理

你已將文字提示改為音訊輸入，同時維持在本機執行推論。模型目錄仍可協助尋找及載入模型，但轉錄會使用音訊專用 API。

儲存庫中的範例使用不同的音訊請求路徑，也採用不同的長檔案處理方式。請比較它們的結果，不要假設準確度或涵蓋範圍相同。

| 概念 | 注意事項 |
|---------|------------------|
| 模型準備 | 選取模型；如有需要，請下載並載入 `whisper-medium`. |
| 語言 | 三個範例都會指定英文。務必審閱輸出。 |
| 音訊處理 | 三個範例都會將較長的 PCM WAV 檔分塊；Python 使用 `wave`，而 JavaScript 和 C# 會定位 RIFF 格式與資料區塊。 |
| 驗證 | 尚未確認長音訊處理的一致性或轉錄準確度。 |

---

## 資源

- [Microsoft Learn：使用 Foundry Local 轉錄音訊檔案](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn：與推論 SDK 整合](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## 下一步

繼續前往 [第 10 部分：使用自訂或 Hugging Face 模型](part10-custom-models.md) 探索如何將其他模型匯入 Foundry Local。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->