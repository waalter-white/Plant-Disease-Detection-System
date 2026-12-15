
"""
Dataset validation and loading utilities for Plantly segmentation.
"""

from pathlib import Path

from ai.config import (
    SEGMENTATION_IMAGE_DIRS,
    SEGMENTATION_MASK_DIRS
)


SUPPORTED_EXTENSIONS = {".jpg", ".jpeg", ".png"}


def validate_segmentation_dataset(split):
    """
    Check that every image has a matching mask.

    Expected structure:
    split/
        images/
        masks/
    """

    if split not in SEGMENTATION_IMAGE_DIRS:
        raise ValueError(
            "Split must be train, validation, or test."
        )

    image_dir = SEGMENTATION_IMAGE_DIRS[split]
    mask_dir = SEGMENTATION_MASK_DIRS[split]

    if not image_dir.is_dir() or not mask_dir.is_dir():
        raise FileNotFoundError(
            f"Missing image or mask directory for {split}."
        )

    images = sorted(
        path for path in image_dir.iterdir()
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_EXTENSIONS
    )

    masks = {
        path.stem: path
        for path in mask_dir.iterdir()
        if path.is_file()
        and path.suffix.lower() in SUPPORTED_EXTENSIONS
    }

    if not images:
        raise ValueError(f"No images found in {split} dataset.")

    missing_masks = [
        image.name for image in images
        if image.stem not in masks
    ]

    if missing_masks:
        raise ValueError(
            f"Missing masks for images: {missing_masks}"
        )

    print(f"{split}: {len(images)} image-mask pairs validated.")

    return [
        (image, masks[image.stem])
        for image in images
    ]


if __name__ == "__main__":
    for split in ("train", "validation", "test"):
        try:
            validate_segmentation_dataset(split)
        except (ValueError, FileNotFoundError) as error:
            print(f"{split}: {error}")
