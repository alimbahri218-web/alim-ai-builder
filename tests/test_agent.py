import unittest

from main import INSTRUCTIONS, agent


class AgentConfigTest(unittest.TestCase):
    def test_agent_identity(self) -> None:
        self.assertEqual(agent.name, "alim-ai-builder")
        self.assertEqual(agent.model, "mistral-large-latest")

    def test_instructions_cover_required_rules(self) -> None:
        required_phrases = [
            "satu file HTML saja",
            "dark mode",
            "Responsif",
            "kode lengkap",
            "bahasa Indonesia santai",
            "revisi",
        ]
        for phrase in required_phrases:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, INSTRUCTIONS)


if __name__ == "__main__":
    unittest.main()
