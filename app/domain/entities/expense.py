from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Expense:
    id: int | None
    title: str
    amount: Decimal
    category: str
    description: str | None
    is_paid: bool