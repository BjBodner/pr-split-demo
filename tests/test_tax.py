from decimal import Decimal

from invoicer.tax import grand_total, tax_amount


def test_tax(invoice):
    assert tax_amount(invoice) == Decimal("25.00")


def test_total_without_discount(invoice):
    assert grand_total(invoice) == Decimal("275.00")
