![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 8: Development Wey Evaluation Lead wit Foundry Local

> **Goal:** Build evaluation framework wey dey test and score your AI agents systematically, using the same local model as both the agent wey dem dey test and the judge, so you fit improve prompts wit confidence before you release am.

## Why Make Evaluation Lead Development?

When you dey build AI agents, “e look almost correct” no reach. **Development wey evaluation lead** dey treat agent outputs like code: you go write tests first, measure quality, and only release am when scores reach a threshold.

For the Zava Creative Writer (Part 7), the **Editor agent** don already dey act like small evaluator; e dey decide ACCEPT or REVISE. This lab go turn that pattern into evaluation framework wey you fit repeat and use for any agent or pipeline.

| Problem | Solution |
|---------|----------|
| Prompt changes fit spoil quality without anybody notice | **Golden dataset** dey catch regressions |
| Bias say “e work for one example” | **Many test cases** dey show edge cases |
| People dey judge quality anyhow | **Rule-based + LLM-as-judge scoring** dey give numbers |
| No way to compare prompt versions | **Side-by-side eval runs** wit total scores |

---

## Key Ideas

### 1. Golden Datasets

A **golden dataset** na collection of test cases wey person don choose carefully, wit known expected outputs. Each test case get:

- **Input**: The prompt or question wey you go send to the agent
- **Expected output**: Wetin correct or high-quality response suppose contain (keywords, structure, facts)
- **Category**: Grouping wey dem go use for reporting (for example, “factual accuracy”, “tone”, “completeness”)

### 2. Rule-Based Checks

Fast checks wey dey give the same result and no need LLM:

| Check | Wetin E Dey Test |
|-------|--------------|
| **Length limits** | Response no too short (lazy) or too long (and full of unnecessary talk) |
| **Keywords wey dem require** | Response mention the terms or entities wey dem expect |
| **Format validation** | JSON fit parse, Markdown headers dey present |
| **Content wey dem no allow** | No made-up brand names, no mention of competitors |

### 3. LLM-as-Judge

Use the **same local model** to mark the outputs wey e produce (or outputs from another prompt version). The judge go receive:

- The original question
- The agent response
- The marking criteria

Then e go return score wey get clear structure. This dey follow the Editor pattern for Part 7, but dem dey use am systematically across test suite.

### 4. Eval-Driven Iteration Loop

![Eval-driven iteration loop](../../../images/eval-loop-flowchart.svg)

---

## Wetin You Need Before You Start

| Requirement | Details |
|-------------|---------|
| **Foundry Local SDK** | The samples dey use the SDK directly; you no need install Foundry Local CLI if you no want. Dem go download `phi-3.5-mini` if e never dey cached, so make sure internet dey and disk space plenty enough for the first run. |
| **Platform wey dem support** | Windows 11, version 24H2 (build 26100) or newer; the SDK still dey support macOS and Linux for architectures wey dem support. See the [Foundry Local SDK reference](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) for platform details. |
| **Language runtime** | Use the runtime for the track wey you choose: **Python 3.11–3.14**, **Node.js 22 or newer**, or the **.NET 10 SDK**. |
| **Don Finish** | [Part 5: Single Agents](part5-single-agents.md) and [Part 6: Multi-Agent Workflows](part6-multi-agent-workflows.md) |

---

## Lab Exercises

### Exercise 1 - Run the Evaluation Framework

The workshop get complete evaluation sample wey dey test Foundry Local agent against golden dataset of questions about Zava DIY.

<details>
<summary><strong>🐍 Python</strong></summary>

**Setup:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS:
source venv/bin/activate

pip install -r requirements.txt
```

**Run:**
```bash
python foundry-local-eval.py
```

**Wetin Go Happen:**
1. E go connect to Foundry Local and load the model
2. E go define golden dataset wey get 5 test cases (questions about Zava products)
3. E go run two prompt versions against every test case
4. E go score each response wit **rule-based checks** (length, keywords, format)
5. E go score each response wit **LLM-as-judge** (the same model go mark quality from 1 to 5)
6. E go print scorecard wey dey compare both prompt versions

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

**Setup:**
```bash
cd javascript
npm install
```

**Run:**
```bash
node foundry-local-eval.mjs
```

**Same evaluation pipeline:** golden dataset, two prompt runs, rule-based + LLM scoring, scorecard.

</details>

<details>
<summary><strong>💜 C#</strong></summary>

**Setup:**
```bash
cd csharp
dotnet restore
```

**Run:**
```bash
dotnet run eval
```

**Same evaluation pipeline:** golden dataset, two prompt runs, rule-based + LLM scoring, scorecard.

</details>

---

### Exercise 2 - Understand the Golden Dataset

Check the test cases wey dey inside the evaluation sample. Every test case get:

```
{
  "input":    "What tools do I need to build a deck?",
  "expected": ["saw", "drill", "screws", "level"],
  "category": "product-recommendation"
}
```

**Questions to Think About:**
1. Why the expected values be **keywords** instead of full sentences?
2. How many test cases you need make evaluation reliable?
3. Which categories you go add for your own application?

---

### Exercise 3 - Understand Rule-Based vs LLM-as-Judge Scoring

The evaluation framework dey use **two layers of scoring**:

#### Rule-Based Checks (fast, dey give the same result)

```
✓ Length: 50-500 words       → 1 point
✓ Keywords: 3/4 found        → 0.75 points  
✗ Forbidden: mentions "Home Depot" → 0 points
─────────────────────────────
Rule score: 0.58 / 1.0
```

#### LLM-as-Judge (detailed, based on quality)

The same local model go act as judge wit rubric wey get clear structure:

```
Rate this response on a scale of 1-5:
- 1: Completely wrong or irrelevant
- 2: Partially correct but missing key information
- 3: Adequate but could be improved
- 4: Good response with minor issues
- 5: Excellent, comprehensive, well-structured

Score: 4
Reasoning: The response correctly identifies all necessary tools
and provides practical advice, but could include safety equipment.
```

**Questions to Think About:**
1. When you go trust rule-based checks pass LLM-as-judge?
2. Model fit judge its own output well every time? Wetin be the limits?
3. How this compare wit the Editor agent pattern from Part 7?

---

### Exercise 4 - Compare Prompt Versions

The sample dey run **two prompt versions** against the same test cases:

| Version | Style of System Prompt |
|---------|-------------------|
| **Basic** | General: “You are a helpful assistant” |
| **Specialised** | Detailed: “You are a Zava DIY expert who recommends specific products and provides step-by-step guidance” |

After you run am, you go see scorecard like this:

```
╔══════════════════════════════════════════════════════════════╗
║                    EVALUATION SCORECARD                      ║
╠══════════════════════════════════════════════════════════════╣
║ Prompt Variant    │ Rule Score │ LLM Score │ Combined       ║
╠═══════════════════╪════════════╪═══════════╪════════════════╣
║ Baseline          │ 0.62       │ 3.2 / 5   │ 0.62           ║
║ Specialised       │ 0.81       │ 4.1 / 5   │ 0.81           ║
╚══════════════════════════════════════════════════════════════╝
```

These numbers na examples, no be results wey you suppose expect. If the judge return JSON number from 1 to 5 instead of the object wey dem request, the samples go save the score without the reasoning. Dem go still flag response wey no be JSON but get one labelled score or score for the first line. Any other invalid response go stop the evaluation instead of making up score. If one run finish, e no mean say later run go finish or produce the same scores. Scores no prove say facts correct, so check the responses and compare dem wit references wey you trust.

**Exercises:**
1. Run the evaluation and write down the score for each version
2. Make the specialised prompt even more specific. The score improve?
3. Add third prompt version and compare all three.
4. Try changing the model alias (for example `phi-4-mini` against `phi-3.5-mini`) and compare the results.

---

### Exercise 5 - Use Evaluation for Your Own Agent

Use the evaluation framework as template for your own agents:

1. **Define your golden dataset**: write 5 to 10 test cases wit expected keywords.
2. **Write your system prompt**: the agent instructions wey you wan test.
3. **Run the eval**: get baseline scores.
4. **Improve am**: adjust the prompt, run am again, and compare.
5. **Set a threshold**: for example, “no release if combined score below 0.75”.

---

### Exercise 6 - Connection to the Zava Editor Pattern

Look back at the Editor agent for Zava Creative Writer (`zava-creative-writer-local/src/api/agents/editor/editor.py`):

```python
# The editor is an LLM-as-judge in production:
{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}
```

This na the **same idea** as Part 8 LLM-as-judge, but dem don put am inside production pipeline instead of offline test suite. Both patterns:

- Use structured JSON output from the model.
- Use quality criteria wey dem define inside the system prompt.
- Make pass/or fail decision.

**The difference:** The editor dey run for production (for every request). The evaluation framework dey run during development (before you release am).

---

## Key Things to Remember

| Idea | Wetin You Go Take Away |
|---------|----------|
| **Golden datasets** | Choose test cases early; dem na your regression tests for AI |
| **Rule-based checks** | Fast, dey give the same result, and dey catch obvious failures (length, keywords, format) |
| **LLM-as-judge** | Detailed quality scoring using the same local model |
| **Prompt comparison** | Run many versions against the same test suite so you fit choose the best one |
| **On-device advantage** | All evaluation runs happen locally: no API cost, no rate limit, no data comot from your machine |
| **Eval-before-ship** | Set quality thresholds and block releases based on evaluation scores |

---

## Next Steps

- **Make am bigger**: Add more test cases and categories to your golden dataset.
- **Automate am**: Put evaluation inside your CI/CD pipeline.
- **Advanced judges**: Use bigger model as judge while you dey test output from smaller model.
- **Track am over time**: Save evaluation results so you fit compare prompt and model versions.

---

## Next Lab

Continue to [Part 9: Voice Transcription with Whisper](part9-whisper-voice-transcription.md) to learn about speech-to-text on-device using the Foundry Local SDK.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->