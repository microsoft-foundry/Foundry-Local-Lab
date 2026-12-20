![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# ഭാഗം 7: Zava Creative Writer - സമാപന ആപ്ലിക്കേഷൻ

> **ലക്ഷ്യം:** Zava Retail DIY-ക്കായി ലേഖനങ്ങൾ തയ്യാറാക്കാൻ നാല് പ്രത്യേക ഏജന്റുമാർ സഹകരിക്കുന്ന ഒരു ബഹു-ഏജന്റ് ആപ്ലിക്കേഷൻ ലോക്കൽ മോഡൽ ഉപയോഗിച്ച് പരിശോധിക്കുക.

ഇത് വർക്ക്‌ഷോപ്പിന്റെ **സമാപന ലാബാണ്** നിങ്ങൾ പഠിച്ച എല്ലാ കാര്യങ്ങളും ഇതിൽ ഒരുമിക്കുന്നു - SDK സംയോജനം (ഭാഗം 3), ലോക്കൽ ഡാറ്റയിൽ നിന്നുള്ള വിവരങ്ങൾ വീണ്ടെടുക്കൽ (ഭാഗം 4), ഏജന്റ് വ്യക്തിത്വങ്ങൾ (ഭാഗം 5), ബഹു-ഏജന്റ് ഓർക്കസ്ട്രേഷൻ (ഭാഗം 6) — പൂർണമായ ഒരു ആപ്ലിക്കേഷനായി **Python**, **JavaScript**, എന്നിവയിലും **C#**.

---

## നിങ്ങൾ പരിശോധിക്കുന്ന കാര്യങ്ങൾ

| ആശയം | Zava Writer-ൽ എവിടെ |
|---------|----------------------------|
| മോഡൽ തയ്യാറാക്കൽ | പങ്കിട്ട കോൺഫിഗറേഷൻ ഒരു ലോക്കൽ മോഡൽ തിരഞ്ഞെടുക്കുകയും ഡൗൺലോഡ് ചെയ്ത് ലോഡ് ചെയ്യുകയും ചെയ്യുന്നു |
| RAG-ശൈലിയിലുള്ള വിവരവീണ്ടെടുക്കൽ | ഉൽപ്പന്ന ഏജന്റ് ലോക്കൽ കാറ്റലോഗിൽ തിരയുന്നു |
| ഏജന്റുകളുടെ പ്രത്യേകത | വ്യത്യസ്ത സിസ്റ്റം പ്രോംപ്റ്റുകളുള്ള 4 ഏജന്റുമാർ |
| സ്ട്രീമിംഗ് ഔട്ട്പുട്ട് | Writer ടോക്കണുകൾ തത്സമയം നൽകുന്നു |
| ഘടനാപരമായ കൈമാറ്റങ്ങൾ | Researcher → JSON, Editor → JSON തീരുമാനം |
| ഫീഡ്‌ബാക്ക് ലൂപ്പുകൾ | Editor-ന് പരമാവധി രണ്ട് പുനരവലോകനങ്ങൾ ആവശ്യപ്പെടാം |

---

## ആർക്കിടെക്ചർ

Zava Creative Writer ഉപയോഗിക്കുന്നത് ഒരു **മൂല്യനിർണയത്തെ അടിസ്ഥാനമാക്കിയുള്ള ഫീഡ്‌ബാക്കോടുകൂടിയ അനുക്രമ പൈപ്പ്‌ലൈനാണ്**. മൂന്ന് ഭാഷകളിലുമുള്ള നടപ്പാക്കലുകൾ ഒരേ ആർക്കിടെക്ചറാണ് പിന്തുടരുന്നത്:

![Zava Creative Writer ആർക്കിടെക്ചർ](../../../translated_images/ml/part7-zava-architecture.6abd0d700b667bf6.webp)

### നാല് ഏജന്റുമാർ

| ഏജന്റ് | ഇൻപുട്ട് | ഔട്ട്പുട്ട് | ഉദ്ദേശ്യം |
|-------|-------|--------|---------|
| **Researcher** | വിഷയം + ഐച്ഛിക ഫീഡ്‌ബാക്ക് | `{"web": [{url, name, description}, ...]}` | LLM വഴി പശ്ചാത്തല ഗവേഷണം ശേഖരിക്കുന്നു |
| **Product Search** | ഉൽപ്പന്ന സന്ദർഭ സ്ട്രിംഗ് | പൊരുത്തപ്പെടുന്ന ഉൽപ്പന്നങ്ങളുടെ പട്ടിക | LLM സൃഷ്ടിച്ച ചോദ്യങ്ങൾ + ലോക്കൽ കാറ്റലോഗിലെ കീവേഡ് തിരയൽ |
| **Writer** | ഗവേഷണം + ഉൽപ്പന്നങ്ങൾ + നിയോഗം + ഫീഡ്‌ബാക്ക് | സ്ട്രീം ചെയ്യുന്ന ലേഖന വാചകം (ഇവിടെ വിഭജിച്ചത് `---`) | തത്സമയം മാസികാ നിലവാരത്തിലുള്ള ലേഖനം തയ്യാറാക്കുന്നു |
| **Editor** | ലേഖനം + Writer-ന്റെ സ്വയം-ഫീഡ്‌ബാക്ക് | `{"decision": "accept/revise", "editorFeedback": "...", "researchFeedback": "..."}` | ഗുണനിലവാരം അവലോകനം ചെയ്ത് ആവശ്യമെങ്കിൽ വീണ്ടും ശ്രമിക്കുന്നു |

### പൈപ്പ്‌ലൈൻ പ്രവാഹം

1. **Researcher** വിഷയം സ്വീകരിച്ച് ഘടനാപരമായ ഗവേഷണ കുറിപ്പുകൾ തയ്യാറാക്കുന്നു (JSON)
2. **Product Search** LLM സൃഷ്ടിച്ച തിരയൽ പദങ്ങൾ ഉപയോഗിച്ച് ലോക്കൽ ഉൽപ്പന്ന കാറ്റലോഗിൽ തിരയുന്നു
3. **Writer** ഗവേഷണം + ഉൽപ്പന്നങ്ങൾ + നിയോഗം ചേർത്ത് സ്ട്രീമിംഗ് ലേഖനം തയ്യാറാക്കുകയും സ്വയം-ഫീഡ്‌ബാക്ക് ചേർക്കുകയും ചെയ്യുന്നു `---` വിഭാജകത്തിന് ശേഷം
4. **Editor** ലേഖനം അവലോകനം ചെയ്ത് ഒരു JSON വിധി നൽകുന്നു:
   - `"accept"` → പൈപ്പ്‌ലൈൻ പൂർത്തിയാകുന്നു
   - `"revise"` → ഫീഡ്‌ബാക്ക് Researcher-നും Writer-നും തിരികെ നൽകുന്നു (പരമാവധി 2 വീണ്ടും ശ്രമങ്ങൾ)

> **പ്രധാനം:** മോഡൽ ഉപയോഗിച്ചാണ് ഗവേഷകൻ കുറിപ്പുകൾ തയ്യാറാക്കുന്നത്; അത് വെബിൽ തിരയുകയോ ഉറവിടങ്ങൾ പരിശോധിക്കുകയോ ചെയ്യുന്നില്ല. ലേഖനം ഉപയോഗിക്കുന്നതിന് മുമ്പ് എല്ലാ വസ്തുതകളും അവലംബങ്ങളും പരിശോധിക്കുക. Editor-ന്റെ വിധിയും മോഡൽ സൃഷ്ടിക്കുന്നതാണ്; അത് ഗുണനിലവാരം ഉറപ്പുനൽകുന്നില്ല.

Editor അസാധുവായ JSON അല്ലെങ്കിൽ തിരിച്ചറിയാത്ത തീരുമാനം നൽകുകയാണെങ്കിൽ, ലേഖനം അംഗീകരിച്ചതായി കണക്കാക്കാതെ പൈപ്പ്‌ലൈൻ പിശക് റിപ്പോർട്ട് ചെയ്യുന്നു.

---

## മുൻവ്യവസ്ഥകൾ

- പൂർത്തിയാക്കുക [ഭാഗം 6: ബഹു-ഏജന്റ് വർക്ക്ഫ്ലോകൾ](part6-multi-agent-workflows.md)
- പിന്തുണയ്ക്കുന്ന ഉപകരണവും മതിയായ ഡിസ്ക് ഇടവും `phi-3.5-mini` മോഡലിനായി; ആവശ്യമെങ്കിൽ സാമ്പിളുകൾ അത് ഡൗൺലോഡ് ചെയ്യും
- Python സേവനത്തിന് Python 3.11–3.14; JavaScript-ന് Node.js 22 അല്ലെങ്കിൽ അതിനുശേഷമുള്ള പതിപ്പ്; അല്ലെങ്കിൽ C-യ്ക്ക് .NET 10 SDK#

---

## പരിശീലനങ്ങൾ

### പരിശീലനം 1 - Zava Creative Writer പ്രവർത്തിപ്പിക്കുക

നിങ്ങളുടെ ഭാഷ തിരഞ്ഞെടുത്ത് ആപ്ലിക്കേഷൻ പ്രവർത്തിപ്പിക്കുക:

<details>
<summary><strong>🐍 Python - FastAPI വെബ് സേവനം</strong></summary>

Python പതിപ്പ് ലോക്കൽ **വെബ് സേവനമായി** REST API സഹിതം പ്രവർത്തിക്കുന്നു. ഇത് വർക്ക്‌ഷോപ്പ് ഉദാഹരണമാണ്; പ്രൊഡക്ഷൻ നിലവാരത്തിൽ സുരക്ഷിതമാക്കിയ ബാക്ക്‌എൻഡ് അല്ല.

**സജ്ജീകരണം (macOS/Linux):**
```bash
cd zava-creative-writer-local/src/api
python -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
```

**സജ്ജീകരണം (Windows PowerShell):**
```powershell
cd zava-creative-writer-local\src\api
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

**പ്രവർത്തിപ്പിക്കുക:**
```bash
uvicorn main:app --reload
```

**മറ്റൊരു ടെർമിനലിൽ നിന്ന് പരിശോധിക്കുക (bash):**
```bash
curl --no-buffer -X POST http://localhost:8000/api/article \
  -H "Content-Type: application/json" \
  -d '{
    "research": "DIY home improvement trends",
    "products": "power tools and paints",
    "assignment": "Write an article about weekend renovation projects for DIY enthusiasts"
  }'
```

**മറ്റൊരു ടെർമിനലിൽ നിന്ന് പരിശോധിക്കുക (PowerShell):**
```powershell
$body = @{
    research = "DIY home improvement trends"
    products = "power tools and paints"
    assignment = "Write an article about weekend renovation projects for DIY enthusiasts"
} | ConvertTo-Json
Invoke-WebRequest -Method Post -Uri http://localhost:8000/api/article -ContentType "application/json" -Body $body
```

എൻഡ്‌പോയിന്റിൽ `text/event-stream` എന്ന് പ്രഖ്യാപിച്ചിട്ടുണ്ടെങ്കിലും Server-Sent Events-ന് പകരം ന്യൂലൈൻ ഉപയോഗിച്ച് വേർതിരിച്ച JSON ആണ് നൽകുന്നത്. PowerShell പ്രതികരണം ബഫർ ചെയ്തേക്കാം. Editor-ന്റെ പുനരവലോകനങ്ങളും അന്തിമ മൂല്യനിർണയ രേഖകളും ഓരോന്നും സ്വന്തം JSON വരികളിലാണ് പ്രത്യക്ഷപ്പെടുന്നത്.

</details>

<details>
<summary><strong>📦 JavaScript - Node.js CLI</strong></summary>

JavaScript പതിപ്പ് **CLI ആപ്ലിക്കേഷനായി**, പ്രവർത്തിച്ച് ഏജന്റുകളുടെ പുരോഗതിയും ലേഖനവും നേരിട്ട് കൺസോളിൽ പ്രദർശിപ്പിക്കുന്നു.

**സജ്ജീകരണം:**
```bash
cd zava-creative-writer-local/src/javascript
npm install
```

**പ്രവർത്തിപ്പിക്കുക:**
```bash
node main.mjs
```

നിങ്ങൾ കാണുക:
1. Foundry Local മോഡൽ ഡൗൺലോഡ് ചെയ്യുന്നതിന്റെയും ലോഡ് ചെയ്യുന്നതിന്റെയും നില
2. നിലാ സന്ദേശങ്ങളോടെ ഓരോ ഏജന്റും അനുക്രമമായി പ്രവർത്തിക്കുന്നത്
3. ലേഖനം തത്സമയം കൺസോളിലേക്ക് സ്ട്രീം ചെയ്യുന്നത്
4. Editor-ന്റെ അംഗീകരിക്കുക/പുനരവലോകനം ചെയ്യുക എന്ന തീരുമാനം

</details>

<details>
<summary><strong>💜 C# - .NET കൺസോൾ ആപ്പ്</strong></summary>

C# പതിപ്പ് പ്രവർത്തിക്കുന്നത് **.NET കൺസോൾ ആപ്ലിക്കേഷനായാണ്** അതേ പൈപ്പ്‌ലൈനും സ്ട്രീമിംഗ് ഔട്ട്പുട്ടും സഹിതം.

**സജ്ജീകരണം:**
```bash
cd zava-creative-writer-local/src/csharp
dotnet restore
```

**പ്രവർത്തിപ്പിക്കുക:**
```bash
dotnet run
```

JavaScript പതിപ്പിന്റെ അതേ ഔട്ട്പുട്ട് രീതി - ഏജന്റ് നിലാ സന്ദേശങ്ങൾ, സ്ട്രീം ചെയ്യുന്ന ലേഖനം, Editor-ന്റെ വിധി.

</details>

---

### പരിശീലനം 2 - കോഡ് ഘടന പഠിക്കുക

ഓരോ ഭാഷയിലെയും നടപ്പാക്കലിന് ഒരേ യുക്തിപരമായ ഘടകങ്ങളാണുള്ളത്. ഘടനകൾ താരതമ്യം ചെയ്യുക:

**Python** (`src/api/`):
| ഫയൽ | ഉദ്ദേശ്യം |
|------|---------|
| `foundry_config.py` | പങ്കിട്ട Foundry Local മാനേജർ, മോഡൽ, ക്ലയന്റ് |
| `orchestrator.py` | ഫീഡ്‌ബാക്ക് ലൂപ്പോടുകൂടിയ പൈപ്പ്‌ലൈൻ ഏകോപനം |
| `main.py` | FastAPI എൻഡ്‌പോയിന്റുകൾ (`POST /api/article`) |
| `agents/researcher/researcher.py` | JSON ഔട്ട്പുട്ടോടുകൂടിയ LLM-അധിഷ്ഠിത ഗവേഷണം |
| `agents/product/product.py` | LLM സൃഷ്ടിച്ച ചോദ്യങ്ങൾ + കീവേഡ് തിരയൽ |
| `agents/writer/writer.py` | സ്ട്രീമിംഗ് ലേഖന നിർമ്മാണം |
| `agents/editor/editor.py` | JSON-അധിഷ്ഠിത അംഗീകരിക്കുക/പുനരവലോകനം ചെയ്യുക എന്ന തീരുമാനം |

**JavaScript** (`src/javascript/`):
| ഫയൽ | ഉദ്ദേശ്യം |
|------|---------|
| `foundryConfig.mjs` | പങ്കിട്ട Foundry Local കോൺഫിഗറേഷനും ഡൗൺലോഡ് നിലയും |
| `main.mjs` | ഓർക്കസ്ട്രേറ്റർ + CLI എൻട്രി പോയിന്റ് |
| `researcher.mjs` | LLM-അധിഷ്ഠിത ഗവേഷണ ഏജന്റ് |
| `product.mjs` | LLM ചോദ്യം സൃഷ്ടിക്കൽ + കീവേഡ് തിരയൽ |
| `writer.mjs` | സ്ട്രീമിംഗ് ലേഖന നിർമ്മാണം (അസിൻക്രണസ് ജനറേറ്റർ) |
| `editor.mjs` | JSON അംഗീകരിക്കുക/പുനരവലോകനം ചെയ്യുക എന്ന തീരുമാനം |
| `products.mjs` | ഉൽപ്പന്ന കാറ്റലോഗ് ഡാറ്റ |

**C#** (`src/csharp/`):
| ഫയൽ | ഉദ്ദേശ്യം |
|------|---------|
| `Program.cs` | പൂർണ പൈപ്പ്‌ലൈൻ: മോഡൽ ലോഡിംഗ്, ഏജന്റുകൾ, ഓർക്കസ്ട്രേറ്റർ, ഫീഡ്‌ബാക്ക് ലൂപ്പ് |
| `ZavaCreativeWriter.csproj` | Foundry Local + OpenAI പാക്കേജുകളുള്ള .NET 10 പ്രോജക്റ്റ് |

> **രൂപകൽപ്പനാ കുറിപ്പ്:** Python ഓരോ ഏജന്റിനെയും അതിന്റേതായ ഫയലിൽ വേർതിരിക്കുന്നു/ഡയറക്ടറി (വലിയ ടീമുകൾക്ക് അനുയോജ്യം). JavaScript ഓരോ ഏജന്റിനും ഓരോ മോഡ്യൂൾ ഉപയോഗിക്കുന്നു (ഇടത്തരം പ്രോജക്റ്റുകൾക്ക് അനുയോജ്യം). C# എല്ലാം ലോക്കൽ ഫംഗ്ഷനുകളുള്ള ഒരൊറ്റ ഫയലിൽ സൂക്ഷിക്കുന്നു (സ്വയംപര്യാപ്തമായ ഉദാഹരണങ്ങൾക്ക് അനുയോജ്യം). പ്രൊഡക്ഷനിൽ, നിങ്ങളുടെ ടീമിന്റെ രീതികൾക്ക് യോജിക്കുന്ന മാതൃക തിരഞ്ഞെടുക്കുക.

---

### പരിശീലനം 3 - പങ്കിട്ട കോൺഫിഗറേഷൻ പിന്തുടരുക

പൈപ്പ്‌ലൈനിലെ എല്ലാ ഏജന്റുകളും ഒരൊറ്റ Foundry Local മോഡൽ ക്ലയന്റ് പങ്കിടുന്നു. ഓരോ ഭാഷയിലും ഇത് എങ്ങനെ സജ്ജീകരിച്ചിട്ടുണ്ടെന്ന് പഠിക്കുക:

<details>
<summary><strong>🐍 Python - foundry_config.py</strong></summary>

```python
import openai
from foundry_local_sdk import Configuration, FoundryLocalManager

MODEL_ALIAS = "phi-3.5-mini"
FoundryLocalManager.initialize(Configuration(app_name="zava-creative-writer"))
manager = FoundryLocalManager.instance
model = manager.catalog.get_model(MODEL_ALIAS)
if model is None:
    raise RuntimeError(f"Model not found in catalog: {MODEL_ALIAS}")
if not model.is_cached:
    model.download()
model.load()
manager.start_web_service()
model_id = model.id
client = openai.OpenAI(base_url=f"{manager.urls[0]}/v1", api_key="not-required")
```

അലിയാസ് എങ്ങനെ ലോഡ് ചെയ്ത മോഡലായും ലോക്കൽ HTTP ക്ലയന്റായും മാറുന്നു എന്ന് ഈ ഭാഗം കാണിക്കുന്നു. എല്ലാ ഏജന്റുകളും ഇറക്കുമതി ചെയ്യുന്നത് `client` യും `model_id`യുമാണ്; പൂർണ ഫയൽ പരാജയപ്പെട്ട സജ്ജീകരണവും കൈകാര്യം ചെയ്യുകയും ഷട്ട്ഡൗൺ സമയത്ത് ക്ലയന്റ്, സേവനം, മോഡൽ, മാനേജർ എന്നിവ അടയ്ക്കുകയും ചെയ്യുന്നു.

</details>

<details>
<summary><strong>📦 JavaScript - foundryConfig.mjs</strong></summary>

```javascript
import { FoundryLocalManager } from "foundry-local-sdk";
import { OpenAI } from "openai";

const MODEL_ALIAS = "phi-3.5-mini";
const manager = FoundryLocalManager.create({ appName: "ZavaCreativeWriter" });
manager.startWebService();

// Check cache → download → load (new SDK pattern)
const catalog = manager.catalog;
const model = await catalog.getModel(MODEL_ALIAS);
if (!model.isCached) {
  console.log(`Downloading model: ${MODEL_ALIAS}...`);
  await model.download();
}
await model.load();

const client = new OpenAI({ baseURL: manager.urls[0] + "/v1", apiKey: "foundry-local" });
const modelId = model.id;
export { client, modelId };
```

ഈ ഭാഗം സേവനം ആരംഭിക്കുകയും ക്ലയന്റ് നിർമ്മിക്കുന്നതിന് മുമ്പ് ഒരു മോഡൽ തയ്യാറാക്കുകയും ചെയ്യുന്നു. എല്ലാ ഏജന്റുകളും ഇറക്കുമതി ചെയ്യുന്നത് `{ client, modelId } from "./foundryConfig.mjs"`.

</details>

<details>
<summary><strong>💜 C# - Program.cs-ന്റെ തുടക്കം</strong></summary>

```csharp
await FoundryLocalManager.CreateAsync(
    new Configuration
    {
        AppName = "ZavaCreativeWriter",
        Web = new Configuration.WebService { Urls = "http://127.0.0.1:0" }
    }, NullLogger.Instance, default);
var manager = FoundryLocalManager.Instance;
// The full sample discovers and, if needed, registers execution providers here.
await manager.StartWebServiceAsync(default);

var catalog = await manager.GetCatalogAsync(default);
var catalogModel = await catalog.GetModelAsync(alias, default);
var isCached = await catalogModel.IsCachedAsync(default);
if (!isCached)
    await catalogModel.DownloadAsync(null, default);

await catalogModel.LoadAsync(default);
var key = new ApiKeyCredential("foundry-local");
var chatClient = new OpenAIClient(key, new OpenAIClientOptions
{
    Endpoint = new Uri(manager.Urls[0] + "/v1")
}).GetChatClient(catalogModel.Id);
```

ഏജന്റ് ഫംഗ്ഷനുകൾ പങ്കിട്ട `chatClient` ഉപയോഗിക്കുന്നു; അത് അതേ ഫയലിലാണ്. പൂർണ സാമ്പിൾ എക്സിക്യൂഷൻ പ്രൊവൈഡറുകളും കണ്ടെത്തുന്നു; ഹാർഡ്‌വെയർ ആക്സിലറേഷൻ സാധ്യമാക്കുന്ന റൺടൈം ഘടകങ്ങളാണവ.

</details>

> **പ്രധാന മാതൃക:** ഒരു മോഡൽ തിരഞ്ഞെടുക്കുക, ആവശ്യമെങ്കിൽ ഡൗൺലോഡ് ചെയ്യുക, അഭ്യർത്ഥനകൾ അയയ്ക്കുന്നതിന് മുമ്പ് ലോഡ് ചെയ്യുക. Python സാമ്പിൾ ലോഡ് ചെയ്തശേഷം വെബ് സേവനം ആരംഭിക്കുന്നു; JavaScript, C# സാമ്പിളുകൾ ആദ്യം അവ ആരംഭിക്കുന്നു. ഓരോന്നും ഡൈനാമിക്കായി നിശ്ചയിച്ച സേവന URL ഉപയോഗിക്കുന്നു.

---

### പരിശീലനം 4 - ഫീഡ്‌ബാക്ക് ലൂപ്പ് മനസ്സിലാക്കുക

ഈ പൈപ്പ്‌ലൈനിനെ "സ്മാർട്ട്" ആക്കുന്നത് ഫീഡ്‌ബാക്ക് ലൂപ്പാണ് - പുനരവലോകനത്തിനായി Editor-ന് ജോലി തിരികെ അയയ്ക്കാം. യുക്തിക്രമം പിന്തുടരുക:

```text
Orchestrator:
  1. researcher.research(topic, "No Feedback")    ← first pass
  2. product.findProducts(productContext)
  3. writer.write(research, products, assignment)  ← streams article
  4. Split article at "---" → article + writerFeedback
  5. editor.edit(article, writerFeedback)

  WHILE editor says "revise" AND retryCount < 2:
    6. researcher.research(topic, editor.researchFeedback)  ← refined
    7. writer.write(research, products, editor.editorFeedback)
    8. editor.edit(newArticle, newWriterFeedback)
    9. retryCount++
```

**പരിഗണിക്കേണ്ട ചോദ്യങ്ങൾ:**
- വീണ്ടും ശ്രമിക്കാനുള്ള പരിധി 2 ആയി നിശ്ചയിച്ചിരിക്കുന്നത് എന്തുകൊണ്ട്? അത് കൂട്ടിയാൽ എന്ത് സംഭവിക്കും?
- ഗവേഷകന് ലഭിക്കുന്നത് എന്തുകൊണ്ട് `researchFeedback` എന്നാൽ Writer-ന് ലഭിക്കുന്നത് `editorFeedback`?
- Editor എപ്പോഴും "പുനരവലോകനം ചെയ്യുക" എന്ന് പറഞ്ഞാൽ എന്ത് സംഭവിക്കും?

---

### പരിശീലനം 5 - ഒരു ഏജന്റിനെ മാറ്റുക

ഒരു ഏജന്റിന്റെ പെരുമാറ്റം മാറ്റി പൈപ്പ്‌ലൈനിൽ അതുണ്ടാക്കുന്ന സ്വാധീനം നിരീക്ഷിക്കുക:

| മാറ്റം | എന്ത് മാറ്റണം |
|-------------|----------------|
| **കൂടുതൽ കർശനമായ Editor** | കുറഞ്ഞത് ഒരു പുനരവലോകനമെങ്കിലും എപ്പോഴും ആവശ്യപ്പെടുന്ന വിധത്തിൽ Editor-ന്റെ സിസ്റ്റം പ്രോംപ്റ്റ് മാറ്റുക |
| **കൂടുതൽ ദൈർഘ്യമുള്ള ലേഖനങ്ങൾ** | Writer-ന്റെ പ്രോംപ്റ്റിലെ "800-1000 വാക്കുകൾ" എന്നത് "1500-2000 വാക്കുകൾ" എന്നാക്കി മാറ്റുക |
| **വ്യത്യസ്ത ഉൽപ്പന്നങ്ങൾ** | ഉൽപ്പന്ന കാറ്റലോഗിൽ ഉൽപ്പന്നങ്ങൾ ചേർക്കുകയോ മാറ്റുകയോ ചെയ്യുക |
| **പുതിയ ഗവേഷണ വിഷയം** | ഡിഫോൾട്ട് `researchContext` മറ്റൊരു വിഷയത്തിലേക്ക് മാറ്റുക |
| **JSON മാത്രം നൽകുന്ന ഗവേഷകൻ** | ഗവേഷകനെ 3-5 എന്നതിനു പകരം 10 ഇനങ്ങൾ നൽകുന്നവനാക്കുക |

> **നുറുങ്ങ്:** മൂന്ന് ഭാഷകളും ഒരേ ആർക്കിടെക്ചറാണ് നടപ്പാക്കുന്നത്; അതിനാൽ നിങ്ങൾക്ക് ഏറ്റവും പരിചിതമായ ഭാഷയിൽ ഒരേ മാറ്റം വരുത്താം.

---

### പരിശീലനം 6 - അഞ്ചാമത്തെ ഏജന്റിനെ ചേർക്കുക

ഒരു പുതിയ ഏജന്റിനെ ചേർത്ത് പൈപ്പ്‌ലൈൻ വിപുലീകരിക്കുക. ചില ആശയങ്ങൾ:

| ഏജന്റ് | പൈപ്പ്‌ലൈനിലെ സ്ഥാനം | ഉദ്ദേശ്യം |
|-------|-------------------|---------|
| **വസ്തുതാ പരിശോധനകൻ** | Writer-ന് ശേഷം, Editor-ന് മുമ്പ് | ഗവേഷണ ഡാറ്റയുമായി അവകാശവാദങ്ങൾ പരിശോധിക്കുക |
| **SEO ഒപ്റ്റിമൈസർ** | Editor അംഗീകരിച്ചതിന് ശേഷം | മെറ്റാ വിവരണം, കീവേഡുകൾ, സ്ലഗ് എന്നിവ ചേർക്കുക |
| **ഇലസ്ട്രേറ്റർ** | Editor അംഗീകരിച്ചതിന് ശേഷം | ലേഖനത്തിനായി ചിത്ര പ്രോംപ്റ്റുകൾ സൃഷ്ടിക്കുക |
| **വിവർത്തകൻ** | Editor അംഗീകരിച്ചതിന് ശേഷം | ലേഖനം മറ്റൊരു ഭാഷയിലേക്ക് വിവർത്തനം ചെയ്യുക |

**ഘട്ടങ്ങൾ:**
1. ഏജന്റിന്റെ സിസ്റ്റം പ്രോംപ്റ്റ് എഴുതുക
2. ഏജന്റ് ഫംഗ്ഷൻ സൃഷ്ടിക്കുക (നിങ്ങളുടെ ഭാഷയിലെ നിലവിലുള്ള മാതൃകയുമായി പൊരുത്തപ്പെടുന്ന)
3. ഓർക്കസ്ട്രേറ്ററിൽ ശരിയായ സ്ഥാനത്ത് അത് ചേർക്കുക
4. ഔട്ട്പുട്ട്/ലോഗിംഗ് പുതുക്കി പുതിയ ഏജന്റിന്റെ സംഭാവന കാണിക്കുക

---

## Foundry Local-ഉം ഏജന്റുകളും ഒരുമിച്ച് പ്രവർത്തിക്കുന്നത് എങ്ങനെ

ഈ ആപ്ലിക്കേഷൻ പ്രത്യേക ഏജന്റുകൾ സൃഷ്ടിക്കാൻ സാധാരണ ചാറ്റ് കോളുകളും ലക്ഷ്യബദ്ധമായ പ്രോംപ്റ്റുകളും ഉപയോഗിക്കുന്നു. ഓർക്കസ്ട്രേഷൻ ആപ്ലിക്കേഷനിലാണ് എഴുതിയിരിക്കുന്നത്; ഒരു ഏജന്റ് ഫ്രെയിംവർക്ക് അത് നൽകുന്നതല്ല:

| പാളി | ഘടകം | പങ്ക് |
|-------|-----------|------|
| **റൺടൈം** | Foundry Local | മോഡൽ ലോക്കലായി ഡൗൺലോഡ് ചെയ്യുകയും നിയന്ത്രിക്കുകയും ലഭ്യമാക്കുകയും ചെയ്യുന്നു |
| **ക്ലയന്റ്** | OpenAI SDK | ലോക്കൽ എൻഡ്‌പോയിന്റിലേക്ക് ചാറ്റ് കംപ്ലീഷനുകൾ അയയ്ക്കുന്നു |
| **ഏജന്റ്** | സിസ്റ്റം പ്രോംപ്റ്റ് + ചാറ്റ് കോൾ | ലക്ഷ്യബദ്ധമായ നിർദ്ദേശങ്ങളിലൂടെ പ്രത്യേക പെരുമാറ്റം |
| **ഓർക്കസ്ട്രേറ്റർ** | പൈപ്പ്‌ലൈൻ ഏകോപകൻ | ഡാറ്റാ പ്രവാഹം, ക്രമീകരണം, ഫീഡ്‌ബാക്ക് ലൂപ്പുകൾ എന്നിവ നിയന്ത്രിക്കുന്നു |

പ്രധാനമായ തിരിച്ചറിവ്: ലോക്കൽ എൻഡ്‌പോയിന്റിലും ഇതേ വിശാലമായ ഓർക്കസ്ട്രേഷൻ ആശയങ്ങൾ ഉപയോഗിക്കാം. മോഡലിന്റെ കഴിവുകൾ, ഔട്ട്പുട്ടിന്റെ ഗുണനിലവാരം, പിന്തുണയ്ക്കുന്ന API-കൾ എന്നിവ ക്ലൗഡ് സേവനത്തിൽ നിന്ന് വ്യത്യസ്തമായിരിക്കാം. ഫ്രെയിംവർക്ക് അധിഷ്ഠിതമായ മറ്റൊരു സമീപനത്തിന് കാണുക [Microsoft Agent Framework-നൊപ്പം Foundry Local](https://learn.microsoft.com/en-us/agent-framework/integrations/by-component/model-providers/foundry-local).

---

## പ്രധാന കാര്യങ്ങൾ

| ആശയം | നിങ്ങൾ പഠിച്ചത് |
|---------|-----------------|
| ആപ്ലിക്കേഷൻ ആർക്കിടെക്ചർ | പങ്കിട്ട കോൺഫിഗറേഷനും വേർതിരിച്ച ഏജന്റുകളുമുള്ള ബഹു-ഏജന്റ് ഉദാഹരണം എങ്ങനെ ക്രമീകരിക്കാം |
| മോഡൽ തയ്യാറാക്കൽ | ഒരു മോഡൽ എങ്ങനെ തിരഞ്ഞെടുക്കാം, കാഷെ ചെയ്യാം, ലോഡ് ചെയ്യാം, ബന്ധിപ്പിക്കാം |
| ഏജന്റുകളുടെ പ്രത്യേകത | 4 ഏജന്റുകൾക്കും ലക്ഷ്യബദ്ധമായ നിർദ്ദേശങ്ങളും പ്രത്യേക ഔട്ട്പുട്ട് ഫോർമാറ്റുമുണ്ട് |
| സ്ട്രീമിംഗ് ജനറേഷൻ | Writer തത്സമയം ടോക്കണുകൾ നൽകുന്നതിനാൽ പ്രതികരണക്ഷമമായ UI-കൾ സാധ്യമാകുന്നു |
| ഫീഡ്‌ബാക്ക് ലൂപ്പുകൾ | Editor-ന്റെ അടിസ്ഥാനത്തിലുള്ള വീണ്ടും ശ്രമം പുനരവലോകനങ്ങൾ ആവശ്യപ്പെടാം; എന്നിരുന്നാലും ഔട്ട്പുട്ട് പരിശോധിക്കേണ്ടതുണ്ട് |
| ബഹുഭാഷാ മാതൃകകൾ | Python, JavaScript, C എന്നിവയിൽ ഒരേ ആർക്കിടെക്ചർ പ്രവർത്തിക്കുന്നു# |
| ലോക്കൽ API | ലോക്കൽ ഇൻഫറൻസിനായി Foundry Local OpenAI-യുമായി പൊരുത്തപ്പെടുന്ന എൻഡ്‌പോയിന്റ് നൽകുന്നു |

---

## അടുത്ത ഘട്ടം

തുടരുക [ഭാഗം 8: മൂല്യനിർണയത്തെ നയമാക്കിയുള്ള വികസനം](part8-evaluation-led-development.md) ഗോൾഡൻ ഡാറ്റാസെറ്റുകൾ, നിയമാധിഷ്ഠിത പരിശോധനകൾ, LLM-നെ വിധികർത്താവായി ഉപയോഗിച്ചുള്ള സ്കോറിംഗ് എന്നിവ ഉപയോഗിച്ച് നിങ്ങളുടെ ഏജന്റുകൾക്കായി ക്രമബദ്ധമായ മൂല്യനിർണയ ചട്ടക്കൂട് നിർമ്മിക്കാൻ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**അറിയിപ്പ്**:
ഈ രേഖ AI പരിഭാഷാ സേവനം [Co-op Translator](https://github.com/Azure/co-op-translator) ഉപയോഗിച്ച് പരിഭാഷപ്പെടുത്തിയതാണ്. ഞങ്ങൾ കൃത്യതയ്ക്കായി ശ്രമിക്കുന്നുവെങ്കിലും, ഓട്ടോമേറ്റഡ് പരിഭാഷകളിൽ പിഴവുകൾ അല്ലെങ്കിൽ തെറ്റായ വിവരങ്ങൾ ഉണ്ടാകാൻ സാധ്യതയുണ്ട്. അതിന്റെ സ്വാഭാവിക ഭാഷയിലുള്ള അസൽ രേഖയാണ് പ്രാമാണികമായ ഉറവിടമായി പരിഗണിക്കേണ്ടത്. നിർണായകമായ വിവരങ്ങൾക്ക്, പ്രൊഫഷണൽ മനുഷ്യ പരിഭാഷ ശുപാർശ ചെയ്യുന്നു. ഈ പരിഭാഷ ഉപയോഗിച്ച് ഉണ്ടാകുന്ന തെറ്റിദ്ധാരണകൾ അല്ലെങ്കിൽ തെറ്റായ വ്യാഖ്യാനങ്ങൾക്കായി ഞങ്ങൾ ഉത്തരവാദികളല്ല.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->