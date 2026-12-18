import unittest
from pathlib import Path
from analyze import summarize


class TestAnalyzer(unittest.TestCase):
    def test_sample(self):
        result = summarize(Path(__file__).parent / "sample.csv")
        self.assertEqual(result["rpm"]["samples"], 5)
        self.assertEqual(result["rpm"]["min"], 600)
        self.assertEqual(result["rpm"]["max"], 1450)
        self.assertAlmostEqual(result["battery_v"]["mean"], 13.78)


if __name__ == "__main__":
    unittest.main()
