import importlib.util
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import MagicMock, patch


class WriterStreamTests(unittest.TestCase):
    def test_closing_generator_closes_response_stream(self):
        stream = MagicMock()
        stream.__enter__.return_value = stream
        stream.__iter__.return_value = iter([
            SimpleNamespace(choices=[SimpleNamespace(delta=SimpleNamespace(content="hello"))])
        ])
        client = MagicMock()
        client.chat.completions.create.return_value = stream
        config = SimpleNamespace(client=client, model_id="test-model")
        path = (Path(__file__).resolve().parents[2] /
                "zava-creative-writer-local" / "src" / "api" / "agents" / "writer" / "writer.py")
        spec = importlib.util.spec_from_file_location("test_writer", path)
        writer = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {"foundry_config": config}), patch.object(sys, "path", sys.path.copy()):
            spec.loader.exec_module(writer)

        result = writer.write("", {}, "", [], "Write an article")
        self.assertEqual(next(result), "hello")
        result.close()
        stream.__exit__.assert_called_once()


if __name__ == "__main__":
    unittest.main()
