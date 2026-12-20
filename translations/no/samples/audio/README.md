# Eksempellydfiler for del 9: Whisper-talegjenkjenning

Disse WAV-filene bruker `pyttsx3` tekst-til-tale og er tematisert rundt **Zava DIY-produkter** fra Creative Writer-demoen. De innsjekkede filene ble generert på Windows ved hjelp av SAPI5.

## Generer eksemplene

Installer `pyttsx3` i Python-miljøet ditt, og kjør deretter generatoren fra rotmappen til repositoriet:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generatoren hopper over eksisterende filer som ikke er tomme. Hvis du vil regenerere et eksempel, må du først flytte eller fjerne den bestemte WAV-filen du vil erstatte. Nye WAV-filer ignoreres av Git; de seks eksisterende sporede eksempelfilene forblir sporet.

## Eksempelfiler

| Fil | Scenario | Varighet for innsjekket fil |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Kunde spør om **Zava ProGrip Cordless Drill** – dreiemoment, batterilevetid, bæreveske | 23,4 sek |
| `zava-product-review.wav` | Kunde gir en vurdering av **Zava UltraSmooth Interior Paint** – dekkevne, tørketid, lavt VOC-innhold | 34,9 sek |
| `zava-support-call.wav` | Støttesamtale om **Zava TitanLock Tool Chest** – nye nøkler, ekstra skuffeinnlegg | 30,6 sek |
| `zava-project-planning.wav` | Gjør-det-selv-entusiast planlegger en terrasse i hagen med **Zava EcoBoard Composite Decking** og BrightBeam-lys | 38,3 sek |
| `zava-workshop-setup.wav` | Gjennomgang av et komplett verksted med **alle fem Zava-produktene** | 48,9 sek |
| `zava-full-project-walkthrough.wav` | Utvidet gjennomgang av en garasjeoppussing med **alle Zava-produktene** (for testing av lange lydfiler, se [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sek |

## Merknader

- Skriptet foretrekker en installert amerikansk engelsk stemme eller David-stemmen. Hvis ingen av dem er tilgjengelige, bruker det den første installerte stemmen eller motorens standardstemme. Det setter taletempoet til 160 ord per minutt. Generert varighet og stemme avhenger av plattformen og de installerte stemmene.
- Alle scenarioene viser til produkter fra [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->