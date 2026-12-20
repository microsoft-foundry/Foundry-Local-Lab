# 已知问题 — Foundry Local Workshop

在 **Snapdragon X Elite (ARM64)** 设备（运行 Windows、Foundry Local SDK v0.9.0、CLI v0.8.117 和 .NET SDK 10.0）上构建和测试此 Workshop 时遇到的问题。

> **最后一次硬件验证:** 于 2026-03-11。这些报告描述的是下方列出的版本，不一定反映当前 SDK 的情况。SDK 迁移后，尚未在 Snapdragon 硬件上重新验证这些问题。当前 JavaScript 示例使用 SDK 2.5.0。

在 Windows 上，运行 `.\validate-npu-workaround.ps1` 以从存储库根目录构建并运行 C# 示例。示例可能会下载模型。该脚本会记录任何与 NPU 相关的日志指示信息，但这些信息本身并不能证明推理使用了哪种硬件。

---

## 1. ONNX Runtime 无法识别 Snapdragon X Elite CPU

**状态:** 上游历史报告 [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) 已关闭；尚未重新验证当前行为
**严重性:** 警告 (不会阻止运行)
**组件:** ONNX Runtime / cpuinfo
**历史复现条件:** 在经过测试的 Snapdragon X Elite 设备上，每次启动 Foundry Local 服务时

使用较早版本的 SDK 时，每次启动 Foundry Local 服务都会发出两条警告：

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**历史影响:** 尽管出现警告，推理仍可正常工作。尚未检查当前 SDK 与设备的组合。

**预期行为:** 应将 Snapdragon X Elite 识别为受支持的 ARM64 CPU，且不应发出错误级别的消息。

---

## 2. SingleAgent 首次运行时出现 NullReferenceException

**状态:** 上游历史报告 [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) 已关闭；尚未重新验证当前行为
**严重性:** 严重 (崩溃)
**组件:** Foundry Local C# SDK + Microsoft Agent Framework
**历史复现条件:** 使用下方列出的版本时， `dotnet run agent` 在模型加载后立即崩溃。

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**背景:** 在历史版本中，第 37 行调用了 `model.IsCachedAsync(default)`。停止服务后首次运行时会发生崩溃。使用相同代码再次运行则成功。示例和 CLI 命令此后已有变更；当前版本仍需进行硬件验证。

**影响:** 间歇性 — 表明 SDK 的服务初始化或目录查询中可能存在竞态条件。 `GetModelAsync()` 调用可能会在服务完全就绪之前返回。

**预期行为:** `GetModelAsync()` 应等待服务就绪后再继续，或者在服务尚未完成初始化时返回清晰的错误消息。

---

## 3. C# SDK 需要显式指定 RuntimeIdentifier

**状态:** 上游历史报告 [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) 已关闭。在 Windows x64 上，使用 SDK 2.5.0 的示例副本无需显式 RID 即可构建，并能使用缓存模型运行聊天。ARM64 和 macOS 尚未验证。
**严重性:** 文档缺失
**组件:** `Microsoft.AI.Foundry.Local` NuGet 包
**历史复现条件:** 创建一个不包含 `<RuntimeIdentifier>` 的 .NET 8+ 项目 `.csproj`

构建失败，并显示：

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**历史背景:** 较早版本的 SDK 附带原生二进制文件，因此需要解析特定于平台的资源。上文的 Windows x64 检查并不能确定其他平台或其他 SDK 版本是否也需要相同的变通方法。

Microsoft Learn 上对此有说明 ([如何使用原生聊天补全](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))，其中运行说明如下：

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

但是，用户必须每次都记得使用 `-r` 标志，很容易忘记。

**变通方法:** 在你的 `.csproj` 中添加自动检测回退，以便 `dotnet run` 无需任何标志即可运行：

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` 是一个内置 MSBuild 属性，可自动解析为主机计算机的 RID。SDK 自己的测试项目已经采用了这种模式。提供显式 `-r` 标志时仍会遵从。

> **注意:** 本 Workshop `.csproj` 包含此回退，因此 `dotnet run` 在任何平台上都可开箱即用。

**预期行为:** Microsoft Learn 文档中的 `.csproj` 模板应包含此自动检测模式，让用户无需记住 `-r` 标志。

---

## 4. JavaScript Whisper — 音频转录返回空内容/二进制输出

**状态:** 历史报告中的空/二进制输出未能在 Windows x64 上使用 JavaScript SDK 1.2.4 和缓存的 `whisper-tiny`复现；另一段较短的 WAV 文件生成了文本，但有一些识别错误，并将一段 23.4 秒录音的时长报告为零。使用 SDK 2.5.0 对短文件进行的 `AudioSession` 检查也返回了文本，但误识别了产品名称，且未返回时长。原始历史文件仍未验证。
**严重性:** 主要
**组件:** JavaScript Whisper 实现 (`foundry-local-whisper.mjs`) / `AudioSession`
**历史复现条件:** 使用 JavaScript SDK v0.9.x 时， `node foundry-local-whisper.mjs` 返回空内容或二进制输出，而不是文本转录。

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

最初只有第 5 个音频文件返回空内容；从 v0.9.x 起，5 个文件都只返回了一个字节 (`\ufffd`) 而不是转录文本。在之后的 x64 检查中， `zava-customer-inquiry.wav` 生成了非空转录文本，且没有替换字符，不过产品名称被误识别。历史文件 `zava-product-description.wav` 未包含在当前测试夹具中。

**预期行为:** `AudioSession` 应返回可用的文本转录。请将名称及其他细节与录音进行比较；准确度可能因模型和音轨而异。

---

## 5. 历史 C# SDK 0.9.0 目标框架

**状态:** SDK 0.9.0 历史观察结果；相关上游报告 [microsoft/Foundry-Local#499](https://github.com/microsoft/Foundry-Local/issues/499) 已关闭
**严重性:** 文档缺失
**组件:** `Microsoft.AI.Foundry.Local` NuGet 包 v0.9.0
**安装命令:** `dotnet add package Microsoft.AI.Foundry.Local`

NuGet 包仅提供一个目标框架：

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

未包含 `net9.0` 或 `net10.0` TFM。相比之下，配套包 `Microsoft.Agents.AI.OpenAI` (v1.0.0-rc3) 提供 `net8.0`, `net9.0`, `net10.0`, `net472`，以及 `netstandard2.0`.

### 兼容性测试

| 目标框架 | 构建 | 运行 | 备注 |
|-----------------|-------|-----|-------|
| net8.0 | ✅ | ✅ | 官方支持 |
| net9.0 | ✅ | ✅ | 通过向前兼容机制构建 — Workshop 示例中使用 |
| net10.0 | ✅ | ✅ | 通过向前兼容机制构建并运行，使用 .NET 10.0.3 运行时 |

.NET 8.0 程序集通过 .NET 的向前兼容机制可在较新的运行时中加载，因此构建能够成功。不过，SDK 团队未对此进行文档说明或测试。

已安装的 SDK 2.5.0 包包含 `net8.0`, `net9.0` 和 `netstandard2.0` 程序集。Workshop 以 .NET 10 为目标；三个项目均可在 Windows x64 上构建，但尚未在历史测试所用的 ARM64 设备上重新验证当前运行时行为。此表仅记录较早的测试结果。

---

## 环境详情

| 组件 | 版本 |
|-----------|---------|
| 操作系统 | Windows 11 ARM64 |
| 硬件 | Snapdragon X Elite (X1E78100) |
| Foundry Local CLI | 0.8.117 |
| Foundry Local SDK (C#) | 0.9.0 |
| Microsoft.Agents.AI.OpenAI | 1.0.0-rc3 |
| OpenAI C# SDK | 2.9.0 |
| .NET SDK | 9.0.312, 10.0.104 |
| foundry-local-sdk (Python) | 0.5.x |
| foundry-local-sdk (JS) | 0.9.x |
| Node.js | 18+ |
| ONNX Runtime | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->