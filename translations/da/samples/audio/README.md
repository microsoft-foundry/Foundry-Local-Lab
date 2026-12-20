# Eksempellydfiler til del 9: Whisper-stemmegenkendelse

Disse WAV-filer bruger `pyttsx3` tekst-til-tale og er tematiseret omkring **Zava DIY-produkter** fra Creative Writer-demoen. De indtjekkede filer blev genereret på Windows med SAPI5.

## Generér eksemplerne

Installér `pyttsx3` i dit Python-miljø, og kør derefter generatoren fra roden af repository'et:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generatoren springer eksisterende filer, der ikke er tomme, over. Hvis du vil generere en prøve igen, skal du først flytte eller fjerne den specifikke WAV-fil, du vil erstatte. Nye WAV-filer ignoreres af Git; de seks eksisterende sporede prøver forbliver sporede.

## Eksempelfiler

| Fil | Scenarie | Varighed for indtjekket fil |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Kunde, der spørger til **Zava ProGrip Cordless Drill** – drejningsmoment, batterilevetid, bæretaske | 23,4 sek. |
| `zava-product-review.wav` | Kunde, der anmelder **Zava UltraSmooth Interior Paint** – dækkeevne, tørretid, lavt VOC-indhold | 34,9 sek. |
| `zava-support-call.wav` | Supportopkald om **Zava TitanLock Tool Chest** – ekstranøgler, ekstra skuffeindlæg | 30,6 sek. |
| `zava-project-planning.wav` | Gør-det-selv-entusiast, der planlægger en terrasse i baghaven med **Zava EcoBoard Composite Decking** og BrightBeam-lys | 38,3 sek. |
| `zava-workshop-setup.wav` | Gennemgang af et komplet værksted med **alle fem Zava-produkter** | 48,9 sek. |
| `zava-full-project-walkthrough.wav` | Udvidet gennemgang af en garage-renovering med **alle Zava-produkter** (se [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sek. |

## Bemærkninger

- Scriptet foretrækker en installeret amerikansk-engelsk stemme eller stemmen David; hvis ingen af dem er tilgængelige, bruger det den første installerede stemme eller motorens standardstemme. Taletempoet indstilles til 160 ord i minuttet. Den genererede varighed og stemme afhænger af platformen og de installerede stemmer.
- Alle scenarier henviser til produkter fra [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->