
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
import matplotlib.pyplot as plt

from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    balanced_accuracy_score
)

from ai.config import (
    TEST_DIR,
    MODEL_PATH,
    CLASS_NAMES_PATH,
    RESULTS_DIR,
    IMAGE_SIZE,
    BATCH_SIZE
)


def load_test_dataset(class_names):
    """Load the independent test dataset."""

    if not TEST_DIR.exists():
        raise FileNotFoundError(
            f"Test dataset folder not found: {TEST_DIR}"
        )

    test_classes = sorted(
        folder.name
        for folder in TEST_DIR.iterdir()
        if folder.is_dir()
    )

    if not test_classes:
        raise ValueError("No test classes found.")

    if test_classes != sorted(class_names):
        raise ValueError(
            "Test dataset classes do not match training classes."
        )

    test_data = tf.keras.utils.image_dataset_from_directory(
        TEST_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="int",
        class_names=class_names,
        shuffle=False
    )

    preprocess = (
        tf.keras.applications.mobilenet_v2.preprocess_input
    )

    test_data = test_data.map(
        lambda images, labels: (preprocess(images), labels)
    )

    return test_data


def evaluate_model():
    """Evaluate the trained classification model."""

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model not found. Train the model first."
        )

    if not CLASS_NAMES_PATH.exists():
        raise FileNotFoundError(
            "Class names file not found."
        )

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    with open(CLASS_NAMES_PATH, "r") as file:
        class_names = json.load(file)

    if not isinstance(class_names, list) or len(class_names) < 2:
        raise ValueError("Invalid class names file.")

    print("\nLoading test dataset...")

    test_data = load_test_dataset(class_names)

    print("Loading trained model...")

    model = tf.keras.models.load_model(MODEL_PATH)

    if model.output_shape[-1] != len(class_names):
        raise ValueError(
            "Model output does not match the number of classes."
        )

    print("Evaluating model...")

    predictions = model.predict(test_data, verbose=1)

    predicted_labels = np.argmax(predictions, axis=1)

    actual_labels = np.concatenate([
        labels.numpy()
        for _, labels in test_data
    ])

    if len(actual_labels) == 0:
        raise ValueError("The test dataset contains no images.")

    if len(actual_labels) != len(predicted_labels):
        raise ValueError(
            "Prediction count does not match test image count."
        )

    labels = list(range(len(class_names)))

    # Overall classification metrics
    accuracy = accuracy_score(
        actual_labels,
        predicted_labels
    )

    macro_precision = precision_score(
        actual_labels,
        predicted_labels,
        labels=labels,
        average="macro",
        zero_division=0
    )

    macro_recall = recall_score(
        actual_labels,
        predicted_labels,
        labels=labels,
        average="macro",
        zero_division=0
    )

    macro_f1 = f1_score(
        actual_labels,
        predicted_labels,
        labels=labels,
        average="macro",
        zero_division=0
    )

    weighted_precision = precision_score(
        actual_labels,
        predicted_labels,
        labels=labels,
        average="weighted",
        zero_division=0
    )

    weighted_recall = recall_score(
        actual_labels,
        predicted_labels,
        labels=labels,
        average="weighted",
        zero_division=0
    )

    weighted_f1 = f1_score(
        actual_labels,
        predicted_labels,
        labels=labels,
        average="weighted",
        zero_division=0
    )

    balanced_accuracy = balanced_accuracy_score(
        actual_labels,
        predicted_labels
    )

    # Individual class metrics
    report = classification_report(
        actual_labels,
        predicted_labels,
        labels=labels,
        target_names=class_names,
        zero_division=0,
        output_dict=True
    )

    print("\n========== PLANTLY EVALUATION ==========")

    print(f"Test images: {len(actual_labels)}")
    print(f"Accuracy: {accuracy * 100:.2f}%")
    print(f"Macro Precision: {macro_precision:.4f}")
    print(f"Macro Recall: {macro_recall:.4f}")
    print(f"Macro F1-score: {macro_f1:.4f}")
    print(f"Weighted Precision: {weighted_precision:.4f}")
    print(f"Weighted Recall: {weighted_recall:.4f}")
    print(f"Weighted F1-score: {weighted_f1:.4f}")
    print(f"Balanced Accuracy: {balanced_accuracy:.4f}")

    print("\nIndividual Class Report:")

    print(
        classification_report(
            actual_labels,
            predicted_labels,
            labels=labels,
            target_names=class_names,
            zero_division=0
        )
    )

    # Save evaluation report
    evaluation_results = {
        "model": "MobileNetV2",
        "test_image_count": int(len(actual_labels)),
        "classes": class_names,
        "metrics": {
            "accuracy": float(accuracy),
            "macro_precision": float(macro_precision),
            "macro_recall": float(macro_recall),
            "macro_f1_score": float(macro_f1),
            "weighted_precision": float(weighted_precision),
            "weighted_recall": float(weighted_recall),
            "weighted_f1_score": float(weighted_f1),
            "balanced_accuracy": float(balanced_accuracy)
        },
        "classification_report": report
    }

    report_path = RESULTS_DIR / "evaluation_report.json"

    with open(report_path, "w") as file:
        json.dump(evaluation_results, file, indent=4)

    # Generate confusion matrix
    matrix = confusion_matrix(
        actual_labels,
        predicted_labels,
        labels=labels
    )

    display = ConfusionMatrixDisplay(
        confusion_matrix=matrix,
        display_labels=class_names
    )

    display.plot(
        cmap="Greens",
        xticks_rotation=90
    )

    plt.title("Plantly - Disease Classification Confusion Matrix")
    plt.tight_layout()

    matrix_path = RESULTS_DIR / "confusion_matrix.png"

    plt.savefig(matrix_path, dpi=300)
    plt.close()

    print("\nEvaluation completed!")
    print(f"Report: {report_path}")
    print(f"Confusion matrix: {matrix_path}")


if __name__ == "__main__":
    evaluate_model()
