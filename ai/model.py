
import tensorflow as tf

from tensorflow.keras import layers, models


# Model configuration
IMAGE_SIZE = (224, 224)
FINE_TUNE_LAYERS = 30


def build_model(num_classes):
    """
    Build a MobileNetV2 transfer learning model.
    Initially freezes the pretrained base.
    """

    if num_classes < 2:
        raise ValueError("At least two classes are required.")

    # Load pretrained MobileNetV2
    base_model = tf.keras.applications.MobileNetV2(
        input_shape=(*IMAGE_SIZE, 3),
        include_top=False,
        weights="imagenet"
    )

    # Freeze pretrained layers initially
    base_model.trainable = False

    # Classification architecture
    inputs = layers.Input(shape=(*IMAGE_SIZE, 3))

    x = base_model(inputs, training=False)

    x = layers.GlobalAveragePooling2D()(x)

    x = layers.Dropout(0.3)(x)

    outputs = layers.Dense(
        num_classes,
        activation="softmax"
    )(x)

    model = models.Model(
        inputs=inputs,
        outputs=outputs
    )

    # Initial training configuration
    model.compile(
        optimizer=tf.keras.optimizers.Adam(
            learning_rate=0.001
        ),
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model


def unfreeze_model(model):
    """
    Unfreeze selected deeper MobileNetV2 layers
    for fine-tuning.
    """

    base_model = model.layers[1]

    base_model.trainable = True

    # Freeze earlier layers
    for layer in base_model.layers[:-FINE_TUNE_LAYERS]:
        layer.trainable = False

    # Keep Batch Normalization layers frozen
    for layer in base_model.layers:
        if isinstance(layer, layers.BatchNormalization):
            layer.trainable = False

    # Recompile with a smaller learning rate
    model.compile(
        optimizer=tf.keras.optimizers.Adam(
            learning_rate=0.0001
        ),
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )

    return model


if __name__ == "__main__":
    print("MobileNetV2 Transfer Learning Architecture")
    print("Fine-tuning support: Enabled")
