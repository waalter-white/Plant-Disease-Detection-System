
import numpy as np


def _get_infected_masks(actual_mask, predicted_mask, infected_class=2):
    """Convert segmentation masks into infected-area binary masks."""

    actual_mask = np.asarray(actual_mask)
    predicted_mask = np.asarray(predicted_mask)

    if actual_mask.shape != predicted_mask.shape:
        raise ValueError(
            "Actual and predicted masks must have the same shape."
        )

    if actual_mask.size == 0:
        raise ValueError("Segmentation masks cannot be empty.")

    if not np.all(np.isfinite(actual_mask)) or not np.all(
        np.isfinite(predicted_mask)
    ):
        raise ValueError("Masks must contain finite values.")

    actual_infected = actual_mask == infected_class
    predicted_infected = predicted_mask == infected_class

    return actual_infected, predicted_infected


def calculate_iou(actual_mask, predicted_mask, infected_class=2):
    """Calculate Intersection over Union for infected areas."""

    actual, predicted = _get_infected_masks(
        actual_mask, predicted_mask, infected_class
    )

    intersection = np.count_nonzero(actual & predicted)
    union = np.count_nonzero(actual | predicted)

    if union == 0:
        return 1.0

    return float(intersection / union)


def calculate_dice(actual_mask, predicted_mask, infected_class=2):
    """Calculate Dice score for infected areas."""

    actual, predicted = _get_infected_masks(
        actual_mask, predicted_mask, infected_class
    )

    intersection = np.count_nonzero(actual & predicted)
    total_pixels = (
        np.count_nonzero(actual) + np.count_nonzero(predicted)
    )

    if total_pixels == 0:
        return 1.0

    return float((2 * intersection) / total_pixels)


def evaluate_segmentation_masks(actual_mask, predicted_mask):
    """Return IoU and Dice metrics together."""

    return {
        "iou": calculate_iou(actual_mask, predicted_mask),
        "dice_score": calculate_dice(actual_mask, predicted_mask)
    }
