"""Create tables

Revision ID: 1d74c9d71053
Revises: 965f42c6b2f5
Create Date: 2026-10-30 19:32:35.745881

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '1d74c9d71053'
down_revision: Union[str, Sequence[str], None] = '965f42c6b2f5'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
