from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from datetime import datetime


def generate_full_report(filename, test_case, execution_result):

    doc = SimpleDocTemplate(filename)
    elements = []
    styles = getSampleStyleSheet()

    elements.append(Paragraph("AI Test Execution Report", styles["Heading1"]))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("Test Case Title:", styles["Heading2"]))
    elements.append(Paragraph(test_case.get("title", ""), styles["Normal"]))
    elements.append(Spacer(1, 0.2 * inch))

    elements.append(Paragraph("Expected Result:", styles["Heading2"]))
    elements.append(Paragraph(test_case.get("expected", ""), styles["Normal"]))
    elements.append(Spacer(1, 0.2 * inch))

    elements.append(Paragraph("Test Steps:", styles["Heading2"]))
    for step in test_case.get("steps", []):
        elements.append(Paragraph(f"- {step}", styles["Normal"]))
        elements.append(Spacer(1, 0.1 * inch))

    elements.append(Spacer(1, 0.3 * inch))
    elements.append(Paragraph("Execution Results:", styles["Heading2"]))

    for result in execution_result:
        text = f"{result.get('step','')} - {result.get('status','')}"
        elements.append(Paragraph(text, styles["Normal"]))
        elements.append(Spacer(1, 0.1 * inch))

    doc.build(elements)