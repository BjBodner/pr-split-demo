"""Export invoices as CSV, JSON or Markdown."""
import csv
import io
import json

from .models import Invoice
from .money import format_money
from .tax import discount_amount, grand_total, tax_amount

CSV_COLUMNS = ["number", "customer", "issued", "due", "currency", "description", "quantity", "unit_price",
               "line_total", "subtotal", "discount_pct", "discount", "tax_pct", "tax", "total", "paid"]


def _record(invoice: Invoice) -> dict:
    """An invoice with its computed amounts. Amounts are strings, so no precision is lost."""
    return {
        "number": invoice.number,
        "customer": invoice.customer,
        "issued": invoice.issued.isoformat(),
        "due": invoice.due.isoformat(),
        "currency": invoice.currency,
        "items": [{"description": i.description, "quantity": i.quantity,
                   "unit_price": str(i.unit_price), "line_total": str(i.total)} for i in invoice.items],
        "subtotal": str(invoice.subtotal),
        "discount_pct": str(invoice.discount_pct),
        "discount": str(discount_amount(invoice)),
        "tax_pct": str(invoice.tax_pct),
        "tax": str(tax_amount(invoice)),
        "total": str(grand_total(invoice)),
        "paid": invoice.paid,
    }


def to_csv(invoices: list[Invoice]) -> str:
    """One row per line item; the invoice's own fields and totals repeat on each row."""
    out = io.StringIO()
    writer = csv.DictWriter(out, CSV_COLUMNS, lineterminator="\n")
    writer.writeheader()
    for invoice in invoices:
        record = _record(invoice)
        items = record.pop("items") or [{}]
        record["paid"] = "true" if invoice.paid else "false"
        writer.writerows({**record, **item} for item in items)
    return out.getvalue()


def to_json(invoices: list[Invoice] | Invoice) -> str:
    """An object for a single invoice, an array for a list."""
    if isinstance(invoices, Invoice):
        data = _record(invoices)
    else:
        data = [_record(i) for i in invoices]
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def _cell(text: str) -> str:
    return " ".join(text.splitlines()).replace("|", "\\|")


def _markdown_invoice(invoice: Invoice) -> str:
    c = invoice.currency
    lines = [f"# Invoice {invoice.number}", "",
             f"- Bill to: {invoice.customer}",
             f"- Issued: {invoice.issued.isoformat()}",
             f"- Due: {invoice.due.isoformat()}",
             f"- Status: {'Paid' if invoice.paid else 'Unpaid'}", "",
             "| Description | Quantity | Unit price | Amount |",
             "|---|---:|---:|---:|"]
    for item in invoice.items:
        lines.append(f"| {_cell(item.description)} | {item.quantity} | "
                     f"{format_money(item.unit_price, c)} | {format_money(item.total, c)} |")
    lines.append(f"| Subtotal | | | {format_money(invoice.subtotal, c)} |")
    if invoice.discount_pct:
        lines.append(f"| Discount {invoice.discount_pct}% | | | {format_money(-discount_amount(invoice), c)} |")
    if invoice.tax_pct:
        lines.append(f"| Tax {invoice.tax_pct}% | | | {format_money(tax_amount(invoice), c)} |")
    lines.append(f"| **TOTAL** | | | **{format_money(grand_total(invoice), c)}** |")
    return "\n".join(lines) + "\n"


def to_markdown(invoices: list[Invoice]) -> str:
    return "\n".join(_markdown_invoice(i) for i in invoices)
