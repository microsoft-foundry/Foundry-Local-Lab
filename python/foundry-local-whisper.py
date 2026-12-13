"""
Whisper voice transcription with Foundry Local.

Transcribes a WAV file, or all Zava sample WAV files when no path is given.
Usage: python foundry-local-whisper.py [path-to-wav-file]
"""

import glob
import os
import sys
import tempfile
import time
import wave
from contextlib import contextmanager

from foundry_local_sdk import (
    AudioItem,
    AudioSession,
    Configuration,
    FoundryLocalManager,
    MessageItem,
    Request,
    RequestOptions,
    SpeechResultItem,
    TextItem,
)


@contextmanager
def audio_chunks(audio_path):
    with wave.open(audio_path, "rb") as source:
        chunk_frames = source.getframerate() * 30
        if source.getnframes() <= chunk_frames:
            yield [audio_path]
            return

        with tempfile.TemporaryDirectory(prefix="whisper-chunks-") as directory:
            paths = []
            while frames := source.readframes(chunk_frames):
                path = os.path.join(directory, f"chunk-{len(paths):04d}.wav")
                with wave.open(path, "wb") as chunk:
                    chunk.setparams(source.getparams())
                    chunk.writeframes(frames)
                paths.append(path)
            yield paths


def transcription_text(response):
    parts = []
    for item in response:
        if isinstance(item, (SpeechResultItem, TextItem)):
            parts.append(item.text)
        elif isinstance(item, MessageItem):
            parts.extend(part.text for part in item.parts if isinstance(part, TextItem))
    if not parts:
        raise RuntimeError("The audio response contained no transcription text items.")
    return "".join(parts)


def main():
    samples_dir = os.path.join(os.path.dirname(__file__), "..", "samples", "audio")
    if len(sys.argv) > 1:
        audio_files = [sys.argv[1]]
        if not os.path.isfile(audio_files[0]):
            raise SystemExit(f"Audio file not found: {audio_files[0]}")
    else:
        audio_files = sorted(glob.glob(os.path.join(samples_dir, "zava-*.wav")))
        if not audio_files:
            raise SystemExit(
                f"No WAV files found in {samples_dir}. "
                "Run 'python samples/audio/generate_samples.py' first."
            )

    alias = "whisper-medium"
    FoundryLocalManager.initialize(Configuration(app_name="foundry-local-whisper"))
    manager = FoundryLocalManager.instance
    model = None
    try:
        model = manager.catalog.get_model(alias)
        if model is None:
            raise RuntimeError(f"Model not found in catalog: {alias}")
        if not model.is_cached:
            print(f"Downloading model: {alias}...")
            model.download()
        model.load()
        print(f"Model ready: {model.id}")

        with AudioSession(model) as session:
            session.set_options(RequestOptions(additional_options={"language": "en"}))
            for audio_path in audio_files:
                print(f"{'=' * 60}\nFile: {os.path.basename(audio_path)}\n{'=' * 60}")
                start = time.time()
                parts = []
                with audio_chunks(audio_path) as chunks:
                    if len(chunks) > 1:
                        print(f"Transcribing {len(chunks)} audio chunks...")
                    for chunk in chunks:
                        with (
                            Request().add_item(AudioItem.from_uri(os.path.abspath(chunk))) as request,
                            session.process_request(request) as response,
                        ):
                            parts.append(transcription_text(response))
                text = " ".join(part.strip() for part in parts if part.strip())
                print(f"{text}\n({time.time() - start:.1f}s)\n")
        print(f"Done — transcribed {len(audio_files)} file(s).")
    finally:
        try:
            if model is not None and model.is_loaded:
                model.unload()
        finally:
            manager.close()


if __name__ == "__main__":
    main()
