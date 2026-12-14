
from fastapi import Depends
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException, status

from app.db.database import get_db
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import InvalidTokenError
from app.core.security import decode_access_token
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
from app.domain.entities.user import User

from app.application.use_cases.login_user import LoginUserUseCase

from app.db.redis import redis_client
from app.adapters.cache.redis_cache_repository import (
    RedisCacheRepository
)
from app.application.use_cases.get_monthly_expense_summary import (
    GetMonthlyExpenseSummaryUseCase
)


oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/auth/login"
)

def get_create_expense_use_case(
    db: Session = Depends(get_db)
) -> CreateExpenseUseCase:

    repository = SQLAlchemyExpenseRepository(db)
    cache_repository = RedisCacheRepository(redis_client)

    return CreateExpenseUseCase(
        repository=repository,
        cache_repository=cache_repository
    )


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
    cache_repository = RedisCacheRepository(redis_client)

    return UpdateExpenseUseCase(
        repository=repository,
        cache_repository=cache_repository
    )

def get_delete_expense_use_case(
    db: Session = Depends(get_db)
) -> DeleteExpenseUseCase:

    repository = SQLAlchemyExpenseRepository(db)
    cache_repository = RedisCacheRepository(redis_client)

    return DeleteExpenseUseCase(
        repository=repository,
        cache_repository=cache_repository
    )
    
def get_register_user_use_case(
    db: Session = Depends(get_db)
) -> RegisterUserUseCase:

    repository = SQLAlchemyUserRepository(db)

    return RegisterUserUseCase(repository)

def get_login_user_use_case(
    db: Session = Depends(get_db)
) -> LoginUserUseCase:

    repository = SQLAlchemyUserRepository(db)

    return LoginUserUseCase(repository)

    
def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
) -> User:

    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"}
    )

    try:
        payload = decode_access_token(token)
        user_id = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        user_id = int(user_id)

    except (InvalidTokenError, ValueError, TypeError):
        raise credentials_exception

    repository = SQLAlchemyUserRepository(db)
    user = repository.get_by_id(user_id)

    if user is None or not user.is_active:
        raise credentials_exception

    return user


def get_monthly_expense_summary_use_case(
    db: Session = Depends(get_db)
) -> GetMonthlyExpenseSummaryUseCase:

    expense_repository = SQLAlchemyExpenseRepository(db)
    cache_repository = RedisCacheRepository(redis_client)

    return GetMonthlyExpenseSummaryUseCase(
        repository=expense_repository,
        cache_repository=cache_repository
    )