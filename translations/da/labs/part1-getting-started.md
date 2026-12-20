# Del 1: Kom godt i gang med Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Hvad er Foundry Local?

[Foundry Local](https://foundrylocal.ai) giver dig mulighed for at køre AI-modeller **direkte på din computer**, uden et Azure-abonnement. Der kræves en internetforbindelse til den indledende download af modeller og eksekveringsudbydere; efter konfigurationen foregår inferens lokalt. Det:

- **Downloader og kører modeller lokalt** med automatisk hardwareoptimering (GPU, CPU eller NPU)
- **Leverer et OpenAI-kompatibelt API** så du kan bruge velkendte SDK'er og værktøjer
- **Kræver intet Azure-abonnement** eller tilmelding – bare installér, og gå i gang med at bygge

Tænk på det som din egen private AI, der kører udelukkende på din maskine.

## Læringsmål

Når du er færdig med denne øvelse, kan du:

- Installere Foundry Local CLI på dit operativsystem
- Forstå, hvad modelaliasser er, og hvordan de fungerer
- Downloade og køre din første lokale AI-model
- Sende en chatbesked til en lokal model fra kommandolinjen
- Forstå forskellen mellem lokale AI-modeller og AI-modeller, der hostes i skyen

---

## Forudsætninger

### Systemkrav

| Krav | Minimum | Anbefalet |
|-------------|---------|-------------|
| **RAM** | Varierer afhængigt af modellen | 8 GB eller mere til eksemplerne i workshoppen |
| **Diskplads** | Varierer afhængigt af modellen og eksekveringsudbyderen | 10 GB ledig plads til downloads til workshoppen |
| **CPU / GPU / NPU** | En understøttet enhed og eksekveringsudbyder | Se [hardwarevejledningen](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) til din enhed |
| **Operativsystem** | Windows, macOS på Apple silicon eller understøttet Linux | Se [platformoplysningerne](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Bemærk:** Et alias vælger en tilgængelig variant til din hardware. De tilgængelige CPU-, GPU- og NPU-udbydere afhænger af din enhed, dine drivere og modellen.

### Installer Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Se [Foundry Local-udgivelserne](https://github.com/microsoft/Foundry-Local/releases) for tilgængelige Linux-pakker og platformkrav.

Bekræft installationen:
```bash
foundry --version
```

---

## Øvelser

### Øvelse 1: Undersøg tilgængelige modeller

Foundry Local indeholder et katalog over foroptimerede open source-modeller. Vis dem:

```bash
foundry model list
```

Kataloget indeholder chatmodeller som `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` og `qwen3-0.6b`, samt talemodeller som `whisper-base` og `whisper-large-v3-turbo`. Tilgængelighed, downloadstørrelse og understøttede funktioner varierer afhængigt af modelvarianten. Brug `foundry model info <alias>` og `foundry model list --variants` til at undersøge det aktuelle katalog.

> **Hvad er et modelalias?** Et alias som `phi-3.5-mini` er et kort modelnavn. Foundry Local vælger en tilgængelig variant til din hardware; angiv et variant-id, hvis du har brug for en bestemt enhed.

### Øvelse 2: Kør din første model

Download en model, og begynd at chatte med den interaktivt:

```bash
foundry run phi-3.5-mini
```

Første gang du kører dette, vil Foundry Local:
1. Registrere din hardware
2. Downloade den optimale modelvariant (dette kan tage nogle minutter)
3. Indlæse modellen i hukommelsen
4. Starte en interaktiv chatsession

Prøv at stille den nogle spørgsmål:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Skriv `exit` eller tryk på `Ctrl+C` for at afslutte.

### Øvelse 3: Hent en model på forhånd

Hvis du vil hente en model uden at starte en chat:

```bash
foundry model download phi-3.5-mini
```

Se, hvilke modeller der allerede er downloadet på din maskine:

```bash
foundry cache list
```

### Øvelse 4: Forstå arkitekturen

SDK'et kan køre inferens i din applikation eller eksponere en valgfri **lokal HTTP-tjeneste** med et OpenAI-kompatibelt REST API. I eksemplerne i denne workshop, der er baseret på tjenesten:

1. Start den lokale tjeneste, når din klient har brug for HTTP-adgang.
2. Find dens slutpunkt i stedet for at antage en port. Brug `foundry server status` til CLI-tjenesten eller SDK'ets slutpunktsoplysninger til en tjeneste, der administreres af SDK'et.
3. Brug et kompatibelt klientbibliotek til at sende anmodninger til slutpunktet.

![Foundry Local-arkitektur](../../../translated_images/da/part1-architecture.f6887b84d23f9e1d.webp)

> **Vigtigt:** En lokal tjeneste kan bruge en dynamisk port eller en konfigureret port. Kontrollér dens aktuelle slutpunkt, før du sender anmodninger; gå ikke ud fra, at en eksempelport passer til din maskine.

---

## Vigtigste pointer

| Begreb | Det har du lært |
|---------|------------------|
| AI på enheden | Inferens køres på din enhed; indledende downloads af modeller og udbydere kræver internetadgang |
| Modelaliasser | Aliasser som `phi-3.5-mini` vælger automatisk den bedste variant til din hardware |
| Tjenesteporte | Kontrollér tjenestens slutpunkt i stedet for at antage en port |
| CLI og SDK | Brug CLI'en (`foundry run`) eller SDK'et; SDK'ets HTTP-tjeneste er valgfri |

---

## Næste trin

Fortsæt til [Del 2: Dybdegående gennemgang af Foundry Local SDK](part2-foundry-local-sdk.md) for at få styr på SDK-API'et til programmatisk administration af modeller, tjenester og caching.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->