# Fișiere audio demonstrative pentru Partea 9: transcrierea vocală Whisper

Aceste fișiere WAV folosesc `pyttsx3` sinteză vocală text-în-vorbire și au ca temă **produsele Zava pentru bricolaj** din demonstrația Creative Writer. Fișierele incluse în depozit au fost generate pe Windows folosind SAPI5.

## Generarea mostrelor

Instalați `pyttsx3` în mediul Python, apoi rulați generatorul din rădăcina depozitului:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generatorul omite fișierele existente care nu sunt goale. Pentru a regenera o mostră, mutați sau eliminați mai întâi fișierul WAV pe care doriți să-l înlocuiți. Fișierele WAV noi sunt ignorate de Git; cele șase mostre existente, urmărite deja, rămân urmărite.

## Fișiere demonstrative

| Fișier | Scenariu | Durata fișierului inclus în depozit |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Client care întreabă despre **Zava ProGrip Cordless Drill** - cuplu, autonomie a bateriei, cutie de transport | 23,4 sec |
| `zava-product-review.wav` | Client care face o recenzie a **Zava UltraSmooth Interior Paint** - acoperire, timp de uscare, conținut redus de COV | 34,9 sec |
| `zava-support-call.wav` | Apel de asistență despre **Zava TitanLock Tool Chest** - chei de înlocuire, căptușeli suplimentare pentru sertare | 30,6 sec |
| `zava-project-planning.wav` | Persoană pasionată de bricolaj care planifică o terasă în curte cu **Zava EcoBoard Composite Decking** și lumini BrightBeam | 38,3 sec |
| `zava-workshop-setup.wav` | Tur detaliat al unui atelier complet care folosește **toate cele cinci produse Zava** | 48,9 sec |
| `zava-full-project-walkthrough.wav` | Tur extins al renovării garajului folosind **toate produsele Zava** (pentru testarea cu audio de lungă durată, consultați [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sec |

## Note

- Scriptul preferă o voce instalată în engleză americană sau vocea David; dacă niciuna nu este disponibilă, folosește prima voce instalată sau vocea implicită a motorului. Setează viteza vorbirii la 160 de cuvinte pe minut. Durata generată și vocea depind de platformă și de vocile instalate.
- Toate scenariile fac referire la produse din [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->