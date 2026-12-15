
from pathlib import Path

import matplotlib.pyplot as plt


# Project paths
BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"


def plot_training_history(history):
    """
    Generate accuracy and loss graphs
    from the model training history.
    """

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    history_data = history.history

    # Accuracy graph
    plt.figure(figsize=(8, 5))

    plt.plot(
        history_data["accuracy"],
        label="Training Accuracy"
    )

    plt.plot(
        history_data["val_accuracy"],
        label="Validation Accuracy"
    )

    plt.title("Model Accuracy")
    plt.xlabel("Epoch")
    plt.ylabel("Accuracy")
    plt.legend()
    plt.grid(True)

    accuracy_path = RESULTS_DIR / "accuracy.png"

    plt.savefig(accuracy_path, dpi=300)
    plt.close()

    # Loss graph
    plt.figure(figsize=(8, 5))

    plt.plot(
        history_data["loss"],
        label="Training Loss"
    )

    plt.plot(
        history_data["val_loss"],
        label="Validation Loss"
    )

    plt.title("Model Loss")
    plt.xlabel("Epoch")
    plt.ylabel("Loss")
    plt.legend()
    plt.grid(True)

    loss_path = RESULTS_DIR / "loss.png"

    plt.savefig(loss_path, dpi=300)
    plt.close()

    print("Training graphs generated successfully!")
    print("Accuracy graph:", accuracy_path)
    print("Loss graph:", loss_path)
