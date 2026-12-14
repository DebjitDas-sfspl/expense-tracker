from app.application.ports.expense_repository import ExpenseRepository
from app.application.ports.cache_repository import CacheRepository


class DeleteExpenseUseCase:

    def __init__(
        self,
        repository: ExpenseRepository,
        cache_repository: CacheRepository
    ):
        self.repository = repository
        self.cache_repository = cache_repository

    def execute(self, expense_id: int, user_id: int) -> bool:

        deleted = self.repository.delete(
            expense_id,
            user_id
        )

        if deleted:
            self.cache_repository.delete_pattern(
                f"monthly_summary:{user_id}:*"
            )

        return deleted