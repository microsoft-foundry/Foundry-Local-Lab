# Näidishelifailid 9. osa jaoks: Whisperi kõnetranskriptsioon

Need WAV-failid kasutavad `pyttsx3` kõnesünteesi ning on temaatiliselt seotud **Zava isetegemistoodetega** Creative Writeri demost. Hoidlasse lisatud failid loodi Windowsis SAPI5 abil.

## Näidiste genereerimine

Installige `pyttsx3` oma Pythoni keskkonda ja käivitage seejärel generaator hoidla juurkaustast:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generaator jätab olemasolevad mittetühjad failid vahele. Näidise uuesti genereerimiseks teisaldage või eemaldage esmalt konkreetne WAV-fail, mille soovite asendada. Uued WAV-failid jäetakse Gitis jälgimisest välja; kuus olemasolevat jälgitavat näidist jäävad jälgituks.

## Näidisfailid

| Fail | Stsenaarium | Hoidlas oleva faili kestus |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Kliendi küsimus toote **Zava ProGrip Cordless Drill** kohta – pöördemoment, aku tööiga ja kandekohver | 23,4 s |
| `zava-product-review.wav` | Kliendi hinnang tootele **Zava UltraSmooth Interior Paint** – katvus, kuivamisaeg ja madal LOÜ-sisaldus | 34,9 s |
| `zava-support-call.wav` | Klienditoe kõne toote **Zava TitanLock Tool Chest** kohta – asendusvõtmed ja lisasahtlivoodrid | 30,6 s |
| `zava-project-planning.wav` | Isetegija kavandab tagaaeda terrassi, kasutades **Zava EcoBoard Composite Decking** ja BrightBeami valgusteid | 38,3 s |
| `zava-workshop-setup.wav` | Ülevaade terviklikust töökojast, kus kasutatakse **kõiki viit Zava toodet** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Pikem garaažiremondi ülevaade, kus kasutatakse **kõiki Zava tooteid** (pika heli testimiseks vaadake [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Märkused

- Skript eelistab installitud USA inglise keele või Davidi häält; kui kumbagi pole saadaval, kasutab see esimest installitud häält või kõnemootori vaikehäält. Kõnekiiruseks määratakse 160 sõna minutis. Genereeritud kestus ja hääl sõltuvad platvormist ning installitud häältest.
- Kõik stsenaariumid viitavad toodetele, mis pärinevad [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->