# Placeholder for PDF/CSV/XLSX exports (Phase 4)
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from utils import project_path

def export_pdf(summary_text: str, out_name='cot_summary.pdf'):
    out_path = project_path(out_name)
    c = canvas.Canvas(str(out_path), pagesize=letter)
    width, height = letter
    text = c.beginText(40, height-40)
    for line in summary_text.splitlines():
        text.textLine(line)
    c.drawText(text)
    c.showPage()
    c.save()
    return str(out_path)
