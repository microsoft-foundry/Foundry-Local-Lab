# Mga sample na audio file para sa Part 9: transkripsiyon ng boses gamit ang Whisper

Gumagamit ang mga WAV file na ito ng `pyttsx3` text-to-speech at may temang **mga produktong DIY ng Zava** mula sa demo ng Creative Writer. Binuo ang mga file na kasama sa repository sa Windows gamit ang SAPI5.

## Bumuo ng mga sample

I-install ang `pyttsx3` sa iyong Python environment, pagkatapos ay patakbuhin ang generator mula sa root ng repository:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Nilalaktawan ng generator ang mga umiiral na file na hindi walang laman. Para muling bumuo ng sample, ilipat o alisin muna ang partikular na WAV file na gusto mong palitan. Hindi sinusubaybayan ng Git ang mga bagong WAV file; patuloy na sinusubaybayan ang anim na umiiral na sample.

## Mga sample na file

| File | Sitwasyon | Tagal ng file na kasama sa repository |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Customer na nagtatanong tungkol sa **Zava ProGrip Cordless Drill** - torque, tagal ng baterya, lalagyan | 23.4 segundo |
| `zava-product-review.wav` | Customer na nagbibigay ng pagsusuri sa **Zava UltraSmooth Interior Paint** - lawak ng natatakpan, oras ng pagpapatuyo, mababang VOC | 34.9 segundo |
| `zava-support-call.wav` | Tawag sa suporta tungkol sa **Zava TitanLock Tool Chest** - mga pamalit na susi, dagdag na sapin para sa mga drawer | 30.6 segundo |
| `zava-project-planning.wav` | DIYer na nagpaplano ng deck sa likod-bahay gamit ang **Zava EcoBoard Composite Decking** at mga ilaw na BrightBeam | 38.3 segundo |
| `zava-workshop-setup.wav` | Paglilibot sa isang kumpletong pagawaan na gumagamit ng **lahat ng limang produkto ng Zava** | 48.9 segundo |
| `zava-full-project-walkthrough.wav` | Pinalawig na paglilibot sa pagsasaayos ng garahe gamit ang **lahat ng produkto ng Zava** (para sa pagsubok gamit ang mahabang audio, tingnan ang [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 segundo |

## Mga tala

- Mas pinipili ng script ang naka-install na boses na US English o David; kung wala ang dalawa, ginagamit nito ang unang naka-install na boses o ang default ng engine. Itinatakda nito ang bilis ng pagsasalita sa 160 salita kada minuto. Nakadepende sa platform at mga naka-install na boses ang tagal at boses ng nabuong audio.
- Tumutukoy ang lahat ng sitwasyon sa mga produktong mula sa [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->