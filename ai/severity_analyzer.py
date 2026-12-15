
"""
Combines segmentation masks with severity analysis.
"""

import numpy as np

from ai.segmentation import calculate_mask_coverage
from ai.severity import calculate_severity


def analyze_severity(pixel_mask):
    """
    Calculate infection percentage and severity
    from a segmentation prediction mask.
    """

    pixel_mask = np.asarray(pixel_mask)

    if pixel_mask.ndim != 2:
        raise ValueError("Expected a 2D segmentation mask.")

    plant_mask = pixel_mask != 0
    infected_mask = pixel_mask == 2

    percentage = calculate_mask_coverage(
        plant_mask,
        infected_mask
    )

    stage = calculate_severity(percentage)

    return {
        "affected_percentage": percentage,
        "severity_stage": stage
    }
