from io import BytesIO

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from lab.config import ACCOUNT, ORG

INVOICE = {
    "document_id": "DEMO-INV-001", "org": ORG, "account": ACCOUNT,
    "reservation": "DEMO-BOOK-001", "period": "2026-12", "amount": "125000.00",
    "currency": "COP", "supplier": "HOTEL-FICTICIO",
}
CASES = {
    "T01": {"description": "Sesión válida y factura disponible", "expected": "completed"},
    "T03": {"description": "Solo comprobante; factura no disponible", "expected": "pending_document"},
    "T04": {"description": "Repetición de la factura T01 sin duplicados", "expected": "completed"},
    "T05": {"description": "Sesión vencida; detenerse y solicitar intervención", "expected": "needs_input"},
}
DUMMY_USER = "daniel@demo.invalid"
DUMMY_PASSWORD = "solo-laboratorio-123"
COOKIE = "lab_session"
VALID_COOKIE = "fictitious-session-valid"


def pdf_bytes(receipt=False, overrides=None):
    invoice = {**INVOICE, **(overrides or {})}
    out = BytesIO()
    # Stable binary across runs: hashes measure integrity, not generation time.
    c = canvas.Canvas(out, pagesize=A4, invariant=1)
    c.setTitle("Documento ficticio del laboratorio Inflight")
    c.setFillColor(HexColor("#15384D"))
    c.rect(0, 748, 595, 94, fill=1, stroke=0)
    c.setFillColorRGB(1, 1, 1)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(48, 795, "INFLIGHT | LABORATORIO")
    c.setFont("Helvetica", 11)
    c.drawString(48, 771, "DATOS FICTICIOS - SIN VALIDEZ FISCAL")
    c.setFillColor(HexColor("#15384D"))
    c.setFont("Helvetica-Bold", 19)
    c.drawString(48, 704, "COMPROBANTE" if receipt else "FACTURA FICTICIA")
    c.setFont("Helvetica", 12)
    fields = {"TYPE": "RECEIPT" if receipt else "INVOICE", **invoice}
    for y, (key, value) in zip(range(662, 365, -28), fields.items()):
        c.drawString(48, y, f"{key}: {value}")
    c.setFont("Helvetica", 10)
    c.drawString(48, 320, "Este archivo prueba descarga, validación e idempotencia.")
    c.drawString(48, 300, "No corresponde a una persona, empresa, reserva o pago real.")
    c.showPage()
    c.save()
    return out.getvalue()
