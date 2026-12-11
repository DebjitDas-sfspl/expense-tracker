
from app.domain.entities.expense import Expense
from app.application.ports.expense_repository import ExpenseRepository


class GetAllExpensesUseCase:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, user_id: int) -> list[Expense]:
        return self.repository.get_all(user_id)
