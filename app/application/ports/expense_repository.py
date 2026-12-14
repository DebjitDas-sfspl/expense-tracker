from abc import ABC, abstractmethod
from app.domain.entities.expense import Expense
from datetime import date
from decimal import Decimal

class ExpenseRepository(ABC):

    @abstractmethod
    def create(self, expense: Expense) -> Expense:
        pass

    @abstractmethod
    def get_by_id(self, expense_id: int, user_id: int) -> Expense | None:
        pass

    @abstractmethod
    def get_all(self,
    user_id: int,
    date_from: date | None = None,
    date_to: date | None = None,
    category_id: int | None = None,
    skip: int = 0,
    limit: int = 100
    ) -> list[Expense]:
        pass

    @abstractmethod
    def update(self, expense: Expense, user_id: int) -> Expense | None:
        pass

    @abstractmethod
    def delete(self, expense_id: int, user_id: int) -> bool:
        pass

    @abstractmethod
    def get_monthly_summary(
        self,
        user_id: int,
        year: int,
        month: int,
        category_id: int | None = None
    ) -> dict:
        pass

    @abstractmethod
    def get_category_month_total(
        self,
        user_id: int,
        category_id: int,
        year: int,
        month: int
    ) -> Decimal:
        pass