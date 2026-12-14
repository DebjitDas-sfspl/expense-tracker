
"""add categories and expense date

Revision ID: 6b6a37826ea6
Revises: 29d84d046e69
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "6b6a37826ea6"
down_revision: Union[str, Sequence[str], None] = "29d84d046e69"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # 1. Create categories table
    op.create_table(
        "categories",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(length=100), nullable=False),
        sa.Column("user_id", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name="fk_categories_user_id_users",
        ),
        sa.UniqueConstraint(
            "user_id",
            "name",
            name="uq_category_user_name",
        ),
    )

    op.create_index(
        "ix_categories_user_id",
        "categories",
        ["user_id"],
        unique=False,
    )

    # 2. Add new columns as nullable first
    op.add_column(
        "expenses",
        sa.Column("expense_date", sa.Date(), nullable=True),
    )
    op.add_column(
        "expenses",
        sa.Column("category_id", sa.Integer(), nullable=True),
    )

    # 3. Ensure existing expenses have a user
    connection = op.get_bind()

    null_users = connection.execute(
        sa.text("SELECT COUNT(*) FROM expenses WHERE user_id IS NULL")
    ).scalar()

    if null_users:
        raise RuntimeError(
            "Cannot migrate expenses: some expenses have NULL user_id. "
            "Assign them to valid users before running this migration."
        )

    op.alter_column(
        "expenses",
        "user_id",
        existing_type=sa.Integer(),
        nullable=False,
    )

    # 4. Backfill expense dates for existing records
    op.execute(
        sa.text("""
            UPDATE expenses
            SET expense_date = CURRENT_DATE
            WHERE expense_date IS NULL
        """)
    )

    # 5. Create categories from existing category names
    op.execute(
        sa.text("""
            INSERT INTO categories (name, user_id)
            SELECT DISTINCT TRIM(category), user_id
            FROM expenses
            WHERE category IS NOT NULL
              AND TRIM(category) <> ''
            ON CONFLICT (user_id, name) DO NOTHING
        """)
    )

    # 6. Create an Uncategorized category for blank/missing values
    op.execute(
        sa.text("""
            INSERT INTO categories (name, user_id)
            SELECT DISTINCT 'Uncategorized', user_id
            FROM expenses
            WHERE category IS NULL OR TRIM(category) = ''
            ON CONFLICT (user_id, name) DO NOTHING
        """)
    )

    # 7. Link each existing expense to its new category
    op.execute(
        sa.text("""
            UPDATE expenses e
            SET category_id = c.id
            FROM categories c
            WHERE c.user_id = e.user_id
              AND c.name = CASE
                  WHEN e.category IS NULL OR TRIM(e.category) = ''
                  THEN 'Uncategorized'
                  ELSE TRIM(e.category)
              END
              AND e.category_id IS NULL
        """)
    )

    # 8. Verify that the backfill succeeded
    missing_values = connection.execute(
        sa.text("""
            SELECT COUNT(*)
            FROM expenses
            WHERE expense_date IS NULL OR category_id IS NULL
        """)
    ).scalar()

    if missing_values:
        raise RuntimeError(
            "Migration stopped: some expenses could not be assigned "
            "an expense_date or category_id."
        )

    # 9. Make the new columns mandatory
    op.alter_column(
        "expenses",
        "expense_date",
        existing_type=sa.Date(),
        nullable=False,
    )
    op.alter_column(
        "expenses",
        "category_id",
        existing_type=sa.Integer(),
        nullable=False,
    )

    # 10. Add category foreign key and index
    op.create_index(
        "ix_expenses_category_id",
        "expenses",
        ["category_id"],
        unique=False,
    )

    op.create_foreign_key(
        "fk_expenses_category_id_categories",
        "expenses",
        "categories",
        ["category_id"],
        ["id"],
    )

    # 11. Drop old category column only after migrating its data
    op.drop_column("expenses", "category")


def downgrade() -> None:
    # Restore old category column
    op.add_column(
        "expenses",
        sa.Column("category", sa.String(length=100), nullable=True),
    )

    # Restore category names from the categories table
    op.execute(
        sa.text("""
            UPDATE expenses e
            SET category = c.name
            FROM categories c
            WHERE e.category_id = c.id
        """)
    )

    # Ensure the restored column has no NULL values
    op.execute(
        sa.text("""
            UPDATE expenses
            SET category = 'Uncategorized'
            WHERE category IS NULL
        """)
    )

    op.alter_column(
        "expenses",
        "category",
        existing_type=sa.String(length=100),
        nullable=False,
    )

    # Remove new category relationship
    op.drop_constraint(
        "fk_expenses_category_id_categories",
        "expenses",
        type_="foreignkey",
    )

    op.drop_index(
        "ix_expenses_category_id",
        table_name="expenses",
    )

    op.drop_column("expenses", "category_id")
    op.drop_column("expenses", "expense_date")

    # Restore previous user_id nullability
    op.alter_column(
        "expenses",
        "user_id",
        existing_type=sa.Integer(),
        nullable=True,
    )

    op.drop_index(
        "ix_categories_user_id",
        table_name="categories",
    )

    op.drop_table("categories")
