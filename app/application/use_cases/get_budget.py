from app.domain.entities.budget import Budget
from app.application.ports.budget_repository import BudgetRepository


class GetBudgetUseCase:

    def __init__(self, repository: BudgetRepository):
        self.repository = repository

    def execute(self, budget_id: int, user_id: int) -> Budget | None:
        return self.repository.get_by_id(budget_id, user_id)