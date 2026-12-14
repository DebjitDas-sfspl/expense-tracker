"""make categories global

Revision ID: 074ea45008be
Revises: 6b6a37826ea6
Create Date: 2026-12-14 13:17:47.670555

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '074ea45008be'
down_revision: Union[str, Sequence[str], None] = '6b6a37826ea6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None



def upgrade() -> None:
    op.drop_index(
        op.f('ix_categories_user_id'),
        table_name='categories'
    )

    op.drop_constraint(
        op.f('uq_category_user_name'),
        'categories',
        type_='unique'
    )

    op.drop_constraint(
        op.f('fk_categories_user_id_users'),
        'categories',
        type_='foreignkey'
    )

    op.drop_column('categories', 'user_id')

    op.create_unique_constraint(
        'uq_categories_name',
        'categories',
        ['name']
    )


def downgrade() -> None:
    raise NotImplementedError(
        "This migration cannot automatically restore "
        "the original category ownership."
    )
