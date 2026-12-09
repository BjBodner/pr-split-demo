"""Money helpers. Amounts are Decimal, rounded half-up to cents."""
from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")
SYMBOLS = {"USD": "$", "EUR": "€", "GBP": "£", "ILS": "₪"}


def to_money(value) -> Decimal:
    """Parse a number or string into a Decimal rounded to cents."""
    return Decimal(str(value)).quantize(CENT, rounding=ROUND_HALF_UP)


def format_money(value, currency: str = "USD") -> str:
    """Format an amount for display, e.g. 1234.5 -> '$1,234.50'."""
    amount = to_money(value)
    sign = "-" if amount < 0 else ""
    symbol = SYMBOLS.get(currency, currency + " ")
    return f"{sign}{symbol}{abs(amount):,.2f}"
