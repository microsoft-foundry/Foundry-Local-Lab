![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ಭಾಗ 2: Foundry Local SDK ಆಳವಾದ ಪರಿಚಯ

> **ಉದ್ದೇಶ:** ಸ್ಥಳೀಯ ಮಾದರಿಗಳನ್ನು ಕಂಡುಹಿಡಿಯಲು ಮತ್ತು ನಿರ್ವಹಿಸಲು Foundry Local SDK ಬಳಸಿ, ಸ್ಥಳೀಯ ವೆಬ್ ಸೇವೆಯನ್ನು ಯಾವಾಗ ಬಳಸಬೇಕು ಎಂಬುದನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ.

## ಅವಲೋಕನ

ಭಾಗ 1ರಲ್ಲಿ ನೀವು Foundry Local ಕಮಾಂಡ್-ಲೈನ್ ಇಂಟರ್ಫೇಸ್ (CLI) ಬಳಸಿ ಮಾದರಿಗಳನ್ನು ಅನ್ವೇಷಿಸಿದ್ದೀರಿ. ಈಗ ಸಾಫ್ಟ್‌ವೇರ್ ಡೆವಲಪ್‌ಮೆಂಟ್ ಕಿಟ್ ಬಳಸಿ ಅಪ್ಲಿಕೇಶನ್‌ನಿಂದಲೂ ಅದೇ ಕೆಲಸ ಮಾಡಬಹುದು (SDK). SDK ಅನ್ನು ನಿಮ್ಮ ಅಪ್ಲಿಕೇಶನ್ ಮಾದರಿಯನ್ನು ಸಿದ್ಧಪಡಿಸುವ ಭಾಗವೆಂದು ಪರಿಗಣಿಸಿ; ನಂತರ ನಿಮ್ಮ ಚಾಟ್ ಕೋಡ್ ಅದನ್ನು ಪ್ರಶ್ನೆಗಳಿಗೆ ಉತ್ತರಿಸಲು ಬಳಸಬಹುದು.

Python, JavaScript ಅಥವಾ C ಯಲ್ಲಿ ಮಾದರಿಯ ಜೀವನಚಕ್ರವನ್ನು ಅನ್ವೇಷಿಸಿ#. ಒಂದು ಭಾಷೆಯನ್ನು ಆಯ್ಕೆಮಾಡಿ ಮತ್ತು ನಿಮ್ಮ ಸ್ವಂತ ವೇಗದಲ್ಲಿ ಅಭ್ಯಾಸಗಳನ್ನು ಮಾಡಿ. ಸಂಪೂರ್ಣ APIಗೆ ಅಧಿಕೃತ ಉಲ್ಲೇಖವೆಂದರೆ [ಪ್ರಸ್ತುತ SDK ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) .

## ಕಲಿಕೆಯ ಉದ್ದೇಶಗಳು

ಈ ಪ್ರಯೋಗಾಲಯದ ಅಂತ್ಯಕ್ಕೆ ನೀವು ಇವುಗಳನ್ನು ಮಾಡಲು ಸಾಧ್ಯವಾಗುತ್ತದೆ:

- CLI ಮತ್ತು SDK ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ವಿವರಿಸಿ.
- ಮ್ಯಾನೇಜರ್ ಅನ್ನು ಪ್ರಾರಂಭಿಸಿ ಅದರ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಮಾದರಿಗಳನ್ನು ಹುಡುಕಿ.
- ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುವುದು, ಲೋಡ್ ಮಾಡುವುದು ಮತ್ತು ಅನ್‌ಲೋಡ್ ಮಾಡುವುದರ ನಡುವಿನ ವ್ಯತ್ಯಾಸವನ್ನು ವಿವರಿಸಿ.
- ಅಲಿಯಾಸ್‌ಗಳು, ಹಾರ್ಡ್‌ವೇರ್ ರೂಪಾಂತರಗಳು ಮತ್ತು ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್‌ಗಳನ್ನು ವಿವರಿಸಿ.
- ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್ ಮತ್ತು ಐಚ್ಛಿಕ ಸ್ಥಳೀಯ ವೆಬ್ ಸೇವೆಯ ನಡುವೆ ಆಯ್ಕೆಮಾಡಿ.

---

## ಪೂರ್ವಾಪೇಕ್ಷಿತಗಳು

ಪೂರ್ಣಗೊಳಿಸಿ [ಭಾಗ 1](part1-getting-started.md). ಕಾರ್ಯಾಗಾರದ ಉದಾಹರಣೆಗಳಿಗೆ Python 3.11–3.14, Node.js 22 ಅಥವಾ ಅದಕ್ಕಿಂತ ನಂತರದ ಆವೃತ್ತಿ, ಅಥವಾ .NET 10 SDK ಬಳಸಿ. ನಂತರದ ಅಭ್ಯಾಸಗಳಲ್ಲಿ ಬಳಸುವ Agent Framework ಅವಲಂಬನೆಯನ್ನೂ Python ಆವೃತ್ತಿಗಳ ವ್ಯಾಪ್ತಿ ಪರಿಗಣಿಸುತ್ತದೆ.

ಕ್ಯಾಟಲಾಗ್ ಅನ್ವೇಷಿಸಲು CLI ಉಪಯುಕ್ತವಾಗಿದೆ, ಆದರೆ ಪ್ರಸ್ತುತ SDKಗೆ ಅಪ್ಲಿಕೇಶನ್‌ನ ಅಂತಿಮ ಬಳಕೆದಾರರ ಸಾಧನದಲ್ಲಿ CLI ಅಗತ್ಯವಿಲ್ಲ. ಆರಂಭಿಕ ಪ್ಯಾಕೇಜ್, ಮಾದರಿ ಮತ್ತು ಅಗತ್ಯವಿದ್ದಲ್ಲಿ ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್ ಡೌನ್‌ಲೋಡ್‌ಗಳಿಗೆ ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕ ಬೇಕಾಗುತ್ತದೆ.

> **ಗಮನಿಸಿ:** ಕಾರ್ಯಾಗಾರದ C# ಪ್ರಾಜೆಕ್ಟ್ .NET 10 ಅನ್ನು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿದೆ; ಇದು ದೀರ್ಘಾವಧಿಯ ಬೆಂಬಲ ಆವೃತ್ತಿಯಾಗಿದೆ. .NET 9ರ ಬೆಂಬಲವು 2026ರ ನವೆಂಬರ್ 10ರಂದು ಕೊನೆಗೊಂಡಿದೆ; ನೋಡಿ [.NET ಜೀವನಚಕ್ರ](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

---

## ಪರಿಕಲ್ಪನೆ: SDK ಮತ್ತು CLI

ಎರಡೂ ಉಪಕರಣಗಳು ಸ್ಥಳೀಯ ಮಾದರಿಗಳನ್ನು ನಿರ್ವಹಿಸುತ್ತವೆ, ಆದರೆ ಬೇರೆಬೇರೆ ಅಗತ್ಯಗಳಿಗೆ ಸೇವೆ ಸಲ್ಲಿಸುತ್ತವೆ. ಸಂವಾದಾತ್ಮಕವಾಗಿ ಬಳಸಲು CLI ಬಳಸಿ; ನಿಮ್ಮ ಪ್ರೋಗ್ರಾಂ ಮಾದರಿಗಳನ್ನು ತಾನೇ ನಿರ್ವಹಿಸಬೇಕಾದಾಗ SDK ಬಳಸಿ.

| ಕಾರ್ಯ | CLI | SDK |
|------|-----|-----|
| ಮಾದರಿಗಳನ್ನು ಹುಡುಕಿ | `foundry model list` | ಮ್ಯಾನೇಜರ್‌ನ ಕ್ಯಾಟಲಾಗ್ ಅನ್ನು ವೀಕ್ಷಿಸಿ |
| ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ | `foundry model download <alias>` | ಮಾದರಿ ಆಬ್ಜೆಕ್ಟ್ ಮೂಲಕ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ |
| ಸರ್ವರ್ ಅನ್ನು ಪರಿಶೀಲಿಸಿ | `foundry server status` | ಐಚ್ಛಿಕ ವೆಬ್ ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿ ಅದರ URLಗಳನ್ನು ಓದಿ |
| ಇನ್‌ಫರೆನ್ಸ್ ಚಲಾಯಿಸಿ | CLI ಕಮಾಂಡ್‌ಗಳು | ಸ್ಥಳೀಯ ಇನ್-ಪ್ರೊಸೆಸ್ ಇನ್‌ಫರೆನ್ಸ್ ಅಥವಾ OpenAI-ಹೊಂದಾಣಿಕೆಯ ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ |

ದಿ **ನಿಯಂತ್ರಣ ಸಮತಲ** ಮಾದರಿಯನ್ನು ಸಿದ್ಧಪಡಿಸುತ್ತದೆ: ಅದು ಮಾದರಿಯನ್ನು ಕಂಡುಹಿಡಿಯುತ್ತದೆ, ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ, ಲೋಡ್ ಮಾಡುತ್ತದೆ ಮತ್ತು ಅನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ. ದಿ **ಡೇಟಾ ಸಮತಲ** ಇನ್‌ಫರೆನ್ಸ್ ನಿರ್ವಹಿಸುತ್ತದೆ: ಪ್ರಾಂಪ್ಟ್ ಕಳುಹಿಸಿ ರಚಿಸಲಾದ ಪ್ರತಿಕ್ರಿಯೆಯನ್ನು ಸ್ವೀಕರಿಸುತ್ತದೆ. ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್‌ಗೆ HTTP ಸರ್ವರ್ ಅಗತ್ಯವಿಲ್ಲ; ಬಾಹ್ಯ ಇನ್‌ಫರೆನ್ಸ್ SDK ಐಚ್ಛಿಕ ಸ್ಥಳೀಯ ವೆಬ್ ಸೇವೆಯನ್ನು ಬಳಸುತ್ತದೆ.

---

## ಪ್ರಯೋಗಾಲಯದ ಅಭ್ಯಾಸಗಳು

### ಅಭ್ಯಾಸ 1: SDK ಸ್ಥಾಪಿಸಿ

ವಿಭಿನ್ನ SDK ತಲೆಮಾರುಗಳ ಕೋಡ್ ಅನ್ನು ಒಟ್ಟುಗೂಡಿಸುವ ಬದಲು, ಕಾರ್ಯಾಗಾರದ ಪ್ರಾಜೆಕ್ಟ್‌ನ ಅವಲಂಬನೆಗಳ ಫೈಲ್ ಬಳಸಿ. ನಿಜವಾಗಿ ಸ್ಥಾಪಿಸಲಾದ ಆವೃತ್ತಿಗಳನ್ನು ತಿಳಿಯಲು ನಿಮ್ಮ ಚೆಕ್‌ಔಟ್‌ನಲ್ಲಿರುವ ಫೈಲ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

<details>
<summary><h3>🐍 Python</h3></summary>

ರೆಪೊಸಿಟರಿಯ ಮೂಲದಿಂದ ವರ್ಚುವಲ್ ಪರಿಸರವನ್ನು ರಚಿಸಿ ಸಕ್ರಿಯಗೊಳಿಸಿ:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ಅಥವಾ Linuxನಲ್ಲಿ, ಇದನ್ನು ಬಳಸಿ:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

ಪ್ರಸ್ತುತ ಪ್ಯಾಕೇಜ್ `foundry-local-sdk`ಆಗಿ ಆಮದು ಮಾಡಿಕೊಳ್ಳಲಾಗುತ್ತದೆ `foundry_local_sdk`. ಹಳೆಯ `foundry_local` ಆಮದು ಮತ್ತು ಕನ್ಸ್ಟ್ರಕ್ಟರ್ ಬೂಟ್‌ಸ್ಟ್ರ್ಯಾಪ್ ಲೆಗಸಿ SDKಗೆ ಸೇರಿವೆ; ನೋಡಿ [ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

```bash
cd javascript
npm install
```

ಕಾರ್ಯಾಗಾರದ `package.json` ನಿರ್ದಿಷ್ಟಪಡಿಸಿದೆ `foundry-local-sdk` 2.5.0. v2 JavaScript ಮೂಲವು ಇಲ್ಲಿದೆ [`sdk_v2/js`](https://github.com/microsoft/Foundry-Local/tree/v2.5.0/sdk_v2/js); ಹಳೆಯ `sdk/js` ಡೈರೆಕ್ಟರಿಯು ಲೆಗಸಿ ಅನುಷ್ಠಾನವನ್ನು ವಿವರಿಸುತ್ತದೆ. ಬೇರೆಬೇರೆ ಪ್ರಮುಖ ಪ್ಯಾಕೇಜ್ ಆವೃತ್ತಿಗಳ ಉದಾಹರಣೆಗಳನ್ನು ಬೆರೆಸಬೇಡಿ.

</details>

<details>
<summary><h3>💜 C#</h3></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

ಹೊಸ ಪ್ರಾಜೆಕ್ಟ್‌ಗಾಗಿ, [ಪ್ರಸ್ತುತ SDK ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ಇದನ್ನು ಬಳಸುತ್ತದೆ `Microsoft.AI.Foundry.Local`. ಇದರ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್-ನಿರ್ದಿಷ್ಟ ಪ್ರಾಜೆಕ್ಟ್ ಸೆಟ್ಟಿಂಗ್‌ಗಳು, ರನ್‌ಟೈಮ್ ಐಡೆಂಟಿಫೈಯರ್ ಮತ್ತು ಐಚ್ಛಿಕ Linux GPU ಅವಲಂಬನೆಗಳು ಮುಖ್ಯ: ಆ ಉಲ್ಲೇಖ ಮತ್ತು [ಅಧಿಕೃತ ವೆಬ್-ಸರ್ವರ್ ಪ್ರಾಜೆಕ್ಟ್](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server)ಅನುಸರಿಸಿ; ಹಳೆಯ WinML ಪ್ಯಾಕೇಜ್ ವ್ಯಾಪ್ತಿಯನ್ನು ನಕಲಿಸಬೇಡಿ. ದಿ [NuGet ಪ್ಯಾಕೇಜ್ ಪುಟ](https://www.nuget.org/packages/Microsoft.AI.Foundry.Local) ಪ್ರಕಟಿತ ಆವೃತ್ತಿಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.

> **ಗಮನಿಸಿ:** ಅಧಿಕೃತ ಮಾದರಿ ಪ್ರಾಜೆಕ್ಟ್ ಕಾನ್ಫಿಗರೇಶನ್ ಸ್ವತಃ .NET 9 ಅನ್ನು ಗುರಿಯಾಗಿಸಿಕೊಂಡಿರಬಹುದು. ಹೊಸ ಪ್ರಾಜೆಕ್ಟ್ ಆಗಿ ಬಳಸುವ ಮೊದಲು ಅದರ ಗುರಿ ಆವೃತ್ತಿಯನ್ನು ಪರಿಶೀಲಿಸಿ, ಬೆಂಬಲಿತ ಫ್ರೇಮ್‌ವರ್ಕ್‌ಗೆ ಹೊಂದಿಸಿ; ನಿಮ್ಮ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್‌ನಲ್ಲಿ ಫಲಿತಾಂಶವನ್ನು ದೃಢೀಕರಿಸಿ.

</details>

### ಅಭ್ಯಾಸ 2: ಕ್ಯಾಟಲಾಗ್ ಅನ್ವೇಷಿಸಿ

ಒಂದು **ಕ್ಯಾಟಲಾಗ್** SDKಗೆ ಲಭ್ಯವಿರುವ ಮಾದರಿಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ; ಪ್ರತಿಯೊಂದು ಮಾದರಿಯೂ ಡೌನ್‌ಲೋಡ್ ಆಗಿದೆ ಎಂದರ್ಥವಲ್ಲ. ನಿಮ್ಮ ಭಾಷೆಗಾಗಿ ಇರುವ ಸಂಕ್ಷಿಪ್ತ ತ್ವರಿತ ಪ್ರಾರಂಭವನ್ನು ಇಲ್ಲಿ ನೋಡಿ [ಪ್ರಸ್ತುತ SDK ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current#quickstart). ಇದು ಮ್ಯಾನೇಜರ್ ರಚಿಸಿ, ಮಾದರಿಯನ್ನು ಲೋಡ್ ಮಾಡದೆ ಮಾದರಿಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ.

| ಭಾಷೆ | ಪ್ರಾರಂಭಿಸುವಿಕೆ ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ |
|----------|------------------------------|
| Python | `FoundryLocalManager.initialize(Configuration(app_name="app-name"))`ನಂತರ `FoundryLocalManager.instance.catalog.list_models()` |
| JavaScript | `const manager = FoundryLocalManager.create({ appName: "app-name" })`ನಂತರ `await manager.catalog.getModels()` |
| C# | `CreateAsync(config, logger)`ನಂತರ `FoundryLocalManager.Instance.GetCatalogAsync()` ಮತ್ತು `ListModelsAsync()` |

Python ಸಿಂಗಲ್‌ಟನ್ ಪ್ರವೇಶವು ಪ್ರಸ್ತುತ Python APIಯ ಭಾಗವಾಗಿದೆ. JavaScript 2.5.0ನಲ್ಲಿ, ಹೀಗೆ ಹಿಂತಿರುಗಿಸಲಾದ ಮ್ಯಾನೇಜರ್ ಬಳಸಿ `create()` ಮತ್ತು ಮುಗಿದಾಗ ಅದನ್ನು ವಿಲೇವಾರಿ ಮಾಡಿ.

<details>
<summary><h3>🐍 Python</h3></summary>

ಈ ಉದಾಹರಣೆಯನ್ನು ಹೀಗೆ ಉಳಿಸಿ `inspect_catalog.py` ಇಲ್ಲಿ `python`ನಂತರ ಚಲಾಯಿಸಿ `python inspect_catalog.py` ಆ ಡೈರೆಕ್ಟರಿಯಿಂದ:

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

**ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:** ಎಣಿಕೆ ಮತ್ತು ಗರಿಷ್ಠ ಹತ್ತು ಅಲಿಯಾಸ್‌ಗಳು ಕಾಣಿಸುತ್ತವೆ. ಈ ಪಟ್ಟಿ ಮಾಡುವಾಗ ಯಾವುದೇ ಮಾದರಿ ಡೌನ್‌ಲೋಡ್ ಆಗುವುದಿಲ್ಲ. ಪಟ್ಟಿ ಮಾಡುವಿಕೆ ವಿಫಲವಾದರೂ ಮ್ಯಾನೇಜರ್ ಮುಚ್ಚಲ್ಪಡುತ್ತದೆ.

</details>

<details>
<summary><h3>📘 JavaScript</h3></summary>

ಕಾರ್ಯಾಗಾರದ ಅವಲಂಬನೆಗಳನ್ನು ಸ್ಥಾಪಿಸಿದ ನಂತರ ಈ ಸಂಪೂರ್ಣ JavaScript 2.5.0 ಉದಾಹರಣೆಯನ್ನು ಪ್ರಯತ್ನಿಸಿ. ಇದನ್ನು ಹೀಗೆ ಉಳಿಸಿ `inspect-catalog.mjs` ಇಲ್ಲಿ `javascript`ನಂತರ ಚಲಾಯಿಸಿ `node inspect-catalog.mjs`:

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

**ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:** ಅಲಿಯಾಸ್‌ಗಳ ಸಂಖ್ಯೆ, ಆಯ್ಕೆಮಾಡಿದ ID ಮತ್ತು ಆ ಅಲಿಯಾಸ್‌ನ ರೂಪಾಂತರಗಳ IDಗಳು ಹಾಗೂ ಲಭ್ಯ ಮೆಟಾಡೇಟಾ ಕಾಣಿಸುತ್ತವೆ. ಸಂಖ್ಯೆ ಮತ್ತು ಕ್ಷೇತ್ರಗಳು ಸಾಧನ ಹಾಗೂ ಕ್ಯಾಟಲಾಗ್‌ಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗುತ್ತವೆ. ಆ ಅಲಿಯಾಸ್ ಇಲ್ಲದಿದ್ದರೆ, ಇಲ್ಲಿಂದ ಒಂದನ್ನು ಆಯ್ಕೆಮಾಡಿ `foundry model list`. ಕ್ಯಾಟಲಾಗ್ ಪರಿಶೀಲಿಸುವುದರಿಂದ ಮಾದರಿ ಡೌನ್‌ಲೋಡ್ ಆಗುವುದಿಲ್ಲ. ಈ ಉದಾಹರಣೆಯು [ಆವೃತ್ತಿ-ನಿರ್ದಿಷ್ಟ JavaScript ಮಾದರಿ API](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/imodel.ts) ಮತ್ತು [ಮೆಟಾಡೇಟಾ ಪ್ರಕಾರಗಳನ್ನು](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/types.ts).

</details>

<details>
<summary><h3>💜 C#</h3></summary>

ನಲ್ಲಿ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs), ಕೆಳಗಿನದನ್ನು ತಕ್ಷಣವೇ ಸೇರಿಸಿ `var catalog = await manager.GetCatalogAsync(default);`:

```csharp
var models = await catalog.ListModelsAsync(default);
Console.WriteLine($"Available aliases: {models.Count}");
foreach (var entry in models.Take(10))
    Console.WriteLine(entry.Alias);
```

ಇದನ್ನು ಚಲಾಯಿಸಿ `dotnet run chat` ಇಂದ `csharp`. **ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:** ಮಾದರಿಯನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ ಲೋಡ್ ಮಾಡಲು ಮಾದರಿ ಮುಂದುವರಿಯುವ ಮೊದಲು ಎಣಿಕೆ ಮತ್ತು ಗರಿಷ್ಠ ಹತ್ತು ಅಲಿಯಾಸ್‌ಗಳು ಕಾಣಿಸುತ್ತವೆ. ಈ ತುಣುಕು ಈಗಿರುವ ವಿಧಾನಕ್ಕೆ ಸೇರಿಸುವುದಾಗಿದೆ, ಸ್ವತಂತ್ರ ಪ್ರೋಗ್ರಾಂ ಅಲ್ಲ.

</details>

ಟ್ರ್ಯಾಕ್‌ಗಳಾದ್ಯಂತ ಮೆಟಾಡೇಟಾವನ್ನು ಪರಿಶೀಲಿಸಲು, ಬಳಸಿ `foundry model info phi-3.5-mini` ಮತ್ತು `foundry model list --variants` ಹಳೆಯದರಿಂದ ಬಂದ ಕ್ಷೇತ್ರಗಳನ್ನು ಅವಲಂಬಿಸದೆ `FoundryModelInfo` API.

### ಅಭ್ಯಾಸ 3: ಡೌನ್‌ಲೋಡ್, ಲೋಡ್ ಮತ್ತು ಅನ್‌ಲೋಡ್

ಈಗ ಮಾದರಿಯ ಪ್ರಯಾಣವನ್ನು ಅನುಸರಿಸಿ. ಒಂದು **ಕ್ಯಾಶ್** ಎಂಬುದು ಡಿಸ್ಕ್‌ನಲ್ಲಿನ ಸಂಗ್ರಹಣೆ; ಲೋಡ್ ಮಾಡುವುದರಿಂದ ಆಯ್ದ ಮಾದರಿಯು ಇನ್‌ಫರೆನ್ಸ್‌ಗಾಗಿ ರನ್‌ಟೈಮ್‌ಗೆ ಸೇರುತ್ತದೆ. ಅನ್‌ಲೋಡ್ ಮಾಡುವುದರಿಂದ ಅದು ಮೆಮೊರಿಯಿಂದ ಬಿಡುಗಡೆಯಾಗುತ್ತದೆ, ಆದರೆ ಕ್ಯಾಶ್‌ನಲ್ಲಿರುವ ಡೌನ್‌ಲೋಡ್ ಅಳಿಯುವುದಿಲ್ಲ.

1. ಇಲ್ಲಿಂದ ಒಂದು ಅಲಿಯಾಸ್ ಆಯ್ಕೆಮಾಡಿ `foundry model list` ಅಥವಾ SDK ಕ್ಯಾಟಲಾಗ್‌ನಿಂದ. ಒಂದು **ಅಲಿಯಾಸ್** ಎಂದರೆ ಇದರಂತಹ ಸಂಕ್ಷಿಪ್ತ ಹೆಸರು `phi-4-mini`, `phi-3.5-mini`, ಅಥವಾ `qwen2.5-0.5b`.
2. ಇದನ್ನು ಬಳಸಿ ಮಾದರಿ ಆಬ್ಜೆಕ್ಟ್ ಪಡೆಯಿರಿ `manager.catalog.get_model(alias)` Pythonನಲ್ಲಿ, `await manager.catalog.getModel(alias)` JavaScriptನಲ್ಲಿ, ಅಥವಾ `await catalog.GetModelAsync(alias)` Cನಲ್ಲಿ#.
3. ಹುಡುಕಾಟ ಯಶಸ್ವಿಯಾಗಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ. ಅಗತ್ಯವಿದ್ದರೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ, ನಂತರ ಲೋಡ್ ಮಾಡಿ. ಬಳಸಿದ ಬಳಿಕ ಅದನ್ನು ಅನ್‌ಲೋಡ್ ಮಾಡಿ ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸ್ವಚ್ಛಗೊಳಿಸಿ.

ಸಂಪೂರ್ಣ ಚಾಟ್ ಉದಾಹರಣೆಗಾಗಿ, ಹೊಂದಾಣಿಕೆಯ ಕಾರ್ಯಾಗಾರ ಮಾದರಿಯನ್ನು ಓದಿ: [`python/foundry-local.py`](../../../python/foundry-local.py), [`javascript/foundry-local.mjs`](../../../javascript/foundry-local.mjs), ಅಥವಾ [`csharp/BasicChat.cs`](../../../csharp/BasicChat.cs). ಭಾಗ 3 ಅದನ್ನು ಚಲಾಯಿಸುವ ಹಂತಗಳನ್ನು ತೋರಿಸುತ್ತದೆ. ಸ್ವಚ್ಛಗೊಳಿಸಲು Python ಮತ್ತು JavaScript ಮಾದರಿಗಳು `finally` ಬಳಸುತ್ತವೆ; C# ಮಾದರಿಯು ಸಾಮಾನ್ಯ ಮಾರ್ಗದಲ್ಲಿ ಅನ್‌ಲೋಡ್ ಮಾಡುತ್ತದೆ, ಆದ್ದರಿಂದ ಅದನ್ನು ಹೊಂದಿಸುವಾಗ ದೋಷ-ಸುರಕ್ಷಿತ ಸ್ವಚ್ಛಗೊಳಿಸುವಿಕೆಯನ್ನು ಸೇರಿಸಿ.

| ಹಂತ | Python | JavaScript | C# |
|------|--------|------------|----|
| ಡೌನ್‌ಲೋಡ್ | `model.download()` | `await model.download()` | `await model.DownloadAsync()` |
| ಲೋಡ್ | `model.load()` | `await model.load()` | `await model.LoadAsync()` |
| ಅನ್‌ಲೋಡ್ | `model.unload()` | `await model.unload()` | `await model.UnloadAsync()` |

ಇವು ಹಂತ 2ರಲ್ಲಿ ಪಡೆದ ಮಾದರಿಯ ಮೇಲಿನ ಪ್ರತ್ಯೇಕ ಕಾರ್ಯಾಚರಣೆಗಳಾಗಿವೆ; ಸ್ವತಂತ್ರ ಪ್ರೋಗ್ರಾಂಗಳಲ್ಲ. ಅನ್‌ಲೋಡ್ ಮಾಡಿದ ನಂತರವೂ ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಪ್ರತಿಯು ಕ್ಯಾಶ್‌ನಲ್ಲಿ ಉಳಿಯುತ್ತದೆ, ಆದ್ದರಿಂದ ಮುಂದಿನ ಬಾರಿ ಅದನ್ನು ಮರುಬಳಕೆ ಮಾಡಬಹುದು.

ಮೊದಲು CLI ಬಳಸಿ ಸಂಪೂರ್ಣ ಜೀವನಚಕ್ರವನ್ನು ಪ್ರಯತ್ನಿಸಿ; ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ ಅಲಿಯಾಸ್ ಬದಲಾಯಿಸಿ:

```bash
foundry model download phi-3.5-mini
foundry cache list
foundry model load phi-3.5-mini
foundry model list --loaded
foundry model unload phi-3.5-mini
foundry cache list
```

**ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:** ಅನ್‌ಲೋಡ್ ಮಾಡಿದ ಬಳಿಕವೂ ಕ್ಯಾಶ್‌ನಲ್ಲಿರುವ ಮಾದರಿ ಪಟ್ಟಿಯಲ್ಲಿ ಉಳಿಯುತ್ತದೆ. ಮೊದಲ ಡೌನ್‌ಲೋಡ್‌ಗೆ ಸಮಯ ಹಿಡಿಯಬಹುದು. ಈ ಕಮಾಂಡ್‌ಗಳು CLIಯ ಡೀಮನ್ ಅನ್ನು ನಿರ್ವಹಿಸುತ್ತವೆ; SDK ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ತಮ್ಮದೇ ಇನ್-ಪ್ರೊಸೆಸ್ ರನ್‌ಟೈಮ್ ಅನ್ನು ನಿರ್ವಹಿಸುತ್ತವೆ ಮತ್ತು ಬೇರೆ ಕಾನ್ಫಿಗರೇಶನ್ ಅಥವಾ ಕ್ಯಾಶ್ ಸ್ಥಳಗಳನ್ನು ಹೊಂದಿರಬಹುದು. ಡೀಮನ್‌ನ ಲೋಡ್ ಮಾಡಲಾದ ಮಾದರಿಗಳ ಪಟ್ಟಿಯೇ SDK ಅಪ್ಲಿಕೇಶನ್‌ನ ಲೋಡ್ ಮಾಡಲಾದ ಮಾದರಿಗಳ ಪಟ್ಟಿಯೆಂದು ಭಾವಿಸಬೇಡಿ. ನೋಡಿ [CLI ಉಲ್ಲೇಖ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli).

ಅದೇ ಜೀವನಚಕ್ರವನ್ನು SDKಯಿಂದ ನೋಡಲು, ಕೆಳಗಿನ ಅಭ್ಯಾಸ 5ರ ಸಂಪೂರ್ಣ JavaScript ಉದಾಹರಣೆಯನ್ನು ಬಳಸಿ. ಕಾರ್ಯಾಚರಣೆಯ ಮೊದಲು ಮತ್ತು ನಂತರ, ಅದು ತನ್ನದೇ ಮ್ಯಾನೇಜರ್ ಮೂಲಕ ಕ್ಯಾಶ್‌ನಲ್ಲಿರುವ ಮತ್ತು ಲೋಡ್ ಮಾಡಲಾದ ಮಾದರಿಗಳನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ.

> **ಸಲಹೆ:** ಮೊದಲ ಡೌನ್‌ಲೋಡ್‌ಗೆ ಹಲವು ನಿಮಿಷಗಳು ಮತ್ತು ಸಾಕಷ್ಟು ಡಿಸ್ಕ್ ಸ್ಥಳ ಬೇಕಾಗಬಹುದು. ಲಭ್ಯತೆ, ಮಾದರಿಯ ಗಾತ್ರ ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ ಹಾರ್ಡ್‌ವೇರ್ ಬದಲಾಗಬಹುದು; ಆದ್ದರಿಂದ ನಿಶ್ಚಿತ ಪಟ್ಟಿಯನ್ನು ಅವಲಂಬಿಸದೆ ನೇರ ಕ್ಯಾಟಲಾಗ್ ಪರಿಶೀಲಿಸಿ. ದಿ [ಮೂಲ ಯೋಜನೆ](https://github.com/microsoft/Foundry-Local) GPT-OSS, Qwen, DeepSeek, Mistral ಮತ್ತು Phi ಸೇರಿದಂತೆ ಮಾದರಿ ಕುಟುಂಬಗಳನ್ನು ವಿವರಿಸುತ್ತದೆ; ಪ್ರತಿಯೊಂದು ಸಾಧನದಲ್ಲೂ ಎಲ್ಲ ಮಾದರಿಗಳು ಅಥವಾ ರೂಪಾಂತರಗಳು ಲಭ್ಯವಿರುವುದಿಲ್ಲ.

### ಅಭ್ಯಾಸ 4: ರೂಪಾಂತರಗಳು ಮತ್ತು ಹಾರ್ಡ್‌ವೇರ್ ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ

ಒಂದು **ರೂಪಾಂತರ** ಎಂದರೆ ನಿರ್ದಿಷ್ಟ ರನ್‌ಟೈಮ್ ಅಥವಾ ಸಾಧನಕ್ಕಾಗಿ ಸಿದ್ಧಪಡಿಸಲಾದ ಮಾದರಿ. ಒಂದು **ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್** (EP) ಇನ್‌ಫರೆನ್ಸ್ ಅನ್ನು CPU, GPU ಅಥವಾ NPUಯಂತಹ ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಸಂಪರ್ಕಿಸುತ್ತದೆ. ಅಲಿಯಾಸ್ SDKಗೆ ಸೂಕ್ತವಾದ ಲಭ್ಯ ರೂಪಾಂತರವನ್ನು ಆಯ್ಕೆ ಮಾಡಲು ಅವಕಾಶ ನೀಡುತ್ತದೆ; ಆದರೆ ಅದು ನಿರ್ದಿಷ್ಟ ಸಾಧನ ಅಥವಾ ಪ್ರತಿಯೊಂದು ಕಾನ್ಫಿಗರೇಶನ್‌ನಲ್ಲೂ ಅತ್ಯುತ್ತಮ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ಖಾತರಿಪಡಿಸುವುದಿಲ್ಲ.

ಚಲಾಯಿಸಿ `foundry model list --variants` ಮತ್ತು `foundry model info <alias>` ಲಭ್ಯವಿರುವ ಆಯ್ಕೆಗಳನ್ನು ಪರಿಶೀಲಿಸಲು. SDK-ನಿರ್ದಿಷ್ಟ ಮೆಟಾಡೇಟಾ ಮತ್ತು ಆಯ್ಕೆ ವಿಧಾನಗಳಿಗಾಗಿ, ಸ್ಥಾಪಿಸಲಾದ ಆವೃತ್ತಿಯ ಉಲ್ಲೇಖವನ್ನು ನೋಡಿ.

ಡೌನ್‌ಲೋಡ್ ಮಾಡುವ ಮೊದಲು ಮಾದರಿಯ ಕಾರ್ಯ, ಗಾತ್ರ, ಪರವಾನಗಿ ಮತ್ತು ಲಭ್ಯ ರೂಪಾಂತರಗಳನ್ನು ಹೋಲಿಸಲು ಮೆಟಾಡೇಟಾ ಸಹಾಯ ಮಾಡಬಹುದು. ನೇರ ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ ಈ ವಿವರಗಳನ್ನು ಪರಿಶೀಲಿಸಿ; ಚಾಟ್‌ಗೆ ಸೂಕ್ತವಾದ ಮಾದರಿಯು ಮಾತಿನ ಲಿಪ್ಯಂತರಣ ಅಥವಾ ಟೂಲ್ ಕರೆಗಾಗಿ ಅಗತ್ಯವಾಗಿ ಸೂಕ್ತವಾಗಿರುವುದಿಲ್ಲ.

ಪ್ರಸ್ತುತ [ಇನ್‌ಫರೆನ್ಸ್ ಏಕೀಕರಣ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) ತನ್ನ ಉದಾಹರಣೆಗಳಲ್ಲಿ ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್ ನೋಂದಣಿಯನ್ನು ಒಳಗೊಂಡಿದೆ. ಹಾರ್ಡ್‌ವೇರ್ ಬೆಂಬಲ ಮತ್ತು ಸೆಟಪ್ ಪ್ಲಾಟ್‌ಫಾರ್ಮ್ ಹಾಗೂ ಪ್ಯಾಕೇಜ್ ಆವೃತ್ತಿಗೆ ಅನುಗುಣವಾಗಿ ಬದಲಾಗುತ್ತವೆ. ಪ್ರತ್ಯೇಕ WinML ಪ್ಯಾಕೇಜ್ ಇದೆ ಅಥವಾ ನಿರ್ದಿಷ್ಟ NPU ಪ್ರೊವೈಡರ್ ಲಭ್ಯವಿದೆ ಎಂದು ಭಾವಿಸಬೇಡಿ: ಅಧಿಕೃತ ಪ್ರಾಜೆಕ್ಟ್ ಕಾನ್ಫಿಗರೇಶನ್ ಮತ್ತು ನಿಮ್ಮ ಸಾಧನದಲ್ಲಿ ಲಭ್ಯವಿರುವ ಪ್ರೊವೈಡರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.

### ಅಭ್ಯಾಸ 5: ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್ ಅಥವಾ ಸ್ಥಳೀಯ HTTP?

ಸ್ಥಳೀಯ ಇನ್‌ಫರೆನ್ಸ್ ಅಪ್ಲಿಕೇಶನ್ ಪ್ರಕ್ರಿಯೆಯಲ್ಲೇ ಚಲಿಸುತ್ತದೆ. ಕೇವಲ ಆ ಅಪ್ಲಿಕೇಶನ್‌ಗೆ ಮಾದರಿ ಬೇಕಾದಾಗ ಇದು ಆರಂಭಿಸಲು ಉಪಯುಕ್ತವಾಗಿದೆ. ದಿ [ಸ್ಥಳೀಯ ಚಾಟ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ಪ್ರತಿ ಭಾಷೆಗಾಗಿ ಸಂಪೂರ್ಣ ಪ್ರಸ್ತುತ ಉದಾಹರಣೆಗಳನ್ನು ಒದಗಿಸುತ್ತದೆ.

ಸ್ಥಳೀಯ ವೆಬ್ ಸೇವೆಯು OpenAI-ಹೊಂದಾಣಿಕೆಯ REST ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಒದಗಿಸುತ್ತದೆ. OpenAI SDK ಅಥವಾ ಮತ್ತೊಂದು HTTP ಕ್ಲೈಂಟ್ ಮಾದರಿಯನ್ನು ಕರೆಯಬೇಕಾದಾಗ ಇದನ್ನು ಬಳಸಿ. ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸಿದ ಬಳಿಕ ಅದಕ್ಕೆ ನಿಗದಿಪಡಿಸಲಾದ URL ಓದಿ, ಭಾಗ 3ರಲ್ಲಿ ತೋರಿಸಿರುವಂತೆ OpenAI ಕ್ಲೈಂಟ್‌ಗಾಗಿ `/v1` ಸೇರಿಸಿ. ಕ್ರಿಯಾತ್ಮಕವಾಗಿ ನಿಗದಿಪಡಿಸಲಾದ ಪೋರ್ಟ್, ನಿಶ್ಚಿತ ಪೋರ್ಟ್ ಖಾಲಿಯಿದೆ ಎಂದು ಊಹಿಸುವುದನ್ನು ತಪ್ಪಿಸುತ್ತದೆ.

> **ಗಮನಿಸಿ:** JavaScript SDK 2.5.0 ಕೆಳಗಿನ ಸ್ಥಳೀಯ ಉದಾಹರಣೆಗಾಗಿ `ChatSession` ಬಳಸುತ್ತದೆ. ಅದರ ಹಳೆಯ ನೇರ `ChatClient` ಅವನತಿಗೊಳಿಸಲಾಗಿದೆ ಮತ್ತು ವಿಭಿನ್ನ ಪ್ರತಿಕ್ರಿಯೆ ಸ್ವರೂಪವನ್ನು ಹೊಂದಿದೆ. ನೋಡಿ [ಸ್ಥಳೀಯ ಚಾಟ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions).

ಸ್ಥಳೀಯ ಸ್ಟ್ರೀಮಿಂಗ್ ಮತ್ತು SDK ಜೀವನಚಕ್ರ ಪರಿಶೀಲನೆಯನ್ನು ಒಟ್ಟಿಗೆ ಪ್ರಯತ್ನಿಸಿ. ಈ ಸಂಪೂರ್ಣ JavaScript 2.5.0 ಉದಾಹರಣೆಯನ್ನು ಹೀಗೆ ಉಳಿಸಿ `native-lifecycle.mjs` ಇಲ್ಲಿ `javascript` ಮತ್ತು ಚಲಾಯಿಸಿ `node native-lifecycle.mjs`:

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

**ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:** ಪಠ್ಯವು ತುಣುಕುಗಳಾಗಿ ಬರುತ್ತದೆ. ಅನ್‌ಲೋಡ್ ಮಾಡಿದ ಬಳಿಕ, ಈ ಮ್ಯಾನೇಜರ್‌ನ ಲೋಡ್ ಮಾಡಲಾದ ಮಾದರಿಗಳ ಪಟ್ಟಿಯಲ್ಲಿ ಮಾದರಿ ಕಾಣಿಸುವುದಿಲ್ಲ, ಆದರೆ ಕ್ಯಾಶ್‌ನಲ್ಲಿ ಉಳಿಯುತ್ತದೆ. ಪಟ್ಟಿಗಳಲ್ಲಿ ಇತರ ಮಾದರಿಗಳೂ ಕಾಣಿಸಬಹುದು. ಈ ಉದಾಹರಣೆಯು ವೆಬ್ ಸೇವೆಯನ್ನು ಪ್ರಾರಂಭಿಸುವುದಿಲ್ಲ. ನಿಮ್ಮ ಸಾಧನಕ್ಕೆ ಹೆಚ್ಚುವರಿ ಎಕ್ಸಿಕ್ಯೂಷನ್ ಪ್ರೊವೈಡರ್ ಸೆಟಪ್ ಅಗತ್ಯವಿದ್ದರೆ, ನೋಡಿ [ಅಧಿಕೃತ ಏಕೀಕರಣ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

> **ದೋಷನಿವಾರಣೆ:** ಮಾದರಿಯ ಸಂದರ್ಭ ಕ್ಯಾಶ್‌ಗಾಗಿ ಸ್ಥಳೀಯವಾಗಿ ಉತ್ಪಾದಿಸಲು ಗಣನೀಯ ಪ್ರಮಾಣದ ಮೆಮೊರಿ ಬೇಕಾಗಬಹುದು. ಹಂಚಿಕೆ ವಿಫಲವಾದರೆ, ಹೆಚ್ಚು ಮೆಮೊರಿ ಬಳಸುವ ಇತರ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಮುಚ್ಚಿ ಅಥವಾ ಈ ರೀತಿಯ ಸಣ್ಣ ಮಾದರಿಯನ್ನು ಪ್ರಯತ್ನಿಸಿ `qwen2.5-0.5b`; ಅಲಿಯಾಸ್ ಬದಲಾಯಿಸುವ ಮೂಲಕ ಇದನ್ನು ಆಯ್ಕೆಮಾಡಿ. ಫಲಿತಾಂಶಗಳು ಮತ್ತು ಮೆಮೊರಿ ಅವಶ್ಯಕತೆಗಳು ಮಾದರಿ ಹಾಗೂ ಸಾಧನವನ್ನು ಅವಲಂಬಿಸಿ ಬದಲಾಗುತ್ತವೆ.

Python ಮತ್ತು C# ಕಲಿಯುವವರು ಇದರಲ್ಲಿರುವ ಸಂಪೂರ್ಣ ಉದಾಹರಣೆಗಳನ್ನು ಅನುಸರಿಸಬಹುದು [ಸ್ಥಳೀಯ ಚಾಟ್ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions), ನಂತರ ಫಲಿತಾಂಶಗಳನ್ನು ತಮ್ಮ ಭಾಗ 3ರ HTTP ಮಾದರಿಯೊಂದಿಗೆ ಹೋಲಿಸಬಹುದು.

### ಅಭ್ಯಾಸ 6: ಮಾದರಿ ಆವೃತ್ತಿಗಳು ಮತ್ತು ಕ್ಯಾಟಲಾಗ್ ನವೀಕರಣಗಳನ್ನು ಪರಿಶೀಲಿಸಿ

ಲಭ್ಯವಿರುವ ಮಾದರಿ ಕ್ಯಾಟಲಾಗ್ ಕಾಲಾನಂತರದಲ್ಲಿ ಬದಲಾಗುತ್ತದೆ. JavaScript 2.5.0ರ ಕ್ಯಾಟಲಾಗ್ ಅಭ್ಯಾಸದಲ್ಲಿ, ಇದನ್ನು ಪಡೆದ ನಂತರ ಕೆಳಗಿನುದನ್ನು ಸೇರಿಸಿ `model` ಆಯ್ಕೆಮಾಡಿದ ರೂಪಾಂತರವನ್ನು ಕ್ಯಾಟಲಾಗ್‌ನ ಇತ್ತೀಚಿನ ಹೊಂದಾಣಿಕೆಯ ಆವೃತ್ತಿಯೊಂದಿಗೆ ಹೋಲಿಸಲು:

```javascript
const latest = await catalog.getLatestVersion(model);
console.log(`Selected: ${model.id}; latest matching version: ${latest.id}`);
```

**ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:** IDಗಳು ಹೊಂದಿಕೆಯಾಗಬಹುದು ಅಥವಾ ಭಿನ್ನವಾಗಿರಬಹುದು. ಇದು SDKಯ ಕ್ಯಾಟಲಾಗ್ ಮೆಟಾಡೇಟಾವನ್ನು ಪರಿಶೀಲಿಸುತ್ತದೆ; ರಿಫ್ರೆಶ್, ಡೌನ್‌ಲೋಡ್, ಲೋಡ್ ಅಥವಾ ಅಪ್‌ಗ್ರೇಡ್ ಅನ್ನು ಬಲವಂತಪಡಿಸುವುದಿಲ್ಲ. ಬೇರೆ ಆವೃತ್ತಿಯನ್ನು ಆಯ್ಕೆಮಾಡುವ ಮೊದಲು ರೂಪಾಂತರ, ಗಾತ್ರ, ಪರವಾನಗಿ ಮತ್ತು ಹಾರ್ಡ್‌ವೇರ್ ಹೊಂದಾಣಿಕೆಯನ್ನು ಪರಿಶೀಲಿಸಿ. ಈ ವಿಧಾನವನ್ನು ಇಲ್ಲಿ ದಾಖಲಿಸಲಾಗಿದೆ [ಆವೃತ್ತಿಯ ಕ್ಯಾಟಲಾಗ್ ಮೂಲ ಕೋಡ್](https://github.com/microsoft/Foundry-Local/blob/v2.5.0/sdk_v2/js/src/catalog.ts).

ಹಳೆಯ Python `refresh_catalog()`, `is_model_upgradeable()`ಮತ್ತು `upgrade_model()` ಉದಾಹರಣೆಗಳು ಹಳೆಯ APIಗೆ ಸೇರಿವೆ. ಸ್ಪಷ್ಟವಾದ ರಿಫ್ರೆಶ್ ಅಥವಾ ಅಪ್‌ಗ್ರೇಡ್ ಮಾಡಲು ಪ್ರಯತ್ನಿಸುವ ಮೊದಲು ಸ್ಥಾಪಿತ ಆವೃತ್ತಿಯ [ಪ್ರಸ್ತುತ ಉಲ್ಲೇಖ ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ಮತ್ತು ವಲಸೆ ಮಾರ್ಗದರ್ಶಿಯನ್ನು ಪರಿಶೀಲಿಸಿ; ಪರಿಶೀಲಿತ API ಇಲ್ಲದೆ ಸಮಾನವಾದ ಸಾರ್ವಜನಿಕ ಕಾರ್ಯಾಚರಣೆಯಿದೆ ಎಂದು ಈ ಪ್ರಯೋಗ ಹೇಳುವುದಿಲ್ಲ.

### ಅಭ್ಯಾಸ 7: ತಾರ್ಕಿಕ ವಿಶ್ಲೇಷಣಾ ಮಾದರಿಯನ್ನು ಹೋಲಿಸಿ

ನಿಮ್ಮ ಸಾಧನದಲ್ಲಿ ಲಭ್ಯವಿರುವ ಎರಡನೇ ಚಾಟ್-ಮಾದರಿ ಅಲಿಯಾಸ್ ಅನ್ನು ಪ್ರಯತ್ನಿಸಿ. ಕ್ಯಾಟಲಾಗ್‌ನಲ್ಲಿ `phi-4-mini-reasoning` ನಿಮ್ಮ ಹಾರ್ಡ್‌ವೇರ್‌ಗೆ ಲಭ್ಯವಿದ್ದರೆ, ಅದನ್ನು ಅದೇ ಗಣಿತದ ಪ್ರಶ್ನೆಯನ್ನು ಬಳಸಿ ಮತ್ತೊಂದು ಲಭ್ಯವಿರುವ ಚಾಟ್ ಮಾದರಿಯೊಂದಿಗೆ ಹೋಲಿಸಿ. Microsoftನ [ಮಾದರಿ ಮಾಹಿತಿ ಪತ್ರ](https://huggingface.co/microsoft/Phi-4-mini-reasoning) ಗಣಿತದ ತಾರ್ಕಿಕ ವಿಶ್ಲೇಷಣೆಯ ಮೇಲಿನ ಅದರ ಗಮನವನ್ನು ವಿವರಿಸುತ್ತದೆ.

ಉದಾಹರಣೆಗೆ, ಇದರಲ್ಲಿರುವ ಅಲಿಯಾಸ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿದ ನಂತರ `foundry model list`, ಕೆಳಗಿನುದನ್ನು ಪ್ರತ್ಯೇಕವಾಗಿ ಚಲಾಯಿಸಿ:

```bash
foundry complete phi-3.5-mini "What is 17 times 23?"
foundry complete phi-4-mini-reasoning "What is 17 times 23?"
```

**ನಿರೀಕ್ಷಿತ ಫಲಿತಾಂಶ:** ಉತ್ತರಗಳನ್ನು 391ರೊಂದಿಗೆ ಹೋಲಿಸಿ, ಪ್ರತಿಕ್ರಿಯೆಯ ಸಮಯ ಮತ್ತು ಔಟ್‌ಪುಟ್‌ನ ಉದ್ದವನ್ನು ಗಮನಿಸಿ. ಮಾದರಿಗಳು ವಿಭಿನ್ನ ಅಥವಾ ತಪ್ಪಾದ ಉತ್ತರಗಳನ್ನು ನೀಡಬಹುದು. ತಾರ್ಕಿಕ ವಿಶ್ಲೇಷಣಾ ಮಾದರಿಯು ಮಾದರಿ-ನಿರ್ದಿಷ್ಟ ಮಾರ್ಕರ್‌ಗಳನ್ನು ಒಳಗೊಂಡಿರಬಹುದು; ಎಲ್ಲ ಮಾದರಿಗಳೂ ತಾರ್ಕಿಕ ವಿಶ್ಲೇಷಣೆಯನ್ನು ತೋರಿಸುತ್ತವೆ ಅಥವಾ ಒಂದೇ ಟ್ಯಾಗ್‌ಗಳನ್ನು ಬಳಸುತ್ತವೆ ಎಂದು ಊಹಿಸಬೇಡಿ. ತಾರ್ಕಿಕ ವಿಶ್ಲೇಷಣೆಯ ಅಲಿಯಾಸ್ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, ಬದಲಿಗೆ ಲಭ್ಯವಿರುವ ಎರಡು ಚಾಟ್ ಮಾದರಿಗಳನ್ನು ಹೋಲಿಸಿ.

ಮಾದರಿ ಕಂಡುಬರದಿದ್ದರೆ ಅಥವಾ ಲೋಡ್ ಆಗದಿದ್ದರೆ, ಕ್ಯಾಟಲಾಗ್ ಪಟ್ಟಿಯನ್ನು ಮತ್ತೆ ನೋಡಿ ಮತ್ತು ಹೊಂದಾಣಿಕೆಯ ರೂಪಾಂತರವನ್ನು ಪ್ರಯತ್ನಿಸಿ. ಸೆಟ್ಟಿಂಗ್‌ಗಳನ್ನು ಬದಲಾಯಿಸುವ ಮೊದಲು [CLI ಉಲ್ಲೇಖ ದಸ್ತಾವೇಜನ್ನು](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ಮತ್ತು ಸ್ಥಾಪಿತ ಆವೃತ್ತಿಯ SDK ಉಲ್ಲೇಖ ದಸ್ತಾವೇಜನ್ನು ಪರಿಶೀಲಿಸಿ.

---

## ಮುಖ್ಯ ಅಂಶಗಳು

| ಪರಿಕಲ್ಪನೆ | ನೀವು ಕಲಿತದ್ದು |
|---------|------------------|
| ಕ್ಯಾಟಲಾಗ್ ಮತ್ತು ಕ್ಯಾಶ್ | ಲಭ್ಯವಿರುವ ಮಾದರಿಗಳು ಮತ್ತು ಡೌನ್‌ಲೋಡ್ ಮಾಡಿದ ಮಾದರಿಗಳು ಬೇರೆ ಬೇರೆ ಪಟ್ಟಿಗಳಾಗಿವೆ. |
| ಜೀವನಚಕ್ರ | ಹುಡುಕಿ → ಡೌನ್‌ಲೋಡ್ ಮಾಡಿ → ಲೋಡ್ ಮಾಡಿ → ಬಳಸಿ → ಅನ್‌ಲೋಡ್ ಮಾಡಿ. |
| ಅಲಿಯಾಸ್‌ಗಳು | ಸಂಕ್ಷಿಪ್ತ ಹೆಸರುಗಳು ಸೂಕ್ತವಾದ, ಲಭ್ಯವಿರುವ ಹಾರ್ಡ್‌ವೇರ್ ರೂಪಾಂತರವನ್ನು ಆಯ್ಕೆಮಾಡಲು ಸಹಾಯ ಮಾಡುತ್ತವೆ. |
| ಸ್ಥಳೀಯ ಮತ್ತು REST | ಪ್ರಕ್ರಿಯೆಯೊಳಗಿನ ಇನ್‌ಫರೆನ್ಸ್‌ಗೆ ವೆಬ್ ಸೇವೆಯ ಅಗತ್ಯವಿಲ್ಲ; OpenAI-ಹೊಂದಾಣಿಕೆಯ ಕ್ಲೈಂಟ್‌ಗಳು ಐಚ್ಛಿಕ ಸ್ಥಳೀಯ ಎಂಡ್‌ಪಾಯಿಂಟ್ ಅನ್ನು ಬಳಸುತ್ತವೆ. |
| ಆವೃತ್ತಿಗಳು | SDK ಪೀಳಿಗೆಗಳಿಗೆ ವಿಭಿನ್ನ APIಗಳಿವೆ; ಸ್ಥಾಪಿತ ಪ್ಯಾಕೇಜ್‌ಗೆ ಹೊಂದುವ ಉದಾಹರಣೆಗಳನ್ನು ಬಳಸಿ. |

## ಸಂಪನ್ಮೂಲಗಳು

- [ಪ್ರಸ್ತುತ SDK ಉಲ್ಲೇಖ ದಸ್ತಾವೇಜು](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK ವಲಸೆ ಮಾರ್ಗದರ್ಶಿ](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [ಇನ್‌ಫರೆನ್ಸ್ SDK ಏಕೀಕರಣ](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [ಸ್ಥಳೀಯ ಚಾಟ್ ಪೂರ್ಣಗೊಳಿಸುವಿಕೆಗಳು](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## ಮುಂದಿನ ಹಂತಗಳು

ಮುಂದುವರಿಯಿರಿ [ಭಾಗ 3: OpenAI ಜೊತೆಗೆ SDK ಬಳಸುವುದು](part3-sdk-and-apis.md) ಸ್ಥಳೀಯ ಮಾದರಿಗೆ OpenAI ಕ್ಲೈಂಟ್ ಅನ್ನು ಸಂಪರ್ಕಿಸಲು.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->