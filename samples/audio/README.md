# Sample audio files for Part 9: Whisper voice transcription

These WAV files use `pyttsx3` text-to-speech and are themed around **Zava DIY products** from the Creative Writer demo. The checked-in files were generated on Windows using SAPI5.

## Generate the samples

Install `pyttsx3` in your Python environment, then run the generator from the repository root:

```powershell
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

```bash
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

The generator skips existing nonempty files. To regenerate a sample, first move or remove the specific WAV file you want to replace. New WAV files are ignored by Git; the six existing tracked samples remain tracked.

## Sample files

| File | Scenario | Checked-in duration |
|------|----------|----------|
| `zava-customer-inquiry.wav` | Customer asking about the **Zava ProGrip Cordless Drill** - torque, battery life, carrying case | 23.4 sec |
| `zava-product-review.wav` | Customer reviewing the **Zava UltraSmooth Interior Paint** - coverage, drying time, low VOC | 34.9 sec |
| `zava-support-call.wav` | Support call about the **Zava TitanLock Tool Chest** - replacement keys, extra drawer liners | 30.6 sec |
| `zava-project-planning.wav` | DIYer planning a backyard deck with **Zava EcoBoard Composite Decking** and BrightBeam lights | 38.3 sec |
| `zava-workshop-setup.wav` | Walkthrough of a complete workshop using **all five Zava products** | 48.9 sec |
| `zava-full-project-walkthrough.wav` | Extended garage renovation walkthrough using **all Zava products** (for long-audio testing, see [Foundry-Local#517](https://github.com/microsoft/Foundry-Local/issues/517)) | 251.8 sec |

## Notes

- The script prefers an installed US English or David voice; if neither is available, it uses the first installed voice or the engine default. It sets the speech rate to 160 words per minute. Generated duration and voice depend on the platform and installed voices.
- All scenarios reference products from [`zava-creative-writer-local/src/api/agents/writer/products.json`](../../zava-creative-writer-local/src/api/agents/writer/products.json).
