![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 3: Using the Foundry Local SDK with OpenAI

> **Goal:** Connect an OpenAI client to a local model and observe a streaming response.

## Overview

In Part 2 you discovered how the Foundry Local SDK prepares a model. In this lab you'll connect that model to an OpenAI-compatible client and ask it a question.

The SDK manages the **control plane**: finding, downloading, and loading the model. The OpenAI client uses the **data plane**: it sends a chat request to the optional local web service and receives the answer. Choose Python, JavaScript, or C#; each track teaches the same workflow.

![SDK Architecture](../images/part3-sdk-architecture.png)

## Learning Objectives

By the end of this lab you will be able to:

- Prepare a model with the Foundry Local SDK.
- Start the optional web service and discover its local URL.
- Connect an OpenAI SDK client and send a chat completion request.
- Explain how streaming differs from receiving a complete response.
- Identify an alternative native in-process chat API.

---

## Prerequisites

Complete [Part 1](part1-getting-started.md) and [Part 2](part2-foundry-local-sdk.md). Install Python 3.11–3.14, Node.js 22 or later, or the .NET 10 SDK for your chosen track. The Python range also covers the Agent Framework dependency in the workshop requirements.

The C# project targets .NET 10. See the [.NET lifecycle](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

You need internet access for the first package and model downloads. Model availability and hardware support vary; use `foundry model list` to see the aliases available to your device.

---

## Lab Exercises

### Exercise 1: Set Up Your Environment

Use the dependency manifest that accompanies your chosen sample. This keeps the installed API and sample together instead of mixing SDK generations.

<details>
<summary><b>🐍 Python</b></summary>

From the repository root, create and activate a virtual environment:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

On macOS or Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

The current Foundry package is `foundry-local-sdk`, imported as `foundry_local_sdk`; `openai` provides the client. The old `foundry_local` import and `FoundryLocalManager(alias)` bootstrap are legacy APIs. See the [migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

The project installs `foundry-local-sdk` and `openai`. Its `package.json` determines the SDK version: check it before using an example from another release.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

The project uses Foundry Local and OpenAI NuGet packages. For a new project, use the [current SDK project configuration](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) and its platform-specific execution-provider guidance. Older project files that reference the `0.9.x` WinML package are legacy; don't combine their settings with current SDK instructions without migrating them.

</details>

### Exercise 2: Run a Streaming Chat Completion

Open the complete sample for your track and trace these steps before running it:

1. **Initialise the manager** and get a model by alias from its catalogue.
2. **Download and load the model** so that it is ready for inference.
3. **Start the web service** and read its assigned URL. The client appends `/v1` to that URL. The samples may start the service before or after preparing the model.
4. **Send a chat completion** using the loaded model's ID. Print each text chunk as it arrives, then clean up.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Read [`foundry-local.py`](../python/foundry-local.py), then run it from the `python` directory:

```bash
python foundry-local.py
```

Look for `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, and `model.download()` / `model.load()`. After `manager.start_web_service()`, the sample builds the OpenAI base URL from `manager.urls[0]`. The API key is a placeholder for this local endpoint.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Read [`foundry-local.mjs`](../javascript/foundry-local.mjs), then run it from the `javascript` directory:

```bash
node foundry-local.mjs
```

The manager is the return value of `FoundryLocalManager.create()`. The sample gets a model from `manager.catalog`, loads it, and uses `manager.urls[0]` after starting the web service. Its `for await` loop prints streamed text. Do not use the private `FoundryLocalManager.instance` property with JavaScript SDK 1.2.0.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Read [`BasicChat.cs`](../csharp/BasicChat.cs). The repository's router runs this sample from the `csharp` directory:

```bash
dotnet run chat
```

Follow `CreateAsync`, catalogue lookup, download and load, then the OpenAI `ChatClient` call. For another current example, see the [official C# web-server sample](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

You should see a response to a question about the golden ratio. The exact wording varies. On the first run, downloading a model or execution providers can take time; if an alias is unavailable, choose another chat model from the catalogue.

> **Troubleshooting:** If the OpenAI client cannot connect, check that the web service started before its URL was read and that the client uses that URL with `/v1`. Don't substitute a guessed port. For current setup and provider registration, compare the [official integration examples](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

On Windows, if redirected Python output raises `UnicodeEncodeError`, set `$env:PYTHONIOENCODING = "utf-8"` in PowerShell before running the sample. Model responses may contain characters outside the terminal's default encoding.

### Exercise 3: Experiment with Prompts

Once your sample runs, change one thing at a time and compare the results:

1. Change the user question. What information does the model need to answer it?
2. Add a system message to describe the assistant's role, then keep the same user question.
3. Try a non-streaming completion: the client returns the complete answer rather than printing chunks as they arrive. Follow the [integration guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) for your language and installed SDK.
4. Change the alias to another available chat model. Compare response time and quality, not just download size.

The sample's `model.id` is the selected model ID used in the request; an alias is the short name used for catalogue lookup. Keep those roles distinct when editing the code.

### Exercise 4: Try Native Chat

The OpenAI client above sends requests over a local HTTP endpoint. Native chat runs in-process and doesn't require starting that endpoint. This is useful when your application doesn't need an external HTTP client.

The APIs differ by SDK generation. For example, JavaScript package 1.2.0 uses `model.createChatClient()` and its `completeStreamingChat()` returns an async iterable, not a callback. The [current native chat guide](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) instead demonstrates the newer `ChatSession` API in each language. Use the complete example and dependency versions belonging to the API you choose.

---

## Key Takeaways

| Concept | What You Learned |
|---------|------------------|
| Control plane | Foundry Local prepares and manages the model. |
| Data plane | The inference client sends a prompt and receives an answer. |
| Dynamic endpoint | Read the service URL after startup and use it with `/v1`. |
| Streaming | A response arrives in chunks instead of one complete message. |
| Compatibility | Foundry Local supports OpenAI-compatible interfaces; individual features and models can differ. |
| Native chat | In-process inference is an alternative to a local HTTP client. |

## Resources

- [Current SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK migration guide](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-compatible inference integration](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Native chat completions](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Next Steps

Continue to [Part 4: Building a RAG Application](part4-rag-fundamentals.md) to learn how to ground a local model's answers in your own documents.
