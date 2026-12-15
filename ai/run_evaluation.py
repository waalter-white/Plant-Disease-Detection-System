
from ai.evaluate import evaluate_model
from ai.report_genarator import generate_reports
from ai.config import MODEL_PATH, CLASS_NAMES_PATH
from ai.config import SEGMENTATION_MODEL_PATH


def run_evaluation():
    print("\n========== PLANTLY AI EVALUATION ==========\n")

    classification_results = None
    segmentation_results = None

    # Classification evaluation
    if MODEL_PATH.exists() and CLASS_NAMES_PATH.exists():
        try:
            print("Evaluating disease classification...")
            evaluate_model()

            import json
            from pathlib import Path

            report_path = (
                Path(__file__).resolve().parent
                / "results"
                / "evaluation_report.json"
            )

            with open(report_path, "r") as file:
                classification_results = json.load(file)

        except Exception as error:
            print(f"Classification evaluation unavailable: {error}")
    else:
        print("Classification evaluation pending: trained model unavailable.")

    # Segmentation evaluation
    if SEGMENTATION_MODEL_PATH.exists():
        print(
            "Segmentation model found, but independent annotated "
            "test-mask evaluation is not connected yet."
        )
    else:
        print("Segmentation evaluation pending: trained model unavailable.")

    # Generate unified reports
    print("\nGenerating unified reports...")

    reports = generate_reports(
        classification=classification_results,
        segmentation=segmentation_results
    )

    print("\n========== REPORT GENERATION COMPLETE ==========")

    for name, path in reports.items():
        print(f"{name}: {path}")


if __name__ == "__main__":
    run_evaluation()
