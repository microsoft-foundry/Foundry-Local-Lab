![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 3: How to Use Foundry Local SDK with OpenAI

> **Goal:** Connect to one local model and see how e response dey come one-one.

## Overview

For Part 2, you don see how Foundry Local SDK dey prepare model. For dis lab, you go ask am question through native session or OpenAI-compatible client.

Di SDK dey manage di **control plane**: wey dey find, download, and load di model. For di **data plane**, OpenAI client fit send chat request go optional local web service, while native session dey run inside di process. Choose Python, JavaScript, or C#.

![SDK Architecture](../../../translated_images/pcm/part3-sdk-architecture.9925e51f20a277e5.webp)

## Wetin You Go Learn

By di time you finish dis lab, you go fit:

- Prepare model with Foundry Local SDK.
- Explain di optional web service and its local URL.
- Send chat completion request with native session or OpenAI SDK client.
- Explain di difference between streaming and receiving complete response.
- Compare native in-process chat with OpenAI-compatible HTTP.

---

## Wetin You Need Before You Start

Finish [Part 1](part1-getting-started.md) and [Part 2](part2-foundry-local-sdk.md). Install Python 3.11–3.14, Node.js 22 or later, or .NET 10 SDK for di track wey you choose. Di Python range cover Agent Framework dependency for di workshop requirements too.

Di C# project dey target .NET 10. See di [.NET lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

You need internet access to download packages and models di first time. Model availability and hardware support fit vary; use `foundry model list` to see di aliases wey your device get.

---

## Lab Exercises

### Exercise 1: Set Up Your Environment

Use di dependency manifest wey come with di sample wey you choose. Dis one make sure say di installed API and sample match, instead of mixing different SDK versions.

<details>
<summary><b>🐍 Python</b></summary>

From di repository root, create and activate virtual environment:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

For macOS or Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Di current Foundry package na `foundry-local-sdk`, wey you import as `foundry_local_sdk`; `openai` na im dey provide di client. Di old `foundry_local` import and `FoundryLocalManager(alias)` bootstrap na legacy APIs. See di [migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Di project dey install `foundry-local-sdk` and `openai`. Its `package.json` dey determine di SDK version: check am before you use example from another release.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Di project dey use Foundry Local and OpenAI NuGet packages. For new project, use di [current SDK project configuration](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) and its platform-specific execution-provider guidance. Old project files wey get reference to di `0.9.x` WinML package na legacy; no join their settings with current SDK instructions unless you migrate dem.

</details>

### Exercise 2: Run Streaming Chat Completion

Open di complete sample for your track and follow these steps before you run am:

1. **Initialize di manager** and get model by alias from its catalogue.
2. **Download and load di model** so e go ready for inference.
3. **Choose how to send di request:** Python and C# dey use local web service and OpenAI client. JavaScript dey create native `ChatSession`, so e no start di web service.
4. **Send chat completion** with di model wey you don load. Print each text chunk as e dey arrive, then clean up.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Read [`foundry-local.py`](../../../python/foundry-local.py), then run am from di `python` directory:

```bash
python foundry-local.py
```

Look for `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, and `model.download()` / `model.load()`. After `manager.start_web_service()`, di sample dey build OpenAI base URL from `manager.urls[0]`. Di API key na placeholder for dis local endpoint.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Read [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), then run am from di `javascript` directory:

```bash
node foundry-local.mjs
```

Di manager na wetin `FoundryLocalManager.create()`dey return. Di sample dey get and load model through `manager.catalog`, then e create `ChatSession` and `Request`. Its `for await` loop dey print text items from `processStreamingRequest()`. Dem dey clean up session, model, and manager for `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Read [`BasicChat.cs`](../../../csharp/BasicChat.cs). Di repository router dey run dis sample from di `csharp` directory:

```bash
dotnet run chat
```

Follow `CreateAsync`, catalogue lookup, download and load, then di OpenAI `ChatClient` call. For another current example, see di [official C# web-server sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

You suppose see answer to question about golden ratio. Di exact wording fit change. For di first run, downloading model or execution providers fit take time; if alias no dey available, choose another chat model from di catalogue.

> **How to Fix Problems:** If OpenAI client no fit connect, check say di web service start before dem read its URL and say di client dey use dat URL with `/v1`. No use port wey you just guess. For current setup and provider registration, compare di [official integration examples](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

For Windows, if redirected Python output cause `UnicodeEncodeError`, set `$env:PYTHONIOENCODING = "utf-8"` for PowerShell before you run di sample. Model responses fit get characters wey no dey inside terminal default encoding.

### Exercise 3: Try Different Prompts

Once your sample dey run, change one thing at a time and compare di results:

1. Change di user question. Wetin di model need to answer am?
2. Add system message wey describe di assistant role, then keep di same user question.
3. Try non-streaming completion: di client go return di complete answer instead of printing chunks as dem dey arrive. Follow di [integration guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) for your language and installed SDK.
4. Change di alias to another available chat model. Compare response time and quality, no be download size alone.

Alias na di short name wey dem use for catalogue lookup; `model.id` dey identify di variant wey you select. HTTP clients dey use dat ID for their requests, while JavaScript native session dey create am from di model object.

### Exercise 4: Try Native Chat

Di Python and C# examples above dey use local HTTP endpoint. Di JavaScript example dey use native chat, wey dey run inside di process and no need make you start dat endpoint. Dis one dey useful when your application no need external HTTP client.

Di APIs dey differ according to SDK generation. JavaScript package 2.5.0 dey support `ChatSession`; its old direct `ChatClient` don expire and dem no recommend am. Di [native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) dey show native sessions. Use di complete example and dependency versions wey belong to di API wey you choose.

---

## Main Things to Remember

| Concept | Wetin You Don Learn |
|---------|------------------|
| Control plane | Foundry Local dey prepare and manage di model. |
| Data plane | Di inference client dey send prompt and receive answer. |
| Dynamic endpoint | Read di service URL after e start and use am with `/v1`. |
| Streaming | Response dey come in chunks instead of one complete message. |
| Compatibility | Foundry Local dey support OpenAI-compatible interfaces; individual features and models fit differ. |
| Native chat | In-process inference na another option instead of local HTTP client. |

## Resources

- [Current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-compatible inference integration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chat completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Wetin to Do Next

Continue go [Part 4: How to Build RAG Application](part4-rag-fundamentals.md) to learn how to make local model answers use your own documents as evidence.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->