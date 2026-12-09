from decimal import Decimal

from invoicer.money import format_money, to_money


def test_to_money_rounds_half_up():
    assert to_money("2.675") == Decimal("2.68")


def test_format_money_thousands_and_symbol():
    assert format_money(1234.5) == "$1,234.50"
    assert format_money(-3, "EUR") == "-€3.00"
    assert format_money(7, "CHF") == "CHF 7.00"
