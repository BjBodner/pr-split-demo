"""Totals across many invoices."""
from collections import defaultdict
from decimal import Decimal

from .models import Invoice
from .money import format_money
from .tax import grand_total


def outstanding_by_customer(invoices: list[Invoice]) -> dict[str, Decimal]:
    owed: dict[str, Decimal] = defaultdict(lambda: Decimal("0"))
    for inv in invoices:
        if not inv.paid:
            owed[inv.customer] += grand_total(inv)
    return dict(owed)


def summary(invoices: list[Invoice], currency: str = "USD") -> str:
    owed = outstanding_by_customer(invoices)
    rows = [f"{name:<24}{format_money(total, currency):>14}" for name, total in sorted(owed.items())]
    total = sum(owed.values(), Decimal("0"))
    return "\n".join(rows + ["-" * 38, f"{'Outstanding':<24}{format_money(total, currency):>14}"])
