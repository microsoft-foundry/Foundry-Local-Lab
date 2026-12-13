![Foundry Local](https://www.foundrylocal.ai/logos/foundry-local-logo-color.svg)

# Part 9: Voice Transcription with Whisper and Foundry Local

> **Goal:** Use a local Whisper model to turn an audio recording into text, then compare the transcript with what was said.

## Overview

In the earlier labs, you sent text to a chat model. Here, you will use a speech-to-text model instead: it takes a recording and returns the words it recognises.

The Python, JavaScript, and C# examples load `whisper-medium` through Foundry Local and transcribe files on your device. The first run may need an internet connection to download the SDK dependencies and model.

---

## Learning Objectives

By the end of this lab, you can:

- Explain the difference between chat generation and speech-to-text.
- Prepare an audio model and run a transcription sample in your chosen language.
- Compare a transcript with its source and identify recognition mistakes.
- Describe the different long-audio approaches used by the samples.

---

## Prerequisites

Complete [Part 2: Foundry Local SDK Deep Dive](part2-foundry-local-sdk.md) and [Part 3: SDKs and APIs](part3-sdk-and-apis.md). Choose one language track and ensure your device has sufficient disk space for the model.

| Track | Runtime | Sample |
|-------|---------|--------|
| Python | Python 3.11–3.14 for the workshop requirements | `python/foundry-local-whisper.py` |
| JavaScript | Node.js 22 or later | `javascript/foundry-local-whisper.mjs` |
| C# | .NET 10 SDK | `csharp/WhisperTranscription.cs` |

> **Note:** Model availability, download size, and compatible hardware can vary. The examples request the `whisper-medium` alias; the SDK selects an available variant. The C# sample also discovers and, if needed, registers execution providers.

---

## How Transcription Works

Think of the model as a listener taking notes. A recording enters the speech model, which produces a text transcript. Unlike the chat samples, this task does not start with a user message for a conversational model.

```text
WAV file → prepare local Whisper model → transcribe → compare the text
```

The samples create an audio item from the file path and send it to a native `AudioSession`. All three request English transcription. C# consumes streamed speech segments internally, then prints the completed transcript for each file or chunk.

| Step | Python sample | JavaScript sample | C# sample |
|------|---------------|-------------------|-----------|
| Select a model | `manager.catalog.get_model()` | `catalog.getModel()` | `catalog.GetModelAsync()` |
| Prepare it | `model.download()` and `model.load()` | `model.download()` and `model.load()` | `model.DownloadAsync()` and `model.LoadAsync()` |
| Transcribe | `AudioSession.process_request()` | `session.processRequest()` | `AudioSession.ProcessStreamingRequestAsync()` |
| Read text | `transcription_text(response)` extracts text from response items | Find the `speechResult` item and read `result.text` | The sample joins `SpeechSegmentItem.Text` values |

> **Note:** [Microsoft Learn audio guidance](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio) demonstrates native audio sessions and audio items. The Python sample also handles text inside `MessageItem` responses.

---

## Exercise 1 - Prepare Audio

You can use a short WAV recording of your own or generate the workshop's six Zava recordings. The generator uses `pyttsx3` and an installed system text-to-speech voice; its documented Windows setup uses SAPI5. Generated voice and audio characteristics depend on the machine.

From the repository root, create a Python environment and generate the files. If you already have a suitable WAV file, you can skip this step.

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

> **Troubleshooting:** A working system speech engine and voice are required. If generation fails, use your own short PCM WAV file instead. Existing nonempty sample files are skipped by the generator.

The files are written to `samples/audio/`:

| File | Scenario |
|------|----------|
| `zava-customer-inquiry.wav` | A question about a cordless drill |
| `zava-product-review.wav` | A review of interior paint |
| `zava-support-call.wav` | A support request about a tool chest |
| `zava-project-planning.wav` | Planning a decking project |
| `zava-workshop-setup.wav` | Describing a workshop |
| `zava-full-project-walkthrough.wav` | A longer renovation walkthrough |

The expected words are in `samples/audio/generate_samples.py`. Keep them handy so you can check what the model heard.

### Understand your WAV file

A WAV file is a container for audio. **PCM** is one way to store uncompressed sound inside it. The **sample rate** is the number of sound measurements per second: 16 kHz means 16,000 measurements each second. **Mono** means one audio channel.

For a starting recording, try a short, clearly spoken, 16 kHz, mono, 16-bit PCM WAV. This is a practical test input, not a guarantee of compatibility or accuracy. The samples do not explicitly resample your input. Python reads PCM WAV files using the standard `wave` module. JavaScript and C# read the WAV's RIFF chunks to locate its format and audio data, including when extra chunks are present.

You can inspect a PCM WAV's properties using Python's standard `wave` module. From the repository root, replace the example path with your file if needed:

```bash
python -c "import wave; w = wave.open('samples/audio/zava-customer-inquiry.wav', 'rb'); print('channels:', w.getnchannels(), 'rate:', w.getframerate(), 'Hz; sample width:', w.getsampwidth(), 'bytes; duration:', round(w.getnframes() / w.getframerate(), 1), 'seconds'); w.close()"
```

The same command works in PowerShell; keep the forward slashes inside the Python string. A 16-bit sample has a width of two bytes. This check reports basic properties; it does not guarantee that the model will accept or accurately transcribe the audio. If `wave` cannot open your recording, export a compatible PCM WAV and try again.

---

## Exercise 2 - Run a Sample

Each sample accepts one file path. With no path, it looks for all `zava-*.wav` files in `samples/audio/`. Start with a short recording so that you can check the result before trying a longer one.

### Python

Install the requirements in your chosen Python environment, then run the sample from the repository root:

```bash
python -m pip install -r python/requirements.txt
python python/foundry-local-whisper.py samples/audio/zava-customer-inquiry.wav
```

In PowerShell, the equivalent paths use backslashes:

```powershell
python -m pip install -r python\requirements.txt
python python\foundry-local-whisper.py samples\audio\zava-customer-inquiry.wav
```

The program downloads the model if it is not cached, loads it, prints the recognised text, and closes its audio session. For files longer than 30 seconds, it creates temporary PCM WAV chunks and joins their transcripts. It cleans up the temporary directory when the chunk context exits, and unloads the model and closes the manager in a `finally` block.

### JavaScript

Install the dependencies from the JavaScript directory, then run the sample from the repository root:

```bash
cd javascript
npm install
cd ..
node javascript/foundry-local-whisper.mjs samples/audio/zava-customer-inquiry.wav
```

For PowerShell, use the same commands with `javascript\foundry-local-whisper.mjs` and `samples\audio\zava-customer-inquiry.wav` in the final command.

The sample creates an `AudioSession`, sets the request language to `"en"`, and prints the `speechResult` item's text. It disposes the session and manager and unloads the model in `finally`; it doesn't start a web service.

### C#

Run the existing project from the repository root. `whisper` selects this exercise in the project's command router:

```bash
dotnet run --project csharp -- whisper samples/audio/zava-customer-inquiry.wav
```

The equivalent PowerShell path is:

```powershell
dotnet run --project csharp -- whisper samples\audio\zava-customer-inquiry.wav
```

The sample creates a native `AudioSession`, sets the language to `"en"` through `RequestOptions`, and enables streaming. It collects `SpeechSegmentItem` text before printing the transcript. The session is disposed and the model unloaded after successful processing.

> **Troubleshooting:** If the model is missing from the catalog or cannot load, check your device, runtime, disk space, and Foundry Local installation. The first model download can take several minutes.

---

## Exercise 3 - Trace the Code

Now follow the recording from model selection to transcript. The snippets below are excerpts from the existing samples, not standalone programs; run the files in Exercise 2 to include their setup and cleanup.

### Start with a model

In Python, the alias is the friendly name used to find the model in the catalog:

```python
alias = "whisper-medium"
model = manager.catalog.get_model(alias)
```

The complete sample checks for a missing model, downloads it if necessary, and loads it. That preparation makes the model available to an audio session.

### Add a request

The Python sample represents a recording or chunk as an audio item. This excerpt uses a selected `audio_path`:

```python
audio_item = AudioItem.from_uri(os.path.abspath(audio_path))
with Request().add_item(audio_item) as request:
    # Process the request as shown below.
    pass
```

`AudioItem.from_uri()` identifies the file to transcribe. The full sample creates and closes the request in a context manager, as shown next.

### Process the request

The session owns the transcription operation. The `audio_chunks()` context manager yields the original path for a short file or temporary chunk paths for a longer one; request and response context managers release their resources after use:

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

The session options request English transcription. The helper reads WAV frames with `wave` and cleans up its temporary directory when the context exits, including on an exception. The sample's `transcription_text()` helper joins text from `SpeechResultItem` and `TextItem` responses, as well as `TextItem` parts inside a `MessageItem`. It raises an error if no transcription text items are returned.

### Compare the JavaScript session

The JavaScript sample uses a native session too. This excerpt assumes `AudioSession`, `Request`, and `Item` are imported and the model is already loaded:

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

The `audioPath` points to the original short WAV or one of the temporary chunks for a longer recording. The full sample creates one session and reuses it for each file or chunk.

### Compare the C# session

The C# sample uses a native session too, but requests streaming results. Its helper collects each segment into a transcript rather than printing segments as they arrive. This excerpt assumes the session has already been created and streaming enabled:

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

The full helper returns `transcript.ToString()`. Disposing the response items, final response, and session releases their resources.

---

## Exercise 4 - Compare Short and Long Recordings

First compare the short transcript with the text in the generator. Pay particular attention to product names, numbers, and technical terms. Model output may vary, so a plausible transcript is not necessarily a correct one.

In a Windows x64 check with JavaScript SDK 2.5.0, a short recording produced text but misrecognised product names; no audio duration was returned. The sample's printed elapsed time is processing time, not the recording's duration.

Then try a longer recording and note how the implementations differ:

| Track | Long-audio approach in the repository |
|-------|---------------------------------------|
| Python | Uses `wave` to read PCM WAV frames, writes temporary chunks for files longer than 30 seconds, and joins their transcripts. |
| JavaScript | Finds the format and data chunks in a PCM WAV, writes temporary chunks for files longer than 30 seconds, and joins their transcripts. |
| C# | Finds the format and data chunks in a PCM WAV and uses temporary 30-second chunks before joining the results. |

> **Important:** Chunking doesn't guarantee a complete transcript. In a Windows x64 test, the Python and JavaScript `whisper-medium` samples reached the end of the long recording but omitted substantial passages within it. A 15-second comparison recovered more of that recording but missed more words in two others. Review the entire transcript against the source, not just its start and end. Results can vary by model and device.

The JavaScript and C# chunkers support uncompressed PCM WAV files with 8-, 16-, 24- or 32-bit samples; they reject malformed or unsupported formats. Compressed audio, MP3, and M4A are not established as supported by these repository samples. All three samples clean up temporary chunk files after processing, including when transcription fails. Use only recordings you are authorised to process.

### Try the batch examples

Once a short file works, run your chosen sample **without a file argument** from the repository root. It discovers every `zava-*.wav` file, including the longer walkthrough if present:

```bash
# Choose one track:
python python/foundry-local-whisper.py
node javascript/foundry-local-whisper.mjs
dotnet run --project csharp -- whisper
```

In PowerShell, use `python python\foundry-local-whisper.py` or `node javascript\foundry-local-whisper.mjs`; the C# command is the same. These commands may take considerable time: run only the track you want to explore.

### Compare what you heard

1. Pick a short sample and locate its `text` in `samples/audio/generate_samples.py`. Read the original while listening to the recording.
2. Compare the transcript with that text. Note one product name, number, or technical term the model recognised correctly and one it missed. If there are no mistakes, try a different recording.
3. If you have another language track configured, run the **same WAV** with it and compare omissions and wording. Differences can come from the request path or model variant; this is an observation exercise, not a parity test.
4. Optionally transcribe `zava-full-project-walkthrough.wav` explicitly. Watch for chunk messages in your chosen track, then check the start, an apparent boundary, and the end against the original. Stop and investigate if processing fails; successful output does not prove complete coverage.

> **Tip:** A chunk is a short section of a recording. All three samples split long audio at fixed 30-second boundaries, not at sentence boundaries, so words or context near a split may be lost or altered.

### Questions to consider

1. Which words did the model mishear, and how might you check them?
2. What information could be lost when a sentence crosses a chunk boundary?
3. Why might a transcript need human review before it is shared?

---

## Exercise 5 - Experiment and Troubleshoot

Try a small change to your input and observe the result. A quiet room, clear speech, and a short recording make it easier to tell whether the pipeline is working.

1. **Record a short sentence:** Save a PCM WAV using your usual recording tool, inspect its properties as in Exercise 1, and pass its path to one sample. Compare the transcript with your sentence.
2. **Change the subject:** Try a different Zava sample or your own authorised recording. Check whether names and numbers are recognised reliably.
3. **Use the text in a chat task:** After reviewing the transcript for errors, paste a short portion into a chat sample from Part 3 and ask for a summary. Compare the summary with the transcript; it can introduce additional mistakes.

If a result is not what you expected, use the symptom to narrow down the next step:

| Symptom | What to check |
|---------|---------------|
| File not found or no samples | Run from the repository root, check the path and extension, or generate the sample WAVs in Exercise 1. |
| Model download or load fails | Check connectivity for the initial download, available disk space, runtime version, and device support. The C# output also reports execution-provider setup status. |
| WAV cannot be read or chunked | Inspect its format and duration; export an uncompressed PCM WAV and try again. |
| Empty or inaccurate transcript | Try a short, clear English recording, check the language setting, and compare with the original. Python reports an error if its response contains no transcription text items. |
| Long output appears incomplete | Compare the entire transcript with the source. Try shorter recordings or manually prepared shorter segments, then review those results too; shorter segments aren't guaranteed to be complete. |

---

## Key Takeaways

You have moved from a text prompt to an audio input while keeping inference local. The catalog still helps find and load a model, but transcription uses audio-specific APIs.

The repository examples use different audio request paths and long-file handling. Compare their results rather than assuming equivalent accuracy or coverage.

| Concept | What to remember |
|---------|------------------|
| Model preparation | Select, download if needed, and load `whisper-medium`. |
| Language | All three samples request English. Always review the output. |
| Audio handling | All three chunk longer PCM WAVs; Python uses `wave`, while JavaScript and C# locate the RIFF format and data chunks. |
| Verification | Long-audio parity and transcription accuracy have not been established. |

---

## Resources

- [Microsoft Learn: Transcribe audio files with Foundry Local](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-transcribe-audio)
- [Microsoft Learn: Integrate with inference SDKs](https://learn.microsoft.com/en-us/azure/foundry-local/how-to/how-to-integrate-with-inference-sdks)
- [Foundry Local Python SDK](https://github.com/microsoft/Foundry-Local/tree/main/sdk/python)
- [OpenAI Whisper](https://github.com/openai/whisper)

---

## Next Step

Continue to [Part 10: Using Custom or Hugging Face Models](part10-custom-models.md) to explore how to bring a different model into Foundry Local.
