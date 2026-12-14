from decimal import Decimal
from datetime import date

from app.domain.entities.expense import Expense
from app.application.ports.expense_repository import ExpenseRepository
from app.application.ports.cache_repository import CacheRepository


class UpdateExpenseUseCase:

    def __init__(
        self,
        repository: ExpenseRepository,
        cache_repository: CacheRepository
    ):
        self.repository = repository
        self.cache_repository = cache_repository

    def execute(
        self,
        expense_id: int,
        user_id: int,
        title: str,
        amount: Decimal,
        expense_date: date,
        category_id: int,
        description: str | None,
        is_paid: bool
    ) -> Expense | None:

        expense = Expense(
            id=expense_id,
            user_id=user_id,
            title=title,
            amount=amount,
            expense_date=expense_date,
            category_id=category_id,
            description=description,
            is_paid=is_paid
        )

        updated_expense = self.repository.update(
            expense,
            user_id
        )

        if updated_expense is not None:
            self.cache_repository.delete_pattern(
                f"monthly_summary:{user_id}:*"
            )

        return updated_expense