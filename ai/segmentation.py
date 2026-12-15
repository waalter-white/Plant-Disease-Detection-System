
"""
Segmentation utilities for Plantly.

Measures infected plant area using segmentation masks.
"""

import numpy as np

from ai.severity import estimate_affected_percentage


def calculate_mask_coverage(plant_mask, infected_mask):
    """
    Calculate the percentage of visible plant area that is infected.

    Both masks should have the same dimensions.
    Values greater than 0.5 are treated as foreground.
    """

    plant_mask = np.asarray(plant_mask)
    infected_mask = np.asarray(infected_mask)

    if plant_mask.shape != infected_mask.shape:
        raise ValueError("Plant and infected masks must have the same shape.")

    plant_pixels = plant_mask > 0.5
    infected_pixels = infected_mask > 0.5

    total_plant_pixels = np.count_nonzero(plant_pixels)

    if total_plant_pixels == 0:
        raise ValueError("No visible plant area detected.")

    # Count infected pixels only within the plant area.
    affected_pixels = np.count_nonzero(
        infected_pixels & plant_pixels
    )

    return estimate_affected_percentage(
        affected_pixels,
        total_plant_pixels
    )
