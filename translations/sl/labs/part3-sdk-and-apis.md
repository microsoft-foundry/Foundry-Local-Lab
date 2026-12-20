![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 3. del: Uporaba SDK-ja Foundry Local z OpenAI

> **Cilj:** Povežite se z lokalnim modelom in opazujte pretočni odgovor.

## Pregled

V 2. delu ste spoznali, kako SDK Foundry Local pripravi model. V tej vaji mu boste zastavili vprašanje prek izvorne seje ali odjemalca, združljivega z OpenAI.

SDK upravlja **nadzorno ravnino**: : iskanje, prenos in nalaganje modela. Za **podatkovno ravnino**, lahko odjemalec OpenAI pošlje zahtevo za klepet izbirni lokalni spletni storitvi, izvorna seja pa se izvaja v procesu. Izberite Python, JavaScript ali C#.

![Arhitektura SDK-ja](../../../translated_images/sl/part3-sdk-architecture.9925e51f20a277e5.webp)

## Cilji učenja

Po koncu te vaje boste znali:

- Pripraviti model s SDK-jem Foundry Local.
- Opisati izbirno spletno storitev in njen lokalni URL.
- Poslati zahtevo za dokončanje klepeta z izvorno sejo ali odjemalcem SDK-ja OpenAI.
- Pojasniti, kako se pretočni odgovor razlikuje od prejemanja celotnega odgovora.
- Primerjati izvorni klepet v procesu s klepetom HTTP, združljivim z OpenAI.

---

## Predpogoji

Dokončajte [1. del](part1-getting-started.md) in [2. del](part2-foundry-local-sdk.md). Namestite Python 3.11–3.14, Node.js 22 ali novejši oziroma SDK .NET 10 za izbrano pot. Obseg različic Pythona vključuje tudi odvisnost Agent Framework v zahtevah delavnice.

Projekt C# cilja na .NET 10. Glejte [življenjski cikel .NET](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Za prvi prenos paketov in modelov potrebujete internetno povezavo. Razpoložljivost modelov in podpora strojne opreme se razlikujeta; uporabite `foundry model list` za ogled vzdevkov, ki so na voljo v vaši napravi.

---

## Vaje

### Vaja 1: Nastavitev okolja

Uporabite manifest odvisnosti, ki je priložen izbranemu vzorcu. Tako bodo nameščeni API in vzorec usklajeni, namesto da bi mešali različne generacije SDK-ja.

<details>
<summary><b>🐍 Python</b></summary>

V korenu repozitorija ustvarite in aktivirajte navidezno okolje:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V macOS ali Linuxu:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Trenutni paket Foundry je `foundry-local-sdk`uvožen kot `foundry_local_sdk`; `openai` zagotavlja odjemalca. Stari `foundry_local` uvoz in `FoundryLocalManager(alias)` bootstrap sta zastarela API-ja. Glejte [vodnik za selitev](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projekt namesti `foundry-local-sdk` in `openai`. Njegov `package.json` določa različico SDK-ja: preverite jo, preden uporabite primer iz druge izdaje.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projekt uporablja paketa Foundry Local in OpenAI NuGet. Za nov projekt uporabite [trenutno konfiguracijo projekta SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) in navodila za izvajalnike, specifična za platformo. Starejše projektne datoteke, ki se sklicujejo na paket `0.9.x` WinML, so zastarele; njihovih nastavitev ne združujte z navodili za trenutni SDK, ne da bi jih prej preselili.

</details>

### Vaja 2: Zagon pretočnega dokončanja klepeta

Odprite celoten primer za izbrano pot in pred zagonom sledite tem korakom:

1. **Inicializirajte upravitelja** in iz njegovega kataloga pridobite model po vzdevku.
2. **Prenesite in naložite model** tako, da bo pripravljen za izvajanje sklepanja.
3. **Izberite način pošiljanja zahteve:** Python in C# uporabljata lokalno spletno storitev in odjemalca OpenAI. JavaScript ustvari izvorno `ChatSession`, zato ne zažene spletne storitve.
4. **Pošljite zahtevo za dokončanje klepeta** z naloženim modelom. Izpišite vsak besedilni del, ko prispe, nato pa počistite vire.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Preberite [`foundry-local.py`](../../../python/foundry-local.py), nato pa ga zaženite iz `python` imenika:

```bash
python foundry-local.py
```

Poiščite `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, in `model.download()` / `model.load()`. Po `manager.start_web_service()`vzorec sestavi osnovni URL OpenAI iz `manager.urls[0]`. Ključ API-ja je nadomestna vrednost za to lokalno končno točko.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Preberite [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), nato pa ga zaženite iz `javascript` imenika:

```bash
node foundry-local.mjs
```

Upravitelj je vrnjena vrednost funkcije `FoundryLocalManager.create()`. Vzorec pridobi in naloži model prek `manager.catalog`, nato pa ustvari `ChatSession` in `Request`. Njegova `for await` zanka izpisuje besedilne elemente iz `processStreamingRequest()`. Seja, model in upravitelj se počistijo v `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Preberite [`BasicChat.cs`](../../../csharp/BasicChat.cs). Usmerjevalnik v repozitoriju zažene ta vzorec iz `csharp` imenika:

```bash
dotnet run chat
```

Sledite `CreateAsync`, iskanju v katalogu, prenosu in nalaganju, nato pa še klicu OpenAI `ChatClient` . Za drug aktualen primer glejte [uradni primer spletnega strežnika za C# #](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Prikazati bi se moral odgovor na vprašanje o zlatem rezu. Natančno besedilo se lahko razlikuje. Pri prvem zagonu lahko prenos modela ali izvajalnikov traja nekaj časa; če vzdevek ni na voljo, iz kataloga izberite drug klepetalni model.

> **Odpravljanje težav:** Če se odjemalec OpenAI ne more povezati, preverite, ali se je spletna storitev zagnala, preden ste prebrali njen URL, in ali odjemalec uporablja ta URL z `/v1`. Ne uporabite ugibane številke vrat. Za aktualne nastavitve in registracijo izvajalnikov primerjajte [uradne primere integracije](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

Če v sistemu Windows preusmerjeni izhod Pythona sproži `UnicodeEncodeError`, nastavite `$env:PYTHONIOENCODING = "utf-8"` v PowerShellu, preden zaženete vzorec. Odgovori modela lahko vsebujejo znake, ki niso del privzetega kodiranja terminala.

### Vaja 3: Eksperimentiranje s pozivi

Ko se vzorec zažene, spreminjajte po eno stvar naenkrat in primerjajte rezultate:

1. Spremenite uporabniško vprašanje. Katere informacije model potrebuje za odgovor?
2. Dodajte sistemsko sporočilo, ki opiše vlogo pomočnika, nato pa ohranite isto uporabniško vprašanje.
3. Preizkusite dokončanje brez pretakanja: odjemalec vrne celoten odgovor, namesto da bi sproti izpisoval posamezne dele. Upoštevajte [vodnik za integracijo](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) za svoj jezik in nameščeni SDK.
4. Spremenite vzdevek v drugega razpoložljivega klepetalnega modela. Primerjajte čas odziva in kakovost, ne le velikosti prenosa.

Vzdevek je kratko ime, ki se uporablja za iskanje v katalogu; `model.id` označuje izbrano različico. Odjemalci HTTP ta ID uporabijo v svojih zahtevah, izvorna seja JavaScript pa se ustvari iz objekta modela.

### Vaja 4: Preizkusite izvorni klepet

Zgornji primera za Python in C# uporabljata lokalno končno točko HTTP. Primer za JavaScript uporablja izvorni klepet, ki se izvaja v procesu in ne zahteva zagona te končne točke. To je uporabno, kadar vaša aplikacija ne potrebuje zunanjega odjemalca HTTP.

API-ji se razlikujejo glede na generacijo SDK-ja. Paket JavaScript 2.5.0 podpira `ChatSession`; njegov starejši neposredni `ChatClient` je opuščen. V [vodniku za izvorni klepet](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) so prikazane izvorne seje. Uporabite celoten primer in različice odvisnosti, ki ustrezajo izbranemu API-ju.

---

## Ključne ugotovitve

| Pojem | Kaj ste se naučili |
|---------|------------------|
| Nadzorna ravnina | Foundry Local pripravi in upravlja model. |
| Podatkovna ravnina | Odjemalec za sklepanje pošlje poziv in prejme odgovor. |
| Dinamična končna točka | Preberite URL storitve po zagonu in ga uporabite z `/v1`. |
| Pretakanje | Odgovor prispe v delih namesto kot eno samo celotno sporočilo. |
| Združljivost | Foundry Local podpira vmesnike, združljive z OpenAI; posamezne funkcije in modeli se lahko razlikujejo. |
| Izvorni klepet | Sklepanje v procesu je alternativa lokalnemu odjemalcu HTTP. |

## Viri

- [Referenca za aktualni SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Vodnik za selitev SDK-ja](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integracija sklepanja, združljiva z OpenAI](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Izvorna dokončanja klepeta](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Naslednji koraki

Nadaljujte na [4. del: Izdelava aplikacije RAG](part4-rag-fundamentals.md) in se naučite, kako odgovore lokalnega modela utemeljiti z lastnimi dokumenti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->