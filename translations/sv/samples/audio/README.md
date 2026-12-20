# Exempelljudfiler för del 9: Whisper-rösttranskribering

Dessa WAV-filer använder `pyttsx3` text-till-tal och har tema kring **Zava DIY-produkter** från Creative Writer-demon. De incheckade filerna genererades i Windows med SAPI5.

## Generera exemplen

Installera `pyttsx3` i din Python-miljö och kör sedan generatorn från repositoryts rotkatalog:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generatorn hoppar över befintliga filer som inte är tomma. Om du vill generera om ett exempel flyttar eller tar du först bort den specifika WAV-fil som du vill ersätta. Nya WAV-filer ignoreras av Git; de sex befintliga spårade exemplen fortsätter att vara spårade.

## Exempelfiler

| Fil | Scenario | Incheckad längd |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Kund frågar om **Zava ProGrip Cordless Drill** - vridmoment, batteritid, bärväska | 23,4 sek |
| `zava-product-review.wav` | Kund som lämnar ett omdöme om **Zava UltraSmooth Interior Paint** - täckning, torktid, låg VOC-halt | 34,9 sek |
| `zava-support-call.wav` | Support­samtal om **Zava TitanLock Tool Chest** - ersättningsnycklar, extra lådinlägg | 30,6 sek |
| `zava-project-planning.wav` | Gör-det-självare planerar ett altandäck på bakgården med **Zava EcoBoard Composite Decking** och BrightBeam-lampor | 38,3 sek |
| `zava-workshop-setup.wav` | Genomgång av en komplett verkstad som använder **alla fem Zava-produkterna** | 48,9 sek |
| `zava-full-project-walkthrough.wav` | Utökad genomgång av en garagerenovering med **alla Zava-produkter** (för testning med långt ljud, se [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sek |

## Anteckningar

- Skriptet föredrar en installerad amerikansk engelska-röst eller David-röst; om ingen av dem finns tillgänglig används den första installerade rösten eller motorns standardröst. Talhastigheten ställs in på 160 ord per minut. Genererad längd och röst beror på plattformen och de installerade rösterna.
- Alla scenarier hänvisar till produkter från [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->