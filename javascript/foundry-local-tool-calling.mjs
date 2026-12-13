import { OpenAI } from "openai";
import { FoundryLocalManager } from "foundry-local-sdk";
import { pathToFileURL } from "node:url";

// Tool-calling support varies by model variant. Check the Foundry Local
// catalog entry for the exact alias and selected variant before using tools.
const alias = "qwen2.5-0.5b";

const tools = [
  {
    type: "function",
    function: {
      name: "get_weather",
      description: "Get the current weather for a given city",
      parameters: {
        type: "object",
        properties: {
          city: { type: "string", description: "The city name, e.g. London" },
        },
        required: ["city"],
      },
    },
  },
  {
    type: "function",
    function: {
      name: "get_population",
      description: "Get the population of a given city",
      parameters: {
        type: "object",
        properties: {
          city: { type: "string", description: "The city name, e.g. London" },
        },
        required: ["city"],
      },
    },
  },
];

function executeTool(name, args) {
  if (name === "get_weather") {
    return JSON.stringify({
      city: args.city,
      temperature: "18°C",
      condition: "Partly cloudy",
    });
  }
  if (name === "get_population") {
    const pops = {
      london: "8.8 million",
      paris: "2.1 million",
      tokyo: "14 million",
    };
    return JSON.stringify({
      city: args.city,
      population: pops[args.city?.toLowerCase()] || "Unknown",
    });
  }
  return JSON.stringify({ error: "Unknown tool" });
}

function requireAnswer(message) {
  if (!message.content?.trim()) {
    throw new Error("The model returned no answer text. Try a different model or prompt.");
  }
}

export async function runToolCallConversation({
  client,
  modelId,
  messages,
  tools,
}) {
  const response = await client.chat.completions.create({
    model: modelId,
    messages,
    tools,
  });
  const assistantMessage = response.choices[0].message;
  const requestedCalls = assistantMessage.tool_calls || [];

  if (requestedCalls.length === 0) {
    requireAnswer(assistantMessage);
    return { assistantMessage, finalMessage: null, toolCalls: [] };
  }

  console.log(`Model requested ${requestedCalls.length} tool call(s):`);
  messages.push(assistantMessage);
  const toolCalls = [];

  for (const toolCall of requestedCalls) {
    const fnName = toolCall.function.name;
    const fnArgs = JSON.parse(toolCall.function.arguments);
    console.log(`  → ${fnName}(${JSON.stringify(fnArgs)})`);

    const result = executeTool(fnName, fnArgs);
    console.log(`  Tool result: ${result}`);
    messages.push({
      role: "tool",
      tool_call_id: toolCall.id,
      content: result,
    });
    toolCalls.push({ name: fnName, args: fnArgs });
  }

  const finalResponse = await client.chat.completions.create({
    model: modelId,
    messages,
    tools,
  });
  requireAnswer(finalResponse.choices[0].message);
  return {
    assistantMessage,
    finalMessage: finalResponse.choices[0].message,
    toolCalls,
  };
}

async function main() {
  // Step 1: Start Foundry Local and get the model
  console.log("Starting Foundry Local service...");
  const manager = FoundryLocalManager.create({ appName: "ToolCallingDemo" });
  let model;
  let loaded = false;
  try {
    manager.startWebService();

    model = await manager.catalog.getModel(alias);
    if (!model.isCached) {
      console.log(`Downloading ${alias}...`);
      await model.download();
    }
    await model.load();
    loaded = true;

    // ChatClient rejects null message content, which tool calls can contain.
    // The OpenAI client accepts that standard message over the local service.
    const client = new OpenAI({
      baseURL: manager.urls[0] + "/v1",
      apiKey: "foundry-local",
    });

    // Step 3: Send a message that should trigger tool calls
    const messages = [
      {
        role: "system",
        content:
          "You are a helpful assistant. Use the provided tools to answer questions.",
      },
      { role: "user", content: "What is the weather like in London?" },
    ];

    console.log("\nUser: What is the weather like in London?\n");
    const result = await runToolCallConversation({
      client,
      modelId: model.id,
      messages,
      tools,
    });

    if (result.toolCalls.length > 0) {
      console.log("\nFinal response:");
      console.log(result.finalMessage.content);
    } else {
      console.log("Response:", result.assistantMessage.content);
    }
  } finally {
    try {
      try {
        if (manager.isWebServiceRunning) manager.stopWebService();
      } finally {
        if (loaded) await model.unload();
      }
    } finally {
      manager.dispose();
    }
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  await main();
}
