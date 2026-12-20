<p align="center">
  <img src="https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg" alt="Foundry Local" width="280" />
</p>

# Foundry Local -työpaja – tekoälysovellusten rakentaminen laitteella

Käytännönläheinen työpaja, jossa suoritetaan kielimalleja omalla koneella ja rakennetaan älykkäitä sovelluksia käyttäen [Foundry Localia](https://foundrylocal.ai) ja [Microsoft Agent Frameworkia](https://learn.microsoft.com/en-us/agent-framework/).

> **Mikä Foundry Local on?** Foundry Local on kevyt suoritusaikaympäristö, jonka avulla voit ladata, hallita ja käyttää kielimalleja kokonaan omalla laitteistollasi. Se tarjoaa **OpenAI-yhteensopivan rajapinnan** joten siihen voi muodostaa yhteyden millä tahansa OpenAI-yhteensopivalla työkalulla tai SDK:lla – pilvitiliä ei tarvita.

### 🌐 Monikielinen tuki

#### GitHub Actionin kautta tuetut kielet (Automaattinen ja aina ajan tasalla)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[arabia](../ar/README.md) | [bengali](../bn/README.md) | [bulgaria](../bg/README.md) | [burma (Myanmar)](../my/README.md) | [kiina (yksinkertaistettu)](../zh-CN/README.md) | [kiina (perinteinen, Hongkong)](../zh-HK/README.md) | [kiina (perinteinen, Macao)](../zh-MO/README.md) | [kiina (perinteinen, Taiwan)](../zh-TW/README.md) | [kroatia](../hr/README.md) | [tšekki](../cs/README.md) | [tanska](../da/README.md) | [hollanti](../nl/README.md) | [viro](../et/README.md) | [suomi](./README.md) | [ranska](../fr/README.md) | [saksa](../de/README.md) | [kreikka](../el/README.md) | [heprea](../he/README.md) | [hindi](../hi/README.md) | [unkari](../hu/README.md) | [indonesia](../id/README.md) | [italia](../it/README.md) | [japani](../ja/README.md) | [kannada](../kn/README.md) | [khmer](../km/README.md) | [korea](../ko/README.md) | [liettua](../lt/README.md) | [malaiji](../ms/README.md) | [malajalam](../ml/README.md) | [marathi](../mr/README.md) | [nepali](../ne/README.md) | [nigerian pidgin](../pcm/README.md) | [norja](../no/README.md) | [persia (farsi)](../fa/README.md) | [puola](../pl/README.md) | [portugali (Brasilia)](../pt-BR/README.md) | [portugali (Portugali)](../pt-PT/README.md) | [punjabi (gurmukhi)](../pa/README.md) | [romania](../ro/README.md) | [venäjä](../ru/README.md) | [serbia (kyrillinen)](../sr/README.md) | [slovakia](../sk/README.md) | [slovenia](../sl/README.md) | [espanja](../es/README.md) | [swahili](../sw/README.md) | [ruotsi](../sv/README.md) | [tagalog (filipino)](../tl/README.md) | [tamili](../ta/README.md) | [telugu](../te/README.md) | [thai](../th/README.md) | [turkki](../tr/README.md) | [ukraina](../uk/README.md) | [urdu](../ur/README.md) | [vietnam](../vi/README.md)

> **Kloonaatko mieluummin paikallisesti?**
>
> Tässä repositoriossa on yli 50 käännöstä, mikä kasvattaa latauskokoa merkittävästi. Voit kloonata repositorion ilman käännöksiä käyttämällä harvaa uloskuittausta:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft-foundry/Foundry-Local-Lab.git
> cd Foundry-Local-Lab
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Näin saat kaiken kurssin suorittamiseen tarvittavan huomattavasti nopeammalla latauksella.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

---

## Oppimistavoitteet

Työpajan lopussa osaat:

| # | Tavoite |
|---|-----------|
| 1 | Asentaa Foundry Localin ja hallita malleja CLI:llä |
| 2 | Hallita Foundry Local SDK:n API:n mallien ohjelmalliseen hallintaan |
| 3 | Muodostaa yhteyden paikalliseen päättelypalvelimeen Python-, JavaScript- ja C-# SDK:iden avulla |
| 4 | Rakentaa hakuavusteisen generoinnin (RAG-) putken, joka perustaa vastaukset omiin tietoihisi |
| 5 | Luoda tekoälyagentteja, joilla on pysyvät ohjeet ja persoonat |
| 6 | Orkestroida moniagenttisia työnkulkuja palautesilmukoineen |
| 7 | Tutustua tuotantotasoiseen huipennussovellukseen – Zava Creative Writeriin |
| 8 | Rakentaa arviointikehyksiä vertailuaineistoilla ja LLM-tuomarin pisteytyksellä |
| 9 | Litteroida ääntä Whisperillä – puhe tekstiksi laitteella Foundry Local SDK:n avulla |
| 10 | Kääntää ja suorittaa mukautettuja tai Hugging Face -malleja ONNX Runtime GenAIlla ja Foundry Localilla |
| 11 | Ottaa käyttöön paikallisten mallien ulkoisten funktioiden kutsuminen työkalukutsumismallin avulla |
| 12 | Rakentaa selainpohjainen käyttöliittymä Zava Creative Writerille reaaliaikaisella suoratoistolla |

---

## Edellytykset

| Vaatimus | Tiedot |
|-------------|---------|
| **Laitteisto** | Vaatimukset vaihtelevat mallin ja suorituspalveluntarjoajan mukaan; varaa valitulle versiolle riittävästi muistia ja levytilaa. |
| **Käyttöjärjestelmä** | Windows, Apple Silicon -laitteiden macOS tai tuettu Linux. Katso [tuetut käyttöympäristöt](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported). |
| **Foundry Local CLI** | Asenna komennolla `winget install Microsoft.FoundryLocal` (Windows) tai `brew tap microsoft/foundrylocal && brew install foundrylocal` (macOS). Katso asennustiedot [CLI-viiteoppaasta](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli) ja [julkaisuista](https://github.com/microsoft/Foundry-Local/releases) . |
| **Kieliajoympäristö** | **Python 3.11–3.14**, **..NET 10 SDK**, tai **Node.js 22+**, valitun opintopolun mukaan |
| **Git** | Tämän repositorion kloonaamiseen |

---

## Aloittaminen

```bash
# 1. Clone the repository
git clone https://github.com/microsoft-foundry/Foundry-Local-Lab.git
cd Foundry-Local-Lab

# 2. Verify Foundry Local is installed
foundry model list              # List available models
foundry run phi-3.5-mini        # Start an interactive chat

# 3. Choose your language track (see Part 2 lab for full setup)
```

| Kieli | Pika-aloitus |
|----------|-------------|
| **Python** | `cd python && pip install -r requirements.txt && python foundry-local.py` |
| **C#** | `cd csharp && dotnet run` |
| **JavaScript** | `cd javascript && npm install && node foundry-local.mjs` |

---

## Työpajan osat

### Osa 1: Aloitus Foundry Localilla

**Laboratorio-opas:** [`labs/part1-getting-started.md`](labs/part1-getting-started.md)

- Mikä Foundry Local on ja miten se toimii
- CLI:n asentaminen Windowsiin ja macOS:ään
- Malleihin tutustuminen – luettelointi, lataaminen ja suorittaminen
- Mallialiasten ja dynaamisten porttien ymmärtäminen

---

### Osa 2: Syväsukellus Foundry Local SDK:hon

**Laboratorio-opas:** [`labs/part2-foundry-local-sdk.md`](labs/part2-foundry-local-sdk.md)

- Miksi käyttää sovelluskehityksessä SDK:ta CLI:n sijaan
- Pythonin, JavaScriptin ja C:n ajantasaiset SDK-mallit#
- Palvelun hallinta, luettelon selaaminen ja mallin elinkaaren hallinta (lataaminen, lataaminen muistiin ja muistista poistaminen)
- Pika-aloitusmallit: Python `initialize()`, JavaScript `create()`, C# `CreateAsync()`
- Mallin metatiedot, aliakset ja laitteistosta riippuvaisen version valinta

---

### Osa 3: SDK:t ja API:t

**Laboratorio-opas:** [`labs/part3-sdk-and-apis.md`](labs/part3-sdk-and-apis.md)

- Yhteyden muodostaminen Foundry Localiin Pythonista, JavaScriptistä ja C:stä#
- Foundry Local SDK:n käyttäminen palvelun ohjelmalliseen hallintaan
- Keskustelun täydennysten suoratoisto OpenAI-yhteensopivan API:n kautta
- Kunkin kielen SDK-metodien viiteopas

**Koodiesimerkit:**

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| Python | `python/foundry-local.py` | Perustason keskustelun suoratoisto |
| C# | `csharp/BasicChat.cs` | Keskustelun suoratoisto .NETillä |
| JavaScript | `javascript/foundry-local.mjs` | Keskustelun suoratoisto Node.js:llä |

---

### Osa 4: Hakuavusteinen generointi (RAG)

**Laboratorio-opas:** [`labs/part4-rag-fundamentals.md`](labs/part4-rag-fundamentals.md)

- Mitä RAG on ja miksi sillä on merkitystä
- Muistissa olevan tietämyskannan rakentaminen
- Avainsanojen päällekkäisyyteen perustuva haku pisteytyksellä
- Perusteltujen järjestelmäkehotteiden koostaminen
- Täydellisen RAG-putken suorittaminen laitteella

**Koodiesimerkit:**

| Kieli | Tiedosto |
|----------|------|
| Python | `python/foundry-local-rag.py` |
| C# | `csharp/RagPipeline.cs` |
| JavaScript | `javascript/foundry-local-rag.mjs` |

---

### Osa 5: Tekoälyagenttien rakentaminen

**Laboratorio-opas:** [`labs/part5-single-agents.md`](labs/part5-single-agents.md)

- Mikä tekoälyagentti on (verrattuna suoraan LLM-kutsuun)
- -malli `ChatAgent` ja Microsoft Agent Framework
- Järjestelmäohjeet, persoonat ja monivuorovaikutteiset keskustelut
- Rakenteinen tuloste (JSON) agenteilta

**Koodiesimerkit:**

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| Python | `python/foundry-local-with-agf.py` | Yksittäinen agentti Agent Frameworkilla |
| C# | `csharp/SingleAgent.cs` | Yksittäinen agentti (ChatAgent-malli) |
| JavaScript | `javascript/foundry-local-with-agent.mjs` | Yksittäinen agentti (ChatAgent-malli) |

---

### Osa 6: Moniagenttiset työnkulut

**Laboratorio-opas:** [`labs/part6-multi-agent-workflows.md`](labs/part6-multi-agent-workflows.md)

- Moniagenttiset putket: tutkija → kirjoittaja → toimittaja
- Peräkkäinen orkestrointi ja palautesilmukat
- Jaettu määritys ja rakenteiset luovutukset
- Oman moniagenttisen työnkulun suunnittelu

**Koodiesimerkit:**

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| Python | `python/foundry-local-multi-agent.py` | Kolmen agentin putki |
| C# | `csharp/MultiAgent.cs` | Kolmen agentin putki |
| JavaScript | `javascript/foundry-local-multi-agent.mjs` | Kolmen agentin putki |

---

### Osa 7: Zava Creative Writer – huipennussovellus

**Laboratorio-opas:** [`labs/part7-zava-creative-writer.md`](labs/part7-zava-creative-writer.md)

- Tuotantotyyppinen moniagenttisovellus, jossa on 4 erikoistunutta agenttia
- Peräkkäinen putki ja arvioijan ohjaamat palautesilmukat
- Suoratoistotuloste, tuoteluettelohaku ja rakenteiset JSON-luovutukset
- Täysi toteutus: Python (FastAPI), JavaScript (Node.js CLI)ja C# (.NET-konsoli)

**Koodiesimerkit:**

| Kieli | Hakemisto | Kuvaus |
|----------|-----------|-------------|
| Python | `zava-creative-writer-local/src/api/` | FastAPI-verkkopalvelu orkestroijalla |
| JavaScript | `zava-creative-writer-local/src/javascript/` | Node.js CLI -sovellus |
| C# | `zava-creative-writer-local/src/csharp/` | .NET 10 -konsolisovellus |

---

### Osa 8: Arviointilähtöinen kehitys

**Laboratorio-opas:** [`labs/part8-evaluation-led-development.md`](labs/part8-evaluation-led-development.md)

- Rakenna tekoälyagenttien järjestelmällinen arviointikehys vertailuaineistojen avulla
- Sääntöpohjaiset tarkistukset (pituus, avainsanojen kattavuus ja kielletyt termit) + LLM-tuomarin pisteytys
- Kehoteversioiden rinnakkainen vertailu koontipistekorteilla
- Laajentaa osan 7 Zava Editor -agenttimallia offline-testisarjaksi
- Pythonin, JavaScriptin ja C:n# opintopolut

**Koodiesimerkit:**

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| Python | `python/foundry-local-eval.py` | Arviointikehys |
| C# | `csharp/AgentEvaluation.cs` | Arviointikehys |
| JavaScript | `javascript/foundry-local-eval.mjs` | Arviointikehys |

---

### Osa 9: Puheen litterointi Whisperillä

**Laboratorio-opas:** [`labs/part9-whisper-voice-transcription.md`](labs/part9-whisper-voice-transcription.md)

- Puheen muuntaminen tekstiksi paikallisesti suoritettavalla OpenAI Whisperillä
- Yksityisyys etusijalla äänen käsittelyssä – ääni ei koskaan poistu laitteeltasi
- Pythonin, JavaScriptin ja C:n# opintopolut; JavaScript-esimerkissä käytetään natiivia `AudioSession`
- Sisältää Zava-teemaisia äänitiedostoja käytännön harjoitteluun

**Koodiesimerkit:**

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| Python | `python/foundry-local-whisper.py` | Whisper-pohjainen puheen litterointi |
| C# | `csharp/WhisperTranscription.cs` | Whisper-puheentunnistus |
| JavaScript | `javascript/foundry-local-whisper.mjs` | Whisper-puheentunnistus |

> **Huomautus:** Esimerkeissä Foundry Local SDK:ta käytetään Whisper-mallin lataamiseen ja käyttöönottoon. Tämän jälkeen puhe litteroidaan natiivien ääni-istuntojen tai asiakasohjelmien avulla. Katso luettelosta saatavilla olevat Whisper-aliakset. Mallien lataaminen edellyttää internetyhteyttä; päättely suoritetaan paikallisesti.

---

### Osa 10: Mukautettujen tai Hugging Face -mallien käyttäminen

**Työpajaopas:** [`labs/part10-custom-models.md`](labs/part10-custom-models.md)

- Hugging Face -mallien kääntäminen optimoituun ONNX-muotoon ONNX Runtime GenAI -mallinrakentajalla
- Laitteistokohtainen kääntäminen (CPU, NVIDIA-näytönohjain, DirectML, WebGPU) ja kvantisointi (int4, fp16, bf16)
- Chat-mallipohjan määritystiedostojen luominen Foundry Localia varten
- Käännettyjen mallien lisääminen Foundry Localin välimuistiin
- Mukautettujen mallien suorittaminen CLI:n, REST API:n ja OpenAI SDK:n kautta
- Viite-esimerkki: Qwenin kääntäminen/Qwen3-0.6B päästä päähän

---

### Osa 11: Työkalukutsut paikallisilla malleilla

**Työpajaopas:** [`labs/part11-tool-calling.md`](labs/part11-tool-calling.md)

- Ota paikalliset mallit kutsumaan ulkoisia funktioita (työkalu-/funktiokutsut)
- Määritä työkalumääritykset OpenAI-funktiokutsumuodossa
- Käsittele monivaiheista työkalukutsujen keskustelunkulkua
- Suorita työkalukutsut paikallisesti ja palauta tulokset mallille
- Tarkista mallin ominaisuudet ennen työkalukutsujen käyttämistä
- Käytä työkalukutsuissa OpenAI-yhteensopivia asiakasohjelmia

**Koodiesimerkit:**

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| Python | `python/foundry-local-tool-calling.py` | Työkalukutsut sää- ja/väestötyökaluilla |
| C# | `csharp/ToolCalling.cs` | Työkalukutsut .NETillä |
| JavaScript | `javascript/foundry-local-tool-calling.mjs` | Työkalukutsut OpenAI-asiakasohjelmalla |

---

### Osa 12: Verkkokäyttöliittymän rakentaminen Zava Creative Writerille

**Työpajaopas:** [`labs/part12-zava-ui.md`](labs/part12-zava-ui.md)

- Lisää selainpohjainen käyttöliittymä Zava Creative Writeriin
- Tarjoa jaettu käyttöliittymä Pythonilla (FastAPI), JavaScriptillä (Node.js HTTP:llä)ja C:llä# (ASP.NET Corella)
- Käytä selaimessa suoratoistavaa NDJSON-dataa Fetch API:n ja ReadableStreamin avulla
- Agentin tilaa ilmaisevat tunnisteet ja artikkelitekstin reaaliaikainen suoratoisto

**Koodin (jaettu käyttöliittymä):**

| Tiedosto | Kuvaus |
|------|-------------|
| `zava-creative-writer-local/ui/index.html` | Sivun asettelu |
| `zava-creative-writer-local/ui/style.css` | Tyylit |
| `zava-creative-writer-local/ui/app.js` | Suoratoiston lukija ja DOM-päivityslogiikka |

**Taustajärjestelmän lisäykset:**

| Kieli | Tiedosto | Kuvaus |
|----------|------|-------------|
| Python | `zava-creative-writer-local/src/api/main.py` | Päivitetty tarjoamaan staattinen käyttöliittymä |
| JavaScript | `zava-creative-writer-local/src/javascript/server.mjs` | Uusi HTTP-palvelin, joka käärii orkestroijan |
| C# | `zava-creative-writer-local/src/csharp-web/Program.cs` | Uusi ASP.NET Coren minimal API -projekti |

---

### Osa 13: Työpaja valmis

**Työpajaopas:** [`labs/part13-workshop-complete.md`](labs/part13-workshop-complete.md)

- Yhteenveto kaikesta, mitä olet rakentanut 12 osan aikana
- Lisää ideoita sovellustesi laajentamiseen
- Linkkejä resursseihin ja dokumentaatioon

---

## Projektin rakenne

```
├── python/                        # Python examples
│   ├── foundry-local.py           # Basic chat
│   ├── foundry-local-with-agf.py  # Single agent (AGF)
│   ├── foundry-local-rag.py       # RAG pipeline
│   ├── foundry-local-multi-agent.py # Multi-agent workflow
│   ├── foundry-local-eval.py      # Agent evaluation framework
│   ├── foundry-local-whisper.py   # Whisper voice transcription
│   ├── foundry-local-tool-calling.py # Tool/function calling
│   └── requirements.txt
├── csharp/                        # C# examples
│   ├── Program.cs                 # CLI router (chat|rag|agent|multi|eval|whisper|toolcall)
│   ├── BasicChat.cs               # Basic chat
│   ├── RagPipeline.cs             # RAG pipeline
│   ├── SingleAgent.cs             # Single agent (ChatAgent pattern)
│   ├── MultiAgent.cs              # Multi-agent workflow
│   ├── AgentEvaluation.cs         # Agent evaluation framework
│   ├── WhisperTranscription.cs    # Whisper voice transcription
│   ├── ToolCalling.cs             # Tool/function calling
│   └── csharp.csproj
├── javascript/                    # JavaScript examples
│   ├── foundry-local.mjs          # Basic chat
│   ├── foundry-local-with-agent.mjs # Single agent
│   ├── foundry-local-rag.mjs     # RAG pipeline
│   ├── foundry-local-multi-agent.mjs # Multi-agent workflow
│   ├── foundry-local-eval.mjs     # Agent evaluation framework
│   ├── foundry-local-whisper.mjs  # Whisper voice transcription
│   ├── foundry-local-tool-calling.mjs # Tool/function calling
│   └── package.json
├── zava-creative-writer-local/ # Production multi-agent app
│   ├── ui/                        # Shared browser UI (Part 12)
│   │   ├── index.html             # Page layout
│   │   ├── style.css              # Styling
│   │   └── app.js                 # Stream reader and DOM updates
│   └── src/
│       ├── api/                   # Python FastAPI service
│       │   ├── main.py            # FastAPI server (serves UI)
│       │   ├── orchestrator.py    # Pipeline coordinator
│       │   ├── foundry_config.py  # Shared Foundry Local config
│       │   ├── requirements.txt
│       │   └── agents/            # Researcher, Product, Writer, Editor
│       ├── javascript/            # Node.js CLI and web server
│       │   ├── main.mjs           # CLI entry point
│       │   ├── server.mjs         # HTTP server with UI (Part 12)
│       │   ├── foundryConfig.mjs
│       │   └── package.json
│       ├── csharp/                # .NET 10 console app
│       │   ├── Program.cs
│       │   └── ZavaCreativeWriter.csproj
│       └── csharp-web/            # .NET 10 web API (Part 12)
│           ├── Program.cs
│           └── ZavaCreativeWriterWeb.csproj
├── labs/                          # Step-by-step lab guides
│   ├── part1-getting-started.md
│   ├── part2-foundry-local-sdk.md
│   ├── part3-sdk-and-apis.md
│   ├── part4-rag-fundamentals.md
│   ├── part5-single-agents.md
│   ├── part6-multi-agent-workflows.md
│   ├── part7-zava-creative-writer.md
│   ├── part8-evaluation-led-development.md
│   ├── part9-whisper-voice-transcription.md
│   ├── part10-custom-models.md
│   ├── part11-tool-calling.md
│   ├── part12-zava-ui.md
│   └── part13-workshop-complete.md
├── samples/
│   └── audio/                     # Zava-themed WAV files for Part 9
│       ├── generate_samples.py    # TTS script (pyttsx3) to create WAVs
│       └── README.md              # Sample descriptions
├── AGENTS.md                      # Coding agent instructions
├── package.json                   # Root devDependency (mermaid-cli)
├── LICENSE                        # MIT licence
└── README.md
```

---

## Resurssit

| Resurssi | Linkki |
|----------|------|
| Foundry Local -verkkosivusto | [foundrylocal.ai](https://foundrylocal.ai) |
| Malliluettelo | [foundrylocal.ai/mallit](https://www.foundrylocal.ai/models) |
| Foundry Local GitHubissa | [github.com/microsoft/foundry-local](https://github.com/microsoft/foundry-local) |
| Aloitusopas | [Microsoft Learn – Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/get-started) |
| Foundry Local SDK:n viiteopas | [Microsoft Learn – SDK:n viiteopas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) |
| Microsoft Agent Framework | [Microsoft Learn – Agent Framework](https://learn.microsoft.com/en-us/agent-framework/) |
| OpenAI Whisper | [github.com/openai/whisper](https://github.com/openai/whisper) |
| ONNX Runtime GenAI | [github.com/microsoft/onnxruntime-genai](https://github.com/microsoft/onnxruntime-genai) |

---

## Lisenssi

Tämä projekti on lisensoitu [MIT-lisenssillä](../../LICENSE).

---

**Mukavia rakennuspuuhia!! 🚀**

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->