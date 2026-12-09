from decimal import Decimal

from invoicer.money import fmt_amt, to_money


def test_to_money_rounds_half_up():
    assert to_money("2.675") == Decimal("2.68")


def test_fmt_amt_thousands_and_symbol():
    assert fmt_amt(1234.5) == "$1,234.50"
    assert fmt_amt(-3, "EUR") == "-€3.00"
    assert fmt_amt(7, "CHF") == "CHF 7.00"
