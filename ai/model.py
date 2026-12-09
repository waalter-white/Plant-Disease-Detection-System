
import tensorflow as tf
from tensorflow.keras import layers, models


def build_model(num_classes):
    """
    Build a plant disease classification model
    using MobileNetV2 transfer learning.
    """

    # Load pretrained MobileNetV2
    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3),
        include_top=False,
        weights="imagenet"
    )

    # Freeze pretrained layers initially
    base_model.trainable = False

    # Build classification model
    model = models.Sequential([
        layers.Input(shape=(224, 224, 3)),

        base_model,

        layers.GlobalAveragePooling2D(),

        layers.Dropout(0.3),

        layers.Dense(
            num_classes,
            activation="softmax"
        )
    ])

    # Configure training
    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model
