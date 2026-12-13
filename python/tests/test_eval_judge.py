import importlib.util
import unittest
from pathlib import Path
from unittest.mock import Mock

path = Path(__file__).resolve().parents[1] / "foundry-local-eval.py"
spec = importlib.util.spec_from_file_location("foundry_local_eval", path)
evaluation = importlib.util.module_from_spec(spec)
spec.loader.exec_module(evaluation)


class JudgeTests(unittest.TestCase):
    def judge(self, content):
        client = Mock()
        client.chat.completions.create.return_value.choices = [
            Mock(message=Mock(content=content))
        ]
        return evaluation.llm_judge(client, "model", "question", "response")

    def test_accepts_object_and_bare_score(self):
        self.assertEqual(self.judge('{"score": 4, "reasoning": "Good"}'),
                         {"score": 4, "reasoning": "Good"})
        self.assertEqual(self.judge("4"),
                         {"score": 4, "reasoning": "Judge returned a score without reasoning."})
        self.assertEqual(self.judge("**Score:** 4\n**Reasoning:** Good"),
                         {"score": 4, "reasoning": "Non-JSON judge response: **Score:** 4\n**Reasoning:** Good"})
        self.assertEqual(self.judge("4\nGood answer."),
                         {"score": 4, "reasoning": "Non-JSON judge response: 4\nGood answer."})

    def test_rejects_invalid_judge_outputs(self):
        for content in ("not JSON", "Score: 2; score: 4", "null", "true", "[]", "6",
                        '{"score": "4"}', '{"score": 4, "reasoning": null}'):
            with self.subTest(content=content), self.assertRaises(ValueError):
                self.judge(content)


if __name__ == "__main__":
    unittest.main()
