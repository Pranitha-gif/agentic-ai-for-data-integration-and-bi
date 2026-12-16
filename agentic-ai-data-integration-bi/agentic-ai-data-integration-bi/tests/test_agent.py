import unittest
from pathlib import Path

from agent.core import DataAgent

DATA = Path(__file__).parent.parent / "data"


class AgentTest(unittest.TestCase):
    def setUp(self):
        self.agent = DataAgent(DATA)

    def test_bad_rows_rejected(self):
        self.agent.integrate()
        self.assertEqual(len(self.agent.issues), 2)

    def test_total(self):
        _, _, rows = self.agent.ask("total revenue")[0]
        self.assertEqual(rows[0], (8, 270500.0))

    def test_unknown_question(self):
        self.assertEqual(self.agent.ask("weather today"), [])


if __name__ == "__main__":
    unittest.main()
