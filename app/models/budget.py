from sqlalchemy import (
    ForeignKey,
    Integer,
    Numeric,
    UniqueConstraint,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base
from decimal import Decimal

class Budget(Base):
    __tablename__ = "budgets"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "category_id",
            "year",
            "month",
            name="uq_budget_user_category_month"
        ),
        CheckConstraint(
            "amount > 0",
            name="ck_budget_amount_positive"
        ),
        CheckConstraint(
            "month >= 1 AND month <= 12",
            name="ck_budget_month_valid"
        ),
        CheckConstraint(
            "year >= 2000 AND year <= 2100",
            name="ck_budget_year_valid"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"),
        nullable=False,
        index=True
    )

    year: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    month: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    amount: Mapped[Decimal]=mapped_column(
        Numeric(12, 2),
        nullable=False
    )