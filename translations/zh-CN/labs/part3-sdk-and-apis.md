![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 3 部分：使用 Foundry Local SDK 和 OpenAI

> **目标:** 连接到本地模型并观察流式响应。

## 概述

在第 2 部分中，你了解了 Foundry Local SDK 如何准备模型。在本实验中，你将通过原生会话或兼容 OpenAI 的客户端向模型提问。

SDK 管理 <strong>控制平面</strong>: 查找、下载和加载模型。对于 <strong>数据平面</strong>, OpenAI 客户端可以向可选的本地 Web 服务发送聊天请求，而原生会话则在进程内运行。请选择 Python、JavaScript 或 C#.

![SDK 架构](../../../translated_images/zh-CN/part3-sdk-architecture.9925e51f20a277e5.webp)

## 学习目标

完成本实验后，你将能够：

- 使用 Foundry Local SDK 准备模型。
- 说明可选 Web 服务及其本地 URL。
- 使用原生会话或 OpenAI SDK 客户端发送聊天补全请求。
- 说明流式响应与接收完整响应的区别。
- 比较进程内原生聊天与兼容 OpenAI 的 HTTP。

---

## 先决条件

完成 [第 1 部分](part1-getting-started.md) 和 [第 2 部分](part2-foundry-local-sdk.md)。为所选路线安装 Python 3.11–3.14、Node.js 22 或更高版本，或 .NET 10 SDK。Python 版本范围也涵盖了研讨会 requirements 中的 Agent Framework 依赖项。

该 C# 项目面向 .NET 10。请参阅 [.NET 生命周期](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

首次下载软件包和模型时需要联网。模型可用性和硬件支持因设备而异；使用 `foundry model list` 查看设备可用的别名。

---

## 实验练习

### 练习 1：设置环境

请使用与你选择的示例配套的依赖项清单。这样可以确保安装的 API 与示例相匹配，而不会混用不同代的 SDK。

<details>
<summary><b>🐍 Python</b></summary>

在仓库根目录中创建并激活虚拟环境：

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

在 macOS 或 Linux 上：

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

当前 Foundry 软件包为 `foundry-local-sdk`，导入名称为 `foundry_local_sdk`; `openai` 提供客户端。旧的 `foundry_local` 导入和 `FoundryLocalManager(alias)` bootstrap 属于旧版 API。请参阅 [迁移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

该项目会安装 `foundry-local-sdk` 和 `openai`。其 `package.json` 决定了 SDK 版本：使用其他版本中的示例前，请先检查版本。

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

该项目使用 Foundry Local 和 OpenAI NuGet 软件包。对于新项目，请使用 [当前 SDK 项目配置](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) 及其特定于平台的执行提供程序指南。引用 `0.9.x` WinML 软件包的旧项目文件已过时；迁移之前，不要将它们的设置与当前 SDK 说明混用。

</details>

### 练习 2：运行流式聊天补全

打开所选路线的完整示例，并在运行前逐步了解以下步骤：

1. <strong>初始化管理器</strong> 并从其目录中按别名获取模型。
2. <strong>下载并加载模型</strong> 使其准备好进行推理。
3. **选择请求路径:** Python 和 C# 使用本地 Web 服务和 OpenAI 客户端。JavaScript 会创建原生 `ChatSession`，因此不会启动 Web 服务。
4. <strong>发送聊天补全请求</strong> 使用已加载的模型。随着文本片段到达，逐个打印，然后进行清理。

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

阅读 [`foundry-local.py`](../../../python/foundry-local.py)，然后从 `python` 目录运行：

```bash
python foundry-local.py
```

查找 `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`和 `model.download()` / `model.load()`。在 `manager.start_web_service()`之后，示例会根据 `manager.urls[0]`构建 OpenAI 基础 URL。API 密钥是此本地端点的占位符。

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

阅读 [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)，然后从 `javascript` 目录运行：

```bash
node foundry-local.mjs
```

管理器是 `FoundryLocalManager.create()`的返回值。示例通过 `manager.catalog`获取并加载模型，然后创建一个 `ChatSession` 和一个 `Request`。其 `for await` 循环会打印来自 `processStreamingRequest()`的文本项。会话、模型和管理器会在 `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

阅读 [`BasicChat.cs`](../../../csharp/BasicChat.cs)。仓库的路由器会从 `csharp` 目录运行此示例：

```bash
dotnet run chat
```

依次执行 `CreateAsync`、目录查找、下载和加载，然后调用 OpenAI `ChatClient` 。如需查看另一个当前示例，请参阅 [官方 C# Web 服务器示例](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

你应该会看到模型针对黄金比例问题给出的回答。具体措辞可能有所不同。首次运行时，下载模型或执行提供程序可能需要一些时间；如果某个别名不可用，请从目录中选择其他聊天模型。

> **故障排除:** 如果 OpenAI 客户端无法连接，请确认 Web 服务已在读取其 URL 之前启动，并且客户端使用该 URL 和 `/v1`。不要猜测端口并替换它。有关当前设置和提供程序注册，请对照 [官方集成示例](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

在 Windows 上，如果重定向的 Python 输出引发 `UnicodeEncodeError`，请在运行示例前于 PowerShell 中设置 `$env:PYTHONIOENCODING = "utf-8"` 。模型响应可能包含超出终端默认编码范围的字符。

### 练习 3：试验提示

示例运行后，每次只更改一项并比较结果：

1. 更改用户问题。模型需要哪些信息才能回答？
2. 添加一条系统消息来描述助手的角色，然后保持用户问题不变。
3. 尝试非流式补全：客户端会返回完整答案，而不是在文本片段到达时逐个打印。请按照 [集成指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) 中的说明，使用适合你的语言和已安装 SDK 的步骤。
4. 将别名更改为另一个可用的聊天模型。比较响应时间和质量，而不只是下载大小。

别名是用于目录查找的短名称； `model.id` 用于标识所选变体。HTTP 客户端会在请求中使用该 ID，而 JavaScript 原生会话则根据模型对象创建。

### 练习 4：尝试原生聊天

上面的 Python 和 C# 示例使用本地 HTTP 端点。JavaScript 示例使用原生聊天，它在进程内运行，无需启动该端点。如果应用不需要外部 HTTP 客户端，这种方式会很有用。

不同 SDK 代际的 API 各不相同。JavaScript 软件包 2.5.0 支持 `ChatSession`；较旧的直接 `ChatClient` 已弃用。 [原生聊天指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) 演示了原生会话。请使用与你选择的 API 相对应的完整示例和依赖项版本。

---

## 要点总结

| 概念 | 所学内容 |
|---------|------------------|
| 控制平面 | Foundry Local 准备并管理模型。 |
| 数据平面 | 推理客户端发送提示并接收回答。 |
| 动态端点 | 在服务启动后读取服务 URL，并将其与 `/v1`. |
| 流式响应 | 响应以多个片段的形式到达，而不是一次性返回完整消息。 |
| 兼容性 | Foundry Local 支持兼容 OpenAI 的接口；具体功能和模型可能有所不同。 |
| 原生聊天 | 进程内推理是本地 HTTP 客户端的一种替代方案。 |

## 资源

- [当前 SDK 参考](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK 迁移指南](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [兼容 OpenAI 的推理集成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [原生聊天补全](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## 下一步

继续学习 [第 4 部分：构建 RAG 应用](part4-rag-fundamentals.md) 了解如何使用你自己的文档为本地模型的回答提供依据。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->