# Primjeri audiodatoteka za 9. dio: transkripcija govora Whisperom

Ove WAV datoteke koriste `pyttsx3` pretvorbu teksta u govor i tematski su povezane s **proizvodima za samostalne projekte marke Zava** iz demonstracije Creative Writer. Datoteke uključene u repozitorij generirane su u sustavu Windows pomoću SAPI5.

## Generiranje primjera

Instalirajte `pyttsx3` u svom okruženju Python, a zatim pokrenite generator iz korijena repozitorija:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generator preskače postojeće datoteke koje nisu prazne. Da biste ponovno generirali primjer, najprije premjestite ili uklonite određenu WAV datoteku koju želite zamijeniti. Nove WAV datoteke Git zanemaruje; šest postojećih praćenih primjera i dalje se prati.

## Datoteke s primjerima

| Datoteka | Scenarij | Trajanje uključene datoteke |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Kupac se raspituje o **akumulatorskoj bušilici Zava ProGrip** - okretnom momentu, trajanju baterije, kutiji za nošenje | 23,4 s |
| `zava-product-review.wav` | Kupac daje recenziju za **unutarnju boju Zava UltraSmooth** - pokrivenosti, vremenu sušenja, niskom udjelu VOC-a | 34,9 s |
| `zava-support-call.wav` | Poziv podršci o **ormariću za alat Zava TitanLock** - zamjenskim ključevima, dodatnim podlogama za ladice | 30,6 s |
| `zava-project-planning.wav` | Majstor „uradi sam” planira terasu u dvorištu koristeći **kompozitne daske za terasu Zava EcoBoard** i svjetla BrightBeam | 38,3 s |
| `zava-workshop-setup.wav` | Obilazak cijele radionice u kojoj se koriste **svih pet proizvoda marke Zava** | 48,9 s |
| `zava-full-project-walkthrough.wav` | Detaljan obilazak renoviranja garaže uz korištenje **svih proizvoda marke Zava** (za testiranje dugog audija pogledajte [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 s |

## Napomene

- Skripta daje prednost instaliranom glasu na američkom engleskom ili glasu David; ako nijedan nije dostupan, koristi prvi instalirani glas ili zadani glas mehanizma. Brzinu govora postavlja na 160 riječi u minuti. Trajanje generirane datoteke i glas ovise o platformi i instaliranim glasovima.
- Svi scenariji odnose se na proizvode iz [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->