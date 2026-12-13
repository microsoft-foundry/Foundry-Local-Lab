import importlib.util
import json
import sys
import unittest
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import Mock, patch

ORCHESTRATOR_PATH = (
    Path(__file__).resolve().parents[2]
    / "zava-creative-writer-local"
    / "src"
    / "api"
    / "orchestrator.py"
)


def load_orchestrator(editor_decisions):
    agents = ModuleType("agents")
    agents.__path__ = []
    researcher = SimpleNamespace(research=Mock(return_value={"web": []}))
    product = SimpleNamespace(find_products=Mock(return_value=[]))
    writer = SimpleNamespace(
        write=Mock(side_effect=lambda *args: iter(["draft"])),
        process=Mock(return_value={"article": "draft", "feedback": "feedback"}),
    )
    editor = SimpleNamespace(edit=Mock(side_effect=[
        {"decision": decision} for decision in editor_decisions
    ]))
    modules = {
        "agents": agents,
        "agents.researcher": SimpleNamespace(researcher=researcher),
        "agents.product": SimpleNamespace(product=product),
        "agents.writer": SimpleNamespace(writer=writer),
        "agents.editor": SimpleNamespace(editor=editor),
    }
    spec = importlib.util.spec_from_file_location("test_orchestrator", ORCHESTRATOR_PATH)
    module = importlib.util.module_from_spec(spec)
    with patch.dict(sys.modules, modules):
        spec.loader.exec_module(module)
    return module


class OrchestratorStreamTests(unittest.TestCase):
    def test_accepted_article_ends_with_separate_evaluation_records(self):
        orchestrator = load_orchestrator(["accept"])
        lines = list(orchestrator.create("research", "products", "assignment"))

        self.assertTrue(all(isinstance(line, str) and line.endswith("\n") for line in lines))
        events = [json.loads(line) for line in lines]
        self.assertEqual([event[0] for event in events[-3:]], ["researcher", "products", "writer"])

    def test_revision_events_are_json_lines_and_include_final_status(self):
        orchestrator = load_orchestrator(["revise", "revise", "accept"])
        lines = list(orchestrator.create("research", "products", "assignment"))

        self.assertTrue(all(isinstance(line, str) and line.endswith("\n") for line in lines))
        events = [json.loads(line) for line in lines]
        messages = [event for event in events if isinstance(event, dict)]
        revisions = [event for event in messages if event["message"].startswith("Sending editor feedback")]
        self.assertEqual(len(revisions), 2)
        self.assertEqual(sum(
            event["message"] == "Starting researcher agent task..."
            for event in messages
        ), 3)
        self.assertEqual(
            [event["data"]["decision"] for event in messages if event["type"] == "editor"],
            ["revise", "revise", "accept"],
        )
        self.assertEqual(sum(
            event["type"] == "writer" and event["data"].get("complete") is True
            for event in messages
        ), 3)

    def test_revision_handles_null_feedback(self):
        orchestrator = load_orchestrator(["revise", "accept"])
        orchestrator.editor.edit.side_effect = [
            {"decision": "revise", "researchFeedback": None, "editorFeedback": None},
            {"decision": "accept"},
        ]

        list(orchestrator.create("research", "products", "assignment"))

        self.assertEqual(orchestrator.researcher.research.call_args_list[1].args[1], "No Feedback")
        self.assertEqual(orchestrator.writer.write.call_args_list[1].args[-1], "No Feedback")


if __name__ == "__main__":
    unittest.main()
