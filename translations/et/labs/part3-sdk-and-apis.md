![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 3&#46; osa&#58; Foundry Locali SDK kasutamine OpenAI&#45;ga

> **Eesmärk:** Loo ühendus kohaliku mudeliga ja jälgi voogvastust&#46;

## Ülevaade

2&#46; osas tutvusid sellega, kuidas Foundry Locali SDK mudeli ette valmistab&#46; Selles laboris esitad sellele küsimuse natiivse seansi või OpenAI&#45;ga ühilduva kliendi kaudu&#46;

SDK haldab **juhtkihti**: &#58; mudeli leidmist, allalaadimist ja laadimist&#46; **Andmekihi**, jaoks saab OpenAI klient saata vestluspäringu valikulisele kohalikule veebiteenusele, samas kui natiivne seanss töötab protsessisiseselt&#46; Vali Python, JavaScript või C#.

![SDK arhitektuur](../../../translated_images/et/part3-sdk-architecture.9925e51f20a277e5.webp)

## Õpieesmärgid

Labori lõpuks oskad&#58;

- mudeli Foundry Locali SDK&#45;ga ette valmistada&#46;
- kirjeldada valikulist veebiteenust ja selle kohalikku URL&#45;i&#46;
- saata vestluse lõpetamise päringu natiivse seansi või OpenAI SDK kliendi abil&#46;
- selgitada, mille poolest voogedastus erineb tervikliku vastuse saamisest&#46;
- võrrelda protsessisisest natiivset vestlust OpenAI&#45;ga ühilduva HTTP&#45;ga&#46;

---

## Eeltingimused

Läbi [1&#46; osa](part1-getting-started.md) ja [2&#46; osa](part2-foundry-local-sdk.md)&#46; Paigalda valitud raja jaoks Python 3&#46;11–3&#46;14, Node&#46;js 22 või uuem või &#46;NET 10 SDK&#46; Pythoni versioonivahemik sobib ka töötoa nõuetes oleva Agent Frameworki sõltuvusega&#46;

C# projekt kasutab &#46;NET 10&#46; Vaata [&#46;NET&#45;i elutsüklit](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Esimeseks pakettide ja mudelite allalaadimiseks on vaja internetiühendust&#46; Mudelite saadavus ja riistvaratugi on erinevad; kasuta `foundry model list` et näha sinu seadmes saadaval olevaid aliaseid&#46;

---

## Laboriülesanded

### Harjutus 1&#58; keskkonna seadistamine

Kasuta valitud näidisega kaasas olevat sõltuvuste manifesti&#46; Nii püsivad paigaldatud API ja näidis omavahel kooskõlas, selle asemel et eri SDK põlvkondi segada&#46;

<details>
<summary><b>🐍 Python</b></summary>

Loo ja aktiveeri hoidla juurkaustas virtuaalkeskkond&#58;

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS&#45;is või Linuxis&#58;

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Praeguse Foundry paketi nimi on `foundry-local-sdk`, see imporditakse nime all `foundry_local_sdk`; `openai` pakett pakub klienti&#46; Vanad `foundry_local` import ja `FoundryLocalManager(alias)` bootstrap on aegunud API&#45;d&#46; Vaata [migratsioonijuhendit](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projekt paigaldab paketid `foundry-local-sdk` ja `openai`&#46; Selle `package.json` määrab SDK versiooni&#58; kontrolli seda enne mõne teise versiooni näite kasutamist&#46;

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projekt kasutab Foundry Locali ja OpenAI NuGeti pakette&#46; Uue projekti puhul kasuta [praegust SDK projekti konfiguratsiooni](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) ja selle platvormipõhiseid käitusaja pakkuja juhiseid&#46; Vanad projektifailid, mis viitavad paketile `0.9.x` WinML, on aegunud; ära kasuta nende seadeid koos praeguste SDK juhistega ilma neid migreerimata&#46;

</details>

### Harjutus 2&#58; voogedastusega vestluse lõpetamise päringu käivitamine

Ava oma raja täielik näidis ja jälgi enne selle käivitamist järgmisi samme&#58;

1. **Lähtesta haldur** ja hangi kataloogist mudel aliase järgi&#46;
2. **Laadi mudel alla ja laadi see sisse** nii et see oleks järelduste tegemiseks valmis&#46;
3. **Vali päringu tee:** Python ja C# kasutavad kohalikku veebiteenust ja OpenAI klienti&#46; JavaScript loob natiivse `ChatSession`seansi, seega ei käivita see veebiteenust&#46;
4. **Saada vestluse lõpetamise päring** laaditud mudeli abil&#46; Prindi iga tekstiplokk selle saabumisel ja seejärel korista ressursid&#46;

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Loe fail läbi [`foundry-local.py`](../../../python/foundry-local.py), seejärel käivita see kataloogist `python` &#58;

```bash
python foundry-local.py
```

Otsi kohti `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, ja `model.download()` / `model.load()`&#46; Pärast `manager.start_web_service()`arvutab näidis OpenAI baasaadressi väärtuse `manager.urls[0]`põhjal&#46; API võti on selle kohaliku lõpp&#45;punkti jaoks kohatäide&#46;

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Loe fail läbi [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), seejärel käivita see kataloogist `javascript` &#58;

```bash
node foundry-local.mjs
```

Haldur on funktsiooni `FoundryLocalManager.create()`tagastusväärtus&#46; Näidis hangib ja laadib mudeli funktsiooni `manager.catalog`kaudu ning loob seejärel `ChatSession` ja `Request`objekti&#46; Selle `for await` tsükkel prindib tekstielemendid funktsioonist `processStreamingRequest()`&#46; Seanss, mudel ja haldur puhastatakse funktsioonis `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Loe fail läbi [`BasicChat.cs`](../../../csharp/BasicChat.cs)&#46; Hoidla marsruuter käivitab selle näidise kataloogist `csharp` &#58;

```bash
dotnet run chat
```

Järgi samme `CreateAsync`, kataloogiotsingu, allalaadimise ja laadimise ning seejärel OpenAI `ChatClient` väljakutse jaoks&#46; Teise praeguse näite leiad [ametlikust C# veebiserveri näidisest](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Peaksid nägema vastust küsimusele kuldlõike kohta&#46; Täpne sõnastus on erinev&#46; Esimesel käivitamisel võib mudeli või käitusaja pakkujate allalaadimine aega võtta; kui alias pole saadaval, vali kataloogist mõni teine vestlusmudel&#46;

> **Tõrkeotsing:** Kui OpenAI klient ei saa ühendust luua, kontrolli, kas veebiteenus käivitati enne URL&#45;i lugemist ja kas klient kasutab seda URL&#45;i koos `/v1`&#45;ga&#46; Ära asenda seda oletusliku pordinumbriga&#46; Praeguste seadistus&#45; ja pakkuja registreerimise juhiste saamiseks võrdle neid [ametlike integratsiooninäidetega](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Windowsis, kui Pythoni ümbersuunatud väljundi korral tekib viga `UnicodeEncodeError`, määra enne näidise käivitamist PowerShellis `$env:PYTHONIOENCODING = "utf-8"` &#46; Mudeli vastused võivad sisaldada märke, mida terminali vaikekodeering ei toeta&#46;

### Harjutus 3&#58; katseta viipadega

Kui näidis töötab, muuda korraga üht asja ja võrdle tulemusi&#58;

1. Muuda kasutaja küsimust&#46; Millist teavet mudel sellele vastamiseks vajab?
2. Lisa süsteemiteade, mis kirjeldab assistendi rolli, ja jäta kasutaja küsimus samaks&#46;
3. Proovi voogedastuseta lõpetamist&#58; klient tagastab tervikliku vastuse, selle asemel et printida saabuvaid tekstiplokke&#46; Järgi keele ja paigaldatud SDK [integratsioonijuhendit](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) &#46;
4. Muuda alias mõneks teiseks saadaolevaks vestlusmudeliks&#46; Võrdle vastamise kiirust ja kvaliteeti, mitte ainult allalaadimise mahtu&#46;

Alias on kataloogiotsinguks kasutatav lühinimi; `model.id` tähistab valitud varianti&#46; HTTP&#45;kliendid kasutavad seda ID&#45;d oma päringutes, samas kui JavaScripti natiivne seanss luuakse mudeliobjekti põhjal&#46;

### Harjutus 4&#58; proovi natiivset vestlust

Ülaltoodud Pythoni ja C# näited kasutavad kohalikku HTTP&#45;lõpp&#45;punkti&#46; JavaScripti näide kasutab natiivset vestlust, mis töötab protsessisiseselt ega nõua selle lõpp&#45;punkti käivitamist&#46; See on kasulik siis, kui rakendus ei vaja välist HTTP&#45;klienti&#46;

API&#45;d erinevad SDK põlvkonniti&#46; JavaScripti pakett 2&#46;5&#46;0 toetab `ChatSession`; selle vanem otsene `ChatClient` on aegunud&#46; Juhend [natiivse vestluse kohta](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) näitab natiivseid seansse&#46; Kasuta valitud API&#45;le vastavat täielikku näidet ja sõltuvuste versioone&#46;

---

## Peamised õppetunnid

| Mõiste | Mida õppisid |
|---------|------------------|
| Juhtkiht | Foundry Local valmistab mudeli ette ja haldab seda&#46; |
| Andmekiht | Järelduste klient saadab viiba ja saab vastuse&#46; |
| Dünaamiline lõpp&#45;punkt | Loe teenuse URL pärast käivitamist ja kasuta seda koos `/v1`. |
| Voogedastus | Vastus saabub ühe tervikliku sõnumi asemel osadena&#46; |
| Ühilduvus | Foundry Local toetab OpenAI&#45;ga ühilduvaid liideseid; üksikud funktsioonid ja mudelid võivad erineda&#46; |
| Natiivne vestlus | Protsessisisene järelduste tegemine on kohaliku HTTP&#45;kliendi alternatiiv&#46; |

## Ressursid

- [Praegune SDK viitematerjal](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [SDK migratsioonijuhend](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [OpenAI&#45;ga ühilduva järelduste tegemise integratsioon](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natiivsed vestluse lõpetamised](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Järgmised sammud

Jätka [4&#46; osa&#58; RAG&#45;rakenduse loomine](part4-rag-fundamentals.md) et õppida, kuidas siduda kohaliku mudeli vastused oma dokumentidega&#46;

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->