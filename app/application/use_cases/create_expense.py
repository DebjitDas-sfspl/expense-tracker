
from decimal import Decimal

from app.domain.entities.expense import Expense
from app.application.ports.expense_repository import ExpenseRepository


class CreateExpenseUseCase:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(
        self,
        user_id: int,
        title: str,
        amount: Decimal,
        category: str,
        description: str | None,
        is_paid: bool
    ) -> Expense:

        expense = Expense(
            id=None,
            user_id=user_id,
            title=title,
            amount=amount,
            category=category,
            description=description,
            is_paid=is_paid
        )

        return self.repository.create(expense)
