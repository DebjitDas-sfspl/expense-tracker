from decimal import Decimal

from app.application.ports.budget_repository import BudgetRepository
from app.application.ports.expense_repository import ExpenseRepository


class GetBudgetStatusUseCase:

    def __init__(
        self,
        budget_repository: BudgetRepository,
        expense_repository: ExpenseRepository
    ):
        self.budget_repository = budget_repository
        self.expense_repository = expense_repository

    def execute(
        self,
        user_id: int,
        category_id: int,
        year: int,
        month: int
    ) -> dict:

        if year < 2000 or year > 2100:
            raise ValueError("Invalid year")

        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12")

        budget = self.budget_repository.get_by_category_month(
            user_id=user_id,
            category_id=category_id,
            year=year,
            month=month
        )

        if budget is None:
            raise ValueError("Budget not found for this category and month")

        spent_amount = self.expense_repository.get_category_month_total(
            user_id=user_id,
            category_id=category_id,
            year=year,
            month=month
        )

        remaining_amount = budget.amount - spent_amount

        return {
            "budget_id": budget.id,
            "category_id": budget.category_id,
            "year": budget.year,
            "month": budget.month,
            "budget_amount": budget.amount,
            "spent_amount": spent_amount,
            "remaining_amount": remaining_amount,
            "is_over_budget": spent_amount > budget.amount
        }