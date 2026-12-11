
from fastapi import APIRouter, HTTPException, status, Depends

from app.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse
)

from app.api.dependencies import (
    get_current_user,
    get_create_expense_use_case,
    get_expense_use_case,
    get_all_expenses_use_case,
    get_update_expense_use_case,
    get_delete_expense_use_case
)

from app.domain.entities.user import User

from app.application.use_cases.create_expense import CreateExpenseUseCase
from app.application.use_cases.get_expense import GetExpenseUseCase
from app.application.use_cases.get_all_expenses import GetAllExpensesUseCase
from app.application.use_cases.update_expense import UpdateExpenseUseCase
from app.application.use_cases.delete_expense import DeleteExpenseUseCase


router = APIRouter(prefix="/expenses", tags=["Expenses"])


# CREATE EXPENSE
@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED
)
def create_expense(
    expense: ExpenseCreate,
    current_user: User = Depends(get_current_user),
    use_case: CreateExpenseUseCase = Depends(
        get_create_expense_use_case
    )
):
    return use_case.execute(
        user_id=current_user.id,
        **expense.model_dump()
    )


# GET ALL EXPENSES
@router.get(
    "/",
    response_model=list[ExpenseResponse]
)
def get_all_expenses(
    current_user: User = Depends(get_current_user),
    use_case: GetAllExpensesUseCase = Depends(
        get_all_expenses_use_case
    )
):
    return use_case.execute(user_id=current_user.id)


# GET EXPENSE BY ID
@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def get_expense(
    expense_id: int,
    current_user: User = Depends(get_current_user),
    use_case: GetExpenseUseCase = Depends(
        get_expense_use_case
    )
):
    expense = use_case.execute(
        expense_id=expense_id,
        user_id=current_user.id
    )

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return expense


# UPDATE EXPENSE
@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
def update_expense(
    expense_id: int,
    expense: ExpenseUpdate,
    current_user: User = Depends(get_current_user),
    use_case: UpdateExpenseUseCase = Depends(
        get_update_expense_use_case
    )
):
    updated_expense = use_case.execute(
        expense_id=expense_id,
        user_id=current_user.id,
        **expense.model_dump()
    )

    if updated_expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return updated_expense


# DELETE EXPENSE
@router.delete("/{expense_id}")
def delete_expense(
    expense_id: int,
    current_user: User = Depends(get_current_user),
    use_case: DeleteExpenseUseCase = Depends(
        get_delete_expense_use_case
    )
):
    deleted = use_case.execute(
        expense_id=expense_id,
        user_id=current_user.id
    )

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return {"message": "Expense deleted successfully"}
