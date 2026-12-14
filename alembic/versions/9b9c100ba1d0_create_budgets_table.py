"""create budgets table

Revision ID: 9b9c100ba1d0
Revises: 074ea45008be
Create Date: 2026-12-14 15:19:16.162321

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '9b9c100ba1d0'
down_revision: Union[str, Sequence[str], None] = '074ea45008be'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        "budgets",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.Column("category_id", sa.Integer(), nullable=False),
        sa.Column("year", sa.Integer(), nullable=False),
        sa.Column("month", sa.Integer(), nullable=False),
        sa.Column("amount", sa.Numeric(12, 2), nullable=False),

        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"]
        ),
        sa.ForeignKeyConstraint(
            ["category_id"],
            ["categories.id"]
        ),

        sa.PrimaryKeyConstraint("id"),

        sa.UniqueConstraint(
            "user_id",
            "category_id",
            "year",
            "month",
            name="uq_budget_user_category_month"
        ),

        sa.CheckConstraint(
            "amount > 0",
            name="ck_budget_amount_positive"
        ),
        sa.CheckConstraint(
            "month >= 1 AND month <= 12",
            name="ck_budget_month_valid"
        ),
        sa.CheckConstraint(
            "year >= 2000 AND year <= 2100",
            name="ck_budget_year_valid"
        )
    )

    op.create_index(
        "ix_budgets_id",
        "budgets",
        ["id"],
        unique=False
    )
    op.create_index(
        "ix_budgets_user_id",
        "budgets",
        ["user_id"],
        unique=False
    )
    op.create_index(
        "ix_budgets_category_id",
        "budgets",
        ["category_id"],
        unique=False
    )


def downgrade() -> None:
    op.drop_index("ix_budgets_category_id", table_name="budgets")
    op.drop_index("ix_budgets_user_id", table_name="budgets")
    op.drop_index("ix_budgets_id", table_name="budgets")
    op.drop_table("budgets")