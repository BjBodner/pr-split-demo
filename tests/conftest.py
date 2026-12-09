from datetime import date
from decimal import Decimal

import pytest

from invoicer import Invoice, LineItem


@pytest.fixture
def invoice():
    return Invoice(number="T-1", customer="Acme", issued=date(2026, 11, 1), due=date(2026, 11, 15),
                   items=[LineItem("Work", 2, Decimal("100")), LineItem("Extra", 1, Decimal("50"))],
                   tax_pct=Decimal("10"), discount_pct=Decimal("0"))
