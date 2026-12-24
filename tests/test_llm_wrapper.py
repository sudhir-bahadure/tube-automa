import unittest
from unittest.mock import patch

from src.llm_wrapper import LLMWrapper


class PsychologyShortPromptTests(unittest.TestCase):
    def test_prompt_requires_consistent_roles_and_a_speaking_edit(self):
        llm = LLMWrapper.__new__(LLMWrapper)
        with patch.object(
            llm,
            "_call_gemini",
            side_effect=[
                '{"title":"Test"}',
                '{"approved":true,"critical_issues":[]}',
            ],
        ) as generate:
            result = llm.generate_psychology_stickman_script(
                "Everyday misunderstandings",
                research_context="A short neutral research summary.",
            )

        self.assertEqual(result, {"title": "Everyday misunderstandings"})
        prompt = generate.call_args_list[0].args[0]
        review_prompt = generate.call_args_list[1].args[0]
        self.assertIn("do not give characters personal names", prompt.lower())
        self.assertIn("reread the narration as one story", prompt.lower())
        self.assertIn("timeline and cause-and-effect chain", prompt.lower())
        self.assertIn("before hearing or seeing it", prompt.lower())
        self.assertIn("complete grammatical sentences", prompt.lower())
        self.assertIn("review this draft for marrow psychology", review_prompt.lower())
        self.assertIn("only evidence provided", review_prompt.lower())
        self.assertIn("abstract metaphor", review_prompt.lower())
        self.assertIn("psychology topic", review_prompt.lower())

    def test_editorial_review_rejects_critical_issues(self):
        llm = LLMWrapper.__new__(LLMWrapper)
        draft = {"title": "A sample", "scenes": []}
        response = '{"approved":false,"critical_issues":["The event order is contradictory."]}'
        with patch.object(llm, "_call_gemini", return_value=response):
            with self.assertRaisesRegex(ValueError, "event order is contradictory"):
                llm._review_psychology_script(draft, "A sample", "A source abstract.", True)

    def test_editorial_review_fails_closed_on_invalid_response(self):
        llm = LLMWrapper.__new__(LLMWrapper)
        with patch.object(llm, "_call_gemini", return_value='{"approved":"yes"}'):
            with self.assertRaisesRegex(ValueError, "invalid result"):
                llm._review_psychology_script({"title": "A sample"}, "A sample", "", True)


if __name__ == "__main__":
    unittest.main()
