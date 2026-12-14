from abc import ABC, abstractmethod
from app.domain.entities.budget import Budget


class BudgetRepository(ABC):

    @abstractmethod
    def create(self, budget: Budget) -> Budget:
        pass

    @abstractmethod
    def get_by_id(
        self,
        budget_id: int,
        user_id: int
    ) -> Budget | None:
        pass

    @abstractmethod
    def get_by_category_month(
        self,
        user_id: int,
        category_id: int,
        year: int,
        month: int
    ) -> Budget | None:
        pass

    @abstractmethod
    def get_all(
        self,
        user_id: int,
        year: int,
        month: int
    ) -> list[Budget]:
        pass

    @abstractmethod
    def update(self, budget: Budget, user_id: int) -> Budget | None:
        pass

    @abstractmethod
    def delete(self, budget_id: int, user_id: int) -> bool:
        pass