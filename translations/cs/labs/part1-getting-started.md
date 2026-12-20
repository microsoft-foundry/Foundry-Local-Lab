# Část 1: Začínáme s Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Co je Foundry Local?

[Foundry Local](https://foundrylocal.ai) umožňuje spouštět modely AI **přímo ve vašem počítači**, bez předplatného Azure. Pro počáteční stažení modelů a poskytovatelů spouštění je potřeba připojení k internetu; po nastavení probíhá inference lokálně. Služba:

- **Stahuje a spouští modely lokálně** s automatickou optimalizací hardwaru (GPU, CPU nebo NPU)
- **Poskytuje API kompatibilní s OpenAI** takže můžete používat známé sady SDK a nástroje
- **Nevyžaduje předplatné Azure** ani registraci – stačí nainstalovat a začít vyvíjet

Představte si vlastní soukromou AI, která běží zcela na vašem počítači.

## Cíle výuky

Na konci tohoto cvičení budete umět:

- Nainstalovat CLI Foundry Local ve svém operačním systému
- Porozumět aliasům modelů a tomu, jak fungují
- Stáhnout a spustit svůj první lokální model AI
- Odeslat zprávu v chatu lokálnímu modelu z příkazového řádku
- Porozumět rozdílu mezi lokálními modely AI a modely AI hostovanými v cloudu

---

## Předpoklady

### Systémové požadavky

| Požadavek | Minimum | Doporučeno |
|-------------|---------|-------------|
| **RAM** | Liší se podle modelu | 8 GB nebo více pro příklady z workshopu |
| **Místo na disku** | Liší se podle modelu a poskytovatele spouštění | 10 GB volného místa pro stažení v rámci workshopu |
| **CPU / GPU / NPU** | Podporované zařízení a poskytovatel spouštění | Viz [pokyny k hardwaru](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) pro vaše zařízení |
| **OS** | Windows, macOS na počítačích s čipy Apple nebo podporovaný Linux | Viz [informace o platformě](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Poznámka:** Alias vybere dostupnou variantu pro váš hardware. Dostupní poskytovatelé CPU, GPU a NPU závisí na vašem zařízení, ovladačích a modelu.

### Instalace CLI Foundry Local

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Viz [vydání Foundry Local](https://github.com/microsoft/Foundry-Local/releases) s dostupnými balíčky pro Linux a požadavky na platformu.

Ověřte instalaci:
```bash
foundry --version
```

---

## Cvičení

### Cvičení 1: Prozkoumání dostupných modelů

Foundry Local obsahuje katalog předem optimalizovaných modelů s otevřeným zdrojovým kódem. Zobrazte jejich seznam:

```bash
foundry model list
```

Katalog obsahuje chatovací modely, například `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` a `qwen3-0.6b`, a modely pro rozpoznávání řeči, například `whisper-base` a `whisper-large-v3-turbo`. Dostupnost, velikost stahování a podporované funkce se liší podle varianty modelu. Pomocí příkazů `foundry model info <alias>` a `foundry model list --variants` můžete prozkoumat aktuální katalog.

> **Co je alias modelu?** Alias, například `phi-3.5-mini` , je krátký název modelu. Foundry Local vybere dostupnou variantu pro váš hardware; pokud potřebujete konkrétní zařízení, zadejte ID varianty.

### Cvičení 2: Spuštění prvního modelu

Stáhněte model a začněte s ním interaktivně chatovat:

```bash
foundry run phi-3.5-mini
```

Při prvním spuštění Foundry Local:
1. Rozpozná váš hardware
2. Stáhne optimální variantu modelu (to může trvat několik minut)
3. Načte model do paměti
4. Spustí interaktivní chat

Zkuste se ho na něco zeptat:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Zadejte `exit` nebo stiskněte `Ctrl+C` pro ukončení.

### Cvičení 3: Předběžné stažení modelu

Pokud chcete stáhnout model, aniž byste zahájili chat:

```bash
foundry model download phi-3.5-mini
```

Zkontrolujte, které modely už máte stažené do svého počítače:

```bash
foundry cache list
```

### Cvičení 4: Porozumění architektuře

Sada SDK může spouštět inferenci ve vaší aplikaci nebo zpřístupnit volitelnou **lokální službu HTTP** s REST API kompatibilním s OpenAI. V příkladech z tohoto workshopu, které používají službu:

1. Spusťte lokální službu, když klient potřebuje přístup přes HTTP.
2. Zjistěte její koncový bod, místo abyste předpokládali číslo portu. Použijte `foundry server status` pro službu CLI nebo informace o koncovém bodu služby spravované sadou SDK.
3. K odesílání požadavků na tento koncový bod použijte kompatibilní klientskou knihovnu.

![Architektura Foundry Local](../../../translated_images/cs/part1-architecture.f6887b84d23f9e1d.webp)

> **Důležité:** Lokální služba může používat dynamický nebo nakonfigurovaný port. Než odešlete požadavky, zkontrolujte její aktuální koncový bod; nepředpokládejte, že ukázkový port odpovídá vašemu počítači.

---

## Klíčové poznatky

| Pojem | Co jste se naučili |
|---------|------------------|
| AI přímo v zařízení | Inference probíhá ve vašem zařízení; počáteční stažení modelů a poskytovatelů vyžaduje přístup k internetu |
| Aliasy modelů | Aliasy jako `phi-3.5-mini` automaticky vyberou nejlepší variantu pro váš hardware |
| Porty služby | Zjistěte koncový bod služby, místo abyste předpokládali číslo portu |
| CLI a SDK | Použijte CLI (`foundry run`) nebo sadu SDK; služba HTTP sady SDK je volitelná |

---

## Další kroky

Pokračujte na [Část 2: Podrobný průvodce sadou SDK Foundry Local](part2-foundry-local-sdk.md) a osvojte si API sady SDK pro programovou správu modelů, služeb a ukládání do mezipaměti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->