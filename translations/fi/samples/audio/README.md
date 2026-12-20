# Esimerkkiaäänitiedostot osaan 9: Whisper-puheentunnistus

Nämä WAV-tiedostot käyttävät `pyttsx3` tekstistä puheeksi -toimintoa, ja niiden teemana ovat **Zavan tee-se-itse-tuotteet** Creative Writer -demosta. Versionhallintaan tallennetut tiedostot luotiin Windowsissa SAPI5:tä käyttäen.

## Esimerkkien luominen

Asenna `pyttsx3` Python-ympäristöösi ja suorita sitten generaattori repositorion juuresta:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generaattori ohittaa olemassa olevat tiedostot, jotka eivät ole tyhjiä. Jos haluat luoda esimerkin uudelleen, siirrä ensin korvattava WAV-tiedosto toiseen paikkaan tai poista se. Git ohittaa uudet WAV-tiedostot; kuusi olemassa olevaa seurattua esimerkkiä pysyvät versionhallinnassa.

## Esimerkkitiedostot

| Tiedosto | Tilanne | Versionhallintaan tallennettu kesto |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Asiakas tiedustelee **Zava ProGrip -akkuporakoneesta** – vääntömomentista, akun kestosta ja kantolaukusta | 23,4 s |
| `zava-product-review.wav` | Asiakas kertoo kokemuksistaan **Zava UltraSmooth -sisämaalista** – peittävyydestä, kuivumisajasta ja vähäisistä VOC-päästöistä | 34,9 s |
| `zava-support-call.wav` | Tukipuhelu, joka koskee **Zava TitanLock -työkalukaappia** – vara-avaimia ja ylimääräisiä laatikon suojamattoja | 30,6 s |
| `zava-project-planning.wav` | Takapihan terassia suunnitteleva tee-se-itse-rakentaja käyttää **Zava EcoBoard -komposiittiterassilautoja** ja BrightBeam-valoja | 38,3 s |
| `zava-workshop-setup.wav` | Katsaus kokonaisvaltaiseen työpajaan, jossa käytetään **kaikkia viittä Zava-tuotetta** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Laaja katsaus autotalliremonttiin, jossa käytetään **kaikkia Zava-tuotteita** (pitkän äänitallenteen testausta varten, katso [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Huomautuksia

- Skripti suosii asennettua yhdysvaltainenglannin- tai David-ääntä; jos kumpaakaan ei ole saatavilla, se käyttää ensimmäistä asennettua ääntä tai puhesynteesimoottorin oletusääntä. Se asettaa puhenopeudeksi 160 sanaa minuutissa. Luodun äänitiedoston kesto ja käytetty ääni riippuvat alustasta ja asennetuista äänistä.
- Kaikissa tilanteissa viitataan tuotteisiin, jotka ovat peräisin [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->