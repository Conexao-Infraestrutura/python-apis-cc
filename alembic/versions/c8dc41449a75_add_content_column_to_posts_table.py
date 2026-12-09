"""add content column to posts table

Revision ID: c8dc41449a75
Revises: 964291473c25
Create Date: 2026-12-08 17:05:30.672492

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c8dc41449a75'
down_revision: Union[str, Sequence[str], None] = '964291473c25'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'posts',
        sa.Column('content', sa.String(), nullable=False)
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column(
        'posts',
        'content'
    )
    pass
