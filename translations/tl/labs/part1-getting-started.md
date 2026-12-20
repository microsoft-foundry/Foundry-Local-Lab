# Bahagi 1: Pagsisimula sa Foundry Local

![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

## Ano ang Foundry Local?

[Pinapahintulutan ka ng Foundry Local](https://foundrylocal.ai) na magpatakbo ng mga AI model **direkta sa iyong computer**, nang walang Azure subscription. Kailangan ng koneksyon sa internet para sa paunang pag-download ng mga model at execution provider; lokal na tumatakbo ang inference pagkatapos ng setup. Ito ay:

- **Nagda-download at nagpapatakbo ng mga model nang lokal** na may awtomatikong pag-optimize para sa hardware (GPU, CPU, o NPU)
- **Nagbibigay ng API na tugma sa OpenAI** para magamit mo ang mga pamilyar na SDK at tool
- **Hindi nangangailangan ng Azure subscription** o pag-sign up—i-install lang at magsimulang bumuo

Isipin ito na para bang mayroon kang sarili mong pribadong AI na ganap na tumatakbo sa iyong makina.

## Mga Layunin sa Pag-aaral

Sa pagtatapos ng lab na ito, magagawa mong:

- I-install ang Foundry Local CLI sa iyong operating system
- Unawain kung ano ang mga alias ng model at kung paano gumagana ang mga ito
- I-download at patakbuhin ang una mong lokal na AI model
- Magpadala ng mensahe sa chat sa isang lokal na model mula sa command line
- Unawain ang pagkakaiba ng mga lokal at naka-host sa cloud na AI model

---

## Mga Kinakailangan

### Mga Kinakailangan sa System

| Kinakailangan | Pinakamababa | Inirerekomenda |
|-------------|---------|-------------|
| **RAM** | Nag-iiba depende sa model | 8 GB o higit pa para sa mga halimbawa sa workshop |
| **Espasyo sa disk** | Nag-iiba depende sa model at execution provider | 10 GB na bakante para sa mga download ng workshop |
| **CPU / GPU / NPU** | Isang sinusuportahang device at execution provider | Tingnan ang [gabay sa hardware](https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli#execution-providers) para sa iyong device |
| **OS** | Windows, macOS sa Apple silicon, o sinusuportahang Linux | Tingnan ang [impormasyon tungkol sa platform](https://learn.microsoft.com/en-us/azure/foundry-local/what-is-foundry-local#what-platforms-are-supported) |

> **Tandaan:** Pumipili ang isang alias ng available na variant para sa iyong hardware. Nakadepende sa iyong device, mga driver, at model ang mga available na CPU, GPU, at NPU provider.

### I-install ang Foundry Local CLI

**Windows** (PowerShell):
```powershell
winget install Microsoft.FoundryLocal
```

**macOS** (Homebrew):
```bash
brew tap microsoft/foundrylocal
brew install foundrylocal
```

**Linux:** Tingnan ang [mga release ng Foundry Local](https://github.com/microsoft/Foundry-Local/releases) para sa mga available na Linux package at kinakailangan ng platform.

Tiyakin ang pag-install:
```bash
foundry --version
```

---

## Mga Ehersisyo sa Lab

### Ehersisyo 1: Siyasatin ang mga Available na Model

May katalogo ang Foundry Local ng mga paunang in-optimize na open-source na model. Ilista ang mga ito:

```bash
foundry model list
```

May mga chat model sa katalogo gaya ng `phi-3.5-mini`, `phi-4-mini`, `qwen2.5-0.5b` at `qwen3-0.6b`, at mga speech model gaya ng `whisper-base` at `whisper-large-v3-turbo`. Nag-iiba-iba ayon sa variant ng model ang availability, laki ng download, at mga sinusuportahang feature. Gamitin ang `foundry model info <alias>` at `foundry model list --variants` para siyasatin ang kasalukuyang katalogo.

> **Ano ang alias ng model?** Ang alias gaya ng `phi-3.5-mini` ay maikling pangalan ng model. Pumipili ang Foundry Local ng available na variant para sa iyong hardware; tumukoy ng variant ID kung kailangan mo ng partikular na device.

### Ehersisyo 2: Patakbuhin ang Una Mong Model

Mag-download ng model at simulang makipag-chat dito nang interactive:

```bash
foundry run phi-3.5-mini
```

Sa unang pagkakataong patakbuhin mo ito, gagawin ng Foundry Local ang sumusunod:
1. Tutukuyin ang iyong hardware
2. Dina-download ang pinakamainam na variant ng model (maaaring tumagal ito nang ilang minuto)
3. Ilo-load ang model sa memory
4. Magsisimula ng interactive na sesyon ng chat

Subukang magtanong dito:
```
You: What is the golden ratio?
You: Can you explain it as if I were 10 years old?
You: Write a haiku about mathematics
```

I-type ang `exit` o pindutin ang `Ctrl+C` para lumabas.

### Ehersisyo 3: Paunang I-download ang Isang Model

Kung gusto mong mag-download ng model nang hindi nagsisimula ng chat:

```bash
foundry model download phi-3.5-mini
```

Tingnan kung aling mga model na ang na-download sa iyong makina:

```bash
foundry cache list
```

### Ehersisyo 4: Unawain ang Arkitektura

Maaaring magpatakbo ng inference ang SDK sa iyong application, o maglantad ng opsyonal na **lokal na serbisyong HTTP** na may REST API na tugma sa OpenAI. Para sa mga halimbawang nakabatay sa serbisyo sa workshop na ito:

1. Simulan ang lokal na serbisyo kapag kailangan ng iyong client ng HTTP access.
2. Tuklasin ang endpoint nito sa halip na magpalagay ng port. Gamitin ang `foundry server status` para sa serbisyo ng CLI, o ang impormasyon ng endpoint ng SDK para sa serbisyong pinamamahalaan ng SDK.
3. Gumamit ng katugmang client library para magpadala ng mga request sa endpoint na iyon.

![Arkitektura ng Foundry Local](../../../translated_images/tl/part1-architecture.f6887b84d23f9e1d.webp)

> **Mahalaga:** Maaaring gumamit ang isang lokal na serbisyo ng dynamic na port o naka-configure na port. Suriin ang kasalukuyan nitong endpoint bago magpadala ng mga request; huwag ipagpalagay na tugma sa iyong makina ang port na nasa halimbawa.

---

## Mahahalagang Punto

| Konsepto | Ang Natutuhan Mo |
|---------|------------------|
| AI sa device | Tumatakbo ang inference sa iyong device; kailangan ng internet access para sa paunang pag-download ng mga model at provider |
| Mga alias ng model | Awtomatikong pinipili ng mga alias gaya ng `phi-3.5-mini` ang pinakamahusay na variant para sa iyong hardware |
| Mga port ng serbisyo | Suriin ang endpoint ng serbisyo sa halip na magpalagay ng port |
| CLI at SDK | Gamitin ang CLI (`foundry run`) o ang SDK; opsyonal ang serbisyong HTTP ng SDK |

---

## Mga Susunod na Hakbang

Magpatuloy sa [Bahagi 2: Malalimang Pagsusuri sa Foundry Local SDK](part2-foundry-local-sdk.md) para lubos na matutuhan ang SDK API sa programatikong pamamahala ng mga model, serbisyo, at cache.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->