import json

from app.application.ports.expense_repository import ExpenseRepository
from app.application.ports.cache_repository import CacheRepository


class GetMonthlyExpenseSummaryUseCase:

    def __init__(
        self,
        repository: ExpenseRepository,
        cache_repository: CacheRepository
    ):
        self.repository = repository
        self.cache_repository = cache_repository

    def execute(
        self,
        user_id: int,
        year: int,
        month: int,
        category_id: int | None = None
    ):
        if year < 2000 or year > 2100:
            raise ValueError("Invalid year")

        if month < 1 or month > 12:
            raise ValueError("Month must be between 1 and 12")

        category_key = category_id if category_id is not None else "all"

        cache_key = (
            f"monthly_summary:{user_id}:{year}:{month}:{category_key}"
        )

        cached_data = self.cache_repository.get(cache_key)

        if cached_data is not None:
            return json.loads(cached_data)

        summary = self.repository.get_monthly_summary(
            user_id=user_id,
            year=year,
            month=month,
            category_id=category_id
        )

        self.cache_repository.set(
            key=cache_key,
            value=json.dumps(summary, default=str),
            ttl_seconds=300
        )

        return summary