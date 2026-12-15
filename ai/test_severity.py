
import unittest

from ai.severity import (
    calculate_severity,
    estimate_affected_percentage
)


class TestSeverity(unittest.TestCase):

    def test_severity_stages(self):
        self.assertEqual(calculate_severity(0), "healthy")
        self.assertEqual(calculate_severity(5), "early")
        self.assertEqual(calculate_severity(20), "mild")
        self.assertEqual(calculate_severity(50), "moderate")
        self.assertEqual(calculate_severity(80), "severe")

    def test_percentage_calculation(self):
        result = estimate_affected_percentage(350, 1000)
        self.assertEqual(result, 35.0)

    def test_invalid_percentage(self):
        with self.assertRaises(ValueError):
            calculate_severity(120)

    def test_invalid_plant_area(self):
        with self.assertRaises(ValueError):
            estimate_affected_percentage(10, 0)


if __name__ == "__main__":
    unittest.main()
