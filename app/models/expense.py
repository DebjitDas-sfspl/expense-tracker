
from pydantic import BaseModel, Field


class Expense(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    amount: float = Field(gt=0)
    category: str
    description: str | None = None
    is_paid: bool = False
