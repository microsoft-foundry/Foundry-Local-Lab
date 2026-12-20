# 已知問題 — Foundry Local Workshop

在以下環境建置及測試此 Workshop 時遇到的問題： **Snapdragon X Elite (ARM64)** 裝置，執行 Windows、Foundry Local SDK v0.9.0、CLI v0.8.117 及 .NET SDK 10.0。

> **最後一次硬件驗證:** 於 2026-03-11 進行。以下報告描述的是下列版本，不一定反映目前的 SDK。SDK 遷移後，尚未在 Snapdragon 硬件上重新驗證。目前的 JavaScript 範例使用 SDK 2.5.0。

在 Windows 上，執行 `.\validate-npu-workaround.ps1` 即可從存放庫根目錄建置並執行# # 範例。這些範例可能會下載模型。指令碼會記錄任何與 NPU 相關的日誌指標，但單靠這些指標無法證明推論實際由哪種硬件執行。

---

## 1. ONNX Runtime 無法識別 Snapdragon X Elite CPU

**狀態:** 上游歷史報告 [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) 已關閉；目前的行為尚未重新驗證
**嚴重程度:** 警告 (不會阻止使用)
**元件:** ONNX Runtime / cpuinfo
**歷史重現情況:** 在受測的 Snapdragon X Elite 裝置上，每次啟動 Foundry Local 服務時

使用較早版本的 SDK 時，每次啟動 Foundry Local 服務都會發出兩項警告：

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**歷史影響:** 儘管出現警告，推論仍可正常運作。尚未檢查目前的 SDK 與裝置組合。

**預期結果:** Snapdragon X Elite 應會被識別為受支援的 ARM64 CPU，且不會發出錯誤級別的訊息。

---

## 2. SingleAgent 首次執行時發生 NullReferenceException

**狀態:** 上游歷史報告 [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) 已關閉；目前的行為尚未重新驗證
**嚴重程度:** 嚴重 (當機)
**元件:** Foundry Local C# SDK + Microsoft Agent Framework
**歷史重現情況:** 使用下列版本時， `dotnet run agent` 會在模型載入後立即當機。

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**背景:** 在歷史版本中，第 37 行呼叫了 `model.IsCachedAsync(default)`。停止服務後首次執行時便會當機。之後以相同程式碼執行則成功。範例及 CLI 指令現已更改；目前版本仍需進行硬件驗證。

**影響:** 間歇性發生 — 可能是 SDK 服務初始化或目錄查詢時的競態條件。 `GetModelAsync()` 呼叫可能會在服務完全就緒前返回。

**預期結果:** `GetModelAsync()` 應等候服務就緒後才返回；若服務尚未完成初始化，則應返回清晰的錯誤訊息。

---

## 3. C# SDK 需要明確指定 RuntimeIdentifier

**狀態:** 上游歷史報告 [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) 已關閉。在 Windows x64 上，使用 SDK 2.5.0 的範例副本無需明確指定 RID，即可建置並執行快取模型聊天。ARM64 和 macOS 尚未驗證。
**嚴重程度:** 文件缺漏
**元件:** `Microsoft.AI.Foundry.Local` NuGet 套件
**歷史重現情況:** 建立 .NET 8+ 專案，但不加入 `<RuntimeIdentifier>` 至 `.csproj`

建置失敗，並顯示：

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**歷史背景:** 較早版本的 SDK 隨附原生二進制檔，並要求解析特定平台的資產。以上 Windows x64 檢查無法證明其他平台或其他 SDK 版本是否需要相同的解決方法。

Microsoft Learn 文件中有說明 ([如何使用原生聊天完成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))，當中的執行指示如下：

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

不過，使用者必須每次都記得 `-r` 旗標，很容易忘記。

**解決方法:** 在你的 `.csproj` 加入自動偵測備用設定，令 `dotnet run` 無需任何旗標即可運作：

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` 是內建的 MSBuild 屬性，可自動解析為主機電腦的 RID。SDK 本身的測試專案已採用此模式。即使有提供明確的 `-r` 旗標，仍會照常採用。

> **注意:** 本 Workshop `.csproj` 包含此備用設定，因此 `dotnet run` 在任何平台上均可直接使用。

**預期結果:** Microsoft Learn 文件中的 `.csproj` 範本應包含此自動偵測模式，讓使用者無需記住 `-r` 旗標。

---

## 4. JavaScript Whisper — 音訊轉錄結果為空白/二進制輸出

**狀態:** 歷史上出現的空白/二進制輸出，在 Windows x64 上使用 JavaScript SDK 1.2.4 和快取的 `whisper-tiny`時並未重現；另一段較短的 WAV 音訊產生了文字，但有部分識別錯誤，而且一段 23.4 秒的錄音所回報的時長為零。使用 SDK 2.5.0 對短音訊檔進行的 `AudioSession` 檢查亦有返回文字，但錯認了產品名稱，且沒有返回時長。原先的歷史檔案仍未驗證。
**嚴重程度:** 主要
**元件:** JavaScript Whisper 實作 (`foundry-local-whisper.mjs`) / `AudioSession`
**歷史重現情況:** 使用 JavaScript SDK v0.9.x 時， `node foundry-local-whisper.mjs` 返回空白或二進制輸出，而非文字轉錄。

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

最初只有第 5 個音訊檔返回空白；截至 v0.9.x，全部 5 個檔案都只返回一個位元組， (`\ufffd`) 而非轉錄文字。在之後的 x64 檢查中， `zava-customer-inquiry.wav` 產生了非空白的轉錄結果，且沒有替代字元，但產品名稱被錯認。歷史上的 `zava-product-description.wav` 並未包含在目前的測試檔案中。

**預期結果:** `AudioSession` 應返回可用的文字轉錄結果。請對照錄音檢查名稱及其他細節；準確度可能因模型和音軌而異。

---

## 5. 歷史上的 C# SDK 0.9.0 目標框架

**狀態:** SDK 0.9.0 的歷史觀察；相關上游報告 [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) 已關閉
**嚴重程度:** 文件缺漏
**元件:** `Microsoft.AI.Foundry.Local` NuGet 套件 v0.9.0
**安裝指令:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet 套件只隨附單一目標框架：

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

沒有包含 `net9.0` 或 `net10.0` TFM。相比之下，配套套件 `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) 則隨附 `net8.0`, `net9.0`, `net10.0`, `net472`，以及 `netstandard2.0`.

### 相容性測試

| 目標框架 | 建置 | 執行 | 備註 |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | 官方支援 |
| net9.0 | ✅ | ✅ | 透過向前相容性建置 — Workshop 範例所用 |
| net10.0 | ✅ | ✅ | 透過向前相容性使用 .NET 10.0.3 執行階段建置及執行 |

net8.0 組件會透過 .NET 的向前相容機制，在較新的執行階段載入，因此建置可以成功。不過，SDK 團隊並未記錄或測試此做法。

已安裝的 SDK 2.5.0 套件包含 `net8.0`, `net9.0` 和 `netstandard2.0` 組件。Workshop 以 .NET 10 為目標；三個專案均可在 Windows x64 上建置，但尚未在歷史上的 ARM64 裝置上重新驗證目前的執行時行為。表格僅記錄較早進行的測試。

---

## 環境詳情

| 元件 | 版本 |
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
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->