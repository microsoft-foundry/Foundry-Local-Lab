# Part 1: Make You Start With Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Wetin Be Foundry Local?

[Foundry Local](https://foundrylocal.ai) dey let you run AI models **direct for your computer**, without Azure subscription. Internet connection dey needed to download the first model and execution providers; after setup, inference dey run for your computer. E dey:

- **Download and run models for your computer** with automatic hardware optimisation (GPU, CPU, or NPU)
- **Provide OpenAI-compatible API** so you fit use SDKs and tools wey you sabi
- **No Azure subscription needed** or sign-up - just install am and start to build

Think of am as your own private AI wey dey run completely for your machine.

## Wetin You Go Learn

By the time you finish this lab, you go fit:

- Install Foundry Local CLI for your operating system
- Understand wetin model aliases be and how dem dey work
- Download and run your first local AI model
- Send chat message to local model from command line
- Understand the difference between local and cloud-hosted AI models

---

## Wetin You Need Before You Start

### System Requirements

| Requirement | Minimum | Recommended |
|-------------|---------|-------------|
| **RAM** | E dey depend on the model | 8 GB or more for workshop examples |
| **Disk space** | E dey depend on the model and execution provider | 10 GB free space for workshop downloads |
| **CPU / GPU / NPU** | Device and execution provider wey dem support | Check the [hardware guidance](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) for your device |
| **OS** | Windows, macOS for Apple silicon, or Linux wey dem support | See the [platform information](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Note:** Alias dey choose one available variant wey fit your hardware. The CPU, GPU, and NPU providers wey dey available depend on your device, drivers, and model.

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

**Linux:** See the [Foundry Local releases](https://github.com/microsoft/Foundry-Local/releases) for Linux packages wey dey available and platform requirements.

Check say the installation don work:
```bash
foundry --version
```

---

## Lab Exercises

### Exercise 1: Explore Models Wey Dey Available

Foundry Local get catalogue of open-source models wey dem don optimise before. List dem:

```bash
foundry model list
```

The catalogue get chat models like `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` and `qwen3-0.6b`, and speech models like `whisper-base` and `whisper-large-v3-turbo`. Availability, download size, and features wey dem support dey differ by model variant. Use `foundry model info <alias>` and `foundry model list --variants` to check the catalogue wey dey now.

> **Wetin be model alias?** Alias like `phi-3.5-mini` na short model name. Foundry Local dey choose variant wey dey available for your hardware; specify variant ID if you need one particular device.

### Exercise 2: Run Your First Model

Download model and start to chat with am interactively:

```bash
foundry run phi-3.5-mini
```

The first time wey you run this, Foundry Local go:
1. Detect your hardware
2. Download the model variant wey dey best (this fit take some minutes)
3. Load the model enter memory
4. Start interactive chat session

Try ask am some questions:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Type `exit` or press `Ctrl+C` to quit.

### Exercise 3: Download Model Beforehand

If you wan download model without starting chat:

```bash
foundry model download phi-3.5-mini
```

Check which models don already download for your machine:

```bash
foundry cache list
```

### Exercise 4: Understand the Architecture

SDK fit run inference inside your application, or e fit expose optional **local HTTP service** wey get OpenAI-compatible REST API. For the service-based examples for this workshop:

1. Start the local service when your client need HTTP access.
2. Find the endpoint instead of just assuming say e get one port. Use `foundry server status` for the CLI service, or the SDK endpoint information for service wey SDK manage.
3. Use client library wey dey compatible to send requests go that endpoint.

![Foundry Local Architecture](../../../translated_images/pcm/part1-architecture.f6887b84d23f9e1d.webp)

> **Important:** Local service fit use dynamic port or port wey dem configure. Check the endpoint wey e dey use now before you send requests; no assume say example port go match your machine.

---

## Important Things to Remember

| Concept | Wetin You Don Learn |
|---------|------------------|
| On-device AI | Inference dey run for your device; you need internet to download the first model and providers |
| Model aliases | Aliases like `phi-3.5-mini` dey automatically choose the variant wey best for your hardware |
| Service ports | Check service endpoint instead of assuming say e get one port |
| CLI and SDK | Use CLI (`foundry run`) or SDK; the SDK HTTP service na optional |

---

## Wetin to Do Next

Continue go [Part 2: Deep Dive Into Foundry Local SDK](part2-foundry-local-sdk.md) to sabi the SDK API well for managing models, services, and caching with code.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->