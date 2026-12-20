# Del 1: Kom igång med Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Vad är Foundry Local?

[Foundry Local](https://foundrylocal.ai) låter dig köra AI-modeller **direkt på din dator**, utan en Azure-prenumeration. En internetanslutning behövs för den första nedladdningen av modeller och körningsleverantörer. Efter installationen körs inferensen lokalt. Det:

- **laddar ned och kör modeller lokalt** med automatisk maskinvaruoptimering (GPU, CPU eller NPU)
- **tillhandahåller ett OpenAI-kompatibelt API** så att du kan använda välbekanta SDK:er och verktyg
- **kräver ingen Azure-prenumeration** och ingen registrering – installera bara och börja bygga

Tänk dig att du har din egen privata AI som körs helt och hållet på din dator.

## Lärandemål

När du har slutfört den här laborationen kan du:

- installera Foundry Local CLI på ditt operativsystem
- förstå vad modellalias är och hur de fungerar
- ladda ned och köra din första lokala AI-modell
- skicka ett chattmeddelande till en lokal modell från kommandoraden
- förstå skillnaden mellan lokala AI-modeller och AI-modeller som körs i molnet

---

## Förkunskaper

### Systemkrav

| Krav | Minst | Rekommenderat |
|-------------|---------|-------------|
| **RAM** | Varierar beroende på modell | 8 GB eller mer för exemplen i workshopen |
| **Diskutrymme** | Varierar beroende på modell och körningsleverantör | 10 GB ledigt utrymme för nedladdningarna till workshopen |
| **CPU / GPU / NPU** | En enhet och körningsleverantör som stöds | Se [maskinvaruvägledningen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) för din enhet |
| **Operativsystem** | Windows, macOS på Apple Silicon eller Linux som stöds | Se [plattforminformationen](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Obs!:** Ett alias väljer en tillgänglig variant för din maskinvara. Vilka CPU-, GPU- och NPU-leverantörer som är tillgängliga beror på din enhet, dina drivrutiner och modellen.

### Installera Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Se [Foundry Local-versionerna](https://github.com/microsoft/Foundry-Local/releases) för tillgängliga Linux-paket och plattformskrav.

Verifiera installationen:
```bash
foundry --version
```

---

## Laborationsövningar

### Övning 1: Utforska tillgängliga modeller

Foundry Local innehåller en katalog med föroptimerade modeller med öppen källkod. Visa listan:

```bash
foundry model list
```

Katalogen innehåller chattmodeller som `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` och `qwen3-0.6b`, samt talmodeller som `whisper-base` och `whisper-large-v3-turbo`. Tillgänglighet, nedladdningsstorlek och funktioner som stöds varierar mellan modellvarianter. Använd `foundry model info <alias>` och `foundry model list --variants` för att granska den aktuella katalogen.

> **Vad är ett modellalias?** Ett alias som `phi-3.5-mini` är ett kort modellnamn. Foundry Local väljer en tillgänglig variant för din maskinvara. Ange ett variant-ID om du behöver en viss enhet.

### Övning 2: Kör din första modell

Ladda ned en modell och börja chatta interaktivt:

```bash
foundry run phi-3.5-mini
```

Första gången du kör det här kommer Foundry Local att:
1. identifiera din maskinvara
2. ladda ned den optimala modellvarianten (det kan ta några minuter)
3. läsa in modellen i minnet
4. starta en interaktiv chattsession

Prova att ställa några frågor:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Skriv `exit` eller tryck på `Ctrl+C` för att avsluta.

### Övning 3: Ladda ned en modell i förväg

Om du vill ladda ned en modell utan att starta en chatt:

```bash
foundry model download phi-3.5-mini
```

Kontrollera vilka modeller som redan har laddats ned till din dator:

```bash
foundry cache list
```

### Övning 4: Förstå arkitekturen

SDK:n kan köra inferens i ditt program eller tillhandahålla en valfri **lokal HTTP-tjänst** med ett OpenAI-kompatibelt REST API. För de tjänstebaserade exemplen i den här workshopen:

1. Starta den lokala tjänsten när klienten behöver HTTP-åtkomst.
2. Ta reda på dess slutpunkt i stället för att anta att den använder en viss port. Använd `foundry server status` för CLI-tjänsten eller slutpunktsinformationen från SDK:n för en tjänst som hanteras av SDK:n.
3. Använd ett kompatibelt klientbibliotek för att skicka begäranden till den slutpunkten.

![Foundry Local-arkitektur](../../../translated_images/sv/part1-architecture.f6887b84d23f9e1d.webp)

> **Viktigt:** En lokal tjänst kan använda en dynamisk eller konfigurerad port. Kontrollera dess aktuella slutpunkt innan du skickar begäranden. Utgå inte från att en exempelport stämmer med din dator.

---

## Viktiga slutsatser

| Begrepp | Det här har du lärt dig |
|---------|------------------|
| AI på enheten | Inferensen körs på din enhet. Den första nedladdningen av modeller och leverantörer kräver internetåtkomst |
| Modellalias | Alias som `phi-3.5-mini` väljer automatiskt den bästa varianten för din maskinvara |
| Tjänsteportar | Kontrollera tjänstens slutpunkt i stället för att anta att den använder en viss port |
| CLI och SDK | Använd CLI (`foundry run`) eller SDK:n. SDK:ns HTTP-tjänst är valfri |

---

## Nästa steg

Fortsätt till [Del 2: En djupdykning i Foundry Local SDK](part2-foundry-local-sdk.md) för att lära dig SDK-API:t för att hantera modeller, tjänster och cachelagring programmatiskt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->