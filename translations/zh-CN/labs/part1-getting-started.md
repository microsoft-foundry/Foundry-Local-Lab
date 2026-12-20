# 第 1 部分：开始使用 Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## 什么是 Foundry Local？

[Foundry Local](https://foundrylocal.ai) 可让你运行 AI 模型 <strong>直接在你的计算机上</strong>, 无需 Azure 订阅。首次下载模型和执行提供程序需要联网；完成设置后，推理将在本地运行。它可以：

- <strong>在本地下载并运行模型</strong> 并自动针对硬件进行优化 (GPU、CPU 或 NPU)
- **提供兼容 OpenAI 的 API** 因此你可以使用熟悉的 SDK 和工具
- **无需 Azure 订阅** 或注册账号——安装后即可开始构建

可以把它想象成运行在你自己的设备上的专属私有 AI。

## 学习目标

完成本实验后，你将能够：

- 在你的操作系统上安装 Foundry Local CLI
- 了解模型别名是什么以及它们的工作方式
- 下载并运行你的第一个本地 AI 模型
- 从命令行向本地模型发送聊天消息
- 了解本地 AI 模型与云托管 AI 模型之间的区别

---

## 先决条件

### 系统要求

| 要求 | 最低配置 | 推荐配置 |
|-------------|---------|-------------|
| **RAM** | 因模型而异 | 工作坊示例需要 8 GB 或更多 |
| <strong>磁盘空间</strong> | 因模型和执行提供程序而异 | 工作坊下载需要 10 GB 可用空间 |
| **CPU / GPU / NPU** | 受支持的设备和执行提供程序 | 请查看 [硬件指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) 以了解你的设备 |
| <strong>操作系统</strong> | Windows、搭载 Apple 芯片的 macOS，或受支持的 Linux 系统 | 请参阅 [平台信息](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **注意:** 别名会为你的硬件选择一个可用变体。可用的 CPU、GPU 和 NPU 提供程序取决于你的设备、驱动程序和模型。

### 安装 Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** 请参阅 [Foundry Local 发布版本](https://github.com/microsoft/Foundry-Local/releases) 以了解可用的 Linux 软件包和平台要求。

验证安装：
```bash
foundry --version
```

---

## 实验练习

### 练习 1：浏览可用模型

Foundry Local 包含一个经过预优化的开源模型目录。列出这些模型：

```bash
foundry model list
```

目录中包含聊天模型，例如 `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` 和 `qwen3-0.6b`，以及语音模型，例如 `whisper-base` 和 `whisper-large-v3-turbo`。不同模型变体的可用性、下载大小和支持的功能各不相同。使用 `foundry model info <alias>` 和 `foundry model list --variants` 检查当前目录。

> **什么是模型别名?** 像 `phi-3.5-mini` 这样的别名是简短的模型名称。Foundry Local 会为你的硬件选择一个可用变体；如果需要特定设备的变体，请指定变体 ID。

### 练习 2：运行你的第一个模型

下载模型并开始交互式聊天：

```bash
foundry run phi-3.5-mini
```

首次运行时，Foundry Local 将：
1. 检测你的硬件
2. 下载最合适的模型变体 (这可能需要几分钟)
3. 将模型加载到内存中
4. 启动交互式聊天会话

尝试向它提问：
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

输入 `exit` 或按 `Ctrl+C` 退出。

### 练习 3：预下载模型

如果你想下载模型但不启动聊天：

```bash
foundry model download phi-3.5-mini
```

查看你的设备上已下载的模型：

```bash
foundry cache list
```

### 练习 4：了解架构

SDK 可以在你的应用程序中运行推理，也可以选择性地提供 **本地 HTTP 服务** 并通过兼容 OpenAI 的 REST API 提供服务。本工作坊中基于服务的示例：

1. 当客户端需要通过 HTTP 访问时，启动本地服务。
2. 查找其端点，而不要假定端口号。使用 `foundry server status` 访问 CLI 服务；对于由 SDK 管理的服务，请使用 SDK 提供的端点信息。
3. 使用兼容的客户端库向该端点发送请求。

![Foundry Local 架构](../../../translated_images/zh-CN/part1-architecture.f6887b84d23f9e1d.webp)

> **重要提示:** 本地服务可以使用动态端口或配置的端口。发送请求前请检查当前端点；不要假定示例端口与你的计算机相同。

---

## 要点回顾

| 概念 | 你学到的内容 |
|---------|------------------|
| 设备端 AI | 推理在你的设备上运行；首次下载模型和提供程序需要联网 |
| 模型别名 | 类似于 `phi-3.5-mini` 这样的别名会自动为你的硬件选择最佳变体 |
| 服务端口 | 检查服务端点，而不要假定端口号 |
| CLI 和 SDK | 使用 CLI (`foundry run`) 或使用 SDK；SDK 的 HTTP 服务是可选的 |

---

## 后续步骤

继续学习 [第 2 部分：深入了解 Foundry Local SDK](part2-foundry-local-sdk.md) 掌握用于以编程方式管理模型、服务和缓存的 SDK API。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->