from sqlalchemy.orm import Session
from sqlalchemy import select

from app.application.ports.budget_repository import BudgetRepository
from app.domain.entities.budget import Budget as DomainBudget
from app.models.budget import Budget as BudgetModel
from app.models.category import Category


class SQLAlchemyBudgetRepository(BudgetRepository):

    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def _to_domain(db_budget: BudgetModel) -> DomainBudget:
        return DomainBudget(
            id=db_budget.id,
            user_id=db_budget.user_id,
            category_id=db_budget.category_id,
            year=db_budget.year,
            month=db_budget.month,
            amount=db_budget.amount
        )

    # CREATE
    def create(self, budget: DomainBudget) -> DomainBudget:

        category_statement = select(Category).where(
            Category.id == budget.category_id
        )

        category = self.db.execute(
            category_statement
        ).scalar_one_or_none()

        if category is None:
            raise ValueError("Category not found")

        db_budget = BudgetModel(
            user_id=budget.user_id,
            category_id=budget.category_id,
            year=budget.year,
            month=budget.month,
            amount=budget.amount
        )

        self.db.add(db_budget)
        self.db.commit()
        self.db.refresh(db_budget)

        return self._to_domain(db_budget)

    # READ BY ID
    def get_by_id(
        self,
        budget_id: int,
        user_id: int
    ) -> DomainBudget | None:

        statement = select(BudgetModel).where(
            BudgetModel.id == budget_id,
            BudgetModel.user_id == user_id
        )

        db_budget = self.db.execute(
            statement
        ).scalar_one_or_none()

        if db_budget is None:
            return None

        return self._to_domain(db_budget)

    # READ BY CATEGORY AND MONTH
    def get_by_category_month(
        self,
        user_id: int,
        category_id: int,
        year: int,
        month: int
    ) -> DomainBudget | None:

        statement = select(BudgetModel).where(
            BudgetModel.user_id == user_id,
            BudgetModel.category_id == category_id,
            BudgetModel.year == year,
            BudgetModel.month == month
        )

        db_budget = self.db.execute(
            statement
        ).scalar_one_or_none()

        if db_budget is None:
            return None

        return self._to_domain(db_budget)

    # READ ALL FOR MONTH
    def get_all(
        self,
        user_id: int,
        year: int,
        month: int
    ) -> list[DomainBudget]:

        statement = select(BudgetModel).where(
            BudgetModel.user_id == user_id,
            BudgetModel.year == year,
            BudgetModel.month == month
        )

        db_budgets = self.db.execute(
            statement
        ).scalars().all()

        return [
            self._to_domain(budget)
            for budget in db_budgets
        ]

    # UPDATE
    def update(
        self,
        budget: DomainBudget,
        user_id: int
    ) -> DomainBudget | None:

        statement = select(BudgetModel).where(
            BudgetModel.id == budget.id,
            BudgetModel.user_id == user_id
        )

        db_budget = self.db.execute(
            statement
        ).scalar_one_or_none()

        if db_budget is None:
            return None

        category_statement = select(Category).where(
            Category.id == budget.category_id
        )

        category = self.db.execute(
            category_statement
        ).scalar_one_or_none()

        if category is None:
            raise ValueError("Category not found")

        db_budget.category_id = budget.category_id
        db_budget.year = budget.year
        db_budget.month = budget.month
        db_budget.amount = budget.amount

        self.db.commit()
        self.db.refresh(db_budget)

        return self._to_domain(db_budget)

    # DELETE
    def delete(
        self,
        budget_id: int,
        user_id: int
    ) -> bool:

        statement = select(BudgetModel).where(
            BudgetModel.id == budget_id,
            BudgetModel.user_id == user_id
        )

        db_budget = self.db.execute(
            statement
        ).scalar_one_or_none()

        if db_budget is None:
            return False

        self.db.delete(db_budget)
        self.db.commit()

        return True