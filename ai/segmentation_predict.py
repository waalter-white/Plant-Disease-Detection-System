
"""
Plantly segmentation prediction utilities.

Predicts background, healthy plant and infected plant pixels.
"""

import numpy as np
import tensorflow as tf

from ai.config import SEGMENTATION_MODEL_PATH, IMAGE_SIZE


CLASS_NAMES = {
    0: "background",
    1: "healthy_plant",
    2: "infected_plant"
}


def load_segmentation_model():
    """Load the trained segmentation model."""

    if not SEGMENTATION_MODEL_PATH.is_file():
        raise FileNotFoundError(
            "Trained segmentation model not found. "
            "Training is required before prediction."
        )

    return tf.keras.models.load_model(SEGMENTATION_MODEL_PATH)


def predict_segmentation(image):
    """
    Predict segmentation classes for an image array.

    Returns the pixel mask and class names.
    """

    image = np.asarray(image, dtype=np.float32)

    if image.shape != (*IMAGE_SIZE, 3):
        raise ValueError(
            f"Expected image shape {(*IMAGE_SIZE, 3)}, "
            f"received {image.shape}."
        )

    if not np.all(np.isfinite(image)):
        raise ValueError("Image contains invalid pixel values.")

    if image.min() < 0 or image.max() > 255:
        raise ValueError("Image values must be between 0 and 255.")

    model = load_segmentation_model()

    image_batch = np.expand_dims(image / 255.0, axis=0)

    predictions = model.predict(image_batch, verbose=0)

    pixel_mask = np.argmax(predictions[0], axis=-1)

    return {
        "mask": pixel_mask,
        "class_names": CLASS_NAMES
    }
