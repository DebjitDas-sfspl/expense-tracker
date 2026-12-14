from datetime import date
from decimal import Decimal

from sqlalchemy import String, Numeric, Boolean, ForeignKey, Date
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Expense(Base):

    __tablename__ = "expenses"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        #index=True
    )

    title: Mapped[str] = mapped_column(
        String(100),
        nullable=False
    )

    amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

    expense_date: Mapped[date] = mapped_column(Date, nullable=False)

    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False, index=True)

    description: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True
    )

    is_paid: Mapped[bool] = mapped_column(
        Boolean,
        default=False,
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
    ForeignKey("users.id"),
    nullable=False
    )
