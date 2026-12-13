import importlib.util
import tempfile
import unittest
import wave
from pathlib import Path
from unittest.mock import Mock

from foundry_local_sdk import MessageItem, SpeechResultItem, TextItem

path = Path(__file__).resolve().parents[1] / "foundry-local-whisper.py"
spec = importlib.util.spec_from_file_location("foundry_local_whisper", path)
whisper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(whisper)


class TranscriptionTextTests(unittest.TestCase):
    def test_extracts_supported_response_items(self):
        speech = Mock(spec=SpeechResultItem)
        speech.text = "Hello"
        text = Mock(spec=TextItem)
        text.text = " world"
        message = Mock(spec=MessageItem)
        message.parts = [text]

        self.assertEqual(whisper.transcription_text([speech, message]), "Hello world")

    def test_rejects_response_without_text_items(self):
        with self.assertRaisesRegex(RuntimeError, "no transcription text items"):
            whisper.transcription_text([object()])


class AudioChunkTests(unittest.TestCase):
    def test_long_wav_is_split_and_temporary_files_are_removed(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "long.wav"
            with wave.open(str(source), "wb") as wav:
                wav.setparams((1, 2, 10, 0, "NONE", "not compressed"))
                wav.writeframes(b"\0\0" * 310)

            with whisper.audio_chunks(str(source)) as chunks:
                self.assertEqual(len(chunks), 2)
                counts = []
                for path in chunks:
                    with wave.open(path, "rb") as wav:
                        counts.append(wav.getnframes())
                self.assertEqual(counts, [300, 10])
            self.assertTrue(all(not Path(path).exists() for path in chunks))

    def test_short_wav_uses_original_file(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "short.wav"
            with wave.open(str(source), "wb") as wav:
                wav.setparams((1, 2, 10, 0, "NONE", "not compressed"))
                wav.writeframes(b"\0\0" * 10)

            with whisper.audio_chunks(str(source)) as chunks:
                self.assertEqual(chunks, [str(source)])
            self.assertTrue(source.exists())


if __name__ == "__main__":
    unittest.main()
