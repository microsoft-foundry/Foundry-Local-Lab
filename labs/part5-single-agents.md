![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 5: Building AI Agents with the Agent Framework

> **Goal:** Build an agent with instructions and a defined role, powered by a local Foundry Local model.

## What Is an AI Agent?

In Part 3 you sent a prompt to a model. An agent adds instructions and a way to run tasks around that model: for example, you can ask it to act as a helpful code reviewer. Some agents can also use tools or maintain conversation history, but those capabilities need to be configured; they aren't guaranteed by the word “agent”.

In this lab you'll run an agent, change its role, and explore how to carry context between turns. The model still generates the answer, so check important results.

![ChatAgent Pattern](../images/part5-agent-pattern.png)

## The Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) provides agent abstractions for different model providers. Python uses its Foundry Local integration. C# wraps a generic OpenAI-compatible chat client pointed at the local service; the framework's [Foundry Local integration guide](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) does not currently list a native .NET provider. The JavaScript example instead implements a small **hand-written** `ChatAgent` around the OpenAI client; it is not an Agent Framework integration.

| Concept | In this workshop |
|---------|------------------|
| Client | Connects the agent to a local model. |
| Instructions | Describe the role and desired behaviour. |
| Run | Sends a task and receives a response. |
| Session or history | Carries previous turns when explicitly reused. |

---

## Exercises

### Exercise 1 - Understand the Agent Pattern

An agent combines a model client with instructions and an invocation. Instructions are different from the user message: they describe the agent's ongoing role, while the user message gives it a task for this run.

Consider a code reviewer. Its instructions might ask for constructive feedback; a user's message supplies the code to review. How might the answer change if the instructions instead asked for a short summary?

### Exercise 2 - Run the Single-Agent Example

Choose one language. The first run may download a model and execution providers, so allow time and disk space. The samples use different aliases: Python uses `phi-4-mini`; JavaScript and C# use `phi-3.5-mini`. If an alias is unavailable, choose a compatible chat model from `foundry model list`.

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

On macOS or Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

Read [`foundry-local-with-agf.py`](../python/foundry-local-with-agf.py). It imports `Agent` from `agent_framework` and `FoundryLocalClient` from `agent_framework.foundry`, creates `FoundryLocalClient(model=alias)`, and passes it to `Agent(client=client, ...)`. It prints `result.text`, then uses `agent.run(..., stream=True)` for a streamed response. The client prepares the model and local HTTP service; the sample closes its client and manager at shutdown. See the [official Foundry Local integration](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Use Node.js 22 or later. Read [`foundry-local-with-agent.mjs`](../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` returns the manager, which starts the web service. The sample loads the model and constructs an OpenAI client using the discovered URL plus `/v1`. Its own `ChatAgent` sends the instructions, saved history, and user message; it saves each turn in an in-memory array.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

Read [`SingleAgent.cs`](../csharp/SingleAgent.cs). The sample prepares execution providers and a model, starts a local service, and creates an OpenAI `ChatClient` pointing at its discovered URL. `AsAIAgent()` wraps that client as an Agent Framework `AIAgent`. `RunAsync()` returns a response; `RunStreamingAsync()` yields updates. The project targets .NET 10 and references `Microsoft.Agents.AI.OpenAI` 1.28.0. For newer releases, check the [Agent Framework release notes](https://github.com/microsoft/agent-framework/releases) and the [official OpenAI integration](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**Expected outcome:** Python and C# print a complete joke and a streamed response. The JavaScript example prints one complete response. Wording varies by model and run.

> **Troubleshooting:** If the model isn't found or won't load, check the available aliases and hardware in Parts 1–2. Check the dependency versions in the selected project's manifest rather than mixing examples from older SDKs.

### Exercise 3 - Change the Persona

Instructions help shape an agent's response. Try one of the following roles by replacing the `instructions` text in your chosen sample:

| Persona | Example instructions |
|---------|----------------------|
| Code reviewer | “Give constructive feedback about readability and correctness.” |
| Travel guide | “Suggest activities for a visitor and explain each choice briefly.” |
| Socratic tutor | “Guide the learner with questions rather than giving the answer immediately.” |
| Technical writer | “Explain technical ideas clearly and include a short example.” |

1. Change the user prompt to match the role.
2. Run the example again and compare the answer with the original.
3. Make the instructions more specific and try once more.

**Expected outcome:** The response should reflect the new role, although an instruction is not a guarantee of correct or compliant output.

### Exercise 4 - Carry Context Between Turns

An agent's instructions do not automatically mean that independent calls share a conversation. A **session** holds context for a conversation; reuse it for both calls. The workshop's Python and C# single-agent samples do not pass a shared session, so their two calls should not be presented as a memory demonstration. For this exercise, change the agent's instructions to “You are a helpful assistant” before replacing the calls.

In the Python sample, after creating `agent`, replace the non-streaming and streaming demonstration blocks inside `try` with:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

In the C# sample, after creating `joker`, replace the code from `var prompt` through the streaming output with:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

These are additions inside the existing sample methods, not standalone files. In JavaScript, the single-agent sample already retains `this.history`. Replace its existing `agent.run()` call and print statement, before cleanup, with:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

Both calls use the same agent instance. Its history is only in memory and is lost when the process ends.

**Expected outcome:** The second response can use the name from the first turn. If it doesn't, inspect the messages or session and try again; generated answers aren't deterministic. See [Agent Framework conversations and memory](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### Exercise 5 - Request Structured Output

Ask the agent to return a JSON object with `sentiment` and `summary` fields for a short sentence. The following Python exercise builds on the existing single-agent sample: add `import json` near its imports, change the agent instructions to `Return only JSON with string fields sentiment and summary.`, and replace the demonstration calls inside `try` with:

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

In JavaScript or C#, apply the same change to the instructions and use the sample's returned text with `JSON.parse` or `System.Text.Json.JsonDocument.Parse`, respectively. Handle parse errors and check that both fields exist and contain strings before using them. Run the example several times and compare the raw responses if validation fails.

**Expected outcome:** You may get a useful JSON object, but instructions alone do not enforce a schema or guarantee a valid response. Never treat a model's self-reported confidence as a calibrated probability. For supported structured-output options, see the [Agent Framework structured output guide](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## Key Takeaways

| Concept | What You Learned |
|---------|-----------------|
| Role | Instructions guide behaviour but do not guarantee it. |
| Framework and custom code | Python and C# use Agent Framework; JavaScript implements its own wrapper. |
| Conversation | Reuse a session or explicitly retain history to carry context. |
| Structured output | Parse and validate model output, even when JSON is requested. |
| Local execution | Foundry Local runs the model on the device; initial downloads require connectivity. |

## Next Steps

Continue to [Part 6: Multi-Agent Workflows](part6-multi-agent-workflows.md) to connect specialised agents into a pipeline.
