
from fastapi import APIRouter, HTTPException, status, Depends, Query
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.api.dependencies import get_current_user
from app.domain.entities.user import User

from app.adapters.persistence.sqlalchemy_budget_repository import (
    SQLAlchemyBudgetRepository
)
from app.adapters.persistence.sqlalchemy_expense_repository import (
    SQLAlchemyExpenseRepository
)

from app.application.use_cases.create_budget import CreateBudgetUseCase
from app.application.use_cases.get_budget import GetBudgetUseCase
from app.application.use_cases.get_all_budgets import GetAllBudgetsUseCase
from app.application.use_cases.update_budget import UpdateBudgetUseCase
from app.application.use_cases.delete_budget import DeleteBudgetUseCase
from app.application.use_cases.get_budget_status import GetBudgetStatusUseCase

from app.schemas.budget import (
    BudgetCreate,
    BudgetUpdate,
    BudgetResponse,
    BudgetStatusResponse
)

router = APIRouter(prefix="/budgets", tags=["Budgets"])


# CREATE BUDGET
@router.post(
    "/",
    response_model=BudgetResponse,
    status_code=status.HTTP_201_CREATED
)
def create_budget(
    budget: BudgetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = SQLAlchemyBudgetRepository(db)
    use_case = CreateBudgetUseCase(repository)

    try:
        return use_case.execute(
            user_id=current_user.id,
            **budget.model_dump()
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))


# GET ALL BUDGETS FOR A MONTH
@router.get("/", response_model=list[BudgetResponse])
def get_all_budgets(
    year: int = Query(..., ge=2000, le=2100),
    month: int = Query(..., ge=1, le=12),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = SQLAlchemyBudgetRepository(db)
    use_case = GetAllBudgetsUseCase(repository)

    return use_case.execute(
        user_id=current_user.id,
        year=year,
        month=month
    )


# GET BUDGET BY ID
@router.get("/{budget_id}", response_model=BudgetResponse)
def get_budget(
    budget_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = SQLAlchemyBudgetRepository(db)
    use_case = GetBudgetUseCase(repository)

    budget = use_case.execute(
        budget_id=budget_id,
        user_id=current_user.id
    )

    if budget is None:
        raise HTTPException(status_code=404, detail="Budget not found")

    return budget


# UPDATE BUDGET
@router.put("/{budget_id}", response_model=BudgetResponse)
def update_budget(
    budget_id: int,
    budget: BudgetUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = SQLAlchemyBudgetRepository(db)
    use_case = UpdateBudgetUseCase(repository)

    try:
        updated_budget = use_case.execute(
            budget_id=budget_id,
            user_id=current_user.id,
            **budget.model_dump()
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))

    if updated_budget is None:
        raise HTTPException(status_code=404, detail="Budget not found")

    return updated_budget


# DELETE BUDGET
@router.delete("/{budget_id}")
def delete_budget(
    budget_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    repository = SQLAlchemyBudgetRepository(db)
    use_case = DeleteBudgetUseCase(repository)

    deleted = use_case.execute(
        budget_id=budget_id,
        user_id=current_user.id
    )

    if not deleted:
        raise HTTPException(status_code=404, detail="Budget not found")

    return {"message": "Budget deleted successfully"}


# GET BUDGET STATUS
@router.get("/status", response_model=BudgetStatusResponse)
def get_budget_status(
    category_id: int = Query(..., gt=0),
    year: int = Query(..., ge=2000, le=2100),
    month: int = Query(..., ge=1, le=12),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    budget_repository = SQLAlchemyBudgetRepository(db)
    expense_repository = SQLAlchemyExpenseRepository(db)

    use_case = GetBudgetStatusUseCase(
        budget_repository=budget_repository,
        expense_repository=expense_repository
    )

    try:
        result = use_case.execute(
            user_id=current_user.id,
            category_id=category_id,
            year=year,
            month=month
        )
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))

    from app.models.category import Category

    category = db.get(Category, category_id)

    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")

    return {
        **result,
        "category_name": category.name
    }
