
"""
Plantly AI Prediction Engine

Combines:
1. MobileNetV2 disease classification
2. U-Net plant disease segmentation
3. Infection percentage estimation
4. Severity classification
5. Treatment recommendations
6. Prediction history
"""

import json
from functools import lru_cache
from pathlib import Path

import numpy as np
import tensorflow as tf

from PIL import Image

from ai.config import (
    MODEL_PATH,
    CLASS_NAMES_PATH,
    IMAGE_SIZE,
    TOP_K,
    SEGMENTATION_MODEL_PATH
)

from ai.logger import log_prediction
from ai.image_validator import validate_image


# --------------------------------------------------
# 1. LOAD CLASSIFICATION MODEL
# --------------------------------------------------

@lru_cache(maxsize=1)
def load_trained_model():
    """Load and cache the disease classification model."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "No trained classification model found. "
            "Training is required before prediction."
        )

    return tf.keras.models.load_model(MODEL_PATH)


# --------------------------------------------------
# 2. LOAD CLASS NAMES
# --------------------------------------------------

@lru_cache(maxsize=1)
def load_class_names():
    """Load and validate disease class names."""

    if not CLASS_NAMES_PATH.exists():
        raise FileNotFoundError(
            "Class names file not found. Train the model first."
        )

    with open(CLASS_NAMES_PATH, "r") as file:
        class_names = json.load(file)

    if not isinstance(class_names, list) or len(class_names) < 2:
        raise ValueError("Invalid class names configuration.")

    if not all(
        isinstance(name, str) and name.strip()
        for name in class_names
    ):
        raise ValueError("Class names must be non-empty strings.")

    return class_names


# --------------------------------------------------
# 3. IMAGE PREPROCESSING
# --------------------------------------------------

def prepare_image(image_path):
    """Validate and preprocess an image for MobileNetV2."""

    is_valid, message = validate_image(image_path)

    if not is_valid:
        raise ValueError(message)

    image = tf.keras.utils.load_img(
        image_path,
        target_size=IMAGE_SIZE
    )

    image = tf.keras.utils.img_to_array(image)

    image = np.expand_dims(image, axis=0)

    image = tf.keras.applications.mobilenet_v2.preprocess_input(
        image
    )

    return image


# --------------------------------------------------
# 4. DISEASE CLASSIFICATION
# --------------------------------------------------

def classify_image(image):
    """Return the top K disease predictions."""

    class_names = load_class_names()
    model = load_trained_model()

    predictions = model.predict(image, verbose=0)[0]

    if predictions.ndim != 1:
        raise ValueError("Unexpected model output shape.")

    if len(predictions) != len(class_names):
        raise ValueError(
            "Model output does not match the number of classes."
        )

    if not np.all(np.isfinite(predictions)):
        raise ValueError("Model returned invalid probabilities.")

    if np.any(predictions < 0) or not np.isclose(
        np.sum(predictions), 1.0, atol=1e-3
    ):
        raise ValueError("Invalid prediction probability distribution.")

    top_count = min(TOP_K, len(class_names))

    top_indices = np.argsort(predictions)[-top_count:][::-1]

    results = []

    for index in top_indices:
        results.append({
            "disease": class_names[int(index)],
            "confidence": round(
                float(predictions[index]) * 100, 2
            )
        })

    return results


# --------------------------------------------------
# 5. INDIVIDUAL DISEASE PREDICTION
# --------------------------------------------------

def predict_image(image_path):
    """Perform disease classification and log the result."""

    image_path = Path(image_path)

    if not image_path.is_file():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    image = prepare_image(image_path)

    results = classify_image(image)

    log_prediction(image_path, results)

    return results


# --------------------------------------------------
# 6. SEGMENTATION AND SEVERITY ANALYSIS
# --------------------------------------------------

def analyze_plant_image(image_path):
    """Estimate visible plant infection using trained U-Net."""

    if not SEGMENTATION_MODEL_PATH.is_file():
        return {
            "severity_available": False,
            "affected_percentage": None,
            "severity_stage": None,
            "message": "Segmentation model has not been trained."
        }

    from ai.segmentation_predict import predict_segmentation
    from ai.severity_analyzer import analyze_severity

    image = Image.open(image_path).convert("RGB")

    image = image.resize(IMAGE_SIZE)

    image_array = np.asarray(
        image,
        dtype=np.float32
    )

    segmentation_result = predict_segmentation(image_array)

    severity_result = analyze_severity(
        segmentation_result["mask"]
    )

    return {
        "severity_available": True,
        **severity_result
    }


# --------------------------------------------------
# 7. TREATMENT RECOMMENDATIONS
# --------------------------------------------------

def generate_treatment(disease, severity_stage, host_plant=None):
    """Generate treatment guidance from disease and severity."""

    from ai.treatments import get_treatment_recommendation

    try:
        normalized_disease = disease.replace("_", " ")

        return get_treatment_recommendation(
            disease=normalized_disease,
            severity_stage=severity_stage,
            host_plant=host_plant
        )

    except ValueError as error:
        return {
            "message": str(error)
        }


# --------------------------------------------------
# 8. COMPLETE PLANTLY PREDICTION
# --------------------------------------------------

def predict_plant(
    image_path,
    image_type="whole_plant",
    host_plant=None
):
    """
    Complete Plantly prediction workflow.

    Supports:
    - Individual leaf images
    - Whole-plant images
    """

    if image_type not in ("leaf", "whole_plant"):
        raise ValueError(
            "Image type must be 'leaf' or 'whole_plant'."
        )

    image_path = Path(image_path)

    if not image_path.is_file():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    # Step 1: Validate and preprocess image
    image = prepare_image(image_path)

    # Step 2: Classify disease
    disease_results = classify_image(image)

    # Step 3: Prepare initial analysis metadata
    metadata = {
        "image_type": image_type,
        "host_plant": host_plant,
        "severity_available": False,
        "affected_percentage": None,
        "severity_stage": None
    }

    # Step 4: Run segmentation if trained model exists
    severity_result = analyze_plant_image(image_path)

    metadata.update(severity_result)

    # Step 5: Generate treatment if severity is available
    treatment = {
        "message": (
            "Treatment recommendations require a trained "
            "segmentation model and verified severity result."
        )
    }

    if metadata["severity_available"]:

        best_prediction = disease_results[0]

        treatment = generate_treatment(
            disease=best_prediction["disease"],
            severity_stage=metadata["severity_stage"],
            host_plant=host_plant
        )

    metadata["treatment"] = treatment

    # Step 6: Save one complete prediction history record
    log_prediction(
        image_path,
        disease_results,
        metadata
    )

    # Step 7: Return complete result
    return {
        "image": image_path.name,
        "disease_predictions": disease_results,
        **metadata
    }


# --------------------------------------------------
# MAIN
# --------------------------------------------------

if __name__ == "__main__":

    print("Plantly AI Prediction Engine")
    print("--------------------------------")

    print("Image size:", IMAGE_SIZE)
    print("Top predictions:", TOP_K)

    print(
        "Classification model available:",
        MODEL_PATH.exists()
    )

    print(
        "Segmentation model available:",
        SEGMENTATION_MODEL_PATH.exists()
    )

    print("Supported image types: Leaf and Whole Plant")
