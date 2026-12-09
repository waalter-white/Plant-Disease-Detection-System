
import tensorflow as tf
from pathlib import Path

# Image configuration
IMAGE_SIZE = (224, 224)


def load_and_preprocess_image(image_path):
    """
    Load a plant image and prepare it for MobileNetV2.
    """

    image = tf.keras.utils.load_img(
        image_path,
        target_size=IMAGE_SIZE
    )

    image = tf.keras.utils.img_to_array(image)

    # MobileNetV2 preprocessing
    image = tf.keras.applications.mobilenet_v2.preprocess_input(image)

    return image


def check_dataset(dataset_path):
    """
    Check whether the dataset directory exists
    and count the available image files.
    """

    dataset_path = Path(dataset_path)

    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset folder not found: {dataset_path}"
        )

    valid_extensions = {".jpg", ".jpeg", ".png"}

    images = [
        file for file in dataset_path.rglob("*")
        if file.is_file() and file.suffix.lower() in valid_extensions
    ]

    print("Dataset location:", dataset_path)
    print("Total images:", len(images))

    return images
