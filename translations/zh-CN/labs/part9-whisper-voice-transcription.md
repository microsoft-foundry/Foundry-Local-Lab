![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 9 部分：使用 Whisper 和 Foundry Local 进行语音转录

> **目标:** 使用本地 Whisper 模型将录音转换为文本，然后将转录结果与实际说话内容进行比较。

## 概述

在前面的实验中，你向聊天模型发送了文本。在本实验中，你将改用语音转文本模型：它接收录音并返回识别出的文字。

Python、JavaScript 和 C# 示例通过 Foundry Local 加载模型，并转录设备上的文件。首次运行时可能需要联网下载 SDK 依赖项和模型。 `whisper-medium` 。

---

## 学习目标

完成本实验后，你将能够：

- 解释聊天生成与语音转文本之间的区别。
- 准备音频模型，并使用所选语言运行转录示例。
- 将转录结果与源音频进行比较，并找出识别错误。
- 描述示例采用的不同长音频处理方法。

---

## 先决条件

完成 [第 2 部分：深入了解 Foundry Local SDK](part2-foundry-local-sdk.md) 和 [第 3 部分：SDK 和 API](part3-sdk-and-apis.md)。选择一种语言路线，并确保设备有足够的磁盘空间存储模型。

| 路线 | 运行时 | 示例 |
|-------|---------|--------|
| Python | 满足研讨会要求的 Python 3.11–3.14 | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 或更高版本 | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **注意:** 模型可用性、下载大小和兼容硬件可能有所不同。示例请求的是 `whisper-medium` 别名；SDK 会选择可用的变体。C# 示例还会发现执行提供程序，并在必要时注册它们。

---

## 转录的工作原理

可以把模型想象成一个边听边做笔记的人。录音输入语音模型后，模型会生成文本转录。与聊天示例不同，此任务不会从向对话模型发送用户消息开始。

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

示例根据文件路径创建音频项，并将其发送给本机 `AudioSession`。这三个示例都请求英语转录。C# 会在内部处理流式语音片段，然后为每个文件或分块打印完整转录文本。

| 步骤 | Python 示例 | JavaScript 示例 | C# 示例 |
|------|---------------|-------------------|-----------|
| 选择模型 | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| 准备模型 | `model.download()` 和 `model.load()` | `model.download()` 和 `model.load()` | `model.DownloadAsync()` 和 `model.LoadAsync()` |
| 转录 | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| 读取文本 | `transcription_text(response)` 从响应项中提取文本 | 查找 `speechResult` 项并读取 `result.text` | 示例将 `SpeechSegmentItem.Text` 值合并 |

> **注意:** [Microsoft Learn 音频指南](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) 演示了本机音频会话和音频项。Python 示例还会处理 `MessageItem` 响应中的文本。

---

## 练习 1 - 准备音频

你可以使用自己的短 WAV 录音，也可以生成研讨会用的六段 Zava 录音。生成器使用 `pyttsx3` 和已安装的系统文本转语音语音。其文档中介绍的 Windows 设置使用 SAPI5。生成的语音和音频特征取决于计算机。

在存储库根目录中创建 Python 环境并生成文件。如果你已经有合适的 WAV 文件，可以跳过此步骤。

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **故障排除:** 此操作需要可正常工作的系统语音引擎和语音。如果生成失败，请改用自己的短 PCM WAV 文件。生成器会跳过已有的非空示例文件。

文件会写入 `samples/audio/`:

| 文件 | 场景 |
|------|----------|
| `zava-customer-inquiry.wav` | 关于无绳电钻的问题 |
| `zava-product-review.wav` | 室内涂料的评价 |
| `zava-support-call.wav` | 关于工具箱的支持请求 |
| `zava-project-planning.wav` | 露台铺板项目的规划 |
| `zava-workshop-setup.wav` | 对工作间的描述 |
| `zava-full-project-walkthrough.wav` | 较长的翻新过程讲解 |

预期文本位于 `samples/audio/generate_samples.py`。请将其放在手边，以便核对模型识别出的内容。

### 了解 WAV 文件

WAV 文件是一种音频容器格式。 **PCM** 是在其中存储未压缩声音的一种方式。 <strong>采样率</strong> 是每秒测量声音的次数：16 kHz 表示每秒测量 16,000 次。 <strong>单声道</strong> 表示只有一个音频通道。

作为起始录音，可以尝试一段简短、清晰的 16 kHz、单声道、16 位 PCM WAV。它是一种实用的测试输入，但不能保证兼容性或准确度。示例不会显式重采样输入。Python 使用标准 `wave` 模块读取 PCM WAV 文件。JavaScript 和 C# 会读取 WAV 的 RIFF 区块以定位其格式和音频数据，即使文件中存在额外区块也能处理。

你可以使用 Python 标准 `wave` 模块检查 PCM WAV 的属性。在存储库根目录中运行以下命令；如有需要，请替换示例路径：

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

同一条命令也适用于 PowerShell；请在 Python 字符串中保留正斜杠。16 位采样的宽度为两个字节。此检查会报告基本属性，但不能保证模型会接受音频或准确转录。如果 `wave` 无法打开你的录音，请导出兼容的 PCM WAV 并重试。

---

## 练习 2 - 运行示例

每个示例都接受一个文件路径。如果未提供路径，它会查找所有 `zava-*.wav` 目录中的文件 `samples/audio/`。请先使用短录音，以便检查结果，然后再尝试较长的录音。

### Python

在所选 Python 环境中安装依赖项，然后从存储库根目录运行示例：

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

在 PowerShell 中，对应路径使用反斜杠：

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

程序会在模型尚未缓存时下载模型，随后加载模型、打印识别出的文本并关闭音频会话。对于超过 30 秒的文件，程序会创建临时 PCM WAV 分块并合并其转录文本。分块上下文退出时会清理临时目录，并在一个 `finally` 块中卸载模型并关闭管理器。

### JavaScript

在 JavaScript 目录中安装依赖项，然后从存储库根目录运行示例：

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

在 PowerShell 中，使用相同的命令，但将 `javascript\foundry-local-whisper.mjs` 和 `samples\audio\zava-customer-inquiry.wav` 用于最后一条命令。

示例会创建一个 `AudioSession`，将请求语言设为 `"en"`，并打印 `speechResult` 项中的文本。它会释放会话和管理器，并在 `finally`中卸载模型；它不会启动 Web 服务。

### C#

从存储库根目录运行现有项目。 `whisper` 会在项目的命令路由器中选择此练习：

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

对应的 PowerShell 路径为：

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

示例会创建一个本机 `AudioSession`，并通过 `"en"` 将语言设为 `RequestOptions`，同时启用流式处理。它会收集 `SpeechSegmentItem` 文本，然后打印转录结果。成功处理后，会释放会话并卸载模型。

> **故障排除:** 如果目录中没有该模型，或者模型无法加载，请检查设备、运行时、磁盘空间和 Foundry Local 安装。首次下载模型可能需要几分钟。

---

## 练习 3 - 跟踪代码

现在沿着录音处理流程，从选择模型一直跟踪到生成转录文本。下面的代码片段摘自现有示例，并非独立程序；请运行练习 2 中的文件，以包含其设置和清理步骤。

### 从模型开始

在 Python 中，别名是用于在目录中查找模型的易记名称：

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

完整示例会检查模型是否缺失，并在需要时下载和加载模型。完成准备后，音频会话即可使用该模型。

### 添加请求

Python 示例将录音或分块表示为音频项。此处的代码片段使用选定的 `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` 用于指定要转录的文件。完整示例会在上下文管理器中创建并关闭请求，如下所示。

### 处理请求

会话负责转录操作。 `audio_chunks()` 上下文管理器会针对短文件返回原始路径，或针对较长文件返回临时分块路径；使用后，请求和响应上下文管理器会释放其资源：

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

会话选项请求英语转录。此辅助函数使用 `wave` 读取 WAV 帧，并在上下文退出时清理临时目录，即使发生异常也会清理。示例中的 `transcription_text()` 辅助函数会合并来自 `SpeechResultItem` 和 `TextItem` 响应的文本，以及来自 `TextItem` 响应内部的文本 `MessageItem`。如果没有返回转录文本项，它会引发错误。

### 比较 JavaScript 会话

JavaScript 示例也使用本机会话。以下代码片段假设 `AudioSession`, `Request`和 `Item` 已导入，并且模型已经加载：

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

指向原始短 WAV 文件，或指向较长录音的一个临时分块。完整示例会创建一个会话，并对每个文件或分块重复使用该会话。 `audioPath` 比较 C

### 会话# 会话

C# 示例也使用本机会话，但请求流式结果。它的辅助函数会将每个片段收集到转录文本中，而不是在片段到达时立即打印。以下代码片段假设会话已创建且已启用流式处理：

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

完整的辅助函数会返回 `transcript.ToString()`。释放响应项、最终响应和会话即可释放其资源。

---

## 练习 4 - 比较短录音和长录音

首先将短录音的转录结果与生成器中的文本进行比较。请特别留意产品名称、数字和技术术语。模型输出可能有所不同，因此看似合理的转录结果不一定正确。

在一次使用 JavaScript SDK 2.5.0 的 Windows x64 测试中，短录音生成了文本，但产品名称识别错误；未返回音频时长。示例打印的耗时是处理时间，而不是录音时长。

然后尝试较长的录音，并记下不同实现之间的差异：

| 路线 | 存储库中的长音频处理方法 |
|-------|---------------------------------------|
| Python | 使用 `wave` 读取 PCM WAV 帧；对于超过 30 秒的文件，会写入临时分块并合并其转录文本。 |
| JavaScript | 查找 PCM WAV 中的格式和数据区块；对于超过 30 秒的文件，会写入临时分块并合并其转录文本。 |
| C# | 查找 PCM WAV 中的格式和数据区块，并使用临时的 30 秒分块，然后合并结果。 |

> **重要提示:** 分块处理并不能保证获得完整转录。在一次 Windows x64 测试中，Python 和 JavaScript 的 `whisper-medium` 示例处理到了长录音的末尾，但遗漏了其中的大段内容。使用 15 秒分块进行比较时，录音中恢复出的内容更多，但另外两段录音中漏掉的单词也更多。请将完整转录与源音频核对，而不只是检查开头和结尾。结果可能因模型和设备而异。

JavaScript 和 C# 分块器支持使用 8、16、24 或 32 位采样的未压缩 PCM WAV 文件；它们会拒绝格式错误或不受支持的格式。此存储库中的示例并未确认支持压缩音频、MP3 和 M4A。所有三个示例都会在处理后清理临时分块文件，包括转录失败时。请仅处理你获准处理的录音。

### 尝试批量示例

短文件运行成功后，从存储库根目录运行所选示例 <strong>且不提供文件参数</strong> 。它会发现所有 `zava-*.wav` 文件，包括存在时的较长过程讲解录音：

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

在 PowerShell 中，使用 `python python\foundry-local-whisper.py` 或 `node javascript\foundry-local-whisper.mjs`；C# 命令相同。这些命令可能需要相当长的时间：只运行你想要探索的路线。

### 对比你听到的内容

1. 选择一段短录音，并在 `text` 中找到对应的 `samples/audio/generate_samples.py`。边听录音边阅读原文。
2. 将转录文本与该文本进行比较。记下模型正确识别的一个产品名称、数字或技术术语，以及漏掉的一个。如果没有错误，请尝试不同的录音。
3. 如果你配置了另一条语言轨道，请运行 **同一个 WAV 文件** 并比较遗漏内容和措辞。差异可能来自请求路径或模型变体；这是一个观察练习，并非一致性测试。
4. 可选择显式转录 `zava-full-project-walkthrough.wav` 。留意所选轨道中的分块消息，然后将开头、一个明显的边界和结尾与原始录音进行核对。如果处理失败，请停止并调查原因；输出成功并不能证明内容覆盖完整。

> **提示:** 分块是录音中的一小段。这三个示例都会按固定的 30 秒边界拆分较长音频，而不是按句子边界拆分，因此分割点附近的单词或上下文可能会丢失或发生改变。

### 思考题

1. 模型误听了哪些词？你可以如何核实？
2. 句子跨越分块边界时，哪些信息可能会丢失？
3. 转录文本在分享前为什么可能需要人工审核？

---

## 练习 5 - 实验与故障排除

尝试对输入做一个小改动并观察结果。安静的环境、清晰的语音和较短的录音，有助于判断整个处理流程是否正常运行。

1. **录制一个短句:** 使用你常用的录音工具保存为 PCM WAV，按照练习 1 中的方法检查其属性，然后将文件路径传给一个示例。将转录文本与你说的句子进行比较。
2. **更换主题:** 尝试另一个 Zava 示例，或使用你获准使用的录音。检查模型能否可靠地识别名称和数字。
3. **在聊天任务中使用文本:** 检查转录文本并纠正错误后，将其中一小段粘贴到第 3 部分的一个聊天示例中，并要求生成摘要。将摘要与转录文本进行比较；摘要可能会引入额外错误。

如果结果不符合预期，可以根据症状缩小排查范围：

| 症状 | 检查事项 |
|---------|---------------|
| 找不到文件或没有示例 | 从存储库根目录运行，检查路径和扩展名，或在练习 1 中生成示例 WAV 文件。 |
| 模型下载或加载失败 | 检查初始下载所需的网络连接、可用磁盘空间、运行时版本和设备支持情况。C# 输出还会报告执行提供程序的设置状态。 |
| 无法读取或分块处理 WAV | 检查其格式和时长；导出未压缩的 PCM WAV，然后重试。 |
| 转录文本为空或不准确 | 尝试一段简短、清晰的英语录音，检查语言设置，并与原始录音进行比较。如果响应中不包含转录文本项，Python 会报告错误。 |
| 长输出似乎不完整 | 将整份转录文本与源内容进行比较。尝试录制较短的音频，或手动准备较短的片段，然后也检查这些结果；较短的片段并不保证内容完整。 |

---

## 要点总结

你已经在保持本地推理的同时，从文本提示转向了音频输入。模型目录仍有助于查找和加载模型，但转录使用的是专为音频设计的 API。

存储库中的示例使用不同的音频请求路径和长文件处理方式。请比较它们的结果，不要假定准确率或覆盖范围相同。

| 概念 | 要记住的内容 |
|---------|------------------|
| 模型准备 | 选择模型；如有需要则下载并加载 `whisper-medium`. |
| 语言 | 三个示例都指定了英语。务必审核输出。 |
| 音频处理 | 三个示例都会对较长的 PCM WAV 进行分块处理；Python 使用 `wave`，而 JavaScript 和 C# 则定位 RIFF 格式块和数据块。 |
| 验证 | 尚未确认长音频处理的一致性或转录准确性。 |

---

## 资源

- [Microsoft Learn：使用 Foundry Local 转录音频文件](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn：与推理 SDK 集成](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## 下一步

继续学习 [第 10 部分：使用自定义模型或 Hugging Face 模型](part10-custom-models.md) ，了解如何将其他模型引入 Foundry Local。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->