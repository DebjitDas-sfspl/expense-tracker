from app.application.ports.budget_repository import BudgetRepository


class DeleteBudgetUseCase:

    def __init__(self, repository: BudgetRepository):
        self.repository = repository

    def execute(self, budget_id: int, user_id: int) -> bool:
        return self.repository.delete(budget_id, user_id)