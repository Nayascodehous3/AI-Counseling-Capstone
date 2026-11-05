
import unittest

from COSC490_Project5.agents import CBTAgent, ACTAgent


class TestCBTAgent(unittest.TestCase):

    def setUp(self):
        self.agent = CBTAgent()

    def test_valid_message(self):
        result = self.agent.respond(
            "I am worried about my exam."
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["agent"], "CBT Agent")
        self.assertIn("exercise", result)
        self.assertGreater(
            len(result["exercise"]["steps"]), 0
        )

    def test_empty_message(self):
        result = self.agent.respond("")

        self.assertEqual(result["status"], "error")

    def test_invalid_input_type(self):
        result = self.agent.respond(None)

        self.assertEqual(result["status"], "error")


class TestACTAgent(unittest.TestCase):

    def setUp(self):
        self.agent = ACTAgent()

    def test_valid_message(self):
        result = self.agent.respond(
            "I feel nervous about my project."
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["agent"], "ACT Agent")
        self.assertIn("exercise", result)
        self.assertGreater(
            len(result["exercise"]["steps"]), 0
        )

    def test_empty_message(self):
        result = self.agent.respond("   ")

        self.assertEqual(result["status"], "error")

    def test_invalid_input_type(self):
        result = self.agent.respond(None)

        self.assertEqual(result["status"], "error")


if __name__ == "__main__":
    unittest.main(verbosity=2)
