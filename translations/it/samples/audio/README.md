# File audio di esempio per la Parte 9: trascrizione vocale con Whisper

Questi file WAV utilizzano `pyttsx3` la sintesi vocale e sono incentrati sui **prodotti Zava per il fai-da-te** della demo Creative Writer. I file inclusi nel repository sono stati generati su Windows utilizzando SAPI5.

## Genera gli esempi

Installa `pyttsx3` nel tuo ambiente Python, quindi esegui il generatore dalla directory radice del repository:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Il generatore salta i file esistenti non vuoti. Per rigenerare un esempio, sposta o rimuovi prima il file WAV specifico che vuoi sostituire. I nuovi file WAV vengono ignorati da Git; i sei esempi già tracciati continuano a esserlo.

## File di esempio

| File | Scenario | Durata dei file inclusi |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Cliente che chiede informazioni sul **Zava ProGrip Cordless Drill** - coppia, durata della batteria, valigetta | 23,4 s |
| `zava-product-review.wav` | Cliente che recensisce la **Zava UltraSmooth Interior Paint** - copertura, tempo di asciugatura, basso contenuto di COV | 34,9 s |
| `zava-support-call.wav` | Chiamata all'assistenza per il **Zava TitanLock Tool Chest** - chiavi di ricambio, rivestimenti aggiuntivi per i cassetti | 30,6 s |
| `zava-project-planning.wav` | Appassionato di fai-da-te che progetta una terrazza in giardino con **Zava EcoBoard Composite Decking** e luci BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Panoramica di un'officina completa che utilizza **tutti e cinque i prodotti Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Panoramica estesa della ristrutturazione di un garage con **tutti i prodotti Zava** (per i test con audio di lunga durata, consulta [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Note

- Lo script preferisce una voce installata in inglese statunitense o la voce David; se nessuna delle due è disponibile, utilizza la prima voce installata o quella predefinita del motore. Imposta la velocità di pronuncia a 160 parole al minuto. La durata generata e la voce dipendono dalla piattaforma e dalle voci installate.
- Tutti gli scenari fanno riferimento a prodotti di [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->