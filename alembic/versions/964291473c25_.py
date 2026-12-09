"""empty message

Revision ID: 964291473c25
Revises: 1216134e183b
Create Date: 2026-12-08 17:03:11.153117

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '964291473c25'
down_revision: Union[str, Sequence[str], None] = '1216134e183b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
