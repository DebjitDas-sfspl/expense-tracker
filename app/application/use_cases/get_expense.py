
from app.domain.entities.expense import Expense
from app.application.ports.expense_repository import ExpenseRepository


class GetExpenseUseCase:

    def __init__(self, repository: ExpenseRepository):
        self.repository = repository

    def execute(self, expense_id: int, user_id: int) -> Expense | None:
        return self.repository.get_by_id(expense_id, user_id)
