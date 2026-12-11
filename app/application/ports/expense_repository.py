from abc import ABC, abstractmethod
from app.domain.entities.expense import Expense


class ExpenseRepository(ABC):

    @abstractmethod
    def create(self, expense: Expense) -> Expense:
        pass

    @abstractmethod
    def get_by_id(self, expense_id: int, user_id: int) -> Expense | None:
        pass

    @abstractmethod
    def get_all(self, user_id: int) -> list[Expense]:
        pass

    @abstractmethod
    def update(self, expense: Expense, user_id: int) -> Expense | None:
        pass

    @abstractmethod
    def delete(self, expense_id: int, user_id: int) -> bool:
        pass