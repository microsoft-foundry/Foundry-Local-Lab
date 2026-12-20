# 1. časť: Začíname s Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Čo je Foundry Local?

[Foundry Local](https://foundrylocal.ai) vám umožňuje spúšťať modely AI **priamo vo vašom počítači**, bez predplatného Azure. Na úvodné stiahnutie modelov a poskytovateľov vykonávania je potrebné internetové pripojenie; po nastavení prebieha inferencia lokálne. Služba:

- **Sťahuje a spúšťa modely lokálne** s automatickou optimalizáciou hardvéru (GPU, CPU alebo NPU)
- **Poskytuje API kompatibilné s OpenAI** aby ste mohli používať známe súpravy SDK a nástroje
- **Nevyžaduje predplatné Azure** ani registráciu – stačí ju nainštalovať a začať tvoriť

Predstavte si, že máte vlastnú súkromnú AI, ktorá beží výlučne vo vašom počítači.

## Ciele vzdelávania

Na konci tohto laboratória budete vedieť:

- Nainštalovať CLI Foundry Local vo svojom operačnom systéme
- Pochopiť, čo sú aliasy modelov a ako fungujú
- Stiahnuť a spustiť svoj prvý lokálny model AI
- Odoslať správu v chate lokálnemu modelu z príkazového riadka
- Pochopiť rozdiel medzi lokálnymi modelmi AI a modelmi AI hostovanými v cloude

---

## Požiadavky

### Systémové požiadavky

| Požiadavka | Minimum | Odporúčané |
|-------------|---------|-------------|
| **RAM** | Líši sa podľa modelu | 8 GB alebo viac pre príklady v tomto workshope |
| **Miesto na disku** | Líši sa podľa modelu a poskytovateľa vykonávania | 10 GB voľného miesta na stiahnutie materiálov pre workshop |
| **CPU / GPU / NPU** | Podporované zariadenie a poskytovateľ vykonávania | Pozrite si [pokyny k hardvéru](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) pre svoje zariadenie |
| **OS** | Windows, macOS na Apple silicon alebo podporovaný Linux | Pozrite si [informácie o platforme](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Poznámka:** Alias vyberá dostupný variant vhodný pre váš hardvér. Dostupní poskytovatelia CPU, GPU a NPU závisia od vášho zariadenia, ovládačov a modelu.

### Inštalácia CLI Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Pozrite si [vydania Foundry Local](https://github.com/microsoft/Foundry-Local/releases) kde nájdete dostupné balíky pre Linux a požiadavky na platformu.

Overte inštaláciu:
```bash
foundry --version
```

---

## Cvičenia

### Cvičenie 1: Preskúmanie dostupných modelov

Foundry Local obsahuje katalóg vopred optimalizovaných modelov s otvoreným zdrojovým kódom. Zobrazte ich:

```bash
foundry model list
```

Katalóg obsahuje chatovacie modely, ako napríklad `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` a `qwen3-0.6b`, a rečové modely, ako napríklad `whisper-base` a `whisper-large-v3-turbo`. Dostupnosť, veľkosť na stiahnutie a podporované funkcie sa líšia podľa variantu modelu. Pomocou `foundry model info <alias>` a `foundry model list --variants` si prezrite aktuálny katalóg.

> **Čo je alias modelu?** Alias, napríklad `phi-3.5-mini` je krátky názov modelu. Foundry Local vyberie dostupný variant vhodný pre váš hardvér; ak potrebujete model pre konkrétne zariadenie, zadajte ID variantu.

### Cvičenie 2: Spustenie prvého modelu

Stiahnite si model a začnite s ním interaktívne chatovať:

```bash
foundry run phi-3.5-mini
```

Pri prvom spustení Foundry Local:
1. Zistí váš hardvér
2. Stiahne optimálny variant modelu (môže to trvať niekoľko minút)
3. Načíta model do pamäte
4. Spustí interaktívnu chatovaciu reláciu

Skúste mu položiť niekoľko otázok:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Zadajte `exit` alebo stlačte `Ctrl+C` na ukončenie.

### Cvičenie 3: Predbežné stiahnutie modelu

Ak chcete stiahnuť model bez spustenia chatu:

```bash
foundry model download phi-3.5-mini
```

Skontrolujte, ktoré modely už máte stiahnuté vo svojom počítači:

```bash
foundry cache list
```

### Cvičenie 4: Pochopenie architektúry

Súprava SDK môže spúšťať inferenciu vo vašej aplikácii alebo sprístupniť voliteľnú **lokálnu službu HTTP** s REST API kompatibilným s OpenAI. V príkladoch tohto workshopu, ktoré využívajú službu:

1. Spustite lokálnu službu, keď váš klient potrebuje prístup cez HTTP.
2. Zistite jej koncový bod namiesto toho, aby ste predpokladali číslo portu. Použite `foundry server status` pre službu CLI alebo informácie o koncovom bode služby spravovanej súpravou SDK.
3. Na odosielanie požiadaviek na tento koncový bod použite kompatibilnú klientsku knižnicu.

![Architektúra Foundry Local](../../../translated_images/sk/part1-architecture.f6887b84d23f9e1d.webp)

> **Dôležité:** Lokálna služba môže používať dynamický alebo nakonfigurovaný port. Pred odoslaním požiadaviek skontrolujte jej aktuálny koncový bod; nepredpokladajte, že ukážkový port zodpovedá portu vo vašom počítači.

---

## Kľúčové poznatky

| Pojem | Čo ste sa naučili |
|---------|------------------|
| AI priamo v zariadení | Inferencia prebieha vo vašom zariadení; počiatočné stiahnutie modelov a poskytovateľov vyžaduje prístup na internet |
| Aliasy modelov | Aliasy ako `phi-3.5-mini` automaticky vyberú najvhodnejší variant pre váš hardvér |
| Porty služieb | Skontrolujte koncový bod služby namiesto predpokladania čísla portu |
| CLI a SDK | Použite CLI (`foundry run`) alebo súpravu SDK; služba HTTP súpravy SDK je voliteľná |

---

## Ďalšie kroky

Pokračujte na [2. časť: Podrobný prehľad súpravy SDK Foundry Local](part2-foundry-local-sdk.md) a osvojte si API súpravy SDK na programovú správu modelov, služieb a vyrovnávacej pamäte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->