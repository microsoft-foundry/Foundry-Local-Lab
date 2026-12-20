# Ukážkové zvukové súbory pre časť 9: Prepis hlasu pomocou Whisper

Tieto súbory WAV používajú `pyttsx3` syntézu reči a sú tematicky zamerané na **produkty Zava DIY** z ukážky Creative Writer. Súbory zahrnuté v repozitári boli vytvorené v systéme Windows pomocou SAPI5.

## Vygenerovanie ukážok

Nainštalujte `pyttsx3` vo svojom prostredí Pythonu a potom spustite generátor z koreňového adresára repozitára:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generátor preskočí existujúce neprázdne súbory. Ak chcete ukážku vygenerovať znova, najprv presuňte alebo odstráňte konkrétny súbor WAV, ktorý chcete nahradiť. Nové súbory WAV Git ignoruje; šesť existujúcich sledovaných ukážok zostane sledovaných.

## Ukážkové súbory

| Súbor | Scenár | Trvanie súboru v repozitári |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Zákazník sa pýta na **akumulátorovú vŕtačku Zava ProGrip** – krútiaci moment, výdrž batérie, prepravný kufrík | 23,4 s |
| `zava-product-review.wav` | Zákazník hodnotí **interiérovú farbu Zava UltraSmooth** – krycia schopnosť, čas schnutia, nízky obsah VOC | 34,9 s |
| `zava-support-call.wav` | Hovor na podporu týkajúci sa **skrinky na náradie Zava TitanLock** – náhradné kľúče, ďalšie podložky do zásuviek | 30,6 s |
| `zava-project-planning.wav` | Domáci majster plánuje terasu na dvore z **kompozitných terasových dosiek Zava EcoBoard** a svetiel BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Prehliadka kompletne vybavenej dielne s použitím **všetkých piatich produktov Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Rozšírená prehliadka rekonštruovanej garáže s použitím **všetkých produktov Zava** (pri testovaní dlhých nahrávok si pozrite [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Poznámky

- Skript uprednostňuje nainštalovaný hlas v americkej angličtine alebo hlas David; ak nie je dostupný ani jeden, použije prvý nainštalovaný hlas alebo predvolený hlas modulu. Rýchlosť reči nastaví na 160 slov za minútu. Trvanie vygenerovaného zvuku a použitý hlas závisia od platformy a nainštalovaných hlasov.
- Všetky scenáre sa týkajú produktov od [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->