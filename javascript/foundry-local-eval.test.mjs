import assert from "node:assert/strict";
import test from "node:test";
import { llmJudge } from "./foundry-local-eval.mjs";

function judge(content) {
  const client = {
    chat: {
      completions: {
        create: async () => ({ choices: [{ message: { content } }] }),
      },
    },
  };
  return llmJudge(client, "model", "question", "response");
}

test("accepts a structured result and a bare score", async () => {
  assert.deepEqual(await judge('{"score": 4, "reasoning": "Good"}'),
    { score: 4, reasoning: "Good" });
  assert.deepEqual(await judge("4"),
    { score: 4, reasoning: "Judge returned a score without reasoning." });
  assert.deepEqual(await judge("**Score:** 4\n**Reasoning:** Good"),
    { score: 4, reasoning: "Non-JSON judge response: **Score:** 4\n**Reasoning:** Good" });
  assert.deepEqual(await judge("4\nGood answer."),
    { score: 4, reasoning: "Non-JSON judge response: 4\nGood answer." });
});

test("rejects invalid judge outputs rather than inventing a score", async () => {
  for (const content of ["not JSON", "Score: 2; score: 4", "null", "true", "[]", "6",
    '{"score": "4"}', '{"score": 4, "reasoning": null}']) {
    await assert.rejects(judge(content));
  }
});
