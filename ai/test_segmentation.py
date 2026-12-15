
import unittest
import numpy as np

from ai.segmentation import calculate_mask_coverage


class TestSegmentation(unittest.TestCase):

    def test_35_percent_infection(self):
        plant = np.ones((100, 100))
        infected = np.zeros((100, 100))
        infected[:35, :] = 1

        self.assertEqual(
            calculate_mask_coverage(plant, infected), 35.0
        )

    def test_healthy_plant(self):
        plant = np.ones((100, 100))
        infected = np.zeros((100, 100))

        self.assertEqual(
            calculate_mask_coverage(plant, infected), 0.0
        )

    def test_no_plant_detected(self):
        plant = np.zeros((100, 100))
        infected = np.zeros((100, 100))

        with self.assertRaises(ValueError):
            calculate_mask_coverage(plant, infected)

    def test_different_mask_sizes(self):
        plant = np.ones((100, 100))
        infected = np.ones((50, 50))

        with self.assertRaises(ValueError):
            calculate_mask_coverage(plant, infected)


if __name__ == "__main__":
    unittest.main()
