# Pavyzdiniai garso failai, skirti 9 daliai: „Whisper“ balso transkripcija

Šiuose WAV failuose naudojama `pyttsx3` teksto į kalbą sintezė, o jų tematika susijusi su **„Zava“ savadarbiais gaminiais** iš „Creative Writer“ demonstracinės versijos. Į repozitoriją įtraukti failai sugeneruoti sistemoje „Windows“, naudojant SAPI5.

## Pavyzdžių generavimas

Įdiekite `pyttsx3` savo „Python“ aplinkoje, tada paleiskite generatorių iš repozitorijos šakninio katalogo:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Generatorius praleidžia esamus netuščius failus. Norėdami sugeneruoti pavyzdį iš naujo, pirmiausia perkelkite arba pašalinkite konkretų WAV failą, kurį norite pakeisti. Nauji WAV failai „Git“ sistemoje ignoruojami; šeši esami sekami pavyzdžiai ir toliau bus sekami.

## Pavyzdiniai failai

| Failas | Scenarijus | Įtraukto failo trukmė |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Klientas teiraujasi apie **„Zava ProGrip Cordless Drill“** – sukimo momentą, akumuliatoriaus veikimo trukmę, nešiojimo dėklą | 23,4 sek. |
| `zava-product-review.wav` | Klientas vertina **„Zava UltraSmooth Interior Paint“** – dengiamumą, džiūvimo laiką, mažą lakiųjų organinių junginių kiekį | 34,9 sek. |
| `zava-support-call.wav` | Skambutis į klientų aptarnavimo tarnybą dėl **„Zava TitanLock Tool Chest“** – pakaitinių raktų, papildomų stalčių įdėklų | 30,6 sek. |
| `zava-project-planning.wav` | Savadarbio meistro planuojama kiemo terasa iš **„Zava EcoBoard Composite Decking“** ir „BrightBeam“ šviestuvų | 38,3 sek. |
| `zava-workshop-setup.wav` | Išsami ekskursija po dirbtuves, kuriose naudojami **visi penki „Zava“ produktai** | 48,9 sek. |
| `zava-full-project-walkthrough.wav` | Išsami garažo renovacijos apžvalga, kurioje naudojami **visi „Zava“ produktai** (ilgų garso įrašų bandymams žr. [„Foundry-Local“#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251,8 sek. |

## Pastabos

- Pirmenybė teikiama įdiegtam JAV anglų kalbos balsui arba „David“ balsui; jei nė vieno jų nėra, naudojamas pirmasis įdiegtas balsas arba numatytasis sintezės variklio balsas. Kalbos tempas nustatomas į 160 žodžių per minutę. Sugeneruoto failo trukmė ir balsas priklauso nuo platformos ir įdiegtų balsų.
- Visuose scenarijuose minimi produktai iš [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->