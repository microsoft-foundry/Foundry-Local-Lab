# Sample audio file for Part 9: Whisper voice transcription

Dis WAV file dem use `pyttsx3` text-to-speech, and dem get theme wey relate to **Zava DIY products** from the Creative Writer demo. Dem generate the files wey dey inside on Windows with SAPI5.

## Generate the samples

Install `pyttsx3` for your Python environment, then run the generator from the repository root:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

The generator no dey change files wey don already exist and get content. To generate one sample again, first move or remove the particular WAV file wey you wan replace. Git dey ignore new WAV files; the six existing tracked samples still dey tracked.

## Sample files

| File | Scenario | Duration of the files wey dey inside |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Customer wey dey ask about the **Zava ProGrip Cordless Drill** - torque, battery life, carrying case | 23.4 seconds |
| `zava-product-review.wav` | Customer wey dey review the **Zava UltraSmooth Interior Paint** - coverage, drying time, low VOC | 34.9 seconds |
| `zava-support-call.wav` | Support call about the **Zava TitanLock Tool Chest** - replacement keys, extra drawer liners | 30.6 seconds |
| `zava-project-planning.wav` | DIY person wey dey plan backyard deck with **Zava EcoBoard Composite Decking** and BrightBeam lights | 38.3 seconds |
| `zava-workshop-setup.wav` | Walkthrough of complete workshop wey use **all five Zava products** | 48.9 seconds |
| `zava-full-project-walkthrough.wav` | Longer walkthrough of garage renovation wey use **all Zava products** (for long-audio testing, check [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 seconds |

## Notes

- The script dey prefer US English or David voice wey don install; if none of dem dey available, e go use the first voice wey don install or the engine default. E dey set speech rate to 160 words per minute. The platform and voices wey don install dey determine the generated duration and voice.
- All the scenarios dey refer to products from [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../../../zava-creative-writer-local/src/api/agents/writer/products.json).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->