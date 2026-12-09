"""Discounts and tax."""
from decimal import Decimal

from .models import Invoice
from .money import to_money


def discount_amount(invoice: Invoice) -> Decimal:
    """Discount taken off the subtotal."""
    return to_money(invoice.subtotal * invoice.discount_pct / 100)


def tax_amount(invoice: Invoice) -> Decimal:
    """Tax on the discounted subtotal."""
    return to_money((invoice.subtotal - discount_amount(invoice)) * invoice.tax_pct / 100)


def grand_total(invoice: Invoice) -> Decimal:
    """What the customer pays."""
    return to_money(invoice.subtotal - discount_amount(invoice) + tax_amount(invoice))
