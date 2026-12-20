# Muutosloki — Foundry Local Workshop

Kaikki tämän työpajan merkittävät muutokset dokumentoidaan alla.

---

## Julkaisematon — SDK:n ja työpajan päivitys

### Muutettu
- Siirrettiin Python-, JavaScript- ja C# -esimerkit ja Zava-taustajärjestelmät käyttämään nykyisiä Foundry Local SDK:n ohjelmointirajapintoja, mukaan lukien Python Agent Framework -liitin ja natiivit ääni-istunnot.
- Työpajan ennakkovaatimukset päivitettiin: Python 3.11–3.14, Node.js 22+ ja .NET 10. Samalla JavaScript-pakettien moottorivaatimukset yhdenmukaistettiin.
- Englanninkieliset labraoppaat ja README päivitettiin nykyisiä CLI-komentoja, mallien ominaisuuksien tunnistusta, SDK:n elinkaarta ja mukautettujen mallien rekisteröintiä varten.
- Selvennettiin, mitkä aiemmista tunnetuista ongelmista on vielä vahvistettava nykyisillä SDK-versioilla ja laitteistoilla.
- Lisättiin vahvistusraportti ja palautettiin ohjatut SDK- ja agenttiharjoitukset.
- NPU:n vahvistuskomentosarja irrotettiin riippuvuudesta tiettyyn klooniin ja laitteistokuvaukseen.
- Pääasialliseen C# -projektiin valittiin Agent Framework 1.28.0, ja versio mainittiin yhden agentin labrassa.
- JavaScript SDK päivitettiin versioon 2.5.0, ja keskustelussa sekä litteroinnissa käytettiin natiiveja istuntoja.

### Korjattu
- Käsitellään odottamattomat tuomarin vastaukset yhdenmukaisesti kaikissa arviointiesimerkeissä keksimättä oletuspisteitä.
- Saavuttamattomissa ollut Olive-reseptien linkki korvattiin toimivalla Olive-dokumentaation linkillä.
- Korjattiin JavaScript-verkkopalvelimen polku jaettuun Zava-käyttöliittymään.
- Alustatietojen linkki päivitettiin lähdeprojektin ankkurin muututtua.
- Ohitetaan uudet luodut esimerkkien WAV-tiedostot ja paikallisten ympäristötiedostojen muunnelmat.
- Puuttuvat tai tyhjät luodut äänitiedostot ilmoitetaan virheinä, ja olemassa olevat tiedostot lasketaan erikseen.
- Korjattiin Python-esimerkkien ja capstone-projektin lint-havainnot.
- Python-capstone-projektin revisio- ja loppuarviointitapahtumat säilytetään oikein NDJSON-muodossa.
- Virheelliset capstone-editorin päätökset hylätään sen sijaan, että ne tulkittaisiin hyväksynnäksi.
- JavaScript- ja C# -litterointiesimerkeissä säilytetään WAV-tiedostojen PCM-ääni, vaikka RIFF-lohkoja olisi laajennettu tai lisätty.
- Esimerkin äänioppaassa korjattiin osanumero, kestot ja luontiohjeet.

---

## 2026-03-11 — Osat 12 ja 13, verkkokäyttöliittymä, Whisperin uudelleenkirjoitus, WinML/QNN-korjaus ja vahvistus

### Lisätty
- **Osa 12: verkkokäyttöliittymän rakentaminen Zava Creative Writerille** — uusi labraopas (`labs/part12-zava-ui.md`) harjoituksineen, jotka käsittelevät NDJSON-virtausta, selaimen `ReadableStream`reaaliaikaisia agentin tilamerkkejä ja artikkelitekstin suoratoistoa
- **Osa 13: työpaja suoritettu** — uusi yhteenvetolabra (`labs/part13-workshop-complete.md`) joka kertaa kaikki 12 osaa ja sisältää jatkoideoita sekä linkkejä lisäresursseihin
- **Zavan käyttöliittymä:** `zava-creative-writer-local/ui/index.html`, `style.css`, `app.js` — jaettu tavallinen HTML/CSS/JS-selainkäyttöliittymä, jota kaikki kolme taustajärjestelmää käyttävät
- **JavaScript-HTTP-palvelin:** `zava-creative-writer-local/src/javascript/server.mjs` — uusi Express-tyylinen HTTP-palvelin, joka käärii orkestroijan selaimella käytettäväksi
- **C# ASP.NET Core -taustajärjestelmä:** `zava-creative-writer-local/src/csharp-web/Program.cs` ja `ZavaCreativeWriterWeb.csproj` — uusi minimaalinen API-projekti, joka tarjoaa käyttöliittymän ja suoratoistaa NDJSON-muotoa
- **Ääniesimerkkien luonti:** `samples/audio/generate_samples.py` — offline-TTS-komentosarja, joka käyttää `pyttsx3` Zava-aiheisten WAV-tiedostojen luomiseen osaa 9 varten
- **Ääniesimerkki:** `samples/audio/zava-full-project-walkthrough.wav` — uusi pidempi ääniesimerkki litteroinnin testaamiseen
- **Vahvistuskomentosarja:** `validate-npu-workaround.ps1` — automaattinen PowerShell-komentosarja NPU:n/QNN-kiertotavan vahvistamiseen kaikissa C# -esimerkeissä
- **Mermaid-kaavioiden SVG-tiedostot:** `images/part12-architecture.svg`, `part12-message-types.svg`, `part12-streaming-sequence.svg`
- **WinML:n monialustatuki:** Kaikki kolme C# `.csproj` -tiedostoa (`csharp/csharp.csproj`, `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj`, `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj`) käyttävät nyt ehdollista TFM:ää ja toisensa poissulkevia pakettiviittauksia monialustatuen toteuttamiseksi. Windowsissa: `net9.0-windows10.0.26100` TFM sekä `Microsoft.AI.Foundry.Local.WinML` (superset, joka sisältää QNN EP -laajennuksen). Muissa kuin Windows-ympäristöissä: `net9.0` TFM sekä `Microsoft.AI.Foundry.Local` (perus-SDK). Zava-projektien kovakoodattu `win-arm64` RID korvattiin automaattisella tunnistuksella. Transitiivisen riippuvuuden kiertotapa sulkee pois natiiviresurssit paketista `Microsoft.ML.OnnxRuntime.Gpu.Linux` , jossa on rikkinäinen win-arm64-viittaus. Aiempi C:n seitsemästä/tiedostosta poistettiin NPU:n try# catch-kiertotapa.

### Muutettu
- **Osa 9 (Whisper):** Uudistettu merkittävästi — JavaScript käyttää nyt SDK:n sisäänrakennettua `AudioClient` (`model.createAudioClient()`) manuaalisen ONNX Runtime -päättelyn sijaan; arkkitehtuurikuvaukset, vertailutaulukot ja putkikaaviot päivitettiin vastaamaan JS:n/C:n# `AudioClient` lähestymistapaa verrattuna Pythonin ONNX Runtime -lähestymistapaan
- **Osa 11:** Siirtymislinkit päivitettiin (osoittavat nyt osaan 12); lisättiin renderöidyt SVG-kaaviot työkalukutsujen kulusta ja sekvenssistä
- **Osa 10:** Siirtyminen päivitettiin niin, että se kulkee osan 12 kautta työpajan päättämisen sijaan
- **Python Whisper (`foundry-local-whisper.py`):** Laajennettiin lisäämällä ääniesimerkkejä ja parantamalla virheenkäsittelyä
- **JavaScript Whisper (`foundry-local-whisper.mjs`):** Kirjoitettiin uudelleen käyttämään `model.createAudioClient()` ja `audioClient.transcribe()` manuaalisten ONNX Runtime -istuntojen sijaan
- **Python FastAPI (`zava-creative-writer-local/src/api/main.py`):** Päivitettiin tarjoamaan staattisia käyttöliittymätiedostoja API:n rinnalla
- **Zavan C# konsoli (`zava-creative-writer-local/src/csharp/Program.cs`):** NPU:n kiertotapa poistettiin (nyt WinML-paketti hoitaa sen)
- **README.md:** Lisättiin osan 12 osio, jossa on koodiesimerkkitaulukot ja taustajärjestelmien lisäykset; lisättiin osan 13 osio; päivitettiin oppimistavoitteet ja projektirakenne
- **KNOWN-ISSUES.md:** Ratkaistu ongelma poistettiin: ongelma #7 (C:n# SDK:n NPU-malliversio — WinML-paketti hoitaa sen nyt). Jäljellä olevat ongelmat numeroitiin uudelleen välille #1–#6. Ympäristötiedot päivitettiin .NET SDK 10.0.104:llä
- **AGENTS.md:** Projektirakenteen puu päivitettiin uusilla `zava-creative-writer-local` merkinnöillä (`ui/`, `csharp-web/`, `server.mjs`); C:n# keskeiset paketit ja ehdollisen TFM:n tiedot päivitettiin
- **labratiedosto/part2-foundry-local-sdk.md:** Päivitettiin `.csproj` esimerkki esittämään täydellinen monialustamalli ehdollisella TFM:llä, toisensa poissulkevilla pakettiviittauksilla ja selittävällä huomautuksella

### Vahvistettu
- Kaikki kolme C# -projektia (`csharp`, `ZavaCreativeWriter`, `ZavaCreativeWriterWeb`) kääntyvät onnistuneesti Windows ARM64:ssä
- Keskusteluesimerkki (`dotnet run chat`): malli latautuu muodossa `phi-3.5-mini-instruct-qnn-npu:1` WinML:n kautta/QNN — NPU-muunnelma latautuu suoraan ilman CPU-varakäyttöä
- Agenttiesimerkki (`dotnet run agent`): toimii alusta loppuun monivaiheisella keskustelulla, poistumiskoodi 0
- Foundry Local CLI v0.8.117 ja SDK v0.9.0, .NET SDK 9.0.312

---

## 2026-03-11 — koodikorjaukset, mallien siivous, Mermaid-kaaviot ja vahvistus

### Korjattu
- **Kaikki 21 koodiesimerkkiä (7 Python-, 7 JavaScript- ja 7 C#):** Lisättiin `model.unload()` / `unload_model()` / `model.UnloadAsync()` siivous poistuttaessa OGA-muistivuodon varoitusten poistamiseksi (Tunnettu ongelma #4)
- **csharp/WhisperTranscription.cs:** Hauraan suhteellisen `AppContext.BaseDirectory` polun tilalle lisättiin `FindSamplesDirectory()` hakemistoissa ylöspäin kulkeva polku, jolla etsitään `samples/audio` luotettavasti (Tunnettu ongelma #7)
- **csharp/csharp.csproj:** Kovakoodatun `<RuntimeIdentifier>win-arm64</RuntimeIdentifier>` tilalle lisättiin automaattinen tunnistus vararatkaisuna käyttäen `$(NETCoreSdkRuntimeIdentifier)` jotta `dotnet run` toimii kaikilla alustoilla ilman `-r` lippua ([Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497))

### Muutettu
- **Osa 8:** Arviointiin perustuva iterointisilmukka muutettiin ASCII-laatikkokaaviosta renderöidyksi SVG-kuvaksi
- **Osa 10:** Käännösputken ASCII-nuolikaavio muutettiin renderöidyksi SVG-kuvaksi
- **Osa 11:** Työkalukutsujen kulku- ja sekvenssikaaviot muutettiin renderöidyiksi SVG-kuviksi
- **Osa 10:** Osio ”Työpaja suoritettu!” siirrettiin osaan 11 (viimeiseen labraan); se korvattiin ”Seuraavat vaiheet” -linkillä
- **KNOWN-ISSUES.md:** Kaikki ongelmat vahvistettiin kokonaan uudelleen CLI-versiota v0.8.117 vasten. Ratkaistu OGA-muistivuoto poistettiin (siivous lisätty), Whisperin polku (FindSamplesDirectory), HTTP 500 jatkuvassa päättelyssä (ei toistunut, [#494](https://github.com/microsoft/Foundry-Local/issues/494)), tool_choice rajoitukset (toimivat nyt seuraavien kanssa: `"required"` ja tiettyjen toimintojen kohdistaminen qwen2.5-0.5b-mallissa). JavaScript Whisper -ongelma päivitettiin — kaikki tiedostot palauttavat nyt tyhjää/binääridataa (v0.9.x-version regressio, vakavuus nostettu merkittäväksi). Päivitettiin #neljän C:n# RID automaattisen tunnistuksen kiertotavalla ja [#497](https://github.com/microsoft/Foundry-Local/issues/497) -linkillä. Avoimia ongelmia on jäljellä 7.
- **javascript/foundry-local-whisper.mjs:** Siivousmuuttujan nimi korjattiin (`whisperModel` → `model`)

### Vahvistettu
- Python: `foundry-local.py`, `foundry-local-rag.py`, `foundry-local-tool-calling.py` — suoritettiin onnistuneesti ja siivottiin
- JavaScript: `foundry-local.mjs`, `foundry-local-rag.mjs`, `foundry-local-tool-calling.mjs` — suoritettiin onnistuneesti ja siivottiin
- C#: `dotnet build` onnistuu: 0 varoitusta, 0 virhettä (net9.0-kohde)
- Kaikki 7 Python-tiedostoa läpäisevät `py_compile` syntaksintarkistuksen
- Kaikki 7 JavaScript-tiedostoa läpäisevät `node --check` syntaksin validoinnin

---

## 2026-03-10 — osa 11: työkalukutsut, SDK:n API-laajennus ja mallien kattavuus

### Lisätty
- **Osa 11: työkalukutsut paikallisilla malleilla** — uusi labraopas (`labs/part11-tool-calling.md`) jossa on kahdeksan harjoitusta työkalumäärityksistä, monivaiheisesta työnkulusta, useista työkalukutsuista, mukautetuista työkaluista, ChatClient-työkalukutsuista ja `tool_choice`
- **Python-esimerkki:** `python/foundry-local-tool-calling.py` — työkalukutsut käyttämällä `get_weather`/`get_population` työkaluja OpenAI SDK:n kautta
- **JavaScript-esimerkki:** `javascript/foundry-local-tool-calling.mjs` — työkalukutsut SDK:n natiivin `ChatClient` (`model.createChatClient()`)
- **C# esimerkki:** `csharp/ToolCalling.cs` — työkalukutsut käyttämällä `ChatTool.CreateFunctionTool()` OpenAI C:n# SDK:ta
- **Osa 2, harjoitus 7:** Natiivit `ChatClient` — `model.createChatClient()` (JS-) ja `model.GetChatClientAsync()` (C-#) vaihtoehtoina OpenAI SDK:lle
- **Osa 2, harjoitus 8:** Mallimuunnelmat ja laitteiston valinta — `selectVariant()`, `variants`, NPU-muunnelmien taulukko (7 mallia)
- **Osa 2, harjoitus 9:** Mallien päivitykset ja luettelon päivitys — `is_model_upgradeable()`, `upgrade_model()`, `updateModels()`
- **Osa 2, harjoitus 10:** Päättelymallit — `phi-4-mini-reasoning` ja `<think>` tagien jäsennysesimerkit
- **Osa 3, harjoitus 4:** `createChatClient` vaihtoehtona OpenAI SDK:lle, suoratoiston takaisinkutsumallin dokumentaatiolla
- **AGENTS.md:** Lisättiin työkalukutsujen, ChatClientin ja päättelymallien koodauskäytännöt

### Muutettu
- **Osa 1:** Malliluetteloa laajennettiin — lisättiin phi-4-mini-reasoning, gpt-oss-20b, phi-4, qwen2.5-7b, qwen2.5-coder-7b ja whisper-large-v3-turbo
- **Osa 2:** API-viitetaulukoita laajennettiin — lisättiin `createChatClient`, `createAudioClient`, `removeFromCache`, `selectVariant`, `variants`, `isLoaded`, `stopWebService`, `is_model_upgradeable`, `upgrade_model`, `httpx_client`, `getModels`, `getCachedModels`, `getLoadedModels`, `updateModels`, `GetModelVariantAsync`, `UpdateModelsAsync`
- **Osa 2:** Harjoitukset 7–9 numeroitiin uudelleen harjoituksiksi 10–13 uusien harjoitusten lisäämiseksi
- **Osa 3:** Keskeiset opit -taulukkoon lisättiin natiivi ChatClient
- **README.md:** Lisättiin osan 11 osio koodiesimerkkitaulukkoineen ja oppimistavoitteineen #11; projektirakenteen puu päivitettiin
- **csharp/Program.cs:** Lisättiin `toolcall` tapaus CLI-reitittimeen ja päivitettiin ohjeteksti

---

## 2026-03-09 — SDK v0.9.0 -päivitys, brittienglanti ja validointikierros

### Muutettu
- **Kaikki koodiesimerkit (Python, JavaScript, C#):** Päivitettiin käyttämään Foundry Local SDK v0.9.0 -ohjelmointirajapintaa — korjattiin `await catalog.getModel()` (puuttui `await`), päivitettiin `FoundryLocalManager` alustusmallit ja korjattiin päätepisteiden tunnistus
- **Kaikki labraoppaat (osat 1–10):** Muutettiin brittienglanniksi (esimerkiksi colour, catalogue, optimised)
- **Kaikki laboratorion ohjeet:** SDK-koodiesimerkit päivitetty vastaamaan v0.9.0:n API-pintaa
- **Kaikki laboratorion ohjeet:** API-viitetaulukot ja harjoitusten koodilohkot päivitetty
- **JavaScriptin kriittinen korjaus:** Lisättiin puuttuva `await` kohteeseen `catalog.getModel()` — palautti `Promise` ei `Model` objektin, mikä aiheutti huomaamattomia virheitä myöhemmissä vaiheissa

### Vahvistettu
- Kaikki Python-esimerkit toimivat onnistuneesti Foundry Local -palvelua vasten
- Kaikki JavaScript-esimerkit toimivat onnistuneesti (Node.js 18 tai uudempi)
- C# projekti kääntyy ja toimii .NET 9.0:ssa (taaksepäinyhteensopiva net8.0 SDK -kokoonpanosta)
- Työpajassa muokattiin ja vahvistettiin 29 tiedostoa

---

## Tiedostohakemisto

| Tiedosto | Viimeksi päivitetty | Kuvaus |
|------|-------------|-------------|
| `labs/part1-getting-started.md` | 2026-03-10 | Laajennettu malliluettelo |
| `labs/part2-foundry-local-sdk.md` | 2026-03-10 | Uudet harjoitukset 7–10, laajennetut API-taulukot |
| `labs/part3-sdk-and-apis.md` | 2026-03-10 | Uusi harjoitus 4 (ChatClient), päivitetyt yhteenvedot |
| `labs/part4-rag-fundamentals.md` | 2026-03-09 | SDK v0.9.0 + brittiläinen englanti |
| `labs/part5-single-agents.md` | 2026-03-09 | SDK v0.9.0 + brittiläinen englanti |
| `labs/part6-multi-agent-workflows.md` | 2026-03-09 | SDK v0.9.0 + brittiläinen englanti |
| `labs/part7-zava-creative-writer.md` | 2026-03-09 | SDK v0.9.0 + brittiläinen englanti |
| `labs/part8-evaluation-led-development.md` | 2026-03-11 | Mermaid-kaavio |
| `labs/part9-whisper-voice-transcription.md` | 2026-03-09 | SDK v0.9.0 + brittiläinen englanti |
| `labs/part10-custom-models.md` | 2026-03-11 | Mermaid-kaavio, Workshop Complete siirretty osaan 11 |
| `labs/part11-tool-calling.md` | 2026-03-11 | Uusi laboratorio, Mermaid-kaaviot, Workshop Complete -osio |
| `python/foundry-local-tool-calling.py` | 2026-03-10 | Uutta: työkalukutsuesimerkki |
| `javascript/foundry-local-tool-calling.mjs` | 2026-03-10 | Uutta: työkalukutsuesimerkki |
| `csharp/ToolCalling.cs` | 2026-03-10 | Uutta: työkalukutsuesimerkki |
| `csharp/Program.cs` | 2026-03-10 | Lisätty `toolcall` CLI-komento |
| `README.md` | 2026-03-10 | Osa 11, projektin rakenne |
| `AGENTS.md` | 2026-03-10 | Työkalukutsut + ChatClient-käytännöt |
| `KNOWN-ISSUES.md` | 2026-03-11 | Ratkaistu Issue poistettu #7, avoimia issueja jäljellä 6 |
| `csharp/csharp.csproj` | 2026-03-11 | Alustariippumaton TFM, WinML/perus-SDK:n ehdolliset viittaukset |
| `zava-creative-writer-local/src/csharp/ZavaCreativeWriter.csproj` | 2026-03-11 | Alustariippumaton TFM, RID:n automaattinen tunnistus |
| `zava-creative-writer-local/src/csharp-web/ZavaCreativeWriterWeb.csproj` | 2026-03-11 | Alustariippumaton TFM, RID:n automaattinen tunnistus |
| `csharp/BasicChat.cs` | 2026-03-11 | NPU:n try-/catch-kiertotapa poistettu |
| `csharp/SingleAgent.cs` | 2026-03-11 | NPU:n try-/catch-kiertotapa poistettu |
| `csharp/MultiAgent.cs` | 2026-03-11 | NPU:n try-/catch-kiertotapa poistettu |
| `csharp/RagPipeline.cs` | 2026-03-11 | NPU:n try-/catch-kiertotapa poistettu |
| `csharp/AgentEvaluation.cs` | 2026-03-11 | NPU:n try-/catch-kiertotapa poistettu |
| `labs/part2-foundry-local-sdk.md` | 2026-03-11 | Alustariippumaton .csproj-esimerkki |
| `AGENTS.md` | 2026-03-11 | Päivitetyt C# -paketit ja TFM-tiedot |
| `CHANGELOG.md` | 2026-03-11 | Tämä tiedosto |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->