"""
Shared Foundry Local configuration for all agents.

Initializes the SDK once and provides an OpenAI-compatible client.
"""

import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"

print("Initializing Foundry Local...")
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = None
client = None
service_started = False


def close():
    """Release the shared client, service, model, and manager."""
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


try:
    model = manager.catalog.get_model(MODEL_ALIAS)
    if model is None:
        raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
    if not model.is_cached:
        print(f"Downloading model: {MODEL_ALIAS} (this may take several minutes)...")
        model.download()
    else:
        print(f"Model already downloaded: {MODEL_ALIAS}")
    print(f"Loading model: {MODEL_ALIAS}...")
    model.load()
    manager.start_web_service()
    service_started = True
    model_id = model.id
    client = openai.OpenAI(
        base_url=f"{manager.urls[0]}/v1",
        api_key="not-required",
    )
    print(f"Model ready: {model_id}")
except BaseException:
    close()
    raise
