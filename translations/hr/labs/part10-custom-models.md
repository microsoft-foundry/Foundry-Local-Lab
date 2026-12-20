![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Dio 10: Korištenje prilagođenih modela ili modela s Hugging Facea uz Foundry Local

> **Cilj:** Istražite kako kompilirati kompatibilan model s Hugging Facea u format ONNX, registrirati ga u Foundry Localu te koristiti CLI i API kompatibilan s OpenAI-jem.

## Pregled

Foundry Local isporučuje se s katalogom unaprijed kompiliranih modela, ali niste ograničeni na taj popis. Neki jezični modeli dostupni na [Hugging Faceu](https://huggingface.co/) ili lokalno pohranjeni u formatu PyTorch / Safetensors mogu se pretvoriti u kompatibilan model ONNX Runtime GenAI. Podrška ovisi o arhitekturi modela, alatima za pretvorbu i ciljnom hardveru.

Vježbe u nastavku istražuju **ONNX Runtime GenAI Model Builder**. Microsoft također dokumentira [Olive za kompilaciju modela](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) i preporučuje provjeru aktualnih recepata za pojedine modele. Naredbe za pretvorbu i podržane arhitekture mogu se mijenjati između izdanja.

Ovaj laboratorij koristi **Qwen/Qwen3-0.6B** s Hugging Facea kao primjer. Za ovaj je primjer potrebno preuzeti model, a nije ponovno provjeren sa svakim trenutačnim izdanjem alata za izradu modela. Ako pretvorba ne uspije, prije nastavka pogledajte aktualni [vodič za kompilaciju u Foundry Localu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) i recept za taj model.

---

## Ciljevi učenja

Do kraja ovog laboratorija moći ćete:

- objasniti zašto je kompilacija prilagođenih modela korisna i kada bi vam mogla zatrebati
- instalirati alat za izradu modela ONNX Runtime GenAI
- kompilirati model s Hugging Facea u optimizirani format ONNX jednom naredbom
- razumjeti ključne parametre kompilacije (pružatelj izvršavanja, preciznost)
- izraditi metapodatke za otkrivanje predmemorije SDK-a
- registrirati kompatibilan kompilirani model pomoću CLI-ja Foundry Local
- pokrenuti zaključivanje pomoću prilagođenog modela s CLI-jem, REST API-jem i OpenAI SDK-om

---

## Preduvjeti

| Zahtjev | Pojedinosti |
|-------------|---------|
| **CLI Foundry Local** | Instaliran i dostupan na vašem `PATH` ([Dio 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Podržani raspon verzija Pythona za radionicu; alat za izradu modela ima i vlastite zahtjeve za verziju |
| **pip** | Upravitelj paketa za Python |
| **Prostor na disku** | Najmanje 5 GB slobodnog prostora za izvorne datoteke modela i kompilirani model |
| **Račun za Hugging Face** | Za neke je modele potrebno prihvatiti licencu prije preuzimanja. Qwen3-0.6B koristi licencu Apache 2.0 i dostupan je besplatno. |

---

## Postavljanje okruženja

Za kompilaciju modela potrebno je nekoliko velikih Python paketa (PyTorch, ONNX Runtime GenAI, Transformers). Izradite namjensko virtualno okruženje kako ti paketi ne bi ometali sistemski Python ni druge projekte.

```bash
# From the repository root
python -m venv .venv
```

Aktivirajte okruženje:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Nadogradite pip kako biste izbjegli probleme s razrješavanjem ovisnosti:

```bash
python -m pip install --upgrade pip
```

> **Savjet:** Ako već imate `.venv` iz ranijih laboratorija, možete ga ponovno upotrijebiti. Prije nastavka provjerite je li aktivirano.

---

## Pojam: proces kompilacije

Foundry Local zahtijeva modele u formatu ONNX s konfiguracijom za ONNX Runtime GenAI. Većina modela otvorenog koda na Hugging Faceu distribuira se kao težine PyTorch ili Safetensors, pa je potreban korak pretvorbe.

![Proces kompilacije prilagođenog modela](../../../images/custom-model-pipeline.svg)

### Što radi alat za izradu modela?

1. **Preuzima** izvorni model s Hugging Facea (ili ga učitava s lokalne putanje).
2. **Pretvara** težine PyTorch / ili Safetensors u format ONNX.
3. **Kvantizira** model na nižu preciznost (primjerice, int4) kako bi smanjio upotrebu memorije i povećao propusnost.
4. **Generira** konfiguraciju za ONNX Runtime GenAI (`genai_config.json`), predložak za razgovor (`chat_template.jinja`)i sve datoteke tokenizatora kako bi Foundry Local mogao učitati model i posluživati ga.

### ONNX Runtime GenAI Model Builder u usporedbi s Microsoft Oliveom

Možda ćete naići na spominjanje **Microsoft Olivea** kao alternativnog alata za optimizaciju modela. Oba alata mogu proizvesti modele ONNX, ali služe različitim svrhama i imaju različite kompromise:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paket** | `onnxruntime-genai` | `olive-ai` |
| **Primarna svrha** | Pretvaranje i kvantizacija generativnih AI modela za zaključivanje pomoću ONNX Runtime GenAI | Okvir za optimizaciju modela od početka do kraja koji podržava brojne pozadinske sustave i ciljne hardverske platforme |
| **Jednostavnost upotrebe** | Jedna naredba — pretvorba i kvantizacija u jednom koraku | Temeljen na tijekovima rada — prilagodljivi višestruki prolazi konfiguriraju se pomoću YAML-a/JSON |
| **Izlazni format** | Format ONNX Runtime GenAI | Generički ONNX, ONNX Runtime GenAI ili drugi formati, ovisno o tijeku rada |
| **Ciljne hardverske platforme** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN i druge |
| **Mogućnosti kvantizacije** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 te optimizacije grafa i podešavanje po slojevima |
| **Opseg modela** | Generativni AI modeli (LLM-ovi, SLM-ovi) | Bilo koji model koji se može pretvoriti u ONNX (računalni vid, NLP, zvuk, multimodalni modeli) |
| **Najprikladnije za** | Brzu kompilaciju pojedinačnog modela za lokalno zaključivanje | Produkcijske tijekove rada koji zahtijevaju preciznu kontrolu optimizacije |
| **Opseg ovisnosti** | Umjeren (PyTorch, Transformers, ONNX Runtime) | Veći (uključuje okvir Olive i dodatne neobavezne pakete za pojedine tijekove rada) |
| **Integracija s Foundry Localom** | Potrebni su kompatibilni resursi i registracija | Ovisi o odabranom receptu i izlaznom formatu |

> **Napomena:** Izlaz alata Model Builder i podrška za hardver razlikuju se ovisno o verziji i modelu. Aktualni [vodič za kompilaciju u Foundry Localu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) koristi Olive; provjerite ga i [dokumentaciju za Olive](https://microsoft.github.io/Olive/) za aktualan postupak pretvorbe. Repozitorij recepata na koji vodič za kompilaciju upućuje nije bio dostupan u trenutku provjere.

> **Napomena:** Pretvorba modela Qwen3 i naknadna registracija u ovom laboratoriju nisu ponovno provjerene od početka do kraja s aktualnim alatima. Ako ne uspiju, upotrijebite aktualni vodič za kompilaciju u Foundry Localu i recept koji on podržava.

---

## Laboratorijske vježbe

### Vježba 1: Instalirajte ONNX Runtime GenAI Model Builder

Instalirajte paket ONNX Runtime GenAI koji sadrži alat za izradu modela:

```bash
pip install onnxruntime-genai
```

Provjerite instalaciju tako da potvrdite dostupnost alata za izradu modela:

```bash
python -m onnxruntime_genai.models.builder --help
```

Trebali biste vidjeti izlaz pomoći s popisom parametara kao što su `-m` (naziv modela), `-o` (izlazna putanja), `-p` (preciznost), i `-e` (pružatelj izvršavanja).

> **Napomena:** Alat za izradu modela ovisi o PyTorchu, Transformersu, ONNX IR-u i drugim paketima. Sam paket `onnxruntime-genai` možda neće instalirati te ovisnosti alata za izradu. Ako se pri pokretanju naredbe pomoći prijavi nedostajući modul, instalirajte potrebne ovisnosti iz odobrenog izvora paketa i pokušajte ponovno.

Modele preuzimajte samo iz izvora kojima vjerujete i provjerite njihove licence. Opcija `hf_remote=true` alata za izradu omogućuje pokretanje koda koji je priložio model; ostavite je onemogućenom osim ako taj kod niste pregledali i ako mu vjerujete. Pogledajte [dokumentaciju alata za izradu](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Vježba 2: Kompilirajte Qwen3-0.6B za CPU

Pokrenite sljedeću naredbu da biste preuzeli model Qwen3-0.6B s Hugging Facea i kompilirali ga za zaključivanje na CPU-u uz kvantizaciju int4:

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

#### Što radi svaki parametar

| Parametar | Svrha | Upotrijebljena vrijednost |
|-----------|---------|------------|
| `-m` | ID modela na Hugging Faceu ili putanja do lokalnog direktorija | `Qwen/Qwen3-0.6B` |
| `-o` | Direktorij u koji će se spremiti kompilirani model ONNX | `models/qwen3` |
| `-p` | Preciznost kvantizacije primijenjena tijekom kompilacije | `int4` |
| `-e` | Pružatelj izvršavanja ONNX Runtime (ciljni hardver) | `cpu` |
| `--extra_options hf_token=false` | Preskače autentifikaciju na Hugging Faceu (prikladno za javne modele) | `hf_token=false` |

Vrijeme kompilacije i potrošnja memorije ovise o hardveru, modelu i verziji alata za izradu.

Po dovršetku naredbe trebali biste vidjeti direktorij `models/qwen3` koji sadrži datoteke kompiliranog modela. Provjerite izlaz:

```bash
ls models/qwen3
```

Provjerite postoje li `genai_config.json`, resursi modela ONNX i konfiguracija tokenizatora. Nazivi i prateće datoteke mogu se razlikovati ovisno o modelu i verziji alata za izradu.

---

### Vježba 3: Kompilirajte za GPU (Neobavezno)

Ako imate NVIDIA GPU s podrškom za CUDA, možete kompilirati inačicu optimiziranu za GPU radi bržeg zaključivanja:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Napomena:** Za kompilaciju za GPU potrebni su `onnxruntime-gpu` i ispravna instalacija CUDA-e. Ako oni nisu dostupni, alat za izradu modela prijavit će pogrešku. Ovu vježbu možete preskočiti i nastaviti s inačicom za CPU.

#### Referentni vodič za kompilaciju specifičnu za hardver

| Cilj | Pružatelj izvršavanja (`-e`) | Preporučena preciznost (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA GPU | `cuda` | `fp16` ili `int4` |
| DirectML (Windows GPU) | `dml` | `fp16` ili `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Kompromisi povezani s preciznošću

| Preciznost | Veličina | Napomene |
|-----------|------|----------------|
| `fp32` | Veća | Polazna vrijednost; usporedite rezultate na svom hardveru |
| `fp16` | Manja nego kod fp32 | Često prikladna za podržani GPU hardver |
| `int8` | Manje težine | Izmjerite kvalitetu i brzinu za svoj model |
| `int4` | Manje težine | Izmjerite kvalitetu i brzinu za svoj model |

Kvantizacija može različito utjecati na kvalitetu i performanse na različitim modelima i uređajima. Usporednim testiranjem odredite koje mogućnosti podržavaju vaš model i pružatelj izvršavanja.

Za podržane konfiguracije CUDA-e alat za izradu nudi i `--extra_options use_cuda_bf16=true` za ulazne i izlazne tipove BF16. Provjerite [referentni vodič alata za izradu](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) za ograničenja povezana s modelom i verzijom; BF16 nije univerzalna zamjena za vrijednosti `-p` navedene iznad.

---

### Vježba 4: Pregledajte konfiguraciju modela

Kompilirani direktorij trebao bi sadržavati `genai_config.json` i datoteke tokenizatora i predloška za razgovor modela. Točne datoteke i format predloška ovise o modelu i alatu za pretvorbu. Ako se izlaz razlikuje, pogledajte [aktualni vodič za kompilaciju](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) .

#### Korak 1: Pregledajte kompilirani izlaz

Izlistajte sadržaj direktorija kompiliranog modela:

```bash
ls models/qwen3
```

Provjerite postoje li generirani resursi ONNX, `genai_config.json`i datoteke tokenizatora. Zasebna datoteka predloška za razgovor možda neće biti prisutna.

#### Korak 2: Izradite metapodatke za otkrivanje predmemorije SDK-a

Aktualni vodič za kompilaciju upotrebljava datoteku `inference_model.json` za imenovanje kompiliranog modela radi otkrivanja predmemorije SDK-a. Izradite Python skriptu pod nazivom `generate_model_metadata.py` **u korijenskom direktoriju repozitorija**:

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

Pokrenite skriptu iz korijenskog direktorija repozitorija:

```bash
python generate_model_metadata.py
```

Vrijednost `Name` označava kompilirani model za primjer predmemorije SDK-a. Pri registraciji putem CLI-ja u vježbi 6 upotrijebite i ovaj jedinstveni naziv kako ga ne biste zamijenili s modelom `qwen3-0.6b` iz kataloga.

#### Korak 3: Provjerite konfiguraciju

Otvorite `models/qwen3/inference_model.json` i provjerite sadrži li polje `Name` . Datoteke tokenizatora i predloška za razgovor modela odvojene su od ovih metapodataka.

---

### Vježba 5: Provjerite strukturu direktorija modela

Alat za izradu modela smješta sve kompilirane datoteke izravno u izlazni direktorij koji ste naveli. Provjerite izgleda li konačna struktura ispravno:

```bash
ls models/qwen3
```

Direktorij može sadržavati datoteke poput ovih; nazivi i prateći resursi ovise o alatu za izradu i modelu:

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

CLI zahtijeva kompatibilan direktorij koji sadrži `genai_config.json` i njegove resurse modela.

---

### Vježba 6: Registrirajte model pomoću CLI-ja

Registrirajte kompiliranu mapu pomoću zasebnog ID-a modela. Registracija upućuje na postojeće datoteke; ne kopira ih u predmemoriju:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Pregledajte registrirani model:

```bash
foundry model info qwen3-workshop:1
```

Dok je registracija u upotrebi, kompilirani direktorij ostavite na mjestu. `foundry cache cd` mijenja direktorij predmemorije; njime se ne registrira model.

---

### Vježba 7: Pokrenite prilagođeni model pomoću CLI-ja

Pokrenite interaktivnu sesiju razgovora s ID-jem modela koji ste registrirali:

```bash
foundry run qwen3-workshop:1 --verbose
```

Zastavica `--verbose` prikazuje dodatne dijagnostičke informacije, korisne pri prvom testiranju prilagođenog modela. Ako se model uspješno učita, prikazat će se interaktivni upit. Isprobajte nekoliko poruka:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Upišite `exit` ili pritisnite `Ctrl+C` za završetak sesije.

> **Otklanjanje poteškoća:** Ako se model ne uspije učitati, provjerite sljedeće:
> - Datoteku `genai_config.json` izradio je alat za izradu modela.
> - Prevedena mapa i dalje se nalazi na putanji proslijeđenoj naredbi `foundry model register`.
> - Datoteke ONNX modela nalaze se u ispravnom direktoriju.
> - Imate dovoljno dostupnog RAM-a za model, okruženje za izvođenje i odabranog davatelja izvršavanja.
> - Ako model generira `<think>...</think>` oznake, u dokumentaciji specifičnoj za taj model i predlošku razgovora provjerite koje su postavke razmišljanja podržane.

---

### Vježba 8: Slanje upita prilagođenom modelu putem REST API-ja

Ako ste izašli iz interaktivne sesije u Vježbi 7, model možda više nije učitan. Najprije pokrenite uslugu Foundry Local i učitajte model:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Provjerite na kojem je portu pokrenuta usluga:

```bash
foundry server status
```

Zatim pošaljite zahtjev (zamijenite `5273` stvarnim brojem porta ako se razlikuje):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Napomena za Windows:** Gornja `curl` naredba koristi sintaksu ljuske bash. U sustavu Windows umjesto nje upotrijebite cmdlet PowerShella `Invoke-RestMethod` u nastavku.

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

### Vježba 9: Upotreba prilagođenog modela s OpenAI SDK-om

S prilagođenim se modelom možete povezati potpuno istim kodom OpenAI SDK-a koji ste upotrijebili za ugrađene modele ((pogledajte [3. dio](part3-sdk-and-apis.md))). Jedina je razlika naziv modela.

U svakom primjeru zamijenite `5273` portom koji je prikazan u `foundry server status` u Vježbi 8. Dok šaljete zahtjev, ostavite uslugu pokrenutom i registrirani model učitanim.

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

> **Ključna napomena:** Registrirani modeli koji su kompatibilni koriste isti lokalni API. Pojedini modeli mogu podržavati različite značajke i parametre zahtjeva.

---

### Vježba 10: Testiranje prilagođenog modela s Foundry Local SDK-om

Registracija putem CLI-ja i katalog modela kojim upravlja SDK dva su odvojena načina pronalaženja prilagođenog modela. Da biste istražili zaključivanje kojim upravlja SDK, upotrijebite primjere za Python, JavaScript ili C# u [aktualnom vodiču za kompilaciju](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Postavite direktorij predmemorije modela SDK-a na **nadređeni direktorij** direktorija prevedenog modela, odaberite `qwen3-workshop:1` među predmemoriranim modelima i nakon upotrebe ga uklonite iz memorije. U primjerima iz vodiča upotrebljavaju se drugi naziv modela i druga putanja, pa ih prilagodite ovoj vježbi. Otkrivanje modela u predmemoriji SDK-a i pretvorba Qwen3 nisu ponovno provjereni od početka do kraja za ovu radionicu.

---

## Odabir modela za kompilaciju

Qwen3-0.6B služi kao referentni primjer u ovoj laboratorijskoj vježbi jer je malen, brzo se kompilira i slobodno je dostupan pod licencom Apache 2.0. Međutim, možete kompilirati i mnoge druge modele. Evo nekoliko prijedloga:

| Model | ID na Hugging Faceu | Broj parametara | Licenca | Napomene |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Vrlo malen, brzo se kompilira, dobar za testiranje |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Bolja kvaliteta, a i dalje se brzo kompilira |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Visoka kvaliteta, potrebno je više RAM-a |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Na Hugging Faceu potrebno je prihvatiti licencu |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Visoka kvaliteta, veće preuzimanje i dulja kompilacija |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Već je u katalogu Foundry Local (korisno za usporedbu) |

> **Podsjetnik o licenci:** Prije upotrebe uvijek provjerite licencu modela na Hugging Faceu. Neki modeli (poput modela Llama) zahtijevaju da prihvatite licencni ugovor i autentificirate se putem `huggingface-cli login` prije preuzimanja.

---

## Pojmovi: Kada upotrebljavati prilagođene modele

| Scenarij | Zašto sami kompilirati? |
|----------|----------------------|
| **Model koji vam je potreban nije u katalogu** | Katalog Foundry Local pomno je odabran. Ako model koji želite nije naveden, sami ga kompilirajte. |
| **Fino podešeni modeli** | Ako ste model fino podesili na podacima specifičnima za određenu domenu, trebate sami kompilirati njegove težine. |
| **Posebni zahtjevi za kvantizaciju** | Možda želite upotrijebiti preciznost ili strategiju kvantizacije koja se razlikuje od zadane postavke kataloga. |
| **Novija izdanja modela** | Kada se na Hugging Faceu objavi novi model, možda još nije dostupan u katalogu Foundry Local. Ako ga sami kompilirate, odmah ćete mu moći pristupiti. |
| **Istraživanje i eksperimentiranje** | Lokalno isprobavanje različitih arhitektura, veličina ili konfiguracija modela prije odabira modela za produkciju. |

---

## Sažetak

U ovoj ste laboratorijskoj vježbi naučili kako:

| Korak | Što ste učinili |
|------|-------------|
| 1 | Instalirali alat ONNX Runtime GenAI Model Builder |
| 2 | Kompilirali ste `Qwen/Qwen3-0.6B` s Hugging Facea u optimizirani model ONNX |
| 3 | Izradili metapodatke modela za njegovo otkrivanje u predmemoriji SDK-a |
| 4 | Registrirali kompilirani model putem CLI-ja |
| 5 | Pokrenuli interaktivni razgovor s prilagođenim modelom putem CLI-ja |
| 6 | Slali upite modelu putem REST API-ja kompatibilnog s OpenAI-jem |
| 7 | Povezali se iz Pythona, JavaScripta i C# pomoću OpenAI SDK-a |
| 8 | Istražili aktualne primjere SDK-a za prilagođene modele |

Kompatibilni modeli zahtijevaju podržanu arhitekturu, resurse ONNX Runtime GenAI i odgovarajuću konfiguraciju. API kompatibilan s OpenAI-jem omogućuje klijentima upotrebu registriranog modela putem lokalne usluge.

---

## Ključne spoznaje

| Pojam | Pojedinosti |
|---------|--------|
| ONNX Runtime GenAI Model Builder | Jednom naredbom pretvara modele s Hugging Facea u format ONNX uz kvantizaciju |
| Format ONNX | Foundry Local zahtijeva modele ONNX s konfiguracijom ONNX Runtime GenAI |
| Predlošci razgovora | Tokenizer i predložak modela opisuju način oblikovanja upita |
| Ciljni hardver | Kompilirajte za CPU, GPU tvrtke NVIDIA (CUDA), DirectML (GPU sustava Windows)ili WebGPU, ovisno o hardveru |
| Kvantizacija | Niža preciznost (int4) smanjuje veličinu i povećava brzinu uz cijenu određene razine točnosti; fp16 zadržava visoku kvalitetu na GPU-ovima |
| Kompatibilnost API-ja | Prilagođeni modeli koriste isti API kompatibilan s OpenAI-jem kao i ugrađeni modeli |
| Foundry Local SDK | Konfigurirajte predmemoriju SDK-a ili lokalni katalog da biste otkrili prilagođeni model |

---

## Dodatna literatura

| Resurs | Poveznica |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Vodič za prilagođene modele u Foundry Localu | [Kompiliranje modela za Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Obitelj modela Qwen3 | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Dokumentacija za Olive | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Sljedeći koraci

Nastavite na [11. dio: Pozivanje alata lokalnim modelima](part11-tool-calling.md) da biste saznali kako omogućiti lokalnim modelima pozivanje vanjskih funkcija.

[← 9. dio: Transkripcija govora pomoću Whispera](part9-whisper-voice-transcription.md) | [11. dio: Pozivanje alata →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->