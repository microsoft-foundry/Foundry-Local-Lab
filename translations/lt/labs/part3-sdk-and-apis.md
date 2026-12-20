![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 3 dalis. Foundry Local SDK naudojimas su OpenAI

> **Tikslas:** Prisijunkite prie vietinio modelio ir stebėkite srautinį atsakymą.

## Apžvalga

2 dalyje sužinojote, kaip Foundry Local SDK paruošia modelį. Šiame praktiniame darbe užduosite jam klausimą naudodami savąją sesiją arba su OpenAI suderinamą klientą.

SDK tvarko **valdymo plokštumą**: modelio paiešką, atsisiuntimą ir įkėlimą. O **duomenų plokštumai**, galite naudoti OpenAI klientą pokalbio užklausai siųsti pasirinktinei vietinei žiniatinklio tarnybai, o savoji sesija veikia tame pačiame procese. Pasirinkite Python, JavaScript arba C#.

![SDK architektūra](../../../translated_images/lt/part3-sdk-architecture.9925e51f20a277e5.webp)

## Mokymosi tikslai

Baigę šį praktinį darbą galėsite:

- Paruošti modelį naudodami Foundry Local SDK.
- Apibūdinti pasirinktinę žiniatinklio tarnybą ir jos vietinį URL.
- Siųsti pokalbio užbaigimo užklausą naudojant savąją sesiją arba OpenAI SDK klientą.
- Paaiškinti, kuo srautinė išvestis skiriasi nuo viso atsakymo gavimo.
- Palyginti savąjį pokalbį tame pačiame procese su HTTP sąsaja, suderinama su OpenAI.

---

## Būtinosios sąlygos

Užbaikite [1 dalį](part1-getting-started.md) ir [2 dalį](part2-foundry-local-sdk.md). Įdiekite Python 3.11–3.14, Node.js 22 arba naujesnę versiją arba .NET 10 SDK pagal pasirinktą kelią. Python versijų intervalas taip pat apima Agent Framework priklausomybę, nurodytą praktinio seminaro reikalavimuose.

C# projektas skirtas .NET 10. Žr. [.NET gyvavimo ciklą](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Pirmą kartą atsisiunčiant paketus ir modelius reikės interneto ryšio. Modelių prieinamumas ir aparatinės įrangos palaikymas skiriasi; naudokite `foundry model list` kad pamatytumėte savo įrenginiui prieinamus slapyvardžius.

---

## Praktinio darbo užduotys

### 1 užduotis. Paruoškite aplinką

Naudokite pasirinkto pavyzdžio priklausomybių aprašą. Taip įdiegtos API ir pavyzdys bus suderinti, o ne sumaišytos skirtingų SDK kartų versijos.

<details>
<summary><b>🐍 Python</b></summary>

Iš saugyklos šakninio katalogo sukurkite ir aktyvinkite virtualiąją aplinką:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

„macOS“ arba „Linux“ sistemoje:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Dabartinis Foundry paketas yra `foundry-local-sdk`, importuojamas kaip `foundry_local_sdk`; `openai` teikia klientą. Senasis `foundry_local` importas ir `FoundryLocalManager(alias)` bootstrap yra pasenusios API. Žr. [migravimo vadovą](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projektas įdiegia `foundry-local-sdk` ir `openai`. Jo `package.json` nustato SDK versiją: prieš naudodami kitos versijos pavyzdį ją patikrinkite.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projektas naudoja Foundry Local ir OpenAI NuGet paketus. Kurdami naują projektą naudokite [dabartinę SDK projekto konfigūraciją](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ir konkrečiai platformai skirtas vykdymo teikėjo instrukcijas. Senesni projektų failai, kuriuose nurodomas `0.9.x` WinML paketas, yra pasenę; nemaišykite jų nustatymų su dabartinio SDK instrukcijomis, prieš tai neatlikę migravimo.

</details>

### 2 užduotis. Paleiskite srautinį pokalbio užbaigimą

Atverkite visą pasirinkto kelio pavyzdį ir prieš jį paleisdami peržiūrėkite šiuos veiksmus:

1. **Inicializuokite tvarkytuvą** ir iš jo katalogo gaukite modelį pagal slapyvardį.
2. **Atsisiųskite ir įkelkite modelį** kad jis būtų paruoštas išvadoms generuoti.
3. **Pasirinkite užklausos kelią:** Python ir C# naudoja vietinę žiniatinklio tarnybą ir OpenAI klientą. JavaScript sukuria savąją `ChatSession`, todėl žiniatinklio tarnyba nepaleidžiama.
4. **Siųskite pokalbio užbaigimo užklausą** naudodami įkeltą modelį. Spausdinkite kiekvieną teksto dalį jai atvykus, tada išvalykite išteklius.

<details>
<summary><b>🐍 Python – <code>python/foundry-local.py</code></b></summary>

Perskaitykite [`foundry-local.py`](../../../python/foundry-local.py), tada paleiskite jį iš `python` katalogo:

```bash
python foundry-local.py
```

Ieškokite `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, ir `model.download()` / `model.load()`. Po `manager.start_web_service()`pavyzdys sukuria OpenAI bazinį URL iš `manager.urls[0]`. API raktas yra šio vietinio galinio punkto vietaženklis.

</details>

<details>
<summary><b>📘 JavaScript – <code>javascript/foundry-local.mjs</code></b></summary>

Perskaitykite [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), tada paleiskite jį iš `javascript` katalogo:

```bash
node foundry-local.mjs
```

Tvarkytuvė yra funkcijos grąžinama reikšmė `FoundryLocalManager.create()`. Pavyzdys gauna ir įkelia modelį per `manager.catalog`, tada sukuria `ChatSession` ir `Request`. Jo `for await` cikle spausdinami teksto elementai iš `processStreamingRequest()`. Sesija, modelis ir tvarkytuvė išvalomi naudojant `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Perskaitykite [`BasicChat.cs`](../../../csharp/BasicChat.cs). Saugyklos maršrutizatorius paleidžia šį pavyzdį iš `csharp` katalogo:

```bash
dotnet run chat
```

Vykdykite `CreateAsync`, katalogo paiešką, atsisiuntimą ir įkėlimą, tada atlikite OpenAI `ChatClient` iškvietimą. Kito dabartinio pavyzdžio ieškokite čia: [oficialus C# žiniatinklio serverio pavyzdys](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Turėtumėte pamatyti atsakymą į klausimą apie aukso pjūvį. Tiksli formuluotė skirsis. Pirmą kartą vykdant, modelio arba vykdymo teikėjų atsisiuntimas gali užtrukti; jei slapyvardis nepasiekiamas, pasirinkite kitą pokalbių modelį iš katalogo.

> **Trikčių šalinimas:** Jei OpenAI klientas negali prisijungti, patikrinkite, ar žiniatinklio tarnyba buvo paleista prieš nuskaitant jos URL ir ar klientas naudoja tą URL su `/v1`. Nesirinkite spėjamo prievado. Norėdami patikrinti dabartinę sąranką ir teikėjo registraciją, palyginkite su [oficialiais integravimo pavyzdžiais](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Jei sistemoje „Windows“ peradresuota Python išvestis sukelia `UnicodeEncodeError`, nustatykite `$env:PYTHONIOENCODING = "utf-8"` programoje „PowerShell“ prieš paleisdami pavyzdį. Modelio atsakymuose gali būti simbolių, kurių nepalaiko numatytoji terminalo koduotė.

### 3 užduotis. Eksperimentuokite su raginimais

Kai pavyzdys veikia, keiskite po vieną dalyką ir palyginkite rezultatus:

1. Pakeiskite naudotojo klausimą. Kokios informacijos reikia modeliui, kad į jį atsakytų?
2. Pridėkite sistemos pranešimą, apibūdinantį asistento vaidmenį, o naudotojo klausimą palikite tokį patį.
3. Išbandykite nesrautinį užbaigimą: klientas grąžina visą atsakymą, užuot spausdinęs dalis joms atvykstant. Vadovaukitės [integravimo vadovu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) savo kalbai ir įdiegtam SDK.
4. Pakeiskite slapyvardį kitu prieinamu pokalbių modeliu. Palyginkite atsakymo laiką ir kokybę, ne vien atsisiuntimo dydį.

Slapyvardis yra trumpas katalogo paieškai naudojamas pavadinimas; `model.id` nurodo pasirinktą variantą. HTTP klientai užklausose naudoja šį ID, o JavaScript savoji sesija sukuriama iš modelio objekto.

### 4 užduotis. Išbandykite savąjį pokalbį

Aukščiau pateikti Python ir C# pavyzdžiai naudoja vietinį HTTP galinį punktą. JavaScript pavyzdyje naudojamas savasis pokalbis, veikiantis tame pačiame procese ir nereikalaujantis paleisti šio galinio punkto. Tai naudinga, kai programai nereikia išorinio HTTP kliento.

API skiriasi priklausomai nuo SDK kartos. JavaScript paketas 2.5.0 palaiko `ChatSession`; senesnis tiesioginis `ChatClient` nebenaudojamas. Vadove [apie savąjį pokalbį](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) pateikiami savųjų sesijų pavyzdžiai. Naudokite visą pavyzdį ir priklausomybių versijas, atitinkančias pasirinktą API.

---

## Svarbiausios išvados

| Sąvoka | Ką sužinojote |
|---------|------------------|
| Valdymo plokštuma | Foundry Local paruošia modelį ir jį tvarko. |
| Duomenų plokštuma | Išvadų generavimo klientas siunčia raginimą ir gauna atsakymą. |
| Dinaminis galinis punktas | Nuskaitę tarnybos URL po jos paleidimo, naudokite jį su `/v1`. |
| Srautinė išvestis | Atsakymas gaunamas dalimis, o ne kaip viena užbaigta žinutė. |
| Suderinamumas | Foundry Local palaiko su OpenAI suderinamas sąsajas; atskiros funkcijos ir modeliai gali skirtis. |
| Savasis pokalbis | Išvadų generavimas tame pačiame procese yra alternatyva vietiniam HTTP klientui. |

## Ištekliai

- [Dabartinė SDK nuoroda](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK migravimo vadovas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Su OpenAI suderinamo išvadų generavimo integracija](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Savieji pokalbio užbaigimai](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Tolesni veiksmai

Tęskite [4 dalis. RAG programos kūrimas](part4-rag-fundamentals.md) ir sužinokite, kaip pagrįsti vietinio modelio atsakymus savais dokumentais.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->