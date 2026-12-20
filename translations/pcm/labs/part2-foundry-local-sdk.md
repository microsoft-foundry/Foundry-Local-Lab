![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 2: Deep Dive inside Foundry Local SDK

> **Goal:** Use Foundry Local SDK to find and manage local models, and sabi when to use local web service.

## Overview

For Part 1, you use Foundry Local command-line interface (CLI) to explore models. Now you fit do the same work from inside app with software development kit (SDK). Think of the SDK as the part of your app wey dey prepare model; your chat code fit then use am to answer questions.

You go explore model lifecycle for Python, JavaScript, or C#. Choose one language and do the exercises at your own pace. The [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) na the official reference for the complete API.

## Learning Objectives

By the time you finish this lab, you go fit:

- Explain the difference between CLI and SDK.
- Set up manager and find models for its catalogue.
- Describe the difference between downloading, loading, and unloading model.
- Explain aliases, hardware variants, and execution providers.
- Choose between native inference and optional local web service.

---

## Prerequisites

Complete [Part 1](part1-getting-started.md). For the workshop examples, use Python 3.11–3.14, Node.js 22 or newer, or .NET 10 SDK. Python version range also covers the Agent Framework dependency wey later exercises use.

CLI dey useful for exploring the catalogue, but the current SDK no need CLI on the end-user device wey dey run the app. You need internet access to download packages and models the first time, and maybe execution providers too.

> **Note:** The workshop C# project dey target .NET 10, wey be long-term support release. Support for .NET 9 end on 10 November 2026; see [.NET lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Concept: SDK and CLI

Both tools dey manage local models, but dem serve different needs. Use CLI interactively; use SDK when your program need manage models by itself.

| Task | CLI | SDK |
|------|-----|-----|
| Find models | `foundry model list` | Browse manager catalogue |
| Download model | `foundry model download <alias>` | Download through model object |
| Check server | `foundry server status` | Start optional web service and read its URLs |
| Run inference | CLI commands | Native in-process inference or OpenAI-compatible local endpoint |

The **control plane** dey prepare the model: e dey find am, download am, load am, and unload am. The **data plane** dey handle inference: sending prompt and receiving the response wey model generate. Native inference no need HTTP server; external inference SDK dey use the optional local web service.

---

## Lab Exercises

### Exercise 1: Install SDK

Use the workshop project dependency file, no mix code from different SDK generations. Check the files for your checkout to know the versions wey dem actually install.

<details>
<summary><h3>🐍 Python</h3></summary>

From repository root, create virtual environment and activate am:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS or Linux, use:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The current package na `foundry-local-sdk`, wey you import as `foundry_local_sdk`. The old `foundry_local` import and constructor bootstrap na for the legacy SDK; see the [migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

The workshop `package.json` pin dey set `foundry-local-sdk` version 2.5.0. The v2 JavaScript source dey inside [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); the old `sdk/js` directory dey describe the legacy implementation. No mix examples from different package major versions.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

For new project, the [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) dey use `Microsoft.AI.Foundry.Local`. Its platform-specific project settings, runtime identifier, and optional Linux GPU dependencies matter: follow that reference and the [official web-server project](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), no copy old WinML package range. The [NuGet package page](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) dey list the versions wey don release.

> **Note:** The official sample project configuration fit still target .NET 9. Check the target and change am to supported framework before you use am for new project; confirm say e work for your platform.

</details>

### Exercise 2: Explore Catalogue

A **catalogue** dey list models wey SDK fit access; e no mean say dem don download every model. Start with the short quickstart for your language inside the [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). E go create manager and list models without loading any one.

| Language | Setup and catalogue |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, then `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, then `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, then `FoundryLocalManager.Instance.GetCatalogAsync()` and `ListModelsAsync()` |

The Python singleton access na part of the current Python API. For JavaScript 2.5.0, use the manager wey `create()` return and dispose am when you finish.

<details>
<summary><h3>🐍 Python</h3></summary>

Save this example as `inspect_catalog.py` inside `python`, then run `python inspect_catalog.py` from that directory:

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

**Wetin you suppose see:** The count and up to ten aliases go show. This listing no download any model. The manager go close even if listing fail.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Try this complete JavaScript 2.5.0 example after you install the workshop dependencies. Save am as `inspect-catalog.mjs` inside `javascript`, then run `node inspect-catalog.mjs`:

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

**Wetin you suppose see:** You go see the number of aliases, the selected ID, and the IDs and available metadata for the variants of that alias. The number and fields dey differ by device and catalogue. If that alias no dey there, choose one from `foundry model list`. Checking the catalogue no download the model. This example follow the [versioned JavaScript model API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) and [metadata types](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

Inside [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), put the following immediately after `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Run `dotnet run chat` from `csharp`. **Wetin you suppose see:** The count and up to ten aliases go show before the sample continue to download and load the model wey e choose. This snippet na addition to the method wey dey there already, no be standalone program.

</details>

To check metadata across tracks, use `foundry model info phi-3.5-mini` and `foundry model list --variants` without depending on fields from the old `FoundryModelInfo` API.

### Exercise 3: Download, Load, and Unload

Now follow the model journey. A **cache** na storage for disk; loading dey move the selected model into the runtime for inference. Unloading dey release am from memory but e no delete the downloaded copy wey dey cache.

1. Choose alias from `foundry model list` or the SDK catalogue. An **alias** na short name like `phi-4-mini`, `phi-3.5-mini`, or `qwen2.5-0.5b`.
2. Get the model object with `manager.catalog.get_model(alias)` for Python, `await manager.catalog.getModel(alias)` for JavaScript, or `await catalog.GetModelAsync(alias)` for C#.
3. Check say the lookup work. Download the model if e need am, then load am. After you use am, unload am and clean up resources.

For complete chat example, read the matching workshop sample: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), or [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). Part 3 go guide you through how to run am. The Python and JavaScript samples use `finally` to clean up; the C# sample dey unload for the normal path, so add cleanup wey fit handle errors when you adapt am.

| Step | Python | JavaScript | C# |
|------|--------|------------|----|
| Download | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Load | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Unload | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

These na separate operations on the model wey you get for step 2, no be standalone programs. The downloaded copy go remain for cache after unloading, so later run fit use am again.

Try the full lifecycle with CLI first; change the alias if e no dey available:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Wetin you suppose see:** The cached model go still dey listed after dem unload am. The first download fit take time. These commands dey manage the CLI daemon; SDK apps dey manage their own in-process runtime and fit get different settings or cache locations. No assume say the list of models wey daemon don load na the same as the list wey SDK app don load. See the [CLI reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

To see the same lifecycle through SDK, use the complete JavaScript example for Exercise 5 below. E dey check cached and loaded models through its own manager before and after the operation.

> **Tip:** The first download fit take several minutes and plenty disk space. Availability, model size, and compatible hardware fit change, so check the live catalogue instead of relying on fixed list. The [upstream project](https://github.com/microsoft/Foundry-Local) dey describe model families like GPT-OSS, Qwen, DeepSeek, Mistral, and Phi; no be every model or variant dey available for every device.

### Exercise 4: Understand Variants and Hardware

A **variant** na model wey dem prepare for particular runtime or device. An **execution provider** (EP) dey connect inference to hardware like CPU, GPU, or NPU. Alias dey allow SDK choose available variant wey fit work; e no guarantee particular device or the best performance for every setup.

Run `foundry model list --variants` and `foundry model info <alias>` to check the available options. For metadata and selection methods wey concern SDK, check the reference for the version wey you install.

Metadata fit help you compare the model task, size, licence, and available variants before downloading. Check these details for the live catalogue; model wey fit chat no necessarily fit speech transcription or tool calling.

The current [inference integration guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) get examples wey dey register execution providers. Hardware support and setup dey differ by platform and package version. No assume say separate WinML package dey needed, or say particular NPU provider dey available: check the official project configuration and the providers wey your device fit use.

### Exercise 5: Native Inference or Local HTTP?

Native inference dey run inside the application process. E dey useful as starting point when na only that app need the model. The [native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) get complete, current examples for each language.

The local web service dey provide OpenAI-compatible REST endpoint. Use am when OpenAI SDK or another HTTP client need to call the model. Start the service before you read the URL wey dem assign am, then add `/v1` for the OpenAI client as Part 3 show. Port wey dem assign automatically dey prevent you from assuming say fixed port dey free.

> **Note:** JavaScript SDK 2.5.0 dey use `ChatSession` for the native example below. Its old direct `ChatClient` don depreciate and e get different response format. See the [native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Try native streaming and SDK lifecycle checking together. Save this complete JavaScript 2.5.0 example as `native-lifecycle.mjs` inside `javascript` and run `node native-lifecycle.mjs`:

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

**Wetin you suppose see:** Text go show in chunks. After unloading, this manager no go show the model as loaded again, but e go still dey cached. Other models fit also show for the lists. This example no start the web service. If your device need extra execution-provider setup, check the [official integration guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Troubleshooting:** Native generation fit need plenty memory for the model context cache. If e no fit allocate am, close other apps wey dey use plenty memory or try smaller model, like `qwen2.5-0.5b`, by changing the alias. Results and memory wey dem need dey different for each model and device.

Python and C# learners fit follow the complete examples wey dey inside the [native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), then compare the results with their Part 3 HTTP sample.

### Exercise 6: Check Model Versions and Catalogue Updates

The models wey dey available for catalogue dey change as time dey go. For the JavaScript 2.5.0 catalogue exercise, add the following after you don get `model` to compare the variant wey dem select with the latest matching version for the catalogue:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Expected outcome:** The IDs fit match or differ. This dey check the SDK catalogue metadata; e no dey force refresh, download, load, or upgrade any model. Check the variant, size, licence, and whether the hardware fit run am before you choose another version. Dem document the method for the [versioned catalogue source](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

The old Python `refresh_catalog()`, `is_model_upgradeable()`, and `upgrade_model()` examples na for old API. Check the [current reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) and migration guide for the version wey you install before you try to refresh or upgrade am by yourself; this lab no dey claim say equivalent public operation dey, unless dem don verify the API.

### Exercise 7: Compare a Reasoning Model

Try another chat-model alias wey dey available for your device. If the catalogue get `phi-4-mini-reasoning` wey fit work with your hardware, compare am with another chat model using the same maths question. Microsoft's [model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) talk about how e focus on mathematical reasoning.

For example, after you check the aliases inside `foundry model list`, run each one separately:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Expected outcome:** Compare the answers with 391, and check the response time and how long the output be. The models fit give different answers or wrong answers. A reasoning model fit include markers wey belong to that model; no assume say all models dey show reasoning or use the same tags. If the reasoning alias no dey available, compare two chat models wey dey available instead.

If you no fit find or load one model, list the catalogue again and try a variant wey fit work. Check the [CLI reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) and the SDK reference for the version wey you install before you change hardware settings.

---

## Key Takeaways

| Concept | Wetin You Don Learn |
|---------|------------------|
| Catalogue and cache | Models wey dey available and models wey you don download na two different lists. |
| Lifecycle | Discover → download → load → use → unload. |
| Aliases | Short names dey help you choose hardware variant wey fit work and dey available. |
| Native and REST | Inference wey dey run inside the process no need web service; clients wey fit work with OpenAI dey use the local endpoint wey optional. |
| Versions | Different SDK generations get different APIs; use examples wey match the package wey you install. |

## Resources

- [Current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Inference SDK integration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chat completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Next Steps

Continue go [Part 3: Using the SDK with OpenAI](part3-sdk-and-apis.md) to connect OpenAI client to local model.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->