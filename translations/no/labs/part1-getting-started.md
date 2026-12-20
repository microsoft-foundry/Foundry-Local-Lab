# Del 1: Kom i gang med Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Hva er Foundry Local?

[Foundry Local](https://foundrylocal.ai) lar deg kjøre AI-modeller **direkte på datamaskinen din**, uten et Azure-abonnement. En internettforbindelse kreves for de første nedlastingene av modeller og kjøringsleverandører; etter konfigureringen foregår inferensen lokalt. Det:

- **Laster ned og kjører modeller lokalt** med automatisk maskinvareoptimalisering (GPU, CPU eller NPU)
- **Tilbyr et OpenAI-kompatibelt API** slik at du kan bruke velkjente SDK-er og verktøy
- **Krever ikke Azure-abonnement** eller registrering – bare installer og begynn å bygge

Tenk på det som din egen private AI som kjører fullstendig på maskinen din.

## Læringsmål

Når du er ferdig med denne laben, kan du:

- Installere Foundry Local CLI på operativsystemet ditt
- Forstå hva modellaliaser er, og hvordan de fungerer
- Laste ned og kjøre din første lokale AI-modell
- Sende en chatmelding til en lokal modell fra kommandolinjen
- Forstå forskjellen mellom lokale AI-modeller og skybaserte AI-modeller

---

## Forutsetninger

### Systemkrav

| Krav | Minimum | Anbefalt |
|-------------|---------|-------------|
| **RAM** | Varierer etter modell | 8 GB eller mer for eksemplene i workshopen |
| **Diskplass** | Varierer etter modell og kjøringsleverandør | 10 GB ledig for nedlastingene i workshopen |
| **CPU / GPU / NPU** | En støttet enhet og kjøringsleverandør | Se [veiledningen for maskinvare](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) for enheten din |
| **Operativsystem** | Windows, macOS på Apple Silicon eller støttet Linux | Se [plattforminformasjonen](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Merk:** Et alias velger en tilgjengelig variant for maskinvaren din. Hvilke CPU-, GPU- og NPU-leverandører som er tilgjengelige, avhenger av enheten, driverne og modellen.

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

**Linux:** Se [Foundry Local-utgivelsene](https://github.com/microsoft/Foundry-Local/releases) for tilgjengelige Linux-pakker og plattformkrav.

Bekreft installasjonen:
```bash
foundry --version
```

---

## Labøvelser

### Øvelse 1: Utforsk tilgjengelige modeller

Foundry Local inneholder en katalog med forhåndsoptimaliserte modeller med åpen kildekode. Vis dem:

```bash
foundry model list
```

Katalogen inneholder chatmodeller som `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` og `qwen3-0.6b`, og talemodeller som `whisper-base` og `whisper-large-v3-turbo`. Tilgjengelighet, nedlastingsstørrelse og støttede funksjoner varierer mellom modellvarianter. Bruk `foundry model info <alias>` og `foundry model list --variants` for å undersøke den gjeldende katalogen.

> **Hva er et modellalias?** Et alias som `phi-3.5-mini` er et kort modellnavn. Foundry Local velger en tilgjengelig variant for maskinvaren din. Angi en variant-ID hvis du trenger en bestemt enhet.

### Øvelse 2: Kjør din første modell

Last ned en modell og begynn å chatte med den interaktivt:

```bash
foundry run phi-3.5-mini
```

Første gang du kjører dette, vil Foundry Local:
1. Oppdage maskinvaren din
2. Laste ned den optimale modellvarianten (dette kan ta noen minutter)
3. Laste modellen inn i minnet
4. Starte en interaktiv chatøkt

Prøv å stille den noen spørsmål:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Skriv `exit` eller trykk `Ctrl+C` for å avslutte.

### Øvelse 3: Forhåndslast ned en modell

Hvis du vil laste ned en modell uten å starte en chat:

```bash
foundry model download phi-3.5-mini
```

Sjekk hvilke modeller som allerede er lastet ned på maskinen din:

```bash
foundry cache list
```

### Øvelse 4: Forstå arkitekturen

SDK-en kan kjøre inferens i programmet ditt eller eksponere en valgfri **lokal HTTP-tjeneste** med et OpenAI-kompatibelt REST API. For de tjenestebaserte eksemplene i denne workshopen:

1. Start den lokale tjenesten når klienten trenger HTTP-tilgang.
2. Finn endepunktet i stedet for å anta en port. Bruk `foundry server status` for CLI-tjenesten, eller endepunktinformasjonen fra SDK-en for en tjeneste som administreres av SDK-en.
3. Bruk et kompatibelt klientbibliotek til å sende forespørsler til dette endepunktet.

![Foundry Local-arkitektur](../../../translated_images/no/part1-architecture.f6887b84d23f9e1d.webp)

> **Viktig:** En lokal tjeneste kan bruke en dynamisk port eller en konfigurert port. Sjekk det gjeldende endepunktet før du sender forespørsler; ikke anta at eksempelporten samsvarer med maskinen din.

---

## Viktig å ta med seg

| Konsept | Dette har du lært |
|---------|------------------|
| AI på enheten | Inferens kjøres på enheten din; de første nedlastingene av modeller og leverandører krever internettilgang |
| Modellaliaser | Aliaser som `phi-3.5-mini` velger automatisk den beste varianten for maskinvaren din |
| Tjenesteporter | Sjekk tjenestens endepunkt i stedet for å anta en port |
| CLI og SDK | Bruk CLI-en (`foundry run`) eller SDK-en; SDK-ens HTTP-tjeneste er valgfri |

---

## Neste steg

Fortsett til [Del 2: En grundig gjennomgang av Foundry Local SDK](part2-foundry-local-sdk.md) for å mestre SDK-API-et for programmatisk håndtering av modeller, tjenester og hurtigbufring.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->