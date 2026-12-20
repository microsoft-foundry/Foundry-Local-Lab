![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 3: OpenAI ਨਾਲ Foundry Local SDK ਦੀ ਵਰਤੋਂ

> **ਟੀਚਾ:** ਇੱਕ ਸਥਾਨਕ ਮਾਡਲ ਨਾਲ ਕਨੈਕਟ ਕਰੋ ਅਤੇ ਸਟ੍ਰੀਮਿੰਗ ਜਵਾਬ ਵੇਖੋ।

## ਜਾਣ-ਪਛਾਣ

ਭਾਗ 2 ਵਿੱਚ ਤੁਸੀਂ ਜਾਣਿਆ ਕਿ Foundry Local SDK ਮਾਡਲ ਕਿਵੇਂ ਤਿਆਰ ਕਰਦਾ ਹੈ। ਇਸ ਲੈਬ ਵਿੱਚ ਤੁਸੀਂ ਕਿਸੇ ਨੇਟਿਵ ਸੈਸ਼ਨ ਜਾਂ OpenAI-ਅਨੁਕੂਲ ਕਲਾਇੰਟ ਰਾਹੀਂ ਇਸਨੂੰ ਸਵਾਲ ਪੁੱਛੋਗੇ।

SDK ਇਸ ਦਾ ਪ੍ਰਬੰਧ ਕਰਦਾ ਹੈ **ਕੰਟਰੋਲ ਪਲੇਨ**: ਮਾਡਲ ਲੱਭਣ, ਡਾਊਨਲੋਡ ਕਰਨ ਅਤੇ ਲੋਡ ਕਰਨ ਦਾ। **ਡਾਟਾ ਪਲੇਨ**, ਲਈ OpenAI ਕਲਾਇੰਟ ਚੈਟ ਬੇਨਤੀ ਨੂੰ ਵਿਕਲਪਿਕ ਸਥਾਨਕ ਵੈੱਬ ਸੇਵਾ ਨੂੰ ਭੇਜ ਸਕਦਾ ਹੈ, ਜਦਕਿ ਨੇਟਿਵ ਸੈਸ਼ਨ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚੱਲਦਾ ਹੈ। Python, JavaScript ਜਾਂ C ਚੁਣੋ#.

![SDK ਆਰਕੀਟੈਕਚਰ](../../../translated_images/pa/part3-sdk-architecture.9925e51f20a277e5.webp)

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਲੈਬ ਦੇ ਅੰਤ ਤੱਕ ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- Foundry Local SDK ਨਾਲ ਮਾਡਲ ਤਿਆਰ ਕਰੋ।
- ਵਿਕਲਪਿਕ ਵੈੱਬ ਸੇਵਾ ਅਤੇ ਇਸਦੇ ਸਥਾਨਕ URL ਦਾ ਵਰਣਨ ਕਰੋ।
- ਨੇਟਿਵ ਸੈਸ਼ਨ ਜਾਂ OpenAI SDK ਕਲਾਇੰਟ ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਚੈਟ ਪੂਰਨਤਾ ਬੇਨਤੀ ਭੇਜੋ।
- ਸਮਝਾਓ ਕਿ ਸਟ੍ਰੀਮਿੰਗ, ਪੂਰਾ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨ ਤੋਂ ਕਿਵੇਂ ਵੱਖਰੀ ਹੈ।
- ਨੇਟਿਵ ਪ੍ਰਕਿਰਿਆ-ਅੰਦਰ ਚੈਟ ਦੀ ਤੁਲਨਾ OpenAI-ਅਨੁਕੂਲ HTTP ਨਾਲ ਕਰੋ।

---

## ਪੂਰਵ-ਲੋੜਾਂ

ਪੂਰਾ ਕਰੋ [ਭਾਗ 1](part1-getting-started.md) ਅਤੇ [ਭਾਗ 2](part2-foundry-local-sdk.md). ਆਪਣੇ ਚੁਣੇ ਹੋਏ ਟਰੈਕ ਲਈ Python 3.11–3.14, Node.js 22 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ, ਜਾਂ .NET 10 SDK ਇੰਸਟਾਲ ਕਰੋ। Python ਦੀ ਇਹ ਰੇਂਜ ਵਰਕਸ਼ਾਪ ਦੀਆਂ ਲੋੜਾਂ ਵਿੱਚ Agent Framework ਨਿਰਭਰਤਾ ਨੂੰ ਵੀ ਸ਼ਾਮਲ ਕਰਦੀ ਹੈ।

C# ਪ੍ਰੋਜੈਕਟ .NET 10 ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ। ਵੇਖੋ [.NET ਦਾ ਜੀਵਨ-ਚੱਕਰ](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

ਪਹਿਲੀ ਵਾਰ ਪੈਕੇਜ ਅਤੇ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਨ ਲਈ ਤੁਹਾਨੂੰ ਇੰਟਰਨੈੱਟ ਦੀ ਪਹੁੰਚ ਚਾਹੀਦੀ ਹੈ। ਮਾਡਲਾਂ ਦੀ ਉਪਲਬਧਤਾ ਅਤੇ ਹਾਰਡਵੇਅਰ ਸਹਾਇਤਾ ਵੱਖ-ਵੱਖ ਹੋ ਸਕਦੀ ਹੈ; ਆਪਣੇ ਡਿਵਾਈਸ ਲਈ ਉਪਲਬਧ ਉਪਨਾਮ ਵੇਖਣ ਲਈ `foundry model list` ਦੀ ਵਰਤੋਂ ਕਰੋ।

---

## ਲੈਬ ਅਭਿਆਸ

### ਅਭਿਆਸ 1: ਆਪਣਾ ਵਾਤਾਵਰਣ ਸੈੱਟ ਅੱਪ ਕਰੋ

ਆਪਣੇ ਚੁਣੇ ਹੋਏ ਨਮੂਨੇ ਨਾਲ ਆਉਣ ਵਾਲੀ ਨਿਰਭਰਤਾ ਮੈਨੀਫੈਸਟ ਦੀ ਵਰਤੋਂ ਕਰੋ। ਇਸ ਨਾਲ ਵੱਖ-ਵੱਖ SDK ਪੀੜ੍ਹੀਆਂ ਨੂੰ ਮਿਲਾਉਣ ਦੀ ਬਜਾਏ ਇੰਸਟਾਲ ਕੀਤਾ API ਅਤੇ ਨਮੂਨਾ ਇਕੱਠੇ ਰਹਿੰਦੇ ਹਨ।

<details>
<summary><b>🐍 Python</b></summary>

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਵਰਚੁਅਲ ਵਾਤਾਵਰਣ ਬਣਾਓ ਅਤੇ ਸਰਗਰਮ ਕਰੋ:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਜਾਂ Linux ਉੱਤੇ:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

ਮੌਜੂਦਾ Foundry ਪੈਕੇਜ ਹੈ `foundry-local-sdk`ਦੇ ਨਾਮ ਨਾਲ ਇੰਪੋਰਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ `foundry_local_sdk`; `openai` ਕਲਾਇੰਟ ਪ੍ਰਦਾਨ ਕਰਦਾ ਹੈ। ਪੁਰਾਣੇ `foundry_local` ਇੰਪੋਰਟ ਅਤੇ `FoundryLocalManager(alias)` ਬੂਟਸਟਰੈਪ ਲੈਗੇਸੀ API ਹਨ। ਵੇਖੋ [ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

ਪ੍ਰੋਜੈਕਟ ਇੰਸਟਾਲ ਕਰਦਾ ਹੈ `foundry-local-sdk` ਅਤੇ `openai`ਇਸਦਾ `package.json` SDK ਸੰਸਕਰਣ ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ: ਕਿਸੇ ਹੋਰ ਰਿਲੀਜ਼ ਦੀ ਉਦਾਹਰਨ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸਦੀ ਜਾਂਚ ਕਰੋ।

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

ਪ੍ਰੋਜੈਕਟ Foundry Local ਅਤੇ OpenAI NuGet ਪੈਕੇਜ ਵਰਤਦਾ ਹੈ। ਨਵੇਂ ਪ੍ਰੋਜੈਕਟ ਲਈ ਵਰਤੋ [ਮੌਜੂਦਾ SDK ਪ੍ਰੋਜੈਕਟ ਸੰਰਚਨਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ਅਤੇ ਇਸਦੇ ਪਲੇਟਫਾਰਮ-ਵਿਸ਼ੇਸ਼ ਐਗਜ਼ਿਕਿਊਸ਼ਨ-ਪ੍ਰੋਵਾਈਡਰ ਸੰਬੰਧੀ ਮਾਰਗਦਰਸ਼ਨ। ਜਿਹੜੀਆਂ ਪੁਰਾਣੀਆਂ ਪ੍ਰੋਜੈਕਟ ਫ਼ਾਈਲਾਂ `0.9.x` WinML ਪੈਕੇਜ ਦਾ ਹਵਾਲਾ ਦਿੰਦੀਆਂ ਹਨ, ਉਹ ਲੈਗੇਸੀ ਹਨ; ਮਾਈਗ੍ਰੇਟ ਕੀਤੇ ਬਿਨਾਂ ਉਨ੍ਹਾਂ ਦੀਆਂ ਸੈਟਿੰਗਾਂ ਨੂੰ ਮੌਜੂਦਾ SDK ਹਦਾਇਤਾਂ ਨਾਲ ਨਾ ਮਿਲਾਓ।

</details>

### ਅਭਿਆਸ 2: ਸਟ੍ਰੀਮਿੰਗ ਚੈਟ ਪੂਰਨਤਾ ਚਲਾਓ

ਆਪਣੇ ਟਰੈਕ ਲਈ ਪੂਰਾ ਨਮੂਨਾ ਖੋਲ੍ਹੋ ਅਤੇ ਇਸਨੂੰ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ ਇਹ ਪੜਾਅ ਵੇਖੋ:

1. **ਮੈਨੇਜਰ ਸ਼ੁਰੂ ਕਰੋ** ਅਤੇ ਇਸਦੇ ਕੈਟਾਲਾਗ ਵਿੱਚੋਂ ਉਪਨਾਮ ਰਾਹੀਂ ਮਾਡਲ ਲਵੋ।
2. **ਮਾਡਲ ਡਾਊਨਲੋਡ ਅਤੇ ਲੋਡ ਕਰੋ** ਤਾਂ ਜੋ ਇਹ ਇਨਫ਼ਰੈਂਸ ਲਈ ਤਿਆਰ ਹੋਵੇ।
3. **ਬੇਨਤੀ ਦਾ ਰਾਹ ਚੁਣੋ:** Python ਅਤੇ C# ਸਥਾਨਕ ਵੈੱਬ ਸੇਵਾ ਅਤੇ OpenAI ਕਲਾਇੰਟ ਵਰਤਦੇ ਹਨ। JavaScript ਇੱਕ ਨੇਟਿਵ `ChatSession`ਬਣਾਉਂਦਾ ਹੈ, ਇਸ ਲਈ ਇਹ ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦਾ।
4. **ਚੈਟ ਪੂਰਨਤਾ ਭੇਜੋ** ਲੋਡ ਕੀਤੇ ਮਾਡਲ ਦੀ ਵਰਤੋਂ ਕਰਕੇ। ਹਰ ਟੈਕਸਟ ਹਿੱਸੇ ਦੇ ਆਉਂਦੇ ਹੀ ਉਸਨੂੰ ਪ੍ਰਿੰਟ ਕਰੋ, ਫਿਰ ਸਫ਼ਾਈ ਕਰੋ।

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

ਪੜ੍ਹੋ [`foundry-local.py`](../../../python/foundry-local.py)ਫਿਰ ਇਸਨੂੰ `python` ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ:

```bash
python foundry-local.py
```

ਇਹ ਲੱਭੋ `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`ਅਤੇ `model.download()` / `model.load()`। ਇਸ ਤੋਂ ਬਾਅਦ `manager.start_web_service()`ਨਮੂਨਾ OpenAI ਬੇਸ URL ਬਣਾਉਂਦਾ ਹੈ `manager.urls[0]`ਤੋਂ। API ਕੁੰਜੀ ਇਸ ਸਥਾਨਕ ਐਂਡਪੌਇੰਟ ਲਈ ਇੱਕ ਪਲੇਸਹੋਲਡਰ ਹੈ।

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

ਪੜ੍ਹੋ [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)ਫਿਰ ਇਸਨੂੰ `javascript` ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ:

```bash
node foundry-local.mjs
```

ਮੈਨੇਜਰ, `FoundryLocalManager.create()`ਦਾ ਵਾਪਸੀ ਮੁੱਲ ਹੈ। ਨਮੂਨਾ ਮਾਡਲ ਪ੍ਰਾਪਤ ਕਰਦਾ ਅਤੇ ਲੋਡ ਕਰਦਾ ਹੈ `manager.catalog`ਰਾਹੀਂ, ਫਿਰ ਇੱਕ `ChatSession` ਅਤੇ ਇੱਕ `Request`ਬਣਾਉਂਦਾ ਹੈ। ਇਸਦਾ `for await` ਲੂਪ ਟੈਕਸਟ ਆਈਟਮਾਂ ਪ੍ਰਿੰਟ ਕਰਦਾ ਹੈ `processStreamingRequest()`ਤੋਂ। ਸੈਸ਼ਨ, ਮਾਡਲ ਅਤੇ ਮੈਨੇਜਰ ਦੀ ਸਫ਼ਾਈ ਕੀਤੀ ਜਾਂਦੀ ਹੈ `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

ਪੜ੍ਹੋ [`BasicChat.cs`](../../../csharp/BasicChat.cs)। ਰਿਪੋਜ਼ਟਰੀ ਦਾ ਰਾਊਟਰ ਇਸ ਨਮੂਨੇ ਨੂੰ `csharp` ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਉਂਦਾ ਹੈ:

```bash
dotnet run chat
```

ਇਹਨਾਂ ਪੜਾਅਵਾਂ ਦੀ ਪਾਲਣਾ ਕਰੋ `CreateAsync`ਕੈਟਾਲਾਗ ਖੋਜ, ਡਾਊਨਲੋਡ ਅਤੇ ਲੋਡ, ਫਿਰ OpenAI `ChatClient` ਕਾਲ। ਮੌਜੂਦਾ ਕਿਸੇ ਹੋਰ ਉਦਾਹਰਨ ਲਈ ਵੇਖੋ [ਅਧਿਕਾਰਤ C# ਵੈੱਬ-ਸਰਵਰ ਨਮੂਨਾ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

ਤੁਹਾਨੂੰ ਸੁਨਹਿਰੀ ਅਨੁਪਾਤ ਬਾਰੇ ਸਵਾਲ ਦਾ ਜਵਾਬ ਦਿਸਣਾ ਚਾਹੀਦਾ ਹੈ। ਸਹੀ ਸ਼ਬਦਾਵਲੀ ਵੱਖਰੀ ਹੋ ਸਕਦੀ ਹੈ। ਪਹਿਲੀ ਵਾਰ ਮਾਡਲ ਜਾਂ ਐਗਜ਼ਿਕਿਊਸ਼ਨ ਪ੍ਰੋਵਾਈਡਰ ਡਾਊਨਲੋਡ ਕਰਨ ਵਿੱਚ ਸਮਾਂ ਲੱਗ ਸਕਦਾ ਹੈ; ਜੇ ਕੋਈ ਉਪਨਾਮ ਉਪਲਬਧ ਨਾ ਹੋਵੇ, ਤਾਂ ਕੈਟਾਲਾਗ ਵਿੱਚੋਂ ਕੋਈ ਹੋਰ ਚੈਟ ਮਾਡਲ ਚੁਣੋ।

> **ਸਮੱਸਿਆ-ਨਿਵਾਰਣ:** ਜੇ OpenAI ਕਲਾਇੰਟ ਕਨੈਕਟ ਨਹੀਂ ਕਰ ਸਕਦਾ, ਤਾਂ ਜਾਂਚੋ ਕਿ URL ਪੜ੍ਹਨ ਤੋਂ ਪਹਿਲਾਂ ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਹੋ ਗਈ ਸੀ ਅਤੇ ਕਲਾਇੰਟ ਉਸ URL ਨੂੰ `/v1`ਨਾਲ ਵਰਤਦਾ ਹੈ। ਅੰਦਾਜ਼ੇ ਨਾਲ ਕੋਈ ਪੋਰਟ ਨਾ ਚੁਣੋ। ਮੌਜੂਦਾ ਸੈੱਟਅੱਪ ਅਤੇ ਪ੍ਰੋਵਾਈਡਰ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਲਈ ਤੁਲਨਾ ਕਰੋ [ਅਧਿਕਾਰਤ ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਉਦਾਹਰਨਾਂ ਨਾਲ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windows ਉੱਤੇ, ਜੇ Python ਦਾ ਰੀਡਾਇਰੈਕਟ ਕੀਤਾ ਆਉਟਪੁੱਟ `UnicodeEncodeError`ਪੈਦਾ ਕਰਦਾ ਹੈ, ਤਾਂ ਨਮੂਨਾ ਚਲਾਉਣ ਤੋਂ ਪਹਿਲਾਂ PowerShell ਵਿੱਚ `$env:PYTHONIOENCODING = "utf-8"` ਸੈੱਟ ਕਰੋ। ਮਾਡਲ ਦੇ ਜਵਾਬਾਂ ਵਿੱਚ ਟਰਮੀਨਲ ਦੀ ਡਿਫ਼ਾਲਟ ਐਨਕੋਡਿੰਗ ਤੋਂ ਬਾਹਰਲੇ ਅੱਖਰ ਹੋ ਸਕਦੇ ਹਨ।

### ਅਭਿਆਸ 3: ਪ੍ਰੌਂਪਟਾਂ ਨਾਲ ਪ੍ਰਯੋਗ ਕਰੋ

ਜਦੋਂ ਤੁਹਾਡਾ ਨਮੂਨਾ ਚੱਲਣ ਲੱਗੇ, ਤਾਂ ਇੱਕ ਵਾਰ ਵਿੱਚ ਇੱਕ ਚੀਜ਼ ਬਦਲੋ ਅਤੇ ਨਤੀਜਿਆਂ ਦੀ ਤੁਲਨਾ ਕਰੋ:

1. ਵਰਤੋਂਕਾਰ ਦਾ ਸਵਾਲ ਬਦਲੋ। ਇਸਦਾ ਜਵਾਬ ਦੇਣ ਲਈ ਮਾਡਲ ਨੂੰ ਕਿਹੜੀ ਜਾਣਕਾਰੀ ਚਾਹੀਦੀ ਹੈ?
2. ਸਹਾਇਕ ਦੀ ਭੂਮਿਕਾ ਦੱਸਣ ਲਈ ਇੱਕ ਸਿਸਟਮ ਸੁਨੇਹਾ ਸ਼ਾਮਲ ਕਰੋ, ਫਿਰ ਵਰਤੋਂਕਾਰ ਦਾ ਉਹੀ ਸਵਾਲ ਰੱਖੋ।
3. ਬਿਨਾਂ ਸਟ੍ਰੀਮਿੰਗ ਵਾਲੀ ਪੂਰਨਤਾ ਅਜ਼ਮਾਓ: ਕਲਾਇੰਟ, ਆਉਂਦੇ ਹੀ ਹਿੱਸੇ ਪ੍ਰਿੰਟ ਕਰਨ ਦੀ ਬਜਾਏ ਪੂਰਾ ਜਵਾਬ ਵਾਪਸ ਕਰਦਾ ਹੈ। ਪਾਲਣਾ ਕਰੋ [ਇੰਟੀਗ੍ਰੇਸ਼ਨ ਗਾਈਡ ਦੀ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) ਆਪਣੀ ਭਾਸ਼ਾ ਅਤੇ ਇੰਸਟਾਲ ਕੀਤੇ SDK ਲਈ।
4. ਉਪਨਾਮ ਨੂੰ ਕਿਸੇ ਹੋਰ ਉਪਲਬਧ ਚੈਟ ਮਾਡਲ ਨਾਲ ਬਦਲੋ। ਸਿਰਫ਼ ਡਾਊਨਲੋਡ ਆਕਾਰ ਹੀ ਨਹੀਂ, ਸਗੋਂ ਜਵਾਬ ਦੇ ਸਮੇਂ ਅਤੇ ਗੁਣਵੱਤਾ ਦੀ ਵੀ ਤੁਲਨਾ ਕਰੋ।

ਉਪਨਾਮ ਕੈਟਾਲਾਗ ਵਿੱਚ ਖੋਜ ਲਈ ਵਰਤਿਆ ਜਾਣ ਵਾਲਾ ਛੋਟਾ ਨਾਮ ਹੈ; `model.id` ਚੁਣੇ ਹੋਏ ਰੂਪ ਦੀ ਪਛਾਣ ਕਰਦਾ ਹੈ। HTTP ਕਲਾਇੰਟ ਆਪਣੀਆਂ ਬੇਨਤੀਆਂ ਵਿੱਚ ਇਹ ID ਵਰਤਦੇ ਹਨ, ਜਦਕਿ JavaScript ਨੇਟਿਵ ਸੈਸ਼ਨ ਮਾਡਲ ਆਬਜੈਕਟ ਤੋਂ ਬਣਾਇਆ ਜਾਂਦਾ ਹੈ।

### ਅਭਿਆਸ 4: ਨੇਟਿਵ ਚੈਟ ਅਜ਼ਮਾਓ

ਉਪਰੋਕਤ Python ਅਤੇ C# ਉਦਾਹਰਨਾਂ ਸਥਾਨਕ HTTP ਐਂਡਪੌਇੰਟ ਵਰਤਦੀਆਂ ਹਨ। JavaScript ਉਦਾਹਰਨ ਨੇਟਿਵ ਚੈਟ ਵਰਤਦੀ ਹੈ, ਜੋ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚੱਲਦੀ ਹੈ ਅਤੇ ਇਸ ਐਂਡਪੌਇੰਟ ਨੂੰ ਸ਼ੁਰੂ ਕਰਨ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਇਹ ਉਦੋਂ ਲਾਭਦਾਇਕ ਹੈ ਜਦੋਂ ਤੁਹਾਡੀ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਬਾਹਰੀ HTTP ਕਲਾਇੰਟ ਦੀ ਲੋੜ ਨਾ ਹੋਵੇ।

SDK ਦੀਆਂ ਪੀੜ੍ਹੀਆਂ ਅਨੁਸਾਰ API ਵੱਖਰੇ ਹਨ। JavaScript ਪੈਕੇਜ 2.5.0 ਸਮਰਥਨ ਕਰਦਾ ਹੈ `ChatSession`; ਇਸਦਾ ਪੁਰਾਣਾ ਸਿੱਧਾ `ChatClient` ਬਰਤਰਫ਼ ਕੀਤਾ ਗਿਆ ਹੈ। [ਨੇਟਿਵ ਚੈਟ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ਨੇਟਿਵ ਸੈਸ਼ਨਾਂ ਦੀ ਉਦਾਹਰਨ ਦਿੰਦੀ ਹੈ। ਤੁਹਾਡੇ ਵੱਲੋਂ ਚੁਣੇ API ਨਾਲ ਸੰਬੰਧਿਤ ਪੂਰੀ ਉਦਾਹਰਨ ਅਤੇ ਨਿਰਭਰਤਾ ਸੰਸਕਰਣ ਵਰਤੋ।

---

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

| ਸੰਕਲਪ | ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ |
|---------|------------------|
| ਕੰਟਰੋਲ ਪਲੇਨ | Foundry Local ਮਾਡਲ ਨੂੰ ਤਿਆਰ ਕਰਦਾ ਅਤੇ ਪ੍ਰਬੰਧਿਤ ਕਰਦਾ ਹੈ। |
| ਡਾਟਾ ਪਲੇਨ | ਇਨਫ਼ਰੈਂਸ ਕਲਾਇੰਟ ਪ੍ਰੌਂਪਟ ਭੇਜਦਾ ਹੈ ਅਤੇ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਦਾ ਹੈ। |
| ਡਾਇਨੈਮਿਕ ਐਂਡਪੌਇੰਟ | ਸ਼ੁਰੂ ਹੋਣ ਤੋਂ ਬਾਅਦ ਸੇਵਾ URL ਪੜ੍ਹੋ ਅਤੇ ਇਸਨੂੰ `/v1`. |
| ਸਟ੍ਰੀਮਿੰਗ | ਜਵਾਬ ਇੱਕ ਪੂਰੇ ਸੁਨੇਹੇ ਦੀ ਬਜਾਏ ਹਿੱਸਿਆਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ। |
| ਅਨੁਕੂਲਤਾ | Foundry Local OpenAI-ਅਨੁਕੂਲ ਇੰਟਰਫੇਸਾਂ ਦਾ ਸਮਰਥਨ ਕਰਦਾ ਹੈ; ਵਿਅਕਤੀਗਤ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਅਤੇ ਮਾਡਲ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ। |
| ਨੇਟਿਵ ਚੈਟ | ਪ੍ਰਕਿਰਿਆ-ਅੰਦਰ ਇਨਫ਼ਰੈਂਸ ਸਥਾਨਕ HTTP ਕਲਾਇੰਟ ਦਾ ਇੱਕ ਵਿਕਲਪ ਹੈ। |

## ਸਰੋਤ

- [ਮੌਜੂਦਾ SDK ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI-ਅਨੁਕੂਲ ਇਨਫ਼ਰੈਂਸ ਇੰਟੀਗ੍ਰੇਸ਼ਨ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [ਨੇਟਿਵ ਚੈਟ ਪੂਰਨਤਾਵਾਂ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ਅਗਲੇ ਕਦਮ

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [ਭਾਗ 4: RAG ਐਪਲੀਕੇਸ਼ਨ ਬਣਾਉਣਾ](part4-rag-fundamentals.md) ਇਹ ਸਿੱਖਣ ਲਈ ਕਿ ਆਪਣੇ ਦਸਤਾਵੇਜ਼ਾਂ ਦੇ ਆਧਾਰ ਉੱਤੇ ਸਥਾਨਕ ਮਾਡਲ ਦੇ ਜਵਾਬ ਕਿਵੇਂ ਤਿਆਰ ਕਰਨੇ ਹਨ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->