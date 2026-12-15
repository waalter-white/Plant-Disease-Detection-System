
import json
from pathlib import Path
from datetime import datetime


BASE_DIR = Path(__file__).resolve().parent
RESULTS_DIR = BASE_DIR / "results"
LOG_FILE = RESULTS_DIR / "prediction_history.json"


def log_prediction(image_path, predictions, metadata=None):
    """
    Save disease predictions and optional severity details.
    """

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    if LOG_FILE.exists():
        try:
            with open(LOG_FILE, "r") as file:
                history = json.load(file)

            if not isinstance(history, list):
                history = []

        except (json.JSONDecodeError, OSError):
            history = []
    else:
        history = []

    record = {
        "image": Path(image_path).name,
        "predictions": predictions,
        "timestamp": datetime.now().astimezone().isoformat()
    }

    # Add additional analysis information when available
    if metadata is not None:
        record.update(metadata)

    history.append(record)

    with open(LOG_FILE, "w") as file:
        json.dump(history, file, indent=4)

    print("Prediction logged successfully!")

    return record


if __name__ == "__main__":
    print("Plantly Prediction History Logger")
