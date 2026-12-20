# 1. del: Uvod v Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Kaj je Foundry Local?

[Foundry Local](https://foundrylocal.ai) omogoča izvajanje modelov umetne inteligence **neposredno v vašem računalniku**, brez naročnine na Azure. Za začetni prenos modelov in ponudnikov izvajanja je potrebna internetna povezava; po nastavitvi sklepanje poteka lokalno. Omogoča:

- **Prenese in izvaja modele lokalno** s samodejno optimizacijo za strojno opremo (GPU, CPU ali NPU)
- **Ponuja API, združljiv z OpenAI** zato lahko uporabljate znane SDK-je in orodja
- **Ne zahteva naročnine na Azure** ali registracije – samo namestite in začnite razvijati

Predstavljajte si, da imate svojo zasebno umetno inteligenco, ki v celoti deluje v vašem računalniku.

## Učni cilji

Ob koncu te vaje boste znali:

- Namestiti CLI Foundry Local v svojem operacijskem sistemu
- Razumeti, kaj so vzdevki modelov in kako delujejo
- Prenesti in zagnati svoj prvi lokalni model umetne inteligence
- Iz ukazne vrstice poslati klepetalno sporočilo lokalnemu modelu
- Razumeti razliko med lokalnimi modeli umetne inteligence in modeli, ki gostujejo v oblaku

---

## Predpogoji

### Sistemske zahteve

| Zahteva | Najmanj | Priporočeno |
|-------------|---------|-------------|
| **RAM** | Odvisno od modela | 8 GB ali več za primere v delavnici |
| **Prostor na disku** | Odvisno od modela in ponudnika izvajanja | 10 GB prostega prostora za prenose v delavnici |
| **CPU / GPU / NPU** | Podprta naprava in ponudnik izvajanja | Oglejte si [navodila za strojno opremo](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) za svojo napravo |
| **OS** | Windows, macOS v računalnikih Apple silicon ali podprti Linux | Oglejte si [informacije o platformah](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Opomba:** Vzdevek izbere različico, ki je na voljo za vašo strojno opremo. Razpoložljivost ponudnikov CPU, GPU in NPU je odvisna od vaše naprave, gonilnikov in modela.

### Namestitev CLI-ja Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Oglejte si [izdaje Foundry Local](https://github.com/microsoft/Foundry-Local/releases) za razpoložljive pakete za Linux in zahteve platforme.

Preverite namestitev:
```bash
foundry --version
```

---

## Vaje

### Vaja 1: Raziščite razpoložljive modele

Foundry Local vključuje katalog predhodno optimiziranih odprtokodnih modelov. Izpišite jih:

```bash
foundry model list
```

Katalog vključuje klepetalne modele, kot sta `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` in `qwen3-0.6b`, ter govorne modele, kot sta `whisper-base` in `whisper-large-v3-turbo`. Razpoložljivost, velikost prenosa in podprte funkcije se razlikujejo glede na različico modela. Z ukazoma `foundry model info <alias>` in `foundry model list --variants` preglejte trenutni katalog.

> **Kaj je vzdevek modela?** Vzdevek, kot je `phi-3.5-mini` je kratko ime modela. Foundry Local izbere različico, ki je na voljo za vašo strojno opremo; če potrebujete različico za določeno napravo, navedite ID različice.

### Vaja 2: Zaženite svoj prvi model

Prenesite model in začnite klepetati z njim interaktivno:

```bash
foundry run phi-3.5-mini
```

Ob prvem zagonu bo Foundry Local:
1. Zaznal vašo strojno opremo
2. Prenesel optimalno različico modela (to lahko traja nekaj minut)
3. Naložil model v pomnilnik
4. Zagnal interaktivno klepetalno sejo

Poskusite mu zastaviti nekaj vprašanj:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Vnesite `exit` ali pritisnite `Ctrl+C` za izhod.

### Vaja 3: Vnaprej prenesite model

Če želite prenesti model, ne da bi začeli klepet:

```bash
foundry model download phi-3.5-mini
```

Preverite, kateri modeli so že preneseni v vaš računalnik:

```bash
foundry cache list
```

### Vaja 4: Razumite arhitekturo

SDK lahko izvaja sklepanje v vaši aplikaciji ali pa omogoči neobvezno **lokalno storitev HTTP** z REST API-jem, združljivim z OpenAI. Za primere v tej delavnici, ki uporabljajo storitev:

1. Zaženite lokalno storitev, ko odjemalec potrebuje dostop HTTP.
2. Odkrijte njeno končno točko, namesto da bi predpostavljali vrata. Uporabite `foundry server status` za storitev CLI ali informacije o končni točki storitve, ki jo upravlja SDK.
3. Za pošiljanje zahtev na to končno točko uporabite združljivo odjemalsko knjižnico.

![Arhitektura Foundry Local](../../../translated_images/sl/part1-architecture.f6887b84d23f9e1d.webp)

> **Pomembno:** Lokalna storitev lahko uporablja dinamična ali konfigurirana vrata. Pred pošiljanjem zahtev preverite njeno trenutno končno točko; ne predpostavljajte, da se vrata iz primera ujemajo z vašim računalnikom.

---

## Ključne ugotovitve

| Pojem | Kaj ste se naučili |
|---------|------------------|
| Umetna inteligenca v napravi | Sklepanje poteka v vaši napravi; za začetni prenos modelov in ponudnikov izvajanja je potreben dostop do interneta |
| Vzdevki modelov | Vzdevki, kot je `phi-3.5-mini` samodejno izberejo najprimernejšo različico za vašo strojno opremo |
| Vrata storitve | Preverite končno točko storitve, namesto da bi predpostavljali vrata |
| CLI in SDK | Uporabite CLI (`foundry run`) ali SDK; storitev HTTP v SDK-ju ni obvezna |

---

## Naslednji koraki

Nadaljujte na [2. del: Podrobna obravnava SDK-ja Foundry Local](part2-foundry-local-sdk.md) in osvojite API SDK-ja za programsko upravljanje modelov, storitev in predpomnjenja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->