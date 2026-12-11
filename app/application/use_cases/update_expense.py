
from decimal import Decimal

from app.domain.entities.expense import Expense
from app.application.ports.expense_repository import ExpenseRepository


class UpdateExpenseUseCase:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(
        self,
        expense_id: int,
        user_id: int,
        title: str,
        amount: Decimal,
        category: str,
        description: str | None,
        is_paid: bool
    ) -> Expense | None:

        expense = Expense(
            id=expense_id,
            user_id=user_id,
            title=title,
            amount=amount,
            category=category,
            description=description,
            is_paid=is_paid
        )

        return self.repository.update(expense, user_id)
