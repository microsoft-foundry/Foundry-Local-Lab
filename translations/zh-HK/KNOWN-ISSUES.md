# 已知問題 — Foundry Local Workshop

在以下裝置上建置及測試此 Workshop 時遇到的問題： **Snapdragon X Elite (ARM64)** 裝置，執行 Windows、Foundry Local SDK v0.9.0、CLI v0.8.117 及 .NET SDK 10.0。

> **最後一次硬件驗證:** 日期為 2026-03-11。這些報告描述的是下方列出的版本，不一定反映目前的 SDK。SDK 遷移後，尚未在 Snapdragon 硬件上重新驗證。目前的 JavaScript 範例使用 SDK 2.5.0。

在 Windows 上，從存放庫根目錄執行 `.\validate-npu-workaround.ps1` 以建置及測試 C# 範例。範例可能會下載模型。指令碼會記錄任何與 NPU 相關的日誌指標，但單憑這些指標無法證明推論使用了哪種硬件。

---

## 1. ONNX Runtime 無法識別 Snapdragon X Elite CPU

**狀態:** 上游歷史報告 [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) 已關閉；目前的行為尚未重新驗證
**嚴重程度:** 警告 (不會阻止操作)
**組件:** ONNX Runtime / cpuinfo
**歷史重現情況:** 在經測試的 Snapdragon X Elite 裝置上，每次啟動 Foundry Local 服務

使用較早期的 SDK 時，每次啟動 Foundry Local 服務都會發出兩項警告：

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**歷史影響:** 儘管出現警告，推論仍能正常運作。尚未檢查目前的 SDK 與裝置組合。

**預期結果:** Snapdragon X Elite 應識別為受支援的 ARM64 CPU，且不會發出錯誤級別的訊息。

---

## 2. SingleAgent 首次執行時發生 NullReferenceException

**狀態:** 上游歷史報告 [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) 已關閉；目前的行為尚未重新驗證
**嚴重程度:** 嚴重 (當機)
**組件:** Foundry Local C# SDK + Microsoft Agent Framework
**歷史重現情況:** 使用下方列出的版本時， `dotnet run agent` 在載入模型後立即當機。

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**背景:** 在歷史版本中，第 37 行呼叫 `model.IsCachedAsync(default)`。在停止服務後首次執行時便會當機。使用相同程式碼再次執行則成功。範例及 CLI 指令自此已更改；目前版本仍需在硬件上驗證。

**影響:** 間歇性 — 顯示可能是 SDK 服務初始化或目錄查詢中的競態條件。 `GetModelAsync()` 呼叫可能會在服務完全就緒前返回。

**預期結果:** `GetModelAsync()` 應在服務就緒前保持阻塞，或在服務尚未完成初始化時傳回清晰的錯誤訊息。

---

## 3. C# SDK 需要明確指定 RuntimeIdentifier

**狀態:** 上游歷史報告 [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) 已關閉。在 Windows x64 上，使用 SDK 2.5.0 複製的範例，在沒有明確指定 RID 的情況下成功建置，並以快取模型執行聊天。ARM64 和 macOS 尚未驗證。
**嚴重程度:** 文件不足
**組件:** `Microsoft.AI.Foundry.Local` NuGet 套件
**歷史重現情況:** 建立沒有 `<RuntimeIdentifier>` 的 .NET 8+ 專案 `.csproj`

建置失敗，並顯示：

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**歷史背景:** 較早期的 SDK 隨附原生二進制檔，並要求解析特定平台的資產。上述 Windows x64 檢查並不能證明其他平台或其他 SDK 版本是否也需要相同的解決方法。

此情況已在 MS Learn 記錄 ([如何使用原生聊天完成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))，其中的執行指示如下：

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

不過，使用者必須記得每次都加入 `-r` 旗標，很容易忘記。

**解決方法:** 在你的 `.csproj` 加入自動偵測後備機制，讓它 `dotnet run` 無需任何旗標即可運作：

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` 是內置的 MSBuild 屬性，會自動解析為主機的 RID。SDK 自己的測試專案已採用此模式。即使有提供明確的 `-r` 旗標，仍會獲得保留。

> **注意:** 此 Workshop `.csproj` 已包含此後備機制，因此 `dotnet run` 在任何平台上都可開箱即用。

**預期結果:** MS Learn 文件中的 `.csproj` 範本應包含此自動偵測模式，讓使用者無需記住 `-r` 旗標。

---

## 4. JavaScript Whisper — 音訊轉錄結果為空/二進制輸出

**狀態:** 歷史上的空白/二進制輸出問題，在 Windows x64 上使用 JavaScript SDK 1.2.4 和快取的 `whisper-tiny`時未能重現；另一段較短的 WAV 音訊則產生了文字，但有一些識別錯誤，而且一段 23.4 秒的錄音顯示時長為零。使用 SDK 2.5.0 對短檔進行的 `AudioSession` 檢查亦有傳回文字，但錯認了產品名稱，且沒有傳回時長。原本的歷史檔案仍未驗證。
**嚴重程度:** 重大
**組件:** JavaScript Whisper 實作 (`foundry-local-whisper.mjs`) / `AudioSession`
**歷史重現情況:** 使用 JavaScript SDK v0.9.x 時， `node foundry-local-whisper.mjs` 傳回空白或二進制輸出，而非文字轉錄。

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

最初只有第 5 個音訊檔案傳回空白；在 v0.9.x 時，全部 5 個檔案都只傳回單一位元組 (`\ufffd`) ，而不是轉錄文字。在之後的 x64 檢查中， `zava-customer-inquiry.wav` 產生了非空白的轉錄內容，且沒有替代字元，但錯認了產品名稱。現時的測試資料中沒有歷史上的 `zava-product-description.wav` 。

**預期結果:** `AudioSession` 應傳回可用的文字轉錄。請將名稱及其他細節與錄音進行比較；準確度會因模型及音軌而異。

---

## 5. 歷史 C# SDK 0.9.0 目標架構

**狀態:** SDK 0.9.0 的歷史觀察；相關上游報告 [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) 已關閉
**嚴重程度:** 文件不足
**組件:** `Microsoft.AI.Foundry.Local` NuGet 套件 v0.9.0
**安裝指令:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet 套件只隨附一個目標架構：

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

沒有 `net9.0` 或 `net10.0` TFM。相較之下，配套套件 `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) 隨附 `net8.0`, `net9.0`, `net10.0`, `net472`，以及 `netstandard2.0`.

### 相容性測試

| 目標架構 | 建置 | 執行 | 備註 |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | 官方支援 |
| net9.0 | ✅ | ✅ | 透過向前相容方式建置 — Workshop 範例所用 |
| net10.0 | ✅ | ✅ | 透過向前相容方式建置及執行，使用 .NET 10.0.3 執行階段 |

net8.0 組件會透過 .NET 的向前相容機制在較新的執行階段載入，因此建置可以成功。不過，SDK 團隊並未記錄或測試此情況。

已安裝的 SDK 2.5.0 套件包含 `net8.0`, `net9.0` 及 `netstandard2.0` 組件。Workshop 以 .NET 10 為目標；三個專案均在 Windows x64 上成功建置，但尚未在歷史上的 ARM64 裝置上重新驗證目前的執行階段行為。表格只記錄較早期的測試結果。

---

## 環境詳情

| 組件 | 版本 |
|-----------|---------|
| 作業系統 | Windows 11 ARM64 |
| 硬件 | Snapdragon X Elite (X1E78100) |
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
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->