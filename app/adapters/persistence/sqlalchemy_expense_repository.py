
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.application.ports.expense_repository import ExpenseRepository
from app.domain.entities.expense import Expense as DomainExpense
from app.models.expense import Expense as ExpenseModel


class SQLAlchemyExpenseRepository(ExpenseRepository):

    def __init__(self, db: Session):
        self.db = db

    # Convert SQLAlchemy Model into Domain Entity
    @staticmethod
    def _to_domain(db_expense: ExpenseModel) -> DomainExpense:
        return DomainExpense(
            id=db_expense.id,
            user_id=db_expense.user_id,
            title=db_expense.title,
            amount=db_expense.amount,
            category=db_expense.category,
            description=db_expense.description,
            is_paid=db_expense.is_paid
        )

    # CREATE
    def create(self, expense: DomainExpense) -> DomainExpense:

        db_expense = ExpenseModel(
            user_id=expense.user_id,
            title=expense.title,
            amount=expense.amount,
            category=expense.category,
            description=expense.description,
            is_paid=expense.is_paid
        )

        self.db.add(db_expense)
        self.db.commit()
        self.db.refresh(db_expense)

        return self._to_domain(db_expense)

    # READ BY ID
    def get_by_id(self, expense_id: int, user_id: int) -> DomainExpense | None:
        
        statement = select(ExpenseModel).where(
        ExpenseModel.id == expense_id,
        ExpenseModel.user_id == user_id
        )

        db_expense = self.db.get(ExpenseModel, expense_id)

        if db_expense is None:
            return None

        return self._to_domain(db_expense)

    # READ ALL
    def get_all(self, user_id: int) -> list[DomainExpense]:

        statement = select(ExpenseModel).where(
        ExpenseModel.user_id == user_id
        )
        db_expenses = self.db.execute(statement).scalars().all()


        return [
            self._to_domain(expense)
            for expense in db_expenses
        ]

    # UPDATE
    def update(
        self,
        expense: DomainExpense,
        user_id: int
    ) -> DomainExpense | None:

        statement = select(ExpenseModel).where(
            ExpenseModel.id == expense.id,
            ExpenseModel.user_id == user_id
        )

        db_expense = self.db.execute(statement).scalar_one_or_none()

        if db_expense is None:
            return None

        db_expense.title = expense.title
        db_expense.amount = expense.amount
        db_expense.category = expense.category
        db_expense.description = expense.description
        db_expense.is_paid = expense.is_paid

        self.db.commit()
        self.db.refresh(db_expense)

        return self._to_domain(db_expense)

    # DELETE
    def delete(self, expense_id: int, user_id: int) -> bool:

        statement = select(ExpenseModel).where(
        ExpenseModel.id == expense_id,
        ExpenseModel.user_id == user_id
    )

        db_expense = self.db.execute(statement).scalar_one_or_none()

        if db_expense is None:
            return False

        self.db.delete(db_expense)
        self.db.commit()

        return True