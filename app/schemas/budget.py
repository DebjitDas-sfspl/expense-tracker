from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class BudgetCreate(BaseModel):
    category_id: int = Field(gt=0)
    year: int = Field(ge=2000, le=2100)
    month: int = Field(ge=1, le=12)
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )


class BudgetUpdate(BaseModel):
    category_id: int = Field(gt=0)
    year: int = Field(ge=2000, le=2100)
    month: int = Field(ge=1, le=12)
    amount: Decimal = Field(
        gt=0,
        max_digits=12,
        decimal_places=2
    )


class BudgetResponse(BaseModel):
    id: int
    user_id: int
    category_id: int
    year: int
    month: int
    amount: Decimal

    model_config = ConfigDict(from_attributes=True)


class BudgetStatusResponse(BaseModel):
    budget_id: int
    category_id: int
    category_name: str
    year: int
    month: int
    budget_amount: Decimal
    spent_amount: Decimal
    remaining_amount: Decimal
    is_over_budget: bool