# Part 1: Getting Started with Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## What is Foundry Local?

[Foundry Local](https://foundrylocal.ai) lets you run AI models **directly on your computer**, without an Azure subscription. An internet connection is needed for the initial model and execution-provider downloads; inference runs locally after setup. It:

- **Downloads and runs models locally** with automatic hardware optimisation (GPU, CPU, or NPU)
- **Provides an OpenAI-compatible API** so you can use familiar SDKs and tools
- **Requires no Azure subscription** or sign-up - just install and start building

Think of it as having your own private AI that runs entirely on your machine.

## Learning Objectives

By the end of this lab you will be able to:

- Install the Foundry Local CLI on your operating system
- Understand what model aliases are and how they work
- Download and run your first local AI model
- Send a chat message to a local model from the command line
- Understand the difference between local and cloud-hosted AI models

---

## Prerequisites

### System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| **RAM** | Varies by model | 8 GB or more for workshop examples |
| **Disk space** | Varies by model and execution provider | 10 GB free for workshop downloads |
| **CPU / GPU / NPU** | A supported device and execution provider | Check the [hardware guidance](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) for your device |
| **OS** | Windows, macOS on Apple silicon, or supported Linux | See the [platform information](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Note:** An alias selects an available variant for your hardware. The available CPU, GPU and NPU providers depend on your device, drivers and model.

### Install Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** See the [Foundry Local releases](https://github.com/microsoft/Foundry-Local/releases) for available Linux packages and platform requirements.

Verify the installation:
```bash
foundry --version
```

---

## Lab Exercises

### Exercise 1: Explore Available Models

Foundry Local includes a catalog of pre-optimised open-source models. List them:

```bash
foundry model list
```

The catalogue includes chat models such as `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` and `qwen3-0.6b`, and speech models such as `whisper-base` and `whisper-large-v3-turbo`. Availability, download size and supported features vary by model variant. Use `foundry model info <alias>` and `foundry model list --variants` to inspect the current catalogue.

> **What is a model alias?** An alias such as `phi-3.5-mini` is a short model name. Foundry Local selects an available variant for your hardware; specify a variant ID if you need a particular device.

### Exercise 2: Run Your First Model

Download and start chatting with a model interactively:

```bash
foundry run phi-3.5-mini
```

The first time you run this, Foundry Local will:
1. Detect your hardware
2. Download the optimal model variant (this may take a few minutes)
3. Load the model into memory
4. Start an interactive chat session

Try asking it some questions:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Type `exit` or press `Ctrl+C` to quit.

### Exercise 3: Pre-download a Model

If you want to download a model without starting a chat:

```bash
foundry model download phi-3.5-mini
```

Check which models are already downloaded on your machine:

```bash
foundry cache list
```

### Exercise 4: Understand the Architecture

The SDK can run inference in your application, or expose an optional **local HTTP service** with an OpenAI-compatible REST API. For the service-based examples in this workshop:

1. Start the local service when your client needs HTTP access.
2. Discover its endpoint instead of assuming a port. Use `foundry server status` for the CLI service or the SDK's endpoint information for an SDK-managed service.
3. Use a compatible client library to send requests to that endpoint.

![Foundry Local Architecture](../images/part1-architecture.png)

> **Important:** A local service can use a dynamic port or a configured port. Check its current endpoint before sending requests; don't assume an example port matches your machine.

---

## Key Takeaways

| Concept | What You Learned |
|---------|------------------|
| On-device AI | Inference runs on your device; initial model and provider downloads need internet access |
| Model aliases | Aliases like `phi-3.5-mini` automatically select the best variant for your hardware |
| Service ports | Check the service endpoint instead of assuming a port |
| CLI and SDK | Use the CLI (`foundry run`) or the SDK; the SDK's HTTP service is optional |

---

## Next Steps

Continue to [Part 2: Foundry Local SDK Deep Dive](part2-foundry-local-sdk.md) to master the SDK API for managing models, services, and caching programmatically.
