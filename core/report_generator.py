
from io import BytesIO
from datetime import datetime
from pathlib import Path
from uuid import uuid4
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    Image
)


def generate_pdf_report(
    result,
    image_path=None,
    gradcam_path=None
):
    buffer = BytesIO()

    green = colors.HexColor("#166534")
    light_green = colors.HexColor("#F0FDF4")

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="ReportTitle",
        fontSize=24,
        leading=29,
        textColor=green,
        alignment=TA_CENTER,
        spaceAfter=12
    ))

    styles.add(ParagraphStyle(
        name="SectionTitle",
        fontSize=15,
        leading=19,
        textColor=green,
        spaceBefore=14,
        spaceAfter=10
    ))

    story = []

    def add_text(value):
        story.append(
            Paragraph(
                escape(str(value)),
                styles["BodyText"]
            )
        )

    def add_image(path, caption):
        if path and Path(path).is_file():
            story.append(
                Paragraph(caption, styles["Heading3"])
            )

            img = Image(str(path))

            scale = min(
                320 / img.imageWidth,
                220 / img.imageHeight
            )

            img.drawWidth = img.imageWidth * scale
            img.drawHeight = img.imageHeight * scale

            story.append(img)
            story.append(Spacer(1, 12))

    report_id = "PC-" + uuid4().hex[:10].upper()

    report_date = datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )

    # Report heading

    story.append(
        Paragraph(
            "PlantCare AI V3",
            styles["ReportTitle"]
        )
    )

    story.append(
        Paragraph(
            "AI-Powered Plant Health Analysis Report",
            styles["Heading2"]
        )
    )

    add_text(f"Report ID: {report_id}")
    add_text(f"Generated on: {report_date}")

    story.append(Spacer(1, 15))

    # Diagnosis results

    story.append(
        Paragraph(
            "1. Diagnosis Results",
            styles["SectionTitle"]
        )
    )

    data = [
        ["Parameter", "Result"],
        ["Plant Species", result.get("plant", "Unknown")],
        [
            "Predicted Disease",
            result.get("predicted_class", "Unknown")
            .replace("_", " ")
        ],
        [
            "Health Status",
            result.get("health_status", "Unknown")
        ],
        [
            "AI Confidence",
            f"{result.get('confidence', 0)}%"
        ],
        [
            "Confidence Level",
            result.get("confidence_level", "Unknown")
        ]
    ]

    table = Table(data, colWidths=[175, 335])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), green),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("BACKGROUND", (0, 1), (-1, -1), light_green),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 10)
    ]))

    story.append(table)

    # Prediction reliability

    story.append(
        Paragraph(
            "2. Prediction Reliability",
            styles["SectionTitle"]
        )
    )

    reliability = result.get("reliability") or {}

    add_text(
        "Reliability Level: "
        + str(reliability.get("reliability_level", "Unknown"))
    )

    add_text(
        "Prediction Margin: "
        + str(reliability.get("prediction_margin", 0))
        + " percentage points"
    )

    add_text(
        reliability.get("message", "")
    )

    # Top predictions

    story.append(
        Paragraph(
            "3. Top AI Predictions",
            styles["SectionTitle"]
        )
    )

    for prediction in result.get("top_predictions", []):
        name = prediction.get("class", "Unknown")
        name = name.replace("_", " ")

        confidence = prediction.get("confidence", 0)

        add_text(f"{name}: {confidence}%")

    # Explainable AI

    story.append(
        Paragraph(
            "4. Explainable AI - Grad-CAM",
            styles["SectionTitle"]
        )
    )

    add_image(image_path, "Original Leaf Image")
    add_image(gradcam_path, "Grad-CAM Visualization")

    add_text(
        "Grad-CAM highlights regions that influence "
        "the AI prediction. It does not measure the "
        "exact infected area or disease severity."
    )

    # Disease information

    story.append(
        Paragraph(
            "5. Disease Information",
            styles["SectionTitle"]
        )
    )

    disease_info = result.get("disease_info") or {}

    if reliability.get("prediction_accepted") is False:
        add_text(
            "Prediction is uncertain. Disease-specific "
            "recommendations have been withheld."
        )

    elif isinstance(disease_info, dict) and disease_info:
        for key, value in disease_info.items():

            heading = key.replace("_", " ").title()

            story.append(
                Paragraph(
                    escape(heading),
                    styles["Heading3"]
                )
            )

            if isinstance(value, list):
                for item in value:
                    add_text("- " + str(item))
            else:
                add_text(value)

    else:
        add_text("Disease information is unavailable.")

    # Disclaimer

    story.append(
        Paragraph(
            "6. Important Disclaimer",
            styles["SectionTitle"]
        )
    )

    add_text(
        "This report is generated using an artificial "
        "intelligence model. Predictions may be incorrect "
        "and are not a substitute for professional "
        "agricultural advice. Consult an agricultural "
        "expert before applying any treatment."
    )

    story.append(Spacer(1, 20))

    add_text(
        "PlantCare AI V3 | Intelligent Agriculture"
    )

    def footer(canvas, document):
        canvas.setFont("Helvetica", 9)
        canvas.setFillColor(colors.grey)

        canvas.drawCentredString(
            A4[0] / 2,
            20,
            f"PlantCare AI V3 | Page {document.page}"
        )

    doc.build(
        story,
        onFirstPage=footer,
        onLaterPages=footer
    )

    buffer.seek(0)

    return buffer.getvalue()
