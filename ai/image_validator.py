
from pathlib import Path
from PIL import Image, UnidentifiedImageError


# Supported image formats
SUPPORTED_FORMATS = {
    "JPEG",
    "PNG",
    "WEBP"
}


def validate_image(image_path):
    """
    Check whether a file is a valid and supported image.
    """

    image_path = Path(image_path)

    # Check whether file exists
    if not image_path.is_file():
        return False, "Image file not found."

    try:
        with Image.open(image_path) as image:

            # Check image format
            if image.format not in SUPPORTED_FORMATS:
                return False, "Unsupported image format."

            # Verify image integrity
            image.verify()

        return True, "Image is valid."

    except (UnidentifiedImageError, OSError, ValueError):
        return False, "Invalid or corrupted image."


if __name__ == "__main__":
    print("Plant Image Validation Module")
    print("Supported formats:", SUPPORTED_FORMATS)
