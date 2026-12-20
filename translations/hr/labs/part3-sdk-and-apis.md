![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# 3. dio: Korištenje SDK-a Foundry Local s OpenAI-jem

> **Cilj:** Povezati se s lokalnim modelom i promatrati odgovor koji se prenosi u obliku toka.

## Pregled

U 2. dijelu saznali ste kako SDK Foundry Local priprema model. U ovoj ćete vježbi postaviti modelu pitanje putem izvorne sesije ili klijenta kompatibilnog s OpenAI-jem.

SDK upravlja **ravninom upravljanja**: pronalaženjem, preuzimanjem i učitavanjem modela. Za **podatkovnu ravninu**, klijent OpenAI može poslati zahtjev za razgovor neobaveznoj lokalnoj web-usluzi, dok se izvorna sesija izvršava unutar procesa. Odaberite Python, JavaScript ili C#.

![Arhitektura SDK-a](../../../translated_images/hr/part3-sdk-architecture.9925e51f20a277e5.webp)

## Ciljevi učenja

Na kraju ove vježbe moći ćete:

- Pripremiti model pomoću SDK-a Foundry Local.
- Opisati neobaveznu web-uslugu i njezin lokalni URL.
- Poslati zahtjev za dovršetak razgovora pomoću izvorne sesije ili klijentskog SDK-a OpenAI.
- Objasniti razliku između prijenosa odgovora u obliku toka i primanja potpunog odgovora.
- Usporediti izvorni razgovor unutar procesa s HTTP-om kompatibilnim s OpenAI-jem.

---

## Preduvjeti

Dovršite [1. dio](part1-getting-started.md) i [2. dio](part2-foundry-local-sdk.md). Instalirajte Python 3.11–3.14, Node.js 22 ili noviji odnosno .NET 10 SDK za odabrani put. Raspon verzija Pythona obuhvaća i ovisnost Agent Framework u zahtjevima za radionicu.

Projekt na jeziku C# cilja .NET 10. Pogledajte [životni ciklus .NET-a](https://learn.microsoft.com/en-us/lifecycle/products/microsoft-net-and-net-core).

Za prvo preuzimanje paketa i modela potreban vam je pristup internetu. Dostupnost modela i podrška za hardver razlikuju se; upotrijebite `foundry model list` da biste vidjeli pseudonime dostupne na svojem uređaju.

---

## Vježbe u laboratoriju

### Vježba 1: Postavljanje okruženja

Upotrijebite datoteku manifesta ovisnosti koja dolazi uz odabrani primjer. Tako ćete instalirati API koji odgovara primjeru, umjesto da miješate generacije SDK-a.

<details>
<summary><b>🐍 Python</b></summary>

U korijenu repozitorija izradite i aktivirajte virtualno okruženje:

```powershell
cd python
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

U sustavima macOS ili Linux:

```bash
cd python
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Trenutačni paket Foundry je `foundry-local-sdk`, a uvozi se kao `foundry_local_sdk`; `openai` omogućuje klijenta. Stari `foundry_local` uvoz i `FoundryLocalManager(alias)` pokretanje pripadaju zastarjelim API-jima. Pogledajte [vodič za migraciju](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration).

</details>

<details>
<summary><b>📘 JavaScript</b></summary>

```bash
cd javascript
npm install
```

Projekt instalira `foundry-local-sdk` i `openai`. Njegova `package.json` verzija određuje verziju SDK-a: provjerite je prije korištenja primjera iz drugog izdanja.

</details>

<details>
<summary><b>💜 C#</b></summary>

```bash
cd csharp
dotnet restore
dotnet build
```

Projekt koristi pakete NuGet Foundry Local i OpenAI. Za novi projekt upotrijebite [trenutačnu konfiguraciju projekta SDK-a](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current) i smjernice za izvršne pružatelje specifične za platformu. Starije projektne datoteke koje upućuju na paket `0.9.x` WinML zastarjele su; nemojte kombinirati njihove postavke s trenutačnim uputama za SDK bez prethodne migracije.

</details>

### Vježba 2: Pokretanje dovršetka razgovora u obliku toka

Otvorite potpuni primjer za svoj put i prije pokretanja prođite kroz ove korake:

1. **Inicijalizirajte upravitelj** i dohvatite model prema pseudonimu iz njegova kataloga.
2. **Preuzmite i učitajte model** kako bi bio spreman za zaključivanje.
3. **Odaberite način slanja zahtjeva:** Python i C# koriste lokalnu web-uslugu i klijenta OpenAI. JavaScript stvara izvornu `ChatSession`, pa se web-usluga ne pokreće.
4. **Pošaljite zahtjev za dovršetak razgovora** pomoću učitanog modela. Ispišite svaki tekstni odsječak čim stigne, a zatim očistite resurse.

<details>
<summary><b>🐍 Python - <code>python/foundry-local.py</code></b></summary>

Pročitajte [`foundry-local.py`](../../../python/foundry-local.py), a zatim ga pokrenite iz direktorija `python` :

```bash
python foundry-local.py
```

Potražite `Configuration`, `FoundryLocalManager.initialize`, `manager.catalog.get_model`, i `model.download()` / `model.load()`. Nakon `manager.start_web_service()`, primjer izrađuje osnovni URL za OpenAI iz `manager.urls[0]`. API ključ samo je rezervirano mjesto za ovu lokalnu krajnju točku.

</details>

<details>
<summary><b>📘 JavaScript - <code>javascript/foundry-local.mjs</code></b></summary>

Pročitajte [`foundry-local.mjs`](../../../javascript/foundry-local.mjs), a zatim ga pokrenite iz direktorija `javascript` :

```bash
node foundry-local.mjs
```

Upravitelj je povratna vrijednost poziva `FoundryLocalManager.create()`. Primjer dohvaća i učitava model putem `manager.catalog`, a zatim stvara `ChatSession` i `Request`. Njegova `for await` petlja ispisuje tekstne stavke iz `processStreamingRequest()`. Sesija, model i upravitelj čiste se u `finally`.

</details>

<details>
<summary><b>💜 C# - <code>csharp/BasicChat.cs</code></b></summary>

Pročitajte [`BasicChat.cs`](../../../csharp/BasicChat.cs). Usmjerivač repozitorija pokreće ovaj primjer iz direktorija `csharp` :

```bash
dotnet run chat
```

Pratite `CreateAsync`, traženje u katalogu, preuzimanje i učitavanje, a zatim poziv OpenAI `ChatClient` . Za još jedan aktualni primjer pogledajte [službeni C# uzorak web-poslužitelja](https://github.com/microsoft-foundry/foundry-samples/tree/main/samples/csharp/foundry-local/foundry-local-web-server).

</details>

Trebali biste vidjeti odgovor na pitanje o zlatnom rezu. Točna formulacija može se razlikovati. Pri prvom pokretanju preuzimanje modela ili izvršnih pružatelja može potrajati; ako pseudonim nije dostupan, odaberite drugi model za razgovor iz kataloga.

> **Otklanjanje poteškoća:** Ako se klijent OpenAI ne može povezati, provjerite je li web-usluga pokrenuta prije očitavanja njezina URL-a te koristi li klijent taj URL s `/v1`. Nemojte pogađati broj priključka. Za trenutačne upute za postavljanje i registraciju pružatelja usporedite [službene primjere integracije](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks).

U sustavu Windows, ako preusmjereni izlaz Pythona uzrokuje pogrešku `UnicodeEncodeError`, postavite `$env:PYTHONIOENCODING = "utf-8"` u PowerShellu prije pokretanja primjera. Odgovori modela mogu sadržavati znakove izvan zadane kodne stranice terminala.

### Vježba 3: Eksperimentiranje s upitima

Kad se primjer pokrene, mijenjajte jednu stvar i usporedite rezultate:

1. Promijenite korisničko pitanje. Koje su informacije modelu potrebne da bi odgovorio?
2. Dodajte sistemsku poruku koja opisuje ulogu asistenta, a zatim zadržite isto korisničko pitanje.
3. Isprobajte dovršetak bez prijenosa u obliku toka: klijent vraća cijeli odgovor umjesto da ispisuje odsječke čim stignu. Slijedite [vodič za integraciju](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks) za svoj jezik i instalirani SDK.
4. Promijenite pseudonim i odaberite drugi dostupan model za razgovor. Usporedite vrijeme odziva i kvalitetu, a ne samo veličinu preuzimanja.

Pseudonim je kratki naziv koji se koristi za traženje u katalogu; `model.id` identificira odabranu varijantu. HTTP klijenti koriste taj ID u zahtjevima, dok se izvorna sesija JavaScripta stvara iz objekta modela.

### Vježba 4: Isprobavanje izvornog razgovora

Gornji primjeri za Python i C# koriste lokalnu HTTP krajnju točku. Primjer za JavaScript koristi izvorni razgovor koji se izvršava unutar procesa i ne zahtijeva pokretanje te krajnje točke. To je korisno kada vašoj aplikaciji nije potreban vanjski HTTP klijent.

API-ji se razlikuju ovisno o generaciji SDK-a. Paket JavaScript 2.5.0 podržava `ChatSession`; njegov stariji izravni `ChatClient` je zastario. U [vodiču za izvorni razgovor](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions) prikazane su izvorne sesije. Upotrijebite potpuni primjer i verzije ovisnosti koje odgovaraju API-ju koji odaberete.

---

## Ključne napomene

| Pojam | Što ste naučili |
|---------|------------------|
| Ravnina upravljanja | Foundry Local priprema model i upravlja njime. |
| Podatkovna ravnina | Klijent za zaključivanje šalje upit i prima odgovor. |
| Dinamička krajnja točka | Nakon pokretanja očitajte URL usluge i upotrijebite ga s `/v1`. |
| Prijenos u obliku toka | Odgovor stiže u odsječcima umjesto kao jedna potpuna poruka. |
| Kompatibilnost | Foundry Local podržava sučelja kompatibilna s OpenAI-jem; pojedine se značajke i modeli mogu razlikovati. |
| Izvorni razgovor | Zaključivanje unutar procesa alternativa je lokalnom HTTP klijentu. |

## Resursi

- [Trenutačna referenca za SDK](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-current)
- [Vodič za migraciju SDK-a](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-sdk-migration)
- [Integracija zaključivanja kompatibilna s OpenAI-jem](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Izvorni dovršeci razgovora](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions)

## Sljedeći koraci

Nastavite na [4. dio: Izrada aplikacije RAG](part4-rag-fundamentals.md) da biste naučili kako utemeljiti odgovore lokalnog modela na vlastitim dokumentima.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->