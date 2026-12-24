import unittest
from unittest.mock import patch

from src.llm_wrapper import LLMWrapper


class PsychologyShortPromptTests(unittest.TestCase):
    def test_prompt_requires_consistent_roles_and_a_speaking_edit(self):
        llm = LLMWrapper.__new__(LLMWrapper)
        with patch.object(llm, "_call_gemini", return_value='{"title":"Test"}') as generate:
            result = llm.generate_psychology_stickman_script(
                "Everyday misunderstandings",
                research_context="A short neutral research summary.",
            )

        self.assertEqual(result, {"title": "Test"})
        prompt = generate.call_args.args[0]
        self.assertIn("do not give characters personal names", prompt.lower())
        self.assertIn("reread the narration as one story", prompt.lower())
        self.assertIn("timeline and cause-and-effect chain", prompt.lower())
        self.assertIn("before hearing or seeing it", prompt.lower())
        self.assertIn("complete grammatical sentences", prompt.lower())


if __name__ == "__main__":
    unittest.main()
