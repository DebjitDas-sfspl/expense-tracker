
from fastapi import APIRouter, HTTPException, status

from app.models.expense import Expense
from app.services import expense_services


router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


# CREATE expense
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_expense(expense: Expense):
    return expense_services.create_expense(expense)


# GET all expenses
@router.get("/")
def get_all_expenses():
    return expense_services.get_all_expenses()


# GET expense by ID
@router.get("/{expense_id}")
def get_expense(expense_id: int):
    expense = expense_services.get_expense_by_id(expense_id)

    if expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return expense


# UPDATE expense
@router.put("/{expense_id}")
def update_expense(expense_id: int, expense: Expense):
    updated_expense = expense_services.update_expense(
        expense_id, expense
    )

    if updated_expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return updated_expense


# DELETE expense
@router.delete("/{expense_id}")
def delete_expense(expense_id: int):
    deleted_expense = expense_services.delete_expense(expense_id)

    if deleted_expense is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Expense not found"
        )

    return {
        "message": "Expense deleted successfully",
        "deleted_expense": deleted_expense
    }
