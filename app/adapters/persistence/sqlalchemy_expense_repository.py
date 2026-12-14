
from sqlalchemy.orm import Session
from sqlalchemy import select
from datetime import date
from app.application.ports.expense_repository import ExpenseRepository
from app.domain.entities.expense import Expense as DomainExpense
from app.models.expense import Expense as ExpenseModel
from app.models.category import Category
from sqlalchemy import select, func, extract
from decimal import Decimal

class SQLAlchemyExpenseRepository(ExpenseRepository):

    def __init__(self, db: Session):
        self.db = db

    @staticmethod
    def _to_domain(db_expense: ExpenseModel) -> DomainExpense:
        return DomainExpense(
            id=db_expense.id,
            user_id=db_expense.user_id,
            title=db_expense.title,
            amount=db_expense.amount,
            expense_date=db_expense.expense_date,
            category_id=db_expense.category_id,
            description=db_expense.description,
            is_paid=db_expense.is_paid
        )

    # CREATE
    def create(self, expense: DomainExpense) -> DomainExpense:

        category_statement = select(Category).where(
            Category.id == expense.category_id
        )

        category = self.db.execute(
            category_statement
        ).scalar_one_or_none()

        if category is None:
            raise ValueError("Category not found")

        db_expense = ExpenseModel(
            user_id=expense.user_id,
            title=expense.title,
            amount=expense.amount,
            expense_date=expense.expense_date,
            category_id=expense.category_id,
            description=expense.description,
            is_paid=expense.is_paid
        )

        self.db.add(db_expense)
        self.db.commit()
        self.db.refresh(db_expense)

        return self._to_domain(db_expense)

    # READ BY ID
    def get_by_id(
        self,
        expense_id: int,
        user_id: int
    ) -> DomainExpense | None:

        statement = select(ExpenseModel).where(
            ExpenseModel.id == expense_id,
            ExpenseModel.user_id == user_id
        )

        db_expense = self.db.execute(
            statement
        ).scalar_one_or_none()

        if db_expense is None:
            return None

        return self._to_domain(db_expense)

    # READ ALL
  
    def get_all(
    self,
    user_id: int,
    date_from: date | None = None,
    date_to: date | None = None,
    category_id: int | None = None,
    skip: int = 0,
    limit: int = 100
    ) -> list[DomainExpense]:

        statement = select(ExpenseModel).where(
            ExpenseModel.user_id == user_id
        )
        if date_from is not None:
            statement = statement.where(
                ExpenseModel.expense_date >= date_from
            )

        if date_to is not None:
            statement = statement.where(
                ExpenseModel.expense_date <= date_to
            )

        if category_id is not None:
            statement = statement.where(
                ExpenseModel.category_id == category_id
            )

        statement = statement.offset(skip).limit(limit)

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

        db_expense = self.db.execute(
            statement
        ).scalar_one_or_none()

        if db_expense is None:
            return None

        category_statement = select(Category).where(
            Category.id == expense.category_id
        )

        category = self.db.execute(
            category_statement
        ).scalar_one_or_none()

        if category is None:
            raise ValueError("Category not found")

        db_expense.title = expense.title
        db_expense.amount = expense.amount
        db_expense.expense_date = expense.expense_date
        db_expense.category_id = expense.category_id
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

        db_expense = self.db.execute(
            statement
        ).scalar_one_or_none()

        if db_expense is None:
            return False

        self.db.delete(db_expense)
        self.db.commit()

        return True

    def get_monthly_summary(
    self,
    user_id: int,
    year: int,
    month: int,
    category_id: int | None = None
    ) -> dict:

        statement = (
            select(
                ExpenseModel.category_id,
                Category.name.label("category_name"),
                func.sum(ExpenseModel.amount).label("total_amount")
            )
            .join(
                Category,
                ExpenseModel.category_id == Category.id
            )
            .where(
                ExpenseModel.user_id == user_id,
                extract("year", ExpenseModel.expense_date) == year,
                extract("month", ExpenseModel.expense_date) == month
            )
            .group_by(
                ExpenseModel.category_id,
                Category.name
            )
        )

        if category_id is not None:
            statement = statement.where(
                ExpenseModel.category_id == category_id
            )

        results = self.db.execute(statement).all()

        category_breakdown = [
            {
                "category_id": row.category_id,
                "category_name": row.category_name,
                "total_amount": row.total_amount
            }
            for row in results
        ]

        total_amount = sum(
            (item["total_amount"] for item in category_breakdown),
            Decimal("0.00")
        )

        return {
            "total_amount": total_amount,
            "category_breakdown": category_breakdown
        }

    def get_category_month_total(
    self,
    user_id: int,
    category_id: int,
    year: int,
    month: int
    ) -> Decimal:

    

        start_date = date(year, month, 1)

        if month == 12:
            end_date = date(year + 1, 1, 1)
        else:
            end_date = date(year, month + 1, 1)

        statement = select(
            func.coalesce(
                func.sum(ExpenseModel.amount),
                Decimal("0.00")
            )
        ).where(
            ExpenseModel.user_id == user_id,
            ExpenseModel.category_id == category_id,
            ExpenseModel.expense_date >= start_date,
            ExpenseModel.expense_date < end_date
        )

        total = self.db.execute(statement).scalar_one()

        return Decimal(total)