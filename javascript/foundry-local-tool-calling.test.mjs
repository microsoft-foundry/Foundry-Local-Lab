import assert from "node:assert/strict";
import { test } from "node:test";
import { OpenAI } from "openai";
import { runToolCallConversation } from "./foundry-local-tool-calling.mjs";

const modelId = "qwen2.5-0.5b";
const tools = [
  {
    type: "function",
    function: {
      name: "get_weather",
      description: "Get the current weather for a given city",
      parameters: {
        type: "object",
        properties: { city: { type: "string" } },
        required: ["city"],
      },
    },
  },
];

test("sends null-content tool-call messages and matching tool results", async () => {
  const requests = [];
  let responseNumber = 0;
  const client = new OpenAI({
    apiKey: "foundry-local",
    baseURL: "http://127.0.0.1:1/v1",
    fetch: async (_url, init) => {
      requests.push(JSON.parse(init.body));
      responseNumber++;
      const message =
        responseNumber === 1
          ? {
              role: "assistant",
              content: null,
              tool_calls: [
                {
                  id: "call_weather_1",
                  type: "function",
                  function: {
                    name: "get_weather",
                    arguments: '{"city":"London"}',
                  },
                },
              ],
            }
          : { role: "assistant", content: "London is 18°C and partly cloudy." };
      return new Response(
        JSON.stringify({
          id: `chatcmpl-mock-${responseNumber}`,
          object: "chat.completion",
          created: 0,
          model: modelId,
          choices: [{ index: 0, finish_reason: responseNumber === 1 ? "tool_calls" : "stop", message }],
        }),
        { headers: { "content-type": "application/json" } }
      );
    },
  });
  const messages = [
    { role: "system", content: "Use the supplied tool." },
    { role: "user", content: "Weather in London?" },
  ];

  const logged = [];
  const originalLog = console.log;
  console.log = (...args) => logged.push(args.join(" "));
  let result;
  try {
    result = await runToolCallConversation({
      client,
      modelId,
      messages,
      tools,
    });
  } finally {
    console.log = originalLog;
  }

  assert.equal(requests.length, 2);
  assert.deepEqual(logged, [
    "Model requested 1 tool call(s):",
    '  → get_weather({"city":"London"})',
    '  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}',
  ]);
  assert.equal(requests[0].model, modelId);
  assert.deepEqual(requests[0].tools, tools);
  assert.deepEqual(requests[1].messages[2], {
    role: "assistant",
    content: null,
    tool_calls: [
      {
        id: "call_weather_1",
        type: "function",
        function: {
          name: "get_weather",
          arguments: '{"city":"London"}',
        },
      },
    ],
  });
  assert.deepEqual(requests[1].messages[3], {
    role: "tool",
    tool_call_id: "call_weather_1",
    content:
      '{"city":"London","temperature":"18°C","condition":"Partly cloudy"}',
  });
  assert.equal(result.finalMessage.content, "London is 18°C and partly cloudy.");
});

test("returns a direct assistant answer without making a second request", async () => {
  let requestCount = 0;
  const client = new OpenAI({
    apiKey: "foundry-local",
    baseURL: "http://127.0.0.1:1/v1",
    fetch: async () => {
      requestCount++;
      return new Response(
        JSON.stringify({
          id: "chatcmpl-mock-direct",
          object: "chat.completion",
          created: 0,
          model: modelId,
          choices: [
            {
              index: 0,
              finish_reason: "stop",
              message: { role: "assistant", content: "Direct answer." },
            },
          ],
        }),
        { headers: { "content-type": "application/json" } }
      );
    },
  });

  const result = await runToolCallConversation({
    client,
    modelId,
    messages: [{ role: "user", content: "Hello" }],
    tools,
  });

  assert.equal(requestCount, 1);
  assert.equal(result.assistantMessage.content, "Direct answer.");
  assert.equal(result.finalMessage, null);
  assert.deepEqual(result.toolCalls, []);
});

test("rejects empty direct and post-tool answers", async () => {
  const toolCall = {
    id: "call_weather_1",
    type: "function",
    function: { name: "get_weather", arguments: '{"city":"London"}' },
  };
  for (const messages of [
    [{ content: "  " }],
    [{ content: null, tool_calls: [toolCall] }, { content: "" }],
  ]) {
    const client = {
      chat: {
        completions: {
          create: async () => ({ choices: [{ message: messages.shift() }] }),
        },
      },
    };
    await assert.rejects(
      runToolCallConversation({ client, modelId, messages: [], tools }),
      /no answer text/
    );
  }
});
