from datetime import date

from app.domain.entities.expense import Expense
from app.application.ports.expense_repository import ExpenseRepository


class GetAllExpensesUseCase:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(
        self,
        user_id: int,
        date_from: date | None = None,
        date_to: date | None = None,
        category_id: int | None = None,
        skip: int = 0,
        limit: int = 100
    ) -> list[Expense]:

        if date_from and date_to and date_from > date_to:
            raise ValueError("Start date cannot be after end date")

        if skip < 0:
            raise ValueError("Skip cannot be negative")

        if limit < 1 or limit > 100:
            raise ValueError("Limit must be between 1 and 100")

        return self.repository.get_all(
            user_id=user_id,
            date_from=date_from,
            date_to=date_to,
            category_id=category_id,
            skip=skip,
            limit=limit
        )