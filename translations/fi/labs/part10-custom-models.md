![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Osa 10: Mukautettujen tai Hugging Face -mallien käyttäminen Foundry Localissa

> **Tavoite:** Tutki, miten yhteensopiva Hugging Face -malli muunnetaan ONNX-muotoon, rekisteröidään Foundry Localiin ja sitä käytetään komentoriviliittymän sekä OpenAI-yhteensopivan API:n kautta.

## Yleiskatsaus

Foundry Local sisältää valmiiksi käännettyjen mallien luettelon, mutta valikoima ei rajoitu siihen. Joitakin kielimalleja on saatavilla [Hugging Facessa](https://huggingface.co/) tai paikallisesti PyTorch- / Safetensors-muodossa. Ne voidaan muuntaa yhteensopivaksi ONNX Runtime GenAI -malliksi. Tuki riippuu mallin arkkitehtuurista, muunnostyökaluista ja kohdelaitteistosta.

Alla olevissa harjoituksissa tutustutaan työkaluun **ONNX Runtime GenAI Model Builder**. Microsoft dokumentoi myös [Olive-mallinkääntämistyökalun](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ja suosittelee tarkistamaan ajantasaiset mallikohtaiset ohjeet. Muunnoskomennot ja tuetut arkkitehtuurit voivat muuttua julkaisujen välillä.

Tässä harjoituksessa käytetään esimerkkinä Hugging Facesta saatavaa mallia **Qwen/Qwen3-0.6B** Esimerkki edellyttää mallin lataamista, eikä sitä ole testattu uudelleen kaikkien nykyisten Model Builder -versioiden kanssa. Jos muunnos epäonnistuu, tutustu ajantasaiseen [Foundry Localin käännösoppaaseen](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) ja mallin ohjeeseen ennen jatkamista.

---

## Oppimistavoitteet

Harjoituksen päätteeksi osaat:

- selittää, miksi mukautettujen mallien kääntäminen on hyödyllistä ja milloin sitä voi tarvita
- asentaa ONNX Runtime GenAI Model Builderin
- kääntää Hugging Face -mallin optimoituun ONNX-muotoon yhdellä komennolla
- ymmärtää käännöksen tärkeimmät parametrit (suorituksen tarjoaja, tarkkuus)
- luoda mallin metatiedot SDK:n välimuistilöytöä varten
- rekisteröidä yhteensopivan käännetyn mallin Foundry Localin komentoriviliittymään
- suorittaa päättelyä mukautetulla mallilla komentoriviliittymän, REST API:n ja OpenAI SDK:n avulla

---

## Edellytykset

| Vaatimus | Tiedot |
|-------------|---------|
| **Foundry Localin komentoriviliittymä** | Asennettuna ja käytettävissä `PATH` ([Osa 1](part1-getting-started.md)) |
| **Python 3.11–3.14** | Työpajan tukema Python-versioalue; myös Model Builderilla on omat versiovaatimuksensa |
| **pip** | Python-pakettienhallinta |
| **Levytila** | Vähintään 5 Gt vapaata tilaa lähde- ja käännetyille mallitiedostoille |
| **Hugging Face -tili** | Joidenkin mallien lataaminen edellyttää lisenssin hyväksymistä. Qwen3-0.6B käyttää Apache 2.0 -lisenssiä ja on vapaasti saatavilla. |

---

## Ympäristön määritys

Mallin kääntäminen edellyttää useita suuria Python-paketteja (PyTorch, ONNX Runtime GenAI, Transformers). Luo oma virtuaaliympäristö, jotta nämä eivät häiritse järjestelmän Python-asennusta tai muita projekteja.

```bash
# From the repository root
python -m venv .venv
```

Aktivoi ympäristö:

**Windows (PowerShell):**
```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source .venv/bin/activate
```

Päivitä pip välttääksesi riippuvuuksien selvittämiseen liittyvät ongelmat:

```bash
python -m pip install --upgrade pip
```

> **Vinkki:** Jos sinulla on jo aiemmista harjoituksista `.venv` , voit käyttää sitä uudelleen. Varmista vain, että se on aktivoitu ennen jatkamista.

---

## Käsite: käännösprosessi

Foundry Local edellyttää ONNX-muodossa olevia malleja, joissa on ONNX Runtime GenAI -määritykset. Useimmat Hugging Facessa saatavilla olevat avoimen lähdekoodin mallit jaetaan PyTorch- tai Safetensors-painoina, joten ne on muunnettava.

![Mukautetun mallin käännösprosessi](../../../images/custom-model-pipeline.svg)

### Mitä Model Builder tekee?

1. **Lataa** lähdemallin Hugging Facesta (tai lukee sen paikallisesta polusta).
2. **Muuntaa** PyTorch- tai / Safetensors-painot ONNX-muotoon.
3. **Kvantisoi** mallin pienempään tarkkuuteen (esimerkiksi int4-muotoon) muistinkäytön vähentämiseksi ja suorituskyvyn parantamiseksi.
4. **Tuottaa** ONNX Runtime GenAI -määrityksen (`genai_config.json`), keskustelumallin (`chat_template.jinja`)ja kaikki tokenisaattoritiedostot, jotta Foundry Local voi ladata mallin ja tarjota sitä käyttöön.

### ONNX Runtime GenAI Model Builder ja Microsoft Olive

Saatat törmätä viittauksiin työkaluun **Microsoft Olive** vaihtoehtoisena mallien optimointityökaluna. Molemmat työkalut voivat tuottaa ONNX-malleja, mutta niiden käyttötarkoitukset ja kompromissit eroavat toisistaan:

| | **ONNX Runtime GenAI Model Builder** | **Microsoft Olive** |
|---|---|---|
| **Paketti** | `onnxruntime-genai` | `olive-ai` |
| **Pääasiallinen käyttötarkoitus** | Generatiivisten tekoälymallien muuntaminen ja kvantisointi ONNX Runtime GenAI -päättelyä varten | Kokonaisvaltainen mallien optimointikehys, joka tukee monia taustajärjestelmiä ja laitteistokohteita |
| **Helppokäyttöisyys** | Yksi komento – muunnos ja kvantisointi yhdellä kertaa | Työnkulkupohjainen – YAML-muotoiset, määritettävät monivaiheiset työnkulut/JSON |
| **Tulostusmuoto** | ONNX Runtime GenAI -muoto | Yleinen ONNX, ONNX Runtime GenAI tai muut muodot työnkulun mukaan |
| **Laitteistokohteet** | CPU, CUDA, DirectML, TensorRT RTX, WebGPU | CPU, CUDA, DirectML, TensorRT, Qualcomm QNN ja muita |
| **Kvantisointivaihtoehdot** | int4, int8, fp16, fp32 | int4 (AWQ, GPTQ, RTN), int8, fp16 sekä graafioptimoinnit ja kerroskohtainen hienosäätö |
| **Mallien kattavuus** | Generatiiviset tekoälymallit (LLM:t, SLM:t) | Mikä tahansa ONNX-muotoon muunnettava malli (näkö, NLP, ääni, multimodaalisuus) |
| **Sopii parhaiten** | Yksittäisen mallin nopeaan kääntämiseen paikallista päättelyä varten | Tuotantotyönkulkuihin, joissa tarvitaan tarkkaa optimoinnin hallintaa |
| **Riippuvuuksien määrä** | Kohtalainen (PyTorch, Transformers, ONNX Runtime) | Suurempi (sisältää Olive-kehyksen ja työnkulkukohtaisia valinnaisia lisäosia) |
| **Foundry Local -integrointi** | Edellyttää yhteensopivia resursseja ja rekisteröintiä | Riippuu valitusta ohjeesta ja tulostusmuodosta |

> **Huomautus:** Model Builderin tuloste ja laitteistotuki vaihtelevat version ja mallin mukaan. Nykyinen [Foundry Localin käännösopas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) käyttää Olivea; tarkista se ja [Olive-dokumentaatio](https://microsoft.github.io/Olive/) ajantasaisen muunnostavan selvittämiseksi. Käännösoppaassa linkitetty ohjerepositorio ei ollut käytettävissä tarkistushetkellä.

> **Huomautus:** Tämän harjoituksen Qwen3-muunnosta ja sitä seuraavaa rekisteröintiä ei ole testattu uudelleen päästä päähän nykyisillä työkaluilla. Jos ne epäonnistuvat, noudata ajantasaista Foundry Localin käännösopasta ja sen tuettua ohjetta.

---

## Harjoitukset

### Harjoitus 1: Asenna ONNX Runtime GenAI Model Builder

Asenna ONNX Runtime GenAI -paketti, joka sisältää Model Builder -työkalun:

```bash
pip install onnxruntime-genai
```

Varmista asennus tarkistamalla, että Model Builder on käytettävissä:

```bash
python -m onnxruntime_genai.models.builder --help
```

Ohjeessa pitäisi näkyä tuloste, jossa luetellaan esimerkiksi seuraavat parametrit `-m` (mallin nimi), `-o` (tulostuspolku), `-p` (tarkkuus)ja `-e` (suorituksen tarjoaja).

> **Huomautus:** Model Builder tarvitsee PyTorchin, Transformersistä, ONNX IR:stä ja muista paketeista koostuvia riippuvuuksia. Pelkkä `onnxruntime-genai` paketti ei välttämättä asenna näitä Model Builderin riippuvuuksia. Jos ohjekomento ilmoittaa puuttuvasta moduulista, asenna tarvittavat riippuvuudet hyväksytystä pakettivarannostasi ja yritä uudelleen.

Lataa malleja vain luotetuista lähteistä ja tarkista niiden lisenssit. Model Builderin `hf_remote=true` valinta sallii mallin mukana toimitetun koodin suorittamisen; jätä se pois käytöstä, ellet ole tarkistanut kyseistä koodia ja luota siihen. Katso [Model Builderin dokumentaatiosta](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md).

---

### Harjoitus 2: Käännä Qwen3-0.6B CPU:ta varten

Suorita seuraava komento ladataksesi Qwen3-0.6B-mallin Hugging Facesta ja kääntääksesi sen CPU-päättelyä varten int4-kvantisoinnilla:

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

#### Parametrien tarkoitus

| Parametri | Tarkoitus | Käytetty arvo |
|-----------|---------|------------|
| `-m` | Hugging Face -mallin tunnus tai paikallisen hakemiston polku | `Qwen/Qwen3-0.6B` |
| `-o` | Hakemisto, johon käännetty ONNX-malli tallennetaan | `models/qwen3` |
| `-p` | Käännöksessä käytetty kvantisointitarkkuus | `int4` |
| `-e` | ONNX Runtime -suorituksen tarjoaja (kohdelaitteisto) | `cpu` |
| `--extra_options hf_token=false` | Ohittaa Hugging Face -todennuksen (sopii julkisille malleille) | `hf_token=false` |

Käännöksen kesto ja muistinkäyttö riippuvat laitteistosta, mallista ja Model Builderin versiosta.

Kun komento on suoritettu, sinun pitäisi nähdä hakemisto `models/qwen3` joka sisältää käännetyt mallitiedostot. Tarkista tuloste:

```bash
ls models/qwen3
```

Tarkista, että mukana on `genai_config.json`, ONNX-malliresurssit ja tokenisaattorin määritys. Tiedostojen nimet ja tukitiedostot voivat vaihdella mallin ja Model Builder -version mukaan.

---

### Harjoitus 3: Käännä GPU:ta varten (Valinnainen)

Jos käytössäsi on CUDA-tukea käyttävä NVIDIA-näytönohjain, voit kääntää GPU:lle optimoidun version nopeampaa päättelyä varten:

```bash
python -m onnxruntime_genai.models.builder \
    -m Qwen/Qwen3-0.6B \
    -o models/qwen3-gpu \
    -p fp16 \
    -e cuda \
    --extra_options hf_token=false
```

> **Huomautus:** GPU-käännös edellyttää asetusta `onnxruntime-gpu` ja toimivaa CUDA-asennusta. Jos niitä ei ole, Model Builder ilmoittaa virheestä. Voit ohittaa tämän harjoituksen ja jatkaa CPU-versiolla.

#### Laitteistokohtaisen käännöksen viite

| Kohde | Suorituksen tarjoaja (`-e`) | Suositeltu tarkkuus (`-p`) |
|--------|---------------------------|------------------------------|
| CPU | `cpu` | `int4` |
| NVIDIA-näytönohjain | `cuda` | `fp16` tai `int4` |
| DirectML (Windows-näytönohjain) | `dml` | `fp16` tai `int4` |
| NVIDIA TensorRT RTX | `NvTensorRtRtx` | `fp16` |
| WebGPU | `webgpu` | `int4` |

#### Tarkkuuden kompromissit

| Tarkkuus | Koko | Huomioitavaa |
|-----------|------|----------------|
| `fp32` | Suurempi | Vertailutaso; testaa omalla laitteistollasi |
| `fp16` | Pienempi kuin fp32 | Sopii usein tuetuille GPU-laitteille |
| `int8` | Pienemmät painot | Mittaa mallisi laatua ja nopeutta |
| `int4` | Pienemmät painot | Mittaa mallisi laatua ja nopeutta |

Kvantisointi voi vaikuttaa eri tavoin laatuun ja suorituskykyyn eri malleissa ja laitteissa. Testaa vaihtoehtoja, joita mallisi ja suorituksen tarjoajasi tukevat.

Tuetuissa CUDA-määrityksissä Model Builder tarjoaa myös asetuksen `--extra_options use_cuda_bf16=true` BF16-syöte- ja tulostetyypeille. Tarkista [Model Builderin viiteoppaasta](https://github.com/microsoft/onnxruntime-genai/blob/main/src/python/py/models/README.md) malli- ja versiokohtaiset rajoitukset; BF16 ei ole yleispätevä korvike yllä oleville `-p` arvoille.

---

### Harjoitus 4: Tarkastele mallin määrityksiä

Käännetyn mallin hakemiston pitäisi sisältää tiedosto `genai_config.json` sekä mallin tokenisaattori- ja keskustelumallitiedostot. Tarkat tiedostot ja mallipohjan muoto riippuvat mallista ja muunnostyökalusta. Tarkista [ajantasainen käännösopas](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) jos tuloste poikkeaa odotetusta.

#### Vaihe 1: Tarkastele käännettyä tulostetta

Luettele käännetyn mallin hakemiston sisältö:

```bash
ls models/qwen3
```

Tarkista, että mukana ovat luodut ONNX-resurssit, tiedosto `genai_config.json`ja tokenisaattoritiedostot. Erillistä keskustelumallitiedostoa ei välttämättä ole.

#### Vaihe 2: Luo metatiedot SDK:n välimuistilöytöä varten

Nykyisessä käännösoppaassa käytetään `inference_model.json` tiedostoa käännetyn mallin nimeämiseen SDK:n välimuistilöytöä varten. Luo Python-komentosarja nimeltä `generate_model_metadata.py` **tietovaraston juureen**:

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

Suorita komentosarja tietovaraston juuresta:

```bash
python generate_model_metadata.py
```

Tiedosto `Name` tunnistaa käännetyn mallin SDK:n välimuistiesimerkkiä varten. Harjoituksen 6 komentorivirekisteröinnissä käytetään myös tätä yksilöllistä nimeä, jotta mallia ei sekoiteta luettelon `qwen3-0.6b` malliin.

#### Vaihe 3: Varmista määritys

Avaa tiedosto `models/qwen3/inference_model.json` ja varmista, että se sisältää kentän `Name` . Mallin tokenisaattori- ja keskustelumallitiedostot ovat erillään näistä metatiedoista.

---

### Harjoitus 5: Varmista mallihakemiston rakenne

Model Builder sijoittaa kaikki käännetyt tiedostot suoraan määrittämääsi tulostushakemistoon. Varmista, että lopullinen hakemistorakenne näyttää oikealta:

```bash
ls models/qwen3
```

Hakemisto saattaa sisältää esimerkiksi seuraavia tiedostoja; nimet ja tukiresurssit riippuvat Model Builderista ja mallista:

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

Komentoriviliittymä edellyttää yhteensopivaa hakemistoa, joka sisältää tiedoston `genai_config.json` ja sen malliresurssit.

---

### Harjoitus 6: Rekisteröi malli komentoriviliittymään

Rekisteröi käännetty kansio eri mallin tunnuksella. Rekisteröinti viittaa olemassa oleviin tiedostoihin eikä kopioi niitä välimuistiin:

```bash
foundry model register models/qwen3 qwen3-workshop:1 --task chat-completion --device cpu
```

Tarkastele rekisteröityä mallia:

```bash
foundry model info qwen3-workshop:1
```

Pidä käännetty hakemisto paikallaan niin kauan kuin rekisteröinti on käytössä. `foundry cache cd` muuttaa välimuistihakemistoa; se ei rekisteröi mallia.

---

### Harjoitus 7: Suorita mukautettua mallia komentoriviliittymällä

Aloita vuorovaikutteinen keskusteluistunto rekisteröimälläsi mallin tunnuksella:

```bash
foundry run qwen3-workshop:1 --verbose
```

Lippu `--verbose` näyttää lisää diagnostiikkatietoja, joista on hyötyä, kun testaat mukautettua mallia ensimmäistä kertaa. Jos malli latautuu onnistuneesti, näet vuorovaikutteisen kehotteen. Kokeile muutamaa viestiä:

```
You: What is the capital of France?
You: Write a short poem about the ocean.
You: Explain quantum computing in simple terms.
```

Kirjoita `exit` tai lopeta istunto painamalla `Ctrl+C` .

> **Vianmääritys:** Jos mallin lataaminen epäonnistuu, tarkista seuraavat asiat:
> - `genai_config.json` tiedoston on luonut mallinmuodostin.
> - Käännetty kansio on edelleen polussa, joka välitettiin komennolle `foundry model register`.
> - ONNX-mallitiedostot ovat oikeassa hakemistossa.
> - Käytettävissäsi on riittävästi RAM-muistia mallille, ajonaikaiselle ympäristölle ja valitulle suorituspalveluntarjoajalle.
> - Jos malli tuottaa `<think>...</think>` -tageja, tarkista mallikohtaisista ohjeista ja keskustelumallista tuetut päättelyasetukset.

---

### Harjoitus 8: Mukautetun mallin kysely REST-rajapinnan kautta

Jos poistuit vuorovaikutteisesta istunnosta harjoituksessa 7, malli ei ehkä ole enää ladattuna. Käynnistä Foundry Local -palvelu ja lataa ensin malli:

```bash
foundry server start
foundry model load qwen3-workshop:1
```

Tarkista, missä portissa palvelu on käynnissä:

```bash
foundry server status
```

Lähetä sitten pyyntö (korvaa `5273` todellisella portillasi, jos se on eri):

```bash
curl -X POST http://localhost:5273/v1/chat/completions \
  -H "Content-Type: application/json" \
  -d '{"model": "qwen3-workshop:1", "messages": [{"role": "user", "content": "What are three interesting facts about honeybees?"}], "temperature": 0.7, "max_tokens": 200}'
```

> **Windows-huomautus:** Yllä oleva `curl` komento käyttää Bash-syntaksia. Käytä Windowsissa sen sijaan alla olevaa PowerShellin `Invoke-RestMethod` cmdlet-komentoa.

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

### Harjoitus 9: Mukautetun mallin käyttäminen OpenAI SDK:n kanssa

Voit muodostaa yhteyden mukautettuun malliisi käyttämällä täsmälleen samaa OpenAI SDK -koodia kuin sisäänrakennetuissa malleissa (katso [osa](part3-sdk-and-apis.md)). Ainoa ero on mallin nimi.

Korvaa kussakin esimerkissä `5273` harjoituksessa 8 ilmoitetulla portilla komennossa `foundry server status` . Pidä palvelu käynnissä ja rekisteröity malli ladattuna pyyntöä tehdessäsi.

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

> **Tärkeää:** Yhteensopivat rekisteröidyt mallit käyttävät samaa paikallista rajapintaa. Eri mallit saattavat tukea eri ominaisuuksia ja pyyntöparametreja.

---

### Harjoitus 10: Mukautetun mallin testaaminen Foundry Local SDK:n avulla

CLI-rekisteröinti ja SDK:n hallinnoima malliluettelo ovat erillisiä tapoja löytää mukautettu malli. Tutustu SDK:n hallinnoimaan päättelyyn käyttämällä Python-, JavaScript- tai C-kielen# esimerkkejä [nykyisessä käännösoppaassa](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models#run-the-compiled-model).

Aseta SDK:n mallivälimuistin hakemistoksi käännetyn mallihakemiston **ylähakemisto** ja valitse `qwen3-workshop:1` välimuistissa olevista malleista. Poista malli käytöstä, kun olet valmis. Oppaan esimerkeissä käytetään eri mallin nimeä ja polkua, joten muokkaa kumpaakin tätä harjoitusta varten. SDK:n välimuistin löytämistä ja Qwen3-muunnosta ei ole vahvistettu uudelleen alusta loppuun tätä työpajaa varten.

---

## Käännettävän mallin valitseminen

Tässä harjoituksessa käytetään viitemallina Qwen3-0.6B-mallia, koska se on pieni, nopea kääntää ja vapaasti saatavilla Apache 2.0 -lisenssillä. Voit kuitenkin kääntää monia muitakin malleja. Tässä on muutamia ehdotuksia:

| Malli | Hugging Face -tunnus | Parametrit | Lisenssi | Huomautuksia |
|-------|-----------------|------------|---------|-------|
| Qwen3-0.6B | `Qwen/Qwen3-0.6B` | 0.6B | Apache 2.0 | Erittäin pieni, nopea kääntää, sopii testaukseen |
| Qwen3-1.7B | `Qwen/Qwen3-1.7B` | 1.7B | Apache 2.0 | Parempi laatu, edelleen nopea kääntää |
| Qwen3-4B | `Qwen/Qwen3-4B` | 4B | Apache 2.0 | Hyvä laatu, vaatii enemmän RAM-muistia |
| Llama 3.2 1B Instruct | `meta-llama/Llama-3.2-1B-Instruct` | 1B | Llama 3.2 | Edellyttää lisenssin hyväksymistä Hugging Facessa |
| Mistral 7B Instruct | `mistralai/Mistral-7B-Instruct-v0.3` | 7B | Apache 2.0 | Korkea laatu, suurempi lataus ja pidempi käännösaika |
| Phi-3 Mini | `microsoft/Phi-3-mini-4k-instruct` | 3.8B | MIT | Jo Foundry Local -luettelossa (hyödyllinen vertailuun) |

> **Lisenssihuomautus:** Tarkista aina mallin lisenssi Hugging Facessa ennen sen käyttöä. Joidenkin mallien (kuten Llaman) käyttö edellyttää lisenssisopimuksen hyväksymistä ja tunnistautumista palvelussa `huggingface-cli login` ennen lataamista.

---

## Käsitteet: Milloin käyttää mukautettuja malleja

| Tilanne | Miksi kääntää malli itse? |
|----------|----------------------|
| **Tarvitsemaasi mallia ei ole luettelossa** | Foundry Local -luettelo on kuratoitu. Jos haluamaasi mallia ei ole luettelossa, käännä se itse. |
| **Hienosäädetyt mallit** | Jos olet hienosäätänyt mallia toimialakohtaisella datalla, sinun on käännettävä omat painosi. |
| **Tietyt kvantisointivaatimukset** | Saatat haluta käyttää tarkkuutta tai kvantisointistrategiaa, joka poikkeaa luettelon oletusarvosta. |
| **Uudemmat malliversiot** | Kun Hugging Facessa julkaistaan uusi malli, sitä ei ehkä vielä ole Foundry Local -luettelossa. Kääntämällä sen itse saat sen heti käyttöösi. |
| **Tutkimus ja kokeilut** | Eri mallirakenteiden, kokojen tai määritysten kokeileminen paikallisesti ennen tuotantokäyttöön sopivan vaihtoehdon valitsemista. |

---

## Yhteenveto

Tässä harjoituksessa opit seuraavaa:

| Vaihe | Tehtävä |
|------|-------------|
| 1 | ONNX Runtime GenAI -mallinmuodostimen asentaminen |
| 2 | Käännettiin `Qwen/Qwen3-0.6B` Hugging Facesta optimoiduksi ONNX-malliksi |
| 3 | Luotiin mallin metatiedot SDK:n välimuistin löytämistä varten |
| 4 | Rekisteröitiin käännetty malli CLI:llä |
| 5 | Keskusteltiin mukautetun mallin kanssa vuorovaikutteisesti CLI:n kautta |
| 6 | Tehtiin mallille kysely OpenAI-yhteensopivan REST-rajapinnan kautta |
| 7 | Muodostettiin yhteys Pythonista, JavaScriptistä ja C:stä# OpenAI SDK:n avulla |
| 8 | Tutustuttiin nykyisiin mukautettuja malleja koskeviin SDK-esimerkkeihin |

Yhteensopivat mallit edellyttävät tuettua arkkitehtuuria, ONNX Runtime GenAI -resursseja ja asianmukaisia määrityksiä. OpenAI-yhteensopivan rajapinnan avulla asiakkaat voivat käyttää rekisteröityä mallia paikallisen palvelun kautta.

---

## Tärkeimmät opit

| Käsite | Tiedot |
|---------|--------|
| ONNX Runtime GenAI -mallinmuodostin | Muuntaa Hugging Face -mallit ONNX-muotoon ja kvantisoi ne yhdellä komennolla |
| ONNX-muoto | Foundry Local edellyttää ONNX-malleja, joissa on ONNX Runtime GenAI -määritys |
| Keskustelumallit | Mallin tokenisaattori ja malli määrittävät kehotteiden muotoilutavan |
| Laitteistokohteet | Käännä suorittimelle, NVIDIA-näytönohjaimelle (CUDA), DirectML:lle (Windows-näytönohjain)tai WebGPU:lle laitteistosi mukaan |
| Kvantisointi | Pienempi tarkkuus (int4) pienentää kokoa ja parantaa nopeutta tarkkuuden kustannuksella; fp16 säilyttää korkean laadun näytönohjaimilla |
| Rajapintayhteensopivuus | Mukautetut mallit käyttävät samaa OpenAI-yhteensopivaa rajapintaa kuin sisäänrakennetut mallit |
| Foundry Local SDK | Määritä SDK:n välimuisti tai paikallinen luettelo mukautetun mallin löytämistä varten |

---

## Lisätietoja

| Resurssi | Linkki |
|----------|------|
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |
| Foundry Localin mukautettujen mallien opas | [Mallien kääntäminen Foundry Localia varten](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-compile-hugging-face-models) |
| Qwen3-malliperhe | [huggingface.co/Qwen](https://huggingface.co/Qwen) |
| Olive-dokumentaatio | [microsoft.github.io/Olive](https://microsoft.github.io/Olive) |

---

## Seuraavat vaiheet

Jatka [Osaan 11: Työkalujen käyttäminen paikallisten mallien kanssa](part11-tool-calling.md) ja opi ottamaan käyttöön paikallisten mallien ulkoisten funktioiden kutsut.

[← Osa 9: Puheen litterointi Whisperillä](part9-whisper-voice-transcription.md) | [Osa 11: Työkalujen käyttäminen →](part11-tool-calling.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->