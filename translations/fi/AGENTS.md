# Koodausagenttien ohjeet

Tämä tiedosto tarjoaa kontekstia tekoälykoodausagenteille (GitHub Copilot, Copilot Workspace, Codex jne.) tässä repositoriossa työskenteleville.

## Projektin yleiskatsaus

Tämä on **käytännön työpaja** tekoälysovellusten rakentamiseen [Foundry Local](https://foundrylocal.ai) — kevyt ajonaikainen ympäristö, joka lataa, hallinnoi ja tarjoaa kielimalleja kokonaan laitteessa OpenAI-yhteensopivan API:n kautta. Työpaja sisältää vaiheittaiset laboratorio-ohjeet ja suoritettavia koodiesimerkkejä Pythonilla, JavaScriptillä ja C#.

## Repositorion rakenne

```
├── labs/                              # Markdown lab guides (Parts 1–13)
├── python/                            # Python code samples (Parts 2–6, 8–9, 11)
├── javascript/                        # JavaScript/Node.js code samples (Parts 2–6, 8–9, 11)
├── csharp/                            # C# / .NET 10 code samples (Parts 2–6, 8–9, 11)
├── zava-creative-writer-local/        # Part 7 capstone app + Part 12 UI (Python/JS/C#)
│   ├── ui/                            # Shared browser UI (vanilla HTML/CSS/JS)
│   └── src/
│       ├── api/                       # Python FastAPI multi-agent service (serves UI)
│       ├── javascript/                # Node.js CLI + HTTP server (server.mjs)
│       ├── csharp/                    # .NET console multi-agent app
│       └── csharp-web/                # .NET ASP.NET Core minimal API (serves UI)
├── samples/audio/                     # Part 9 sample WAV files + generator script
├── images/                            # Diagrams referenced by lab guides
├── README.md                          # Workshop overview and navigation
├── KNOWN-ISSUES.md                    # Known issues and workarounds
├── package.json                       # Root devDependency (mermaid-cli for diagrams)
└── AGENTS.md                          # This file
```

## Kielten ja kehysten tiedot

### Python
- **Sijainti:** `python/`, `zava-creative-writer-local/src/api/`
- **Riippuvuudet:** `python/requirements.txt`, `zava-creative-writer-local/src/api/requirements.txt`
- **Keskeiset paketit:** `foundry-local-sdk`, `openai`, `agent-framework-foundry-local`, `fastapi`, `uvicorn`
- **Työpajan tuetut versiot:** Python 3.11–3.14 (Agent Framework -yhdistimen vaatimus)
- **Suorita:** `cd python && pip install -r requirements.txt && python foundry-local.py`

### JavaScript
- **Sijainti:** `javascript/`, `zava-creative-writer-local/src/javascript/`
- **Riippuvuudet:** `javascript/package.json`, `zava-creative-writer-local/src/javascript/package.json`
- **Keskeiset paketit:** `foundry-local-sdk`, `openai`
- **Foundry Local SDK:** Molemmissa JavaScript-manifesteissa on kiinnitetty versio `foundry-local-sdk` 2.5.0.
- **Moduulijärjestelmä:** ES-moduulit (`.mjs` tiedostoja, `"type": "module"`)
- **Vähimmäisversio:** Node.js 22+
- **Suorita:** `cd javascript && npm install && node foundry-local.mjs`

### C#
- **Sijainti:** `csharp/`, `zava-creative-writer-local/src/csharp/`
- **Projektitiedostot:** `csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`
- **Keskeiset paketit:** `Microsoft.AI.Foundry.Local`, `OpenAI`, `Microsoft.Agents.AI.OpenAI`
- **Kohde:** .NET 10.0 (ehdollinen TFM: `net10.0-windows10.0.26100` Windowsissa, `net10.0` muualla)
- **Suorita:** `cd csharp && dotnet run [chat|rag|agent|multi]`

## Koodauskäytännöt

### Yleistä
- Kaikki koodiesimerkit ovat **itsenäisiä, yhdessä tiedostossa olevia esimerkkejä** — niissä ei käytetä jaettuja apukirjastoja tai abstraktioita.
- Jokainen esimerkki toimii itsenäisesti, kun sen omat riippuvuudet on asennettu.
- API-avaimet ovat selvästi tekaistuja paikkamerkkejä, kuten `"foundry-local"` tai `"not-required"`.
- Selvitä dynaaminen paikallisen palvelun URL-osoite suorituksen aikana (`manager.urls[0]` Pythonissa ja JavaScriptissä), ja lisää sen perään `/v1` OpenAI-asiakasta varten.
- Foundry Local SDK huolehtii palvelun käynnistyksestä ja päätepisteen selvittämisestä; suosi SDK:n toimintamalleja kovakoodattujen porttien sijaan.

### Python
- Käytä `openai` SDK:ta yhdessä `OpenAI(base_url=..., api_key="not-required")`.
- Alusta `FoundryLocalManager` komennolla `Configuration` komennosta `foundry_local_sdk`, ja käytä sen jälkeen `FoundryLocalManager.instance` SDK:n hallitsemaan elinkaareen.
- Suoratoisto: iteroi `stream` objektia, jossa on `for chunk in stream:`.
- Esimerkkitiedostoissa ei käytetä tyyppimerkintöjä (pidä esimerkit ytimekkäinä työpajan osallistujia varten).

### JavaScript
- ES-moduulisyntaksi: `import ... from "..."`.
- Luo hallintaolio komennolla `FoundryLocalManager.create({ appName })`, hae ja lataa sitten malli komennolla `manager.catalog`.
- Natiivissa keskustelussa käytä `ChatSession`, `Request` ja `Item`; käsittele `processStreamingRequest()` kanssa `for await` ja vapauta istunto ja hallintaolio.
- Whisper-esimerkissä käytetään `AudioSession` ja `Item.audioFromUri()`; tarkastele palautettua `speechResult` tekstiä.
- OpenAI-yhteensopivissa HTTP-esimerkeissä käynnistä verkkopalvelu ja käytä `OpenAI` osoitteesta `"openai"` löytyvän URL-osoitteen kanssa.
- Tason ylimmän tason `await` on käytössä kaikkialla.

### C#
- Nullable käytössä, implisiittiset using-lausekkeet, .NET 10.
- Käytä `FoundryLocalManager.CreateAsync()` ja `manager.StartWebServiceAsync()` SDK:n hallitsemaan elinkaareen.
- Suoratoisto: `CompleteChatStreaming()` komennolla `foreach (var update in completionUpdates)`.
- Pääasiallinen `csharp/Program.cs` on CLI-reititin, joka ohjaa kutsut staattisiin `RunAsync()` metodeihin.

### Työkalujen kutsuminen
- Työkalukutsujen tuki vaihtelee mallin ja muunnelman mukaan; tarkista ajantasaiset luettelon metatiedot.
- Työkalumääritykset noudattavat OpenAI:n funktiokutsujen JSON-muotoa (`type: "function"`, `function.name`, `function.description`, `function.parameters`).
- Keskustelussa käytetään monivuoroista mallia: käyttäjä → avustaja (tool_calls) → työkalu (tulokset) → avustaja (lopullinen vastaus).
- Työkalutulosviestien `tool_call_id` on vastattava `id` mallin työkalukutsussa olevaa arvoa.
- Esimerkeissä käytetään OpenAI-yhteensopivia asiakasohjelmia; C# määrittää työkalut komennolla `ChatTool.CreateFunctionTool()`.

### Natiivit SDK-asiakasohjelmat
- JavaScript SDK 2.5.0 tukee natiiveja `ChatSession` ja `AudioSession`. Sen vanhentuneet suorat `ChatClient` ja `AudioClient` ovat vanhentuneita; `completeStreamingChat()` palauttaa asynkronisesti iteroitavan olion.
- JavaScriptin työkalukutsuesimerkissä käytetään edelleen OpenAI-yhteensopivaa HTTP:tä, sillä suora `ChatClient` viestin validointi hylkää avustajan työkalukutsut, joiden sisältö on null.
- Natiivit API:t vaihtelevat SDK-version mukaan; katso [nykyisen SDK:n viiteoppaasta](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) asennetun paketin esimerkkejä.

### Päättelymallit
- Päättelymerkit ovat mallikohtaisia. Tarkista valitun mallin dokumentaatio ennen niiden jäsentämistä.

## Laboratorio-ohjeet

Laboratoriotiedostot ovat hakemistossa `labs/` Markdown-muodossa. Niissä noudatetaan yhtenäistä rakennetta:
- Logon sisältävä otsakekuva
- Otsikko ja tavoiteteksti
- Yleiskatsaus, oppimistavoitteet, edellytykset
- Käsitteiden selitysosioita kaavioineen
- Numeroituja harjoituksia, koodilohkoja ja odotettuja tuloksia
- Yhteenvetotaulukko, keskeiset huomiot, lisälukemista
- Siirtymislinkki seuraavaan osaan

Kun muokkaat laboratorion sisältöä:
- Säilytä nykyinen Markdown-muotoilutyyli ja osiohierarkia.
- Koodilohkoissa on ilmoitettava ohjelmointikieli (`python`, `javascript`, `csharp`, `bash`, `powershell`).
- Tarjoa komentorivikomennoista sekä bash- että PowerShell-versiot, kun käyttöjärjestelmällä on merkitystä.
- Käytä `> **Note:**`, `> **Tip:**`, sekä `> **Troubleshooting:**` huomiolaatikoiden tyylejä.
- Taulukoissa käytetään `| Header | Header |` putkimerkintätapaa.

## Koonti- ja testikomennot

| Toiminto | Komento |
|--------|---------|
| **Python-esimerkit** | `cd python && pip install -r requirements.txt && python <script>.py` |
| **JS-esimerkit** | `cd javascript && npm install && node <script>.mjs` |
| **C# -esimerkit** | `cd csharp && dotnet run [chat\|rag\|agent\|multi\|eval\|whisper\|toolcall]` |
| **Aja Python** | `cd zava-creative-writer-local/src/api && pip install -r requirements.txt && uvicorn main:app` |
| **Aja JS** | `cd zava-creative-writer-local/src/javascript && npm install && node main.mjs` |
| **Aja JS (verkkopalvelu)** | `cd zava-creative-writer-local/src/javascript && npm install && node server.mjs` |
| **Aja C#** | `cd zava-creative-writer-local/src/csharp && dotnet run` |
| **Aja C# (verkkopalvelu)** | `cd zava-creative-writer-local/src/csharp-web && dotnet run` |
| **Foundry Local CLI** | `foundry model list`, `foundry run <model>`, `foundry server status` |
| **Luo kaavioita** | `npx mmdc -i <input>.mmd -o <output>.svg` (vaatii root-käyttöoikeudet `npm install`) |

## Ulkoiset riippuvuudet

- **Foundry Local CLI:tä** käytetään CLI-harjoituksissa (`winget install Microsoft.FoundryLocal` tai `brew tap microsoft/foundrylocal && brew install foundrylocal`).
- SDK:n valinnainen **Foundry Local -verkkopalvelu** tarjoaa OpenAI-yhteensopivan REST-rajapinnan dynaamisessa portissa.
- Esimerkkien suorittamiseen ei tarvita pilvipalveluita, API-avaimia eikä Azure-tilauksia.
- Osa 10 (mukautetut mallit) edellyttää lisäksi `onnxruntime-genai` ja lataa mallipainot Hugging Facesta.

## Tiedostot, joita ei pidä lisätä versionhallintaan

Tiedoston `.gitignore` tulee sulkea pois (ja se sulkee pois useimmat seuraavista):
- `.venv/` — Pythonin virtuaaliympäristöt
- `node_modules/` — npm-riippuvuudet
- `models/` — käännetty ONNX-mallin tuloste (suuret binääritiedostot, jotka luodaan osassa 10)
- `cache_dir/` — Hugging Face -mallien latausvälimuisti
- `.olive-cache/` — Microsoft Olive -työhakemisto
- `samples/audio/*.wav` — luodut ääninäytteet (luodaan uudelleen komennolla `python samples/audio/generate_samples.py`)
- Pythonin tavanomaiset koontitiedostot (`__pycache__/`, `*.egg-info/`, `dist/`, jne.)

## Lisenssi

MIT — katso `LICENSE`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->