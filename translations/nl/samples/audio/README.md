# Voorbeeld-audiobestanden voor Part 9: Whisper-spraaktranscriptie

Deze WAV-bestanden gebruiken `pyttsx3` tekst-naar-spraak en zijn gethematiseerd rond **Zava DIY-producten** uit de Creative Writer-demo. De bestanden in de repository zijn gegenereerd op Windows met SAPI5.

## De voorbeelden genereren

Installeer `pyttsx3` in je Python-omgeving en voer de generator vervolgens uit vanuit de hoofdmap van de repository:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

De generator slaat bestaande niet-lege bestanden over. Als je een voorbeeld opnieuw wilt genereren, verplaats of verwijder dan eerst het specifieke WAV-bestand dat je wilt vervangen. Nieuwe WAV-bestanden worden door Git genegeerd; de zes bestaande bijgehouden voorbeelden blijven bijgehouden.

## Voorbeeldbestanden

| Bestand | Scenario | Duur van bijgehouden bestand |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Klant vraagt naar de **Zava ProGrip Cordless Drill** - koppel, batterijduur, draagkoffer | 23,4 sec |
| `zava-product-review.wav` | Klant geeft een beoordeling van de **Zava UltraSmooth Interior Paint** - dekking, droogtijd, laag VOC-gehalte | 34,9 sec |
| `zava-support-call.wav` | Supportgesprek over de **Zava TitanLock Tool Chest** - vervangende sleutels, extra ladebekleding | 30,6 sec |
| `zava-project-planning.wav` | Doe-het-zelver plant een terras in de achtertuin met **Zava EcoBoard Composite Decking** en BrightBeam-lampen | 38,3 sec |
| `zava-workshop-setup.wav` | Rondleiding door een volledig uitgeruste werkplaats met **alle vijf Zava-producten** | 48,9 sec |
| `zava-full-project-walkthrough.wav` | Uitgebreide rondleiding door een garagerenovatie met **alle Zava-producten** (voor tests met lange audio, zie [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sec |

## Opmerkingen

- Het script geeft de voorkeur aan een geïnstalleerde Amerikaanse Engelse stem of de stem David; als geen van beide beschikbaar is, gebruikt het de eerste geïnstalleerde stem of de standaardstem van de engine. De spreeksnelheid wordt ingesteld op 160 woorden per minuut. De gegenereerde duur en stem zijn afhankelijk van het platform en de geïnstalleerde stemmen.
- Alle scenario's verwijzen naar producten van [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->