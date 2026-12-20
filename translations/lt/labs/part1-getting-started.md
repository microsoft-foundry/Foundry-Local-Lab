# 1 dalis. Pradžia su Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Kas yra Foundry Local?

[Foundry Local](https://foundrylocal.ai) leidžia paleisti DI modelius **tiesiogiai jūsų kompiuteryje**, be Azure prenumeratos. Pradiniam modelių ir vykdymo teikėjų atsisiuntimui reikalingas interneto ryšys; atlikus sąranką, išvados vykdomos vietoje. Jis:

- **Atsisiunčia ir paleidžia modelius vietoje** su automatiniu optimizavimu pagal aparatinę įrangą (GPU, CPU arba NPU)
- **Teikia su OpenAI suderinamą API** kad galėtumėte naudoti įprastus SDK ir įrankius
- **Nereikalauja Azure prenumeratos** ar registracijos – tiesiog įdiekite ir pradėkite kurti

Galvokite apie tai kaip apie nuosavą privatų DI, kuris veikia tik jūsų kompiuteryje.

## Mokymosi tikslai

Baigę šį praktinį darbą galėsite:

- Įdiegti Foundry Local CLI savo operacinėje sistemoje
- Suprasti, kas yra modelių slapyvardžiai ir kaip jie veikia
- Atsisiųsti ir paleisti pirmąjį vietinį DI modelį
- Komandų eilutėje išsiųsti pokalbio pranešimą vietiniam modeliui
- Suprasti vietinių ir debesyje priglobtų DI modelių skirtumą

---

## Būtinosios sąlygos

### Sistemos reikalavimai

| Reikalavimas | Minimalus | Rekomenduojamas |
|-------------|---------|-------------|
| **Operatyvioji atmintis** | Priklauso nuo modelio | Praktinio darbo pavyzdžiams – 8 GB ar daugiau |
| **Vieta diske** | Priklauso nuo modelio ir vykdymo teikėjo | Praktinio darbo atsisiuntimams – 10 GB laisvos vietos |
| **CPU / GPU / NPU** | Palaikomas įrenginys ir vykdymo teikėjas | Peržiūrėkite [aparatinės įrangos rekomendacijas](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) savo įrenginiui |
| **OS** | Windows, macOS su Apple silicon arba palaikoma Linux sistema | Žr. [platformos informaciją](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Pastaba:** Slapyvardis parenka jūsų aparatinei įrangai tinkamą variantą. Galimi CPU, GPU ir NPU teikėjai priklauso nuo jūsų įrenginio, tvarkyklių ir modelio.

### Įdiekite Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Žr. [Foundry Local leidimus](https://github.com/microsoft/Foundry-Local/releases) ir sužinokite apie galimus Linux paketus bei platformos reikalavimus.

Patikrinkite, ar diegimas pavyko:
```bash
foundry --version
```

---

## Praktinės užduotys

### 1 užduotis: peržiūrėkite galimus modelius

Foundry Local turi iš anksto optimizuotų atvirojo kodo modelių katalogą. Išvardykite modelius:

```bash
foundry model list
```

Kataloge yra pokalbių modelių, pavyzdžiui, `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` ir `qwen3-0.6b`, taip pat kalbos modelių, pavyzdžiui, `whisper-base` ir `whisper-large-v3-turbo`. Prieinamumas, atsisiuntimo dydis ir palaikomos funkcijos priklauso nuo modelio varianto. Naudokite `foundry model info <alias>` ir `foundry model list --variants` norėdami peržiūrėti dabartinį katalogą.

> **Kas yra modelio slapyvardis?** Toks slapyvardis kaip `phi-3.5-mini` yra trumpas modelio pavadinimas. Foundry Local parenka jūsų aparatinei įrangai tinkamą variantą; jei reikia konkrečiam įrenginiui skirto varianto, nurodykite jo ID.

### 2 užduotis: paleiskite pirmąjį modelį

Atsisiųskite modelį ir pradėkite su juo interaktyvų pokalbį:

```bash
foundry run phi-3.5-mini
```

Pirmą kartą paleidus, Foundry Local atliks šiuos veiksmus:
1. Aptiks jūsų aparatinę įrangą
2. Atsisiųs optimalų modelio variantą (tai gali užtrukti kelias minutes)
3. Įkels modelį į atmintį
4. Paleis interaktyvų pokalbio seansą

Pabandykite užduoti modeliui kelis klausimus:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Įveskite `exit` arba paspauskite `Ctrl+C` norėdami išeiti.

### 3 užduotis: iš anksto atsisiųskite modelį

Jei norite atsisiųsti modelį nepradėdami pokalbio:

```bash
foundry model download phi-3.5-mini
```

Patikrinkite, kurie modeliai jau atsisiųsti į jūsų kompiuterį:

```bash
foundry cache list
```

### 4 užduotis: supraskite architektūrą

SDK gali vykdyti išvadas jūsų programoje arba pateikti pasirenkamą **vietinę HTTP tarnybą** su OpenAI suderinama REST API. Šiame praktiniame darbe pateiktiems tarnyba pagrįstiems pavyzdžiams:

1. Paleiskite vietinę tarnybą, kai klientui reikia HTTP prieigos.
2. Nustatykite jos galinį tašką, užuot spėję prievadą. Naudokite `foundry server status` CLI tarnybai arba SDK valdomos tarnybos galinio taško informaciją.
3. Naudokite suderinamą kliento biblioteką, kad siųstumėte užklausas į tą galinį tašką.

![Foundry Local architektūra](../../../translated_images/lt/part1-architecture.f6887b84d23f9e1d.webp)

> **Svarbu:** Vietinė tarnyba gali naudoti dinaminį arba sukonfigūruotą prievadą. Prieš siųsdami užklausas patikrinkite dabartinį galinį tašką; nemanykite, kad pavyzdyje nurodytas prievadas sutampa su jūsų kompiuteryje naudojamu prievadu.

---

## Svarbiausios išvados

| Sąvoka | Ką sužinojote |
|---------|------------------|
| DI įrenginyje | Išvados vykdomos jūsų įrenginyje; pradiniam modelių ir teikėjų atsisiuntimui reikia interneto prieigos |
| Modelių slapyvardžiai | Slapyvardžiai, tokie kaip `phi-3.5-mini` automatiškai parenka jūsų aparatinei įrangai tinkamiausią variantą |
| Tarnybos prievadai | Patikrinkite tarnybos galinį tašką, užuot spėję prievadą |
| CLI ir SDK | Naudokite CLI (`foundry run`) arba SDK; SDK HTTP tarnyba yra pasirenkama |

---

## Tolesni veiksmai

Pereikite prie [2 dalis. Išsamiau apie Foundry Local SDK](part2-foundry-local-sdk.md) ir išmokite programiškai naudoti SDK API modeliams, tarnyboms ir podėliui valdyti.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->