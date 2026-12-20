# Zvočni vzorci za 9. del: prepisovanje govora Whisper

Te datoteke WAV uporabljajo `pyttsx3` sintezo govora in so tematsko povezane z **izdelki Zava za domače mojstre** iz predstavitve Creative Writer. Datoteke, vključene v repozitorij, so bile ustvarjene v sistemu Windows s pomočjo SAPI5.

## Ustvarjanje vzorcev

Namestite `pyttsx3` v okolje Python, nato pa zaženite generator iz korenske mape repozitorija:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generator preskoči obstoječe datoteke, ki niso prazne. Če želite vzorec ustvariti znova, najprej premaknite ali odstranite določeno datoteko WAV, ki jo želite zamenjati. Nove datoteke WAV Git prezre; šest obstoječih vzorcev, ki so že v sledenju, ostane v sledenju.

## Vzorčne datoteke

| Datoteka | Scenarij | Trajanje datoteke v repozitoriju |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Stranka sprašuje o **Zava ProGrip Cordless Drill** – navoru, življenjski dobi baterije in kovčku za prenašanje | 23,4 sekunde |
| `zava-product-review.wav` | Stranka ocenjuje **Zava UltraSmooth Interior Paint** – pokrivnosti, času sušenja in nizki vsebnosti HOS | 34,9 sekunde |
| `zava-support-call.wav` | Klic podpore glede izdelka **Zava TitanLock Tool Chest** – nadomestnih ključih in dodatnih podlogah za predale | 30,6 sekunde |
| `zava-project-planning.wav` | Domači mojster načrtuje vrtno teraso z izdelkom **Zava EcoBoard Composite Decking** in lučmi BrightBeam | 38,3 sekunde |
| `zava-workshop-setup.wav` | Predstavitev celotne delavnice z uporabo **vseh petih izdelkov Zava** | 48,9 sekunde |
| `zava-full-project-walkthrough.wav` | Podaljšan ogled prenove garaže z uporabo **vseh izdelkov Zava** (za preizkušanje z dolgim zvočnim posnetkom glejte [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sekunde |

## Opombe

- Skripta daje prednost nameščenemu glasu za ameriško angleščino ali glasu David; če nobeden ni na voljo, uporabi prvi nameščeni glas ali privzeti glas pogona. Hitrost govora nastavi na 160 besed na minuto. Trajanje ustvarjenega posnetka in glas sta odvisna od platforme in nameščenih glasov.
- Vsi scenariji se nanašajo na izdelke iz [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->