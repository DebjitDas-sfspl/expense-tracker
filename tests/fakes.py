
from app.domain.entities.expense import Expense
from app.application.ports.expense_repository import ExpenseRepository


class FakeExpenseRepository(ExpenseRepository):

    def __init__(self):
        self.expenses: list[Expense] = []
        self.next_id = 1

    def create(self, expense: Expense) -> Expense:
        expense.id = self.next_id
        self.next_id += 1

        self.expenses.append(expense)
        return expense

    def get_by_id(self, expense_id: int, user_id: int) -> Expense | None:
        for expense in self.expenses:
            if expense.id == expense_id and expense.user_id == user_id:
                return expense
        return None

    def get_all(self, user_id: int) -> list[Expense]:
        return [
            expense for expense in self.expenses
            if expense.user_id == user_id
        ]

    def update(self, expense: Expense, user_id: int) -> Expense | None:
        for index, existing in enumerate(self.expenses):
            if existing.id == expense.id and existing.user_id == user_id:
                self.expenses[index] = expense
                return expense
        return None

    def delete(self, expense_id: int, user_id: int) -> bool:
        for expense in self.expenses:
            if expense.id == expense_id and expense.user_id == user_id:
                self.expenses.remove(expense)
                return True
        return False
