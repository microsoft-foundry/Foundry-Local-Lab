import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

// By using an alias, the most suitable model variant will be
// downloaded for your end-user's device hardware.
const alias = "phi-3.5-mini";

// Step 1: Create a FoundryLocalManager
console.log("Starting Foundry Local...");
const manager = FoundryLocalManager.create({ appName: "FoundryLocalWorkshop" });
let model;
let session;
let stream;
let loaded = false;

try {
  // Step 2: Get the model from the catalog
  model = await manager.catalog.getModel(alias);

  // Step 3: Download model if needed, or skip
  if (model.isCached) {
    console.log(`Model already downloaded: ${alias}`);
  } else {
    console.log(
      `Downloading model: ${alias} (this may take several minutes)...`
    );
    await model.download();
    console.log(`Download complete: ${alias}`);
  }

  // Step 4: Load the model into memory
  console.log(`Loading model: ${alias}...`);
  await model.load();
  loaded = true;
  console.log(`Model loaded: ${model.id}`);

  // Generate a streaming chat completion
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  stream = session.processStreamingRequest(request);

  // Print the streaming response
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") {
      process.stdout.write(item.text);
    }
  }
  await stream.response;
  console.log(); // newline at end
} finally {
  try {
    session?.dispose();
  } finally {
    try {
      if (loaded) await model.unload();
    } finally {
      manager.dispose();
    }
  }
}
