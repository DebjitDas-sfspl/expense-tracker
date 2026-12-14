
from decimal import Decimal
from datetime import date
from pydantic import BaseModel, Field, ConfigDict


# Used for creating an expense
class ExpenseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    amount: Decimal = Field(gt=0)
    expense_date: date
    category_id: int = Field(gt=0)
    description: str | None = Field(default=None, max_length=255)
    is_paid: bool = False


# Used for updating an expense
class ExpenseUpdate(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    amount: Decimal = Field(gt=0)
    expense_date: date
    category_id: int = Field(gt=0)
    description: str | None = Field(default=None, max_length=255)
    is_paid: bool = False


# Used for returning expense information
class ExpenseResponse(BaseModel):
    id: int
    title: str
    amount: Decimal
    expense_date: date
    category_id: int
    description: str | None
    is_paid: bool

    model_config = ConfigDict(from_attributes=True)
