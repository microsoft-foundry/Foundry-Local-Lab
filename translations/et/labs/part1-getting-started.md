# 1. osa: Foundry Localiga alustamine

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Mis on Foundry Local?

[Foundry Local](https://foundrylocal.ai) võimaldab käitada tehisintellekti mudeleid **otse sinu arvutis**, ilma Azure’i tellimuseta. Mudelite ja täitmisteenuse pakkujate esmakordseks allalaadimiseks on vaja internetiühendust; pärast seadistamist töötab mudeli käitamine kohapeal. See:

- **Laadib alla ja käitab mudeleid kohapeal** riistvara automaatse optimeerimisega (GPU, CPU või NPU)
- **Pakub OpenAI-ga ühilduvat API-t** nii et saad kasutada tuttavaid SDK-sid ja tööriistu
- **Ei nõua Azure’i tellimust** ega registreerumist – paigalda ja hakka arendama

Kujuta ette, et sul on oma privaatne tehisintellekt, mis töötab täielikult sinu arvutis.

## Õpieesmärgid

Laboritöö lõpuks oskad:

- installida Foundry Locali CLI oma operatsioonisüsteemi
- saada aru, mis on mudelialiasid ja kuidas need töötavad
- laadida alla ja käitada oma esimest kohalikku tehisintellekti mudelit
- saata käsurealt kohalikule mudelile vestlussõnumi
- mõista kohalike ja pilves majutatud tehisintellekti mudelite erinevust

---

## Eeltingimused

### Süsteeminõuded

| Nõue | Miinimum | Soovitatav |
|-------------|---------|-------------|
| **RAM** | Sõltub mudelist | töötoa näidete jaoks vähemalt 8 GB |
| **Kettaruum** | Sõltub mudelist ja täitmisteenuse pakkujast | töötoa allalaadimiste jaoks 10 GB vaba ruumi |
| **CPU / GPU / NPU** | Toetatud seade ja täitmisteenuse pakkuja | Vaata [riistvarajuhiseid](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) oma seadme kohta |
| **Operatsioonisüsteem** | Windows, Apple’i kiibiga macOS või toetatud Linux | Vaata [platvormiteavet](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Märkus:** Alias valib sinu riistvarale saadaoleva variandi. Saadaolevad CPU-, GPU- ja NPU-pakkujad sõltuvad sinu seadmest, draiveritest ja mudelist.

### Foundry Locali CLI installimine

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Vaata [Foundry Locali väljalaskeid](https://github.com/microsoft/Foundry-Local/releases) saadaolevate Linuxi pakettide ja platvorminõuete kohta.

Kontrolli installimist:
```bash
foundry --version
```

---

## Laboriülesanded

### Ülesanne 1: saadaolevate mudelite uurimine

Foundry Local sisaldab eeloptimeeritud avatud lähtekoodiga mudelite kataloogi. Loetle need:

```bash
foundry model list
```

Kataloogis on vestlusmudeleid, näiteks `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` ja `qwen3-0.6b`, ning kõnemudeleid, näiteks `whisper-base` ja `whisper-large-v3-turbo`. Saadavus, allalaaditava faili suurus ja toetatud funktsioonid erinevad mudelivarianditi. Kasuta `foundry model info <alias>` ja `foundry model list --variants` praeguse kataloogi uurimiseks.

> **Mis on mudelialias?** Alias, näiteks `phi-3.5-mini` on mudeli lühinimi. Foundry Local valib sinu riistvarale saadaoleva variandi; kui vajad kindlat seadet, määra variandi ID.

### Ülesanne 2: käita oma esimest mudelit

Laadi alla mudel ja alusta sellega interaktiivset vestlust:

```bash
foundry run phi-3.5-mini
```

Esimesel käivitamisel teeb Foundry Local järgmist:
1. tuvastab sinu riistvara
2. laadib alla optimaalse mudelivariandi (see võib võtta mõne minuti)
3. laadib mudeli mällu
4. käivitab interaktiivse vestluse

Proovi esitada sellele küsimusi:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

Sisesta `exit` või vajuta `Ctrl+C` väljumiseks.

### Ülesanne 3: laadi mudel eelnevalt alla

Kui soovid mudeli alla laadida vestlust alustamata:

```bash
foundry model download phi-3.5-mini
```

Kontrolli, millised mudelid on sinu arvutisse juba alla laaditud:

```bash
foundry cache list
```

### Ülesanne 4: saa aru arhitektuurist

SDK saab käitada järeldamist sinu rakenduses või soovi korral pakkuda **kohalikku HTTP-teenust** OpenAI-ga ühilduva REST API-ga. Selles töötoas teenusepõhiste näidete puhul:

1. Käivita kohalik teenus, kui sinu klient vajab HTTP-juurdepääsu.
2. Tuvasta selle lõpp-punkt, selle asemel et eeldada kindlat porti. Kasuta `foundry server status` CLI teenuse puhul või SDK hallatava teenuse korral SDK lõpp-punktiteavet.
3. Kasuta ühilduvat klienditeeki sellele lõpp-punktile päringute saatmiseks.

![Foundry Locali arhitektuur](../../../translated_images/et/part1-architecture.f6887b84d23f9e1d.webp)

> **Tähtis:** Kohalik teenus võib kasutada dünaamilist või seadistatud porti. Kontrolli enne päringute saatmist selle praegust lõpp-punkti; ära eelda, et näiteport sobib sinu arvutiga.

---

## Olulisemad punktid

| Mõiste | Mida õppisid |
|---------|------------------|
| Seadmes töötav tehisintellekt | Järeldamine toimub sinu seadmes; mudelite ja teenusepakkujate esmakordseks allalaadimiseks on vaja internetiühendust |
| Mudelialiasid | Aliased, näiteks `phi-3.5-mini` valivad automaatselt sinu riistvarale sobivaima variandi |
| Teenusepordid | Kontrolli teenuse lõpp-punkti, selle asemel et eeldada kindlat porti |
| CLI ja SDK | Kasuta CLI-d (`foundry run`) või SDK-d; SDK HTTP-teenus on valikuline |

---

## Järgmised sammud

Jätka kursusega [2. osa: Foundry Locali SDK põhjalik käsitlus](part2-foundry-local-sdk.md) et õppida kasutama SDK API-t mudelite, teenuste ja vahemällu salvestamise programmiliseks haldamiseks.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->