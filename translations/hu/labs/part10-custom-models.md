![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 10. rész: Egyéni vagy Hugging Face-modellek használata a Foundry Localban

> **Cél:** Ismerje meg, hogyan fordítható le egy kompatibilis Hugging Face-modell ONNX-formátumba, hogyan regisztrálható a Foundry Localban, és hogyan használható a CLI, valamint az OpenAI-kompatibilis API.

## Áttekintés

A Foundry Local előre lefordított modellek katalógusával érkezik, de nem korlátozódik erre a listára. Néhány, a következő oldalon elérhető nyelvi modell: [Hugging Face](https://huggingface.co/) vagy helyben, PyTorchban tárolt / Safetensors-formátumú modell kompatibilis ONNX Runtime GenAI-modellé alakítható. A támogatás a modell architektúrájától, a konverziós eszközöktől és a célhardvertől függ.

Az alábbi gyakorlatok bemutatják az **ONNX Runtime GenAI Model Builder**. A Microsoft az [Olive-ot is dokumentálja a modellek fordításához](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) és azt javasolja, hogy ellenőrizze az aktuális, modellspecifikus útmutatókat. A konverziós parancsok és a támogatott architektúrák kiadásonként változhatnak.

Ez a labor a Hugging Face-ről származó **Qwen/Qwen3-0.6B** modellt használja példaként. A példához le kell tölteni a modellt, és nem ellenőriztük újra az összes jelenlegi Model Builder-kiadással. Ha a konverzió sikertelen, folytatás előtt olvassa el az aktuális [Foundry Local-fordítási útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) és a modell útmutatóját.

---

## Tanulási célok

A labor végére képes lesz a következőkre:

- Elmagyarázni, miért hasznos az egyéni modellek fordítása, és mikor lehet rá szükség
- Telepíteni az ONNX Runtime GenAI Model Buildert
- Egyetlen paranccsal optimalizált ONNX-formátumba fordítani egy Hugging Face-modellt
- Megérteni a fordítás fontos paramétereit (végrehajtási szolgáltató, pontosság)
- Modell-metaadatok létrehozása az SDK gyorsítótár-felderítéséhez
- Kompatibilis lefordított modell regisztrálása a Foundry Local CLI-vel
- Következtetés futtatása az egyéni modellen a CLI, a REST API és az OpenAI SDK használatával

---

## Előfeltételek

| Követelmény | Részletek |
|-------------|---------|
| **Foundry Local CLI** | Telepítve és a következőn: `PATH` ([1. rész](part1-getting-started.md)) |
| **Python 3.11–3.14** | A műhelymunka által támogatott Python-verziótartomány; a Buildernek saját verziókövetelményei is vannak |
| **pip** | Python-csomagkezelő |
| **Lemezterület** | Legalább 5 GB szabad hely a forrás- és lefordított modellfájlok számára |
| **Hugging Face-fiók** | Egyes modellek letöltése előtt el kell fogadnia a licencet. A Qwen3-0.6B az Apache 2.0 licencet használja, és ingyenesen elérhető. |

---

## Környezet beállítása

A modellfordításhoz több nagy Python-csomag szükséges (PyTorch, ONNX Runtime GenAI, Transformers). Hozzon létre külön virtuális környezetet, hogy ezek ne zavarják a rendszer Python-telepítését vagy más projektjeit.

```bash
# From the repository root
python -m venv .venv
```

Aktiválja a környezetet:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Frissítse a pipet a függőségek feloldásával kapcsolatos problémák elkerüléséhez:

```bash
python -m pip install --upgrade pip
```

> **Tipp:** Ha már rendelkezik egy korábbi laborból származó `.venv` elemmel, azt újra felhasználhatja. Folytatás előtt csak győződjön meg arról, hogy aktiválta.

---

## Alapfogalom: a fordítási folyamat

A Foundry Localnak ONNX-formátumú, ONNX Runtime GenAI-konfigurációval rendelkező modellekre van szüksége. A Hugging Face-en található nyílt forráskódú modellek többségét PyTorch- vagy Safetensors-súlyokként terjesztik, ezért konverzióra van szükség.

![Egyéni modell fordítási folyamata](../../../images/custom-model-pipeline.svg)

### Mit végez a Model Builder?

1. **Letölti** a forrásmodellt a Hugging Face-ről (vagy beolvassa egy helyi elérési útról).
2. **Átalakítja** a PyTorch- vagy / Safetensors-súlyokat ONNX-formátumba.
3. **Kvantilálja** a modellt alacsonyabb pontosságú formátumra (például int4-re) a memóriahasználat csökkentése és az átviteli sebesség növelése érdekében.
4. **Előállítja** az ONNX Runtime GenAI-konfigurációt (`genai_config.json`), a csevegéssablont (`chat_template.jinja`)és az összes tokenizálófájlt, hogy a Foundry Local betölthesse és kiszolgálhassa a modellt.

### ONNX Runtime GenAI Model Builder vagy Microsoft Olive

Előfordulhat, hogy a **Microsoft Olive** eszközre is hivatkoznak a modelloptimalizálás alternatívájaként. Mindkét eszköz képes ONNX-modelleket előállítani, de eltérő célokat szolgálnak, és más-más előnyökkel, illetve kompromisszumokkal járnak:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Csomag** | `onnxruntime-genai` | `olive-ai` |
| **Elsődleges cél** | Generatív AI-modellek átalakítása és kvantálása ONNX Runtime GenAI-következtetéshez | Végpontok közötti modelloptimalizálási keretrendszer, amely számos háttérrendszert és hardvercélt támogat |
| **Könnyű használat** | Egyetlen parancs — egy lépésben végzett konverzió és kvantálás | Munkafolyamat-alapú — YAML-lel konfigurálható, többlépéses folyamatok/JSON |
| **Kimeneti formátum** | ONNX Runtime GenAI-formátum | Általános ONNX, ONNX Runtime GenAI vagy a munkafolyamattól függően más formátumok |
| **Hardvercélok** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN és mások |
| **Kvantálási lehetőségek** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16, valamint gráfoptimalizálások és rétegenkénti finomhangolás |
| **Modelltípusok** | Generatív AI-modellek (LLM-ek, SLM-ek) | Bármely ONNX-formátumba konvertálható modell (képfeldolgozás, NLP, hang, multimodális) |
| **Erre a legalkalmasabb** | Gyors fordítás egyetlen modellhez helyi következtetés céljára | Finomhangolt optimalizálást igénylő éles munkafolyamatok |
| **Függőségek mérete** | Közepes (PyTorch, Transformers, ONNX Runtime) | Nagyobb (az Olive-keretrendszerrel és munkafolyamatonként opcionális bővítményekkel) |
| **Foundry Local-integráció** | Kompatibilis eszközökre és regisztrációra van szükség | A kiválasztott útmutatótól és kimeneti formátumtól függ |

> **Megjegyzés:** A Model Builder kimenete és a hardvertámogatás a verziótól és a modelltől függ. Az aktuális [Foundry Local-fordítási útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) az Olive-ot használja; tekintse meg ezt és az [Olive-dokumentációt](https://microsoft.github.io/Olive/) az aktuális konverziós folyamatról szóló információkért. A fordítási útmutatóban hivatkozott recepttár az ellenőrzés időpontjában nem volt elérhető.

> **Megjegyzés:** A laborban szereplő Qwen3-konverziót és az azt követő regisztrációt nem ellenőriztük újra a jelenlegi eszközökkel, végpontok közötti módon. Ha ezek nem működnek, használja az aktuális Foundry Local-fordítási útmutatót és az abban támogatott receptet.

---

## Laborfeladatok

### 1. feladat: Az ONNX Runtime GenAI Model Builder telepítése

Telepítse az ONNX Runtime GenAI-csomagot, amely tartalmazza a Model Builder eszközt:

```bash
pip install onnxruntime-genai
```

Ellenőrizze a telepítést azzal, hogy megnézi, elérhető-e a Model Builder:

```bash
python -m onnxruntime_genai.models.builder --help
```

A súgókimenetben olyan paraméterek listájának kell megjelennie, mint a `-m` (modell neve), `-o` (kimeneti útvonal), `-p` (pontosság)és a `-e` (végrehajtási szolgáltató).

> **Megjegyzés:** A Model Builder a PyTorch, a Transformers, az ONNX IR és más csomagoktól függ. Előfordulhat, hogy önmagában a `onnxruntime-genai` csomag nem telepíti a Builder függőségeit. Ha a súgóparancs hiányzó modult jelez, telepítse a szükséges függőségeket a jóváhagyott csomagforrásból, majd próbálkozzon újra.

Csak megbízható forrásokból töltsön le modelleket, és ellenőrizze a licenceiket. A Builder `hf_remote=true` beállítása lehetővé teszi a modell által biztosított kód futtatását; hagyja kikapcsolva, hacsak nem ellenőrizte és nem bízik meg ebben a kódban. Lásd a [Builder dokumentációját](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### 2. feladat: A Qwen3-0.6B fordítása CPU-ra

Futtassa a következő parancsot a Qwen3-0.6B modell Hugging Face-ről történő letöltéséhez és CPU-s következtetésre, int4-kvantálással való lefordításához:

**macOS / Linux:**
```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3 \
    -p int4 \
    -e cpu \
    --extra_options hf_token=false
```

**Windows (PowerShell):**
```powershell
python -m onnxruntime_genai.models.builder `
    -m Qwen/Qwen3-0.6B `
    -o models/qwen3 `
    -p int4 `
    -e cpu `
    --extra_options hf_token=false
```

#### Az egyes paraméterek szerepe

| Paraméter | Cél | Használt érték |
|-----------|---------|------------|
| `-m` | A Hugging Face-modell azonosítója vagy egy helyi könyvtár elérési útja | `Qwen/Qwen3-0.6B` |
| `-o` | A könyvtár, ahová a lefordított ONNX-modell mentésre kerül | `models/qwen3` |
| `-p` | A fordítás során alkalmazott kvantálási pontosság | `int4` |
| `-e` | ONNX Runtime végrehajtási szolgáltató (célhardver) | `cpu` |
| `--extra_options hf_token=false` | Kihagyja a Hugging Face-hitelesítést (nyilvános modellekhez megfelelő) | `hf_token=false` |

A fordítási idő és a memóriahasználat a hardvertől, a modelltől és a Builder verziójától függ.

A parancs befejeződése után egy `models/qwen3` könyvtárnak kell megjelennie, benne a lefordított modellfájlokkal. Ellenőrizze a kimenetet:

```bash
ls models/qwen3
```

Ellenőrizze, hogy található-e benne `genai_config.json`, ONNX-modellerőforrás és tokenizáló-konfiguráció. A fájlnevek és a kiegészítő fájlok modellenként és Builder-verziónként eltérhetnek.

---

### 3. feladat: Fordítás GPU-ra (Nem kötelező)

Ha CUDA-t támogató NVIDIA GPU-val rendelkezik, gyorsabb következtetéshez lefordíthat egy GPU-ra optimalizált változatot:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Megjegyzés:** A GPU-s fordításhoz `onnxruntime-gpu` és működő CUDA-telepítés szükséges. Ha ezek nem állnak rendelkezésre, a Model Builder hibát jelez. Ezt a feladatot kihagyhatja, és folytathatja a CPU-s változattal.

#### Hardverspecifikus fordítási referencia

| Cél | Végrehajtási szolgáltató (`-e`) | Ajánlott pontosság (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` vagy `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` vagy `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### A pontossági értékek közötti kompromisszumok

| Pontosság | Méret | Megfontolások |
|-----------|------|----------------|
| `fp32` | Nagyobb | Alapérték; hasonlítsa össze saját hardverén |
| `fp16` | Kisebb, mint az fp32 | Gyakran megfelelő a támogatott GPU-hardverekhez |
| `int8` | Kisebb súlyok | Mérje meg a modell minőségét és sebességét |
| `int4` | Kisebb súlyok | Mérje meg a modell minőségét és sebességét |

A kvantálás modellenként és eszközönként eltérően befolyásolhatja a minőséget és a teljesítményt. Végezzen összehasonlító méréseket a modell és a végrehajtási szolgáltató által támogatott lehetőségekkel.

A Builder támogatott CUDA-konfigurációk esetén a `--extra_options use_cuda_bf16=true` lehetőséget is biztosít BF16 bemeneti és kimeneti típusokhoz. A modell- és verziókorlátozásokat a [Builder referenciájában](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) ellenőrizze; a BF16 nem helyettesíti általánosan a fenti `-p` értékeket.

---

### 4. feladat: A modellkonfiguráció vizsgálata

A lefordított könyvtárnak tartalmaznia kell a következőt: `genai_config.json` valamint a modell tokenizáló- és csevegéssablon-fájljait. A pontos fájlok és a sablon formátuma a modelltől és a konverziós eszköztől függ. Ha a kimenet eltér, tekintse meg az [aktuális fordítási útmutatót](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### 1. lépés: A lefordított kimenet vizsgálata

Sorolja fel a lefordított modellkönyvtár tartalmát:

```bash
ls models/qwen3
```

Ellenőrizze, hogy megtalálhatók-e az előállított ONNX-eszközök, a `genai_config.json`és a tokenizáló fájljai. Előfordulhat, hogy nincs külön csevegéssablon-fájl.

#### 2. lépés: Metaadatok létrehozása az SDK gyorsítótár-felderítéséhez

Az aktuális fordítási útmutató egy `inference_model.json` fájlt használ a lefordított modell elnevezésére az SDK gyorsítótár-felderítéséhez. Hozzon létre egy `generate_model_metadata.py` **nevű Python-szkriptet a tároló gyökérkönyvtárában**:

```python
import json
from pathlib import Path

metadata_path = Path("models/qwen3/inference_model.json")
metadata_path.write_text(
    json.dumps({"Name": "qwen3-workshop:1"}, indent=2),
    encoding="utf-8",
)
print(f"Model metadata written to {metadata_path}")
```

Futtassa a szkriptet a tároló gyökérkönyvtárából:

```bash
python generate_model_metadata.py
```

A `Name` azonosítja az SDK gyorsítótár-példájához lefordított modellt. A 6. feladat CLI-regisztrációja ugyanezt az egyedi nevet használja, hogy ne keverje össze a katalógus `qwen3-0.6b` modelljével.

#### 3. lépés: A konfiguráció ellenőrzése

Nyissa meg a következőt: `models/qwen3/inference_model.json` és ellenőrizze, hogy tartalmazza-e a `Name` mezőt. A modell tokenizáló- és csevegéssablon-fájljai különállnak ettől a metaadattól.

---

### 5. feladat: A modellkönyvtár struktúrájának ellenőrzése

A Model Builder az összes lefordított fájlt közvetlenül a megadott kimeneti könyvtárba helyezi. Ellenőrizze, hogy a végső struktúra megfelelő-e:

```bash
ls models/qwen3
```

A könyvtárban az alábbiakhoz hasonló fájlok lehetnek; a nevük és a kiegészítő fájlok a Buildertől és a modelltől függenek:

```
models/
  qwen3/
    model.onnx
    model.onnx.data
    tokenizer.json
    tokenizer_config.json
    genai_config.json
    inference_model.json      (metadata created in Exercise 4)
```

A CLI-nek kompatibilis könyvtárra van szüksége, amely tartalmazza a következőt: `genai_config.json` és annak modell-erőforrásait.

---

### 6. feladat: A modell regisztrálása a CLI-vel

Regisztrálja a lefordított mappát egy külön modellazonosító használatával. A regisztráció a meglévő fájlokra hivatkozik; nem másolja őket a gyorsítótárba:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Vizsgálja meg a regisztrált modellt:

```bash
foundry model info qwen3-workshop:1
```

A regisztráció használata alatt hagyja a lefordított könyvtárat a helyén. `foundry cache cd` módosítja a gyorsítótár könyvtárát; nem regisztrál modellt.

---

### 7. feladat: Az egyéni modell futtatása a CLI-vel

Indítson interaktív csevegést a regisztrált modellazonosítóval:

```bash
foundry run qwen3-workshop:1 --verbose
```

A `--verbose` jelző további diagnosztikai információkat jelenít meg, ami hasznos egy egyéni modell első tesztelésekor. Ha a modell sikeresen betöltődik, megjelenik egy interaktív parancssor. Próbáljon ki néhány üzenetet:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

A munkamenet befejezéséhez írja be: `exit` vagy nyomja meg ezt: `Ctrl+C` .

> **Hibaelhárítás:** Ha a modell nem töltődik be, ellenőrizze a következőket:
> - A `genai_config.json` fájlt a modellépítő hozta létre.
> - A lefordított mappa továbbra is az itt megadott elérési úton található: `foundry model register`.
> - Az ONNX-modellfájlok a megfelelő könyvtárban vannak.
> - Elegendő szabad RAM áll rendelkezésre a modellhez, a futtatókörnyezethez és a kiválasztott végrehajtási szolgáltatóhoz.
> - Ha a modell `<think>...</think>` címkéket bocsát ki, ellenőrizze a modellspecifikus dokumentációban és a csevegési sablonban a támogatott gondolkodási beállításokat.

---

### 8. gyakorlat: Az egyéni modell lekérdezése a REST API-n keresztül

Ha kilépett az interaktív munkamenetből a 7. gyakorlatban, előfordulhat, hogy a modell már nincs betöltve. Először indítsa el a Foundry Local szolgáltatást, és töltse be a modellt:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Ellenőrizze, melyik porton fut a szolgáltatás:

```bash
foundry server status
```

Ezután küldjön egy kérést (a `5273` értéket cserélje ki a tényleges portra, ha az eltér):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Megjegyzés Windowshoz:** A fenti `curl` parancs bash-szintaxist használ. Windows rendszeren használja helyette az alábbi PowerShell `Invoke-RestMethod` parancsmagot.

**PowerShell:**

```powershell
$body = @{
    model = "qwen3-workshop:1"
    messages = @(
        @{ role = "user"; content = "What are three interesting facts about honeybees?" }
    )
    temperature = 0.7
    max_tokens = 200
} | ConvertTo-Json -Depth 3

Invoke-RestMethod -Uri "http://localhost:5273/v1/chat/completions" `
    -Method Post `
    -ContentType "application/json" `
    -Body $body
```

---

### 9. gyakorlat: Az egyéni modell használata az OpenAI SDK-val

Az egyéni modellhez pontosan ugyanazzal az OpenAI SDK-kóddal csatlakozhat, amelyet a beépített modellekhez használt (lásd: [3. rész](part3-sdk-and-apis.md)). Az egyetlen különbség a modell neve.

Minden példában cserélje ki ezt: `5273` arra a portra, amelyet a `foundry server status` jelzett a 8. gyakorlatban. A kérés végrehajtása közben hagyja futni a szolgáltatást, és tartsa betöltve a regisztrált modellt.

<details>
<summary><b>Python</b></summary>

```python
"""Chat with a custom-compiled model via Foundry Local."""

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:5273/v1",
    api_key="foundry-local",  # Foundry Local does not validate API keys
)

response = client.chat.completions.create(
    model="qwen3-workshop:1",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Explain how bees make honey, in three sentences."},
    ],
    temperature=0.7,
    max_tokens=200,
)

print(response.choices[0].message.content)
```

</details>

<details>
<summary><b>JavaScript</b></summary>

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "http://localhost:5273/v1",
  apiKey: "foundry-local", // Foundry Local does not validate API keys
});

const response = await client.chat.completions.create({
  model: "qwen3-workshop:1",
  messages: [
    { role: "system", content: "You are a helpful assistant." },
    { role: "user", content: "Explain how bees make honey, in three sentences." },
  ],
  temperature: 0.7,
  max_tokens: 200,
});

console.log(response.choices[0].message.content);
```

</details>

<details>
<summary><b>C#</b></summary>

```csharp
using OpenAI;
using OpenAI.Chat;
using System.ClientModel;

var client = new OpenAIClient(
    new ApiKeyCredential("foundry-local"),
    new OpenAIClientOptions
    {
        Endpoint = new Uri("http://localhost:5273/v1"),
    });
var chatClient = client.GetChatClient("qwen3-workshop:1");

var response = await chatClient.CompleteChatAsync(
    new ChatMessage[]
    {
        new SystemChatMessage("You are a helpful assistant."),
        new UserChatMessage("Explain how bees make honey, in three sentences."),
    },
    new ChatCompletionOptions
    {
        Temperature = 0.7f,
        MaxOutputTokenCount = 200,
    });

Console.WriteLine(response.Value.Content[0].Text);
```

</details>

> **Lényeg:** A kompatibilis regisztrált modellek ugyanazt a helyi API-t használják. Az egyes modellek eltérő funkciókat és kérési paramétereket támogathatnak.

---

### 10. gyakorlat: Az egyéni modell tesztelése a Foundry Local SDK-val

A CLI-regisztráció és az SDK által kezelt modellkatalógus két különböző módja az egyéni modell megtalálásának. Az SDK által kezelt következtetés megismeréséhez használja a Python-, JavaScript- vagy C# példákat az alábbi útmutatóban: [aktuális fordítási útmutató](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Állítsa az SDK modellgyorsítótárának könyvtárát a lefordított modellkönyvtár **szülőkönyvtárára** , válassza ki a gyorsítótárazott modellek közül ezt: `qwen3-workshop:1` , majd használat után távolítsa el a memóriából. Az útmutató példái más modellnevet és elérési utat használnak, ezért mindkettőt igazítsa ehhez a gyakorlathoz. Az SDK gyorsítótár-felderítését és a Qwen3 konvertálását nem ellenőrizték újra teljes körűen ehhez a workshophoz.

---

## A lefordítandó modell kiválasztása

Ebben a gyakorlatban a Qwen3-0.6B szolgál referenciapéldaként, mert kicsi, gyorsan lefordítható és szabadon elérhető az Apache 2.0 licenc alapján. Számos más modellt is lefordíthat azonban. Íme néhány javaslat:

| Modell | Hugging Face-azonosító | Paraméterek | Licenc | Megjegyzések |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Nagyon kicsi, gyorsan fordítható, tesztelésre alkalmas |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Jobb minőség, továbbra is gyorsan fordítható |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Kiváló minőség, több RAM-ot igényel |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | A licenc elfogadása szükséges a Hugging Face-en |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Kiváló minőség, nagyobb letöltés és hosszabb fordítási idő |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Már szerepel a Foundry Local katalógusában (összehasonlításhoz hasznos) |

> **Emlékeztető a licencekre:** Használat előtt mindig ellenőrizze a modell licencét a Hugging Face-en. Egyes modelleknél (például a Llamánál) letöltés előtt el kell fogadnia egy licencszerződést, és hitelesítenie kell magát ezzel: `huggingface-cli login` .

---

## Alapfogalmak: Mikor használjon egyéni modelleket?

| Helyzet | Miért érdemes saját modellt fordítani? |
|----------|----------------------|
| **Egy szükséges modell nem szerepel a katalógusban** | A Foundry Local katalógusának tartalmát válogatják. Ha a kívánt modell nem szerepel benne, fordítsa le saját maga. |
| **Finomhangolt modellek** | Ha egy modellt szakterületi adatokkal finomhangolt, saját magának kell lefordítania a súlyokat. |
| **Egyedi kvantálási követelmények** | Szüksége lehet a katalógus alapértelmezett beállításától eltérő pontosságra vagy kvantálási stratégiára. |
| **Újabb modellkiadások** | Amikor egy új modell megjelenik a Hugging Face-en, lehet, hogy még nem szerepel a Foundry Local katalógusában. Ha saját maga fordítja le, azonnal hozzáférhet. |
| **Kutatás és kísérletezés** | Különböző modellarchitektúrák, méretek vagy konfigurációk helyi kipróbálása, mielőtt döntést hozna az éles használatról. |

---

## Összefoglalás

Ebben a gyakorlatban megtanulta a következőket:

| Lépés | Elvégzett feladat |
|------|-------------|
| 1 | Az ONNX Runtime GenAI modellépítő telepítése |
| 2 | A következő lefordítása: `Qwen/Qwen3-0.6B` a Hugging Face-ről optimalizált ONNX-modellé |
| 3 | Modellmetaadatok létrehozása az SDK gyorsítótár-felderítéséhez |
| 4 | A lefordított modell regisztrálása a CLI-vel |
| 5 | Interaktív csevegés az egyéni modellel a CLI-n keresztül |
| 6 | A modell lekérdezése az OpenAI-kompatibilis REST API-n keresztül |
| 7 | Csatlakozás Pythonból, JavaScriptből és C# nyelvből az OpenAI SDK használatával |
| 8 | Az egyéni modellekhez készült aktuális SDK-példák megismerése |

A kompatibilis modellekhez támogatott architektúra, ONNX Runtime GenAI-fájlok és megfelelő konfiguráció szükséges. Az OpenAI-kompatibilis API lehetővé teszi, hogy a kliensek a helyi szolgáltatáson keresztül használjanak egy regisztrált modellt.

---

## Fő tanulságok

| Fogalom | Részletek |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Egyetlen paranccsal alakítja át a Hugging Face-modelleket ONNX formátumba, kvantálással együtt |
| ONNX formátum | A Foundry Local ONNX Runtime GenAI-konfigurációval rendelkező ONNX-modelleket igényel |
| Csevegési sablonok | A modell tokenizálója és sablonja határozza meg a promptok formázását |
| Célhardverek | Fordítás CPU-ra, NVIDIA GPU-ra (CUDA), DirectML-re (Windows GPU)vagy WebGPU-ra a hardvertől függően |
| Kvantálás | Az alacsonyabb pontosság (int4) csökkenti a méretet és növeli a sebességet némi pontosságvesztés árán; az fp16 megőrzi a kiváló minőséget GPU-kon |
| API-kompatibilitás | Az egyéni modellek ugyanazt az OpenAI-kompatibilis API-t használják, mint a beépített modellek |
| Foundry Local SDK | Az egyéni modell felderítéséhez konfigurálja az SDK gyorsítótárát vagy helyi katalógusát |

---

## További olvasnivalók

| Forrás | Hivatkozás |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Local útmutató egyéni modellekhez | [Modellek fordítása Foundry Localhoz](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3 modellcsalád | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive dokumentáció | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Következő lépések

Folytassa itt: [11. rész: Eszközhívás helyi modellekkel](part11-tool-calling.md) és ismerje meg, hogyan teheti lehetővé, hogy helyi modelljei külső függvényeket hívjanak meg.

[← 9. rész: Hangátírás Whisperrel](part9-whisper-voice-transcription.md) | [11. rész: Eszközhívás →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->