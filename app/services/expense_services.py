
from app.models.expense import Expense


# In-memory storage
expenses = {}

# Auto-increment ID
next_id = 1


def create_expense(expense: Expense):
    global next_id

    expense_data = expense.model_dump()

    expense_data["id"] = next_id

    expenses[next_id] = expense_data

    next_id += 1

    return expense_data


def get_all_expenses():
    return list(expenses.values())


def get_expense_by_id(expense_id: int):
    return expenses.get(expense_id)


def update_expense(expense_id: int, expense: Expense):
    if expense_id not in expenses:
        return None

    expense_data = expense.model_dump()
    expense_data["id"] = expense_id

    expenses[expense_id] = expense_data

    return expense_data


def delete_expense(expense_id: int):
    if expense_id not in expenses:
        return None

    return expenses.pop(expense_id)
