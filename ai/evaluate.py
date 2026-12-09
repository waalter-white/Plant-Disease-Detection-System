
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# Project paths
BASE_DIR = Path(__file__).resolve().parent

TEST_DIR = BASE_DIR / "dataset" / "test"
MODEL_PATH = BASE_DIR / "models" / "plant_disease_model.keras"
CLASS_NAMES_PATH = BASE_DIR / "class_names.json"
RESULTS_DIR = BASE_DIR / "results"


# Evaluation configuration
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32


def evaluate_model():
    """Evaluate the trained plant disease classification model."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Train the model first."
        )

    if not TEST_DIR.exists():
        raise FileNotFoundError(
            "Test dataset folder not found."
        )

    if not CLASS_NAMES_PATH.exists():
        raise FileNotFoundError(
            "Class names file not found."
        )

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    # Load class names
    with open(CLASS_NAMES_PATH, "r") as file:
        class_names = json.load(file)

    # Load test dataset
    test_data = tf.keras.utils.image_dataset_from_directory(
        TEST_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="int",
        shuffle=False
    )

    if test_data.class_names != class_names:
        raise ValueError(
            "Test dataset classes do not match training classes."
        )

    # Preprocess images for MobileNetV2
    preprocess = tf.keras.applications.mobilenet_v2.preprocess_input

    test_data = test_data.map(
        lambda images, labels: (preprocess(images), labels)
    )

    # Load trained model
    model = tf.keras.models.load_model(MODEL_PATH)

    print("Evaluating model...")

    # Calculate loss and accuracy
    loss, accuracy = model.evaluate(test_data)

    # Get predictions
    predictions = model.predict(test_data)
    predicted_labels = np.argmax(predictions, axis=1)

    # Get actual labels
    actual_labels = np.concatenate([
        labels.numpy() for _, labels in test_data
    ])

    # Generate classification report
    report = classification_report(
        actual_labels,
        predicted_labels,
        labels=list(range(len(class_names))),
        target_names=class_names,
        zero_division=0
    )

    print("\nClassification Report:")
    print(report)

    print(f"\nTest Accuracy: {accuracy * 100:.2f}%")
    print(f"Test Loss: {loss:.4f}")

    # Save classification report
    report_path = RESULTS_DIR / "classification_report.txt"

    with open(report_path, "w") as file:
        file.write(report)
        file.write(f"\nTest Accuracy: {accuracy * 100:.2f}%")
        file.write(f"\nTest Loss: {loss:.4f}")

    # Generate confusion matrix
    matrix = confusion_matrix(
        actual_labels,
        predicted_labels,
        labels=list(range(len(class_names)))
    )

    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=class_names
    )

    display.plot(
        cmap="Greens",
        xticks_rotation=90
    )

    plt.title("Plant Disease Classification - Confusion Matrix")
    plt.tight_layout()

    matrix_path = RESULTS_DIR / "confusion_matrix.png"
    plt.savefig(matrix_path, dpi=300)
    plt.close()

    print("\nEvaluation completed!")
    print("Report saved to:", report_path)
    print("Confusion matrix saved to:", matrix_path)


if __name__ == "__main__":
    evaluate_model()
