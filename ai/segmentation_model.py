
"""
U-Net segmentation architecture for Plantly.

Pixel classes:
0 = Background
1 = Healthy plant
2 = Infected plant
"""

import tensorflow as tf
from tensorflow.keras import layers, models


IMAGE_SIZE = (224, 224)
NUM_SEGMENTATION_CLASSES = 3


def conv_block(inputs, filters):
    """Two convolution layers with batch normalization."""

    x = layers.Conv2D(
        filters, 3, padding="same", activation="relu"
    )(inputs)

    x = layers.BatchNormalization()(x)

    x = layers.Conv2D(
        filters, 3, padding="same", activation="relu"
    )(x)

    x = layers.BatchNormalization()(x)

    return x


def build_segmentation_model():
    """Build a U-Net model for plant disease segmentation."""

    inputs = layers.Input(shape=(*IMAGE_SIZE, 3))

    # Encoder
    c1 = conv_block(inputs, 32)
    p1 = layers.MaxPooling2D()(c1)

    c2 = conv_block(p1, 64)
    p2 = layers.MaxPooling2D()(c2)

    c3 = conv_block(p2, 128)
    p3 = layers.MaxPooling2D()(c3)

    c4 = conv_block(p3, 256)
    p4 = layers.MaxPooling2D()(c4)

    # Bottleneck
    bridge = conv_block(p4, 512)

    # Decoder
    u1 = layers.UpSampling2D()(bridge)
    u1 = layers.Concatenate()([u1, c4])
    c5 = conv_block(u1, 256)

    u2 = layers.UpSampling2D()(c5)
    u2 = layers.Concatenate()([u2, c3])
    c6 = conv_block(u2, 128)

    u3 = layers.UpSampling2D()(c6)
    u3 = layers.Concatenate()([u3, c2])
    c7 = conv_block(u3, 64)

    u4 = layers.UpSampling2D()(c7)
    u4 = layers.Concatenate()([u4, c1])
    c8 = conv_block(u4, 32)

    # Pixel-wise classification
    outputs = layers.Conv2D(
        NUM_SEGMENTATION_CLASSES,
        1,
        activation="softmax"
    )(c8)

    model = models.Model(
        inputs=inputs,
        outputs=outputs,
        name="plantly_unet"
    )

    model.compile(
        optimizer=tf.keras.optimizers.Adam(
            learning_rate=0.001
        ),
        loss="sparse_categorical_crossentropy",
        metrics=["sparse_categorical_accuracy"]
    )

    return model
def save_segmentation_model(model):
    """Save the segmentation model architecture and weights."""

    from ai.config import SEGMENTATION_MODEL_PATH

    SEGMENTATION_MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    model.save(SEGMENTATION_MODEL_PATH)

    print("Segmentation model saved:", SEGMENTATION_MODEL_PATH)

if __name__ == "__main__":
    model = build_segmentation_model()
    model.summary()
