
import json
from pathlib import Path

import numpy as np
import tensorflow as tf


# Project paths
BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "plant_disease_model.keras"
CLASS_NAMES_PATH = BASE_DIR / "class_names.json"

IMAGE_SIZE = (224, 224)


def predict_image(image_path):
    """
    Predict the plant disease from a single image.
    """

    image_path = Path(image_path)

    # Check whether the image exists
    if not image_path.is_file():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    # Check whether the trained model exists
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Train the model first."
        )

    # Load class names
    with open(CLASS_NAMES_PATH, "r") as file:
        class_names = json.load(file)

    # Load and prepare image
    image = tf.keras.utils.load_img(
        image_path,
        target_size=IMAGE_SIZE
    )

    image = tf.keras.utils.img_to_array(image)
    image = np.expand_dims(image, axis=0)

    # Apply MobileNetV2 preprocessing
    image = tf.keras.applications.mobilenet_v2.preprocess_input(
        image
    )

    # Load trained model
    model = tf.keras.models.load_model(MODEL_PATH)

    # Generate prediction
    predictions = model.predict(image, verbose=0)

    predicted_index = int(np.argmax(predictions[0]))

    disease_name = class_names[predicted_index]
    confidence = float(predictions[0][predicted_index]) * 100

    result = {
        "disease": disease_name,
        "confidence": round(confidence, 2)
    }

    return result


if __name__ == "__main__":
    print("Plant Disease Prediction Module")
    print("Import this module to predict an image.")
