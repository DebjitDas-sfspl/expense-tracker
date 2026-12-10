
from fastapi import Depends
from sqlalchemy.orm import Session

from app.db.database import get_db

from app.adapters.persistence.sqlalchemy_expense_repository import (
    SQLAlchemyExpenseRepository
)

from app.application.use_cases.create_expense import CreateExpenseUseCase
from app.application.use_cases.get_expense import GetExpenseUseCase
from app.application.use_cases.get_all_expenses import GetAllExpensesUseCase
from app.application.use_cases.update_expense import UpdateExpenseUseCase
from app.application.use_cases.delete_expense import DeleteExpenseUseCase
from app.adapters.persistence.sqlalchemy_user_repository import (
    SQLAlchemyUserRepository
)

from app.application.use_cases.register_user import (
    RegisterUserUseCase
)

def get_create_expense_use_case(
    db: Session = Depends(get_db)
) -> CreateExpenseUseCase:
    repository = SQLAlchemyExpenseRepository(db)
    return CreateExpenseUseCase(repository)


def get_expense_use_case(
    db: Session = Depends(get_db)
) -> GetExpenseUseCase:
    repository = SQLAlchemyExpenseRepository(db)
    return GetExpenseUseCase(repository)


def get_all_expenses_use_case(
    db: Session = Depends(get_db)
) -> GetAllExpensesUseCase:
    repository = SQLAlchemyExpenseRepository(db)
    return GetAllExpensesUseCase(repository)


def get_update_expense_use_case(
    db: Session = Depends(get_db)
) -> UpdateExpenseUseCase:
    repository = SQLAlchemyExpenseRepository(db)
    return UpdateExpenseUseCase(repository)


def get_delete_expense_use_case(
    db: Session = Depends(get_db)
) -> DeleteExpenseUseCase:
    repository = SQLAlchemyExpenseRepository(db)
    return DeleteExpenseUseCase(repository)
    
def get_register_user_use_case(
    db: Session = Depends(get_db)
) -> RegisterUserUseCase:

    repository = SQLAlchemyUserRepository(db)

    return RegisterUserUseCase(repository)