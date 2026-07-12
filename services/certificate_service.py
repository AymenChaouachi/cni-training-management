import os

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

from database.db import get_base_path

# Arabic shaping is optional: if the libraries are missing we still produce a
# certificate (the Arabic name just won't be joined/right-to-left).
try:
    import arabic_reshaper
    from bidi.algorithm import get_display
    _ARABIC_OK = True
except Exception:
    _ARABIC_OK = False


# ---- Font registration -----------------------------------------------------
# Arial ships with Windows and contains both Latin and Arabic glyphs, so a
# single font family can render the French labels and the Arabic name.
FONT_NAME = "AppSans"
FONT_BOLD = "AppSans-Bold"
_FONTS_REGISTERED = False


def _register_fonts():
    global _FONTS_REGISTERED
    if _FONTS_REGISTERED:
        return

    fonts_dir = os.path.join(os.environ.get("WINDIR", r"C:\Windows"), "Fonts")
    regular = os.path.join(fonts_dir, "arial.ttf")
    bold = os.path.join(fonts_dir, "arialbd.ttf")

    if os.path.exists(regular):
        pdfmetrics.registerFont(TTFont(FONT_NAME, regular))
    if os.path.exists(bold):
        pdfmetrics.registerFont(TTFont(FONT_BOLD, bold))
    else:
        # Fall back to the regular face for "bold" if arialbd is unavailable.
        pdfmetrics.registerFont(TTFont(FONT_BOLD, regular))

    _FONTS_REGISTERED = True


def _shape_arabic(text):
    """Reshape and reorder Arabic text so it renders joined and right-to-left."""
    if not text:
        return text
    if _ARABIC_OK:
        try:
            return get_display(arabic_reshaper.reshape(text))
        except Exception:
            # Degrade gracefully (e.g. missing config in a broken build)
            return text
    return text


def generate_certificate(participant, training_title, date):
    """
    participant = (id, first_name_fr, last_name_fr, first_name_ar, last_name_ar, ...)
    """
    output_dir = os.path.join(get_base_path(), "output")
    os.makedirs(output_dir, exist_ok=True)

    _register_fonts()

    name_fr = f"{participant[1]} {participant[2]}".strip()
    name_ar_raw = f"{participant[3]} {participant[4]}".strip()

    file_path = os.path.join(output_dir, f"certificate_{participant[0]}.pdf")

    W, H = landscape(A4)
    c = canvas.Canvas(file_path, pagesize=(W, H))

    gold = colors.HexColor("#B8860B")
    navy = colors.HexColor("#1F3A5F")

    # ---- Decorative double border ----
    c.setStrokeColor(navy)
    c.setLineWidth(3)
    c.rect(1.3 * cm, 1.3 * cm, W - 2.6 * cm, H - 2.6 * cm)
    c.setStrokeColor(gold)
    c.setLineWidth(1)
    c.rect(1.6 * cm, 1.6 * cm, W - 3.2 * cm, H - 3.2 * cm)

    center = W / 2

    # ---- Header ----
    c.setFillColor(navy)
    c.setFont(FONT_BOLD, 16)
    c.drawCentredString(center, H - 3.0 * cm, "Centre National de l'Informatique")

    # ---- Title ----
    c.setFillColor(gold)
    c.setFont(FONT_BOLD, 34)
    c.drawCentredString(center, H - 5.2 * cm, "CERTIFICAT DE FORMATION")

    # ---- Body ----
    c.setFillColor(colors.black)
    c.setFont(FONT_NAME, 14)
    c.drawCentredString(center, H - 7.2 * cm, "Ce certificat est décerné à")

    # Arabic name (primary), then French name below
    if name_ar_raw:
        c.setFont(FONT_BOLD, 26)
        c.setFillColor(navy)
        c.drawCentredString(center, H - 8.9 * cm, _shape_arabic(name_ar_raw))

    if name_fr:
        c.setFont(FONT_NAME, 16)
        c.setFillColor(colors.HexColor("#444444"))
        c.drawCentredString(center, H - 10.0 * cm, name_fr)

    c.setFillColor(colors.black)
    c.setFont(FONT_NAME, 14)
    c.drawCentredString(center, H - 11.5 * cm, "pour avoir participé à la formation :")

    c.setFont(FONT_BOLD, 18)
    c.setFillColor(navy)
    c.drawCentredString(center, H - 12.6 * cm, training_title)

    # ---- Footer: date + signature line ----
    c.setFillColor(colors.black)
    c.setFont(FONT_NAME, 12)
    c.drawCentredString(center, H - 14.2 * cm, f"Date : {date}")

    c.setStrokeColor(colors.black)
    c.setLineWidth(0.7)
    c.line(W - 9.0 * cm, 2.8 * cm, W - 4.5 * cm, 2.8 * cm)
    c.setFont(FONT_NAME, 11)
    c.drawCentredString((W - 9.0 * cm + W - 4.5 * cm) / 2, 2.4 * cm, "Signature & Cachet")

    c.showPage()
    c.save()

    return file_path
