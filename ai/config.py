
"""
Central configuration for the AI module.
"""

from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_DIR = BASE_DIR / "dataset"
MODEL_DIR = BASE_DIR / "models"
RESULTS_DIR = BASE_DIR / "results"

TRAIN_DIR = DATASET_DIR / "train"
VALIDATION_DIR = DATASET_DIR / "validation"
TEST_DIR = DATASET_DIR / "test"

MODEL_PATH = MODEL_DIR / "plant_disease_model.keras"
CLASS_NAMES_PATH = BASE_DIR / "class_names.json"


# Image configuration
IMAGE_SIZE = (224, 224)
IMAGE_CHANNELS = 3


# Training configuration
BATCH_SIZE = 32
EPOCHS = 10
RANDOM_SEED = 42
LEARNING_RATE = 0.001


# Prediction configuration
TOP_K = 3

# Provisional only: must be calibrated using validation data.
CONFIDENCE_THRESHOLD = 0.70

"""
Central configuration for the AI module.
"""

from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent

DATASET_DIR = BASE_DIR / "dataset"
MODEL_DIR = BASE_DIR / "models"
RESULTS_DIR = BASE_DIR / "results"

TRAIN_DIR = DATASET_DIR / "train"
VALIDATION_DIR = DATASET_DIR / "validation"
TEST_DIR = DATASET_DIR / "test"

MODEL_PATH = MODEL_DIR / "plant_disease_model.keras"
CLASS_NAMES_PATH = BASE_DIR / "class_names.json"


# Image configuration
IMAGE_SIZE = (224, 224)
IMAGE_CHANNELS = 3


# Training configuration
BATCH_SIZE = 32
EPOCHS = 10
RANDOM_SEED = 42
LEARNING_RATE = 0.001


# Prediction configuration
TOP_K = 3

# Provisional only: must be calibrated using validation data.
CONFIDENCE_THRESHOLD = 0.70
# Image analysis modes
IMAGE_TYPES = ["leaf", "whole_plant"]

# Segmentation model for infection-area estimation
SEGMENTATION_MODEL_PATH = MODEL_DIR / "severity_model.keras"

# Provisional severity levels (to be validated later)
SEVERITY_LEVELS = {
    "healthy": (0, 0),
    "early": (1, 10),
    "mild": (11, 30),
    "moderate": (31, 60),
    "severe": (61, 100)
}
# Segmentation dataset directories

SEGMENTATION_DATASET_DIR = DATASET_DIR / "segmentation"

SEGMENTATION_TRAIN_DIR = SEGMENTATION_DATASET_DIR / "train"
SEGMENTATION_VALIDATION_DIR = SEGMENTATION_DATASET_DIR / "validation"
SEGMENTATION_TEST_DIR = SEGMENTATION_DATASET_DIR / "test"

SEGMENTATION_IMAGE_DIRS = {
    "train": SEGMENTATION_TRAIN_DIR / "images",
    "validation": SEGMENTATION_VALIDATION_DIR / "images",
    "test": SEGMENTATION_TEST_DIR / "images"
}

SEGMENTATION_MASK_DIRS = {
    "train": SEGMENTATION_TRAIN_DIR / "masks",
    "validation": SEGMENTATION_VALIDATION_DIR / "masks",
    "test": SEGMENTATION_TEST_DIR / "masks"
}