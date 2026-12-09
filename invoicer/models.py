"""Invoice data model."""
from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

from .money import format_money, to_money


@dataclass
class LineItem:
    description: str
    quantity: int
    unit_price: Decimal

    def __post_init__(self):
        self.unit_price = to_money(self.unit_price)
        if self.quantity <= 0:
            raise ValueError("quantity must be positive")

    @property
    def total(self) -> Decimal:
        return to_money(self.unit_price * self.quantity)

    def __str__(self) -> str:
        return f"{self.description} x{self.quantity} @ {format_money(self.unit_price)}"


@dataclass
class Invoice:
    number: str
    customer: str
    issued: date
    due: date
    currency: str = "USD"
    items: list[LineItem] = field(default_factory=list)
    discount_pct: Decimal = Decimal("0")
    tax_pct: Decimal = Decimal("0")
    paid: bool = False

    @property
    def subtotal(self) -> Decimal:
        return to_money(sum((i.total for i in self.items), Decimal("0")))

    @classmethod
    def from_dict(cls, d: dict) -> "Invoice":
        return cls(
            number=d["number"],
            customer=d["customer"],
            issued=date.fromisoformat(d["issued"]),
            due=date.fromisoformat(d["due"]),
            currency=d.get("currency", "USD"),
            items=[LineItem(i["description"], int(i["quantity"]), Decimal(str(i["unit_price"]))) for i in d["items"]],
            discount_pct=Decimal(str(d.get("discount_pct", 0))),
            tax_pct=Decimal(str(d.get("tax_pct", 0))),
            paid=bool(d.get("paid", False)),
        )
