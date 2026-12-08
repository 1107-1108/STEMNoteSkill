import os
import sys
from io import BytesIO

from pypdf import PdfReader, PdfWriter
from reportlab.lib.colors import Color
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

WEDGE_COLOR = Color(0xD2 / 255, 0xEA / 255, 0xF1 / 255)
WEDGE_WIDTH_PT = 48.7
WEDGE_HEIGHT_PT = 51.8
PAGE_NUMBER_SIZE = 10
PAGE_NUMBER_CENTER_X = 12.25
PAGE_NUMBER_BASELINE = 13


def build_overlay(page_width, page_height, page_number, font_name):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=(page_width, page_height))
    pdf.setFillColor(WEDGE_COLOR)
    path = pdf.beginPath()
    path.moveTo(0, 0)
    path.lineTo(WEDGE_WIDTH_PT, 0)
    path.lineTo(0, WEDGE_HEIGHT_PT)
    path.close()
    pdf.drawPath(path, fill=1, stroke=0)
    pdf.setFillColorRGB(0, 0, 0)
    pdf.setFont(font_name, PAGE_NUMBER_SIZE)
    pdf.drawCentredString(PAGE_NUMBER_CENTER_X, PAGE_NUMBER_BASELINE, str(page_number))
    pdf.showPage()
    pdf.save()
    buffer.seek(0)
    return PdfReader(buffer).pages[0]


def main():
    if len(sys.argv) != 4:
        print('Usage: overlay.py <src.pdf> <dst.pdf> <font.ttf>', file=sys.stderr)
        return 2
    src, dst, font_path = sys.argv[1], sys.argv[2], sys.argv[3]

    font_name = 'CalibriOverlay'
    if os.path.exists(font_path):
        pdfmetrics.registerFont(TTFont(font_name, font_path))
    else:
        font_name = 'Helvetica'

    writer = PdfWriter(clone_from=src)
    for number, page in enumerate(writer.pages, start=1):
        width = float(page.mediabox.width)
        height = float(page.mediabox.height)
        page.merge_page(build_overlay(width, height, number, font_name))

    writer.metadata = None
    if '/Metadata' in writer._root_object:
        del writer._root_object['/Metadata']
    with open(dst, 'wb') as out:
        writer.write(out)
    print('PDF OVERLAY WRITTEN', dst)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
