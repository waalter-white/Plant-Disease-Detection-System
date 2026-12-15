
"""
Plantly treatment recommendation engine.

Provides Powdery Mildew management guidance
based on the estimated infection severity.
"""


TREATMENT_GUIDANCE = {
    "healthy": {
        "status": "No visible infection detected.",
        "actions": [
            "Continue regular plant monitoring.",
            "Maintain good airflow around the plant.",
            "Avoid unnecessary leaf wetness."
        ]
    },

    "early": {
        "status": "Early infection detected.",
        "actions": [
            "Inspect nearby leaves and plant parts.",
            "Remove visibly infected plant material where appropriate.",
            "Improve airflow and avoid overcrowding.",
            "Monitor the plant regularly for spreading symptoms."
        ]
    },

    "mild": {
        "status": "Mild infection detected.",
        "actions": [
            "Remove heavily affected plant material where appropriate.",
            "Improve spacing and air circulation.",
            "Avoid excessive nitrogen fertilization.",
            "Consider a suitable Powdery Mildew treatment for the host crop."
        ]
    },

    "moderate": {
        "status": "Moderate infection detected.",
        "actions": [
            "Inspect the entire plant and nearby plants.",
            "Remove severely affected plant material where appropriate.",
            "Improve growing conditions and airflow.",
            "Consider an appropriate fungicide registered for the host crop.",
            "Follow product label instructions and local agricultural guidance."
        ]
    },

    "severe": {
        "status": "Severe infection detected.",
        "actions": [
            "Inspect the entire plant carefully.",
            "Seek advice from an agricultural expert.",
            "Consider whether heavily affected plant material should be removed.",
            "Use only treatments approved for the specific host crop.",
            "Follow local agricultural recommendations to prevent further spread."
        ]
    }
}


def get_treatment_recommendation(
    disease,
    severity_stage,
    host_plant=None
):
    """
    Generate treatment guidance based on disease and severity.
    """

    if not isinstance(disease, str) or not disease.strip():
        raise ValueError("Disease name is required.")

    if severity_stage not in TREATMENT_GUIDANCE:
        raise ValueError("Invalid severity stage.")

    if severity_stage == "healthy":
        return {
            "disease": disease,
            "host_plant": host_plant,
            **TREATMENT_GUIDANCE["healthy"]
        }

    if "powdery mildew" not in disease.lower():
        raise ValueError(
            "This treatment module currently supports Powdery Mildew."
        )

    recommendation = TREATMENT_GUIDANCE[severity_stage]

    return {
        "disease": disease,
        "host_plant": host_plant,
        "status": recommendation["status"],
        "severity_stage": severity_stage,
        "actions": recommendation["actions"]
    }
