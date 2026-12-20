# 已知問題 — Foundry Local Workshop

使用 **Snapdragon X Elite (ARM64)** 裝置（執行 Windows），搭配 Foundry Local SDK v0.9.0、CLI v0.8.117 和 .NET SDK 10.0，建置及測試此工作坊時遇到的問題。

> **最近一次硬體驗證日期:** 2026-03-11。以下報告描述的是下列版本，不一定適用於目前的 SDK。在 SDK 遷移後，尚未在 Snapdragon 硬體上重新驗證。目前的 JavaScript 範例使用 SDK 2.5.0。

在 Windows 上，從存放庫根目錄執行 `.\validate-npu-workaround.ps1` 以建置並執行 C# 範例。範例可能會下載模型。指令碼會記錄任何與 NPU 相關的記錄指標，但這些指標本身無法證明推論使用了哪種硬體。

---

## 1. ONNX Runtime 無法辨識 Snapdragon X Elite CPU

**狀態:** 上游歷史回報 [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) 已關閉；目前行為尚未重新驗證
**嚴重程度:** 警告 (不會阻礙執行)
**元件:** ONNX Runtime / cpuinfo
**歷史重現情況:** 在受測的 Snapdragon X Elite 裝置上，每次啟動 Foundry Local 服務時

使用較早的 SDK 時，每次啟動 Foundry Local 服務都會出現兩則警告：

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**歷史影響:** 儘管出現警告，推論仍可正常運作。尚未檢查目前的 SDK 與裝置組合。

**預期結果:** Snapdragon X Elite 應辨識為受支援的 ARM64 CPU，且不應輸出錯誤層級的訊息。

---

## 2. SingleAgent 首次執行時發生 NullReferenceException

**狀態:** 上游歷史回報 [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) 已關閉；目前行為尚未重新驗證
**嚴重程度:** 嚴重 (當機)
**元件:** Foundry Local C# SDK + Microsoft Agent Framework
**歷史重現情況:** 使用下列版本時， `dotnet run agent` 模型載入後立即當機。

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**背景說明:** 歷史版本中的第 37 行呼叫了 `model.IsCachedAsync(default)`。服務停止後首次執行時便發生當機。使用相同程式碼再次執行則成功。範例和 CLI 指令此後已有變更；目前版本仍需進行硬體驗證。

**影響:** 偶發 — 顯示 SDK 的服務初始化或目錄查詢可能存在競態條件。 `GetModelAsync()` 呼叫可能會在服務完全就緒前返回。

**預期結果:** `GetModelAsync()` 應等待服務就緒後再繼續，或在服務尚未完成初始化時傳回清楚的錯誤訊息。

---

## 3. C# SDK 需要明確指定 RuntimeIdentifier

**狀態:** 上游歷史回報 [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) 已關閉。在 Windows x64 上，使用 SDK 2.5.0 的範例副本可在未明確指定 RID 的情況下建置，並使用快取模型執行聊天。ARM64 和 macOS 尚未驗證。
**嚴重程度:** 文件缺漏
**元件:** `Microsoft.AI.Foundry.Local` NuGet 套件
**歷史重現情況:** 建立未設定 `<RuntimeIdentifier>` 的 `.csproj`

建置失敗，並顯示：

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**歷史背景:** 較早的 SDK 隨附原生二進位檔，且需要解析平台專屬的資產。上述 Windows x64 檢查無法證明其他平台或其他 SDK 版本是否也需要相同的因應方式。

這在 MS Learn 上有說明 ([如何使用原生聊天完成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))，其中的執行指示如下：

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

不過，使用者必須記得每次都加上 `-r` 旗標，很容易忘記。

**因應方式:** 在你的 `.csproj` 中加入自動偵測的備援設定，讓 `dotnet run` 無須任何旗標即可運作：

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` 是內建的 MSBuild 屬性，可自動解析為主機電腦的 RID。SDK 自己的測試專案已採用此模式。明確提供的 `-r` 旗標仍會生效。

> **注意:** 此工作坊 `.csproj` 包含此備援設定，因此 `dotnet run` 可在任何平台上開箱即用。

**預期結果:** MS Learn 文件中的 `.csproj` 範本應包含此自動偵測模式，讓使用者不必記住 `-r` 旗標。

---

## 4. JavaScript Whisper — 音訊轉錄結果為空/二進位輸出

**狀態:** 歷史回報中的空白/二進位輸出，在 Windows x64 上搭配 JavaScript SDK 1.2.4 和快取的 `whisper-tiny`未能重現；使用另一個較短的 WAV 檔時有產生文字，但辨識出一些錯誤，且將 23.4 秒的錄音時長回報為零。另一項使用 SDK 2.5.0 的短音訊檔 `AudioSession` 檢查也有傳回文字，但產品名稱辨識錯誤，且未傳回時長。原始歷史檔案仍未驗證。
**嚴重程度:** 重大
**元件:** JavaScript Whisper 實作 (`foundry-local-whisper.mjs`) / `AudioSession`
**歷史重現情況:** 使用 JavaScript SDK v0.9.x 時， `node foundry-local-whisper.mjs` 傳回空白或二進位輸出，而非文字轉錄。

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

最初只有第 5 個音訊檔傳回空白；在 v0.9.x 時，全部 5 個檔案都只傳回單一位元組 (`\ufffd`) 。稍後的 x64 檢查中， `zava-customer-inquiry.wav` 產生了非空白的轉錄文字，且沒有替代字元，但產品名稱辨識錯誤。歷史上的 `zava-product-description.wav` 未包含在目前的測試資料中。

**預期結果:** `AudioSession` 應傳回可用的文字轉錄。請比對錄音中的名稱和其他細節；準確度可能因模型和音軌而異。

---

## 5. 歷史上的 C# SDK 0.9.0 目標架構

**狀態:** SDK 0.9.0 的歷史觀察結果；相關上游回報 [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) 已關閉
**嚴重程度:** 文件缺漏
**元件:** `Microsoft.AI.Foundry.Local` NuGet 套件 v0.9.0
**安裝指令:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet 套件只隨附單一目標架構：

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

未包含 `net9.0` 或 `net10.0` TFM。相較之下，配套套件 `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) 隨附 `net8.0`, `net9.0`, `net10.0`, `net472`，以及 `netstandard2.0`.

### 相容性測試

| 目標架構 | 建置 | 執行 | 備註 |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | 官方支援 |
| net9.0 | ✅ | ✅ | 透過向前相容性建置 — 工作坊範例使用此版本 |
| net10.0 | ✅ | ✅ | 透過向前相容性使用 .NET 10.0.3 執行階段建置並執行 |

net8.0 組件會透過 .NET 的向前相容機制，在較新的執行階段載入，因此建置會成功。然而，SDK 團隊未記載或測試此做法。

已安裝的 SDK 2.5.0 套件包含 `net8.0`, `net9.0` 和 `netstandard2.0` 組件。此工作坊以 .NET 10 為目標；三個專案都能在 Windows x64 上建置，但尚未在先前使用的 ARM64 裝置上重新驗證目前的執行階段行為。表格僅列出較早的測試結果。

---

## 環境詳細資料

| 元件 | 版本 |
|-----------|---------|
| 作業系統 | Windows 11 ARM64 |
| 硬體 | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->