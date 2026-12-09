
from sqlalchemy.orm import Session

from app.models.expense import Expense
from app.schemas.expense import ExpenseCreate, ExpenseUpdate


# CREATE
def create_expense(db: Session, expense: ExpenseCreate):
    db_expense = Expense(**expense.model_dump())

    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)

    return db_expense


# READ ALL
def get_all_expenses(db: Session):
    return db.query(Expense).all()


# READ BY ID
def get_expense_by_id(db: Session, expense_id: int):
    return db.get(Expense, expense_id)


# UPDATE
def update_expense(
    db: Session,
    expense_id: int,
    expense: ExpenseUpdate
):
    db_expense = db.get(Expense, expense_id)

    if db_expense is None:
        return None

    expense_data = expense.model_dump()

    for key, value in expense_data.items():
        setattr(db_expense, key, value)

    db.commit()
    db.refresh(db_expense)

    return db_expense


# DELETE
def delete_expense(db: Session, expense_id: int):
    db_expense = db.get(Expense, expense_id)

    if db_expense is None:
        return False

    db.delete(db_expense)
    db.commit()

    return True
