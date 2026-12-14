from decimal import Decimal
from pydantic import BaseModel


class CategorySummary(BaseModel):
    category_id: int
    category_name: str
    total_amount: Decimal


class MonthlyExpenseSummary(BaseModel):
    year: int
    month: int
    total_amount: Decimal
    category_breakdown: list[CategorySummary]