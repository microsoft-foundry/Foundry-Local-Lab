![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 2 部分：深入了解 Foundry Local SDK

> **目标:** 使用 Foundry Local SDK 发现和管理本地模型，并了解何时使用本地 Web 服务。

## 概述

在第 1 部分中，你使用 Foundry Local 命令行界面 (CLI) 探索模型。现在，你可以在应用程序中使用软件开发工具包 (SDK)完成相同的工作。可以把 SDK 看作应用程序中负责准备模型的部分；随后，你的聊天代码就可以使用该模型回答问题。

你将使用 Python、JavaScript 或 C 探索模型生命周期#。选择一种语言，按照自己的节奏完成练习。 [当前 SDK 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 是完整 API 的权威参考。

## 学习目标

完成本实验后，你将能够：

- 说明 CLI 和 SDK 的区别。
- 初始化管理器并在其目录中查找模型。
- 说明下载、加载和卸载模型之间的区别。
- 解释别名、硬件变体和执行提供程序。
- 选择使用原生推理还是可选的本地 Web 服务。

---

## 先决条件

完成 [第 1 部分](part1-getting-started.md)。对于研讨会示例，请使用 Python 3.11–3.14、Node.js 22 或更高版本，或者 .NET 10 SDK。Python 版本范围也考虑了后续练习中使用的 Agent Framework 依赖项。

CLI 适合用于探索目录，但当前 SDK 不要求应用程序最终用户的设备上安装 CLI。初次下载软件包、模型以及可能需要的执行提供程序时，你需要联网。

> **注意:** 研讨会中的 C# 项目面向 .NET 10，这是一个长期支持版本。.NET 9 已于 2026 年 11 月 10 日结束支持；请参阅 [.NET 生命周期](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## 概念：SDK 与 CLI

这两种工具都可以管理本地模型，但用途各不相同。交互式使用时选择 CLI；如果程序需要自行管理模型，则使用 SDK。

| 任务 | CLI | SDK |
|------|-----|-----|
| 发现模型 | `foundry model list` | 浏览管理器的目录 |
| 下载模型 | `foundry model download <alias>` | 通过模型对象下载 |
| 检查服务器 | `foundry server status` | 启动可选的 Web 服务并读取其 URL |
| 运行推理 | CLI 命令 | 原生进程内推理或兼容 OpenAI 的本地端点 |

“ <strong>控制平面</strong> ”负责准备模型：发现、下载、加载和卸载模型。“ <strong>数据平面</strong> ”负责处理推理：发送提示并接收生成的回复。原生推理不需要 HTTP 服务器；外部推理 SDK 则使用可选的本地 Web 服务。

---

## 实验练习

### 练习 1：安装 SDK

使用研讨会项目的依赖项文件，不要混用不同 SDK 版本的代码。请检查检出目录中的文件，确认实际安装的版本。

<details>
<summary><h3>🐍 Python</h3></summary>

在仓库根目录下创建并激活虚拟环境：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 或 Linux 上，使用：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

当前软件包是 `foundry-local-sdk`，导入时使用 `foundry_local_sdk`。较旧的 `foundry_local` 导入方式和构造函数引导属于旧版 SDK；请参阅 [迁移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

研讨会的 `package.json` 锁定了 `foundry-local-sdk` 2.5.0。v2 JavaScript 源码位于 [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js)；较旧的 `sdk/js` 目录介绍的是旧版实现。不要混用不同主版本的软件包示例。

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

对于新项目， [当前 SDK 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 使用 `Microsoft.AI.Foundry.Local`。其特定于平台的项目设置、运行时标识符和可选的 Linux GPU 依赖项都很重要：请遵循该参考文档和 [官方 Web 服务器项目](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)，不要照搬旧版 WinML 软件包版本范围。 [NuGet 软件包页面](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) 列出了已发布的版本。

> **注意:** 官方示例的项目配置本身可能面向 .NET 9。将其用作新项目之前，请检查其目标框架，并调整为受支持的框架；还要在你的平台上验证结果。

</details>

### 练习 2：探索目录

“ <strong>目录</strong> ”列出了 SDK 可用的模型；这并不意味着所有模型都已下载。请从 [当前 SDK 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)中你所选语言的简短快速入门开始。它会创建一个管理器并列出模型，但不会加载模型。

| 语言 | 初始化和目录 |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`，然后 `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`，然后 `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`，然后 `FoundryLocalManager.Instance.GetCatalogAsync()` 和 `ListModelsAsync()` |

Python 单例访问属于当前 Python API。在 JavaScript 2.5.0 中，请使用由 `create()` 返回的管理器，并在完成后释放它。

<details>
<summary><h3>🐍 Python</h3></summary>

将此示例保存为 `inspect_catalog.py` ，放在 `python`中，然后从该目录运行 `python inspect_catalog.py` ：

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

**预期结果:** 输出数量和最多十个别名。此列表操作不会下载任何模型。即使列出模型失败，管理器也会关闭。

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

安装研讨会依赖项后，尝试运行这个完整的 JavaScript 2.5.0 示例。将其保存为 `inspect-catalog.mjs` ，放在 `javascript`中，然后运行 `node inspect-catalog.mjs`:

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

**预期结果:** 你会看到别名数量、选定的 ID，以及该别名的变体 ID 和可用元数据。数量和字段会因设备和目录而异。如果目录中没有该别名，请从 `foundry model list`中选择一个。检查目录不会下载模型。此示例遵循 [按版本区分的 JavaScript 模型 API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) 和 [元数据类型](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

在 [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)中，在 `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

运行 `dotnet run chat` 之后 `csharp`. **预期结果:** 在示例继续下载并加载所选模型之前，会显示数量和最多十个别名。此代码片段是对现有方法的补充，并非独立程序。

</details>

若要检查不同轨道中的元数据，请使用 `foundry model info phi-3.5-mini` 和 `foundry model list --variants` ，不要依赖旧版 `FoundryModelInfo` API 中的字段。

### 练习 3：下载、加载和卸载

现在来了解模型的完整使用过程。 <strong>缓存</strong> 是磁盘上的存储空间；加载会将选定的模型载入运行时，以便进行推理。卸载会释放模型占用的内存，但不会删除缓存中的下载文件。

1. 从 `foundry model list` 或 SDK 目录中选择一个别名。 <strong>别名</strong> 是一个简短名称，例如 `phi-4-mini`, `phi-3.5-mini`或 `qwen2.5-0.5b`.
2. 使用 `manager.catalog.get_model(alias)` （Python）、 `await manager.catalog.getModel(alias)` （JavaScript）或 `await catalog.GetModelAsync(alias)` （C）获取模型对象。#.
3. 检查查找是否成功。如有需要，先下载再加载。使用完毕后，卸载模型并清理资源。

如需完整的聊天示例，请阅读相应的研讨会示例： [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)或 [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)。第 3 部分将指导你运行示例。Python 和 JavaScript 示例使用 `finally` 进行清理；C# 示例会在正常流程中卸载模型，因此调整示例时，请添加能安全处理错误的清理逻辑。

| 步骤 | Python | JavaScript | C# |
|------|--------|------------|----|
| 下载 | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| 加载 | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| 卸载 | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

这些是针对步骤 2 中获取的模型执行的单独操作，并非独立程序。卸载后，下载的副本仍保留在缓存中，因此之后运行时可以再次使用。

先用 CLI 尝试完整生命周期；如果该别名不可用，请替换它：

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**预期结果:** 卸载后，缓存中的模型仍会显示在列表中。首次下载可能需要一些时间。这些命令管理的是 CLI 守护进程；SDK 应用程序会管理自己的进程内运行时，并且可能使用不同的配置或缓存位置。不要认为守护进程的已加载模型列表就是 SDK 应用程序的已加载模型列表。请参阅 [CLI 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

若要通过 SDK 查看相同的生命周期，请使用下面练习 5 中的完整 JavaScript 示例。该示例会通过自己的管理器检查操作前后的缓存模型和已加载模型。

> **提示:** 首次下载可能需要几分钟，并占用大量磁盘空间。模型的可用性、大小和硬件兼容性可能会发生变化，因此请查看实时目录，而不要依赖固定列表。 [上游项目](https://github.com/microsoft/Foundry-Local) 介绍了 GPT-OSS、Qwen、DeepSeek、Mistral 和 Phi 等模型系列；并非所有模型或变体都能在每台设备上使用。

### 练习 4：了解变体和硬件

“ <strong>变体</strong> ”是针对特定运行时或设备准备的模型。“ <strong>执行提供程序</strong> (（EP）) ”将推理连接到 CPU、GPU 或 NPU 等硬件。别名可以让 SDK 选择合适的可用变体，但不保证一定会使用特定设备，也不保证在所有配置下都能获得最佳性能。

运行 `foundry model list --variants` 和 `foundry model info <alias>` 以检查可用选项。有关 SDK 特定的元数据和选择方法，请查阅已安装版本对应的参考文档。

元数据可以帮助你在下载之前比较模型的任务、大小、许可证和可用变体。请在实时目录中核实这些信息；适合聊天的模型不一定适合语音转录或工具调用。

当前的 [推理集成指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) 在示例中包含了执行提供程序注册。硬件支持和设置因平台及软件包版本而异。不要假定需要单独的 WinML 软件包，也不要假定存在特定的 NPU 提供程序：请检查官方项目配置和设备上可用的提供程序。

### 练习 5：原生推理还是本地 HTTP？

原生推理在应用程序进程中运行。如果只有该应用程序需要使用模型，这是一个很好的起点。 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) 提供了适用于各语言的完整最新示例。

本地 Web 服务会公开兼容 OpenAI 的 REST 端点。如果 OpenAI SDK 或其他 HTTP 客户端需要调用模型，请使用该服务。先启动服务，再读取分配给它的 URL，并按第 3 部分所示追加 `/v1` 以供 OpenAI 客户端使用。动态分配端口可以避免假定某个固定端口一定空闲。

> **注意:** JavaScript SDK 2.5.0 在下面的原生示例中使用 `ChatSession` 。它较旧的直接 `ChatClient` 已弃用，而且响应格式不同。请参阅 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

尝试将原生流式传输与 SDK 生命周期检查结合使用。将此完整的 JavaScript 2.5.0 示例保存为 `native-lifecycle.mjs` ，放在 `javascript` 中并运行 `node native-lifecycle.mjs`:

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

**预期结果:** 文本会分块传入。卸载后，该模型不再显示为由此管理器加载，但仍保留在缓存中。列表中也可能会显示其他模型。此示例不会启动 Web 服务。如果你的设备需要额外的执行提供程序设置，请查阅 [官方集成指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **故障排除:** 原生生成可能需要为模型的上下文缓存分配大量内存。如果分配失败，请关闭其他占用大量内存的应用，或尝试较小的模型，例如 `qwen2.5-0.5b`，只需更改别名即可。结果和内存需求因模型和设备而异。

Python 和 C# 开发者可以按照 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)中的完整示例进行操作，然后将结果与第 3 部分的 HTTP 示例进行比较。

### 练习 6：检查模型版本和目录更新

可用模型目录会随时间变化。在 JavaScript 2.5.0 的目录练习中，获取 `model` 后添加以下内容，以将所选变体与目录中最新的匹配版本进行比较：

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**预期结果:** ID 可能相同，也可能不同。这用于检查 SDK 的目录元数据；它不会强制刷新、下载、加载或升级模型。选择其他版本前，请检查变体、大小、许可证和硬件兼容性。相关方法记录在 [版本化目录源代码](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

旧版 Python `refresh_catalog()`, `is_model_upgradeable()`以及 `upgrade_model()` 示例属于旧版 API。尝试显式刷新或升级之前，请查阅已安装版本的 [当前参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 和迁移指南；在未经验证的 API 支持下，本实验不会声称存在等效的公共操作。

### 练习 7：比较推理模型

尝试使用设备上可用的另一个聊天模型别名。如果目录提供了 `phi-4-mini-reasoning` 适用于你硬件的版本，请使用同一道数学题，将它与另一个可用的聊天模型进行比较。Microsoft 的 [模型卡](https://huggingface.co/microsoft/Phi-4-mini-reasoning) 介绍了该模型专注于数学推理。

例如，检查 `foundry model list`中的别名后，分别运行以下内容：

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**预期结果:** 将答案与 391 进行比较，并观察响应时间和输出长度。模型可能给出不同或错误的答案。推理模型可能包含特定于模型的标记；不要假设所有模型都会公开推理过程或使用相同的标签。如果推理模型别名不可用，请改为比较两个可用的聊天模型。

如果找不到模型或无法加载，请重新列出目录，并尝试兼容的变体。更改硬件设置前，请查阅 [CLI 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) 以及适用于已安装版本的 SDK 参考文档。

---

## 要点总结

| 概念 | 所学内容 |
|---------|------------------|
| 目录与缓存 | 可用模型和已下载模型是两个不同的列表。 |
| 生命周期 | 发现 → 下载 → 加载 → 使用 → 卸载。 |
| 别名 | 简短名称有助于选择适合当前硬件的可用变体。 |
| 原生与 REST | 进程内推理不需要 Web 服务；兼容 OpenAI 的客户端可以使用可选的本地端点。 |
| 版本 | 不同代的 SDK 使用不同的 API；请使用与已安装软件包版本匹配的示例。 |

## 资源

- [当前 SDK 参考文档](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK 迁移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [推理 SDK 集成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [原生聊天补全](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 后续步骤

继续学习 [第 3 部分：通过 SDK 使用 OpenAI](part3-sdk-and-apis.md) ，了解如何将 OpenAI 客户端连接到本地模型。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->