import unittest

from report import summarize


class ReportTest(unittest.TestCase):
    def test_average_uses_successful_runs(self):
        runs = [
            {"status": "ok", "seconds": 2},
            {"status": "error", "seconds": 100},
            {"status": "ok", "seconds": 4},
        ]

        self.assertEqual(
            summarize(runs),
            {"successful_runs": 2, "average_seconds": 3.0},
        )
