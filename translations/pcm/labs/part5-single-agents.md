![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 5: How to Build AI Agents with Agent Framework

> **Goal:** Build one agent wey get instructions and clear role, wey local Foundry Local model dey power.

## Wetin Be AI Agent?

For Part 3, you send prompt give model. Agent add instructions and one way to run tasks around dat model: for example, you fit ask am make e act like helpful code reviewer. Some agents fit use tools or keep conversation history too, but you need configure those abilities; the word “agent” no guarantee say dem dey available.

For dis lab, you go run agent, change im role, and see how to carry context from one turn go another. Na still the model dey generate answer, so check important results.

![ChatAgent Pattern](../../../translated_images/pcm/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) dey provide agent abstractions for different model providers. Python dey use im Foundry Local integration. C# dey wrap general OpenAI-compatible chat client wey point to the local service; the framework [Foundry Local integration guide](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) no list native .NET provider for now. The JavaScript example instead build small **hand-written** `ChatAgent` around the OpenAI client; e no be Agent Framework integration.

| Concept | For dis workshop |
|---------|------------------|
| Client | E connect agent to local model. |
| Instructions | Dem describe the role and the kind behaviour wey you want. |
| Run | E send task and receive response. |
| Session or history | E carry previous turns when you reuse am on purpose. |

---

## Exercises

### Exercise 1 - Understand the Agent Pattern

Agent combine model client with instructions and one invocation. Instructions no be the same as user message: dem describe the agent im ongoing role, while user message give am task for dat run.

Think about code reviewer. Im instructions fit ask am make e give helpful feedback; user message provide the code wey e go review. How answer fit change if the instructions instead ask for short summary?

### Exercise 2 - Run the Single-Agent Example

Choose one language. The first run fit download model and execution providers, so allow time and disk space. The samples use different aliases: Python dey use `phi-4-mini`; JavaScript and C# dey use `phi-3.5-mini`. If alias no dey available, choose compatible chat model from `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Use Python 3.11–3.14. From the repository root, set up the workshop environment:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

For macOS or Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Read [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py). E import `Agent` from `agent_framework` and `FoundryLocalClient` from `agent_framework.foundry`, create `FoundryLocalClient(model=alias)`, and pass am to `Agent(client=client, ...)`. E print `result.text`, then use `agent.run(..., stream=True)` for streamed response. The client prepare the model and local HTTP service; the sample close im client and manager when e dey shut down. See the [official Foundry Local integration](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Use Node.js 22 or later. Read [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` dey return the manager, wey start the web service. The sample load the model and build OpenAI client using the URL wey e discover plus `/v1`. Im own `ChatAgent` dey send the instructions, saved history, and user message; e save each turn inside memory array.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Read [`SingleAgent.cs`](../../../csharp/SingleAgent.cs). The sample prepare execution providers and model, start local service, and create OpenAI `ChatClient` wey point to the URL wey e discover. `AsAIAgent()` dey wrap that client as Agent Framework `AIAgent`. `RunAsync()` dey return response; `RunStreamingAsync()` dey provide updates. The project target .NET 10 and get reference to `Microsoft.Agents.AI.OpenAI` 1.28.0. For newer releases, check the [Agent Framework release notes](https://github.com/microsoft/agent-framework/releases) and the [official OpenAI integration](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Wetin you suppose see:** Python and C# dey print one complete joke and streamed response. The JavaScript example dey print one complete response. The wording dey change based on model and run.

> **How to Fix Problem:** If model no dey found or e no go load, check the aliases and hardware wey dey available for Parts 1–2. Check dependency versions inside the manifest of the project wey you choose instead of mixing examples from old SDKs.

### Exercise 3 - Change the Persona

Instructions dey help shape agent im response. Try one of these roles by replacing the `instructions` text inside the sample wey you choose:

| Persona | Example instructions |
|---------|----------------------|
| Code reviewer | “Give helpful feedback about readability and correctness.” |
| Travel guide | “Suggest activities for visitor and briefly explain each choice.” |
| Socratic tutor | “Guide the learner with questions instead of giving the answer straightaway.” |
| Technical writer | “Explain technical ideas clearly and include short example.” |

1. Change the user prompt to match the role.
2. Run the example again and compare the answer with the first one.
3. Make the instructions more specific and try one more time.

**Wetin you suppose see:** The response suppose reflect the new role, even though instruction no guarantee say the output go correct or follow wetin dem ask.

### Exercise 4 - Carry Context Between Turns

Agent instructions no automatically mean say separate calls go share one conversation. A **session** dey hold context for one conversation; reuse am for both calls. The workshop Python and C# single-agent samples no pass shared session, so no present their two calls as memory demonstration. For dis exercise, change the agent instructions to “You are a helpful assistant” before you replace the calls.

For the Python sample, after you create `agent`, replace the non-streaming and streaming demonstration blocks inside `try` with:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

For the C# sample, after you create `joker`, replace the code from `var prompt` to the streaming output with:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

These na additions inside the sample methods wey already dey, no be separate files. For JavaScript, the single-agent sample already dey keep `this.history`. Replace im existing `agent.run()` call and print statement, before cleanup, with:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Both calls dey use the same agent instance. Im history dey only inside memory and e go lost when the process end.

**Wetin you suppose see:** The second response fit use the name from the first turn. If e no do am, check the messages or session and try again; generated answers no dey predictable. See [Agent Framework conversations and memory](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Exercise 5 - Ask for Structured Output

Ask the agent make e return JSON object with `sentiment` and `summary` fields for one short sentence. The Python exercise wey follow dey build on the single-agent sample wey already dey: add `import json` near the imports, change the agent instructions to `Return only JSON with string fields sentiment and summary.`, and replace the demonstration calls inside `try` with:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

For JavaScript or C#, make the same change to the instructions and use the text wey the sample return with `JSON.parse` or `System.Text.Json.JsonDocument.Parse`, respectively. Handle parse errors and check say both fields dey, and say dem contain strings, before you use dem. Run the example several times and compare the raw responses if validation fail.

**Wetin you suppose see:** You fit get useful JSON object, but instructions alone no enforce schema or guarantee valid response. No ever treat confidence wey model report by itself like calibrated probability. For structured-output options wey dey supported, see the [Agent Framework structured output guide](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Important Things to Remember

| Concept | Wetin You Learn |
|---------|-----------------|
| Role | Instructions dey guide behaviour but no guarantee am. |
| Framework and custom code | Python and C# dey use Agent Framework; JavaScript dey build im own wrapper. |
| Conversation | Reuse session or keep history by yourself to carry context. |
| Structured output | Parse and validate model output, even when you ask for JSON. |
| Local execution | Foundry Local dey run model on the device; you need internet connection for the first downloads. |

## Wetin to Do Next

Continue to [Part 6: Multi-Agent Workflows](part6-multi-agent-workflows.md) to connect specialised agents into one pipeline.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->