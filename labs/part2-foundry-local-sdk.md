![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 2: Foundry Local SDK Deep Dive

> **Goal:** Use the Foundry Local SDK to discover and manage local models, and understand when to use a local web service.

## Overview

In Part 1 you used the Foundry Local command-line interface (CLI) to explore models. Now you can do the same work from an application using a software development kit (SDK). Think of the SDK as the part of your application that prepares a model; your chat code can then use it to answer questions.

You'll explore the model lifecycle in Python, JavaScript, or C#. Choose one language and take the exercises at your own pace. The [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) is the authoritative reference for the complete API.

## Learning Objectives

By the end of this lab you will be able to:

- Explain the difference between the CLI and the SDK.
- Initialise a manager and find models in its catalogue.
- Describe the difference between downloading, loading, and unloading a model.
- Explain aliases, hardware variants, and execution providers.
- Choose between native inference and the optional local web service.

---

## Prerequisites

Complete [Part 1](part1-getting-started.md). For the workshop examples, use Python 3.11–3.14, Node.js 22 or later, or the .NET 10 SDK. Python's range also accounts for the Agent Framework dependency used in later exercises.

The CLI is useful for exploring the catalogue, but the current SDK does not require the CLI on an application's end-user device. You need internet access for initial package, model, and potentially execution-provider downloads.

> **Note:** The workshop C# project targets .NET 10, a long-term support release. .NET 9 reached end of support on 10 November 2026; see the [.NET lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## Concept: SDK and CLI

Both tools manage local models, but they serve different needs. Use the CLI interactively; use the SDK when your program needs to manage models itself.

| Task | CLI | SDK |
|------|-----|-----|
| Discover models | `foundry model list` | Browse the manager's catalogue |
| Download a model | `foundry model download <alias>` | Download through a model object |
| Inspect the server | `foundry server status` | Start the optional web service and read its URLs |
| Run inference | CLI commands | Native in-process inference or an OpenAI-compatible local endpoint |

The **control plane** prepares the model: it discovers, downloads, loads, and unloads it. The **data plane** handles inference: sending a prompt and receiving the generated response. Native inference doesn't need an HTTP server; an external inference SDK uses the optional local web service.

---

## Lab Exercises

### Exercise 1: Install the SDK

Use the workshop project's dependency file, rather than combining code from different SDK generations. Check the files in your checkout for the versions actually installed.

<details>
<summary><h3>🐍 Python</h3></summary>

From the repository root, create a virtual environment and activate it:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux, use:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The current package is `foundry-local-sdk`, imported as `foundry_local_sdk`. The older `foundry_local` import and constructor bootstrap belong to the legacy SDK; see the [migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

The workshop's `package.json` pins `foundry-local-sdk` 2.5.0. The v2 JavaScript source is under [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); the older `sdk/js` directory describes the legacy implementation. Don't mix examples from different package major versions.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

For a new project, the [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) uses `Microsoft.AI.Foundry.Local`. Its platform-specific project settings, runtime identifier, and optional Linux GPU dependencies matter: follow that reference and the [official web-server project](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server), rather than copying an old WinML package range. The [NuGet package page](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) lists published versions.

> **Note:** The official sample's project configuration may itself target .NET 9. Check its target and adapt it to a supported framework before using it as a new project; verify the result on your platform.

</details>

### Exercise 2: Explore the Catalogue

A **catalogue** lists models available to the SDK; it does not mean every model has been downloaded. Start with the short quickstart for your language in the [current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). It creates a manager and lists models without loading one.

| Language | Initialisation and catalogue |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`, then `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`, then `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`, then `FoundryLocalManager.Instance.GetCatalogAsync()` and `ListModelsAsync()` |

The Python singleton access is part of the current Python API. In JavaScript 2.5.0, use the manager returned by `create()` and dispose it when finished.

<details>
<summary><h3>🐍 Python</h3></summary>

Save this example as `inspect_catalog.py` in `python`, then run `python inspect_catalog.py` from that directory:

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

**Expected outcome:** The count and up to ten aliases appear. No model is downloaded by this listing. The manager is closed even if listing fails.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

Try this complete JavaScript 2.5.0 example after installing the workshop dependencies. Save it as `inspect-catalog.mjs` in `javascript`, then run `node inspect-catalog.mjs`:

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

**Expected outcome:** You see the number of aliases, the selected ID, and the IDs and available metadata for that alias's variants. The number and fields vary by device and catalogue. If that alias is absent, choose one from `foundry model list`. Inspecting the catalogue doesn't download the model. This example follows the [versioned JavaScript model API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) and [metadata types](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

In [`csharp/BasicChat.cs`](../csharp/BasicChat.cs), insert the following immediately after `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

Run `dotnet run chat` from `csharp`. **Expected outcome:** The count and up to ten aliases appear before the sample continues to download and load its chosen model. This snippet is an addition to the existing method, not a standalone program.

</details>

To inspect metadata across tracks, use `foundry model info phi-3.5-mini` and `foundry model list --variants` without relying on fields from the old `FoundryModelInfo` API.

### Exercise 3: Download, Load, and Unload

Now follow the model's journey. A **cache** is storage on disk; loading moves the selected model into the runtime for inference. Unloading releases it from memory but doesn't delete the cached download.

1. Choose an alias from `foundry model list` or the SDK catalogue. An **alias** is a short name such as `phi-4-mini`, `phi-3.5-mini`, or `qwen2.5-0.5b`.
2. Obtain the model object with `manager.catalog.get_model(alias)` in Python, `await manager.catalog.getModel(alias)` in JavaScript, or `await catalog.GetModelAsync(alias)` in C#.
3. Check that the lookup succeeded. Download if needed, then load it. After use, unload it and clean up resources.

For a complete chat example, read the matching workshop sample: [`python/foundry-local.py`](../python/foundry-local.py), [`javascript/foundry-local.mjs`](../javascript/foundry-local.mjs), or [`csharp/BasicChat.cs`](../csharp/BasicChat.cs). Part 3 guides you through running it. The Python and JavaScript samples use `finally` for cleanup; the C# sample unloads on its normal path, so add error-safe cleanup when adapting it.

| Step | Python | JavaScript | C# |
|------|--------|------------|----|
| Download | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| Load | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| Unload | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

These are individual operations on the model you obtained in step 2, not standalone programs. The downloaded copy remains in the cache after unloading, so a later run can reuse it.

Try the full lifecycle with the CLI first; replace the alias if it isn't available:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**Expected outcome:** The cached model remains listed after it is unloaded. The first download may take time. These commands manage the CLI's daemon; SDK applications manage their own in-process runtime and may have different configuration or cache locations. Don't assume the daemon's loaded-model list is the SDK application's loaded list. See the [CLI reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

For an SDK view of the same lifecycle, use the complete JavaScript example in Exercise 5 below. It checks cached and loaded models through its own manager before and after the operation.

> **Tip:** A first download can take several minutes and substantial disk space. Availability, model size, and compatible hardware can change, so check the live catalogue rather than relying on a fixed list. The [upstream project](https://github.com/microsoft/Foundry-Local) describes model families including GPT-OSS, Qwen, DeepSeek, Mistral, and Phi; not every model or variant is available on every device.

### Exercise 4: Understand Variants and Hardware

A **variant** is a model prepared for a particular runtime or device. An **execution provider** (EP) connects inference to hardware such as a CPU, GPU, or NPU. An alias lets the SDK select a suitable available variant; it doesn't guarantee a particular device or best performance in every configuration.

Run `foundry model list --variants` and `foundry model info <alias>` to inspect the available choices. For SDK-specific metadata and selection methods, consult the reference for the installed version.

Metadata can help you compare the model's task, size, licence, and available variants before downloading. Check these details in the live catalogue; a model suited to chat isn't necessarily suitable for speech transcription or tool calling.

The current [inference integration guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) includes execution-provider registration in its examples. Hardware support and setup differ by platform and package version. Don't assume a separate WinML package, or that a specific NPU provider is present: check the official project configuration and your device's available providers.

### Exercise 5: Native Inference or Local HTTP?

Native inference runs in the application process. It is a useful starting point when only that application needs the model. The [native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) provides complete current examples for each language.

The local web service exposes an OpenAI-compatible REST endpoint. Use it when an OpenAI SDK or another HTTP client needs to call the model. Start the service before reading its assigned URL, and append `/v1` for the OpenAI client as shown in Part 3. A dynamically assigned port avoids assuming that a fixed port is free.

> **Note:** JavaScript SDK 2.5.0 uses `ChatSession` for the native example below. Its older direct `ChatClient` is deprecated and has a different response format. See the [native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

Try native streaming and SDK lifecycle inspection together. Save this complete JavaScript 2.5.0 example as `native-lifecycle.mjs` in `javascript` and run `node native-lifecycle.mjs`:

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

**Expected outcome:** Text arrives in chunks. After unloading, the model no longer appears as loaded by this manager, but remains cached. Other models may also appear in the lists. This example does not start the web service. If your device needs additional execution-provider setup, consult the [official integration guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **Troubleshooting:** Native generation can require substantial memory for the model's context cache. If allocation fails, close other memory-intensive applications or try a smaller model, such as `qwen2.5-0.5b`, by changing the alias. Results and memory requirements vary by model and device.

Python and C# learners can follow the complete examples in the [native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), then compare the results with their Part 3 HTTP sample.

### Exercise 6: Check Model Versions and Catalogue Updates

The available model catalogue changes over time. In the JavaScript 2.5.0 catalogue exercise, add the following after obtaining `model` to compare the selected variant with the catalogue's latest matching version:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**Expected outcome:** The IDs can match or differ. This checks the SDK's catalogue metadata; it does not force a refresh, download, load, or upgrade a model. Review the variant, size, licence, and hardware compatibility before choosing a different version. The method is documented in the [versioned catalogue source](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

The old Python `refresh_catalog()`, `is_model_upgradeable()`, and `upgrade_model()` examples belong to a legacy API. Check the installed version's [current reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) and migration guide before attempting an explicit refresh or upgrade; this lab does not claim an equivalent public operation without a verified API.

### Exercise 7: Compare a Reasoning Model

Try a second chat-model alias available on your device. If the catalogue offers `phi-4-mini-reasoning` for your hardware, compare it with another available chat model using the same maths question. Microsoft's [model card](https://huggingface.co/microsoft/Phi-4-mini-reasoning) describes its focus on mathematical reasoning.

For example, after checking the aliases in `foundry model list`, run the following separately:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**Expected outcome:** Compare the answers with 391 and observe response time and output length. The models may give different or incorrect answers. A reasoning model may include model-specific markers; don't assume all models expose reasoning or use the same tags. If the reasoning alias is unavailable, compare two available chat models instead.

If a model isn't found or won't load, list the catalogue again and try a compatible variant. Check the [CLI reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) and the SDK reference for your installed version before changing hardware settings.

---

## Key Takeaways

| Concept | What You Learned |
|---------|------------------|
| Catalogue and cache | Available models and downloaded models are different lists. |
| Lifecycle | Discover → download → load → use → unload. |
| Aliases | Short names help select a suitable available hardware variant. |
| Native and REST | In-process inference doesn't require a web service; OpenAI-compatible clients use the optional local endpoint. |
| Versions | SDK generations have different APIs; use examples matched to your installed package. |

## Resources

- [Current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Inference SDK integration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chat completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Next Steps

Continue to [Part 3: Using the SDK with OpenAI](part3-sdk-and-apis.md) to connect an OpenAI client to a local model.
