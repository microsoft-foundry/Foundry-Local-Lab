# Mintahangfájlok a 9. részhez: Whisper-hangátírás

Ezek a WAV-fájlok `pyttsx3` szövegfelolvasást használnak, és a témájuk **a Zava barkácstermékei** a Creative Writer demóból. A verziókövetésben tárolt fájlok Windows rendszeren, SAPI5 használatával készültek.

## Minták létrehozása

Telepítse a `pyttsx3` csomagot a Python-környezetébe, majd futtassa a generátort a tároló gyökérkönyvtárából:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

A generátor kihagyja a már létező, nem üres fájlokat. Egy minta újragenerálásához először helyezze át vagy törölje a lecserélni kívánt WAV-fájlt. Az új WAV-fájlokat a Git figyelmen kívül hagyja; a hat meglévő, verziókövetésben tárolt minta továbbra is nyomon követett marad.

## Mintafájlok

| Fájl | Forgatókönyv | Verziókövetésben tárolt időtartam |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Az ügyfél a következő termékről érdeklődik: **Zava ProGrip akkumulátoros fúró** - nyomaték, akkumulátor-üzemidő, hordtáska | 23,4 mp |
| `zava-product-review.wav` | Az ügyfél a következő termékről ír értékelést: **Zava UltraSmooth beltéri festék** - fedőképesség, száradási idő, alacsony VOC-tartalom | 34,9 mp |
| `zava-support-call.wav` | Ügyfélszolgálati hívás a következő termékről: **Zava TitanLock szerszámosláda** - cserekulcsok, extra fiókbetétek | 30,6 mp |
| `zava-project-planning.wav` | Egy barkácsoló hátsó kerti teraszt tervez a következővel: **Zava EcoBoard kompozit teraszburkolat** és BrightBeam lámpák | 38,3 mp |
| `zava-workshop-setup.wav` | Egy teljes műhely bemutatása, amelyben a következőket használják: **mind az öt Zava-termék** | 48,9 mp |
| `zava-full-project-walkthrough.wav` | Részletes garázsfelújítási bemutató a következők használatával: **az összes Zava-termék** (hosszú hanganyagok teszteléséhez lásd: [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 mp |

## Megjegyzések

- A szkript előnyben részesíti a telepített amerikai angol vagy David hangot; ha egyik sem érhető el, az első telepített hangot vagy a motor alapértelmezett hangját használja. A beszédsebességet percenként 160 szóra állítja. A generált hanganyag időtartama és a használt hang a platformtól és a telepített hangoktól függ.
- Minden forgatókönyv a következőből származó termékekre hivatkozik: [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->