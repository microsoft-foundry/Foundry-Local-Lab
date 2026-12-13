
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

# By using an alias, the most suitable model variant will be
# downloaded for your end-user's device hardware.
alias = "phi-3.5-mini"

# Initialize the in-process SDK and prepare the selected model.
print("Initializing Foundry Local...")
FoundryLocalManager.initialize(Configuration(app_name="foundry-local-lab"))
manager = FoundryLocalManager.instance
model = None
client = None
service_started = False
try:
    model = manager.catalog.get_model(alias)
    if model is None:
        raise RuntimeError(f"Model not found in catalog: {alias}")
    if not model.is_cached:
        print(f"Downloading model: {alias} (this may take several minutes)...")
        model.download()
    else:
        print(f"Model already downloaded: {alias}")
    print(f"Loading model: {alias}...")
    model.load()
    manager.start_web_service()
    service_started = True
    base_url = f"{manager.urls[0]}/v1"
    client = openai.OpenAI(base_url=base_url, api_key="not-required")
    model_id = model.id
    # Generate a streaming chat completion
    with client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": "What is the golden ratio?"}],
        stream=True,
    ) as stream:
        # Print the streaming response
        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content is not None:
                print(chunk.choices[0].delta.content, end="", flush=True)
    print()

finally:
    try:
        if client is not None:
            client.close()
    finally:
        try:
            if service_started:
                manager.stop_web_service()
        finally:
            try:
                if model is not None and model.is_loaded:
                    model.unload()
            finally:
                manager.close()
