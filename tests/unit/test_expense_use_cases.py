
from decimal import Decimal

from app.domain.entities.expense import Expense
from app.application.use_cases.create_expense import CreateExpenseUseCase
from app.application.use_cases.get_expense import GetExpenseUseCase
from app.application.use_cases.get_all_expenses import GetAllExpensesUseCase
from app.application.use_cases.update_expense import UpdateExpenseUseCase
from app.application.use_cases.delete_expense import DeleteExpenseUseCase


def sample_expense():
    return Expense(
        id=None,
        user_id=1,
        title="Grocery",
        amount=Decimal("500.00"),
        category="Food",
        description="Monthly grocery",
        is_paid=True
    )


def test_create_expense(fake_expense_repository):
    use_case = CreateExpenseUseCase(fake_expense_repository)

    result = use_case.execute(
        user_id=1,
        title="Grocery",
        amount=Decimal("500.00"),
        category="Food",
        description="Monthly grocery",
        is_paid=True
    )

    assert result.id == 1
    assert result.title == "Grocery"
    assert result.amount == Decimal("500.00")
    assert result.user_id == 1
    assert len(fake_expense_repository.expenses) == 1


def test_get_expense(fake_expense_repository):
    expense = fake_expense()
    fake_expense_repository.create(expense)

    use_case = GetExpenseUseCase(fake_expense_repository)

    result = use_case.execute(expense_id=1, user_id=1)

    assert result is not None
    assert result.title == "Grocery"


def test_get_expense_not_found(fake_expense_repository):
    use_case = GetExpenseUseCase(fake_expense_repository)

    result = use_case.execute(expense_id=999, user_id=1)

    assert result is None


def test_user_cannot_get_another_users_expense(fake_expense_repository):
    expense = fake_expense()
    fake_expense_repository.create(expense)

    use_case = GetExpenseUseCase(fake_expense_repository)

    result = use_case.execute(expense_id=1, user_id=2)

    assert result is None


def test_get_all_expenses(fake_expense_repository):
    fake_expense_repository.create(sample_expense())

    second_expense = Expense(
        id=None,
        user_id=2,
        title="Electricity",
        amount=Decimal("1000.00"),
        category="Bills",
        description="Electricity bill",
        is_paid=False
    )
    fake_expense_repository.create(second_expense)

    use_case = GetAllExpensesUseCase(fake_expense_repository)

    result = use_case.execute(user_id=1)

    assert len(result) == 1
    assert result[0].title == "Grocery"
    assert result[0].user_id == 1


def test_update_expense(fake_expense_repository):
    expense = sample_expense()
    fake_expense_repository.create(expense)

    use_case = UpdateExpenseUseCase(fake_expense_repository)

    result = use_case.execute(
        expense_id=1,
        user_id=1,
        title="Updated Grocery",
        amount=Decimal("700.00"),
        category="Food",
        description="Updated description",
        is_paid=False
    )

    assert result is not None
    assert result.title == "Updated Grocery"
    assert result.amount == Decimal("700.00")
    assert result.is_paid is False


def test_user_cannot_update_another_users_expense(fake_expense_repository):
    fake_expense_repository.create(sample_expense())

    use_case = UpdateExpenseUseCase(fake_expense_repository)

    result = use_case.execute(
        expense_id=1,
        user_id=2,
        title="Hacked Expense",
        amount=Decimal("900.00"),
        category="Other",
        description=None,
        is_paid=True
    )

    assert result is None
    assert fake_expense_repository.expenses[0].title == "Grocery"



def test_delete_expense(fake_expense_repository):
    fake_expense_repository.create(sample_expense())

    use_case = DeleteExpenseUseCase(fake_expense_repository)

    result = use_case.execute(expense_id=1, user_id=1)

    assert result is True
    assert len(fake_expense_repository.expenses) == 0


def test_user_cannot_delete_another_users_expense(fake_expense_repository):
    fake_expense_repository.create(sample_expense())

    use_case = DeleteExpenseUseCase(fake_expense_repository)

    result = use_case.execute(expense_id=1, user_id=2)

    assert result is False
    assert len(fake_expense_repository.expenses) == 1
