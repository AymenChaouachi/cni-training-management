from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from database.db import get_base_path
import os


def generate_attendance_pdf(training_title, date, participants):
    output_dir = os.path.join(get_base_path(), "output")
    os.makedirs(output_dir, exist_ok=True)

    # Clean filename (avoid spaces issues)
    safe_title = training_title.replace(" ", "_")

    file_path = os.path.join(output_dir, f"attendance_{safe_title}_{date}.pdf")

    doc = SimpleDocTemplate(file_path, pagesize=A4)
    elements = []

    styles = getSampleStyleSheet()

    # Title
    elements.append(Paragraph("Centre National de l’Informatique", styles['Title']))
    elements.append(Spacer(1, 10))

    # Info
    elements.append(Paragraph(f"Formation : {training_title}", styles['Normal']))
    elements.append(Paragraph(f"Date : {date}", styles['Normal']))
    elements.append(Spacer(1, 20))

    # Table
    data = [["Nom & Prénom", "Signature"]]

    for p in participants:
        name = f"{p[1]} {p[2]}"
        data.append([name, ""])

    table = Table(data, colWidths=[250, 200])

    table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
    ]))

    elements.append(table)

    doc.build(elements)

    return file_path