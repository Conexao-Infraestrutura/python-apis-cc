"""set the administrator user

Revision ID: a485221fbe29
Revises: fafb1b8d9991
Create Date: 2026-12-24 19:47:34.816337

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from app.utils import hash


# revision identifiers, used by Alembic.
revision: str = 'a485221fbe29'
down_revision: Union[str, Sequence[str], None] = 'fafb1b8d9991'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    conn = op.get_bind()
    admu = op.get_context().config.attributes.get("admu")
    admp = op.get_context().config.attributes.get("admp")
    if not admu or not admp:
        raise RuntimeError("admu/admp not in the .env")
    conn.execute(
        sa.text("INSERT INTO users (email, password) VALUES (:email, :password) ON CONFLICT (email) DO NOTHING"),
        {"email": admu, "password": hash(admp)}
    )

def downgrade() -> None:
    """Downgrade schema."""
    conn = op.get_bind()
    admu = op.get_context().config.attributes.get("admu")
    conn.execute(sa.text("DELETE FROM users WHERE email = :email"), {"email": admu})