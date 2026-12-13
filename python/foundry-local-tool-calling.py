import json

import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

# Tool calling requires a model that supports it.
# Qwen 2.5 models and Phi-4-mini support tool calling in Foundry Local.
alias = "qwen2.5-0.5b"


def require_answer(message):
    text = message.content
    if not text or not text.strip():
        raise RuntimeError("The model returned no answer text. Try a different model or prompt.")
    return text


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
    # Step 2: Define tools the model can call
    tools = [
        {
            "type": "function",
            "function": {
                "name": "get_weather",
                "description": "Get the current weather for a given city",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {
                            "type": "string",
                            "description": "The city name, e.g. London",
                        }
                    },
                    "required": ["city"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "get_population",
                "description": "Get the population of a given city",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "city": {
                            "type": "string",
                            "description": "The city name, e.g. London",
                        }
                    },
                    "required": ["city"],
                },
            },
        },
    ]


    # Step 3: Simulate tool execution (in a real app these would call APIs)
    def execute_tool(name, arguments):
        if name == "get_weather":
            city = arguments.get("city", "Unknown")
            return json.dumps({"city": city, "temperature": "18°C", "condition": "Partly cloudy"})
        elif name == "get_population":
            city = arguments.get("city", "Unknown")
            populations = {"london": "8.8 million", "paris": "2.1 million", "tokyo": "14 million"}
            pop = populations.get(city.lower(), "Unknown")
            return json.dumps({"city": city, "population": pop})
        return json.dumps({"error": "Unknown tool"})


    # Step 4: Send a message that should trigger tool calls
    messages = [
        {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
        {"role": "user", "content": "What is the weather like in London?"},
    ]

    print("\nUser: What is the weather like in London?\n")

    response = client.chat.completions.create(
        model=model_id,
        messages=messages,
        tools=tools,
        tool_choice="auto",
    )

    assistant_message = response.choices[0].message

    # Step 5: Handle tool calls if the model requests them
    if assistant_message.tool_calls:
        print(f"Model requested {len(assistant_message.tool_calls)} tool call(s):")
        messages.append(assistant_message)

        for tool_call in assistant_message.tool_calls:
            fn_name = tool_call.function.name
            fn_args = json.loads(tool_call.function.arguments)
            print(f"  → {fn_name}({fn_args})")

            result = execute_tool(fn_name, fn_args)
            print(f"  Tool result: {result}")
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result,
            })

        # Step 6: Send the tool results back for the final answer
        print("\nFinal response:")
        final = client.chat.completions.create(
            model=model_id,
            messages=messages,
            tools=tools,
        )
        print(require_answer(final.choices[0].message))
    else:
        # Model answered directly without calling tools
        print("Response:", require_answer(assistant_message))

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
