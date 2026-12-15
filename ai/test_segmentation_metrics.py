
import unittest
import numpy as np

from ai.segmentation_metrics import (
    calculate_iou,
    calculate_dice,
    evaluate_segmentation_masks
)


class TestSegmentationMetrics(unittest.TestCase):

    def test_perfect_prediction(self):
        actual = np.array([[0, 2], [1, 2]])
        predicted = np.array([[0, 2], [1, 2]])

        self.assertEqual(calculate_iou(actual, predicted), 1.0)
        self.assertEqual(calculate_dice(actual, predicted), 1.0)

    def test_partial_prediction(self):
        actual = np.array([[0, 1, 2], [0, 2, 2]])
        predicted = np.array([[0, 1, 2], [0, 1, 2]])

        self.assertAlmostEqual(calculate_iou(actual, predicted), 2 / 3)
        self.assertAlmostEqual(calculate_dice(actual, predicted), 0.8)

    def test_no_infection(self):
        actual = np.array([[0, 1], [1, 0]])
        predicted = np.array([[0, 1], [1, 0]])

        self.assertEqual(calculate_iou(actual, predicted), 1.0)
        self.assertEqual(calculate_dice(actual, predicted), 1.0)

    def test_completely_wrong_prediction(self):
        actual = np.array([[0, 2], [1, 0]])
        predicted = np.array([[0, 1], [1, 0]])

        self.assertEqual(calculate_iou(actual, predicted), 0.0)
        self.assertEqual(calculate_dice(actual, predicted), 0.0)

    def test_metrics_dictionary(self):
        mask = np.array([[0, 2], [1, 2]])

        result = evaluate_segmentation_masks(mask, mask)

        self.assertEqual(result["iou"], 1.0)
        self.assertEqual(result["dice_score"], 1.0)


if __name__ == "__main__":
    unittest.main()
