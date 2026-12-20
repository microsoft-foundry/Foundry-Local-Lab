![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 9: Voice Transcription wit Whisper and Foundry Local

> **Goal:** Use local Whisper model turn audio recording to text, then compare wetin transcript talk wit wetin dem really talk.

## Overview

For di labs wey come before, you send text go chat model. For here, you go use speech-to-text model instead: e dey take recording and return di words wey e recognize.

Di Python, JavaScript, and C# examples dey load `whisper-medium` am through Foundry Local and transcribe files for your device. Di first time fit need internet connection to download SDK dependencies and model.

---

## Learning Objectives

By di time you finish dis lab, you go fit:

- Explain di difference between chat generation and speech-to-text.
- Prepare audio model and run transcription sample for language wey you choose.
- Compare transcript wit wetin dem originally talk and identify recognition mistakes.
- Describe di different ways wey di samples use for long audio.

---

## Prerequisites

Complete [Part 2: Foundry Local SDK Deep Dive](part2-foundry-local-sdk.md) and [Part 3: SDKs and APIs](part3-sdk-and-apis.md). Choose one language track and make sure say your device get enough disk space for di model.

| Track | Runtime | Sample |
|-------|---------|--------|
| Python | Python 3.11–3.14 for di workshop requirements | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 or later | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Note:** Model availability, download size, and compatible hardware fit vary. Di examples dey request di `whisper-medium` alias; di SDK go choose one available version. Di C# sample dey also find and, if e need am, register execution providers.

---

## How Transcription Dey Work

Think of di model as person wey dey listen and take notes. Recording enter speech model, wey produce text transcript. Unlike chat samples, dis task no start wit user message for conversational model.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

Di samples dey create audio item from di file path and send am go native `AudioSession`. All three dey request English transcription. C# dey use streamed speech segments internally, then e print di completed transcript for each file or chunk.

| Step | Python sample | JavaScript sample | C# sample |
|------|---------------|-------------------|-----------|
| Choose model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Prepare am | `model.download()` and `model.load()` | `model.download()` and `model.load()` | `model.DownloadAsync()` and `model.LoadAsync()` |
| Transcribe | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Read text | `transcription_text(response)` dey extract text from response items | Find di `speechResult` item and read `result.text` | Di sample dey join `SpeechSegmentItem.Text` values |

> **Note:** [Microsoft Learn audio guidance](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) dey show native audio sessions and audio items. Di Python sample dey also handle text wey dey inside `MessageItem` responses.

---

## Exercise 1 - Prepare Audio

You fit use short WAV recording wey you make or generate di workshop six Zava recordings. Di generator dey use `pyttsx3` and system text-to-speech voice wey don install; di documented Windows setup dey use SAPI5. Di voice and audio characteristics wey e generate depend on di machine.

From repository root, create Python environment and generate di files. If you don already get suitable WAV file, you fit skip dis step.

**Windows PowerShell:**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyttsx3
python samples\audio\generate_samples.py
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install pyttsx3
python samples/audio/generate_samples.py
```

> **Troubleshooting:** You need working system speech engine and voice. If generation fail, use your own short PCM WAV file instead. Di generator dey skip sample files wey already get content.

Dem dey write di files inside `samples/audio/`:

| File | Scenario |
|------|----------|
| `zava-customer-inquiry.wav` | Question about cordless drill |
| `zava-product-review.wav` | Review of interior paint |
| `zava-support-call.wav` | Support request about tool chest |
| `zava-project-planning.wav` | Plan for decking project |
| `zava-workshop-setup.wav` | Description of workshop |
| `zava-full-project-walkthrough.wav` | Longer renovation walkthrough |

Di words wey dem expect dey inside `samples/audio/generate_samples.py`. Keep dem near you so you fit check wetin di model hear.

### Understand your WAV file

WAV file na container for audio. **PCM** na one way to store sound wey no compress inside am. Di **sample rate** na how many sound measurements dey happen every second: 16 kHz mean say 16,000 measurements each second. **Mono** mean say na one audio channel.

For recording wey you dey start with, try short, clear speech, 16 kHz, mono, 16-bit PCM WAV. Dis na practical test input, e no guarantee compatibility or accuracy. Di samples no dey explicitly resample your input. Python dey read PCM WAV files using standard `wave` module. JavaScript and C# dey read di WAV RIFF chunks to find im format and audio data, even when extra chunks dey inside.

You fit use Python standard `wave` module check properties of PCM WAV. From repository root, change di example path to your file if you need am:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

Di same command dey work for PowerShell; keep di forward slashes inside Python string. 16-bit sample get width of two bytes. Dis check dey report basic properties; e no guarantee say model go accept or accurately transcribe di audio. If `wave` no fit open your recording, export compatible PCM WAV and try again.

---

## Exercise 2 - Run Sample

Each sample dey accept one file path. If you no provide path, e go look for all `zava-*.wav` files inside `samples/audio/`. Start wit short recording so you fit check di result before you try longer one.

### Python

Install di requirements inside Python environment wey you choose, then run di sample from repository root:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

For PowerShell, di matching paths dey use backslashes:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

Di program dey download di model if e never cache am, load am, print di text wey e recognize, and close im audio session. For files wey long pass 30 seconds, e dey create temporary PCM WAV chunks and join their transcripts. E dey clean up di temporary directory when di chunk context end, and unload di model and close di manager inside `finally` block.

### JavaScript

Install di dependencies from JavaScript directory, then run di sample from repository root:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

For PowerShell, use di same commands wit `javascript\foundry-local-whisper.mjs` and `samples\audio\zava-customer-inquiry.wav` for di final command.

Di sample dey create an `AudioSession`, set di request language to `"en"`, and print di `speechResult` item text. E dey dispose di session and manager and unload di model inside `finally`; e no dey start web service.

### C#

Run di existing project from repository root. `whisper` dey choose dis exercise for di project command router:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

Di matching PowerShell path na:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

Di sample dey create native `AudioSession`, set di language to `"en"` through `RequestOptions`, and turn streaming on. E dey collect `SpeechSegmentItem` text before e print di transcript. E go dispose di session and unload di model after e process everything successfully.

> **Troubleshooting:** If di model no dey for catalog or e no fit load, check your device, runtime, disk space, and Foundry Local installation. Di first model download fit take several minutes.

---

## Exercise 3 - Trace di Code

Now follow di recording from model selection go reach transcript. Di snippets below na extracts from di existing samples, no be standalone programs; run di files for Exercise 2 to include their setup and cleanup.

### Start wit model

For Python, di alias na di easy-to-remember name wey dem use find di model for catalog:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

Di full sample dey check whether model dey missing, download am if e need am, and load am. Dis preparation dey make di model available to audio session.

### Add request

Di Python sample dey represent recording or chunk as audio item. Dis excerpt dey use selected `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` dey identify di file wey dem need to transcribe. Di full sample dey create and close di request inside context manager, as di next part dey show.

### Process di request

Di session dey handle di transcription operation. Di `audio_chunks()` context manager dey provide original path for short file or temporary chunk paths for longer one; request and response context managers dey release their resources after use:

```python
with AudioSession(model) as session:
    session.set_options(RequestOptions(additional_options={"language": "en"}))
    parts = []
    with audio_chunks(audio_path) as chunks:
        for chunk in chunks:
            with (
                Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                session.process_request(request) as response,
            ):
                parts.append(transcription_text(response))
    text = " ".join(part.strip() for part in parts if part.strip())
print(text)
```

Di session options dey request English transcription. Di helper dey read WAV frames with `wave` and dey clean up im temporary directory when di context end, even if error happen. Di sample `transcription_text()` helper dey join text from `SpeechResultItem` and `TextItem` responses, plus `TextItem` parts wey dey inside one `MessageItem`. E dey raise error if dem no return any transcription text items.

### Compare di JavaScript session

Di JavaScript sample dey use native session too. Dis excerpt dey assume say `AudioSession`, `Request`, and `Item` don import and di model don load:

```javascript
const session = new AudioSession(model);
try {
  const request = new Request()
    .addItem(Item.audioFromUri(audioPath))
    .setOptions({ additionalOptions: { language: "en" } });
  const response = await session.processRequest(request);
  const result = response.output.find(item => item.type === "speechResult");
  if (!result) throw new Error("Audio session returned no transcription.");
  console.log(result.text);
} finally {
  session.dispose();
}
```

Di `audioPath` dey point to original short WAV or one of di temporary chunks for longer recording. Di full sample dey create one session and reuse am for each file or chunk.

### Compare di C# session

Di C# sample dey use native session too, but e dey request streaming results. Im helper dey collect each segment inside transcript instead of printing segments as dem dey arrive. Dis excerpt dey assume say dem don create di session and turn streaming on:

```csharp
using var request = new Request();
request.AddItem(new AudioItem(audioPath));
await using var response = audioSession.ProcessStreamingRequestAsync(request);
var transcript = new System.Text.StringBuilder();
await foreach (var item in response)
{
    using (item)
    {
        if (item is SpeechSegmentItem segment)
            transcript.Append(segment.Text);
    }
}
using var finalResponse = await response.FinalResponse;
```

Di full helper dey return `transcript.ToString()`. Disposing di response items, final response, and session dey release their resources.

---

## Exercise 4 - Compare Short and Long Recordings

First compare di short transcript wit text wey dey inside generator. Pay special attention to product names, numbers, and technical terms. Model output fit vary, so transcript wey look reasonable no mean say e correct.

For Windows x64 check wit JavaScript SDK 2.5.0, short recording produce text but e recognize product names wrongly; e no return audio duration. Di elapsed time wey sample print na processing time, no be recording duration.

Then try longer recording and note di differences between di implementations:

| Track | Long-audio approach for di repository |
|-------|---------------------------------------|
| Python | E dey use `wave` to read PCM WAV frames, write temporary chunks for files wey long pass 30 seconds, and join their transcripts. |
| JavaScript | E dey find format and data chunks inside PCM WAV, write temporary chunks for files wey long pass 30 seconds, and join their transcripts. |
| C# | E dey find format and data chunks inside PCM WAV and use temporary 30-second chunks before e join di results. |

> **Important:** Chunking no guarantee say transcript go complete. For Windows x64 test, di Python and JavaScript `whisper-medium` samples reach di end of di long recording but dem leave out plenty parts inside am. Di 15-second comparison recover more of dat recording but miss more words for two other recordings. Check di whole transcript against di source, no be only di beginning and end. Results fit vary according to model and device.

Di JavaScript and C# chunkers dey support uncompressed PCM WAV files wit 8-, 16-, 24- or 32-bit samples; dem dey reject formats wey no valid or dem no support. Dis repository samples no establish say dem support compressed audio, MP3, or M4A. All three samples dey clean up temporary chunk files after processing, even if transcription fail. Use only recordings wey you get permission to process.

### Try di batch examples

Once short file dey work, run di sample wey you choose **without file argument** from repository root. E dey find every `zava-*.wav` file, including di longer walkthrough if e dey there:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

For PowerShell, use `python python\foundry-local-whisper.py` or `node javascript\foundry-local-whisper.mjs`; di C# command na di same. Dis commands fit take plenty time: run only di track wey you wan explore.

### Compare am wit wetin you hear

1. Choose short sample and find im `text` inside `samples/audio/generate_samples.py`. Read di original while you dey listen to di recording.
2. Compare transcript am wit dat text. Note one product name, number, or technical term wey model recognize correct and one wey e miss. If no mistake dey, try another recording.
3. If you get another language track wey you don configure, run the **same WAV** wit am and compare wetin e leave out and how e word am. Difference fit come from the request path or model variant; na observation exercise be dis, e no be parity test.
4. If you like, transcribe `zava-full-project-walkthrough.wav` am directly. Watch for chunk messages for the track wey you choose, then check the beginning, one place wey look like boundary, and the end against the original. Stop and investigate if processing fail; successful output no prove say e cover everything.

> **Tip:** Chunk na small part of recording. All three samples split long audio for fixed 30-second boundaries, no be sentence boundaries, so dem fit lose or change words or context near a split.

### Questions to think about

1. Which words the model hear wrong, and how you fit check dem?
2. Wetin fit lost when sentence cross chunk boundary?
3. Why transcript fit need person to review am before dem share am?

---

## Exercise 5 - Experiment and Troubleshoot

Try small change to your input and observe wetin happen. Quiet room, clear speech, and short recording make am easier to tell whether the pipeline dey work.

1. **Record one short sentence:** Save PCM WAV with your usual recording tool, check the properties as you do for Exercise 1, then give one sample the file path. Compare the transcript wit your sentence.
2. **Change the subject:** Try another Zava sample or your own recording wey you get permission to use. Check whether e dey recognize names and numbers well.
3. **Use the text for chat task:** After you don check the transcript for errors, paste small part into chat sample from Part 3 and ask for summary. Compare the summary wit the transcript; e fit add more mistakes.

If result no be wetin you expect, use the symptom to narrow down wetin to try next:

| Symptom | Wetin to check |
|---------|---------------|
| File no dey or no samples | Run am from repository root, check the path and extension, or generate the sample WAVs for Exercise 1. |
| Model download or load fail | Check connection for the first download, available disk space, runtime version, and device support. The C# # output still dey report setup status for execution provider. |
| WAV no fit read or split into chunks | Check the format and duration; export an uncompressed PCM WAV and try again. |
| Transcript empty or no accurate | Try short, clear English recording, check the language setting, and compare am wit the original. Python go report error if the response no get transcription text items. |
| Long output look like e no complete | Compare the full transcript wit the source. Try shorter recordings or shorter segments wey you prepare by hand, then check those results too; shorter segments no guarantee say dem complete. |

---

## Main Things to Remember

You don move from text prompt to audio input while inference still dey happen on your own device. The catalog still dey help you find and load model, but transcription dey use APIs wey dem design for audio.

The repository examples use different audio request paths and ways to handle long files. Compare their results instead of assuming say dem get the same accuracy or coverage.

| Concept | Wetin to remember |
|---------|------------------|
| Model preparation | Choose am, download am if needed, and load am `whisper-medium`. |
| Language | All three samples request English. Always check the output. |
| Audio handling | All three split longer PCM WAVs into chunks; Python dey use `wave`, while JavaScript and C# find the RIFF format and data chunks. |
| Verification | Dem never establish parity for long audio or transcription accuracy. |

---

## Resources

- [Microsoft Learn: Transcribe audio files with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrate with inference SDKs](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Next Step

Continue go [Part 10: Using Custom or Hugging Face Models](part10-custom-models.md) to explore how to bring another model into Foundry Local.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->