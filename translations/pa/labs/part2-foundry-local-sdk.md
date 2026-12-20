![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ਭਾਗ 2: Foundry Local SDK ਦੀ ਡੂੰਘੀ ਜਾਣ-ਪਛਾਣ

> **ਟੀਚਾ:** ਸਥਾਨਕ ਮਾਡਲਾਂ ਦੀ ਖੋਜ ਅਤੇ ਪ੍ਰਬੰਧਨ ਲਈ Foundry Local SDK ਦੀ ਵਰਤੋਂ ਕਰੋ, ਅਤੇ ਸਮਝੋ ਕਿ ਸਥਾਨਕ ਵੈੱਬ ਸੇਵਾ ਕਦੋਂ ਵਰਤਣੀ ਹੈ।

## ਸੰਖੇਪ ਜਾਣਕਾਰੀ

ਭਾਗ 1 ਵਿੱਚ ਤੁਸੀਂ Foundry Local ਕਮਾਂਡ-ਲਾਈਨ ਇੰਟਰਫੇਸ (CLI) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਮਾਡਲਾਂ ਦੀ ਪੜਚੋਲ ਕੀਤੀ ਸੀ। ਹੁਣ ਤੁਸੀਂ ਸਾਫਟਵੇਅਰ ਡਿਵੈਲਪਮੈਂਟ ਕਿੱਟ (SDK)ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਐਪਲੀਕੇਸ਼ਨ ਤੋਂ ਇਹੀ ਕੰਮ ਕਰ ਸਕਦੇ ਹੋ। SDK ਨੂੰ ਆਪਣੀ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਉਸ ਹਿੱਸੇ ਵਜੋਂ ਸਮਝੋ ਜੋ ਮਾਡਲ ਤਿਆਰ ਕਰਦਾ ਹੈ; ਫਿਰ ਤੁਹਾਡਾ ਚੈਟ ਕੋਡ ਇਸ ਦੀ ਵਰਤੋਂ ਸਵਾਲਾਂ ਦੇ ਜਵਾਬ ਦੇਣ ਲਈ ਕਰ ਸਕਦਾ ਹੈ।

ਤੁਸੀਂ Python, JavaScript, ਜਾਂ C#ਵਿੱਚ ਮਾਡਲ ਦੇ ਜੀਵਨ-ਚੱਕਰ ਦੀ ਪੜਚੋਲ ਕਰੋਗੇ। ਇੱਕ ਭਾਸ਼ਾ ਚੁਣੋ ਅਤੇ ਆਪਣੀ ਰਫ਼ਤਾਰ ਨਾਲ ਅਭਿਆਸ ਕਰੋ। [ਮੌਜੂਦਾ SDK ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ਪੂਰੀ API ਲਈ ਅਧਿਕਾਰਤ ਹਵਾਲਾ ਹੈ।

## ਸਿੱਖਣ ਦੇ ਉਦੇਸ਼

ਇਸ ਲੈਬ ਦੇ ਅੰਤ ਤੱਕ ਤੁਸੀਂ ਇਹ ਕਰ ਸਕੋਗੇ:

- CLI ਅਤੇ SDK ਵਿਚਕਾਰ ਫ਼ਰਕ ਸਮਝਾਉਣਾ।
- ਮੈਨੇਜਰ ਸ਼ੁਰੂ ਕਰਨਾ ਅਤੇ ਇਸ ਦੇ ਕੈਟਾਲਾਗ ਵਿੱਚ ਮਾਡਲ ਲੱਭਣਾ।
- ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰਨ, ਲੋਡ ਕਰਨ ਅਤੇ ਅਨਲੋਡ ਕਰਨ ਵਿਚਕਾਰ ਫ਼ਰਕ ਦੱਸਣਾ।
- ਉਪਨਾਮਾਂ, ਹਾਰਡਵੇਅਰ ਰੂਪਾਂ ਅਤੇ ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਪ੍ਰਦਾਤਾਵਾਂ ਬਾਰੇ ਸਮਝਾਉਣਾ।
- ਨੇਟਿਵ ਇਨਫਰੈਂਸ ਅਤੇ ਵਿਕਲਪਿਕ ਸਥਾਨਕ ਵੈੱਬ ਸੇਵਾ ਵਿਚਕਾਰ ਚੋਣ ਕਰਨੀ।

---

## ਪੂਰਵ-ਲੋੜਾਂ

ਪੂਰਾ ਕਰੋ [ਭਾਗ 1](part1-getting-started.md)। ਵਰਕਸ਼ਾਪ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਲਈ Python 3.11–3.14, Node.js 22 ਜਾਂ ਇਸ ਤੋਂ ਬਾਅਦ ਦਾ ਸੰਸਕਰਣ, ਜਾਂ .NET 10 SDK ਵਰਤੋ। Python ਦੀ ਸੰਸਕਰਣ-ਸੀਮਾ ਵਿੱਚ ਬਾਅਦ ਦੇ ਅਭਿਆਸਾਂ ਵਿੱਚ ਵਰਤੀ ਜਾਂਦੀ Agent Framework ਨਿਰਭਰਤਾ ਨੂੰ ਵੀ ਧਿਆਨ ਵਿੱਚ ਰੱਖਿਆ ਗਿਆ ਹੈ।

ਕੈਟਾਲਾਗ ਦੀ ਪੜਚੋਲ ਕਰਨ ਲਈ CLI ਲਾਭਦਾਇਕ ਹੈ, ਪਰ ਮੌਜੂਦਾ SDK ਨੂੰ ਐਪਲੀਕੇਸ਼ਨ ਦੇ ਅੰਤਿਮ-ਵਰਤੋਂਕਾਰ ਦੇ ਡਿਵਾਈਸ ਉੱਤੇ CLI ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਸ਼ੁਰੂਆਤੀ ਪੈਕੇਜਾਂ, ਮਾਡਲਾਂ ਅਤੇ ਸੰਭਾਵਿਤ ਐਗਜ਼ੀਕਿਊਸ਼ਨ-ਪ੍ਰਦਾਤਾ ਡਾਊਨਲੋਡਾਂ ਲਈ ਤੁਹਾਨੂੰ ਇੰਟਰਨੈੱਟ ਪਹੁੰਚ ਦੀ ਲੋੜ ਹੈ।

> **ਨੋਟ:** ਵਰਕਸ਼ਾਪ ਦਾ C# ਪ੍ਰੋਜੈਕਟ .NET 10 ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾਉਂਦਾ ਹੈ, ਜੋ ਲੰਬੇ ਸਮੇਂ ਲਈ ਸਮਰਥਨ ਵਾਲਾ ਰਿਲੀਜ਼ ਹੈ। .NET 9 ਦਾ ਸਮਰਥਨ 10 ਨਵੰਬਰ 2026 ਨੂੰ ਸਮਾਪਤ ਹੋ ਗਿਆ ਸੀ; ਵੇਖੋ [.NET ਜੀਵਨ-ਚੱਕਰ](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## ਧਾਰਨਾ: SDK ਅਤੇ CLI

ਦੋਵੇਂ ਟੂਲ ਸਥਾਨਕ ਮਾਡਲਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦੇ ਹਨ, ਪਰ ਉਨ੍ਹਾਂ ਦੇ ਉਦੇਸ਼ ਵੱਖਰੇ ਹਨ। CLI ਨੂੰ ਇੰਟਰਐਕਟਿਵ ਤਰੀਕੇ ਨਾਲ ਵਰਤੋ; SDK ਉਦੋਂ ਵਰਤੋ ਜਦੋਂ ਤੁਹਾਡੇ ਪ੍ਰੋਗਰਾਮ ਨੂੰ ਖੁਦ ਮਾਡਲਾਂ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਨਾ ਹੋਵੇ।

| ਕੰਮ | CLI | SDK |
|------|-----|-----|
| ਮਾਡਲਾਂ ਦੀ ਖੋਜ | `foundry model list` | ਮੈਨੇਜਰ ਦੇ ਕੈਟਾਲਾਗ ਦੀ ਪੜਚੋਲ ਕਰੋ |
| ਮਾਡਲ ਡਾਊਨਲੋਡ ਕਰੋ | `foundry model download <alias>` | ਮਾਡਲ ਆਬਜੈਕਟ ਰਾਹੀਂ ਡਾਊਨਲੋਡ ਕਰੋ |
| ਸਰਵਰ ਦੀ ਜਾਂਚ ਕਰੋ | `foundry server status` | ਵਿਕਲਪਿਕ ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ ਅਤੇ ਇਸਦੇ URL ਪੜ੍ਹੋ |
| ਇਨਫਰੈਂਸ ਚਲਾਓ | CLI ਕਮਾਂਡਾਂ | ਨੇਟਿਵ ਇਨ-ਪ੍ਰੋਸੈੱਸ ਇਨਫਰੈਂਸ ਜਾਂ OpenAI-ਅਨੁਕੂਲ ਸਥਾਨਕ ਐਂਡਪੌਇੰਟ |

ਕੰਟਰੋਲ ਪਲੇਨ **ਮਾਡਲ ਤਿਆਰ ਕਰਦਾ ਹੈ: ਇਹ ਇਸ ਦੀ ਖੋਜ ਕਰਦਾ ਹੈ, ਡਾਊਨਲੋਡ ਕਰਦਾ ਹੈ, ਲੋਡ ਕਰਦਾ ਹੈ ਅਤੇ ਅਨਲੋਡ ਕਰਦਾ ਹੈ।** ਡਾਟਾ ਪਲੇਨ **ਇਨਫਰੈਂਸ ਸੰਭਾਲਦਾ ਹੈ: ਪ੍ਰੌਂਪਟ ਭੇਜਣਾ ਅਤੇ ਤਿਆਰ ਕੀਤਾ ਜਵਾਬ ਪ੍ਰਾਪਤ ਕਰਨਾ।** ਨੇਟਿਵ ਇਨਫਰੈਂਸ ਲਈ HTTP ਸਰਵਰ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ; ਬਾਹਰੀ ਇਨਫਰੈਂਸ SDK ਵਿਕਲਪਿਕ ਸਥਾਨਕ ਵੈੱਬ ਸੇਵਾ ਵਰਤਦੀ ਹੈ।

---

## ਲੈਬ ਅਭਿਆਸ

### ਅਭਿਆਸ 1: SDK ਇੰਸਟਾਲ ਕਰੋ

ਵੱਖ-ਵੱਖ SDK ਪੀੜ੍ਹੀਆਂ ਦੇ ਕੋਡ ਨੂੰ ਇਕੱਠਾ ਕਰਨ ਦੀ ਬਜਾਏ ਵਰਕਸ਼ਾਪ ਪ੍ਰੋਜੈਕਟ ਦੀ ਨਿਰਭਰਤਾ ਫ਼ਾਈਲ ਵਰਤੋ। ਇੰਸਟਾਲ ਕੀਤੇ ਅਸਲ ਸੰਸਕਰਣਾਂ ਲਈ ਆਪਣੇ ਚੈੱਕਆਉਟ ਵਿੱਚ ਫ਼ਾਈਲਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।

<details>
<summary><h3>🐍 Python</h3></summary>

ਰਿਪੋਜ਼ਟਰੀ ਦੇ ਰੂਟ ਤੋਂ ਇੱਕ ਵਰਚੁਅਲ ਇਨਵਾਇਰਨਮੈਂਟ ਬਣਾਓ ਅਤੇ ਇਸਨੂੰ ਸਰਗਰਮ ਕਰੋ:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ਜਾਂ Linux ਉੱਤੇ ਇਹ ਵਰਤੋ:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

ਮੌਜੂਦਾ ਪੈਕੇਜ `foundry-local-sdk`ਵਜੋਂ ਇੰਪੋਰਟ ਹੁੰਦਾ ਹੈ `foundry_local_sdk`। ਪੁਰਾਣਾ `foundry_local` ਇੰਪੋਰਟ ਅਤੇ ਕੰਸਟਰਕਟਰ ਬੂਟਸਟਰੈਪ ਪੁਰਾਤਨ SDK ਨਾਲ ਸਬੰਧਤ ਹਨ; ਵੇਖੋ [ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

ਵਰਕਸ਼ਾਪ ਦਾ `package.json` ਨਿਰਧਾਰਤ ਕਰਦਾ ਹੈ `foundry-local-sdk` 2.5.0। v2 JavaScript ਸਰੋਤ ਇੱਥੇ ਹੈ [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); ਪੁਰਾਣੀ `sdk/js` ਡਾਇਰੈਕਟਰੀ ਪੁਰਾਤਨ ਲਾਗੂਕਰਨ ਬਾਰੇ ਦੱਸਦੀ ਹੈ। ਵੱਖ-ਵੱਖ ਮੁੱਖ ਪੈਕੇਜ ਸੰਸਕਰਣਾਂ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਨੂੰ ਇਕੱਠਾ ਨਾ ਵਰਤੋ।

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

ਨਵੇਂ ਪ੍ਰੋਜੈਕਟ ਲਈ [ਮੌਜੂਦਾ SDK ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ਵਰਤਦਾ ਹੈ `Microsoft.AI.Foundry.Local`। ਇਸ ਦੀਆਂ ਪਲੇਟਫਾਰਮ-ਵਿਸ਼ੇਸ਼ ਪ੍ਰੋਜੈਕਟ ਸੈਟਿੰਗਾਂ, ਰਨਟਾਈਮ ਆਈਡੈਂਟੀਫਾਇਰ ਅਤੇ ਵਿਕਲਪਿਕ Linux GPU ਨਿਰਭਰਤਾਵਾਂ ਮਹੱਤਵਪੂਰਨ ਹਨ: ਉਸ ਹਵਾਲੇ ਅਤੇ [ਅਧਿਕਾਰਤ ਵੈੱਬ-ਸਰਵਰ ਪ੍ਰੋਜੈਕਟ](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)ਦੀ ਪਾਲਣਾ ਕਰੋ, ਪੁਰਾਣੀ WinML ਪੈਕੇਜ-ਸੀਮਾ ਦੀ ਨਕਲ ਨਾ ਕਰੋ। [NuGet ਪੈਕੇਜ ਪੰਨਾ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) ਪ੍ਰਕਾਸ਼ਿਤ ਸੰਸਕਰਣਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ।

> **ਨੋਟ:** ਅਧਿਕਾਰਤ ਨਮੂਨਾ ਪ੍ਰੋਜੈਕਟ ਦੀ ਸੰਰਚਨਾ ਖੁਦ .NET 9 ਨੂੰ ਨਿਸ਼ਾਨਾ ਬਣਾ ਸਕਦੀ ਹੈ। ਨਵੇਂ ਪ੍ਰੋਜੈਕਟ ਵਜੋਂ ਵਰਤਣ ਤੋਂ ਪਹਿਲਾਂ ਇਸਦਾ ਟਾਰਗੇਟ ਜਾਂਚੋ ਅਤੇ ਇਸਨੂੰ ਸਮਰਥਿਤ ਫਰੇਮਵਰਕ ਮੁਤਾਬਕ ਢਾਲੋ; ਆਪਣੇ ਪਲੇਟਫਾਰਮ ਉੱਤੇ ਨਤੀਜੇ ਦੀ ਪੁਸ਼ਟੀ ਕਰੋ।

</details>

### ਅਭਿਆਸ 2: ਕੈਟਾਲਾਗ ਦੀ ਪੜਚੋਲ ਕਰੋ

ਇੱਕ **ਕੈਟਾਲਾਗ** SDK ਲਈ ਉਪਲਬਧ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦਾ ਹੈ; ਇਸਦਾ ਮਤਲਬ ਇਹ ਨਹੀਂ ਕਿ ਹਰ ਮਾਡਲ ਡਾਊਨਲੋਡ ਕੀਤਾ ਗਿਆ ਹੈ। ਆਪਣੀ ਭਾਸ਼ਾ ਲਈ ਛੋਟੀ ਕੁਇੱਕਸਟਾਰਟ ਨਾਲ ਸ਼ੁਰੂ ਕਰੋ, ਜੋ [ਮੌਜੂਦਾ SDK ਹਵਾਲੇ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart)ਵਿੱਚ ਹੈ। ਇਹ ਮੈਨੇਜਰ ਬਣਾਉਂਦੀ ਹੈ ਅਤੇ ਕਿਸੇ ਮਾਡਲ ਨੂੰ ਲੋਡ ਕੀਤੇ ਬਿਨਾਂ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਦਿੰਦੀ ਹੈ।

| ਭਾਸ਼ਾ | ਸ਼ੁਰੂਆਤ ਅਤੇ ਕੈਟਾਲਾਗ |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`ਫਿਰ `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`ਫਿਰ `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`ਫਿਰ `FoundryLocalManager.Instance.GetCatalogAsync()` ਅਤੇ `ListModelsAsync()` |

Python ਵਿੱਚ ਸਿੰਗਲਟਨ ਤੱਕ ਪਹੁੰਚ ਮੌਜੂਦਾ Python API ਦਾ ਹਿੱਸਾ ਹੈ। JavaScript 2.5.0 ਵਿੱਚ, ਇਸ ਤੋਂ ਵਾਪਸ ਮਿਲੇ ਮੈਨੇਜਰ ਦੀ ਵਰਤੋਂ ਕਰੋ `create()` ਅਤੇ ਕੰਮ ਮੁਕਣ ਉੱਤੇ ਇਸਨੂੰ ਡਿਸਪੋਜ਼ ਕਰੋ।

<details>
<summary><h3>🐍 Python</h3></summary>

ਇਸ ਉਦਾਹਰਨ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸੰਭਾਲੋ `inspect_catalog.py` ਵਿੱਚ `python`ਫਿਰ ਉਸ ਡਾਇਰੈਕਟਰੀ ਤੋਂ ਚਲਾਓ `python inspect_catalog.py` ։

```python
from foundry_local_sdk import Configuration, FoundryLocalManager

FoundryLocalManager.initialize(Configuration(app_name="CatalogExercise"))
manager = FoundryLocalManager.instance
try:
    models = manager.catalog.list_models()
    print(f"Available aliases: {len(models)}")
    for model in models[:10]:
        print(model.alias)
finally:
    manager.close()
```

**ਉਮੀਦਿਤ ਨਤੀਜਾ:** ਗਿਣਤੀ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ ਦਸ ਉਪਨਾਮ ਦਿਖਾਈ ਦੇਣਗੇ। ਇਸ ਸੂਚੀ ਰਾਹੀਂ ਕੋਈ ਮਾਡਲ ਡਾਊਨਲੋਡ ਨਹੀਂ ਹੁੰਦਾ। ਸੂਚੀ ਬਣਾਉਣ ਵਿੱਚ ਅਸਫਲਤਾ ਹੋਣ ਉੱਤੇ ਵੀ ਮੈਨੇਜਰ ਬੰਦ ਹੋ ਜਾਂਦਾ ਹੈ।

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

ਵਰਕਸ਼ਾਪ ਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ ਇੰਸਟਾਲ ਕਰਨ ਤੋਂ ਬਾਅਦ ਇਹ ਪੂਰੀ JavaScript 2.5.0 ਉਦਾਹਰਨ ਅਜ਼ਮਾਓ। ਇਸਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸੰਭਾਲੋ `inspect-catalog.mjs` ਵਿੱਚ `javascript`ਫਿਰ ਚਲਾਓ `node inspect-catalog.mjs`:

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "CatalogExercise" });
try {
  const catalog = manager.catalog;
  const models = await catalog.getModels();
  console.log(`Available aliases: ${models.length}`);

  const model = await catalog.getModel("phi-3.5-mini");
  console.log(`Alias: ${model.alias}; selected ID: ${model.id}`);
  for (const variant of model.variants) {
    const info = variant.info;
    console.log(`${variant.id}: ${info.runtime?.deviceType ?? "unknown device"}`);
    console.log(`  Provider: ${info.runtime?.executionProvider ?? "unknown"}`);
    console.log(`  Size (MB): ${info.fileSizeMb ?? "unknown"}; licence: ${info.license ?? "unknown"}`);
  }
} finally {
  manager.dispose();
}
```

**ਉਮੀਦਿਤ ਨਤੀਜਾ:** ਤੁਹਾਨੂੰ ਉਪਨਾਮਾਂ ਦੀ ਗਿਣਤੀ, ਚੁਣੀ ਹੋਈ ID, ਅਤੇ ਉਸ ਉਪਨਾਮ ਦੇ ਰੂਪਾਂ ਲਈ ID ਅਤੇ ਉਪਲਬਧ ਮੈਟਾਡੇਟਾ ਦਿਖਾਈ ਦੇਣਗੇ। ਗਿਣਤੀ ਅਤੇ ਖੇਤਰ ਡਿਵਾਈਸ ਅਤੇ ਕੈਟਾਲਾਗ ਅਨੁਸਾਰ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ। ਜੇ ਉਹ ਉਪਨਾਮ ਮੌਜੂਦ ਨਹੀਂ ਹੈ, ਤਾਂ ਇੱਥੋਂ ਕੋਈ ਹੋਰ ਚੁਣੋ `foundry model list`। ਕੈਟਾਲਾਗ ਦੀ ਜਾਂਚ ਨਾਲ ਮਾਡਲ ਡਾਊਨਲੋਡ ਨਹੀਂ ਹੁੰਦਾ। ਇਹ ਉਦਾਹਰਨ ਇਸਦੀ ਪਾਲਣਾ ਕਰਦੀ ਹੈ [ਸੰਸਕਰਣਬੱਧ JavaScript ਮਾਡਲ API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) ਅਤੇ [ਮੈਟਾਡੇਟਾ ਕਿਸਮਾਂ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

ਵਿੱਚ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)ਦੇ ਤੁਰੰਤ ਬਾਅਦ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਸ਼ਾਮਲ ਕਰੋ `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

ਚਲਾਓ `dotnet run chat` ਤੋਂ `csharp`. **ਉਮੀਦਿਤ ਨਤੀਜਾ:** ਨਮੂਨਾ ਆਪਣੇ ਚੁਣੇ ਹੋਏ ਮਾਡਲ ਨੂੰ ਡਾਊਨਲੋਡ ਅਤੇ ਲੋਡ ਕਰਨਾ ਜਾਰੀ ਰੱਖਣ ਤੋਂ ਪਹਿਲਾਂ ਗਿਣਤੀ ਅਤੇ ਵੱਧ ਤੋਂ ਵੱਧ ਦਸ ਉਪਨਾਮ ਦਿਖਾਈ ਦੇਣਗੇ। ਇਹ ਸਨਿੱਪਟ ਮੌਜੂਦਾ ਵਿਧੀ ਵਿੱਚ ਜੋੜਨ ਲਈ ਹੈ, ਇਕੱਲਾ ਚੱਲਣ ਵਾਲਾ ਪ੍ਰੋਗਰਾਮ ਨਹੀਂ।

</details>

ਟ੍ਰੈਕਾਂ ਵਿੱਚ ਮੈਟਾਡੇਟਾ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ ਵਰਤੋ `foundry model info phi-3.5-mini` ਅਤੇ `foundry model list --variants` ਪੁਰਾਣੇ `FoundryModelInfo` API ਦੇ ਖੇਤਰਾਂ ਉੱਤੇ ਨਿਰਭਰ ਕੀਤੇ ਬਿਨਾਂ।

### ਅਭਿਆਸ 3: ਡਾਊਨਲੋਡ, ਲੋਡ ਅਤੇ ਅਨਲੋਡ ਕਰੋ

ਹੁਣ ਮਾਡਲ ਦਾ ਸਫ਼ਰ ਵੇਖੋ। ਇੱਕ **ਕੈਸ਼** ਡਿਸਕ ਉੱਤੇ ਸਟੋਰੇਜ ਹੁੰਦਾ ਹੈ; ਲੋਡ ਕਰਨ ਨਾਲ ਚੁਣਿਆ ਮਾਡਲ ਇਨਫਰੈਂਸ ਲਈ ਰਨਟਾਈਮ ਵਿੱਚ ਆ ਜਾਂਦਾ ਹੈ। ਅਨਲੋਡ ਕਰਨ ਨਾਲ ਇਹ ਮੈਮੋਰੀ ਤੋਂ ਹਟ ਜਾਂਦਾ ਹੈ, ਪਰ ਕੈਸ਼ ਕੀਤਾ ਡਾਊਨਲੋਡ ਮਿਟਦਾ ਨਹੀਂ।

1. ਇੱਥੋਂ ਕੋਈ ਉਪਨਾਮ ਚੁਣੋ `foundry model list` ਜਾਂ SDK ਕੈਟਾਲਾਗ ਵਿੱਚੋਂ। ਇੱਕ **ਉਪਨਾਮ** ਛੋਟਾ ਨਾਮ ਹੁੰਦਾ ਹੈ, ਜਿਵੇਂ `phi-4-mini`, `phi-3.5-mini`ਜਾਂ `qwen2.5-0.5b`.
2. ਇਸ ਨਾਲ ਮਾਡਲ ਆਬਜੈਕਟ ਪ੍ਰਾਪਤ ਕਰੋ `manager.catalog.get_model(alias)` Python ਵਿੱਚ, `await manager.catalog.getModel(alias)` JavaScript ਵਿੱਚ, ਜਾਂ `await catalog.GetModelAsync(alias)` C ਵਿੱਚ#.
3. ਜਾਂਚੋ ਕਿ ਖੋਜ ਸਫਲ ਹੋਈ ਹੈ। ਲੋੜ ਹੋਵੇ ਤਾਂ ਡਾਊਨਲੋਡ ਕਰੋ, ਫਿਰ ਲੋਡ ਕਰੋ। ਵਰਤੋਂ ਤੋਂ ਬਾਅਦ ਇਸਨੂੰ ਅਨਲੋਡ ਕਰੋ ਅਤੇ ਸਰੋਤਾਂ ਦੀ ਸਫ਼ਾਈ ਕਰੋ।

ਪੂਰੀ ਚੈਟ ਉਦਾਹਰਨ ਲਈ, ਇਸ ਨਾਲ ਮੇਲ ਖਾਂਦਾ ਵਰਕਸ਼ਾਪ ਨਮੂਨਾ ਪੜ੍ਹੋ: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs)ਜਾਂ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs)। ਭਾਗ 3 ਇਸਨੂੰ ਚਲਾਉਣ ਲਈ ਤੁਹਾਡੀ ਰਹਿਨੁਮਾਈ ਕਰਦਾ ਹੈ। Python ਅਤੇ JavaScript ਨਮੂਨੇ ਸਫ਼ਾਈ ਲਈ `finally` ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਨ; C# ਨਮੂਨਾ ਆਮ ਤਰੀਕੇ ਨਾਲ ਚੱਲਣ ਉੱਤੇ ਅਨਲੋਡ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਸਨੂੰ ਢਾਲਦੇ ਸਮੇਂ ਗ਼ਲਤੀ-ਸੁਰੱਖਿਅਤ ਸਫ਼ਾਈ ਸ਼ਾਮਲ ਕਰੋ।

| ਕਦਮ | Python | JavaScript | C# |
|------|--------|------------|----|
| ਡਾਊਨਲੋਡ | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| ਲੋਡ | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| ਅਨਲੋਡ | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ਇਹ ਕਦਮ 2 ਵਿੱਚ ਪ੍ਰਾਪਤ ਕੀਤੇ ਮਾਡਲ ਉੱਤੇ ਵੱਖ-ਵੱਖ ਕਾਰਵਾਈਆਂ ਹਨ, ਇਕੱਲੇ ਚੱਲਣ ਵਾਲੇ ਪ੍ਰੋਗਰਾਮ ਨਹੀਂ। ਅਨਲੋਡ ਕਰਨ ਤੋਂ ਬਾਅਦ ਵੀ ਡਾਊਨਲੋਡ ਕੀਤੀ ਕਾਪੀ ਕੈਸ਼ ਵਿੱਚ ਰਹਿੰਦੀ ਹੈ, ਇਸ ਲਈ ਅਗਲੀ ਵਾਰ ਇਸਦੀ ਮੁੜ ਵਰਤੋਂ ਕੀਤੀ ਜਾ ਸਕਦੀ ਹੈ।

ਪਹਿਲਾਂ CLI ਨਾਲ ਪੂਰਾ ਜੀਵਨ-ਚੱਕਰ ਅਜ਼ਮਾਓ; ਜੇ ਉਪਨਾਮ ਉਪਲਬਧ ਨਾ ਹੋਵੇ ਤਾਂ ਇਸਨੂੰ ਬਦਲੋ:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**ਉਮੀਦਿਤ ਨਤੀਜਾ:** ਮਾਡਲ ਅਨਲੋਡ ਹੋਣ ਤੋਂ ਬਾਅਦ ਵੀ ਕੈਸ਼ ਵਿੱਚ ਸੂਚੀਬੱਧ ਰਹਿੰਦਾ ਹੈ। ਪਹਿਲੇ ਡਾਊਨਲੋਡ ਵਿੱਚ ਸਮਾਂ ਲੱਗ ਸਕਦਾ ਹੈ। ਇਹ ਕਮਾਂਡਾਂ CLI ਦੇ ਡੀਮਨ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦੀਆਂ ਹਨ; SDK ਐਪਲੀਕੇਸ਼ਨਾਂ ਆਪਣੇ ਇਨ-ਪ੍ਰੋਸੈੱਸ ਰਨਟਾਈਮ ਦਾ ਪ੍ਰਬੰਧਨ ਕਰਦੀਆਂ ਹਨ ਅਤੇ ਉਨ੍ਹਾਂ ਦੀ ਸੰਰਚਨਾ ਜਾਂ ਕੈਸ਼ ਸਥਾਨ ਵੱਖਰਾ ਹੋ ਸਕਦਾ ਹੈ। ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਡੀਮਨ ਵਿੱਚ ਲੋਡ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ SDK ਐਪਲੀਕੇਸ਼ਨ ਵਿੱਚ ਲੋਡ ਮਾਡਲਾਂ ਦੀ ਸੂਚੀ ਦੇ ਬਰਾਬਰ ਹੈ। ਵੇਖੋ [CLI ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

ਉਸੇ ਜੀਵਨ-ਚੱਕਰ ਨੂੰ SDK ਰਾਹੀਂ ਦੇਖਣ ਲਈ, ਹੇਠਾਂ ਅਭਿਆਸ 5 ਵਿੱਚ ਦਿੱਤੀ ਪੂਰੀ JavaScript ਉਦਾਹਰਨ ਵਰਤੋ। ਇਹ ਕਾਰਵਾਈ ਤੋਂ ਪਹਿਲਾਂ ਅਤੇ ਬਾਅਦ ਆਪਣੇ ਮੈਨੇਜਰ ਰਾਹੀਂ ਕੈਸ਼ ਅਤੇ ਲੋਡ ਮਾਡਲਾਂ ਦੀ ਜਾਂਚ ਕਰਦੀ ਹੈ।

> **ਸੁਝਾਅ:** ਪਹਿਲੇ ਡਾਊਨਲੋਡ ਵਿੱਚ ਕਈ ਮਿੰਟ ਲੱਗ ਸਕਦੇ ਹਨ ਅਤੇ ਡਿਸਕ ਦੀ ਕਾਫ਼ੀ ਜਗ੍ਹਾ ਵਰਤੀ ਜਾ ਸਕਦੀ ਹੈ। ਉਪਲਬਧਤਾ, ਮਾਡਲ ਦਾ ਆਕਾਰ ਅਤੇ ਅਨੁਕੂਲ ਹਾਰਡਵੇਅਰ ਬਦਲ ਸਕਦੇ ਹਨ, ਇਸ ਲਈ ਨਿਰਧਾਰਤ ਸੂਚੀ ਉੱਤੇ ਭਰੋਸਾ ਕਰਨ ਦੀ ਬਜਾਏ ਮੌਜੂਦਾ ਕੈਟਾਲਾਗ ਦੀ ਜਾਂਚ ਕਰੋ। [ਅੱਪਸਟ੍ਰੀਮ ਪ੍ਰੋਜੈਕਟ](https://github.com/microsoft/Foundry-Local) GPT-OSS, Qwen, DeepSeek, Mistral ਅਤੇ Phi ਸਮੇਤ ਮਾਡਲ ਪਰਿਵਾਰਾਂ ਬਾਰੇ ਜਾਣਕਾਰੀ ਦਿੰਦਾ ਹੈ; ਹਰ ਮਾਡਲ ਜਾਂ ਰੂਪ ਹਰ ਡਿਵਾਈਸ ਉੱਤੇ ਉਪਲਬਧ ਨਹੀਂ ਹੁੰਦਾ।

### ਅਭਿਆਸ 4: ਰੂਪਾਂ ਅਤੇ ਹਾਰਡਵੇਅਰ ਨੂੰ ਸਮਝੋ

ਇੱਕ **ਰੂਪ** ਕਿਸੇ ਖ਼ਾਸ ਰਨਟਾਈਮ ਜਾਂ ਡਿਵਾਈਸ ਲਈ ਤਿਆਰ ਕੀਤਾ ਮਾਡਲ ਹੁੰਦਾ ਹੈ। ਇੱਕ **ਐਗਜ਼ੀਕਿਊਸ਼ਨ ਪ੍ਰਦਾਤਾ** (EP) ਇਨਫਰੈਂਸ ਨੂੰ CPU, GPU ਜਾਂ NPU ਵਰਗੇ ਹਾਰਡਵੇਅਰ ਨਾਲ ਜੋੜਦਾ ਹੈ। ਉਪਨਾਮ SDK ਨੂੰ ਢੁਕਵਾਂ ਉਪਲਬਧ ਰੂਪ ਚੁਣਨ ਦਿੰਦਾ ਹੈ; ਇਹ ਕਿਸੇ ਖ਼ਾਸ ਡਿਵਾਈਸ ਜਾਂ ਹਰ ਸੰਰਚਨਾ ਵਿੱਚ ਸਭ ਤੋਂ ਵਧੀਆ ਕਾਰਗੁਜ਼ਾਰੀ ਦੀ ਗਾਰੰਟੀ ਨਹੀਂ ਦਿੰਦਾ।

ਚਲਾਓ `foundry model list --variants` ਅਤੇ `foundry model info <alias>` ਉਪਲਬਧ ਵਿਕਲਪਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਲਈ। SDK-ਵਿਸ਼ੇਸ਼ ਮੈਟਾਡੇਟਾ ਅਤੇ ਚੋਣ ਦੇ ਤਰੀਕਿਆਂ ਲਈ, ਇੰਸਟਾਲ ਕੀਤੇ ਸੰਸਕਰਣ ਦਾ ਹਵਾਲਾ ਵੇਖੋ।

ਡਾਊਨਲੋਡ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਮੈਟਾਡੇਟਾ ਮਾਡਲ ਦੇ ਕੰਮ, ਆਕਾਰ, ਲਾਇਸੈਂਸ ਅਤੇ ਉਪਲਬਧ ਰੂਪਾਂ ਦੀ ਤੁਲਨਾ ਕਰਨ ਵਿੱਚ ਮਦਦ ਕਰ ਸਕਦਾ ਹੈ। ਮੌਜੂਦਾ ਕੈਟਾਲਾਗ ਵਿੱਚ ਇਹ ਵੇਰਵੇ ਜਾਂਚੋ; ਚੈਟ ਲਈ ਢੁਕਵਾਂ ਮਾਡਲ ਲਾਜ਼ਮੀ ਨਹੀਂ ਕਿ ਬੋਲੀ ਦੀ ਲਿਖਤ ਬਣਾਉਣ ਜਾਂ ਟੂਲ ਕਾਲਿੰਗ ਲਈ ਵੀ ਢੁਕਵਾਂ ਹੋਵੇ।

ਮੌਜੂਦਾ [ਇਨਫਰੈਂਸ ਏਕੀਕਰਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਵਿੱਚ ਐਗਜ਼ੀਕਿਊਸ਼ਨ-ਪ੍ਰਦਾਤਾ ਰਜਿਸਟ੍ਰੇਸ਼ਨ ਸ਼ਾਮਲ ਹੈ। ਹਾਰਡਵੇਅਰ ਸਮਰਥਨ ਅਤੇ ਸੈੱਟਅੱਪ ਪਲੇਟਫਾਰਮ ਅਤੇ ਪੈਕੇਜ ਸੰਸਕਰਣ ਅਨੁਸਾਰ ਵੱਖਰੇ ਹੁੰਦੇ ਹਨ। ਵੱਖਰੇ WinML ਪੈਕੇਜ ਦੀ ਲੋੜ ਜਾਂ ਕਿਸੇ ਖ਼ਾਸ NPU ਪ੍ਰਦਾਤਾ ਦੀ ਮੌਜੂਦਗੀ ਨਾ ਮੰਨੋ: ਅਧਿਕਾਰਤ ਪ੍ਰੋਜੈਕਟ ਸੰਰਚਨਾ ਅਤੇ ਆਪਣੇ ਡਿਵਾਈਸ ਉੱਤੇ ਉਪਲਬਧ ਪ੍ਰਦਾਤਾਵਾਂ ਦੀ ਜਾਂਚ ਕਰੋ।

### ਅਭਿਆਸ 5: ਨੇਟਿਵ ਇਨਫਰੈਂਸ ਜਾਂ ਸਥਾਨਕ HTTP?

ਨੇਟਿਵ ਇਨਫਰੈਂਸ ਐਪਲੀਕੇਸ਼ਨ ਪ੍ਰਕਿਰਿਆ ਦੇ ਅੰਦਰ ਚੱਲਦਾ ਹੈ। ਜਦੋਂ ਸਿਰਫ਼ ਉਸ ਐਪਲੀਕੇਸ਼ਨ ਨੂੰ ਮਾਡਲ ਦੀ ਲੋੜ ਹੋਵੇ, ਤਾਂ ਇਹ ਸ਼ੁਰੂਆਤ ਕਰਨ ਲਈ ਲਾਭਦਾਇਕ ਹੈ। [ਨੇਟਿਵ ਚੈਟ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ਹਰ ਭਾਸ਼ਾ ਲਈ ਪੂਰੀਆਂ ਅਤੇ ਮੌਜੂਦਾ ਉਦਾਹਰਨਾਂ ਦਿੰਦੀ ਹੈ।

ਸਥਾਨਕ ਵੈੱਬ ਸੇਵਾ OpenAI-ਅਨੁਕੂਲ REST ਐਂਡਪੌਇੰਟ ਦਿੰਦੀ ਹੈ। ਜਦੋਂ ਕਿਸੇ OpenAI SDK ਜਾਂ ਹੋਰ HTTP ਕਲਾਇੰਟ ਨੂੰ ਮਾਡਲ ਨਾਲ ਸੰਪਰਕ ਕਰਨਾ ਹੋਵੇ ਤਾਂ ਇਸਦੀ ਵਰਤੋਂ ਕਰੋ। ਇਸਨੂੰ ਦਿੱਤਾ ਗਿਆ URL ਪੜ੍ਹਨ ਤੋਂ ਪਹਿਲਾਂ ਸੇਵਾ ਸ਼ੁਰੂ ਕਰੋ, ਅਤੇ ਭਾਗ 3 ਵਿੱਚ ਦਿਖਾਏ ਅਨੁਸਾਰ OpenAI ਕਲਾਇੰਟ ਲਈ `/v1` ਜੋੜੋ। ਗਤੀਸ਼ੀਲ ਤੌਰ ਉੱਤੇ ਦਿੱਤਾ ਗਿਆ ਪੋਰਟ ਇਹ ਮੰਨਣ ਤੋਂ ਬਚਾਉਂਦਾ ਹੈ ਕਿ ਕੋਈ ਨਿਰਧਾਰਤ ਪੋਰਟ ਖਾਲੀ ਹੈ।

> **ਨੋਟ:** JavaScript SDK 2.5.0 ਹੇਠਾਂ ਦਿੱਤੀ ਨੇਟਿਵ ਉਦਾਹਰਨ ਲਈ `ChatSession` ਵਰਤਦਾ ਹੈ। ਇਸਦਾ ਪੁਰਾਣਾ ਸਿੱਧਾ `ChatClient` ਪੁਰਾਣਾ ਕਰਾਰ ਦਿੱਤਾ ਗਿਆ ਹੈ ਅਤੇ ਇਸਦਾ ਜਵਾਬ ਫਾਰਮੈਟ ਵੱਖਰਾ ਹੈ। ਵੇਖੋ [ਨੇਟਿਵ ਚੈਟ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

ਨੇਟਿਵ ਸਟ੍ਰੀਮਿੰਗ ਅਤੇ SDK ਜੀਵਨ-ਚੱਕਰ ਦੀ ਜਾਂਚ ਇਕੱਠੇ ਅਜ਼ਮਾਓ। ਇਸ ਪੂਰੀ JavaScript 2.5.0 ਉਦਾਹਰਨ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਸੰਭਾਲੋ `native-lifecycle.mjs` ਵਿੱਚ `javascript` ਅਤੇ ਚਲਾਓ `node native-lifecycle.mjs`:

```javascript
import { ChatSession, FoundryLocalManager, Item, Request } from "foundry-local-sdk";

const manager = FoundryLocalManager.create({ appName: "NativeLifecycle" });
let model;
let session;
let loaded = false;
try {
  const catalog = manager.catalog;
  model = await catalog.getModel("phi-3.5-mini");
  console.log("Cached before:", (await catalog.getCachedModels()).map(m => m.id));
  if (!model.isCached) await model.download();
  await model.load();
  loaded = true;
  console.log("Loaded:", (await catalog.getLoadedModels()).map(m => m.id));
  session = new ChatSession(model);
  const request = new Request().addItem(Item.userMessage("What is the golden ratio?"));
  const stream = session.processStreamingRequest(request);
  for await (const item of stream) {
    if (item.type === "text" && item.textType === "default") process.stdout.write(item.text);
  }
  await stream.response;
  console.log();
  session.dispose();
  session = undefined;
  await model.unload();
  loaded = false;
  console.log("Loaded after unload:", (await catalog.getLoadedModels()).map(m => m.id));
  console.log("Cached after unload:", (await catalog.getCachedModels()).map(m => m.id));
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
```

**ਉਮੀਦਿਤ ਨਤੀਜਾ:** ਟੈਕਸਟ ਟੁਕੜਿਆਂ ਵਿੱਚ ਆਉਂਦਾ ਹੈ। ਅਨਲੋਡ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਇਹ ਮਾਡਲ ਇਸ ਮੈਨੇਜਰ ਵੱਲੋਂ ਲੋਡ ਕੀਤੇ ਮਾਡਲਾਂ ਵਿੱਚ ਨਹੀਂ ਦਿਖਾਈ ਦਿੰਦਾ, ਪਰ ਕੈਸ਼ ਵਿੱਚ ਰਹਿੰਦਾ ਹੈ। ਸੂਚੀਆਂ ਵਿੱਚ ਹੋਰ ਮਾਡਲ ਵੀ ਦਿਖਾਈ ਦੇ ਸਕਦੇ ਹਨ। ਇਹ ਉਦਾਹਰਨ ਵੈੱਬ ਸੇਵਾ ਸ਼ੁਰੂ ਨਹੀਂ ਕਰਦੀ। ਜੇ ਤੁਹਾਡੇ ਡਿਵਾਈਸ ਨੂੰ ਵਾਧੂ ਐਗਜ਼ੀਕਿਊਸ਼ਨ-ਪ੍ਰਦਾਤਾ ਸੈੱਟਅੱਪ ਦੀ ਲੋੜ ਹੈ, ਤਾਂ ਵੇਖੋ [ਅਧਿਕਾਰਤ ਏਕੀਕਰਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **ਸਮੱਸਿਆ ਨਿਵਾਰਣ:** ਮਾਡਲ ਦੇ ਸੰਦਰਭ ਕੈਸ਼ ਲਈ ਨੇਟਿਵ ਜਨਰੇਸ਼ਨ ਵਿੱਚ ਕਾਫ਼ੀ ਮੈਮੋਰੀ ਦੀ ਲੋੜ ਪੈ ਸਕਦੀ ਹੈ। ਜੇ ਮੈਮੋਰੀ ਅਲਾਟ ਕਰਨਾ ਅਸਫਲ ਹੋਵੇ, ਤਾਂ ਹੋਰ ਮੈਮੋਰੀ-ਵੱਧ ਵਰਤਣ ਵਾਲੀਆਂ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬੰਦ ਕਰੋ ਜਾਂ ਛੋਟਾ ਮਾਡਲ ਅਜ਼ਮਾਓ, ਜਿਵੇਂ ਕਿ `qwen2.5-0.5b`, ਉਪਨਾਮ ਬਦਲ ਕੇ। ਨਤੀਜੇ ਅਤੇ ਮੈਮੋਰੀ ਦੀਆਂ ਲੋੜਾਂ ਮਾਡਲ ਅਤੇ ਡਿਵਾਈਸ ਅਨੁਸਾਰ ਵੱਖਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ।

Python ਅਤੇ C# ਸਿੱਖਣ ਵਾਲੇ ਇਸ ਵਿੱਚ ਦਿੱਤੀਆਂ ਪੂਰੀਆਂ ਉਦਾਹਰਨਾਂ ਦੀ ਪਾਲਣਾ ਕਰ ਸਕਦੇ ਹਨ [ਨੇਟਿਵ ਚੈਟ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), ਫਿਰ ਨਤੀਜਿਆਂ ਦੀ ਤੁਲਨਾ ਭਾਗ 3 ਦੇ HTTP ਨਮੂਨੇ ਨਾਲ ਕਰ ਸਕਦੇ ਹਨ।

### ਅਭਿਆਸ 6: ਮਾਡਲ ਦੇ ਵਰਜਨਾਂ ਅਤੇ ਕੈਟਾਲਾਗ ਅੱਪਡੇਟਾਂ ਦੀ ਜਾਂਚ ਕਰੋ

ਉਪਲਬਧ ਮਾਡਲ ਕੈਟਾਲਾਗ ਸਮੇਂ ਦੇ ਨਾਲ ਬਦਲਦਾ ਰਹਿੰਦਾ ਹੈ। JavaScript 2.5.0 ਕੈਟਾਲਾਗ ਅਭਿਆਸ ਵਿੱਚ, ਇਹ ਪ੍ਰਾਪਤ ਕਰਨ ਤੋਂ ਬਾਅਦ ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਸ਼ਾਮਲ ਕਰੋ `model` ਚੁਣੇ ਹੋਏ ਵੇਰੀਐਂਟ ਦੀ ਕੈਟਾਲਾਗ ਦੇ ਸਭ ਤੋਂ ਨਵੇਂ ਮੇਲ ਖਾਂਦੇ ਵਰਜਨ ਨਾਲ ਤੁਲਨਾ ਕਰਨ ਲਈ:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:** ID ਮੇਲ ਖਾ ਸਕਦੇ ਹਨ ਜਾਂ ਵੱਖਰੇ ਹੋ ਸਕਦੇ ਹਨ। ਇਹ SDK ਦੇ ਕੈਟਾਲਾਗ ਮੈਟਾਡੇਟਾ ਦੀ ਜਾਂਚ ਕਰਦਾ ਹੈ; ਇਹ ਮਾਡਲ ਨੂੰ ਜ਼ਬਰਦਸਤੀ ਰਿਫ੍ਰੈਸ਼, ਡਾਊਨਲੋਡ, ਲੋਡ ਜਾਂ ਅੱਪਗ੍ਰੇਡ ਨਹੀਂ ਕਰਦਾ। ਕੋਈ ਵੱਖਰਾ ਵਰਜਨ ਚੁਣਨ ਤੋਂ ਪਹਿਲਾਂ ਵੇਰੀਐਂਟ, ਆਕਾਰ, ਲਾਇਸੰਸ ਅਤੇ ਹਾਰਡਵੇਅਰ ਅਨੁਕੂਲਤਾ ਦੀ ਜਾਂਚ ਕਰੋ। ਇਹ ਵਿਧੀ ਇੱਥੇ ਦਰਜ ਹੈ [ਵਰਜਨਬੱਧ ਕੈਟਾਲਾਗ ਸਰੋਤ](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

ਪੁਰਾਣੇ Python `refresh_catalog()`, `is_model_upgradeable()`, ਅਤੇ `upgrade_model()` ਉਦਾਹਰਨਾਂ ਇੱਕ ਪੁਰਾਤਨ API ਨਾਲ ਸਬੰਧਤ ਹਨ। ਕੋਈ ਸਪਸ਼ਟ ਰਿਫ੍ਰੈਸ਼ ਜਾਂ ਅੱਪਗ੍ਰੇਡ ਕਰਨ ਦੀ ਕੋਸ਼ਿਸ਼ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ ਇੰਸਟਾਲ ਕੀਤੇ ਵਰਜਨ ਦਾ [ਮੌਜੂਦਾ ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ਅਤੇ ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ ਵੇਖੋ; ਇਹ ਲੈਬ ਜਾਂਚੇ ਹੋਏ API ਤੋਂ ਬਿਨਾਂ ਕਿਸੇ ਸਮਾਨ ਜਨਤਕ ਕਾਰਵਾਈ ਦਾ ਦਾਅਵਾ ਨਹੀਂ ਕਰਦੀ।

### ਅਭਿਆਸ 7: ਤਰਕਸ਼ੀਲ ਮਾਡਲ ਦੀ ਤੁਲਨਾ ਕਰੋ

ਆਪਣੇ ਡਿਵਾਈਸ ਉੱਤੇ ਉਪਲਬਧ ਦੂਜਾ ਚੈਟ-ਮਾਡਲ ਉਪਨਾਮ ਅਜ਼ਮਾਓ। ਜੇ ਕੈਟਾਲਾਗ ਵਿੱਚ `phi-4-mini-reasoning` ਤੁਹਾਡੇ ਹਾਰਡਵੇਅਰ ਲਈ ਉਪਲਬਧ ਹੋਵੇ, ਤਾਂ ਉਸ ਦੀ ਤੁਲਨਾ ਉਸੇ ਗਣਿਤ ਦੇ ਸਵਾਲ ਨਾਲ ਕਿਸੇ ਹੋਰ ਉਪਲਬਧ ਚੈਟ ਮਾਡਲ ਨਾਲ ਕਰੋ। Microsoft ਦਾ [ਮਾਡਲ ਕਾਰਡ](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ਗਣਿਤਕ ਤਰਕ ਉੱਤੇ ਇਸ ਦੇ ਧਿਆਨ ਬਾਰੇ ਦੱਸਦਾ ਹੈ।

ਉਦਾਹਰਨ ਲਈ, `foundry model list`ਵਿੱਚ ਉਪਨਾਮਾਂ ਦੀ ਜਾਂਚ ਕਰਨ ਤੋਂ ਬਾਅਦ, ਹੇਠਾਂ ਦਿੱਤਾ ਕੋਡ ਵੱਖਰੇ ਤੌਰ 'ਤੇ ਚਲਾਓ:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**ਉਮੀਦ ਕੀਤਾ ਨਤੀਜਾ:** ਜਵਾਬਾਂ ਦੀ 391 ਨਾਲ ਤੁਲਨਾ ਕਰੋ ਅਤੇ ਜਵਾਬ ਦੇ ਸਮੇਂ ਤੇ ਆਉਟਪੁੱਟ ਦੀ ਲੰਬਾਈ ਨੂੰ ਵੇਖੋ। ਮਾਡਲ ਵੱਖਰੇ ਜਾਂ ਗਲਤ ਜਵਾਬ ਦੇ ਸਕਦੇ ਹਨ। ਤਰਕਸ਼ੀਲ ਮਾਡਲ ਵਿੱਚ ਮਾਡਲ-ਵਿਸ਼ੇਸ਼ ਮਾਰਕਰ ਹੋ ਸਕਦੇ ਹਨ; ਇਹ ਨਾ ਮੰਨੋ ਕਿ ਸਾਰੇ ਮਾਡਲ ਤਰਕ ਦਿਖਾਉਂਦੇ ਹਨ ਜਾਂ ਇੱਕੋ ਜਿਹੇ ਟੈਗ ਵਰਤਦੇ ਹਨ। ਜੇ ਤਰਕਸ਼ੀਲ ਉਪਨਾਮ ਉਪਲਬਧ ਨਾ ਹੋਵੇ, ਤਾਂ ਇਸ ਦੀ ਬਜਾਏ ਦੋ ਉਪਲਬਧ ਚੈਟ ਮਾਡਲਾਂ ਦੀ ਤੁਲਨਾ ਕਰੋ।

ਜੇ ਮਾਡਲ ਨਾ ਮਿਲੇ ਜਾਂ ਲੋਡ ਨਾ ਹੋਵੇ, ਤਾਂ ਕੈਟਾਲਾਗ ਦੀ ਸੂਚੀ ਮੁੜ ਵੇਖੋ ਅਤੇ ਅਨੁਕੂਲ ਵੇਰੀਐਂਟ ਅਜ਼ਮਾਓ। [CLI ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ਹਾਰਡਵੇਅਰ ਸੈਟਿੰਗਾਂ ਬਦਲਣ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣੇ ਇੰਸਟਾਲ ਕੀਤੇ ਵਰਜਨ ਲਈ SDK ਹਵਾਲਾ ਵੀ ਵੇਖੋ।

---

## ਮੁੱਖ ਸਿੱਖਿਆਵਾਂ

| ਧਾਰਨਾ | ਤੁਸੀਂ ਕੀ ਸਿੱਖਿਆ |
|---------|------------------|
| ਕੈਟਾਲਾਗ ਅਤੇ ਕੈਸ਼ | ਉਪਲਬਧ ਮਾਡਲਾਂ ਅਤੇ ਡਾਊਨਲੋਡ ਕੀਤੇ ਮਾਡਲਾਂ ਦੀਆਂ ਸੂਚੀਆਂ ਵੱਖਰੀਆਂ ਹੁੰਦੀਆਂ ਹਨ। |
| ਜੀਵਨ ਚੱਕਰ | ਖੋਜੋ → ਡਾਊਨਲੋਡ ਕਰੋ → ਲੋਡ ਕਰੋ → ਵਰਤੋ → ਅਨਲੋਡ ਕਰੋ। |
| ਉਪਨਾਮ | ਛੋਟੇ ਨਾਂ ਉਪਲਬਧ ਹਾਰਡਵੇਅਰ ਲਈ ਢੁੱਕਵਾਂ ਵੇਰੀਐਂਟ ਚੁਣਨ ਵਿੱਚ ਮਦਦ ਕਰਦੇ ਹਨ। |
| ਨੇਟਿਵ ਅਤੇ REST | ਇਨ-ਪ੍ਰੋਸੈਸ ਇਨਫਰੈਂਸ ਲਈ ਵੈੱਬ ਸੇਵਾ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ; OpenAI-ਅਨੁਕੂਲ ਕਲਾਇੰਟ ਵਿਕਲਪਿਕ ਸਥਾਨਕ ਐਂਡਪੌਇੰਟ ਵਰਤਦੇ ਹਨ। |
| ਵਰਜਨ | SDK ਦੀਆਂ ਵੱਖ-ਵੱਖ ਪੀੜ੍ਹੀਆਂ ਵਿੱਚ ਵੱਖਰੇ API ਹੁੰਦੇ ਹਨ; ਆਪਣੇ ਇੰਸਟਾਲ ਕੀਤੇ ਪੈਕੇਜ ਨਾਲ ਮੇਲ ਖਾਂਦੀਆਂ ਉਦਾਹਰਨਾਂ ਵਰਤੋ। |

## ਸਰੋਤ

- [ਮੌਜੂਦਾ SDK ਹਵਾਲਾ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK ਮਾਈਗ੍ਰੇਸ਼ਨ ਗਾਈਡ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [ਇਨਫਰੈਂਸ SDK ਏਕੀਕਰਨ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [ਨੇਟਿਵ ਚੈਟ ਕੰਪਲੀਸ਼ਨ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ਅਗਲੇ ਕਦਮ

ਅੱਗੇ ਜਾਰੀ ਰੱਖੋ [ਭਾਗ 3: OpenAI ਨਾਲ SDK ਦੀ ਵਰਤੋਂ](part3-sdk-and-apis.md) OpenAI ਕਲਾਇੰਟ ਨੂੰ ਸਥਾਨਕ ਮਾਡਲ ਨਾਲ ਜੋੜਨ ਲਈ।

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->