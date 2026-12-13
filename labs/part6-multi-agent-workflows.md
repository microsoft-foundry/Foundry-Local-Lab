![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 6: Multi-Agent Workflows

> **Goal:** Connect specialised agents into a local, sequential workflow and understand how information passes between them.

## Why Multi-Agent?

In Part 5 you gave one agent a role. A multi-agent workflow divides a larger task into smaller roles: for example, one agent proposes notes, another writes a draft, and a third reviews it.

This separation makes each step easier to inspect, but it doesn't make the results automatically accurate. Each agent can repeat or introduce errors, so verify important claims against reliable sources.

![Multi-Agent Workflow](../images/part6-multi-agent-flow.png)

| Pattern | Description |
|---------|-------------|
| Sequential | One step's output becomes input to the next. |
| Feedback loop | An evaluator's feedback triggers a revision, subject to a stopping rule. |
| Shared model | Agents use the same local model or endpoint but different instructions. This does not automatically share their conversation histories. |
| Structured hand-off | A validated structure, such as a JSON object, can make outputs easier to process. |

---

## Exercises

### Exercise 1 - Run the Multi-Agent Pipeline

The samples use a Researcher → Writer → Editor sequence. Choose a language and run the complete sample from the repository root. First-time model and execution-provider downloads may take time.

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

On macOS or Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-multi-agent.py
```

Read [`foundry-local-multi-agent.py`](../python/foundry-local-multi-agent.py). It creates three Agent Framework `Agent` objects using one `FoundryLocalClient(model="phi-4-mini")`.

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-multi-agent.mjs
```

Read [`foundry-local-multi-agent.mjs`](../javascript/foundry-local-multi-agent.mjs). It uses three instances of the sample's hand-written `ChatAgent`, not Microsoft Agent Framework. The instances share an OpenAI client pointed at the local service; this multi-agent wrapper does not retain conversation history.

Use Node.js 22 or later, as specified by the workshop's `package.json`.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run multi
```

Read [`MultiAgent.cs`](../csharp/MultiAgent.cs). It uses `AsAIAgent()` to create three Agent Framework agents from one local OpenAI chat client. The project targets .NET 10.

</details>

**Expected outcome:** The program prints research notes, a draft, and an editorial verdict. The Python sample uses `phi-4-mini`; the JavaScript and C# samples use `phi-3.5-mini`. Output and model availability vary. Choose another available chat alias if needed.

### Exercise 2 - Trace the Hand-offs

Find these three calls in your sample and follow the data:

1. The **Researcher** receives the topic and produces notes.
2. The **Writer** receives those notes and drafts an article.
3. The **Editor** receives both the notes and the draft and produces a verdict.

In Python and JavaScript the hand-offs use the preceding result's `.text`; C# interpolates the returned response objects into the next prompt. The code explicitly calls each agent in order. Although Python and C# use Agent Framework **agents**, none of these three examples builds an Agent Framework workflow: the sequencing is hand-written application code.

**Expected outcome:** You can identify exactly which text each agent receives. The Researcher has no web-search tool in these samples: its “research” is generated from the model's existing knowledge, not verified evidence. The Editor can compare the draft with the notes, but cannot independently establish that the notes are true.

> **Tip:** A verdict of `ACCEPT` or `REVISE` is just generated text here. The samples print it; they do not parse it, retry, or enforce publication rules.

### Exercise 3 - Add a Fourth Agent

Extend a copy of your chosen sample with a headline writer after the editor call. Give it instructions to propose three distinct headlines and pass it the draft. Use the same construction pattern as the existing agents: Python `Agent(client=client, ...)`, JavaScript `new ChatAgent({ client, modelId: model.id, ... })`, or C# `chatClient.AsAIAgent(...)`.

Insert the matching example after the editor's verdict is printed, but before cleanup. These snippets use the variables already created by the samples; they are not standalone programs.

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

Keep the snippet inside the existing `try` block so the client is still open.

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

**Expected outcome:** The new step prints headline suggestions based on the draft. In the existing sequence, this runs regardless of the editor's verdict. If you want it to run only after acceptance, implement and validate that decision explicitly rather than assuming a text verdict is reliable.

You could instead add a “fact checker” that compares claims with provided notes. Describe it as a **consistency checker** unless it has access to independent, trustworthy sources.

### Exercise 4 - Design a Workflow

Choose a domain and describe each role's inputs and outputs before writing code:

| Domain | Example sequence |
|--------|------------------|
| Code review | Analyser → Reviewer → Summariser |
| Customer support | Classifier → Responder → Quality checker |
| Education | Quiz maker → Answerer → Grader |
| Data analysis | Interpreter → Analyst → Reporter |

1. Define three roles and their instructions.
2. Decide what information passes to each step and what happens if a response is missing.
3. Implement a sequential version using the sample for your language.
4. Optionally add a revision loop with a maximum attempt count and a clear outcome when the limit is reached.

**Expected outcome:** You can explain the order of calls, the context each role receives, and when the workflow stops. Adding a feedback loop is an extension, not a feature already present in the sample.

---

## Orchestration Patterns

### Sequential Pipeline

![Sequential Pipeline](../images/part6-sequential-pipeline.png)

In a sequential pipeline each stage runs after the previous stage. This is straightforward to debug because you can inspect each hand-off.

### Feedback Loop

![Feedback Loop](../images/part6-feedback-loop.png)

A reviewer can request another attempt. Implement an explicit decision, an attempt limit, and error handling; a model's verdict alone is not a dependable control mechanism.

### Shared Context

![Shared Context](../images/part6-shared-context.png)

A shared client or model saves setup, but it doesn't itself share conversation history. The samples pass notes and draft explicitly in prompts. For larger pipelines, [Agent Framework sequential orchestration](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential) provides workflow builders; its conversation hand-offs differ from these hand-written prompts, so consult the guide rather than assuming identical behaviour.

---

## Key Takeaways

| Concept | What You Learned |
|---------|-----------------|
| Specialisation | Instructions give each agent a distinct role. |
| Hand-offs | Application code passes selected outputs to later steps. |
| Orchestration | The samples call agents sequentially; they do not use a framework workflow builder. |
| Verification | Generated research and editorial verdicts require independent checks. |
| Feedback | Retries and stopping conditions must be implemented explicitly. |

## Resources

- [Foundry Local integration for Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local)
- [OpenAI integration for Agent Framework](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai)
- [Sequential orchestration](https://learn.microsoft.com/en-us/agent-framework/workflows/orchestrations/sequential)

## Next Steps

Continue to [Part 7: Zava Creative Writer](part7-zava-creative-writer.md) to explore a larger multi-agent application.
