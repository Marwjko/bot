from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter
import qrcode

from utils_ar import ar

pdfmetrics.registerFont(TTFont("arabic","NotoSansArabic-Thin.ttf"))

COLOR = HexColor("#3A6DB5")

POSITIONS = {
 "leave_id": (260,640),
 "name": (260,490),
 "national_id": (260,460),
}

def build_pdf(template, data):

    c = canvas.Canvas("overlay.pdf")
    c.setFont("arabic", 12)
    c.setFillColor(COLOR)

    for k,v in data.items():
        if k not in POSITIONS:
            continue
        x,y = POSITIONS[k]
        t = ar(v)
        for i in range(6):
            c.drawString(x+i*0.25, y, t)

    qrcode.make(data["leave_id"]).save("qr.png")
    c.drawImage("qr.png", 70,120,90,90)

    c.save()

    base = PdfReader(template)
    over = PdfReader("overlay.pdf")

    page = base.pages[0]
    page.merge_page(over.pages[0])

    w = PdfWriter()
    w.add_page(page)

    with open("result.pdf","wb") as f:
        w.write(f)

    return "result.pdf"
