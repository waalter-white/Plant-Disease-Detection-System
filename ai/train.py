
import json
from pathlib import Path

import tensorflow as tf

from ai.model import build_model


# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATASET_DIR = BASE_DIR / "dataset"

TRAIN_DIR = DATASET_DIR / "train"
VALIDATION_DIR = DATASET_DIR / "validation"

MODEL_DIR = BASE_DIR / "models"
MODEL_PATH = MODEL_DIR / "plant_disease_model.keras"

CLASS_NAMES_PATH = BASE_DIR / "class_names.json"


# Training configuration
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 32
EPOCHS = 10
SEED = 42


def load_datasets():
    """Load training and validation images."""

    if not TRAIN_DIR.exists() or not VALIDATION_DIR.exists():
        raise FileNotFoundError(
            "Training or validation dataset folder is missing."
        )

    train_data = tf.keras.utils.image_dataset_from_directory(
        TRAIN_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
        seed=SEED
    )

    validation_data = tf.keras.utils.image_dataset_from_directory(
        VALIDATION_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
        shuffle=False
    )

    class_names = train_data.class_names

    if class_names != validation_data.class_names:
        raise ValueError(
            "Training and validation class folders do not match."
        )

    # MobileNetV2 preprocessing
    preprocess = tf.keras.applications.mobilenet_v2.preprocess_input

    train_data = train_data.map(
        lambda images, labels: (preprocess(images), labels)
    )

    validation_data = validation_data.map(
        lambda images, labels: (preprocess(images), labels)
    )

    # Improve input pipeline performance
    autotune = tf.data.AUTOTUNE

    train_data = train_data.prefetch(autotune)
    validation_data = validation_data.prefetch(autotune)

    return train_data, validation_data, class_names


def train():
    """Train and save the plant disease model."""

    print("Loading dataset...")

    train_data, validation_data, class_names = load_datasets()

    print("Detected classes:", class_names)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    # Save class labels
    with open(CLASS_NAMES_PATH, "w") as file:
        json.dump(class_names, file, indent=4)

    print("Building MobileNetV2 model...")

    model = build_model(num_classes=len(class_names))

    # Save the best model during training
    callbacks = [
        tf.keras.callbacks.ModelCheckpoint(
            filepath=str(MODEL_PATH),
            monitor="val_loss",
            save_best_only=True
        ),

        tf.keras.callbacks.EarlyStopping(
            monitor="val_loss",
            patience=3,
            restore_best_weights=True
        )
    ]

    print("Starting training...")

    history = model.fit(
        train_data,
        validation_data=validation_data,
        epochs=EPOCHS,
        callbacks=callbacks
    )

    # Save final model
    model.save(MODEL_PATH)

    print("Training completed!")
    print("Model saved to:", MODEL_PATH)

    return history


if __name__ == "__main__":
    train()
