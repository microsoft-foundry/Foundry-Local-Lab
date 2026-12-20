# Poznati problemi — Foundry Local Workshop

Problemi na koje smo naišli prilikom izrade i testiranja ove radionice na uređaju **Snapdragon X Elite (ARM64)** sa sustavom Windows, uz Foundry Local SDK v0.9.0, CLI v0.8.117 i .NET SDK 10.0.

> **Posljednja provjera na stvarnom hardveru:** 2026-03-11. Ovi izvještaji opisuju dolje navedene verzije, koje ne moraju odgovarati trenutačnom SDK-u. Nakon migracije SDK-a još nisu ponovno provjereni na hardveru Snapdragon. Trenutačni primjeri za JavaScript koriste SDK 2.5.0.

U sustavu Windows pokrenite `.\validate-npu-workaround.ps1` iz korijena repozitorija da biste izgradili i isprobali C# primjere. Primjeri mogu preuzeti modele. Skripta bilježi sve indikatore u zapisnicima povezane s NPU-om, no sami po sebi ti indikatori ne dokazuju na kojem se hardveru izvodilo zaključivanje.

---

## 1. ONNX Runtime ne prepoznaje procesor Snapdragon X Elite

**Status:** Povijesna prijava uzvodnom projektu [microsoft/Foundry-Local#492](https://github.com/microsoft/Foundry-Local/issues/492) je zatvorena; trenutačno ponašanje nije ponovno provjereno
**Ozbiljnost:** Upozorenje (ne blokira rad)
**Komponenta:** ONNX Runtime / cpuinfo
**Povijesni koraci za reprodukciju:** Svako pokretanje usluge Foundry Local na testiranom uređaju Snapdragon X Elite

Sa starijim SDK-om pri svakom pokretanju usluge Foundry Local pojavila su se dva upozorenja:

```
Error in cpuinfo: Unknown chip model name 'Snapdragon(R) X Elite - X1E78100 - Qualcomm(R) Oryon(TM) CPU'.
Please add new Windows on Arm SoC/chip support to arm/windows/init.c!
onnxruntime cpuid_info warning: Unknown CPU vendor. cpuinfo_vendor value: 0
```

**Povijesni utjecaj:** Zaključivanje je radilo unatoč upozorenjima. Trenutačna kombinacija SDK-a i uređaja nije provjerena.

**Očekivano ponašanje:** Snapdragon X Elite trebao bi biti prepoznat kao podržani procesor ARM64, bez poruka na razini pogreške.

---

## 2. Iznimka NullReferenceException u SingleAgentu pri prvom pokretanju

**Status:** Povijesna prijava uzvodnom projektu [microsoft/Foundry-Local#496](https://github.com/microsoft/Foundry-Local/issues/496) je zatvorena; trenutačno ponašanje nije ponovno provjereno
**Ozbiljnost:** Kritično (rušenje)
**Komponenta:** Foundry Local C# SDK + Microsoft Agent Framework
**Povijesni koraci za reprodukciju:** Uz dolje navedene verzije, `dotnet run agent` srušio se odmah nakon učitavanja modela.

```
System.NullReferenceException: Object reference not set to an instance of an object.
   at Examples.SingleAgent.RunAsync() in SingleAgent.cs:line 37
```

**Kontekst:** U povijesnoj verziji redak 37 pozivao je `model.IsCachedAsync(default)`. Do rušenja je došlo pri prvom pokretanju nakon zaustavljanja usluge. Sljedeća pokretanja s istim kodom uspjela su. Primjer i naredbe CLI-ja u međuvremenu su se promijenili; trenutačnu verziju još treba provjeriti na stvarnom hardveru.

**Utjecaj:** Povremeno — upućuje na utrku u inicijalizaciji usluge SDK-a ili upitu kataloga. Poziv `GetModelAsync()` može se vratiti prije nego što usluga bude potpuno spremna.

**Očekivano ponašanje:** `GetModelAsync()` trebao bi pričekati dok usluga ne bude spremna ili vratiti jasnu poruku o pogrešci ako inicijalizacija usluge još nije dovršena.

---

## 3. C# SDK zahtijeva izričito zadani RuntimeIdentifier

**Status:** Povijesna prijava uzvodnom projektu [microsoft/Foundry-Local#497](https://github.com/microsoft/Foundry-Local/issues/497) je zatvorena. U sustavu Windows x64 ogledni primjerak koji koristi SDK 2.5.0 izgradio se i pokrenuo razgovor s predmemoriranim modelom bez izričitog RID-a. ARM64 i macOS još nisu provjereni.
**Ozbiljnost:** Nedostatak u dokumentaciji
**Komponenta:** `Microsoft.AI.Foundry.Local` Paket NuGet
**Povijesni koraci za reprodukciju:** Izradite projekt .NET 8+ bez `<RuntimeIdentifier>` Izgradnja ne uspijeva uz poruku: `.csproj`

Povijesni kontekst

```
NETSDK1047: Assets file doesn't have a target for 'net8.0/win-arm64'.
```

**Stariji SDK isporučivao je izvorne binarne datoteke i zahtijevao razrješavanje sredstava specifičnih za platformu. Gornja provjera u sustavu Windows x64 ne dokazuje je li isto zaobilazno rješenje potrebno na drugim platformama ili s drugim verzijama SDK-a.:** To je dokumentirano na stranici MS Learn

Kako koristiti izvorne dovršetke razgovora ([, gdje su upute za pokretanje sljedeće:](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-use-native-chat-completions?tabs=windows&pivots=programming-language-csharp))Međutim, korisnici moraju svaki put zapamtiti

```bash
dotnet run -r:win-x64
dotnet run -r:win-arm64
```

zastavicu, koju je lako zaboraviti. `-r` Zaobilazno rješenje

**Dodajte automatsko otkrivanje kao pričuvnu mogućnost u svoj:** kako bi `.csproj` radio bez ikakvih zastavica: `dotnet run` ugrađeno je svojstvo MSBuilda koje se automatski razrješava na RID računala domaćina. Vlastiti testni projekti SDK-a već koriste ovaj pristup. Izričite

```xml
<PropertyGroup Condition="'$(RuntimeIdentifier)'==''">
  <RuntimeIdentifier>$(NETCoreSdkRuntimeIdentifier)</RuntimeIdentifier>
</PropertyGroup>
```

`$(NETCoreSdkRuntimeIdentifier)` zastavice i dalje se poštuju ako su navedene. `-r` Napomena

> **Radionica:** uključuje ovu pričuvnu mogućnost pa `.csproj` radi odmah, na svakoj platformi. `dotnet run` Očekivano ponašanje

**Predložak:** u dokumentaciji MS Learn trebao bi sadržavati ovaj obrazac automatskog otkrivanja kako korisnici ne bi morali pamtiti `.csproj` zastavicu. `-r` 4. JavaScript Whisper — transkripcija zvuka vraća prazan

---

## binarni izlaz/Status

**Povijesni prazan:** binarni izlaz nije se ponovio u sustavu Windows x64 uz JavaScript SDK 1.2.4 i predmemorirani/; druga kratka datoteka WAV dala je tekst s nekoliko pogrešaka prepoznavanja, a za snimku od 23,4 sekunde prijavljeno je trajanje nula. Provjera kratke datoteke sa SDK-om 2.5.0 `whisper-tiny`također je vratila tekst, ali pogrešno prepoznala nazive proizvoda i nije vratila trajanje. Izvorna povijesna datoteka još nije provjerena. `AudioSession` Ozbiljnost
**Velika:** Komponenta
**Implementacija JavaScript Whispera:** Povijesni koraci za reprodukciju (`foundry-local-whisper.mjs`) / `AudioSession`
**Uz JavaScript SDK v0.9.x,:** vratio je prazan ili binarni izlaz umjesto tekstualne transkripcije. `node foundry-local-whisper.mjs` U početku je samo peta audiodatoteka vraćala prazan rezultat; od verzije v0.9.x svih pet datoteka vraćalo je jedan bajt

```
============================================================
File: zava-product-description.wav
============================================================
�
(1.2s)
```

umjesto transkribiranog teksta. U kasnijoj provjeri na x64 sustavu, (`\ufffd`) dao je neprazan transkript bez zamjenskih znakova, no nazivi proizvoda bili su pogrešno prepoznati. Povijesni `zava-customer-inquiry.wav` nije prisutan u trenutačnim testnim datotekama. `zava-product-description.wav` Očekivano ponašanje

**trebao bi vratiti upotrebljivu tekstualnu transkripciju. Usporedite nazive i druge pojedinosti sa snimkom; točnost može varirati ovisno o modelima i zvučnim zapisima.:** `AudioSession` 5. Ciljni okvir .NET-a za povijesni C

---

## SDK 0.9.0# Status

**Povijesno opažanje za SDK 0.9.0; povezana prijava uzvodnom projektu:** microsoft [Foundry-Local/je zatvorena#499](https://github.com/microsoft/Foundry-Local/issues/499) Ozbiljnost
**Nedostatak u dokumentaciji:** Komponenta
**Paket NuGet v0.9.0:** `Microsoft.AI.Foundry.Local` Naredba za instalaciju
**Paket NuGet isporučuje se samo s jednim ciljnim okvirom::** `dotnet add package Microsoft.AI.Foundry.Local`

Nije uključen ni

```
lib/
  net8.0/
    Microsoft.AI.Foundry.Local.dll
```

ni `net9.0` ciljni okvir TFM. Nasuprot tome, popratni paket `net10.0` v1.0.0-rc3 `Microsoft.Agents.AI.OpenAI` (isporučuje) , a `net8.0`, `net9.0`, `net10.0`, `net472`Testiranje kompatibilnosti `netstandard2.0`.

### Ciljni okvir

| Izrada | Pokretanje | Napomene | net8.0 |
|-----------------|-------|-----|-------|
| ✅ | ✅ | ✅ | ✅ |
| Službeno podržan | ✅ | ✅ | net9.0 |
| ✅ | ✅ | ✅ | ✅ |

Izrađuje se uzlaznom kompatibilnošću — koristi se u primjerima radionice

net10.0 `net8.0`, `net9.0` ✅ `netstandard2.0` ✅

---

## Izrađuje se i pokreće uzlaznom kompatibilnošću s okruženjem .NET 10.0.3

| Sklop net8.0 učitava se u novijim okruženjima za izvođenje zahvaljujući mehanizmu uzlazne kompatibilnosti .NET-a, pa izgradnja uspijeva. Međutim, to nije dokumentirao ni testirao tim SDK-a. | Instalirani paket SDK-a 2.5.0 sadrži |
|-----------|---------|
| i | sklopove. Radionica cilja .NET 10; sva tri projekta uspješno su se izgradila u sustavu Windows x64, ali trenutačno ponašanje tijekom izvođenja na povijesnom uređaju ARM64 nije ponovno provjereno. Tablica bilježi samo ranija testiranja. |
| Pojedinosti o okruženju | Komponenta (Verzija) |
| OS | 0.8.117 |
| Windows 11 ARM64 (Hardver#) | 0.9.0 |
| Snapdragon X Elite | X1E78100 |
| Foundry Local CLI# Foundry Local SDK | 2.9.0 |
| C | 9.0.312, 10.0.104 |
| Microsoft.Agents.AI.OpenAI (1.0.0-rc3) | OpenAI C |
| SDK (.NET SDK) | foundry-local-sdk |
| Python | 18+ |
| 0.5.x | 1.18+ |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->