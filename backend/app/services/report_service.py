from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

def generate_report(path, data):

    doc = SimpleDocTemplate(path)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "CyberShield AI Security Report",
            styles["Title"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            f"Host: {data['host']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Status: {data['status']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Risk Score: {data['risk_score']}",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Severity: {data['severity']}",
            styles["BodyText"]
        )
    )

    content.append(
        Spacer(1, 20)
    )

    content.append(
        Paragraph(
            "Open Ports",
            styles["Heading2"]
        )
    )

    for port in data["ports"]:

        content.append(
            Paragraph(
                f"{port['port']} - {port['service']}",
                styles["BodyText"]
            )
        )

    doc.build(content)