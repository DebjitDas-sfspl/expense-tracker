from decimal import Decimal

from app.domain.entities.budget import Budget
from app.application.ports.budget_repository import BudgetRepository


class UpdateBudgetUseCase:

    def __init__(self, repository: BudgetRepository):
        self.repository = repository

    def execute(
        self,
        budget_id: int,
        user_id: int,
        category_id: int,
        year: int,
        month: int,
        amount: Decimal
    ) -> Budget | None:

        if year < 2000 or year > 2100:
            raise ValueError("Invalid year")

        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12")

        if amount <= 0:
            raise ValueError("Budget amount must be greater than zero")

        existing_budget = self.repository.get_by_id(
            budget_id=budget_id,
            user_id=user_id
        )

        if existing_budget is None:
            return None

        duplicate = self.repository.get_by_category_month(
            user_id=user_id,
            category_id=category_id,
            year=year,
            month=month
        )

        if duplicate is not None and duplicate.id != budget_id:
            raise ValueError(
                "Budget already exists for this category and month"
            )

        budget = Budget(
            id=budget_id,
            user_id=user_id,
            category_id=category_id,
            year=year,
            month=month,
            amount=amount
        )

        return self.repository.update(
            budget=budget,
            user_id=user_id
        )