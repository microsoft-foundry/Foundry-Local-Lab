![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Časť 3: Používanie SDK Foundry Local s OpenAI

> **Cieľ:** Pripojte sa k lokálnemu modelu a sledujte streamovanú odpoveď.

## Prehľad

V časti 2 ste zistili, ako SDK Foundry Local pripravuje model. V tomto cvičení mu položíte otázku prostredníctvom natívnej relácie alebo klienta kompatibilného s OpenAI.

SDK spravuje **riadiacu rovinu**: vyhľadávanie, sťahovanie a načítanie modelu. Pre **dátovú rovinu**, môže klient OpenAI odoslať požiadavku na chat do voliteľnej lokálnej webovej služby, zatiaľ čo natívna relácia sa spúšťa priamo v procese. Vyberte si Python, JavaScript alebo C#.

![Architektúra SDK](../../../translated_images/sk/part3-sdk-architecture.9925e51f20a277e5.webp)

## Ciele vzdelávania

Na konci tohto cvičenia budete vedieť:

- Pripraviť model pomocou SDK Foundry Local.
- Opísať voliteľnú webovú službu a jej lokálnu URL.
- Odoslať požiadavku na dokončenie chatu pomocou natívnej relácie alebo klienta OpenAI SDK.
- Vysvetliť rozdiel medzi streamovaním a prijatím celej odpovede.
- Porovnať natívny chat spustený priamo v procese s HTTP rozhraním kompatibilným s OpenAI.

---

## Požiadavky

Dokončite [časť 1](part1-getting-started.md) a [časť 2](part2-foundry-local-sdk.md). Nainštalujte Python 3.11–3.14, Node.js 22 alebo novší, prípadne súpravu SDK .NET 10 pre zvolený postup. Rozsah verzií Pythonu zahŕňa aj závislosť Agent Framework uvedenú v požiadavkách workshopu.

Projekt C# využíva .NET 10. Pozrite si [životný cyklus .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Na prvé stiahnutie balíkov a modelov budete potrebovať prístup na internet. Dostupnosť modelov a podpora hardvéru sa líšia; použite `foundry model list` na zobrazenie aliasov dostupných pre vaše zariadenie.

---

## Cvičenia

### Cvičenie 1: Príprava prostredia

Použite manifest závislostí, ktorý patrí k vybranej ukážke. Tak budú nainštalované rozhranie API a ukážka navzájom kompatibilné a nebudete kombinovať rôzne generácie SDK.

<details>
<summary><b>🐍 Python</b></summary>

V koreňovom priečinku úložiska vytvorte a aktivujte virtuálne prostredie:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS alebo Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Aktuálny balík Foundry je `foundry-local-sdk`, ktorý sa importuje ako `foundry_local_sdk`; `openai` poskytuje klienta. Staré `foundry_local` importovanie a `FoundryLocalManager(alias)` bootstrap sú zastarané rozhrania API. Pozrite si [sprievodcu migráciou](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projekt inštaluje `foundry-local-sdk` a `openai`. Jeho `package.json` určuje verziu SDK: pred použitím príkladu z iného vydania ju skontrolujte.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projekt používa balíky Foundry Local a OpenAI NuGet. Pri vytváraní nového projektu použite [aktuálnu konfiguráciu projektu SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) a pokyny na používanie poskytovateľov vykonávania pre konkrétnu platformu. Staršie súbory projektu odkazujúce na balík `0.9.x` WinML sú zastarané; ich nastavenia nekombinujte s aktuálnymi pokynmi pre SDK bez predchádzajúcej migrácie.

</details>

### Cvičenie 2: Spustenie streamovaného dokončenia chatu

Otvorte úplnú ukážku pre svoj postup a pred jej spustením si prejdite tieto kroky:

1. **Inicializujte správcu** a z jeho katalógu získajte model podľa aliasu.
2. **Stiahnite a načítajte model** tak, aby bol pripravený na inferenciu.
3. **Vyberte spôsob odoslania požiadavky:** Python a C# používajú lokálnu webovú službu a klienta OpenAI. JavaScript vytvára natívnu `ChatSession`, preto nespúšťa webovú službu.
4. **Odošlite požiadavku na dokončenie chatu** pomocou načítaného modelu. Vypisujte jednotlivé textové časti hneď, ako dorazia, a potom vykonajte vyčistenie.

<details>
<summary><b>🐍 Python – <code>python/foundry-local.py</code></b></summary>

Prečítajte si [`foundry-local.py`](../../../python/foundry-local.py), potom ju spustite z `python` priečinka:

```bash
python foundry-local.py
```

Hľadajte `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, `model.download()` / `model.load()`a `manager.start_web_service()`. Potom `manager.urls[0]`ukážka zostaví základnú URL OpenAI z

</details>

<details>
<summary><b>. Kľúč API je zástupná hodnota pre tento lokálny koncový bod. <code>📘 JavaScript –/javascript</code></b></summary>

foundry-local.mjs [`foundry-local.mjs`](../../../javascript/foundry-local.mjs)Prečítajte si `javascript` , potom ju spustite z

```bash
node foundry-local.mjs
```

priečinka: `FoundryLocalManager.create()`Správca je návratovou hodnotou volania `manager.catalog`. Ukážka získa a načíta model pomocou `ChatSession` , potom vytvorí `Request`a `for await` . Jej `processStreamingRequest()`cyklus vypisuje textové položky z `finally`.

</details>

<details>
<summary><b>. Relácia, model a správca sa vyčistia v# - <code>💜 C/csharp</code></b></summary>

BasicChat.cs [`BasicChat.cs`](../../../csharp/BasicChat.cs)Prečítajte si `csharp` . Smerovač v úložisku spúšťa túto ukážku z

```bash
dotnet run chat
```

priečinka: `CreateAsync`Postupujte podľa `ChatClient` , vyhľadania v katalógu, stiahnutia a načítania, potom volania OpenAI [. Ďalší aktuálny príklad nájdete v# oficiálnej ukážke webového servera C](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Mali by ste dostať odpoveď na otázku o zlatom reze. Presné znenie sa môže líšiť. Pri prvom spustení môže sťahovanie modelu alebo poskytovateľov vykonávania chvíľu trvať; ak alias nie je dostupný, vyberte z katalógu iný chatovací model.

> **Riešenie problémov:** Ak sa klient OpenAI nedokáže pripojiť, skontrolujte, či sa webová služba spustila pred načítaním jej URL a či klient používa túto URL spolu s `/v1`. Nezadávajte odhadovaný port. Aktuálne nastavenie a registráciu poskytovateľa porovnajte s [oficiálnymi príkladmi integrácie](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

V systéme Windows, ak presmerovaný výstup Pythonu vyvolá chybu `UnicodeEncodeError`, nastavte `$env:PYTHONIOENCODING = "utf-8"` v PowerShelli pred spustením ukážky. Odpovede modelu môžu obsahovať znaky, ktoré nie sú súčasťou predvoleného kódovania terminálu.

### Cvičenie 3: Experimentovanie s výzvami

Keď ukážka funguje, meňte vždy iba jednu vec a porovnávajte výsledky:

1. Zmeňte otázku používateľa. Aké informácie model potrebuje na odpoveď?
2. Pridajte systémovú správu, ktorá opíše rolu asistenta, a potom ponechajte rovnakú otázku používateľa.
3. Vyskúšajte dokončenie bez streamovania: klient vráti celú odpoveď namiesto postupného vypisovania jednotlivých častí. Postupujte podľa [sprievodcu integráciou](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) pre svoj jazyk a nainštalované SDK.
4. Zmeňte alias na iný dostupný chatovací model. Porovnajte čas odozvy a kvalitu, nielen veľkosť sťahovania.

Alias je krátky názov používaný na vyhľadanie v katalógu; `model.id` identifikuje vybraný variant. Klienti HTTP používajú toto ID vo svojich požiadavkách, zatiaľ čo natívna relácia JavaScriptu sa vytvára z objektu modelu.

### Cvičenie 4: Vyskúšanie natívneho chatu

Príklady pre Python a C# vyššie používajú lokálny koncový bod HTTP. Príklad pre JavaScript používa natívny chat, ktorý sa spúšťa priamo v procese a nevyžaduje spustenie tohto koncového bodu. To sa hodí, keď vaša aplikácia nepotrebuje externého klienta HTTP.

Rozhrania API sa líšia podľa generácie SDK. Balík JavaScript 2.5.0 podporuje `ChatSession`; jeho staršie priame `ChatClient` je zastarané. Sprievodca [natívnym chatom](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) ukazuje používanie natívnych relácií. Použite úplný príklad a verzie závislostí zodpovedajúce zvolenému rozhraniu API.

---

## Kľúčové poznatky

| Pojem | Čo ste sa naučili |
|---------|------------------|
| Riadiaca rovina | Foundry Local pripravuje a spravuje model. |
| Dátová rovina | Klient inferencie odošle výzvu a prijme odpoveď. |
| Dynamický koncový bod | Po spustení načítajte URL služby a použite ju spolu s `/v1`. |
| Streamovanie | Odpoveď prichádza po častiach, nie ako jedna úplná správa. |
| Kompatibilita | Foundry Local podporuje rozhrania kompatibilné s OpenAI; jednotlivé funkcie a modely sa môžu líšiť. |
| Natívny chat | Inferencia spustená priamo v procese je alternatívou k lokálnemu klientovi HTTP. |

## Zdroje

- [Aktuálna referencia SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Sprievodca migráciou SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integrácia inferencie kompatibilnej s OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Natívne dokončenia chatu](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Ďalšie kroky

Pokračujte na [Časť 4: Vytvorenie aplikácie RAG](part4-rag-fundamentals.md) a zistite, ako podložiť odpovede lokálneho modelu vlastnými dokumentmi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->