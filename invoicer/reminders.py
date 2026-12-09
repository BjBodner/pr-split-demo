"""Payment reminders for overdue invoices."""
from datetime import date

from .models import Invoice
from .money import format_money
from .tax import grand_total


def days_overdue(invoice: Invoice, today: date) -> int:
    return max(0, (today - invoice.due).days)


def reminder(invoice: Invoice, today: date) -> str | None:
    """A reminder message, or None if nothing is owed yet."""
    if invoice.paid:
        return None
    late = days_overdue(invoice, today)
    if late == 0:
        return None
    amount = format_money(grand_total(invoice), invoice.currency)
    tone = "a friendly reminder" if late <= 14 else "a second reminder"
    return (f"Hi {invoice.customer}, this is {tone} that invoice {invoice.number} "
            f"for {amount} was due on {invoice.due.isoformat()} ({late} days ago).")
