![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 5: Agent Framework ਨਾਲ AI ਏਜੰਟ ਬਣਾਉਣਾ

> **ਟੀਚਾ:** ਹਦਾਇਤਾਂ ਅਤੇ ਨਿਰਧਾਰਤ ਭੂਮਿਕਾ ਵਾਲਾ ਏਜੰਟ ਬਣਾਓ, ਜਿਸਨੂੰ ਸਥਾਨਕ Foundry Local ਮਾਡਲ ਚਲਾਉਂਦਾ ਹੋਵੇ।

## AI ਏਜੰਟ ਕੀ ਹੁੰਦਾ ਹੈ?

ਭਾਗ 3 ਵਿੱਚ ਤੁਸੀਂ ਇੱਕ ਮਾਡਲ ਨੂੰ ਪ੍ਰੌਂਪਟ ਭੇਜਿਆ ਸੀ। ਏਜੰਟ ਉਸ ਮਾਡਲ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਹਦਾਇਤਾਂ ਅਤੇ ਕੰਮ ਚਲਾਉਣ ਦਾ ਤਰੀਕਾ ਜੋੜਦਾ ਹੈ: ਉਦਾਹਰਨ ਲਈ, ਤੁਸੀਂ ਇਸਨੂੰ ਮਦਦਗਾਰ ਕੋਡ ਸਮੀਖਿਅਕ ਵਜੋਂ ਕੰਮ ਕਰਨ ਲਈ ਕਹਿ ਸਕਦੇ ਹੋ। ਕੁਝ ਏਜੰਟ ਟੂਲ ਵੀ ਵਰਤ ਸਕਦੇ ਹਨ ਜਾਂ ਗੱਲਬਾਤ ਦਾ ਇਤਿਹਾਸ ਸੰਭਾਲ ਸਕਦੇ ਹਨ, ਪਰ ਇਨ੍ਹਾਂ ਸਮਰੱਥਾਵਾਂ ਨੂੰ ਕੌਂਫਿਗਰ ਕਰਨਾ ਪੈਂਦਾ ਹੈ; ਸਿਰਫ਼ “ਏਜੰਟ” ਸ਼ਬਦ ਨਾਲ ਇਨ੍ਹਾਂ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਮਿਲਦੀ।

ਇਸ ਲੈਬ ਵਿੱਚ ਤੁਸੀਂ ਏਜੰਟ ਚਲਾਓਗੇ, ਉਸਦੀ ਭੂਮਿਕਾ ਬਦਲੋਗੇ ਅਤੇ ਵੇਖੋਗੇ ਕਿ ਵਾਰਤਾਲਾਪਾਂ ਵਿਚਕਾਰ ਸੰਦਰਭ ਕਿਵੇਂ ਅੱਗੇ ਲਿਜਾਇਆ ਜਾ ਸਕਦਾ ਹੈ। ਜਵਾਬ ਹਾਲੇ ਵੀ ਮਾਡਲ ਹੀ ਤਿਆਰ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਮਹੱਤਵਪੂਰਨ ਨਤੀਜਿਆਂ ਦੀ ਜਾਂਚ ਕਰੋ।

![ChatAgent ਪੈਟਰਨ](../../../translated_images/pa/part5-agent-pattern.36289d1421169525.webp)

## Microsoft Agent Framework

[Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) ਵੱਖ-ਵੱਖ ਮਾਡਲ ਪ੍ਰਦਾਤਾਵਾਂ ਲਈ ਏਜੰਟ ਐਬਸਟਰੈਕਸ਼ਨ ਮੁਹੱਈਆ ਕਰਦਾ ਹੈ। Python ਵਿੱਚ ਇਸਦਾ Foundry Local ਏਕੀਕਰਨ ਵਰਤਿਆ ਜਾਂਦਾ ਹੈ। C# ਇਹ ਸਥਾਨਕ ਸੇਵਾ ਵੱਲ ਨਿਰਦੇਸ਼ਿਤ ਇੱਕ ਆਮ OpenAI-ਅਨੁਕੂਲ ਚੈਟ ਕਲਾਇੰਟ ਨੂੰ ਲਪੇਟਦਾ ਹੈ; ਫਰੇਮਵਰਕ ਦੀ [Foundry Local ਏਕੀਕਰਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local) ਵਿੱਚ ਇਸ ਵੇਲੇ ਮੂਲ .NET ਪ੍ਰਦਾਤਾ ਦਰਜ ਨਹੀਂ ਹੈ। ਇਸਦੀ ਬਜਾਏ JavaScript ਉਦਾਹਰਨ ਇੱਕ ਛੋਟਾ **ਹੱਥੀਂ ਬਣਾਇਆ ਹੋਇਆ** `ChatAgent` OpenAI ਕਲਾਇੰਟ ਦੇ ਆਲੇ-ਦੁਆਲੇ ਬਣਾਉਂਦੀ ਹੈ; ਇਹ Agent Framework ਏਕੀਕਰਨ ਨਹੀਂ ਹੈ।

| ਧਾਰਨਾ | ਇਸ ਵਰਕਸ਼ਾਪ ਵਿੱਚ |
|---------|------------------|
| ਕਲਾਇੰਟ | ਏਜੰਟ ਨੂੰ ਸਥਾਨਕ ਮਾਡਲ ਨਾਲ ਜੋੜਦਾ ਹੈ। |
| ਹਦਾਇਤਾਂ | ਭੂਮਿਕਾ ਅਤੇ ਇੱਛਿਤ ਵਿਹਾਰ ਦਾ ਵਰਣਨ ਕਰਦੀਆਂ ਹਨ। |
| ਚਲਾਉਣਾ | ਕੰਮ ਭੇਜਦਾ ਹੈ ਅਤੇ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ। |
| ਸੈਸ਼ਨ ਜਾਂ ਇਤਿਹਾਸ | ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਮੁੜ ਵਰਤਣ 'ਤੇ ਪਿਛਲੀਆਂ ਵਾਰਤਾਲਾਪਾਂ ਨੂੰ ਨਾਲ ਲਿਆਉਂਦਾ ਹੈ। |

---

## ਅਭਿਆਸ

### ਅਭਿਆਸ 1 - ਏਜੰਟ ਪੈਟਰਨ ਨੂੰ ਸਮਝੋ

ਇੱਕ ਏਜੰਟ ਮਾਡਲ ਕਲਾਇੰਟ ਨੂੰ ਹਦਾਇਤਾਂ ਅਤੇ ਚਲਾਉਣ ਦੀ ਕਾਰਵਾਈ ਨਾਲ ਜੋੜਦਾ ਹੈ। ਹਦਾਇਤਾਂ ਯੂਜ਼ਰ ਦੇ ਸੁਨੇਹੇ ਤੋਂ ਵੱਖਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ: ਇਹ ਏਜੰਟ ਦੀ ਲਗਾਤਾਰ ਭੂਮਿਕਾ ਦੱਸਦੀਆਂ ਹਨ, ਜਦਕਿ ਯੂਜ਼ਰ ਦਾ ਸੁਨੇਹਾ ਇਸ ਚਲਾਉਣ ਲਈ ਕੰਮ ਦਿੰਦਾ ਹੈ।

ਕੋਡ ਸਮੀਖਿਅਕ ਬਾਰੇ ਸੋਚੋ। ਉਸ ਦੀਆਂ ਹਦਾਇਤਾਂ ਰਚਨਾਤਮਕ ਫੀਡਬੈਕ ਮੰਗ ਸਕਦੀਆਂ ਹਨ; ਯੂਜ਼ਰ ਦਾ ਸੁਨੇਹਾ ਸਮੀਖਿਆ ਲਈ ਕੋਡ ਦਿੰਦਾ ਹੈ। ਜੇ ਹਦਾਇਤਾਂ ਇਸਦੀ ਬਜਾਏ ਇੱਕ ਛੋਟਾ ਸਾਰ ਮੰਗਣ, ਤਾਂ ਜਵਾਬ ਕਿਵੇਂ ਬਦਲ ਸਕਦਾ ਹੈ?

### ਅਭਿਆਸ 2 - ਇੱਕਲ-ਏਜੰਟ ਉਦਾਹਰਨ ਚਲਾਓ

ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ। ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣ ਸਮੇਂ ਮਾਡਲ ਅਤੇ execution providers ਡਾਊਨਲੋਡ ਹੋ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਸਮਾਂ ਅਤੇ ਡਿਸਕ ਸਪੇਸ ਰੱਖੋ। ਨਮੂਨਿਆਂ ਵਿੱਚ ਵੱਖ-ਵੱਖ ਉਪਨਾਮ ਵਰਤੇ ਗਏ ਹਨ: Python ਵਰਤਦਾ ਹੈ `phi-4-mini`; JavaScript ਅਤੇ C# ਵਰਤਦੇ ਹਨ `phi-3.5-mini`। ਜੇ ਕੋਈ ਉਪਨਾਮ ਉਪਲਬਧ ਨਾ ਹੋਵੇ, ਤਾਂ `foundry model list`.

<details>
<summary><strong>🐍 Python</strong></summary>

Python 3.11–3.14 ਵਰਤੋ। ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਮੁੱਖ ਫੋਲਡਰ ਤੋਂ ਵਰਕਸ਼ਾਪ ਦਾ ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰੋ:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

macOS ਜਾਂ Linux ਉੱਤੇ:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python foundry-local-with-agf.py
```

ਪੜ੍ਹੋ [`foundry-local-with-agf.py`](../../../python/foundry-local-with-agf.py)। ਇਹ `Agent` ਤੋਂ `agent_framework` ਅਤੇ `FoundryLocalClient` ਤੋਂ `agent_framework.foundry`ਆਯਾਤ ਕਰਦਾ ਹੈ, `FoundryLocalClient(model=alias)`ਬਣਾਉਂਦਾ ਹੈ ਅਤੇ ਇਸਨੂੰ `Agent(client=client, ...)`ਨੂੰ ਦਿੰਦਾ ਹੈ। ਇਹ `result.text`ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ, ਫਿਰ ਸਟ੍ਰੀਮ ਕੀਤੇ ਜਵਾਬ ਲਈ `agent.run(..., stream=True)` ਵਰਤਦਾ ਹੈ। ਕਲਾਇੰਟ ਮਾਡਲ ਅਤੇ ਸਥਾਨਕ HTTP ਸੇਵਾ ਤਿਆਰ ਕਰਦਾ ਹੈ; ਨਮੂਨਾ ਬੰਦ ਹੋਣ ਵੇਲੇ ਆਪਣਾ ਕਲਾਇੰਟ ਅਤੇ ਮੈਨੇਜਰ ਬੰਦ ਕਰਦਾ ਹੈ। ਵੇਖੋ [ਅਧਿਕਾਰਤ Foundry Local ਏਕੀਕਰਨ](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

</details>

<details>
<summary><strong>📦 JavaScript</strong></summary>

```bash
cd javascript
npm install
node foundry-local-with-agent.mjs
```

Node.js 22 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਵਰਜਨ ਵਰਤੋ। ਪੜ੍ਹੋ [`foundry-local-with-agent.mjs`](../../../javascript/foundry-local-with-agent.mjs). `FoundryLocalManager.create()` ਮੈਨੇਜਰ ਵਾਪਸ ਕਰਦਾ ਹੈ, ਜੋ ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ। ਨਮੂਨਾ ਮਾਡਲ ਲੋਡ ਕਰਦਾ ਹੈ ਅਤੇ ਲੱਭੇ ਗਏ URL ਦੇ ਨਾਲ `/v1`ਵਰਤ ਕੇ OpenAI ਕਲਾਇੰਟ ਬਣਾਉਂਦਾ ਹੈ। ਇਸਦਾ ਆਪਣਾ `ChatAgent` ਹਦਾਇਤਾਂ, ਸੰਭਾਲਿਆ ਹੋਇਆ ਇਤਿਹਾਸ ਅਤੇ ਯੂਜ਼ਰ ਸੁਨੇਹਾ ਭੇਜਦਾ ਹੈ; ਇਹ ਹਰ ਵਾਰਤਾਲਾਪ ਨੂੰ ਇਨ-ਮੈਮੋਰੀ ਐਰੇ ਵਿੱਚ ਸੰਭਾਲਦਾ ਹੈ।

</details>

<details>
<summary><strong>💜 C#</strong></summary>

```bash
cd csharp
dotnet restore
dotnet run agent
```

ਪੜ੍ਹੋ [`SingleAgent.cs`](../../../csharp/SingleAgent.cs)। ਨਮੂਨਾ execution providers ਅਤੇ ਮਾਡਲ ਤਿਆਰ ਕਰਦਾ ਹੈ, ਸਥਾਨਕ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰਦਾ ਹੈ ਅਤੇ ਇੱਕ OpenAI `ChatClient` ਕਲਾਇੰਟ ਬਣਾਉਂਦਾ ਹੈ ਜੋ ਲੱਭੇ ਗਏ URL ਵੱਲ ਨਿਰਦੇਸ਼ਿਤ ਹੁੰਦਾ ਹੈ। `AsAIAgent()` ਉਸ ਕਲਾਇੰਟ ਨੂੰ Agent Framework `AIAgent`. `RunAsync()` ਵਜੋਂ ਲਪੇਟਦਾ ਹੈ ਅਤੇ ਜਵਾਬ ਦਿੰਦਾ ਹੈ; `RunStreamingAsync()` ਅੱਪਡੇਟ ਦਿੰਦਾ ਹੈ। ਪ੍ਰੋਜੈਕਟ .NET 10 ਲਈ ਹੈ ਅਤੇ `Microsoft.Agents.AI.OpenAI` 1.28.0 ਦਾ ਹਵਾਲਾ ਦਿੰਦਾ ਹੈ। ਨਵੇਂ ਰਿਲੀਜ਼ਾਂ ਲਈ ਵੇਖੋ [Agent Framework ਰਿਲੀਜ਼ ਨੋਟਸ](https://github.com/microsoft/agent-framework/releases) ਅਤੇ [ਅਧਿਕਾਰਤ OpenAI ਏਕੀਕਰਨ](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/openai).

</details>

**ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:** Python ਅਤੇ C# ਇੱਕ ਪੂਰਾ ਚੁਟਕਲਾ ਅਤੇ ਸਟ੍ਰੀਮ ਕੀਤਾ ਜਵਾਬ ਪ੍ਰਿੰਟ ਕਰਦੇ ਹਨ। JavaScript ਉਦਾਹਰਨ ਇੱਕ ਪੂਰਾ ਜਵਾਬ ਪ੍ਰਿੰਟ ਕਰਦੀ ਹੈ। ਸ਼ਬਦਾਵਲੀ ਮਾਡਲ ਅਤੇ ਹਰ ਵਾਰ ਚਲਾਉਣ ਅਨੁਸਾਰ ਵੱਖਰੀ ਹੋ ਸਕਦੀ ਹੈ।

> **ਸਮੱਸਿਆ-ਨਿਵਾਰਣ:** ਜੇ ਮਾਡਲ ਨਾ ਮਿਲੇ ਜਾਂ ਲੋਡ ਨਾ ਹੋਵੇ, ਤਾਂ ਭਾਗ 1–2 ਵਿੱਚ ਉਪਲਬਧ ਉਪਨਾਮਾਂ ਅਤੇ ਹਾਰਡਵੇਅਰ ਦੀ ਜਾਂਚ ਕਰੋ। ਪੁਰਾਣੇ SDKs ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਨੂੰ ਰਲਾਉਣ ਦੀ ਬਜਾਏ, ਚੁਣੇ ਹੋਏ ਪ੍ਰੋਜੈਕਟ ਦੇ ਮੈਨੀਫੈਸਟ ਵਿੱਚ ਨਿਰਭਰਤਾ ਵਰਜਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।

### ਅਭਿਆਸ 3 - ਵਿਅਕਤੀਤਵ ਬਦਲੋ

ਹਦਾਇਤਾਂ ਏਜੰਟ ਦੇ ਜਵਾਬ ਨੂੰ ਢਾਲਣ ਵਿੱਚ ਮਦਦ ਕਰਦੀਆਂ ਹਨ। ਆਪਣੀ ਚੁਣੀ ਹੋਈ ਉਦਾਹਰਨ ਵਿੱਚ `instructions` ਟੈਕਸਟ ਬਦਲ ਕੇ ਹੇਠਾਂ ਦਿੱਤੀਆਂ ਭੂਮਿਕਾਵਾਂ ਵਿੱਚੋਂ ਕੋਈ ਇੱਕ ਅਜ਼ਮਾਓ:

| ਵਿਅਕਤੀਤਵ | ਹਦਾਇਤਾਂ ਦੀ ਉਦਾਹਰਨ |
|---------|----------------------|
| ਕੋਡ ਸਮੀਖਿਅਕ | “ਪੜ੍ਹਨਯੋਗਤਾ ਅਤੇ ਸਹੀਪਣ ਬਾਰੇ ਰਚਨਾਤਮਕ ਫੀਡਬੈਕ ਦਿਓ।” |
| ਯਾਤਰਾ ਗਾਈਡ | “ਯਾਤਰੀ ਲਈ ਗਤੀਵਿਧੀਆਂ ਸੁਝਾਓ ਅਤੇ ਹਰ ਚੋਣ ਨੂੰ ਸੰਖੇਪ ਵਿੱਚ ਸਮਝਾਓ।” |
| ਸੁਕਰਾਤੀ ਅਧਿਆਪਕ | “ਤੁਰੰਤ ਜਵਾਬ ਦੇਣ ਦੀ ਬਜਾਏ ਸਵਾਲਾਂ ਰਾਹੀਂ ਸਿਖਿਆਰਥੀ ਦੀ ਅਗਵਾਈ ਕਰੋ।” |
| ਤਕਨੀਕੀ ਲੇਖਕ | “ਤਕਨੀਕੀ ਵਿਚਾਰਾਂ ਨੂੰ ਸਪਸ਼ਟ ਤਰੀਕੇ ਨਾਲ ਸਮਝਾਓ ਅਤੇ ਇੱਕ ਛੋਟੀ ਉਦਾਹਰਨ ਦਿਓ।” |

1. ਭੂਮਿਕਾ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਯੂਜ਼ਰ ਪ੍ਰੌਂਪਟ ਬਦਲੋ।
2. ਉਦਾਹਰਨ ਮੁੜ ਚਲਾਓ ਅਤੇ ਜਵਾਬ ਦੀ ਮੂਲ ਜਵਾਬ ਨਾਲ ਤੁਲਨਾ ਕਰੋ।
3. ਹਦਾਇਤਾਂ ਨੂੰ ਹੋਰ ਖ਼ਾਸ ਬਣਾਓ ਅਤੇ ਇੱਕ ਵਾਰ ਫਿਰ ਅਜ਼ਮਾਓ।

**ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:** ਜਵਾਬ ਵਿੱਚ ਨਵੀਂ ਭੂਮਿਕਾ ਦਿਖਣੀ ਚਾਹੀਦੀ ਹੈ, ਹਾਲਾਂਕਿ ਹਦਾਇਤ ਦੇਣ ਨਾਲ ਸਹੀ ਜਾਂ ਪਾਲਣਾ-ਅਨੁਕੂਲ ਨਤੀਜੇ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਮਿਲਦੀ।

### ਅਭਿਆਸ 4 - ਵਾਰਤਾਲਾਪਾਂ ਵਿਚਕਾਰ ਸੰਦਰਭ ਨਾਲ ਲਿਜਾਓ

ਏਜੰਟ ਦੀਆਂ ਹਦਾਇਤਾਂ ਦਾ ਇਹ ਮਤਲਬ ਆਪਣੇ ਆਪ ਨਹੀਂ ਹੁੰਦਾ ਕਿ ਵੱਖ-ਵੱਖ ਕਾਲਾਂ ਇੱਕੋ ਗੱਲਬਾਤ ਸਾਂਝੀ ਕਰਦੀਆਂ ਹਨ। ਇੱਕ **ਸੈਸ਼ਨ** ਗੱਲਬਾਤ ਦਾ ਸੰਦਰਭ ਰੱਖਦਾ ਹੈ; ਦੋਵੇਂ ਕਾਲਾਂ ਲਈ ਇਸਨੂੰ ਮੁੜ ਵਰਤੋ। ਵਰਕਸ਼ਾਪ ਦੇ Python ਅਤੇ C# ਇੱਕਲ-ਏਜੰਟ ਨਮੂਨੇ ਸਾਂਝਾ ਸੈਸ਼ਨ ਨਹੀਂ ਭੇਜਦੇ, ਇਸ ਲਈ ਉਨ੍ਹਾਂ ਦੀਆਂ ਦੋ ਕਾਲਾਂ ਨੂੰ ਯਾਦਦਾਸ਼ਤ ਦੇ ਪ੍ਰਦਰਸ਼ਨ ਵਜੋਂ ਪੇਸ਼ ਨਹੀਂ ਕਰਨਾ ਚਾਹੀਦਾ। ਇਸ ਅਭਿਆਸ ਲਈ ਕਾਲਾਂ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਏਜੰਟ ਦੀਆਂ ਹਦਾਇਤਾਂ ਨੂੰ “ਤੁਸੀਂ ਇੱਕ ਮਦਦਗਾਰ ਸਹਾਇਕ ਹੋ” ਵਿੱਚ ਬਦਲੋ।

Python ਨਮੂਨੇ ਵਿੱਚ, `agent`ਬਣਾਉਣ ਤੋਂ ਬਾਅਦ, `try` ਦੇ ਅੰਦਰ ਗੈਰ-ਸਟ੍ਰੀਮਿੰਗ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ ਪ੍ਰਦਰਸ਼ਨ ਵਾਲੇ ਬਲਾਕਾਂ ਦੀ ਥਾਂ ਇਹ ਕੋਡ ਰੱਖੋ:

```python
session = agent.create_session()
first = await agent.run("My name is Alex.", session=session)
print(first.text)
second = await agent.run("What is my name?", session=session)
print(second.text)
```

C# ਨਮੂਨੇ ਵਿੱਚ, `joker`ਬਣਾਉਣ ਤੋਂ ਬਾਅਦ, `var prompt` ਸਟ੍ਰੀਮਿੰਗ ਆਉਟਪੁੱਟ ਤੱਕ ਦਾ ਕੋਡ ਇਸ ਨਾਲ ਬਦਲੋ:

```csharp
AgentSession session = await joker.CreateSessionAsync();
var first = await joker.RunAsync("My name is Alex.", session);
Console.WriteLine(first);
var second = await joker.RunAsync("What is my name?", session);
Console.WriteLine(second);
```

ਇਹ ਮੌਜੂਦਾ ਨਮੂਨਾ ਵਿਧੀਆਂ ਦੇ ਅੰਦਰ ਕੀਤੇ ਜਾਣ ਵਾਲੇ ਵਾਧੇ ਹਨ, ਵੱਖਰੀਆਂ ਫਾਈਲਾਂ ਨਹੀਂ। JavaScript ਵਿੱਚ, ਇੱਕਲ-ਏਜੰਟ ਨਮੂਨਾ ਪਹਿਲਾਂ ਹੀ `this.history`ਨੂੰ ਸੰਭਾਲ ਕੇ ਰੱਖਦਾ ਹੈ। ਮੌਜੂਦਾ `agent.run()` ਕਾਲ ਅਤੇ ਪ੍ਰਿੰਟ ਸਟੇਟਮੈਂਟ ਨੂੰ ਸਾਫ਼-ਸਫ਼ਾਈ ਤੋਂ ਪਹਿਲਾਂ ਇਸ ਨਾਲ ਬਦਲੋ:

```javascript
const first = await agent.run("My name is Alex.");
console.log(first.text);
const second = await agent.run("What is my name?");
console.log(second.text);
```

ਦੋਵੇਂ ਕਾਲਾਂ ਇੱਕੋ ਏਜੰਟ ਇੰਸਟੈਂਸ ਵਰਤਦੀਆਂ ਹਨ। ਇਸਦਾ ਇਤਿਹਾਸ ਸਿਰਫ਼ ਮੈਮੋਰੀ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ ਅਤੇ ਪ੍ਰਕਿਰਿਆ ਖ਼ਤਮ ਹੋਣ 'ਤੇ ਮਿਟ ਜਾਂਦਾ ਹੈ।

**ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:** ਦੂਜਾ ਜਵਾਬ ਪਹਿਲੀ ਵਾਰਤਾਲਾਪ ਵਿੱਚੋਂ ਨਾਮ ਵਰਤ ਸਕਦਾ ਹੈ। ਜੇ ਅਜਿਹਾ ਨਾ ਹੋਵੇ, ਤਾਂ ਸੁਨੇਹਿਆਂ ਜਾਂ ਸੈਸ਼ਨ ਦੀ ਜਾਂਚ ਕਰਕੇ ਮੁੜ ਕੋਸ਼ਿਸ਼ ਕਰੋ; ਤਿਆਰ ਕੀਤੇ ਜਵਾਬ ਨਿਸ਼ਚਿਤ ਨਹੀਂ ਹੁੰਦੇ। ਵੇਖੋ [Agent Framework ਦੀਆਂ ਗੱਲਬਾਤਾਂ ਅਤੇ ਯਾਦਦਾਸ਼ਤ](https://learn.microsoft.com/en-us/agent-framework/concepts/agents/conversations/).

### ਅਭਿਆਸ 5 - ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ ਮੰਗੋ

ਏਜੰਟ ਨੂੰ ਇੱਕ JSON ਆਬਜੈਕਟ ਵਾਪਸ ਕਰਨ ਲਈ ਕਹੋ, ਜਿਸ ਵਿੱਚ ਇੱਕ ਛੋਟੇ ਵਾਕ ਲਈ `sentiment` ਅਤੇ `summary` ਫੀਲਡ ਹੋਣ। ਹੇਠਾਂ ਦਿੱਤਾ Python ਅਭਿਆਸ ਮੌਜੂਦਾ ਇੱਕਲ-ਏਜੰਟ ਨਮੂਨੇ ਨੂੰ ਅੱਗੇ ਵਧਾਉਂਦਾ ਹੈ: ਇਸਦੇ ਇੰਪੋਰਟਾਂ ਕੋਲ `import json` ਜੋੜੋ, ਏਜੰਟ ਦੀਆਂ ਹਦਾਇਤਾਂ ਨੂੰ `Return only JSON with string fields sentiment and summary.`ਵਿੱਚ ਬਦਲੋ, ਅਤੇ `try` ਦੇ ਅੰਦਰ ਪ੍ਰਦਰਸ਼ਨ ਵਾਲੀਆਂ ਕਾਲਾਂ ਨੂੰ ਇਸ ਨਾਲ ਬਦਲੋ:

```python
result = await agent.run("I enjoyed the workshop.")
print(f"Raw response: {result.text}")
try:
    data = json.loads(result.text)
    if not isinstance(data, dict) or not all(
        isinstance(data.get(key), str) for key in ("sentiment", "summary")
    ):
        raise ValueError("Expected sentiment and summary strings")
    print(f"{data['sentiment']}: {data['summary']}")
except (json.JSONDecodeError, TypeError, ValueError) as error:
    print(f"Could not use the response: {error}")
```

JavaScript ਜਾਂ C#ਵਿੱਚ, ਹਦਾਇਤਾਂ ਵਿੱਚ ਵੀ ਇਹੀ ਤਬਦੀਲੀ ਕਰੋ ਅਤੇ ਨਮੂਨੇ ਦੇ ਵਾਪਸ ਕੀਤੇ ਟੈਕਸਟ ਨੂੰ `JSON.parse` ਜਾਂ `System.Text.Json.JsonDocument.Parse`ਨਾਲ ਵਰਤੋ। ਪਾਰਸ ਕਰਨ ਦੀਆਂ ਗ਼ਲਤੀਆਂ ਸੰਭਾਲੋ ਅਤੇ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਜਾਂਚੋ ਕਿ ਦੋਵੇਂ ਫੀਲਡ ਮੌਜੂਦ ਹਨ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਸਟ੍ਰਿੰਗਾਂ ਹਨ। ਉਦਾਹਰਨ ਕਈ ਵਾਰ ਚਲਾਓ ਅਤੇ ਜੇ ਵੈਲੀਡੇਸ਼ਨ ਅਸਫਲ ਹੋਵੇ ਤਾਂ ਕੱਚੇ ਜਵਾਬਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।

**ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:** ਤੁਹਾਨੂੰ ਇੱਕ ਲਾਭਦਾਇਕ JSON ਆਬਜੈਕਟ ਮਿਲ ਸਕਦਾ ਹੈ, ਪਰ ਸਿਰਫ਼ ਹਦਾਇਤਾਂ ਨਾਲ ਸਕੀਮਾ ਲਾਗੂ ਨਹੀਂ ਹੁੰਦੀ ਅਤੇ ਨਾ ਹੀ ਵੈਧ ਜਵਾਬ ਦੀ ਗਾਰੰਟੀ ਮਿਲਦੀ ਹੈ। ਮਾਡਲ ਦੇ ਆਪਣੇ ਦੱਸੇ ਭਰੋਸੇ ਨੂੰ ਕਦੇ ਵੀ ਕੈਲੀਬਰੇਟ ਕੀਤੀ ਸੰਭਾਵਨਾ ਨਾ ਮੰਨੋ। ਸਮਰਥਿਤ ਸੰਰਚਿਤ-ਆਉਟਪੁੱਟ ਵਿਕਲਪਾਂ ਲਈ ਵੇਖੋ [Agent Framework ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ ਗਾਈਡ](https://learn.microsoft.com/en-us/agent-framework/agents/structured-outputs).

---

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

| ਧਾਰਨਾ | ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ |
|---------|-----------------|
| ਭੂਮਿਕਾ | ਹਦਾਇਤਾਂ ਵਿਹਾਰ ਨੂੰ ਦਿਸ਼ਾ ਦਿੰਦੀਆਂ ਹਨ, ਪਰ ਇਸਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦੀਆਂ। |
| ਫਰੇਮਵਰਕ ਅਤੇ ਕਸਟਮ ਕੋਡ | Python ਅਤੇ C# Agent Framework ਵਰਤਦੇ ਹਨ; JavaScript ਆਪਣਾ ਰੈਪਰ ਲਾਗੂ ਕਰਦਾ ਹੈ। |
| ਗੱਲਬਾਤ | ਸੰਦਰਭ ਨਾਲ ਲਿਜਾਣ ਲਈ ਸੈਸ਼ਨ ਮੁੜ ਵਰਤੋ ਜਾਂ ਇਤਿਹਾਸ ਨੂੰ ਸਪਸ਼ਟ ਤੌਰ 'ਤੇ ਸੰਭਾਲੋ। |
| ਸੰਰਚਿਤ ਆਉਟਪੁੱਟ | ਮਾਡਲ ਦੇ ਆਉਟਪੁੱਟ ਨੂੰ ਪਾਰਸ ਕਰੋ ਅਤੇ ਵੈਲੀਡੇਟ ਕਰੋ, ਭਾਵੇਂ JSON ਮੰਗਿਆ ਗਿਆ ਹੋਵੇ। |
| ਸਥਾਨਕ ਐਗਜ਼ਿਕਿਊਸ਼ਨ | Foundry Local ਮਾਡਲ ਨੂੰ ਡਿਵਾਈਸ ਉੱਤੇ ਚਲਾਉਂਦਾ ਹੈ; ਸ਼ੁਰੂਆਤੀ ਡਾਊਨਲੋਡਾਂ ਲਈ ਇੰਟਰਨੈੱਟ ਕਨੈਕਟੀਵਿਟੀ ਲੋੜੀਂਦੀ ਹੈ। |

## ਅਗਲੇ ਕਦਮ

ਅੱਗੇ ਵਧੋ [ਭਾਗ 6: ਬਹੁ-ਏਜੰਟ ਵਰਕਫਲੋ](part6-multi-agent-workflows.md) ਵਿਸ਼ੇਸ਼ੀਕ੍ਰਿਤ ਏਜੰਟਾਂ ਨੂੰ ਇੱਕ ਪਾਈਪਲਾਈਨ ਵਿੱਚ ਜੋੜਨ ਲਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->