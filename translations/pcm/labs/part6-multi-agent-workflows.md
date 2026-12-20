![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 6: Multi-Agent Workflows

> **Aim:** Join agents wey get special skills into one local, step-by-step workflow, and understand how information dey pass between dem.

## Why Use Multi-Agent?

For Part 5, you give one agent a role. A multi-agent workflow dey divide one big task into smaller roles: for example, one agent dey suggest notes, another dey write draft, and third one dey review am.

This separation dey make each step easier to check, but e no mean say the results go automatically correct. Each agent fit repeat mistakes or add new ones, so check important claims against reliable sources.

![Multi-Agent Workflow](../../../translated_images/pcm/part6-multi-agent-flow.8814fb729ce55c93.webp)

| Pattern | Description |
|---------|-------------|
| Sequential | The output from one step become the input for the next one. |
| Feedback loop | Feedback from evaluator dey trigger revision, according to a rule wey dey determine when to stop. |
| Shared model | Agents dey use the same local model or endpoint, but different instructions. This no automatically share their conversation history. |
| Structured hand-off | One structure wey dem don validate, like JSON object, fit make output easier to process. |

---

## Exercises

### Exercise 1 - Run the Multi-Agent Pipeline

The samples dey use Researcher → Writer → Editor sequence. Choose language and run the complete sample from the repository root. E fit take time to download model and execution provider for the first time.

<details>
<summary><strong>🐍 Python</strong></summary>

With Python 3.11–3.14, set up the workshop environment:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

For macOS or Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Read am [`foundry-local-multi-agent.py`](../../../python/foundry-local-multi-agent.py). E dey create three Agent Framework `Agent` objects wey dey use one `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Read am [`foundry-local-multi-agent.mjs`](../../../javascript/foundry-local-multi-agent.mjs). E dey use three instances of the sample wey dem write by hand `ChatAgent`, no be Microsoft Agent Framework. The instances dey share OpenAI client wey connect to the local service; this multi-agent wrapper no dey keep conversation history.

Use Node.js 22 or later, as the workshop `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Read am [`MultiAgent.cs`](../../../csharp/MultiAgent.cs). E dey use `AsAIAgent()` to create three Agent Framework agents from one local OpenAI chat client. The project dey target .NET 10.

</details>

**Expected result:** The program dey print research notes, draft, and editorial verdict. The Python sample dey use `phi-4-mini`; the JavaScript and C# samples dey use `phi-3.5-mini`. Output and model availability dey vary. Choose another chat alias wey dey available if e need.

### Exercise 2 - Follow the Hand-offs

Find these three calls for your sample and follow the data:

1. The **Researcher** dey receive the topic and produce notes.
2. The **Writer** dey receive those notes and write article draft.
3. The **Editor** dey receive both the notes and draft, then produce verdict.

For Python and JavaScript, the hand-offs dey use the previous result's `.text`; C# dey insert the returned response objects into the next prompt. The code dey call each agent one after the other. Even though Python and C# dey use Agent Framework **agents**, none of these three examples dey build Agent Framework workflow: na application code wey dem write by hand dey arrange the steps.

**Expected result:** You fit identify exactly which text each agent dey receive. The Researcher no get web-search tool for these samples: the model dey generate its “research” from wetin e don know already, no be verified evidence. The Editor fit compare the draft with the notes, but e no fit independently confirm say the notes na true.

> **Tip:** Verdict of `ACCEPT` or `REVISE` na just generated text for here. The samples dey print am; dem no parse am, try again, or enforce publication rules.

### Exercise 3 - Add Fourth Agent

Extend copy of the sample wey you choose with headline writer after the editor call. Give am instructions to suggest three different headlines and pass the draft give am. Use the same pattern wey the existing agents use to set am up: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, or C# `chatClient.AsAIAgent(...)`.

Put the matching example after dem don print the editor's verdict, but before cleanup. These snippets dey use the variables wey the samples don already create; dem no be programs wey fit run by themselves.

<details>
<summary><strong>🐍 Python</strong></summary>

```python
headline_agent = Agent(
    client=client,
    name="HeadlineWriter",
    instructions="Suggest three distinct headlines for the article.",
)
headlines = await headline_agent.run(f"Article:\n{writer_result.text}")
print(f"\n--- Headlines ---\n{headlines.text}")
```

Keep the snippet inside the existing `try` block so the client go still dey open.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```javascript
const headlineAgent = new ChatAgent({
  client,
  modelId: model.id,
  name: "HeadlineWriter",
  instructions: "Suggest three distinct headlines for the article.",
});
const headlines = await headlineAgent.run(`Article:\n${writerResult.text}`);
console.log(`\n--- Headlines ---\n${headlines.text}`);
```

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```csharp
AIAgent headlineAgent = chatClient.AsAIAgent(
    name: "HeadlineWriter",
    instructions: "Suggest three distinct headlines for the article.");
var headlines = await headlineAgent.RunAsync($"Article:\n{draft}");
Console.WriteLine($"\n--- Headlines ---\n{headlines}");
```

</details>

**Expected result:** The new step dey print headline suggestions wey dey based on the draft. For the existing sequence, e go run no matter wetin the editor's verdict be. If you want make e run only after approval, implement and validate that decision clearly instead of assuming say text verdict dey reliable.

You fit add “fact checker” instead, wey go compare claims with notes wey dem provide. Describe am as **consistency checker** unless e fit access independent, trustworthy sources.

### Exercise 4 - Design Workflow

Choose one area and describe the input and output for each role before you write code:

| Area | Example sequence |
|--------|------------------|
| Code review | Analyser → Reviewer → Summariser |
| Customer support | Classifier → Responder → Quality checker |
| Education | Quiz maker → Answerer → Grader |
| Data analysis | Interpreter → Analyst → Reporter |

1. Define three roles and their instructions.
2. Decide wetin information go pass to each step and wetin go happen if response no dey.
3. Implement sequential version wey dey use the sample for your language.
4. If you like, add revision loop with maximum number of attempts and clear result for when e reach the limit.

**Expected result:** You fit explain the order of calls, the context each role dey receive, and when the workflow dey stop. Adding feedback loop na extension, no be feature wey dey inside the sample already.

---

## Orchestration Patterns

### Sequential Pipeline

![Sequential Pipeline](../../../translated_images/pcm/part6-sequential-pipeline.1c0bf50e3da3fe47.webp)

For sequential pipeline, each stage dey run after the one before am. E dey easy to debug because you fit check each hand-off.

### Feedback Loop

![Feedback Loop](../../../translated_images/pcm/part6-feedback-loop.40f9ce0aa4b8ae78.webp)

Reviewer fit ask for another attempt. Implement clear decision, attempt limit, and error handling; verdict from model alone no be dependable way to control am.

### Shared Context

![Shared Context](../../../translated_images/pcm/part6-shared-context.63704188ab4995e4.webp)

Shared client or model dey save setup work, but e no share conversation history by itself. The samples dey pass notes and draft directly inside prompts. For bigger pipelines, [Agent Framework sequential orchestration](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) dey provide workflow builders; the way conversation dey pass between agents dey different from these prompts wey dem write by hand, so check the guide instead of assuming say dem dey behave the same way.

---

## Main Things to Remember

| Concept | Wetin You Learn |
|---------|-----------------|
| Specialisation | Instructions dey give each agent different role. |
| Hand-offs | Application code dey pass selected outputs to later steps. |
| Orchestration | The samples dey call agents one after the other; dem no dey use framework workflow builder. |
| Verification | You need independent checks for generated research and editorial verdicts. |
| Feedback | You must implement retries and stopping conditions clearly. |

## Resources

- [Foundry Local integration for Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI integration for Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sequential orchestration](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Next Steps

Continue to [Part 7: Zava Creative Writer](part7-zava-creative-writer.md) to explore bigger multi-agent application.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->