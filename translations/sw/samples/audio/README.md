# Faili za sampuli za sauti za Sehemu ya 9: unukuzi wa sauti ya Whisper

Faili hizi za WAV hutumia `pyttsx3` usanisi wa matini kuwa usemi na zina mada zinazohusu **bidhaa za DIY za Zava** kutoka kwenye onyesho la Creative Writer. Faili zilizojumuishwa kwenye hazina zilitengenezwa kwenye Windows kwa kutumia SAPI5.

## Tengeneza sampuli

Sakinisha `pyttsx3` katika mazingira yako ya Python, kisha endesha jenereta kutoka kwenye mzizi wa hazina:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

Jenereta huruka faili zilizopo zisizo tupu. Ili kutengeneza upya sampuli, kwanza hamisha au uondoe faili mahususi ya WAV unayotaka kubadilisha. Faili mpya za WAV hazifuatiliwi na Git; sampuli sita zilizopo na kufuatiliwa zinaendelea kufuatiliwa.

## Faili za sampuli

| Faili | Hali | Muda wa faili zilizojumuishwa kwenye hazina |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Mteja akiuliza kuhusu **Zava ProGrip Cordless Drill** - torati, muda wa matumizi ya betri, kasha la kubebea | sekunde 23.4 |
| `zava-product-review.wav` | Mteja akitoa tathmini ya **Zava UltraSmooth Interior Paint** - uwezo wa kufunika, muda wa kukauka, kiwango cha chini cha VOC | sekunde 34.9 |
| `zava-support-call.wav` | Simu ya usaidizi kuhusu **Zava TitanLock Tool Chest** - funguo za kubadilisha, vitambaa vya ziada vya kuweka kwenye droo | sekunde 30.6 |
| `zava-project-planning.wav` | Mpenda DIY anayepanga kujenga sitaha ya nyuma ya nyumba kwa kutumia **Zava EcoBoard Composite Decking** na taa za BrightBeam | sekunde 38.3 |
| `zava-workshop-setup.wav` | Mwongozo wa kina wa karakana nzima ukitumia **bidhaa zote tano za Zava** | sekunde 48.9 |
| `zava-full-project-walkthrough.wav` | Mwongozo mpana wa ukarabati wa karakana ukitumia **bidhaa zote za Zava** (kwa majaribio ya sauti ndefu, angalia [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | sekunde 251.8 |

## Maelezo

- Hati hupendelea sauti iliyosakinishwa ya Kiingereza cha Marekani au ya David; ikiwa hakuna mojawapo, hutumia sauti ya kwanza iliyosakinishwa au sauti chaguomsingi ya injini. Huweka kasi ya usemi kuwa maneno 160 kwa dakika. Muda na sauti ya matokeo hutegemea jukwaa na sauti zilizosakinishwa.
- Hali zote zinarejelea bidhaa kutoka [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->