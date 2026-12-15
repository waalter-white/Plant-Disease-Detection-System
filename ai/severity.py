
"""
Severity estimation utilities for Plantly.
"""

from ai.config import SEVERITY_LEVELS


def calculate_severity(affected_percentage):
    """
    Convert an affected-area percentage into a severity stage.
    """

    if not isinstance(affected_percentage, (int, float)):
        raise TypeError("Affected percentage must be a number.")

    if not 0 <= affected_percentage <= 100:
        raise ValueError("Affected percentage must be between 0 and 100.")

    if affected_percentage == 0:
        return "healthy"

    for stage, (minimum, maximum) in SEVERITY_LEVELS.items():
        if minimum <= affected_percentage <= maximum:
            return stage

    raise ValueError("Unable to determine severity stage.")


def estimate_affected_percentage(infected_pixels, plant_pixels):
    """
    Calculate the percentage of visible plant area infected.
    """

    if plant_pixels <= 0:
        raise ValueError("Plant area must be greater than zero.")

    if infected_pixels < 0 or infected_pixels > plant_pixels:
        raise ValueError("Invalid infected pixel count.")

    return round((infected_pixels / plant_pixels) * 100, 2)
