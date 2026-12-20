# 1. dio: Početak rada s Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Što je Foundry Local?

[Foundry Local](https://foundrylocal.ai) omogućuje vam pokretanje AI modela **izravno na računalu**, bez pretplate na Azure. Za početno preuzimanje modela i davatelja izvršavanja potrebna je internetska veza; nakon postavljanja inferencija se izvodi lokalno. Omogućuje:

- **Preuzima i pokreće modele lokalno** uz automatsku optimizaciju hardvera (GPU, CPU ili NPU)
- **Pruža API kompatibilan s OpenAI-jem** pa možete koristiti poznate SDK-ove i alate
- **Ne zahtijeva pretplatu na Azure** niti registraciju — samo instalirajte i počnite razvijati

Zamislite ga kao vlastitu privatnu umjetnu inteligenciju koja se u cijelosti izvodi na vašem računalu.

## Ciljevi učenja

Na kraju ove vježbe moći ćete:

- Instalirati CLI za Foundry Local na svom operacijskom sustavu
- Razumjeti što su aliasi modela i kako funkcioniraju
- Preuzeti i pokrenuti svoj prvi lokalni AI model
- Poslati poruku za razgovor lokalnom modelu iz naredbenog retka
- Razumjeti razliku između lokalnih AI modela i modela u oblaku

---

## Preduvjeti

### Zahtjevi sustava

| Zahtjev | Minimum | Preporučeno |
|-------------|---------|-------------|
| **RAM** | Ovisi o modelu | 8 GB ili više za primjere u radionici |
| **Prostor na disku** | Ovisi o modelu i davatelju izvršavanja | 10 GB slobodnog prostora za preuzimanja u radionici |
| **CPU / GPU / NPU** | Podržani uređaj i davatelj izvršavanja | Pogledajte [preporuke za hardver](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) za svoj uređaj |
| **OS** | Windows, macOS na Apple siliconu ili podržani Linux | Pogledajte [informacije o platformama](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Napomena:** Alias odabire dostupnu varijantu za vaš hardver. Dostupni CPU, GPU i NPU davatelji ovise o vašem uređaju, upravljačkim programima i modelu.

### Instalacija CLI-ja za Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Pogledajte [izdanja Foundry Local](https://github.com/microsoft/Foundry-Local/releases) za dostupne Linux pakete i zahtjeve platforme.

Provjerite instalaciju:
```bash
foundry --version
```

---

## Vježbe

### Vježba 1: Istražite dostupne modele

Foundry Local sadrži katalog unaprijed optimiziranih modela otvorenog koda. Prikažite ih:

```bash
foundry model list
```

Katalog uključuje modele za razgovor kao što su `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` i `qwen3-0.6b`, a modele za govor kao što su `whisper-base` i `whisper-large-v3-turbo`. Dostupnost, veličina preuzimanja i podržane značajke razlikuju se ovisno o varijanti modela. Upotrijebite `foundry model info <alias>` i `foundry model list --variants` za pregled trenutačnog kataloga.

> **Što je alias modela?** Alias kao što je `phi-3.5-mini` kratki je naziv modela. Foundry Local odabire dostupnu varijantu za vaš hardver; navedite ID varijante ako vam je potreban određeni uređaj.

### Vježba 2: Pokrenite svoj prvi model

Preuzmite model i počnite razgovarati s njim interaktivno:

```bash
foundry run phi-3.5-mini
```

Kad ovo pokrenete prvi put, Foundry Local će:
1. Otkriti vaš hardver
2. Preuzeti optimalnu varijantu modela (to može potrajati nekoliko minuta)
3. Učitati model u memoriju
4. Pokrenuti interaktivnu sesiju razgovora

Pokušajte mu postaviti neka pitanja:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Upišite `exit` ili pritisnite `Ctrl+C` za izlaz.

### Vježba 3: Unaprijed preuzmite model

Ako želite preuzeti model bez pokretanja razgovora:

```bash
foundry model download phi-3.5-mini
```

Provjerite koji su modeli već preuzeti na vašem računalu:

```bash
foundry cache list
```

### Vježba 4: Razumijevanje arhitekture

SDK može izvoditi inferenciju u vašoj aplikaciji ili izložiti neobaveznu **lokalnu HTTP uslugu** s REST API-jem kompatibilnim s OpenAI-jem. Za primjere temeljene na usluzi u ovoj radionici:

1. Pokrenite lokalnu uslugu kada vaš klijent treba pristup HTTP-u.
2. Otkrijte njezinu krajnju točku umjesto da pretpostavljate broj priključka. Upotrijebite `foundry server status` za uslugu CLI-ja ili podatke o krajnjoj točki SDK-a za uslugu kojom upravlja SDK.
3. Upotrijebite kompatibilnu klijentsku biblioteku za slanje zahtjeva toj krajnjoj točki.

![Arhitektura Foundry Local](../../../translated_images/hr/part1-architecture.f6887b84d23f9e1d.webp)

> **Važno:** Lokalna usluga može koristiti dinamički ili konfigurirani broj priključka. Prije slanja zahtjeva provjerite trenutačnu krajnju točku; nemojte pretpostaviti da primjer broja priključka odgovara vašem računalu.

---

## Ključne napomene

| Pojam | Što ste naučili |
|---------|------------------|
| AI na uređaju | Inferencija se izvodi na vašem uređaju; za početno preuzimanje modela i davatelja potrebna je internetska veza |
| Aliasi modela | Aliasi poput `phi-3.5-mini` automatski odabiru najbolju varijantu za vaš hardver |
| Priključci usluge | Provjerite krajnju točku usluge umjesto da pretpostavljate broj priključka |
| CLI i SDK | Upotrijebite CLI (`foundry run`) ili SDK; HTTP usluga SDK-a nije obavezna |

---

## Sljedeći koraci

Nastavite na [2. dio: Detaljan pregled SDK-a za Foundry Local](part2-foundry-local-sdk.md) kako biste ovladali API-jem SDK-a za programsko upravljanje modelima, uslugama i predmemoriranjem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->