![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 9 部分：使用 Whisper 和 Foundry Local 進行語音轉錄

> **目標:** 使用本機 Whisper 模型將錄音轉換成文字，然後比較轉錄文字與實際說話內容。

## 概覽

在之前的實驗中，你將文字傳送至聊天模型。在這裏，你會改用語音轉文字模型：它會接收錄音並傳回辨識到的字詞。

Python、JavaScript 和 C# 範例會透過 Foundry Local 載入 `whisper-medium` ，並在你的裝置上轉錄檔案。首次執行時，可能需要連接互聯網以下載 SDK 相依項目和模型。

---

## 學習目標

完成本實驗後，你將能夠：

- 解釋聊天生成與語音轉文字之間的分別。
- 準備音訊模型，並使用你選擇的語言執行轉錄範例。
- 比較轉錄文字與來源內容，並找出辨識錯誤。
- 描述範例使用的不同長音訊處理方法。

---

## 先決條件

完成 [第 2 部分：深入了解 Foundry Local SDK](part2-foundry-local-sdk.md) 及 [第 3 部分：SDK 和 API](part3-sdk-and-apis.md)。選擇一種語言版本，並確保裝置有足夠的磁碟空間存放模型。

| 版本 | 執行階段 | 範例 |
|-------|---------|--------|
| Python | 符合工作坊要求的 Python 3.11–3.14 | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 或更新版本 | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **注意:** 模型是否可用、下載大小和相容硬件可能有所不同。範例會要求使用 `whisper-medium` 別名；SDK 會選擇可用的變體。C# 範例亦會探索並在需要時註冊執行提供者。

---

## 轉錄的運作方式

你可以把模型想像成一位聽眾，正在記錄筆記。錄音會輸入語音模型，模型再產生文字轉錄。與聊天範例不同，這項工作不會從傳送給對話模型的使用者訊息開始。

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

範例會根據檔案路徑建立音訊項目，並將其傳送至原生 `AudioSession`。三個範例都會要求轉錄英文。C# 會在內部處理串流語音片段，然後為每個檔案或區塊列印完成的轉錄文字。

| 步驟 | Python 範例 | JavaScript 範例 | C# 範例 |
|------|---------------|-------------------|-----------|
| 選取模型 | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| 準備模型 | `model.download()` 並 `model.load()` | `model.download()` 並 `model.load()` | `model.DownloadAsync()` 並 `model.LoadAsync()` |
| 進行轉錄 | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| 讀取文字 | `transcription_text(response)` 從回應項目擷取文字 | 尋找 `speechResult` 項目並讀取 `result.text` | 範例會合併 `SpeechSegmentItem.Text` 值 |

> **注意:** [Microsoft Learn 音訊指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) 示範原生音訊工作階段和音訊項目。Python 範例亦會處理 `MessageItem` 回應中的文字。

---

## 練習 1 - 準備音訊

你可以使用自己的短 WAV 錄音，或產生工作坊的六段 Zava 錄音。產生器會使用 `pyttsx3` 和已安裝的系統文字轉語音語音；其 Windows 設定文件使用 SAPI5。產生的語音和音訊特性取決於裝置。

在存放庫根目錄建立 Python 環境並產生檔案。如果你已有合適的 WAV 檔案，可以略過此步驟。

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

> **疑難排解:** 你需要可正常運作的系統語音引擎和語音。如果產生失敗，請改用自己的短 PCM WAV 檔案。產生器會略過現有且非空白的範例檔案。

檔案會寫入 `samples/audio/`:

| 檔案 | 情境 |
|------|----------|
| `zava-customer-inquiry.wav` | 詢問有關無線電鑽的問題 |
| `zava-product-review.wav` | 室內牆漆的評價 |
| `zava-support-call.wav` | 有關工具箱的支援請求 |
| `zava-project-planning.wav` | 規劃木平台工程 |
| `zava-workshop-setup.wav` | 描述工作坊 |
| `zava-full-project-walkthrough.wav` | 較長的裝修導覽 |

預期的文字位於 `samples/audio/generate_samples.py`。請留意這些文字，以便檢查模型聽到的內容。

### 了解 WAV 檔案

WAV 檔案是音訊容器。 **PCM** 是其中一種未壓縮聲音的儲存方式。 <strong>取樣率</strong> 是每秒進行的聲音測量次數：16 kHz 代表每秒測量 16,000 次。 <strong>單聲道</strong> 代表只有一個音訊聲道。

作為起始錄音，請嘗試使用簡短、清晰、16 kHz、單聲道、16 位元 PCM WAV。這是實際測試輸入，並不保證相容或準確。範例不會明確重新取樣你的輸入。Python 會使用標準 `wave` 模組讀取 PCM WAV 檔案。JavaScript 和 C# 會讀取 WAV 的 RIFF 區塊，以尋找其格式和音訊資料，即使檔案中存在額外區塊亦可。

你可以使用 Python 標準 `wave` 模組檢查 PCM WAV 的屬性。在存放庫根目錄執行以下命令，如有需要，請以你的檔案取代範例路徑：

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

在 PowerShell 中亦可使用相同命令；請在 Python 字串中保留正斜線。16 位元樣本的寬度為兩個位元組。此檢查會回報基本屬性，但不保證模型會接受音訊或準確轉錄。如果 `wave` 無法開啟你的錄音，請匯出相容的 PCM WAV 並再試一次。

---

## 練習 2 - 執行範例

每個範例都接受一個檔案路徑。如果沒有提供路徑，它會尋找所有 `zava-*.wav` 中的檔案 `samples/audio/`。請先使用短錄音，以便檢查結果，然後再嘗試較長的錄音。

### Python

在你選擇的 Python 環境中安裝所需套件，然後在存放庫根目錄執行範例：

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

在 PowerShell 中，對應的路徑會使用反斜線：

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

程式會在模型尚未快取時下載模型，載入模型、列印辨識到的文字，然後關閉音訊工作階段。對於長於 30 秒的檔案，程式會建立暫存 PCM WAV 區塊並合併其轉錄文字。區塊內容管理器結束時會清理暫存目錄，並在 `finally` 區塊中卸載模型和關閉管理員。

### JavaScript

在 JavaScript 目錄安裝相依項目，然後在存放庫根目錄執行範例：

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

在 PowerShell 中，使用相同命令並將 `javascript\foundry-local-whisper.mjs` 和 `samples\audio\zava-customer-inquiry.wav` 放在最後一個命令中。

範例會建立 `AudioSession`，將請求語言設為 `"en"`，並列印 `speechResult` 項目的文字。它會在 `finally`中處置工作階段和管理員，並卸載模型；它不會啟動網絡服務。

### C#

在存放庫根目錄執行現有專案。 `whisper` 會在專案的命令路由器中選取此練習：

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

對應的 PowerShell 路徑為：

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

範例會建立原生 `AudioSession`，並透過 `"en"` 將語言設為 `RequestOptions`，以及啟用串流。它會收集 `SpeechSegmentItem` 文字，然後列印轉錄內容。成功處理後，工作階段會被處置，模型亦會卸載。

> **疑難排解:** 如果目錄中找不到模型或無法載入模型，請檢查你的裝置、執行階段、磁碟空間和 Foundry Local 安裝。首次下載模型可能需要幾分鐘。

---

## 練習 3 - 追蹤程式碼

現在跟隨錄音從選取模型到產生轉錄文字的流程。以下程式碼片段摘自現有範例，並非獨立程式；請執行練習 2 中的檔案，以包含其設定和清理程序。

### 先選取模型

在 Python 中，別名是用來在目錄中尋找模型的易記名稱：

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

完整範例會檢查模型是否缺失，並在需要時下載和載入模型。完成準備後，音訊工作階段便可使用該模型。

### 新增請求

Python 範例會將錄音或區塊表示為音訊項目。此程式碼片段使用已選取的 `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` 用來指定要轉錄的檔案。如下所示，完整範例會在內容管理器中建立和關閉請求。

### 處理請求

工作階段負責轉錄操作。 `audio_chunks()` 內容管理器會針對短檔案提供原始路徑，或針對較長檔案提供暫存區塊路徑；使用後，請求和回應內容管理器會釋放其資源：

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

工作階段選項會要求轉錄英文。輔助程式會使用 `wave` 讀取 WAV 音訊影格，並在內容管理器結束時清理暫存目錄，即使發生例外亦會如此。範例的 `transcription_text()` 輔助程式會合併來自 `SpeechResultItem` 及 `TextItem` 回應的文字，以及 `TextItem` 內的部分內容 `MessageItem`。如果沒有傳回轉錄文字項目，程式就會引發錯誤。

### 比較 JavaScript 工作階段

JavaScript 範例亦會使用原生工作階段。此程式碼片段假設 `AudioSession`, `Request`和 `Item` 已匯入，且模型已載入：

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

會 `audioPath` 指向原始短 WAV 檔案，或較長錄音的其中一個暫存區塊。完整範例會建立一個工作階段，並為每個檔案或區塊重複使用。

### 比較 C# 工作階段

C# 範例亦會使用原生工作階段，但會要求串流結果。其輔助程式會將每個片段收集到轉錄文字中，而非在片段抵達時逐一列印。此程式碼片段假設工作階段已建立並啟用串流：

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

完整的輔助程式會傳回 `transcript.ToString()`。處置回應項目、最終回應和工作階段會釋放其資源。

---

## 練習 4 - 比較短錄音和長錄音

首先比較短錄音的轉錄文字與產生器中的文字。特別留意產品名稱、數字和專業術語。模型輸出可能有所不同，因此看似合理的轉錄文字不一定正確。

在 Windows x64 上使用 JavaScript SDK 2.5.0 進行測試時，短錄音有產生文字，但產品名稱辨識錯誤；沒有傳回音訊時長。範例列印的經過時間是處理時間，而非錄音時長。

然後嘗試較長的錄音，並留意各種實作之間的差異：

| 版本 | 存放庫中的長音訊處理方法 |
|-------|---------------------------------------|
| Python | 使用 `wave` 讀取 PCM WAV 音訊影格，為長於 30 秒的檔案寫入暫存區塊，並合併其轉錄文字。 |
| JavaScript | 在 PCM WAV 中尋找格式和資料區塊，為長於 30 秒的檔案寫入暫存區塊，並合併其轉錄文字。 |
| C# | 在 PCM WAV 中尋找格式和資料區塊，並使用 30 秒的暫存區塊，再合併結果。 |

> **重要:** 分塊並不保證能產生完整轉錄文字。在 Windows x64 測試中，Python 和 JavaScript `whisper-medium` 範例雖然處理到長錄音的結尾，卻遺漏了當中的大量內容。使用 15 秒區塊進行比較時，錄音內容中有更多部分被轉錄出來，但另外兩段錄音則有更多字詞被遺漏。請對照來源檢查整份轉錄文字，不要只看開頭和結尾。結果可能因模型和裝置而異。

JavaScript 和 C# 分塊程式支援使用 8、16、24 或 32 位元樣本的未壓縮 PCM WAV 檔案；程式會拒絕格式錯誤或不支援的格式。這些存放庫範例並未證明支援壓縮音訊、MP3 和 M4A。三個範例都會在處理後清理暫存區塊檔案，即使轉錄失敗亦會如此。請只處理你獲授權使用的錄音。

### 試用批次範例

短檔案可正常運作後，請在存放庫根目錄執行你選擇的範例 <strong>而不提供檔案引數</strong> 。範例會找出每個 `zava-*.wav` 檔案，包括較長的導覽錄音（如有）：

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

在 PowerShell 中，使用 `python python\foundry-local-whisper.py` 或 `node javascript\foundry-local-whisper.mjs`；C# 命令則相同。這些命令可能需要相當長時間才能完成：只執行你想探索的版本。

### 比較你聽到的內容

1. 選取一段短錄音，並在 `text` 中找出其 `samples/audio/generate_samples.py`。一邊聆聽錄音，一邊閱讀原文。
2. 將轉錄文字與該文字比較。留意模型正確識別的一個產品名稱、數字或技術術語，以及一個它未能識別的項目。如果沒有錯誤，請嘗試另一段錄音。
3. 如果你已設定另一條語言音軌，請用它執行 **同一個 WAV 檔** 並比較遺漏內容和措辭。差異可能來自請求路徑或模型變體；這是觀察練習，並非一致性測試。
4. 你亦可以明確地 `zava-full-project-walkthrough.wav` 進行轉錄。留意所選音軌中的區塊訊息，然後對照原始錄音，檢查開頭、看似分界的位置，以及結尾。如果處理失敗，請停止並調查；成功輸出並不能證明已完整涵蓋內容。

> **提示:** 區塊是錄音中的一小段。這三個範例都會以固定的 30 秒分界切分長音訊，而非按句子分界，因此分段附近的字詞或上下文可能會遺失或改變。

### 思考問題

1. 模型誤聽了哪些字詞？你可以如何核實？
2. 句子跨越區塊分界時，哪些資訊可能會遺失？
3. 為甚麼轉錄文字在分享前可能需要人工審閱？

---

## 練習 5 - 實驗與疑難排解

嘗試小幅更改輸入，並觀察結果。在安靜的房間錄製清晰而短的錄音，更容易判斷整個處理流程是否正常運作。

1. **錄製一個短句:** 使用你平常的錄音工具，儲存為 PCM WAV，並如練習 1 所示檢查其屬性，然後將檔案路徑傳給其中一個範例。將轉錄文字與你說的句子比較。
2. **更改內容:** 嘗試另一段 Zava 範例音訊，或你獲授權使用的錄音。檢查姓名和數字能否可靠地識別。
3. **在聊天任務中使用文字:** 檢查轉錄文字有沒有錯誤後，將其中一小段貼到第 3 部分的聊天範例，並要求摘要。將摘要與轉錄文字比較；摘要可能會引入額外錯誤。

如果結果不如預期，請根據症狀縮窄下一步的調查範圍：

| 症狀 | 檢查項目 |
|---------|---------------|
| 找不到檔案或沒有範例 | 從儲存庫根目錄執行，檢查路徑和副檔名，或在練習 1 中產生範例 WAV 檔。 |
| 模型下載或載入失敗 | 檢查初次下載時的連線、可用磁碟空間、執行階段版本，以及裝置支援情況。C# 輸出亦會回報執行提供者的設定狀態。 |
| 無法讀取或分割 WAV | 檢查檔案格式和長度；匯出未壓縮的 PCM WAV，然後重試。 |
| 轉錄文字為空或不準確 | 嘗試一段簡短清晰的英語錄音，檢查語言設定，並與原始錄音比較。如果 Python 的回應沒有任何轉錄文字項目，便會回報錯誤。 |
| 長篇輸出似乎不完整 | 將整份轉錄文字與來源比較。嘗試較短的錄音或手動準備的較短片段，然後也審閱那些結果；較短的片段不保證內容完整。 |

---

## 重點摘要

你已從文字提示轉到音訊輸入，同時維持本機推論。目錄仍有助尋找和載入模型，但轉錄會使用音訊專用 API。

儲存庫中的範例使用不同的音訊請求路徑和長檔案處理方式。請比較它們的結果，不要假設準確度或涵蓋範圍相同。

| 概念 | 注意事項 |
|---------|------------------|
| 模型準備 | 選取、按需要下載並載入 `whisper-medium`. |
| 語言 | 三個範例都會指定英語。請務必審閱輸出。 |
| 音訊處理 | 三個範例都會分割較長的 PCM WAV；Python 使用 `wave`，而 JavaScript 和 C# 會定位 RIFF 格式和資料區塊。 |
| 核實 | 長音訊的一致性和轉錄準確度尚未確立。 |

---

## 資源

- [Microsoft Learn：使用 Foundry Local 轉錄音訊檔案](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn：與推論 SDK 整合](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## 下一步

繼續前往 [第 10 部分：使用自訂或 Hugging Face 模型](part10-custom-models.md) 探索如何將其他模型帶入 Foundry Local。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->