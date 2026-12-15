
import json
from pathlib import Path

import tensorflow as tf

from ai.model import build_model
from ai.visualize import plot_training_history

from ai.config import (
    TRAIN_DIR,
    VALIDATION_DIR,
    MODEL_DIR,
    MODEL_PATH,
    CLASS_NAMES_PATH,
    IMAGE_SIZE,
    BATCH_SIZE,
    EPOCHS,
    RANDOM_SEED
)


def load_datasets():
    """Load training and validation datasets."""

    if not TRAIN_DIR.exists() or not VALIDATION_DIR.exists():
        raise FileNotFoundError(
            "Training or validation dataset folder is missing."
        )

    class_names = sorted(
        folder.name
        for folder in TRAIN_DIR.iterdir()
        if folder.is_dir()
    )

    validation_classes = sorted(
        folder.name
        for folder in VALIDATION_DIR.iterdir()
        if folder.is_dir()
    )

    if not class_names:
        raise ValueError("No training classes found.")

    if class_names != validation_classes:
        raise ValueError(
            "Training and validation classes do not match."
        )

    train_data = tf.keras.utils.image_dataset_from_directory(
        TRAIN_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
        class_names=class_names,
        seed=RANDOM_SEED
    )

    validation_data = tf.keras.utils.image_dataset_from_directory(
        VALIDATION_DIR,
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
        class_names=class_names,
        shuffle=False
    )

    preprocess = (
        tf.keras.applications.mobilenet_v2.preprocess_input
    )

    train_data = train_data.map(
        lambda images, labels: (preprocess(images), labels)
    )

    validation_data = validation_data.map(
        lambda images, labels: (preprocess(images), labels)
    )

    autotune = tf.data.AUTOTUNE

    train_data = train_data.prefetch(autotune)
    validation_data = validation_data.prefetch(autotune)

    return train_data, validation_data, class_names


def train():
    """Train and save the plant disease model."""

    print("Loading datasets...")

    train_data, validation_data, class_names = load_datasets()

    print("Detected classes:", class_names)

    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    with open(CLASS_NAMES_PATH, "w") as file:
        json.dump(class_names, file, indent=4)

    print("Building MobileNetV2 model...")

    model = build_model(num_classes=len(class_names))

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

    plot_training_history(history)

    model.save(MODEL_PATH)

    print("Training completed!")
    print("Model saved to:", MODEL_PATH)

    return history


if __name__ == "__main__":
    train()
