from app.domain.entities.budget import Budget
from app.application.ports.budget_repository import BudgetRepository


class GetAllBudgetsUseCase:

    def __init__(self, repository: BudgetRepository):
        self.repository = repository

    def execute(
        self,
        user_id: int,
        year: int,
        month: int
    ) -> list[Budget]:

        if year < 2000 or year > 2100:
            raise ValueError("Invalid year")

        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12")

        return self.repository.get_all(user_id, year, month)