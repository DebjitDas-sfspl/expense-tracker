from dataclasses import dataclass
from decimal import Decimal
from datetime import date

@dataclass
class Expense:
    id: int | None
    user_id: int
    title: str
    amount: Decimal
    expense_date: date
    category_id: int
    description: str | None
    is_paid: bool
