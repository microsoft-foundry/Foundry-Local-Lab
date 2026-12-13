import contextlib
import importlib.util
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

GENERATOR_PATH = Path(__file__).resolve().parents[2] / "samples" / "audio" / "generate_samples.py"


def load_generator():
    spec = importlib.util.spec_from_file_location("audio_generator", GENERATOR_PATH)
    module = importlib.util.module_from_spec(spec)
    with patch.dict(sys.modules, {"pyttsx3": Mock()}):
        spec.loader.exec_module(module)
    return module


class AudioGeneratorTests(unittest.TestCase):
    def setUp(self):
        self.module = load_generator()
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.module.OUTPUT_DIR = self.directory.name
        self.module.SAMPLES = [{"filename": "test.wav", "description": "test", "text": "test"}]
        self.engine = Mock()
        self.module._make_engine = lambda: (self.engine, "test")

    def test_missing_or_empty_output_is_an_error(self):
        for create_empty in (False, True):
            with self.subTest(create_empty=create_empty):
                path = Path(self.directory.name) / "test.wav"
                if create_empty:
                    path.touch()
                with (
                    contextlib.redirect_stdout(io.StringIO()) as output,
                    self.assertRaisesRegex(RuntimeError, "not created or is empty"),
                ):
                    self.module.generate_wav_files()
                self.assertNotIn("Done!", output.getvalue())

    def test_engine_stops_when_synthesis_raises(self):
        self.engine.runAndWait.side_effect = RuntimeError("synthesis failed")
        with (
            contextlib.redirect_stdout(io.StringIO()),
            self.assertRaisesRegex(RuntimeError, "synthesis failed"),
        ):
            self.module.generate_wav_files()
        self.engine.stop.assert_called_once()

    def test_existing_files_are_counted_as_skipped(self):
        (Path(self.directory.name) / "test.wav").write_bytes(b"existing")
        with contextlib.redirect_stdout(io.StringIO()) as output:
            self.module.generate_wav_files()
        self.assertIn("Generated 0 sample WAV files; skipped 1 existing files.", output.getvalue())
        self.engine.save_to_file.assert_not_called()


if __name__ == "__main__":
    unittest.main()
