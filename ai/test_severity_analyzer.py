
import unittest
import numpy as np

from ai.severity_analyzer import analyze_severity


class TestSeverityAnalyzer(unittest.TestCase):

    def test_healthy_plant(self):
        mask = np.ones((100, 100), dtype=np.uint8)

        result = analyze_severity(mask)

        self.assertEqual(result["affected_percentage"], 0.0)
        self.assertEqual(result["severity_stage"], "healthy")

    def test_moderate_infection(self):
        mask = np.ones((100, 100), dtype=np.uint8)
        mask[:40, :] = 2

        result = analyze_severity(mask)

        self.assertEqual(result["affected_percentage"], 40.0)
        self.assertEqual(result["severity_stage"], "moderate")

    def test_invalid_mask(self):
        mask = np.ones((100, 100, 3))

        with self.assertRaises(ValueError):
            analyze_severity(mask)


if __name__ == "__main__":
    unittest.main()
