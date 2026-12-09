"""add foreing key posts tab

Revision ID: 06220c66d398
Revises: 262489cf79be
Create Date: 2026-12-09 14:00:49.921839

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '06220c66d398'
down_revision: Union[str, Sequence[str], None] = '262489cf79be'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column(
        'posts',
        sa.Column('owner_id', sa.Integer(), nullable=False)
    )
    op.create_foreign_key(
        'posts_users_fk',
        source_table='posts', referent_table='users',
        local_cols=['owner_id'], remote_cols=['id'],
        ondelete='CASCADE'
    )
    
    pass


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_constraint('posts_users_fk', table_name='posts')
    op.drop_column('posts', 'owner_id')
    pass
