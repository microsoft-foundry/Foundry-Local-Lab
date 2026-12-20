# 第 9 部分示例音频文件：Whisper 语音转录

这些 WAV 文件使用 `pyttsx3` 文本转语音技术，主题围绕 **Zava DIY 产品** ，内容取材于 Creative Writer 演示项目。已检入的文件是在 Windows 上使用 SAPI5 生成的。

## 生成示例

在 Python 环境中安装 `pyttsx3` ，然后从仓库根目录运行生成器：

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

生成器会跳过已存在且非空的文件。要重新生成某个示例，请先移动或删除要替换的特定 WAV 文件。新的 WAV 文件会被 Git 忽略；现有的六个已跟踪示例仍会保持跟踪状态。

## 示例文件

| 文件 | 场景 | 已检入时长 |
|------|----------|----------|
| `zava-customer-inquiry.wav` | 客户询问 **Zava ProGrip Cordless Drill** 的扭矩、电池续航时间和便携箱 | 23.4 秒 |
| `zava-product-review.wav` | 客户评价 **Zava UltraSmooth Interior Paint** 的覆盖率、干燥时间和低 VOC 特性 | 34.9 秒 |
| `zava-support-call.wav` | 关于 **Zava TitanLock Tool Chest** 的支持电话：询问备用钥匙和额外抽屉衬垫 | 30.6 秒 |
| `zava-project-planning.wav` | DIY 爱好者计划使用 **Zava EcoBoard Composite Decking** 和 BrightBeam 灯具建造后院露台 | 38.3 秒 |
| `zava-workshop-setup.wav` | 使用以下产品进行的完整工作室导览： **全部五款 Zava 产品** | 48.9 秒 |
| `zava-full-project-walkthrough.wav` | 使用以下产品进行的扩展版车库翻新导览： **所有 Zava 产品** (如需长音频测试，请参阅 [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 秒 |

## 说明

- 脚本会优先使用已安装的美式英语语音或 David 语音；如果两者都不可用，则使用第一个已安装的语音或引擎默认语音。语速设置为每分钟 160 个单词。生成的时长和语音取决于平台及已安装的语音。
- 所有场景都引用了来自 [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->