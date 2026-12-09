"""Discounts and tax."""
from decimal import Decimal

from .models import Invoice
from .money import to_money


def tax_amount(invoice: Invoice) -> Decimal:
    """Tax on the invoice."""
    return to_money(invoice.subtotal * invoice.tax_pct / 100)


def discount_amount(invoice: Invoice) -> Decimal:
    """Discount taken off the invoice."""
    return to_money((invoice.subtotal + tax_amount(invoice)) * invoice.discount_pct / 100)


def grand_total(invoice: Invoice) -> Decimal:
    """What the customer pays."""
    return to_money(invoice.subtotal + tax_amount(invoice) - discount_amount(invoice))
