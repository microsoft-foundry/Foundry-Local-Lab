![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 2 部分：深入探討 Foundry Local SDK

> **目標:** 使用 Foundry Local SDK 探索及管理本機模型，並了解何時應使用本機 Web 服務。

## 概覽

在第 1 部分中，您使用 Foundry Local 命令列介面 (CLI) 探索模型。現在，您可以在應用程式中使用軟件開發套件完成相同的工作 (SDK)。您可以將 SDK 視為應用程式中負責準備模型的部分；之後，聊天程式碼便可使用模型回答問題。

您將使用 Python、JavaScript 或 C 探索模型生命週期#。選擇一種語言，並按自己的步調完成練習。 [目前的 SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 是完整 API 的權威參考資料。

## 學習目標

完成本實驗後，您將能夠：

- 說明 CLI 與 SDK 的差異。
- 初始化管理員，並在其目錄中尋找模型。
- 說明下載、載入及卸載模型之間的差異。
- 說明別名、硬件變體及執行提供者。
- 在原生推論與可選的本機 Web 服務之間作出選擇。

---

## 先決條件

完成 [第 1 部分](part1-getting-started.md)。工作坊範例請使用 Python 3.11–3.14、Node.js 22 或更新版本，或 .NET 10 SDK。Python 的版本範圍亦考慮到後續練習使用的 Agent Framework 相依項目。

CLI 適合用來探索目錄，但目前的 SDK 並不要求應用程式終端使用者的裝置安裝 CLI。首次下載套件、模型及可能需要的執行提供者時，您需要連接互聯網。

> **注意:** 工作坊中的 C# 專案以 .NET 10 為目標，這是長期支援版本。.NET 9 已於 2026 年 11 月 10 日結束支援；請參閱 [.NET 生命週期](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## 概念：SDK 與 CLI

兩種工具都可管理本機模型，但用途不同。互動操作時使用 CLI；若程式需要自行管理模型，則使用 SDK。

| 工作 | CLI | SDK |
|------|-----|-----|
| 探索模型 | `foundry model list` | 瀏覽管理員的目錄 |
| 下載模型 | `foundry model download <alias>` | 透過模型物件下載 |
| 檢查伺服器 | `foundry server status` | 啟動可選的 Web 服務並讀取其 URL |
| 執行推論 | CLI 命令 | 原生程序內推論或與 OpenAI 相容的本機端點 |

「 <strong>控制平面</strong> 」負責準備模型：探索、下載、載入及卸載模型。「 <strong>資料平面</strong> 」負責推論：傳送提示並接收生成的回應。原生推論不需要 HTTP 伺服器；外部推論 SDK 則會使用可選的本機 Web 服務。

---

## 實驗練習

### 練習 1：安裝 SDK

請使用工作坊專案的相依項目檔案，不要混用不同 SDK 世代的程式碼。請檢查您所簽出的檔案，以確認實際安裝的版本。

<details>
<summary><h3>🐍 Python</h3></summary>

在儲存庫根目錄建立虛擬環境並啟用：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 或 Linux 上，請使用：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

目前的套件是 `foundry-local-sdk`，匯入時使用名稱 `foundry_local_sdk`。較舊的 `foundry_local` 匯入及建構函式啟動方式屬於舊版 SDK；請參閱 [遷移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

工作坊的 `package.json` 固定使用 `foundry-local-sdk` 2.5.0。v2 JavaScript 原始碼位於 [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)；較舊的 `sdk/js` 目錄介紹的是舊版實作。請勿混用不同主要套件版本的範例。

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

對於新專案， [目前的 SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 使用 `Microsoft.AI.Foundry.Local`。其平台專用的專案設定、執行階段識別碼及可選的 Linux GPU 相依項目都很重要：請遵循該參考資料及 [官方 Web 伺服器專案](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)，而不要照搬舊版 WinML 套件版本範圍。 [NuGet 套件頁面](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) 列出已發布的版本。

> **注意:** 官方範例的專案設定本身可能以 .NET 9 為目標。將其用作新專案之前，請檢查其目標版本，並調整為受支援的架構；亦請在您的平台上驗證結果。

</details>

### 練習 2：探索目錄

「 <strong>目錄</strong> 」列出 SDK 可用的模型；這並不表示所有模型都已下載。請從 [目前的 SDK 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)中您所用語言的快速入門開始。該入門會建立管理員並列出模型，而不會載入模型。

| 語言 | 初始化及目錄 |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`」，然後是「 `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`」，接著是「 `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`」，然後是「 `FoundryLocalManager.Instance.GetCatalogAsync()` 以及 `ListModelsAsync()` |

Python 單例存取屬於目前的 Python API。在 JavaScript 2.5.0 中，請使用由 `create()` 傳回的管理員，並在完成後將其釋放。

<details>
<summary><h3>🐍 Python</h3></summary>

將此範例儲存為 `inspect_catalog.py` 於 `python`，然後從該目錄執行 `python inspect_catalog.py` ：

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**預期結果:** 畫面會顯示數量及最多十個別名。此清單不會下載任何模型。即使列出模型時發生錯誤，管理員仍會關閉。

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

安裝工作坊相依項目後，請嘗試這個完整的 JavaScript 2.5.0 範例。將其儲存為 `inspect-catalog.mjs` 於 `javascript`，然後執行 `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**預期結果:** 您會看到別名數目、所選 ID，以及該別名各個變體的 ID 和可用中繼資料。數目及欄位會因裝置和目錄而異。如果找不到該別名，請從 `foundry model list`中選擇一個。檢查目錄不會下載模型。此範例遵循 [具版本號的 JavaScript 模型 API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) 及 [中繼資料類型](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

在 [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)中，於以下內容後立即插入下列程式碼 `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

執行 `dotnet run chat` 自 `csharp`. **預期結果:** 在範例繼續下載並載入所選模型之前，畫面會顯示數量及最多十個別名。此程式碼片段是加入現有方法的內容，並非獨立程式。

</details>

若要檢查不同追蹤的中繼資料，請使用 `foundry model info phi-3.5-mini` 以及 `foundry model list --variants` 而不要依賴舊版 `FoundryModelInfo` API 的欄位。

### 練習 3：下載、載入及卸載

現在來看看模型的使用流程。「 <strong>快取</strong> 」是磁碟上的儲存空間；載入會將所選模型移至執行階段，以便進行推論。卸載會釋放模型佔用的記憶體，但不會刪除已快取的下載內容。

1. 從 `foundry model list` 或 SDK 目錄中選擇一個別名。「 <strong>別名</strong> 」是簡短名稱，例如 `phi-4-mini`, `phi-3.5-mini`，或 `qwen2.5-0.5b`.
2. 使用以下方式取得模型物件 `manager.catalog.get_model(alias)` （Python）、 `await manager.catalog.getModel(alias)` （JavaScript）或 `await catalog.GetModelAsync(alias)` （C）#.
3. 確認查詢成功。如有需要，請先下載，然後載入。使用完畢後，請卸載模型並清理資源。

如需完整的聊天範例，請閱讀相應的工作坊範例： [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)，或 [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)。第 3 部分會指引您執行範例。Python 和 JavaScript 範例會使用 `finally` 進行清理；C# 範例會在正常執行路徑中卸載模型，因此改編時請加入可安全處理錯誤的清理程序。

| 步驟 | Python | JavaScript | C# |
|------|--------|------------|----|
| 下載 | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| 載入 | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| 卸載 | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

這些是在步驟 2 取得的模型上執行的個別操作，並非獨立程式。卸載後，下載的副本仍會保留在快取中，因此之後執行時可以重複使用。

先使用 CLI 試試完整的生命週期；若別名無法使用，請替換成其他別名：

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**預期結果:** 模型卸載後，仍會列在快取模型中。首次下載可能需要一段時間。這些命令管理的是 CLI 的背景常駐程式；SDK 應用程式會管理自己的程序內執行階段，而且可能採用不同的設定或快取位置。請勿假設背景常駐程式的已載入模型清單與 SDK 應用程式的已載入模型清單相同。請參閱 [CLI 參考資料](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

如要從 SDK 角度查看相同的生命週期，請使用下方練習 5 中的完整 JavaScript 範例。該範例會透過自己的管理員，在操作前後檢查已快取及已載入的模型。

> **提示:** 首次下載可能需時數分鐘，並佔用大量磁碟空間。可用模型、模型大小及相容硬件可能會有所變動，因此請查閱即時目錄，而不要依賴固定清單。 [上游專案](https://github.com/microsoft/Foundry-Local) 介紹了 GPT-OSS、Qwen、DeepSeek、Mistral 及 Phi 等模型系列；並非每款模型或變體都適用於所有裝置。

### 練習 4：了解變體及硬件

「 <strong>變體</strong> 」是為特定執行階段或裝置準備的模型。「 <strong>執行提供者</strong> (（EP）) 會將推論連接至 CPU、GPU 或 NPU 等硬件。別名讓 SDK 能選擇合適的可用變體，但不保證一定使用特定裝置，或在所有設定中都能達到最佳效能。

執行 `foundry model list --variants` 及 `foundry model info <alias>` 以檢查可用選項。如需 SDK 專用的中繼資料及選取方法，請參閱已安裝版本的參考資料。

下載前，中繼資料可協助您比較模型的任務、大小、授權及可用變體。請在即時目錄中查閱這些詳細資料；適合聊天的模型不一定適合語音轉錄或工具呼叫。

目前的 [推論整合指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) 在範例中包含執行提供者註冊。硬件支援及設定會因平台和套件版本而異。請勿假設需要獨立的 WinML 套件，亦不要假設一定有特定的 NPU 提供者：請檢查官方專案設定及裝置上可用的提供者。

### 練習 5：原生推論還是本機 HTTP？

原生推論會在應用程式程序中執行。若只有該應用程式需要模型，這是很好的起點。 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) 提供各語言目前的完整範例。

本機 Web 服務會提供與 OpenAI 相容的 REST 端點。若 OpenAI SDK 或其他 HTTP 用戶端需要呼叫模型，請使用此服務。請先啟動服務，再讀取其指定的 URL，並附加 `/v1` 以供 OpenAI 用戶端使用，如第 3 部分所示。動態指定連接埠可避免假設某個固定連接埠未被佔用。

> **注意:** JavaScript SDK 2.5.0 的原生範例使用 `ChatSession` 。其較舊的直接 `ChatClient` 已棄用，而且回應格式不同。請參閱 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

嘗試同時使用原生串流及 SDK 生命週期檢查。將這個完整的 JavaScript 2.5.0 範例儲存為 `native-lifecycle.mjs` 於 `javascript` 並執行 `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
```

**預期結果:** 文字會分批傳入。卸載後，該模型不再出現在此管理員的已載入模型清單中，但仍會保留在快取中。清單中亦可能出現其他模型。此範例不會啟動 Web 服務。如果您的裝置需要額外設定執行提供者，請參閱 [官方整合指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **疑難排解:** 原生生成可能需要大量記憶體來存放模型的上下文快取。若配置失敗，請關閉其他耗用大量記憶體的應用程式，或嘗試較小的模型，例如 `qwen2.5-0.5b`，方法是更改別名。結果和記憶體需求會因模型及裝置而異。

Python 和 C# 學習者可按照 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)，然後將結果與其第 3 部分 HTTP 範例作比較。

### 練習 6：檢查模型版本及目錄更新

可用模型目錄會隨時間改變。在 JavaScript 2.5.0 目錄練習中，取得 `model` 後加入以下內容，以便將所選變體與目錄中最新的相符版本作比較：

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**預期結果:** ID 可能相同或不同。這會檢查 SDK 的目錄中繼資料；不會強制重新整理、下載、載入或升級模型。選擇不同版本前，請先檢視變體、大小、授權條款及硬件相容性。該方法記載於 [版本化目錄來源](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

舊版 Python `refresh_catalog()`, `is_model_upgradeable()`，以及 `upgrade_model()` 範例屬於舊版 API。嘗試明確重新整理或升級前，請查閱已安裝版本的 [最新參考文件](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 及遷移指南；在未核實 API 的情況下，本實驗不會聲稱存在等效的公開操作。

### 練習 7：比較推理模型

嘗試使用裝置上可用的第二個聊天模型別名。若目錄為你的硬件提供 `phi-4-mini-reasoning` ，請使用相同的數學問題，將其與另一個可用的聊天模型作比較。Microsoft 的 [模型說明頁](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 說明其專注於數學推理。

例如，檢查 `foundry model list`中的別名後，分別執行以下內容：

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**預期結果:** 將答案與 391 比較，並留意回應時間和輸出長度。模型可能給出不同或錯誤的答案。推理模型可能包含特定於模型的標記；不要假設所有模型都會公開推理內容，或使用相同標籤。若推理別名不可用，請改為比較兩個可用的聊天模型。

如果找不到模型或無法載入，請再次列出目錄，並嘗試相容的變體。更改硬件設定前，請查閱 [CLI 參考文件](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) 以及適用於已安裝版本的 SDK 參考文件。

---

## 重點摘要

| 概念 | 所學內容 |
|---------|------------------|
| 目錄及快取 | 可用模型和已下載模型是兩份不同的清單。 |
| 生命週期 | 探索 → 下載 → 載入 → 使用 → 卸載。 |
| 別名 | 簡短名稱有助選擇合適且適用於硬件的變體。 |
| 原生及 REST | 程序內推理不需要網絡服務；OpenAI 相容用戶端則使用可選的本機端點。 |
| 版本 | 不同世代的 SDK 使用不同 API；請使用與已安裝套件相符的範例。 |

## 資源

- [最新 SDK 參考文件](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK 遷移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [推理 SDK 整合](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [原生聊天完成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 下一步

繼續前往 [第 3 部分：使用 OpenAI SDK](part3-sdk-and-apis.md) 以便將 OpenAI 用戶端連接至本機模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->