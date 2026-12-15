
import json
from datetime import datetime
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)

from ai.config import RESULTS_DIR


def build_report_data(classification=None, segmentation=None):
    """Prepare a unified report without inventing unavailable metrics."""

    return {
        "project": "Plantly",
        "report_generated": datetime.now().astimezone().isoformat(),
        "evaluation_status": (
            "completed"
            if classification is not None or segmentation is not None
            else "pending"
        ),
        "classification": classification or {
            "status": "pending",
            "message": "Requires a trained classifier and independent test dataset."
        },
        "segmentation": segmentation or {
            "status": "pending",
            "message": "Requires a trained segmentation model and annotated test masks."
        },
        "image_types": {
            "leaf": "Pending evaluation",
            "whole_plant": "Pending evaluation"
        }
    }


def save_json_report(report_data):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    json_path = RESULTS_DIR / "plantly_evaluation_report.json"

    with open(json_path, "w") as file:
        json.dump(report_data, file, indent=4)

    return json_path


def add_metric_section(story, title, data, styles):
    story.append(Paragraph(title, styles["Heading2"]))
    story.append(Spacer(1, 4 * mm))

    if not isinstance(data, dict):
        data = {"status": "pending", "message": "No evaluation data available."}

    rows = [["Metric", "Result"]]

    for key, value in data.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False)

        rows.append([
            str(key).replace("_", " ").title(),
            str(value)
        ])

    table = Table(rows, colWidths=[65 * mm, 105 * mm], repeatRows=1)

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E7D32")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
            colors.white,
            colors.HexColor("#F1F8E9")
        ]),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
    ]))

    story.append(table)
    story.append(Spacer(1, 8 * mm))


def save_pdf_report(report_data):
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    pdf_path = RESULTS_DIR / "plantly_evaluation_report.pdf"

    document = SimpleDocTemplate(
        str(pdf_path),
        pagesize=A4,
        rightMargin=18 * mm,
        leftMargin=18 * mm,
        topMargin=18 * mm,
        bottomMargin=18 * mm
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="PlantlyTitle",
        parent=styles["Title"],
        fontSize=25,
        textColor=colors.HexColor("#2E7D32"),
        alignment=TA_CENTER,
        spaceAfter=8 * mm
    ))

    story = []

    story.append(Paragraph("PLANTLY", styles["PlantlyTitle"]))

    story.append(Paragraph(
        "Plant Disease Detection and Treatment Recommendation System",
        styles["Normal"]
    ))

    story.append(Spacer(1, 8 * mm))

    story.append(Paragraph(
        "AI MODEL EVALUATION REPORT",
        styles["Heading1"]
    ))

    story.append(Paragraph(
        f"Generated: {report_data['report_generated']}",
        styles["Normal"]
    ))

    story.append(Paragraph(
        f"Evaluation status: {report_data['evaluation_status'].title()}",
        styles["Normal"]
    ))

    story.append(Spacer(1, 10 * mm))

    story.append(Paragraph(
        "Project Overview",
        styles["Heading2"]
    ))

    story.append(Paragraph(
        "This report presents the evaluation results of Plantly's "
        "plant disease classification and infected-area segmentation "
        "modules. Results are included only when actual evaluation "
        "data is available.",
        styles["BodyText"]
    ))

    story.append(Spacer(1, 8 * mm))

    add_metric_section(
        story,
        "1. Disease Classification",
        report_data["classification"],
        styles
    )

    add_metric_section(
        story,
        "2. Infected-Area Segmentation",
        report_data["segmentation"],
        styles
    )

    add_metric_section(
        story,
        "3. Image-Type Evaluation",
        report_data["image_types"],
        styles
    )

    story.append(Paragraph(
        "Evaluation Limitations",
        styles["Heading2"]
    ))

    story.append(Paragraph(
        "Reliable performance measurements require an independent "
        "test dataset, trained models and correctly annotated "
        "segmentation masks. Pending results must not be interpreted "
        "as model performance.",
        styles["BodyText"]
    ))

    document.build(story)

    return pdf_path


def generate_reports(classification=None, segmentation=None):
    """Generate both JSON and PDF evaluation reports."""

    report_data = build_report_data(
        classification=classification,
        segmentation=segmentation
    )

    json_path = save_json_report(report_data)
    pdf_path = save_pdf_report(report_data)

    return {
        "json_report": str(json_path),
        "pdf_report": str(pdf_path),
        "status": report_data["evaluation_status"]
    }


if __name__ == "__main__":
    results = generate_reports()

    print("\nPlantly reports generated successfully!")

    for name, path in results.items():
        print(f"{name}: {path}")
