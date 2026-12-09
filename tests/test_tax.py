from decimal import Decimal

from invoicer.tax import discount_amount, grand_total, tax_amount


def test_tax(invoice):
    assert tax_amount(invoice) == Decimal("25.00")


def test_total_without_discount(invoice):
    assert grand_total(invoice) == Decimal("275.00")


def test_discount_comes_off_before_tax(invoice):
    invoice.discount_pct = Decimal("20")
    assert discount_amount(invoice) == Decimal("50.00")
    assert tax_amount(invoice) == Decimal("20.00")
    assert grand_total(invoice) == Decimal("220.00")
