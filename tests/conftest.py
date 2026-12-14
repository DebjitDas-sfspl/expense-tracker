
import pytest

from tests.fakes import FakeExpenseRepository


@pytest.fixture
def fake_expense_repository():
    return FakeExpenseRepository()
