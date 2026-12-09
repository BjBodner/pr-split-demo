"""Plain-text invoice."""
from .models import Invoice
from .money import fmt_amt
from .tax import discount_amount, grand_total, tax_amount

WIDTH = 48


def render_text(invoice: Invoice) -> str:
    c = invoice.currency
    lines = [f"INVOICE {invoice.number}".center(WIDTH), "",
             f"Bill to: {invoice.customer}",
             f"Issued:  {invoice.issued.isoformat()}    Due: {invoice.due.isoformat()}", "-" * WIDTH]
    for item in invoice.items:
        left = f"{item.description} x{item.quantity}"
        lines.append(f"{left:<34}{fmt_amt(item.total, c):>14}")
    lines.append("-" * WIDTH)
    lines.append(f"{'Subtotal':<34}{fmt_amt(invoice.subtotal, c):>14}")
    if invoice.tax_pct:
        lines.append(f"{f'Tax {invoice.tax_pct}%':<34}{fmt_amt(tax_amount(invoice), c):>14}")
    if invoice.discount_pct:
        lines.append(f"{f'Discount {invoice.discount_pct}%':<34}{fmt_amt(-discount_amount(invoice), c):>14}")
    lines.append(f"{'TOTAL':<34}{fmt_amt(grand_total(invoice), c):>14}")
    if invoice.paid:
        lines.append("PAID".center(WIDTH))
    return "\n".join(lines)
