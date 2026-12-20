![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 第 7 部分：Zava 创意写作器——综合应用

> **目标:** 探索一个多智能体应用：四个专门的智能体协同工作，使用本地模型为 Zava Retail DIY 撰写文章。

这是 <strong>综合实验</strong> ，也是本次工作坊的收官内容。它将你学到的所有知识融会贯通——SDK 集成 (第 3 部分)、从本地数据检索 (第 4 部分)、智能体角色设定 (第 5 部分)以及多智能体编排 (第 6 部分) ——构建一个完整应用，并提供 **Python**, **JavaScript**, 和 **C#**.

---

## 你将探索的内容

| 概念 | 在 Zava Writer 中的位置 |
|---------|----------------------------|
| 模型准备 | 共享配置用于选择、下载并加载本地模型 |
| RAG 式检索 | 产品智能体搜索本地目录 |
| 智能体专门化 | 4 个使用不同系统提示的智能体 |
| 流式输出 | Writer 实时生成令牌 |
| 结构化交接 | Researcher → JSON，Editor → JSON 决策 |
| 反馈循环 | Editor 最多可请求两次修改 |

---

## 架构

Zava 创意写作器采用 <strong>由评估器驱动反馈的顺序流水线</strong>. 三种语言的实现都遵循相同的架构：

![Zava 创意写作器架构](../../../translated_images/zh-CN/part7-zava-architecture.6abd0d700b667bf6.webp)

### 四个智能体

| 智能体 | 输入 | 输出 | 用途 |
|-------|-------|--------|---------|
| **Researcher** | 主题 + 可选反馈 | `{"web": [{url, name, description}, ...]}` | 通过 LLM 收集背景研究 |
| **Product Search** | 产品上下文字符串 | 匹配产品列表 | LLM 生成查询词 + 针对本地目录的关键词搜索 |
| **Writer** | 研究内容 + 产品 + 任务 + 反馈 | 流式文章文本 (拆分位置： `---`) | 实时撰写杂志品质的文章 |
| **Editor** | 文章 + Writer 的自我反馈 | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | 评估质量，必要时触发重试 |

### 流水线流程

1. **Researcher** 接收主题并生成结构化研究笔记 (JSON)
2. **Product Search** 使用 LLM 生成的搜索词查询本地产品目录
3. **Writer** 将研究内容 + 产品 + 任务整合为流式文章，并在一个 `---` 分隔符
4. **Editor** 评估文章并返回 JSON 判定：
   - `"accept"` → 流水线完成
   - `"revise"` → 将反馈发送回 Researcher 和 Writer (最多重试 2 次)

> **重要提示:** Researcher 使用模型生成笔记；它不会搜索网络或核实来源。使用文章前，请核查所有事实和引文。Editor 的判定同样由模型生成，并不能保证质量。

如果 Editor 返回无效 JSON 或无法识别的决策，流水线会报告错误，而不会将文章视为已通过。

---

## 先决条件

- 完成 [第 6 部分：多智能体工作流](part6-multi-agent-workflows.md)
- 受支持的设备，以及足够的磁盘空间来存放 `phi-3.5-mini` 模型；如果需要，示例会下载模型
- Python 服务需要 Python 3.11–3.14；JavaScript 需要 Node.js 22 或更高版本；C 需要 .NET 10 SDK#

---

## 练习

### 练习 1——运行 Zava 创意写作器

选择你的语言并运行应用：

<details>
<summary><strong>🐍 Python - FastAPI Web 服务</strong></summary>

Python 版本以本地 **Web 服务** 的形式运行，并提供 REST API。这是工作坊示例，并非经过生产环境加固的后端。

**设置 (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**设置 (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**运行:**
```bash
uvicorn main:app --reload
```

**在另一个终端中测试 (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**在另一个终端中测试 (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

该端点声明使用 `text/event-stream` ，但实际发出的是以换行符分隔的 JSON，而不是服务器发送事件。PowerShell 可能会缓冲响应。Editor 的修改记录和最终评估记录各自占一行 JSON。

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript 版本以 **CLI 应用**, 的形式运行，直接在控制台中打印智能体进度和文章。

**设置:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**运行:**
```bash
node main.mjs
```

你将看到：
1. Foundry Local 模型下载和加载状态
2. 每个智能体依次执行，并显示状态消息
3. 文章实时流式输出到控制台
4. Editor 的接受/或修改判定

</details>

<details>
<summary><strong>💜 C# - .NET 控制台应用</strong></summary>

C# 版本以 **..NET 控制台应用** 的形式运行，使用相同的流水线和流式输出。

**设置:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**运行:**
```bash
dotnet run
```

输出模式与 JavaScript 版本相同——智能体状态消息、流式文章以及 Editor 的判定。

</details>

---

### 练习 2——了解代码结构

每种语言实现都包含相同的逻辑组件。比较各自的结构：

**Python** (`src/api/`):
| 文件 | 用途 |
|------|---------|
| `foundry_config.py` | 共享的 Foundry Local 管理器、模型和客户端 |
| `orchestrator.py` | 通过反馈循环协调流水线 |
| `main.py` | FastAPI 端点 (`POST /api/article`) |
| `agents/researcher/researcher.py` | 基于 LLM 的研究，输出 JSON |
| `agents/product/product.py` | LLM 生成查询词 + 关键词搜索 |
| `agents/writer/writer.py` | 流式生成文章 |
| `agents/editor/editor.py` | 基于 JSON 的接受/或修改判定 |

**JavaScript** (`src/javascript/`):
| 文件 | 用途 |
|------|---------|
| `foundryConfig.mjs` | 共享的 Foundry Local 配置和下载状态 |
| `main.mjs` | 编排器 + CLI 入口点 |
| `researcher.mjs` | 基于 LLM 的研究智能体 |
| `product.mjs` | LLM 查询生成 + 关键词搜索 |
| `writer.mjs` | 流式生成文章 (异步生成器) |
| `editor.mjs` | JSON 接受/或修改判定 |
| `products.mjs` | 产品目录数据 |

**C#** (`src/csharp/`):
| 文件 | 用途 |
|------|---------|
| `Program.cs` | 完整流水线：模型加载、智能体、编排器、反馈循环 |
| `ZavaCreativeWriter.csproj` | 包含 Foundry Local 和 OpenAI 包的 .NET 10 项目 |

> **设计说明:** Python 将每个智能体分别放在自己的文件/目录中 (适合较大的团队)。JavaScript 为每个智能体使用一个模块 (，适合中型项目)。C# 将所有内容和本地函数放在单个文件中 (，适合自包含示例)。在生产环境中，请选择符合团队惯例的模式。

---

### 练习 3——追踪共享配置

流水线中的所有智能体共享同一个 Foundry Local 模型客户端。了解每种语言中如何进行设置：

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

此摘录展示了如何将别名转换为已加载的模型和本地 HTTP 客户端。所有智能体都会导入 `client` 和 `model_id`；完整文件还会处理设置失败的情况，并在关闭时关闭客户端、服务、模型和管理器。

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

此摘录会启动服务并准备模型，然后再构建客户端。所有智能体都会导入 `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs 顶部</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

智能体函数使用同一文件中的共享 `chatClient` 。完整示例还会查找执行提供程序；这些运行时组件可以启用硬件加速。

</details>

> **关键模式:** 选择模型；如有必要，先下载并加载模型，再发送请求。Python 示例会在加载后启动 Web 服务；JavaScript 和 C# 示例会先启动服务。每种实现都会使用动态分配的服务 URL。

---

### 练习 4——理解反馈循环

反馈循环让这条流水线变得“智能”——Editor 可以将工作退回并要求修改。追踪其逻辑：

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**思考问题:**
- 为什么重试次数上限设为 2？如果增加次数会怎样？
- 为什么 Researcher 会收到 `researchFeedback` ，而 Writer 会收到 `editorFeedback`?
- 如果 Editor 总是判定“修改”，会发生什么？

---

### 练习 5——修改智能体

尝试更改一个智能体的行为，并观察它对流水线的影响：

| 修改项 | 更改内容 |
|-------------|----------------|
| **更严格的 Editor** | 更改 Editor 的系统提示，使其总是至少要求一次修改 |
| <strong>更长的文章</strong> | 将 Writer 提示中的“800-1000 字”改为“1500-2000 字” |
| <strong>不同的产品</strong> | 在产品目录中添加或修改产品 |
| <strong>新的研究主题</strong> | 将默认的 `researchContext` 改为其他主题 |
| **仅返回 JSON 的 Researcher** | 让 Researcher 返回 10 个项目，而不是 3-5 个 |

> **提示:** 由于三种语言都实现了相同的架构，你可以选择最熟悉的语言进行相同的修改。

---

### 练习 6——添加第五个智能体

使用一个新智能体扩展流水线。以下是一些想法：

| 智能体 | 在流水线中的位置 | 用途 |
|-------|-------------------|---------|
| <strong>事实核查员</strong> | Writer 之后、Editor 之前 | 根据研究数据核实声明 |
| **SEO 优化器** | Editor 接受文章之后 | 添加元描述、关键词和 slug |
| <strong>插画师</strong> | Editor 接受文章之后 | 为文章生成图像提示词 |
| <strong>翻译器</strong> | Editor 接受文章之后 | 将文章翻译成另一种语言 |

**步骤:**
1. 编写智能体的系统提示
2. 创建智能体函数 (遵循你所用语言中的现有模式)
3. 在编排器的适当位置插入该智能体
4. 更新输出/日志以展示新智能体的贡献

---

## Foundry Local 和智能体如何协同工作

此应用使用普通聊天调用和专门设计的提示来创建专用智能体。编排逻辑由应用编写，并非由智能体框架提供：

| 层 | 组件 | 作用 |
|-------|-----------|------|
| <strong>运行时</strong> | Foundry Local | 在本地下载、管理并提供模型服务 |
| <strong>客户端</strong> | OpenAI SDK | 向本地端点发送聊天补全请求 |
| <strong>智能体</strong> | 系统提示 + 聊天调用 | 通过专门指令实现特定行为 |
| <strong>编排器</strong> | 流水线协调器 | 管理数据流、执行顺序和反馈循环 |

关键要点：相同的通用编排理念也可用于本地端点。模型能力、输出质量和受支持的 API 可能与云服务有所不同。若要了解另一种基于框架的方法，请参阅 [通过 Microsoft Agent Framework 使用 Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## 要点回顾

| 概念 | 你学到的内容 |
|---------|-----------------|
| 应用架构 | 如何使用共享配置和独立智能体来构建多智能体示例 |
| 模型准备 | 如何选择、缓存、加载模型并连接到模型 |
| 智能体专门化 | 4 个智能体各自具有专门的指令和特定的输出格式 |
| 流式生成 | Writer 实时生成令牌，从而支持响应迅速的 UI |
| 反馈循环 | 由 Editor 驱动的重试可以请求修改，但输出仍需审核 |
| 跨语言模式 | Python、JavaScript 和 C 均可使用相同架构# |
| 本地 API | Foundry Local 提供兼容 OpenAI 的端点，用于本地推理 |

---

## 下一步

继续学习 [第 8 部分：以评估为导向的开发](part8-evaluation-led-development.md) ，使用黄金数据集、基于规则的检查以及 LLM 评审打分，为你的智能体构建系统化评估框架。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->