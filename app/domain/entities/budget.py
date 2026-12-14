from dataclasses import dataclass
from decimal import Decimal


@dataclass
class Budget:
    id: int | None
    user_id: int
    category_id: int
    year: int
    month: int
    amount: Decimal