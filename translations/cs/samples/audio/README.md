# Ukázkové zvukové soubory pro část 9: přepis řeči pomocí Whisperu

Tyto soubory WAV používají `pyttsx3` syntézu řeči a jsou tematicky zaměřené na **produkty Zava pro kutily** z ukázky Creative Writer. Soubory zahrnuté v repozitáři byly vygenerovány ve Windows pomocí SAPI5.

## Generování ukázkových souborů

Nainstalujte `pyttsx3` ve svém prostředí Pythonu a poté spusťte generátor z kořene repozitáře:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generátor přeskakuje existující neprázdné soubory. Chcete-li ukázku vygenerovat znovu, nejprve přesuňte nebo odstraňte konkrétní soubor WAV, který chcete nahradit. Nové soubory WAV jsou Gitem ignorovány; šest existujících sledovaných ukázek zůstává sledováno.

## Ukázkové soubory

| Soubor | Scénář | Délka souboru v repozitáři |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Dotaz zákazníka na **Zava ProGrip Cordless Drill** – točivý moment, výdrž baterie, přepravní kufřík | 23,4 s |
| `zava-product-review.wav` | Hodnocení produktu zákazníkem: **Zava UltraSmooth Interior Paint** – kryvost, doba schnutí, nízký obsah těkavých organických látek | 34,9 s |
| `zava-support-call.wav` | Hovor na podporu týkající se produktu **Zava TitanLock Tool Chest** – náhradní klíče, přídavné vložky do zásuvek | 30,6 s |
| `zava-project-planning.wav` | Kutil plánující stavbu zahradní terasy s produktem **Zava EcoBoard Composite Decking** a světly BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Prohlídka kompletní dílny s využitím **všech pěti produktů Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Prodloužená prohlídka renovace garáže s využitím **všech produktů Zava** (pro testování dlouhého audia viz [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Poznámky

- Skript upřednostňuje nainstalovaný hlas v americké angličtině nebo hlas David; pokud není k dispozici ani jeden, použije první nainstalovaný hlas nebo výchozí hlas modulu. Rychlost řeči nastavuje na 160 slov za minutu. Délka vygenerovaných souborů a použitý hlas závisí na platformě a nainstalovaných hlasech.
- Všechny scénáře odkazují na produkty z [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->