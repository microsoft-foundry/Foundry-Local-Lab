![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 11: ਸਥਾਨਕ ਮਾਡਲਾਂ ਨਾਲ ਟੂਲ ਕਾਲਿੰਗ

> **ਉਦੇਸ਼:** ਆਪਣੇ ਸਥਾਨਕ ਮਾਡਲ ਨੂੰ ਬਾਹਰੀ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਕਾਲ ਕਰਨ ਦੇ ਯੋਗ ਬਣਾਓ (ਟੂਲ) ਤਾਂ ਜੋ ਇਹ ਅਸਲ-ਸਮੇਂ ਦਾ ਡਾਟਾ ਪ੍ਰਾਪਤ ਕਰ ਸਕੇ, ਗਣਨਾਵਾਂ ਕਰ ਸਕੇ ਜਾਂ APIs ਨਾਲ ਇੰਟਰੈਕਟ ਕਰ ਸਕੇ — ਇਹ ਸਭ ਤੁਹਾਡੀ ਡਿਵਾਈਸ ਉੱਤੇ ਨਿੱਜੀ ਤੌਰ 'ਤੇ ਚੱਲਦਾ ਹੈ।

## ਟੂਲ ਕਾਲਿੰਗ ਕੀ ਹੈ?

ਟੂਲ ਕਾਲਿੰਗ (ਜਿਸਨੂੰ ਇਹ ਵੀ ਕਿਹਾ ਜਾਂਦਾ ਹੈ **ਫੰਕਸ਼ਨ ਕਾਲਿੰਗ**) ਭਾਸ਼ਾ ਮਾਡਲ ਨੂੰ ਤੁਹਾਡੇ ਵੱਲੋਂ ਪਰਿਭਾਸ਼ਿਤ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਚਲਾਉਣ ਦੀ ਬੇਨਤੀ ਕਰਨ ਦਿੰਦੀ ਹੈ। ਜਵਾਬ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਦੀ ਬਜਾਏ, ਮਾਡਲ ਪਛਾਣਦਾ ਹੈ ਕਿ ਕੋਈ ਟੂਲ ਕਦੋਂ ਮਦਦਗਾਰ ਹੋਵੇਗਾ ਅਤੇ ਤੁਹਾਡੇ ਕੋਡ ਵੱਲੋਂ ਚਲਾਉਣ ਲਈ ਇੱਕ ਸੰਰਚਿਤ ਬੇਨਤੀ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਫੰਕਸ਼ਨ ਚਲਾਉਂਦੀ ਹੈ, ਨਤੀਜਾ ਵਾਪਸ ਭੇਜਦੀ ਹੈ, ਅਤੇ ਮਾਡਲ ਉਸ ਜਾਣਕਾਰੀ ਨੂੰ ਆਪਣੇ ਅੰਤਿਮ ਜਵਾਬ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰਦਾ ਹੈ।

![ਟੂਲ ਕਾਲਿੰਗ ਦਾ ਪ੍ਰਵਾਹ](../../../images/tool-calling-flow.svg)

ਅਜਿਹੇ ਏਜੰਟ ਬਣਾਉਣ ਲਈ ਇਹ ਤਰੀਕਾ ਲਾਜ਼ਮੀ ਹੈ ਜੋ ਇਹ ਕਰ ਸਕਣ:

- **ਤਾਜ਼ਾ ਡਾਟਾ ਲੱਭਣਾ** (ਮੌਸਮ, ਸ਼ੇਅਰ ਕੀਮਤਾਂ, ਡਾਟਾਬੇਸ ਪੁੱਛਗਿੱਛਾਂ)
- **ਸਟੀਕ ਗਣਨਾਵਾਂ ਕਰਨਾ** (ਗਣਿਤ, ਇਕਾਈਆਂ ਦਾ ਰੂਪਾਂਤਰਨ)
- **ਕਾਰਵਾਈਆਂ ਕਰਨਾ** (ਈਮੇਲ ਭੇਜਣਾ, ਟਿਕਟਾਂ ਬਣਾਉਣਾ, ਰਿਕਾਰਡ ਅੱਪਡੇਟ ਕਰਨਾ)
- **ਨਿੱਜੀ ਸਿਸਟਮਾਂ ਤੱਕ ਪਹੁੰਚਣਾ** (ਅੰਦਰੂਨੀ APIs, ਫਾਈਲ ਸਿਸਟਮ)

---

## ਟੂਲ ਕਾਲਿੰਗ ਕਿਵੇਂ ਕੰਮ ਕਰਦੀ ਹੈ

ਟੂਲ ਕਾਲਿੰਗ ਦੇ ਪ੍ਰਵਾਹ ਦੇ ਚਾਰ ਪੜਾਅ ਹਨ:

| ਪੜਾਅ | ਕੀ ਹੁੰਦਾ ਹੈ |
|-------|-------------|
| **1. ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ** | ਤੁਸੀਂ JSON Schema ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਉਪਲਬਧ ਫੰਕਸ਼ਨਾਂ ਦਾ ਵੇਰਵਾ ਦਿੰਦੇ ਹੋ — ਨਾਮ, ਵੇਰਵਾ ਅਤੇ ਪੈਰਾਮੀਟਰ |
| **2. ਮਾਡਲ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ** | ਮਾਡਲ ਨੂੰ ਤੁਹਾਡਾ ਸੁਨੇਹਾ ਅਤੇ ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਮਿਲਦੀਆਂ ਹਨ। ਜੇ ਕੋਈ ਟੂਲ ਮਦਦਗਾਰ ਹੋਵੇ, ਤਾਂ ਇਹ ਇੱਕ `tool_calls` ਲਿਖਤੀ ਜਵਾਬ ਦੀ ਬਜਾਏ ਜਵਾਬ |
| **3. ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਓ** | ਤੁਹਾਡਾ ਕੋਡ ਟੂਲ ਕਾਲ ਨੂੰ ਪਾਰਸ ਕਰਦਾ ਹੈ, ਫੰਕਸ਼ਨ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਨਤੀਜਾ ਇਕੱਠਾ ਕਰਦਾ ਹੈ |
| **4. ਅੰਤਿਮ ਜਵਾਬ** | ਤੁਸੀਂ ਟੂਲ ਦਾ ਨਤੀਜਾ ਮਾਡਲ ਨੂੰ ਵਾਪਸ ਭੇਜਦੇ ਹੋ, ਜੋ ਆਪਣਾ ਅੰਤਿਮ ਜਵਾਬ ਤਿਆਰ ਕਰਦਾ ਹੈ |

> **ਮੁੱਖ ਗੱਲ:** ਮਾਡਲ ਕਦੇ ਵੀ ਕੋਡ ਨਹੀਂ ਚਲਾਉਂਦਾ। ਇਹ ਸਿਰਫ਼ *ਬੇਨਤੀ* ਕਰਦਾ ਹੈ ਕਿ ਕੋਈ ਟੂਲ ਕਾਲ ਕੀਤਾ ਜਾਵੇ। ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਫ਼ੈਸਲਾ ਕਰਦੀ ਹੈ ਕਿ ਇਸ ਬੇਨਤੀ ਨੂੰ ਮੰਨਣਾ ਹੈ ਜਾਂ ਨਹੀਂ — ਇਸ ਨਾਲ ਪੂਰਾ ਨਿਯੰਤਰਣ ਤੁਹਾਡੇ ਕੋਲ ਰਹਿੰਦਾ ਹੈ।

---

## ਕਿਹੜੇ ਮਾਡਲ ਟੂਲ ਕਾਲਿੰਗ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ?

ਹਰ ਮਾਡਲ ਟੂਲ ਕਾਲਿੰਗ ਦਾ ਸਮਰਥਨ ਨਹੀਂ ਕਰਦਾ। ਕੈਟਾਲਾਗ ਵਿੱਚ ਅਜਿਹੇ ਮਾਡਲ ਸ਼ਾਮਲ ਹਨ ਜਿਵੇਂ `qwen2.5-0.5b`, `qwen3-0.6b` ਅਤੇ `phi-4-mini` ਜੋ ਇਸ ਸਮਰੱਥਾ ਦਾ ਇਸ਼ਤਿਹਾਰ ਦਿੰਦੇ ਹਨ। ਉਪਲਬਧਤਾ, ਸਮਰੱਥਾਵਾਂ ਅਤੇ ਡਾਊਨਲੋਡ ਆਕਾਰ ਵੱਖ-ਵੱਖ ਰੂਪਾਂ ਅਨੁਸਾਰ ਬਦਲ ਸਕਦੇ ਹਨ ਅਤੇ ਕੈਟਾਲਾਗ ਅੱਪਡੇਟ ਹੋਣ ਨਾਲ ਬਦਲਦੇ ਰਹਿੰਦੇ ਹਨ।

ਉਸ ਮਾਡਲ ਦੀ ਜਾਂਚ ਕਰੋ ਜਿਸਨੂੰ ਤੁਸੀਂ ਵਰਤਣਾ ਚਾਹੁੰਦੇ ਹੋ:

```bash
foundry model info qwen2.5-0.5b -o json
```

ਇਹ ਲੱਭੋ `supportsToolCalling` ਅਤੇ ਉਦਾਹਰਨ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਚੁਣੇ ਹੋਏ ਰੂਪ ਦੀ ਜਾਂਚ ਕਰੋ। ਇਸ ਲੈਬ ਵਿੱਚ ਵਰਤਿਆ ਗਿਆ ਹੈ `qwen2.5-0.5b`; ਸਮਰਥਿਤ ਮਾਡਲ ਵੀ ਅਣਕਿਆਸੀ ਟੂਲ ਕਾਲ ਕਰ ਸਕਦਾ ਹੈ ਜਾਂ ਕੋਈ ਟੂਲ ਕਾਲ ਨਾ ਕਰਨ ਦੀ ਚੋਣ ਕਰ ਸਕਦਾ ਹੈ।

---

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਲੈਬ ਦੇ ਅੰਤ ਤੱਕ ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- ਟੂਲ ਕਾਲਿੰਗ ਦੇ ਤਰੀਕੇ ਅਤੇ AI ਏਜੰਟਾਂ ਲਈ ਇਸਦੀ ਮਹੱਤਤਾ ਸਮਝਾਉਣਾ
- OpenAI ਫੰਕਸ਼ਨ-ਕਾਲਿੰਗ ਫਾਰਮੈਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਟੂਲ ਸਕੀਮਾਵਾਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ
- ਬਹੁ-ਵਾਰੀ ਟੂਲ-ਕਾਲਿੰਗ ਗੱਲਬਾਤ ਦੇ ਪ੍ਰਵਾਹ ਨੂੰ ਸੰਭਾਲਣਾ
- ਟੂਲ ਕਾਲਾਂ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਣਾ ਅਤੇ ਨਤੀਜੇ ਮਾਡਲ ਨੂੰ ਵਾਪਸ ਦੇਣਾ
- ਟੂਲ-ਕਾਲਿੰਗ ਸਥਿਤੀਆਂ ਲਈ ਢੁਕਵਾਂ ਮਾਡਲ ਚੁਣਨਾ

---

## ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ

| ਲੋੜ | ਵੇਰਵੇ |
|-------------|---------|
| **Foundry Local CLI** | ਸਥਾਪਤ ਹੋਇਆ ਹੋਵੇ ਅਤੇ ਤੁਹਾਡੇ `PATH` ([ਭਾਗ 1](part1-getting-started.md)) |
| **Foundry Local SDK** | Python, JavaScript ਜਾਂ C# SDK ਸਥਾਪਤ ਹੋਵੇ ([ਭਾਗ 2](part2-foundry-local-sdk.md)) |
| **ਟੂਲ ਕਾਲਿੰਗ ਵਾਲਾ ਮਾਡਲ** | qwen2.5-0.5b (ਆਪਣੇ ਆਪ ਡਾਊਨਲੋਡ ਹੋ ਜਾਵੇਗਾ) |

---

## ਅਭਿਆਸ

### ਅਭਿਆਸ 1 — ਟੂਲ ਕਾਲਿੰਗ ਦਾ ਪ੍ਰਵਾਹ ਸਮਝੋ

ਕੋਡ ਲਿਖਣ ਤੋਂ ਪਹਿਲਾਂ, ਇਸ ਕ੍ਰਮ ਚਿੱਤਰ ਦਾ ਅਧਿਐਨ ਕਰੋ:

![ਟੂਲ ਕਾਲਿੰਗ ਦਾ ਕ੍ਰਮ ਚਿੱਤਰ](../../../images/tool-calling-sequence.svg)

**ਮੁੱਖ ਨਿਰੀਖਣ:**

1. ਤੁਸੀਂ ਟੂਲਾਂ ਨੂੰ ਪਹਿਲਾਂ ਹੀ JSON Schema ਵਸਤੂਆਂ ਵਜੋਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਦੇ ਹੋ
2. ਮਾਡਲ ਦੇ ਜਵਾਬ ਵਿੱਚ `tool_calls` ਨਿਯਮਤ ਸਮੱਗਰੀ ਦੀ ਬਜਾਏ
3. ਹਰ ਟੂਲ ਕਾਲ ਦੀ ਆਪਣੀ ਵਿਲੱਖਣ `id` ਹੁੰਦੀ ਹੈ, ਜਿਸਦਾ ਹਵਾਲਾ ਨਤੀਜੇ ਵਾਪਸ ਕਰਦੇ ਸਮੇਂ ਦੇਣਾ ਲਾਜ਼ਮੀ ਹੈ
4. ਮਾਡਲ ਪਿਛਲੇ ਸਾਰੇ ਸੁਨੇਹੇ ਵੇਖਦਾ ਹੈ *ਨਾਲ ਹੀ* ਅੰਤਿਮ ਜਵਾਬ ਤਿਆਰ ਕਰਦੇ ਸਮੇਂ ਟੂਲ ਦੇ ਨਤੀਜੇ ਵੀ
5. ਇੱਕ ਜਵਾਬ ਵਿੱਚ ਕਈ ਟੂਲ ਕਾਲਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ

> **ਚਰਚਾ:** ਮਾਡਲ ਫੰਕਸ਼ਨਾਂ ਨੂੰ ਸਿੱਧਾ ਚਲਾਉਣ ਦੀ ਬਜਾਏ ਟੂਲ ਕਾਲਾਂ ਕਿਉਂ ਵਾਪਸ ਕਰਦਾ ਹੈ? ਇਸ ਨਾਲ ਸੁਰੱਖਿਆ ਦੇ ਕਿਹੜੇ ਫ਼ਾਇਦੇ ਮਿਲਦੇ ਹਨ?

---

### ਅਭਿਆਸ 2 — ਟੂਲ ਸਕੀਮਾਵਾਂ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨਾ

ਟੂਲ ਮਿਆਰੀ OpenAI ਫੰਕਸ਼ਨ-ਕਾਲਿੰਗ ਫਾਰਮੈਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ। ਹਰ ਟੂਲ ਲਈ ਇਹ ਲੋੜੀਂਦੇ ਹਨ:

- **`type`**: ਹਮੇਸ਼ਾ `"function"`
- **`function.name`**: ਵਰਣਨਾਤਮਕ ਫੰਕਸ਼ਨ ਨਾਮ (ਉਦਾਹਰਨ ਲਈ `get_weather`)
- **`function.description`**: ਸਪਸ਼ਟ ਵੇਰਵਾ — ਮਾਡਲ ਇਸਦੀ ਵਰਤੋਂ ਇਹ ਫ਼ੈਸਲਾ ਕਰਨ ਲਈ ਕਰਦਾ ਹੈ ਕਿ ਟੂਲ ਕਦੋਂ ਕਾਲ ਕਰਨਾ ਹੈ
- **`function.parameters`**: ਉਮੀਦ ਕੀਤੀਆਂ ਆਰਗੂਮੈਂਟਾਂ ਦਾ ਵੇਰਵਾ ਦੇਣ ਵਾਲੀ JSON Schema ਵਸਤੂ

```json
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
          "description": "The city name, e.g. London"
        }
      },
      "required": ["city"]
    }
  }
}
```

> **ਟੂਲ ਦੇ ਵੇਰਵਿਆਂ ਲਈ ਸਭ ਤੋਂ ਵਧੀਆ ਤਰੀਕੇ:**
> - ਖ਼ਾਸ ਹੋਵੋ: "ਕਿਸੇ ਦਿੱਤੇ ਸ਼ਹਿਰ ਦਾ ਮੌਜੂਦਾ ਮੌਸਮ ਪਤਾ ਕਰੋ" ਕਹਿਣਾ "ਮੌਸਮ ਪਤਾ ਕਰੋ" ਨਾਲੋਂ ਬਿਹਤਰ ਹੈ
> - ਪੈਰਾਮੀਟਰਾਂ ਦਾ ਸਪਸ਼ਟ ਵੇਰਵਾ ਦਿਓ: ਸਹੀ ਮੁੱਲ ਭਰਨ ਲਈ ਮਾਡਲ ਇਹ ਵੇਰਵੇ ਪੜ੍ਹਦਾ ਹੈ
> - ਲਾਜ਼ਮੀ ਅਤੇ ਵਿਕਲਪਿਕ ਪੈਰਾਮੀਟਰਾਂ ਨੂੰ ਚਿੰਨ੍ਹਿਤ ਕਰੋ — ਇਸ ਨਾਲ ਮਾਡਲ ਨੂੰ ਇਹ ਫ਼ੈਸਲਾ ਕਰਨ ਵਿੱਚ ਮਦਦ ਮਿਲਦੀ ਹੈ ਕਿ ਕੀ ਪੁੱਛਣਾ ਹੈ

---

### ਅਭਿਆਸ 3 — ਟੂਲ-ਕਾਲਿੰਗ ਉਦਾਹਰਨਾਂ ਚਲਾਓ

ਹਰੇਕ ਭਾਸ਼ਾ ਦੇ ਨਮੂਨੇ ਵਿੱਚ ਦੋ ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਗਏ ਹਨ (`get_weather` ਅਤੇ `get_population`), ਅਜਿਹਾ ਸਵਾਲ ਭੇਜਦਾ ਹੈ ਜੋ ਟੂਲ ਦੀ ਵਰਤੋਂ ਸ਼ੁਰੂ ਕਰ ਸਕਦਾ ਹੈ, ਮੰਗੇ ਗਏ ਕਿਸੇ ਵੀ ਟੂਲ ਨੂੰ ਸਥਾਨਕ ਤੌਰ 'ਤੇ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਅੰਤਿਮ ਜਵਾਬ ਲਈ ਨਤੀਜਾ ਵਾਪਸ ਭੇਜਦਾ ਹੈ।

ਨਮੂਨੇ ਦੇ ਟੂਲ ਵਾਪਸ ਕਰਦੇ ਹਨ **ਨਕਲੀ ਡਾਟਾ**: ਮੌਸਮ ਪਹਿਲਾਂ ਤੋਂ ਕੋਡ ਵਿੱਚ ਨਿਰਧਾਰਤ ਹੈ ਅਤੇ ਆਬਾਦੀ ਦੇ ਮੁੱਲ ਇੱਕ ਛੋਟੀ ਖੋਜ-ਸਾਰਣੀ ਤੋਂ ਆਉਂਦੇ ਹਨ। ਇਹ ਮੌਸਮ ਸੇਵਾ ਨਾਲ ਸੰਪਰਕ ਨਹੀਂ ਕਰਦੇ ਅਤੇ ਨਾ ਹੀ ਤਾਜ਼ਾ ਜਾਣਕਾਰੀ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ। ਮਾਡਲ ਟੂਲ ਵਰਤਣ ਤੋਂ ਇਨਕਾਰ ਵੀ ਕਰ ਸਕਦਾ ਹੈ, ਖਾਲੀ ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ ਜਾਂ ਗ਼ਲਤ ਅੰਤਿਮ ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ, ਇਸ ਲਈ ਇਸਦੇ ਜਵਾਬ ਦੀ ਵਿਖਾਏ ਗਏ ਟੂਲ ਨਤੀਜੇ ਨਾਲ ਤੁਲਨਾ ਕਰੋ। ਆਮ ਲਿਖਤ ਵਜੋਂ ਛਪੀ ਫੰਕਸ਼ਨ ਬੇਨਤੀ ਸੰਰਚਿਤ ਟੂਲ ਕਾਲ ਨਹੀਂ ਹੁੰਦੀ ਅਤੇ ਨਮੂਨੇ ਇਸਨੂੰ ਚਲਾਉਂਦੇ ਨਹੀਂ ਹਨ।

<details>
<summary><strong>🐍 Python</strong></summary>

**ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ:**
```bash
cd python
python -m venv venv

# Windows (PowerShell):
venv\Scripts\Activate.ps1
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

**ਚਲਾਓ:**
```bash
python foundry-local-tool-calling.py
```

> **ਸਮੱਸਿਆ ਹੱਲ:** Windows ਉੱਤੇ, ਜੇ ਰੀਡਾਇਰੈਕਟ ਕੀਤਾ ਆਉਟਪੁੱਟ `UnicodeEncodeError`ਗਲਤੀ ਦਿੰਦਾ ਹੈ, ਤਾਂ ਨਮੂਨਾ ਸ਼ੁਰੂ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ `$env:PYTHONIOENCODING = "utf-8"` PowerShell ਵਿੱਚ ਚਲਾਓ।

**ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ:**
```
Initializing Foundry Local...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({'city': 'London'})
  Tool result: {"city": "London", "temperature": "18\u00b0C", "condition": "Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ਕੋਡ ਦੀ ਵਿਆਖਿਆ** (`python/foundry-local-tool-calling.py`):

```python
# Define tools as a list of function schemas
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a given city",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "The city name"}
                },
                "required": ["city"]
            }
        }
    }
]

# Send with tools — the model may return tool_calls instead of content
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice="auto",
)

# Check if the model wants to call a tool
if response.choices[0].message.tool_calls:
    # Execute the tool and send the result back
    ...
```

</details>

<details>
<summary><strong>🟨 JavaScript (Node.js)</strong></summary>

**ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ:**
```bash
cd javascript
npm install
```

**ਚਲਾਓ:**
```bash
node foundry-local-tool-calling.mjs
```

**ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ:**
```
Starting Foundry Local service...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18°C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ਕੋਡ ਦੀ ਵਿਆਖਿਆ** (`javascript/foundry-local-tool-calling.mjs`):

Foundry Local SDK ਮਾਡਲ ਲੋਡ ਕਰਦਾ ਹੈ ਅਤੇ ਸਥਾਨਕ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। ਨਮੂਨਾ `model.id` ਨੂੰ `modelId` ਵਜੋਂ ਇੱਕ ਸਹਾਇਕ ਫੰਕਸ਼ਨ ਨੂੰ ਦਿੰਦਾ ਹੈ, ਜੋ ਸੁਨੇਹੇ ਅਤੇ ਟੂਲ ਪਰਿਭਾਸ਼ਾਵਾਂ ਭੇਜਣ ਲਈ OpenAI SDK ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ:

```javascript
const response = await client.chat.completions.create({
  model: modelId,
  messages,
  tools,
});
const assistantMessage = response.choices[0].message;
```

ਨਮੂਨੇ ਦਾ ਬਾਕੀ ਹਿੱਸਾ ਜਾਂਚਦਾ ਹੈ `assistantMessage.tool_calls`, ਹਰ ਮੰਗੇ ਗਏ ਸਥਾਨਕ ਫੰਕਸ਼ਨ ਨੂੰ ਚਲਾਉਂਦਾ ਹੈ ਅਤੇ ਨਤੀਜੇ ਮਾਡਲ ਨੂੰ ਵਾਪਸ ਭੇਜਦਾ ਹੈ। ਆਉਟਪੁੱਟ ਮਾਡਲ ਅਤੇ ਚਲਾਉਣ ਦੇ ਢੰਗ ਅਨੁਸਾਰ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ; ਅੰਤਿਮ ਜਵਾਬ ਦੀ ਟੂਲ ਨਤੀਜੇ ਨਾਲ ਜਾਂਚ ਕਰੋ।

</details>

<details>
<summary><strong>🟦 C# (.NET)</strong></summary>

**ਲੋੜੀਂਦੀਆਂ ਚੀਜ਼ਾਂ:**
```bash
cd csharp
dotnet restore
```

**ਚਲਾਓ:**
```bash
dotnet run toolcall
```

**ਉਮੀਦ ਕੀਤਾ ਆਉਟਪੁੱਟ:**
```
Starting Foundry Local service...
Loading model: qwen2.5-0.5b...
User: What is the weather like in London?

Model requested 1 tool call(s):
  → get_weather({"city":"London"})
  Tool result: {"city":"London","temperature":"18\u00B0C","condition":"Partly cloudy"}

Final response:
The current weather in London is 18°C and partly cloudy.
```

**ਕੋਡ ਦੀ ਵਿਆਖਿਆ** (`csharp/ToolCalling.cs`):

C# ਦੀ ਵਰਤੋਂ ਕਰਦਾ ਹੈ `ChatTool.CreateFunctionTool` ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕਰਨ ਲਈ ਸਹਾਇਕ ਫੰਕਸ਼ਨ:

```csharp
ChatTool getWeatherTool = ChatTool.CreateFunctionTool(
    functionName: "get_weather",
    functionDescription: "Get the current weather for a given city",
    functionParameters: BinaryData.FromString("""
    {
        "type": "object",
        "properties": {
            "city": { "type": "string", "description": "The city name" }
        },
        "required": ["city"]
    }
    """));

var options = new ChatCompletionOptions();
options.Tools.Add(getWeatherTool);

// Check FinishReason to see if tools were called
if (completion.Value.FinishReason == ChatFinishReason.ToolCalls)
{
    // Execute tools and send results back
    ...
}
```

</details>

---

### ਅਭਿਆਸ 4 — ਟੂਲ-ਕਾਲਿੰਗ ਗੱਲਬਾਤ ਦਾ ਪ੍ਰਵਾਹ

ਸੁਨੇਹੇ ਦੀ ਬਣਤਰ ਨੂੰ ਸਮਝਣਾ ਬਹੁਤ ਮਹੱਤਵਪੂਰਨ ਹੈ। ਇੱਥੇ ਪੂਰਾ ਪ੍ਰਵਾਹ ਦਿੱਤਾ ਹੈ, ਜਿਸ ਵਿੱਚ ਹਰ ਪੜਾਅ 'ਤੇ `messages` ਐਰੇ ਦਿਖਾਈ ਗਈ ਹੈ:

**ਪੜਾਅ 1 — ਸ਼ੁਰੂਆਤੀ ਬੇਨਤੀ:**
```json
[
  {"role": "system", "content": "You are a helpful assistant. Use the provided tools."},
  {"role": "user", "content": "What is the weather like in London?"}
]
```

**ਪੜਾਅ 2 — ਮਾਡਲ ਜਵਾਬ ਦਿੰਦਾ ਹੈ tool_calls (ਸਮੱਗਰੀ ਦੀ ਬਜਾਏ):**
```json
{
  "role": "assistant",
  "tool_calls": [
    {
      "id": "call_abc123",
      "type": "function",
      "function": {
        "name": "get_weather",
        "arguments": "{\"city\": \"London\"}"
      }
    }
  ]
}
```

**ਪੜਾਅ 3 — ਤੁਸੀਂ ਸਹਾਇਕ ਦਾ ਸੁਨੇਹਾ ਅਤੇ ਟੂਲ ਦਾ ਨਤੀਜਾ ਜੋੜਦੇ ਹੋ:**
```json
[
  {"role": "system", "content": "..."},
  {"role": "user", "content": "What is the weather like in London?"},
  {"role": "assistant", "tool_calls": [...]},
  {
    "role": "tool",
    "tool_call_id": "call_abc123",
    "content": "{\"city\": \"London\", \"temperature\": \"18°C\", \"condition\": \"Partly cloudy\"}"
  }
]
```

**ਪੜਾਅ 4 — ਮਾਡਲ ਟੂਲ ਦੇ ਨਤੀਜੇ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਅੰਤਿਮ ਜਵਾਬ ਤਿਆਰ ਕਰਦਾ ਹੈ.**

> **ਮਹੱਤਵਪੂਰਨ:** ਟੂਲ ਸੁਨੇਹੇ ਵਿੱਚ `tool_call_id` ਦਾ ਮੁੱਲ ਟੂਲ ਕਾਲ ਵਿੱਚ ਦਿੱਤੇ `id` ਨਾਲ ਮਿਲਣਾ ਚਾਹੀਦਾ ਹੈ। ਇਸੇ ਤਰ੍ਹਾਂ ਮਾਡਲ ਨਤੀਜਿਆਂ ਨੂੰ ਬੇਨਤੀਆਂ ਨਾਲ ਜੋੜਦਾ ਹੈ।

---

### ਅਭਿਆਸ 5 — ਕਈ ਟੂਲ ਕਾਲਾਂ

ਮਾਡਲ ਇੱਕੋ ਜਵਾਬ ਵਿੱਚ ਕਈ ਟੂਲ ਕਾਲਾਂ ਦੀ ਬੇਨਤੀ ਕਰ ਸਕਦਾ ਹੈ। ਕਈ ਕਾਲਾਂ ਸ਼ੁਰੂ ਕਰਨ ਲਈ ਯੂਜ਼ਰ ਸੁਨੇਹਾ ਬਦਲ ਕੇ ਦੇਖੋ:

```python
# In Python — change the user message:
messages = [
    {"role": "system", "content": "You are a helpful assistant. Use the provided tools to answer questions."},
    {"role": "user", "content": "What is the weather and population of London?"},
]
```

```javascript
// In JavaScript — change the user message:
const messages = [
  { role: "system", content: "You are a helpful assistant. Use the provided tools to answer questions." },
  { role: "user", content: "What is the weather and population of London?" },
];
```

ਮਾਡਲ ਦੋ `tool_calls` ਵਾਪਸ ਕਰ ਸਕਦਾ ਹੈ — ਇੱਕ `get_weather` ਲਈ ਅਤੇ ਇੱਕ `get_population`ਲਈ। ਨਮੂਨਾ ਕਈ ਕਾਲਾਂ ਨੂੰ ਉਹਨਾਂ ਉੱਤੇ ਲੂਪ ਚਲਾ ਕੇ ਸੰਭਾਲਦਾ ਹੈ, ਪਰ ਮਾਡਲ ਘੱਟ ਕਾਲਾਂ ਚੁਣ ਸਕਦਾ ਹੈ ਜਾਂ ਸਿੱਧਾ ਜਵਾਬ ਦੇ ਸਕਦਾ ਹੈ।

> **ਕੋਸ਼ਿਸ਼ ਕਰੋ:** ਯੂਜ਼ਰ ਸੁਨੇਹਾ ਬਦਲੋ ਅਤੇ ਨਮੂਨਾ ਦੁਬਾਰਾ ਚਲਾਓ। ਕੀ ਮਾਡਲ ਦੋਵੇਂ ਟੂਲ ਕਾਲ ਕਰਦਾ ਹੈ?

---

### ਅਭਿਆਸ 6 — ਆਪਣਾ ਟੂਲ ਸ਼ਾਮਲ ਕਰੋ

ਕਿਸੇ ਇੱਕ ਨਮੂਨੇ ਵਿੱਚ ਨਵਾਂ ਟੂਲ ਜੋੜੋ। ਉਦਾਹਰਨ ਲਈ, ਇੱਕ `get_time` ਟੂਲ ਸ਼ਾਮਲ ਕਰੋ:

1. ਟੂਲ ਸਕੀਮਾ ਪਰਿਭਾਸ਼ਿਤ ਕਰੋ:
```json
{
  "type": "function",
  "function": {
    "name": "get_time",
    "description": "Get the current time in a given city's timezone",
    "parameters": {
      "type": "object",
      "properties": {
        "city": {
          "type": "string",
          "description": "The city name, e.g. Tokyo"
        }
      },
      "required": ["city"]
    }
  }
}
```

2. ਚਲਾਉਣ ਵਾਲਾ ਤਰਕ ਜੋੜੋ:
```python
# Python
def execute_tool(name, arguments):
    if name == "get_time":
        city = arguments.get("city", "Unknown")
        # In a real app, use a timezone library
        return json.dumps({"city": city, "time": "14:30 GMT"})
    # ... existing tools ...
```

3. ਟੂਲ ਨੂੰ `tools` ਐਰੇ ਵਿੱਚ ਸ਼ਾਮਲ ਕਰੋ ਅਤੇ ਇਸ ਨਾਲ ਜਾਂਚੋ: "ਟੋਕੀਓ ਵਿੱਚ ਹੁਣ ਕੀ ਸਮਾਂ ਹੈ?"

> **ਚੁਣੌਤੀ:** ਅਜਿਹਾ ਟੂਲ ਸ਼ਾਮਲ ਕਰੋ ਜੋ ਗਣਨਾ ਕਰੇ, ਜਿਵੇਂ ਕਿ `convert_temperature` ਜੋ ਸੈਲਸੀਅਸ ਅਤੇ ਫਾਰਨਹਾਈਟ ਵਿਚਕਾਰ ਰੂਪਾਂਤਰਨ ਕਰਦਾ ਹੈ। ਇਸ ਨਾਲ ਜਾਂਚੋ: "100°F ਨੂੰ ਸੈਲਸੀਅਸ ਵਿੱਚ ਬਦਲੋ।"

---

### ਅਭਿਆਸ 7 — ਸਥਾਨਕ ਟੂਲ-ਕਾਲਿੰਗ ਕਲਾਇੰਟਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ

Python ਅਤੇ JavaScript ਦੇ ਨਮੂਨੇ Foundry Local ਦੇ ਸਥਾਨਕ REST ਐਂਡਪੌਇੰਟ ਨਾਲ OpenAI SDK ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ। Foundry Local SDK ਇੱਕ ਮੂਲ ਸੈਸ਼ਨ API ਵੀ ਦਿੰਦਾ ਹੈ, ਜਿਸ ਲਈ HTTP ਕਲਾਇੰਟ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ।

ਨਮੂਨੇ ਦੀ ਬੇਨਤੀ ਅਤੇ ਟੂਲ-ਨਤੀਜੇ ਵਾਲੇ ਲੂਪ ਦੀ JavaScript ਉਦਾਹਰਨ ਨਾਲ ਤੁਲਨਾ ਕਰੋ: [Foundry Local ਨਾਲ ਟੂਲ ਕਾਲਿੰਗ ਵਰਤੋ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local)। ਦੋਹਾਂ ਤਰੀਕਿਆਂ ਵਿੱਚ, ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਮੰਗੇ ਗਏ ਫੰਕਸ਼ਨ ਨੂੰ ਸੰਭਾਲਦੀ ਹੈ ਅਤੇ ਉਸਦਾ ਨਤੀਜਾ ਮਾਡਲ ਨੂੰ ਵਾਪਸ ਕਰਦੀ ਹੈ।

---

### ਅਭਿਆਸ 8 — ਸਮਝਣਾ tool_choice

ਇਹ `tool_choice` ਪੈਰਾਮੀਟਰ ਦੱਸਦਾ ਹੈ ਕਿ ਮਾਡਲ ਨੂੰ ਟੂਲ ਕਿਵੇਂ ਵਰਤਣੇ ਚਾਹੀਦੇ ਹਨ:

| ਮੁੱਲ | ਵਿਹਾਰ |
|-------|-----------|
| `"auto"` | ਮਾਡਲ ਫ਼ੈਸਲਾ ਕਰਦਾ ਹੈ ਕਿ ਟੂਲ ਕਾਲ ਕਰਨਾ ਹੈ ਜਾਂ ਨਹੀਂ (ਮੂਲ ਰੂਪ) |
| `"none"` | ਮਾਡਲ ਕੋਈ ਟੂਲ ਕਾਲ ਨਹੀਂ ਕਰੇਗਾ, ਭਾਵੇਂ ਟੂਲ ਦਿੱਤੇ ਹੋਣ |
| `"required"` | ਘੱਟੋ-ਘੱਟ ਇੱਕ ਟੂਲ ਕਾਲ ਦੀ ਬੇਨਤੀ ਕਰੋ (ਪੂਰੀ ਕੋਸ਼ਿਸ਼) |
| `{"type": "function", "function": {"name": "get_weather"}}` | ਨਾਮ ਦਿੱਤੇ ਟੂਲ ਦੀ ਬੇਨਤੀ ਕਰੋ (ਪੂਰੀ ਕੋਸ਼ਿਸ਼) |

Python ਨਮੂਨੇ ਵਿੱਚ ਹਰ ਵਿਕਲਪ ਅਜ਼ਮਾਓ:

```python
# Request a call to get_weather
response = client.chat.completions.create(
    model=model_id,
    messages=messages,
    tools=tools,
    tool_choice={"type": "function", "function": {"name": "get_weather"}},
)
```

> **ਨੋਟ:** ਸਮਰਥਨ ਮਾਡਲ ਅਨੁਸਾਰ ਵੱਖਰਾ ਹੁੰਦਾ ਹੈ। `"required"` ਅਤੇ ਨਾਮ ਵਾਲੇ ਫੰਕਸ਼ਨ ਦੀਆਂ ਚੋਣਾਂ ਪੂਰੀ ਕੋਸ਼ਿਸ਼ ਵਾਲੀਆਂ ਹਨ, ਇਸ ਲਈ ਉਹਨਾਂ ਨੂੰ ਸੰਭਾਲਣ ਤੋਂ ਪਹਿਲਾਂ ਹਮੇਸ਼ਾ ਜਵਾਬ ਵਿੱਚ ਟੂਲ ਕਾਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।

---

## ਆਮ ਸਮੱਸਿਆਵਾਂ

| ਸਮੱਸਿਆ | ਹੱਲ |
|---------|----------|
| ਮਾਡਲ ਕਦੇ ਵੀ ਟੂਲ ਕਾਲ ਨਹੀਂ ਕਰਦਾ | ਮਾਡਲ ਦੀ ਟੂਲ-ਕਾਲਿੰਗ ਸਮਰੱਥਾ ਜਾਂਚੋ ਅਤੇ ਅਜਿਹਾ ਪ੍ਰੌਂਪਟ ਅਜ਼ਮਾਓ ਜਿਸ ਲਈ ਪਰਿਭਾਸ਼ਿਤ ਟੂਲਾਂ ਵਿੱਚੋਂ ਇੱਕ ਦੀ ਲੋੜ ਹੋਵੇ। |
| `tool_call_id` ਮੇਲ ਨਹੀਂ ਖਾਂਦਾ | ਹਮੇਸ਼ਾ ਵਰਤੋ `id` ਟੂਲ ਕਾਲ ਦੇ ਜਵਾਬ ਵਿੱਚੋਂ, ਨਾ ਕਿ ਪਹਿਲਾਂ ਤੋਂ ਕੋਡ ਕੀਤੇ ਮੁੱਲ ਨੂੰ |
| ਮਾਡਲ `arguments` | ਵਿੱਚ ਗ਼ਲਤ JSON ਵਾਪਸ ਕਰਦਾ ਹੈ। ਛੋਟੇ ਮਾਡਲ ਕਦੇ-ਕਦੇ ਅਵੈਧ JSON ਤਿਆਰ ਕਰਦੇ ਹਨ। `JSON.parse()` ਨੂੰ try/catch |
| ਮਾਡਲ ਅਜਿਹੇ ਟੂਲ ਨੂੰ ਕਾਲ ਕਰਦਾ ਹੈ ਜੋ ਮੌਜੂਦ ਨਹੀਂ | ਆਪਣੇ `execute_tool` ਫੰਕਸ਼ਨ ਵਿੱਚ ਮੂਲ ਹੈਂਡਲਰ ਸ਼ਾਮਲ ਕਰੋ |
| ਟੂਲ ਕਾਲਿੰਗ ਦਾ ਬੇਅੰਤ ਲੂਪ | ਵਾਰਾਂ ਦੀ ਵੱਧ ਤੋਂ ਵੱਧ ਗਿਣਤੀ ਨਿਰਧਾਰਤ ਕਰੋ (ਜਿਵੇਂ 5) ਤਾਂ ਜੋ ਬੇਕਾਬੂ ਲੂਪ ਰੋਕੇ ਜਾ ਸਕਣ |

---

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

1. **ਟੂਲ ਕਾਲਿੰਗ** ਮਾਡਲਾਂ ਨੂੰ ਜਵਾਬਾਂ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਉਣ ਦੀ ਬਜਾਏ ਫੰਕਸ਼ਨ ਚਲਾਉਣ ਦੀ ਬੇਨਤੀ ਕਰਨ ਦਿੰਦੀ ਹੈ
2. ਮਾਡਲ **ਕਦੇ ਵੀ ਕੋਡ ਨਹੀਂ ਚਲਾਉਂਦਾ**; ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਫ਼ੈਸਲਾ ਕਰਦੀ ਹੈ ਕਿ ਕੀ ਚਲਾਉਣਾ ਹੈ
3. ਟੂਲ ਪਰਿਭਾਸ਼ਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ **JSON Schema** ਵਸਤੂਆਂ ਵਜੋਂ, ਜੋ OpenAI ਫੰਕਸ਼ਨ-ਕਾਲਿੰਗ ਫਾਰਮੈਟ ਦੀ ਪਾਲਣਾ ਕਰਦੀਆਂ ਹਨ
4. ਗੱਲਬਾਤ ਵਿੱਚ **ਬਹੁ-ਵਾਰੀ ਢਾਂਚਾ**: ਯੂਜ਼ਰ, ਫਿਰ ਸਹਾਇਕ (tool_calls), ਫਿਰ ਟੂਲ (ਨਤੀਜੇ), ਫਿਰ ਸਹਾਇਕ ਦਾ (ਅੰਤਿਮ ਜਵਾਬ)
5. ਹਮੇਸ਼ਾ ਜਾਂਚੋ ਕਿ ਤੁਹਾਡੇ ਚੁਣੇ ਹੋਏ **ਮਾਡਲ ਅਤੇ ਰੂਪ ਟੂਲ ਕਾਲਿੰਗ ਦਾ ਸਮਰਥਨ ਕਰਦੇ ਹਨ**.
6. ਟੂਲ-ਕਾਲਿੰਗ ਬੇਨਤੀਆਂ ਭੇਜਣ ਲਈ OpenAI-ਅਨੁਕੂਲ ਸਥਾਨਕ ਐਂਡਪੌਇੰਟ ਜਾਂ SDK ਦਾ ਮੂਲ ਸੈਸ਼ਨ API ਵਰਤੋ

---

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [ਭਾਗ 12: Zava Creative Writer ਲਈ ਵੈੱਬ UI ਬਣਾਉਣਾ](part12-zava-ui.md) ਤਾਂ ਜੋ ਬਹੁ-ਏਜੰਟ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਅਸਲ-ਸਮੇਂ ਦੀ ਸਟ੍ਰੀਮਿੰਗ ਵਾਲਾ ਬ੍ਰਾਊਜ਼ਰ-ਆਧਾਰਿਤ ਫਰੰਟ ਐਂਡ ਜੋੜਿਆ ਜਾ ਸਕੇ।

---

[← ਭਾਗ 10: ਕਸਟਮ ਮਾਡਲ](part10-custom-models.md) | [ਭਾਗ 12: Zava Writer UI →](part12-zava-ui.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->