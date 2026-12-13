import json
import sys
import types
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src" / "api"))
config = types.ModuleType("foundry_config")
config.client = types.SimpleNamespace(chat=types.SimpleNamespace(completions=types.SimpleNamespace()))
config.model_id = "test"
config.close = lambda: None
sys.modules["foundry_config"] = config

import main
from agents.editor import editor
from fastapi.testclient import TestClient


def response(content):
    return types.SimpleNamespace(choices=[types.SimpleNamespace(
        message=types.SimpleNamespace(content=content)
    )])


class EditorTests(unittest.TestCase):
    def test_decisions(self):
        create = lambda **kwargs: response(content)
        with patch.object(config.client.chat.completions, "create", create, create=True):
            for content in ('{"decision":"accept"}', '```json\n{"decision":"REVISE"}\n```'):
                with self.subTest(content=content):
                    self.assertIn(editor.edit("article", "feedback")["decision"].lower(), ("accept", "revise"))
            for content in (None, "", "not json", "null", "[]", "{}", '{"decision":null}',
                            '{"decision":1}', '{"decision":"unknown"}', '{"decision":"revise later"}'):
                with self.subTest(content=content), self.assertRaisesRegex(ValueError, "Invalid editor response"):
                    editor.edit("article", "feedback")

    def test_http_stream_reports_initial_and_revision_editor_errors(self):
        with patch("orchestrator.researcher.research", return_value={}), \
             patch("orchestrator.product.find_products", return_value=[]), \
             patch("orchestrator.writer.write", return_value=iter(["article"])), \
             patch("orchestrator.writer.process", return_value={"article": "article", "feedback": ""}), \
             patch.object(config.client.chat.completions, "create", create=True) as completion:
            for replies in ([response("invalid")], [response('{"decision":"revise"}'), response("{}")]):
                with self.subTest(replies=replies):
                    completion.side_effect = replies
                    with patch("orchestrator.writer.write", side_effect=lambda *args: iter(["article"])):
                        result = TestClient(main.app).post("/api/article", json={
                            "research": "r", "products": "p", "assignment": "a"
                        })
                    self.assertEqual(result.status_code, 200)
                    events = [json.loads(line) for line in result.text.splitlines()]
                    self.assertEqual(events[-1]["type"], "error")
                    self.assertIn("Invalid editor response", events[-1]["data"]["error"])
                    self.assertFalse(any(isinstance(event, list) and event[0] == "writer" for event in events))


if __name__ == "__main__":
    unittest.main()
