
from app.application.ports.expense_repository import ExpenseRepository


class DeleteExpenseUseCase:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, expense_id: int, user_id: int) -> bool:
        return self.repository.delete(expense_id, user_id)
