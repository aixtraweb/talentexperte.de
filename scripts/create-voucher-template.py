#!/usr/bin/env python3
"""Create the neutral, four-field voucher master. Never pass customer data here.

Requires reportlab and pypdf (available in the Codex workspace runtime).
Run from any directory: python3 scripts/create-voucher-template.py
"""

from pathlib import Path

from pypdf import PdfReader
from reportlab import rl_config
from reportlab.lib.colors import HexColor, white
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output/pdf/TALENTEXPERTE-Gutschein-Vorlage.pdf"
FIELDS = {"name", "datum", "gutschein_nummer", "guthaben"}


def main():
    # Use the approved letter font; fail before changing the master if missing.
    arial = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
    if not arial.is_file():
        raise SystemExit("Arial.ttf fehlt. Die freigegebene Schrift lokal bereitstellen.")
    pdfmetrics.registerFont(TTFont("Arial", str(arial)))
    # Keep image streams binary so Git treats the PDF as a binary artifact.
    rl_config.useA85 = False
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    c = canvas.Canvas(str(OUTPUT), pagesize=(595.28, 841.89), invariant=1)
    c.setTitle("TALENTEXPERTE - neutrale Gutscheinvorlage")
    c.setAuthor("FUSSBALLSCHULE TALENTEXPERTE")
    c.setSubject("Ausfüllbare Vorlage: Name, Datum, Gutschein-Nummer und Guthaben")

    logo = ImageReader(str(ROOT / "ci/logo.png"))
    width, height = logo.getSize()
    c.drawImage(logo, 32, 702, width=68, height=68 * height / width, mask="auto")
    c.setFillColor(HexColor("#555555"))
    c.setFont("Arial", 12)
    c.drawString(110, 730, "FUSSBALLSCHULE TALENTEXPERTE | GUTSCHEIN")
    c.setFont("Arial", 8)
    c.drawString(110, 708, "+49 1523 4678108 | kontakt@talentexperte.de | www.talentexperte.de")
    c.setStrokeColor(HexColor("#e50000"))
    c.setLineWidth(1)
    c.line(110, 692, 550, 692)

    # Standard AcroForm font keeps editable fields compatible with PDF readers.
    # All fixed text uses embedded Arial, as in the approved letter layout.
    def field(name, label, y, max_length, multiline=False):
        height = 36 if multiline else 24
        c.setFont("Arial", 10.5)
        c.setFillColor(HexColor("#202020"))
        c.drawString(110, y + height - 12, label)
        c.acroForm.textfield(
            name=name, tooltip=label, value="", x=225, y=y, width=325,
            height=height,
            fontName="Helvetica", fontSize=10.5, textColor=HexColor("#202020"),
            borderColor=HexColor("#aaaaaa"), fillColor=white,
            borderWidth=0.5, borderStyle="underlined", forceBorder=True,
            fieldFlags="required multiline" if multiline else "required",
            annotationFlags="print", maxlen=max_length,
        )

    field("datum", "Ausgestellt am:", 640, 10)
    field("name", "Für:", 599, 50, multiline=True)
    field("gutschein_nummer", "Gutschein-Nr.:", 558, 32)
    field("guthaben", "Guthaben:", 503, 50, multiline=True)

    c.setFont("Arial", 10.5)
    lines = [
        (461, "Das oben genannte Guthaben kann für die Teilnahme an einem unserer"),
        (445, "Fußballcamps eingelöst werden."),
        (413, "Dieser Gutschein ist unbefristet gültig und auf andere Personen übertragbar."),
        (381, "Bitte nennen Sie uns die Gutschein-Nummer vor der nächsten Campbuchung"),
        (365, "per E-Mail an kontakt@talentexperte.de, damit wir das Guthaben anrechnen können."),
        (317, "Wir freuen uns auf das nächste gemeinsame Fußballcamp!"),
        (269, "Mit freundlichen Grüßen"),
        (245, "FUSSBALLSCHULE TALENTEXPERTE"),
        (189, "Trainingsanschrift: Branderhofer Weg 15, 52066 Aachen"),
    ]
    for y, text in lines:
        assert pdfmetrics.stringWidth(text, "Arial", 10.5) <= 440, text
        c.drawString(110, y, text)
    c.save()

    reader = PdfReader(OUTPUT)
    fields = reader.get_fields()
    assert len(reader.pages) == 1 and set(fields) == FIELDS
    assert all(not f.get("/V") for f in fields.values())
    widgets = [a.get_object() for a in reader.pages[0]["/Annots"]]
    assert {w["/T"] for w in widgets} == FIELDS
    assert all(not w.get("/V") and w["/AP"]["/N"].get_data() for w in widgets)
    print(f"Vier leere Formularfelder geprüft: {OUTPUT}")


if __name__ == "__main__":
    main()
