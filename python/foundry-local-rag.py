"""
Foundry Local — Retrieval-Augmented Generation (RAG) Example

Demonstrates a simple RAG pipeline that runs entirely on-device:
1. A small knowledge base of text chunks is defined locally.
2. A user question is answered by first retrieving the most relevant
   chunks (simple keyword overlap scoring) and then sending them as
   context to a local model via Foundry Local.

No cloud services, embeddings API, or vector database required.
"""

import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

# ── 1. Local knowledge base ─────────────────────────────────────────────────
KNOWLEDGE_BASE = [
    {
        "title": "Foundry Local Overview",
        "content": (
            "Foundry Local brings the power of Azure AI Foundry to your local "
            "device without requiring an Azure subscription. It allows you to "
            "run Generative AI models directly on your local hardware with no "
            "sign-up required, keeping all data processing on-device for "
            "enhanced privacy and security."
        ),
    },
    {
        "title": "Supported Hardware",
        "content": (
            "Foundry Local automatically selects the best model variant for "
            "your hardware. If you have an Nvidia CUDA GPU it downloads the "
            "CUDA-optimized model. For a Qualcomm NPU it downloads the "
            "NPU-optimized model. Otherwise it uses the CPU-optimized model. "
            "Performance is optimized through ONNX Runtime and hardware "
            "acceleration."
        ),
    },
    {
        "title": "OpenAI-Compatible API",
        "content": (
            "Foundry Local exposes an OpenAI-compatible REST API so you can "
            "use the standard OpenAI Python, JavaScript or C# SDKs to "
            "interact with local models. The endpoint is dynamically assigned "
            "— always obtain it from the SDK's manager.urls[0] property plus /v1 "
            "rather than hard-coding a port number."
        ),
    },
    {
        "title": "Model Catalog",
        "content": (
            "You can browse all available models at foundrylocal.ai or by "
            "running 'foundry model list' in your terminal. Popular models "
            "include Phi-3.5-mini, Phi-4-mini, Qwen 2.5, Mistral, and "
            "DeepSeek-R1. Models are downloaded on first use and cached "
            "locally for future sessions."
        ),
    },
    {
        "title": "Installation",
        "content": (
            "On Windows install Foundry Local with: "
            "winget install Microsoft.FoundryLocal. "
            "On macOS install with: "
            "brew install microsoft/foundrylocal/foundrylocal. "
            "You can also download installers from the GitHub releases page."
        ),
    },
]


# ── 2. Simple keyword retrieval ─────────────────────────────────────────────
def retrieve(query: str, top_k: int = 2) -> list[dict]:
    """Return the top-k knowledge chunks most relevant to *query*
    using simple word-overlap scoring."""
    query_words = set(query.lower().split())
    scored = []
    for chunk in KNOWLEDGE_BASE:
        chunk_words = set(chunk["content"].lower().split())
        overlap = len(query_words & chunk_words)
        scored.append((overlap, chunk))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item[1] for item in scored[:top_k]]


# ── 3. Generation with retrieved context ────────────────────────────────────
def main():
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
        # User question
        question = "How do I install Foundry Local and what hardware does it support?"
        print(f"Question: {question}\n")

        # Retrieve relevant context
        context_chunks = retrieve(question)
        context_text = "\n\n".join(
            f"### {c['title']}\n{c['content']}" for c in context_chunks
        )
        print("--- Retrieved Context ---")
        print(context_text)
        print("-------------------------\n")

        # Build the prompt with retrieved context
        system_prompt = (
            "You are a helpful assistant. Answer the user's question using ONLY "
            "the information provided in the context below. If the context does "
            "not contain enough information, say so.\n\n"
            f"Context:\n{context_text}"
        )

        # Generate a response
        with client.chat.completions.create(
            model=model_id,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question},
            ],
            stream=True,
        ) as stream:
            print("Answer:")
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


if __name__ == "__main__":
    main()
