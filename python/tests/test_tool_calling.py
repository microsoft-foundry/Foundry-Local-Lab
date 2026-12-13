import contextlib
import io
import runpy
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch


class ToolCallingTests(unittest.TestCase):
    def test_displays_tool_result_before_final_answer(self):
        tool_call = SimpleNamespace(
            id="call_weather",
            function=SimpleNamespace(name="get_weather", arguments='{"city": "London"}'),
        )
        assistant = SimpleNamespace(tool_calls=[tool_call])
        responses = [
            SimpleNamespace(choices=[SimpleNamespace(message=assistant)]),
            SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content="18°C"))]),
        ]
        client = Mock()
        client.chat.completions.create.side_effect = responses
        model = Mock(id="test-model", is_cached=True, is_loaded=True)
        manager = Mock(urls=["http://127.0.0.1:1234"])
        manager.catalog.get_model.return_value = model
        manager_type = SimpleNamespace(initialize=Mock(), instance=manager)
        output = io.StringIO()
        sample = Path(__file__).resolve().parents[1] / "foundry-local-tool-calling.py"

        with (
            patch("foundry_local_sdk.FoundryLocalManager", manager_type),
            patch("openai.OpenAI", return_value=client),
            contextlib.redirect_stdout(output),
        ):
            runpy.run_path(str(sample))

        text = output.getvalue()
        self.assertIn('Tool result: {"city": "London", "temperature": "18\\u00b0C"', text)
        self.assertLess(text.index("Tool result:"), text.index("Final response:"))
        self.assertIn("18°C", text)

    def test_rejects_empty_direct_and_post_tool_answers_and_cleans_up(self):
        tool_call = SimpleNamespace(
            id="call_weather",
            function=SimpleNamespace(name="get_weather", arguments='{"city": "London"}'),
        )
        empty = SimpleNamespace(content="  ", tool_calls=[])
        for messages in ([empty], [SimpleNamespace(tool_calls=[tool_call]), empty]):
            with self.subTest(message_count=len(messages)):
                client = Mock()
                client.chat.completions.create.side_effect = [
                    SimpleNamespace(choices=[SimpleNamespace(message=message)])
                    for message in messages
                ]
                model = Mock(id="test-model", is_cached=True, is_loaded=True)
                manager = Mock(urls=["http://127.0.0.1:1234"])
                manager.catalog.get_model.return_value = model
                manager_type = SimpleNamespace(initialize=Mock(), instance=manager)
                sample = Path(__file__).resolve().parents[1] / "foundry-local-tool-calling.py"

                with (
                    patch("foundry_local_sdk.FoundryLocalManager", manager_type),
                    patch("openai.OpenAI", return_value=client),
                    contextlib.redirect_stdout(io.StringIO()),
                    self.assertRaisesRegex(RuntimeError, "no answer text"),
                ):
                    runpy.run_path(str(sample))

                client.close.assert_called_once()
                manager.stop_web_service.assert_called_once()
                model.unload.assert_called_once()
                manager.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
