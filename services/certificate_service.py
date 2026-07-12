from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from database.db import get_base_path
import os


def generate_certificate(participant, training_title, date):
    output_dir = os.path.join(get_base_path(), "output")
    os.makedirs(output_dir, exist_ok=True)

    # Prefer the Arabic name; fall back to the French one if Arabic is blank
    name_ar = f"{participant[3]} {participant[4]}".strip()
    if not name_ar:
        name_ar = f"{participant[1]} {participant[2]}".strip()

    file_path = os.path.join(output_dir, f"certificate_{participant[0]}.pdf")

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("CERTIFICAT DE FORMATION", styles['Title']))
    elements.append(Spacer(1, 30))

    elements.append(Paragraph(f"Nom : {name_ar}", styles['Normal']))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(f"A participé à la formation :", styles['Normal']))
    elements.append(Paragraph(f"<b>{training_title}</b>", styles['Normal']))
    elements.append(Spacer(1, 10))

    elements.append(Paragraph(f"Date : {date}", styles['Normal']))

    doc.build(elements)

    return file_path