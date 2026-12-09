"""add last few columns to table posts

Revision ID: 973745ea63ab
Revises: 06220c66d398
Create Date: 2026-12-09 14:08:52.383006

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '973745ea63ab'
down_revision: Union[str, Sequence[str], None] = '06220c66d398'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'posts',
        sa.Column('published', sa.Boolean(), nullable=False, server_default='TRUE')
    )
    op.add_column(
        'posts',
        sa.Column('created_at', sa.TIMESTAMP(timezone=True), nullable=False,
            server_default=sa.text('NOW()')
        )
    )
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column(
        'posts',
        'published'
    )
    op.drop_column(
        'posts',
        'created_at'
    )
    pass
