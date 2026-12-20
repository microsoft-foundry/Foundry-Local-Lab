![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 13: ਵਰਕਸ਼ਾਪ ਪੂਰੀ

> **ਵਧਾਈਆਂ!** ਤੁਸੀਂ ਪੂਰੀ Foundry Local ਵਰਕਸ਼ਾਪ ਪੂਰੀ ਕਰ ਲਈ ਹੈ।

ਤੁਸੀਂ CLI ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਲੈ ਕੇ ਚੈਟ ਐਪਲੀਕੇਸ਼ਨਾਂ ਅਤੇ RAG ਪਾਈਪਲਾਈਨਾਂ ਬਣਾਉਣ, ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ ਬਣਾਉਣ, ਸਪੀਚ-ਟੂ-ਟੈਕਸਟ ਟ੍ਰਾਂਸਕ੍ਰਿਪਸ਼ਨ, ਆਪਣੇ ਖੁਦ ਦੇ ਕਸਟਮ ਮਾਡਲ ਕੰਪਾਇਲ ਕਰਨ, ਟੂਲ ਕਾਲਿੰਗ ਨੂੰ ਸਮਰੱਥ ਕਰਨ ਅਤੇ ਆਪਣੀ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਲਈ ਲਾਈਵ ਵੈੱਬ UI ਜੋੜਨ ਤੱਕ ਦਾ ਸਫ਼ਰ ਤੈਅ ਕੀਤਾ ਹੈ। ਇਹ ਸਭ ਕੁਝ ਤੁਹਾਡੀ ਡਿਵਾਈਸ ਉੱਤੇ ਹੀ ਚੱਲ ਰਿਹਾ ਹੈ।

---

## ਤੁਸੀਂ ਕੀ ਬਣਾਇਆ

| ਭਾਗ | ਤੁਸੀਂ ਕੀ ਬਣਾਇਆ |
|------|---------------|
| 1 | Foundry Local ਇੰਸਟਾਲ ਕੀਤਾ ਅਤੇ CLI ਰਾਹੀਂ ਮਾਡਲਾਂ ਦੀ ਪੜਚੋਲ ਕੀਤੀ |
| 2 | ਸੇਵਾ, ਕੈਟਾਲਾਗ, ਕੈਸ਼ ਅਤੇ ਮਾਡਲ ਪ੍ਰਬੰਧਨ ਲਈ Foundry Local SDK API ਵਿੱਚ ਮੁਹਾਰਤ ਹਾਸਲ ਕੀਤੀ |
| 3 | Python, JavaScript ਅਤੇ C ਤੋਂ ਕਨੈਕਟ ਕੀਤਾ# OpenAI ਨਾਲ SDK ਵਰਤ ਕੇ |
| 4 | ਸਥਾਨਕ ਗਿਆਨ ਪ੍ਰਾਪਤੀ ਨਾਲ RAG ਪਾਈਪਲਾਈਨ ਬਣਾਈ |
| 5 | ਪਰਸੋਨਾ ਅਤੇ ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ ਵਾਲੇ AI ਏਜੰਟ ਬਣਾਏ |
| 6 | ਫੀਡਬੈਕ ਲੂਪਾਂ ਨਾਲ ਮਲਟੀ-ਏਜੰਟ ਪਾਈਪਲਾਈਨਾਂ ਦਾ ਸੰਚਾਲਨ ਕੀਤਾ |
| 7 | ਇੱਕ ਪ੍ਰੋਡਕਸ਼ਨ ਕੈਪਸਟੋਨ ਐਪਲੀਕੇਸ਼ਨ, Zava Creative Writer, ਦੀ ਪੜਚੋਲ ਕੀਤੀ |
| 8 | ਏਜੰਟਾਂ ਲਈ ਮੁਲਾਂਕਣ-ਆਧਾਰਿਤ ਵਿਕਾਸ ਵਰਕਫਲੋ ਬਣਾਏ |
| 9 | Whisper ਨਾਲ ਆਡੀਓ ਟ੍ਰਾਂਸਕ੍ਰਾਈਬ ਕੀਤਾ; ਡਿਵਾਈਸ ਉੱਤੇ ਸਪੀਚ-ਟੂ-ਟੈਕਸਟ |
| 10 | ONNX Runtime GenAI ਨਾਲ ਇੱਕ ਕਸਟਮ Hugging Face ਮਾਡਲ ਕੰਪਾਇਲ ਕੀਤਾ ਅਤੇ ਚਲਾਇਆ |
| 11 | ਟੂਲ ਕਾਲਿੰਗ ਰਾਹੀਂ ਸਥਾਨਕ ਮਾਡਲਾਂ ਨੂੰ ਬਾਹਰੀ ਫੰਕਸ਼ਨ ਕਾਲ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਇਆ |
| 12 | ਰੀਅਲ-ਟਾਈਮ ਸਟ੍ਰੀਮਿੰਗ ਵਾਲਾ Zava Creative Writer ਲਈ ਬ੍ਰਾਊਜ਼ਰ-ਆਧਾਰਿਤ UI ਬਣਾਇਆ |

---

## ਹੋਰ ਵਿਚਾਰ

- ਖੁਦਮੁਖਤਿਆਰ ਵਰਕਫਲੋ ਬਣਾਉਣ ਲਈ ਟੂਲ ਕਾਲਿੰਗ ਨੂੰ ਏਜੰਟਾਂ ਨਾਲ ਜੋੜੋ
- ਆਪਣੇ ਟੂਲਾਂ ਤੋਂ ਸਥਾਨਕ ਡੇਟਾਬੇਸ ਵਿੱਚ ਪੁੱਛਗਿੱਛ ਕਰੋ ਜਾਂ ਅੰਦਰੂਨੀ REST API ਕਾਲ ਕਰੋ
- ਵੱਖ-ਵੱਖ ਮਾਡਲ ਅਜ਼ਮਾਓ (`phi-4-mini`, `deepseek-r1-7b`) ਗੁਣਵੱਤਾ ਅਤੇ ਗਤੀ ਦੀ ਤੁਲਨਾ ਕਰਨ ਲਈ
- ਆਪਣੇ Zava Writer ਵੈੱਬ ਸਰਵਰ ਵਿੱਚ ਪ੍ਰਮਾਣੀਕਰਨ ਜਾਂ ਦਰ-ਸੀਮਾ ਸ਼ਾਮਲ ਕਰੋ
- ਆਪਣੀ ਦਿਲਚਸਪੀ ਵਾਲੇ ਖੇਤਰ ਲਈ ਆਪਣੀ ਮਲਟੀ-ਏਜੰਟ ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਓ
- Foundry Local ਦੀ ਥਾਂ Azure AI Foundry ਵਰਤ ਕੇ ਕਲਾਉਡ ਵਿੱਚ ਡਿਪਲੌਇ ਕਰੋ; ਕੋਡ ਉਹੀ, ਐਂਡਪੌਇੰਟ ਵੱਖਰਾ

---

## ਸਰੋਤ

| ਸਰੋਤ | ਲਿੰਕ |
|----------|------|
| Foundry Local ਵੈੱਬਸਾਈਟ | [foundrylocal.ai](https://foundrylocal.ai) |
| ਮਾਡਲ ਕੈਟਾਲਾਗ | [foundrylocal.ai/ਮਾਡਲ](https://www.foundrylocal.ai/models) |
| Foundry Local GitHub | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| ਸ਼ੁਰੂਆਤੀ ਗਾਈਡ | [Microsoft Learn: Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK ਹਵਾਲਾ | [Microsoft Learn: SDK ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk) |
| Microsoft Agent Framework | [Microsoft Learn: Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

ਵਾਪਸ ਜਾਓ [ਵਰਕਸ਼ਾਪ ਦੇ ਸੰਖੇਪ ਵੇਰਵੇ 'ਤੇ](../README.md) ਇਹ ਸਮੀਖਿਆ ਕਰਨ ਲਈ ਕਿ ਤੁਸੀਂ ਕੀ ਕੁਝ ਸਿੱਖਿਆ ਹੈ ਅਤੇ ਹੋਰ ਪੜ੍ਹਨ ਲਈ ਸਰੋਤਾਂ ਦੀ ਪੜਚੋਲ ਕਰਨ ਲਈ।

---

[← ਭਾਗ 12: Zava Creative Writer ਲਈ ਵੈੱਬ UI ਬਣਾਉਣਾ](part12-zava-ui.md) | [ਵਰਕਸ਼ਾਪ ਦੇ ਮੁੱਖ ਪੰਨੇ 'ਤੇ ਵਾਪਸ ਜਾਓ](../README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->